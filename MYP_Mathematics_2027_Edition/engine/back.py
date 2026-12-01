"""Shared Back Matter: Cumulative Reviews, 2 Mock Exams, Formula Bank, Complete Answers & Worked Solutions, Glossary & Index."""
import importlib
from bookkit import spec, typeset
from bookkit.markup import plain
from bookkit.blocks import DataTable, H3, Body, PracticeTier, SectionHead, Panel
from bookkit.flow import Flow, Pager, Spacer
from front import Heading
import helpers as H

T = typeset.draw


class IndexColumns(Flow):
    splittable = True

    def __init__(self, rows):
        self.rows = rows
        self.h = 0

    @staticmethod
    def _layout_entry(term, pstr, cw):
        pw = typeset.width(pstr, "Inter-Semi", 7.6)
        max_tw = cw - pw - 8
        for csz in (8.2, 7.6, 7.0, 6.6):
            if typeset.width(term, "SourceSerif-Semi", csz) <= max_tw:
                return [term], csz, 13.4
        # Wrap onto multiple lines cleanly without truncation
        csz = 7.2
        words = term.split()
        lines = []
        cur = []
        for wd in words:
            limit_w = (cw - 6) if len(lines) == 0 else max_tw
            test = " ".join(cur + [wd])
            if cur and typeset.width(test, "SourceSerif-Semi", csz) > limit_w:
                lines.append(" ".join(cur))
                cur = [wd]
            else:
                cur.append(wd)
        if cur:
            lines.append(" ".join(cur))
        # Ensure last line fits alongside pstr with clean breathing room
        if len(lines) >= 2 and typeset.width(lines[-1], "SourceSerif-Semi", csz) + 6.0 > max_tw:
            csz = 6.5
        if typeset.width(lines[-1], "SourceSerif-Semi", csz) + (6.0 if len(lines) > 1 else 0.0) > max_tw:
            pts = lines[-1].rsplit(" ", 1)
            if len(pts) == 2 and typeset.width(pts[1], "SourceSerif-Semi", csz) + 6.0 <= max_tw:
                lines[-1] = pts[0]
                lines.append(pts[1])
            else:
                lines.append("")
        row_h = 13.4 + (len(lines) - 1) * 9.0
        return lines, csz, row_h

    def wrap(self, w):
        cw = (w - 22) / 2.0
        half = (len(self.rows) + 1) // 2
        self._half = half
        col_hs = []
        self._laid = []
        for chunk in (self.rows[:half], self.rows[half:]):
            items = [self._layout_entry(t, p, cw) + (p,) for t, p in chunk]
            self._laid.append(items)
            col_hs.append(sum(it[2] for it in items))
        self.h = (max(col_hs) if col_hs else 0) + 6
        return self.h

    def draw(self, c, x, top, w):
        cw = (w - 22) / 2.0
        for col_i, items in enumerate(self._laid):
            cx = x + col_i * (cw + 22)
            y = top - 10
            for lines, t_sz, row_h, pstr in items:
                for li, ln in enumerate(lines):
                    ix = cx + (6.0 if li > 0 else 0.0)
                    T(c, ix, y - li * 9.0, ln, "SourceSerif-Semi", t_sz, spec.INK)
                last_y = y - (len(lines) - 1) * 9.0
                T(c, cx + cw, last_y, pstr, "Inter-Semi", 7.6, spec.GREEN, 0, "right")
                c.saveState()
                c.setStrokeColor(spec.RULE_SOFT)
                c.setLineWidth(0.35)
                c.line(cx, last_y - 3.0, cx + cw, last_y - 3.0)
                c.restoreState()
                y -= row_h

    def min_split(self):
        return 76

    def split(self, w, avail):
        cw = (w - 22) / 2.0
        # Accumulate pairs of rows that fit within avail
        take = 0
        for n in range(8, len(self.rows), 2):
            half = n // 2
            h0 = sum(self._layout_entry(t, p, cw)[2] for t, p in self.rows[:half])
            h1 = sum(self._layout_entry(t, p, cw)[2] for t, p in self.rows[half:n])
            if max(h0, h1) + 8 <= avail:
                take = n
            else:
                break
        if take < 8 or take >= len(self.rows):
            return None
        return IndexColumns(self.rows[:take]), IndexColumns(self.rows[take:])


def build_back(bk, reg, chapter_modules, extras_mod=None):
    H.EXTRAS_AST.clear()

    # ================================================================
    # 1. CUMULATIVE REVIEW SECTIONS (3-4 multi-chapter sets)
    # ================================================================
    cum_reviews = getattr(extras_mod, "CUMULATIVE_REVIEWS", []) if extras_mod else []
    if cum_reviews:
        bk.branch_name = "Number"
        bk.part_label = "Cumulative Synthesis"
        bk.chapter_label = "Cumulative Reviews"
        bk.new_page("wide")
        reg.record("back", 0, "Cumulative review sections", bk.page_label, "Number")
        p = Pager(bk, default_wide=True)
        p.add(Heading("Cross-Branch Mastery", "Cumulative Review Sections"))
        p.add(Body("These multi-chapter review sets integrate concepts across branches without section hints, building long-term retention and strategic flexibility."))
        H.EXTRAS_AST["cumulative_reviews"] = cum_reviews
        for idx, rev in enumerate(cum_reviews, start=1):
            p.add(SectionHead(f"Review {idx}", rev["title"], rev.get("chapters_covered", ""),
                              ["Equivalence", "Models"], branch=rev.get("branch", "Number")))
            reg.record("sub_back", 0, f"Cumulative Review {idx}: {rev['title']}", bk.page_label, "Number")
            p.add(PracticeTier("Review", str(idx), rev["questions"], space_before=5,
                               custom_title=f"CUMULATIVE REVIEW {idx}",
                               custom_sub=rev.get("chapters_covered", "")))

    # ================================================================
    # 2. TWO FULL MOCK EXAMINATIONS
    # ================================================================
    mock_exams = getattr(extras_mod, "MOCK_EXAMS", []) if extras_mod else []
    if mock_exams:
        bk.branch_name = "Algebra"
        bk.part_label = "Examination Preparation"
        bk.chapter_label = "Full Mock Examinations"
        bk.new_page("wide")
        reg.record("back", 0, "Full mock examinations (Papers 1 & 2)", bk.page_label, "Algebra")
        p = Pager(bk, default_wide=True)
        p.add(Heading("Summative Examination Suite", "Full Mock Examinations"))
        p.add(Body("Complete both full-length mock examinations under timed conditions after finishing the course. Full step-by-step mark schemes appear in the Answers & Worked Solutions section."))
        H.EXTRAS_AST["mock_exams"] = mock_exams
        for idx, mk in enumerate(mock_exams, start=1):
            p.add(SectionHead(f"Mock {idx}", mk["title"],
                              f"{mk['total_marks']} Marks \u00b7 {mk['duration_min']} Min",
                              ["Justification", "Communication"], branch="Statistics and Probability"))
            reg.record("sub_back", 0, f"Mock Examination {idx}: {mk['title']}", bk.page_label, "Algebra")
            p.add(Panel("criteria", title=f"Instructions \u2014 {mk['title']}",
                        text=mk["instructions"], label_text=f"MOCK EXAMINATION {idx} \u00b7 {mk['total_marks']} MARKS"))
            p.add(PracticeTier("Mock", str(idx), mk["questions"], space_before=5,
                               custom_title=f"MOCK EXAMINATION {idx}",
                               custom_sub=f"Total: {mk['total_marks']} marks \u00b7 {mk['duration_min']} minutes"))

    # ================================================================
    # 3. FORMULA AND KEY IDEAS REFERENCE BANK
    # ================================================================
    formula_bank = getattr(extras_mod, "FORMULA_BANK", []) if extras_mod else []
    if formula_bank:
        bk.branch_name = "Geometry and Trigonometry"
        bk.part_label = "Reference Handbook"
        bk.chapter_label = "Formula and Key Ideas Reference"
        bk.new_page("wide")
        reg.record("back", 0, "Formula and key ideas reference", bk.page_label, "Geometry and Trigonometry")
        p = Pager(bk, default_wide=True)
        p.add(Heading("Quick Reference Handbook", "Formula and Key Ideas"))
        p.add(Body(f"Essential definitions, identities, geometric theorems, mensuration formulae, and data/probability rules across **{spec.BOOK_TITLE}**."))
        H.EXTRAS_AST["formula_bank"] = formula_bank
        for sec_item in formula_bank:
            br_n = sec_item.get("branch", "Number")
            p.add(H3(f"{br_n} \u00b7 {sec_item['title']}", colour=spec.BRANCHES[br_n]["dark"]))
            p.add(DataTable(["Concept / Topic", "Formula, Rule or Key Mathematical Idea"],
                            sec_item["rows"], widths=[1.35, 3.45], font_size=8.0, branch=br_n))

    # ================================================================
    # 4. COMPLETE ANSWERS & FULL WORKED SOLUTIONS
    # ================================================================
    bk.branch_name = "Number"
    bk.part_label = "Back Matter \u00b7 Solutions & Mark Schemes"
    bk.chapter_label = "Answers and Full Worked Solutions"
    bk.new_page("wide")
    reg.record("back", 0, "Answers, worked solutions and mark schemes", bk.page_label, "Number")
    p = Pager(bk, default_wide=True)
    p.add(Heading("Computationally Verified Key", "Answers and Worked Solutions"))
    p.add(Body("Every answer, worked solution, and mark scheme below has been verified computationally using Python and SymPy. Final answers are provided for every question in the coursebook, together with **complete step-by-step worked solutions and mark schemes** for all **Challenge**, **Criteria A\u2013D**, **Unit Test**, and **Mock Examination** questions."))

    all_glossary = {}
    for ch_idx, (mod_name, ch_title, br_name) in enumerate(chapter_modules, start=1):
        mod = importlib.import_module(mod_name)
        p.add(H3(f"Chapter {ch_idx:02d} \u00b7 {ch_title}", colour=spec.BRANCHES[br_name]["dark"]))
        reg.record("sub_back", ch_idx, f"Solutions \u2014 Ch {ch_idx:02d}: {ch_title}", bk.page_label, br_name)
        ans_rows = getattr(mod, "ANSWERS", [])
        if ans_rows:
            p.add(DataTable(["Section", "Verified Answers & Step-by-Step Worked Solutions / Mark Schemes"],
                            ans_rows, widths=[0.92, 3.88], font_size=7.8,
                            branch=br_name, space_before=4))
        for term, defn in getattr(mod, "GLOSSARY", []):
            all_glossary[term] = defn

    extra_ans = getattr(extras_mod, "EXTRAS_ANSWERS", []) if extras_mod else []
    if extra_ans:
        H.EXTRAS_AST["extras_answers"] = extra_ans
        p.add(H3("Cumulative Reviews & Full Mock Examination Mark Schemes", colour=spec.GREEN))
        p.add(DataTable(["Assessment / Review", "Verified Answers & Complete M/A/R Mark Schemes"],
                        extra_ans, widths=[1.05, 3.75], font_size=7.8, branch="Statistics and Probability"))

    # ================================================================
    # 5. MASTER ALPHABETICAL GLOSSARY
    # ================================================================
    bk.branch_name = "Algebra"
    bk.part_label = "Back Matter \u00b7 Vocabulary"
    bk.chapter_label = "Master Glossary"
    bk.new_page("wide")
    reg.record("back", 0, "Glossary", bk.page_label, "Algebra")
    p = Pager(bk, default_wide=True)
    p.add(Heading("Mathematical Vocabulary", "Glossary"))
    p.add(Body(f"Precise definitions of all key mathematical and IB MYP terms across **{spec.BOOK_TITLE}**."))
    sorted_gloss = sorted(all_glossary.items(), key=lambda kv: kv[0].lower())
    if sorted_gloss:
        p.add(DataTable(["Term", "Definition"], sorted_gloss,
                        widths=[1.10, 3.65], font_size=8.0, branch="Algebra"))

    # ================================================================
    # 6. TWO-PASS PAGE-NUMBERED SUBJECT INDEX
    # ================================================================
    bk.branch_name = "Geometry and Trigonometry"
    bk.part_label = "Back Matter \u00b7 Index"
    bk.chapter_label = "Index"
    bk.new_page("wide")
    reg.record("back", 0, "Index", bk.page_label, "Geometry and Trigonometry")
    p = Pager(bk, default_wide=True)
    p.add(Heading("Topic Finder", "Index"))
    p.add(Spacer(4))

    idx_map = {}
    for kind, ch, title, page_lbl, _br in reg.entries:
        if kind in ("chapter", "section", "back") and page_lbl:
            clean = plain(title.split("  ", 1)[-1] if "  " in title else title)
            idx_map.setdefault(clean, [])
            if str(page_lbl) not in idx_map[clean]:
                idx_map[clean].append(str(page_lbl))
    for ch_idx, (mod_name, _ct, _br) in enumerate(chapter_modules, start=1):
        mod = importlib.import_module(mod_name)
        ch_pages = [str(pl) for k, c, _t, pl, _b in reg.entries if c == ch_idx and k == "chapter" and pl]
        p_ref = ch_pages[0] if ch_pages else str(ch_idx)
        for term, _defn in getattr(mod, "GLOSSARY", []):
            cterm = plain(term)
            idx_map.setdefault(cterm, [])
            if p_ref not in idx_map[cterm]:
                idx_map[cterm].append(p_ref)

    idx_rows = [(k, ", ".join(v[:4])) for k, v in sorted(idx_map.items(), key=lambda kv: kv[0].lower())]
    if idx_rows:
        p.add(IndexColumns(idx_rows))
