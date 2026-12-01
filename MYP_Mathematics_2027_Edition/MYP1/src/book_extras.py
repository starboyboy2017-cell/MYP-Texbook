"""Back-Matter Flagship Suite for MYP Mathematics 1: 4 Cumulative Reviews, 2 Full Mock Exams, Formula Bank & Verified Mark Schemes."""
from qgen_myp1 import CH_GEN_MAP, unique_draw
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
    marks_list = [2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4, 4, 4, 3, 4]  # sum = 50 marks
    items = []
    for j, mk in enumerate(marks_list):
        ch = (j + (idx - 1) * 5) % 14 + 1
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
    _build_cum_review(1, "Place Value, Scales, Time, Directed Numbers, Powers & BIDMAS", "Chapters 1\u20133 Synthesis", "Number", [1, 2, 3]),
    _build_cum_review(2, "Prime Factorisation, Rational Operations, Percentages & Ratios", "Chapters 4\u20136 Synthesis", "Number", [4, 5, 6]),
    _build_cum_review(3, "Flowcharts, Sequences, Equations, Angles, Prisms & Transformations", "Chapters 7\u201311 Synthesis", "Geometry and Trigonometry", [7, 8, 9, 10, 11]),
    _build_cum_review(4, "Sets, Venn Surveys, Pictograms, Line Graphs, Averages & Probability", "Chapters 12\u201314 Synthesis", "Statistics and Probability", [12, 13, 14]),
]

_MK = [
    _build_mock_exam(
        1,
        "Paper 1 \u2014 Non-Calculator Foundation & Reasoning Examination",
        75,
        "**Calculator NOT permitted.** Answer all `16` questions (`50` marks total). Show full working, units, and geometric/logical reasons on every multi-mark question.",
        100,
    ),
    _build_mock_exam(
        2,
        "Paper 2 \u2014 Extended Modelling, Investigation & Problem-Solving Examination",
        90,
        "**Scientific calculator permitted.** Answer all `16` questions (`50` marks total) spanning Criteria A, B, C, and D across all `14` MYP 1 chapters.",
        300,
    ),
]

CUMULATIVE_REVIEWS = [{k: v for k, v in r.items() if k != "_raw"} for r in _CR]
MOCK_EXAMS = [{k: v for k, v in m.items() if k != "_raw"} for m in _MK]

FORMULA_BANK = [
    {
        "branch": "Number",
        "title": "Place Value, Scales, Directed Numbers, Powers, Primes, Fractions & Percentages",
        "rows": [
            ["Positional Base-10 & Scales", "`\u2026 + d_1\u00b710^1 + d_0\u00b710^0 + d_{-1}\u00b710^{-1}`;   scale step `= \u0394label \u00f7 spaces`"],
            ["Directed Sign Rules", "`a - (-b) = a + b`;  `(-a)(-b) = +ab`;  `(-a)(+b) = -ab`"],
            ["Laws of Indices (`a \u2260 0`)", "`a^m \u00d7 a^n = a^{m+n}`,   `a^m \u00f7 a^n = a^{m-n}`,   `(a^m)^n = a^{mn}`,   `a^0 = 1`"],
            ["Prime Powers & `HCF`/`LCM`", "`n = p_1^{a_1}\u2026p_k^{a_k}` has `(a_1+1)\u2026(a_k+1)` divisors;  `HCF(a,b) \u00d7 LCM(a,b) = ab`"],
            ["Fraction Arithmetic", "`a/b \u00b1 c/d = (ad \u00b1 bc)/(bd)`;   `(a/b)\u00d7(c/d) = (ac)/(bd)`;   `(a/b)\u00f7(c/d) = (ad)/(bc)`"],
            ["Decimal Termination", "Irreducible `a/b` terminates in base-10 iff every prime factor of `b` lies in `{2, 5}`"],
            ["Percentages & Ratios", "Multiplier `= 1 \u00b1 p/100`;  `% change = ((New - Old)/Old)\u00d7100%`;  ratio `a:b \u21d2` shares `a/(a+b), b/(a+b)`"],
        ],
    },
    {
        "branch": "Algebra",
        "title": "Flowcharts, Linear Sequences, Distributive Expansion & Equation Solving",
        "rows": [
            ["Arithmetic `n`-th Term", "`u_n = u_1 + (n - 1)d = dn + (u_1 - d)` where `d = u_{n+1} - u_n`"],
            ["Triangular Numbers", "`T_n = 1 + 2 + \u2026 + n = n(n + 1)/2`"],
            ["Distributive Law", "`a(b + c) \u2261 ab + ac`   and   `-a(b - c) \u2261 -ab + ac`"],
            ["Balance Equivalence", "`LHS = RHS \u21d4 LHS \u00b1 k = RHS \u00b1 k \u21d4 c\u00b7LHS = c\u00b7RHS` (`c \u2260 0`)"],
        ],
    },
    {
        "branch": "Geometry and Trigonometry",
        "title": "Angle Theorems, 2D/3D Mensuration, Coordinates & Isometric Transformations",
        "rows": [
            ["Line, Point & Parallel", "Straight line `= 180\u00b0`; point `= 360\u00b0`; corresponding (`=`), alternate (`=`), co-interior (`180\u00b0`)"],
            ["Triangles & `n`-gons", "Triangle sum `= 180\u00b0`, ext `= a + b`;  convex `n`-gon interior sum `= (n-2)\u00d7180\u00b0`"],
            ["2D Area & 3D Prisms", "`A_{para} = bh`, `A_{tri} = (1/2)bh`; `TSA_{cuboid} = 2(lw+lh+wh)`; `V_{prism} = A_{cross}\u00d7L`; `1 m^3 = 1,000 L`"],
            ["Coordinates & Isometries", "`M = ((x_1+x_2)/2,(y_1+y_2)/2)`; `x`-axis `(x,-y)`, `y`-axis `(-x,y)`; `90\u00b0` cw `(y,-x)`, `180\u00b0` `(-x,-y)`"],
        ],
    },
    {
        "branch": "Statistics and Probability",
        "title": "Set Algebra, Pictograms/Pie Charts, Averages & Introductory Probability",
        "rows": [
            ["Sets & Inclusion\u2013Exclusion", "`n(A') = n(U) - n(A)`;   `n(A \u222a B) = n(A) + n(B) - n(A \u2229 B)`;   subsets `= 2^n`"],
            ["Pie Angle & Mean", "`\u03b8 = (f / N) \u00d7 360\u00b0`;   `x\u0304 = (\u03a3fx)/(\u03a3f)`;   `Range = max - min`"],
            ["Probability & Expectation", "`P(A) = n(A)/n(S)`,   `P(A') = 1 - P(A)`,   `E = N \u00d7 P(A)`"],
        ],
    },
]

EXTRAS_ANSWERS = [
    *[[f"Cumulative Review {i+1}", _fmt_short_block(r["_raw"])] for i, r in enumerate(_CR)],
    *[[f"Mock Exam {i+1} (Full Mark Scheme)", _fmt_full_block(m["_raw"], prefix=f"M{i+1}.Q")] for i, m in enumerate(_MK)],
]
