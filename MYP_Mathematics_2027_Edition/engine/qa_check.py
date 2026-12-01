"""Automated Quality & Extension-Brief QA Gate for MYP Mathematics 1-5 (2027 Flagship Edition)."""
import os
import re
import zipfile
import importlib
import fitz
import docx
import helpers as H

_STRAY_PATTERNS = [
    ("hash_code_2_5", re.compile(r"#\s*\d{2,5}")),
    ("hash_code", re.compile(r"#\s*\d+|##")),
    ("html_num_entity", re.compile(r"&#")),
    ("line_leading_hash", re.compile(r"(?m)^\s*#")),
    ("any_stray_hash", re.compile(r"#")),
    ("placeholder_ci", re.compile(r"\b(?:TODO|TBD|FIXME|lorem)\b", re.IGNORECASE)),
    # NOTE: case-SENSITIVE on purpose. A leaked Python placeholder is always lowercase
    # "undefined"; capitalised "Undefined" is legitimate mathematical prose
    # (e.g. "Answer: Undefined, because cos 270 degrees = 0") and must not be flagged.
    ("leaked_undefined", re.compile(r"(?:=\s*undefined\b|:\s*undefined\b|\bundefined\s*(?:px|pt|mm|%)|\[object\s+Object\])")),
    ("python_none_nan", re.compile(r"\b(?:None|nan|NaN)\b")),
    ("template_braces", re.compile(r"\{\{|\}\}")),
    ("backslash_or_latex", re.compile(r"\\")),
    ("raw_markdown", re.compile(r"\*\*|__|```|`")),
]

OFFICIAL_MYP_KEY_CONCEPTS = {"Form", "Logic", "Relationships"}
OFFICIAL_MYP_RELATED_CONCEPTS = {
    "Approximation", "Change", "Equivalence", "Generalization",
    "Models", "Patterns", "Quantity", "Representation",
    "Simplification", "Space", "Systems", "Validity",
}
OFFICIAL_MYP_GLOBAL_CONTEXTS = {
    "Identities and relationships": {
        "competition and cooperation; teams, affiliation and leadership",
        "personal efficacy and agency",
        "health and well-being; lifestyle choices",
        "moral reasoning and ethical judgment",
        "physical, psychological and social development; transitions",
        "identity formation; self-esteem; status; roles and role models",
    },
    "Orientation in space and time": {
        "scale, duration, frequency and variability",
        "natural and human landscapes and resources",
        "peoples, boundaries, exchange and interaction",
        "epochs, eras, turning points and \"big history\"",
        "evolution, constraints and adaptation",
        "civilizations and social histories, heritage, pilgrimage, migration, displacement and exchange",
    },
    "Personal and cultural expression": {
        "artistry, craft, creation, beauty",
        "critical literacy, languages and linguistic systems",
        "analysis and argument",
        "metacognition and abstract thinking",
        "histories of ideas, fields and disciplines",
        "products, systems and institutions",
        "entrepreneurship, practice and competency",
        "social constructions of reality; philosophies and ways of life",
    },
    "Scientific and technical innovation": {
        "systems, models, methods; products, processes and solutions",
        "mathematical puzzles, principles and discoveries",
        "modernization, industrialization and engineering",
        "digital life, virtual environments and the Information Age",
        "adaptation, ingenuity and progress",
        "opportunity, risk, consequences and responsibility",
        "the natural world and its laws",
    },
    "Globalization and sustainability": {
        "markets, commodities and commercialization",
        "consumption, conservation, natural resources and public goods",
        "human impact on the environment",
        "urban planning, strategy and infrastructure",
        "population and demography",
        "data-driven decision-making",
        "commonality, diversity and interconnection",
    },
    "Fairness and development": {
        "inequality, difference and inclusion",
        "human capability and development",
        "rights, law, civic responsibility and the public sphere",
        "social entrepreneurs",
        "ecology and disparate impact",
        "authority, security and freedom",
        "imagining a hopeful future",
        "democracy, politics, government and civil society",
    },
}

_CONCEPT_STEMS = {
    "Form": ("form", "forms", "structure", "structural"),
    "Logic": ("logic", "logical", "logically", "deductive", "reasoning"),
    "Relationships": ("relationship", "relationships", "relate", "related", "relating", "connect", "proportional"),
    "Approximation": ("approximat", "estimat", "precision", "bound", "round"),
    "Change": ("chang", "rate", "growth", "decay", "variat", "transform"),
    "Equivalence": ("equivalen", "equal", "balance", "invariant", "preserv"),
    "Generalization": ("generali", "universal", "rule", "formula", "nth"),
    "Models": ("model", "modell", "predict", "simulat"),
    "Patterns": ("pattern", "sequence", "series", "regularit", "recurren", "symmetry"),
    "Quantity": ("quantit", "quantif", "magnitud", "amount", "measure", "total"),
    "Representation": ("represent", "notat", "diagram", "graph", "visual", "coordinate", "matrix", "symbol"),
    "Simplification": ("simplif", "compact", "concise", "reduc", "factor"),
    "Space": ("space", "spatial", "dimension", "planar", "geometric", "solid", "angle", "triangle", "circle"),
    "Systems": ("system", "network", "set", "coupled", "algorithm", "conditional"),
    "Validity": ("valid", "reliab", "unbiased", "fair", "justif", "proo", "prove", "accura", "truth"),
}

_MATH_UNDEF_CONTEXT_RE = re.compile(
    r"(?:gradient|slope|zero|\b0\b|log|ln\b|domain|point|asymptote|\bva\b|tan|cot|sec|csc|division|denominator|"
    r"inverse|matrix|determinant|singular|hole|discontinuit|limit|vertical|expression|root|fraction|quotient|"
    r"[a-zA-Z]\s*\([^)]+\)\s+is\s+undefined|m\s+undefined|undefined\s+at|undefined\s+for|undefined\s+when)",
    re.IGNORECASE,
)

_ABACUS_RE = re.compile(r"abacus", re.IGNORECASE)


def _is_visual(qitem):
    if not isinstance(qitem, dict):
        return False
    return (qitem.get("diag_fn") is not None) or (qitem.get("table_data") is not None)


def _qtext(qitem):
    return qitem["q"] if isinstance(qitem, dict) else str(qitem)


def _norm_stem(txt):
    return re.sub(r"\s+", " ", txt.strip().lower())


def _scan_text_anomalies(text, loc_label, anomaly_hits, abacus_hits):
    if not text:
        return
    for kind, creg in _STRAY_PATTERNS:
        m = creg.search(text)
        if m:
            s0 = max(0, m.start() - 18)
            s1 = min(len(text), m.end() + 24)
            snippet = text[s0:s1].replace("\n", " ")
            anomaly_hits.append((loc_label, kind, m.group(0), snippet))
    for m in re.finditer(r"(?:\bundefined\b|\bUndefined\b)", text):
        w0 = max(0, m.start() - 45)
        w1 = min(len(text), m.end() + 45)
        ctx = text[w0:w1]
        if not _MATH_UNDEF_CONTEXT_RE.search(ctx) and not re.search(r"\b(?:answer|value|solution)\b", ctx, re.IGNORECASE):
            snippet = text[max(0, m.start() - 18):min(len(text), m.end() + 24)].replace("\n", " ")
            anomaly_hits.append((loc_label, "uncontextual_undefined", m.group(0), snippet))
    if _ABACUS_RE.search(text):
        abacus_hits.append(loc_label)


def audit_book(level, min_pages, pdf_path, docx_path, chapter_modules, extras_module_name,
               spot_png_dir=None):
    errors = []
    warnings = []
    extras_mod = importlib.import_module(extras_module_name) if extras_module_name else None

    # ------------------------------------------------------------------
    # 0. File existence & weight gates (Screen PDF, Print PDF, Full DOCX, Chapter DOCX)
    # ------------------------------------------------------------------
    base_stem = os.path.splitext(pdf_path)[0]
    print_pdf_path = f"{base_stem}_Print.pdf"
    screen_pdf_path = f"{base_stem}_Screen.pdf"
    chapters_dir = os.path.join(os.path.dirname(os.path.abspath(docx_path)), "chapters")

    pdf_mb = os.path.getsize(pdf_path) / (1024 * 1024)
    print_pdf_mb = os.path.getsize(print_pdf_path) / (1024 * 1024) if os.path.exists(print_pdf_path) else 0.0
    screen_pdf_mb = os.path.getsize(screen_pdf_path) / (1024 * 1024) if os.path.exists(screen_pdf_path) else pdf_mb
    docx_mb = os.path.getsize(docx_path) / (1024 * 1024)

    if not os.path.exists(print_pdf_path):
        errors.append(f"Missing Print PDF: {print_pdf_path}")
    if not os.path.exists(screen_pdf_path):
        errors.append(f"Missing Screen PDF: {screen_pdf_path}")
    if screen_pdf_mb >= 40.0:
        errors.append(f"Screen PDF size {screen_pdf_mb:.2f} MB exceeds 40 MB ceiling")
    if docx_mb >= 15.0:
        errors.append(f"Full DOCX size {docx_mb:.2f} MB exceeds 15 MB ceiling")

    docx_xml_mb = 0.0
    with zipfile.ZipFile(docx_path) as zf:
        if "word/document.xml" in zf.namelist():
            docx_xml_mb = zf.getinfo("word/document.xml").file_size / (1024 * 1024)
    if docx_xml_mb >= 8.0:
        errors.append(f"DOCX raw word/document.xml {docx_xml_mb:.2f} MB exceeds 8 MB lightweight budget")

    ch_docx_files = sorted(f for f in os.listdir(chapters_dir) if f.endswith(".docx")) if os.path.isdir(chapters_dir) else []
    if len(ch_docx_files) < len(chapter_modules):
        errors.append(f"Per-chapter DOCX split count {len(ch_docx_files)} < {len(chapter_modules)} chapters")

    # ------------------------------------------------------------------
    # 1. PDF inspection: pages, bookmarks, clickable TOC, fonts, overflow, blank pages, text scan
    # ------------------------------------------------------------------
    doc = fitz.open(pdf_path)
    npages = len(doc)
    if npages < min_pages:
        errors.append(f"Page count {npages} is below required minimum {min_pages} for MYP {level}")

    pdf_toc = doc.get_toc()
    if len(pdf_toc) < len(chapter_modules) + 8:
        errors.append(f"PDF bookmarks count {len(pdf_toc)} is incomplete (< {len(chapter_modules) + 8})")

    total_toc_links = sum(len(doc[p].get_links()) for p in range(min(15, npages)))
    if total_toc_links < len(chapter_modules):
        errors.append(f"Clickable TOC links count {total_toc_links} < {len(chapter_modules)} chapters")

    bad_fonts = set()
    unembedded = set()
    tofu_pages = []
    empty_pages = []
    sparse_pages = []
    overflow_pages = []
    pdf_stray_hits = []
    pdf_abacus_hits = []
    author_found = False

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
        if "Sadikou Moukoddim" in txt:
            author_found = True
        if "\ufffd" in txt or "\x00" in txt:
            tofu_pages.append(pno + 1)

        _scan_text_anomalies(txt, f"PDF p.{pno+1}", pdf_stray_hits, pdf_abacus_hits)

        draws = pg.get_drawings()
        lines = [ln.strip() for ln in txt.splitlines() if ln.strip()]
        if len(lines) == 0 and len(draws) < 3:
            empty_pages.append(pno + 1)
        elif 8 <= (pno + 1) < npages - 1 and len(lines) <= 2 and len(draws) <= 5:
            sparse_pages.append(pno + 1)

        # Horizontal text overflow on interior pages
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
                        x0, _y0, x1, _y1 = ln["bbox"]
                        line_str = "".join(s["text"] for s in ln["spans"]).strip()
                        if not line_str or x0 > 572:
                            continue
                        if x1 > 576.0 or x0 < 20.0:
                            overflow_pages.append((pno + 1, round(x0, 1), round(x1, 1), line_str[:55]))

    if not author_found:
        errors.append("Exact author name 'Sadikou Moukoddim' missing in PDF")
    if bad_fonts:
        errors.append(f"Disallowed fallback fonts detected: {list(bad_fonts)[:5]}")
    if unembedded:
        errors.append(f"Unembedded fonts detected: {list(unembedded)[:5]}")
    if tofu_pages:
        errors.append(f"Missing glyph / tofu characters on pages: {tofu_pages[:10]}")
    if empty_pages:
        errors.append(f"Empty pages detected: {empty_pages}")
    if sparse_pages:
        warnings.append(f"Near-empty pages detected: {sparse_pages[:10]}")
    if overflow_pages:
        errors.append(f"Horizontal text overflow detected ({len(overflow_pages)} lines): {overflow_pages[:8]}")
    if pdf_stray_hits:
        errors.append(f"PDF leaked symbols/codes ({len(pdf_stray_hits)}): {pdf_stray_hits[:8]}")
    if pdf_abacus_hits:
        errors.append(f"PDF abacus references detected ({len(pdf_abacus_hits)}): {pdf_abacus_hits[:10]}")

    if spot_png_dir:
        os.makedirs(spot_png_dir, exist_ok=True)
        sample_idxs = sorted(set([
            0, 1, 3, 5, 6,
            npages // 6, npages // 3, npages // 2, (2 * npages) // 3, (5 * npages) // 6,
            npages - 4, npages - 2, npages - 1
        ]))
        for idx in sample_idxs:
            if 0 <= idx < npages:
                pix = doc[idx].get_pixmap(dpi=120, alpha=False)
                pix.save(os.path.join(spot_png_dir, f"myp{level}_page_{idx+1:03d}.png"))
    doc.close()

    # Scan Print PDF & Screen PDF text + vector diagram spans + MuPDF stream warnings
    for pdf_lbl, ppath in (("PrintPDF", print_pdf_path), ("ScreenPDF", screen_pdf_path)):
        if os.path.exists(ppath):
            fitz.TOOLS.mupdf_warnings(reset=True)
            vdoc = fitz.open(ppath)
            v_hits, v_abacus = [], []
            for pno in range(len(vdoc)):
                vt = vdoc[pno].get_text("text")
                _scan_text_anomalies(vt, f"{pdf_lbl} p.{pno+1}", v_hits, v_abacus)
            vdoc.close()
            mw = fitz.TOOLS.mupdf_warnings(reset=True)
            if mw:
                errors.append(f"{pdf_lbl} emitted MuPDF font/stream warnings: {mw[:160]}")
            if v_hits:
                errors.append(f"{pdf_lbl} leaked symbols/codes ({len(v_hits)}): {v_hits[:6]}")
            if v_abacus:
                errors.append(f"{pdf_lbl} abacus references ({len(v_abacus)}): {v_abacus[:6]}")

    # ------------------------------------------------------------------
    # 2. Chapter-by-Chapter Extension Brief Quota & IB MYP Inquiry Audit
    # ------------------------------------------------------------------
    total_book_qs = 0
    total_book_vis = 0
    seen_stems = {}
    duplicate_questions = []
    chapter_stats = []
    book_kcs = set()
    book_gcs = set()

    for ch_no in sorted(H.CHAPTER_AST.keys()):
        blocks = H.CHAPTER_AST[ch_no]["blocks"]
        meta = H.CHAPTER_AST[ch_no]["meta"]

        # Problem 2: Official IB MYP Concept, Global Context Exploration & SOI Alignment Gate
        kc = meta.get("key_concept", "")
        rels = list(meta.get("related", []))
        gc = meta.get("global_context", "")
        lens = meta.get("lens", "")
        soi = str(meta.get("soi", "")).strip()
        fac_q = str(meta.get("factual", "")).strip()
        con_q = str(meta.get("conceptual", "")).strip()
        deb_q = str(meta.get("debatable", "")).strip()

        if kc not in OFFICIAL_MYP_KEY_CONCEPTS:
            errors.append(f"Ch{ch_no}: Non-official MYP Math Key Concept '{kc}'")
        else:
            book_kcs.add(kc)

        bad_rels = [r for r in rels if r not in OFFICIAL_MYP_RELATED_CONCEPTS]
        if bad_rels or not (2 <= len(rels) <= 3) or len(set(rels)) != len(rels):
            errors.append(f"Ch{ch_no}: Related Concepts {rels} must have 2-3 distinct official 2020 MYP Math terms (invalid: {bad_rels})")

        if gc not in OFFICIAL_MYP_GLOBAL_CONTEXTS:
            errors.append(f"Ch{ch_no}: Non-official Global Context '{gc}'")
        else:
            book_gcs.add(gc)
            if lens not in OFFICIAL_MYP_GLOBAL_CONTEXTS[gc]:
                errors.append(f"Ch{ch_no}: Exploration '{lens}' is not an official IB exploration for '{gc}'")

        # Single-sentence transferable SOI check + KC & RC weaving check
        sent_endings = re.findall(r"[.!?](?:\s|$)", soi)
        if "?" in soi or len(sent_endings) != 1 or not soi.endswith("."):
            errors.append(f"Ch{ch_no}: SOI must be exactly one declarative sentence ending with '.': {soi!r}")
        soi_low = soi.lower()
        kc_stems = _CONCEPT_STEMS.get(kc, (kc.lower()[:4],))
        if not any(st in soi_low for st in kc_stems):
            errors.append(f"Ch{ch_no}: SOI does not weave Key Concept '{kc}': {soi!r}")
        matched_rc = sum(1 for r in rels if any(st in soi_low for st in _CONCEPT_STEMS.get(r, (r.lower()[:5],))))
        if matched_rc < 2:
            errors.append(f"Ch{ch_no}: SOI weaves only {matched_rc}/{len(rels)} Related Concepts {rels}: {soi!r}")

        for qlbl, qval in (("Factual", fac_q), ("Conceptual", con_q), ("Debatable", deb_q)):
            if not qval.endswith("?") or "What definitions, representations, and laws govern" in qval:
                errors.append(f"Ch{ch_no}: {qlbl} inquiry question is boilerplate or missing '?': {qval!r}")

        # Verify section badges & body text connect to declared concepts and global context
        body_blob = []
        for blk in blocks:
            if blk["kind"] == "section":
                bad_sec_c = [
                    c for c in blk.get("rel", [])
                    if c not in OFFICIAL_MYP_KEY_CONCEPTS and c not in OFFICIAL_MYP_RELATED_CONCEPTS
                ]
                if bad_sec_c:
                    errors.append(f"Ch{ch_no} sec {blk['num']}: Non-official section concept badge(s) {bad_sec_c}")
            for tk in ("text", "title", "label_text"):
                if blk.get(tk):
                    body_blob.append(str(blk[tk]))
            if blk.get("items"):
                body_blob.extend(str(x) for x in blk["items"])
        joined_body = " ".join(body_blob).lower()
        if kc.lower() not in joined_body:
            errors.append(f"Ch{ch_no}: Chapter body never references Key Concept '{kc}'")
        if gc.lower() not in joined_body:
            errors.append(f"Ch{ch_no}: Chapter body never references Global Context '{gc}'")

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

        for qi in all_ch_qitems:
            st = _norm_stem(_qtext(qi))
            if len(st) >= 24:
                if st in seen_stems:
                    duplicate_questions.append((seen_stems[st], f"Ch{ch_no}", _qtext(qi)[:70]))
                else:
                    seen_stems[st] = f"Ch{ch_no}"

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

    if book_kcs != OFFICIAL_MYP_KEY_CONCEPTS:
        errors.append(f"Book MYP {level} missing one or more official Key Concepts: present={sorted(book_kcs)}")
    if len(book_gcs) < 6:
        errors.append(f"Book MYP {level} uses only {len(book_gcs)}/6 Global Contexts: present={sorted(book_gcs)}")

    # ------------------------------------------------------------------
    # 3. End-of-book sections check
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
    # 4. Full DOCX + ALL Per-Chapter DOCX text & XML scan for '#' / leaked symbols & abacus
    # ------------------------------------------------------------------
    wdoc = docx.Document(docx_path)
    docx_paras = len(wdoc.paragraphs)
    docx_tables = len(wdoc.tables)
    docx_stray_hits = []
    docx_abacus_hits = []

    for pi, para in enumerate(wdoc.paragraphs):
        _scan_text_anomalies(para.text, f"DOCX para {pi}", docx_stray_hits, docx_abacus_hits)
    for ti, tbl in enumerate(wdoc.tables):
        for ri, row in enumerate(tbl.rows):
            for ci, cell in enumerate(row.cells):
                _scan_text_anomalies(cell.text, f"DOCX tbl {ti}({ri},{ci})", docx_stray_hits, docx_abacus_hits)

    # Also scan raw XML stripped text of main .docx + every per-chapter .docx (headers, footers, document)
    all_docx_paths = [("FullDOCX", docx_path)] + [
        (fn, os.path.join(chapters_dir, fn)) for fn in ch_docx_files
    ]
    for dlbl, dpath in all_docx_paths:
        with zipfile.ZipFile(dpath) as zf:
            for xname in zf.namelist():
                if xname.startswith("word/") and xname.endswith(".xml"):
                    raw_xml = zf.read(xname).decode("utf-8", errors="replace")
                    if "&amp;#" in raw_xml:
                        docx_stray_hits.append((f"{dlbl}:{xname}", "double_escaped_entity", "&amp;#", "&amp;#"))
                    vis_txt = re.sub(r"<[^>]+>", "", raw_xml)
                    vis_txt = (vis_txt.replace("&amp;", "&").replace("&lt;", "<")
                               .replace("&gt;", ">").replace("&quot;", '"').replace("&apos;", "'"))
                    _scan_text_anomalies(vis_txt, f"{dlbl}:{xname}", docx_stray_hits, docx_abacus_hits)

    if docx_stray_hits:
        errors.append(f"DOCX leaked symbols/codes ({len(docx_stray_hits)}): {docx_stray_hits[:8]}")
    if docx_abacus_hits:
        errors.append(f"DOCX abacus references detected ({len(docx_abacus_hits)}): {docx_abacus_hits[:8]}")

    report = {
        "level": level,
        "pages": npages,
        "min_pages": min_pages,
        "chapters": len(chapter_stats),
        "total_questions": total_book_qs,
        "visual_questions": total_book_vis,
        "visual_pct": round(overall_vis_pct, 1),
        "print_pdf_mb": round(print_pdf_mb, 2),
        "screen_pdf_mb": round(screen_pdf_mb, 2),
        "docx_mb": round(docx_mb, 2),
        "docx_xml_mb": round(docx_xml_mb, 2),
        "chapter_docx_count": len(ch_docx_files),
        "pdf_bookmarks": len(pdf_toc),
        "clickable_toc_links": total_toc_links,
        "docx_paragraphs": docx_paras,
        "docx_tables": docx_tables,
        "chapter_stats": chapter_stats,
        "errors": errors,
        "warnings": warnings,
        "passed": len(errors) == 0,
    }
    return report
