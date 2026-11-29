"""Back-Matter Flagship Suite for MYP Mathematics 4 (14 Chapters · Standard + [EXTENDED]):
4 Cumulative Reviews, 2 Full Mock Examinations, Formula Bank & Verified Mark Schemes.
"""
from qgen_myp4 import CH_GEN_MAP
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
        ch = (j + (idx - 1) * 5) % 14 + 1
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
    _build_cum_review(1, "Number Proof, Surds, Bounds, EAR Finance & Rational Algebra", "Chapters 1\u20133 Synthesis", "Number", [1, 2, 3]),
    _build_cum_review(2, "Completing the Square, Discriminant, Functions, Modulus & Non-Linear Curves", "Chapters 4\u20137 Synthesis", "Algebra", [4, 5, 6, 7]),
    _build_cum_review(3, "Negative Enlargements, Altitude Proofs, 3D Dihedral Trig & Curved Mensuration", "Chapters 8\u201310 Synthesis", "Geometry and Trigonometry", [8, 9, 10]),
    _build_cum_review(4, "Stratified Sampling, Outlier Fences, Bayes Trees, Networks & Community Project", "Chapters 11\u201314 Synthesis", "Statistics and Probability", [11, 12, 13, 14]),
]

_MK = [
    _build_mock_exam(
        1,
        "Paper 1 \u2014 Standard & [EXTENDED] Algebraic Proof, Functions & Exact Geometry Examination",
        90,
        "**Answer all `16` questions (`50` marks total).** Items tagged **`[EXTENDED]`** assess Extended-pathway depth alongside full Standard mastery.",
        100,
    ),
    _build_mock_exam(
        2,
        "Paper 2 \u2014 Standard & [EXTENDED] Modelling, 3D Trigonometry, Statistics & Networks Examination",
        105,
        "**Scientific/graphic calculator permitted (DEGREE mode!).** Answer all `16` questions (`50` marks total) spanning Criteria A, B, C, and D across Chapters `1\u201314`.",
        300,
    ),
]

CUMULATIVE_REVIEWS = [{k: v for k, v in r.items() if k != "_raw"} for r in _CR]
MOCK_EXAMS = [{k: v for k, v in m.items() if k != "_raw"} for m in _MK]

FORMULA_BANK = [
    {
        "branch": "Number",
        "title": "Surd Conjugates, Bounds, Effective Annual Rate & Amortisation",
        "rows": [
            ["Surd Conjugate `[EXT]`", "`p / (q \u00b1 r\u221as) = p(q \u2213 r\u221as) / (q^2 - r^2 s)`"],
            ["Effective Annual Rate `[EXT]`", "`EAR = ((1 + r_{nom}/(100k))^k - 1) \u00d7 100%`"],
            ["Fisher Real Return", "`1 + r_{real} = (1 + r_{nom}) / (1 + i)`;   `PV = A(1 + r/100)^{-n}`"],
            ["Loan Amortisation", "`B_{n+1} = B_n(1 + r) - M` (`amortises iff M > r B_0`)"],
        ],
    },
    {
        "branch": "Algebra",
        "title": "Quadratics, Functions, Modulus, Curves, Sequences & Networks",
        "rows": [
            ["Vertex & Quadratic Formula", "`a(x - h)^2 + k`;   `x = (-b \u00b1 \u221a(b^2 - 4ac)) / (2a)` (`\u0394 = b^2 - 4ac`)"],
            ["Modulus Inequalities `[EXT]`", "`|u| \u2264 d \u21d4 -d \u2264 u \u2264 d`;   `|u| > d \u21d4 u < -d` or `u > d`"],
            ["Hyperbola & Exponential", "`y = a/(x - h) + q` (`x=h, y=q`);   `y = kb^x + c` (`y=c, y(0)=k+c`)"],
            ["Sequences & Steady State", "`u_n = u_1+(n-1)d`;  `an^2+bn+c`;  `u_1 r^{n-1}`;  `[EXT] L = q/(1-p)` (`|p|<1`)"],
            ["Graph Theory `[EXT]`", "`\u03a3 deg(v) = 2|E|`;  Eulerian: `0` odd (circuit), `2` odd (trail);  `MST = |V|-1` edges"],
        ],
    },
    {
        "branch": "Geometry and Trigonometry",
        "title": "Negative Enlargements, Altitude Mean, 3D Trig & Curved Solids",
        "rows": [
            ["Enlargement & Altitude", "`CP' = k \u00b7 CP` (`Area' = k^2 Area`);   `[EXT] h^2 = pq, b^2 = pc, a^2 = qc`"],
            ["Trig Identities & 2-Station", "`sin^2\u03b8 + cos^2\u03b8 \u2261 1`, `tan \u03b8 \u2261 sin \u03b8/cos \u03b8`;   `H = d/(cot \u03b1 - cot \u03b2)`"],
            ["Sector & Segment `[EXT]`", "`Arc = (\u03b8/360)2\u03c0r`, `A_{sec} = (\u03b8/360)\u03c0r^2`;   `A_{seg} = A_{sec} - (1/2)r^2 sin \u03b8`"],
            ["Cone, Sphere & Hemisphere", "`Cone: V=(1/3)\u03c0r^2h, CSA=\u03c0rl`;  `Sphere: V=(4/3)\u03c0r^3, SA=4\u03c0r^2`;  `Solid Hemi TSA=3\u03c0r^2`"],
        ],
    },
    {
        "branch": "Statistics and Probability",
        "title": "Stratified Sampling, Tukey Outliers, Bayes Trees & Expected Value",
        "rows": [
            ["Stratified & Outliers", "`n_i = (N_i/N)n`;   Tukey fences `[Q_1 - 1.5 IQR,  Q_3 + 1.5 IQR]`"],
            ["Bayes & Total Probability", "`P(D \u2223 +) = P(D)P(+ \u2223 D) / [P(D)P(+ \u2223 D) + P(D')P(+ \u2223 D')]`"],
            ["Expected Value & De Morgan", "`E(X) = \u03a3 x_i P(X = x_i)`;   `(A \u222a B)' = A' \u2229 B'`,  `(A \u2229 B)' = A' \u222a B'`"],
        ],
    },
]

EXTRAS_ANSWERS = [
    *[[f"Cumulative Review {i+1}", _fmt_short_block(r["_raw"])] for i, r in enumerate(_CR)],
    *[[f"Mock Exam {i+1} (Full Mark Scheme)", _fmt_full_block(m["_raw"], prefix=f"M{i+1}.Q")] for i, m in enumerate(_MK)],
]
