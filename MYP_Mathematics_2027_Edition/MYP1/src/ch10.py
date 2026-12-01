"""MYP Mathematics 1 — Chapter 10: Perimeter, Area, 3D Solids, Nets, Surface Area and Volume."""
import diagrams as D
from qgen_myp1 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 10,
    "branch": "Geometry and Trigonometry",
    "unit_title": "2D Mensuration, 3D Polyhedra, Nets & Prism Capacity",
    "title": "Perimeter, Area, 3D Solids, Nets, Surface Area and Volume",
    "kicker": "GEOMETRY & TRIG  \u00b7  YEAR 1  \u00b7  2D AREA, 3D NETS & PRISM VOLUME",
    "key_concept": "Form",
    "related_concepts": "Space, Quantity, Equivalence",
    "global_context": "Globalization and sustainability",
    "exploration": "consumption, conservation, natural resources and public goods",
    "soi": "Unfolding three-dimensional forms into equivalent flat nets links spatial surface area and volume quantities to responsible resource conservation.",
    "factual": "How are perimeter, polygon area, polyhedron nets, surface area, and prism volume and capacity calculated?",
    "conceptual": "Why can two containers enclose the exact same volume quantity in space while requiring very different surface-area forms?",
    "debatable": "Should manufacturers face limits on wasteful packaging forms whose surface-area-to-volume ratio wastes natural resources?",
    "concept_link": "Dissecting polygons and unfolding 3D **forms** into nets preserve area **equivalence**, letting us compare **space** and material **quantity** directly.",
    "gc_link": "Within **Globalization and sustainability** (*consumption, conservation, natural resources and public goods*), minimising packaging surface area cuts cardboard and plastic waste.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (dissection & net visualisation) & Self-management (square/cubic unit discipline)",
    "intro": (
        "How much sheet aluminium wraps a solar food dryer, and how many litres of rainwater can a school courtyard "
        "trough store? This dedicated **Mensuration & 3D Solids** chapter develops **metric length/area/volume unit "
        "scaling (`1 m^2 = 10,000 cm^2`, `1 m^3 = 1,000 L`)**, **perimeter and dissection area proofs** for rectangles, "
        "parallelograms (`bh`), triangles (`1/2 bh`), and compound `L`-shapes, **3D polyhedra (`F, E, V`) and 2D nets**, "
        "and **total surface area and volume (`V = A_{cross} \u00d7 L`)** of cuboids and prisms."
    ),
    "objectives": [
        "Convert between metric length, area (`mm^2, cm^2, m^2, ha`), and volume/capacity (`cm^3, m^3, mL, L`) units.",
        "Derive and calculate **perimeter and area** of rectangles, parallelograms, triangles, and compound rectilinear shapes.",
        "Classify **3D solids** (`prisms, pyramids, cylinders, cones, spheres`), verify `V - E + F = 2` on polyhedra, and draw **2D nets**.",
        "Calculate **total surface area (`TSA`)** and **volume (`V = A_{cross} \u00d7 L`)** of cuboids and triangular/L-shaped prisms.",
    ],
    "prior": "MYP 1 Chapters 1, 5 & 9 (Metric prefixes, fraction multiplication & perpendicular lines/polygons)",
    "warmup_diag": lambda c, x, y, w, h: D.mensuration_shape(c, x, y, w, h, kind="L_shape", dims=("10 cm", "7 cm", "4 cm", "3 cm")),
    "warmup_diag_h": 60,
    "explore": {
        "title": "Shearing a Parallelogram Into an Exact Rectangle!",
        "intro": "Draw a parallelogram of base `b = 8 cm`, perpendicular height `h = 5 cm`, and slant edge `s = 6 cm`. Cut straight along the perpendicular height from a top corner and slide the right triangle to the opposite end!",
        "steps": [
            "Zero card was added or removed (**conservation of area**), and the shape is now an `8 cm \u00d7 5 cm` rectangle!",
            "Why does the `6 cm` slant edge disappear from the area formula (`A = 40 cm^2`, NOT `48 cm^2`)?",
            "Now cut the `b \u00d7 h` parallelogram along one diagonal into **two congruent triangles**!",
        ],
        "conjecture": "`A_{parallelogram} = b \u00d7 h` (`perpendicular height h!`), and halving along a diagonal proves **`A_{triangle} = (1/2) b \u00d7 h`** for every triangle!",
    },
    "sections": [
        {
            "num": "10.1",
            "title": "Perimeter, Square Units & Area of Rectangles, Parallelograms and Triangles",
            "Badge": "CRITERION A, C  \u2666  QUANTITY  \u2666  DISSECTION",
            "paragraphs": [
                "\u2022 **Perimeter** sums the 1D outer boundary (`cm, m, km`). **Area** counts 2D unit squares (`1 m = 100 cm \u21d2 1 m^2 = 100^2 = 10,000 cm^2`, and `1 hectare = 100 m \u00d7 100 m = 10,000 m^2`!).\n"
                "\u2022 **Core Area Formulae (`always require b \u22a5 h`):** Rectangle `A = lw`; Parallelogram `A = bh`; Triangle `A = (1/2)bh`.",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.mensuration_shape(c, x, y, w, h, kind="parallelogram", dims=("8 cm", "5 cm", "6 cm")),
                "h": 58,
                "cap": "Always multiply base b (8 cm) by perpendicular altitude h (5 cm), never slant side 6 cm.",
            },
        },
        {
            "num": "10.2",
            "title": "Compound Rectilinear Shapes (Split vs Cutout Subtraction)",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  COMPOUND AREA",
            "paragraphs": [
                "On any `L`-, `T`-, or `U`-shape, **find missing step edges FIRST** (`horizontal parts sum to total width; vertical parts sum to total height`), then compute area either by **splitting** into non-overlapping rectangles or **subtracting** the missing corner rectangle from the full bounding box!",
            ],
        },
        {
            "num": "10.3",
            "title": "3D Solids (`F, E, V`), 2D Nets & Surface Area of Cuboids and Prisms",
            "Badge": "CRITERION A, B, C  \u2666  SPACE  \u2666  POLYHEDRA & NETS",
            "paragraphs": [
                "Every convex polyhedron satisfies **Euler's Formula `V - E + F = 2`** (`e.g. cuboid: 8 - 12 + 6 = 2`; `triangular prism: 6 - 9 + 5 = 2`). Unfolding all faces flat without overlap forms a **2D net**:\n"
                "\u2022 **Closed Cuboid (`6` faces):** **`TSA = 2(lw + lh + wh)`** (`for an open-top box, omit one lw lid: lw + 2lh + 2wh`!).\n"
                "\u2022 **Triangular Prism (`5` faces):** `2` congruent triangular ends `+ 3` rectangular lateral faces (`perimeter_{tri} \u00d7 L`).",
            ],
        },
        {
            "num": "10.4",
            "title": "Volume of Prisms (`V = A_{cross} \u00d7 L`) & Metric Liquid Capacity",
            "Badge": "CRITERION A, D  \u2666  QUANTITY  \u2666  VOLUME & LITRES",
            "paragraphs": [
                "Every **prism** has an identical cross-section `A_{cross}` along its length `L`, so **`V = A_{cross} \u00d7 L`** (`cuboid: V = lwh`). Connect solid volume to liquid **capacity** with two exact anchors: **`1 cm^3 = 1 mL`** (`1,000 cm^3 = 1 L`) and **`1 m^3 = 1,000 L`**!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.mensuration_shape(c, x, y, w, h, kind="tri_prism", dims=("80 cm", "50 cm", "250 cm")),
                "h": 58,
                "cap": "Uniform triangular cross-section A_cross extruded through length L: V = A_cross \u00d7 L.",
            },
        },
    ],
    "worked_examples": [
        {
            "title": "Parallelogram & Triangle Area vs Slant-Side Distractor",
            "problem": "A parallelogram has base `14 cm`, slant side `9 cm`, and perpendicular height `6 cm`. Find its perimeter and area.",
            "steps": [
                ("Perimeter uses boundary sides", "`P = 2(14 + 9) = 46 cm`"),
                ("Area uses perpendicular height `6 cm`!", "`A = 14 \u00d7 6 = 84 cm^2`"),
            ],
            "answer": "`P = 46 cm`, `A = 84 cm^2`",
            "check": "`9 cm` slant is for perimeter; `6 cm` altitude is for area \u2713!",
        },
        {
            "title": "Compound `L`-Shape Missing Edges, Perimeter & Area",
            "problem": "An `L`-shaped patio has outer width `12 m`, outer height `9 m`, left arm width `5 m`, and bottom arm height `4 m`. Find its perimeter and area.",
            "steps": [
                ("Deduce inner step edges", "`12 - 5 = 7 m` horizontal; `9 - 4 = 5 m` vertical `\u21d2 P = 12+9+5+5+7+4 = 42 m`"),
                ("Split into two rectangles", "`(12 \u00d7 4) + (5 \u00d7 5) = 48 + 25 = 73 m^2`"),
            ],
            "answer": "`P = 42 m`, `A = 73 m^2`",
            "check": "Bounding-box check: `12 \u00d7 9 - 7 \u00d7 5 = 108 - 35 = 73 m^2` \u2713!",
        },
        {
            "title": "Working Backwards From Triangle Area to Height",
            "problem": "A triangular sail has area `54 m^2` and base `12 m`. Find its perpendicular height `h`.",
            "steps": [
                ("Substitute into `(1/2)bh = A`", "`(1/2)(12)h = 54 \u21d2 6h = 54`"),
                ("Divide by `6`", "`h = 9 m`"),
            ],
            "answer": "`h = 9 m`",
            "check": "`0.5 \u00d7 12 \u00d7 9 = 54 m^2` \u2713.",
        },
        {
            "title": "Euler's Polyhedron Check & Closed Cuboid Surface Area",
            "problem": "Verify `V - E + F = 2` for a pentagonal prism, and find `TSA` of a closed `8 cm \u00d7 5 cm \u00d7 3 cm` gift box.",
            "steps": [
                ("Pentagonal prism (`2` pentagons `+ 5` rectangles)", "`V = 10, E = 15, F = 7 \u21d2 10 - 15 + 7 = 2` \u2713"),
                ("Cuboid `TSA = 2(lw + lh + wh)`", "`2(40 + 24 + 15) = 2(79) = 158 cm^2`"),
            ],
            "answer": "`V - E + F = 2`; `TSA = 158 cm^2`",
            "check": "`6` faces summed in `3` opposite pairs \u2713.",
        },
        {
            "title": "Total Surface Area of a Right-Triangular Prism",
            "problem": "A ramp prism has right-triangular ends (`6 cm, 8 cm, 10 cm` with `6 \u22a5 8`) and length `15 cm`. Find its `TSA`.",
            "steps": [
                ("Two triangular ends", "`2 \u00d7 (1/2 \u00d7 6 \u00d7 8) = 48 cm^2`"),
                ("Three rectangular faces", "`(6 + 8 + 10) \u00d7 15 = 24 \u00d7 15 = 360 cm^2 \u21d2 TSA = 408 cm^2`"),
            ],
            "answer": "`408 cm^2`",
            "check": "All `5` net faces accounted for \u2713!",
        },
        {
            "title": "Rainwater Trough Prism Volume in Litres",
            "problem": "A trough has triangular cross-section (`base 80 cm`, `depth 50 cm`) and length `2.5 m`. Find its capacity in litres.",
            "steps": [
                ("Unify to `cm` (`2.5 m = 250 cm`)", "`A_{cross} = (1/2)(80)(50) = 2,000 cm^2`"),
                ("Multiply by `L` & convert `\u00f7 1,000`", "`V = 2,000 \u00d7 250 = 500,000 cm^3 = 500 L`"),
            ],
            "answer": "`500 L`",
            "check": "In `m`: `0.5(0.8)(0.5)(2.5) = 0.5 m^3 = 500 L` \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Converting `1 m^2 = 100 cm^2` Instead of `10,000 cm^2`!", "work": "`3.5 m^2 = 350 cm^2`.", "prompt": "A `1 m \u00d7 1 m` square is `100 cm \u00d7 100 cm`!", "fix": "Multiply by `100^2 = 10,000`: `35,000 cm^2`."},
        {"title": "Using Slant Side Instead of Perpendicular Height `h`!", "work": "Parallelogram `8 cm` base, `6 cm` slant `\u2192 A = 48 cm^2`.", "prompt": "Shearing changes slant without changing area!", "fix": "Always multiply base by **perpendicular height `h`**."},
        {"title": "Forgetting `1/2` in Triangle Area!", "work": "Triangle `b = 10, h = 7 \u2192 A = 70`.", "prompt": "`bh` is the enclosing parallelogram!", "fix": "`A = (1/2)(10)(7) = 35`."},
        {"title": "Omitting Unlabelled Step Edges in `L`-Shape Perimeter!", "work": "Added only the `4` printed numbers.", "prompt": "An `L`-shape has **`6` edges**, not `4`!", "fix": "Compute both missing step edges before summing all `6` sides."},
        {"title": "Using `lw + lh + wh` Instead of `2(lw + lh + wh)` for Closed Cuboid `TSA`!", "work": "Forgot to double the `3` face pairs.", "prompt": "A closed box has `6` faces (`top+bottom, front+back, left+right`)!", "fix": "Double the sum of the three distinct face areas."},
        {"title": "Counting `6` Faces on an Open-Top Water Tank!", "work": "Included a lid when the tank has no lid.", "prompt": "Read carefully whether the container is open or closed!", "fix": "Open-top cuboid has `5` faces: `lw + 2lh + 2wh`."},
        {"title": "Mixing `cm` and `m` Inside `V = A_{cross} \u00d7 L`!", "work": "`2,000 cm^2 \u00d7 2.5 m = 5,000`.", "prompt": "All lengths must share the **same unit** first!", "fix": "Convert `2.5 m = 250 cm` (or `cm^2 \u2192 m^2`) before multiplying."},
        {"title": "Saying Doubling Perimeter Automatically Doubles Area!", "work": "Scaled edges by `2 \u2192` area `\u00d7 2`.", "prompt": "Test a `3\u00d74` (`12`) vs `6\u00d78` (`48`) rectangle!", "fix": "Doubling all linear dimensions multiplies area by **`2^2 = 4`**!"},
    ],
    "challenge_spotlight": {
        "title": "Packaging Sustainability: Why Is a Cube the Most Material-Efficient Cuboid?",
        "problem": "Compare two `1,000 cm^3` (`1 L`) closed cardboard cartons: Carton A (`25 cm \u00d7 20 cm \u00d7 2 cm` flat tray) vs Carton B (`10 cm \u00d7 10 cm \u00d7 10 cm` cube). How much cardboard (`cm^2`) does the cube save?",
        "hint": "Compute `TSA = 2(lw + lh + wh)` for both `1,000 cm^3` boxes!",
        "solution_outline": "Carton A needs `2(500 + 50 + 40) = 1,180 cm^2`, whereas the `10\u00d710\u00d710` cube needs only **`600 cm^2`**—nearly **cutting cardboard waste in half** (`49%` saved) for the exact same `1 L` volume!",
    },
    "applications_title": "Rainwater Harvesting Cisterns, Eco-Packaging Nets, Solar Roof Arrays & Architecture",
    "idu": ("Design & Environmental Systems", "Designing folded flat-pack cardboard nets that minimise surface-area-to-volume waste while fitting shipping pallets."),
    "service": "Measuring school roof catchment area (`m^2`) and designing prism rainwater tanks (`L`) for dry-season garden irrigation.",
    "rubrics": default_rubrics(10, "Rainwater Catchment & Packaging Surface-Area Audit"),
    "summary": [
        "`1 m^2 = 10,000 cm^2`, `1 ha = 10,000 m^2`, `1 cm^3 = 1 mL`, `1 m^3 = 1,000 L`.",
        "Parallelogram `A = bh` and Triangle `A = (1/2)bh` with `b \u22a5 h`.",
        "Convex polyhedra obey `V - E + F = 2`; closed cuboid `TSA = 2(lw + lh + wh)`; prism `V = A_{cross} \u00d7 L`.",
    ],
    "glossary": [
        ("Net", "2D arrangement of polygons that folds along edges without overlap to form a 3D solid."),
        ("Prism", "3D solid with two congruent parallel polygon bases and uniform cross-section along its length."),
        ("Surface area (`TSA`)", "Total area of all outer faces of a 3D solid."),
        ("Capacity", "Internal liquid volume a container holds (`mL`, `L`)."),
    ],
    "reflections": [
        "Conceptual: Why do elephant ears have huge surface area (`\u221d k^2`) relative to thin volume, whereas arctic animals are compact?",
        "Debatable: Should supermarkets ban flat oversized trays whose `TSA / V` ratio exceeds twice that of a cube?",
        "Look Ahead: Chapter 11 places 2D figures onto compass maps and the 4-quadrant plane to translate, reflect, and rotate them!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
