"""MYP Mathematics 2 — Chapter 11: Geometric Transformations: Translations, Reflections, Rotations and Enlargements."""
import diagrams as D
from qgen_myp2 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 11,
    "branch": "Geometry and Trigonometry",
    "unit_title": "Motion, Symmetry, Congruence & Scaling",
    "title": "Geometric Transformations: Translations, Reflections, Rotations and Enlargements",
    "kicker": "GEOMETRY  \u00b7  VECTORS, MIRRORS, ROTATIONS & ENLARGEMENTS",
    "key_concept": "Relationships",
    "related_concepts": "Change, Space, Equivalence",
    "global_context": "Personal and cultural expression",
    "exploration": "products, systems and institutions",
    "soi": "Coordinate transformations classify geometric change across space, distinguishing congruent equivalence from proportional scaling in graphic design systems.",
    "factual": "How are translations, reflections, rotations, positive enlargements, and combined transformations executed on the coordinate plane?",
    "conceptual": "Why do rigid motions preserve full length-and-angle equivalence whereas enlargements change lengths by `k` and spatial areas by `k^2`?",
    "debatable": "Does algorithmic symmetry in modern logo and product design enhance human creativity or make visual culture overly uniform?",
    "concept_link": "Tracking vertex coordinates clarifies **relationships** of spatial **change**, separating isometric **equivalence** from similarity scaling across **space**.",
    "gc_link": "Through **Personal and cultural expression** (*products, systems and institutions*), vector icons, cultural motifs, and animation engines rely on transformation rules.",
    "criteria": "A, B, C, D",
    "atl_focus": "Communication (full transformation specification) & Creative-thinking (composite friezes)",
    "intro": (
        "Every computer-graphics animation, architectural frieze, and crystallographic lattice is built from four "
        "fundamental planar **transformations**: three rigid **isometries** (**translation** by column vector, "
        "**reflection** in any mirror line, **rotation** about a centre) that produce **congruent** images, and "
        "**enlargement** from a centre by scale factor `k > 0` that produces **similar** images."
    ),
    "objectives": [
        "Perform and describe **translations** using column vectors `(dx, dy)`.",
        "Perform and describe **reflections** across `x = a`, `y = b`, `y = x`, and `y = -x`.",
        "Perform and describe **rotations** (`90\u00b0` clockwise/anticlockwise, `180\u00b0`) about `(0, 0)` or any centre `(a, b)`.",
        "Perform and describe positive-factor **enlargements** (`k > 0`, including `0 < k < 1` reductions) from a centre `C` and apply `A' = k^2 A`.",
    ],
    "prior": "MYP 1 Chapter 11 (Coordinate quadrants & axis reflections) and MYP 2 Chapter 2 (`k^2` area scaling)",
    "warmup_diag": lambda c, x, y, w, h: D.coord_grid(c, x, y, w, h, xlim=(-5, 5), ylim=(-4, 4), polygon_pts=[(-4, 1), (-2, 1), (-3, 3)], poly2_pts=[(1, -2), (3, -2), (2, 0)]),
    "warmup_diag_h": 68,
    "explore": {
        "title": "What Stays Invariant and What Changes Under the Four Transformations?",
        "intro": "Label the vertices of an asymmetric 'L'-tromino `A \u2192 B \u2192 C` clockwise, then translate, reflect, rotate, and enlarge (`k = 2`) it.",
        "steps": [
            "Check edge lengths, interior angles, and area under translation, reflection, and rotation: which one reverses clockwise `A \u2192 B \u2192 C` into **anticlockwise** `A' \u2192 B' \u2192 C'`?",
            "Under enlargement `k = 2` from `C(0, 0)`, do interior angles double or stay **completely invariant**?",
            "List the exact pieces of information needed so a classmate can uniquely identify each of the four transformations.",
        ],
        "conjecture": "Translations, rotations, and reflections preserve lengths, angles, and areas (**congruence**; reflections reverse orientation), whereas enlargements preserve angles (**similarity**) while multiplying lengths by `k` and areas by `k^2`.",
    },
    "sections": [
        {
            "num": "11.1",
            "title": "Translations by Column Vectors `(dx, dy)`",
            "Badge": "CRITERION A, C  \u2666  CHANGE  \u2666  VECTORS",
            "paragraphs": [
                "A **translation** slides every vertex of an object by the exact same displacement without turning or flipping: `(x, y) \u2192 (x + dx, y + dy)`, written as a column vector `(dx, dy)` (`dx > 0` right, `dx < 0` left; `dy > 0` up, `dy < 0` down).",
                "Notice: never confuse a **point** `(3, -2)` (horizontal list with comma) with a **displacement vector** (vertical column `3` over `-2`)!",
            ],
            "key_terms": [
                ("Isometry", "Distance-preserving transformation (translation, reflection, rotation) yielding a congruent image."),
                ("Column vector", "Directed displacement `(dx, dy)` sliding every point `dx` horizontally and `dy` vertically."),
            ],
        },
        {
            "num": "11.2",
            "title": "Reflections Across `x = a`, `y = b`, `y = x` and `y = -x`",
            "Badge": "CRITERION A, C  \u2666  SPACE  \u2666  SYMMETRY",
            "paragraphs": [
                "Every mirror line `m` is the **perpendicular bisector** of every segment `PP'`! Coordinate shortcuts from `(0, 0)`: across **`y = x`**, `(x, y) \u2192 (y, x)`; across **`y = -x`**, `(x, y) \u2192 (-y, -x)`; across vertical **`x = a`**, `(x, y) \u2192 (2a - x, y)`; across horizontal **`y = b`**, `(x, y) \u2192 (x, 2b - y)`.",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.coord_grid(c, x, y, w, h, xlim=(-5, 5), ylim=(-5, 5), polygon_pts=[(1, 3), (2, 4), (4, 2)], poly2_pts=[(3, 1), (4, 2), (2, 4)], mirror_axis="yx"),
                "h": 68,
                "cap": "Reflection across diagonal mirror y = x swaps coordinates (x, y) \u2192 (y, x).",
            },
        },
        {
            "num": "11.3",
            "title": "Rotations About the Origin & Arbitrary Centres `(a, b)`",
            "Badge": "CRITERION A, C  \u2666  SPACE  \u2666  ORIENTATION",
            "paragraphs": [
                "Describing a **rotation** requires **three** facts: (1) the word *Rotation*; (2) the **angle and direction** (`90\u00b0` clockwise, `90\u00b0` anticlockwise, or `180\u00b0` [direction unneeded for `180\u00b0`!]); (3) the **centre of rotation** `(a, b)`.",
                "About `(0, 0)`: `90\u00b0` **anticlockwise** `(x, y) \u2192 (-y, x)`; `90\u00b0` **clockwise** `(x, y) \u2192 (y, -x)`; `180\u00b0` `(x, y) \u2192 (-x, -y)`. About any centre `C(a, b)`, apply those rules to the relative step `(x - a, y - b)` and add `(a, b)` back!",
            ],
        },
        {
            "num": "11.4",
            "title": "Positive Enlargements (`k > 0`), Centre Rays & Combined Transformations",
            "Badge": "CRITERION A, D  \u2666  SIMILARITY  \u2666  SCALING",
            "paragraphs": [
                "An **enlargement** of scale factor `k > 0` from **centre `C`** multiplies every vector `CP` from `C` to vertex `P` by `k`: `CP' = k \u00b7 CP` (`P' = C + k(P - C)`). When `0 < k < 1` (e.g. `k = 1/2`), the mathematical name is *still* 'enlargement of scale factor `1/2`', even though the image shrinks! Connecting corresponding vertices `P'P`, `Q'Q` with straight lines intersects at the unique **centre of enlargement `C`**.",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Describing a Single Reflection Fully",
            "problem": "Triangle `A(1, 2), B(4, 2), C(4, 5)` maps onto `A'(-2, -1), B'(-2, -4), C'(-5, -4)`. Describe the single transformation.",
            "steps": [
                ("Compare `(x, y)` with `(x', y')`", "`(1, 2) \u2192 (-2, -1)`, `(4, 2) \u2192 (-2, -4)`, `(4, 5) \u2192 (-5, -4)`"),
                ("Identify rule `(x, y) \u2192 (-y, -x)` + flipped orientation", "**Reflection in the line `y = -x`**"),
            ],
            "answer": "Reflection across the line `y = -x`",
            "check": "Midpoint of `A(1,2)` and `A'(-2,-1)` is `(-0.5, 0.5)`, which lies on `y = -x` \u2713.",
        },
        {
            "title": "Rotation About a Non-Origin Centre `C(a, b)`",
            "problem": "Rotate `P(5, 4)` by `90\u00b0` clockwise about centre `C(2, 3)`.",
            "steps": [
                ("Relative vector from `C(2, 3)` to `P(5, 4)`", "`(5 - 2, 4 - 3) = (3, 1)` (`3` right, `1` up)"),
                ("Rotate `(3, 1)` by `90\u00b0` clockwise `(dx, dy) \u2192 (dy, -dx)`", "`(1, -3)` (`1` right, `3` down)"),
                ("Add back to `C(2, 3)`", "`(2 + 1, 3 - 3) = (3, 0)`"),
            ],
            "answer": "`P'(3, 0)`",
            "check": "Distances `CP^2 = 3^2+1^2 = 10` and `CP'^2 = 1^2+(-3)^2 = 10`, perpendicular gradients `(1/3)(-3/1) = -1` \u2713!",
        },
        {
            "title": "Enlargement From a Centre `C` (`k > 1` and `0 < k < 1`)",
            "problem": "Enlarge `\u25b3ABC` with `A(2, 1), B(4, 1), C(2, 4)` by scale factor `k = 3` from centre `E(1, 1)`.",
            "steps": [
                ("Scale vectors from `E(1, 1)` by `3`", "`EA = (1, 0) \u2192 (3, 0) \u21d2 A'(4, 1)`"),
                ("Repeat for `B` and `C`", "`EB = (3, 0) \u2192 (9, 0) \u21d2 B'(10, 1)`; `EC = (1, 3) \u2192 (3, 9) \u21d2 C'(4, 10)`"),
            ],
            "answer": "`A'(4, 1), B'(10, 1), C'(4, 10)`",
            "check": "Original area `= 3`, image area `= (1/2)(6)(9) = 27 = 3^2 \u00d7 3` \u2713.",
        },
        {
            "title": "Finding the Centre & Scale Factor of an Enlargement",
            "problem": "Segment `AB` (`A(3, 2), B(5, 2)`) is enlarged to `A'(5, 4), B'(9, 4)`. Find the scale factor `k` and centre `C`.",
            "steps": [
                ("Ratio of corresponding lengths", "`A'B' / AB = 4 / 2 = 2 \u21d2 k = 2`"),
                ("Ray intersection (`C + 2(A - C) = A' \u21d2 C = 2A - A'`)", "`C = (2(3) - 5, 2(2) - 4) = (1, 0)`"),
            ],
            "answer": "Enlargement, scale factor `k = 2`, centre `(1, 0)`",
            "check": "From `(1,0)`: `A` is `(2,2) \u2192 \u00d72 = (4,4) \u2192 (5,4)` \u2713; `B` is `(4,2) \u2192 \u00d72 = (8,4) \u2192 (9,4)` \u2713.",
        },
        {
            "title": "Fractional Enlargement & Area Ratio",
            "problem": "Polygon `P` has area `48 cm^2`. It is enlarged by scale factor `k = 1/4` about `(-2, 3)`. Find the area of image `P'`.",
            "steps": [
                ("Multiply area by `k^2`", "`A' = (1/4)^2 \u00d7 48 = (1/16) \u00d7 48 = 3 cm^2`"),
            ],
            "answer": "`3 cm^2`",
            "check": "Note that the choice of centre `(-2, 3)` moves position, never area \u2713.",
        },
        {
            "title": "Single Transformation Equivalent to Two Reflections",
            "problem": "Shape `S` is reflected in `x = 1` and then reflected in `x = 5`. Describe the single transformation mapping `S` directly to `S''`.",
            "steps": [
                ("Track general point `(x, y)`", "In `x = 1`: `(2 - x, y)`; then in `x = 5`: `(10 - (2 - x), y) = (x + 8, y)`"),
                ("Interpret", "**Translation by column vector `(8, 0)`** (`2 \u00d7 4`, twice the distance between parallel mirrors!)"),
            ],
            "answer": "Translation by vector `(8, 0)`",
            "check": "Two reflections restore original orientation (`congruent` slide) \u2713.",
        },
    ],
    "mispractices": [
        {"title": "Giving Incomplete Transformation Descriptions!", "work": "Wrote 'It rotated `90\u00b0` clockwise' (missing **centre**!).", "prompt": "List the mandatory checklist for all 4 transformations.", "fix": "Translation (`vector`); Reflection (`mirror equation`); Rotation (`angle + sense + centre`); Enlargement (`k + centre`)."},
        {"title": "Enlarging From `(0, 0)` When Centre Is `(2, 1)`!", "work": "Multiplied coordinates of `A(4, 3)` by `2` to get `(8, 6)` when centre was `(2, 1)`.", "prompt": "Scale the **step from `(2, 1)`**, not from `(0, 0)`!", "fix": "`(2,1) + 2(2, 2) = (6, 5)`."},
        {"title": "Calculating Translation Vector Tail-to-Head From Nearest Edges!", "work": "Measured gap from right side of `A` to left side of `A'` instead of `A` to `A'`.", "prompt": "Match **corresponding vertices** `P \u2192 P'`!", "fix": "Always subtract `x' - x` and `y' - y` of the **same** vertex."},
        {"title": "Confusing Reflection in `x = 2` vs `y = 2`", "work": "Reflected vertically across a horizontal line for `x = 2`.", "prompt": "Recall Chapter 6: `x = 2` is **vertical**!", "fix": "`x = 2` flips left-right; `y = 2` flips up-down."},
        {"title": "Writing `k = 2` When Moving From Large Object `P` to Small Image `P'`!", "work": "`P` has side `6`, image `P'` has side `3 \u21d2 k = 2`.", "prompt": "`k = Image / Object`!", "fix": "`k = 3 / 6 = 1/2` (`0.5`)."},
        {"title": "Saying Two Combined Transformations When Exam Asks for ONE Single Transformation", "work": "'Translate by `(4,0)` and reflect in `x`-axis'.", "prompt": "Read **'single transformation'** carefully!", "fix": "Name **one** transformation (`100%` mark loss if two are chained when 'single' is specified!)."},
        {"title": "Multiplying Area by `k` Instead of `k^2`", "work": "Enlargement `k = 3`, area `5 \u21d2 15`.", "prompt": "Area scales in two perpendicular directions!", "fix": "`3^2 \u00d7 5 = 45`."},
        {"title": "Swapping Clockwise `(y, -x)` and Anticlockwise `(-y, x)`", "work": "Rotated `(3, 1)` `90\u00b0` clockwise to `(-1, 3)`.", "prompt": "Plot `(3, 1)` in Quadrant I: clockwise swings down into Quadrant IV (`+x, -y`)!", "fix": "Quick sketch check prevents sign-swap memorisation errors (`(1, -3)`)."},
    ],
    "challenge_spotlight": {
        "title": "Fixed (Invariant) Points of Transformations",
        "problem": "Which points in the plane stay **completely unmoved** (`P' = P`) under: (a) translation by `(3, -1)`, (b) reflection in `y = x`, (c) rotation `90\u00b0` about `(2, -4)`, and (d) enlargement `k = 3` about `(5, 1)`?",
        "hint": "Set image equal to original in each case!",
        "solution_outline": "(a) **No invariant points** (`\u2205`); (b) **Every point on the mirror line `y = x`**; (c) **Only the centre `(2, -4)`**; (d) **Only the centre `(5, 1)`**!",
    },
    "applications_title": "2D Game Engines, Cultural Textile Friezes, Crystallography & Optical Projection",
    "idu": ("Arts & Design (Digital Media)", "Coding SVG coordinate transformation scripts to generate West African Adinkra and Islamic geometric wallpaper groups."),
    "service": "Running an interactive geometry-art mural workshop with primary-school classes.",
    "rubrics": default_rubrics(10, "Cultural Frieze Script & Solar Concentrator Enlargement"),
    "summary": [
        "**Translation** by `(dx, dy)`: `(x + dx, y + dy)`, congruent, preserves orientation.",
        "**Reflection** in mirror `L`: congruent, **reverses** cyclic vertex orientation (`y=x \u2192 (y,x)`).",
        "**Rotation** (`\u03b8`, direction, centre `C`): congruent, preserves orientation.",
        "**Enlargement** (`k > 0`, centre `C`): similar, `P' = C + k(P - C)`, lengths `\u00d7 k`, areas `\u00d7 k^2`.",
    ],
    "glossary": [
        ("Transformation", "Rule mapping every object point `P` in the plane to a unique image point `P'`."),
        ("Congruent", "Identical in shape and size (`isometric` image under translation, reflection, or rotation)."),
        ("Similar", "Identical angles and proportional corresponding side lengths (`enlargement` image)."),
        ("Centre of enlargement", "Unique invariant point where all rays through `P` and `P'` concur."),
        ("Invariant point", "Point mapped onto itself (`P' = P`) by a transformation."),
    ],
    "reflections": [
        "Why does checking clockwise vs anticlockwise vertex order (`A \u2192 B \u2192 C`) immediately distinguish a reflection from a rotation?",
        "How did vector steps from `C(a, b)` unify non-origin rotations and non-origin enlargements?",
        "Why do mathematicians still call `k = 0.5` an 'enlargement'?",
        "How do summary quantiles (`Q_1, median, Q_3`) compress large continuous datasets in Chapter 12?",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
