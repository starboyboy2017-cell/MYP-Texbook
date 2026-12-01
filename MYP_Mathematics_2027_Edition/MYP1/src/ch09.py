"""MYP 1 Chapter 9: Angles, Polygons and Geometric Constructions."""
import diagrams as D
from chapter_builder import assemble_chapter, build_answers_table
from qgen_myp1 import build_chapter_qpack

SPEC = {
    "topic_short": "angle reasoning, polygon properties and compass constructions",
    "unit_test_min": 40,
    "meta": {
        "chapter_no": 9,
        "branch": "Geometry and Trigonometry",
        "kicker": "Branch \u00b7 Geometry & Trig \u00b7 Deductive Space",
        "title": "Angles, Polygons and Geometric Constructions",
        "title_lines": ["Angles, Polygons and", "Geometric Constructions"],
        "lead": "From Euclidean straightedge-and-compass loci to roof trusses, navigation transversals, and deductive proofs that hold for every triangle ever drawn.",
        "soi": "Deductive logic establishes valid angle equivalences across geometric space, guiding accurate construction in human landscapes.",
        "key_concept": "Logic",
        "related": ["Space", "Equivalence", "Validity"],
        "global_context": "Orientation in space and time",
        "lens": "natural and human landscapes and resources",
        "concept_link": "Geometric reasoning uses **logic** rather than guesswork to prove **validity** and angle **equivalence** across two-dimensional **space**.",
        "gc_link": "Connected to **Orientation in space and time** (*natural and human landscapes and resources*), parallel corridors, trusses, and street grids rely on invariant angles.",
        "factual": "What angle relationships hold around a point, on a straight line, across parallel lines, and inside polygons?",
        "conceptual": "Why does one logical parallel-line proof establish the validity of the triangle angle sum forever, whereas measuring a hundred drawings cannot?",
        "debatable": "In an age of computer-aided architecture, should students still learn straightedge-and-compass spatial constructions?",
        "objectives": [
            "Classify angles and calculate unknown angles using straight-line (`180\u00b0`), full-turn (`360\u00b0`), and vertically opposite theorems.",
            "Identify and apply corresponding, alternate, and co-interior angle theorems on parallel lines cut by a transversal.",
            "Prove deductively that interior angles of a triangle sum to `180\u00b0` and apply interior `(n-2)\u00d7180\u00b0` and exterior `360\u00b0` polygon rules.",
            "Classify triangles and quadrilaterals by hierarchy and perform exact ruler-and-compass constructions (perpendicular/angle bisectors, `60\u00b0`, `SSS` triangles).",
        ],
        "opener_art": D.opener_ch09,
        "art_caption": "Parallel-line transversal angles alongside classical intersecting compass-arc bisector loci.",
    },
    "before_you_start": {
        "prereq_ref": "MYP 1 Chapters 1 & 8 (Protractor Measurement & Solving Linear Equations)",
        "intro": "Refresh acute/right/obtuse/reflex benchmarks (`90\u00b0, 180\u00b0, 360\u00b0`) and solving equations like `3x + 24 = 180`.",
        "diag_fn": D.angle_figure,
        "diag_h": 58,
        "diag_caption": "Adjacent angles on a straight line form a 180\u00b0 half-turn.",
    },
    "explore": {
        "title": "Tearing Corners vs Euclid's Parallel-Line Proof of `180\u00b0`",
        "scenario": "Draw any scalene triangle `ABC`. If you tear off its three corners `a, b, c` and place their vertices together, they appear to form a straight line (`180\u00b0`). Now draw a single line `PQ` through vertex `C` **parallel** to base `AB`!",
        "diag_fn": D.angle_figure,
        "diag_h": 64,
        "diag_kwargs": {"mode": "parallel", "labels": ("a", "a")},
        "diag_caption": "Alternate interior angles transport base angles a and b up beside vertex angle c along line PQ.",
        "steps": [
            "Identify the alternate interior angle between `PQ \u2225 AB` and side `AC`: why must it equal base angle `a`?",
            "Identify the alternate interior angle between `PQ \u2225 AB` and side `BC`: why must it equal base angle `b`?",
            "Observe the three adjacent angles sitting side-by-side along straight line `PQ` at `C`.",
            "Explain why this proves `a + b + c = 180\u00b0` with **zero measurement error** for *every* planar triangle!",
        ],
        "discovery": "Auxiliary line `PQ \u2225 AB` maps base angles `a` and `b` onto alternate angles flanking `c` on straight line `PQ`, proving deductively that **`a + b + c = 180\u00b0`** for every triangle in Euclidean geometry!",
    },
    "sections": [
        {
            "num": "9.1",
            "title": "Foundational Angle Axioms: Lines, Points & Intersecting Rays",
            "crit": "A, C",
            "rel": ["Space", "Validity"],
            "paragraphs": [
                "One complete revolution is divided into `360\u00b0` (Babylonian base-60 heritage!). Angles classify as **acute** (`0\u00b0 < \u03b8 < 90\u00b0`), **right** (`90\u00b0`), **obtuse** (`90\u00b0 < \u03b8 < 180\u00b0`), **straight** (`180\u00b0`), and **reflex** (`180\u00b0 < \u03b8 < 360\u00b0`). Two angles summing to `90\u00b0` are **complementary**; two summing to `180\u00b0` are **supplementary**.",
                "Notice how **vertically opposite angles are equal** follows purely from algebra: if two lines cross creating adjacent angles `x`, `y`, `z` in cyclic order, then `x + y = 180\u00b0` and `z + y = 180\u00b0`, so subtracting `y` forces `x = z`!",
            ],
            "worked_examples": [
                {
                    "title": "Algebraic Angles on Intersecting Straight Lines",
                    "problem": "Lines `AB` and `CD` intersect at `O`. Given `\u2220AOC = (3x + 14)\u00b0` and vertically opposite `\u2220BOD = (5x - 22)\u00b0`, find `x`, `\u2220AOC`, and adjacent `\u2220AOD`.",
                    "steps": [
                        ("Equate vertically opposite angles", "5x - 22 = 3x + 14 \u21d2 2x = 36 \u21d2 x = 18", "Vertically opposite angles equal"),
                        ("Evaluate \u2220AOC", "3(18) + 14 = 68\u00b0", "Check \u2220BOD: 5(18)-22 = 68\u00b0 \u2713"),
                        ("Supplementary \u2220AOD", "180\u00b0 - 68\u00b0 = 112\u00b0", "Angles on straight line AB"),
                    ],
                    "answer": "`x = 18`, `\u2220AOC = 68\u00b0`, `\u2220AOD = 112\u00b0`",
                },
            ],
        },
        {
            "num": "9.2",
            "title": "Parallel Lines & Transversals",
            "crit": "A, C",
            "rel": ["Validity", "Equivalence"],
            "paragraphs": [
                "When a straight **transversal** intersects two **parallel lines** (marked with matching feather arrows `>`), eight angles lock into exact equality or supplementary pairs:",
                "\u2022 **Corresponding angles** (matching 'F'-positions) are **equal**.\n\u2022 **Alternate interior angles** (opposite sides between parallel lines, 'Z'-positions) are **equal**.\n\u2022 **Co-interior (allied) angles** (same side between parallel lines, 'C'-positions) are **supplementary (`sum = 180\u00b0`)**.\n*(In Criterion C, always write the formal mathematical name\u2014'alternate angles', never just 'Z-angle'!)*",
            ],
            "worked_examples": [
                {
                    "title": "Multi-Step Angle Chasing Across Parallel Lines",
                    "problem": "Parallel rails `L_1 \u2225 L_2` are cut by transversal `T` at `64\u00b0`. Find the alternate interior angle `p` and the co-interior angle `q`, stating formal reasons.",
                    "steps": [
                        ("Alternate angle", "p = 64\u00b0  (alternate interior angles, L_1 \u2225 L_2)", "Equal angles"),
                        ("Co-interior angle", "q = 180\u00b0 - 64\u00b0 = 116\u00b0  (co-interior angles, L_1 \u2225 L_2)", "Supplementary"),
                    ],
                    "answer": "`p = 64\u00b0`, `q = 116\u00b0`",
                    "diag_fn": D.angle_figure,
                    "diag_h": 60,
                    "diag_kwargs": {"mode": "parallel", "labels": ("64\u00b0", "p")},
                },
            ],
        },
        {
            "num": "9.3",
            "title": "Triangles, Quadrilateral Hierarchies & Polygon Angle Theorems",
            "crit": "A, B, C",
            "rel": ["Form", "Generalization"],
            "paragraphs": [
                "Extending one side of a triangle creates an **exterior angle** `e`. Since `e + c = 180\u00b0` (straight line) and `a + b + c = 180\u00b0` (triangle sum), we deduce **`e = a + b`**: *an exterior angle of a triangle equals the sum of the two opposite interior angles*!",
                "Slicing any convex `n`-gon from one vertex into **`(n - 2)` triangles** proves that its interior angles sum to **`S_n = (n - 2) \u00d7 180\u00b0`**, while walking once around its perimeter turns through one full revolution, so **exterior angles of any convex polygon sum to `360\u00b0`**! For a **regular `n`-gon**, each exterior angle is `360\u00b0/n` and each interior angle is `180\u00b0 - 360\u00b0/n`.",
            ],
            "key_idea": ("Inclusive Quadrilateral Hierarchy", [
                "A **square** is a special **rectangle** (all `90\u00b0`) AND a special **rhombus** (all `4` sides equal), and both are special **parallelograms** (`2` pairs of parallel sides)!",
                "Every convex quadrilateral (`n = 4`) has interior angle sum `(4 - 2) \u00d7 180\u00b0 = 360\u00b0`.",
            ]),
            "worked_examples": [
                {
                    "title": "Finding `n` of a Regular Polygon From One Interior Angle",
                    "problem": "Each interior angle of a regular polygon is `156\u00b0`. Find how many sides the polygon has.",
                    "steps": [
                        ("Find exterior angle first (fastest!)", "e = 180\u00b0 - 156\u00b0 = 24\u00b0", "Interior + exterior = 180\u00b0"),
                        ("Divide 360\u00b0 by exterior angle", "n = 360\u00b0 \u00f7 24\u00b0 = 15 sides", "Check: 13\u00d7180\u00b0/15 = 156\u00b0 \u2713"),
                    ],
                    "answer": "`15` sides (regular pentadecagon)",
                },
                {
                    "title": "Isosceles Triangle & Exterior Angle Reasoning",
                    "problem": "In `\u25b3ABC`, `AB = AC` and `\u2220BAC = 48\u00b0`. Side `BC` is extended to `D`. Find `\u2220ABC` and exterior `\u2220ACD`.",
                    "steps": [
                        ("Equal base angles opposite AB = AC", "\u2220ABC = \u2220ACB = (180\u00b0 - 48\u00b0) \u00f7 2 = 66\u00b0", "Isosceles base angles"),
                        ("Exterior angle at C", "\u2220ACD = 180\u00b0 - 66\u00b0 = 114\u00b0  (or 48\u00b0 + 66\u00b0 = 114\u00b0)", "Both theorems agree!"),
                    ],
                    "answer": "`\u2220ABC = 66\u00b0`, `\u2220ACD = 114\u00b0`",
                },
            ],
        },
        {
            "num": "9.4",
            "title": "Classical Ruler-and-Compass Constructions",
            "crit": "A, C",
            "rel": ["Space", "Validity"],
            "paragraphs": [
                "A **compass** transfers equal radii (`r`), turning circle intersections into congruent-rhombus proofs! Never erase your **construction arcs**—in MYP assessments, visible arcs *are* your geometric working.",
                "Four foundational constructions work by equilateral/rhombus symmetry: (1) **`SSS` triangle** (two arcs of radii `b` and `c` from endpoints of base `a`); (2) **`60\u00b0` angle** (equilateral triangle of equal radii); (3) **perpendicular bisector of `AB`** (equal-radius arcs `r > AB/2` from `A` and `B` form a rhombus whose diagonals bisect at `90\u00b0`); (4) **angle bisector** (equal steps along both rays + intersecting inner arcs form a symmetric kite).",
            ],
            "did_you_know": ("Euclid's *Elements* (c. 300 BCE)", "The first proposition in Book I of **Euclid's *Elements*** constructs an equilateral triangle on a given segment `AB` using two intersecting circles of radius `AB`\u2014the exact `60\u00b0` construction you perform today!"),
            "worked_examples": [
                {
                    "title": "Triangle Inequality & Valid `SSS` Construction Check",
                    "problem": "Can an `SSS` triangle be constructed with side lengths:  (a) `4 cm, 5 cm, 10 cm`?   (b) `5 cm, 7 cm, 9 cm`?",
                    "steps": [
                        ("Test Triangle Inequality a + b > c", "(a) 4 + 5 = 9 < 10 \u21d2 arcs from endpoints NEVER meet!", "Gap of 1 cm in the middle"),
                        ("Test (b)", "5 + 7 = 12 > 9 \u21d2 arcs intersect cleanly above & below base!", "Unique congruent triangle"),
                    ],
                    "answer": "(a) **Impossible** (`4 + 5 < 10`);  (b) **Valid** (`5 + 7 > 9`)",
                },
                {
                    "title": "Constructing `30\u00b0` and `45\u00b0` Without a Protractor",
                    "problem": "Explain step-by-step how to construct an exact `30\u00b0` angle using only an unmarked straightedge and compasses.",
                    "steps": [
                        ("Construct 60\u00b0 equilateral vertex", "Draw ray OA; arc centre O radius r meets OA at P; arc centre P radius r meets first arc at Q \u21d2 \u2220QOA = 60\u00b0", "OP = OQ = PQ = r"),
                        ("Bisect \u2220QOA", "Draw equal-radius arcs from P and Q meeting at R; draw ray OR \u21d2 \u2220ROA = 30\u00b0", "Leave all 4 arcs visible!"),
                    ],
                    "answer": "Construct `60\u00b0` equilateral arc intersection, then bisect to obtain `30\u00b0`.",
                    "diag_fn": D.compass_construction,
                    "diag_h": 60,
                    "diag_kwargs": {"kind": "bisector"},
                },
            ],
        },
    ],
    "challenge_spotlight": (
        "Why Only Three Regular Polygons Tile the Plane Alone",
        "For regular `n`-gons to meet edge-to-edge around a `360\u00b0` vertex with `k \u2265 3` copies, `(n-2)\u00d7180\u00b0/n` must divide `360\u00b0` evenly! Only **`n = 3` (`6 \u00d7 60\u00b0`)**, **`n = 4` (`4 \u00d7 90\u00b0`)**, and **`n = 6` (`3 \u00d7 120\u00b0`)** work—explaining why honeybees build hexagonal combs!",
    ),
    "mispractice": [
        {"title": "Using `(n \u00d7 180\u00b0)` Instead of `(n - 2) \u00d7 180\u00b0` for Polygon Sum", "work": ["Interior angle sum of a pentagon (n = 5):", "5 \u00d7 180\u00b0 = 900\u00b0."], "fix": "Line 2 error: a pentagon triangulates into `5 - 2 = 3` triangles \u2192 `3 \u00d7 180\u00b0 = 540\u00b0`."},
        {"title": "Treating Co-Interior Angles as Equal Instead of Supplementary", "work": ["Co-interior angle to 72\u00b0 between parallel lines:", "x = 72\u00b0."], "fix": "Line 2 error: co-interior angles sum to `180\u00b0` \u2192 `x = 180\u00b0 - 72\u00b0 = 108\u00b0`."},
        {"title": "Applying Parallel-Line Rules to Non-Parallel Lines", "work": ["Transversal cuts two unlabelled lines at 65\u00b0 and x:", "Alternate angles \u21d2 x = 65\u00b0."], "fix": "Line 2 error: alternate/corresponding equality holds **if and only if** the lines are parallel!"},
        {"title": "Dividing Interior Sum by `n` for an Irregular Polygon", "work": ["Hexagon has sum 720\u00b0, so angle A = 720\u00b0 \u00f7 6 = 120\u00b0."], "fix": "Line 1 error: individual angles equal `720\u00b0/n` **only** when the polygon is **regular** (equiangular)."},
        {"title": "Thinking Exterior Angle Means the `>180\u00b0` Reflex Angle Outside", "work": ["Regular square interior = 90\u00b0, so exterior = 360\u00b0 - 90\u00b0 = 270\u00b0."], "fix": "Line 1 error: a polygon's **exterior angle** is formed by extending one side straight (`180\u00b0 - interior = 90\u00b0`), not `360\u00b0 - interior`!"},
        {"title": "Erasing Compass Construction Arcs", "work": ["Draws bisector and rubs out all compass arcs for neatness."], "fix": "Construction arcs prove you used compasses rather than guessing with a ruler/protractor\u2014never erase them!"},
        {"title": "Changing Compass Radius Mid-Bisector", "work": ["Arc from A with radius 4 cm, then arc from B with radius 5 cm."], "fix": "Changing radius destroys rhombus symmetry so the line will not bisect `AB` perpendicularly."},
        {"title": "Reading the Wrong Scale on a Dual Protractor", "work": ["Measures clearly acute angle and writes 135\u00b0."], "fix": "Always classify acute (`<90\u00b0`) vs obtuse (`>90\u00b0`) *before* reading inner vs outer protractor rings (`45\u00b0`, not `135\u00b0`)."},
    ],
    "applications": {
        "title": "Bridge Warren Trusses, Honeycomb Geometry, Carpentry Mitres & Solar Tilt",
        "intro": "Civil engineers triangulate bridge trusses because a triangle's angles are rigid once its three side lengths (`SSS`) are fixed, whereas an unbraced quadrilateral shears freely into a non-rectangular parallelogram!",
        "diag_fn": D.angle_figure,
        "diag_h": 58,
        "diag_kwargs": {"mode": "ext_angle", "labels": ("60\u00b0", "60\u00b0", "120\u00b0")},
        "diag_caption": "Equilateral Warren-truss nodes distribute loads along rigid 60\u00b0 triangles with 120\u00b0 exterior supplements.",
        "subject_links": [
            "**Design & Civil Engineering:** Rigid triangulated roof/bridge trusses and picture-frame `45\u00b0` mitre cuts.",
            "**Visual Arts:** Islamic *girih* star-and-polygon tilings (`10`-fold and `12`-fold symmetry).",
            "**Sciences (Physics & Chemistry):** Law of reflection (`\u03b8_i = \u03b8_r`) and molecular bond angles (`109.5\u00b0, 120\u00b0, 180\u00b0`).",
        ],
    },
    "atl_service": {
        "atl_category": "Communication Skills",
        "atl_title": "Every Geometric Calculation Needs Its Formal Reason in Parentheses",
        "atl_text": "Train yourself to write `x = 118\u00b0 (co-interior angles, AB \u2225 CD)` rather than bare numbers. Naming the exact geometric property transforms angle-finding from guesswork into deductive communication.",
        "service_title": "Campus Wheelchair-Ramp & Stair-Handrail Safety Angle Survey",
        "service_text": "Use clinometers and parallel-line geometry to audit ramp inclinations and handrail alignments around school entrances against accessibility codes (`\u2264 4.8\u00b0` or `1:12` gradient).",
    },
    "close": {
        "summary": [
            "Straight line `= 180\u00b0`; full point `= 360\u00b0`; vertically opposite angles are equal.",
            "Across parallel lines: **corresponding** (`=`), **alternate** (`=`), **co-interior** (`sum = 180\u00b0`).",
            "Triangle interior sum `= 180\u00b0`; exterior angle `= ` sum of opposite two interior angles.",
            "Convex `n`-gon interior sum `= (n - 2) \u00d7 180\u00b0`; exterior sum `= 360\u00b0`.",
            "Keep all compass arcs visible in perpendicular bisector, angle bisector, `60\u00b0`, and `SSS` constructions.",
        ],
        "glossary": [
            ["Supplementary / Complementary", "Angle pairs summing to `180\u00b0` / summing to `90\u00b0`."],
            ["Vertically opposite angles", "Equal non-adjacent angles formed where two straight lines intersect."],
            ["Transversal", "A line intersecting two or more other lines at distinct points."],
            ["Alternate / Corresponding", "Equal angle pairs formed when a transversal cuts parallel lines."],
            ["Co-interior (Allied) angles", "Supplementary (`180\u00b0`) interior angles on the same side of a transversal between parallel lines."],
            ["Regular polygon", "A polygon that is both equilateral (equal sides) and equiangular (equal angles)."],
            ["Exterior angle", "The angle between one side of a polygon and the straight extension of an adjacent side."],
            ["Perpendicular bisector", "The line meeting segment `AB` at `90\u00b0` through its midpoint (locus equidistant from `A` and `B`)."],
        ],
        "reflections": [
            "**Factual:** Why is `n = 360\u00b0 / exterior` faster than solving `(n-2)\u00d7180\u00b0/n = interior`?",
            "**Conceptual:** Why is a triangle rigid under `SSS`, whereas four hinged rods of fixed lengths can flex into infinitely many parallelograms/rhombuses?",
            "**Debatable:** On Earth's curved spherical surface, a triangle bounded by the Equator and two meridians `90\u00b0` apart has **three `90\u00b0` angles (`270\u00b0` total!)**. Does that make Euclid wrong?",
        ],
        "next_note": "In **Chapter 10 (*Perimeter, Area, 3D Solids, Nets, Surface Area and Volume*)**, we measure 1D boundaries, 2D areas and 3D capacities of the shapes we have just constructed; Chapter 11 then places those figures onto the `4`-quadrant Cartesian plane.",
    },
}

_QPACK = build_chapter_qpack(9)
ANSWERS = build_answers_table(SPEC, _QPACK)
GLOSSARY = SPEC["close"]["glossary"]


def build(bk):
    assemble_chapter(bk, SPEC, _QPACK)
