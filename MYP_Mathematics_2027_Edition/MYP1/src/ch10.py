"""MYP 1 Chapter 10: Coordinates, Symmetry, Perimeter, Area and Volume."""
import diagrams as D
from chapter_builder import assemble_chapter, build_answers_table
from qgen_myp1 import build_chapter_qpack

SPEC = {
    "topic_short": "coordinates, symmetry, area and prism volume",
    "unit_test_min": 40,
    "meta": {
        "chapter_no": 10,
        "branch": "Geometry and Trigonometry",
        "kicker": "Branch \u00b7 Geometry & Trig \u00b7 Spatial Mensuration",
        "title": "Coordinates, Symmetry, Perimeter, Area and Volume",
        "title_lines": ["Coordinates, Symmetry,", "Perimeter, Area and Volume"],
        "lead": "Marrying Descartes' four-quadrant coordinate plane with reflection/rotational symmetry, 2D dissection proofs, and 3D prism capacity for sustainable design.",
        "soi": "Spatial relationships between coordinates, symmetry, boundaries, and cross-sections enable efficient measurement and sustainable resource modelling.",
        "key_concept": "Relationships",
        "related": ["Measurement", "Space", "Models"],
        "global_context": "Globalization and sustainability",
        "lens": "Urban Design, Packaging & Water Conservation",
        "factual": "How are coordinates, symmetry orders, perimeters, areas of polygons, and surface areas/volumes of prisms calculated?",
        "conceptual": "Why do area units scale by `100^2 = 10,000` (`1 m^2 = 10,000 cm^2`) and volume units by `100^3 = 1,000,000` when `1 m = 100 cm`?",
        "debatable": "Should packaging laws tax excess surface-area-to-volume ratios to curb global plastic and cardboard waste?",
        "objectives": [
            "Plot and interpret coordinates `(x, y)` in all four quadrants, find midpoints, and reflect points across `x`- and `y`-axes.",
            "Identify lines of reflection symmetry and order of rotational symmetry (`\u2265 1`) across 2D shapes.",
            "Derive and apply perimeter and area formulae for rectangles, parallelograms (`bh`), triangles (`(1/2)bh`), and compound shapes.",
            "Draw 2D nets and calculate total surface area and volume (`V = A_{cross} \u00d7 L`) of cuboids and triangular prisms.",
        ],
        "opener_art": D.opener_ch10,
        "art_caption": "Four-quadrant Cartesian polygon reflection alongside compound L-shape mensuration.",
    },
    "before_you_start": {
        "prereq_ref": "MYP 1 Chapters 1, 2 & 9 (Signed Scales, Metric Units & Polygons)",
        "intro": "Activate negative number scales from Chapter 2 and polygon properties from Chapter 9 before measuring 2D and 3D space.",
        "diag_fn": D.coord_grid,
        "diag_h": 62,
        "diag_kwargs": {"xlim": (-4, 4), "ylim": (-3, 3), "points": [(-3, 2, "P(-3,2)"), (3, 2, "Q(3,2)"), (2, -2, "R(2,-2)")], "mirror_axis": "y"},
        "diag_caption": "Orthogonal x- and y-axes divide the plane into Quadrants I (+,+), II (-,+), III (-,-), and IV (+,-).",
    },
    "explore": {
        "title": "Shearing a Parallelogram Into an Exact Rectangle",
        "scenario": "Draw a parallelogram of base `b = 8 cm`, perpendicular height `h = 5 cm`, and slant edge `s = 6 cm` on grid card. Slice straight along the perpendicular altitude from one top vertex and slide that right-angled triangle to the opposite end!",
        "diag_fn": D.mensuration_shape,
        "diag_h": 60,
        "diag_kwargs": {"kind": "parallelogram", "dims": ("8 cm", "5 cm", "6 cm")},
        "diag_caption": "Translating the right-triangle offcut turns the parallelogram into an exact 8 cm \u00d7 5 cm rectangle.",
        "steps": [
            "Verify that no card was thrown away or added during the cut-and-slide dissection (**conservation of area**).",
            "What are the width and height of the resulting rectangle, and why does slant side `6 cm` NOT appear in the area?",
            "Now slice your original `b \u00d7 h` parallelogram along one diagonal into **two congruent triangles**.",
            "Deduce the area formula of **every** triangle of base `b` and perpendicular altitude `h`!",
        ],
        "discovery": "Cut-and-slide dissection proves **`A_{parallelogram} = b \u00d7 h`** (using perpendicular height `h`, never slant `s`!), and halving along a diagonal proves **`A_{triangle} = (1/2) b \u00d7 h`**!",
    },
    "sections": [
        {
            "num": "10.1",
            "title": "The Four-Quadrant Cartesian Plane & Symmetry",
            "crit": "A, C",
            "rel": ["Space", "Representation"],
            "paragraphs": [
                "Every point `P` in the **Cartesian plane** is located by an **ordered pair** `(x, y)`: first move horizontally `x` along the `x`-axis from the **origin** `(0, 0)`, then vertically `y` parallel to the `y`-axis. Reflecting `(x, y)` in the **`x`-axis** flips the vertical sign to `(x, -y)`; reflecting in the **`y`-axis** flips the horizontal sign to `(-x, y)`. The midpoint between `(x_1, y_1)` and `(x_2, y_2)` averages each coordinate: `M = ((x_1+x_2)/2, (y_1+y_2)/2)`.",
                "A 2D figure has **line (reflection) symmetry** across every mirror line folding one half onto the other, and **rotational symmetry of order `k`** (`k \u2265 1`) if it coincides with its starting outline `k` times during one `360\u00b0` turn (`order 1` means *no* non-trivial rotational symmetry, e.g., a general parallelogram has **`0` lines** of symmetry yet **rotational order `2`**!).",
            ],
            "worked_examples": [
                {
                    "title": "Missing Rectangle Vertex, Midpoint & Axis Reflection",
                    "problem": "Three vertices of axis-aligned rectangle `ABCD` are `A(-3, 4)`, `B(5, 4)`, and `C(5, -2)`. Find `D`, the centre `M` of the rectangle, and the reflection of `A` in the `x`-axis.",
                    "steps": [
                        ("Match x of A and y of C", "D = (-3, -2)", "Vertical side AD, horizontal DC"),
                        ("Midpoint of diagonal AC", "M = ((-3 + 5)/2, (4 + (-2))/2) = (1, 1)", "Diagonals bisect each other"),
                        ("Reflect A(-3, 4) across x-axis", "(x, -y) = (-3, -4)", "Horizontal x stays -3"),
                    ],
                    "answer": "`D(-3, -2)`, centre `M(1, 1)`, reflection `(-3, -4)`",
                },
            ],
        },
        {
            "num": "10.2",
            "title": "Perimeter & Area of Rectangles, Parallelograms, Triangles & Compound Shapes",
            "crit": "A, C",
            "rel": ["Measurement", "Equivalence"],
            "paragraphs": [
                "**Perimeter** measures the 1D total boundary length (`cm, m, km`), whereas **area** counts 2D unit squares (`cm^2, m^2, km^2`, with `1 hectare (ha) = 10,000 m^2`). Always verify that **base `b` and altitude `h` meet at `90\u00b0`** before computing `bh` or `(1/2)bh`!",
                "For **compound rectilinear shapes** (L-, T-, or U-shapes), first deduce any unlabelled edge lengths using horizontal/vertical totals, then either **split** into non-overlapping rectangles/triangles or **subtract** a cutout from an enclosing bounding rectangle.",
            ],
            "why_it_works": (
                "Why Square & Cubic Metric Conversions Square & Cube the Scale Factor",
                "Because `1 m = 100 cm`, a `1 m \u00d7 1 m` square contains `100 \u00d7 100 = 10,000 cm^2` (NOT `100 cm^2`!), and a `1 m \u00d7 1 m \u00d7 1 m` cube contains `100 \u00d7 100 \u00d7 100 = 1,000,000 cm^3 = 1,000 L`!",
            ),
            "worked_examples": [
                {
                    "title": "Compound L-Shape Perimeter & Area",
                    "problem": "An L-shaped solar deck has outer width `12 m`, outer height `9 m`, left wing width `5 m`, and bottom wing height `4 m`. Find its perimeter and total area.",
                    "steps": [
                        ("Find inner step edges", "Inner horizontal = 12 - 5 = 7 m;  inner vertical = 9 - 4 = 5 m", "Sum of parts = outer"),
                        ("Compute perimeter", "P = 12 + 9 + 5 + 5 + 7 + 4 = 42 m  (equals 2(12 + 9)!)", "All 6 boundary edges"),
                        ("Split into two rectangles", "A = (12 \u00d7 4) + (5 \u00d7 5) = 48 + 25 = 73 m^2", "Check by subtraction: 108 - 35 = 73 \u2713"),
                    ],
                    "answer": "Perimeter `= 42 m`; Area `= 73 m^2`",
                    "diag_fn": D.mensuration_shape,
                    "diag_h": 62,
                    "diag_kwargs": {"kind": "L_shape", "dims": ("12 m", "9 m", "5 m", "4 m")},
                },
                {
                    "title": "Working Backwards From Triangle Area to Altitude",
                    "problem": "A triangular garden bed has area `54 m^2` and base `12 m`. Calculate its perpendicular height `h`.",
                    "steps": [
                        ("Substitute into A = (1/2)bh", "54 = (1/2) \u00d7 12 \u00d7 h \u21d2 54 = 6h", "Simplify 1/2 \u00d7 12 = 6"),
                        ("Solve for h", "h = 54 \u00f7 6 = 9 m", "Check: 0.5 \u00d7 12 \u00d7 9 = 54 \u2713"),
                    ],
                    "answer": "`h = 9 m`",
                },
            ],
        },
        {
            "num": "10.3",
            "title": "2D Nets & Total Surface Area of Cuboids and Prisms",
            "crit": "A, C",
            "rel": ["Space", "Representation"],
            "paragraphs": [
                "Unfolding all faces of a 3D polyhedron flat without overlap creates a **net**, making **total surface area (`TSA`)** transparent: for a closed cuboid of dimensions `l \u00d7 w \u00d7 h`, three congruent pairs of rectangular faces give **`TSA = 2(lw + lh + wh)`**.",
                "For a **triangular prism**, sum the **`2` congruent triangular end-faces** plus the **`3` rectangular lateral faces** (whose widths equal the three sides of the triangle!). Always read carefully whether a real-world tank or box is **closed** (`6` cuboid faces) or **open-topped** (`5` faces: `lw + 2lh + 2wh`).",
            ],
            "worked_examples": [
                {
                    "title": "Total Surface Area of a Triangular Prism",
                    "problem": "A right-angled triangular prism has triangular cross-section sides `6 cm, 8 cm, 10 cm` (`6 \u22a5 8`) and length `15 cm`. Find its total surface area.",
                    "steps": [
                        ("Two triangular ends", "2 \u00d7 [(1/2) \u00d7 6 \u00d7 8] = 2 \u00d7 24 = 48 cm^2", "Front and back triangles"),
                        ("Three rectangular faces", "(6 + 8 + 10) \u00d7 15 = 24 \u00d7 15 = 360 cm^2", "Perimeter_{tri} \u00d7 length"),
                        ("Sum all 5 faces", "TSA = 48 + 360 = 408 cm^2", "Complete outer skin"),
                    ],
                    "answer": "`408 cm^2`",
                },
            ],
        },
        {
            "num": "10.4",
            "title": "Volume & Liquid Capacity of Prisms (`V = A_{cross} \u00d7 L`)",
            "crit": "A, D",
            "rel": ["Measurement", "Models"],
            "paragraphs": [
                "A **prism** has an identical uniform cross-section along its entire length `L`. Stacking `L` unit layers of cross-sectional area `A_{cross}` establishes the universal prism formula: **`V = A_{cross} \u00d7 L`** (for a cuboid, `A_{cross} = lw`, giving `V = lwh`).",
                "In water-harvesting and chemistry, bridge solid volume to liquid **capacity** via two exact identities: **`1 cm^3 = 1 mL`** (`1,000 cm^3 = 1 L`) and **`1 m^3 = 1,000 L`**.",
            ],
            "worked_examples": [
                {
                    "title": "Prism Volume & Capacity in Litres",
                    "problem": "A rainwater trough has a triangular cross-section of base `80 cm` and depth `50 cm`, and length `2.5 m`. Find its maximum capacity in litres.",
                    "steps": [
                        ("Unify all units to cm", "2.5 m = 250 cm", "Never mix cm and m!"),
                        ("Cross-sectional area", "A_{cross} = (1/2) \u00d7 80 \u00d7 50 = 2,000 cm^2", "Triangle end"),
                        ("Volume & litres", "V = 2,000 \u00d7 250 = 500,000 cm^3 = 500 L", "Divide cm^3 by 1,000 for L"),
                    ],
                    "answer": "`500` litres",
                    "diag_fn": D.mensuration_shape,
                    "diag_h": 58,
                    "diag_kwargs": {"kind": "tri_prism", "dims": ("80 cm", "50 cm", "250 cm")},
                },
                {
                    "title": "Water-Level Rise When Submerging a Solid Block",
                    "problem": "A rectangular aquarium of base `40 cm \u00d7 25 cm` contains water `18 cm` deep. A solid stone cube of edge `10 cm` is submerged completely. Find the new water depth.",
                    "steps": [
                        ("Displaced volume = cube volume", "V_{cube} = 10^3 = 1,000 cm^3", "Archimedes' displacement"),
                        ("Divide by tank base area", "\u0394h = 1,000 \u00f7 (40 \u00d7 25) = 1,000 \u00f7 1,000 = 1 cm", "Base area = 1,000 cm^2"),
                        ("Add to initial depth", "18 + 1 = 19 cm", "New water height"),
                    ],
                    "answer": "`19 cm`",
                },
            ],
        },
    ],
    "challenge_spotlight": (
        "Why Elephants Have Huge Ears & Cells Stay Microscopic",
        "Doubling every dimension of a solid scales surface area by `2^2 = 4` (`TSA`) while scaling volume/heat generation by `2^3 = 8` (`V`)! Large animals therefore need extra radiator surface area, whereas packaging engineers minimise `TSA / V` using near-cubic boxes.",
    ),
    "mispractice": [
        {"title": "Swapping `(x, y)` Order When Plotting `(0, -4)`", "work": ["Plot (0, -4):", "Marks 4 units left on the horizontal x-axis."], "fix": "Line 2 error: `(0, -4)` has `x = 0` (no horizontal move) and `y = -4` (`4` units **down** on the `y`-axis)!"},
        {"title": "Multiplying Base by Slant Edge in Parallelogram Area", "work": ["Parallelogram base 10 cm, slant 7 cm, perp height 5 cm:", "Area = 10 \u00d7 7 = 70 cm^2."], "fix": "Line 2 error: area requires **perpendicular** height `5 cm` \u2192 `10 \u00d7 5 = 50 cm^2`."},
        {"title": "Forgetting `1/2` in Triangle Area", "work": ["Triangle base 9 m, height 6 m:", "Area = 9 \u00d7 6 = 54 m^2."], "fix": "Line 2 error: `A = (1/2) \u00d7 9 \u00d7 6 = 27 m^2` (`54 m^2` is the enclosing parallelogram)."},
        {"title": "Converting `3 m^2 = 300 cm^2` Using Linear `100`", "work": ["Convert 3 m^2 to cm^2:", "3 \u00d7 100 = 300 cm^2."], "fix": "Line 2 error: `1 m^2 = 100 \u00d7 100 = 10,000 cm^2` \u2192 `3 m^2 = 30,000 cm^2`."},
        {"title": "Including Internal Split Lines in Compound Perimeter", "work": ["Splits L-shape with a 5 m dotted line and adds 5 m to perimeter."], "fix": "Perimeter measures **outer boundary edges only**; internal construction lines are never part of the perimeter!"},
        {"title": "Saying a Non-Square Rectangle Has `4` Lines of Symmetry", "work": ["Diagonals of a 6\u00d74 rectangle cut it in half, so 4 mirror lines."], "fix": "Equal area `\u2260` mirror reflection! Folding a non-square rectangle along its diagonal makes corners miss; it has **`2`** lines of symmetry."},
        {"title": "Saying Rotational Order `0` Instead of Order `1`", "work": ["Scalene triangle has rotational symmetry order 0."], "fix": "Every figure matches itself at `360\u00b0`, so minimum rotational symmetry order is **`1`**, never `0`."},
        {"title": "Forgetting the Factor `2` in Cuboid Surface Area", "work": ["Cuboid 5 \u00d7 4 \u00d7 3 cm:", "SA = 20 + 15 + 12 = 47 cm^2."], "fix": "Line 2 error: a closed cuboid has **pairs** of opposite faces \u2192 `2 \u00d7 47 = 94 cm^2`."},
    ],
    "applications": {
        "title": "Sustainable Packaging, Rainwater Harvesting, GIS Coordinates & Solar Roofs",
        "intro": "Urban planners map green-roof areas on Cartesian GIS grids, rainwater engineers size `m^3` cisterns from roof catchment areas (`Volume = Area \u00d7 Rainfall depth`), and eco-designers minimise cardboard `TSA` per litre of product.",
        "diag_fn": D.mensuration_shape,
        "diag_h": 60,
        "diag_kwargs": {"kind": "net_cuboid", "dims": ("6m", "4m", "2m")},
        "diag_caption": "Unfolded cuboid net verifying floor + 4 walls + lid surface area.",
        "subject_links": [
            "**Sciences (Biology & Physics):** Cell surface-area-to-volume diffusion limits and Archimedes volume displacement.",
            "**Individuals & Societies (Geography):** Latitude/longitude grid references and catchment hydrology.",
            "**Design:** Sheet-metal & cardboard die-cut nets minimising offcut waste.",
        ],
    },
    "atl_service": {
        "atl_category": "Research & Thinking Skills",
        "atl_title": "Dimensional Consistency Check (`m` vs `m^2` vs `m^3`)",
        "atl_text": "Check the physical dimension of every formula! Adding lengths (`l + w`) gives 1D `m`; multiplying two lengths (`bh`) gives 2D `m^2`; multiplying an area by a length (`A \u00d7 L`) gives 3D `m^3`. If a candidate area formula has three lengths multiplied, it is guaranteed wrong!",
        "service_title": "School Rooftop Rainwater-Harvesting Feasibility Study",
        "service_text": "Measure a school building's rectangular footprint (`m^2`), multiply by local annual rainfall (`mm`, noting `1 mm` on `1 m^2 = 1 L`!), and propose an appropriately sized prism storage tank for watering campus gardens.",
    },
    "close": {
        "summary": [
            "Cartesian `(x, y)`: horizontal `x` then vertical `y`; reflection in `x`-axis `\u2192 (x,-y)`, in `y`-axis `\u2192 (-x,y)`.",
            "Line symmetry counts mirror axes (`\u2265 0`); rotational symmetry counts coincidences per `360\u00b0` (`\u2265 1`).",
            "`A_{rect} = lw`, `A_{para} = bh`, `A_{tri} = (1/2)bh` (always using perpendicular height `h`!).",
            "`TSA_{cuboid} = 2(lw + lh + wh)`; `V_{prism} = A_{cross} \u00d7 L`; `1 m^2 = 10,000 cm^2`; `1 m^3 = 1,000 L`.",
        ],
        "glossary": [
            ["Cartesian plane", "Two perpendicular signed number lines (`x`- and `y`-axes) intersecting at origin `(0,0)`."],
            ["Quadrant", "One of the four regions (`I, II, III, IV`) divided by the coordinate axes."],
            ["Line of symmetry", "A mirror axis across which a figure reflects onto itself."],
            ["Order of rotational symmetry", "How many times (`\u2265 1`) a shape matches its outline during one `360\u00b0` rotation."],
            ["Perpendicular height (`h`)", "Shortest altitude measured at `90\u00b0` to the chosen base."],
            ["Net", "A 2D arrangement of polygons that folds along shared edges to form a 3D solid."],
            ["Prism", "A 3D solid with two congruent parallel polygon ends and a uniform cross-section throughout."],
            ["Capacity", "Internal fluid volume measured in `mL` (`= cm^3`) or `L` (`= 1,000 cm^3`)."],
        ],
        "reflections": [
            "**Factual:** Why does `1 mm` of rain falling on `1 m^2` of flat roof collect `1` exact litre of water?",
            "**Conceptual:** How does `V = A_{cross} \u00d7 L` unify cuboids, triangular prisms, L-shaped prisms, and (in MYP 2) cylinders?",
            "**Debatable:** Should municipal building codes mandate rainwater cisterns proportional to roof area on all new schools?",
        ],
        "next_note": "In **Chapter 11 (*Sets, Venn Diagrams and Data Representation*)**, we enter **Statistics and Probability**, organising logical classifications and empirical data.",
    },
}

_QPACK = build_chapter_qpack(10)
ANSWERS = build_answers_table(SPEC, _QPACK)
GLOSSARY = SPEC["close"]["glossary"]


def build(bk):
    assemble_chapter(bk, SPEC, _QPACK)
