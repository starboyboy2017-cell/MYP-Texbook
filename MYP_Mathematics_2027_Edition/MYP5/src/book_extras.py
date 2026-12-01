"""Back-Matter Flagship Suite for MYP Mathematics 5 (17 Chapters · Standard + [EXTENDED] + Personal Project & eAssessment):
4 Cumulative Reviews, 2 Full On-Screen Mock eAssessments, Master Formula Bank & Verified Mark Schemes.
"""
from qgen_myp5 import CH_GEN_MAP, draw_unique_ch
from chapter_builder import _fmt_short_block, _fmt_full_block


def _build_cum_review(idx, title, chapters_covered, branch, ch_list):
    items = []
    for j in range(20):
        ch = ch_list[j % len(ch_list)]
        qd, sa, fs = draw_unique_ch(ch, ch * 10000 + idx * 100 + j)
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
    marks_list = [2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4, 4, 4, 3, 4]  # 50 marks (16 structured items)
    items = []
    for j, mk in enumerate(marks_list):
        ch = (j + (idx - 1) * 7) % 17 + 1
        qd, sa, fs = draw_unique_ch(ch, ch * 20000 + seed_offset + j, marks=mk)
        qcopy = dict(qd)
        task_lbl = "Task 1 (Crit A/C)" if j < 8 else ("Task 2 (Crit B/C)" if j < 12 else "Task 3 (Crit D/C)")
        qcopy["q"] = f"**[Mock {idx} \u00b7 Q{j+1} \u00b7 {task_lbl}]** {qd['q']}"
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
    _build_cum_review(1, "Sets, Venn Diagrams, Surds, Bounds, Variation, Exponentials & Logarithms", "Chapters 1\u20133 Synthesis", "Number", [1, 2, 3]),
    _build_cum_review(2, "Quadratics, Polynomials, Functions, Sequences, Series & Optimization", "Chapters 4\u20139 Synthesis", "Algebra", [4, 5, 6, 7, 8, 9]),
    _build_cum_review(3, "2D/3D Coordinates, Similarity, Mensuration, Circle Theorems, Trig, Radians & Vectors", "Chapters 10\u201313 Synthesis", "Geometry and Trigonometry", [10, 11, 12, 13]),
    _build_cum_review(4, "Box Plots, Ogives, SD, Regression, Full Probability, Combinatorics, Calculus & eAssessment", "Chapters 14\u201317 Synthesis", "Statistics and Probability", [14, 15, 16, 17]),
]

_MK = [
    _build_mock_exam(
        1,
        "Mock On-Screen eAssessment 1 \u2014 MYP 5 Standard & [EXTENDED] Core Mastery (Tasks 1\u20133)",
        120,
        "**Answer all `16` structured items (`50` marks core paper; pair with `Mock 2` for a `100`-mark `2`-hour simulation).** Items tagged **`[EXTENDED]`** assess Extended-pathway depth alongside full Standard mastery across Chapters `1\u201317`.",
        100,
    ),
    _build_mock_exam(
        2,
        "Mock On-Screen eAssessment 2 \u2014 MYP 5 Extended & Diploma Bridge Synthesis (Tasks 1\u20133)",
        120,
        "**Check `DEG` vs `RAD` mode before every trigonometric calculation!** Answer all `16` items (`50` marks) spanning Criteria A, B, C, and D across Chapters `1\u201317`.",
        300,
    ),
]

CUMULATIVE_REVIEWS = [{k: v for k, v in r.items() if k != "_raw"} for r in _CR]
MOCK_EXAMS = [{k: v for k, v in m.items() if k != "_raw"} for m in _MK]

FORMULA_BANK = [
    {
        "branch": "Number",
        "title": "Sets, Venn Diagrams, Exponents, Surds, Bounds, Variation & Logarithms",
        "rows": [
            ["Sets, De Morgan & 3-Set Venn", "`(A \u222a B)' = A' \u2229 B'`;  `n(A\u222aB\u222aC) = \u03a3 n(A) - \u03a3 n(A\u2229B) + n(A\u2229B\u2229C)`;  Interval `[a, b)`"],
            ["Exponents, Surds & Bounds `[EXT]`", "`a^{m/n} = (\u207f\u221aa)^m`;  Conjugate `(a+b\u221ad)(a-b\u221ad) = a^2 - b^2d`;  `UB(x/y) = UB_x / LB_y`"],
            ["Direct, Inverse & Joint Variation", "`y = kx^n`;   `y = k / x^n`;   `[EXT] z = k x^p / y^q`;   Log\u2013log: `log y = n log x + log k`"],
            ["Exponentials & Half-Life", "`f(x) = k a^x + c` (`HA y = c`);  `P(t) = P_0 e^{kt}`;  Half-life `T_{1/2} = ln(2) / k`"],
            ["Laws of Logarithms `[EXT]`", "`y = log_a x \u21d4 a^y = x`;  `log_a(xy) = log_a x + log_a y`;  `log_a(x^p) = p log_a x`;  `log_b x = ln x / ln b`"],
        ],
    },
    {
        "branch": "Algebra",
        "title": "Quadratics, Polynomials, Functions, Sequences, Series, Optimization & Calculus",
        "rows": [
            ["Quadratics & Discriminant `[EXT]`", "`x = (-b \u00b1 \u221a\u0394)/(2a)`, `\u0394 = b^2 - 4ac`;  Vertex `a(x-h)^2 + k` (`h = -b/(2a)`);  Vieta `r_1+r_2 = -b/a, r_1 r_2 = c/a`"],
            ["Remainder, Factor & Rational `[EXT]`", "`P(x) \u2261 (x-a)Q(x) + P(a)`;  Factor iff `P(a)=0`;  `f(x)=(ax+b)/(cx+d)` has VA `x=-d/c`, HA `y=a/c`"],
            ["Transformations, Composites & Inverses", "`y = a f(b(x-h))+k \u2192 (x/b + h, ay + k)`;  `[EXT] (f \u2218 g)(x)=f(g(x))`;  `Dom(f^{-1})=Ran(f)`"],
            ["Number Sequences (`AP, QP, GP`)", "`AP: u_n = u_1+(n-1)d`;  `QP: an^2+bn+c` (`2a = \u0394^2`);  `GP: u_n = u_1 r^{n-1}`;  Finance `V_t = P(1 \u00b1 i)^t`"],
            ["Arithmetic & Geometric Series", "`S_n = (n/2)(2u_1 + (n-1)d)`;  `S_n = u_1(r^n - 1)/(r - 1)`;  `[EXT] S_\u221e = u_1/(1 - r)` (`|r| < 1`)"],
            ["Derivatives & Stationary Points `[EXT]`", "`f'(x) = lim_{h\u21920}[f(x+h)-f(x)]/h`;  `d/dx(ax^n) = nax^{n-1}`;  Normal `m_N = -1/f'(x_0)`;  `v=s'(t), a=v'(t)`"],
        ],
    },
    {
        "branch": "Geometry and Trigonometry",
        "title": "2D/3D Coordinates, Similarity, 3D Solids, Circle Theorems, Trig, Radians & Vectors",
        "rows": [
            ["2D/3D Coordinates & Similarity", "`d = \u221a(\u0394x^2 + \u0394y^2 [+ \u0394z^2])`;  Perp `m_1 m_2 = -1`;  Similarity: `Area' / Area = k^2`, `Vol' / Vol = k^3`"],
            ["3D Tapered & Curved Mensuration", "`V_{pyr/cone} = (1/3)A h`;  `SA_{cone} = \u03c0rl + \u03c0r^2`;  `V_{sph} = (4/3)\u03c0r^3`;  `SA_{sph} = 4\u03c0r^2` (`solid hemi 3\u03c0r^2`)"],
            ["Circle Theorems & Power `[EXT]`", "`\u2220AOB = 2\u2220APB`;  Cyclic `\u03b1+\u03b2=180\u00b0`;  Alt. Segment `\u2220BAQ=\u2220ACB`;  `PA\u00b7PB = PC\u00b7PD = PT^2`"],
            ["Sine, Cosine, Radians & Identities", "`a/sin A = b/sin B`;  `c^2 = a^2+b^2-2ab cos C`;  `s = r\u03b8, A = (1/2)r^2\u03b8`;  `sin^2\u03b8 + cos^2\u03b8 = 1`"],
            ["Vectors & `2 \u00d7 2` Matrices `[EXT]`", "`AB = b - a`;  `u\u00b7v = |u||v|cos \u03b8`;  `det(M) = ad - bc` (`Area' = |det M| Area`);  `M^{-1} = (1/det M)[[d,-b],[-c,a]]`"],
        ],
    },
    {
        "branch": "Statistics and Probability",
        "title": "Univariate Distributions, SD, Regression, Normal Curve, Probability & Combinatorics",
        "rows": [
            ["Box Plots, Ogives & Histograms", "`IQR = Q_3 - Q_1`;  Outliers `< Q_1 - 1.5 IQR` or `> Q_3 + 1.5 IQR`;  `[EXT] FD = Frequency / Width`"],
            ["Standard Deviation & Regression", "`\u03c3 = \u221a(\u03a3 fx^2 / N - \u03bc^2)`;  `\u03c3_{ax+b} = |a|\u03c3_x`;  Regression `y\u0302 = a + bx` through `(x\u0304, y\u0304)`;  `[EXT] z = (x-\u03bc)/\u03c3`"],
            ["Addition, Independence & Expectation", "`P(A\u222aB) = P(A)+P(B)-P(A\u2229B)`;  Mutually excl. `P(A\u2229B)=0`;  Independent `P(A\u2229B)=P(A)P(B)`;  `E(X)=\u03a3 x_i p_i`"],
            ["Conditional Prob & Bayes `[EXT]`", "`P(A \u2223 B) = P(A \u2229 B)/P(B)`;  `P(B_k \u2223 A) = P(B_k)P(A \u2223 B_k)/\u03a3 P(B_i)P(A \u2223 B_i)`;  Parallel `1 - (1-p_1)(1-p_2)`"],
            ["Combinatorics & Binomial `[EXT]`", "`^nP_r = n!/(n-r)!`;  `^nC_r = n!/(r!(n-r)!)`;  `B(n,p)`: `P(X=k) = ^nC_k p^k(1-p)^{n-k}`, `E(X) = np`"],
        ],
    },
]

EXTRAS_ANSWERS = [
    *[[f"Cumulative Review {i+1}", _fmt_short_block(r["_raw"])] for i, r in enumerate(_CR)],
    *[[f"Mock Exam {i+1} (Full Mark Scheme)", _fmt_full_block(m["_raw"], prefix=f"M{i+1}.Q")] for i, m in enumerate(_MK)],
]
