"""MYP Mathematics 4 — Chapter 05: Coordinate Geometry, Linear Functions, Simultaneous Equations and Inequalities."""
import diagrams as D
from qgen_myp4 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 5,
    "branch": "Algebra",
    "unit_title": "Analytic Lines, Linear Systems & Inequality Regions",
    "title": "Coordinate Geometry, Linear Functions, Simultaneous Equations and Inequalities",
    "kicker": "ALGEBRA  \u00b7  STANDARD & [EXTENDED]  \u00b7  LINES, SYSTEMS & INEQUALITIES",
    "key_concept": "Relationships",
    "related_concepts": "Representation, Equivalence, Space",
    "global_context": "Globalization and sustainability",
    "exploration": "urban planning, strategy and infrastructure",
    "soi": "Coordinate representations translate spatial lines, intersections, and feasible half-planes into equivalent algebraic relationships for urban infrastructure.",
    "factual": "How do distance, midpoint, perpendicular gradients, simultaneous linear methods, and planar inequality regions solve geometric and allocation problems?",
    "conceptual": "How do algebraic determinant conditions (`a_1 b_2 ≠ a_2 b_1`) correspond to intersecting, parallel, or coincident spatial line representations?",
    "debatable": "Should transit corridors and emergency hubs in urban planning optimise geometric minimum distance or equitable neighbourhood coverage?",
    "concept_link": "Coordinate equations give spatial **relationships** across **space** an exact algebraic **representation** preserved under **equivalence** transformations.",
    "gc_link": "Within **Globalization and sustainability** (*urban planning, strategy and infrastructure*), grid networks, zoning half-planes, and hub intersections shape livable cities.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (switching between graphical, algebraic & interval views) & Communication (dashed vs solid half-planes)",
    "intro": (
        "Every curve, tangent, regression model, and optimisation region in MYP 4\u20135 rests on complete mastery of "
        "**analytic linear mathematics**! Chapter 5 unifies **coordinate geometry** (distance, midpoint, perpendicular "
        "bisectors, and coordinate polygon proofs), **linear function forms** (`y = mx + c`, point-gradient, general "
        "form `Ax + By + C = 0`, parallel & perpendicular gradients), **simultaneous linear equations** (`graphical, "
        "substitution, elimination & break-even/mixture modelling`), **compound linear inequalities** in interval "
        "notation, and **`[EXTENDED]` two-variable planar inequality regions**."
    ),
    "objectives": [
        "Apply **distance `d = \u221a((x_2-x_1)^2+(y_2-y_1)^2)`**, **midpoint `M((x_1+x_2)/2, (y_1+y_2)/2)`**, and **gradient `m = (y_2-y_1)/(x_2-x_1)`** to classify triangles/quadrilaterals and find perpendicular bisectors.",
        "Convert fluently between **gradient–intercept (`y = mx + c`)**, **point–gradient (`y - y_1 = m(x - x_1)`)**, and **general form (`Ax + By + C = 0`)**, using `m_1 = m_2` (parallel) and `m_1 m_2 = -1` (perpendicular).",
        "Solve **`2 \u00d7 2` simultaneous linear systems** graphically, by substitution, and by elimination, classifying unique, zero (`parallel`), and infinitely many (`coincident`) solutions.",
        "Solve **compound linear inequalities** (`a \u2264 mx + c < b`) in interval notation and **`[EXTENDED]`** graph feasible regions of linear inequalities in the `xy`-plane.",
    ],
    "prior": "MYP 3 Chapters 6 & 7 (Single-line gradients, introductory elimination & single-step inequalities) and MYP 4 Chapter 1 (Intervals)",
    "opener_art": lambda c, x, y, w, h: D.chapter_opener_split(
        c, x, y, w, h,
        lambda c2, x2, y2, w2, h2: D.coord_plane(c2, x2, y2, w2, h2, xlim=(-3, 6), ylim=(-2, 7), lines=[(1.0, 1.0, "y = x + 1", D.INDIGO), (-1.0, 5.0, "x + y = 5", D.TERRA)], pts=[(2, 3, "(2, 3)")]),
        lambda c2, x2, y2, w2, h2: D.coord_plane(c2, x2, y2, w2, h2, xlim=(0, 6), ylim=(0, 6), lines=[(-1.0, 5.0, "x + y \u2264 5", D.GREEN)], shade_region=[(0, 0), (5, 0), (0, 5)]),
        left_title="SIMULTANEOUS INTERSECTION (2, 3)",
        right_title="[EXTENDED] FEASIBLE HALF-PLANE",
    ),
    "warmup_diag": lambda c, x, y, w, h: D.coord_plane(c, x, y, w, h, xlim=(-3, 6), ylim=(-2, 6), lines=[(0.5, 1, "m = 1/2", D.INDIGO), (-2, 5, "m\u22a5 = -2", D.TERRA)], pts=[(1.6, 1.8, "P")]),
    "warmup_diag_h": 62,
    "explore": {
        "title": "Emergency Helicopter Dispatch: Finding the Exact Point Equidistant From Three Island Clinics!",
        "intro": "Islands sit at `A(0, 0)`, `B(8, 0)`, and `C(2, 6)` (`km`). Where should a rescue helicopter pad `P(x, y)` be built so `PA = PB = PC`?",
        "steps": [
            "Every point equidistant from `A(0, 0)` and `B(8, 0)` lies on the **perpendicular bisector of `AB`**: vertical line **`x = 4`**!",
            "Find the **perpendicular bisector of `AC`**: midpoint `M_{AC} = (1, 3)`, gradient `m_{AC} = 3 \u21d2 m_\u22a5 = -1/3`, so `y - 3 = (-1/3)(x - 1)`!",
            "Solve the simultaneous system (`substitute x = 4`): `y = 3 - 1 = 2 \u21d2 P(4, 2)`! Verify `PA = PB = PC = \u221a20 km`!",
        ],
        "conjecture": "The **circumcentre** of any non-collinear triangle is the unique simultaneous intersection of any two side **perpendicular bisectors**!",
    },
    "sections": [
        {
            "num": "5.1",
            "title": "Distance, Midpoint & Coordinate Geometry Proofs",
            "Badge": "CRITERION A, C  \u2666  SPACE  \u2666  ANALYTIC PROOF",
            "paragraphs": [
                "For `A(x_1, y_1)` and `B(x_2, y_2)`:\n"
                "\u2022 **Distance (Pythagoras):** **`AB = \u221a((x_2 - x_1)^2 + (y_2 - y_1)^2)`** (leave in simplified surd form unless asked to round!).\n"
                "\u2022 **Midpoint:** **`M = ((x_1 + x_2)/2,  (y_1 + y_2)/2)`**.\n"
                "\u2022 **Coordinate Quadrilateral Tests:**\n"
                "  - **Parallelogram:** diagonals share the **exact same midpoint**!\n"
                "  - **Rectangle:** parallelogram whose diagonals have **equal length** (or adjacent gradients satisfy `m_1 m_2 = -1`).\n"
                "  - **Rhombus:** parallelogram with **adjacent sides equal** (and perpendicular diagonals!).",
            ],
            "key_terms": [
                ("Perpendicular bisector", "Locus of all points equidistant from `A` and `B`: passes through midpoint `M_{AB}` with `m_\u22a5 = -1/m_{AB}`."),
                ("General linear form", "`Ax + By + C = 0` with `A, B, C \u2208 \u2124` (`A \u2265 0`), capable of representing vertical lines `x = k` (`B = 0`)."),
            ],
        },
        {
            "num": "5.2",
            "title": "Forms of Linear Equations, Parallel & Perpendicular Gradients",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  LINEAR FORMS",
            "paragraphs": [
                "Three equivalent algebraic forms serve distinct purposes:\n"
                "1. **Gradient–intercept `y = mx + c`**: instant gradient `m` and `y`-intercept `(0, c)`.\n"
                "2. **Point–gradient `y - y_1 = m(x - x_1)`**: fastest builder given gradient `m` and one point `(x_1, y_1)`.\n"
                "3. **General / Standard form `Ax + By + C = 0`** (`or Ax + By = D`): clean integer coefficients and instant `x`- and `y`-intercepts (`set y = 0`, `set x = 0`)!\n"
                "**Parallel vs Perpendicular (`non-vertical`):** **`L_1 \u2225 L_2 \u21d4 m_1 = m_2`** (`c_1 \u2260 c_2`);   **`L_1 \u22a5 L_2 \u21d4 m_1 \u00b7 m_2 = -1`** (`m_2 = -1/m_1`). Note horizontal `y = b` is perpendicular to vertical `x = a`!",
            ],
        },
        {
            "num": "5.3",
            "title": "Simultaneous Linear Equations: Graphical, Substitution, Elimination & Modelling",
            "Badge": "CRITERION A, D  \u2666  MODELS  \u2666  LINEAR SYSTEMS",
            "paragraphs": [
                "A `2 \u00d7 2` linear system represents two lines in the plane with **three geometric cases**:\n"
                "\u2022 **`m_1 \u2260 m_2` (`intersecting`):** **exactly `1` unique solution `(x, y)`**.\n"
                "\u2022 **`m_1 = m_2, c_1 \u2260 c_2` (`distinct parallel`):** **`0` solutions** (`inconsistent`, e.g. `0 = 7`).\n"
                "\u2022 **`m_1 = m_2, c_1 = c_2` (`coincident`):** **infinitely many solutions** (`dependent`, `0 = 0`).\n"
                "Use **substitution** when one variable already has coefficient `\u00b11`, and **elimination** when standard forms `a_1 x + b_1 y = d_1` align cleanly!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.coord_plane(c, x, y, w, h, xlim=(0, 6), ylim=(0, 10), lines=[(1.5, 1, "Revenue R = 1.5x+1", D.GREEN), (0.5, 4, "Cost C = 0.5x+4", D.TERRA)], pts=[(3, 5.5, "Break-even (3, 5.5)")]),
                "h": 62,
                "cap": "Break-even intersection where Revenue line overtakes Cost line at x = 3.",
            },
        },
        {
            "num": "5.4",
            "title": "Linear & Compound Double Inequalities in Interval Notation",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  INEQUALITIES",
            "paragraphs": [
                "Linear inequalities obey every balance operation **with one critical reversal rule**:\n"
                "**Multiplying or dividing across an inequality by a NEGATIVE number REVERSES every inequality sign (`< \u2194 >`, `\u2264 \u2194 \u2265`)!**\n"
                "For **double (compound) inequalities** `a \u2264 mx + c < b`, apply each inverse step simultaneously to **all three parts** (`left, middle, right`), then write the solution set in Chapter 1 interval notation!",
            ],
        },
        {
            "num": "5.5",
            "title": "`[EXTENDED]` Planar Linear Inequality Regions & Feasible Vertices",
            "Badge": "CRITERION A, C, D  \u2666  SYSTEMS  \u2666  [EXTENDED]",
            "paragraphs": [
                "In **`[EXTENDED]`** Mathematics, a linear inequality in `x` and `y` defines a **half-plane**:\n"
                "1. Plot the boundary line (**solid** for `\u2264, \u2265`; **dashed** for `<, >`).\n"
                "2. Test a point off the line (usually **`(0, 0)`** if `C \u2260 0`) to identify the true half-plane.\n"
                "3. For a system of constraints (`x \u2265 0, y \u2265 0, a_1 x + b_1 y \u2264 c_1, \u2026`), the intersection is a convex **feasible polygon `R`**, and any linear objective `P = px + qy` attains its maximum/minimum at a **corner vertex** of `R` (solved in full depth in MYP 5 Chapter 9!).",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Perpendicular Bisector in General Integer Form `Ax + By + C = 0`",
            "problem": "Find the equation of the perpendicular bisector of segment `AB` joining `A(-2, 5)` and `B(4, 1)` in general form `Ax + By + C = 0` (`A > 0` integer).",
            "steps": [
                ("Midpoint `M` and gradient `m_{AB}`", "`M = ((-2+4)/2, (5+1)/2) = (1, 3)`; `m_{AB} = (1 - 5)/(4 - (-2)) = -4/6 = -2/3`"),
                ("Perpendicular gradient `m_\u22a5 = -1 / (-2/3) = +3/2`", "`y - 3 = (3/2)(x - 1) \u21d2 2y - 6 = 3x - 3 \u21d2 3x - 2y + 3 = 0`"),
            ],
            "answer": "`3x - 2y + 3 = 0`",
            "check": "`A` to `(1, 3)` vs `B` to `(1, 3)` equal, and test `( -1, 0 )` on line: `(-1+2)^2+25 = 26` and `(-1-4)^2+1 = 26` \u2713!",
        },
        {
            "title": "Coordinate Parallelogram Missing Vertex & Rectangle Test",
            "problem": "Three consecutive vertices of parallelogram `ABCD` are `A(1, 2)`, `B(5, 4)`, and `C(4, 6)`. `(a)` Find `D`, and `(b)` prove `ABCD` is a **rectangle**.",
            "steps": [
                ("Equate diagonal midpoints `M_{AC} = M_{BD}`", "`(1 + 4, 2 + 6) = (5 + x_D, 4 + y_D) \u21d2 (5, 8) = (5 + x_D, 4 + y_D) \u21d2 D(0, 4)`"),
                ("Check `m_{AB} \u00b7 m_{BC}`", "`m_{AB} = (4-2)/(5-1) = 1/2`; `m_{BC} = (6-4)/(4-5) = -2 \u21d2 (1/2)(-2) = -1 \u21d2 \u2220B = 90\u00b0` \u25a0"),
            ],
            "answer": "`(a) D(0, 4)`; `(b)` rectangle (`ABCD` parallelogram with `AB \u22a5 BC`)",
            "check": "Diagonals `AC = \u221a(9+16) = 5` and `BD = \u221a(25+0) = 5` are equal \u2713!",
        },
        {
            "title": "Elimination With Fractional/Integer Scaling",
            "problem": "Solve the simultaneous system `3x - 4y = 18` and `5x + 6y = -8`.",
            "steps": [
                ("Multiply `(1) \u00d7 3` and `(2) \u00d7 2` to match `\u00b112y`", "`9x - 12y = 54` and `10x + 12y = -16`"),
                ("Add to eliminate `y`, then back-substitute", "`19x = 38 \u21d2 x = 2 \u21d2 3(2) - 4y = 18 \u21d2 -4y = 12 \u21d2 y = -3`"),
            ],
            "answer": "`(x, y) = (2, -3)`",
            "check": "Check in BOTH equations: `3(2)-4(-3) = 18` \u2713 and `5(2)+6(-3) = -8` \u2713!",
        },
        {
            "title": "Chemistry Lab Mixture Modelling via Simultaneous Equations",
            "problem": "A chemist mixes `x` mL of `15%` saline solution with `y` mL of `40%` saline solution to obtain `500` mL of `25%` saline solution. Find `x` and `y`.",
            "steps": [
                ("Total volume + pure-salt mass equations", "`x + y = 500` and `0.15x + 0.40y = 0.25(500) = 125` (`multiply by 20: 3x + 8y = 2500`)"),
                ("Substitute `x = 500 - y`", "`3(500 - y) + 8y = 2500 \u21d2 1500 + 5y = 2500 \u21d2 y = 200` mL, `x = 300` mL"),
            ],
            "answer": "`300` mL of `15%` solution and `200` mL of `40%` solution",
            "check": "`0.15(300) + 0.40(200) = 45 + 80 = 125 = 25%` of `500` mL \u2713!",
        },
        {
            "title": "Solving a Double Inequality With Negative Coefficient (`Flip Both Signs!`)",
            "problem": "Solve `-5 < 7 - 3x \u2264 16` for `x \u2208 \u211d`, giving your answer in interval notation, and list all integer solutions.",
            "steps": [
                ("Subtract `7` from all three parts", "`-12 < -3x \u2264 9`"),
                ("Divide by `-3` (**flip BOTH inequality signs!**)", "`4 > x \u2265 -3`, i.e. `-3 \u2264 x < 4 \u2192 [-3, 4)`"),
            ],
            "answer": "`x \u2208 [-3, 4)`; integers `{-3, -2, -1, 0, 1, 2, 3}`",
            "check": "Test `x = -3 \u2192 16` (`included \u2713`); test `x = 4 \u2192 -5` (`strictly excluded \u2713`)!",
        },
        {
            "title": "Parameter `k` for No Solution (`Parallel Distinct Lines`)",
            "problem": "For what value of `k` does the system `kx + 3y = 9` and `4x + 6y = 15` have **no solution**?",
            "steps": [
                ("Match `x : y` coefficient ratios (`m_1 = m_2`)", "`k / 4 = 3 / 6 \u21d2 k = 2`"),
                ("Verify constants do NOT match (`c_1 \u2260 c_2`!)", "At `k = 2`: `2x + 3y = 9 \u21d4 4x + 6y = 18 \u2260 15` (`parallel, distinct \u21d2 0 solutions`!)"),
            ],
            "answer": "`k = 2`",
            "check": "If the second RHS had been `18`, `k = 2` would give **infinitely many** solutions instead!",
        },
        {
            "title": "`[EXTENDED]` Maximising Profit Over a Planar Inequality Region",
            "problem": "A bakery bakes `x` sourdough loaves and `y` brioche loaves daily subject to `x \u2265 0`, `y \u2265 0`, `x + y \u2264 50` (oven slots), and `2x + y \u2264 80` (flour `kg`). Find the vertices of the feasible region and maximise daily profit `P = 6x + 4y` (`$`).",
            "steps": [
                ("Intersect `x + y = 50` and `2x + y = 80`", "Subtract: `x = 30 \u21d2 y = 20`; axis intercepts give vertices `(0,0), (40,0), (30,20), (0,50)`"),
                ("Evaluate `P = 6x + 4y` at every vertex", "`P(0,0)=0`, `P(40,0)=240`, `P(30,20)=180+80=$260`, `P(0,50)=200`"),
            ],
            "answer": "Max profit **`$260`** at `(30` sourdough, `20` brioche`)`",
            "check": "Checks both constraints: `30 + 20 = 50 \u2264 50` and `2(30) + 20 = 80 \u2264 80` \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Using Negative Gradient WITHOUT Reciprocal (`m_\u22a5 = 2/3` Instead of `+3/2` for `m = -2/3`)!", "work": "Changed sign `-2/3 \u2192 +2/3` without flipping fraction.", "prompt": "Test `(-2/3)(+2/3) = -4/9 \u2260 -1`!", "fix": "**Flip AND negate**: `m_\u22a5 = -1 / (-2/3) = +3/2`!"},
        {"title": "Forgetting to Reverse BOTH Signs in `-12 < -3x \u2264 9` When Dividing by `-3`!", "work": "Wrote `4 < x \u2264 -3` (`impossible: no number is > 4 and \u2264 -3`!).", "prompt": "Always check `left < right` in your final double inequality!", "fix": "Flip both to `4 > x \u2265 -3`, then rewrite cleanly left-to-right as **`-3 \u2264 x < 4`**."},
        {"title": "Reading Gradient `m = 3` Directly Off `3x + 2y = 10`!", "work": "Saw `3x` and wrote `m = 3`.", "prompt": "`m` is the coefficient of `x` ONLY AFTER isolating `y = mx + c`!", "fix": "`2y = -3x + 10 \u21d2 y = (-3/2)x + 5 \u21d2 m = -3/2`."},
        {"title": "Checking `(x, y)` in ONLY ONE Equation After Solving Simultaneous Equations!", "work": "Substituted back into Eq `(1)` (which you just used to find `y`!) and missed an arithmetic slip in Eq `(2)`.", "prompt": "Substituting into the equation you just rearranged is circular!", "fix": "Always check `(x, y)` in **both original equations**."},
        {"title": "Drawing a Solid Line for a Strict Inequality `y > 2x - 1`!", "work": "Included boundary points where `y = 2x - 1`.", "prompt": "Does `(0, -1)` satisfy `-1 > -1`?! No!", "fix": "Strict `<` or `>` \u2192 **dashed line**; inclusive `\u2264` or `\u2265` \u2192 **solid line**."},
        {"title": "Mixing Up `ABCD` Vertex Order (`Using AB = DC vs AC = BD`)!", "work": "Added `A + B = C + D` instead of matching opposite corners `A + C = B + D`.", "prompt": "Walk around the perimeter `A \u2192 B \u2192 C \u2192 D`: diagonals are **`AC` and `BD`**!", "fix": "Opposite vertices sum equally: **`A + C = B + D`**."},
        {"title": "Subtracting `(x_2 - x_1)` Instead of ADDING `(x_1 + x_2)/2` for Midpoint!", "work": "`M = ((4 - (-2))/2, (1 - 5)/2) = (3, -2)`.", "prompt": "Midpoint is the **average** of the coordinates, NOT half their difference!", "fix": "**Add** and halve: `((-2 + 4)/2, (5 + 1)/2) = (1, 3)`."},
        {"title": "Confusing Vertical `x = 3` (`Undefined Gradient`) With Horizontal `y = 3` (`m = 0`)!", "work": "Called vertical line `x = 3` gradient `m = 0`.", "prompt": "On `x = 3`, `\u0394x = 0`, so `\u0394y / \u0394x` divides by zero!", "fix": "Horizontal `y = c` has `m = 0`; vertical `x = a` has **undefined gradient**."},
    ],
    "challenge_spotlight": {
        "title": "Shortest Distance From a Point `P(7, 5)` to a Line `3x + 4y - 6 = 0`!",
        "problem": "How close does the line `L: 3x + 4y - 6 = 0` pass to sensor `P(7, 5)`? Find the **foot of the perpendicular `Q`** on `L` and the exact shortest distance `PQ`!",
        "hint": "Gradient of `L` is `-3/4`, so the perpendicular line through `P(7, 5)` has gradient `m_\u22a5 = +4/3`!",
        "solution_outline": "Perpendicular line: `y - 5 = (4/3)(x - 7) \u21d2 4x - 3y = 13`. Intersecting with `3x + 4y = 6` (`3 \u00d7 Eq1 + 4 \u00d7 Eq2 \u21d2 25x = 70`) gives `Q(2.8, -0.6)` and exact distance `PQ = \u221a(4.2^2 + 5.6^2) = \u221a49 = 7` (`matching |3(7)+4(5)-6| / \u221a(3^2+4^2) = 35 / 5 = 7`!)!",
    },
    "applications_title": "Air-Traffic Collision Intersection, Voronoi Emergency Zones (`Perpendicular Bisectors`), Break-Even Economics & Bakery Allocation",
    "idu": ("Individuals & Societies (Economics / Geography)", "Modelling supply–demand market equilibrium (`simultaneous linear intersection`) and Voronoi clinic catchment boundaries (`perpendicular bisectors`)."),
    "service": "Community Project: Using linear cost/revenue break-even systems and constraint regions (`Chapter 16`) to budget a zero-deficit community fundraiser.",
    "rubrics": default_rubrics(5, "Island Voronoi Helicopter Pad & Linear Allocation"),
    "summary": [
        "Distance `d = \u221a((\u0394x)^2 + (\u0394y)^2)`, Midpoint `((x_1+x_2)/2, (y_1+y_2)/2)`, Gradient `m = \u0394y / \u0394x`.",
        "Parallel: `m_1 = m_2` (`c_1 \u2260 c_2`); Perpendicular: `m_1 m_2 = -1` (`m_2 = -1/m_1`); General form: `Ax + By + C = 0`.",
        "`2 \u00d7 2` systems: `1` unique intersection (`m_1 \u2260 m_2`), `0` solutions (`parallel`), or `\u221e` solutions (`coincident`).",
        "Dividing/multiplying an inequality by a negative number **reverses `< \u2194 >`**; **`[EXTENDED]`** half-planes use dashed (`<, >`) vs solid (`\u2264, \u2265`) boundaries.",
    ],
    "glossary": [
        ("Perpendicular bisector", "Line perpendicular to segment `AB` passing through its midpoint `M_{AB}`."),
        ("Simultaneous linear system", "Set of two or more linear equations solved concurrently for common `(x, y)`."),
        ("Inconsistent system", "System of parallel distinct lines possessing zero common solutions."),
        ("Feasible region", "Convex set of points `(x, y)` satisfying every inequality constraint simultaneously."),
    ],
    "reflections": [
        "Conceptual: Why does the point–line shortest distance `|Ax_0 + By_0 + C| / \u221a(A^2 + B^2)` follow perpendicular gradient `m_\u22a5 = B/A`?",
        "Debatable: In business break-even models `R(x) = C(x)`, when does linear cost stop being realistic at high output?",
        "Look Ahead: Chapter 6 extends linear systems to **Quadratic Equations**, and MYP 5 Chapter 9 extends feasible regions to full **Linear Programming**!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
