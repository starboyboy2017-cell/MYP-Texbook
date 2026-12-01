"""MYP Mathematics 2 — Chapter 09: Circles, Trapezia, Kites and Composite 2D Mensuration."""
import diagrams as D
from qgen_myp2 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 9,
    "branch": "Geometry and Trigonometry",
    "unit_title": "Curved Boundaries & Partitioned Polygons",
    "title": "Circles, Trapezia, Kites and Composite 2D Mensuration",
    "kicker": "GEOMETRY  \u00b7  CIRCLES (2\u03c0r, \u03c0r\u00b2), TRAPEZIA, KITES & ANNULI",
    "key_concept": "Form",
    "related_concepts": "Space, Approximation, Equivalence",
    "global_context": "Personal and cultural expression",
    "exploration": "artistry, craft, creation, beauty",
    "soi": "Dissecting polygons and approximating curved circular forms into equivalent sectors unlocks the spatial geometry of architectural beauty.",
    "factual": "How are areas and perimeters of trapezia, kites, circles, sectors, and composite two-dimensional shapes calculated?",
    "conceptual": "How does rearranging thinner and thinner circle sectors into a near-parallelogram demonstrate the equivalence behind `A = πr^2`?",
    "debatable": "Should architectural drawings leave curved dimensions in exact `π` form, or convert immediately to decimal approximations?",
    "concept_link": "Partitioning composite **forms** in **space** uses rearrangement **equivalence** and `π` **approximations** to measure curved arches and courtyards.",
    "gc_link": "Grounded in **Personal and cultural expression** (*artistry, craft, creation, beauty*), rose windows, domes, and tiled courtyards blend circular and polygonal harmony.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (visual dissection proofs) & Communication (exact `\u03c0` form vs rounded approximations)",
    "intro": (
        "Building on MYP 1's rectangles, parallelograms, and triangles, Chapter 9 derives the exact areas of "
        "**trapezia** (`(1/2)(a+b)h`), **rhombuses and kites** (`(1/2)d_1 d_2`), and introduces the universal constant "
        "**`\u03c0 = C / d`** to master **circle circumference (`C = 2\u03c0r`)**, **circle area (`A = \u03c0r^2`)**, semicircles, "
        "quadrants, concentric rings (**annuli**), and composite 2D architectural shapes."
    ),
    "objectives": [
        "Derive and apply area formulae for trapezia `A = (1/2)(a + b)h` and kites/rhombuses `A = (1/2)d_1 d_2`.",
        "Define `\u03c0` as the invariant ratio `C/d` across all circles and compute `C = \u03c0d = 2\u03c0r` and `A = \u03c0r^2` in **exact `\u03c0` form** and decimal form.",
        "Calculate perimeters (including straight closing edges!) and areas of semicircles, quarter-circles, and annuli `\u03c0(R^2 - r^2)`.",
        "Work backwards from a given area or circumference to find unknown radii, diameters, or heights.",
    ],
    "prior": "MYP 1 Chapter 10 (Parallelograms & triangles) and MYP 2 Chapter 6 (Rearranging formulae)",
    "warmup_diag": lambda c, x, y, w, h: D.mensuration_shape(c, x, y, w, h, kind="circle", dims=("r = 7 cm",)),
    "warmup_diag_h": 62,
    "explore": {
        "title": "Slicing a Circle Into `16` Wedges to Build a Parallelogram!",
        "intro": "Cut a paper circle of radius `r` and circumference `2\u03c0r` into `16` equal pizza sectors (`8` green, `8` cream) and interlock them up-and-down.",
        "steps": [
            "Half of the curved rim (`8` arcs) forms the wavy top edge and the other half forms the wavy bottom edge: how long is that base (`(1/2) \u00d7 2\u03c0r = \u03c0r`)?",
            "What is the height of the interlocked shape (`r`)?",
            "As you slice into `64, 1,000, \u2026` thinner wedges, the wavy parallelogram approaches an exact **rectangle** of base `\u03c0r` and height `r`! What is its area?",
        ],
        "conjecture": "Reassembling thin sectors transforms a circle of radius `r` into a limiting rectangle of width `\u03c0r` and height `r`, proving `A = (\u03c0r) \u00d7 r = \u03c0r^2`!",
    },
    "sections": [
        {
            "num": "9.1",
            "title": "Areas of Trapezia (`(1/2)(a + b)h`) & Kites/Rhombuses (`(1/2)d_1 d_2`)",
            "Badge": "CRITERION A, C  \u2666  FORM  \u2666  DISSECTION",
            "paragraphs": [
                "Rotate an identical copy of a trapezium (parallel sides `a, b`, perpendicular height `h`) by `180\u00b0` and place it alongside the original: the two trapezia form a **parallelogram** of base `(a + b)` and height `h`! Half of that parallelogram gives `A_{trapezium} = (1/2)(a + b)h`.",
                "Similarly, drawing a bounding box around the perpendicular diagonals `d_1 \u22a5 d_2` of any **kite or rhombus** shows each corner triangle is duplicated inside and outside, proving `A_{kite} = (1/2) d_1 d_2`.",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.mensuration_shape(c, x, y, w, h, kind="trapezium", dims=("a = 8 m", "b = 14 m", "h = 5 m")),
                "h": 62,
                "cap": "Trapezium with parallel bases a, b and perpendicular height h.",
            },
        },
        {
            "num": "9.2",
            "title": "Circles, `\u03c0`, Exact `\u03c0` Notation, `C = 2\u03c0r` & `A = \u03c0r^2`",
            "Badge": "CRITERION A, C  \u2666  APPROXIMATION  \u2666  INVARIANCE",
            "paragraphs": [
                "Because every circle is geometrically similar to every other circle, the ratio `Circumference / Diameter` is a universal irrational constant **`\u03c0 \u2248 3.14159265\u2026`** (neither `3.14` nor `22/7` is exact!).",
                "Check dimensions so you never swap the two formulae: `C = 2\u03c0r = \u03c0d` has `r^1` (**length**, `cm`), whereas `A = \u03c0r^2` has `r^2` (**area**, `cm^2`). Leaving answers as **`25\u03c0 cm^2`** is called **exact `\u03c0` form**.",
            ],
            "key_terms": [
                ("Pi (`\u03c0`)", "Irrational ratio `C / d \u2248 3.14159\u2026` common to all circles."),
                ("Exact `\u03c0` form", "Unrounded symbolic expression such as `18\u03c0 cm` preserving infinite precision."),
            ],
        },
        {
            "num": "9.3",
            "title": "Semicircles, Quadrants & Concentric Rings (Annuli)",
            "Badge": "CRITERION A, C  \u2666  SPACE  \u2666  BOUNDARIES",
            "paragraphs": [
                "**Perimeter Trap Alert!** The curved arc of a semicircle is `(1/2)(2\u03c0r) = \u03c0r`, **plus** the straight diameter `2r` that closes the shape: `P_{semicircle} = \u03c0r + 2r`! Likewise a quarter-circle has `P_{quadrant} = (1/2)\u03c0r + 2r`.",
                "An **annulus** (washer/ring between concentric radii `R > r`) has exact area `A = \u03c0R^2 - \u03c0r^2 = \u03c0(R^2 - r^2)`.",
            ],
        },
        {
            "num": "9.4",
            "title": "Composite 2D Figures & Working Backwards From Area/Circumference",
            "Badge": "CRITERION A, D  \u2666  QUANTITY  \u2666  PROBLEM SOLVING",
            "paragraphs": [
                "For stadium tracks, arched windows, and keyhole plates, either **add** simple regions (`rectangle + 2 semicircles = rectangle + 1 full circle!`) or **subtract** unshaded cutouts from an enclosing frame.",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Trapezium Canal Cross-Section & Reverse Height",
            "problem": "A trapezium has area `78 cm^2` and parallel sides `9 cm` and `17 cm`. Find its perpendicular height `h`.",
            "steps": [
                ("Substitute into `A = (1/2)(a + b)h`", "`78 = (1/2)(9 + 17)h = 13h`"),
                ("Divide by `13`", "`h = 78 \u00f7 13 = 6 cm`"),
            ],
            "answer": "`h = 6 cm`",
            "check": "`(1/2)(26)(6) = 78 cm^2` \u2713.",
        },
        {
            "title": "Circle Area & Circumference When Given Diameter!",
            "problem": "A circular plaza has **diameter** `d = 18 m`. Find its circumference and area in exact `\u03c0` form and to `3` s.f.",
            "steps": [
                ("Halve diameter FIRST!", "`r = 18 / 2 = 9 m`"),
                ("Circumference & Area", "`C = 18\u03c0 \u2248 56.5 m`; `A = \u03c0(9^2) = 81\u03c0 \u2248 254 m^2`"),
            ],
            "answer": "`C = 18\u03c0 \u2248 56.5 m`; `A = 81\u03c0 \u2248 254 m^2`",
            "check": "Using `d = 18` in `\u03c0r^2` (`324\u03c0`) would be `4\u00d7` too big!",
        },
        {
            "title": "Total Perimeter of a Semicircle",
            "problem": "Calculate the total perimeter of a semicircular protractor of radius `6 cm` (`2` d.p.).",
            "steps": [
                ("Curved semicircular arc", "`\u03c0r = 6\u03c0 \u2248 18.8496 cm`"),
                ("Add straight closing diameter `2r = 12 cm`", "`6\u03c0 + 12 \u2248 30.85 cm`"),
            ],
            "answer": "`(6\u03c0 + 12) cm \u2248 30.85 cm`",
            "check": "`6 \u00d7 3.14 + 12 \u2248 30.8` \u2713.",
        },
        {
            "title": "Annulus (Circular Path Around a Fountain)",
            "problem": "A circular fountain of radius `5 m` is surrounded by a `2 m`-wide paved ring. Find the area of the paving.",
            "steps": [
                ("Outer radius `R = r + width`", "`R = 5 + 2 = 7 m`"),
                ("Subtract `\u03c0(R^2 - r^2)`", "`\u03c0(49 - 25) = 24\u03c0 \u2248 75.40 m^2`"),
            ],
            "answer": "`24\u03c0 m^2 \u2248 75.4 m^2`",
            "check": "Notice `\u03c0(7^2 - 5^2) = 24\u03c0`, NEVER `\u03c0(7 - 5)^2 = 4\u03c0`!",
        },
        {
            "title": "Norman Window (Rectangle + Semicircle Top)",
            "problem": "An arched window consists of a `1.2 m` wide by `1.8 m` tall rectangle topped by a semicircle. Find its glass area and outer frame perimeter (`2` d.p.).",
            "steps": [
                ("Semicircle radius `r = 1.2 / 2 = 0.6 m`", "Area `= (1.2 \u00d7 1.8) + (1/2)\u03c0(0.6^2) = 2.16 + 0.18\u03c0 \u2248 2.73 m^2`"),
                ("Outer perimeter (exclude internal join!)", "`1.2` (bottom) `+ 2(1.8)` (sides) `+ \u03c0(0.6)` (arch) `= 4.8 + 0.6\u03c0 \u2248 6.68 m`"),
            ],
            "answer": "Area `\u2248 2.73 m^2`; Perimeter `\u2248 6.68 m`",
            "check": "Internal `1.2 m` dashed join is inside the glass, not on the outer frame \u2713.",
        },
        {
            "title": "Finding Radius & Area From Circumference",
            "problem": "A tree trunk has circumference `2.20 m`. Assuming a circular cross-section, find its radius and cross-sectional area (`3` s.f.).",
            "steps": [
                ("Solve `2\u03c0r = 2.20`", "`r = 2.20 / (2\u03c0) = 1.10 / \u03c0 \u2248 0.35014 m` (`35.0 cm`)"),
                ("Compute `\u03c0r^2` from unrounded `r`", "`\u03c0(1.10/\u03c0)^2 = 1.21 / \u03c0 \u2248 0.385 m^2`"),
            ],
            "answer": "`r \u2248 0.350 m`; `A \u2248 0.385 m^2`",
            "check": "`2\u03c0(0.35014) = 2.20 m` \u2713.",
        },
    ],
    "mispractices": [
        {"title": "Plugging Diameter `d` Into `\u03c0r^2` Without Halving!", "work": "`d = 10 cm \u21d2 A = \u03c0(10)^2 = 100\u03c0 cm^2`.", "prompt": "What is `r` when `d = 10`?", "fix": "`r = 5 cm \u21d2 A = 25\u03c0 cm^2`."},
        {"title": "Forgetting the Straight Diameter on a Semicircle Perimeter", "work": "Perimeter of `r = 5` semicircle `= 5\u03c0 \u2248 15.7 cm`.", "prompt": "Walk ALL the way around the closed boundary!", "fix": "Add straight base `2r = 10`: `5\u03c0 + 10 \u2248 25.7 cm`."},
        {"title": "Writing `\u03c0(R - r)^2` Instead of `\u03c0(R^2 - r^2)` for a Ring", "work": "`R = 8, r = 6 \u21d2 \u03c0(8 - 6)^2 = 4\u03c0`.", "prompt": "Does `(R - r)^2` equal `R^2 - r^2`?", "fix": "`\u03c0(64 - 36) = 28\u03c0` (`7\u00d7` larger!)."},
        {"title": "Confusing `2\u03c0r` and `\u03c0r^2`", "work": "Used `2\u03c0r` to find the area of a pizza.", "prompt": "Check units of `r` (`cm`) vs `r^2` (`cm^2`)!", "fix": "`r^2` gives square units (`A = \u03c0r^2`); `2\u03c0r` gives linear perimeter."},
        {"title": "Using Slanted Leg of a Trapezium Instead of Perpendicular `h`", "work": "`a=6, b=10`, slanted side `5 \u21d2 (1/2)(16)(5) = 40`.", "prompt": "Must `h` meet `a` and `b` at `90\u00b0`?", "fix": "Always use perpendicular distance `h` between the parallel bases."},
        {"title": "Including Internal Dotted Join Lines in Composite Perimeter", "work": "Added the `1.2 m` line between rectangle and semicircle arch.", "prompt": "Would an ant walking the outside frame cross that line?", "fix": "Perimeter counts **exterior boundary edges only**."},
        {"title": "Squaring `\u03c0` in `\u03c0r^2` (`(\u03c0r)^2`!)", "work": "`r = 3 \u21d2 (\u03c0 \u00d7 3)^2 \u2248 88.8`.", "prompt": "Only `r` is squared in `\u03c0 \u00b7 r^2`!", "fix": "`\u03c0 \u00d7 3^2 = 9\u03c0 \u2248 28.3`."},
        {"title": "Replacing `\u03c0` With `3.14` When Asked for Exact Form", "work": "Wrote `28.26` for 'find exact area'.", "prompt": "Is `3.14` exact?", "fix": "Exact form keeps the symbol `\u03c0`: **`9\u03c0 cm^2`**."},
    ],
    "challenge_spotlight": {
        "title": "Rope Around Earth's Equator Paradox!",
        "problem": "Imagine a steel cable tied snugly around Earth's equator (`r \u2248 6,371,000 m`), and a second cable around a basketball (`r = 0.12 m`). If you splice **`1` extra metre** of cable into EACH loop and lift it uniformly off the surface, which gap `h` is bigger?",
        "hint": "Solve `2\u03c0(r + h) - 2\u03c0r = 1` symbolically before plugging in any numbers!",
        "solution_outline": "`2\u03c0r + 2\u03c0h - 2\u03c0r = 1 \u21d2 2\u03c0h = 1 \u21d2 h = 1/(2\u03c0) \u2248 15.9 cm` for **BOTH**! The starting radius `r` cancels completely!",
    },
    "applications_title": "Athletics Stagger Design, Centre-Pivot Agriculture, Civil Canals & Mechanical Gears",
    "idu": ("Physical & Health Education & Design", "Calculating exact `400 m` lane staggers `2\u03c0w` on the school athletics track."),
    "service": "Measuring and marking out circular vegetable-mandala beds and gravel paths in a community food garden.",
    "rubrics": default_rubrics(8, "Athletics Lane Stagger & Centre-Pivot Irrigation Audit"),
    "summary": [
        "`A_{trapezium} = (1/2)(a + b)h`;  `A_{kite/rhombus} = (1/2) d_1 d_2`.",
        "Circle (`d = 2r`): `C = \u03c0d = 2\u03c0r`,  `A = \u03c0r^2`.",
        "Semicircle total perimeter `= \u03c0r + 2r`; Quadrant perimeter `= (1/2)\u03c0r + 2r`.",
        "Annulus area `= \u03c0(R^2 - r^2)`.",
    ],
    "glossary": [
        ("Circumference (`C`)", "Total curved boundary length around a circle (`C = 2\u03c0r = \u03c0d`)."),
        ("Pi (`\u03c0`)", "Irrational constant `C / d \u2248 3.14159265\u2026`."),
        ("Trapezium", "Quadrilateral with at least one pair of parallel sides (`a \u2225 b`)."),
        ("Kite", "Quadrilateral with two pairs of adjacent equal sides; diagonals are perpendicular."),
        ("Annulus", "Flat ring bounded by two concentric circles of radii `R > r`."),
        ("Sector", "'Pizza-slice' region bounded by two radii and their intercepted arc."),
    ],
    "reflections": [
        "Why did `r` cancel completely in both the `400 m` athletics lane stagger and the Rope-Around-Earth paradox?",
        "How did slicing a circle into sectors turn `\u03c0r^2` from a memorised rule into something you can *see*?",
        "When is exact `\u03c0` form (`36\u03c0`) superior to `113.1`, and when does a builder need `113.1 cm`?",
        "How does extruding a circle (`\u03c0r^2`) or trapezium (`(1/2)(a+b)h`) straight upward create 3D cylinders and prisms in Chapter 10?",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
