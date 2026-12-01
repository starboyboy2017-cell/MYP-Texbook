"""MYP Mathematics 4 — Chapter 04: Algebraic Fractions, Rational Expressions and Complex Formulae."""
import diagrams as D
from qgen_myp4 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 4,
    "branch": "Algebra",
    "unit_title": "Rational Algebra, Domain Restrictions & Multi-Occurrence Rearrangement",
    "title": "Algebraic Fractions, Rational Expressions and Complex Formulae",
    "kicker": "ALGEBRA  \u00b7  STANDARD & [EXTENDED]  \u00b7  RATIONAL EXPRESSIONS & FORMULAE",
    "key_concept": "Form",
    "related_concepts": "Equivalence, Simplification, Systems",
    "global_context": "Scientific and technical innovation",
    "exploration": "systems, models, methods; products, processes and solutions",
    "soi": "Factoring rational algebraic forms achieves valid simplification and domain-aware equivalence across coupled physical and electrical systems.",
    "factual": "How do non-monic factorisation, algebraic-fraction operations, subject transposition with repeated variables, and rational equations work?",
    "conceptual": "Why must excluded zero-denominator values be tracked throughout simplification so rational equations never admit extraneous roots?",
    "debatable": "Do computer algebra systems reduce the need for manual rational-expression fluency, or make structural insight into extraneous roots even more vital?",
    "concept_link": "Factoring trinomials and LCD fractions transforms symbolic **form** via **simplification**, preserving **equivalence** across constrained algebraic **systems**.",
    "gc_link": "Through **Scientific and technical innovation** (*systems, models, methods; products, processes and solutions*), parallel-resistor and thin-lens equations rely on rational algebra.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (factorise BEFORE cancelling!) & Self-management (checking extraneous roots)",
    "intro": (
        "Extending MYP 2 Chapter 5's numerical-denominator fractions and MYP 3 Chapter 5's quadratic factorisation, "
        "Chapter 4 unlocks **full rational algebra**: simplifying quotients of quadratics, adding/subtracting/multiplying/"
        "dividing algebraic fractions with linear and **`[EXTENDED]` quadratic denominators**, **changing the subject "
        "when the target variable appears in TWO or more places**, and solving **`[EXTENDED]` rational equations** "
        "(checking for extraneous zero-denominator roots!)."
    ),
    "objectives": [
        "Factorise numerators and denominators completely to simplify rational expressions and state **excluded domain values**.",
        "Add, subtract, multiply, and divide algebraic fractions using lowest common denominators (`LCD`).",
        "Rearrange complex formulas where the desired subject appears **twice** (`y = (ax + b)/(cx + d)`, `1/f = 1/u + 1/v`).",
        "**`[EXTENDED]`** Solve rational equations leading to linear or quadratic equations, rejecting any **extraneous roots**.",
    ],
    "prior": "MYP 2 Chapters 5 & 6 (Linear fractions & rearranging) and MYP 3 Chapter 5 (Factorising quadratics)",
    "warmup_diag": lambda c, x, y, w, h: D.balance_scale(c, x, y, w, h, left_lbl="y(cx - d)", right_lbl="ax + b"),
    "warmup_diag_h": 58,
    "explore": {
        "title": "The Extraneous-Root Trap: How Can Correct Algebra Produce a Fake Solution?!",
        "intro": "Consider the rational equation `2 / (x - 3) + 1 = (x - 1) / (x - 3)`.",
        "steps": [
            "Before touching anything, note the **forbidden value**: at `x = 3`, both denominators equal **`0`** (`undefined`)!",
            "Multiply every term by `(x - 3)`: `2 + (x - 3) = x - 1 \u21d2 x - 1 = x - 1` (or try `6/(x - 3) = 2x/(x - 3) \u21d2 6 = 2x \u21d2 x = 3`!).",
            "Substitute `x = 3` back into `6/(x - 3) = 2x/(x - 3)`: you get `6/0 = 6/0` (`UNDEFINED`, **no solution** `x \u2208 \u2205`!)!",
        ],
        "conjecture": "Multiplying by `(x - a)` is reversible **only when `x \u2260 a`**; any candidate root making an original denominator `0` is **extraneous** and MUST be rejected!",
    },
    "sections": [
        {
            "num": "4.1",
            "title": "Simplifying, Multiplying & Dividing Rational Expressions",
            "Badge": "CRITERION A, C  \u2666  SIMPLIFICATION  \u2666  FACTOR FIRST",
            "paragraphs": [
                "**Iron Law of Algebraic Fractions:** You may cancel **common FACTORS of the entire top and entire bottom**, NEVER individual added/subtracted terms (`(x^2 - 9)/(x + 3) = (x - 3)(x + 3)/(x + 3) = x - 3` for `x \u2260 -3`, whereas `(x^2 + 9)/(x + 3)` does **NOT** simplify!). Watch sign-flip twins too: **`(b - a) = -(a - b)`**, so `(3 - x)/(x - 3) = -1` (`x \u2260 3`)!",
            ],
            "key_terms": [
                ("Rational expression", "Quotient `P(x) / Q(x)` of two polynomials with `Q(x) \u2260 0`."),
                ("Extraneous solution", "Value obtained after clearing denominators that makes an original denominator `0`."),
            ],
        },
        {
            "num": "4.2",
            "title": "Adding & Subtracting Algebraic Fractions (`LCD` Mastery)",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  STANDARD & [EXTENDED]",
            "paragraphs": [
                "Factorise all denominators **first** before building the `LCD`! For `3/(x^2 - 4) - 2/(x + 2)`, since `x^2 - 4 = (x - 2)(x + 2)`, the `LCD` is simply `(x - 2)(x + 2)` (do NOT multiply `(x^2 - 4)(x + 2)` into a cubic!). Wrap every subtracted numerator in brackets: `3 - 2(x - 2) = 7 - 2x`!",
            ],
        },
        {
            "num": "4.3",
            "title": "Rearranging Complex Formulae (Subject Appearing Twice!)",
            "Badge": "CRITERION A, C  \u2666  FORM  \u2666  FOUR-STEP ALGORITHM",
            "paragraphs": [
                "Whenever the target variable `x` appears **more than once** (e.g., `y = (2x + 5)/(x - 3)`), memorise the **4-Step Collect-and-Factorise Algorithm**:\n"
                "1. **Clear** fractions and expand brackets (`xy - 3y = 2x + 5`).\n"
                "2. **Collect** ALL terms containing `x` onto ONE side, and all non-`x` terms onto the other (`xy - 2x = 3y + 5`).\n"
                "3. **Factorise `x` out** (`x(y - 2) = 3y + 5`) — `x` now appears **ONCE**!\n"
                "4. **Divide** by the bracket (`x = (3y + 5)/(y - 2)`).",
            ],
        },
        {
            "num": "4.4",
            "title": "`[EXTENDED]` Solving Rational Equations & Rate-Work Models",
            "Badge": "CRITERION A, D  \u2666  SYSTEMS  \u2666  [EXTENDED]",
            "paragraphs": [
                "To solve an **equation** (`has '='`), multiply every term on both sides by the `LCD` to clear denominators completely (unlike an **expression** with no `'='`, where you MUST keep the `LCD` in the denominator!), solve the resulting linear/quadratic equation, and **test every root against the excluded values**!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.curve_graph(c, x, y, w, h, kind="recip", coeffs=(3,), xlim=(-5, 5), ylim=(-6, 6), label="y = (2x+5)/(x-3)"),
                "h": 58,
                "cap": "M\u00f6bius / homographic rational function with vertical and horizontal asymptotes.",
            },
        },
    ],
    "worked_examples": [
        {
            "title": "Simplifying With Sign-Reversal `(3 - x) = -(x - 3)`",
            "problem": "Simplify `(9 - x^2) / (2x^2 - 5x - 3)` (`x \u2260 3, -1/2`).",
            "steps": [
                ("Factorise top (`(3 - x)(3 + x) = -(x - 3)(x + 3)`) & bottom", "`-(x - 3)(x + 3) / ((2x + 1)(x - 3))`"),
                ("Cancel `(x - 3)`", "`-(x + 3) / (2x + 1)`"),
            ],
            "answer": "`-(x + 3) / (2x + 1)`",
            "check": "Test `x = 1`: `(9 - 1)/(2 - 5 - 3) = 8/(-6) = -4/3` and `-(4)/3 = -4/3` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Subtracting Fractions With Shared Quadratic Factors",
            "problem": "Express `5 / (x^2 - 9) - 2 / (x - 3)` as a single simplified fraction.",
            "steps": [
                ("Factorise `x^2 - 9 = (x - 3)(x + 3)` \u2192 `LCD = (x - 3)(x + 3)`", "`(5 - 2(x + 3)) / ((x - 3)(x + 3))`"),
                ("Distribute `-2` carefully!", "`(5 - 2x - 6) / ((x - 3)(x + 3)) = -(2x + 1) / ((x - 3)(x + 3))`"),
            ],
            "answer": "`-(2x + 1) / ((x - 3)(x + 3))`",
            "check": "Test `x = 0`: `5/(-9) - 2/(-3) = -5/9 + 6/9 = 1/9`; `-(1)/(-9) = 1/9` \u2713!",
        },
        {
            "title": "Making `x` the Subject When `x` Appears Twice (+ Square Root!)",
            "problem": "Make `L` the subject of `T = 2\u03c0 \u221a(L / (L + k))` (`T > 0`).",
            "steps": [
                ("Divide by `2\u03c0` and square", "`(T / (2\u03c0))^2 = L / (L + k) \u21d2 T^2(L + k) = 4\u03c0^2 L`"),
                ("Collect `L` terms & factorise `L`!", "`k T^2 = L(4\u03c0^2 - T^2) \u21d2 L = k T^2 / (4\u03c0^2 - T^2)`"),
            ],
            "answer": "`L = k T^2 / (4\u03c0^2 - T^2)`",
            "check": "Notice `L` appears ONLY on the LHS—never leave `L` on both sides!",
        },
        {
            "title": "`[EXTENDED]` Rational Equation Leading to a Quadratic",
            "problem": "Solve `3 / (x - 1) + 4 / (x + 2) = 2` (`x \u2260 1, -2`).",
            "steps": [
                ("Multiply through by `(x - 1)(x + 2)`", "`3(x + 2) + 4(x - 1) = 2(x^2 + x - 2) \u21d2 7x + 2 = 2x^2 + 2x - 4`"),
                ("Rearrange to `2x^2 - 5x - 6 = 0`", "`\u0394 = (-5)^2 - 4(2)(-6) = 73 \u21d2 x = (5 \u00b1 \u221a73)/4`"),
            ],
            "answer": "`x = (5 \u00b1 \u221a73)/4` (`x \u2248 3.39` or `-0.89`, neither is `1` or `-2`)",
            "check": "Catching non-factorisable `\u0394 = 73` seamlessly previews Chapter 6's Quadratic Formula!",
        },
        {
            "title": "Upstream–Downstream River Kayak Problem",
            "problem": "A kayak paddles `12 km` downstream (`speed v + 2`) and `12 km` back upstream (`speed v - 2`) in a total of `2.5` hours. Find its still-water speed `v km/h`!",
            "steps": [
                ("Sum times `t_{down} + t_{up} = 5/2`", "`12/(v + 2) + 12/(v - 2) = 5/2`"),
                ("Multiply by `2(v + 2)(v - 2)`", "`24(v - 2) + 24(v + 2) = 5(v^2 - 4) \u21d2 48v = 5v^2 - 20 \u21d2 5v^2 - 48v - 20 = (5v + 2)(v - 10) = 0 \u21d2 v = 10 km/h` (`v > 2`)"),
            ],
            "answer": "`v = 10 km/h`",
            "check": "`12/12 + 12/8 = 1 + 1.5 = 2.5 h` \u2713!",
        },
        {
            "title": "Combined Pump Rates (`1/A + 1/B = 1/T`)",
            "problem": "Pipe A fills a reservoir in `6 h`; Pipe B fills it in `x h`; together they fill it in `2.4 h` (`12/5 h`). Find `x`.",
            "steps": [
                ("Add hourly rates `1/6 + 1/x = 5/12`", "`1/x = 5/12 - 2/12 = 3/12 = 1/4 \u21d2 x = 4 h`"),
            ],
            "answer": "`4` hours",
            "check": "`1/6 + 1/4 = 5/12 \u21d2 T = 12/5 = 2.4 h` \u2713.",
        },
    ],
    "mispractices": [
        {"title": "Cancelling `x^2` Across Addition: `(x^2 + 5) / x^2 = 6`!", "work": "Crossed out `x^2` in `(x^2 + 5)/x^2`.", "prompt": "Test `x = 2`: `(4 + 5)/4 = 9/4 \u2260 6`!", "fix": "Cancel **factors of the whole top & bottom**, never summands!"},
        {"title": "Throwing Away the `LCD` When Simplifying an EXPRESSION (No `'='`!)", "work": "Turned `2/(x+1) + 3/(x-1)` into `2(x-1) + 3(x+1) = 5x + 1`!", "prompt": "Where did the denominator go?! There was NO `'='` sign!", "fix": "Keep `/ ((x+1)(x-1))` on expressions; clear denominators ONLY across `'='` equations!"},
        {"title": "Leaving the Subject on BOTH Sides (`x = (3y + 5)/y + 2x/y`!)", "work": "Wrote `x = \u2026` with `x` still hiding on the RHS!", "prompt": "A formula for `x` must contain **zero** `x`'s on the RHS!", "fix": "Collect all `x` terms onto one side and **factorise `x` out** (`Step 3`)!"},
        {"title": "Missing Sign Distribution on `- 2/(x - 3)` (`-2(x + 3) = -2x + 6`!)", "work": "`5 - 2(x + 3) = 5 - 2x + 6`.", "prompt": "`-2 \u00d7 (+3) = -6`!", "fix": "Always bracket the second numerator before expanding."},
        {"title": "Inverting `(1/u + 1/v)` Term-by-Term (`f = u + v`!)", "work": "`1/f = 1/u + 1/v \u21d2 f = u + v`!", "prompt": "Does `1/2 + 1/3 = 1/5`?!", "fix": "Combine into ONE fraction `(u + v)/(uv)` FIRST, then invert: **`f = uv / (u + v)`**!"},
        {"title": "Keeping Extraneous Roots That Zero an Original Denominator", "work": "Solved rational equation and kept `x = 3` when `(x - 3)` was in the denominator.", "prompt": "Division by zero is undefined!", "fix": "State excluded values at Line 1 and cross-check at the end."},
        {"title": "Assuming `(3 - x) / (x - 3) = +1`", "work": "Cancelled `(3 - x)` with `(x - 3)` to `+1`.", "prompt": "Plug in `x = 5`: `(3 - 5)/(5 - 3) = -2/2 = -1`!", "fix": "`(b - a)/(a - b) = -1` (`a \u2260 b`)."},
        {"title": "Adding Upstream & Downstream SPEEDS Instead of TIMES!", "work": "`(v + 2) + (v - 2) = 24 / 2.5`.", "prompt": "Average speed on a round trip is NEVER `(v_1 + v_2)/2` because upstream takes longer!", "fix": "Always sum **times** `d/(v+c) + d/(v-c) = T_{total}`!"},
    ],
    "challenge_spotlight": {
        "title": "`[EXTENDED]` Why Does a Round-Trip With Current ALWAYS Take Longer Than Still Water?!",
        "problem": "Prove algebraically that for any distance `d > 0`, still-water speed `v > c > 0`, and current `c > 0`, the round-trip time `T(c) = d/(v + c) + d/(v - c)` is **strictly greater** than the still-water time `T(0) = 2d / v`!",
        "hint": "Combine `d/(v + c) + d/(v - c)` over `LCD = v^2 - c^2`!",
        "solution_outline": "`T(c) = 2dv / (v^2 - c^2)`. Since `0 < v^2 - c^2 < v^2`, dividing `2dv` by a smaller positive denominator proves **`2dv/(v^2 - c^2) > 2dv/v^2 = 2d/v`**! That is why headwinds slow flights down more than tailwinds speed them up!",
    },
    "applications_title": "Thin-Lens Optics (`1/f`), Parallel Electrical Circuits, Aviation Headwinds & Michaelis–Menten Kinetics",
    "idu": ("Sciences (Physics & Biochemistry)", "Rearranging parallel resistance `R = R_1 R_2/(R_1+R_2)` and enzyme saturation `v = V_{max}[S]/(K_m + [S])`."),
    "service": "Community Project: Optimizing volunteer team work-rates (`1/T = 1/t_1 + 1/t_2`) for mural painting and park clean-ups.",
    "rubrics": default_rubrics(3, "Aviation Headwind/Tailwind Proof & Parallel-Pump Scheduling"),
    "summary": [
        "Factorise numerators and denominators **first**; cancel common **factors** only (`(b-a) = -(a-b)`).",
        "Subject appearing twice: clear fractions \u2192 collect `x` terms on one side \u2192 **factorise `x` out** \u2192 divide.",
        "Never invert `1/f = 1/u + 1/v` term-by-term; combine first \u2192 **`f = uv / (u + v)`**.",
        "**`[EXTENDED]`** Clear `LCD` across rational equations and reject any extraneous roots zeroing a denominator.",
    ],
    "glossary": [
        ("Rational expression", "Algebraic fraction `P(x)/Q(x)` of two polynomials (`Q(x) \u2260 0`)."),
        ("Excluded value", "Input `x` for which `Q(x) = 0`, omitted from the expression's domain."),
        ("Extraneous root", "Spurious root introduced when multiplying by a factor that equals `0`."),
        ("Harmonic combination", "Reciprocal-sum law `1/T = 1/t_1 + 1/t_2 \u21d4 T = t_1 t_2/(t_1 + t_2)`."),
    ],
    "reflections": [
        "Why did `y = (ax + b)/(cx + d)` show up here as a formula rearrangement—and how will it reappear in Chapter 7 & MYP 5 as an **inverse function** `f^{-1}(x)`?!",
        "Why does flying into a `100 km/h` headwind and back with a `100 km/h` tailwind always lose time?",
        "What did we do in Worked Example 4 when `2x^2 - 5x - 6 = 0` refused to factorise over `\u2124`?",
        "Next in Chapter 5: coordinate geometry, simultaneous systems, and linear inequalities—followed by Completing the Square & the Quadratic Formula in Chapter 6!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
