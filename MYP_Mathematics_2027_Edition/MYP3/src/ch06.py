"""MYP Mathematics 3 — Chapter 06: Coordinate Geometry: Distance, Midpoint, Perpendicular Lines and Locus."""
import diagrams as D
from qgen_myp3 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 6,
    "branch": "Algebra",
    "unit_title": "Analytic Geometry, Orthogonality & Equidistant Loci",
    "title": "Coordinate Geometry: Distance, Midpoint, Perpendicular Lines and Locus",
    "kicker": "GEOMETRY  \u00b7  DISTANCE, MIDPOINT, m1\u00b7m2 = -1 & LOCUS",
    "key_concept": "Relationships",
    "related_concepts": "Space, Equivalence, Representation",
    "global_context": "Orientation in space and time",
    "exploration": "peoples, boundaries, exchange and interaction",
    "soi": "Coordinate representations translate spatial distances, midpoints, and perpendicular boundaries into equivalent linear relationships.",
    "factual": "How are midpoint, distance, gradient, parallel and perpendicular line equations, and equidistant perpendicular bisectors found analytically?",
    "conceptual": "Why does rotating a gradient triangle through `90°` prove that perpendicular non-vertical lines always satisfy `m_1 m_2 = -1`?",
    "debatable": "Should regional service boundaries and emergency zones be drawn strictly along mathematical perpendicular bisectors or follow human geography?",
    "concept_link": "Analytic geometry bridges **space** and algebraic **representation**, turning geometric loci into **equivalent** gradient-intercept **relationships**.",
    "gc_link": "Linked to **Orientation in space and time** (*peoples, boundaries, exchange and interaction*), Voronoi-style equidistant boundaries allocate clinics, towers, and borders.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (bridging Euclidean locus & analytic equations) & Communication (exact surd distances)",
    "intro": (
        "Ren\u00e9 Descartes unified algebra and geometry by placing shapes onto a coordinate grid. Building on "
        "MYP 2 Chapter 7's `y = mx + c` and parallel lines (`m_1 = m_2`), Chapter 6 derives the **exact Euclidean "
        "distance formula**, proves the **perpendicular gradient law (`m_1 m_2 = -1`)**, finds equations of "
        "**perpendicular bisectors**, and connects them directly to classical ruler-and-compass **geometric loci**."
    ),
    "objectives": [
        "Compute exact surd and decimal distances `d = \u221a((x_2-x_1)^2 + (y_2-y_1)^2)` and midpoints `M((x_1+x_2)/2, (y_1+y_2)/2)`.",
        "Prove and apply the perpendicular gradient condition `m_1 \u00d7 m_2 = -1` (`m_2 = -1/m_1`).",
        "Determine the equation of the **perpendicular bisector** of any segment `AB` and classify coordinate polygons.",
        "Construct and describe planar **loci** (circle around `O`, stadium around `AB`, perpendicular bisector of `AB`, angle bisector).",
    ],
    "prior": "MYP 2 Chapters 7 & 11 (Straight lines `y = mx + c` & `90\u00b0` rotations) and MYP 3 Chapter 3 (Surds)",
    "warmup_diag": lambda c, x, y, w, h: D.compass_construction(c, x, y, w, h, kind="bisector"),
    "warmup_diag_h": 62,
    "explore": {
        "title": "Why Does Rotating a Gradient Triangle by `90\u00b0` Force `m_1 \u00d7 m_2 = -1`?",
        "intro": "Draw segment `OP` from `(0, 0)` to `(a, b)` (`a, b > 0`), with right-triangle run `a`, rise `b`, and gradient `m_1 = b/a`.",
        "steps": [
            "Recall from MYP 2 Chapter 11 that rotating `(a, b)` by `90\u00b0` anticlockwise about `(0, 0)` lands at `P'(-b, a)`!",
            "Calculate the gradient of `OP'`: `m_2 = (a - 0)/(-b - 0) = -a/b`.",
            "Multiply `m_1 \u00d7 m_2 = (b/a) \u00d7 (-a/b)`: what happens for **every** non-zero `a` and `b`?",
        ],
        "conjecture": "`90\u00b0` rotation swaps horizontal run and vertical rise while negating one direction, proving `m_1 \u00d7 m_2 = -1` (`m_2 = -1/m_1`, the **negative reciprocal**)!",
    },
    "sections": [
        {
            "num": "6.1",
            "title": "Exact Distance Formula & Midpoint Coordinates",
            "Badge": "CRITERION A, C  \u2666  SPACE  \u2666  QUANTITY",
            "paragraphs": [
                "Between `A(x_1, y_1)` and `B(x_2, y_2)`, horizontal run `\u0394x = x_2 - x_1` and vertical rise `\u0394y = y_2 - y_1` form a right triangle of hypotenuse **`AB = \u221a((x_2 - x_1)^2 + (y_2 - y_1)^2)`** (leave in simplified surd form like `2\u221a5` unless rounding is requested!).",
                "Averaging coordinates gives the exact **midpoint** `M = ((x_1 + x_2)/2, (y_1 + y_2)/2)`. Watch the distinction: **distance subtracts** coordinates, whereas **midpoint adds and halves**!",
            ],
            "key_terms": [
                ("Negative reciprocal", "`-1/m`: flip the fraction AND reverse the sign (`2/3 \u2192 -3/2`)."),
                ("Locus (plural: loci)", "Set of all points satisfying a given geometric condition."),
            ],
        },
        {
            "num": "6.2",
            "title": "Perpendicular Lines (`m_1 m_2 = -1`) & Point-to-Line Shortest Distance",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  ORTHOGONALITY",
            "paragraphs": [
                "Two non-vertical/non-horizontal lines are perpendicular iff **`m_1 \u00d7 m_2 = -1`** (and every horizontal line `y = k` is perpendicular to every vertical line `x = h`). Moreover, the **shortest distance** from a point `P` to a straight line `L` is measured along the **perpendicular** from `P` to `L`!",
            ],
        },
        {
            "num": "6.3",
            "title": "Perpendicular Bisectors & Voronoi / Circumcentre Preview",
            "Badge": "CRITERION A, D  \u2666  SPACE  \u2666  EQUIDISTANCE",
            "paragraphs": [
                "The **perpendicular bisector** of `AB` is the straight line passing through **midpoint `M`** with gradient **`m_\u22a5 = -1/m_{AB}`**. Geometrically, it is the exact boundary dividing points closer to `A` from points closer to `B` (used in emergency hospital Voronoi zones and IB DP Applications & Interpretation!).",
            ],
        },
        {
            "num": "6.4",
            "title": "The Four Fundamental Planar Loci & Intersecting Regions",
            "Badge": "CRITERION A, D  \u2666  REPRESENTATION  \u2666  CONSTRUCTIONS",
            "paragraphs": [
                "Master all four standard loci:\n"
                "1. Fixed distance `r` from **one point `O`** \u2192 **Circle** of centre `O`, radius `r`.\n"
                "2. Fixed distance `r` from **line segment `AB`** \u2192 **Stadium** (`2` parallel lines `r` away + `2` semicircular caps at `A, B`).\n"
                "3. Equidistant from **two points `A, B`** \u2192 **Perpendicular bisector** of `AB`.\n"
                "4. Equidistant from **two intersecting rays `BA, BC`** \u2192 **Angle bisector** of `\u2220ABC`.",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.compass_construction(c, x, y, w, h, kind="angle_bisector"),
                "h": 64,
                "cap": "Compass-and-straightedge locus of points equidistant from two intersecting rays.",
            },
        },
    ],
    "worked_examples": [
        {
            "title": "Exact Surd Distance & Missing Endpoint From Midpoint",
            "problem": "`M(2, -1)` is the midpoint of `A(-3, 4)` and `B`. Find `B` and the exact length `AB` in simplified surd form.",
            "steps": [
                ("Solve `( -3 + x_B )/2 = 2` and `( 4 + y_B )/2 = -1`", "`x_B = 7`, `y_B = -6 \u21d2 B(7, -6)`"),
                ("Distance `AB`", "`\u221a((7 - (-3))^2 + (-6 - 4)^2) = \u221a(100 + 100) = \u221a200 = 10\u221a2`"),
            ],
            "answer": "`B(7, -6)`; `AB = 10\u221a2`",
            "check": "`AM = \u221a(25 + 25) = 5\u221a2`, half of `10\u221a2` \u2713!",
        },
        {
            "title": "Equation of the Perpendicular Bisector of `AB`",
            "problem": "Find the equation `ax + by = c` of the perpendicular bisector of `A(1, 2)` and `B(5, 10)`.",
            "steps": [
                ("Midpoint `M`", "`((1+5)/2, (2+10)/2) = (3, 6)`"),
                ("Gradient `m_{AB}` & perpendicular `m_\u22a5`", "`m_{AB} = (10-2)/(5-1) = 2 \u21d2 m_\u22a5 = -1/2`"),
                ("Line through `(3, 6)`", "`y - 6 = -1/2(x - 3) \u21d2 2y - 12 = -x + 3 \u21d2 x + 2y = 15`"),
            ],
            "answer": "`x + 2y = 15` (`y = -0.5x + 7.5`)",
            "check": "Pick `(1, 7)` on `x + 2y = 15`: `dist^2` to `A(1,2)` is `25`, `dist^2` to `B(5,10)` is `16 + 9 = 25` \u2713!",
        },
        {
            "title": "Proving a Coordinate Triangle Is Right-Angled Isosceles",
            "problem": "Classify `\u25b3PQR` with `P(1, 1), Q(4, 5), R(8, 2)`.",
            "steps": [
                ("Squared lengths", "`PQ^2 = 3^2 + 4^2 = 25`; `QR^2 = 4^2 + (-3)^2 = 25`; `PR^2 = 7^2 + 1^2 = 50`"),
                ("Check equal legs + Pythagoras / gradients", "`PQ = QR = 5` and `m_{PQ} \u00d7 m_{QR} = (4/3)(-3/4) = -1 \u21d2` **right-angled isosceles** at `Q`!"),
            ],
            "answer": "Right-angled isosceles triangle (`\u2220PQR = 90\u00b0`, area `= 12.5`)",
            "check": "`25 + 25 = 50 = PR^2` \u2713.",
        },
        {
            "title": "Shortest Distance From a Point to a Line",
            "problem": "Find the shortest distance from `P(5, 1)` to the line `y = 2x + 1`.",
            "steps": [
                ("Perpendicular through `P(5, 1)` (`m_\u22a5 = -1/2`)", "`y = -0.5x + 3.5`"),
                ("Intersect `2x + 1 = -0.5x + 3.5`", "`2.5x = 2.5 \u21d2 x = 1, y = 3 \u2192 F(1, 3)`"),
                ("Distance `PF`", "`\u221a((5-1)^2 + (1-3)^2) = \u221a(16 + 4) = \u221a20 = 2\u221a5`"),
            ],
            "answer": "`2\u221a5 \u2248 4.47` units",
            "check": "Uses Ch 5 simultaneous intersection + Ch 7 perpendicularity + Ch 2 surds \u2713!",
        },
        {
            "title": "Stadium Locus Perimeter & Area Around a Wall",
            "problem": "A guard dog on a `3 m` leash slides freely along a straight `8 m` rail `AB` in an open courtyard. Find the area it can reach.",
            "steps": [
                ("Decompose stadium locus", "`8 m \u00d7 6 m` central rectangle (`3 m` both sides of rail) `+` two `r = 3 m` semicircles (`1` full circle!)"),
                ("Sum areas", "`48 + \u03c0(3^2) = 48 + 9\u03c0 \u2248 76.3 m^2`"),
            ],
            "answer": "`(48 + 9\u03c0) m^2 \u2248 76.3 m^2`",
            "check": "Rounded semicircular ends, NEVER sharp rectangular corners beyond `A` and `B`!",
        },
        {
            "title": "Intersecting Locus Constraints (Garden Tree Siting)",
            "problem": "Inside `10 m \u00d7 8 m` rectangle `ABCD` (`AB = 10, AD = 8`), describe where a tree can be planted closer to `A` than `B`, AND within `6 m` of `D`.",
            "steps": [
                ("Closer to `A` than `B`", "Left of the perpendicular bisector of `AB` (`x < 5 m`)"),
                ("Within `6 m` of `D`", "Inside quarter-circle arc of centre `D`, radius `6 m` (`intersection` of both regions)"),
            ],
            "answer": "Intersection of half-plane left of mid-line `x = 5` and quarter-disc of radius `6 m` centred at `D`",
            "check": "Combines locus 1 and locus 3 cleanly \u2713.",
        },
    ],
    "mispractices": [
        {"title": "Taking Reciprocal WITHOUT Flipping Sign (`m_\u22a5 = +1/m`!)", "work": "`m_1 = 2/3 \u21d2 m_2 = 3/2`.", "prompt": "Can two upward-sloping lines meet at `90\u00b0`?!", "fix": "**Negative** reciprocal: `m_2 = -3/2`."},
        {"title": "Subtracting Coordinates in Midpoint Formula!", "work": "Midpoint of `(-2, 4)` and `(6, 8)` is `((6 - (-2))/2, (8 - 4)/2) = (4, 2)`.", "prompt": "Midpoint **averages** (`adds`) coordinates!", "fix": "`((-2+6)/2, (4+8)/2) = (2, 6)`."},
        {"title": "Using Endpoint `A` Instead of Midpoint `M` in Perpendicular Bisector!", "work": "Put perpendicular line through `A(1, 2)` instead of `M(3, 6)`.", "prompt": "What does *bisector* mean?", "fix": "Must bisect `AB` at **midpoint `M`**!"},
        {"title": "Drawing Square Corners Instead of Semicircles at Ends of Segment Locus!", "work": "Extended parallel lines `3 m` past `A` and `B` with `90\u00b0` corners.", "prompt": "How far is a `90\u00b0` corner `(3, 3)` from endpoint `B`?", "fix": "`\u221a(3^2+3^2) = 3\u221a2 \u2248 4.24 m > 3 m`! Ends must curve as **semicircles** of radius `3 m`."},
        {"title": "`(-4)^2 = -16` Inside Distance Square Root!", "work": "`\u221a((-4)^2 + 3^2) = \u221a(-16 + 9) = \u221a(-7)`!", "prompt": "Any real square `(\u0394x)^2` is `\u2265 0`!", "fix": "`(-4)^2 = +16 \u21d2 \u221a25 = 5`."},
        {"title": "Confusing 'Equidistant From 2 Points' vs 'Equidistant From 2 Lines'", "work": "Drew a circle between `A` and `B`.", "prompt": "Match condition count (`2` points vs `1` point)!", "fix": "`1` point \u2192 circle; `2` points \u2192 perpendicular bisector; `2` lines \u2192 angle bisector."},
        {"title": "Writing `m_\u22a5 = -1/0` for Line Perpendicular to Horizontal `y = 4`", "work": "Got stuck dividing by `0`.", "prompt": "Visualise `y = 4`!", "fix": "Perpendicular to horizontal `y = 4` is simply **vertical `x = k`**."},
        {"title": "Taking Midpoint of `A` and `M` When `M` WAS Already the Midpoint!", "work": "Averaged `A` and `M` instead of solving `(x_A + x_B)/2 = x_M`.", "prompt": "`M` sits *between* `A` and `B`!", "fix": "Double the step `A \u2192 M`: `B = 2M - A`."},
    ],
    "challenge_spotlight": {
        "title": "Circumcentre of Any Triangle (`Three Perpendicular Bisectors Concur!`)",
        "problem": "Find the exact centre `(x, y)` and radius `R` of the unique circle passing through `O(0, 0)`, `A(6, 0)`, and `B(2, 4)`.",
        "hint": "Intersect the perpendicular bisector of `OA` (super easy vertical line!) with the perpendicular bisector of `OB`!",
        "solution_outline": "Perp bisector of `OA` is `x = 3`. Midpoint of `OB` is `(1, 2)` with `m_{OB} = 2 \u21d2 m_\u22a5 = -1/2 \u21d2 y - 2 = -0.5(x - 1)`. At `x = 3`, `y = 1`! Circumcentre **`(3, 1)`**, radius `R = \u221a(3^2 + 1^2) = \u221a10`!",
    },
    "applications_title": "Cell-Tower Voronoi Zones, Emergency Helipads, Pipeline Routing & Robotics Loci",
    "idu": ("Individuals & Societies (Human Geography & GIS)", "Mapping nearest-clinic service catchment boundaries (Voronoi polygons) using perpendicular bisectors."),
    "service": "Community Project: Mapping walking-distance circles (`500 m` locus) and nearest-defibrillator zones around the neighbourhood.",
    "rubrics": default_rubrics(7, "Helipad Circumcentre & Shortest Pipeline Tie-In"),
    "summary": [
        "`d = \u221a((x_2 - x_1)^2 + (y_2 - y_1)^2)`;  `M = ((x_1 + x_2)/2, (y_1 + y_2)/2)`.",
        "Perpendicular lines (`non-axial`): `m_1 \u00d7 m_2 = -1` (`m_2 = -1/m_1`).",
        "Perpendicular bisector of `AB` passes through `M` with gradient `-1/m_{AB}` and is the locus `PA = PB`.",
        "`4` Loci: `1` point \u2192 circle; segment \u2192 stadium; `2` points \u2192 perp bisector; `2` rays \u2192 angle bisector.",
    ],
    "glossary": [
        ("Euclidean distance", "Straight-line length `\u221a((\u0394x)^2 + (\u0394y)^2)` between two points."),
        ("Negative reciprocal", "`-1/m`, the gradient perpendicular to gradient `m`."),
        ("Perpendicular bisector", "Line meeting segment `AB` at `90\u00b0` through its midpoint `M`; locus `PA = PB`."),
        ("Locus", "Complete set of points obeying a stated geometric rule."),
        ("Circumcentre", "Concurrent intersection of a triangle's three perpendicular bisectors."),
    ],
    "reflections": [
        "Why does EVERY point on the perpendicular bisector of `AB` form two `SAS`-congruent right triangles `\u25b3PMA \u2245 \u25b3PMB`?",
        "How does that observation set the stage for Simultaneous Linear Equations & 2D Regions in Chapter 7?",
        "Why do hospital planners use perpendicular bisectors (Voronoi edges) to assign ambulance zones?",
        "When is analytic coordinate proof faster than synthetic Euclidean proof, and vice versa?",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
