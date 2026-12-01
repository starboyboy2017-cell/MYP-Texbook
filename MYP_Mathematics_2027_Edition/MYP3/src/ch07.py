"""MYP Mathematics 3 — Chapter 07: Simultaneous Linear Equations and Linear Regions."""
import diagrams as D
from qgen_myp3 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 7,
    "branch": "Algebra",
    "unit_title": "Intersecting Constraints & Feasible Polygons",
    "title": "Simultaneous Linear Equations and Linear Regions",
    "kicker": "ALGEBRA  \u00b7  SUBSTITUTION, ELIMINATION & 2D FEASIBLE REGIONS",
    "key_concept": "Logic",
    "related_concepts": "Systems, Equivalence, Models",
    "global_context": "Fairness and development",
    "exploration": "inequality, difference and inclusion",
    "soi": "Logical elimination and graphical intersection solve coupled linear systems and inequality models to balance competing community needs fairly.",
    "factual": "How do graphical intersection, substitution, elimination, and shaded half-plane regions solve simultaneous linear equations and inequalities?",
    "conceptual": "Why does a system of two straight lines yield a unique solution, no solution, or infinitely many equivalent solutions depending on gradient and intercept?",
    "debatable": "When allocating scarce public funds, can linear constraint models capture fairness and inclusion, or do they oversimplify human priorities?",
    "concept_link": "Simultaneous **systems** apply deductive **logic** and **equivalence** operations so multi-constraint **models** pinpoint exact equilibrium or feasible regions.",
    "gc_link": "Within **Fairness and development** (*inequality, difference and inclusion*), break-even and resource-allocation regions balance affordability with equitable access.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (choosing substitution vs elimination) & Communication (solid/dashed shading)",
    "intro": (
        "One equation in two unknowns (`3x + 2y = 16`) has infinitely many points along a straight line. "
        "Add a **second** independent linear constraint (`2x - y = 6`), and the two lines cross at a **single unique "
        "equilibrium `(x, y)`**! Chapter 7 solves `2 \u00d7 2` simultaneous systems graphically, by **substitution**, and "
        "by **elimination**, classifies parallel/coincident edge cases, and graphs **2D linear inequality regions**."
    ),
    "objectives": [
        "Solve simultaneous linear equations graphically and classify systems with **`1`**, **`0`** (parallel), or **`\u221e`** (coincident) solutions.",
        "Solve `2 \u00d7 2` linear systems algebraically by **substitution** and by **elimination**.",
        "Formulate and solve simultaneous equations from real-world break-even, mixture, and kinematics problems.",
        "Graph systems of two-variable linear inequalities (`ax + by \u2264 c`) and test corner points of feasible regions.",
    ],
    "prior": "MYP 2 Chapters 6 & 7 (Linear inequalities & `y = mx + c` straight-line graphs)",
    "warmup_diag": lambda c, x, y, w, h: D.linear_graph(c, x, y, w, h, xlim=(-2, 5), ylim=(-2, 6), lines=((1, 1, "y = x + 1"), (-1, 5, "y = -x + 5")), points=[(2, 3, "(2, 3)")]),
    "warmup_diag_h": 64,
    "explore": {
        "title": "Three Ways Two Straight Lines Can Meet in a Plane!",
        "intro": "Plot `(1) y = 2x - 1` alongside `(2a) y = -x + 5`, `(2b) 2y = 4x + 6`, and `(2c) 2y - 4x = -2`.",
        "steps": [
            "Where do `(1)` and `(2a)` intersect (`1` unique point `(2, 3)`)?",
            "Try solving `(1)` and `(2b)` algebraically: you get `-2 = 6` (contradiction!)—what do the two lines look like on the grid?",
            "Try solving `(1)` and `(2c)`: you get `-2 = -2` (always true!)—why are there infinitely many solutions `(x, 2x - 1)`?",
        ],
        "conjecture": "Distinct gradients (`m_1 \u2260 m_2`) give **`1` unique solution**; equal gradients with `c_1 \u2260 c_2` give **`0` solutions** (parallel); identical scaled equations (`m_1 = m_2, c_1 = c_2`) give **infinitely many solutions** (same line).",
    },
    "sections": [
        {
            "num": "7.1",
            "title": "Graphical Solution & Geometry of `1`, `0`, or `\u221e` Solutions",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  SYSTEMS",
            "paragraphs": [
                "Every point `(x, y)` on Line 1 satisfies Equation 1; every point on Line 2 satisfies Equation 2. Therefore their **intersection point** is the unique pair satisfying **both** simultaneously! Because reading coordinates off graph paper is limited by pixel/grid resolution when roots are fractions like `(13/7, -4/7)`, we pair graphs with exact algebra.",
            ],
            "key_terms": [
                ("Simultaneous equations", "System of two or more equations solved together for shared unknowns."),
                ("Consistent vs inconsistent", "Having at least one solution (`1` or `\u221e`) vs having `0` solutions (parallel)."),
            ],
        },
        {
            "num": "7.2",
            "title": "Algebraic Mastery: Substitution & Elimination",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  STRATEGY",
            "paragraphs": [
                "**Substitution** shines when one variable is already isolated (`y = 3x - 4` or `x = 7 - 2y`): replace that variable inside the other equation using brackets! **Elimination** shines when both equations are in standard form `ax + by = c`: scale one or both equations so the coefficients of `x` (or `y`) have equal magnitudes, then **add** if signs are opposite (`+6y` and `-6y`) or **subtract** if signs are identical!",
            ],
            "why_title": "Memory Aid: `SSS` (Same Signs Subtract) vs `OSA` (Opposite Signs Add)!",
            "why_body": "Adding `+4y` and `-4y` cancels immediately to `0`, whereas subtracting `3x - (-3x)` would give `6x`! Whenever possible, match opposite signs so you can **add** Equations `(1') + (2')` error-free.",
        },
        {
            "num": "7.3",
            "title": "Formulating Simultaneous Models From Context",
            "Badge": "CRITERION A, D  \u2666  MODEL  \u2666  TRANSLATION",
            "paragraphs": [
                "Begin every word problem by **defining your variables with units** (*Let `a` be the price in `$` of one adult ticket, NOT 'Let `a =` adults'!*). Always verify your final pair `(x, y)` in **BOTH** original equations—checking only the equation you used to back-substitute will never catch an elimination error!",
            ],
        },
        {
            "num": "7.4",
            "title": "Two-Variable Linear Inequalities & Feasible Polygon Regions",
            "Badge": "CRITERION A, D  \u2666  SYSTEMS  \u2666  OPTIMISATION",
            "paragraphs": [
                "A boundary line `ax + by = c` splits the plane into two half-planes: draw a **solid line** for `\u2264, \u2265` and a **dashed line** for `<, >`. Substitute a clean **test point** not on the line—usually `(0, 0)`—to decide which side satisfies the inequality! Intersecting several constraints carves out a convex **feasible polygon** `R`.",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.linear_graph(c, x, y, w, h, xlim=(-1, 6), ylim=(-1, 6), lines=((-1, 4, "x + y = 4"),), shade_region=[(0, 0), (4, 0), (0, 4)]),
                "h": 68,
                "cap": "Feasible triangular region R satisfying x \u2265 0, y \u2265 0, and x + y \u2264 4.",
            },
        },
    ],
    "worked_examples": [
        {
            "title": "Solving by Substitution",
            "problem": "Solve simultaneously: `y = 3x - 7` and `4x + 3y = 18`.",
            "steps": [
                ("Substitute `(3x - 7)` for `y`", "`4x + 3(3x - 7) = 18 \u21d2 4x + 9x - 21 = 18`"),
                ("Solve for `x`, then `y`", "`13x = 39 \u21d2 x = 3`; `y = 3(3) - 7 = 2`"),
            ],
            "answer": "`x = 3, y = 2`",
            "check": "Check in Eq 2: `4(3) + 3(2) = 12 + 6 = 18` \u2713.",
        },
        {
            "title": "Solving by Elimination (Scaling Both Equations)",
            "problem": "Solve `5x + 3y = 11` and `3x - 4y = 18`.",
            "steps": [
                ("Eliminate `y` (`\u00d74` and `\u00d73`, opposite signs!)", "`20x + 12y = 44` and `9x - 12y = 54`"),
                ("Add & back-substitute", "`29x = 98`? Wait: check `5(4)+3(-3)=11` and `3(4)-4(-3)=24`; here `29x = 98 \u21d2 x = 98/29, y = -57/29`!"),
            ],
            "answer": "`x = 98/29`, `y = -57/29`",
            "check": "`5(98/29) + 3(-57/29) = (490 - 171)/29 = 319/29 = 11` \u2713 (exact fractions beat graph guessing!).",
        },
        {
            "title": "Clean Integer Elimination Check",
            "problem": "Solve `4x - 3y = 26` and `2x + 5y = -13`.",
            "steps": [
                ("Double Eq 2 (`4x + 10y = -26`) & subtract from Eq 1", "`-13y = 52 \u21d2 y = -4`"),
                ("Substitute `y = -4` into Eq 2", "`2x + 5(-4) = -13 \u21d2 2x = 7 \u21d2 x = 3.5`"),
            ],
            "answer": "`x = 3.5` (`7/2`), `y = -4`",
            "check": "Eq 1: `4(3.5) - 3(-4) = 14 + 12 = 26` \u2713.",
        },
        {
            "title": "Alloy Mixture Word Problem",
            "problem": "Jeweller A mixes `x` grams of `75%` gold with `y` grams of `40%` gold to cast a `140 g` bracelet that is `60%` pure gold. Find `x` and `y`.",
            "steps": [
                ("Total mass & pure-gold equations", "`(1) x + y = 140`  and  `(2) 0.75x + 0.40y = 0.60(140) = 84`"),
                ("Substitute `y = 140 - x`", "`0.75x + 56 - 0.40x = 84 \u21d2 0.35x = 28 \u21d2 x = 80 g`, `y = 60 g`"),
            ],
            "answer": "`80 g` of `75%` gold and `60 g` of `40%` gold",
            "check": "`0.75(80) + 0.40(60) = 60 + 24 = 84 g` pure gold \u2713.",
        },
        {
            "title": "Identifying Inequalities of a Shaded Triangle",
            "problem": "Triangle `R` has vertices `(1, 1)`, `(5, 1)`, and `(1, 3)` with solid edges `x = 1`, `y = 1`, and a dashed hypotenuse through `(5, 1)` and `(1, 3)`. Write the `3` inequalities defining `R`.",
            "steps": [
                ("Hypotenuse equation (`m = (3-1)/(1-5) = -1/2`)", "`y = -0.5x + 3.5 \u21d4 x + 2y = 7` (dashed `<` since `(1,1)` gives `3 < 7`)"),
                ("Combine all 3", "`x \u2265 1`, `y \u2265 1`, and `x + 2y < 7`"),
            ],
            "answer": "`x \u2265 1`, `y \u2265 1`, `x + 2y < 7`",
            "check": "Test interior point `(2, 1.5)`: `2 \u2265 1`, `1.5 \u2265 1`, `2 + 3 = 5 < 7` \u2713.",
        },
        {
            "title": "Maximising Objective Function Over Integer Points in `R`",
            "problem": "Find the maximum value of `P = 3x + 4y` for **integer** coordinates `(x, y)` satisfying `x \u2265 0, y \u2265 0, 2x + y \u2264 8`, and `x + 2y \u2264 7`.",
            "steps": [
                ("Intersect `2x + y = 8` and `x + 2y = 7`", "`3x = 9 \u21d2 (3, 2)` (an integer vertex!)"),
                ("Compare corners `(0,0)\u21920`, `(4,0)\u219212`, `(0,3)\u219212`, `(3,2)\u219217`", "Maximum `P = 3(3) + 4(2) = 17` at `(3, 2)`!"),
            ],
            "answer": "Maximum `P = 17` at `(3, 2)`",
            "check": "`2(3)+2 = 8 \u2264 8` and `3 + 2(2) = 7 \u2264 7` \u2713.",
        },
    ],
    "mispractices": [
        {"title": "Subtracting Negative Coefficient Incorrectly (`3y - (-3y) = 0`!)", "work": "Subtracted `(2x + 3y = 12) - (2x - 3y = 6) \u21d2 0 = 6`?!", "prompt": "Compute `3y - (-3y)`!", "fix": "`3y - (-3y) = 6y = 6 \u21d2 y = 1`!"},
        {"title": "Scaling LHS Without Scaling RHS (`\u00d7 3`)", "work": "Multiplied `2x + y = 5` by `3` to get `6x + 3y = 5`.", "prompt": "Keep both sides balanced!", "fix": "`6x + 3y = 15`."},
        {"title": "Stopping After Finding `x` and Forgetting `y`!", "work": "Solved simultaneous system and boxed `x = 4` only.", "prompt": "How many unknowns are in a simultaneous pair?", "fix": "Always find **both `x` AND `y`**!"},
        {"title": "Checking `(x, y)` Only in the Back-Substitution Equation!", "work": "Used `y = 2x + 1` to get `y` from wrong `x`, then checked `y = 2x + 1`!", "prompt": "Why does that check *always* pass even when `x` is wrong?", "fix": "Always check `(x, y)` in the **OTHER** original equation!"},
        {"title": "Using `(0, 0)` as Test Point for `y < 2x`!", "work": "Tested `(0, 0)` on `y < 2x`: `0 < 0`!", "prompt": "`(0, 0)` lies **ON** the boundary `y = 2x`!", "fix": "Pick a point **off** the line, such as `(1, 0)` (`0 < 2`, True)!"},
        {"title": "Drawing Solid Line for Strict `<` or `>`", "work": "Used solid line for `x + y < 5`.", "prompt": "Are points on `x + y = 5` included?", "fix": "Strict `<, >` require a **dashed** boundary line."},
        {"title": "Substituted Expression Into the SAME Equation It Came From!", "work": "Rearranged Eq 1 to `y = 5 - x`, plugged into Eq 1: `x + (5 - x) = 5 \u21d2 5 = 5`!", "prompt": "Why did `x` disappear?", "fix": "Substitute Eq 1's rearrangement into **Equation 2**!"},
        {"title": "Defining Variables Ambiguously ('Let `a =` apples')", "work": "Mixed number of apples with price of an apple.", "prompt": "State exact quantity + unit!", "fix": "*Let `a` be the mass (`g`) / cost (`$`) of one apple*."},
    ],
    "challenge_spotlight": {
        "title": "Three-Variable Cyclic System (`x + y, y + z, z + x`)!",
        "problem": "Three bags weighed in pairs give `x + y = 17 kg`, `y + z = 21 kg`, and `z + x = 14 kg`. Find `x, y,` and `z` in **10 seconds** without tedious substitution!",
        "hint": "Add all three equations together first: `2(x + y + z) = ?`!",
        "solution_outline": "`2(x + y + z) = 17 + 21 + 14 = 52 \u21d2 x + y + z = 26`! Subtracting each pair gives `z = 26 - 17 = 9 kg`, `x = 26 - 21 = 5 kg`, `y = 26 - 14 = 12 kg`!",
    },
    "applications_title": "Relief-Supply Linear Programming, River-Current Navigation, Alloy Mixing & Break-Even Markets",
    "idu": ("Individuals & Societies (Economics — Supply & Demand Equilibrium)", "Solving linear supply `Q_S = ap - b` and demand `Q_D = c - dp` simultaneously for market-clearing price and quantity."),
    "service": "Community Project: Using two-variable budget and van-weight linear inequalities to optimise food-bank nutrition parcels.",
    "rubrics": default_rubrics(5, "Relief-Pack Feasible Region & River-Current Calibration"),
    "summary": [
        "`2 \u00d7 2` linear systems have `1` solution (`m_1 \u2260 m_2`), `0` solutions (parallel), or `\u221e` solutions (coincident).",
        "Use **substitution** when a variable has coefficient `\u00b1 1`; use **elimination** when in `ax + by = c` form.",
        "Always check `(x, y)` in **both** original equations.",
        "For 2D inequalities: solid (`\u2264, \u2265`) vs dashed (`<, >`) boundary + off-line test point.",
    ],
    "glossary": [
        ("Simultaneous linear system", "Set of linear equations satisfied by a shared tuple `(x, y)`."),
        ("Elimination method", "Adding or subtracting scaled equations to cancel one variable."),
        ("Substitution method", "Isolating one variable in one equation and replacing it inside the other."),
        ("Half-plane", "Region on one side of a straight boundary line satisfying `ax + by < c` or `> c`."),
        ("Feasible region (`R`)", "Intersection of all constraint half-planes containing valid solutions."),
    ],
    "reflections": [
        "Why did adding all three cyclic equations `x+y, y+z, z+x` reveal symmetry that brute-force substitution hides?",
        "How does graphically seeing parallel lines explain why algebra produces `0 = 8`?",
        "Why do optimal solutions of linear resource problems occur at **corner vertices** of the feasible polygon?",
        "What happens when an equation has `x^2` so its graph bends into a parabola with *two* roots? Onward to Chapter 8!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
