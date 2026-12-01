"""Shared Flagship Authoring DSL (10 Stages + Expanded Quotas + AST Recording for QA & DOCX)."""
from bookkit import spec
from bookkit.blocks import (SectionHead, H3, H4, Lead, Body, ListBlock, Panel,
                            WorkedExample, PracticeTier, MispracticeCard,
                            Diagram, DataTable, Stage)
from bookkit.flow import Pager, Spacer

FIGN = [0]
TABN = [0]
REG = None
CHNUM = [0]
CHBRANCH = ["Number"]
CHMETA = [{}]
_CURRENT_BOOK = [None]

CHAPTER_AST = {}
EXTRAS_AST = {}


def _dedup_concepts(items, limit=3):
    out = []
    for it in items:
        if it and it not in out:
            out.append(it)
        if len(out) >= limit:
            break
    return out


def start_chapter(bk, meta):
    ch = meta["chapter_no"]
    CHNUM[0] = ch
    CHBRANCH[0] = meta["branch"]
    CHMETA[0] = meta
    FIGN[0] = 0
    TABN[0] = 0
    bk.branch_name = meta["branch"]
    unit = getattr(bk, "current_unit", None)
    if unit:
        bk.part_label = f"Unit {unit['number']} \u00b7 {unit['title']}"
    else:
        bk.part_label = f"Branch \u00b7 {meta['branch']}"
    bk.chapter_label = f"Chapter {ch} \u00b7 {meta['title']}"
    meta["unit_label"] = f"Unit {unit['number']}" if unit else ""
    meta["unit_title"] = unit["title"] if unit else ""
    CHAPTER_AST[ch] = {"meta": meta, "blocks": []}


def _rec(kind, **data):
    ch = CHNUM[0]
    if ch in CHAPTER_AST:
        CHAPTER_AST[ch]["blocks"].append({"kind": kind, **data})


def set_registry(r, bk):
    global REG
    REG = r
    _CURRENT_BOOK[0] = bk


def reg(kind, title):
    if REG is not None and _CURRENT_BOOK[0] is not None:
        REG.record(kind, CHNUM[0], title, _CURRENT_BOOK[0].page_label, CHBRANCH[0])


def _next_fig():
    FIGN[0] += 1
    return f"Figure {CHNUM[0]}.{FIGN[0]}"


def _next_tab():
    TABN[0] += 1
    return f"Table {CHNUM[0]}.{TABN[0]}"


def q(text, diag_fn=None, diag_h=62, diag_w=None, diag_args=(), diag_kwargs=None,
      table_data=None, table_widths=None, marks=None):
    return {
        "q": text,
        "diag_fn": diag_fn,
        "diag_h": diag_h,
        "diag_w": diag_w,
        "diag_args": diag_args,
        "diag_kwargs": diag_kwargs or {},
        "table_data": table_data,
        "table_widths": table_widths,
        "marks": marks,
    }


def chapter_opening_spread(bk, meta):
    from bookkit import plates
    start_chapter(bk, meta)
    bk.new_page("none")
    plates.chapter_opener(bk.c, meta)
    reg("chapter", meta["title"])

    bk.new_page("wide")
    p = Pager(bk, default_wide=True)
    p.add(Stage("01", "OPENING INQUIRY & LEARNING OBJECTIVES",
                "Frame the big conceptual questions and learning goals before beginning the prerequisite check.",
                branch=CHBRANCH[0], space_before=2))
    iq_items = [
        f"**Factual:** {meta['factual']}",
        f"**Conceptual:** {meta['conceptual']}",
        f"**Debatable:** {meta['debatable']}",
    ]
    p.add(Panel("keyidea", title="Inquiry Questions", items=iq_items,
                label_text="INQUIRY QUESTIONS \u00b7 FACTUAL \u00b7 CONCEPTUAL \u00b7 DEBATABLE",
                space_before=5))
    _rec("inquiry_questions", items=iq_items)

    p.add(Panel("definition", title="Learning Objectives \u2014 By the end of this chapter you will be able to:",
                items=meta["objectives"], ordered=True,
                label_text="LEARNING OBJECTIVES", space_before=5))
    _rec("objectives", items=meta["objectives"])
    return p


def before_you_start(p, prereq_ref, intro_text, questions, diag_fn=None, diag_h=62, diag_caption=None):
    p.add(Stage("02", "BEFORE YOU START",
                f"Prerequisite diagnostic \u00b7 {prereq_ref}", branch=CHBRANCH[0]))
    _rec("stage", num="02", name="BEFORE YOU START")
    body(p, intro_text)
    if diag_fn is not None:
        diag(p, diag_h, diag_fn, diag_caption)
    p.add(PracticeTier("Core", f"{CHNUM[0]}.0", questions, space_before=5,
                       custom_title="DIAGNOSTIC WARM-UP", custom_sub=prereq_ref))
    _rec("before_you_start", prereq_ref=prereq_ref, intro=intro_text, questions=questions)


def explore_activity(p, title, scenario, steps, discovery_summary, diag_fn=None, diag_h=74,
                     diag_caption=None, diag_kwargs=None):
    p.add(Stage("03", "EXPLORE \u00b7 DISCOVER BEFORE NAMING",
                "Investigate a concrete pattern or model before meeting formal definitions.",
                branch=CHBRANCH[0]))
    _rec("stage", num="03", name="EXPLORE \u00b7 DISCOVER BEFORE NAMING")
    h3(p, title)
    body(p, scenario)
    if diag_fn is not None:
        diag(p, diag_h, diag_fn, diag_caption, kwargs=diag_kwargs)
    lst(p, steps, ordered=True)
    panel(p, "keyidea", title="What your exploration reveals", text=discovery_summary)


def begin_learn(p):
    p.add(Stage("04", "LEARN \u00b7 CONCEPTS, DEMONSTRATIONS & WORKED EXAMPLES",
                "Step-by-step explanations, visual proofs, graded Worked Examples and 'Try it yourself' drills.",
                branch=CHBRANCH[0]))
    _rec("stage", num="04", name="LEARN \u00b7 CONCEPTS, DEMONSTRATIONS & WORKED EXAMPLES")


def section(p, num, title, crit=None, rel=None):
    p.add(SectionHead(num, title, crit, rel, branch=CHBRANCH[0]))
    reg("section", f"{num}  {title}")
    _rec("section", num=num, title=title, crit=crit, rel=rel or [])


def h3(p, text):
    p.add(H3(text, colour=spec.BRANCHES[CHBRANCH[0]]["dark"]))
    _rec("h3", text=text)


def h4(p, text):
    p.add(H4(text))
    _rec("h4", text=text)


def lead(p, text):
    p.add(Lead(text))
    _rec("lead", text=text)


def body(p, text, space=2):
    p.add(Body(text, space_before=space))
    _rec("body", text=text)


def lst(p, items, ordered=False, space=3):
    p.add(ListBlock(items, ordered=ordered, space_before=space,
                    marker_colour=spec.BRANCHES[CHBRANCH[0]]["accent"]))
    _rec("list", items=items, ordered=ordered)


def panel(p, kind, text=None, title=None, items=None, ordered=False, space=None, label_text=None):
    kw = {} if space is None else {"space_before": space}
    p.add(Panel(kind, text=text, title=title, items=items, ordered=ordered,
                label_text=label_text, **kw))
    _rec("panel", panel_kind=kind, title=title, text=text, items=items,
         ordered=ordered, label_text=label_text)


def key_idea(p, title, text=None, items=None):
    panel(p, "keyidea", text=text, title=title, items=items)


def definition(p, title, text):
    panel(p, "definition", text=text, title=title)


def why_it_works(p, title, text, diag_fn=None, diag_h=72, diag_caption=None, diag_kwargs=None):
    panel(p, "why", text=text, title=title)
    if diag_fn is not None:
        diag(p, diag_h, diag_fn, diag_caption, kwargs=diag_kwargs)


def did_you_know(p, title, text):
    panel(p, "didyouknow", text=text, title=title)


def challenge_box(p, title, text):
    panel(p, "challenge", text=text, title=title)


def try_it_yourself(p, ref, questions):
    p.add(PracticeTier("Try", ref, questions, space_before=4))
    _rec("try_it", ref=ref, questions=questions)


def we(p, ref, title, problem, steps, answer=None, check=None, diag_fn=None, diag_h=62,
       diag_kwargs=None, try_qs=None):
    p.add(WorkedExample(ref, title, problem, steps, answer, check,
                        branch=CHBRANCH[0], diag_fn=diag_fn, diag_h=diag_h,
                        diag_kwargs=diag_kwargs))
    _rec("worked_example", ref=ref, title=title, problem=problem, steps=steps,
         answer=answer, check=check, diag_fn=diag_fn, diag_h=diag_h, diag_kwargs=diag_kwargs or {})
    if try_qs:
        try_it_yourself(p, ref, try_qs)


def diag(p, height, fn, caption=None, width=None, args=(), kwargs=None):
    fnum = _next_fig()
    p.add(Diagram(height, fn, caption, number=fnum, width=width, args=args, kwargs=kwargs))
    if caption:
        reg("figure", f"{fnum}: {caption}")
    _rec("diagram", number=fnum, height=height, fn=fn, caption=caption, args=args, kwargs=kwargs or {})


def table(p, head, rows, widths=None, caption=None, fs=None, first_col_bold=True):
    tnum = _next_tab() if caption else None
    p.add(DataTable(head, rows, widths=widths, caption=caption, number=tnum,
                    font_size=fs, first_col_bold=first_col_bold, branch=CHBRANCH[0]))
    _rec("table", number=tnum, head=head, rows=rows, widths=widths, caption=caption)


def practice_section(p, ref, core_qs, dev_qs, chal_qs, mixed_qs=None, challenge_spotlight=None):
    p.add(Stage("05", "PRACTICE \u00b7 GRADED VISUAL & ANALYTICAL EXERCISES",
                "Progress systematically from Core (25+) through Developing (20+) to Challenge (15+) and Mixed synthesis (20+).",
                branch=CHBRANCH[0]))
    _rec("stage", num="05", name="PRACTICE \u00b7 GRADED VISUAL & ANALYTICAL EXERCISES")
    p.add(PracticeTier("Core", ref, core_qs, space_before=5))
    p.add(PracticeTier("Developing", ref, dev_qs, space_before=7))
    p.add(PracticeTier("Challenge", ref, chal_qs, space_before=7))
    if challenge_spotlight:
        ctitle, ctext = challenge_spotlight
        challenge_box(p, ctitle, ctext)
    _rec("practice", ref=ref, core=core_qs, developing=dev_qs, challenge=chal_qs,
         spotlight=challenge_spotlight)
    if mixed_qs:
        mixed_practice_section(p, ref, mixed_qs)


def mixed_practice_section(p, ref, questions):
    p.add(PracticeTier("Mixed", ref, questions, space_before=8))
    _rec("mixed_practice", ref=ref, questions=questions)


def mispractice_section(p, cases):
    p.add(Stage("06", "MISPRACTICE \u00b7 SPOT THE MISTAKE",
                "Diagnose eight common student errors by locating the exact flawed step, explaining why it fails, and writing a valid solution.",
                branch=CHBRANCH[0]))
    _rec("stage", num="06", name="MISPRACTICE \u00b7 SPOT THE MISTAKE")
    for idx, case in enumerate(cases, start=1):
        num = f"{CHNUM[0]}.{idx}"
        p.add(MispracticeCard(num, case["title"], case["work"], case.get("prompts")))
        _rec("mispractice", num=num, title=case["title"], work=case["work"],
             prompts=case.get("prompts"))


def applications_section(p, app_title, context_intro, questions, subject_links,
                         diag_fn=None, diag_h=72, diag_caption=None, diag_kwargs=None, table_spec=None):
    meta = CHMETA[0] or {}
    kc = meta.get("key_concept", "Relationships")
    rels = meta.get("related", ["Models", "Validity"])
    gc = meta.get("global_context", "Scientific and technical innovation")
    lens = meta.get("lens", "")
    app_badges = _dedup_concepts([kc, *rels, "Models", "Validity"], limit=3)
    gc_sub = f"Global context: {gc}" + (f" ({lens})" if lens else "")
    if len(gc_sub) > 78:
        gc_sub = f"Global context: {gc}"
    p.add(Stage("07", "PROBLEM SOLVING, REAL-WORLD APPLICATIONS & LINKS",
                "Apply mathematical modelling to ten authentic global problems and allied MYP subject groups.",
                branch=CHBRANCH[0]))
    _rec("stage", num="07", name="PROBLEM SOLVING, REAL-WORLD APPLICATIONS & LINKS")
    section(p, "Applications", app_title, "D \u00b7 i\u2013v", app_badges)
    body(p, context_intro)
    if diag_fn is not None:
        diag(p, diag_h, diag_fn, diag_caption, kwargs=diag_kwargs)
    if table_spec is not None:
        hd, rows, cap = table_spec
        table(p, hd, rows, caption=cap)
    p.add(PracticeTier("CritD", f"{CHNUM[0]}", questions, space_before=5,
                       custom_title="PROBLEM SOLVING & APPLICATIONS",
                       custom_sub=gc_sub))
    _rec("applications_qs", ref=str(CHNUM[0]), questions=questions)
    panel(p, "note", title="Links to Other MYP Subjects", items=subject_links,
          label_text="INTERDISCIPLINARY CONNECTIONS")


def atl_and_service_section(p, atl_category, atl_title, atl_text, service_title, service_text):
    p.add(Stage("08", "ATL SKILLS & COMMUNITY ENGAGEMENT (SERVICE AS ACTION)",
                "Strengthen Approaches to Learning habits and put mathematics to work in, from, and with your community.",
                branch=CHBRANCH[0]))
    _rec("stage", num="08", name="ATL SKILLS & COMMUNITY ENGAGEMENT")
    panel(p, "atl", title=f"{atl_category} \u00b7 {atl_title}", text=atl_text,
          label_text=f"APPROACHES TO LEARNING \u00b7 {atl_category.upper()}")
    panel(p, "service", title=service_title, text=service_text,
          label_text="SERVICE AS ACTION \u00b7 COMMUNITY ENGAGEMENT")


def criteria_sets_section(p, ref, crit_a_qs, crit_a_rubric, crit_b_tasks, crit_b_rubric,
                          crit_c_qs, crit_c_rubric, crit_d_tasks, crit_d_rubric):
    meta = CHMETA[0] or {}
    kc = meta.get("key_concept", "Form")
    rels = meta.get("related", ["Equivalence", "Representation"])
    gc = meta.get("global_context", "Scientific and technical innovation")
    p.add(Stage("09", "CRITERIA A\u2013D EXERCISE SETS, eASSESSMENT & UNIT TEST",
                "Dedicated criterion-aligned practice sets (each with a 1\u20138 student rubric), eAssessment items, and a 20-mark Unit Test.",
                branch=CHBRANCH[0]))
    _rec("stage", num="09", name="CRITERIA A\u2013D EXERCISE SETS, eASSESSMENT & UNIT TEST")

    # Criterion A
    section(p, f"Ch {ref} \u00b7 Crit A", "Criterion A: Knowing and Understanding Set",
            "A \u00b7 i\u2013iii", _dedup_concepts([kc, *rels[:2]], limit=3))
    p.add(PracticeTier("CritA", ref, crit_a_qs, space_before=4))
    table(p, ["Achievement Band", "Criterion A Student Descriptor (Knowing & Understanding)"],
          crit_a_rubric, widths=[0.85, 4.15], fs=7.7)
    _rec("crit_set", criterion="A", ref=ref, questions=crit_a_qs, rubric=crit_a_rubric)

    # Criterion B
    b_badges = _dedup_concepts([kc, *(r for r in rels if r in ("Patterns", "Generalization", "Equivalence", "Change", "Space")), "Patterns", "Generalization"], limit=3)
    section(p, f"Ch {ref} \u00b7 Crit B", "Criterion B: Investigating Patterns", "B \u00b7 i\u2013iii", b_badges)
    p.add(PracticeTier("CritB", ref, crit_b_tasks, space_before=4,
                       custom_title="CRITERION B INVESTIGATIONS",
                       custom_sub=f"Concept focus: {kc} & {', '.join(rels[:2])} \u00b7 Generalise & verify"))
    table(p, ["Achievement Band", "Criterion B Student Descriptor (Investigating Patterns)"],
          crit_b_rubric, widths=[0.85, 4.15], fs=7.7)
    _rec("crit_set", criterion="B", ref=ref, questions=crit_b_tasks, rubric=crit_b_rubric)

    # Criterion C
    c_badges = _dedup_concepts(["Representation", kc, *(r for r in rels if r in ("Equivalence", "Simplification", "Validity", "Systems"))], limit=3)
    section(p, f"Ch {ref} \u00b7 Crit C", "Criterion C: Communicating in Mathematics", "C \u00b7 i\u2013v", c_badges)
    p.add(PracticeTier("CritC", ref, crit_c_qs, space_before=4))
    table(p, ["Achievement Band", "Criterion C Student Descriptor (Communicating)"],
          crit_c_rubric, widths=[0.85, 4.15], fs=7.7)
    _rec("crit_set", criterion="C", ref=ref, questions=crit_c_qs, rubric=crit_c_rubric)

    # Criterion D
    d_badges = _dedup_concepts([kc, *(r for r in rels if r in ("Models", "Validity", "Approximation", "Quantity", "Change", "Systems")), "Models", "Validity"], limit=3)
    section(p, f"Ch {ref} \u00b7 Crit D", "Criterion D: Applying Mathematics in Real-Life Contexts", "D \u00b7 i\u2013v", d_badges)
    p.add(PracticeTier("CritD", ref, crit_d_tasks, space_before=4,
                       custom_title="CRITERION D MODELLING TASKS",
                       custom_sub=f"{gc} \u00b7 Model, solve & evaluate validity"))
    table(p, ["Achievement Band", "Criterion D Student Descriptor (Real-Life Contexts)"],
          crit_d_rubric, widths=[0.85, 4.15], fs=7.7)
    _rec("crit_set", criterion="D", ref=ref, questions=crit_d_tasks, rubric=crit_d_rubric)


def exam_style_section(p, ref, questions):
    meta = CHMETA[0] or {}
    kc = meta.get("key_concept", "Relationships")
    rels = meta.get("related", ["Models", "Representation"])
    section(p, f"Ch {ref} \u00b7 Exam", "MYP eAssessment-Style Questions", "A, B, C, D",
            _dedup_concepts([kc, *rels[:2]], limit=3))
    p.add(PracticeTier("Exam", ref, questions, space_before=4,
                       custom_title="eASSESSMENT PRACTICE",
                       custom_sub="Short-answer & multi-step items with interactive-style visuals"))
    _rec("exam_style", ref=ref, questions=questions)


def unit_test_section(p, ref, total_marks, duration_min, questions):
    meta = CHMETA[0] or {}
    kc = meta.get("key_concept", "Logic")
    rels = meta.get("related", ["Equivalence", "Validity"])
    section(p, f"Ch {ref} \u00b7 Test", f"End-of-Chapter Unit Test ({total_marks} Marks)",
            "Summative Synthesis", _dedup_concepts([kc, *rels[:2]], limit=3))
    body(p, f"**Recommended time:** `{duration_min} minutes`   |   **Total marks:** `{total_marks}`   |   Show clear step-by-step working on every question to earn full method (`M`) and communication (`C`) marks.")
    p.add(PracticeTier("Test", ref, questions, space_before=4,
                       custom_title=f"UNIT TEST {ref}",
                       custom_sub=f"Total: {total_marks} marks \u00b7 Full mark scheme in Back Matter"))
    _rec("unit_test", ref=ref, total_marks=total_marks, duration_min=duration_min, questions=questions)


def spiral_review_section(p, ref, questions):
    h3(p, f"Spiral Review {ref} \u2014 Cumulative Retention Across Earlier Topics")
    p.add(PracticeTier("Spiral", ref, questions, space_before=4))
    _rec("spiral_review", ref=ref, questions=questions)


def chapter_close_section(p, summary_points, glossary_rows, reflection_questions,
                          next_chapter_note, spiral_qs=None):
    p.add(Stage("10", "SUMMARY, GLOSSARY, REFLECTION & SPIRAL REVIEW",
                "Consolidate key concepts, review vocabulary, reflect on inquiry, and keep earlier skills sharp.",
                branch=CHBRANCH[0]))
    _rec("stage", num="10", name="SUMMARY, GLOSSARY, REFLECTION & SPIRAL REVIEW")
    h3(p, "Chapter Summary")
    lst(p, summary_points, ordered=False)
    h3(p, "Glossary of Key Terms")
    table(p, ["Term", "Precise Mathematical Meaning"], glossary_rows,
          widths=[1.05, 3.15], fs=8.1)
    h3(p, "Reflection Questions")
    lst(p, reflection_questions, ordered=True)
    if spiral_qs:
        spiral_review_section(p, str(CHNUM[0]), spiral_qs)
    panel(p, "note", title="Continuity & Next Steps", text=next_chapter_note,
          label_text="CONTINUITY ACROSS THE SERIES")


def gap(p, h=6):
    p.add(Spacer(h))
