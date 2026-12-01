"""MYP Mathematics 4 — Chapter 07: Functions, Domain, Range and Piecewise/Modulus Models."""
import diagrams as D
from qgen_myp4 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 7,
    "branch": "Algebra",
    "unit_title": "Mappings, Maximal Domains, Restricted Ranges & Modulus Algebra",
    "title": "Functions, Domain, Range and Piecewise/Modulus Models",
    "kicker": "ALGEBRA  \u00b7  STANDARD & [EXTENDED]  \u00b7  f(x), DOMAIN, RANGE & |x|",
    "key_concept": "Form",
    "related_concepts": "Models, Representation, Systems",
    "global_context": "Fairness and development",
    "exploration": "inequality, difference and inclusion",
    "soi": "Piecewise, modulus, and domain-restricted function forms give multi-rule representations to transparent mathematical models of fair tax and utility systems.",
    "factual": "What defines a formal function mapping, maximal domain and range, piecewise rule, and absolute-value graph or equation `|ax + b| = c`?",
    "conceptual": "Why must progressive tax brackets and utility tariffs be written as continuous piecewise function forms rather than single-rate jumps?",
    "debatable": "Do tiered piecewise pricing systems promote fairness and inclusion for low-income households, or create confusing complexity?",
    "concept_link": "Function notation, domains, and piecewise **forms** provide exact symbolic and graphical **representations** for multi-rule real-world **models** and **systems**.",
    "gc_link": "Linked to **Fairness and development** (*inequality, difference and inclusion*), progressive tax schedules and lifeline water tariffs rely on continuous piecewise design.",
    "criteria": "A, B, C, D",
    "atl_focus": "Communication (interval & set-builder notation) & Critical-thinking (range over restricted domains!)",
    "intro": (
        "Functions are the backbone of IB Diploma Mathematics (`AA` and `AI` alike!). Moving beyond informal "
        "input–output machines from MYP 2, Chapter 7 establishes **formal mapping notation (`f: D \u2192 \u211d, x \u21a6 f(x)`)**, "
        "vertical-line vs **`[EXTENDED]`** horizontal-line tests, **maximal real domains** (`radicals & denominators`), "
        "**ranges over restricted intervals** (watch interior turning points!), **piecewise utility/tax functions**, "
        "and **`[EXTENDED]` absolute-value (`modulus |ax + b|`) graphs, equations, and inequalities**."
    ),
    "objectives": [
        "Distinguish relations vs functions (vertical-line test) and **`[EXTENDED]`** one-to-one vs many-to-one functions (horizontal-line test).",
        "Determine maximal real **domains** (`Q(x) \u2260 0`, `\u221a(g(x)) \u21d2 g(x) \u2265 0`) and **ranges** in interval & set-builder notation.",
        "Evaluate, graph, and check continuity of **piecewise-defined functions** (shipping tiers, tax brackets, speed profiles).",
        "**`[EXTENDED]`** Sketch `y = |f(x)|` and solve modulus equations `|ax + b| = c` and inequalities `|ax + b| \u2264 c` or `> c`.",
    ],
    "prior": "MYP 3 Chapters 1 & 8 (Interval notation & parabolas) and MYP 4 Chapters 4 & 6 (Excluded values & vertex form)",
    "warmup_diag": lambda c, x, y, w, h: D.func_machine(c, x, y, w, h, op1="x \u2265 2", op2="\u221a(x - 2)", inp="Domain [2,\u221e)", out="Range [0,\u221e)"),
    "warmup_diag_h": 56,
    "explore": {
        "title": "The Restricted-Domain Range Trap: Why Checking Endpoints Alone Fails!",
        "intro": "Consider `f(x) = (x - 2)^2 + 1` on the closed interval `-1 \u2264 x \u2264 4`.",
        "steps": [
            "Evaluate the two endpoints: `f(-1) = (-3)^2 + 1 = 10` and `f(4) = 2^2 + 1 = 5`.",
            "If you carelessly wrote Range `= [5, 10]`, plug in `x = 2` (`which sits right inside [-1, 4]`!): `f(2) = 1 < 5`!!",
            "Sketch the curve from `x = -1` down through vertex `(2, 1)` and back up to `(4, 5)`: what is the **true** range?",
        ],
        "conjecture": "To find a function's range on `[a, b]`, **ALWAYS sketch the graph** and check **interior turning points** alongside both endpoints (`Range = [1, 10]`)!",
    },
    "sections": [
        {
            "num": "7.1",
            "title": "Relations vs Functions, Mapping Notation & One-to-One Test",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  STANDARD & [EXTENDED]",
            "paragraphs": [
                "A **function** `f` assigns to **each** input `x` in its **domain `D`** **exactly one** output `y = f(x)` (geometrically: every vertical line `x = k` cuts the graph **at most once**—so `x^2 + y^2 = 25` is a relation, NOT a function!).",
                "**`[EXTENDED]`** A function is **one-to-one (`injective`)** iff different inputs ALWAYS produce different outputs (`every horizontal line y = k cuts the graph at most once`)—the exact condition required for an inverse function `f^{-1}` in MYP 5!",
            ],
            "key_terms": [
                ("Domain (`D_f`)", "Complete set of permissible input values `x`."),
                ("Range (`R_f`)", "Complete set of actual output values `f(x)` achieved as `x` varies over `D_f`."),
            ],
        },
        {
            "num": "7.2",
            "title": "Maximal Real Domains & Restricted-Interval Ranges",
            "Badge": "CRITERION A, C  \u2666  SYSTEMS  \u2666  INTERVAL NOTATION",
            "paragraphs": [
                "Three natural domain guards over `\u211d`:\n"
                "1. **Denominator:** `1 / g(x) \u21d2 g(x) \u2260 0`.\n"
                "2. **Even root:** `\u221a(g(x)) \u21d2 g(x) \u2265 0`.\n"
                "3. **Even root IN a denominator:** `1 / \u221a(g(x)) \u21d2 g(x) > 0` (**strictly positive**!).",
            ],
        },
        {
            "num": "7.3",
            "title": "Piecewise-Defined Functions & Continuity at Join Points",
            "Badge": "CRITERION A, D  \u2666  MODELS  \u2666  REAL-WORLD TARIFFS",
            "paragraphs": [
                "Piecewise functions apply different algebraic formulas on disjoint sub-intervals of `x` (e.g., progressive income tax, taxi flag-fall + per-km rate, velocity phases). Check which inequality `x` satisfies (`watch '<' open circle vs '\u2264' closed dot` at the boundary `x = c`!), and check whether left and right rules agree at `x = c` (**continuous** vs **jump discontinuity**, such as postal weight steps!).",
            ],
        },
        {
            "num": "7.4",
            "title": "`[EXTENDED]` Absolute-Value (`Modulus |x|`) Graphs, Equations & Inequalities",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  [EXTENDED]",
            "paragraphs": [
                "Defined piecewise as `|u| = u` (`u \u2265 0`) and `|u| = -u` (`u < 0`), `|x - c|` measures **distance from `x` to `c` on the number line**! Consequently:\n"
                "\u2022 Graph of `y = |f(x)|`: keep everything with `f(x) \u2265 0` unchanged and **reflect negative parts below the `x`-axis upward** into a sharp V-bounce!\n"
                "\u2022 **`|u| \u2264 d`** (`d \u2265 0`) \u21d4 single **sandwich** `-d \u2264 u \u2264 d`; **`|u| \u2265 d`** \u21d4 **two outer rays** `u \u2264 -d` **or** `u \u2265 d`!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.bounds_interval(c, x, y, w, h, center="c = 4", lo="1", hi="7", unit="|x-4| \u2264 3"),
                "h": 54,
                "cap": "[EXTENDED] Geometric meaning of |x - 4| \u2264 3: all points within distance 3 of 4, i.e. [1, 7].",
            },
        },
    ],
    "worked_examples": [
        {
            "title": "Maximal Domain of a Combined Radical–Fraction Function",
            "problem": "Find the maximal real domain of `f(x) = \u221a(x + 4) / (x - 2)` in interval notation.",
            "steps": [
                ("Even root requires `x + 4 \u2265 0`", "`x \u2265 -4`"),
                ("Denominator requires `x - 2 \u2260 0`", "Punch out `x = 2` from `[-4, \u221e)` \u2192 `[-4, 2) \u222a (2, \u221e)`!"),
            ],
            "answer": "`[-4, 2) \u222a (2, \u221e)` (`x \u2265 -4, x \u2260 2`)",
            "check": "At `x = -4`, `f(-4) = 0 / (-6) = 0` (`valid!`); at `x = 2`, `\u221a6 / 0` (`undefined`) \u2713.",
        },
        {
            "title": "Exact Range of a Quadratic on a Restricted Domain",
            "problem": "Find the range of `g(x) = -x^2 + 6x - 4` for `1 \u2264 x \u2264 6`.",
            "steps": [
                ("Complete the square (`Ch 4`!)", "`g(x) = -(x - 3)^2 + 5` \u2192 vertex `(3, 5)` lies **inside `[1, 6]`**!"),
                ("Evaluate vertex & endpoints", "`g(3) = 5` (`max`), `g(1) = 1`, `g(6) = -4` (`min`)"),
            ],
            "answer": "`[-4, 5]` (`-4 \u2264 g(x) \u2264 5`)",
            "check": "Endpoint-only check would have given `[-4, 1]`, missing `[1, 5]` completely!",
        },
        {
            "title": "Algebraic Evaluation `f(a + 1) - f(a)`",
            "problem": "Given `f(x) = x^2 - 3x + 2`, simplify `f(a + 1) - f(a)`.",
            "steps": [
                ("Substitute `(a + 1)` for every `x`", "`f(a + 1) = (a + 1)^2 - 3(a + 1) + 2 = a^2 + 2a + 1 - 3a - 3 + 2 = a^2 - a`"),
                ("Subtract `f(a) = a^2 - 3a + 2`", "`(a^2 - a) - (a^2 - 3a + 2) = 2a - 2`"),
            ],
            "answer": "`2a - 2`",
            "check": "Notice first differences of `x^2 - 3x + 2` are linear `2a - 2` (`Ch 7`!) \u2713.",
        },
        {
            "title": "Piecewise Continuity Parameter `k`",
            "problem": "Find `k` so that `f(x) = { 2x + 5 for x < 3 ; x^2 - kx for x \u2265 3 }` is **continuous** at `x = 3`.",
            "steps": [
                ("Match left-hand limit at `x = 3` with `f(3)`", "`2(3) + 5 = 3^2 - 3k \u21d2 11 = 9 - 3k \u21d2 k = -2/3`"),
            ],
            "answer": "`k = -2/3`",
            "check": "Both branches meet seamlessly at `(3, 11)` with no jump \u2713.",
        },
        {
            "title": "`[EXTENDED]` Modulus Equation With Variable RHS (`Check Extraneous!`)",
            "problem": "Solve `|2x - 6| = x + 3`.",
            "steps": [
                ("Note `RHS = x + 3 \u2265 0 \u21d2 x \u2265 -3`; split `\u00b1`", "`2x - 6 = x + 3 \u21d2 x = 9`; OR `2x - 6 = -(x + 3) \u21d2 3x = 3 \u21d2 x = 1`"),
                ("Verify both in original equation!", "`|18 - 6| = 12 = 9 + 3` \u2713; `|2 - 6| = 4 = 1 + 3` \u2713!"),
            ],
            "answer": "`x = 1` or `x = 9`",
            "check": "Whenever the RHS contains `x`, checking `RHS \u2265 0` catches fake roots where `|\u22ef|` was equated to a negative!",
        },
        {
            "title": "`[EXTENDED]` Outer-Ray Modulus Inequality `|3x + 2| > 7`",
            "problem": "Solve `|3x + 2| > 7` in interval notation.",
            "steps": [
                ("Split into two disjoint outer rays (`NOT` a sandwich!)", "`3x + 2 < -7` **or** `3x + 2 > 7`"),
                ("Solve each linear inequality", "`x < -3` **or** `x > 5/3`"),
            ],
            "answer": "`(-\u221e, -3) \u222a (5/3, \u221e)`",
            "check": "Test `x = 0` (`excluded`): `|2| = 2 \u226f 7` \u2713; `x = -4`: `|-10| = 10 > 7` \u2713.",
        },
    ],
    "mispractices": [
        {"title": "Treating `f(a + 1)` as `f(a) + 1` or `f \u00d7 (a + 1)`!", "work": "`f(x) = x^2 \u21d2 f(a + 1) = a^2 + 1`!", "prompt": "`f(\u25a1) = (\u25a1)^2` replaces **every `x`** with `(a + 1)` in brackets!", "fix": "`f(a + 1) = (a + 1)^2 = a^2 + 2a + 1`."},
        {"title": "Evaluating Only `f(a)` and `f(b)` for the Range on `[a, b]`!", "work": "Missed the vertex of `-(x-3)^2 + 5` inside `[1, 6]`.", "prompt": "Always check if any turning point lies inside `[a, b]`!", "fix": "Include interior extrema along with `f(a)` and `f(b)`."},
        {"title": "Allowing `g(x) = 0` Inside `1 / \u221a(g(x))`!", "work": "Domain of `1 / \u221a(x - 5)` written as `x \u2265 5`.", "prompt": "At `x = 5`, `1 / \u221a0 = 1 / 0`!", "fix": "Root in denominator demands **strict** `x > 5` (`(5, \u221e)`)."},
        {"title": "Writing Nonsense Sandwich `7 < 3x + 2 < -7` for `|3x + 2| > 7`!", "work": "Wrote `7 < u < -7` (implies `7 < -7`, impossible!).", "prompt": "`|u| > 7` means **far** from `0` (`two separate rays`)!", "fix": "Use **`OR`**: `u < -7` **or** `u > 7`."},
        {"title": "Solving `|2x - 1| = -5` Into Two Answers!", "work": "`2x - 1 = -5` or `+5`.", "prompt": "Can an absolute value `|\u22ef|` EVER equal `-5`?!", "fix": "`|u| \u2265 0` always, so `|2x - 1| = -5` has **no real solutions (`\u2205`)** in `1` second!"},
        {"title": "Evaluating BOTH Piecewise Branches at `x = 3`!", "work": "Gave two answers for `f(3)`.", "prompt": "A function has **one** output at `x = 3`!", "fix": "Use ONLY the branch whose inequality includes `= 3` (`x \u2265 3`)."},
        {"title": "Confusing Domain (`x` values) With Range (`y` values)", "work": "Stated range as `x \u2265 0`.", "prompt": "`x` labels domain; **`f(x)` (`y`)** labels range!", "fix": "Write Range: `f(x) \u2265 0` (or `[0, \u221e)`)."},
        {"title": "Using `[-\u221e, 4]` With Square Bracket on `\u221e`!", "work": "Closed bracket on infinity.", "prompt": "`\u00b1\u221e` is not a real number you can reach!", "fix": "Always use round parentheses `(-\u221e, 4]`."},
    ],
    "challenge_spotlight": {
        "title": "`[EXTENDED]` Restricting a Parabola's Domain to Make It One-to-One!",
        "problem": "On all of `\u211d`, `f(x) = (x - 3)^2 + 2` fails the horizontal line test (`not one-to-one`). Find the **largest domain of the form `[k, \u221e)`** on which `f` IS one-to-one, and state its range!",
        "hint": "Slice the parabola right down its axis of symmetry `x = 3` so only the right-hand rising half remains!",
        "solution_outline": "**`k = 3`** (`Domain [3, \u221e)`), where `f` increases strictly from `2` to `\u221e` (`Range [2, \u221e)`). In MYP 5 Chapter 4, this exact slice unlocks `f^{-1}(x) = 3 + \u221a(x - 2)`!",
    },
    "applications_title": "Tiered Electricity Smart-Meters, Progressive Tax Continuity, Tolerance Specs `|x - \u03bc| \u2264 \u03b4` & Laser Reflection",
    "idu": ("Individuals & Societies (Economics — Marginal vs Effective Tax Continuity)", "Proving why well-designed progressive tax functions are piecewise continuous (earning `$1` extra never lowers take-home pay!)."),
    "service": "Community Project: Designing fair sliding-scale workshop registration fees using piecewise functions.",
    "rubrics": default_rubrics(5, "Progressive Water-Tariff Design & Quality-Control |x - \u03bc| Specs"),
    "summary": [
        "Vertical-line test checks **function** (`\u2264 1` cut); **`[EXTENDED]`** horizontal-line test checks **one-to-one** (`\u2264 1` cut).",
        "Maximal real domain: denominators `\u2260 0`, even radicands `\u2265 0` (`> 0` if in denominator).",
        "Range on `[a, b]`: evaluate `f(a)`, `f(b)`, **and any interior turning points**.",
        "**`[EXTENDED]`** `|u| \u2264 d \u21d4 -d \u2264 u \u2264 d` (`d \u2265 0`); `|u| > d \u21d4 u < -d` or `u > d`.",
    ],
    "glossary": [
        ("Function", "Rule assigning each `x` in domain `D` to a unique output `f(x)`."),
        ("One-to-one (`injective`)", "Function where `f(x_1) = f(x_2) \u21d2 x_1 = x_2` (passes horizontal-line test)."),
        ("Piecewise function", "Function defined by different expressions across disjoint domain intervals."),
        ("Modulus (`|x|`)", "Non-negative magnitude `|x| = \u221a(x^2)`, equal to distance from `0`."),
    ],
    "reflections": [
        "Why did slicing `f(x) = (x - 3)^2 + 2` at `x \u2265 3` rescue one-to-one invertibility?",
        "Why do progressive income tax functions have a **corner** (change of gradient) at each bracket, yet NO vertical jump?",
        "How does `|x - \u03bc| \u2264 \u03b4` unify Chapter 2 error bounds with Chapter 7 modulus inequalities?!",
        "Next in Chapter 8: a visual gallery of **Quadratic, Cubic, Reciprocal, and Exponential Functions & Non-Linear Systems**!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
