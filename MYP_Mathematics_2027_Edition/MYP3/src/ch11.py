"""MYP Mathematics 3 — Chapter 11: Right-Angled Trigonometry (sin, cos, tan) and Angles of Elevation/Depression."""
import diagrams as D
from qgen_myp3 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 11,
    "branch": "Geometry and Trigonometry",
    "unit_title": "Angle–Side Ratios, Special Surds & Surveying",
    "title": "Right-Angled Trigonometry (sin, cos, tan) and Angles of Elevation/Depression",
    "kicker": "TRIGONOMETRY  \u00b7  SOH-CAH-TOA, EXACT SURDS & ELEVATION",
    "key_concept": "Relationships",
    "related_concepts": "Equivalence, Space, Models",
    "global_context": "Scientific and technical innovation",
    "exploration": "adaptation, ingenuity and progress",
    "soi": "Because similar right triangles share equivalent side ratios, trigonometric models turn angle-and-space relationships into ingenious surveying tools.",
    "factual": "How do `sin θ`, `cos θ`, `tan θ`, inverse ratios, exact special angles (`30°, 45°, 60°`), elevation/depression angles, and bearings solve triangles?",
    "conceptual": "Why do the trigonometric ratios depend solely on acute angle `θ` and remain invariant regardless of how large the right triangle grows in space?",
    "debatable": "Did trigonometric surveying models drive human engineering ingenuity more than any advances in construction machinery?",
    "concept_link": "Similarity **equivalence** locks angle-to-side **relationships** across **space**, letting right-triangle **models** measure inaccessible heights.",
    "gc_link": "Through **Scientific and technical innovation** (*adaptation, ingenuity and progress*), clinometers, coastal beacons, and accessible ramp gradients rely on `sin, cos, tan`.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (labelling `Opp, Adj, Hyp` relative to `\u03b8`) & Self-management (DEGREE mode verification!)",
    "intro": (
        "Chapter 9 proved that all right triangles with acute angle `\u03b8` are `AA`-similar! Therefore the ratios "
        "`Opposite/Hypotenuse`, `Adjacent/Hypotenuse`, and `Opposite/Adjacent` depend **purely on `\u03b8`**, never on "
        "triangle size! Chapter 11 defines **`sin \u03b8`, `cos \u03b8`, and `tan \u03b8`**, derives exact surd values at "
        "**`30\u00b0, 45\u00b0, 60\u00b0`**, finds unknown sides and angles (`sin^{-1}, cos^{-1}, tan^{-1}`), and solves **2D/3D "
        "elevation, depression, and bearing** surveying problems."
    ),
    "objectives": [
        "Label `Hypotenuse`, `Opposite`, and `Adjacent` relative to `\u03b8` and apply `sin \u03b8 = O/H`, `cos \u03b8 = A/H`, `tan \u03b8 = O/A`.",
        "Calculate unknown sides (`x` in numerator or denominator) and unknown acute angles via inverse functions (`sin^{-1}, cos^{-1}, tan^{-1}`).",
        "Derive and use **exact trigonometric values** for `0\u00b0, 30\u00b0, 45\u00b0, 60\u00b0, 90\u00b0` without a calculator.",
        "Model real-world **angles of elevation**, **angles of depression**, bearings, and 3D right-triangle inclinations.",
    ],
    "prior": "MYP 3 Chapters 3, 9 & 10 (Surds, `AA` similar triangles & Pythagoras' theorem)",
    "warmup_diag": lambda c, x, y, w, h: D.right_triangle_trig(c, x, y, w, h, a="Adj", b="Opp", hyp="Hyp", angle_lbl="\u03b8", mode="trig"),
    "warmup_diag_h": 64,
    "explore": {
        "title": "Two Classic Triangles Give Every Exact Value at `30\u00b0, 45\u00b0, 60\u00b0` Forever!",
        "intro": "Never memorise a blind table when you can sketch two miniature triangles in `4` seconds!",
        "steps": [
            "**`45\u00b0\u201345\u00b0\u201390\u00b0` Isosceles Right Triangle:** set legs `1, 1` \u2192 hypotenuse `\u221a2`. Read off `sin 45\u00b0 = cos 45\u00b0 = 1/\u221a2 = \u221a2/2` and `tan 45\u00b0 = 1`!",
            "**`30\u00b0\u201360\u00b0\u201390\u00b0` Half-Equilateral Triangle:** bisect an equilateral triangle of side `2` into base `1`, hypotenuse `2`, and altitude `\u221a(2^2 - 1^2) = \u221a3`!",
            "Read off `sin 30\u00b0 = 1/2`, `cos 30\u00b0 = \u221a3/2`, `tan 30\u00b0 = 1/\u221a3 = \u221a3/3`, and `sin 60\u00b0 = \u221a3/2`, `cos 60\u00b0 = 1/2`, `tan 60\u00b0 = \u221a3`!",
        ],
        "conjecture": "Every exact Paper 1 non-calculator trig value flows directly from `(1, 1, \u221a2)` and `(1, \u221a3, 2)`!",
    },
    "sections": [
        {
            "num": "11.1",
            "title": "Defining `sin \u03b8`, `cos \u03b8`, `tan \u03b8` (`SOH-CAH-TOA`) & Finding Sides",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  SIMILARITY",
            "paragraphs": [
                "**Step 1 on every triangle:** label **`H`** (opposite `90\u00b0`), **`O`** (directly across from chosen angle `\u03b8`), and **`A`** (next to `\u03b8`). Notice that switching from `\u03b8` to `(90\u00b0 - \u03b8)` **swaps `O` and `A`** (`sin \u03b8 = cos(90\u00b0 - \u03b8)`) while `H` never moves!",
                "Watch the two equation types: `sin 38\u00b0 = x / 12 \u21d2 x = 12 sin 38\u00b0` (**multiply**), whereas `sin 38\u00b0 = 12 / x \u21d2 x = 12 / sin 38\u00b0` (**divide**)! Since `0 < sin \u03b8, cos \u03b8 < 1` for acute `\u03b8`, hypotenuse `H` must always come out **larger** than either leg.",
            ],
            "key_terms": [
                ("Sine / Cosine / Tangent", "`sin \u03b8 = O/H`, `cos \u03b8 = A/H`, `tan \u03b8 = O/A` (`tan \u03b8 \u2261 sin \u03b8 / cos \u03b8`)."),
                ("Inverse trig (`sin^{-1}`)", "`arcsin(O/H)` recovers the angle `\u03b8` (**NOT** `1 / sin \u03b8`!)."),
            ],
        },
        {
            "num": "11.2",
            "title": "Inverse Trigonometry (`sin^{-1}, cos^{-1}, tan^{-1}`) & Exact Values",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  INVERSES",
            "paragraphs": [
                "When two sides are known, apply the inverse function: `cos \u03b8 = 7/11 \u21d2 \u03b8 = cos^{-1}(7/11) \u2248 50.5\u00b0`. Note the crucial notation warning: **`sin^{-1}(x)` means `arcsin(x)`** (inverse function), whereas `(sin x)^{-1} = 1 / sin x` is the reciprocal! Also verify your calculator displays **`DEG` (`D`)**, never `RAD`, when working in degrees!",
            ],
        },
        {
            "num": "11.3",
            "title": "Angles of Elevation, Depression & Bearing-Trigonometry",
            "Badge": "CRITERION A, D  \u2666  SPACE  \u2666  SURVEYING",
            "paragraphs": [
                "Both the **angle of elevation** (looking **up** from horizontal) and the **angle of depression** (looking **down** from horizontal!) are **ALWAYS measured from the HORIZONTAL**, NEVER from the vertical cliff/wall! Because the observer's horizontal eyeline at the cliff top is parallel to the horizontal sea below, **alternate interior angles prove `Angle of Depression from Top = Angle of Elevation from Bottom`**!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.right_triangle_trig(c, x, y, w, h, a="85 m (Sea)", b="42 m (Cliff)", hyp="Line of Sight", angle_lbl="\u03b8", mode="trig"),
                "h": 66,
                "cap": "Angle of depression from cliff top equals interior angle \u03b8 at the boat by alternate angles.",
            },
        },
        {
            "num": "11.4",
            "title": "3D Right-Angled Trigonometry: Line–Plane Inclination Angles",
            "Badge": "CRITERION A, D  \u2666  SPACE  \u2666  3D PROJECTION",
            "paragraphs": [
                "The angle between a 3D sloping rod `AG` and a flat floor `ABCD` is the angle between **`AG` and its orthogonal shadow `AC` directly beneath `G` on the floor**: `tan \u03b8 = CG / AC`!",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Unknown in the Denominator (`Finding Hypotenuse`)",
            "problem": "In right `\u25b3PQR` (`\u2220Q = 90\u00b0`), `\u2220P = 52\u00b0` and `PQ = 9.4 cm`. Find hypotenuse `PR` (`2` d.p.).",
            "steps": [
                ("`PQ` is Adjacent to `52\u00b0`, `PR` is Hypotenuse (`CAH`)", "`cos 52\u00b0 = 9.4 / PR`"),
                ("Rearrange (`PR` up, `cos 52\u00b0` down)", "`PR = 9.4 / cos 52\u00b0 \u2248 9.4 / 0.61566 \u2248 15.27 cm`"),
            ],
            "answer": "`PR \u2248 15.27 cm`",
            "check": "`15.27 > 9.4` (hypotenuse MUST exceed leg!) \u2713.",
        },
        {
            "title": "Finding an Acute Angle via Inverse Sine",
            "problem": "A `6.5 m` loading ramp rises `1.4 m` vertically. Find the angle `\u03b8` the ramp makes with horizontal ground (`1` d.p.).",
            "steps": [
                ("`1.4 m` is Opposite, `6.5 m` is Hypotenuse (`SOH`)", "`sin \u03b8 = 1.4 / 6.5`"),
                ("Apply `sin^{-1}`", "`\u03b8 = sin^{-1}(1.4 / 6.5) \u2248 12.4\u00b0`"),
            ],
            "answer": "`12.4\u00b0`",
            "check": "Small ratio `~0.215` matches gentle `12.4\u00b0` incline \u2713.",
        },
        {
            "title": "Exact Surd Trigonometry Without a Calculator",
            "problem": "In `\u25b3ABC` (`\u2220B = 90\u00b0`), `\u2220A = 30\u00b0` and `AC = 12\u221a3 cm`. Find exact integer/surd lengths `BC` and `AB`.",
            "steps": [
                ("`BC = AC sin 30\u00b0` (`sin 30\u00b0 = 1/2`)", "`BC = 12\u221a3 \u00d7 (1/2) = 6\u221a3 cm`"),
                ("`AB = AC cos 30\u00b0` (`cos 30\u00b0 = \u221a3/2`)", "`AB = 12\u221a3 \u00d7 (\u221a3 / 2) = 6 \u00d7 3 = 18 cm`"),
            ],
            "answer": "`BC = 6\u221a3 cm`, `AB = 18 cm`",
            "check": "`18^2 + (6\u221a3)^2 = 324 + 108 = 432 = (12\u221a3)^2` \u2713!",
        },
        {
            "title": "Angle of Depression From a Lighthouse",
            "problem": "A lighthouse lantern sits `48 m` above sea level. Two kayaks lie due East in line at angles of depression `32\u00b0` and `19\u00b0`. Find the distance **between** the two kayaks (`1` d.p.).",
            "steps": [
                ("Horizontal distances `d_1` and `d_2` from cliff base", "`d_1 = 48 / tan 32\u00b0 \u2248 76.816 m`; `d_2 = 48 / tan 19\u00b0 \u2248 139.402 m`"),
                ("Subtract", "`d_2 - d_1 \u2248 62.6 m`"),
            ],
            "answer": "`62.6 m`",
            "check": "Steeper depression (`32\u00b0`) is the closer kayak (`76.8 m`) \u2713.",
        },
        {
            "title": "Bearings Combined With Right-Angled Trigonometry",
            "problem": "A patrol vessel sails `18 km` due North from `P` to `Q`, then `25 km` due East from `Q` to `R`. Find the **three-figure bearing** of `R` from `P` (`nearest degree`).",
            "steps": [
                ("In right `\u25b3PQR` (`\u2220Q = 90\u00b0`), `\u2220QPR` is clockwise from North!", "`tan(\u2220QPR) = 25 / 18 \u21d2 \u2220QPR = tan^{-1}(25/18) \u2248 54.2\u00b0`"),
                ("Format as `3`-figure bearing", "`054\u00b0`"),
            ],
            "answer": "`054\u00b0`",
            "check": "Since `25 > 18`, bearing East of North exceeds `045\u00b0` \u2713.",
        },
        {
            "title": "3D Inclination of a Cuboid Space Diagonal",
            "problem": "Room `ABCDEFGH` has floor `AB = 8 m, BC = 6 m` and height `CG = 5 m`. Find the angle that space diagonal `AG` makes with the horizontal floor `ABCD` (`1` d.p.).",
            "steps": [
                ("Floor shadow `AC`", "`AC = \u221a(8^2 + 6^2) = 10 m`"),
                ("In vertical right `\u25b3ACG` (`CG = 5, AC = 10`)", "`tan \u03b8 = 5 / 10 = 0.5 \u21d2 \u03b8 = tan^{-1}(0.5) \u2248 26.6\u00b0`"),
            ],
            "answer": "`26.6\u00b0`",
            "check": "Combines Ch 9 floor diagonal + Ch 10 inverse tangent seamlessly \u2713.",
        },
    ],
    "mispractices": [
        {"title": "Putting Angle of Depression Against the VERTICAL Cliff!", "work": "Marked `32\u00b0` between the vertical lighthouse wall and the line of sight!", "prompt": "Depression is measured down from the **HORIZONTAL** eyeline!", "fix": "Against the vertical wall the angle is `90\u00b0 - 32\u00b0 = 58\u00b0`, while at the boat it is `32\u00b0`!"},
        {"title": "Calculator Accidentally Left in RADIAN Mode!", "work": "`10 sin 30 = -9.88`!", "prompt": "Can a side length be `-9.88 cm`?!", "fix": "Check **`DEG`** indicator (`sin 30\u00b0 = +0.5` quick sanity test before every exam!)."},
        {"title": "Multiplying Instead of Dividing When `x` Is in the Denominator", "work": "`cos 52\u00b0 = 9.4 / x \u21d2 x = 9.4 cos 52\u00b0 = 5.79 cm < 9.4`!", "prompt": "Can hypotenuse `x` be *shorter* than leg `9.4 cm`?!", "fix": "`x = 9.4 / cos 52\u00b0 = 15.27 cm`."},
        {"title": "Trying `sin^{-1}(1.45)` (Swapped `H` and `O`!)", "work": "Calculator displayed `MATH ERROR` on `sin^{-1}(13 / 9)`.", "prompt": "Can `Opposite` exceed `Hypotenuse`?!", "fix": "`|sin \u03b8| \u2264 1` and `|cos \u03b8| \u2264 1` always (`9 / 13`, never `13 / 9`)!"},
        {"title": "Forgetting Observer's `1.6 m` Clinometer Eye Height!", "work": "Reported `d tan \u03b8` as total tree height from ground.", "prompt": "Where was the horizontal `0\u00b0` line of the clinometer?", "fix": "Add observer's eye height `+ h_{eye}` at the end!"},
        {"title": "Confusing `sin^{-1}(x)` With `1 / sin(x)`", "work": "Typed `1 / sin(0.5)` to find `\u03b8` when `sin \u03b8 = 0.5`.", "prompt": "Use `SHIFT + SIN` (`arcsin`)!", "fix": "`sin^{-1}(0.5) = 30\u00b0`."},
        {"title": "Applying `SOH-CAH-TOA` Directly to an Obtuse/Scalene Triangle!", "work": "Used `tan` on a `70\u00b0\u201350\u00b0\u201360\u00b0` triangle with no `90\u00b0` corner.", "prompt": "Drop a perpendicular altitude first (or wait for Sine/Cosine Rule in MYP 4)!", "fix": "`SOH-CAH-TOA` applies strictly inside **right-angled** triangles."},
        {"title": "Subtracting Angles Instead of Distances (`tan(32\u00b0 - 19\u00b0)`!)", "work": "Found kayak separation as `48 / tan(13\u00b0)`!", "prompt": "`tan(A - B) \u2260 tan A - tan B`!", "fix": "Calculate `d_1` and `d_2` separately, THEN subtract `d_2 - d_1`!"},
    ],
    "challenge_spotlight": {
        "title": "Ancient Eratosthenes & Aristarchus Solar Surveying",
        "problem": "An explorer stands at `A` seeing a mountain peak at `30\u00b0` elevation, walks `200 m` straight toward the mountain on flat ground to `B`, and now measures `45\u00b0` elevation. Prove the peak's exact height above eye level is `100(\u221a3 + 1) m`!",
        "hint": "At `45\u00b0`, horizontal remaining distance `x = H`! At `30\u00b0`, `tan 30\u00b0 = H / (H + 200) = 1/\u221a3`.",
        "solution_outline": "`\u221a3 H = H + 200 \u21d2 H(\u221a3 - 1) = 200 \u21d2 H = 200 / (\u221a3 - 1) = 200(\u221a3 + 1) / 2 = 100(\u221a3 + 1) \u2248 273.2 m`!",
    },
    "applications_title": "Solar-Array Latitude Tilt, Coastal Lighthouse Navigation, Clinometer Forestry & 3D Roof Pitch",
    "idu": ("Sciences (Physics — Vector Force Components `F cos \u03b8, F sin \u03b8`)", "Resolving inclined-plane gravity and wind forces into perpendicular components."),
    "service": "Community Project: Building straw-and-plumbline clinometers to map rooftop solar-tilt suitability and shade angles across community buildings.",
    "rubrics": default_rubrics(10, "Solar-Array Shadow Pitch & Two-Point Cliff Clinometry"),
    "summary": [
        "`sin \u03b8 = Opp/Hyp`,  `cos \u03b8 = Adj/Hyp`,  `tan \u03b8 = Opp/Adj` (`tan \u03b8 = sin \u03b8 / cos \u03b8`, `sin^2\u03b8 + cos^2\u03b8 = 1`).",
        "Exact triangles: `(1, 1, \u221a2)` for `45\u00b0`; `(1, \u221a3, 2)` for `30\u00b0` and `60\u00b0`.",
        "Angles of elevation and depression are **both measured from the horizontal** (equal by alternate interior angles).",
        "Line-to-plane angle in 3D is measured between the 3D segment and its orthogonal projection shadow on the plane.",
    ],
    "glossary": [
        ("Sine (`sin \u03b8`)", "Ratio `Opposite / Hypotenuse` in a right-angled triangle."),
        ("Cosine (`cos \u03b8`)", "Ratio `Adjacent / Hypotenuse` in a right-angled triangle."),
        ("Tangent (`tan \u03b8`)", "Ratio `Opposite / Adjacent` (`gradient` of hypotenuse relative to adjacent leg)."),
        ("Angle of elevation / depression", "Upward / downward acute angle between horizontal line of sight and target ray."),
        ("Clinometer", "Inclinometer instrument measuring angles of elevation or depression."),
    ],
    "reflections": [
        "Why does typing `sin(30)` at the start of every calculator test (`= 0.5`) save students from Radian-mode disasters?",
        "How did two tiny triangles `(1,1,\u221a2)` and `(1,\u221a3,2)` replace memorising `9` surd fractions?",
        "How will we find sides and angles in **non-right** scalene triangles in *MYP Mathematics 4*? (`Sine Rule` & `Cosine Rule`!)",
        "Next in Chapter 12: circular arcs, sectors, cones, pyramids, and spheres powered by Pythagoras and trigonometry!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
