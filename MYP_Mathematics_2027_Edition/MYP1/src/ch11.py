"""MYP Mathematics 1 — Chapter 11: Coordinates, Compass Location, Scale Diagrams and Transformations."""
import diagrams as D
from qgen_myp1 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 11,
    "branch": "Geometry and Trigonometry",
    "unit_title": "Spatial Location, 4-Quadrant Coordinates, Scales & Isometries",
    "title": "Coordinates, Compass Location, Scale Diagrams and Transformations",
    "kicker": "GEOMETRY & TRIG  \u00b7  YEAR 1  \u00b7  LOCATION, SCALES & TRANSFORMATIONS",
    "key_concept": "Form",
    "related_concepts": "Space, Representation, Equivalence",
    "global_context": "Orientation in space and time",
    "exploration": "peoples, boundaries, exchange and interaction",
    "soi": "Coordinate representations and rigid transformations preserve congruent form across space, helping communities map boundaries and navigate exchanges.",
    "factual": "How do four-quadrant coordinates, compass directions, map scales, translations, reflections, and rotations describe position and motion in space?",
    "conceptual": "Why do translations, reflections, and rotations keep side lengths and angles equivalent even when a shape's orientation changes?",
    "debatable": "Does satellite navigation make paper map representations and compass skills obsolete, or vital when technology fails?",
    "concept_link": "Ordered pairs and vectors give precise **representations** of **space**, showing how rigid transformations preserve geometric **form** and **equivalence**.",
    "gc_link": "Exploring **Orientation in space and time** (*peoples, boundaries, exchange and interaction*), scale maps and bearings connect towns, ports, and shared borders.",
    "criteria": "A, B, C, D",
    "atl_focus": "Communication (precise transformation descriptions) & Thinking (coordinate sign invariants)",
    "intro": (
        "How does a maritime rescue chart pinpoint a reef, or a West African Kente weaver repeat a geometric motif "
        "across cloth without distorting a single angle? This chapter unites **grid references and `8`-point compass "
        "directions**, **Descartes' `4`-quadrant coordinate plane and midpoints**, **scale diagrams (`1 cm : k m`)**, "
        "and the three congruent **isometric transformations**: **translations**, **reflections**, and **rotations**."
    ),
    "objectives": [
        "Locate positions using **alphanumeric grid references**, **`8`-point compass directions** (`N, NE, E, SE, S, SW, W, NW`), and **map scales**.",
        "Plot and read ordered pairs `(x, y)` in **all four quadrants** and find **horizontal/vertical lengths and midpoints**.",
        "Identify **lines of reflection symmetry** and **order of rotational symmetry (`\u2265 1`)** of 2D polygons.",
        "Perform and describe **translations** (`(x + a, y + b)`), **reflections** (across `x`-axis, `y`-axis, `x = k`, `y = k`), and **rotations** (`90\u00b0` cw/acw and `180\u00b0` about a centre).",
    ],
    "prior": "MYP 1 Chapters 2, 6 & 9 (Negative number lines, introductory ratios & quarter/half turns `90\u00b0, 180\u00b0`)",
    "warmup_diag": lambda c, x, y, w, h: D.coord_grid(c, x, y, w, h, xlim=(-4, 4), ylim=(-3, 3), points=[(-3, 2, "P(-3,2)"), (3, 2, "Q(3,2)"), (2, -2, "R(2,-2)")], mirror_axis="y"),
    "warmup_diag_h": 60,
    "explore": {
        "title": "What Changes—and What Stays Invariant—When You Flip or Turn a Triangle?",
        "intro": "Plot `\u25b3ABC` with `A(1, 1), B(4, 1), C(1, 3)` in Quadrant I (`area = 3` square units).",
        "steps": [
            "**Translate** every vertex `5` units left and `2` units down: `A'(-4, -1), B'(-1, -1), C'(-4, 1)`.",
            "**Reflect** `\u25b3ABC` across the `y`-axis: `A''(-1, 1), B''(-4, 1), C''(-1, 3)` (`notice sense reverses!`).",
            "**Rotate** `\u25b3ABC` by `180\u00b0` about `(0, 0)`: `A'''(-1, -1), B'''(-4, -1), C'''(-1, -3)`.",
        ],
        "conjecture": "Translations, reflections, and rotations are **isometries**: every side length, angle, and area stays `100%` unchanged (**congruent image**!), while only reflections reverse clockwise/anticlockwise vertex orientation!",
    },
    "sections": [
        {
            "num": "11.1",
            "title": "Grid References, `8`-Point Compass Directions & Scale Maps",
            "Badge": "CRITERION A, D  \u2666  SPACE  \u2666  NAVIGATION & SCALES",
            "paragraphs": [
                "\u2022 **`8`-Point Compass:** cardinal directions `N (000\u00b0), E (090\u00b0), S (180\u00b0), W (270\u00b0)` bisect at `45\u00b0` into intercardinals **`NE (045\u00b0), SE (135\u00b0), SW (225\u00b0), NW (315\u00b0)`**. Note that opposite directions swap `N\u2194S` and `E\u2194W` (`if B is NE of A, then A is SW of B`!).\n"
                "\u2022 **Scale Diagrams:** if a map scale is `1 cm represents 250 m` (`1 : 25,000`), multiply map `cm` by `250` for real metres, and divide real metres by `250` for map `cm`!",
            ],
        },
        {
            "num": "11.2",
            "title": "The Four-Quadrant Cartesian Plane, Midpoints & Symmetry",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  COORDINATES",
            "paragraphs": [
                "An ordered pair **`(x, y)`** moves horizontally `x` first (*along the corridor*), then vertically `y` (*up/down the stairs*) from origin `(0, 0)`, partitioning the plane into **QI `(+,+)`, QII `(-,+)`, QIII `(-,-)`, QIV `(+,-)`**. The **midpoint** of `(x_1, y_1)` and `(x_2, y_2)` averages each coordinate: **`M = ((x_1 + x_2)/2, (y_1 + y_2)/2)`**.\n"
                "A polygon's **rotational symmetry order `k \u2265 1`** counts how many times it matches its outline in one `360\u00b0` spin (`a rectangle has 2 lines of symmetry & order 2; a parallelogram has 0 lines & order 2; a regular n-gon has n lines & order n`).",
            ],
        },
        {
            "num": "11.3",
            "title": "Translations & Reflections Across Axes and `x = k, y = k`",
            "Badge": "CRITERION A, C  \u2666  SPACE  \u2666  SLIDES & MIRRORS",
            "paragraphs": [
                "\u2022 **Translation `(a` right/left, `b` up/down`)`:** slides every point identically via **`(x, y) \u2192 (x + a, y + b)`** (`+a` right, `-a` left; `+b` up, `-b` down).\n"
                "\u2022 **Reflection in a Mirror Line:** every image point `P'` lies the **same perpendicular distance** on the opposite side of the mirror! Specifically: in the **`x`-axis**: `(x, y) \u2192 (x, -y)`; in the **`y`-axis**: `(x, y) \u2192 (-x, y)`; in vertical line **`x = k`**: `(x, y) \u2192 (2k - x, y)`!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.coord_grid(c, x, y, w, h, xlim=(-5, 5), ylim=(-4, 4), polygon_pts=[(1, 1), (4, 1), (1, 3)], poly2_pts=[(-1, 1), (-4, 1), (-1, 3)], mirror_axis="y"),
                "h": 62,
                "cap": "Reflecting triangle ABC across the y-axis maps (x, y) \u2192 (-x, y) while preserving congruence.",
            },
        },
        {
            "num": "11.4",
            "title": "Rotations (`90\u00b0` Clockwise/Anticlockwise & `180\u00b0`) About a Centre",
            "Badge": "CRITERION A, B, C  \u2666  SPACE  \u2666  TURNS",
            "paragraphs": [
                "A full description of a **rotation** ALWAYS requires **three facts**: (1) **angle** (`90\u00b0` or `180\u00b0`), (2) **direction** (`clockwise` or `anticlockwise`—not needed for `180\u00b0`!), and (3) **centre of rotation `(a, b)`**!\n"
                "About the origin **`(0, 0)`**:\n"
                "\u2022 **`90\u00b0` clockwise:** `(x, y) \u2192 (y, -x)`  |  **`90\u00b0` anticlockwise:** `(x, y) \u2192 (-y, x)`  |  **`180\u00b0` half-turn:** `(x, y) \u2192 (-x, -y)`!",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Compass Return Direction & Map Scale Conversion",
            "problem": "Lighthouse `L` lies `NW` of Harbour `H` and measures `6.4 cm` away on a chart of scale `1 cm : 500 m`. State the compass direction of `H` from `L` and the real distance in `km`.",
            "steps": [
                ("Opposite of `NW` (`swap N\u2194S, W\u2194E`)", "`SE` (`South-East`)"),
                ("Scale `6.4 \u00d7 500 m`", "`3,200 m = 3.2 km`"),
            ],
            "answer": "`SE`; `3.2 km`",
            "check": "`3.2 km = 3,200 m = 6.4 \u00d7 500 m` \u2713.",
        },
        {
            "title": "Missing Rectangle Vertex & Midpoint in Four Quadrants",
            "problem": "Three vertices of axis-aligned rectangle `ABCD` are `A(-3, 4), B(5, 4), C(5, -2)`. Find `D` and the centre `M` of the rectangle.",
            "steps": [
                ("Match `x` of `A` and `y` of `C`", "`D = (-3, -2)` (`Quadrant III`)"),
                ("Midpoint of diagonal `AC`", "`M = ((-3 + 5)/2, (4 + (-2))/2) = (1, 1)`"),
            ],
            "answer": "`D(-3, -2)`, centre `M(1, 1)`",
            "check": "Width `5 - (-3) = 8`, height `4 - (-2) = 6` \u2713.",
        },
        {
            "title": "Translating a Triangle & Finding the Reverse Translation",
            "problem": "Triangle `P(2, -1), Q(5, -1), R(2, 3)` is translated `6` units left and `4` units up to `P'Q'R'`. Find `P', Q', R'` and state the translation mapping `P'Q'R'` back to `PQR`.",
            "steps": [
                ("Apply `(x - 6, y + 4)`", "`P'(-4, 3), Q'(-1, 3), R'(-4, 7)`"),
                ("Reverse signs", "`6` units right and `4` units down (`(x + 6, y - 4)`)"),
            ],
            "answer": "`P'(-4, 3), Q'(-1, 3), R'(-4, 7)`; reverse: `6` right, `4` down",
            "check": "`(-4 + 6, 3 - 4) = (2, -1) = P` \u2713!",
        },
        {
            "title": "Reflecting Across Vertical Mirror Line `x = 1`",
            "problem": "Reflect `A(4, 2)` and `B(-3, -1)` across the vertical mirror line `x = 1`.",
            "steps": [
                ("Horizontal distance to `x = 1` (`y` unchanged!)", "`A` is `3` right of `x=1 \u2192 3` left of `x=1`: `A'(-2, 2)`"),
                ("For `B(-3, -1)` (`4` left of `x = 1`)", "`4` right of `x = 1`: `B'(5, -1)` (`check 2(1) - (-3) = 5`)"),
            ],
            "answer": "`A'(-2, 2)` and `B'(5, -1)`",
            "check": "Midpoint of `AA'` is `(1, 2)` which lies on `x = 1` \u2713!",
        },
        {
            "title": "Rotating `90\u00b0` Clockwise & `180\u00b0` About the Origin",
            "problem": "Find the image of `T(-2, 5)` under: (a) a `90\u00b0` clockwise rotation about `(0, 0)`; (b) a `180\u00b0` rotation about `(0, 0)`.",
            "steps": [
                ("Part (a) `(x, y) \u2192 (y, -x)`", "`(-2, 5) \u2192 (5, 2)` (`QII \u2192 QI`!)"),
                ("Part (b) `(x, y) \u2192 (-x, -y)`", "`(-2, 5) \u2192 (2, -5)` (`QII \u2192 QIV`!)"),
            ],
            "answer": "(a) `(5, 2)`; (b) `(2, -5)`",
            "check": "`L`-shape `2` left, `5` up rotates `90\u00b0` cw to `2` up, `5` right `= (5, 2)` \u2713!",
        },
        {
            "title": "Line vs Rotational Symmetry of Quadrilaterals",
            "problem": "Compare the number of lines of reflection symmetry and order of rotational symmetry of a **rhombus** (non-square) and a **parallelogram** (non-rhombus, non-rectangle).",
            "steps": [
                ("Rhombus (`4` equal sides, diagonals bisect angles at `90\u00b0`)", "`2` lines of symmetry (diagonals), rotational order `2`"),
                ("General parallelogram", "`0` lines of symmetry, rotational order `2` (`180\u00b0` half-turn matches!)"),
            ],
            "answer": "Rhombus: `2` lines, order `2`; Parallelogram: `0` lines, order `2`",
            "check": "Folding a slanted parallelogram along a diagonal misses—test with paper!",
        },
    ],
    "mispractices": [
        {"title": "Plotting `(x, y)` Vertically First (`(3, -2)` at `(-2, 3)`)!", "work": "Went `3` up and `2` left.", "prompt": "`x` is always **horizontal**, `y` is always **vertical**!", "fix": "Move `3` right along `x`, then `2` down along `y`."},
        {"title": "Saying Rotational Symmetry Order Is `0`!", "work": "Scalene triangle has rotational symmetry `0`.", "prompt": "Every shape matches itself after a full `360\u00b0` turn!", "fix": "Minimum rotational symmetry order is **`1`**, never `0`."},
        {"title": "Claiming a General Parallelogram Has `2` Mirror Lines!", "work": "Drew diagonals as lines of symmetry.", "prompt": "Fold a `4 cm \u00d7 8 cm` slanted parallelogram along its diagonal—corners miss!", "fix": "A general parallelogram has **`0` lines** of symmetry (order `2` rotation)."},
        {"title": "Confusing Mirror Line `x = 2` With Horizontal Line `y = 2`!", "work": "Drew `x = 2` parallel to the `x`-axis.", "prompt": "Every point on `x = 2` has `x`-coordinate `2`: `(2,0), (2,3), (2,-4)`!", "fix": "`x = k` is **vertical**; `y = k` is **horizontal**."},
        {"title": "Flipping the WRONG Sign When Reflecting in the `x`-Axis!", "work": "`(4, 3)` across `x`-axis `\u2192 (-4, 3)`.", "prompt": "Stepping across the horizontal `x`-axis changes height `y`, not `x`!", "fix": "Across `x`-axis: `(4, -3)`; across `y`-axis: `(-4, 3)`."},
        {"title": "Translating Vertex-to-Corresponding-Vertex vs Closest Corner!", "work": "Measured shift from right corner of `A` to left corner of `A'`.", "prompt": "You must track the **same corresponding vertex** (`P \u2192 P'`)!", "fix": "Compute `(x_{P'} - x_P, y_{P'} - y_P)`."},
        {"title": "Describing a Rotation Without Naming Its Centre `(a, b)`!", "work": "Wrote only 'Rotation `90\u00b0` clockwise'.", "prompt": "Different centres swing the shape to completely different locations!", "fix": "Always state **angle, direction, AND centre**."},
        {"title": "Subtracting Coordinates Instead of Averaging for Midpoint!", "work": "Midpoint of `(-2, 4)` and `(6, 8)` is `(8, 4)`.", "prompt": "`(x_2 - x_1)` is length, not midpoint!", "fix": "Average: `((-2+6)/2, (4+8)/2) = (2, 6)`."},
    ],
    "challenge_spotlight": {
        "title": "Double Reflection Surprise: Two Parallel Mirrors Equal a Translation!",
        "problem": "Reflect point `P(1, 3)` across vertical line `x = 2` to get `P'`, then reflect `P'` across vertical line `x = 5` to get `P''`. What SINGLE transformation maps `P` directly to `P''`, and how is its distance related to the gap `5 - 2 = 3` between the mirrors?",
        "hint": "`P(1, 3) \u2192 P'(3, 3) \u2192 P''(7, 3)`!",
        "solution_outline": "A **translation of `6` units right** (`2 \u00d7 3`)! Reflecting twice restores original orientation and shifts every point by **twice the distance between the parallel mirrors**!",
    },
    "applications_title": "Maritime & Aviation Navigation, Kente & Islamic Frieze Patterns, Video-Game Sprites & Robotics",
    "idu": ("Arts & Digital Design", "Generating repeating cultural textile borders and 2D game-sprite animations using coordinate translations, reflections, and rotations."),
    "service": "Creating an accessible scale-and-compass campus orientation map for new MYP 1 families and visitors.",
    "rubrics": default_rubrics(11, "Campus Scale Map & Cultural Frieze Transformation Design"),
    "summary": [
        "Opposite compass directions swap `N\u2194S` and `E\u2194W`; midpoint `M = ((x_1+x_2)/2, (y_1+y_2)/2)`.",
        "Translation: `(x + a, y + b)`; Reflections: `x`-axis `(x, -y)`, `y`-axis `(-x, y)`, `x = k \u2192 (2k - x, y)`.",
        "Rotations about `(0, 0)`: `90\u00b0` cw `(y, -x)`, `90\u00b0` acw `(-y, x)`, `180\u00b0` `(-x, -y)`; all isometries preserve congruence.",
    ],
    "glossary": [
        ("Isometry", "Transformation preserving all distances, angles, and area (translation, reflection, rotation)."),
        ("Congruent", "Identical in size and shape."),
        ("Translation", "Sliding every point the same distance in the same direction."),
        ("Rotational symmetry order", "Number of times (`\u2265 1`) a figure matches itself during one `360\u00b0` turn."),
    ],
    "reflections": [
        "Conceptual: Why do TWO reflections restore clockwise vertex order while ONE reflection reverses it?",
        "Debatable: Do GPS satellites make paper compass-and-scale reading obsolete, or essential for safety when batteries fail?",
        "Look Ahead: In MYP 2 Chapter 11 we add **enlargements** (`scale factor k`) and `y = \u00b1x` diagonal reflections!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
