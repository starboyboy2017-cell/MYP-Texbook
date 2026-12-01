"""MYP Mathematics 4 — Chapter 12: Circular Arcs, Sectors, Segments and Frustums / Composite 3D Solids."""
import diagrams as D
from qgen_myp4 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 12,
    "branch": "Geometry and Trigonometry",
    "unit_title": "Circular Sectors, Chord Segments & Curved 3D Mensuration",
    "title": "Circular Arcs, Sectors, Segments and Frustums / Composite 3D Solids",
    "kicker": "GEOMETRY  \u00b7  STANDARD & [EXTENDED]  \u00b7  SECTORS, SEGMENTS, CONES, SPHERES & FRUSTUMS",
    "key_concept": "Form",
    "related_concepts": "Space, Approximation, Quantity",
    "global_context": "Orientation in space and time",
    "exploration": "natural and human landscapes and resources",
    "soi": "Decomposing circular segments, frustums, and composite solid forms yields exact and approximated spatial quantities for reservoirs and built landscapes.",
    "factual": "How are minor/major sector areas, chord segment areas (`1/2 r^2(θ_rad - sin θ)`), frustum volumes/areas, and composite solid capacities computed?",
    "conceptual": "Why must subtracting a smaller similar cone from a full cone always yield the exact frustum volume without needing calculus?",
    "debatable": "In civic architecture and water storage, when should curved frustum and dome forms be chosen over simpler flat-sided prisms?",
    "concept_link": "Similarity subtraction and sector dissection analyse curved **forms** in **space**, balancing exact `π`/surd **quantities** against practical decimal **approximations**.",
    "gc_link": "Connected to **Orientation in space and time** (*natural and human landscapes and resources*), dams, hoppers, amphitheatres, and cisterns rely on curved 3D mensuration.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (rolling a sector into a cone!) & Self-management (tracking exposed faces on composite solids)",
    "intro": (
        "Extending MYP 2 Chapters 9–10's full circles, prisms, and cylinders, Chapter 12 masters **minor & major "
        "circular arcs and sectors**, **`[EXTENDED]` chord-bounded circular segments** (`Sector - 1/2 r^2 sin \u03b8`), "
        "the magic origami link rolling a **flat sector into a 3D cone (`2\u03c0r_{cone} = arc length`!)**, "
        "**pyramids, cones, spheres (`4\u03c0r^2`, `(4/3)\u03c0r^3`), hemispheres (`TSA = 3\u03c0r^2`!)**, **frustums**, "
        "and **volume-conservation recasting**."
    ),
    "objectives": [
        "Calculate minor/major **arc lengths** `(\u03b8/360)2\u03c0r`, **sector perimeters** `arc + 2r`, and **sector areas** `(\u03b8/360)\u03c0r^2` (including reverse `\u03b8` or `r`).",
        "**`[EXTENDED]`** Calculate **circular segment areas** `(\u03b8/360)\u03c0r^2 - (1/2)r^2 sin \u03b8` and chord lengths `2r sin(\u03b8/2)`.",
        "Derive `CSA_{cone} = \u03c0rl` by unrolling a cone into a sector, and calculate `SA` & `V` of pyramids, cones, spheres, and hemispheres.",
        "Find volumes and surface areas of **frustums** and **composite 3D solids** (capsules, silos) and solve **recasting / rising-water** problems.",
    ],
    "prior": "MYP 2 Chapters 9 & 10 (Circles & cylinders) and MYP 4 Chapters 10 & 11 (`k^3` similarity & trigonometry)",
    "warmup_diag": lambda c, x, y, w, h: D.mensuration_shape(c, x, y, w, h, kind="sector", dims=("r = 10 cm", "\u03b8 = 108\u00b0")),
    "warmup_diag_h": 58,
    "explore": {
        "title": "Unrolling a Cone Into a Flat Paper Sector Proves `CSA = \u03c0rl` Instantly!",
        "intro": "Cut a paper cone (base radius `r`, slant height `l`) straight up one slant line from rim to apex and flatten it onto your desk!",
        "steps": [
            "What flat 2D shape appears? A **circular sector** whose **radius is the cone's slant height `l`**!",
            "How long is the curved arc of that sector? It was wrapped around the cone's circular base, so **`arc length = 2\u03c0r`**!",
            "The fraction of the full `2\u03c0l` circle is `(2\u03c0r)/(2\u03c0l) = r/l`! Multiply that fraction by full circle area `\u03c0l^2`: `(r / l) \u00d7 \u03c0l^2 = \u03c0rl`!!",
        ],
        "conjecture": "A cone's curved surface is a sector of radius `l` and central angle **`\u03b8 = (r / l) \u00d7 360\u00b0`**, proving **`CSA_{cone} = \u03c0rl`**!",
    },
    "sections": [
        {
            "num": "12.1",
            "title": "Circular Arcs, Sectors & `[EXTENDED]` Chord-Bounded Segments",
            "Badge": "CRITERION A, C  \u2666  QUANTITY  \u2666  STANDARD & [EXTENDED]",
            "paragraphs": [
                "A sector of central angle `\u03b8\u00b0` is fraction `\u03b8 / 360` of a circle: **`Arc = (\u03b8/360) \u00d7 2\u03c0r`**, **`Perimeter = Arc + 2r`** (never forget the two straight radii!), and **`Area_{sector} = (\u03b8/360) \u00d7 \u03c0r^2`**.",
                "**`[EXTENDED]` Circular Segment:** Slicing off isosceles `\u25b3OAB` (legs `r, r`, included angle `\u03b8`, exact area **`(1/2)r^2 sin \u03b8`** by dropping altitude `r cos(\u03b8/2)` onto `r sin(\u03b8/2)`!) leaves **`Area_{segment} = (\u03b8/360)\u03c0r^2 - (1/2)r^2 sin \u03b8`** and chord **`AB = 2r sin(\u03b8/2)`**!",
            ],
            "key_terms": [
                ("Sector vs Segment", "Pie-slice bounded by `2` radii + arc (`sector`) vs crust bounded by chord + arc (`segment`)."),
                ("Archimedes' `2 : 3` Tomb", "A sphere inscribed in a cylinder (`h = 2r`) has **exact `2/3`** of BOTH the cylinder's volume AND total surface area!"),
            ],
        },
        {
            "num": "12.2",
            "title": "Pyramids, Cones, Spheres & Solid Hemispheres",
            "Badge": "CRITERION A, C  \u2666  FORM  \u2666  ARCHIMEDES & CAVALIERI",
            "paragraphs": [
                "\u2022 **Any Pyramid or Cone:** **`V = (1/3) A_{base} h`** (`h = vertical height`, NEVER slant height `l`!); Cone `CSA = \u03c0rl`, `TSA = \u03c0rl + \u03c0r^2` (`where l^2 = r^2 + h^2`).\n"
                "\u2022 **Sphere:** **`V = (4/3)\u03c0r^3`**, **`SA = 4\u03c0r^2`**.\n"
                "\u2022 **Hemisphere (`watch open bowl vs solid`!):** `V = (2/3)\u03c0r^3`; curved dome `= 2\u03c0r^2`; **solid hemisphere `TSA = 2\u03c0r^2 + \u03c0r^2 = 3\u03c0r^2`**!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.mensuration_shape(c, x, y, w, h, kind="cone", dims=("r = 5 cm", "h = 12 cm")),
                "h": 58,
                "cap": "Right cone: vertical height h = 12 cm for V = (1/3)\u03c0r\u00b2h, slant l = 13 cm for CSA = \u03c0rl.",
            },
        },
        {
            "num": "12.3",
            "title": "Frustums & Composite Solids (`Count ONLY Exterior Exposed Faces!`)",
            "Badge": "CRITERION A, D  \u2666  SPACE  \u2666  COMPOSITE SOLIDS",
            "paragraphs": [
                "When gluing a hemisphere onto a cylinder (like a pharmaceutical capsule or grain silo), **volumes ALWAYS add**, whereas **surface areas NEVER blindly add `TSA_1 + TSA_2`** because the glued internal circle `\u03c0r^2` is hidden inside! Always ask: *'Which faces would get wet if I dipped this solid in paint?'*",
            ],
        },
        {
            "num": "12.4",
            "title": "Archimedes Displacement, Recasting & Packaging Efficiency",
            "Badge": "CRITERION A, D  \u2666  APPROXIMATION  \u2666  CONSERVATION",
            "paragraphs": [
                "Submerging a solid of volume `V_{obj}` inside a tank of cross-sectional area `A_{tank}` raises the water level by **`\u0394h = V_{obj} / A_{tank}`**! Keep `\u03c0` exact on both sides so `\u03c0` cancels cleanly in `1` line!",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Reverse Sector Problem (`Finding \u03b8 and Perimeter From Area`)",
            "problem": "A sector of radius `12 cm` has area `30\u03c0 cm^2`. Find its central angle `\u03b8` and exact perimeter.",
            "steps": [
                ("Equate `(\u03b8 / 360) \u03c0 (12^2) = 30\u03c0`", "`(\u03b8 / 360)(144) = 30 \u21d2 \u03b8 = 30 \u00d7 360 / 144 = 75\u00b0`"),
                ("Arc `+ 2r`!", "`Arc = (75/360)(24\u03c0) = 5\u03c0 cm \u21d2 Perimeter = (5\u03c0 + 24) cm`"),
            ],
            "answer": "`\u03b8 = 75\u00b0`, Perimeter `= (5\u03c0 + 24) cm \u2248 39.7 cm`",
            "check": "Included `+ 2(12) = 24 cm` for the two straight radii \u2713!",
        },
        {
            "title": "`[EXTENDED]` Area & Perimeter of a Circular Segment",
            "problem": "Chord `AB` subtends `120\u00b0` at centre `O` of a circle of radius `10 cm`. Find the area and perimeter of the minor segment (`2` d.p.).",
            "steps": [
                ("Segment area `= Sector - \u25b3OAB`", "`(120/360)\u03c0(100) - (1/2)(100) sin 120\u00b0 = 104.720 - 43.301 = 61.42 cm^2`"),
                ("Segment perimeter `= Arc + Chord AB`", "`(120/360)(20\u03c0) + 2(10) sin 60\u00b0 = 20.944 + 17.321 = 38.26 cm`"),
            ],
            "answer": "Area `= 61.42 cm^2`, Perimeter `= 38.26 cm`",
            "check": "`sin 120\u00b0 = \u221a3/2 = 2 sin 60\u00b0 cos 60\u00b0` \u2713.",
        },
        {
            "title": "Rolling a Paper Sector Into a 3D Cone!",
            "problem": "A paper sector of radius `15 cm` and angle `216\u00b0` is taped along its straight edges to form an open hollow cone. Find the cone's **base radius `r`** and **vertical height `h`**!",
            "steps": [
                ("Sector radius becomes slant height `l = 15 cm`; equate `2\u03c0r = Arc`!", "`2\u03c0r = (216 / 360)(2\u03c0 \u00d7 15) \u21d2 r = 0.6 \u00d7 15 = 9 cm`"),
                ("Pythagoras for vertical height `h`!", "`h = \u221a(l^2 - r^2) = \u221a(15^2 - 9^2) = \u221a144 = 12 cm`"),
            ],
            "answer": "`r = 9 cm`, `h = 12 cm` (`V = 324\u03c0 cm^3`)",
            "check": "Sector radius `15` became **slant `l`**, NOT vertical `h` (`9-12-15` triple) \u2713!",
        },
        {
            "title": "Composite Silo Surface Area (`Cylinder + Hemisphere Top`)",
            "problem": "A grain silo consists of a cylinder (`radius 3 m, height 8 m`, sitting on concrete ground) topped by a hemisphere (`radius 3 m`). Find the exterior painted surface area (`excluding floor`, in terms of `\u03c0`).",
            "steps": [
                ("Identify painted exterior faces ONLY!", "Cylinder curved wall `2\u03c0rh` + Hemisphere dome `2\u03c0r^2` (`internal join circle is hidden`!)"),
                ("Evaluate", "`2\u03c0(3)(8) + 2\u03c0(3^2) = 48\u03c0 + 18\u03c0 = 66\u03c0 m^2`"),
            ],
            "answer": "`66\u03c0 m^2 \u2248 207.3 m^2`",
            "check": "Zero internal `\u03c0r^2` discs accidentally counted \u2713!",
        },
        {
            "title": "Curved Surface Area & Volume of a Cone Frustum",
            "problem": "A lampshade frustum has top radius `6 cm`, bottom radius `12 cm`, and vertical height `8 cm`. Find its exact curved surface area (`CSA`) in terms of `\u03c0`.",
            "steps": [
                ("Extend to full cone (`ratio 6:12 = 1:2 \u21d2 h_{top} = 8, h_{full} = 16`)", "Slant heights: `l_{top} = \u221a(6^2 + 8^2) = 10 cm`, `l_{full} = \u221a(12^2 + 16^2) = 20 cm`"),
                ("Subtract `CSA_{full} - CSA_{top}`", "`\u03c0(12)(20) - \u03c0(6)(10) = 240\u03c0 - 60\u03c0 = 180\u03c0 cm^2`"),
            ],
            "answer": "`180\u03c0 cm^2`",
            "check": "Notice `60\u03c0 / 240\u03c0 = 1/4 = k^2` (`area similarity check!`) \u2713!",
        },
        {
            "title": "Archimedes Water-Rise When Dropping Steel Spheres Into a Cylinder",
            "problem": "Three solid steel spheres, each of radius `3 cm`, are submerged completely in water inside a cylinder of radius `6 cm`. By how much does the water level rise?",
            "steps": [
                ("Volume of `3` spheres `= \u03c0 R_{cyl}^2 \u0394h`", "`3 \u00d7 (4/3)\u03c0(3^3) = \u03c0(6^2) \u0394h \u21d2 108\u03c0 = 36\u03c0 \u0394h`"),
                ("Cancel `\u03c0` and divide", "`\u0394h = 108 / 36 = 3 cm`"),
            ],
            "answer": "`3 cm`",
            "check": "Cancelling `\u03c0` symbolically gave an exact integer with zero rounding!",
        },
    ],
    "mispractices": [
        {"title": "Using Slant Height `l` Instead of Vertical Height `h` Inside `V = (1/3)\u03c0r^2 h`!", "work": "Cone `r = 5, l = 13 \u21d2 V = (1/3)\u03c0(25)(13)`.", "prompt": "`V` ALWAYS uses perpendicular height `h = \u221a(13^2 - 5^2) = 12`!", "fix": "Use `h` for Volume, `l` for Curved Surface Area `\u03c0rl`!"},
        {"title": "Writing Solid Hemisphere `TSA = 2\u03c0r^2` (`Forgot Flat Circular Base`!)", "work": "Halved `4\u03c0r^2` to `2\u03c0r^2` for a solid glass hemisphere.", "prompt": "Slicing a solid orange in half exposes a **brand-new flat circle `\u03c0r^2`**!", "fix": "Hollow bowl `= 2\u03c0r^2`; **solid hemisphere `TSA = 3\u03c0r^2`**!"},
        {"title": "Adding Glued Internal `\u03c0r^2` Faces on Composite Solids!", "work": "Added full `TSA_{cyl} + TSA_{hemi} = (2\u03c0rh + 2\u03c0r^2) + 3\u03c0r^2`!", "prompt": "Two `\u03c0r^2` discs are glued face-to-face **inside** the solid!", "fix": "Sum **exposed outer surfaces** one by one instead of blind `TSA` formulas."},
        {"title": "Forgetting `+ 2r` in Sector Perimeter (or `+ Chord AB` in Segment Perimeter)!", "work": "Gave arc length alone as perimeter.", "prompt": "A perimeter must **close** the boundary!", "fix": "Sector `= Arc + 2r`; Segment `= Arc + 2r sin(\u03b8/2)`."},
        {"title": "Thinking Sector Radius `R` Becomes Cone BASE Radius `r` When Rolled Up!", "work": "Set `r_{cone} = 15 cm` from a `15 cm` paper sector.", "prompt": "Fold a sticky note—the sector's radius runs from apex to rim (**slant `l`**)!", "fix": "`l_{cone} = R_{sector}` and `r_{cone} = (\u03b8/360) R_{sector}`!"},
        {"title": "Using `(4/3)\u03c0r^2` (`Squared Instead of Cubed`!) for Sphere Volume", "work": "Dimensional mismatch `cm^2` for a volume!", "prompt": "Check powers of `r`: **Lengths `r^1`**, **Areas `r^2`**, **Volumes `r^3`**!", "fix": "Dimensional check catches `r^2` vs `r^3` typos instantly."},
        {"title": "Using Diameter `d` Instead of Radius `r = d/2` in `(4/3)\u03c0r^3` (`8\u00d7` Too Big!)", "work": "Sphere diameter `10 cm \u21d2 (4/3)\u03c0(10^3)` (`8\u00d7` overestimate!).", "prompt": "Halving `d` first is Lesson most common on every exam!", "fix": "Underline `'diameter'` and write `r = 5 cm` immediately."},
        {"title": "Replacing `\u03c0` With `3.14` Before Cancelling `\u03c0` in Recasting Equations", "work": "Introduced `2.998 cm` rounding error on exact `3 cm` answer.", "fix": "Keep `\u03c0` as a symbol until the final step!"},
    ],
    "challenge_spotlight": {
        "title": "Archimedes' Tombstone Theorem: Cylinder vs Inscribed Sphere vs Cone (`3 : 2 : 1`!)",
        "problem": "Inscribe both a **sphere** (radius `r`) and a **double-height cone** (radius `r`, height `h = 2r`) inside a **cylinder** (radius `r`, height `h = 2r`). Find the exact ratio `V_{cylinder} : V_{sphere} : V_{cone}`!",
        "hint": "Compute `\u03c0r^2(2r)`, `(4/3)\u03c0r^3`, and `(1/3)\u03c0r^2(2r)` in terms of `\u03c0r^3`!",
        "solution_outline": "`2\u03c0r^3 : (4/3)\u03c0r^3 : (2/3)\u03c0r^3 =` **`3 : 2 : 1`** (`Cone + Sphere = Cylinder`!)—Archimedes was so proud of this discovery (`225 BCE`) that he asked for a sphere inside a cylinder to be carved on his tombstone!",
    },
    "applications_title": "LNG Spherical Pressure Tanks (`Min SA/V`), Pharmaceutical Capsules, Sheet-Metal Cone Hoppers & Hydroponics",
    "idu": ("Design (Industrial Packaging) & Sciences (Biology — Cell Sphericity)", "Explaining why liquefied gas tanks, soap bubbles, and cells adopt spheres (`minimum surface area for any given volume`!)."),
    "service": "Community Project: Optimizing sheet-metal/plastic cistern dimensions to store maximum rainwater per square metre of material.",
    "rubrics": default_rubrics(10, "Rainwater Cistern Optimization & Sheet-Metal Cone Layout"),
    "summary": [
        "Sector (`\u03b8\u00b0`): `Arc = (\u03b8/360)2\u03c0r`, `Area = (\u03b8/360)\u03c0r^2`; **`[EXTENDED]`** Segment `= (\u03b8/360)\u03c0r^2 - (1/2)r^2 sin \u03b8`.",
        "Cone (`l^2 = r^2 + h^2`): `V = (1/3)\u03c0r^2h`, `CSA = \u03c0rl`, `TSA = \u03c0r(l + r)`.",
        "Sphere: `V = (4/3)\u03c0r^3`, `SA = 4\u03c0r^2`; Solid hemisphere: `V = (2/3)\u03c0r^3`, **`TSA = 3\u03c0r^2`**.",
        "Composite solids: **add volumes**, **count only exposed exterior faces** for surface area.",
    ],
    "glossary": [
        ("Circular segment", "Region bounded by a chord and its subtended arc."),
        ("Slant height (`l`)", "Apex-to-rim length `\u221a(r^2 + h^2)` of a right cone."),
        ("Hemisphere", "Half of a sphere; solid `TSA = 3\u03c0r^2` includes the flat circular cross-section."),
        ("Archimedes' ratio", "`V_{cyl} : V_{sphere} : V_{cone} = 3 : 2 : 1` for height `h = 2r`."),
    ],
    "reflections": [
        "Why did Archimedes consider `V_{cyl} : V_{sphere} : V_{cone} = 3 : 2 : 1` the crown jewel of his life's work?",
        "How does checking powers of `r` (`r^1` length, `r^2` area, `r^3` volume) protect you from formula memory slips?",
        "Now into Statistics & Probability (Chapters 13–14): **Stratified Sampling, Outlier Fences, Density Histograms & Conditional Bayes Trees**!",
        "And notice how Chapter 12's cistern/packaging optimization flows right into Chapter 16's Community Project!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
