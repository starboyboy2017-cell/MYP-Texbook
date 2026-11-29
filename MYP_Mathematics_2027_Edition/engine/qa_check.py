"""Automated Extension-Brief QA Gate for MYP Mathematics 1-5 (2027 Flagship Edition)."""
import os
import re
import json
import importlib
import fitz
import docx
import helpers as H


def _is_visual(qitem):
    if not isinstance(qitem, dict):
        return False
    return (qitem.get("diag_fn") is not None) or (qitem.get("table_data") is not None)


def _qtext(qitem):
    return qitem["q"] if isinstance(qitem, dict) else str(qitem)


def _norm_stem(txt):
    s = re.sub(r"\s+", " ", txt.strip().lower())
    return s


def audit_book(level, min_pages, pdf_path, docx_path, chapter_modules, extras_module_name,
               spot_png_dir=None):
    errors = []
    warnings = []
    extras_mod = importlib.import_module(extras_module_name) if extras_module_name else None

    # ------------------------------------------------------------------
    # 1. PDF inspection: page count, embedded fonts, missing glyphs, overflow, blank pages
    # ------------------------------------------------------------------
    doc = fitz.open(pdf_path)
    npages = len(doc)
    if npages < min_pages:
        errors.append(f"Page count {npages} is below required minimum {min_pages} for MYP {level}")

    bad_fonts = set()
    unembedded = set()
    tofu_pages = []
    empty_pages = []
    overflow_pages = []

    for pno in range(npages):
        pg = doc[pno]
        for f in pg.get_fonts():
            fname = f[3]
            ext = f[1]
            if any(b in fname for b in ("Helvetica", "Times-Roman", "Courier")):
                bad_fonts.add((pno + 1, fname))
            if ext == "n/a" or not fname:
                unembedded.add((pno + 1, fname))

        txt = pg.get_text("text")
        if "\ufffd" in txt or "\x00" in txt:
            tofu_pages.append(pno + 1)

        draws = pg.get_drawings()
        if len(txt.strip()) == 0 and len(draws) < 3:
            empty_pages.append(pno + 1)

        # Check horizontal text overflow on interior pages (exclude front/back covers & full-bleed chapter openers)
        if 1 < pno < npages - 1:
            tdict = pg.get_text("dict")
            is_opener = any("STATEMENT OF INQUIRY" in sp["text"] and sp["bbox"][1] > 400
                            for b in tdict["blocks"] if b["type"] == 0
                            for ln in b["lines"] for sp in ln["spans"])
            if not is_opener:
                for b in tdict["blocks"]:
                    if b["type"] != 0:
                        continue
                    for ln in b["lines"]:
                        x0, y0, x1, y1 = ln["bbox"]
                        line_str = "".join(s["text"] for s in ln["spans"]).strip()
                        if not line_str:
                            continue
                        # Ignore vertical thumb-tab label on right edge (x0 > 572)
                        if x0 > 572:
                            continue
                        if x1 > 576.0 or x0 < 20.0:
                            overflow_pages.append((pno + 1, round(x0, 1), round(x1, 1), line_str[:55]))

    if bad_fonts:
        errors.append(f"Disallowed fallback fonts detected: {list(bad_fonts)[:5]}")
    if unembedded:
        errors.append(f"Unembedded fonts detected: {list(unembedded)[:5]}")
    if tofu_pages:
        errors.append(f"Missing glyph / tofu characters on pages: {tofu_pages[:10]}")
    if empty_pages:
        errors.append(f"Empty pages detected: {empty_pages}")
    if overflow_pages:
        errors.append(f"Horizontal text overflow detected ({len(overflow_pages)} lines): {overflow_pages[:8]}")

    # Optional visual PNG spot renders into /tmp
    if spot_png_dir:
        os.makedirs(spot_png_dir, exist_ok=True)
        sample_idxs = sorted(set([
            0, 1, 3, 5,
            npages // 6, npages // 3, npages // 2, (2 * npages) // 3, (5 * npages) // 6,
            npages - 4, npages - 2, npages - 1
        ]))
        for idx in sample_idxs:
            if 0 <= idx < npages:
                pix = doc[idx].get_pixmap(dpi=120, alpha=False)
                pix.save(os.path.join(spot_png_dir, f"myp{level}_page_{idx+1:03d}.png"))
    doc.close()

    # ------------------------------------------------------------------
    # 2. Chapter-by-Chapter Extension Brief Quota Audit
    # ------------------------------------------------------------------
    total_book_qs = 0
    total_book_vis = 0
    seen_stems = {}
    duplicate_questions = []
    chapter_stats = []

    for ch_no in sorted(H.CHAPTER_AST.keys()):
        blocks = H.CHAPTER_AST[ch_no]["blocks"]
        meta = H.CHAPTER_AST[ch_no]["meta"]

        we_count = 0
        try_counts = []
        warm_qs = []
        core_qs, dev_qs, chal_qs, mixed_qs = [], [], [], []
        spot_count = 0
        app_qs = []
        crit_map = {"A": [], "B": [], "C": [], "D": []}
        crit_rubrics = set()
        exam_qs = []
        utest_qs = []
        utest_marks = 0
        spiral_qs = []

        for blk in blocks:
            k = blk["kind"]
            if k == "worked_example":
                we_count += 1
            elif k == "try_it":
                try_counts.append(len(blk["questions"]))
            elif k == "before_you_start":
                warm_qs.extend(blk["questions"])
            elif k == "practice":
                core_qs.extend(blk["core"])
                dev_qs.extend(blk["developing"])
                chal_qs.extend(blk["challenge"])
            elif k == "mixed_practice":
                mixed_qs.extend(blk["questions"])
            elif k == "mispractice":
                spot_count += 1
            elif k == "applications_qs":
                app_qs.extend(blk["questions"])
            elif k == "crit_set":
                c = blk["criterion"]
                crit_map[c].extend(blk["questions"])
                if blk.get("rubric") and len(blk["rubric"]) >= 4:
                    crit_rubrics.add(c)
            elif k == "exam_style":
                exam_qs.extend(blk["questions"])
            elif k == "unit_test":
                utest_qs.extend(blk["questions"])
                utest_marks += blk.get("total_marks", 0)
            elif k == "spiral_review":
                spiral_qs.extend(blk["questions"])

        # Collect all question items in this chapter
        all_ch_qitems = (
            warm_qs + core_qs + dev_qs + chal_qs + mixed_qs + app_qs
            + crit_map["A"] + crit_map["B"] + crit_map["C"] + crit_map["D"]
            + exam_qs + utest_qs + spiral_qs
        )
        for blk in blocks:
            if blk["kind"] == "try_it":
                all_ch_qitems.extend(blk["questions"])

        ch_q_count = len(all_ch_qitems) + spot_count
        ch_vis_count = sum(1 for qi in all_ch_qitems if _is_visual(qi))
        ch_vis_pct = (100.0 * ch_vis_count / max(1, ch_q_count))

        total_book_qs += ch_q_count
        total_book_vis += ch_vis_count

        # Check duplicate stems across whole book
        for qi in all_ch_qitems:
            st = _norm_stem(_qtext(qi))
            if len(st) >= 24:
                if st in seen_stems:
                    duplicate_questions.append((seen_stems[st], f"Ch{ch_no}", _qtext(qi)[:70]))
                else:
                    seen_stems[st] = f"Ch{ch_no}"

        # Enforce Extension Brief per-chapter minimums
        if we_count < 6:
            errors.append(f"Ch{ch_no}: Worked examples = {we_count} (< 6)")
        if len(try_counts) < we_count or any(tc < 3 or tc > 5 for tc in try_counts):
            errors.append(f"Ch{ch_no}: Try-it-yourself counts {try_counts} must have 3-5 qs after each of {we_count} WEs")
        if len(core_qs) < 25:
            errors.append(f"Ch{ch_no}: Core practice = {len(core_qs)} (< 25)")
        if len(dev_qs) < 20:
            errors.append(f"Ch{ch_no}: Developing practice = {len(dev_qs)} (< 20)")
        if len(chal_qs) < 15:
            errors.append(f"Ch{ch_no}: Challenge practice = {len(chal_qs)} (< 15)")
        if spot_count < 8:
            errors.append(f"Ch{ch_no}: Spot the mistake = {spot_count} (< 8)")
        if len(app_qs) < 10:
            errors.append(f"Ch{ch_no}: Applications/problem-solving = {len(app_qs)} (< 10)")
        if len(crit_map["A"]) < 10 or "A" not in crit_rubrics:
            errors.append(f"Ch{ch_no}: Criterion A = {len(crit_map['A'])} (< 10) or missing 1-8 rubric")
        if len(crit_map["B"]) < 2 or "B" not in crit_rubrics:
            errors.append(f"Ch{ch_no}: Criterion B = {len(crit_map['B'])} (< 2) or missing 1-8 rubric")
        if len(crit_map["C"]) < 8 or "C" not in crit_rubrics:
            errors.append(f"Ch{ch_no}: Criterion C = {len(crit_map['C'])} (< 8) or missing 1-8 rubric")
        if len(crit_map["D"]) < 2 or "D" not in crit_rubrics:
            errors.append(f"Ch{ch_no}: Criterion D = {len(crit_map['D'])} (< 2) or missing 1-8 rubric")
        if len(mixed_qs) < 20:
            errors.append(f"Ch{ch_no}: Mixed practice = {len(mixed_qs)} (< 20)")
        if len(exam_qs) < 8:
            errors.append(f"Ch{ch_no}: Exam-style questions = {len(exam_qs)} (< 8)")
        if utest_marks < 18 or len(utest_qs) < 6:
            errors.append(f"Ch{ch_no}: Unit Test = {len(utest_qs)} qs, {utest_marks} marks (expected ~20 marks)")
        if len(spiral_qs) < 10:
            errors.append(f"Ch{ch_no}: Spiral review = {len(spiral_qs)} (< 10)")
        if ch_q_count < 100:
            errors.append(f"Ch{ch_no}: Total questions = {ch_q_count} (< 100)")
        if ch_vis_pct < 40.0:
            errors.append(f"Ch{ch_no}: Visual % = {ch_vis_pct:.1f}% (< 40.0%)")

        # Check Answers presence & worked solutions for Challenge/Criteria/Unit Test
        mod_name = chapter_modules[ch_no - 1][0]
        mod = importlib.import_module(mod_name)
        ans_rows = getattr(mod, "ANSWERS", [])
        ans_labels = " | ".join(str(r[0]) for r in ans_rows)
        for req_kw in ("Core", "Developing", "Challenge", "Mixed", "Criterion A", "Criterion B",
                       "Criterion C", "Criterion D", "Unit Test", "Spiral"):
            if req_kw.lower() not in ans_labels.lower():
                errors.append(f"Ch{ch_no}: Missing '{req_kw}' in ANSWERS table")

        chapter_stats.append({
            "chapter": ch_no,
            "title": meta["title"],
            "worked_examples": we_count,
            "questions": ch_q_count,
            "visual_pct": round(ch_vis_pct, 1),
        })

    # ------------------------------------------------------------------
    # 3. End-of-book sections check (Cumulative Reviews, Mock Exams, Formula Bank, Extras Answers)
    # ------------------------------------------------------------------
    cum_revs = getattr(extras_mod, "CUMULATIVE_REVIEWS", []) if extras_mod else []
    mocks = getattr(extras_mod, "MOCK_EXAMS", []) if extras_mod else []
    fbank = getattr(extras_mod, "FORMULA_BANK", []) if extras_mod else []
    ext_ans = getattr(extras_mod, "EXTRAS_ANSWERS", []) if extras_mod else []

    if len(cum_revs) < 3:
        errors.append(f"Cumulative Reviews count = {len(cum_revs)} (< 3)")
    if len(mocks) < 2:
        errors.append(f"Mock Exams count = {len(mocks)} (< 2)")
    if len(fbank) < 4:
        errors.append(f"Formula & Key Ideas sections = {len(fbank)} (< 4 branches)")
    if len(ext_ans) < len(cum_revs) + len(mocks):
        errors.append("EXTRAS_ANSWERS missing full solutions/mark schemes for Cumulative Reviews or Mock Exams")

    for idx, rev in enumerate(cum_revs, start=1):
        for qi in rev["questions"]:
            total_book_qs += 1
            if _is_visual(qi):
                total_book_vis += 1
            st = _norm_stem(_qtext(qi))
            if len(st) >= 24:
                if st in seen_stems:
                    duplicate_questions.append((seen_stems[st], f"CumRev{idx}", _qtext(qi)[:70]))
                else:
                    seen_stems[st] = f"CumRev{idx}"

    for idx, mk in enumerate(mocks, start=1):
        for qi in mk["questions"]:
            total_book_qs += 1
            if _is_visual(qi):
                total_book_vis += 1
            st = _norm_stem(_qtext(qi))
            if len(st) >= 24:
                if st in seen_stems:
                    duplicate_questions.append((seen_stems[st], f"Mock{idx}", _qtext(qi)[:70]))
                else:
                    seen_stems[st] = f"Mock{idx}"

    if duplicate_questions:
        errors.append(f"Repeated questions found ({len(duplicate_questions)}): {duplicate_questions[:6]}")

    overall_vis_pct = 100.0 * total_book_vis / max(1, total_book_qs)
    if overall_vis_pct < 40.0:
        errors.append(f"Book overall visual question % = {overall_vis_pct:.1f}% (< 40.0%)")

    # ------------------------------------------------------------------
    # 4. Placeholder / TBD / markup leak check in DOCX
    # ------------------------------------------------------------------
    wdoc = docx.Document(docx_path)
    docx_paras = len(wdoc.paragraphs)
    docx_tables = len(wdoc.tables)
    raw_leaks = []
    bad_tokens = ("TBD", "TODO", "Lorem ipsum", "[placeholder]")
    for pi, para in enumerate(wdoc.paragraphs):
        t = para.text
        if "**" in t or "`" in t or any(bt in t for bt in bad_tokens):
            raw_leaks.append((pi, t[:70]))
    if raw_leaks:
        errors.append(f"DOCX markup/placeholder leaks ({len(raw_leaks)}): {raw_leaks[:5]}")

    report = {
        "level": level,
        "pages": npages,
        "min_pages": min_pages,
        "chapters": len(chapter_stats),
        "total_questions": total_book_qs,
        "visual_questions": total_book_vis,
        "visual_pct": round(overall_vis_pct, 1),
        "docx_paragraphs": docx_paras,
        "docx_tables": docx_tables,
        "chapter_stats": chapter_stats,
        "errors": errors,
        "warnings": warnings,
        "passed": len(errors) == 0,
    }
    return report
