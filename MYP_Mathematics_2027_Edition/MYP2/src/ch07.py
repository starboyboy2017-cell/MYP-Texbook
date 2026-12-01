"""MYP Mathematics 2 — Chapter 07: Linear Sequences, Mappings and Straight-Line Graphs (y = mx + c)."""
import diagrams as D
from qgen_myp2 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 7,
    "branch": "Algebra",
    "unit_title": "Constant Rate of Change in the Coordinate Plane",
    "title": "Linear Sequences (nth Term), Mappings and Straight-Line Graphs (y = mx + c)",
    "kicker": "ALGEBRA  \u00b7  GRADIENT m, INTERCEPT c & PARALLEL LINES",
    "key_concept": "Relationships",
    "related_concepts": "Change, Patterns, Representation",
    "global_context": "Scientific and technical innovation",
    "exploration": "systems, models, methods; products, processes and solutions",
    "soi": "When discrete patterns grow at a constant rate of change, tables, rules, and straight-line representations unite into one predictive relationship.",
    "factual": "How do linear `n`th-term rules (`dn + c`) connect to coordinate tables, gradients, axes intercepts, and `y = mx + c`?",
    "conceptual": "Why does the common difference `d` of an arithmetic pattern equal the gradient `m` of its continuous straight-line representation?",
    "debatable": "When modelling real manufacturing or sensor processes, how far beyond measured inputs can a linear relationship be trusted?",
    "concept_link": "Linking sequence **patterns** to `y = mx + c` **representations** shows how constant **change** defines every linear **relationship**.",
    "gc_link": "Within **Scientific and technical innovation** (*systems, models, methods; products, processes and solutions*), linear calibration curves power engineering sensors and tariffs.",
    "criteria": "A, B, C, D",
    "atl_focus": "Communication (connecting tables, equations, graphs & contexts) & Thinking (rate interpretation)",
    "intro": (
        "In MYP 1 Chapter 7 we noticed that discrete sequence terms `(n, dn + c)` lie on a straight line. "
        "Now we allow the input `x` to vary **continuously** across all real numbers, unlocking one of the "
        "most important equations in all of mathematics: **`y = mx + c`**\u2014gradient `m = \u0394y/\u0394x`, axis intercepts, "
        "horizontal and vertical lines, parallel lines, and real-world linear modelling."
    ),
    "objectives": [
        "Generate tables of values and plot continuous linear mappings `y = mx + c` and implicit lines `Ax + By = C`.",
        "Calculate gradient `m = (y_2 - y_1)/(x_2 - x_1)` between any two points and interpret positive, negative, zero, and undefined gradients.",
        "Determine the equation `y = mx + c` from a graph, gradient + point, or two points, and identify parallel lines (`m_1 = m_2`).",
        "Interpret `m` (unit rate of change) and `c` (initial value at `x = 0`) in real-life linear models.",
    ],
    "prior": "MYP 1 Chapters 7 & 11 (Arithmetic `n`-th terms & 4-quadrant coordinates) and MYP 2 Chapter 3 (Rates)",
    "warmup_diag": lambda c, x, y, w, h: D.linear_graph(c, x, y, w, h, xlim=(-3, 4), ylim=(-4, 7), lines=((2, 1, "y = 2x + 1"), (-1, 3, "y = -x + 3"))),
    "warmup_diag_h": 64,
    "explore": {
        "title": "Why Does Every Right Triangle on the Same Line Give the Same `Rise / Run`?",
        "intro": "Plot `y = 2x - 1` through `A(0, -1)`, `B(1, 1)`, `C(3, 5)`, and `D(4, 7)`.",
        "steps": [
            "Compute `(y_B - y_A)/(x_B - x_A)`, `(y_C - y_A)/(x_C - x_A)`, and `(y_D - y_B)/(x_D - x_B)`.",
            "Draw the horizontal 'run' and vertical 'rise' right triangles beneath `AB` and `BD`: how are those triangles geometrically related?",
            "Now compare `y = 2x - 1`, `y = 2x + 3`, and `y = -2x + 1`: what changes when `c` changes vs when `m` changes?",
        ],
        "conjecture": "Similar right-angled gradient triangles guarantee `m = (y_2 - y_1)/(x_2 - x_1)` is constant along the entire line; `m` controls steepness/direction and `c` translates the line vertically through `(0, c)`.",
    },
    "sections": [
        {
            "num": "7.1",
            "title": "Input–Output Mappings, Tables of Values & Plotting Straight Lines",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  CONTINUITY",
            "paragraphs": [
                "A linear mapping `x \u21a6 mx + c` assigns a unique output `y` to every real input `x`. Although **two** points uniquely determine a straight line, always calculate a **third check point** in your table of values: if all three points aren't collinear under your ruler, you instantly catch an arithmetic slip!",
                "For implicit equations like `3x + 4y = 12`, the **cover-up (intercept) method** is fastest: set `x = 0 \u21d2 y = 3` `(0, 3)` and set `y = 0 \u21d2 x = 4` `(4, 0)`.",
            ],
            "key_terms": [
                ("Gradient (`m`)", "Vertical change divided by horizontal change: `m = (y_2 - y_1)/(x_2 - x_1)`."),
                ("`y`-intercept (`c`)", "Value of `y` where the line crosses the vertical `y`-axis at `(0, c)`."),
            ],
        },
        {
            "num": "7.2",
            "title": "Gradient (`m = \u0394y / \u0394x`) & the Four Gradient Types",
            "Badge": "CRITERION A, C  \u2666  CHANGE  \u2666  STEEPNESS",
            "paragraphs": [
                "Reading left-to-right (`x` increasing): **`m > 0`** slopes upward; **`m < 0`** slopes downward; **`m = 0`** is a **horizontal** line `y = k` (`y_2 - y_1 = 0`); and a **vertical** line `x = h` has **undefined** gradient (`x_2 - x_1 = 0`, division by zero!).",
                "Crucially, always read axis scales carefully\u2014never count raw grid squares if `1` vertical square equals `5` units while `1` horizontal square equals `1` unit!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.linear_graph(c, x, y, w, h, xlim=(-4, 4), ylim=(-5, 5), lines=((1.5, -1, "m > 0"), (-1, 2, "m < 0"), (0, -3, "y = -3 (m=0)"))),
                "h": 68,
                "cap": "Comparing positive gradient, negative gradient, and horizontal zero-gradient lines.",
            },
        },
        {
            "num": "7.3",
            "title": "Finding `y = mx + c` From Graphs, Two Points & Parallel Conditions",
            "Badge": "CRITERION A, B  \u2666  EQUIVALENCE  \u2666  ALGEBRA",
            "paragraphs": [
                "Given two points `A(x_1, y_1)` and `B(x_2, y_2)`: (1) compute `m = (y_2 - y_1)/(x_2 - x_1)`; (2) substitute `m` and either point into `y = mx + c` to solve for `c`.",
                "**Parallel Lines Theorem:** Two non-vertical lines `y = m_1x + c_1` and `y = m_2x + c_2` are **parallel if and only if `m_1 = m_2`** (`c_1 \u2260 c_2`).",
            ],
            "why_title": "Why Subtracting Coordinates in Either Order Gives the Exact Same `m`",
            "why_body": "`(y_1 - y_2)/(x_1 - x_2) = -(y_2 - y_1) / (-(x_2 - x_1)) = (y_2 - y_1)/(x_2 - x_1)`\u2014as long as you subtract `x` and `y` in the **consistent** point order!",
        },
        {
            "num": "7.4",
            "title": "Real-Life Linear Modelling (`Rate = m`, `Initial Value = c`)",
            "Badge": "CRITERION A, D  \u2666  MODEL  \u2666  INTERPRETATION",
            "paragraphs": [
                "In a draining tank `V = 500 - 15t` (`L` after `t` minutes): the `V`-intercept `c = 500 L` is the **initial volume** at `t = 0`; the gradient `m = -15 L/min` is the **constant drainage rate**; and the `t`-intercept (`V = 0 \u21d2 t = 33.3 min`) is when the tank runs **empty**!",
            ],
        },
        {
            "num": "7.5",
            "title": "Linear Sequences: Explicit `n`-th Term `u_n = dn + c` & Membership Tests",
            "Badge": "CRITERION A, B  \u2666  PATTERN  \u2666  EXPLICIT RULE",
            "paragraphs": [
                "A **linear (arithmetic) sequence** with constant first difference `d` is simply a straight line sampled at positive integers `n = 1, 2, 3, \u2026` (`gradient = d`)! Its explicit **position-to-term rule** is **`u_n = d n + (u_1 - d)`** (`e.g. 7, 11, 15, 19, \u2026 has d = +4 and zeroth term 7 - 4 = 3 \u21d2 u_n = 4n + 3`).\n"
                "**Membership Test:** to check whether `150` belongs to `u_n = 4n + 3`, solve `4n + 3 = 150 \u21d2 n = 36.75`—since `n \u2209 \u2124^+`, `150` is **NOT** in the sequence!",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Equation of a Line Through Two Points",
            "problem": "Find the equation `y = mx + c` of the straight line passing through `A(-2, 7)` and `B(4, -5)`.",
            "steps": [
                ("Calculate gradient `m`", "`m = (-5 - 7) / (4 - (-2)) = -12 / 6 = -2`"),
                ("Substitute `m = -2` and `(4, -5)`", "`-5 = -2(4) + c \u21d2 -5 = -8 + c \u21d2 c = 3`"),
                ("Write equation", "`y = -2x + 3`"),
            ],
            "answer": "`y = -2x + 3`",
            "check": "Check `A(-2, 7)`: `-2(-2) + 3 = 4 + 3 = 7` \u2713.",
        },
        {
            "title": "Axis Intercepts & Gradient From Implicit Form `Ax + By = C`",
            "problem": "Find the gradient, `x`-intercept, and `y`-intercept of `2x - 5y = 20`.",
            "steps": [
                ("Intercepts (`y=0` and `x=0`)", "`y = 0 \u21d2 2x = 20 \u21d2 (10, 0)`; `x = 0 \u21d2 -5y = 20 \u21d2 (0, -4)`"),
                ("Rearrange to `y = mx + c`", "`5y = 2x - 20 \u21d2 y = (2/5)x - 4` (`m = 2/5 = 0.4`)"),
            ],
            "answer": "`m = 2/5`, `x`-intercept `(10, 0)`, `y`-intercept `(0, -4)`",
            "check": "`m = (0 - (-4))/(10 - 0) = 4/10 = 2/5` \u2713.",
        },
        {
            "title": "Line Parallel to a Given Line Through a Point",
            "problem": "Find the equation of the line parallel to `y = 3x - 7` that passes through `(-2, 5)`.",
            "steps": [
                ("Match gradient (`m = 3`)", "`y = 3x + c`"),
                ("Substitute `(-2, 5)`", "`5 = 3(-2) + c \u21d2 c = 11`"),
            ],
            "answer": "`y = 3x + 11`",
            "check": "Same gradient `3`, and `3(-2) + 11 = 5` \u2713.",
        },
        {
            "title": "Testing Collinearity of Three Points",
            "problem": "Do `P(1, 4)`, `Q(3, 10)`, and `R(6, 19)` lie on the same straight line?",
            "steps": [
                ("Compute `m_{PQ}`", "`(10 - 4)/(3 - 1) = 6/2 = 3`"),
                ("Compute `m_{QR}`", "`(19 - 10)/(6 - 3) = 9/3 = 3`"),
                ("Conclude", "Since `m_{PQ} = m_{QR} = 3` and both share point `Q`, `P, Q, R` are **collinear** (`y = 3x + 1`)."),
            ],
            "answer": "Yes, collinear on `y = 3x + 1`",
            "check": "`3(1)+1=4`, `3(3)+1=10`, `3(6)+1=19` \u2713.",
        },
        {
            "title": "Horizontal & Vertical Lines Through a Point",
            "problem": "Write the equations of the horizontal line and the vertical line passing through `(-4, 9)`.",
            "steps": [
                ("Horizontal (`y` constant everywhere)", "`y = 9` (gradient `0`)"),
                ("Vertical (`x` constant everywhere)", "`x = -4` (gradient undefined)"),
            ],
            "answer": "Horizontal `y = 9`; Vertical `x = -4`",
            "check": "Their unique intersection is `(-4, 9)` \u2713.",
        },
        {
            "title": "Interpreting a Linear Candle Burn Model",
            "problem": "A candle's height `H` (`cm`) after `t` hours burning is `H = 24 - 1.5t`. Interpret `24` and `-1.5`, and find when the candle burns out.",
            "steps": [
                ("Interpret `c = 24` and `m = -1.5`", "Initial unlit height `= 24 cm`; burns shorter at `1.5 cm/hour`"),
                ("Set `H = 0`", "`24 - 1.5t = 0 \u21d2 1.5t = 24 \u21d2 t = 16` hours"),
            ],
            "answer": "Initial `24 cm`, burn rate `1.5 cm/h`, burns out at `t = 16 h`",
            "check": "Domain of physical validity is `0 \u2264 t \u2264 16` (negative height is unphysical!).",
        },
        {
            "title": "Explicit `n`-th Term & Sequence Membership Test",
            "problem": "Find the explicit `n`-th term `u_n` of `9, 13, 17, 21, \u2026` and determine whether `185` is a term of the sequence.",
            "steps": [
                ("Difference `d = +4`, zeroth term `9 - 4 = 5`", "`u_n = 4n + 5`"),
                ("Set `4n + 5 = 185`", "`4n = 180 \u21d2 n = 45 \u2208 \u2124^+` (`Yes, the 45th term!`)"),
            ],
            "answer": "`u_n = 4n + 5`; Yes, `185 = u_{45}`",
            "check": "`4(1)+5 = 9`, `4(45)+5 = 185` \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Inverting Gradient as `Run / Rise` (`\u0394x / \u0394y`)", "work": "Through `(0, 0)` and `(4, 2)`: `m = 4 / 2 = 2`.", "prompt": "Does `(4, 2)` rise gently or steeply?", "fix": "`m = Rise / Run = \u0394y / \u0394x = 2 / 4 = 1/2`."},
        {"title": "Mixing Point Order Between Numerator & Denominator", "work": "From `(1, 5)` and `(4, 11)`: `m = (11 - 5)/(1 - 4) = -2`.", "prompt": "Does `(1,5) \u2192 (4,11)` rise or fall?", "fix": "Keep `(y_2 - y_1)/(x_2 - x_1)` consistent: `(11 - 5)/(4 - 1) = +2`."},
        {"title": "Reading Gradient Directly Before Isolating `y`!", "work": "In `2y = 6x - 8`, gradient `m = 6`.", "prompt": "Divide by `2` to get `y = mx + c` first!", "fix": "`y = 3x - 4 \u21d2 m = 3` (and `c = -4`)."},
        {"title": "Swapping `x = k` and `y = k`", "work": "`x = 3` is horizontal because the `x`-axis is horizontal!", "prompt": "Plot `(3, 0), (3, 2), (3, -4)` where `x = 3`.", "fix": "Every point with `x = 3` stacks **vertically**; `y = 3` is horizontal!"},
        {"title": "Counting Grid Squares Instead of Axis Scale Units", "work": "`y`-axis goes `0, 10, 20` per square, `x`-axis `0, 1, 2`: counted `2` squares `/ 2` squares `= 1`!", "prompt": "What is `\u0394y / \u0394x` in true units?", "fix": "`\u0394y = 20`, `\u0394x = 2 \u21d2 m = 10`."},
        {"title": "Saying `y = 5 - 2x` Has Gradient `5`", "work": "`5` comes first, so `m = 5` and `c = -2`.", "prompt": "`m` multiplies `x`!", "fix": "`y = -2x + 5 \u21d2 m = -2`, `c = 5`."},
        {"title": "Saying Vertical Lines Have Gradient `0`", "work": "`x = 4` doesn't slant, so `m = 0`.", "prompt": "Compute `\u0394y / 0`.", "fix": "Horizontal `y = 4` has `m = 0`; vertical `x = 4` has **undefined** gradient."},
        {"title": "Extrapolating `H = 24 - 1.5t` to `t = 20` (`H = -6 cm`!)", "work": "After `20` hours, the candle is `-6 cm` tall.", "prompt": "Can a candle have negative height?", "fix": "Restrict real-world domain to `0 \u2264 t \u2264 16` (`H = 0` thereafter)."},
    ],
    "challenge_spotlight": {
        "title": "Area Bounded by a Line and Both Coordinate Axes",
        "problem": "Find the exact area of the right-angled triangle enclosed by the line `3x + 4y = 24`, the `x`-axis, and the `y`-axis.",
        "hint": "Find both axis intercepts first\u2014they give the perpendicular legs of the right triangle at `(0, 0)`!",
        "solution_outline": "`x`-intercept (`y=0`) is `(8, 0)`; `y`-intercept (`x=0`) is `(0, 6)`. Area `= (1/2) \u00d7 8 \u00d7 6 = 24` square units!",
    },
    "applications_title": "Atmospheric Lapse Rates, EV Charging Curves, Tariff Pricing & Hydrology",
    "idu": ("Sciences (Environmental Systems & Physics)", "Modelling altitude temperature/boiling-point lapse rates and calibrating sensor voltage-to-pressure linear curves."),
    "service": "Tracking weekly school electricity meter readings to plot consumption gradients before and after an LED retrofit.",
    "rubrics": default_rubrics(6, "High-Altitude Boiling-Point & EV Fast-Charge Linear Models"),
    "summary": [
        "`y = mx + c` has gradient `m = (y_2 - y_1)/(x_2 - x_1)` and `y`-intercept `(0, c)`.",
        "Horizontal line: `y = k` (`m = 0`); Vertical line: `x = h` (`m` undefined).",
        "Parallel non-vertical lines have **equal gradients** (`m_1 = m_2`).",
        "In context, `m` is the constant **rate of change per unit `x`** and `c` is the **initial value at `x = 0`**.",
    ],
    "glossary": [
        ("Gradient (`m`)", "Ratio `\u0394y / \u0394x = (y_2 - y_1)/(x_2 - x_1)` measuring steepness and direction."),
        ("`y`-intercept (`c`)", "Vertical axis crossing `(0, c)` where `x = 0`."),
        ("`x`-intercept", "Horizontal axis crossing `(a, 0)` where `y = 0` (`a = -c/m`)."),
        ("Parallel lines", "Coplanar lines that never intersect; non-vertical parallel lines satisfy `m_1 = m_2`."),
        ("Collinear points", "Points lying on a single straight line (equal pairwise gradients)."),
        ("Linear model", "Representation `y = mx + c` of a process changing at constant rate `m` from start `c`."),
    ],
    "reflections": [
        "How does `y = mx + c` unify Chapter 3's direct proportion (`c = 0`) and MYP 1 Chapter 7's arithmetic sequences (`u_n = dn + c`)?",
        "Why is plotting a 3rd check point the best habit in coordinate graphing?",
        "Where do real processes stop being linear (requiring restricted domains like `0 \u2264 t \u2264 30`)?",
        "How do parallel lines on a coordinate grid connect to parallel-line angle proofs and compass bearings in Chapter 8?",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
