"""Universal Two-Pass PDF + DOCX Book Builder for MYP Mathematics 1-5 (2027 Flagship Edition)."""
import os
import time
import importlib

from bookkit import spec, plates
from bookkit.book import Book, Registry
from bookkit.docx_export import export_docx
import helpers as H
import front
import back


def _assemble_toc(reg, chapter_modules):
    toc = []
    seen_branches = set()
    for kind, ch, title, page_lbl, br_name in reg.entries:
        if kind == "front":
            toc.append(("front", 0, title, page_lbl, "Number"))
        elif kind == "chapter":
            if br_name not in seen_branches:
                seen_branches.add(br_name)
                toc.append(("branch", 0, br_name, "", br_name))
            toc.append(("chapter", ch, title, page_lbl, br_name))
        elif kind == "back":
            toc.append(("back", 0, title, page_lbl, br_name))
    return toc


def _run_pass(out_pdf, chapter_modules, extras_mod, toc_entries=None):
    H.CHAPTER_AST.clear()
    front.CONTENTS_ENTRIES = toc_entries
    reg = Registry()
    bk = Book(out_pdf)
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
    return reg, total_pages


def build_volume(level, chapter_modules, extras_module_name, out_pdf, out_docx):
    t0 = time.time()
    spec.configure_book(level=level)
    os.makedirs(os.path.dirname(os.path.abspath(out_pdf)), exist_ok=True)
    extras_mod = importlib.import_module(extras_module_name) if extras_module_name else None

    tmp_pdf = out_pdf + ".pass1.tmp.pdf"
    print(f"[Pass 1/2] Paginating {spec.BOOK_TITLE} ({len(chapter_modules)} chapters)...")
    reg1, p1_pages = _run_pass(tmp_pdf, chapter_modules, extras_mod, toc_entries=None)
    if os.path.exists(tmp_pdf):
        os.remove(tmp_pdf)

    toc = _assemble_toc(reg1, chapter_modules)
    print(f"[Pass 2/2] Rendering final PDF (Pass 1 = {p1_pages} pages, {len(toc)} TOC entries)...")
    reg2, final_pages = _run_pass(out_pdf, chapter_modules, extras_mod, toc_entries=toc)

    toc2 = _assemble_toc(reg2, chapter_modules)
    if [(x[0], x[2], x[3]) for x in toc] != [(x[0], x[2], x[3]) for x in toc2]:
        print("  -> TOC shifted pagination; running convergence pass...")
        reg2, final_pages = _run_pass(out_pdf, chapter_modules, extras_mod, toc_entries=toc2)

    pdf_mb = os.path.getsize(out_pdf) / (1024 * 1024)
    print(f"  -> Saved PDF: {out_pdf} ({final_pages} pages, {pdf_mb:.2f} MB)")

    print("[DOCX] Exporting styled Word (.docx) edition with quantized vector figures...")
    export_docx(out_docx, H.CHAPTER_AST, chapter_modules, extras_mod=extras_mod)
    docx_mb = os.path.getsize(out_docx) / (1024 * 1024)
    print(f"  -> Saved DOCX: {out_docx} ({docx_mb:.2f} MB) in {time.time() - t0:.1f}s")
    return {
        "level": level,
        "pages": final_pages,
        "pdf_path": out_pdf,
        "docx_path": out_docx,
        "pdf_mb": round(pdf_mb, 2),
        "docx_mb": round(docx_mb, 2),
    }
