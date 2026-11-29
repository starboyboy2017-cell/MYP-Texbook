"""Back-Matter Flagship Suite for MYP Mathematics 3 (15 Chapters incl. Community Project):
4 Cumulative Reviews, 2 Full Mock Exams, Formula Bank & Verified Mark Schemes.
"""
from qgen_myp3 import CH_GEN_MAP, unique_draw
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
    marks_list = [2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4, 4, 4, 3, 4]  # 50 marks across all 15 chapters
    items = []
    for j, mk in enumerate(marks_list):
        ch = (j + (idx - 1) * 5) % 15 + 1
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
    _build_cum_review(1, "Sets, Real Numbers, Indices, Standard Form, Surds, Bounds, Proportion & Finance", "Chapters 1\u20134 Synthesis", "Number", [1, 2, 3, 4]),
    _build_cum_review(2, "Formulae, Quadratics, Coordinate Geometry, Simultaneous Systems & Parabolas", "Chapters 5\u20138 Synthesis", "Algebra", [5, 6, 7, 8]),
    _build_cum_review(3, "Congruence, Similarity, Tessellations, 3D Pythagoras, Trig & 3D Curved Mensuration", "Chapters 9\u201312 Synthesis", "Geometry and Trigonometry", [9, 10, 11, 12]),
    _build_cum_review(4, "Sampling, Ogives, Histograms, Scatter, Conditional Probability & Community Project", "Chapters 13\u201315 Synthesis", "Statistics and Probability", [13, 14, 15]),
]

_MK = [
    _build_mock_exam(
        1,
        "Paper 1 \u2014 Non-Calculator Sets, Exact Surds, Algebra, Coordinate Geometry & Proof",
        75,
        "**Calculator NOT permitted.** Answer all `16` questions (`50` marks total). Give answers in exact standard, surd, `\u03c0`, or rational form where appropriate.",
        100,
    ),
    _build_mock_exam(
        2,
        "Paper 2 \u2014 Financial Modelling, Trigonometry, 3D Mensuration, Statistics & Community Project",
        90,
        "**Scientific calculator permitted (ensure DEGREE mode!).** Answer all `16` questions (`50` marks total) spanning Criteria A, B, C, and D across all `15` MYP 3 chapters.",
        300,
    ),
]

CUMULATIVE_REVIEWS = [{k: v for k, v in r.items() if k != "_raw"} for r in _CR]
MOCK_EXAMS = [{k: v for k, v in m.items() if k != "_raw"} for m in _MK]

FORMULA_BANK = [
    {
        "branch": "Number",
        "title": "Sets, Rational Indices, Standard Form, Surds, Bounds & Compound Finance",
        "rows": [
            ["Sets & Inclusion–Exclusion", "`n(A\u222aB) = n(A)+n(B)-n(A\u2229B)`;   `\u2115 \u2282 \u2124 \u2282 \u211a \u2282 \u211d`, `\u211d = \u211a \u222a \u211a'`"],
            ["Rational Exponents & Std Form", "`a^{m/n} = (\u207f\u221aa)^m`;   `A \u00d7 10^n` (`1 \u2264 A < 10, n \u2208 \u2124`)"],
            ["Surds & Bounds", "`\u221a(ab) = \u221aa\u221ab`;   `(a - \u221ab)(a + \u221ab) = a^2 - b`;   `UB(x/y) = UB(x)/LB(y)`"],
            ["Proportion & Compound Finance", "`y = kx`, `xy = k`;   `A = P(1 + r/(100k))^{kn}`;   `V = V_0(1 - r/100)^n`"],
        ],
    },
    {
        "branch": "Algebra",
        "title": "Formulae, Quadratics, Coordinate Geometry, Simultaneous Systems & Parabolas",
        "rows": [
            ["Special Quadratics", "`(a \u00b1 b)^2 \u2261 a^2 \u00b1 2ab + b^2`;   `a^2 - b^2 \u2261 (a - b)(a + b)`"],
            ["Coordinate Geometry", "`d = \u221a((\u0394x)^2 + (\u0394y)^2)`;   `M = ((x_1+x_2)/2, (y_1+y_2)/2)`;   `m_1 m_2 = -1` (`\u22a5`)"],
            ["Zero-Product & Parabolas", "`AB = 0 \u21d4 A=0` or `B=0`;   axis of symmetry `x = (r_1 + r_2)/2 = -b/(2a)`"],
            ["Quadratic & Geometric Seq", "`u_n = an^2 + bn + c` (`2nd diff = 2a`);   `u_n = u_1 r^{n-1}`"],
        ],
    },
    {
        "branch": "Geometry and Trigonometry",
        "title": "Congruence, Similarity, Tessellations, 3D Pythagoras, Trig & Curved Solids",
        "rows": [
            ["Congruence, Similarity & Tiling", "`SSS, SAS, ASA/AAS, RHS`;   `Area' = k^2 A, V' = k^3 V`;   vertex sum `= 360\u00b0`"],
            ["Pythagoras & Right Trig", "`d_{3D} = \u221a(l^2+w^2+h^2)`;   `sin \u03b8 = O/H, cos \u03b8 = A/H, tan \u03b8 = O/A`"],
            ["Arcs, Sectors & Cones", "`L = (\u03b8/360)2\u03c0r`, `A = (\u03b8/360)\u03c0r^2`;   Cone `V = (1/3)\u03c0r^2h`, `CSA = \u03c0rl`"],
            ["Pyramids, Spheres & Capacity", "`Pyramid V = (1/3)Ah`;  `Sphere V = (4/3)\u03c0r^3, SA = 4\u03c0r^2`;  `1 m^3 = 1,000 L`"],
        ],
    },
    {
        "branch": "Statistics and Probability",
        "title": "Sampling, Ogives, Histograms, Scatter, Conditional Probability & Community Project",
        "rows": [
            ["Sampling, Mean & Histograms", "`n_i = (N_i/N)n`;   `x\u0304 \u2248 \u03a3(fm)/\u03a3f`;   `FD = f / width` (`Area = f`)"],
            ["Conditional Probability", "`P(A \u2223 B) = P(A \u2229 B) / P(B)`;   Independent `\u21d4 P(A \u2229 B) = P(A)P(B)`"],
            ["Community Project Break-Even", "`x_{BE} = \u2308 F / (p - v) \u2309`;   `% Change = ((Post - Pre) / Pre) \u00d7 100%`"],
        ],
    },
]

EXTRAS_ANSWERS = [
    *[[f"Cumulative Review {i+1}", _fmt_short_block(r["_raw"])] for i, r in enumerate(_CR)],
    *[[f"Mock Exam {i+1} (Full Mark Scheme)", _fmt_full_block(m["_raw"], prefix=f"M{i+1}.Q")] for i, m in enumerate(_MK)],
]
