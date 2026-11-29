"""Back-Matter Flagship Suite for MYP Mathematics 3: 4 Cumulative Reviews, 2 Full Mock Exams, Formula Bank & Verified Mark Schemes."""
from qgen_myp3 import CH_GEN_MAP
from chapter_builder import _fmt_short_block, _fmt_full_block


def _build_cum_review(idx, title, chapters_covered, branch, ch_list):
    items = []
    for j in range(20):
        ch = ch_list[j % len(ch_list)]
        qd, sa, fs = CH_GEN_MAP[ch](ch * 10000 + idx * 100 + j)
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
        ch = (j + (idx - 1) * 5) % 12 + 1
        qd, sa, fs = CH_GEN_MAP[ch](ch * 20000 + seed_offset + j, marks=mk)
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
    _build_cum_review(1, "Fractional Indices, Standard Form, Surds, Bounds & Compound Finance", "Chapters 1\u20133 Synthesis", "Number", [1, 2, 3]),
    _build_cum_review(2, "Factorising Quadratics, Simultaneous Systems, Regions & Parabolas", "Chapters 4\u20136 Synthesis", "Algebra", [4, 5, 6]),
    _build_cum_review(3, "Perpendicular Loci, Congruence, Similarity, 3D Pythagoras & Trigonometry", "Chapters 7\u201310 Synthesis", "Geometry and Trigonometry", [7, 8, 9, 10]),
    _build_cum_review(4, "Cumulative Frequency, Unequal Histograms, Scatter & Conditional Probability", "Chapters 10\u201312 Synthesis", "Statistics and Probability", [10, 11, 12]),
]

_MK = [
    _build_mock_exam(
        1,
        "Paper 1 \u2014 Non-Calculator Exact Surds, Algebra & Geometric Proof Examination",
        75,
        "**Calculator NOT permitted.** Answer all `16` questions (`50` marks total). Give answers in exact standard, surd, or rational form where appropriate.",
        100,
    ),
    _build_mock_exam(
        2,
        "Paper 2 \u2014 Extended Modelling, Trigonometry, Statistics & Probability Examination",
        90,
        "**Scientific calculator permitted (ensure DEGREE mode!).** Answer all `16` questions (`50` marks total) spanning Criteria A, B, C, and D across all `12` MYP 3 chapters.",
        300,
    ),
]

CUMULATIVE_REVIEWS = [{k: v for k, v in r.items() if k != "_raw"} for r in _CR]
MOCK_EXAMS = [{k: v for k, v in m.items() if k != "_raw"} for m in _MK]

FORMULA_BANK = [
    {
        "branch": "Number",
        "title": "Rational Indices, Standard Form, Surds, Bounds & Compound Finance",
        "rows": [
            ["Rational Exponents", "`a^{m/n} = (\u207f\u221aa)^m`,   `a^{-m/n} = 1 / (\u207f\u221aa)^m` (`a > 0`)"],
            ["Standard Form", "`A \u00d7 10^n` with `1 \u2264 A < 10` and `n \u2208 \u2124`"],
            ["Surds & Conjugates", "`\u221a(ab) = \u221aa\u221ab`;   `(a - \u221ab)(a + \u221ab) = a^2 - b`"],
            ["Propagated Bounds", "`UB(x - y) = UB(x) - LB(y)`;   `UB(x / y) = UB(x) / LB(y)`"],
            ["Compound & Decay", "`A = P(1 + r/(100k))^{kn}`;   Depreciation `V = V_0(1 - r/100)^n`"],
        ],
    },
    {
        "branch": "Algebra",
        "title": "Quadratic Factorisation, Simultaneous Systems & Parabolas",
        "rows": [
            ["Special Quadratics", "`(a \u00b1 b)^2 \u2261 a^2 \u00b1 2ab + b^2`;   `a^2 - b^2 \u2261 (a - b)(a + b)`"],
            ["Zero-Product Law", "`AB = 0 \u21d4 A = 0` or `B = 0` (always rearrange to `RHS = 0` first)"],
            ["Quadratic & Geometric Seq", "`u_n = an^2 + bn + c` (`2nd diff = 2a`);   `u_n = u_1 r^{n-1}`"],
            ["Parabola Symmetry", "`y = ax^2 + bx + c`: axis of symmetry `x = (r_1 + r_2)/2 = -b/(2a)`"],
        ],
    },
    {
        "branch": "Geometry and Trigonometry",
        "title": "Coordinate Geometry, Congruence, Similarity, 3D Pythagoras & Trig",
        "rows": [
            ["Distance, Midpoint, `\u22a5`", "`d = \u221a((\u0394x)^2 + (\u0394y)^2)`;   `M = ((x_1+x_2)/2, (y_1+y_2)/2)`;   `m_1 m_2 = -1`"],
            ["Congruence & Similarity", "`SSS, SAS, ASA/AAS, RHS`;   Similar `k \u21d2` Area `k^2 \u21d2` Volume `k^3`"],
            ["Pythagoras 2D & 3D", "`a^2 + b^2 = c^2`;   Cuboid space diagonal `d = \u221a(l^2 + w^2 + h^2)`"],
            ["Right-Angled Trig", "`sin \u03b8 = O/H`,   `cos \u03b8 = A/H`,   `tan \u03b8 = O/A`;   `sin^2\u03b8 + cos^2\u03b8 = 1`"],
            ["Exact Special Angles", "`30\u00b0: (1/2, \u221a3/2, 1/\u221a3)`;  `45\u00b0: (\u221a2/2, \u221a2/2, 1)`;  `60\u00b0: (\u221a3/2, 1/2, \u221a3)`"],
        ],
    },
    {
        "branch": "Statistics and Probability",
        "title": "Ogives, Frequency Density, Scatter & Conditional Probability",
        "rows": [
            ["Histogram Density", "`Frequency Density = Frequency / Class Width` (`Area = Frequency`)"],
            ["Conditional Probability", "`P(A \u2223 B) = P(A \u2229 B) / P(B)`;   Independent `\u21d4 P(A \u2229 B) = P(A)P(B)`"],
            ["3-Set Inclusion–Exclusion", "`n(A\u222aB\u222aC) = n(A)+n(B)+n(C)-n(A\u2229B)-n(A\u2229C)-n(B\u2229C)+n(A\u2229B\u2229C)`"],
        ],
    },
]

EXTRAS_ANSWERS = [
    *[[f"Cumulative Review {i+1}", _fmt_short_block(r["_raw"])] for i, r in enumerate(_CR)],
    *[[f"Mock Exam {i+1} (Full Mark Scheme)", _fmt_full_block(m["_raw"], prefix=f"M{i+1}.Q")] for i, m in enumerate(_MK)],
]
