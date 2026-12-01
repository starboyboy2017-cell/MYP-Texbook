"""MYP Mathematics 2 — Chapter 10: 3D Solids, Plans & Elevations, Surface Area and Volume of Prisms & Cylinders."""
import diagrams as D
from qgen_myp2 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 10,
    "branch": "Geometry and Trigonometry",
    "unit_title": "Three-Dimensional Space, Projections & Extrusions",
    "title": "3D Solids, Plans & Elevations, Surface Area and Volume of Prisms & Cylinders",
    "kicker": "GEOMETRY  \u00b7  EULER'S FORMULA, PLANS/ELEVATIONS & CYLINDERS",
    "key_concept": "Form",
    "related_concepts": "Space, Representation, Quantity",
    "global_context": "Globalization and sustainability",
    "exploration": "urban planning, strategy and infrastructure",
    "soi": "Orthogonal 2D representations and nets encode three-dimensional solid forms, enabling accurate material and capacity quantities in urban infrastructure.",
    "factual": "How do plans, elevations, isometric views, and nets determine the surface area, volume, and liquid capacity of prisms and cylinders?",
    "conceptual": "Why does multiplying any constant cross-sectional area by perpendicular length capture the exact spatial volume quantity of every prism and cylinder?",
    "debatable": "In dense urban infrastructure, should water tanks prioritise cylindrical strength and material efficiency over rectangular space-packing?",
    "concept_link": "Plans, elevations, and nets translate 3D **space** into flat **representations** so engineers can calculate exact surface and capacity **quantities** for any solid **form**.",
    "gc_link": "Connected to **Globalization and sustainability** (*urban planning, strategy and infrastructure*), rainwater cisterns, tunnels, and modular buildings depend on 3D mensuration.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (2D \u2194 3D spatial visualisation) & Self-management (systematic face accounting)",
    "intro": (
        "Extending Chapter 9's 2D circles and trapezia into 3D space, Chapter 10 explores convex polyhedra "
        "through **Euler's topological invariant (`V - E + F = 2`)**, translates between isometric 3D drawings and "
        "architectural **plan, front, and side elevations**, and derives the surface area (`2\u03c0r^2 + 2\u03c0rh`) and "
        "volume (`\u03c0r^2h`) of **cylinders** and general prisms."
    ),
    "objectives": [
        "Classify prisms, pyramids, and Platonic solids and verify Euler's polyhedron formula `V - E + F = 2`.",
        "Draw and interpret 2D nets and orthogonal projections (plan view, front elevation, side elevation) of 3D solids.",
        "Calculate the total surface area of general prisms (`2 A_{base} + P_{base} \u00b7 L`) and closed/open cylinders (`2\u03c0r^2 + 2\u03c0rh`).",
        "Compute volumes and capacities of cylinders (`V = \u03c0r^2h`), trapezoidal prisms, and composite 3D solids/pipes.",
    ],
    "prior": "MYP 1 Chapter 10 (Cuboids & triangular prisms) and MYP 2 Chapter 9 (`2\u03c0r`, `\u03c0r^2`, trapezia)",
    "warmup_diag": lambda c, x, y, w, h: D.mensuration_shape(c, x, y, w, h, kind="cylinder", dims=("r = 4 cm", "h = 10 cm")),
    "warmup_diag_h": 64,
    "explore": {
        "title": "Peeling the Label Off a Soup Can!",
        "intro": "Wrap a rectangular sheet of paper snugly around a cylindrical tin can of radius `r` and height `h`, mark the overlap seam, and unroll it flat.",
        "steps": [
            "What exact 2D shape is the unrolled curved side wall of the cylinder?",
            "Why must the horizontal width of that rectangle equal **`2\u03c0r`** (the circumference of the circular lid)?",
            "Combine the rectangle (`2\u03c0r \u00d7 h`) with the top and bottom circular discs (`2 \u00d7 \u03c0r^2`) to write `TSA`!",
        ],
        "conjecture": "Unrolling a closed cylinder reveals `2` circles (`2\u03c0r^2`) plus `1` rectangle of width `2\u03c0r` and height `h` (`2\u03c0rh`), proving `TSA = 2\u03c0r^2 + 2\u03c0rh = 2\u03c0r(r + h)`!",
    },
    "sections": [
        {
            "num": "10.1",
            "title": "Polyhedra, Prisms, Pyramids & Euler's Formula (`V - E + F = 2`)",
            "Badge": "CRITERION A, B  \u2666  FORM  \u2666  INVARIANCE",
            "paragraphs": [
                "A **polyhedron** is a closed 3D solid bounded solely by flat polygonal faces (so cones, spheres, and cylinders are curved 3D solids, not polyhedra). Remarkably, for **every** convex polyhedron, Leonhard Euler proved in 1750 that Vertices `V`, Edges `E`, and Faces `F` obey **`V - E + F = 2`**!",
                "For an `n`-gonal prism: `V = 2n`, `E = 3n`, `F = n + 2` (`2n - 3n + n + 2 = 2`). For an `n`-gonal pyramid: `V = n + 1`, `E = 2n`, `F = n + 1` (`2` again!).",
            ],
            "key_terms": [
                ("Euler's polyhedron formula", "`V - E + F = 2` for every convex polyhedron."),
                ("Orthogonal projection", "Perpendicular 2D views: **Plan** (top), **Front elevation**, **Side elevation**."),
            ],
        },
        {
            "num": "10.2",
            "title": "Nets, Isometric Sketches & Plan/Front/Side Elevations",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  SPACE",
            "paragraphs": [
                "Architects and CAD engineers communicate 3D buildings without perspective distortion using three perpendicular 2D projections: the **Plan** (looking straight down from above), the **Front elevation**, and the **Side elevation**. Hidden step changes in depth are drawn with dashed lines, while visible edges use solid lines.",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.mensuration_shape(c, x, y, w, h, kind="net_cuboid", dims=("8 cm", "5 cm", "3 cm")),
                "h": 62,
                "cap": "2D net unfolding all 6 rectangular faces of a 3D prism.",
            },
        },
        {
            "num": "10.3",
            "title": "Surface Area of General Prisms & Cylinders (`2\u03c0r^2 + 2\u03c0rh`)",
            "Badge": "CRITERION A, C  \u2666  QUANTITY  \u2666  NETS",
            "paragraphs": [
                "Unrolling all lateral rectangles of **any** right prism side-by-side forms one giant rectangle of width `P_{base}` (perimeter of the cross-section!) and height `L`: `TSA_{prism} = 2 A_{base} + P_{base} \u00d7 L`.",
                "For a cylinder (`A_{base} = \u03c0r^2`, `P_{base} = 2\u03c0r`, length `h`), that same master formula immediately gives `TSA_{closed} = 2\u03c0r^2 + 2\u03c0rh`! Read context carefully: an **open-top cup** has only **one** base (`\u03c0r^2 + 2\u03c0rh`), and an **open pipe** has **neither** (`CSA = 2\u03c0rh`).",
            ],
        },
        {
            "num": "10.4",
            "title": "Volume of Cylinders (`\u03c0r^2h`), Trapezoidal Prisms & Hollow Pipes",
            "Badge": "CRITERION A, D  \u2666  QUANTITY  \u2666  EXTRUSION",
            "paragraphs": [
                "Just like any uniform cross-section solid, extruding a circle of area `\u03c0r^2` through perpendicular height `h` sweeps out volume **`V = A_{cross} \u00d7 h = \u03c0r^2h`**.",
                "For a **hollow cylindrical pipe** (outer radius `R`, inner bore radius `r`, length `L`), extruding Chapter 9's annulus gives `V_{metal} = \u03c0(R^2 - r^2)L`.",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Closed vs Open-Top Cylinder Surface Area",
            "problem": "A cylindrical steel water tank (`r = 2 m`, `h = 3.5 m`) has a solid floor and curved wall, **without** a roof lid. Find the exterior steel area (`1` d.p.).",
            "steps": [
                ("Count circular bases (`1`, not `2`!)", "`A_{floor} = \u03c0(2^2) = 4\u03c0 m^2`"),
                ("Curved lateral wall `2\u03c0rh`", "`2\u03c0(2)(3.5) = 14\u03c0 m^2`"),
                ("Sum", "`4\u03c0 + 14\u03c0 = 18\u03c0 \u2248 56.5 m^2`"),
            ],
            "answer": "`18\u03c0 m^2 \u2248 56.5 m^2`",
            "check": "Closed tank would be `22\u03c0 \u2248 69.1 m^2` \u2713.",
        },
        {
            "title": "Cylinder Volume, Capacity & Reverse Height",
            "problem": "A cylindrical rain barrel of diameter `80 cm` must hold `300 L` of water. Find the minimum height `h` (`cm`, `1` d.p.).",
            "steps": [
                ("Convert `300 L` to `cm^3` & halve diameter", "`V = 300,000 cm^3`; `r = 40 cm`"),
                ("Solve `\u03c0(40^2)h = 300,000`", "`h = 300,000 / (1,600\u03c0) = 187.5 / \u03c0 \u2248 59.7 cm`"),
            ],
            "answer": "`h \u2248 59.7 cm`",
            "check": "`\u03c0(1600)(59.68) \u2248 300,000 cm^3 = 300 L` \u2713.",
        },
        {
            "title": "Trapezoidal Prism Swimming-Pool Volume",
            "problem": "A `25 m` swimming pool slopes steadily from `1.0 m` shallow end to `2.2 m` deep end and is `10 m` wide. How many litres of water fill it?",
            "steps": [
                ("Side elevation is a trapezium (`a=1.0, b=2.2, h=25`)!", "`A_{cross} = (1/2)(1.0 + 2.2)(25) = 40 m^2`"),
                ("Multiply by perpendicular width `10 m`", "`V = 40 \u00d7 10 = 400 m^3 = 400,000 L`"),
            ],
            "answer": "`400 m^3` (`400,000 L`)",
            "check": "Average depth `1.6 m \u00d7 25 m \u00d7 10 m = 400 m^3` \u2713.",
        },
        {
            "title": "Hollow Copper Pipe Volume & Mass",
            "problem": "A `2 m`-long copper pipe has outer diameter `4 cm`, inner bore diameter `3 cm`, and density `8.96 g/cm^3`. Find its mass in `kg` (`2` d.p.).",
            "steps": [
                ("Radii & length in `cm`", "`R = 2 cm`, `r = 1.5 cm`, `L = 200 cm`"),
                ("Annular volume `\u03c0(R^2 - r^2)L`", "`\u03c0(4 - 2.25)(200) = 350\u03c0 \u2248 1,099.56 cm^3`"),
                ("Mass `m = \u03c1V`", "`1,099.56 \u00d7 8.96 \u2248 9,852 g \u2248 9.85 kg`"),
            ],
            "answer": "`9.85 kg`",
            "check": "Combines Ch 2 density + Ch 8 annulus + Ch 9 extrusion \u2713.",
        },
        {
            "title": "Surface Area of a Triangular Prism",
            "problem": "A tent is a right triangular prism: cross-section has base `6 m`, height `4 m`, and two equal sloping roof edges `5 m` each; tent length is `8 m`. Find its total surface area (including groundsheet).",
            "steps": [
                ("Two triangular ends", "`2 \u00d7 (1/2)(6)(4) = 24 m^2`"),
                ("Lateral wrap `P_{base} \u00d7 L`", "`(6 + 5 + 5) \u00d7 8 = 16 \u00d7 8 = 128 m^2`"),
                ("Add", "`24 + 128 = 152 m^2`"),
            ],
            "answer": "`152 m^2`",
            "check": "Floor `48` + two roof panels `40 + 40` + two ends `24 = 152 m^2` \u2713.",
        },
        {
            "title": "Euler's Theorem on a Truncated Cube",
            "problem": "Slicing a tiny triangular corner off each of the `8` vertices of a cube creates a polyhedron with `14` faces (`6` octagons + `8` triangles) and `24` vertices. How many edges `E` does it have?",
            "steps": [
                ("Apply `V - E + F = 2`", "`24 - E + 14 = 2 \u21d2 E = 38 - 2 = 36` edges"),
            ],
            "answer": "`E = 36` edges",
            "check": "Original `12` cube edges + `3 \u00d7 8 = 24` new triangle edges `= 36` \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Using `2\u03c0r` Instead of `\u03c0r^2` in Cylinder Volume!", "work": "`V = 2\u03c0rh`.", "prompt": "Check units: `r \u00b7 h` is `cm^2` (area), NOT `cm^3` (volume)!", "fix": "`V = \u03c0r^2h`; `2\u03c0rh` is the curved lateral area."},
        {"title": "Counting `2` Lids on an Open Cup or `0`-Lid Pipe", "work": "Used `2\u03c0r^2 + 2\u03c0rh` for an open drinking glass.", "prompt": "Could you drink from a glass sealed at both ends?!", "fix": "Open-top cup has **`1` base**: `\u03c0r^2 + 2\u03c0rh`."},
        {"title": "Unrolling Cylinder Wall Width as `2r` Instead of `2\u03c0r`", "work": "Curved wall `= diameter \u00d7 h = 2rh`.", "prompt": "Must the label wrap all the way around the **circumference**?", "fix": "Width `= C = 2\u03c0r \u21d2 2\u03c0rh`."},
        {"title": "Applying `V - E + F = 2` to a Cylinder", "work": "Cylinder has `0` vertices, `2` curved edges, `3` faces `\u21d2 0 - 2 + 3 = 1 \u2260 2`!", "prompt": "Is a cylinder a flat-faced polyhedron?", "fix": "`V - E + F = 2` applies to **polyhedra** with polygonal faces and straight edges."},
        {"title": "Taking the Floor Instead of the Trapezium Wall as Pool Cross-Section!", "work": "Multiplied `25 m \u00d7 10 m` floor by `2.2 m` deep end (`550 m^3`).", "prompt": "Is horizontal slice uniform when floor slopes?", "fix": "The **side wall** (`1.0 m` to `2.2 m` trapezium) is the uniform cross-section across width `10 m`!"},
        {"title": "Adding Internal Cut Face Missing on a Half-Cylinder", "work": "Total surface area of a solid half-cylinder `= (1/2)(2\u03c0r^2 + 2\u03c0rh)`.", "prompt": "Did slicing the cylinder expose a new flat rectangular cut face?", "fix": "Add the exposed `2r \u00d7 h` flat rectangle: `\u03c0r^2 + \u03c0rh + 2rh`!"},
        {"title": "Mixing `m` and `cm` in Pipe Volume", "work": "`r = 2 cm, L = 3 m \u21d2 \u03c0(4)(3) = 12\u03c0 cm^3`.", "prompt": "Convert `3 m = 300 cm` first!", "fix": "`\u03c0(4)(300) = 1,200\u03c0 cm^3`."},
        {"title": "Confusing Plan View With Front Elevation", "work": "Drew the front doorway on the Plan view.", "prompt": "Where is the camera for a Plan view?", "fix": "Plan looks **vertically downward** from above (`top view`)."},
    ],
    "challenge_spotlight": {
        "title": "Archimedes' Tombstone Preview: Cylinder vs Sphere!",
        "problem": "A sphere of radius `r` fits snugly inside a closed cylinder of radius `r` and height `h = 2r`. Express the cylinder's volume `V_{cyl}` and total surface area `TSA_{cyl}` purely in terms of `r`!",
        "hint": "Substitute `h = 2r` into `\u03c0r^2h` and `2\u03c0r^2 + 2\u03c0rh`.",
        "solution_outline": "`V_{cyl} = \u03c0r^2(2r) = 2\u03c0r^3`, and `TSA_{cyl} = 2\u03c0r^2 + 2\u03c0r(2r) = 6\u03c0r^2`! (In MYP 3 you will discover Archimedes' favourite theorem: the inscribed sphere has `V = (4/3)\u03c0r^3` and `SA = 4\u03c0r^2`\u2014**both** are `2/3` of the cylinder!)",
    },
    "applications_title": "Biogas Digesters, Packaging Optimisation, Architectural CAD Elevations & Civil Tunnelling",
    "idu": ("Design (CAD / Product Packaging) & Sciences", "Creating orthographic 3-view working drawings and minimising sheet-metal surface area for fixed container volume."),
    "service": "Sizing cylindrical rainwater-cistern storage and guttering pipes for a rural school washroom project.",
    "rubrics": default_rubrics(9, "Biogas Digester Sizing & Beverage-Can Metal Minimisation"),
    "summary": [
        "Convex polyhedra satisfy Euler's theorem: `V - E + F = 2`.",
        "Plan = top view; Front & Side elevations = horizontal perpendicular projections.",
        "Right prism: `V = A_{cross} \u00d7 L`,  `TSA = 2 A_{base} + P_{base} \u00d7 L`.",
        "Closed cylinder: `V = \u03c0r^2h`,  `CSA = 2\u03c0rh`,  `TSA = 2\u03c0r^2 + 2\u03c0rh`.",
    ],
    "glossary": [
        ("Polyhedron", "Closed 3D solid bounded entirely by flat polygonal faces."),
        ("Cylinder", "3D extrusion of a circular cross-section (`V = \u03c0r^2h`)."),
        ("Curved surface area (`CSA`)", "Lateral unrolled rectangle area `2\u03c0rh` of a cylinder."),
        ("Plan view", "Top-down orthogonal projection onto a horizontal plane."),
        ("Front / Side elevation", "Perpendicular horizontal projections showing height and width/depth."),
    ],
    "reflections": [
        "How does `TSA = 2 A_{base} + P_{base} \u00d7 L` unify triangular prisms, trapezoidal prisms, and cylinders into one single idea?",
        "Why does slicing a solid in half **increase** its surface area ratio (`+` new cut face) while halving its volume?",
        "Why did `V - E + F = 2` stay `2` even after slicing all `8` corners off a cube?",
        "How do rigid motions and enlargements transform shapes on coordinate grids in Chapter 11?",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
