"""MYP Mathematics 5 — Chapter 05: Polynomials, Remainder & Factor Theorems and Rational Functions [EXTENDED]."""
import diagrams as D
from qgen_myp5 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 5,
    "branch": "Algebra",
    "unit_title": "Higher-Degree Polynomial Structure, Division Theorems & Rational Asymptotes",
    "title": "Polynomials, Remainder & Factor Theorems and Rational Functions [EXTENDED]",
    "kicker": "ALGEBRA  \u00b7  STANDARD & [EXTENDED]  \u00b7  POLYNOMIALS & RATIONAL FUNCTIONS",
    "key_concept": "Logic",
    "related_concepts": "Equivalence, Patterns, Representation",
    "global_context": "Personal and cultural expression",
    "exploration": "metacognition and abstract thinking",
    "soi": "Euclidean division logic connects algebraic factor equivalence to the root multiplicities and asymptotic patterns of polynomial and rational representations.",
    "factual": "How do polynomial division, the Remainder and Factor Theorems, repeated-root tangency, and rational asymptotes (`(ax+b)/(cx+d)`) behave?",
    "conceptual": "Why does the identity `P(x) ≡ (x - a)Q(x) + R` logically prove `P(a) = R` in a single substitution without performing long division?",
    "debatable": "Why does polynomial root-finding succeed by radicals up to degree four yet logically become impossible for general degree five and higher?",
    "concept_link": "Division **logic** links factorised **equivalence** to visual root-and-asymptote **patterns** across higher-degree curve **representations**.",
    "gc_link": "Within **Personal and cultural expression** (*metacognition and abstract thinking*), reasoning from `P(a) = 0` to global curve shape exemplifies abstract mathematical elegance.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (connecting algebraic Remainder Theorem `P(a)` to division identity) & Organisation",
    "intro": (
        "Quadratics have a neat closed formula—what about **cubics, quartics, and rational quotients `P(x)/Q(x)`**? "
        "Chapter 5 links **Standard** graphical behaviour (end behaviour, root multiplicity—crossing vs touching!) "
        "with the **`[EXTENDED]` Polynomial Division Algorithm, Remainder Theorem, Factor Theorem, complete cubic "
        "factorisation, and linear-over-linear rational functions `f(x) = (ax + b)/(cx + d)`**."
    ),
    "objectives": [
        "Sketch cubic and quartic polynomials from factored form, distinguishing **odd multiplicity (crosses axis)** from **even multiplicity (tangent touch)**.",
        "**`[EXTENDED]`** Divide a polynomial `P(x)` by `(x - a)` via long division or comparing coefficients: `P(x) \u2261 (x - a)Q(x) + R`.",
        "**`[EXTENDED]`** Prove and apply the **Remainder Theorem (`R = P(a)`)** and **Factor Theorem (`(x - a)` divides `P(x) \u21d4 P(a) = 0`)** to factorise cubics completely.",
        "**`[EXTENDED]`** Sketch rational functions `f(x) = (ax + b)/(cx + d)`, identifying vertical asymptote `x = -d/c`, horizontal asymptote `y = a/c`, and intercepts.",
    ],
    "prior": "MYP 4 Chapters 3, 4 & 6 (Algebraic fractions, quadratic factorisation & cubic/hyperbola curves)",
    "warmup_diag": lambda c, x, y, w, h: D.curve_graph(c, x, y, w, h, kind="cubic", coeffs=(1, -1, -4, 4), xlim=(-3.2, 3.2), ylim=(-8, 10), label="P(x) = (x+2)(x-1)(x-2)"),
    "warmup_diag_h": 58,
    "explore": {
        "title": "Why Does Dividing `P(x)` by `(x - 3)` Give the EXACT Same Remainder as Simply Plugging in `x = 3`?!",
        "intro": "Write Euclid's Polynomial Division Identity for ANY polynomial `P(x)` divided by linear `(x - a)`:",
        "steps": [
            "**`P(x) \u2261 (x - a) \u00b7 Q(x) + R`**, where remainder `R` is a constant (`degree < 1`)!",
            "Now substitute **`x = a`** into BOTH sides—even without knowing `Q(x)` at all: **`P(a) = (a - a)Q(a) + R = 0 \u00b7 Q(a) + R = R`**!",
            "And when `R = 0`, **`P(a) = 0 \u21d4 P(x) = (x - a)Q(x)`**: roots `x = a` and linear factors `(x - a)` are two faces of the same coin!",
        ],
        "conjecture": "One two-line identity (`P(x) \u2261 (x - a)Q(x) + R`) proves both the **Remainder Theorem** and the **Factor Theorem** for polynomials of ANY degree `n`!",
    },
    "sections": [
        {
            "num": "5.1",
            "title": "Polynomial Degree, End Behaviour & Root Multiplicity",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  STANDARD",
            "paragraphs": [
                "For `P(x) = a_n x^n + \u22ef + a_0` (`a_n \u2260 0`), the leading term **`a_n x^n`** governs end behaviour as `x \u2192 \u00b1\u221e` (`even n`: both ends up if `a_n > 0`, both down if `a_n < 0`; `odd n`: opposite ends). At a factored root `(x - r)^m`:\n"
                "\u2022 **`m = 1` (simple root):** curve **cuts straight through** `(r, 0)`.\n"
                "\u2022 **`m = 2` (double root):** curve **bounces tangentially** off `(r, 0)` without changing sign!\n"
                "\u2022 **`m = 3` (triple inflection root):** curve flattens (`P'(r) = 0`) and **inflects across** `(r, 0)`.",
            ],
            "key_terms": [
                ("Degree `n`", "Highest power of `x` with non-zero leading coefficient `a_n` (`at most n real roots`)."),
                ("Multiplicity `m`", "Exponent of `(x - r)^m` in factored form: odd `m` crosses, even `m` touches."),
            ],
        },
        {
            "num": "5.2",
            "title": "`[EXTENDED]` Polynomial Division & Comparing Coefficients",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  [EXTENDED]",
            "paragraphs": [
                "To divide `P(x)` of degree `3` by `(x - a)`, use either **polynomial long division** (inserting `0x^2` or `0x` placeholders for missing powers!) or **coefficient matching**: write `a_3 x^3 + \u22ef + a_0 \u2261 (x - a)(a_3 x^2 + px + q) + R` and read off `p`, `q`, and `R` in `20` seconds!",
            ],
        },
        {
            "num": "5.3",
            "title": "`[EXTENDED]` Remainder Theorem, Factor Theorem & Cubic Equations",
            "Badge": "CRITERION A, B, C  \u2666  PATTERNS  \u2666  [EXTENDED]",
            "paragraphs": [
                "**Remainder Theorem:** When `P(x)` is divided by `(x - a)`, the remainder is **`R = P(a)`** (and when divided by `(px - q)`, **`R = P(q/p)`**!).\n"
                "**Factor Theorem:** `(x - a)` is a factor of `P(x)` **if and only if `P(a) = 0`**. To solve a cubic `P(x) = 0`: test integer divisors of the constant term `a_0` to find one root `r_1`, divide out `(x - r_1)` to obtain a quadratic quotient `Q(x)`, and solve `Q(x) = 0` via factorising or the quadratic formula!",
            ],
        },
        {
            "num": "5.4",
            "title": "`[EXTENDED]` Rational Functions `f(x) = (ax + b) / (cx + d)`",
            "Badge": "CRITERION A, C  \u2666  FORM  \u2666  [EXTENDED]",
            "paragraphs": [
                "Every non-degenerate quotient `f(x) = (ax + b)/(cx + d)` (`c \u2260 0, ad - bc \u2260 0`) is a translated rectangular hyperbola (`y = k/(x - h) + q`) with four instant landmarks:\n"
                "1. **Domain & Vertical Asymptote:** denominator `cx + d = 0 \u21d2 x = -d/c` (`domain x \u2260 -d/c`).\n"
                "2. **Range & Horizontal Asymptote:** ratio of leading `x`-coefficients **`y = a/c`** as `x \u2192 \u00b1\u221e` (`range y \u2260 a/c`).\n"
                "3. **`x`-intercept:** numerator `ax + b = 0 \u21d2 (-b/a, 0)`.\n"
                "4. **`y`-intercept:** `(0, b/d)` (`d \u2260 0`).",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.curve_graph(c, x, y, w, h, kind="recip", coeffs=(2,), xlim=(-5, 5), ylim=(-5, 5), label="Asymptotes VA & HA"),
                "h": 58,
                "cap": "[EXTENDED] Rectangular hyperbola branches approaching orthogonal vertical and horizontal asymptotes.",
            },
        },
    ],
    "worked_examples": [
        {
            "title": "`[EXTENDED]` Remainder Theorem With Linear Divisor `(2x - 1)`",
            "problem": "Find the exact remainder when `P(x) = 4x^3 - 6x^2 + 2x + 5` is divided by `(2x - 1)`.",
            "steps": [
                ("Set divisor `2x - 1 = 0 \u21d2 x = 1/2`", "`R = P(1/2) = 4(1/2)^3 - 6(1/2)^2 + 2(1/2) + 5`"),
                ("Simplify exact fractions", "`R = 4/8 - 6/4 + 1 + 5 = 1/2 - 3/2 + 6 = 5`"),
            ],
            "answer": "`R = 5`",
            "check": "`4x^3 - 6x^2 + 2x + 5 = (2x - 1)(2x^2 - 2x) + 5` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Finding Two Unknown Coefficients via Remainder & Factor Theorems",
            "problem": "Polynomial `P(x) = 2x^3 + ax^2 + bx - 6` has `(x - 2)` as a factor and leaves remainder `-12` when divided by `(x + 1)`. Find `a` and `b`.",
            "steps": [
                ("Apply `P(2) = 0` and `P(-1) = -12`", "`P(2) = 16 + 4a + 2b - 6 = 0 \u21d2 2a + b = -5`; `P(-1) = -2 + a - b - 6 = -12 \u21d2 a - b = -4`"),
                ("Add simultaneous equations!", "`3a = -9 \u21d2 a = -3`, so `b = -5 - 2(-3) = 1`"),
            ],
            "answer": "`a = -3, b = 1`",
            "check": "`P(x) = 2x^3 - 3x^2 + x - 6`: `P(2) = 16-12+2-6 = 0` and `P(-1) = -2-3-1-6 = -12` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Complete Factorisation & Roots of a Cubic",
            "problem": "Solve `x^3 - 4x^2 + x + 6 = 0` completely without a graphing calculator.",
            "steps": [
                ("Test divisors `\u00b11, \u00b12, \u00b13, \u00b16` of `+6`", "`P(-1) = -1 - 4 - 1 + 6 = 0`! So `(x + 1)` is a factor!"),
                ("Match `x^3 - 4x^2 + x + 6 \u2261 (x + 1)(x^2 - 5x + 6)`", "Factor quadratic: `(x + 1)(x - 2)(x - 3) = 0 \u21d2 x = -1, 2, 3`"),
            ],
            "answer": "`x = -1, x = 2, x = 3`",
            "check": "Sum of roots `-1 + 2 + 3 = 4` (`= -a_2/a_3`) and product `(-1)(2)(3) = -6` (`= -a_0/a_3`) \u2713!",
        },
        {
            "title": "Deductive Equation of a Cubic from Its Graph!",
            "problem": "A cubic `y = P(x)` touches (is tangent to) the `x`-axis at `(-2, 0)`, crosses at `(3, 0)`, and passes through `(0, 12)`. Find `P(x)`.",
            "steps": [
                ("Translate multiplicity into factors!", "Touch at `-2` (`double root`) & cross at `3` (`simple root`) `\u21d2 P(x) = a(x + 2)^2(x - 3)`"),
                ("Use `P(0) = 12` to find scale factor `a`!", "`a(2)^2(-3) = 12 \u21d2 -12a = 12 \u21d2 a = -1`"),
            ],
            "answer": "`P(x) = -(x + 2)^2(x - 3) = -x^3 - x^2 + 8x + 12`",
            "check": "Never assume leading coefficient `a = 1` without substituting the off-axis point!",
        },
        {
            "title": "`[EXTENDED]` Rewriting & Sketching `f(x) = (3x - 5)/(x - 2)`",
            "problem": "Express `f(x) = (3x - 5)/(x - 2)` in the form `q + k/(x - h)` and state both asymptotes and both axis intercepts.",
            "steps": [
                ("Split numerator `3(x - 2) + 1`", "`f(x) = (3(x - 2) + 1)/(x - 2) = 3 + 1/(x - 2)`"),
                ("Read off landmarks", "VA: `x = 2`; HA: `y = 3`; `x`-int: `(5/3, 0)`; `y`-int: `(0, 5/2)`"),
            ],
            "answer": "`f(x) = 3 + 1/(x - 2)`; VA `x = 2`, HA `y = 3`, `(5/3, 0)`, `(0, 2.5)`",
            "check": "Translated `y = 1/x` right `2` and up `3` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Cubic With One Real & Two Non-Real Roots",
            "problem": "Show that `x^3 - 2x^2 + 3x - 6 = 0` has **exactly one** real root.",
            "steps": [
                ("Factor by grouping", "`x^2(x - 2) + 3(x - 2) = (x - 2)(x^2 + 3) = 0`"),
                ("Check quadratic factor's discriminant", "For `x^2 + 3 = 0`, `\u0394 = 0^2 - 4(1)(3) = -12 < 0` (no real roots!), leaving `x = 2` alone"),
            ],
            "answer": "Unique real root `x = 2` (`x^2 + 3 \u2265 3 > 0` for all `x \u2208 \u211d`)",
            "check": "Every odd-degree real polynomial has AT LEAST `1` real root (`1` or `3` for cubics)!",
        },
    ],
    "mispractices": [
        {"title": "Evaluating `P(+3)` When Dividing by `(x + 3)`!", "work": "Divisor `(x + 3) \u2192` substituted `x = +3`.", "prompt": "Set the divisor equal to ZERO: `x + 3 = 0 \u21d2 x = -3`!", "fix": "Remainder on division by `(x + 3)` is **`P(-3)`**!"},
        {"title": "Forgetting Zero Placeholders (`0x^2` or `0x`) in Long Division!", "work": "Divided `x^3 - 7x + 6` without a `0x^2` column, misaligning like terms!", "prompt": "Write `x^3 + 0x^2 - 7x + 6`!", "fix": "Insert `0x^k` for every missing power before long division."},
        {"title": "Assuming Leading Coefficient `a = 1` When Recovering `P(x)` From Roots!", "work": "Roots `-2, 1, 3 \u2192` wrote `P(x) = (x+2)(x-1)(x-3)` ignoring `(0, 12)`!", "fix": "Always include leading parameter `a`: `P(x) = a(x - r_1)(x - r_2)(x - r_3)`."},
        {"title": "Drawing a Double Root `(x + 2)^2` Cutting Straight Through the `x`-Axis!", "work": "Crossed the axis at `x = -2`.", "prompt": "`(x + 2)^2 \u2265 0` on BOTH sides of `x = -2`!", "fix": "Even multiplicity = **tangent bounce**; odd multiplicity = **sign-change crossing**."},
        {"title": "Confusing Vertical (`cx + d = 0`) and Horizontal (`y = a/c`) Asymptotes!", "work": "Swapped `x = a/c` and `y = -d/c`.", "prompt": "Division by zero occurs when the **denominator** `cx + d = 0`!", "fix": "VA is `x = -d/c`; HA is `y = a/c` (`limit as x \u2192 \u00b1\u221e`)."},
        {"title": "Cancelling `(x - 2)/(x - 2)` Without Recording a Hole at `x = 2`!", "work": "`f(x) = (x^2 - 4)/(x - 2) = x + 2` for all `x \u2208 \u211d`.", "prompt": "`f(2) = 0/0` is undefined!", "fix": "`f(x) = x + 2` **for `x \u2260 2`** (open-circle removable discontinuity `(2, 4)`)."},
        {"title": "Stopping After Finding `P(2) = 0` Without Writing the Factors!", "work": "Found `x = 2` and stopped when asked to *solve completely*.", "fix": "Divide by `(x - 2)` and solve the remaining quadratic for all three roots."},
        {"title": "Saying Horizontal Asymptote `y = 0` for `(3x + 1)/(x - 4)`!", "work": "Memorised `y = 0` from `y = 1/x`.", "prompt": "Divide top and bottom by `x`: `(3 + 1/x)/(1 - 4/x) \u2192 3/1 = 3`!", "fix": "Same degree `1` over `1` gives horizontal asymptote `y = a/c = 3`."},
    ],
    "challenge_spotlight": {
        "title": "`[EXTENDED]` Vieta's Cubic Root Relations Without Solving the Cubic!",
        "problem": "Let `\u03b1, \u03b2, \u03b3` be the three roots of `x^3 - 6x^2 + 11x - 6 = 0`. Expand `(x - \u03b1)(x - \u03b2)(x - \u03b3)` to find `\u03b1 + \u03b2 + \u03b3`, `\u03b1\u03b2 + \u03b2\u03b3 + \u03b3\u03b1`, and `\u03b1\u03b2\u03b3`—then compute `\u03b1^2 + \u03b2^2 + \u03b3^2`!",
        "hint": "Use `(\u03b1 + \u03b2 + \u03b3)^2 = (\u03b1^2 + \u03b2^2 + \u03b3^2) + 2(\u03b1\u03b2 + \u03b2\u03b3 + \u03b3\u03b1)`!",
        "solution_outline": "`\u03b1+\u03b2+\u03b3 = 6`, `\u03b1\u03b2+\u03b2\u03b3+\u03b3\u03b1 = 11`, `\u03b1\u03b2\u03b3 = 6`; hence `\u03b1^2+\u03b2^2+\u03b3^2 = 6^2 - 2(11) = 14` (`1^2+2^2+3^2 = 14`!)!",
    },
    "applications_title": "Computer-Aided Design (`CAD`) Spline Cubics, Michaelis–Menten Enzyme Kinetics `v = V_{max}[S]/(K_m + [S])` & Thin-Lens Optics",
    "idu": ("Sciences (Biochemistry — Michaelis–Menten Rational Saturation)", "Interpreting horizontal asymptote `V_{max}` as full enzyme active-site saturation when substrate `[S] \u2192 \u221e` in `v([S]) = V_{max}[S]/(K_m + [S])`!"),
    "service": "Personal Project: Designing ergonomic curved furniture profiles using piecewise cubic polynomials.",
    "rubrics": default_rubrics(3, "Polynomial Remainder/Factor Investigation & Rational Modelling"),
    "summary": [
        "Factored root `(x - r)^m`: odd `m` crosses `(r, 0)`; even `m` touches tangentially without sign change.",
        "**`[EXTENDED]`** Division identity: `P(x) \u2261 (x - a)Q(x) + R` proves **Remainder Theorem `R = P(a)`** & **Factor Theorem `P(a) = 0`**.",
        "**`[EXTENDED]`** Rational `f(x) = (ax + b)/(cx + d)`: VA `x = -d/c`, HA `y = a/c`, `x`-int `(-b/a, 0)`, `y`-int `(0, b/d)`.",
    ],
    "glossary": [
        ("Remainder Theorem", "Dividing polynomial `P(x)` by `(x - a)` leaves constant remainder `R = P(a)`."),
        ("Factor Theorem", "`(x - a)` is a linear factor of `P(x)` if and only if `P(a) = 0`."),
        ("Root multiplicity", "Power `m` of `(x - r)^m` in factored form governing crossing vs tangent touch."),
        ("Horizontal asymptote", "Line `y = L` approached by `f(x)` as `x \u2192 +\u221e` or `x \u2192 -\u221e`."),
    ],
    "reflections": [
        "Why is `P(x) \u2261 (x - a)Q(x) + R` one of the most economical proofs in all of school algebra?",
        "How does horizontal asymptote `V_{max}` in enzyme kinetics show why rational functions outperform unbounded polynomials in biology?",
        "Notice how `f(x) = 3 + 1/(x - 2)` was just `1/x` shifted `(2, 3)`—ready to generalise that to EVERY function `y = a f(b(x - h)) + k`?",
        "Next in Chapter 6: **Function Transformations, Composites `f(g(x))` & Inverses `f^{-1}(x)`**!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
