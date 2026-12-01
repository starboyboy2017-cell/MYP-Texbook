"""Declarative 10-Stage Flagship Chapter Assembler & Verified Solution Formatter."""
from bookkit import spec as bk_spec
import helpers as H
import diagrams as D
from myp_inquiry_data import WHY_IT_WORKS_PROOFS


def _split_title_lines(title, max_chars=32):
    words = title.split()
    lines, cur = [], []
    for w in words:
        if cur and len(" ".join(cur + [w])) > max_chars and len(lines) < 2:
            lines.append(" ".join(cur))
            cur = [w]
        else:
            cur.append(w)
    if cur:
        lines.append(" ".join(cur))
    return lines


_CONCEPT_MAP = {
    "Justification": "Validity",
    "Measurement": "Quantity",
    "Movement": "Space",
    "Balance": "Equivalence",
    "Pattern": "Patterns",
    "Model": "Models",
    "System": "Systems",
}


def _clean_rel_badges(lst, fallback):
    raw = [_CONCEPT_MAP.get(x, x) for x in (lst or fallback)]
    out = []
    for r in raw:
        if r and r not in out:
            out.append(r)
    return out[:3]


def _normalize_spec(s):
    """Support both nested MYP1 SPEC ('meta' key) and streamlined MYP2-5 flat SPEC ('num' key)."""
    if "meta" in s:
        s2 = dict(s)
        m2 = dict(s2["meta"])
        m2["related"] = _clean_rel_badges(m2.get("related") or m2.get("related_concepts", []), ["Equivalence", "Representation"])
        if m2.get("exploration") and not m2.get("lens"):
            m2["lens"] = m2["exploration"]
        s2["meta"] = m2
        s2["sections"] = [
            {**sec, "rel": _clean_rel_badges(sec.get("rel"), m2["related"][:2])}
            for sec in s2.get("sections", [])
        ]
        clink = s2.get("concept_link") or m2.get("concept_link")
        glink = s2.get("gc_link") or m2.get("gc_link")
        if clink and "explore" in s2:
            exp2 = dict(s2["explore"])
            if "*Concept link:*" not in exp2.get("discovery", ""):
                exp2["discovery"] = f"{exp2['discovery']}  *Concept link:* {clink}"
            s2["explore"] = exp2
        if glink and "applications" in s2:
            ap2 = dict(s2["applications"])
            if "*Global context link:*" not in ap2.get("intro", ""):
                ap2["intro"] = f"{ap2['intro']}  *Global context link:* {glink}"
            slinks = list(ap2.get("subject_links", []))
            gc_tag = f"**Global Context \u2014 {m2['global_context']} ({m2.get('lens', '')}):** {m2['soi']}"
            if not any("Global Context" in x for x in slinks):
                slinks.append(gc_tag)
            ap2["subject_links"] = slinks
            s2["applications"] = ap2
        if "atl_service" in s2:
            at2 = dict(s2["atl_service"])
            kc_nm = m2["key_concept"]
            rc_nms = ", ".join(m2["related"])
            if kc_nm.lower() not in at2.get("atl_text", "").lower():
                at2["atl_text"] = f"{at2['atl_text']} *(Supporting **{kc_nm}** through {rc_nms}.)*"
            s2["atl_service"] = at2
        lvl_no = getattr(bk_spec, "BOOK_LEVEL", 1)
        ch_id = m2["chapter_no"]
        if not any(sec.get("why_it_works") for sec in s2["sections"]) and (lvl_no, ch_id) in WHY_IT_WORKS_PROOFS:
            wt, wb = WHY_IT_WORKS_PROOFS[(lvl_no, ch_id)]
            s2["sections"][0] = {**s2["sections"][0], "why_it_works": (wt, f"{wb} *(Concept focus: **{m2['key_concept']}** \u00b7 {', '.join(m2['related'][:2])}.)*")}
        else:
            upd_secs = []
            for sec in s2["sections"]:
                if sec.get("why_it_works"):
                    wy = list(sec["why_it_works"])
                    if "Concept focus:" not in wy[1]:
                        wy[1] = f"{wy[1]} *(Concept focus: **{m2['key_concept']}** \u00b7 {', '.join(m2['related'][:2])}.)*"
                    sec = {**sec, "why_it_works": tuple(wy)}
                upd_secs.append(sec)
            s2["sections"] = upd_secs
        if "close" in s2:
            cl2 = dict(s2["close"])
            rfs = list(cl2.get("reflections", []))
            if not any("statement of inquiry" in r.lower() for r in rfs):
                rfs.append(
                    f"**Statement of Inquiry:** Looking back at **{m2['key_concept']}**, **{', '.join(m2['related'])}**, and **{m2['global_context']}** (*{m2.get('lens', '')}*), explain one concrete problem from this chapter that illustrates our Statement of Inquiry."
                )
            cl2["reflections"] = rfs
            s2["close"] = cl2
        return s2
    ch = s["num"]
    ach = s.get("authored_num", ch)   # authored (content) number, for prose references
    branch = s["branch"]
    title = s["title"]
    rc_raw = s.get("related_concepts", "Equivalence, Representation")
    rel_list = list(rc_raw) if isinstance(rc_raw, (list, tuple)) else [x.strip() for x in rc_raw.split(",")]
    opener_fn = s.get("opener_art") or D.select_topic_opener(title, branch, ch)
    refs = s.get("reflections", [])

    def _pick_ref(prefix, idx_fallback, default_q):
        for r in refs:
            if r.lower().startswith(prefix.lower()):
                return r.split(":", 1)[1].strip()
        if len(refs) > idx_fallback:
            val = refs[idx_fallback]
            for pfx in ("factual:", "conceptual:", "debatable:", "look ahead:"):
                if val.lower().startswith(pfx):
                    val = val.split(":", 1)[1].strip()
            return val
        return default_q

    short_lens = (s.get("exploration") or s.get("lens") or s.get("unit_title", branch)).strip()
    if "(" in short_lens and ")" in short_lens and len(short_lens) > 52:
        short_lens = short_lens.split("(", 1)[0].strip()

    rel_list = _clean_rel_badges(rel_list, ["Equivalence", "Representation"])

    meta = {
        "chapter_no": ch,
        "branch": branch,
        "kicker": s.get("kicker", f"Branch \u00b7 {branch}"),
        "title": title,
        "title_lines": s.get("title_lines") or _split_title_lines(title),
        "lead": s.get("intro", ""),
        "soi": s["soi"],
        "key_concept": s["key_concept"],
        "related": rel_list,
        "global_context": s["global_context"],
        "lens": short_lens,
        "factual": s.get("factual") or f"What definitions, representations, and laws govern {title.lower()}?",
        "conceptual": s.get("conceptual") or _pick_ref("conceptual:", 0, f"Why do structural invariants hold across {title.lower()}?"),
        "debatable": s.get("debatable") or _pick_ref("debatable:", 1, "When is an exact symbolic model preferable to a numerical approximation in real-world decisions?"),
        "objectives": s["objectives"],
        "opener_art": opener_fn,
        "art_caption": s.get("art_caption") or f"Visual structure and geometric/algebraic representations for Chapter {ach}: {title}.",
    }

    bys = {
        "prereq_ref": s.get("prior", "Prior MYP Foundations"),
        "intro": f"Activate your fluency from {s.get('prior', 'earlier chapters')} with these diagnostic warm-up checks before diving into {title}.",
        "diag_fn": s.get("warmup_diag"),
        "diag_h": s.get("warmup_diag_h", 60),
        "diag_caption": f"Diagnostic representation for Chapter {ach}.",
    }

    exp_in = s["explore"]
    raw_disc = exp_in.get("discovery") or exp_in.get("conjecture", "")
    clink = s.get("concept_link", "")
    if clink and "*Concept link:*" not in raw_disc:
        raw_disc = f"{raw_disc}  *Concept link:* {clink}"
    explore = {
        "title": exp_in["title"],
        "scenario": exp_in.get("scenario") or exp_in.get("intro", ""),
        "steps": exp_in["steps"],
        "discovery": raw_disc,
        "diag_fn": exp_in.get("diag_fn"),
        "diag_h": exp_in.get("diag_h", 68),
        "diag_caption": exp_in.get("diag_caption"),
        "diag_kwargs": exp_in.get("diag_kwargs"),
    }

    raw_secs = [dict(sec) for sec in s["sections"]]
    top_wes = list(s.get("worked_examples", []))
    # Distribute top_wes evenly across any number of sections while using 100% of top_wes
    n_s, n_w = len(raw_secs), len(top_wes)
    if n_s > 0 and n_w > 0:
        base_q, rem = divmod(n_w, n_s)
        # Put extra worked examples in the later (harder) sections
        counts = [base_q + (1 if idx >= n_s - rem else 0) for idx in range(n_s)]
    else:
        counts = None
    norm_secs = []
    we_cursor = 0
    for idx, sec in enumerate(raw_secs):
        ns = {
            "num": sec["num"],
            "title": sec["title"],
            "crit": sec.get("crit", "A, C"),
            "rel": _clean_rel_badges(sec.get("rel"), rel_list[:2]),
            "paragraphs": sec.get("paragraphs", []),
        }
        if sec.get("key_terms"):
            kt = sec["key_terms"]
            ns["key_idea"] = ("Key Terminology & Definitions", [f"**{k}:** {v}" for k, v in kt])
        if sec.get("definition"):
            ns["definition"] = sec["definition"]
        if sec.get("key_idea"):
            ns["key_idea"] = sec["key_idea"]
        if sec.get("diagram"):
            dg = sec["diagram"]
            ns["diagram"] = {
                "fn": dg["fn"],
                "h": dg.get("h", 64),
                "caption": dg.get("caption") or dg.get("cap", ""),
                "kwargs": dg.get("kwargs"),
            }
        if sec.get("table"):
            ns["table"] = sec["table"]
        if sec.get("why_it_works"):
            ns["why_it_works"] = sec["why_it_works"]
        elif sec.get("why_title") and sec.get("why_body"):
            ns["why_it_works"] = (sec["why_title"], sec["why_body"])
        if sec.get("did_you_know"):
            ns["did_you_know"] = sec["did_you_know"]

        if "worked_examples" in sec:
            ns["worked_examples"] = sec["worked_examples"]
        elif top_wes:
            take = counts[idx] if counts else (len(top_wes) - we_cursor if idx == len(raw_secs) - 1 else max(1, len(top_wes) // len(raw_secs)))
            ns["worked_examples"] = top_wes[we_cursor: we_cursor + take]
            we_cursor += take
        else:
            ns["worked_examples"] = []
        norm_secs.append(ns)

    lvl_no = getattr(bk_spec, "BOOK_LEVEL", 1)
    if not any(sec.get("why_it_works") for sec in norm_secs) and (lvl_no, ch) in WHY_IT_WORKS_PROOFS:
        wt, wb = WHY_IT_WORKS_PROOFS[(lvl_no, ch)]
        norm_secs[0]["why_it_works"] = (wt, f"{wb} *(Concept focus: **{meta['key_concept']}** \u00b7 {', '.join(rel_list[:2])}.)*")
    else:
        for sec in norm_secs:
            if sec.get("why_it_works"):
                wy = list(sec["why_it_works"])
                if "Concept focus:" not in wy[1]:
                    wy[1] = f"{wy[1]} *(Concept focus: **{meta['key_concept']}** \u00b7 {', '.join(rel_list[:2])}.)*"
                sec["why_it_works"] = tuple(wy)

    cs = s.get("challenge_spotlight")
    if isinstance(cs, dict):
        cs_tuple = (
            cs["title"],
            f"{cs['problem']}\n*Strategy Hint:* {cs.get('hint', '')}\n**Solution Outline:** {cs.get('solution_outline', '')}",
        )
    else:
        cs_tuple = cs

    mps = []
    for mp in s.get("mispractice") or s.get("mispractices", []):
        w = mp["work"]
        if isinstance(w, (list, tuple)):
            w_val = list(w)
            prompts = mp.get("prompts")
        else:
            w_val = str(w)
            hint = mp.get("prompt")
            prompts = mp.get("prompts") or (
                [
                    f"*Diagnostic focus:* {hint}",
                    "Explain clearly *why* the flawed step is mathematically invalid.",
                    "Write out a complete, accurate solution.",
                ] if hint else None
            )
        mps.append({"title": mp["title"], "work": w_val, "prompts": prompts, "fix": mp["fix"]})

    idu = s.get("idu", ("Sciences & Design", f"Interdisciplinary modelling applying {title}."))
    glink = s.get("gc_link", "")
    base_app_intro = s.get(
        "applications_intro",
        f"Authentic interdisciplinary problems showing how **{meta['key_concept']}** ({', '.join(rel_list)}) guides real-world modelling in {title.lower()}.",
    )
    if glink and "*Global context link:*" not in base_app_intro:
        base_app_intro = f"{base_app_intro}  *Global context link:* {glink}"
    apps = {
        "title": s.get("applications_title", f"Real-World Modelling in {title}"),
        "intro": base_app_intro,
        "subject_links": [
            f"**Interdisciplinary Unit \u2014 {idu[0]}:** {idu[1]}",
            f"**Global Context \u2014 {s['global_context']} ({short_lens}):** {s['soi']}",
        ],
    }

    raw_atl = s.get("atl_focus", "Thinking & Communication Skills")
    short_atl = raw_atl.split("(")[0].strip().rstrip("&").strip()
    atl_service = {
        "atl_category": short_atl,
        "atl_title": f"Mastering {short_atl}",
        "atl_text": (
            f"Focus on {raw_atl} to connect **{meta['key_concept']}** with **{', '.join(rel_list)}**: "
            f"verify every calculation using an independent reasonableness, dimensional, or inverse-substitution check."
        ),
        "service_title": "Service as Action & Community Engagement",
        "service_text": s.get("service", f"Apply {title.lower()} within {s['global_context'].lower()} to design an evidence-based community improvement project."),
    }

    clean_refs = [r for r in refs if not r.strip().lower().startswith("next in chapter")]
    next_nt = s.get("next_note") or next(
        (r for r in reversed(refs) if r.strip().lower().startswith("next in chapter")),
        refs[-1] if refs else f"Continue building your MYP mathematical toolkit in Chapter {ach + 1}.",
    )
    if not any("statement of inquiry" in r.lower() or meta["key_concept"].lower() in r.lower() for r in clean_refs):
        clean_refs.append(
            f"**Statement of Inquiry Reflection:** Looking back at **{meta['key_concept']}**, **{', '.join(rel_list)}**, and **{s['global_context']}** (*{short_lens}*), explain one concrete problem from this chapter that illustrates our Statement of Inquiry."
        )

    close = {
        "summary": s["summary"],
        "glossary": [[k, v] for k, v in s["glossary"]],
        "reflections": clean_refs,
        "next_note": next_nt,
    }

    # Ensure every chapter's 1-8 rubrics weave its official Key Concept, Related Concepts & Global Context
    rub_topic = s.get("rubric_topic") or title
    aligned_rubrics = default_rubrics(rub_topic, meta=meta)

    return {
        "topic_short": title.lower(),
        "unit_test_min": s.get("unit_test_min", 40),
        "meta": meta,
        "before_you_start": bys,
        "explore": explore,
        "sections": norm_secs,
        "challenge_spotlight": cs_tuple,
        "mispractice": mps,
        "applications": apps,
        "atl_service": atl_service,
        "rubrics": aligned_rubrics,
        "close": close,
    }


def default_rubrics(*args, meta=None):
    """Student-friendly 1-8 IB MYP rubrics tailored to the chapter topic, concepts & global context."""
    raw_topic = next(
        (str(a).strip() for a in args if isinstance(a, str) and not str(a).strip().isdigit()),
        "mathematical",
    )
    topic_label = " ".join(
        w if (any(c.isupper() for c in w[1:]) or (w.isupper() and len(w) >= 2) or any(c.isdigit() for c in w)) else w.lower()
        for w in raw_topic.split()
    )
    kc = (meta or {}).get("key_concept", "Form")
    rels = (meta or {}).get("related", ["Patterns", "Generalization"])
    gc = (meta or {}).get("global_context", "Scientific and technical innovation")
    lens = (meta or {}).get("lens", "")
    rc_txt = " and ".join(r.lower() for r in rels[:2])
    gc_txt = f"{gc.lower()} ({lens})" if lens else gc.lower()
    crit_a = [
        ["1\u20132", f"Selects basic {topic_label} procedures in simple familiar problems and carries them out with occasional arithmetic slips."],
        ["3\u20134", f"Selects appropriate {topic_label} strategies in more complex familiar situations and solves them mostly accurately."],
        ["5\u20136", f"Selects and applies {topic_label} methods accurately across challenging familiar problems, simplifying answers fully."],
        ["7\u20138", f"Selects and adapts {topic_label} concepts ({kc.lower()}, {rc_txt}) fluently across familiar and unfamiliar multi-step contexts with complete accuracy."],
    ]
    crit_b = [
        ["1\u20132", f"Calculates initial {topic_label} cases and makes simple predictions from observed numerical or geometric examples."],
        ["3\u20134", f"Organises systematic tables of {topic_label} cases and describes a clear verbal pattern linking consecutive or indexed terms."],
        ["5\u20136", f"States a general algebraic rule connecting {kc.lower()} and {rc_txt}, and verifies that the rule holds on new {topic_label} test cases."],
        ["7\u20138", f"Describes, generalises, verifies, and proves or justifies why the general {topic_label} rule holds for every valid case, illuminating {kc.lower()} and {rc_txt}."],
    ]
    crit_c = [
        ["1\u20132", f"Uses limited {topic_label} notation and presents partial working that is sometimes hard to follow."],
        ["3\u20134", f"Uses mostly accurate {topic_label} symbols, units, and diagrams, showing recognizable lines of reasoning."],
        ["5\u20136", f"Uses consistently accurate {topic_label} notation, moves smoothly between representations (tables, diagrams, algebra), and writes clear logical steps."],
        ["7\u20138", f"Communicates complete, concise, and rigorous {topic_label} arguments using precise terminology, seamlessly linking multiple representations."],
    ]
    crit_d = [
        ["1\u20132", f"Identifies a few relevant real-world quantities and attempts a basic {topic_label} calculation."],
        ["3\u20134", f"Selects an adequate {topic_label} mathematical model, computes a solution, and states whether the answer seems sensible."],
        ["5\u20136", f"Constructs and solves an effective {topic_label} model within {gc.lower()}, states a sensible degree of accuracy, and interprets the answer in context."],
        ["7\u20138", f"Identifies key variables and assumptions, solves the {topic_label} model accurately, justifies precision, and critically evaluates model validity across {gc_txt}."],
    ]
    return crit_a, crit_b, crit_c, crit_d


def _fmt_short_block(items):
    """Compact numbered answer list: **1.** ans1   **2.** ans2 ..."""
    parts = []
    for idx, (_qd, short_a, _full_s) in enumerate(items, start=1):
        parts.append(f"**{idx}.** {short_a}")
    return "   \u00b7   ".join(parts)


def _fmt_full_block(items, prefix="Q"):
    """Full step-by-step worked solutions for Challenge, Criteria A-D, Unit Test & Mock Exam."""
    lines = []
    for idx, (_qd, short_a, full_s) in enumerate(items, start=1):
        sol = full_s if full_s else short_a
        lines.append(f"**{prefix}{idx}:** {sol}  \u21d2  **Answer:** {short_a}")
    return "\n".join(lines)


def assemble_chapter(bk, spec_dict, qpack):
    """
    Render a complete 10-Stage Flagship Chapter into `bk` and return `(ANSWERS, GLOSSARY)`.
    `spec_dict` holds chapter metadata, rich prose sections, worked examples, mispractice,
    ATL/Service, summary, glossary, and reflections.
    `qpack` holds computationally verified `(q_dict, short_ans, full_worked_sol)` tuples for every exercise set!
    """
    spec_dict = _normalize_spec(spec_dict)
    meta = spec_dict["meta"]
    ch = meta["chapter_no"]
    p = H.chapter_opening_spread(bk, meta)

    # Stage 02: Before You Start
    bys = spec_dict["before_you_start"]
    H.before_you_start(
        p,
        bys["prereq_ref"],
        bys["intro"],
        [it[0] for it in qpack["warmup"]],
        diag_fn=bys.get("diag_fn"),
        diag_h=bys.get("diag_h", 60),
        diag_caption=bys.get("diag_caption"),
    )

    # Stage 03: Explore
    exp = spec_dict["explore"]
    H.explore_activity(
        p,
        exp["title"],
        exp["scenario"],
        exp["steps"],
        exp["discovery"],
        diag_fn=exp.get("diag_fn"),
        diag_h=exp.get("diag_h", 72),
        diag_caption=exp.get("diag_caption"),
        diag_kwargs=exp.get("diag_kwargs"),
    )

    # Stage 04: Learn (Conceptual Sections + 6+ Graded Worked Examples + Try It Yourself sets)
    H.begin_learn(p)
    we_idx = 0
    for sec in spec_dict["sections"]:
        sec_num = str(sec["num"])
        if "." in sec_num:
            tail = sec_num.split(".", 1)[1]
            sec_num = f"{ch}.{tail}"
        H.section(p, sec_num, sec["title"], sec.get("crit", "A, C"), sec.get("rel", meta.get("related", [])[:2]))
        for para in sec.get("paragraphs", []):
            H.body(p, para)
        if sec.get("definition"):
            d_title, d_text = sec["definition"]
            H.definition(p, d_title, d_text)
        if sec.get("key_idea"):
            ki = sec["key_idea"]
            if isinstance(ki[1], list):
                H.key_idea(p, ki[0], items=ki[1])
            else:
                H.key_idea(p, ki[0], text=ki[1])
        if sec.get("diagram"):
            dg = sec["diagram"]
            H.diag(p, dg.get("h", 68), dg["fn"], dg.get("caption"), kwargs=dg.get("kwargs"))
        if sec.get("table"):
            tb = sec["table"]
            H.table(p, tb["head"], tb["rows"], widths=tb.get("widths"), caption=tb.get("caption"))
        if sec.get("why_it_works"):
            wy = sec["why_it_works"]
            H.why_it_works(p, wy[0], wy[1], diag_fn=wy[2] if len(wy) > 2 else None,
                           diag_h=68, diag_caption=wy[3] if len(wy) > 3 else None,
                           diag_kwargs=wy[4] if len(wy) > 4 else None)
        if sec.get("did_you_know"):
            dyk = sec["did_you_know"]
            H.did_you_know(p, dyk[0], dyk[1])

        for we_item in sec.get("worked_examples", []):
            we_idx += 1
            ref = f"{ch}.{we_idx}"
            try_items = (qpack["try_sets"][we_idx - 1]
                         if we_idx - 1 < len(qpack.get("try_sets", [])) else qpack["try_sets"][0])
            H.we(
                p,
                ref,
                we_item["title"],
                we_item["problem"],
                we_item["steps"],
                answer=we_item.get("answer"),
                check=we_item.get("check"),
                diag_fn=we_item.get("diag_fn"),
                diag_h=we_item.get("diag_h", 60),
                diag_kwargs=we_item.get("diag_kwargs"),
                try_qs=[it[0] for it in try_items],
            )

    # Stage 05: Graded Practice (Core >=25, Developing >=20, Challenge >=15, Mixed >=20)
    H.practice_section(
        p,
        str(ch),
        [it[0] for it in qpack["core"]],
        [it[0] for it in qpack["developing"]],
        [it[0] for it in qpack["challenge"]],
        mixed_qs=[it[0] for it in qpack["mixed"]],
        challenge_spotlight=spec_dict.get("challenge_spotlight"),
    )

    # Stage 06: Spot the Mistake (8 items)
    H.mispractice_section(p, spec_dict["mispractice"])

    # Stage 07: Problem Solving & Real-World Applications (10+ items) + Interdisciplinary Links
    apps = spec_dict["applications"]
    H.applications_section(
        p,
        apps["title"],
        apps["intro"],
        [it[0] for it in qpack["applications"]],
        apps["subject_links"],
        diag_fn=apps.get("diag_fn"),
        diag_h=apps.get("diag_h", 68),
        diag_caption=apps.get("diag_caption"),
        diag_kwargs=apps.get("diag_kwargs"),
    )

    # Stage 08: ATL Skills & Service as Action / Community Engagement
    atl = spec_dict["atl_service"]
    H.atl_and_service_section(
        p,
        atl["atl_category"],
        atl["atl_title"],
        atl["atl_text"],
        atl["service_title"],
        atl["service_text"],
    )

    # Stage 09: Dedicated Criteria A-D Exercise Sets (+ 1-8 rubrics), eAssessment (8-10) & Unit Test (~20 marks)
    ra, rb, rc, rd = spec_dict.get("rubrics") or default_rubrics(spec_dict.get("topic_short", meta["title"].lower()), meta=meta)
    H.criteria_sets_section(
        p,
        str(ch),
        [it[0] for it in qpack["crit_a"]],
        ra,
        [it[0] for it in qpack["crit_b"]],
        rb,
        [it[0] for it in qpack["crit_c"]],
        rc,
        [it[0] for it in qpack["crit_d"]],
        rd,
    )
    H.exam_style_section(p, str(ch), [it[0] for it in qpack["exam"]])
    ut_marks = sum(it[0].get("marks") or 2 for it in qpack["unit_test"])
    H.unit_test_section(p, str(ch), ut_marks, spec_dict.get("unit_test_min", 40), [it[0] for it in qpack["unit_test"]])

    # Stage 10: Summary, Glossary, Reflection & 10-question Spiral Review
    cls = spec_dict["close"]
    H.chapter_close_section(
        p,
        cls["summary"],
        cls["glossary"],
        cls["reflections"],
        cls["next_note"],
        spiral_qs=[it[0] for it in qpack["spiral"]],
    )


def build_answers_table(spec_dict, qpack):
    """Build complete verified ANSWERS rows including full worked solutions for Challenge, Criteria A-D & Unit Test."""
    is_flat = "meta" not in spec_dict
    spec_dict = _normalize_spec(spec_dict)
    ch = spec_dict["meta"]["chapter_no"]
    rows = [
        [f"Warm-Up {ch}.0", _fmt_short_block(qpack["warmup"])],
    ]
    for idx, tset in enumerate(qpack["try_sets"], start=1):
        rows.append([f"Try It {ch}.{idx}", _fmt_short_block(tset)])
    rows.append([f"Core {ch}", _fmt_short_block(qpack["core"])])
    rows.append([f"Developing {ch}", _fmt_short_block(qpack["developing"])])
    rows.append([f"Challenge {ch} (Full Worked Solutions)", _fmt_full_block(qpack["challenge"], prefix="C")])
    rows.append([f"Mixed Practice {ch}", _fmt_short_block(qpack["mixed"])])

    spot_parts = []
    for idx, mp in enumerate(spec_dict["mispractice"], start=1):
        spot_parts.append(f"**{ch}.{idx}:** {mp['fix']}")
    rows.append([f"Spot the Mistake {ch}", "\n".join(spot_parts)])

    rows.append([f"Applications {ch}", _fmt_short_block(qpack["applications"])])
    rows.append([f"Criterion A Set {ch} (Worked Solutions)", _fmt_full_block(qpack["crit_a"], prefix="A")])
    rows.append([f"Criterion B Investigations {ch} (Worked Solutions)", _fmt_full_block(qpack["crit_b"], prefix="B")])
    rows.append([f"Criterion C Set {ch} (Worked Solutions)", _fmt_full_block(qpack["crit_c"], prefix="C")])
    rows.append([f"Criterion D Tasks {ch} (Worked Solutions)", _fmt_full_block(qpack["crit_d"], prefix="D")])
    rows.append([f"eAssessment {ch}", _fmt_short_block(qpack["exam"])])
    rows.append([f"Unit Test {ch} (Mark Scheme)", _fmt_full_block(qpack["unit_test"], prefix="T")])
    rows.append([f"Spiral Review {ch}", _fmt_short_block(qpack["spiral"])])
    if is_flat:
        return rows, spec_dict["close"]["glossary"]
    return rows
