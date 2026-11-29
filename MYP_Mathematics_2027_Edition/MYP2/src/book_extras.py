"""Back-Matter Flagship Suite for MYP Mathematics 2: 4 Cumulative Reviews, 2 Full Mock Exams, Formula Bank & Verified Mark Schemes."""
from qgen_myp2 import CH_GEN_MAP, unique_draw
from chapter_builder import _fmt_short_block, _fmt_full_block


def _build_cum_review(idx, title, chapters_covered, branch, ch_list):
    items = []
    for j in range(20):
        ch = ch_list[j % len(ch_list)]
        qd, sa, fs = unique_draw(CH_GEN_MAP[ch], ch * 10000 + idx * 100 + j)
        qcopy = dict(qd)
        qcopy["q"] = f"**[Cumulative {idx}.{j+1}]** {qd['q']}"
        items.append((qcopy, sa, fs))
    return {
        "title": title,
        "chapters_covered": chapters_covered,
        "branch": branch,
        "questions": [it[0] for it in items],
        "_raw": items,
    }


def _build_mock_exam(idx, title, duration_min, instructions, seed_offset):
    marks_list = [2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4, 4, 4, 3, 4]  # 50 marks
    items = []
    for j, mk in enumerate(marks_list):
        ch = (j + (idx - 1) * 5) % 13 + 1
        qd, sa, fs = unique_draw(CH_GEN_MAP[ch], ch * 20000 + seed_offset + j, marks=mk)
        qcopy = dict(qd)
        qcopy["q"] = f"**[Mock {idx} \u00b7 Q{j+1}]** {qd['q']}"
        items.append((qcopy, sa, f"[{mk} marks] {fs}"))
    return {
        "title": title,
        "total_marks": sum(marks_list),
        "duration_min": duration_min,
        "instructions": instructions,
        "questions": [it[0] for it in items],
        "_raw": items,
    }


_CR = [
    _build_cum_review(1, "Prime HCF/LCM, Signed Rationals, Scale Drawings, Travel Graphs & Reverse Percentages", "Chapters 1\u20134 Synthesis", "Number", [1, 2, 3, 4]),
    _build_cum_review(2, "HCF Factorisation, Flowcharts, Inequalities, Linear Sequences & Straight-Line Graphs", "Chapters 5\u20137 Synthesis", "Algebra", [5, 6, 7]),
    _build_cum_review(3, "Deductive Proofs, Compass Constructions, Bearings, Circles, Cylinders & Transformations", "Chapters 8\u201311 Synthesis", "Geometry and Trigonometry", [8, 9, 10, 11]),
    _build_cum_review(4, "Sampling, Grouped Data, Quartiles, Box Plots, Venn Diagrams & Tree Diagrams", "Chapters 11\u201313 Synthesis", "Statistics and Probability", [11, 12, 13]),
]

_MK = [
    _build_mock_exam(
        1,
        "Paper 1 \u2014 Non-Calculator Deductive & Algebraic Reasoning Examination",
        75,
        "**Calculator NOT permitted.** Answer all `16` questions (`50` marks total). Give circle/cylinder answers in exact `\u03c0` form where appropriate and show full algebraic/geometric steps.",
        100,
    ),
    _build_mock_exam(
        2,
        "Paper 2 \u2014 Extended Modelling, Investigation & Statistical Reasoning Examination",
        90,
        "**Scientific calculator permitted.** Answer all `16` questions (`50` marks total) integrating Criteria A, B, C, and D across all `13` MYP 2 chapters.",
        300,
    ),
]

CUMULATIVE_REVIEWS = [{k: v for k, v in r.items() if k != "_raw"} for r in _CR]
MOCK_EXAMS = [{k: v for k, v in m.items() if k != "_raw"} for m in _MK]

FORMULA_BANK = [
    {
        "branch": "Number",
        "title": "Prime HCF/LCM, Scale Factors, Compound Measures, Variation & Financial Multipliers",
        "rows": [
            ["Prime `HCF` & `LCM`", "`HCF` = min prime powers; `LCM` = max prime powers; `HCF(a,b)\u00d7LCM(a,b) = ab`"],
            ["Map & Area/Volume Scale", "Linear `1 : n \u21d2` Area `1 : n^2 \u21d2` Volume `1 : n^3`"],
            ["Speed, Density, Pressure", "`v = d/t` (`1 m/s = 3.6 km/h`),   `\u03c1 = m/V`,   `P = F/A` (`Pa`)"],
            ["Direct & Inverse Variation", "Direct `y = kx` (`y/x = k`);   Inverse `xy = k` (`y = k/x`)"],
            ["Negative Exponents", "`a^{-n} = 1/a^n`,   `(a/b)^{-n} = (b/a)^n` (`a, b \u2260 0`)"],
            ["`% Error` & Reverse `%`", "`% Error = (|v_A - v_E|/|v_E|)\u00d7100%`;   `Original = New \u00f7 (1 \u00b1 r/100)`"],
            ["Simple Interest", "`I = (P \u00b7 r \u00b7 t) / 100`,   `A = P(1 + rt/100)`"],
        ],
    },
    {
        "branch": "Algebra",
        "title": "Factorisation, Linear Inequalities, Arithmetic `nth` Term & Straight-Line Graphs",
        "rows": [
            ["Monomial Powers & HCF", "`(cx^m y^n)^p = c^p x^{mp} y^{np}`;   `ab + ac \u2261 a(b + c)`"],
            ["Inequality Sign Reversal", "If `a < b` and `c < 0`, then `ac > bc` and `a/c > b/c`"],
            ["Arithmetic `n`-th Term", "Constant first difference `d \u21d2 u_n = dn + (u_1 - d)`"],
            ["Gradient & Straight Line", "`m = (y_2 - y_1)/(x_2 - x_1)`;   `y = mx + c`;   parallel `\u21d4 m_1 = m_2`"],
            ["Horizontal & Vertical", "Horizontal `y = k` (`m = 0`);   Vertical `x = h` (`m` undefined)"],
        ],
    },
    {
        "branch": "Geometry and Trigonometry",
        "title": "Bearings, Constructions, Circles, Cylinders, Euler's Theorem & Transformations",
        "rows": [
            ["Bearings & Polygons", "Back-bearing `= \u03b8 \u00b1 180\u00b0`;   regular `n`-gon `\u03b8_e = 360\u00b0/n`, `\u03b8_i = 180\u00b0 - 360\u00b0/n`"],
            ["Equidistant Loci", "From `A, B`: perpendicular bisector of `AB`;   From `OX, OY`: angle bisector"],
            ["Trapezium & Kite", "`A_{trapezium} = (1/2)(a + b)h`;   `A_{kite} = (1/2) d_1 d_2`"],
            ["Circle & Annulus", "`C = 2\u03c0r = \u03c0d`,   `A = \u03c0r^2`,   `A_{annulus} = \u03c0(R^2 - r^2)`"],
            ["Euler & Cylinder 3D", "`V - E + F = 2`;   `V_{cyl} = \u03c0r^2h`,   `TSA_{cyl} = 2\u03c0r^2 + 2\u03c0rh`"],
            ["Transformations", "`y=x: (y,x)`; `90\u00b0` cw `(y,-x)`, acw `(-y,x)`; Enlargement `P' = C + k(P-C)`, `A' = k^2 A`"],
        ],
    },
    {
        "branch": "Statistics and Probability",
        "title": "Pie Sectors, Grouped Mean, Quartiles, Box Plots, Venn Sets & Compound Probability",
        "rows": [
            ["Pie-Chart Angle & Grouped Mean", "`\u03b8 = (f / N) \u00d7 360\u00b0`;   `x\u0304 \u2248 (\u03a3 f \u00b7 midpoint) / (\u03a3 f)`"],
            ["Quartiles & Outliers", "`IQR = Q_3 - Q_1`;   outlier fences `Q_1 - 1.5\u00b7IQR` and `Q_3 + 1.5\u00b7IQR`"],
            ["Venn & Compound Probability", "`P(A \u222a B) = P(A) + P(B) - P(A \u2229 B)`;   Independent `P(A \u2229 B) = P(A)P(B)`"],
        ],
    },
]

EXTRAS_ANSWERS = [
    *[[f"Cumulative Review {i+1}", _fmt_short_block(r["_raw"])] for i, r in enumerate(_CR)],
    *[[f"Mock Exam {i+1} (Full Mark Scheme)", _fmt_full_block(m["_raw"], prefix=f"M{i+1}.Q")] for i, m in enumerate(_MK)],
]
