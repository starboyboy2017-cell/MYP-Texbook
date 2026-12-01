"""Shared Front Matter for MYP Mathematics 1-5 (2027 Flagship Edition)."""
from bookkit import spec, typeset, icons
from bookkit.blocks import Panel, DataTable, H3, Body
from bookkit.flow import Flow, Pager, Spacer
from bookkit.markup import plain
from bookkit.plates import _golden_spiral_motif

T = typeset.draw
CONTENTS_ENTRIES = None


class Heading(Flow):
    def __init__(self, kicker, title, space_before=0):
        self.kicker, self.title = kicker, title
        self.space_before = space_before
        self.h = 0

    def wrap(self, w):
        words = plain(self.title).split()
        lines, cur = [], ""
        for word in words:
            trial = (cur + " " + word).strip()
            if typeset.width(trial, "Playfair-Med", spec.SZ_FM_TITLE) <= w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        self._lines = lines
        self.h = 26 + len(lines) * 28 + 8
        return self.h

    def draw(self, c, x, top, w):
        T(c, x, top - 8, self.kicker.upper(), "Inter-Bold", 6.8, spec.GOLD_DEEP, 2.0)
        yy = top - 31
        for ln in self._lines:
            T(c, x, yy, ln, "Playfair-Med", spec.SZ_FM_TITLE, spec.GREEN)
            yy -= 28
        c.saveState()
        c.setStrokeColor(spec.GOLD)
        c.setLineWidth(0.95)
        c.line(x, yy + 14, x + 84, yy + 14)
        c.restoreState()


class ContentsFlow(Flow):
    splittable = True

    def __init__(self, entries):
        self.entries = entries
        self.h = 0

    def _wrap_title_lines(self, text, max_w, font="SourceSerif-Semi", size=9.8):
        words = plain(text).split()
        if not words:
            return [""]
        lines, cur = [], ""
        for word in words:
            trial = (cur + " " + word).strip()
            if typeset.width(trial, font, size) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        return lines

    def _row_h(self, e, w=None):
        kind = e[0]
        if kind == "branch":
            return 23.0
        if kind == "unit":
            return 30.5
        if kind == "chapter":
            max_tw = (w if w else spec.TEXT_W) - 66.0
            lines = self._wrap_title_lines(e[2], max_tw, "SourceSerif-Semi", 9.8)
            return 18.5 if len(lines) <= 1 else (18.5 + (len(lines) - 1) * 11.8)
        return 15.0

    def wrap(self, w):
        self._w = w
        self._hs = [self._row_h(e, w) for e in self.entries]
        self.h = sum(self._hs)
        return self.h

    def draw(self, c, x, top, w):
        y = top
        links_list = getattr(c, "_toc_links", None)
        cur_p0 = c.getPageNumber() - 1
        for e, rh in zip(self.entries, self._hs):
            kind, ch, title, label, br_name = e[:5]
            target_phys = e[5] if len(e) > 5 else None
            br = spec.BRANCHES.get(br_name, spec.BRANCHES["Number"])
            row_top = y
            if kind == "branch":
                y -= 4.5
                c.saveState()
                c.setFillColor(br["tint"])
                c.roundRect(x, y - 14.5, w, 16.5, 2.5, stroke=0, fill=1)
                c.setFillColor(br["dark"])
                c.rect(x, y - 14.5, 3.5, 16.5, stroke=0, fill=1)
                c.restoreState()
                icons.draw_icon(c, br["icon"], x + 13, y - 6.2, 4.0, br["dark"])
                T(c, x + 24, y - 9.0, f"BRANCH  \u00b7  {title.upper()}", "Inter-Bold",
                  6.6, br["dark"], 1.5)
                y = row_top - rh
                if links_list is not None and target_phys:
                    links_list.append((cur_p0, x, row_top, x + w, y, target_phys))
            elif kind == "unit":
                y -= 6
                c.saveState()
                c.setFillColor(spec.GREEN)
                c.roundRect(x, y - 21.5, w, 23.5, 2.5, stroke=0, fill=1)
                c.setFillColor(spec.GOLD)
                c.rect(x, y - 21.5, 4.0, 23.5, stroke=0, fill=1)
                c.restoreState()
                label_txt = plain(title).upper()
                tag = str(label)
                tag_w = typeset.width(tag, "Inter-Bold", 7.6) + 16.0
                avail = max(90.0, w - 13.0 - tag_w - 10.0)
                l_sz, l_trk = 7.6, 1.45
                for cand_sz, cand_trk in ((7.6, 1.45), (7.0, 1.1), (6.4, 0.8), (5.9, 0.5), (5.4, 0.3)):
                    if typeset.width(label_txt, "Inter-Bold", cand_sz, cand_trk) <= avail:
                        l_sz, l_trk = cand_sz, cand_trk
                        break
                if typeset.width(label_txt, "Inter-Bold", l_sz, l_trk) > avail:
                    while label_txt and typeset.width(label_txt + "\u2026", "Inter-Bold", l_sz, l_trk) > avail:
                        label_txt = label_txt[:-1]
                    label_txt = label_txt.rstrip(" ,;:\u00b7") + "\u2026"
                T(c, x + 13, y - 12.4, label_txt, "Inter-Bold", l_sz, spec.PAPER, l_trk)
                T(c, x + w - 10, y - 12.4, tag, "Inter-Bold", 7.6, spec.GOLD, 0, "right")
                y = row_top - rh - 6
                if links_list is not None and target_phys:
                    links_list.append((cur_p0, x, row_top, x + w, y, target_phys))
            elif kind == "chapter":
                T(c, x + 4, y - 12.2, str(ch).zfill(2), "Playfair-Bold", 11.4, br["dark"])
                max_tw = w - 66.0
                lines = self._wrap_title_lines(title, max_tw, "SourceSerif-Semi", 9.8)
                ly = y - 11.8
                for ln in lines:
                    T(c, x + 28, ly, ln, "SourceSerif-Semi", 9.8, spec.INK)
                    ly -= 11.8
                last_ln = lines[-1]
                last_y = y - 11.8 - (len(lines) - 1) * 11.8
                tw = typeset.width(last_ln, "SourceSerif-Semi", 9.8)
                pw = typeset.width(str(label), "Inter-Bold", 7.8)
                if x + 34 + tw < x + w - pw - 10:
                    c.saveState()
                    c.setStrokeColor(spec.RULE)
                    c.setLineWidth(0.5)
                    c.setDash(0.7, 3.2)
                    c.line(x + 34 + tw, last_y + 2.6, x + w - pw - 8, last_y + 2.6)
                    c.restoreState()
                T(c, x + w, last_y, str(label), "Inter-Bold", 7.8, br["dark"], 0, "right")
                y = row_top - rh
                if links_list is not None and target_phys:
                    links_list.append((cur_p0, x, row_top, x + w, y, target_phys))
            else:
                T(c, x + 10, y - 10.2, plain(title), "SourceSerif", 9.0, spec.INK_SOFT)
                pw = typeset.width(str(label), "Inter-Semi", 7.5)
                tw = typeset.width(plain(title), "SourceSerif", 9.0)
                if x + 16 + tw < x + w - pw - 10:
                    c.saveState()
                    c.setStrokeColor(spec.RULE_SOFT)
                    c.setLineWidth(0.4)
                    c.setDash(0.6, 3.4)
                    c.line(x + 16 + tw, y - 7.8, x + w - pw - 8, y - 7.8)
                    c.restoreState()
                T(c, x + w, y - 10.2, str(label), "Inter-Semi", 7.5, spec.INK_MUTE, 0, "right")
                y = row_top - rh
                if links_list is not None and target_phys:
                    links_list.append((cur_p0, x, row_top, x + w, y, target_phys))

    def min_split(self):
        return 54

    def split(self, w, avail):
        # NOTE: unit rows are drawn 6 pt lower than their nominal height and branch rows
        # add 4.5 pt of top padding, so the budget must include that overhang or the last
        # row of a page bleeds into the folio band.
        hs = [self._row_h(e, w) + (6.0 if e[0] == "unit" else 0.0) for e in self.entries]
        avail = avail - 4.0
        used, cut = 0, 0
        for i, h in enumerate(hs):
            if used + h > avail:
                break
            # Avoid stranding a branch header alone at the bottom of a TOC page
            if self.entries[i][0] == "branch" and i + 1 < len(hs) and (used + h + hs[i + 1] > avail):
                break
            used += h
            cut += 1
        if cut < 1 or cut >= len(self.entries):
            return None
        return ContentsFlow(self.entries[:cut]), ContentsFlow(self.entries[cut:])


def _title_page(bk, reg=None):
    bk.new_page("plain")
    if reg is not None:
        reg.record("front_meta", 0, "Title page", bk.page_label, "Number")
    c = bk.c
    c.saveState()
    c.setFillColor(spec.CREAM)
    c.rect(0, 0, spec.PAGE_W, spec.PAGE_H, stroke=0, fill=1)
    c.restoreState()

    L, R = 60, spec.PAGE_W - 60
    _golden_spiral_motif(c, R - 230, 80, 220, 250, spec.GOLD_DEEP, 0.20, bg_col=spec.CREAM)

    c.saveState()
    c.setStrokeColor(spec.GOLD)
    c.setLineWidth(0.75)
    c.line(L, spec.PAGE_H - 60, R, spec.PAGE_H - 60)
    c.line(L, 58, R, spec.PAGE_H - 783.89 if False else 58)
    c.restoreState()

    T(c, L, spec.PAGE_H - 84, "INTERNATIONAL BACCALAUREATE  \u00b7  MIDDLE YEARS PROGRAMME",
      "Inter-Semi", 7.0, spec.GOLD_DEEP, 2.0)
    T(c, L, spec.PAGE_H - 99, f"MYP LEVEL {spec.BOOK_LEVEL}  \u00b7  MATHEMATICS SERIES (BOOKS 1\u20135)",
      "Inter-Semi", 6.6, spec.INK_MUTE, 1.8)

    T(c, L, 618, spec.BOOK_TITLE, "Playfair-Display", 46, spec.GREEN, 0.2)
    T(c, L, 582, "Student Coursebook", "Playfair-Med", 19.5, spec.GREEN_MID)
    c.saveState()
    c.setStrokeColor(spec.GOLD)
    c.setLineWidth(1.1)
    c.line(L, 562, L + 160, 562)
    c.restoreState()

    sub_lines = [
        plain(spec.BOOK_SUBTITLE) + ".",
        "Comprehensive inquiry, visual proofs, graded practice & examination mastery across",
        "Number, Algebra, Geometry and Trigonometry, and Statistics and Probability.",
        "Aligned with the IB MYP Mathematics Guide and the 2027 Enhanced MYP framework.",
    ]
    y = 536
    for ln in sub_lines:
        T(c, L, y, ln, "SourceSerif", 10.3, spec.INK_SOFT)
        y -= 15.8

    c.saveState()
    c.setFillColor(spec.GREEN)
    c.roundRect(L, 424, 134, 24, 3.0, stroke=0, fill=1)
    c.restoreState()
    T(c, L + 67, 433, spec.BOOK_EDITION.upper(), "Inter-Bold", 8.0, spec.GOLD, 1.8, "center")

    T(c, L, 224, spec.BOOK_AUTHOR, "Playfair-Med", 22.0, spec.GREEN, 0.2)
    T(c, L, 203, "AUTHOR  \u00b7  MATHEMATICS EDUCATOR & CURRICULUM DESIGNER",
      "Inter-Semi", 6.6, spec.GOLD_DEEP, 1.8)
    T(c, L, 74, f"{spec.BOOK_TITLE.upper()}  \u00b7  {spec.BOOK_EDITION.upper()}  \u00b7  MYP LEVEL {spec.BOOK_LEVEL}",
      "Inter-Semi", 6.5, spec.INK_MUTE, 1.6)


def _copyright_page(bk, reg=None):
    bk.new_page("plain")
    if reg is not None:
        reg.record("front_meta", 0, "Copyright and credits", bk.page_label, "Number")
    p = Pager(bk, default_wide=True)
    p.add(Heading("Publication & Rights", "Copyright and Credits"))
    p.add(Body(f"**{spec.BOOK_TITLE}** \u2014 **{spec.BOOK_EDITION}** (MYP Level {spec.BOOK_LEVEL})", space_before=4))
    p.add(Body(f"**Author:** {spec.BOOK_AUTHOR}"))
    p.add(Body("Copyright \u00a9 2027 Sadikou Moukoddim. All rights reserved. No part of this "
               "publication may be reproduced, stored in a retrieval system, or transmitted in "
               "any form or by any means\u2014electronic, mechanical, photocopying, recording, or "
               "otherwise\u2014without prior written permission of the author, except for brief "
               "quotations in educational reviews and classroom projection by teachers using this "
               "coursebook with their students.", space_before=4))
    p.add(H3("IB Independence Disclaimer", colour=spec.GREEN))
    p.add(Body("This book is an independent educational publication created to support students "
               "and teachers working within the International Baccalaureate Middle Years Programme "
               "(MYP). It has been developed independently from and is **not** published by, "
               "sponsored by, endorsed by, or affiliated with the International Baccalaureate "
               "Organization (IBO). *IB*, *IBO*, and *MYP* are registered trademarks of the "
               "International Baccalaureate Organization. Teachers and coordinators should always "
               "consult the current official IB *MYP Mathematics Guide* and *Enhancing the MYP* "
               "(2027) programme documentation for authoritative regulations."))
    p.add(H3("Originality, Computational Verification & Typography", colour=spec.GREEN))
    p.add(Body("Every explanation, proof demonstration, worked example, graded exercise, "
               "misconception task, Criteria A\u2013D task, eAssessment item, Unit Test, Mock Exam, "
               "and programmatic vector figure in this volume is original work authored for the "
               "2027 Flagship Edition by Sadikou Moukoddim. Every numerical and algebraic answer "
               "and worked solution has been verified computationally via Python and SymPy. "
               "Typeset in **Playfair Display**, **Source Serif 4**, **Inter** (SIL OFL 1.1), and "
               "**DejaVu Sans** mathematical symbols."))


def _how_to_use(bk, reg):
    bk.part_label = "Front Matter \u00b7 Orientation"
    bk.chapter_label = "How to Use This Book"
    bk.new_page("wide")
    reg.record("front", 0, "How to use this book", bk.page_label, "Number")
    p = Pager(bk, default_wide=True)
    p.add(Heading("Student & Teacher Guide", "How to Use This Book"))
    p.add(Body(f"Welcome to **{spec.BOOK_TITLE} ({spec.BOOK_EDITION})**! This flagship coursebook "
               "combines deep conceptual inquiry with over **2,400 graded, visual, and exam-ready "
               "problems** so that you understand *why* every mathematical principle works and "
               "develop effortless fluency."))

    p.add(H3("1. Every Chapter Follows the Complete 10-Stage Inquiry Journey", colour=spec.GREEN))
    p.add(DataTable(
        ["Stage", "Component", "What You Will Do"],
        [
            ["01", "Opening Spread & Inquiry", "Statement of Inquiry, Key Concept, 2\u20133 Related Concepts, Global Context + Exploration, Inquiry Questions & Learning Objectives."],
            ["02", "Before You Start", "Diagnostic warm-up linking directly to earlier chapters and prior books in the MYP 1\u20135 series."],
            ["03", "Explore", "Guided discovery investigation uncovering the chapter's Key and Related Concepts before formal naming."],
            ["04", "Learn (6+ Worked Examples)", "Crystal-clear explanations, concept-linked *Why It Works* proofs, *Did You Know?* notes, and **6+ graded Worked Examples** + *Try It Yourself* drills."],
            ["05", "Practice (Core/Dev/Chal/Mixed)", "**25+ Core**, **20+ Developing**, **15+ Challenge**, and **20+ Mixed Practice** questions\u2014with **over 65% visual figures and tables**."],
            ["06", "Mispractice (8 Items)", "*Spot the Mistake* cards diagnosing authentic student misconceptions line by line."],
            ["07", "Applications (10+ Questions)", "Contextual modelling anchored in the chapter's Global Context exploration plus interdisciplinary MYP links."],
            ["08", "ATL & Community Engagement", "Explicit IB Approaches to Learning habits and Service as Action projects connected to the chapter's inquiry."],
            ["09", "Criteria A\u2013D, eAssessment & Test", "Dedicated **Criteria A, B, C, and D sets** (each with a `1\u20138` rubric), **eAssessment questions**, and a **20-mark Unit Test**."],
            ["10", "Summary, Glossary & Spiral Review", "Key takeaways, vocabulary glossary, Statement-of-Inquiry reflections, and **10 Spiral Review questions**."],
        ],
        widths=[0.38, 1.32, 3.05], font_size=7.8
    ))

    p.add(Panel("note", title="Conceptual Inquiry in IB MYP Mathematics",
                label_text="KEY CONCEPTS \u00b7 RELATED CONCEPTS \u00b7 GLOBAL CONTEXTS",
                items=[
                    "**Key Concepts (3):** **Form**, **Logic**, and **Relationships** frame big transferable ideas across every branch of mathematics.",
                    "**Related Concepts (12):** *Approximation, Change, Equivalence, Generalization, Models, Patterns, Quantity, Representation, Simplification, Space, Systems,* and *Validity* sharpen mathematical depth inside each chapter.",
                    "**Global Contexts (6):** *Identities and relationships*, *Orientation in space and time*, *Personal and cultural expression*, *Scientific and technical innovation*, *Globalization and sustainability*, and *Fairness and development*\u2014each paired with an official IB exploration\u2014connect your **Statement of Inquiry** to real-world modelling.",
                ]))

    p.add(H3("2. IB MYP Assessment Criteria A\u2013D & Command Terms", colour=spec.GREEN))
    p.add(Panel("criteria", title="The Four Assessment Criteria (Each Marked 0\u20138, Total /32)",
                items=[
                    "**Criterion A \u00b7 Knowing and understanding:** Select appropriate mathematics and solve familiar and unfamiliar problems accurately.",
                    "**Criterion B \u00b7 Investigating patterns:** Explore examples systematically, describe general rules, and verify/justify/prove why they hold.",
                    "**Criterion C \u00b7 Communicating:** Use accurate notation, multiple representations, and complete, concise logical lines of reasoning.",
                    "**Criterion D \u00b7 Applying mathematics in real-life contexts:** Identify relevant variables, build & solve a model, justify accuracy, and evaluate real-life validity.",
                ]))
    p.add(DataTable(
        ["Command Term", "Required Action", "Command Term", "Required Action"],
        [
            ["State / Write down", "Give the answer directly; minimal working required.", "Explain", "Give a detailed account with mathematical reasons ('because...')."],
            ["Calculate / Find", "Obtain a numerical/algebraic answer showing clear stages.", "Justify / Prove", "Provide valid mathematical reasons or formal deductive steps."],
            ["Show that", "Display every step leading to the given result without jumping.", "Verify", "Confirm a general rule holds on a new specific case."],
            ["Estimate", "Approximate sensibly to check reasonableness.", "Construct / Draw", "Create an accurate labelled geometric figure, table, or graph."],
            ["Describe", "State a precise verbal or algebraic rule for a pattern/process.", "Evaluate", "Appraise strengths/limitations (or compute an expression's value)."],
        ],
        widths=[0.95, 1.45, 0.95, 1.45], font_size=7.7
    ))


def build_front(bk, reg):
    _title_page(bk, reg)
    _copyright_page(bk, reg)
    _how_to_use(bk, reg)

    bk.part_label = "Front Matter \u00b7 Contents"
    bk.chapter_label = "Table of Contents"
    bk.new_page("wide")
    reg.record("front_toc", 0, "Contents", bk.page_label, "Number")
    p = Pager(bk, default_wide=True)
    p.add(Heading("Overview of the Course", "Contents"))
    p.add(Spacer(5))
    if CONTENTS_ENTRIES:
        p.add(ContentsFlow(CONTENTS_ENTRIES))
