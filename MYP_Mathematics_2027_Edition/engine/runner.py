"""Universal Two-Pass PDF (Print + Screen + Bookmarks/Links) & Lightweight DOCX Builder."""
import os
import shutil
import time
import importlib
import fitz

from bookkit import spec, plates
from bookkit.book import Book, Registry
from bookkit.markup import plain
from bookkit.docx_export import export_docx
import helpers as H
import front
import back


def _assemble_toc(reg, chapter_modules):
    toc = []
    last_branch = None
    for kind, ch, title, page_lbl, br_name, phys_p in reg.entries_with_phys:
        if kind == "front":
            toc.append(("front", 0, title, page_lbl, "Number", phys_p))
        elif kind == "chapter":
            if br_name != last_branch:
                last_branch = br_name
                toc.append(("branch", 0, br_name, "", br_name, phys_p))
            toc.append(("chapter", ch, title, page_lbl, br_name, phys_p))
        elif kind == "back":
            toc.append(("back", 0, title, page_lbl, br_name, phys_p))
    return toc


def _build_pdf_outline(reg, total_pages):
    """Assemble hierarchical 1..3-level PDF Bookmark Outline [lvl, title, phys_page_1based]."""
    outline = [[1, f"{spec.BOOK_TITLE} \u2014 Front Cover", 1]]
    last_branch = None
    has_chapter_in_branch = False
    has_l2 = False

    for kind, ch, title, _page_lbl, br_name, phys_p in reg.entries_with_phys:
        target = max(1, min(int(phys_p), total_pages))
        clean_t = plain(title)
        if kind in ("front_meta", "front", "front_toc"):
            outline.append([1, clean_t, target])
            has_l2 = False
        elif kind == "chapter":
            if br_name != last_branch:
                last_branch = br_name
                outline.append([1, f"Branch \u00b7 {br_name}", target])
            outline.append([2, f"Chapter {ch}: {clean_t}", target])
            has_chapter_in_branch = True
            has_l2 = True
        elif kind == "section":
            lvl = 3 if (has_chapter_in_branch and has_l2) else 2
            outline.append([lvl, clean_t, target])
        elif kind == "back":
            outline.append([1, clean_t, target])
            has_chapter_in_branch = False
            has_l2 = True
        elif kind == "sub_back":
            lvl = 2 if outline else 1
            outline.append([lvl, clean_t, target])

    outline.append([1, f"{spec.BOOK_TITLE} \u2014 Back Cover", total_pages])

    # Guarantee strict PyMuPDF outline level validity (first item = 1, step <= +1)
    sanitized = []
    prev_lvl = 0
    for lvl, t, p in outline:
        if not sanitized:
            lvl = 1
        elif lvl > prev_lvl + 1:
            lvl = prev_lvl + 1
        sanitized.append([lvl, t, p])
        prev_lvl = lvl
    return sanitized


def _inject_navigation_and_write_editions(raw_pdf, reg, toc_links, total_pages,
                                          print_pdf, screen_pdf, canonical_pdf):
    """Add PDF Outline Bookmarks + Clickable TOC Links, then write Print & Screen PDFs."""
    doc = fitz.open(raw_pdf)
    outline = _build_pdf_outline(reg, len(doc))
    doc.set_toc(outline)

    # Insert clickable internal GOTO links on every Table of Contents entry
    page_h = float(spec.PAGE_H)
    link_count = 0
    for p0, x0, y_top_rl, x1, y_bot_rl, target_phys in toc_links:
        if 0 <= p0 < len(doc) and 1 <= int(target_phys) <= len(doc):
            rect = fitz.Rect(float(x0), page_h - float(y_top_rl), float(x1), page_h - float(y_bot_rl))
            doc[p0].insert_link({
                "kind": fitz.LINK_GOTO,
                "from": rect,
                "page": int(target_phys) - 1,
                "to": fitz.Point(0, 0),
            })
            link_count += 1

    # Subset embedded TTF fonts so unused glyphs in 720 KB DejaVuSans etc. are stripped cleanly
    doc.subset_fonts()

    # (a) Print-ready PDF: crisp lossless vector graphics, subsetted embedded fonts, standard xref
    # Note: deflate_fonts=False prevents double-deflating subset_fonts() streams (0 MuPDF warnings)
    doc.save(print_pdf, garbage=3, deflate=True, deflate_fonts=False)

    # (b) Fast-opening Screen PDF: full stream deduplication, content cleaning & compressed object streams
    doc.save(screen_pdf, garbage=4, deflate=True, clean=True, use_objstms=1)
    doc.close()

    # Keep canonical output path synced to the fast-opening Screen PDF
    if os.path.abspath(canonical_pdf) != os.path.abspath(screen_pdf):
        shutil.copy2(screen_pdf, canonical_pdf)

    return len(outline), link_count


def _run_pass(out_pdf, chapter_modules, extras_mod, toc_entries=None):
    H.CHAPTER_AST.clear()
    front.CONTENTS_ENTRIES = toc_entries
    bk = Book(out_pdf)
    reg = Registry(bk=bk)
    H.set_registry(reg, bk)

    # 1. Front cover
    bk.new_page("none")
    plates.front_cover(bk.c)

    # 2. Front matter (roman numerals)
    bk.start_frontmatter()
    front.build_front(bk, reg)

    # 3. Main chapters (arabic numerals)
    bk.start_mainmatter()
    for mod_name, _title, _branch in chapter_modules:
        mod = importlib.import_module(mod_name)
        mod.build(bk)

    # 4. Back matter (Cumulative Reviews, 2 Mock Exams, Formula Bank, Answers & Worked Solutions, Glossary, Index)
    back.build_back(bk, reg, chapter_modules, extras_mod=extras_mod)

    # 5. Back cover
    bk.new_page("none")
    plates.back_cover(bk.c)

    total_pages = bk.save()
    return reg, total_pages, list(bk.toc_links)


def build_volume(level, chapter_modules, extras_module_name, out_pdf, out_docx):
    t0 = time.time()
    spec.configure_book(level=level)
    final_dir = os.path.dirname(os.path.abspath(out_pdf))
    os.makedirs(final_dir, exist_ok=True)
    extras_mod = importlib.import_module(extras_module_name) if extras_module_name else None

    tmp_p1 = out_pdf + ".pass1.tmp.pdf"
    tmp_raw = out_pdf + ".raw.tmp.pdf"
    print(f"[Pass 1/2] Paginating {spec.BOOK_TITLE} ({len(chapter_modules)} chapters)...")
    reg1, p1_pages, _ = _run_pass(tmp_p1, chapter_modules, extras_mod, toc_entries=None)
    if os.path.exists(tmp_p1):
        os.remove(tmp_p1)

    toc = _assemble_toc(reg1, chapter_modules)
    print(f"[Pass 2/2] Rendering vector PDF (Pass 1 = {p1_pages} pages, {len(toc)} TOC entries)...")
    reg2, final_pages, toc_links = _run_pass(tmp_raw, chapter_modules, extras_mod, toc_entries=toc)

    toc2 = _assemble_toc(reg2, chapter_modules)
    if [(x[0], x[2], x[3], x[5]) for x in toc] != [(x[0], x[2], x[3], x[5]) for x in toc2]:
        print("  -> TOC shifted pagination; running convergence pass...")
        reg2, final_pages, toc_links = _run_pass(tmp_raw, chapter_modules, extras_mod, toc_entries=toc2)

    base_stem = os.path.splitext(out_pdf)[0]
    print_pdf = f"{base_stem}_Print.pdf"
    screen_pdf = f"{base_stem}_Screen.pdf"

    n_bm, n_links = _inject_navigation_and_write_editions(
        tmp_raw, reg2, toc_links, final_pages, print_pdf, screen_pdf, out_pdf
    )
    if os.path.exists(tmp_raw):
        os.remove(tmp_raw)

    print_mb = os.path.getsize(print_pdf) / (1024 * 1024)
    screen_mb = os.path.getsize(screen_pdf) / (1024 * 1024)
    print(f"  -> Saved Print PDF : {print_pdf} ({final_pages} pp, {print_mb:.2f} MB, {n_bm} bookmarks, {n_links} TOC links)")
    print(f"  -> Saved Screen PDF: {screen_pdf} ({final_pages} pp, {screen_mb:.2f} MB)")

    chapters_dir = os.path.join(final_dir, "chapters")
    print("[DOCX] Exporting style-driven full-book .docx + per-chapter .docx files...")
    ch_files = export_docx(out_docx, H.CHAPTER_AST, chapter_modules,
                           extras_mod=extras_mod, chapters_dir=chapters_dir)
    docx_mb = os.path.getsize(out_docx) / (1024 * 1024)
    print(f"  -> Saved Full DOCX : {out_docx} ({docx_mb:.2f} MB) + {len(ch_files)} chapter/back-matter DOCX files in {time.time() - t0:.1f}s")
    return {
        "level": level,
        "pages": final_pages,
        "pdf_path": out_pdf,
        "print_pdf_path": print_pdf,
        "screen_pdf_path": screen_pdf,
        "docx_path": out_docx,
        "chapter_docx_count": len(ch_files),
        "pdf_mb": round(screen_mb, 2),
        "print_pdf_mb": round(print_mb, 2),
        "screen_pdf_mb": round(screen_mb, 2),
        "docx_mb": round(docx_mb, 2),
        "bookmarks": n_bm,
        "toc_links": n_links,
    }
