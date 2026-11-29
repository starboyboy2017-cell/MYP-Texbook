"""Back-Matter Flagship Suite for MYP Mathematics 4 (16 Chapters · Standard + [EXTENDED]):
4 Cumulative Reviews, 2 Full Mock Examinations, Formula Bank & Verified Mark Schemes.
"""
from qgen_myp4 import CH_GEN_MAP, unique_draw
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
    marks_list = [2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4, 4, 4, 3, 4]  # 50 marks across all 16 chapters
    items = []
    for j, mk in enumerate(marks_list):
        ch = (j + (idx - 1) * 5) % 16 + 1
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
    _build_cum_review(1, "Sets, Venn Logic, Standard Form, Surds, Bounds, Proportion & EAR Finance", "Chapters 1\u20134 Synthesis", "Number", [1, 2, 3, 4]),
    _build_cum_review(2, "Coordinate Geometry, Linear Systems, Inequalities, Quadratics, Functions & Sequences", "Chapters 5\u20139 Synthesis", "Algebra", [5, 6, 7, 8, 9]),
    _build_cum_review(3, "Similarity, Circle Theorems, 3D & Non-Right Trigonometry and Curved Mensuration", "Chapters 10\u201312 Synthesis", "Geometry and Trigonometry", [10, 11, 12]),
    _build_cum_review(4, "Stratified Sampling, Scatter Best-Fit, Sample Spaces, Bayes Trees, Networks & Community Project", "Chapters 13\u201316 Synthesis", "Statistics and Probability", [13, 14, 15, 16]),
]

_MK = [
    _build_mock_exam(
        1,
        "Paper 1 \u2014 Standard & [EXTENDED] Sets, Algebraic Proof, Linear/Quadratic Functions & Circle Theorems",
        90,
        "**Answer all `16` questions (`50` marks total).** Items tagged **`[EXTENDED]`** assess Extended-pathway depth alongside full Standard mastery.",
        100,
    ),
    _build_mock_exam(
        2,
        "Paper 2 \u2014 Standard & [EXTENDED] Financial Modelling, 3D & Non-Right Trigonometry, Scatter & Probability",
        105,
        "**Scientific/graphic calculator permitted (DEGREE mode!).** Answer all `16` questions (`50` marks total) spanning Criteria A, B, C, and D across Chapters `1\u201316`.",
        300,
    ),
]

CUMULATIVE_REVIEWS = [{k: v for k, v in r.items() if k != "_raw"} for r in _CR]
MOCK_EXAMS = [{k: v for k, v in m.items() if k != "_raw"} for m in _MK]

FORMULA_BANK = [
    {
        "branch": "Number",
        "title": "Sets, Venn Diagrams, Standard Form, Surds, Bounds, Proportion & Finance",
        "rows": [
            ["Sets & Inclusion–Exclusion", "`n(A\u222aB) = n(A)+n(B)-n(A\u2229B)`;   `(A\u222aB)' = A'\u2229B'`, `(A\u2229B)' = A'\u222aB'`"],
            ["Standard Form & Surds", "`A \u00d7 10^k` (`1 \u2264 |A| < 10`);   `[EXT] p/(q \u00b1 r\u221as) = p(q \u2213 r\u221as)/(q^2 - r^2 s)`"],
            ["Direct & Inverse Proportion", "`y = kx^n` (`y/x^n = k`);   `y = k/x^n` (`x^n y = k`)"],
            ["EAR, Fisher & Amortisation", "`[EXT] EAR = ((1 + r_{nom}/(100k))^k - 1)\u00d7100%`;   `B_{n+1} = B_n(1+r) - M`"],
        ],
    },
    {
        "branch": "Algebra",
        "title": "Coordinate Lines, Systems, Inequalities, Quadratics, Functions, Sequences & Networks",
        "rows": [
            ["Coordinate Geometry", "`d = \u221a((\u0394x)^2+(\u0394y)^2)`, `M = ((x_1+x_2)/2, (y_1+y_2)/2)`, `m_1 = m_2` (`\u2225`), `m_1 m_2 = -1` (`\u22a5`)"],
            ["Linear & Compound Inequalities", "`Ax + By + C = 0`;   dividing by `< 0` reverses `< \u2194 >`"],
            ["Vertex & Quadratic Formula", "`a(x - h)^2 + k`;   `x = (-b \u00b1 \u221a(b^2 - 4ac)) / (2a)` (`\u0394 = b^2 - 4ac`)"],
            ["Hyperbola, Exp & Sequences", "`y = a/(x - h) + q`; `y = kb^x + c`; `u_n = u_1+(n-1)d`; `an^2+bn+c`; `u_1 r^{n-1}`"],
            ["Graph Theory `[EXT]`", "`\u03a3 deg(v) = 2|E|`;  Eulerian: `0` odd (circuit), `2` odd (trail);  `MST = |V|-1` edges"],
        ],
    },
    {
        "branch": "Geometry and Trigonometry",
        "title": "Similarity, Circle Theorems, 3D & Non-Right Trigonometry and Curved Solids",
        "rows": [
            ["Similarity & Circle Theorems", "`Area' = k^2 Area, V' = |k|^3 V`;  `\u2220AOB = 2\u2220APB`, `\u2220semicircle = 90\u00b0`, `OT \u22a5 tangent`, `PA = PB`"],
            ["Non-Right Trig `[EXT]`", "`Area = (1/2)ab sin C`;   `a/sin A = b/sin B`;   `c^2 = a^2 + b^2 - 2ab cos C`"],
            ["Sector & Segment `[EXT]`", "`Arc = (\u03b8/360)2\u03c0r`, `A_{sec} = (\u03b8/360)\u03c0r^2`;   `A_{seg} = A_{sec} - (1/2)r^2 sin \u03b8`"],
            ["Cone, Sphere & Hemisphere", "`Cone: V=(1/3)\u03c0r^2h, CSA=\u03c0rl`;  `Sphere: V=(4/3)\u03c0r^3, SA=4\u03c0r^2`;  `Solid Hemi TSA=3\u03c0r^2`"],
        ],
    },
    {
        "branch": "Statistics and Probability",
        "title": "Stratified Sampling, Outliers, Scatter Best-Fit, Sample Spaces & Bayes Trees",
        "rows": [
            ["Stratified, Outliers & Scatter", "`n_i = (N_i/N)n`;   Tukey `[Q_1 - 1.5 IQR, Q_3 + 1.5 IQR]`;   best-fit passes through `(x\u0304, y\u0304)`"],
            ["Addition & Conditional Rules", "`P(A \u222a B) = P(A) + P(B) - P(A \u2229 B)`;   `P(A \u2223 B) = P(A \u2229 B) / P(B)`"],
            ["Bayes & Expected Value", "`P(D \u2223 +) = P(D)P(+ \u2223 D) / [P(D)P(+ \u2223 D) + P(D')P(+ \u2223 D')]`;   `E(X) = \u03a3 x_i P(X = x_i)`"],
        ],
    },
]

EXTRAS_ANSWERS = [
    *[[f"Cumulative Review {i+1}", _fmt_short_block(r["_raw"])] for i, r in enumerate(_CR)],
    *[[f"Mock Exam {i+1} (Full Mark Scheme)", _fmt_full_block(m["_raw"], prefix=f"M{i+1}.Q")] for i, m in enumerate(_MK)],
]
