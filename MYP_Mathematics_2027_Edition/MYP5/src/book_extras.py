"""Back-Matter Flagship Suite for MYP Mathematics 5 (13 Chapters · Standard + [EXTENDED] + Personal Project & eAssessment):
4 Cumulative Reviews, 2 Full On-Screen Mock eAssessments, Master Formula Bank & Verified Mark Schemes.
"""
from qgen_myp5 import CH_GEN_MAP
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
    marks_list = [2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4, 4, 4, 3, 4]  # 50 marks (16 structured items)
    items = []
    for j, mk in enumerate(marks_list):
        ch = (j + (idx - 1) * 5) % 13 + 1
        qd, sa, fs = CH_GEN_MAP[ch](ch * 20000 + seed_offset + j, marks=mk)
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
    _build_cum_review(1, "Variation, Dimensional Analysis, Logarithms, Continuous Models & Polynomials", "Chapters 1\u20133 Synthesis", "Number", [1, 2, 3]),
    _build_cum_review(2, "Function Transformations, Composites/Inverses, Infinite Series & Optimization", "Chapters 4\u20136 Synthesis", "Algebra", [4, 5, 6]),
    _build_cum_review(3, "Circle-Theorem Proofs, Sine/Cosine Rules, Radians, Waves, Vectors & Matrices", "Chapters 7\u20139 Synthesis", "Geometry and Trigonometry", [7, 8, 9]),
    _build_cum_review(4, "Standard Deviation, Regression, Normal Curve, Bayes, Binomial, Calculus & eAssessment", "Chapters 10\u201313 Synthesis", "Statistics and Probability", [10, 11, 12, 13]),
]

_MK = [
    _build_mock_exam(
        1,
        "Mock On-Screen eAssessment 1 \u2014 MYP 5 Standard & [EXTENDED] Core Mastery (Tasks 1\u20133)",
        120,
        "**Answer all `16` structured items (`50` marks core paper; pair with `Mock 2` for a `100`-mark `2`-hour simulation).** Items tagged **`[EXTENDED]`** assess Extended-pathway depth alongside full Standard mastery.",
        100,
    ),
    _build_mock_exam(
        2,
        "Mock On-Screen eAssessment 2 \u2014 MYP 5 Extended & Diploma Bridge Synthesis (Tasks 1\u20133)",
        120,
        "**Check `DEG` vs `RAD` mode before every trigonometric calculation!** Answer all `16` items (`50` marks) spanning Criteria A, B, C, and D across Chapters `1\u201313`.",
        300,
    ),
]

CUMULATIVE_REVIEWS = [{k: v for k, v in r.items() if k != "_raw"} for r in _CR]
MOCK_EXAMS = [{k: v for k, v in m.items() if k != "_raw"} for m in _MK]

FORMULA_BANK = [
    {
        "branch": "Number",
        "title": "Power Variation, Continuous Growth/Decay & Laws of Logarithms",
        "rows": [
            ["Direct, Inverse & Joint Variation", "`y = kx^n`;   `y = k / x^n`;   `[EXT] z = k x^p / y^q`;   Log\u2013log: `log y = n log x + log k`"],
            ["Continuous Exponential & Half-Life", "`P(t) = P_0 e^{kt}`;   Half-life `T_{1/2} = ln(2) / k` (`k > 0` decay rate)"],
            ["Logarithm Equivalence `[EXT]`", "`y = log_a(x) \u21d4 a^y = x` (`a > 0, a \u2260 1, x > 0`);   `ln x = log_e x`"],
            ["Laws of Logarithms `[EXT]`", "`log_a(xy) = log_a x + log_a y`;  `log_a(x/y) = log_a x - log_a y`;  `log_a(x^p) = p log_a x`;  `log_b x = ln x / ln b`"],
        ],
    },
    {
        "branch": "Algebra",
        "title": "Polynomials, Functions, Series, Optimization & Differential Calculus",
        "rows": [
            ["Remainder, Factor & Rational `[EXT]`", "`P(x) \u2261 (x-a)Q(x) + P(a)`;  Factor iff `P(a)=0`;  `f(x)=(ax+b)/(cx+d)` has VA `x=-d/c`, HA `y=a/c`"],
            ["Transformations, Composites & Inverses", "`y = a f(b(x-h))+k \u2192 (x/b + h, ay + k)`;  `[EXT] (f \u2218 g)(x)=f(g(x))`;  `Dom(f^{-1})=Ran(f)`"],
            ["Arithmetic & Geometric Series", "`S_n = (n/2)(2u_1 + (n-1)d)`;  `S_n = u_1(r^n - 1)/(r - 1)`;  `[EXT] S_\u221e = u_1/(1 - r)` (`|r| < 1`)"],
            ["Derivatives & Stationary Points `[EXT]`", "`f'(x) = lim_{h\u21920}[f(x+h)-f(x)]/h`;  `d/dx(ax^n) = nax^{n-1}`;  Normal `m_N = -1/f'(x_0)`;  `v=s'(t), a=v'(t)`"],
        ],
    },
    {
        "branch": "Geometry and Trigonometry",
        "title": "Circle Theorems, Sine/Cosine Rules, Radians, Waves, Vectors & Matrices",
        "rows": [
            ["Circle Theorems & Power `[EXT]`", "`\u2220AOB = 2\u2220APB`;  Cyclic `\u03b1+\u03b2=180\u00b0`;  Alt. Segment `\u2220BAQ=\u2220ACB`;  `PA\u00b7PB = PC\u00b7PD = PT^2`"],
            ["Sine, Cosine & Triangle Area", "`a/sin A = b/sin B` (`[EXT]` check `180\u00b0-B_1`);  `c^2 = a^2+b^2-2ab cos C`;  `Area = (1/2)ab sin C`"],
            ["Radians & Periodic Waves", "`\u03c0 rad = 180\u00b0`;  `[EXT] s = r\u03b8, A = (1/2)r^2\u03b8`;  `y = a cos(b(t-c))+d` has `P = 2\u03c0/|b|`"],
            ["Vectors & `2 \u00d7 2` Matrices `[EXT]`", "`AB = b - a`;  `u\u00b7v = |u||v|cos \u03b8`;  `det(M) = ad - bc` (`Area' = |det M| Area`);  `M^{-1} = (1/det M)[[d,-b],[-c,a]]`"],
        ],
    },
    {
        "branch": "Statistics and Probability",
        "title": "Standard Deviation, Regression, Normal Curve, Bayes & Combinatorics",
        "rows": [
            ["Standard Deviation & Coding", "`\u03c3 = \u221a(\u03a3 fx^2 / N - \u03bc^2)`;   Under `y = ax + b`: `\u03bc_y = a\u03bc_x + b` and `\u03c3_y = |a|\u03c3_x`"],
            ["Regression & Normal `z`-Scores", "`y\u0302 = a + bx` through `(x\u0304, y\u0304)`, `e = y - y\u0302`;  `[EXT] z = (x - \u03bc)/\u03c3`;  `N(\u03bc,\u03c3^2)`: `68% / 95% / 99.7%`"],
            ["Bayes' Theorem & Reliability", "`P(B_k \u2223 A) = P(B_k)P(A \u2223 B_k)/\u03a3 P(B_i)P(A \u2223 B_i)`;  Series `p_1 p_2`;  Parallel `1 - (1-p_1)(1-p_2)`"],
            ["Combinatorics & Binomial `[EXT]`", "`^nP_r = n!/(n-r)!`;  `^nC_r = n!/(r!(n-r)!)`;  `B(n,p)`: `P(X=k) = ^nC_k p^k(1-p)^{n-k}`, `E(X) = np`"],
        ],
    },
]

EXTRAS_ANSWERS = [
    *[[f"Cumulative Review {i+1}", _fmt_short_block(r["_raw"])] for i, r in enumerate(_CR)],
    *[[f"Mock Exam {i+1} (Full Mark Scheme)", _fmt_full_block(m["_raw"], prefix=f"M{i+1}.Q")] for i, m in enumerate(_MK)],
]
