"""MYP Mathematics 3 — Chapter 12: Circles, Arcs, Sectors and 3D Mensuration: Prisms, Cylinders, Cones, Pyramids and Spheres."""
import diagrams as D
from qgen_myp3 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 12,
    "branch": "Geometry and Trigonometry",
    "unit_title": "Circular Sectors, Curved 3D Solids & Capacity",
    "title": "Circles, Arcs, Sectors and 3D Mensuration: Prisms, Cylinders, Cones, Pyramids and Spheres",
    "kicker": "GEOMETRY  \u00b7  YEAR 3  \u00b7  ARCS, SECTORS, CONES, PYRAMIDS & SPHERES",
    "key_concept": "Form",
    "related_concepts": "Space, Generalization, Quantity",
    "global_context": "Globalization and sustainability",
    "exploration": "consumption, conservation, natural resources and public goods",
    "soi": "Generalizing circular sector and tapered solid forms links spatial surface and capacity quantities to sustainable material conservation.",
    "factual": "How are arc length, sector area, and the surface area and volume of cylinders, cones, pyramids, and spheres calculated?",
    "conceptual": "Why do every cone and pyramid enclose exactly one-third the volume quantity of the prism or cylinder sharing their base and height?",
    "debatable": "How should sustainable product designers weigh the minimal surface-area form of a sphere against the stacking efficiency of rectangular crates?",
    "concept_link": "Comparing curved and tapered **forms** in **space** reveals universal `1/3` and `4/3` **generalizations** governing surface and volume **quantities**.",
    "gc_link": "Within **Globalization and sustainability** (*consumption, conservation, natural resources and public goods*), grain silos, solar concentrators, and water reservoirs optimise 3D form.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (connecting slant height `l` via Pythagoras to curved nets) & Self-management (exact `\u03c0` vs `3` s.f.)",
    "intro": (
        "Advancing from MYP 2's full circles and prisms/cylinders—and armed with Chapter 10's 2D/3D Pythagoras—Chapter 12 "
        "unlocks **circular arc length and sector area (`\u03b8 / 360\u00b0`)**, **compound circular perimeters and "
        "shaded regions**, **surface area and volume of pyramids (`V = (1/3)Ah`), cones (`V = (1/3)\u03c0r^2 h`, "
        "`CSA = \u03c0rl`), spheres (`V = (4/3)\u03c0r^3`, `SA = 4\u03c0r^2`), and hemispheres**, plus **metric "
        "area/volume/capacity conversions** (`1 m^2 = 10^4 cm^2`, `1 m^3 = 1000 L`, `1 cm^3 = 1 mL`)."
    ),
    "objectives": [
        "Calculate **arc length `L = (\u03b8/360) \u00d7 2\u03c0r`**, **sector area `A = (\u03b8/360) \u00d7 \u03c0r^2`**, and **sector perimeter `L + 2r`** (working both forwards and backwards to find `\u03b8` or `r`).",
        "Compute **surface area and volume of prisms and cylinders**, and convert metric area/volume/capacity units (`cm^2 \u2194 m^2`, `cm^3 \u2194 m^3 \u2194 L`).",
        "Use Pythagoras (`l^2 = r^2 + h^2`) to find **slant height `l`** and compute **volume and total surface area of pyramids and cones**.",
        "Calculate **volume and surface area of spheres, solid hemispheres (`3\u03c0r^2`), and composite 3D solids** (`grain silos, capsules, Rocket cones`).",
    ],
    "prior": "MYP 2 Chapters 9 & 10 (`C = 2\u03c0r, A = \u03c0r^2` & cylinders) and MYP 3 Chapter 10 (Pythagoras)",
    "warmup_diag": lambda c, x, y, w, h: D.mensuration_shape(c, x, y, w, h, kind="cone", dims=("r = 5 cm", "h = 12 cm", "l = 13 cm")),
    "warmup_diag_h": 62,
    "explore": {
        "title": "Archimedes' Tombstone Masterpiece: The `1 : 2 : 3` Cone : Sphere : Cylinder Miracle!",
        "intro": "Place a **cone** (`radius r, height 2r`) and a **sphere** (`radius r`) inside a snug **cylinder** (`radius r, height 2r`). Compare all three volumes!",
        "steps": [
            "**Cone:** `V_{cone} = (1/3)\u03c0 r^2 (2r) = (2/3)\u03c0 r^3`.",
            "**Sphere:** `V_{sphere} = (4/3)\u03c0 r^3` (`exactly 2\u00d7 the cone`!).",
            "**Cylinder:** `V_{cyl} = \u03c0 r^2 (2r) = 2\u03c0 r^3 = (6/3)\u03c0 r^3` (`cone + sphere = cylinder`!!).",
        ],
        "conjecture": "`V_{cone} : V_{sphere} : V_{cylinder} = (2/3)\u03c0r^3 : (4/3)\u03c0r^3 : (6/3)\u03c0r^3 =` **`1 : 2 : 3`**—Archimedes was so proud of this discovery he had it carved onto his tombstone in Syracuse!",
    },
    "sections": [
        {
            "num": "12.1",
            "title": "Circular Arcs, Sectors & Compound Circular Shapes",
            "Badge": "CRITERION A, C  \u2666  PROPORTION  \u2666  CIRCLES",
            "paragraphs": [
                "A sector with central angle `\u03b8` (`in degrees`) is simply the fraction **`\u03b8 / 360`** of a full circle:\n"
                "\u2022 **Arc Length:** **`L = (\u03b8 / 360) \u00d7 2\u03c0r`**     \u2022 **Sector Area:** **`A = (\u03b8 / 360) \u00d7 \u03c0r^2`**\n"
                "\u2022 **Total Sector Perimeter:** **`P = (\u03b8 / 360) \u00d7 2\u03c0r + 2r`** (**NEVER forget the two straight radii `+ 2r`**!).",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.mensuration_shape(c, x, y, w, h, kind="sector", dims=("r = 9 cm", "\u03b8 = 120\u00b0")),
                "h": 62,
                "cap": "Circular sector: curved arc (\u03b8/360)\u00b72\u03c0r bounded by two straight radii (+2r).",
            },
            "key_terms": [
                ("Sector vs Arc", "A **sector** is a 2D 'pizza-slice' region; an **arc** is its 1D curved boundary portion."),
                ("Slant height (`l`)", "Distance from apex along the sloping surface (`l = \u221a(r^2 + h^2)` on a right cone)."),
            ],
        },
        {
            "num": "12.2",
            "title": "Prisms, Cylinders & Metric Area / Volume / Capacity Conversions",
            "Badge": "CRITERION A, D  \u2666  QUANTITY  \u2666  CAPACITY",
            "paragraphs": [
                "Every uniform-cross-section **prism** (and **cylinder** `A = \u03c0r^2`) obeys **`V = A_{cross} \u00d7 L`**, with cylinder **`TSA = 2\u03c0r^2 + 2\u03c0rh`** (`unrolling the curved wall into a 2\u03c0r \u00d7 h rectangle`!).\n"
                "**Unit-Conversion Power Trap:** since `1 m = 100 cm`, **`1 m^2 = 100^2 = 10,000 cm^2`** and **`1 m^3 = 100^3 = 1,000,000 cm^3`**! Anchor capacity with **`1 cm^3 = 1 mL`**, **`1,000 cm^3 = 1 L`**, and **`1 m^3 = 1,000 L`**.",
            ],
        },
        {
            "num": "12.3",
            "title": "Pyramids & Cones: Apex `(1/3)` Law and Slant Height `l`",
            "Badge": "CRITERION A, C  \u2666  SPACE  \u2666  TAPERED SOLIDS",
            "paragraphs": [
                "Every solid tapering linearly to a single **apex** has **one-third** the volume of its enclosing prism/cylinder:\n"
                "\u2022 **Any Pyramid:** **`V = (1/3) A_{base} \u00d7 h_\u22a5`** (`perpendicular vertical height h_\u22a5`, NOT slant height!).\n"
                "\u2022 **Right Cone (`l = \u221a(r^2 + h^2)`):** **`V = (1/3)\u03c0 r^2 h`**, **Curved Surface Area `CSA = \u03c0 r l`** (`unrolls into a sector of radius l!`), and **Solid Cone `TSA = \u03c0 r^2 + \u03c0 r l`**.",
            ],
        },
        {
            "num": "12.4",
            "title": "Spheres, Solid Hemispheres & Composite 3D Solids",
            "Badge": "CRITERION A, D  \u2666  GENERALIZATION  \u2666  COMPOSITE SOLIDS",
            "paragraphs": [
                "\u2022 **Sphere of radius `r`:** **`V = (4/3)\u03c0 r^3`** and **`SA = 4\u03c0 r^2`** (`exact area of 4 flat circles`!).\n"
                "\u2022 **Hemisphere:** **`V = (2/3)\u03c0 r^3`**; **hollow bowl `CSA = 2\u03c0 r^2`**, whereas a **SOLID hemisphere** adds the flat circular rim: **`TSA = 2\u03c0 r^2 + \u03c0 r^2 = 3\u03c0 r^2`**!\n"
                "\u2022 **Composite Solids (`e.g. cylinder + cone silo`):** **add** component volumes, but for **external surface area**, **NEVER count hidden glued internal interfaces**!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.mensuration_shape(c, x, y, w, h, kind="sphere", dims=("r = 6 cm", "SA = 4\u03c0r\u00b2")),
                "h": 62,
                "cap": "Sphere (SA = 4\u03c0r\u00b2, V = (4/3)\u03c0r\u00b3) and solid hemisphere (TSA = 3\u03c0r\u00b2).",
            },
        },
    ],
    "worked_examples": [
        {
            "title": "Exact & Rounded Sector Area and Total Perimeter",
            "problem": "A sector has radius `12 cm` and central angle `150\u00b0`. Find `(a)` exact sector area in terms of `\u03c0` and `(b)` total perimeter (`1` d.p.).",
            "steps": [
                ("Fraction `150 / 360 = 5 / 12`", "`Area = (5/12) \u00d7 \u03c0(12^2) = 60\u03c0 cm^2`"),
                ("Arc `+ 2r` (`don't forget + 24`!)", "`Arc = (5/12) \u00d7 2\u03c0(12) = 10\u03c0 \u21d2 P = 10\u03c0 + 24 \u2248 55.4 cm`"),
            ],
            "answer": "`(a) 60\u03c0 cm^2`, `(b) 55.4 cm`",
            "check": "`10\u03c0 \u2248 31.4 cm` is only the curved arc; `+ 2(12) = 55.4 cm` closes the boundary \u2713!",
        },
        {
            "title": "Working Backwards to Find Sector Angle `\u03b8`",
            "problem": "A windscreen wiper blade of length `45 cm` sweeps out an area of `2,250 cm^2` (`single solid sector from pivot`). Find the sweep angle `\u03b8` (`1` d.p.).",
            "steps": [
                ("Substitute into `(\u03b8 / 360) \u03c0 (45^2) = 2250`", "`\u03b8 = (2250 \u00d7 360) / (2025\u03c0) = 400 / \u03c0 \u2248 127.3\u00b0`"),
            ],
            "answer": "`127.3\u00b0`",
            "check": "`(127.32/360) \u00d7 \u03c0 \u00d7 2025 \u2248 2,250 cm^2` \u2713.",
        },
        {
            "title": "Right Cone Volume & Total Surface Area (`Pythagoras First!`)",
            "problem": "A solid wooden cone has base diameter `16 cm` and vertical height `15 cm`. Find its exact volume and total surface area in terms of `\u03c0`.",
            "steps": [
                ("Halve diameter (`r = 8 cm`) & find slant height `l`!", "`l = \u221a(8^2 + 15^2) = \u221a289 = 17 cm`"),
                ("Volume `(1/3)\u03c0r^2h` & `TSA = \u03c0r^2 + \u03c0rl`", "`V = (1/3)\u03c0(64)(15) = 320\u03c0 cm^3`; `TSA = 64\u03c0 + \u03c0(8)(17) = 64\u03c0 + 136\u03c0 = 200\u03c0 cm^2`"),
            ],
            "answer": "`V = 320\u03c0 cm^3`, `TSA = 200\u03c0 cm^2`",
            "check": "Using `h = 15` instead of `l = 17` in `\u03c0rl` is the primary cone trap—avoided \u2713!",
        },
        {
            "title": "Square-Based Pyramid Volume & Slant-Face `TSA`",
            "problem": "A square-based pyramid has base side `12 m` and vertical height `8 m`. Find its `(a)` volume and `(b)` total surface area.",
            "steps": [
                ("Volume `(1/3) s^2 h`", "`(1/3)(144)(8) = 384 m^3`"),
                ("Face apothem `l_f` (`half-base = 6 m`, height `8 m`)", "`l_f = \u221a(6^2 + 8^2) = 10 m \u21d2 TSA = 144 + 4 \u00d7 (1/2 \u00d7 12 \u00d7 10) = 144 + 240 = 384 m^2`"),
            ],
            "answer": "`(a) 384 m^3`, `(b) 384 m^2`",
            "check": "Four congruent isosceles triangular faces each have height `10 m` \u2713!",
        },
        {
            "title": "Melting a Solid Sphere Into Mini Cones (`Conservation of Volume`)",
            "problem": "A solid lead sphere of radius `6 cm` is melted down and recast into identical small cones of radius `3 cm` and height `4 cm`. How many cones are formed?",
            "steps": [
                ("Keep `\u03c0` unrounded so it cancels cleanly!!", "`V_{sphere} = (4/3)\u03c0(6^3) = 288\u03c0 cm^3`; `V_{cone} = (1/3)\u03c0(3^2)(4) = 12\u03c0 cm^3`"),
                ("Divide `288\u03c0 / 12\u03c0`", "`24` cones"),
            ],
            "answer": "`24` cones",
            "check": "Leaving `\u03c0` symbolic avoided every rounding error (`23.99` vs `24`)!",
        },
        {
            "title": "Composite Grain Silo (`Cylinder + Hemisphere Roof`) Capacity in Litres",
            "problem": "A grain silo consists of a cylinder of radius `3 m` and height `8 m` topped by a hemispherical dome of radius `3 m`. Find `(a)` its capacity in **litres** (`3` s.f.) and `(b)` external area to paint (`excluding floor`, `1` d.p.).",
            "steps": [
                ("Volume `= \u03c0r^2 h + (2/3)\u03c0r^3`", "`\u03c0(9)(8) + (2/3)\u03c0(27) = 72\u03c0 + 18\u03c0 = 90\u03c0 m^3 \u2248 282.74 m^3 \u2192 283,000` litres (`\u00d7 1000`)"),
                ("External paint `= cylinder wall 2\u03c0rh + dome 2\u03c0r^2` (`internal circle is hidden!`)", "`2\u03c0(3)(8) + 2\u03c0(9) = 48\u03c0 + 18\u03c0 = 66\u03c0 \u2248 207.3 m^2`"),
            ],
            "answer": "`(a) 283,000 L` (`90\u03c0 m^3`), `(b) 207.3 m^2` (`66\u03c0 m^2`)",
            "check": "Internal ceiling circle between cylinder and dome is NOT exposed to paint \u2713!",
        },
        {
            "title": "Solid Hemisphere Total Surface Area (`3\u03c0r^2`!)",
            "problem": "A solid glass paperweight is a hemisphere of diameter `10 cm`. Find its exact total surface area.",
            "steps": [
                ("Radius `r = 5 cm`; sum curved dome `2\u03c0r^2` + flat base `\u03c0r^2`", "`TSA = 3\u03c0(5^2) = 75\u03c0 cm^2`"),
            ],
            "answer": "`75\u03c0 cm^2` (`\u2248 235.6 cm^2`)",
            "check": "Half of `4\u03c0r^2` is only the curved bowl `2\u03c0r^2`; slicing creates a fresh `\u03c0r^2` flat face!",
        },
    ],
    "mispractices": [
        {"title": "Forgetting `+ 2r` in Sector Perimeter!", "work": "Perimeter of `150\u00b0` sector (`r=12`) `= 10\u03c0 = 31.4 cm`.", "prompt": "Walk all the way around the pizza slice—how do you get back to the centre?!", "fix": "Add **two radii `+ 2r`** (`10\u03c0 + 24 = 55.4 cm`)."},
        {"title": "Using Vertical Height `h` Instead of Slant Height `l` in `\u03c0 r l`!", "work": "`CSA = \u03c0(8)(15) = 120\u03c0`.", "prompt": "The paper wrapper lies along the **slanted** slope `l = \u221a(r^2+h^2)`!", "fix": "Find `l = 17` first: `CSA = \u03c0(8)(17) = 136\u03c0`."},
        {"title": "Writing Solid Hemisphere `TSA = 2\u03c0r^2` (`Missing Flat Base \u03c0r^2`!)", "work": "Halved `4\u03c0r^2 \u2192 2\u03c0r^2`.", "prompt": "Touch the flat circular bottom of a solid hemisphere!", "fix": "Solid hemisphere **`TSA = 3\u03c0r^2`**."},
        {"title": "Using Diameter `d` Instead of Radius `r = d / 2` in `(4/3)\u03c0r^3`!", "work": "Plugged `d = 10` into `(4/3)\u03c0(10^3)` (**`8\u00d7` too big!**).", "prompt": "Cubing `2r` multiplies by `2^3 = 8`!", "fix": "Circle and underline `r = d / 2` before touching any formula."},
        {"title": "Converting `2.5 m^3 = 250 cm^3` (`Instead of 2,500,000 cm^3`!)", "work": "Multiplied `m^3` by `100`.", "prompt": "`1 m \u00d7 1 m \u00d7 1 m = 100 cm \u00d7 100 cm \u00d7 100 cm`!", "fix": "Multiply by **`100^3 = 1,000,000`** (`and 1 m^3 = 1,000 L`)."},
        {"title": "Adding Glued Internal Discs to Composite Surface Area!", "work": "Added cylinder top `\u03c0r^2` AND hemisphere base `\u03c0r^2` inside the silo.", "prompt": "Can rain or paint reach an internal glued joint?!", "fix": "Sum **exposed exterior faces only**."},
        {"title": "Forgetting `(1/3)` in Pyramid or Cone Volume!", "work": "`V_{pyramid} = 144 \u00d7 8 = 1,152 m^3`.", "prompt": "Tapered apex solids hold **`1/3`** of their bounding prism!", "fix": "Multiply by **`1/3`** (`384 m^3`)."},
        {"title": "Rounding `\u03c0` to `3.14` Halfway Through a Recasting Ratio Problem!", "work": "Got `23.98` cones instead of exact `24`.", "prompt": "Keep `\u03c0` as a symbol until the final line!", "fix": "`288\u03c0 / 12\u03c0 = 24` exact."},
    ],
    "challenge_spotlight": {
        "title": "Rolling a Paper Sector Into a Cone: What Height Cone Does a Semicircle Make?!",
        "problem": "Cut a paper **semicircle** of radius `R = 10 cm` (`\u03b8 = 180\u00b0`) and tape its two straight radii together to form a hollow cone! Find the **base radius `r`**, **slant height `l`**, and **exact vertical height `h`** of the cone!",
        "hint": "The sector's radius `10 cm` becomes the cone's **slant height `l = 10 cm`**, and the semicircle's arc `\u03c0(10)` wraps around the cone's base circumference `2\u03c0r`!",
        "solution_outline": "`2\u03c0r = 10\u03c0 \u21d2 r = 5 cm`, `l = 10 cm`, and Pythagoras gives **`h = \u221a(10^2 - 5^2) = \u221a75 = 5\u221a3 \u2248 8.66 cm`**!",
    },
    "applications_title": "Rainwater Harvesting Tanks (`m^3 \u2192 Litres`), Pharmaceutical Capsules, Grain Silos & Geodesic Domes",
    "idu": ("Design (Product Packaging & Sheet-Metal Net Layout)", "Minimising tinplate surface area for a fixed `500 mL` beverage container (`sphere vs cylinder`)."),
    "service": "Community Project: Sizing cylindrical rainwater-harvesting tanks (`Chapter 15`) from school roof catchment area (`m^2 \u00d7 mm rainfall = Litres`!).",
    "rubrics": default_rubrics(12, "School Rainwater Tank Sizing & Paper-Sector Cone Net"),
    "summary": [
        "Arc `L = (\u03b8/360)2\u03c0r`, Sector `A = (\u03b8/360)\u03c0r^2`, Sector Perimeter `= L + 2r`.",
        "Pyramid `V = (1/3)A_{base} h`; Cone `V = (1/3)\u03c0r^2 h`, `CSA = \u03c0rl`, `TSA = \u03c0r^2 + \u03c0rl` (`l = \u221a(r^2+h^2)`).",
        "Sphere `V = (4/3)\u03c0r^3, SA = 4\u03c0r^2`; Solid Hemisphere `V = (2/3)\u03c0r^3, TSA = 3\u03c0r^2`.",
        "Capacity: `1 cm^3 = 1 mL`, `1,000 cm^3 = 1 L`, `1 m^3 = 1,000 L`, `1 m^2 = 10,000 cm^2`.",
    ],
    "glossary": [
        ("Circular sector", "Region of a disc bounded by two radii and their intercepted arc."),
        ("Apex", "Single vertex toward which all lateral faces/generators of a pyramid or cone converge."),
        ("Hemisphere", "Half of a sphere; if solid, its total surface area is `3\u03c0r^2`."),
        ("Capacity", "Internal fluid volume measured in millilitres (`mL`) or litres (`L`)."),
    ],
    "reflections": [
        "Conceptual: Why does `1 mm` of rain falling on `1 m^2` of roof equal **exactly `1` litre** of water (`0.001 m \u00d7 1 m^2 = 0.001 m^3 = 1 L`)?",
        "Debatable: Why are tin cans cylindrical rather than spherical even though a sphere uses less metal for the same volume?",
        "Look Ahead: MYP 4 Chapter 12 extends sectors and cones to **chord segments and conical frustums**!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
