"""MYP Mathematics 4 — Chapter 08: Quadratic, Cubic, Reciprocal and Exponential Functions & Graphs."""
import diagrams as D
from qgen_myp4 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 8,
    "branch": "Algebra",
    "unit_title": "Polynomial, Hyperbolic & Exponential Families and Non-Linear Intersections",
    "title": "Quadratic, Cubic, Reciprocal and Exponential Functions & Graphs",
    "kicker": "ALGEBRA  \u00b7  STANDARD & [EXTENDED]  \u00b7  CURVE FAMILIES, ASYMPTOTES & SYSTEMS",
    "key_concept": "Relationships",
    "related_concepts": "Change, Representation, Models",
    "global_context": "Scientific and technical innovation",
    "exploration": "the natural world and its laws",
    "soi": "Comparing quadratic, cubic, reciprocal, and exponential representations uncovers non-linear relationships of change across mathematical models of nature.",
    "factual": "How do standard/factored/vertex parabolas, cubics, rectangular hyperbolas, exponential curves, and linear-quadratic intersections behave?",
    "conceptual": "How do turning points, roots, and asymptotes on a graph representation immediately distinguish polynomial, reciprocal, and exponential change?",
    "debatable": "When modelling natural phenomena from cooling curves to projectile arches, how do scientists choose the simplest valid curve family?",
    "concept_link": "Matching algebraic families to curve **representations** illuminates non-linear **relationships** of **change** across physical **models**.",
    "gc_link": "Connected to **Scientific and technical innovation** (*the natural world and its laws*), Boyle's hyperbolas, Newton's cooling curves, and projectile parabolas map nature's laws.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (switching fluently among 3 parabola forms) & Communication (asymptote equations)",
    "intro": (
        "Chapter 8 brings together the four flagship non-linear function families of MYP 4: **three equivalent "
        "parabola forms** (`standard`, `factored`, `vertex`), **cubic polynomials** (`S-curves` & end behaviour), "
        "**translated rectangular hyperbolas (`y = a/(x - h) + q`)** with horizontal & vertical asymptotes, and "
        "**exponential curves (`y = k b^x + c`)**, culminating in **`[EXTENDED]` non-linear simultaneous systems & "
        "line–curve tangency**."
    ),
    "objectives": [
        "Convert fluently between standard `ax^2+bx+c`, factored `a(x-r_1)(x-r_2)`, and vertex `a(x-h)^2+k` parabola forms, and find equations from graphs.",
        "Sketch **cubic curves** `y = a(x - r_1)(x - r_2)(x - r_3)` and `y = a(x - r_1)^2(x - r_2)` (tangent bounce at repeated root!).",
        "Identify **vertical (`x = h`)** and **horizontal (`y = q`) asymptotes** and domains/ranges of `y = a/(x - h) + q` and `y = k b^x + c`.",
        "**`[EXTENDED]`** Solve **linear–quadratic** and **linear–reciprocal** simultaneous systems and use `\u0394` to classify `2`, `1` (`tangent`), or `0` intersections.",
    ],
    "prior": "MYP 3 Chapter 8 (Introductory parabolas) and MYP 4 Chapters 6 & 7 (Completing the square, `\u0394`, domain & range)",
    "warmup_diag": lambda c, x, y, w, h: D.curve_graph(c, x, y, w, h, kind="cubic", coeffs=(1, 0, -3, 0), xlim=(-2.5, 2.5), ylim=(-4, 4), label="y = x\u00b3 - 3x"),
    "warmup_diag_h": 60,
    "explore": {
        "title": "Why Does a Single Root Cross the Axis While a Squared Factor `(x - r)^2` Bounces?!",
        "intro": "Compare `f(x) = (x + 2)(x - 1)(x - 3)` against `g(x) = (x + 2)(x - 1)^2` near `x = 1`.",
        "steps": [
            "Test `x = 0.9` and `x = 1.1` in `(x - 1)`: `(x - 1)` **flips sign** from `-0.1` to `+0.1`, so `f(x)` **crosses** the `x`-axis!",
            "Now test `x = 0.9` and `x = 1.1` in `(x - 1)^2`: `(-0.1)^2 = +0.01` and `(+0.1)^2 = +0.01`—the sign **does NOT flip**!",
            "What must the graph of `g(x)` do at `(1, 0)` without crossing to the other side?",
        ],
        "conjecture": "Odd-multiplicity factors `(x - r)^1` **cross** the `x`-axis; even-multiplicity factors `(x - r)^2` **touch and bounce tangentially**!",
    },
    "sections": [
        {
            "num": "8.1",
            "title": "The Three Parabola Forms & Reconstructing Equations From Graphs",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  THREE VIEWS",
            "paragraphs": [
                "\u2022 **Standard `y = ax^2 + bx + c`:** instant `y`-intercept `(0, c)`.\n"
                "\u2022 **Factored `y = a(x - r_1)(x - r_2)`:** instant `x`-intercepts `(r_1, 0), (r_2, 0)` — **use this form whenever roots + 1 point are given**!\n"
                "\u2022 **Vertex `y = a(x - h)^2 + k`:** instant turning point `(h, k)` — **use this form whenever the vertex + 1 point are given**! (**Never** assume `a = 1`—always substitute the extra point to solve for `a`!)",
            ],
            "key_terms": [
                ("Asymptote", "Straight line that a curve approaches arbitrarily closely as `x \u2192 \u00b1\u221e` or `y \u2192 \u00b1\u221e`."),
                ("Tangent line", "Line meeting a smooth curve locally in a repeated root (`\u0394 = 0` for conics/quadratics)."),
            ],
        },
        {
            "num": "8.2",
            "title": "Cubic Polynomials (`y = ax^3 + bx^2 + cx + d`)",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  END BEHAVIOUR",
            "paragraphs": [
                "If `a > 0`, `y \u2192 -\u221e` on the far left and `y \u2192 +\u221e` on the far right (`bottom-left to top-right`); if `a < 0`, it runs `top-left to bottom-right`. Every real cubic crosses the `x`-axis **at least once** (and up to `3` times), with at most `2` local turning points.",
            ],
        },
        {
            "num": "8.3",
            "title": "Translated Reciprocal Hyperbolas & Exponential Curves",
            "Badge": "CRITERION A, C  \u2666  CHANGE  \u2666  ASYMPTOTES",
            "paragraphs": [
                "1. **Rectangular hyperbola `y = a / (x - h) + q`:** vertical asymptote **`x = h`** (`domain x \u2260 h`), horizontal asymptote **`y = q`** (`range y \u2260 q`), occupying quadrants `1 & 3` relative to `(h, q)` if `a > 0` (`2 & 4` if `a < 0`).\n"
                "2. **Exponential curve `y = k \u00b7 b^x + c` (`b > 0, b \u2260 1`):** domain `\u211d`, horizontal asymptote **`y = c`** (`range y > c` if `k > 0`; `y < c` if `k < 0`), `y`-intercept `(0, k + c)` (**NOT `(0, k)`** when `c \u2260 0`!).",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.curve_graph(c, x, y, w, h, kind="exp", coeffs=(2, 2, -3), xlim=(-3, 3), ylim=(-4, 14), label="y = 2(2^x) - 3"),
                "h": 58,
                "cap": "Exponential curve y = 2(2^x) - 3: horizontal asymptote y = -3 and y-intercept (0, -1).",
            },
        },
        {
            "num": "8.4",
            "title": "`[EXTENDED]` Non-Linear Simultaneous Systems & Line–Parabola Tangency",
            "Badge": "CRITERION A, B  \u2666  SYSTEMS  \u2666  [EXTENDED]",
            "paragraphs": [
                "Substituting `y = mx + c` into `y = ax^2 + bx + d` (or `x^2 + y^2 = r^2` or `xy = k`!) creates a quadratic in `x` whose discriminant `\u0394` tells the whole geometric story: **`\u0394 > 0` (`secant`: `2` intersections)**, **`\u0394 = 0` (`tangent`: `1` touch point)**, **`\u0394 < 0` (`misses` completely)**!",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Finding a Parabola's Equation From Roots & `y`-Intercept",
            "problem": "A parabola crosses the `x`-axis at `(-1, 0)` and `(5, 0)` and crosses the `y`-axis at `(0, 10)`. Find its equation in standard form `y = ax^2 + bx + c`.",
            "steps": [
                ("Start in factored form `y = a(x + 1)(x - 5)`!", "Substitute `(0, 10)`: `10 = a(1)(-5) = -5a \u21d2 a = -2`"),
                ("Expand `-2(x^2 - 4x - 5)`", "`y = -2x^2 + 8x + 10`"),
            ],
            "answer": "`y = -2x^2 + 8x + 10`",
            "check": "`a = -2 < 0` (`\u2229`-shaped, rising from `0` at `x=-1` through `10` at `x=0`!) \u2713.",
        },
        {
            "title": "Asymptotes & Intercepts of a Reciprocal Function",
            "problem": "For `f(x) = 6 / (x - 2) - 3`, state both asymptotes and both axis intercepts.",
            "steps": [
                ("Asymptotes by inspection", "Vertical `x = 2`, Horizontal `y = -3`"),
                ("`y`-intercept (`x = 0`) & `x`-intercept (`y = 0`)", "`f(0) = 6/(-2) - 3 = -6 \u2192 (0, -6)`; `6/(x - 2) = 3 \u21d2 x - 2 = 2 \u21d2 (4, 0)`"),
            ],
            "answer": "Asymptotes `x = 2, y = -3`; intercepts `(0, -6)` and `(4, 0)`",
            "check": "Domain `x \u2260 2`, Range `y \u2260 -3` \u2713.",
        },
        {
            "title": "Newton's Law of Cooling (`Exponential Decay to Room Temperature`)",
            "problem": "Hot tea cools according to `T(t) = 68(0.85)^t + 22` (`\u00b0C` after `t` minutes). State `(a)` its initial temperature, `(b)` room temperature (horizontal asymptote), and `(c)` temperature after `10` minutes (`1` d.p.).",
            "steps": [
                ("At `t = 0`: `68(1) + 22`!", "`T(0) = 90\u00b0C` (**NOT `68\u00b0C`!**)"),
                ("As `t \u2192 \u221e`: `0.85^t \u2192 0`", "Room temperature `= 22\u00b0C`; `T(10) = 68(0.85)^{10} + 22 \u2248 35.4\u00b0C`"),
            ],
            "answer": "`(a) 90\u00b0C`, `(b) 22\u00b0C`, `(c) 35.4\u00b0C`",
            "check": "Classic exam favourite—watch `k + c = 68 + 22 = 90` at `t = 0`!",
        },
        {
            "title": "`[EXTENDED]` Solving a Circle–Line Simultaneous System!",
            "problem": "Find both points where the line `y = x + 1` intersects the circle `x^2 + y^2 = 25`.",
            "steps": [
                ("Substitute `y = x + 1` into `x^2 + y^2 = 25`!", "`x^2 + (x + 1)^2 = 25 \u21d2 2x^2 + 2x - 24 = 0 \u21d2 x^2 + x - 12 = (x + 4)(x - 3) = 0`"),
                ("Pair each `x` with `y = x + 1`!", "`x = -4 \u21d2 y = -3`; `x = 3 \u21d2 y = 4`"),
            ],
            "answer": "`(-4, -3)` and `(3, 4)`",
            "check": "Both satisfy `(-4)^2 + (-3)^2 = 25` and `3^2 + 4^2 = 25` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Finding Tangents to a Parabola via `\u0394 = 0`",
            "problem": "Find the value(s) of `m` for which the line `y = mx - 4` is **tangent** to `y = x^2 + 2x + 5`.",
            "steps": [
                ("Equate & rearrange to `= 0`", "`x^2 + (2 - m)x + 9 = 0`"),
                ("Tangency \u21d4 `\u0394 = 0`!", "`(2 - m)^2 - 4(1)(9) = 0 \u21d2 (2 - m)^2 = 36 \u21d2 2 - m = \u00b16 \u21d2 m = -4` or `m = 8`!"),
            ],
            "answer": "`m = -4` or `m = 8`",
            "check": "From `(0, -4)` outside the parabola, **two** distinct tangent lines can be drawn \u2713!",
        },
        {
            "title": "Equation of a Cubic With a Repeated Root",
            "problem": "Cubic `y = f(x)` touches `(2, 0)` tangentially, crosses `(-1, 0)`, and has `y`-intercept `(0, -8)`. Find `f(x)`.",
            "steps": [
                ("Repeated root at `2` \u2192 `(x - 2)^2`; crossing at `-1` \u2192 `(x + 1)`", "`f(x) = a(x + 1)(x - 2)^2`"),
                ("Plug in `(0, -8)`", "`-8 = a(1)(4) = 4a \u21d2 a = -2 \u21d2 f(x) = -2(x + 1)(x - 2)^2`"),
            ],
            "answer": "`f(x) = -2(x + 1)(x - 2)^2`",
            "check": "`f(0) = -2(1)(4) = -8`, `f(2) = 0` (bounce), `f(-1) = 0` (cross) \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Saying Initial Value of `T(t) = 68(0.85)^t + 22` Is `68`!", "work": "Read coefficient `68` as `T(0)`.", "prompt": "Plug in `t = 0`: `0.85^0 = 1`, NOT `0`!", "fix": "`T(0) = 68(1) + 22 = 90` (`k + c`)!"},
        {"title": "Writing Asymptotes as Numbers `'2'` and `'-3'` Instead of LINE EQUATIONS!", "work": "Vertical asymptote `= 2`, horizontal `= -3`.", "prompt": "An asymptote is a **line**, so it MUST be an equation!", "fix": "Always write **`x = 2`** and **`y = -3`**!"},
        {"title": "Assuming Leading Coefficient `a = 1` When Finding Equation From Roots!", "work": "Roots `-1` and `5` \u21d2 `y = (x + 1)(x - 5)` (`gives y(0) = -5 \u2260 10`!).", "prompt": "Infinitely many parabolas share roots `-1` and `5`!", "fix": "Include scale factor **`a`**: `y = a(x - r_1)(x - r_2)` and solve for `a`!"},
        {"title": "Mixing Up `x_1` With `y_2` in Two-Point Non-Linear Intersections!", "work": "Paired `x = -4` with `y = 4`.", "prompt": "Keep each `(x_i, y_i)` pair strictly together!", "fix": "`x_1 = -4 \u21d2 y_1 = -3` \u2192 `(-4, -3)`."},
        {"title": "Expanding `(x + 1)^2 = x^2 + 1` Inside `x^2 + y^2 = 25`!", "work": "`x^2 + x^2 + 1 = 25` (dropped `+ 2x`!).", "prompt": "`(x + 1)^2 = x^2 + 2x + 1`!", "fix": "Never drop middle `2ab` terms when substituting into circles/quadratics."},
        {"title": "Drawing Exponential or Hyperbola Curves Crossing/Curling Away From Their Asymptote", "work": "Curled `2^x` back upward on the left.", "prompt": "`2^{-1}, 2^{-2}, 2^{-3}` gets steadily closer to `0`!", "fix": "Approach the asymptote smoothly and monotonically."},
        {"title": "Drawing a Single Connected Curve Across `x = h` on a Hyperbola!", "work": "Joined left branch to right branch across `x = 2`.", "prompt": "`f(2)` is undefined!", "fix": "Hyperbola `a/(x - h) + q` has **two separate branches** split by dashed line `x = h`."},
        {"title": "Using `(x - 2)^1` Instead of `(x - 2)^2` Where a Cubic Bounces!", "work": "Wrote `a(x + 1)(x - 2)` (that's a quadratic!).", "prompt": "Tangent touch on the `x`-axis = **even multiplicity (`^2`)**!", "fix": "Use `(x - 2)^2`."},
    ],
    "challenge_spotlight": {
        "title": "`[EXTENDED]` Rewriting `(2x + 1) / (x - 2)` Into `q + a / (x - h)` by Algebraic Splitting!",
        "problem": "How do you spot the horizontal and vertical asymptotes of `y = (2x + 1) / (x - 2)` in `5` seconds?!",
        "hint": "Rewrite numerator `2x + 1 = 2(x - 2) + 5` and split the fraction!",
        "solution_outline": "`(2(x - 2) + 5) / (x - 2) = 2 + 5 / (x - 2)`! Instantly: vertical asymptote **`x = 2`**, horizontal asymptote **`y = 2`** (`ratio of leading x coefficients 2/1`)—launching MYP 5 Chapter 3 Rational Functions!",
    },
    "applications_title": "Newton's Cooling Forensics, Boyle's Gas Hyperbolas (`PV = k`), Suspension Bridges & Bezier Curves",
    "idu": ("Sciences (Chemistry & Physics) & Visual Arts", "Modelling Boyle's Law `P = k/V`, Newton's Law of Cooling, and cubic Bezier splines in typography/graphic design."),
    "service": "Community Project: Using Newton's cooling & insulation curves to audit classroom heat-loss savings.",
    "rubrics": default_rubrics(6, "Forensic Cooling Curve & Parabolic Arch Clearance"),
    "summary": [
        "Three parabola forms: `ax^2+bx+c` (`y`-int `c`), `a(x-r_1)(x-r_2)` (`roots`), `a(x-h)^2+k` (`vertex`).",
        "Cubics: odd factors `(x - r)` cross; squared factors `(x - r)^2` bounce tangentially.",
        "Hyperbola `y = a/(x - h) + q`: asymptotes **`x = h`** and **`y = q`**; Exponential `y = kb^x + c`: asymptote **`y = c`**, `y(0) = k + c`.",
        "**`[EXTENDED]`** Line–curve quadratic discriminant: `\u0394 > 0` (`2` pts), `\u0394 = 0` (`tangent`), `\u0394 < 0` (`0` pts).",
    ],
    "glossary": [
        ("Vertical / horizontal asymptote", "Line `x = h` / `y = q` approached by a curve at extreme outputs / inputs."),
        ("Rectangular hyperbola", "Graph of `y = a/(x - h) + q` with perpendicular asymptotes."),
        ("Root multiplicity", "Exponent `m` of `(x - r)^m`; odd crosses, even touches tangentially."),
        ("Secant vs tangent", "Line cutting a curve twice (`\u0394 > 0`) vs touching at a repeated point (`\u0394 = 0`)."),
    ],
    "reflections": [
        "Why did `y = kb^x + c` have `y`-intercept `k + c` instead of `k`?",
        "Notice how every single graph in `8.3` (`(x - h)` and `+ q`) is really a **geometric translation** of a parent curve—previewing MYP 5 Chapter 4 Function Transformations!",
        "How do linear, quadratic, and exponential functions behave when we sample them only at `n = 1, 2, 3, \u2026`?",
        "Welcome to Chapter 9: **Arithmetic, Quadratic, and Geometric Sequences**!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
