"""MYP Mathematics 5 — Chapter 10: Coordinate Geometry, Similarity Scale Factors, 3D Mensuration and 3D Trigonometry."""
import diagrams as D
from qgen_myp5 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table

SPEC = {
    "num": 10,
    "branch": "Geometry and Trigonometry",
    "unit_title": "Analytic 2D/3D Geometry, Dimensional Scaling (k, k^2, k^3), Tapered Solids & 3D Bearings",
    "title": "Coordinate Geometry, Similarity Scale Factors, 3D Mensuration and 3D Trigonometry",
    "kicker": "GEOMETRY & TRIGONOMETRY  \u00b7  STANDARD & [EXTENDED]  \u00b7  2D/3D COORDS, SIMILARITY & MENSURATION",
    "key_concept": "Form",
    "related_concepts": "Space, Equivalence, Generalization",
    "global_context": "Orientation in space and time",
    "exploration": "natural and human landscapes and resources",
    "soi": "Analytic coordinate forms, `k : k^2 : k^3` similarity generalizations, and orthogonal projections unify planar equivalence with three-dimensional built space.",
    "factual": "How do 2D/3D coordinates, `k^2` and `k^3` similarity ratios, curved/frustum mensuration, and 3D line-plane or dihedral angles solve spatial problems?",
    "conceptual": "Why does Galileo's square-cube generalization (`area ∝ k^2` vs `volume ∝ k^3`) prevent giant structures or organisms from simply scaling up unchanged in space?",
    "debatable": "In designing towers and reservoirs across human landscapes, should iconic geometric form ever outweigh structural and material efficiency?",
    "concept_link": "Coordinate and similarity **generalizations** connect 2D **equivalence** to 3D **form**, quantifying distances, angles, and capacities across **space**.",
    "gc_link": "Exploring **Orientation in space and time** (*natural and human landscapes and resources*), structural engineering, solar-roof tilt angles, and geodesy unite 2D and 3D geometry.",
    "criteria": "A, B, C, D",
    "atl_focus": "Spatial thinking (isolating 2D right-angled cross-sections inside 3D solids) & Communication (formal congruence/similarity proof structure)",
    "intro": (
        "How does a cellular network build Voronoi coverage boundaries from **perpendicular bisectors**, why does doubling "
        "a spacecraft fuel tank's dimensions multiply its mass **eight-fold (`2^3 = 8`)**, and how do engineers compute the "
        "steepest inclination angle of a roof rafter in **3D space**?! Chapter 10 unites **2D and `[EXTENDED]` 3D coordinate "
        "geometry**, **deductive congruence & similarity proofs with dimensional scale factors (`k, k^2, k^3`)**, **circular "
        "sectors/segments & 3D composite mensuration** (cones, pyramids, spheres, frustums), and **3D Pythagoras, "
        "right-triangle trigonometry & true bearings**."
    ),
    "objectives": [
        "Apply 2D and **`[EXTENDED]` 3D** distance & midpoint formulae, parallel/perpendicular gradient laws (`m_1 m_2 = -1`), and **perpendicular bisector** locus equations.",
        "Write formal deductive **congruence (`SSS, SAS, ASA, RHS`)** and **similarity (`AA, SAS, SSS`)** proofs, and scale lengths by `k`, areas by **`k^2`**, and volumes/masses by **`k^3`**.",
        "Calculate exact and rounded arc lengths, sector/segment areas, and surface areas/volumes/capacities of **pyramids, cones, spheres, hemispheres, and frustums**.",
        "Solve **2D true-bearing** and **3D right-angled trigonometry** problems, including space diagonals and **`[EXTENDED]` angles between a line and a plane or between two planes**.",
    ],
    "prior": "MYP 4 Chapters 10–12 (Similarity, right-angled trigonometry, cones & spheres)",
    "warmup_diag": lambda c, x, y, w, h: D.mensuration_shape(
        c, x, y, w, h, kind="cone", dims=("r = 6 cm", "h = 8 cm", "l = 10 cm")
    ),
    "warmup_diag_h": 58,
    "explore": {
        "title": "Galileo's Square–Cube Law: Why Can an Ant Carry `20\u00d7` Its Body Mass While an Elephant Needs Pillar Legs?!",
        "intro": "Scale every linear dimension of any geometric solid by factor `k > 0` (`length' = k \u00b7 length`):",
        "steps": [
            "Every cross-sectional **area** (`bone/muscle strength` or `heat-loss skin area`) scales by **`k^2`** (`k \u00d7 k`).",
            "Every **volume** (`and mass = \u03c1 V` at constant density!) scales by **`k^3`** (`k \u00d7 k \u00d7 k`)!",
            "Scale an ant up by `k = 100`: its muscle cross-section multiplies by `100^2 = 10,000`, while its weight multiplies by `100^3 = 1,000,000` (`100\u00d7` heavier relative to its own leg strength!)!",
        ],
        "conjecture": "Regardless of whether a shape is a cube, cone, sphere, or aircraft wing, similarity guarantees **`A_2 / A_1 = k^2`** and **`V_2 / V_1 = k^3`**!",
    },
    "sections": [
        {
            "num": "10.1",
            "title": "2D & `[EXTENDED]` 3D Coordinate Geometry and Perpendicular Bisectors",
            "crit": "A, C",
            "paragraphs": [
                "For planar points `A(x_1, y_1)` and `B(x_2, y_2)`:\n"
                "\u2022 **Distance:** `AB = \u221a((x_2 - x_1)^2 + (y_2 - y_1)^2)`;   **Midpoint:** `M = ((x_1+x_2)/2, (y_1+y_2)/2)`.\n"
                "\u2022 **Gradient `m = (y_2 - y_1)/(x_2 - x_1)`:** non-vertical lines are **parallel iff `m_1 = m_2`** and **perpendicular iff `m_1 m_2 = -1`** (`m_\u22a5 = -1/m`).\n"
                "\u2022 **Perpendicular Bisector of `AB`** (`locus of all points equidistant from A and B`): (1) find midpoint `M`; (2) find `m_{AB}` and invert/negate to `m_\u22a5 = -1/m_{AB}`; (3) write `y - y_M = m_\u22a5(x - x_M)` (`or Ax + By + C = 0`)!\n"
                "\u2022 **`[EXTENDED]` 3D Cartesian Space `(x, y, z)`:** Applying Pythagoras twice (`floor diagonal^2 = \u0394x^2 + \u0394y^2`, then `+ \u0394z^2`) proves:\n"
                "**`d_{3D} = \u221a((x_2 - x_1)^2 + (y_2 - y_1)^2 + (z_2 - z_1)^2)`** and **`M_{3D} = ((x_1+x_2)/2, (y_1+y_2)/2, (z_1+z_2)/2)`**!",
            ],
            "key_terms": [
                ("Perpendicular bisector", "Line passing through midpoint `M` of `AB` at `90\u00b0` to `AB`; equidistant locus `{P : PA = PB}`."),
                ("3D space diagonal", "Segment joining opposite vertices across length, width, and height (`d = \u221a(l^2 + w^2 + h^2)`)."),
            ],
        },
        {
            "num": "10.2",
            "title": "Congruence, Similarity Proofs & Dimensional Scale Factors (`k, k^2, k^3`)",
            "crit": "A, B, C",
            "paragraphs": [
                "Two triangles are **congruent (`\u2245`)** under **`SSS, SAS, ASA/AAS, or RHS`** (`never ASS!`), and **similar (`\u223c`)** under **`AA` (`two equal angles`), `SAS` (`proportional sides + equal included angle`), or `SSS` (`three proportional ratios`)**.\n"
                "If Solid `B` is geometrically similar to Solid `A` with **linear scale factor `k = L_B / L_A`** (`[EXTENDED]` including rational/negative centre enlargements where `|k|` governs lengths):\n"
                "**`Area_B / Area_A = k^2`**     and     **`Volume_B / Volume_A = k^3`**!\n"
                "Always recover **`k = \u221a(A_B / A_A)`** or **`k = \u00b3\u221a(V_B / V_A)`** FIRST before converting between surface area and volume!",
            ],
        },
        {
            "num": "10.3",
            "title": "Circular Sectors, Segments & 3D Tapered/Curved Mensuration",
            "crit": "A, C, D",
            "paragraphs": [
                "Essential MYP 5 mensuration benchmarks (`degree angle \u03b8`, slant height **`l = \u221a(r^2 + h^2)`**):\n"
                "\u2022 **Sector (`radius r, angle \u03b8\u00b0`):** `Arc = (\u03b8/360) \u00b7 2\u03c0r`,   `Sector Area = (\u03b8/360) \u00b7 \u03c0r^2`,   `Perimeter = 2r + Arc`!\n"
                "\u2022 **Pyramid & Cone (`tapered 1/3 law`):** **`V_{pyr} = (1/3) A_{base} h`**,   **`V_{cone} = (1/3)\u03c0 r^2 h`**,   **`SA_{cone} = \u03c0 r l + \u03c0 r^2`** (`curved \u03c0rl + circular base`).\n"
                "\u2022 **Sphere & Solid Hemisphere:** **`V_{sph} = (4/3)\u03c0 r^3`**,   **`SA_{sph} = 4\u03c0 r^2`**,   **`SA_{solid\u00a0hemi} = 2\u03c0 r^2 + \u03c0 r^2 = 3\u03c0 r^2`**!\n"
                "\u2022 **Frustum (`sliced cone/pyramid`):** Subtract the removed small top cone from the original full cone using **`V_{frust} = V_{big}(1 - k^3)`** where `k = r_{top} / r_{bot}`!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.mensuration_shape(
                    c, x, y, w, h, kind="sphere", dims=("r = 9 cm", "SA = 4 pi r^2", "V = 4/3 pi r^3")
                ),
                "h": 56,
                "cap": "Archimedes' sphere relations: V = (4/3)pi r^3 and SA = 4 pi r^2 (exactly 2/3 of the circumscribing cylinder!).",
            },
        },
        {
            "num": "10.4",
            "title": "True Bearings, Elevation/Depression & `[EXTENDED]` 3D Line–Plane Angles",
            "crit": "A, C, D",
            "paragraphs": [
                "**Three-Figure True Bearings** measure **clockwise from North (`000\u00b0` to `360\u00b0`)** at the word **'FROM'**: because all North rays are parallel, the **back-bearing** of `A` from `B` always differs from the bearing of `B` from `A` by **`\u00b1180\u00b0`** via co-interior parallel-line angles!\n"
                "**`[EXTENDED]` The Angle Between a Line `AP` and a Plane `\u03a0`:** Drop the **perpendicular `PO \u22a5 \u03a0`** from `P` onto its orthogonal shadow `AO` in plane `\u03a0`. The true line–plane angle is **`\u2220PAO`** inside right-angled `\u25b3PAO` (`where sin \u2220PAO = PO / AP` and `tan \u2220PAO = PO / AO`)!\n"
                "**`[EXTENDED]` Angle Between Two Planes (`Dihedral Angle`):** Pick a point `M` on their common intersection edge `BC` (`e.g. midpoint M of a square-pyramid base edge`) and measure the angle between the two rays **both perpendicular to `BC`** at `M`!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.right_triangle_trig(
                    c, x, y, w, h, a="PO = h", b="AO (shadow)", hyp="AP (3D slant)", angle_lbl="\u03b8", mode="trig"
                ),
                "h": 56,
                "cap": "[EXTENDED] Extracting the 2D right-angled shadow triangle PAO to find the angle theta between 3D line AP and horizontal plane Pi.",
            },
        },
        {
            "num": "10.5",
            "title": "Conservation of Volume & Capacity (`1 L = 1000 cm^3`, `1 m^3 = 1000 L`)",
            "crit": "A, D",
            "paragraphs": [
                "When metal is melted and recast (`sphere \u2192 wire cylinder`) or water pours from a conical hopper into a cylindrical tank, **total volume is conserved (`V_{before} = V_{after}`)** — whereas **surface area is NOT conserved**! Keep metric capacity conversions automatic: **`1 mL = 1 cm^3`**, **`1 L = 1000 cm^3 = 1 dm^3`**, and **`1 m^3 = 1000 L = 1,000,000 cm^3`** (`never write 1 m^3 = 100 cm^3` — `100^3 = 10^6`!).",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Perpendicular Bisector Equation (`Voronoi Cell Boundary`)",
            "problem": "Weather stations sit at `A(-2, 5)` and `B(4, -3)`. Find the equation of the perpendicular bisector of `AB` in general integer form `Ax + By + C = 0`.",
            "steps": [
                ("Find midpoint `M` and gradient `m_{AB}`", "`M = ((-2+4)/2, (5-3)/2) = (1, 1)`;   `m_{AB} = (-3 - 5)/(4 - (-2)) = -8/6 = -4/3`"),
                ("Invert/negate to `m_\u22a5 = +3/4` & clear fractions", "`y - 1 = (3/4)(x - 1) \u21d2 4y - 4 = 3x - 3 \u21d2 3x - 4y + 1 = 0`"),
            ],
            "answer": "`3x - 4y + 1 = 0` (`or y = (3/4)x + 1/4`)",
            "check": "Distance check from `(1, 1)`: `PA^2 = 3^2 + (-4)^2 = 25` and `PB^2 = (-3)^2 + 4^2 = 25` \u2713!",
        },
        {
            "title": "`[EXTENDED]` 3D Coordinates — Distance, Midpoint & Sphere Diameter",
            "problem": "Points `P(2, -1, 4)` and `Q(-4, 5, 1)` are opposite ends of a diameter of a sphere. Find the sphere's centre `C` and exact radius `r`.",
            "steps": [
                ("Centre `C` is the 3D midpoint of `PQ`", "`C = ((2-4)/2, (-1+5)/2, (4+1)/2) = (-1, 2, 2.5)`"),
                ("Compute 3D diameter `PQ` & halve", "`PQ = \u221a((-6)^2 + 6^2 + (-3)^2) = \u221a(36 + 36 + 9) = \u221a81 = 9 \u21d2 r = 4.5` (`9/2`)"),
            ],
            "answer": "Centre `C(-1, 2, 5/2)`, radius `r = 9/2 = 4.5`",
            "check": "Pythagorean quadruple `6^2 + 6^2 + 3^2 = 81 = 9^2` makes `PQ = 9` exact!",
        },
        {
            "title": "Converting Between Area Ratio and Volume Ratio (`k^2 \u2194 k^3`)",
            "problem": "Two geometrically similar wind-turbine blades have total surface areas `18 m^2` and `50 m^2`. If the smaller blade has volume `0.54 m^3`, find the volume of the larger blade.",
            "steps": [
                ("Simplify `A_2 / A_1 = k^2` to extract `k` FIRST!", "`k^2 = 50 / 18 = 25 / 9 \u21d2 k = \u221a(25/9) = 5/3`"),
                ("Multiply smaller volume by `k^3 = (5/3)^3 = 125/27`!", "`V_2 = 0.54 \u00d7 (125 / 27) = (54/100) \u00d7 (125/27) = 2 \u00d7 1.25 = 2.50 m^3`"),
            ],
            "answer": "`2.5 m^3`",
            "check": "Never multiply `0.54` by `50/18` (`1.50 m^3` — wrong!); volume scales as `(5/3)^3`, not `(5/3)^2`!",
        },
        {
            "title": "Frustum Volume & Total Surface Area of a Composite Silo",
            "problem": "A grain hopper is a frustum formed by slicing a small cone of radius `3 m`, height `4 m` off the tip of a similar large cone of radius `9 m`, height `12 m`. Find its exact volume in terms of `\u03c0`.",
            "steps": [
                ("Compute `V_{big} - V_{small}` (`or V_{big}(1 - (1/3)^3)`!)", "`V_{big} = (1/3)\u03c0(9^2)(12) = 324\u03c0 m^3`;   `V_{small} = (1/3)\u03c0(3^2)(4) = 12\u03c0 m^3`"),
                ("Subtract", "`V_{frust} = 324\u03c0 - 12\u03c0 = 312\u03c0 m^3` (`\u2248 980 m^3`)"),
            ],
            "answer": "`312\u03c0 m^3` (`\u2248 980 m^3`, or `980,000 L` capacity)",
            "check": "Scale-factor shortcut: `k = 3/9 = 1/3 \u21d2 324\u03c0(1 - 1/27) = 324\u03c0(26/27) = 12\u03c0 \u00d7 26 = 312\u03c0` \u2713!",
        },
        {
            "title": "Rolling a Sector Into a Hollow 3D Cone!",
            "problem": "A flat sector of radius `R = 15 cm` and central angle `216\u00b0` has its straight radii taped together to form an open cone of base radius `r` and vertical height `h`. Find `r` and `h`!",
            "steps": [
                ("Key insight: sector radius `R` becomes **slant height `l = 15 cm`**, and sector arc equals base circumference `2\u03c0r`!", "`(216/360) \u00d7 2\u03c0(15) = 2\u03c0r \u21d2 r = (3/5)(15) = 9 cm`"),
                ("Apply Pythagoras `r^2 + h^2 = l^2` (`NOT h = 15`!)", "`h = \u221a(15^2 - 9^2) = \u221a(225 - 81) = \u221a144 = 12 cm`"),
            ],
            "answer": "`r = 9 cm`, vertical height `h = 12 cm`",
            "check": "Notice `r / l = \u03b8 / 360\u00b0 = 216 / 360 = 3/5`, forming a classic `9–12–15` right triangle!",
        },
        {
            "title": "`[EXTENDED]` 3D Pyramid — Angle Between Slant Edge and Horizontal Base",
            "problem": "Right square-based pyramid `VABCD` has square base `ABCD` of side `10 cm` and vertical height `VO = 12 cm` above base centre `O`. Find (a) slant edge `VA` and (b) the angle `VA` makes with base plane `ABCD` (`1 d.p.`).",
            "steps": [
                ("Find half-diagonal `OA` in horizontal square `ABCD` first!", "`AC = \u221a(10^2 + 10^2) = \u221a200 = 10\u221a2 cm \u21d2 OA = 5\u221a2 cm`"),
                ("Solve vertical right `\u25b3VOA` (`VO \u22a5 OA`)", "(a) `VA = \u221a(12^2 + (5\u221a2)^2) = \u221a(144 + 50) = \u221a194 \u2248 13.9 cm`; (b) `tan \u2220VAO = VO / OA = 12 / (5\u221a2) \u2248 1.6971 \u21d2 \u2220VAO \u2248 59.5\u00b0`"),
            ],
            "answer": "(a) `VA = \u221a194 \u2248 13.9 cm`; (b) `\u2220VAO \u2248 59.5\u00b0`",
            "check": "Contrast edge-to-base `\u2220VAO = 59.5\u00b0` with **face-to-base dihedral angle** `tan^{-1}(12 / 5) = 67.4\u00b0` (`slant face is steeper than corner edge!`)!",
        },
        {
            "title": "Back-Bearings & Right-Angled Rescue Intercept",
            "problem": "Helicopter `H` flies `36 km` on bearing `035\u00b0` from base `B` to point `P`, then turns `90\u00b0` clockwise onto bearing `125\u00b0` and flies `48 km` to `Q`. Find (a) direct distance `BQ` and (b) the bearing of **base `B` FROM `Q`** (`nearest 0.1\u00b0`).",
            "steps": [
                ("Notice `125\u00b0 - 035\u00b0 = 90\u00b0`, so `\u2220BPQ = 90\u00b0`!", "(a) `BQ = \u221a(36^2 + 48^2) = 12\u221a(3^2 + 4^2) = 60 km`"),
                ("Find `\u2220PBQ`, bearing of `Q` from `B`, then add `180\u00b0` for back-bearing!", "`tan \u2220PBQ = 48/36 = 4/3 \u21d2 \u2220PBQ \u2248 53.13\u00b0`; bearing of `Q` from `B` `= 035\u00b0 + 53.13\u00b0 = 088.1\u00b0 \u21d2` bearing of `B` **from `Q`** `= 088.1\u00b0 + 180\u00b0 = 268.1\u00b0`!"),
            ],
            "answer": "(a) `BQ = 60 km`; (b) `268.1\u00b0`",
            "check": "`Q` lies almost due East (`088.1\u00b0`) of `B`, so looking back from `Q` to `B` points almost due West (`268.1\u00b0`) \u2713!",
        },
    ],
    "challenge_spotlight": {
        "title": "Archimedes' Tombstone Theorem (`Cone : Sphere : Cylinder = 1 : 2 : 3`!)",
        "problem": "A cone, a sphere, and a cylinder all share the **same radius `r`** and the **same total height `h = 2r`**. Prove that their volumes stand in the exact integer ratio **`1 : 2 : 3`**!",
        "hint": "Substitute `h = 2r` into `V_{cone} = (1/3)\u03c0 r^2 h` and `V_{cyl} = \u03c0 r^2 h`!",
        "solution_outline": "`V_{cone} = (1/3)\u03c0 r^2(2r) = (2/3)\u03c0 r^3`; `V_{sph} = (4/3)\u03c0 r^3`; `V_{cyl} = \u03c0 r^2(2r) = (6/3)\u03c0 r^3` — dividing by `(2/3)\u03c0 r^3` gives **`1 : 2 : 3`**! Archimedes was so proud of this discovery that he asked for a sphere inside a cylinder to be carved on his tombstone in Syracuse.",
    },
    "mispractices": [
        {"title": "Multiplying Volume by `k^2` Instead of `k^3`!", "work": "Area ratio `= 9 \u21d2` multiplied volume by `9`.", "prompt": "`k^2 = 9` means linear scale factor `k = 3`, NOT `9`!", "fix": "Extract `k = \u221a9 = 3` first, then scale volume by `k^3 = 3^3 = 27`!"},
        {"title": "Using Vertical Height `h` Instead of Slant Height `l` in `\u03c0 r l`!", "work": "Curved cone area `= \u03c0(6)(8) = 48\u03c0`.", "prompt": "For `r = 6, h = 8`, slant height is `l = \u221a(6^2 + 8^2) = 10`!", "fix": "Always compute `l = \u221a(r^2 + h^2)` before evaluating `\u03c0 r l = 60\u03c0`."},
        {"title": "Forgetting the Flat Circular Base of a Solid Hemisphere (`2\u03c0r^2` vs `3\u03c0r^2`)!", "work": "Total surface area of solid hemisphere `= (1/2)(4\u03c0r^2) = 2\u03c0r^2`.", "prompt": "Slicing a solid sphere in half exposes a flat circular disc `\u03c0r^2`!", "fix": "Hollow bowl `= 2\u03c0r^2`; **solid** hemisphere `= 2\u03c0r^2 + \u03c0r^2 = 3\u03c0r^2`."},
        {"title": "Forgetting the Two Straight Radii in Sector Perimeter!", "work": "Perimeter of sector `= (\u03b8/360) \u00b7 2\u03c0r`.", "prompt": "An arc alone doesn't close the pizza slice!", "fix": "`Perimeter_{sector} = (\u03b8/360) \u00d7 2\u03c0r + 2r`."},
        {"title": "Using `m_{AB}` Instead of `-1 / m_{AB}` for a Perpendicular Bisector!", "work": "Used `m = -4/3` instead of `+3/4`.", "prompt": "Parallel lines keep `m`; perpendicular lines satisfy `m_1 m_2 = -1`!", "fix": "Take the **negative reciprocal** `m_\u22a5 = -1 / m_{AB}`."},
        {"title": "Confusing Pyramid Slant-Edge Angle `\u2220VAO` With Slant-Face Dihedral Angle `\u2220VMO`!", "work": "Used half-side `5 cm` instead of half-diagonal `5\u221a2 cm` for `VA`.", "prompt": "Corner `A` is `5\u221a2 cm` from centre `O`, whereas edge-midpoint `M` is `5 cm` from `O`!", "fix": "Draw the base plan view from above: corner-to-centre uses `OA = (s\u221a2)/2`; face-midpoint-to-centre uses `OM = s/2`."},
        {"title": "Measuring Bearings From East or Omitting Leading Zeros (`35\u00b0` vs `035\u00b0`)!", "work": "Wrote bearing `35\u00b0` measured from the `+x` East axis.", "prompt": "Navigation bearings are `3`-digit angles clockwise from **North**!", "fix": "Always draw a North arrow at the **'FROM'** point and write `035\u00b0`."},
        {"title": "Converting `1 m^3 = 100 cm^3` Instead of `1,000,000 cm^3`!", "work": "Divided `cm^3` by `100` to get `m^3`.", "prompt": "`1 m = 100 cm` in **each of 3 dimensions** (`100 \u00d7 100 \u00d7 100`)!", "fix": "`1 m^3 = 100^3 cm^3 = 10^6 cm^3 = 1000 L`."},
    ],
    "idu": ("Architecture, Industrial Design & Telecommunications", "Vorpendicular-bisector Voronoi diagrams assign emergency hospitals and 5G cell towers; architects combine frustum/dome mensuration with square–cube structural scaling."),
    "service": "Design a school rainwater-harvesting storage tank (`cylindrical vs rectangular footprint`) scaled to capture roof runoff from a `40 mm` storm (`Volume = Roof Area \u00d7 0.04 m`, `1 m^3 = 1000 L`).",
    "summary": [
        "**2D & `[EXTENDED]` 3D Coordinates:** `d = \u221a(\u0394x^2 + \u0394y^2 [+ \u0394z^2])`; `M =` average of coordinates; perpendicular bisector uses `M` and `m_\u22a5 = -1/m_{AB}`.",
        "**Similarity scaling:** Linear factor `k \u21d2` **`Area ratio = k^2`** and **`Volume/Mass ratio = k^3`** (`always find k first!`).",
        "**3D Mensuration:** `V_{pyr/cone} = (1/3)A_{base} h`; `SA_{cone} = \u03c0rl + \u03c0r^2` (`l = \u221a(r^2+h^2)`); `V_{sph} = (4/3)\u03c0r^3`, `SA_{sph} = 4\u03c0r^2`, `SA_{solid\u00a0hemi} = 3\u03c0r^2`.",
        "**3D Trigonometry & Bearings:** Isolate the 2D right-angled shadow triangle (`PO \u22a5 plane`); true bearings run `000\u00b0–360\u00b0` clockwise from North, with back-bearings differing by `\u00b1180\u00b0`.",
    ],
    "glossary": [
        ("Perpendicular bisector", "Line orthogonal to segment `AB` through its midpoint `M`; locus of points equidistant from `A` and `B`."),
        ("Linear scale factor (`k`)", "Ratio of corresponding lengths `L_2 / L_1` between two similar figures."),
        ("Frustum", "Portion of a cone or pyramid remaining between two parallel slicing planes."),
        ("Slant height (`l`)", "Distance from the apex of a right cone or pyramid down its lateral face (`l = \u221a(r^2 + h^2)` for a cone)."),
        ("Orthogonal projection", "Shadow `AO` of segment `AP` on plane `\u03a0` formed by dropping perpendicular `PO \u22a5 \u03a0`."),
        ("Dihedral angle", "Angle between two intersecting planes measured perpendicular to their common edge."),
        ("True bearing", "Three-digit angle `000\u00b0–360\u00b0` measured clockwise from North."),
        ("Back-bearing", "Reverse bearing from `B` back to `A`, equal to `(bearing \u00b1 180\u00b0)`."),
        ("Square–Cube Law", "Scaling principle that surface area grows as `k^2` while volume and mass grow as `k^3`."),
        ("Capacity", "Fluid volume held by a container (`1 L = 1000 cm^3`, `1 m^3 = 1000 L`)."),
    ],
    "reflections": [
        "Conceptual: Why does every 3D trigonometry problem ultimately reduce to a sequence of 2D right-angled or non-right triangles?",
        "Debatable: In sustainable packaging design, how should engineers trade off minimal surface-area material (`sphere/cylinder`) against shipping-pallet packing efficiency (`cuboid`)?",
        "Look Ahead: Chapters 11–13 advance spatial reasoning into circle-theorem proofs, Sine/Cosine surveying, radians, and 3D vectors!",
    ],
}

QP = build_chapter_qpack(10, n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
