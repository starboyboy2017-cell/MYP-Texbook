"""MYP Mathematics 2 — Chapter 06: Multi-Step Linear Equations, Formulae and Inequalities."""
import diagrams as D
from qgen_myp2 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 6,
    "branch": "Algebra",
    "unit_title": "Balance, Rearrangement & Solution Intervals",
    "title": "Multi-Step Linear Equations, Flowcharts, Formulae and Inequalities",
    "kicker": "ALGEBRA  \u00b7  UNKNOWNS BOTH SIDES, FORMULAE & INEQUALITIES",
    "key_concept": "Logic",
    "related_concepts": "Equivalence, Representation, Systems",
    "global_context": "Fairness and development",
    "exploration": "human capability and development",
    "soi": "Applying logical inverse operations across equations, flowcharts, and inequality representations solves constrained systems for human development.",
    "factual": "How do inverse flowcharts, balance operations, formula rearrangements, and number-line inequalities isolate unknown values?",
    "conceptual": "Why must multiplying or dividing an inequality by a negative number reverse the direction of the inequality to preserve logical equivalence?",
    "debatable": "When planning nutrition, clinic staffing, or study budgets, are inequality intervals more realistic than single-answer equations?",
    "concept_link": "Step-by-step **logic** preserves **equivalence** across equation **systems** and visual flowchart or number-line **representations**.",
    "gc_link": "Linked to **Fairness and development** (*human capability and development*), rearranging health and resource formulae helps communities meet minimum thresholds.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (order reversal under negative division) & Communication (number-line rays)",
    "intro": (
        "Extending MYP 1's two-step equations, Chapter 6 solves linear equations with **unknowns on both sides**, "
        "nested brackets, and **fractional denominators**; rearranges scientific and geometric **formulae** to change "
        "their subject; and solves **linear and compound inequalities**, graphing solution intervals cleanly on the number line."
    ),
    "objectives": [
        "Solve linear equations with unknowns on both sides, brackets, and numerical fraction denominators.",
        "Change the subject of multi-step linear formulae (`v = u + at`, `A = (1/2)(a+b)h`, `C = 5(F-32)/9`).",
        "Represent inequalities on number lines using open circles (`<, >`) and closed circles (`\u2264, \u2265`).",
        "Solve linear and double inequalities (`a < mx + c \u2264 b`), reversing the inequality sign whenever multiplying or dividing by a negative number.",
    ],
    "prior": "MYP 1 Chapter 8 (Two-step inverse balance) and MYP 2 Chapter 5 (Algebraic fractions & brackets)",
    "warmup_diag": lambda c, x, y, w, h: D.balance_scale(c, x, y, w, h, left_lbl="5x + 3", right_lbl="2x + 18"),
    "warmup_diag_h": 60,
    "explore": {
        "title": "Why Does Multiplying or Dividing by `-1` Flip `<` Into `>`?",
        "intro": "Start with the indisputably true inequality `2 < 5` on a horizontal number line.",
        "steps": [
            "Add `+3` to both sides (`5 < 8`) and subtract `6` from both sides (`-4 < -1`): did the left/right order change?",
            "Multiply both sides of `2 < 5` by `+3` (`6 < 15`): did the order change?",
            "Now multiply both sides of `2 < 5` by **`-1`**: plot `-2` and `-5` on the number line\u2014which lies further right (larger)?!",
        ],
        "conjecture": "Multiplying or dividing by a negative number reflects the entire number line across `0`, reversing left-to-right order so `-5 < -2` (`-2 > -5`)!",
    },
    "sections": [
        {
            "num": "6.1",
            "title": "Linear Equations With Unknowns on Both Sides & Fractional Terms",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  EQUIVALENCE",
            "paragraphs": [
                "When `x` appears on both pans\u2014say `7x - 4 = 3x + 20`\u2014subtract the **smaller** `x`-term (`3x`) from both sides first so your `x`-coefficient stays positive (`4x - 4 = 20 \u21d2 x = 6`).",
                "For equations with fractions like `(2x - 1)/3 - (x + 2)/4 = 2`, multiply **every single term on both sides** by `LCM(3, 4) = 12` first (`4(2x - 1) - 3(x + 2) = 24`) to clear all denominators in one stroke!",
            ],
        },
        {
            "num": "6.2",
            "title": "Changing the Subject of a Formula (Transposition)",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  GENERALIZATION",
            "paragraphs": [
                "Rearranging a formula uses the **exact same inverse balance operations** as solving a numerical equation\u2014you simply keep other letters symbolic instead of collapsing them into numbers!",
                "To make `a` the subject of trapezium area `A = (1/2)(a + b)h`: (1) `\u00d7 2 \u2192 2A = (a + b)h`; (2) `\u00f7 h \u2192 2A/h = a + b`; (3) `- b \u2192 a = 2A/h - b`.",
            ],
            "key_terms": [
                ("Subject of a formula", "Single isolated variable with coefficient `+1` and exponent `1` on one side of `=`."),
                ("Transposition", "Rearranging a formula by applying inverse operations to both sides."),
            ],
        },
        {
            "num": "6.3",
            "title": "Number-Line Inequalities (`<, >, \u2264, \u2265`) & Interval Rays",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  LOGIC",
            "paragraphs": [
                "Whereas a linear equation has **one** root, an inequality like `x > -2` has **infinitely many** real solutions! On a number line, an **open (unfilled) circle `\u25cb`** marks a strict boundary (`<` or `>`, endpoint excluded), while a **closed (solid) circle `\u25cf`** marks an inclusive boundary (`\u2264` or `\u2265`, endpoint included).",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.number_line(c, x, y, w, h, vmin=-4, vmax=6, step=2, marks=(), ray=(-1, "right", True)),
                "h": 58,
                "cap": "Closed circle at -1 with rightward arrow representing the solution set x \u2265 -1.",
            },
        },
        {
            "num": "6.4",
            "title": "Solving Linear & Compound Inequalities (and the Negative-Sign Flip!)",
            "Badge": "CRITERION A, D  \u2666  LOGIC  \u2666  CONSTRAINTS",
            "paragraphs": [
                "Addition, subtraction, and multiplication/division by a **positive** number preserve inequality direction. Multiplying or dividing by a **negative** number **reverses** the inequality symbol (`< \u2194 >`, `\u2264 \u2194 \u2265`)!",
                "For a double inequality `-5 < 3x + 1 \u2264 13`, apply each inverse step simultaneously to all **three** parts: subtract `1` (`-6 < 3x \u2264 12`), then divide by `3` (`-2 < x \u2264 4`).",
            ],
            "why_title": "Alternative Avoidance Strategy: Move `-kx` Across by Addition!",
            "why_body": "In `14 - 3x \u2265 2`, adding `+3x` and subtracting `2` gives `12 \u2265 3x \u21d2 4 \u2265 x` (`x \u2264 4`) using only positive division\u2014confirming the exact same result as `-3x \u2265 -12 \u21d2 x \u2264 4`!",
        },
        {
            "num": "6.5",
            "title": "Algorithmic Flowcharts & Backtracking Inverse Machines",
            "Badge": "CRITERION A, C  \u2666  SYSTEMS  \u2666  ALGORITHMS",
            "paragraphs": [
                "A **flowchart** sequences operations (`ovals` = Start/End, `rectangles` = arithmetic assignments, `diamonds` = `Yes/No` inequality decisions!). Reversing a straight-line operation chain in **reverse order with inverse operations** (*backtracking*: `x \u2192 \u00d73 \u2192 -5 = 16` reverses via `16 \u2192 +5 \u2192 \u00f73 = 7`) mirrors algebraic equation solving step-for-step!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.flowchart_diagram(c, x, y, w, h, start_lbl="Input x", step1="y = 3x - 5", decision="y \u2265 10?", yes_lbl="Output y", no_lbl="x \u2190 x + 2"),
                "h": 62,
                "cap": "Decision flowchart combining linear evaluation y = 3x - 5 with inequality branch y \u2265 10.",
            },
        },
    ],
    "worked_examples": [
        {
            "title": "Brackets & Unknowns on Both Sides",
            "problem": "Solve `5(2x - 3) = 3(x + 4) + 8`.",
            "steps": [
                ("Expand both brackets", "`10x - 15 = 3x + 12 + 8 = 3x + 20`"),
                ("Subtract `3x` & add `15`", "`7x = 35 \u21d2 x = 5`"),
            ],
            "answer": "`x = 5`",
            "check": "`LHS = 5(7) = 35`; `RHS = 3(9) + 8 = 35` \u2713.",
        },
        {
            "title": "Clearing Fractional Denominators",
            "problem": "Solve `(x + 5)/3 - (x - 1)/2 = 2`.",
            "steps": [
                ("Multiply EVERY term on both sides by `6`", "`2(x + 5) - 3(x - 1) = 12`"),
                ("Expand & solve", "`2x + 10 - 3x + 3 = 12 \u21d2 -x + 13 = 12 \u21d2 x = 1`"),
            ],
            "answer": "`x = 1`",
            "check": "`(1+5)/3 - (1-1)/2 = 2 - 0 = 2` \u2713.",
        },
        {
            "title": "Changing the Subject of a Formula",
            "problem": "Make `u` and then `t` the subject of `v = u + at`.",
            "steps": [
                ("For `u`: subtract `at`", "`u = v - at`"),
                ("For `t`: subtract `u`, then divide by `a` (`a \u2260 0`)", "`v - u = at \u21d2 t = (v - u) / a`"),
            ],
            "answer": "`u = v - at` and `t = (v - u) / a`",
            "check": "Dimensionally `(m/s - m/s)/(m/s^2) = s` \u2713.",
        },
        {
            "title": "Formula With Fraction & Brackets",
            "problem": "Make `F` the subject of the Celsius formula `C = (5/9)(F - 32)`.",
            "steps": [
                ("Multiply by `9/5`", "`(9/5)C = F - 32`"),
                ("Add `32`", "`F = (9/5)C + 32` (`= 1.8C + 32`)"),
            ],
            "answer": "`F = (9/5)C + 32`",
            "check": "At `C = 100\u00b0C`, `F = 180 + 32 = 212\u00b0F` \u2713.",
        },
        {
            "title": "Inequality With Negative Variable Coefficient",
            "problem": "Solve `19 - 4x < 7` and state the smallest integer `x` satisfying it.",
            "steps": [
                ("Subtract `19`", "`-4x < -12`"),
                ("Divide by `-4` AND flip `<` to `>`", "`x > 3`"),
                ("Smallest integer strictly greater than `3`", "`x = 4`"),
            ],
            "answer": "`x > 3`; smallest integer `= 4`",
            "check": "Test `x = 4`: `19 - 16 = 3 < 7` \u2713; at `x = 3`: `19 - 12 = 7` (not `< 7`) \u2713.",
        },
        {
            "title": "Compound Double Inequality",
            "problem": "List all integer solutions of `-7 \u2264 2x - 3 < 5`.",
            "steps": [
                ("Add `3` to all three parts", "`-4 \u2264 2x < 8`"),
                ("Divide all three parts by `2`", "`-2 \u2264 x < 4`"),
                ("List integers (`-2` included, `4` excluded)", "`{-2, -1, 0, 1, 2, 3}`"),
            ],
            "answer": "`-2 \u2264 x < 4`; integers `-2, -1, 0, 1, 2, 3`",
            "check": "`6` integer solutions (`4 - (-2) = 6`) \u2713.",
        },
        {
            "title": "Backtracking a Multi-Stage Flowchart Machine",
            "problem": "An algorithm takes input `x`, adds `4`, multiplies the result by `3`, and subtracts `7` to output `20`. Write the forward algebraic equation and backtrack to find `x`.",
            "steps": [
                ("Forward equation", "`3(x + 4) - 7 = 20`"),
                ("Backtrack in reverse order (`+7 \u2192 \u00f73 \u2192 -4`)", "`20 + 7 = 27 \u2192 27 \u00f7 3 = 9 \u2192 9 - 4 = 5`"),
            ],
            "answer": "`x = 5`",
            "check": "`(5 + 4) \u00d7 3 - 7 = 27 - 7 = 20` \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Forgetting to Flip Inequality When Dividing by `-k`", "work": "`-3x \u2265 15 \u21d2 x \u2265 -5`.", "prompt": "Test `x = 0` (`\u2265 -5`): is `0 \u2265 15`?!", "fix": "Dividing by `-3` flips `\u2265` to `\u2264`: `x \u2264 -5`."},
        {"title": "Forgetting to Multiply the Integer RHS When Clearing Fractions", "work": "`x/3 + x/2 = 5 \u21d2 2x + 3x = 5 \u21d2 x = 1`.", "prompt": "Multiply **both** sides by `6`!", "fix": "`2x + 3x = 30 \u21d2 5x = 30 \u21d2 x = 6`."},
        {"title": "Swapping Open `\u25cb` and Closed `\u25cf` Circles", "work": "Drew a solid filled dot at `4` for `x < 4`.", "prompt": "Is `x = 4` included in `x < 4`?", "fix": "`<` and `>` use **open `\u25cb`**; `\u2264` and `\u2265` use **closed `\u25cf`**."},
        {"title": "Flipping Inequality Just Because RHS Is Negative!", "work": "`3x < -12 \u21d2 x > -4`.", "prompt": "Did we divide by `+3` or `-3`?", "fix": "We divided by **positive `+3`**, so the sign does **NOT** flip (`x < -4`)."},
        {"title": "Dividing Only Part of the LHS When Transposing", "work": "`v = u + at \u21d2 t = v/a - u`.", "prompt": "Subtract `u` *before* dividing by `a`!", "fix": "`t = (v - u) / a`."},
        {"title": "Rounding UP Instead of DOWN on a Max-Load Safety Inequality", "work": "`28n \u2264 685 \u21d2 n \u2264 24.46`? Picked `25` crates!", "prompt": "Check `28 \u00d7 25 = 700 > 685`!", "fix": "For `n \u2264 24.46`, maximum safe integer is **`24`** (floor)."},
        {"title": "Leaving Target Subject Inside Both Sides", "work": "`y = x + 3 \u21d2 x = x + 3 - y` (nonsense!).", "prompt": "May the subject appear on the RHS?", "fix": "The subject must appear **isolated alone on one side only** (`x = y - 3`)."},
        {"title": "Adding `3` Only to Middle & Right of `-7 \u2264 2x - 3 < 5`", "work": "`-7 \u2264 2x < 8`.", "prompt": "Keep all three parts balanced!", "fix": "Add `3` to left, middle, AND right: `-4 \u2264 2x < 8`."},
    ],
    "challenge_spotlight": {
        "title": "Triangle Existence Inequality Puzzle",
        "problem": "A triangle has side lengths `7 cm`, `12 cm`, and `(2x + 1) cm`. Use the Triangle Inequality (`sum of any two sides > third side`) to find all possible integer values of `x`.",
        "hint": "Require BOTH `7 + (2x + 1) > 12` AND `7 + 12 > 2x + 1` simultaneously!",
        "solution_outline": "`2x + 8 > 12 \u21d2 x > 2`, and `2x + 1 < 19 \u21d2 x < 9`. Combined: `2 < x < 9 \u21d2 x \u2208 {3, 4, 5, 6, 7, 8}` (`6` integers)!",
    },
    "applications_title": "Structural Load Safety Limits, Break-Even Economics, Physics Kinematics & Dosing Windows",
    "idu": ("Sciences (Physics) & Design", "Transposing thermal and mechanical engineering formulae and enforcing safety-factor inequalities."),
    "service": "Calculating safe cargo and passenger limits for a community boat-ferry or supply van.",
    "rubrics": default_rubrics(5, "Elevator Load Inequality & Solar Break-Even Analysis"),
    "summary": [
        "Clear fractions first by multiplying **every** term on both sides by the `LCD`.",
        "To change the subject, peel away operations in reverse order so the target variable stands alone.",
        "Open circle `\u25cb` = strict (`<, >`); closed circle `\u25cf` = inclusive (`\u2264, \u2265`).",
        "**Flip the inequality sign** (`< \u2194 >`, `\u2264 \u2194 \u2265`) if and only if multiplying or dividing by a **negative** number.",
    ],
    "glossary": [
        ("Linear inequality", "Order relation `<, >, \u2264, \u2265` between linear expressions, satisfied by an interval of real numbers."),
        ("Compound inequality", "Combined double constraint `a < f(x) \u2264 b`."),
        ("Subject of a formula", "Single isolated variable expressed in terms of all other variables."),
        ("Solution set", "Complete collection of values that make an equation or inequality true."),
        ("Strict vs inclusive", "`<, >` exclude the boundary (`\u25cb`); `\u2264, \u2265` include the boundary (`\u25cf`)."),
    ],
    "reflections": [
        "Why does testing one single number inside your shaded ray (`x = 0` or `x = 10`) immediately verify whether your inequality points the right way?",
        "Why must safety limits (`n \u2264 24.8` people) round **down** to `24` even though `24.8` rounds to `25` to nearest integer?",
        "How is changing the subject of `y = mx + c` to `x = (y - c)/m` inverting a function machine?",
        "How do two-variable equations `y = mx + c` become straight lines across the plane in Chapter 7?",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
