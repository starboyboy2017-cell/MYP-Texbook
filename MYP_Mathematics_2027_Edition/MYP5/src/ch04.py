"""MYP Mathematics 5 — Chapter 04: Algebraic Fractions, Quadratic Equations, Parabola Models and Non-Linear Systems."""
import diagrams as D
from qgen_myp5 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table

SPEC = {
    "num": 4,
    "branch": "Algebra",
    "unit_title": "Rational Expressions, Three Forms of Quadratics, Discriminant & Non-Linear Systems",
    "title": "Algebraic Fractions, Quadratic Equations, Parabola Models and Non-Linear Systems",
    "kicker": "ALGEBRA  \u00b7  STANDARD & [EXTENDED]  \u00b7  QUADRATICS, ALGEBRAIC FRACTIONS & SYSTEMS",
    "key_concept": "Form",
    "related_concepts": "Equivalence, Simplification, Models",
    "global_context": "Scientific and technical innovation",
    "exploration": "adaptation, ingenuity and progress",
    "soi": "Moving fluently among simplified rational and equivalent quadratic forms unlocks roots, extrema, and tangency conditions in engineering optimization models.",
    "factual": "How do rational equations, the three equivalent quadratic forms, discriminant parameter inequalities (`Δ > 0, = 0, < 0`), and line-curve systems work?",
    "conceptual": "Why does each equivalent quadratic form—standard, factored, and vertex—expose a different geometric invariant without altering the underlying parabola?",
    "debatable": "When designing arches, antennas, or pricing models, is algebraic completing-the-square optimization superior to numerical trial and error?",
    "concept_link": "Algebraic **simplification** and three-form **equivalence** let quadratic and rational **forms** solve constrained engineering **models**.",
    "gc_link": "Through **Scientific and technical innovation** (*adaptation, ingenuity and progress*), parabolic reflectors, bridge spans, and tangent trajectories depend on quadratic structure.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (selecting the optimal quadratic form for roots vs turning points) & Communication (factor-before-cancelling discipline)",
    "intro": (
        "Why do engineers write the **exact same parabola** in three different algebraic costumes—and why does cancelling "
        "`x` across `(x^2 + 3x)/(x + 3)` fail unless you factor first?! Chapter 4 consolidates **MYP 5 Standard and "
        "`[EXTENDED]` core algebra**: **algebraic fractions & multi-occurrence formula transposition**, **solving quadratic "
        "equations** (factorising `ax^2 + bx + c`, completing the square, the quadratic formula, and **`[EXTENDED]` "
        "discriminant `\u0394` & Vieta's root relations**), **the three forms of quadratic functions & real-world optimisation**, "
        "and **simultaneous linear–quadratic / rational systems**."
    ),
    "objectives": [
        "Simplify, add, subtract, multiply, and divide **algebraic fractions** (`stating excluded values`), and rearrange formulae where the subject occurs in multiple terms.",
        "Solve quadratic equations by **factorisation (`a = 1` & `a \u2260 1`)**, **completing the square**, and the **quadratic formula**, and **`[EXTENDED]`** analyse root nature via **`\u0394 = b^2 - 4ac`**.",
        "Convert fluently among **standard (`ax^2+bx+c`)**, **factored (`a(x-p)(x-q)`)**, and **vertex (`a(x-h)^2+k`)** parabola forms to model projectiles, suspension cables, and maximum revenue.",
        "Solve **simultaneous linear–quadratic systems** algebraically and graphically (including **`[EXTENDED]` tangency conditions `\u0394 = 0`** and **rational equations**).",
    ],
    "prior": "MYP 4 Chapters 4 & 6 (Algebraic fractions, quadratic equations & parabola graphs) & MYP 5 Chapter 1 (Surds & set intervals)",
    "warmup_diag": lambda c, x, y, w, h: D.curve_graph(
        c, x, y, w, h, kind="parabola", coeffs=(1, -4, -5), xlim=(-3, 7), ylim=(-10, 10), label="y = (x - 2)^2 - 9"
    ),
    "warmup_diag_h": 58,
    "explore": {
        "title": "Three Costumes, One Parabola — Which Form Reveals What Instantly?!",
        "intro": "Inspect `f(x) = 2x^2 - 12x + 10`, `f(x) = 2(x - 1)(x - 5)`, and `f(x) = 2(x - 3)^2 - 8`:",
        "steps": [
            "Expand `2(x - 1)(x - 5)` and `2(x - 3)^2 - 8`: both simplify identically to **`2x^2 - 12x + 10`** for every `x \u2208 R`!",
            "**Standard form `2x^2 - 12x + 10`** hands you the **`y`-intercept `(0, 10)`** on sight; **Factored form `2(x - 1)(x - 5)`** hands you the **`x`-intercepts `(1, 0)` & `(5, 0)`** (`midpoint x = 3`); **Vertex form `2(x - 3)^2 - 8`** proves `(x - 3)^2 \u2265 0 \u21d2 f(x) \u2265 -8`, handing you the **minimum vertex `(3, -8)`** without calculus!",
            "Notice how vertex abscissa `h = (p + q)/2 = -b / (2a) = 12 / 4 = 3` unifies all three forms!",
        ],
        "conjecture": "Algebraic equivalence is strategic: choose the representation that exposes the exact geometric feature your problem asks for!",
    },
    "sections": [
        {
            "num": "4.1",
            "title": "Algebraic Fractions & Multi-Occurrence Formula Rearrangement",
            "crit": "A, C",
            "paragraphs": [
                "**Golden Law of Algebraic Fractions:** You may cancel **common FACTORS** of the entire numerator and denominator—NEVER terms separated by `+` or `-`! Factorise completely first, and record **domain restrictions** (`denominator \u2260 0` before AND after cancelling):\n"
                "**`(x^2 - 9) / (x^2 + x - 6) = (x - 3)(x + 3) / ((x + 3)(x - 2)) = (x - 3) / (x - 2)`** (`x \u2260 -3, 2`).\n"
                "To add or subtract algebraic fractions, factor denominators first to find the **lowest common denominator (`LCD`)**. When rearranging a formula such as `y = (ax + b)/(cx + d)` where target subject `x` appears **twice**: (1) clear denominators; (2) expand; (3) **collect ALL `x`-terms on one side** and non-`x` terms on the other; (4) **factor out `x`** and divide!",
            ],
            "key_terms": [
                ("Excluded value", "Any input making an original denominator zero (`must be stated even if the factor cancels`)."),
                ("Lowest Common Denominator (`LCD`)", "Smallest polynomial multiple divisible by every fraction's denominator."),
            ],
        },
        {
            "num": "4.2",
            "title": "Solving Quadratic Equations: Factorisation, Completing the Square & Formula",
            "crit": "A, C",
            "paragraphs": [
                "Every quadratic equation rearranges to **`ax^2 + bx + c = 0`** (`a \u2260 0`), solvable by three complementary methods:\n"
                "1. **Null Factor Law (`AB = 0 \u21d4 A = 0` or `B = 0`):** For non-monic `ax^2 + bx + c`, split `bx = px + qx` with `pq = ac` and `p + q = b`, then factor by grouping.\n"
                "2. **Completing the Square:** Factor out `a` from the first two terms (`a[x^2 + (b/a)x] + c = a[(x + b/(2a))^2 - b^2/(4a^2)] + c`) to extract exact surd roots AND the vertex simultaneously!\n"
                "3. **The Quadratic Formula:** Completing the square on general `ax^2 + bx + c = 0` proves:\n"
                "**`x = (-b \u00b1 \u221a(b^2 - 4ac)) / (2a)`**.",
            ],
        },
        {
            "num": "4.3",
            "title": "`[EXTENDED]` The Discriminant `\u0394 = b^2 - 4ac` & Sum/Product of Roots",
            "crit": "A, B, C",
            "paragraphs": [
                "Under the radical sits the **discriminant `\u0394 = b^2 - 4ac`**, classifying roots & `x`-axis intersections without solving:\n"
                "\u2022 **`\u0394 > 0`:** **Two distinct real roots** (`parabola cuts x-axis twice`; rational roots iff `a, b, c \u2208 Q` and `\u0394` is a perfect square).\n"
                "\u2022 **`\u0394 = 0`:** **One repeated real root `x = -b/(2a)`** (`parabola is TANGENT to the x-axis`).\n"
                "\u2022 **`\u0394 < 0`:** **No real roots** (`if a > 0, ax^2+bx+c > 0 for ALL x \u2208 R`; `if a < 0, ax^2+bx+c < 0 for ALL x \u2208 R`).\n"
                "**`[EXTENDED]` Vieta's Formulas:** If `r_1, r_2` are roots of `ax^2 + bx + c = 0`, comparing with `a(x - r_1)(x - r_2) = ax^2 - a(r_1+r_2)x + a r_1 r_2` yields **`r_1 + r_2 = -b/a`** and **`r_1 r_2 = c/a`**!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.curve_graph(
                    c, x, y, w, h, kind="parabola", coeffs=(1, -2, 1), xlim=(-2, 4), ylim=(-2, 6), label="Delta = 0: tangent at x = 1"
                ),
                "h": 56,
                "cap": "[EXTENDED] Discriminant geometry: Delta > 0 (two x-cuts), Delta = 0 (tangent vertex on x-axis), Delta < 0 (no real x-cuts).",
            },
        },
        {
            "num": "4.4",
            "title": "Three Forms of Quadratic Functions & Real-World Optimisation",
            "crit": "A, C, D",
            "paragraphs": [
                "For any quadratic model `y = f(x)` (`a > 0` opens upward `\u222a` with **minimum `k`**; `a < 0` opens downward `\u2229` with **maximum `k`**):\n"
                "\u2022 **Standard form `y = ax^2 + bx + c`:** `y`-intercept `(0, c)`, axis of symmetry **`x = -b / (2a)`**.\n"
                "\u2022 **Factored form `y = a(x - p)(x - q)`:** `x`-intercepts `(p, 0), (q, 0)`, axis **`x = (p + q) / 2`**.\n"
                "\u2022 **Vertex form `y = a(x - h)^2 + k`:** turning point **`V(h, k)`**, range `[k, \u221e)` (`a > 0`) or `(-\u221e, k]` (`a < 0`).\n"
                "When fitting a parabola equation from a graph: plug known roots `(p, 0), (q, 0)` into `y = a(x - p)(x - q)` (or known vertex `(h, k)` into `y = a(x - h)^2 + k`) and use **one additional point** to determine scale factor **`a`**!",
            ],
        },
        {
            "num": "4.5",
            "title": "Non-Linear Simultaneous Systems & `[EXTENDED]` Rational Equations",
            "crit": "A, C, D",
            "paragraphs": [
                "Intersecting line `y = mx + d` with parabola `y = ax^2 + bx + c` (or circle `x^2 + y^2 = r^2`) substitutes `y` into the curve to form a **resultant quadratic `Ax^2 + Bx + C = 0`**:\n"
                "\u2022 `\u0394 > 0 \u21d4` **secant** (`2` intersection points);   `\u0394 = 0 \u21d4` **tangent** (`1` point of contact);   `\u0394 < 0 \u21d4` **miss** (`0` real intersections)!\n"
                "**`[EXTENDED]` Rational Equations:** Multiply every term of `P(x)/Q(x) + R(x)/S(x) = k` by the **`LCD`** (`recording Q(x) \u2260 0, S(x) \u2260 0`), solve the resulting polynomial equation, and **reject any extraneous root** that zeros an original denominator!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.curve_graph(
                    c, x, y, w, h, kind="parabola", coeffs=(1, -2, -3), xlim=(-3, 5), ylim=(-5, 8), label="Line-Parabola System"
                ),
                "h": 56,
                "cap": "Simultaneous line-parabola intersections correspond to the real roots of ax^2 + (b - m)x + (c - d) = 0.",
            },
        },
    ],
    "worked_examples": [
        {
            "title": "Subtracting Algebraic Fractions With Factorised Denominators",
            "problem": "Simplify `5 / (x^2 - 4) - 2 / (x^2 + 5x + 6)` into a single simplified fraction, stating excluded values.",
            "steps": [
                ("Factor denominators to find `LCD`", "`x^2 - 4 = (x - 2)(x + 2)` and `x^2 + 5x + 6 = (x + 2)(x + 3) \u21d2 LCD = (x - 2)(x + 2)(x + 3)` (`x \u2260 -3, -2, 2`)"),
                ("Combine numerators carefully (`distribute -2`!)", "`[5(x + 3) - 2(x - 2)] / LCD = (5x + 15 - 2x + 4) / LCD = (3x + 19) / ((x - 2)(x + 2)(x + 3))`"),
            ],
            "answer": "`(3x + 19) / ((x - 2)(x + 2)(x + 3))`, `x \u2260 -3, -2, 2`",
            "check": "Test `x = 0`: `5/(-4) - 2/6 = -5/4 - 1/3 = -19/12`; formula gives `19 / ((-2)(2)(3)) = -19/12` \u2713!",
        },
        {
            "title": "Transposing a Multi-Occurrence Formula (`Lens / Parallel Resistor Type`)",
            "problem": "Make `u` the subject of `f = (u v) / (u + v)`.",
            "steps": [
                ("Multiply by `(u + v)` and expand", "`f(u + v) = uv \u21d2 fu + fv = uv`"),
                ("Collect all `u`-terms on one side & factor `u`!", "`fv = uv - fu = u(v - f) \u21d2 u = (f v) / (v - f)` (`v \u2260 f`)"),
            ],
            "answer": "`u = (f v) / (v - f)`",
            "check": "Test `u = 6, v = 3 \u21d2 f = 18/9 = 2`; formula gives `u = (2 \u00d7 3)/(3 - 2) = 6` \u2713!",
        },
        {
            "title": "Completing the Square When `a \u2260 1` to Find Vertex & Exact Surd Roots",
            "problem": "Write `f(x) = 2x^2 - 12x + 11` in vertex form `a(x - h)^2 + k`. Hence state the vertex and exact solutions to `f(x) = 0`.",
            "steps": [
                ("Factor `2` out of the `x^2` and `x` terms", "`f(x) = 2(x^2 - 6x) + 11 = 2[(x - 3)^2 - 9] + 11 = 2(x - 3)^2 - 18 + 11 = 2(x - 3)^2 - 7`"),
                ("Read vertex & solve `2(x - 3)^2 = 7`", "Minimum vertex `V(3, -7)`; `(x - 3)^2 = 7/2 \u21d2 x = 3 \u00b1 \u221a(7/2) = 3 \u00b1 \u221a14 / 2`"),
            ],
            "answer": "`f(x) = 2(x - 3)^2 - 7`; vertex `(3, -7)`; roots `x = (6 \u00b1 \u221a14) / 2`",
            "check": "Watch `-9` inside `2[\u22ef]`: multiplying by `2` gives `-18` (NOT `-9`)!",
        },
        {
            "title": "`[EXTENDED]` Parameter `k` Tangency & Positive-Definite Discriminant Analysis",
            "problem": "Find the values of `k` for which `f(x) = x^2 + (k - 2)x + (k + 1)` touches the `x`-axis tangentially (`1` repeated root).",
            "steps": [
                ("Set discriminant `\u0394 = b^2 - 4ac = 0`", "`(k - 2)^2 - 4(1)(k + 1) = 0 \u21d2 k^2 - 4k + 4 - 4k - 4 = 0`"),
                ("Factorise resultant `k`-quadratic", "`k^2 - 8k = k(k - 8) = 0 \u21d2 k = 0` or `k = 8`"),
            ],
            "answer": "`k = 0` or `k = 8`",
            "check": "`k = 0 \u21d2 x^2 - 2x + 1 = (x - 1)^2` \u2713; `k = 8 \u21d2 x^2 + 6x + 9 = (x + 3)^2` \u2713!",
        },
        {
            "title": "Quadratic Revenue & Enclosure Optimisation (`Criterion D`)",
            "problem": "A theatre sells `400` tickets at `$20` each. Every `$1` price rise `x` loses `10` customers. Find the ticket price that maximises revenue `R(x)` and the maximum revenue.",
            "steps": [
                ("Form factored revenue model `Price \u00d7 Attendance`", "`R(x) = (20 + x)(400 - 10x)` with roots `x = -20` and `x = 40`"),
                ("Use symmetry midpoint `h = (p + q)/2`!", "`x_{opt} = (-20 + 40) / 2 = 10 \u21d2` optimal price `$20 + $10 = $30`, attendance `300`, `R_{max} = 30 \u00d7 300 = $9000`"),
            ],
            "answer": "Optimal price `$30` per ticket, yielding `R_{max} = $9000` (`+$1000` above baseline `$8000`)",
            "check": "Midpoint of factored roots `(-20 + 40)/2 = 10` finds the vertex in `5` seconds without expanding!",
        },
        {
            "title": "Non-Linear Simultaneous System (`Line Meeting a Circle`)",
            "problem": "Solve the simultaneous system `y = 2x - 5` and `x^2 + y^2 = 10`.",
            "steps": [
                ("Substitute `y = 2x - 5` into `x^2 + y^2 = 10`", "`x^2 + (2x - 5)^2 = 10 \u21d2 x^2 + 4x^2 - 20x + 25 - 10 = 0 \u21d2 5x^2 - 20x + 15 = 0`"),
                ("Divide by `5`, factorise & back-substitute into the LINEAR equation!", "`x^2 - 4x + 3 = (x - 1)(x - 3) = 0 \u21d2 (1, -3)` and `(3, 1)`"),
            ],
            "answer": "`(1, -3)` and `(3, 1)`",
            "check": "Both `1^2 + (-3)^2 = 10` and `3^2 + 1^2 = 10` satisfy the circle AND `y = 2x - 5` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Rational Equation With an Extraneous Root Trap!",
            "problem": "Solve `x / (x - 3) + 3 / (x + 1) = 12 / ((x - 3)(x + 1))`.",
            "steps": [
                ("State excluded values FIRST: `x \u2260 3` and `x \u2260 -1`!", "Multiply through by `LCD = (x - 3)(x + 1)`: `x(x + 1) + 3(x - 3) = 12`"),
                ("Expand, solve quadratic & filter against `x \u2260 3, -1`!", "`x^2 + x + 3x - 9 - 12 = 0 \u21d2 x^2 + 4x - 21 = (x + 7)(x - 3) = 0 \u21d2 x = -7` (**reject `x = 3` since `x - 3 = 0`!**)"),
            ],
            "answer": "`x = -7` only (`x = 3` is extraneous!)",
            "check": "At `x = -7`: `(-7)/(-10) + 3/(-6) = 7/10 - 5/10 = 2/10 = 1/5`, and `12/((-10)(-6)) = 12/60 = 1/5` \u2713!",
        },
    ],
    "challenge_spotlight": {
        "title": "`[EXTENDED]` Vieta's Symmetric Sums Without Finding Either Root!",
        "problem": "The quadratic `2x^2 - 7x + 4 = 0` has irrational roots `\u03b1` and `\u03b2`. Without solving for `\u03b1` or `\u03b2`, find the exact rational value of `\u03b1^2 + \u03b2^2` and `1/\u03b1 + 1/\u03b2`!",
        "hint": "Use `\u03b1 + \u03b2 = -b/a = 7/2` and `\u03b1\u03b2 = c/a = 2`, together with `\u03b1^2 + \u03b2^2 = (\u03b1 + \u03b2)^2 - 2\u03b1\u03b2`!",
        "solution_outline": "`\u03b1^2 + \u03b2^2 = (7/2)^2 - 2(2) = 49/4 - 16/4 = 33/4`, and `1/\u03b1 + 1/\u03b2 = (\u03b1 + \u03b2)/(\u03b1\u03b2) = (7/2)/2 = 7/4`!",
    },
    "mispractices": [
        {"title": "Cancelling Terms Instead of Factors in `(x^2 + 4)/(x + 4)`!", "work": "Crossed out `4` and `x` to get `x`.", "prompt": "Test `x = 2`: `(4 + 4)/(2 + 4) = 8/6 = 4/3 \u2260 2`!", "fix": "Factor numerator and denominator completely FIRST; `x^2 + 4` is irreducible over `R`, so `(x^2 + 4)/(x + 4)` cannot be simplified."},
        {"title": "Dropping Brackets Around Subtracted Numerators!", "work": "`5/(x+1) - (2x - 3)/(x+1) = (5 - 2x - 3)/(x+1)`.", "prompt": "The minus sign applies to the ENTIRE second numerator `(2x - 3)`!", "fix": "`5 - (2x - 3) = 5 - 2x + 3 = 8 - 2x`."},
        {"title": "Forgetting Factor `a` When Completing the Square on `2x^2 - 12x + 11`!", "work": "`2(x - 3)^2 - 9 + 11 = 2(x - 3)^2 + 2`.", "prompt": "Inside `2[(x - 3)^2 - 9]`, `-9` is multiplied by `2`!", "fix": "`2[(x - 3)^2 - 9] + 11 = 2(x - 3)^2 - 18 + 11 = 2(x - 3)^2 - 7`."},
        {"title": "Dividing Out `x` in `3x^2 = 12x` and Losing Root `x = 0`!", "work": "Divided by `x` to get `3x = 12 \u21d2 x = 4`.", "prompt": "Never divide by a variable expression that could equal `0`!", "fix": "Rearrange & factor: `3x^2 - 12x = 3x(x - 4) = 0 \u21d2 x = 0` or `x = 4`."},
        {"title": "Misreading Vertex Sign in `y = a(x + 4)^2 - 5` as `(4, -5)`!", "work": "Stated vertex `(4, -5)`.", "prompt": "Compare `(x + 4)` with `(x - h)`: `x + 4 = x - (-4)`!", "fix": "Vertex is `(-4, -5)` (`x = -4` makes `(x + 4)^2 = 0`)."},
        {"title": "Substituting Back Into the Circle Instead of the Line!", "work": "Plugged `x = 1` into `x^2 + y^2 = 10 \u21d2 y = \u00b13` (`creating fake points (1, 3)`!).", "prompt": "`(1, +3)` does NOT lie on `y = 2x - 5`!", "fix": "Always back-substitute `x` into the **linear** equation (`y = 2(1) - 5 = -3`) so each `x` pairs with its true `y`!"},
        {"title": "Keeping Extraneous Roots That Zero a Rational Denominator!", "work": "Accepted `x = 3` in `x/(x - 3) + \u22ef`.", "prompt": "Division by `0` is undefined!", "fix": "Write excluded domain values (`x \u2260 3`) at Step 1 and reject any matching candidate root."},
        {"title": "Using `-b^2` Instead of `(-b)^2` for Negative `b` in `\u0394 = b^2 - 4ac`!", "work": "For `b = -5`, typed `-5^2 - 4(1)(6) = -25 - 24 = -49`.", "prompt": "`(-5)^2 = +25`, never `-25`!", "fix": "Always wrap negative `b` in parentheses: `(-5)^2 - 4(1)(6) = 25 - 24 = +1`."},
    ],
    "idu": ("Physics & Structural Engineering", "Parabolic suspension bridges, solar concentrator dishes, projectile trajectories `y = x tan \u03b8 - g x^2 / (2 v_0^2 cos^2 \u03b8)`, and thin-lens optics `1/f = 1/u + 1/v` unite rational equations and quadratic geometry."),
    "service": "Model ticket pricing or fundraising stall revenue for a school charity event using a factored quadratic `(P_0 + kx)(N_0 - mx)` to maximise charitable funds raised while keeping entry affordable.",
    "summary": [
        "**Algebraic fractions:** Factorise numerators and denominators completely before cancelling; state all excluded values (`Q(x) \u2260 0`).",
        "**Multi-occurrence formulae:** Clear fractions, collect all target-variable terms on one side, **factor out the target**, and divide.",
        "**Quadratic solutions:** Factorising, completing the square `a(x - h)^2 + k`, and `x = (-b \u00b1 \u221a(b^2 - 4ac))/(2a)`.",
        "**`[EXTENDED]` Discriminant `\u0394 = b^2 - 4ac`:** `\u0394 > 0` (`2` real roots), `\u0394 = 0` (`1` tangent repeated root), `\u0394 < 0` (`0` real roots); Vieta: `r_1 + r_2 = -b/a`, `r_1 r_2 = c/a`.",
        "**Three parabola forms:** Standard (`y`-intercept `c`), Factored (`x`-intercepts `p, q`, axis `(p+q)/2`), Vertex (`turning point (h, k)` at `h = -b/(2a)`).",
        "**Non-linear systems:** Substitute linear expression into non-linear equation, check `\u0394` for secant/tangent/miss, and back-substitute into the linear equation.",
    ],
    "glossary": [
        ("Algebraic fraction", "Quotient `P(x)/Q(x)` of polynomials defined where `Q(x) \u2260 0`."),
        ("Completing the square", "Rewriting `ax^2 + bx + c` as `a(x - h)^2 + k` to expose vertex `(h, k)` and exact roots."),
        ("Discriminant (`\u0394`)", "Quantity `b^2 - 4ac` governing the number and nature of real quadratic roots."),
        ("Vertex (turning point)", "Global minimum (`a > 0`) or maximum (`a < 0`) point `(h, k)` of a parabola."),
        ("Axis of symmetry", "Vertical line `x = -b/(2a) = (p + q)/2` dividing a parabola into mirror halves."),
        ("Tangent line", "Line meeting a curve locally at a single repeated root (`\u0394 = 0`)."),
        ("Secant line", "Line cutting a curve at two distinct intersection points (`\u0394 > 0`)."),
        ("Extraneous root", "Spurious root introduced when multiplying by a variable `LCD` that makes an original denominator zero."),
        ("Vieta's formulas", "Direct coefficient relations `r_1 + r_2 = -b/a` and `r_1 r_2 = c/a` for quadratic roots."),
        ("Null Factor Law", "Zero-product property in `R`: `AB = 0 \u21d4 A = 0` or `B = 0`."),
    ],
    "reflections": [
        "Conceptual: How does completing the square bridge standard polynomial form (`Ch 5`) and translation geometry (`Ch 6`)?",
        "Debatable: When designing an arch bridge, is factored form (`span anchors`) or vertex form (`clearance height`) the more natural starting model?",
        "Look Ahead: Chapter 5 extends factorisation and rational graphs to cubics, quartics, and hyperbolic asymptotes!",
    ],
}

QP = build_chapter_qpack(4, n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
