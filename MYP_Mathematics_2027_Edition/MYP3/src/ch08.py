"""MYP Mathematics 3 — Chapter 08: Quadratic Equations, Non-Linear Sequences and Parabolas."""
import diagrams as D
from qgen_myp3 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 8,
    "branch": "Algebra",
    "unit_title": "Zero-Product Logic, Second Differences & Parabolic Symmetry",
    "title": "Quadratic Equations, Non-Linear Sequences and Parabolas",
    "kicker": "ALGEBRA  \u00b7  QUADRATIC EQUATIONS, SEQUENCES & PARABOLAS",
    "key_concept": "Relationships",
    "related_concepts": "Change, Patterns, Models",
    "global_context": "Scientific and technical innovation",
    "exploration": "the natural world and its laws",
    "soi": "Constant second-difference patterns and symmetric parabolic models unite accelerating change with the quadratic relationships of natural motion.",
    "factual": "How do zero-product factorisation, parabolic intercepts and turning points, and second differences (`2a`) characterise quadratic relationships?",
    "conceptual": "Why does symmetry halfway between the two roots (`x = (r_1 + r_2)/2`) always locate the maximum or minimum turning point of a parabola?",
    "debatable": "How closely do idealised parabolic projectile models match motion in the natural world once air resistance enters?",
    "concept_link": "Linking second-difference **patterns** to parabolic **models** reveals how accelerating **change** creates symmetric quadratic **relationships**.",
    "gc_link": "Exploring **Scientific and technical innovation** (*the natural world and its laws*), gravity-driven trajectories, suspension cables, and area extrema follow quadratic laws.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (connecting roots, symmetry & vertex) & Critical-thinking (Zero-Product Property)",
    "intro": (
        "Chapter 8 brings Chapter 5's quadratic factorisation to life! Using the **Null Factor (Zero-Product) Law** "
        "(`AB = 0 \u21d4 A = 0` or `B = 0`), we solve quadratic equations `ax^2 + bx + c = 0`, discover how constant "
        "**second differences (`2a`)** unlock the `n`-th term of **quadratic sequences** alongside **geometric "
        "sequences** (`u_1 r^{n-1}`), and sketch **parabolas** with their roots, `y`-intercept, axis of symmetry, and vertex."
    ),
    "objectives": [
        "Solve quadratic equations by rearranging to `ax^2 + bx + c = 0`, factorising, and applying the Zero-Product Law (plus `x^2 = k \u21d2 x = \u00b1\u221ak`).",
        "Find the `n`-th term of **quadratic sequences** `u_n = an^2 + bn + c` via second differences, and **geometric sequences** `u_n = u_1 r^{n-1}`.",
        "Sketch and analyse **parabolas** `y = ax^2 + bx + c`: concavity (`a > 0` vs `a < 0`), `y`-intercept `(0, c)`, `x`-intercepts, axis of symmetry `x = (r_1+r_2)/2 = -b/(2a)`, and vertex.",
        "Model projectile paths, arch clearances, and revenue/area optimisation, rejecting unphysical roots.",
    ],
    "prior": "MYP 3 Chapter 5 (Factorising quadratics) and MYP 1 Chapter 7 (Linear sequences)",
    "warmup_diag": lambda c, x, y, w, h: D.curve_graph(c, x, y, w, h, kind="parabola", coeffs=(1, -2, -3), xlim=(-3, 5), ylim=(-5, 6), label="y = x\u00b2 - 2x - 3"),
    "warmup_diag_h": 66,
    "explore": {
        "title": "Why Must the RHS Equal **ZERO** Before Factorising?!",
        "intro": "Compare two equations: `(A) (x - 3)(x - 5) = 0` vs `(B) (x - 3)(x - 5) = 8`.",
        "steps": [
            "If two real numbers multiply to **`0`** (`A \u00d7 B = 0`), can both be non-zero? No—at least one MUST be `0` (`x = 3` or `x = 5`)!",
            "If two real numbers multiply to **`8`** (`A \u00d7 B = 8`), must one of them equal `8`?! Test `2 \u00d7 4 = 8`, `(-1)(-8) = 8`, `16 \u00d7 0.5 = 8`—infinitely many pairs!",
            "Expand `(x - 3)(x - 5) = 8 \u2192 x^2 - 8x + 15 = 8 \u2192 x^2 - 8x + 7 = 0 \u2192 (x - 1)(x - 7) = 0`: check `x = 1` and `x = 7` in `(B)`!",
        ],
        "conjecture": "`0` is the **ONLY** number with the Zero-Product Property (`AB = 0 \u21d4 A = 0` or `B = 0`), so **always rearrange a quadratic equation to `= 0` BEFORE factorising**!",
    },
    "sections": [
        {
            "num": "8.1",
            "title": "Solving Quadratic Equations via the Zero-Product Law & `x^2 = k`",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  LOGIC",
            "paragraphs": [
                "To solve any factorisable quadratic: (1) expand and move all terms to one side so **`RHS = 0`**; (2) factorise completely; (3) set each linear factor equal to `0` (`2`, `1` repeated, or `0` real roots).",
                "**Never divide both sides by `x`!** In `x^2 = 7x`, dividing by `x` throws away the valid root `x = 0`! Instead write `x^2 - 7x = 0 \u21d2 x(x - 7) = 0 \u21d2 x = 0` or `x = 7`. And in `x^2 = 25`, remember **both** signs: `x = \u00b1 5`!",
            ],
            "key_terms": [
                ("Zero-Product Law", "`AB = 0` if and only if `A = 0` or `B = 0`."),
                ("Parabola", "U-shaped (`a > 0`) or arch-shaped (`a < 0`) symmetric graph of `y = ax^2 + bx + c`."),
            ],
        },
        {
            "num": "8.2",
            "title": "Quadratic Sequences (`2a` Second Differences) & Geometric Sequences",
            "Badge": "CRITERION A, B  \u2666  PATTERN  \u2666  GENERALIZATION",
            "paragraphs": [
                "For `u_n = an^2 + bn + c`, first differences grow linearly while the **second difference is constant and equals `2a`**! Algorithm: (1) `a = (2nd diff)/2`; (2) subtract `an^2` from each given term `u_n`; (3) find the linear rule `bn + c` of the remainder!",
                "By contrast, a **geometric sequence** multiplies by a constant **common ratio `r = u_{n+1}/u_n`**: **`u_n = u_1 \u00b7 r^{n-1}`**.",
            ],
        },
        {
            "num": "8.3",
            "title": "Graphs of Parabolas: Roots, Axis of Symmetry & Turning Point",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  SYMMETRY",
            "paragraphs": [
                "Every parabola `y = ax^2 + bx + c` (`a \u2260 0`) is perfectly mirror-symmetric across its vertical **axis of symmetry** **`x = (r_1 + r_2)/2 = -b / (2a)`**! If **`a > 0`**, the parabola opens upward (`\u222a`) with a **minimum** at its vertex; if **`a < 0`**, it opens downward (`\u2229`) with a **maximum** at its vertex.",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.curve_graph(c, x, y, w, h, kind="parabola", coeffs=(1, -4, -5), xlim=(-3, 7), ylim=(-10, 8), label="y = (x + 1)(x - 5)"),
                "h": 68,
                "cap": "Parabola y = x\u00b2 - 4x - 5 with roots (-1, 0), (5, 0), axis x = 2, and minimum vertex (2, -9).",
            },
        },
        {
            "num": "8.4",
            "title": "Quadratic Modelling: Projectiles, Arches & Area Optimisation",
            "Badge": "CRITERION A, D  \u2666  CHANGE  \u2666  OPTIMISATION",
            "paragraphs": [
                "In projectile height `h(t) = -5t^2 + 20t + 25`, `h(0) = 25 m` is launch height, the vertex `(2, 45 m)` gives time and height of **peak apex**, and the positive root `h(t) = 0` (`t = 5 s`) gives **ground impact** (reject `t = -1 s` because `t \u2265 0`!).",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Rearranging & Solving a Non-Monic Quadratic",
            "problem": "Solve `3x^2 - 2x = 8`.",
            "steps": [
                ("Move `8` to LHS (`= 0`!)", "`3x^2 - 2x - 8 = 0`"),
                ("Factorise (`ac = -24 \u2192 -6, +4`)", "`(3x + 4)(x - 2) = 0`"),
                ("Apply Zero-Product Law", "`x = -4/3` or `x = 2`"),
            ],
            "answer": "`x = -4/3` or `x = 2`",
            "check": "At `x = -4/3`: `3(16/9) - 2(-4/3) = 16/3 + 8/3 = 24/3 = 8` \u2713.",
        },
        {
            "title": "Quadratic Fractional Equation",
            "problem": "Solve `x + 3 = 10 / x` (`x \u2260 0`).",
            "steps": [
                ("Multiply through by `x` & rearrange", "`x^2 + 3x = 10 \u21d2 x^2 + 3x - 10 = 0`"),
                ("Factorise", "`(x + 5)(x - 2) = 0 \u21d2 x = -5` or `x = 2`"),
            ],
            "answer": "`x = -5` or `x = 2`",
            "check": "`-5 + 3 = -2 = 10/(-5)` \u2713 and `2 + 3 = 5 = 10/2` \u2713.",
        },
        {
            "title": "Finding the `n`-th Term of a Quadratic Sequence",
            "problem": "Find `u_n` for `5, 12, 23, 38, 57, \u2026` and calculate `u_{20}`.",
            "steps": [
                ("1st & 2nd differences", "1st diffs: `7, 11, 15, 19`; 2nd diffs: `4, 4, 4 \u21d2 2a = 4 \u21d2 a = 2`"),
                ("Subtract `2n^2` (`2, 8, 18, 32, 50`)", "Remainder: `3, 4, 5, 6, 7`, which is `n + 2`!"),
                ("Combine & evaluate `u_{20}`", "`u_n = 2n^2 + n + 2`; `u_{20} = 2(400) + 20 + 2 = 822`"),
            ],
            "answer": "`u_n = 2n^2 + n + 2`; `u_{20} = 822`",
            "check": "`n = 4`: `2(16) + 4 + 2 = 38` \u2713.",
        },
        {
            "title": "Full Parabola Feature Analysis (`a < 0`)",
            "problem": "For `y = -x^2 + 6x - 5`, find the `y`-intercept, `x`-intercepts, axis of symmetry, and maximum turning point.",
            "steps": [
                ("`y`-intercept (`x = 0`)", "`(0, -5)`"),
                ("Set `y = 0` (multiply by `-1`)", "`x^2 - 6x + 5 = 0 \u21d2 (x - 1)(x - 5) = 0 \u21d2 (1, 0)` and `(5, 0)`"),
                ("Midpoint axis & vertex `y`", "`x = (1 + 5)/2 = 3`; `y(3) = -9 + 18 - 5 = 4 \u21d2` max vertex `(3, 4)`"),
            ],
            "answer": "`(0, -5)`; roots `(1, 0), (5, 0)`; axis `x = 3`; max `(3, 4)`",
            "check": "`a = -1 < 0` confirms arch with maximum `(3, 4)` \u2713.",
        },
        {
            "title": "Geometric Sequence Ratio & Term",
            "problem": "A geometric sequence has `u_2 = 12` and `u_5 = -96`. Find common ratio `r`, `u_1`, and `u_8`.",
            "steps": [
                ("Divide `u_5 / u_2 = r^3`", "`r^3 = -96 / 12 = -8 \u21d2 r = \u221b(-8) = -2`"),
                ("Find `u_1` and `u_8`", "`u_1 = 12 / (-2) = -6`; `u_8 = (-6)(-2)^7 = (-6)(-128) = 768`"),
            ],
            "answer": "`r = -2`, `u_1 = -6`, `u_8 = 768`",
            "check": "Terms alternate sign: `-6, 12, -24, 48, -96` \u2713.",
        },
        {
            "title": "Fencing Against a Barn Wall (Area Optimisation)",
            "problem": "A farmer uses `40 m` of fencing for three sides of a rectangular pen against a straight barn wall (`width = x`, `length = 40 - 2x`). Find `x` that **maximises** the enclosed area `A(x) = x(40 - 2x)`.",
            "steps": [
                ("Identify roots of `A(x) = 0`", "`x = 0` and `40 - 2x = 0 \u21d2 x = 20`"),
                ("Vertex lies halfway between roots!", "`x = (0 + 20)/2 = 10 m \u21d2` length `= 20 m`, max area `= 10 \u00d7 20 = 200 m^2`!"),
            ],
            "answer": "`10 m \u00d7 20 m` gives maximum area `200 m^2`",
            "check": "Notice `10 \u00d7 20 = 200 > 9 \u00d7 22 = 198` and `> 11 \u00d7 18 = 198` \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Dividing Both Sides by `x` and Losing `x = 0`!", "work": "`5x^2 = 15x \u21d2 5x = 15 \u21d2 x = 3`.", "prompt": "Test `x = 0` in `5x^2 = 15x`!", "fix": "`5x^2 - 15x = 0 \u21d2 5x(x - 3) = 0 \u21d2 x = 0` **or** `x = 3`!"},
        {"title": "Setting Factors Equal to Non-Zero RHS (`(x-2)(x+3) = 6`)!", "work": "`(x - 2)(x + 3) = 6 \u21d2 x - 2 = 6` or `x + 3 = 6`.", "prompt": "Does `A \u00d7 B = 6` imply `A = 6` or `B = 6`?!", "fix": "Expand & rearrange to `= 0`: `x^2 + x - 12 = 0 \u21d2 (x+4)(x-3) = 0 \u21d2 x = -4, 3`."},
        {"title": "Forgetting `-` Sign in `x^2 = 36 \u21d2 x = 6` Only!", "work": "Wrote `x = 6`.", "prompt": "What is `(-6)^2`?", "fix": "`x = \u00b1 6` (`+6` and `-6`)."},
        {"title": "Forgetting to Halve the Second Difference (`a = 2nd diff`!)", "work": "2nd diff `= 6 \u21d2 u_n = 6n^2 + \u2026`.", "prompt": "Recall `2a = 2nd diff`!", "fix": "`a = 6 / 2 = 3` (`3n^2 + \u2026`)."},
        {"title": "Evaluating `-3^2` as `+9` at Vertex of `y = -x^2 + 6x - 5`!", "work": "`y(3) = (-3)^2 + 18 - 5 = 22`.", "prompt": "`-x^2` means `-(x^2)`!", "fix": "`-(3^2) + 18 - 5 = -9 + 18 - 5 = 4`."},
        {"title": "Reading Roots Backwards Off `(x - 4)(x + 1) = 0`", "work": "Roots are `x = -4` and `x = +1`.", "prompt": "Solve `x - 4 = 0`!", "fix": "`x - 4 = 0 \u21d2 x = +4`, and `x + 1 = 0 \u21d2 x = -1`."},
        {"title": "Keeping Negative Width `w = -12 m` in a Geometry Answer", "work": "Garden width is `7 m` or `-12 m`.", "prompt": "Can physical length be negative?", "fix": "Explicitly state *'reject `w = -12` since `w > 0`'*."},
        {"title": "Using `u_n = u_1 r^n` Instead of `u_1 r^{n-1}`", "work": "For `3, 6, 12, \u2026`, wrote `u_n = 3 \u00b7 2^n` (`u_1 = 6`!).", "prompt": "Check `n = 1`: `2^{1-1} = 2^0 = 1`!", "fix": "`u_n = u_1 \u00b7 r^{n-1}`."},
    ],
    "challenge_spotlight": {
        "title": "Handshake & Diagonal Connection (`T_{n-1}` vs Quadratics)",
        "problem": "In a chess tournament every pair of `n` players plays `1` game, and `78` games are played in total. How many players `n` entered?",
        "hint": "Each of `n` players plays `n - 1` others, double-counting every pair: `n(n - 1)/2 = 78`!",
        "solution_outline": "`n^2 - n - 156 = 0 \u21d2 (n - 13)(n + 12) = 0`. Rejecting `-12` gives **`n = 13` players**!",
    },
    "applications_title": "Suspension-Bridge Arches, Ballistics Safety, Revenue Pricing & Geometric Viral Growth",
    "idu": ("Sciences (Physics — Projectile Kinematics) & Economics", "Analysing `s = ut - (1/2)gt^2` parabolic trajectories and quadratic revenue curves `R(p) = p(A - Bp)`."),
    "service": "Community Project: Pricing charity fundraiser tickets at the parabolic vertex while offering equitable youth scholarships.",
    "rubrics": default_rubrics(6, "Fountain Arch Clearance & Fundraiser Revenue Parabola"),
    "summary": [
        "**Zero-Product Law:** rearrange to `ax^2 + bx + c = 0` BEFORE factorising (`AB = 0 \u21d4 A=0` or `B=0`).",
        "Quadratic sequence `u_n = an^2 + bn + c` has constant **second difference `= 2a`**; geometric has `u_n = u_1 r^{n-1}`.",
        "Parabola `y = ax^2 + bx + c`: axis of symmetry `x = (r_1+r_2)/2 = -b/(2a)`, vertex on that axis.",
        "Always reject extraneous algebraic roots violating physical domains (`t \u2265 0`, `w > 0`).",
    ],
    "glossary": [
        ("Zero-Product Law", "Property of real numbers: `AB = 0 \u21d4 A = 0` or `B = 0`."),
        ("Roots (`Zeros`)", "Solutions of `f(x) = 0`, corresponding to `x`-intercepts `(r, 0)` of `y = f(x)`."),
        ("Vertex (Turning point)", "Minimum (`a > 0`) or maximum (`a < 0`) point of a parabola on its axis of symmetry."),
        ("Second difference", "Difference of consecutive first differences; constant `2a` iff sequence is quadratic."),
        ("Geometric sequence", "Sequence `u_n = u_1 r^{n-1}` with constant multiplicative ratio `r`."),
    ],
    "reflections": [
        "How did parabolic symmetry let us maximise the `40 m` barn fence area (`200 m^2`) without any calculus?",
        "Why is dividing an equation by an unknown variable `x` one of the riskiest moves in algebra?",
        "What if a parabola like `y = x^2 - 4x + 1` crosses the `x`-axis at **irrational** surd roots? In *MYP 4* we will complete the square to derive the famous Quadratic Formula!",
        "Next in Geometry & Trigonometry: formal congruence, similarity, deductive proofs, and tessellations in Chapter 9!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
