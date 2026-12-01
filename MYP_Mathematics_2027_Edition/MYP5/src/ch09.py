"""MYP Mathematics 5 — Chapter 09: Systems of Inequalities and Linear / Non-Linear Optimization."""
import diagrams as D
from qgen_myp5 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 9,
    "branch": "Algebra",
    "unit_title": "Feasible Regions, Linear Programming & Non-Linear Sign-Chart Inequalities",
    "title": "Linear Inequalities, Linear Programming [EXTENDED] and Non-Linear Inequalities",
    "kicker": "ALGEBRA  \u00b7  STANDARD & [EXTENDED]  \u00b7  INEQUALITIES, LINEAR PROGRAMMING & SIGN CHARTS",
    "key_concept": "Logic",
    "related_concepts": "Systems, Models, Validity",
    "global_context": "Globalization and sustainability",
    "exploration": "consumption, conservation, natural resources and public goods",
    "soi": "Inequality systems and sign-chart logic carve out valid feasible models whose boundary vertices optimize scarce natural resources and public goods.",
    "factual": "How do feasible polygons, objective-line vertex testing in linear programming, and factored quadratic or rational sign charts solve inequalities?",
    "conceptual": "Why may we never multiply a rational inequality `(x + a)/(x - b) ≥ c` by an expression of unknown sign, and why do linear optima sit at vertices?",
    "debatable": "When humanitarian or environmental linear-programming models yield fractional optima, how should planners balance mathematical optimality against real integer constraints?",
    "concept_link": "Constraint **logic** and sign analysis safeguard solution **validity** across coupled inequality **systems** and resource-optimization **models**.",
    "gc_link": "Within **Globalization and sustainability** (*consumption, conservation, natural resources and public goods*), linear programming allocates clean energy, water, and emergency food aid.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (never cross-multiplying rational inequalities by expressions of unknown sign!) & Organisation",
    "intro": (
        "Real engineering, humanitarian logistics, and hospital scheduling rarely solve a single equation—they optimise "
        "an **objective (`profit, cost, lives reached`)** under **scarcity constraints (`\u2264 budget, \u2264 hours, \u2265 demand`)**! "
        "Chapter 9 develops **2D Linear Programming (Corner-Point Theorem & Integer Lattice Optimization)** alongside "
        "**`[EXTENDED]` quadratic, polynomial, and rational sign-chart inequalities**."
    ),
    "objectives": [
        "Graph systems of linear inequalities in `\u211d^2` (solid `\u2264, \u2265` vs dashed `<, >` boundaries) and find exact polygon vertices.",
        "Formulate and solve **Linear Programming** problems by evaluating `P = ax + by` at every feasible corner—and testing nearby integer lattice points when `x, y \u2208 \u2124`.",
        "**`[EXTENDED]`** Solve quadratic and factored polynomial inequalities via roots, parabola sketches, and sign tables.",
        "**`[EXTENDED]`** Solve rational inequalities `P(x)/Q(x) \u2264 k` by bringing ALL terms to one side over a common denominator (`Q(x) \u2260 0`).",
    ],
    "prior": "MYP 4 Chapters 5–7 (Linear inequalities, quadratics & modulus inequalities)",
    "warmup_diag": lambda c, x, y, w, h: D.linear_graph(c, x, y, w, h, xlim=(0, 10), ylim=(0, 12), lines=((-1, 8, "x + y = 8"), (-2, 12, "2x + y = 12")), shade_region=[(0, 0), (6, 0), (4, 4), (0, 8)]),
    "warmup_diag_h": 58,
    "explore": {
        "title": "Why Must the Maximum Profit of `P = ax + by` ALWAYS Sit at a Corner of a Convex Polygon?!",
        "intro": "Slide the parallel family of **objective lines** `ax + by = C` across a convex feasible polygon `R` as `C` increases:",
        "steps": [
            "Every level set `ax + by = C` is a straight line with fixed gradient `-a/b`; increasing `C` translates that line steadily in one direction!",
            "Can the **last moment** the moving line touches convex polygon `R` occur in the middle of the interior? No—pushing slightly further would still stay inside `R`!",
            "Therefore, the last contact MUST be either a **single extreme vertex** (unique optimum) or an **entire boundary edge** connecting two optimal vertices!",
        ],
        "conjecture": "Dantzig's **Corner-Point Theorem** reduces checking infinitely many feasible points `(x, y) \u2208 R` to testing just `3\u20135` polygon vertices!",
    },
    "sections": [
        {
            "num": "9.1",
            "title": "Compound Linear Inequalities & `[EXTENDED]` Convex Feasible Polygons",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  STANDARD & [EXTENDED]",
            "paragraphs": [
                "**Standard Double / Compound Linear Inequalities (`1D`):** Solve `a < mx + c \u2264 b` by applying identical inverse operations to **all three parts simultaneously** (`remembering that multiplying or dividing by a negative m < 0 reverses BOTH inequality symbols!`), and display the solution set on a number line or in interval notation `(x_1, x_2]` (`Ch 1`).\n"
                "**`[EXTENDED]` Systems of Linear Inequalities in `\u211d^2`:** (1) draw each boundary line `ax + by = c` (**solid** for `\u2264, \u2265`; **dashed** for `<, >`); (2) test `(0, 0)` (or `(1, 0)` if the line passes through the origin) to identify the true half-plane; (3) label the intersection **`R` (Feasible Region)** clearly and solve pairs of boundary lines simultaneously to get **exact vertex coordinates**!",
            ],
            "key_terms": [
                ("Feasible region `R`", "Convex set of all `(x, y)` satisfying every inequality constraint simultaneously."),
                ("Binding constraint", "Inequality satisfied with exact equality (`=`) at the optimal solution."),
            ],
        },
        {
            "num": "9.2",
            "title": "Linear Programming, Objective Lines & Integer Lattice Care",
            "Badge": "CRITERION A, D  \u2666  MODELS  \u2666  OPTIMIZATION",
            "paragraphs": [
                "Given linear objective **`P = ax + by`** over a bounded convex polygon `R`: list all corner vertices `(x_i, y_i)` in a table, compute `P` at each vertex, and select `P_{max}` or `P_{min}`.\n"
                "**Criterion D Integer Trap:** If `x` and `y` count indivisible items (buses, surgeries, solar inverters) and the real optimal vertex `(4.5, 3.5)` is non-integer, **do NOT blindly round `(5, 4)`** (which may violate constraints!). Test the feasible integer lattice points `(x, y) \u2208 \u2124^2` nearest that vertex!",
            ],
        },
        {
            "num": "9.3",
            "title": "`[EXTENDED]` Quadratic & Factored Polynomial Sign-Chart Inequalities",
            "Badge": "CRITERION A, C  \u2666  SYSTEMS  \u2666  [EXTENDED]",
            "paragraphs": [
                "To solve `ax^2 + bx + c > 0` (`a > 0`) with real roots `r_1 < r_2`: a `+x^2` parabola dips below zero **between** the roots (`r_1 < x < r_2`) and rises above zero **outside** the roots (`x < r_1` or `x > r_2`)!\n"
                "For higher-degree factored inequalities `(x - r_1)(x - r_2)^2(x - r_3) \u2264 0`, place all critical roots on a number line and build a **sign chart** (remembering even powers `(x - r_2)^2 \u2265 0` do NOT flip sign, though `x = r_2` satisfies `\u2264 0`!).",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.curve_graph(c, x, y, w, h, kind="parabola", coeffs=(1, -1, -6), xlim=(-4, 5), ylim=(-8, 10), label="(x+2)(x-3): <0 inside, >0 outside"),
                "h": 58,
                "cap": "[EXTENDED] Parabola sign geometry: x^2 - x - 6 < 0 on (-2, 3) and >= 0 on (-inf, -2] U [3, inf).",
            },
        },
        {
            "num": "9.4",
            "title": "`[EXTENDED]` Rational Inequalities `P(x) / Q(x) \u2264 k` (`Never Multiply by x - b!`)",
            "Badge": "CRITERION A, C  \u2666  VALIDITY  \u2666  [EXTENDED]",
            "paragraphs": [
                "**Cardinal Rule of Rational Inequalities:** NEVER multiply `(2x + 1)/(x - 3) \u2264 4` across by `(x - 3)`! Because `x - 3` is positive for `x > 3` and **negative** for `x < 3`, cross-multiplying destroys the `< 3` branch! Instead:\n"
                "1. Subtract `k` to make RHS **`0`**: `P(x)/Q(x) - k \u2264 0`.\n"
                "2. Combine into a **single simplified fraction** `N(x)/Q(x) \u2264 0`.\n"
                "3. Mark zeros of `N(x)` (`included` for `\u2264, \u2265`) and zeros of `Q(x)` (**ALWAYS excluded open circles `\u2260 0`**!) on a sign chart!",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Full Humanitarian Aid Linear Programming Optimization",
            "problem": "A relief flight carries `x` water kits (`20 kg`, `2 m^3`, serves `12` people) and `y` medical kits (`10 kg`, `3 m^3`, serves `9` people) with caps `800 kg` and `120 m^3`. Maximise `S = 12x + 9y`.",
            "steps": [
                ("Simplify constraints (`x \u2265 0, y \u2265 0`)", "Mass: `20x + 10y \u2264 800 \u21d4 2x + y \u2264 80`; Volume: `2x + 3y \u2264 120`"),
                ("Find vertices & evaluate `S = 12x + 9y`", "`(0, 0) \u2192 0`; `(40, 0) \u2192 480`; `(0, 40) \u2192 360`; intersect `2x+y=80` & `2x+3y=120 \u21d2 2y=40 \u21d2 (30, 20) \u2192 12(30)+9(20) = 540`!"),
            ],
            "answer": "`30` water kits & `20` medical kits, serving `S_{max} = 540` people",
            "check": "Both mass (`600 + 200 = 800 kg`) and volume (`60 + 60 = 120 m^3`) are `100%` utilised (`both binding`)!",
        },
        {
            "title": "Integer Lattice Optimization When the Real Vertex Is Fractional!",
            "problem": "Maximise `P = 8x + 11y` for `x, y \u2208 \u2124_{\u2265 0}` subject to `2x + 3y \u2264 17` and `3x + 2y \u2264 18`.",
            "steps": [
                ("Find real intersection first", "`6x + 9y = 51` & `6x + 4y = 36 \u21d2 5y = 15 \u21d2 y = 3, x = 4`—check `(4, 3)`: `2(4)+3(3)=17 \u2264 17`, `3(4)+2(3)=18 \u2264 18` (`exact integer!`). What if cap `1` were `16` (`(4.4, 2.4)`)? Test `(4, 2) \u2192 54`, `(3, 3) \u2192 57`, `(2, 4) \u2192 60` (`2(2)+3(4)=16 \u2713`)!"),
                ("Compare all feasible integer candidates", "For cap `17`: `(0, 5) \u2192 55`, `(6, 0) \u2192 48`, `(4, 3) \u2192 32 + 33 = 65`"),
            ],
            "answer": "`(x, y) = (4, 3)` giving `P_{max} = 65`",
            "check": "Always verify `x, y \u2208 \u2124` explicitly when variables represent discrete units!",
        },
        {
            "title": "`[EXTENDED]` Solving a Non-Monic Quadratic Inequality",
            "problem": "Solve `6 + x - 2x^2 \u2264 0` and write the solution in interval notation.",
            "steps": [
                ("Multiply by `-1` (FLIP `\u2264` to `\u2265`!) so leading term is `+`", "`2x^2 - x - 6 \u2265 0 \u21d2 (2x + 3)(x - 2) \u2265 0`"),
                ("Read roots `-3/2` and `2` (`\u2265 0` = outside roots!)", "`x \u2264 -3/2` or `x \u2265 2`"),
            ],
            "answer": "`(-\u221e, -3/2] \u222a [2, \u221e)`",
            "check": "Test `x = 0`: `6 + 0 - 0 = 6 \u2270 0` (`0` excluded \u2713!); test `x = 3`: `6 + 3 - 18 = -9 \u2264 0` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Rational Inequality Over a Common Denominator!",
            "problem": "Solve `(x + 5) / (x - 1) \u2265 3`.",
            "steps": [
                ("Subtract `3` (`DO NOT multiply by x - 1`!)", "`(x + 5)/(x - 1) - 3(x - 1)/(x - 1) \u2265 0 \u21d2 (-2x + 8)/(x - 1) \u2265 0`"),
                ("Divide by `-2` (flip `\u2265` to `\u2264`!) & build sign chart", "`(x - 4)/(x - 1) \u2264 0`: critical points `x = 1` (**open, denom!**) and `x = 4` (**closed**); negative between `1` and `4`!"),
            ],
            "answer": "`1 < x \u2264 4`, i.e. `(1, 4]`",
            "check": "Had you multiplied by `(x - 1)` carelessly, `x + 5 \u2265 3x - 3 \u21d2 x \u2264 4` would falsely include `x = 0` (`-5 \u2265 3`, FALSE!)!",
        },
        {
            "title": "`[EXTENDED]` Discriminant Parameter Inequality ('Always Positive')",
            "problem": "Find the range of values of `k` for which `x^2 + (k - 2)x + (k + 1) > 0` for **all** real `x`.",
            "steps": [
                ("Upward parabola (`a = 1 > 0`) stays strictly above `x`-axis iff `\u0394 < 0`!", "`\u0394 = (k - 2)^2 - 4(1)(k + 1) < 0`"),
                ("Expand & factor quadratic in `k`", "`k^2 - 4k + 4 - 4k - 4 = k^2 - 8k = k(k - 8) < 0 \u21d2 0 < k < 8`"),
            ],
            "answer": "`0 < k < 8`",
            "check": "Test `k = 4`: `x^2 + 2x + 5 = (x + 1)^2 + 4 \u2265 4 > 0` for all `x \u2208 \u211d` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Higher-Degree Repeated-Root Sign Chart",
            "problem": "Solve `(x + 3)(x - 1)^2(x - 4) \u2264 0`.",
            "steps": [
                ("Locate zeros & multiplicities", "`x = -3` (`odd`), `x = 1` (`even—no sign flip, but equals 0!`), `x = 4` (`odd`)"),
                ("Track signs across `(-\u221e,-3), (-3,1), (1,4), (4,\u221e)`", "`+  |  -  |  -  |  +` \u21d2 `\u2264 0` holds across the entire closed interval `[-3, 4]`!"),
            ],
            "answer": "`[-3, 4]` (note: for strict `< 0`, `x = 1` MUST be punctured out: `(-3, 1) \u222a (1, 4)`!)",
            "check": "At `x = 1`, product equals `0` (`\u2264 0` true, `< 0` false)!",
        },
    ],
    "mispractices": [
        {"title": "Cross-Multiplying `(x + 5)/(x - 1) \u2265 3` by `(x - 1)`!", "work": "Wrote `x + 5 \u2265 3(x - 1) \u21d2 x \u2264 4`.", "prompt": "When `x < 1`, `x - 1` is **negative**!", "fix": "ALWAYS move everything to LHS `(\u22ef)/(x - 1) \u2265 0` and use a sign chart (or multiply by `(x - 1)^2 > 0` for `x \u2260 1`!)."},
        {"title": "Including the Denominator Zero `[1, 4]` Instead of `(1, 4]`!", "work": "Used closed bracket `[1` because the inequality symbol was `\u2264`.", "prompt": "`x = 1` divides by ZERO!", "fix": "Denominator roots are **strictly open `( )`** regardless of `\u2264` or `\u2265`."},
        {"title": "Writing `x^2 > 9 \u21d2 x > \u00b13` (Meaningless Notation)!", "work": "Wrote `x > \u00b13` or `-3 < x < 3`.", "prompt": "`(-4)^2 = 16 > 9`, whereas `0^2 = 0 \u226f 9`!", "fix": "Factor `(x - 3)(x + 3) > 0 \u21d2 x < -3` **or** `x > 3`."},
        {"title": "Forgetting Non-Negativity Constraints `x \u2265 0, y \u2265 0` in Real-World LP!", "work": "Omitted `x \u2265 0, y \u2265 0`, allowing negative factory output!", "fix": "State `x \u2265 0, y \u2265 0` whenever variables represent physical quantities."},
        {"title": "Rounding a Fractional LP Vertex Without Re-Testing Constraints!", "work": "Rounded `(4.4, 2.4)` to `(4, 3)`, which violated `2x + 3y \u2264 16` (`17 > 16`)!", "fix": "Substitute candidate integer points back into EVERY constraint inequality."},
        {"title": "Using Solid Lines for Strict `<` or `>` Boundaries!", "work": "Drew solid line for `y < 2x + 1`.", "fix": "Dashed line = boundary excluded (`<, >`); solid line = boundary included (`\u2264, \u2265`)."},
        {"title": "Forgetting to Flip `<` to `>` When Dividing by `-2`!", "work": "`-2x \u2264 -8 \u21d2 x \u2264 4`.", "fix": "Dividing or multiplying by a negative reverses inequality direction (`x \u2265 4`)."},
        {"title": "Including `x = 1` in Strict `(x + 3)(x - 1)^2(x - 4) < 0`!", "work": "Reported `(-3, 4)` without removing `x = 1`.", "prompt": "At `x = 1`, `(1 - 1)^2 = 0`, and `0 < 0` is FALSE!", "fix": "Puncture even-multiplicity zeros out of strict `<` or `>` intervals."},
    ],
    "challenge_spotlight": {
        "title": "`[EXTENDED]` Multiplying by the SQUARE `(x - 1)^2` Shortcut for Rational Inequalities!",
        "problem": "Why IS it `100%` legal (for `x \u2260 1`) to multiply `(x + 5)/(x - 1) \u2265 3` by **`(x - 1)^2`**—and show it yields `(1, 4]` in two lines!",
        "hint": "For every `x \u2260 1`, `(x - 1)^2 > 0` is **strictly positive**!",
        "solution_outline": "For `x \u2260 1`: `(x + 5)(x - 1) \u2265 3(x - 1)^2 \u21d4 (x - 1)[(x + 5) - 3(x - 1)] \u2265 0 \u21d4 (x - 1)(8 - 2x) \u2265 0 \u21d4 (x - 1)(x - 4) \u2264 0` with `x \u2260 1 \u21d2 (1, 4]`!",
    },
    "applications_title": "Hospital Operating-Room Scheduling, Humanitarian Cargo Routing, Diet Nutrition LP & Structural Safety Envelopes",
    "idu": ("Individuals and Societies (Global Development — World Food Programme Nutritious Basket LP)", "Minimising daily ration cost `C = \u03a3 p_i x_i` subject to WHO minimum protein, iron, and kilocalorie constraints."),
    "service": "Personal Project: Optimising timber cut-sheets and budget allocations for a student makerspace build.",
    "rubrics": default_rubrics(6, "Multi-Constraint Linear Programming & Rational Sign Analysis"),
    "summary": [
        "Corner-Point Theorem: linear `P = ax + by` on a bounded convex polygon attains its extrema at polygon vertices.",
        "Integer LP (`x, y \u2208 \u2124_{\u2265 0}`): test feasible integer lattice points near the real optimum.",
        "**`[EXTENDED]`** Quadratic `(x - r_1)(x - r_2)`: `< 0` inside `(r_1, r_2)`, `> 0` outside `(-\u221e, r_1) \u222a (r_2, \u221e)`.",
        "**`[EXTENDED]`** Rational inequalities: rewrite as `N(x)/Q(x) \u2276 0` (`never cross-multiply by unknown sign; exclude Q(x) = 0`).",
    ],
    "glossary": [
        ("Linear Programming", "Optimising a linear objective `P = ax + by` subject to linear inequality constraints."),
        ("Corner-Point Theorem", "Principle that extrema of a linear objective on a convex polygon occur at vertices."),
        ("Sign chart", "Number-line table tracking `+ / -` signs of factors across critical zeros and poles."),
        ("Shadow price", "Increase in `P_{max}` gained by relaxing a binding resource cap by `1` unit."),
    ],
    "reflections": [
        "Why did George Dantzig's `1947` Linear Programming revolution transform airlines, supply chains, and food aid worldwide?",
        "Why is `(x + 5)/(x - 1) \u2265 3` the ultimate litmus test of algebraic discipline (`never multiplying by unknown sign`)?",
        "How does `\u0394 < 0` connect Chapter 9 inequalities back to Chapters 4–5 polynomial geometry?",
        "Next in Chapter 10: **Coordinate Geometry, Similarity Scale Factors, 3D Mensuration & 3D Trigonometry**!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
