"""MYP Mathematics 4 — Chapter 11: Right-Triangle Trigonometry, Bearings, Elevation and 3D Trigonometry."""
import diagrams as D
from qgen_myp4 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 11,
    "branch": "Geometry and Trigonometry",
    "unit_title": "Multi-Triangle Surveying, Vector Components & 3D Plane Angles",
    "title": "Right & Non-Right Trigonometry, Bearings and 3D Problems",
    "kicker": "TRIGONOMETRY  \u00b7  STANDARD & [EXTENDED]  \u00b7  BEARINGS, 3D & SINE/COSINE RULES",
    "key_concept": "Relationships",
    "related_concepts": "Space, Models, Quantity",
    "global_context": "Orientation in space and time",
    "exploration": "scale, duration, frequency and variability",
    "soi": "Non-right triangle laws and orthogonal 3D projections model spatial relationships among distance and angular quantities across varied terrain scales.",
    "factual": "How do the Sine Rule (including the ambiguous `SSA` case), Cosine Rule, `1/2 ab sin C`, bearing components, and 3D line-plane angles solve spatial problems?",
    "conceptual": "How does the Cosine Rule generalize Pythagoras' theorem smoothly to acute and obtuse spatial triangles via the `-2ab cos C` correction term?",
    "debatable": "When surveying mountainous terrain or air corridors, how small an angular measurement error can invalidate a long-range spatial model?",
    "concept_link": "Sine, Cosine, and 3D projection **models** link angular and length **quantities** through invariant trigonometric **relationships** across **space**.",
    "gc_link": "Exploring **Orientation in space and time** (*scale, duration, frequency and variability*), multi-leg aviation bearings and geodesy triangulate vast landscapes.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (orthogonal N/E components & 3D dihedral slices) & Self-management (guard digits!)",
    "intro": (
        "Building on MYP 3 Chapter 11's single right-triangle `SOH-CAH-TOA`, Chapter 11 tackles **coupled "
        "two-triangle elevation/depression systems** (`inaccessible mountain bases`), **multi-leg bearing courses** "
        "resolved into North/South and East/West components, **Pythagorean trigonometric identities**, and "
        "**`[EXTENDED]` 3D trigonometry**—distinguishing **line–plane inclination angles** from **plane–plane "
        "dihedral angles** inside cuboids, wedges, and pyramids."
    ),
    "objectives": [
        "Solve **two-station elevation/depression systems** (`H = d / (cot \u03b1 - cot \u03b2)`) where the base distance is unknown.",
        "Resolve multi-leg three-figure bearing journeys into `(\u0394East, \u0394North)` components to find resultant distance & return bearing.",
        "Prove and apply the fundamental acute identities `tan \u03b8 \u2261 sin \u03b8 / cos \u03b8` and `sin^2\u03b8 + cos^2\u03b8 \u2261 1`.",
        "**`[EXTENDED]`** Calculate **line–plane angles** and **dihedral angles between two planes** (`sloping pyramid face vs base`).",
    ],
    "prior": "MYP 3 Chapters 10 & 11 (3D Pythagoras, `SOH-CAH-TOA`, exact surds & single-triangle elevation)",
    "warmup_diag": lambda c, x, y, w, h: D.mensuration_shape(c, x, y, w, h, kind="cuboid", dims=("12 cm", "9 cm", "8 cm")),
    "warmup_diag_h": 60,
    "explore": {
        "title": "`[EXTENDED]` Edge Inclination vs Face Pitch on a Roof Pyramid—Why Are They DIFFERENT Angles?!",
        "intro": "Consider a square-based pyramid `VABCD` with square base side `12 m` (centre `O`) and vertical height `VO = 6 m`.",
        "steps": [
            "**Corner ridge `VA` to floor:** `OA` is half the diagonal `= 6\u221a2 \u2248 8.49 m`, so `\u2220VAO = tan^{-1}(6 / (6\u221a2)) = tan^{-1}(1/\u221a2) \u2248 35.3\u00b0`.",
            "**Sloping triangular face `VBC` to floor (`dihedral angle`!):** drop from `O` perpendicular to **midpoint `M`** of `BC` (`OM = 6 m`), so `\u2220VMO = tan^{-1}(6 / 6) = 45.0\u00b0`!",
            "Why is climbing straight up the middle of face `VBC` (`45.0\u00b0`) **steeper** than walking up the corner ridge `VA` (`35.3\u00b0`)?!",
        ],
        "conjecture": "Same vertical rise `VO = 6 m` over a shorter horizontal run (`OM = 6 m < OA = 8.49 m`) makes the **face dihedral angle `\u2220VMO` strictly steeper** than the **corner-edge inclination `\u2220VAO`**!",
    },
    "sections": [
        {
            "num": "11.1",
            "title": "Two-Station Surveying & Coupled Right-Triangle Systems",
            "Badge": "CRITERION A, D  \u2666  MODELS  \u2666  INACCESSIBLE HEIGHTS",
            "paragraphs": [
                "You cannot walk inside a solid mountain to measure horizontal distance `x` to the point under its summit! Instead, measure elevation `\u03b1` at `A`, walk known distance `d` toward the peak to `B`, and measure `\u03b2`: from `x = H / tan \u03b2` and `x + d = H / tan \u03b1`, subtracting eliminates `x` immediately: **`d = H(1/tan \u03b1 - 1/tan \u03b2)`**!",
            ],
            "key_terms": [
                ("Orthogonal projection", "Perpendicular shadow of a 3D point/segment onto a reference plane."),
                ("Dihedral angle", "Angle between two intersecting planes, measured perpendicular to their line of intersection."),
            ],
        },
        {
            "num": "11.2",
            "title": "Multi-Leg Bearing Navigation via `(East, North)` Components",
            "Badge": "CRITERION A, C  \u2666  SPACE  \u2666  DEAD RECKONING",
            "paragraphs": [
                "For any leg of length `r` on three-figure bearing `\u03b8` (`measured clockwise from North`!), **North displacement `= r cos \u03b8`** and **East displacement `= r sin \u03b8`** (`even for obtuse/reflex \u03b8`, or resolve inside the quadrant's acute right triangle with clear `N/S` & `E/W` arrows!). Summing `\u03a3East` and `\u03a3North` across `2` or `3` legs reduces the entire voyage to **one final right triangle**!",
            ],
        },
        {
            "num": "11.3",
            "title": "Fundamental Acute Identities (`sin^2\u03b8 + cos^2\u03b8 \u2261 1`, `tan \u03b8 \u2261 sin \u03b8 / cos \u03b8`)",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  IDENTITIES",
            "paragraphs": [
                "Dividing Pythagoras `O^2 + A^2 = H^2` by `H^2` proves **`sin^2\u03b8 + cos^2\u03b8 \u2261 1`** for every angle `\u03b8`! Dividing `O/H` by `A/H` proves **`tan \u03b8 \u2261 sin \u03b8 / cos \u03b8`**. Thus knowing `sin \u03b8 = 8/17` (`acute`) gives `cos \u03b8 = \u221a(1 - 64/289) = 15/17` and `tan \u03b8 = 8/15` **exact—without ever touching `sin^{-1}`**!",
            ],
        },
        {
            "num": "11.4",
            "title": "`[EXTENDED]` 3D Trigonometry: Line–Plane vs Plane–Plane (`Dihedral`) Angles",
            "Badge": "CRITERION A, C  \u2666  SPACE  \u2666  [EXTENDED]",
            "paragraphs": [
                "Two golden rules prevent every 3D geometry mistake:\n"
                "1. **Angle between line `VP` and plane `\u03a0`:** drop perpendicular `VO \u22a5 \u03a0`; the required angle is **`\u2220VPO`** (between `VP` and its shadow `OP`).\n"
                "2. **Dihedral angle between two planes `\u03a0_1` and `\u03a0_2` meeting along edge `BC`:** pick `M` on hinge line `BC` so **`VM \u22a5 BC` in `\u03a0_1`** AND **`OM \u22a5 BC` in `\u03a0_2`**—the required angle is **`\u2220VMO`**!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.right_triangle_trig(c, x, y, w, h, a="OM = s/2", b="VO = h", hyp="VM (apothem)", angle_lbl="\u2220VMO", mode="trig"),
                "h": 58,
                "cap": "[EXTENDED] Dihedral angle \u2220VMO between pyramid face VBC and base ABCD uses midpoint M of BC.",
            },
        },
        {
            "num": "11.5",
            "title": "`[EXTENDED]` Obtuse Angles (`0\u00b0\u2013180\u00b0`), Area `(1/2)ab sin C`, Sine Rule & Cosine Rule",
            "Badge": "CRITERION A, D  \u2666  MODELS  \u2666  [EXTENDED] NON-RIGHT TRIG",
            "paragraphs": [
                "In **`[EXTENDED]`** Year 4 (and Standard/Extended Year 5), trigonometry breaks free of `90\u00b0` triangles via the **upper unit semicircle** `(cos \u03b8, sin \u03b8)`:\n"
                "\u2022 **Supplementary Identities (`0\u00b0 \u2264 \u03b8 \u2264 180\u00b0`):** **`sin(180\u00b0 - \u03b8) = sin \u03b8 > 0`**, whereas **`cos(180\u00b0 - \u03b8) = -cos \u03b8`** (`obtuse cosines are NEGATIVE`!).\n"
                "\u2022 **Triangle Area (`SAS`):** **`Area = (1/2) a b sin C`** (`two sides and their INCLUDED angle`).\n"
                "\u2022 **Sine Rule (`AAS / ASA / SSA`):** **`a / sin A = b / sin B = c / sin C`** (in `SSA`, check whether obtuse `180\u00b0 - A` also leaves `A + B < 180\u00b0`!).\n"
                "\u2022 **Cosine Rule (`SAS / SSS`):** **`c^2 = a^2 + b^2 - 2ab cos C`**   and   **`cos C = (a^2 + b^2 - c^2) / (2ab)`** (which automatically finds obtuse `C > 90\u00b0` whenever `a^2 + b^2 < c^2`!).",
            ],
            "key_terms": [
                ("Sine Rule", "`a / sin A = b / sin B = c / sin C` linking opposite side–angle pairs."),
                ("Cosine Rule", "Generalised Pythagoras `c^2 = a^2 + b^2 - 2ab cos C` for `SAS` and `SSS` triangles."),
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Two-Station Mountain Height (`Unknown Base Distance`)",
            "problem": "From `A`, a volcano summit has angle of elevation `24\u00b0`. Walking `500 m` straight toward the volcano on flat ground to `B` raises the elevation to `38\u00b0`. Find the summit height `H` above the plain (`1` d.p.).",
            "steps": [
                ("Express `x_A = H / tan 24\u00b0` and `x_B = H / tan 38\u00b0`", "`H / tan 24\u00b0 - H / tan 38\u00b0 = 500`"),
                ("Factor `H` and divide (keep full calculator precision!)", "`H(2.24604 - 1.27994) = 500 \u21d2 H = 500 / 0.96610 \u2248 517.5 m`"),
            ],
            "answer": "`517.5 m`",
            "check": "`x_B \u2248 662.4 m`, `x_A \u2248 1162.4 m` (`diff = 500.0 m`) \u2713!",
        },
        {
            "title": "Two-Leg Bearing Course via `(East, North)` Components",
            "problem": "A rescue boat sails `24 km` from `H` on bearing `035\u00b0` to `P`, then `18 km` on bearing `130\u00b0` (`40\u00b0` South of East) to `Q`. Find distance `HQ` (`1` d.p.) and the bearing of `Q` from `H` (`nearest degree`).",
            "steps": [
                ("Sum East & North components!", "`\u0394E = 24 sin 35\u00b0 + 18 cos 40\u00b0 \u2248 13.766 + 13.789 = 27.555 km`"),
                ("`\u0394N = 24 cos 35\u00b0 - 18 sin 40\u00b0`!", "`\u0394N \u2248 19.660 - 11.570 = +8.090 km` (`still North of H`!)"),
                ("Resultant `HQ` & bearing", "`HQ = \u221a(27.555^2 + 8.090^2) \u2248 28.7 km`; `\u03b8 = tan^{-1}(27.555 / 8.090) \u2248 73.6\u00b0 \u2192 074\u00b0`"),
            ],
            "answer": "`28.7 km` on bearing `074\u00b0`",
            "check": "Component resolution didn't even need Cosine Rule—and works for `5` legs just as easily as `2`!",
        },
        {
            "title": "`[EXTENDED]` Rectangular-Base Pyramid: TWO Different Face Dihedral Angles!",
            "problem": "Right pyramid `VABCD` has rectangular base `AB = 16 m`, `BC = 10 m`, and height `VO = 12 m`. Find `(a)` the angle between face `VBC` and the base, and `(b)` the angle between face `VAB` and the base (`1` d.p.).",
            "steps": [
                ("Part (a) perpendicular from `O` to `BC` has length `AB / 2 = 8 m`!", "`tan \u03b1 = 12 / 8 = 1.5 \u21d2 \u03b1 \u2248 56.3\u00b0`"),
                ("Part (b) perpendicular from `O` to `AB` has length `BC / 2 = 5 m`!", "`tan \u03b2 = 12 / 5 = 2.4 \u21d2 \u03b2 \u2248 67.4\u00b0`"),
            ],
            "answer": "`(a) 56.3\u00b0`, `(b) 67.4\u00b0`",
            "check": "Watch that swap: distance from centre `O` to side `BC` is half of **`AB` (`8 m`)**, NOT half of `BC`!",
        },
        {
            "title": "`[EXTENDED]` 3D Theodolite Bearing + Elevation Problem!",
            "problem": "A balloon `B` hovers vertically above ground point `G`. Observer `A` due South of `G` sees `B` at `45\u00b0` elevation; Observer `C` due East of `G` sees `B` at `30\u00b0` elevation. Given `AC = 400 m`, find exact height `BG = h`!",
            "steps": [
                ("Express ground legs in terms of `h`!", "`AG = h / tan 45\u00b0 = h`; `CG = h / tan 30\u00b0 = h\u221a3`"),
                ("Since `A` is South and `C` is East of `G`, `\u2220AGC = 90\u00b0`!", "`AG^2 + CG^2 = AC^2 \u21d2 h^2 + 3h^2 = 400^2 \u21d2 4h^2 = 160000 \u21d2 h = 200 m`!"),
            ],
            "answer": "`h = 200 m`",
            "check": "`AG = 200 m`, `CG = 200\u221a3 m \u21d2 \u221a(40000 + 120000) = 400 m` \u2713!",
        },
        {
            "title": "Exact Trigonometric Identity Without Finding `\u03b8`",
            "problem": "Given acute `\u03b8` with `cos \u03b8 = 2/3`, find exact surd values of `sin \u03b8` and `tan \u03b8`.",
            "steps": [
                ("Use `sin^2\u03b8 = 1 - cos^2\u03b8`", "`sin^2\u03b8 = 1 - 4/9 = 5/9 \u21d2 sin \u03b8 = \u221a5 / 3`"),
                ("Divide `sin \u03b8 / cos \u03b8`", "`tan \u03b8 = (\u221a5 / 3) \u00f7 (2/3) = \u221a5 / 2`"),
            ],
            "answer": "`sin \u03b8 = \u221a5 / 3`, `tan \u03b8 = \u221a5 / 2`",
            "check": "If you used `cos^{-1}(2/3) \u2248 48.19\u00b0`, you would lose exact surd form!",
        },
        {
            "title": "3D Cheese-Wedge Ramp Diagonal Inclination",
            "problem": "A right-triangular prism ramp is `6 m` wide (`AB`), `8 m` deep horizontally (`BC`), and rises `3 m` vertically (`CD`) along the back wall. Find the angle that corner-to-corner diagonal `AD` makes with the horizontal floor (`1` d.p.).",
            "steps": [
                ("Floor shadow of `AD` is `AC`", "`AC = \u221a(6^2 + 8^2) = 10 m`"),
                ("Vertical rise `CD = 3 m`", "`\u03b8 = tan^{-1}(3 / 10) \u2248 16.7\u00b0`"),
            ],
            "answer": "`16.7\u00b0`",
            "check": "Diagonal path (`16.7\u00b0`) is gentler than going straight up the `8 m` face (`tan^{-1}(3/8) = 20.6\u00b0`)—why switchbacks exist on mountain roads!",
        },
        {
            "title": "`[EXTENDED]` Scalene Land Plot via Cosine Rule & `(1/2)ab sin C`",
            "problem": "A triangular nature reserve `ABC` has sides `AB = 90 m`, `AC = 120 m`, and included angle `\u2220BAC = 115\u00b0`. Find `(a)` fence length `BC` (`1` d.p.) and `(b)` the area of the reserve (`nearest m^2`).",
            "steps": [
                ("Part (a) Cosine Rule (`note cos 115\u00b0 < 0, so -2ab cos 115\u00b0 ADDS!`)", "`BC^2 = 90^2 + 120^2 - 2(90)(120) cos 115\u00b0 \u2248 22500 + 9128.6 = 31628.6 \u21d2 BC \u2248 177.8 m`"),
                ("Part (b) Area `(1/2)ab sin C`", "`Area = 0.5 \u00d7 90 \u00d7 120 \u00d7 sin 115\u00b0 \u2248 4,894 m^2`"),
            ],
            "answer": "`(a) 177.8 m`, `(b) 4,894 m^2`",
            "check": "Since `115\u00b0 > 90\u00b0`, `BC = 177.8 m` rightly exceeds Pythagoras `\u221a(90^2+120^2) = 150 m` \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Confusing Pyramid Corner-Edge Angle (`\u2220VAO`) With Face Dihedral Angle (`\u2220VMO`)!", "work": "Used half-diagonal `OA` when asked for the angle between **face `VBC` and the base**.", "prompt": "Two planes meet along line `BC`—drop perpendiculars to **`M` on `BC`**!", "fix": "Face–base uses midpoint `OM`; edge–base uses corner `OA`!"},
        {"title": "Using `BC/2` Instead of `AB/2` for `OM` on a Rectangular Pyramid!", "work": "Distance from centre `O` to edge `BC` taken as `BC / 2`.", "prompt": "Sketch rectangle `ABCD` from above!", "fix": "From centre `O` across to side `BC` runs parallel to **`AB`**, so `OM = AB / 2`!"},
        {"title": "Rounding `1 / tan 24\u00b0` to `2.2` Mid-Problem (`Huge Surveying Drift`!)", "work": "`500 / (2.2 - 1.3) = 555.6 m` (`off by 38 metres`!!).", "prompt": "Subtracting two rounded numbers magnifies relative error!", "fix": "Keep at least `5\u20136` guard digits (`or Ans memory`) until the final line."},
        {"title": "Swapping `sin` and `cos` on Bearings (`Bearing Is From NORTH, Not East`!)", "work": "Used `r cos \u03b8` for East and `r sin \u03b8` for North on bearing `035\u00b0`.", "prompt": "Bearing `\u03b8` touches the **North** axis (`Adjacent = North`)!", "fix": "For bearing `\u03b8` from North: **`North = r cos \u03b8`, `East = r sin \u03b8`**!"},
        {"title": "Giving Back-Bearing Without Checking Which Quadrant `( \u0394E, \u0394N )` Lies In!", "work": "`\u0394E = +15, \u0394N = -20` (`South-East`), wrote `037\u00b0`!", "prompt": "South-East bearings lie between `090\u00b0` and `180\u00b0`!", "fix": "Always sketch the N-E-S-W compass cross at the `FROM` point (`180\u00b0 - 37\u00b0 = 143\u00b0`)."},
        {"title": "Writing `sin^2\u03b8 = sin(\u03b8^2)` on a Calculator!", "work": "Typed `sin(30^2) = sin(900\u00b0) = 0`!", "prompt": "`sin^2\u03b8` is shorthand for **`(sin \u03b8)^2`**!", "fix": "Type `(sin(30))^2 = 0.25`."},
        {"title": "Measuring Line–Plane Angle to an Arbitrary Slanted Line on the Plane", "work": "Measured `\u2220VAB` instead of `\u2220VAO`.", "prompt": "The line–plane angle is the **minimum** angle `VA` makes with lines in the plane!", "fix": "Always project `V` **perpendicularly** to `O` on the plane."},
        {"title": "Omitting Leading Zero in `074\u00b0`", "work": "Wrote bearing `74\u00b0`.", "prompt": "Three-figure bearings ALWAYS have `3` digits!", "fix": "Write `074\u00b0`."},
    ],
    "challenge_spotlight": {
        "title": "Why Mountain Hairpin Switchbacks Work (`3D Wedge Trigonometry`!)",
        "problem": "A mountain slope pitches upward at `20\u00b0` (`grade 36.4%`—far too steep for trucks, which cap at `8\u00b0`!). If an engineer cuts a straight road diagonally across the `20\u00b0` mountainside at angle `\u03d5` away from the steepest upslope line, prove `sin(road pitch) = sin 20\u00b0 cos \u03d5` and find `\u03d5` so road pitch `= 8\u00b0`!",
        "hint": "`1` metre along the diagonal road climbs `(cos \u03d5)` metres up the slope face, gaining `(cos \u03d5)(sin 20\u00b0)` vertical metres!",
        "solution_outline": "`sin 8\u00b0 = sin 20\u00b0 cos \u03d5 \u21d2 cos \u03d5 = sin 8\u00b0 / sin 20\u00b0 \u2248 0.4069 \u21d2 \u03d5 \u2248 66.0\u00b0` (`24\u00b0` above horizontal contours)—the exact geometry of Alpine switchbacks!",
    },
    "applications_title": "Alpine Switchback Highway Design, Air-Traffic Radar (`3D Range/Azimuth/Elevation`), Roof Carpentry & Geodesy",
    "idu": ("Individuals & Societies (Physical Geography) & Civil Engineering", "Designing mountain highway switchbacks and geodesic triangulation networks."),
    "service": "Community Project: Using two-station clinometry to map tall heritage trees without trespassing onto fenced roots.",
    "rubrics": default_rubrics(9, "Alpine Switchback Pitch & Two-Station Theodolite Survey"),
    "summary": [
        "Two-station elevation (`walk d toward peak`): `H = d / (1/tan \u03b1 - 1/tan \u03b2)`.",
        "Bearing `\u03b8` from North: `North = r cos \u03b8`, `East = r sin \u03b8`.",
        "Identities: `sin^2\u03b8 + cos^2\u03b8 \u2261 1` and `tan \u03b8 \u2261 sin \u03b8 / cos \u03b8`.",
        "**`[EXTENDED]`** Line–plane uses shadow `OP`; dihedral plane–plane uses perpendiculars `VM \u22a5 BC` & `OM \u22a5 BC`.",
    ],
    "glossary": [
        ("Dihedral angle", "Angle between two planes measured in a plane perpendicular to their intersection line."),
        ("Dead reckoning", "Tracking `(East, North)` position by summing component vectors of successive legs."),
        ("Trigonometric identity", "Equation involving trig functions satisfied for every permissible angle `\u03b8`."),
        ("Switchback", "Zigzag diagonal road traverse reducing effective gradient by `cos \u03d5`."),
    ],
    "reflections": [
        "Why did traversing diagonally across a `20\u00b0` slope tame the incline down to `8\u00b0`?",
        "How did resolving bearings into `(East, North)` save us from drawing complicated obtuse triangles?",
        "Next in Chapter 12: **Circular Arcs, Sectors, Chord Segments, Cones, Spheres & 3D Frustums**!",
        "And in MYP 5 Chapter 11, we unlock non-right scalene triangles directly via the **Sine & Cosine Rules**!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
