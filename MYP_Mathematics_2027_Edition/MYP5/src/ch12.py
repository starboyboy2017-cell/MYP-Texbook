"""MYP Mathematics 5 — Chapter 12: Non-Right Trigonometry (Sine & Cosine Rules) and Periodic Functions."""
import diagrams as D
from qgen_myp5 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 12,
    "branch": "Geometry and Trigonometry",
    "unit_title": "Arbitrary-Triangle Laws, Radian Unit Circle & Harmonic Wave Models",
    "title": "Sine & Cosine Rules, Bearings, Unit Circle, Radians and Trigonometric Identities [EXTENDED]",
    "kicker": "GEOMETRY & TRIGONOMETRY  \u00b7  STANDARD & [EXTENDED]  \u00b7  SINE/COSINE RULES, RADIANS & IDENTITIES",
    "key_concept": "Relationships",
    "related_concepts": "Space, Change, Models",
    "global_context": "Orientation in space and time",
    "exploration": "scale, duration, frequency and variability",
    "soi": "Extending trigonometry onto the radian unit circle links spatial triangle relationships to periodic wave models of changing frequency and natural variability.",
    "factual": "How do the Sine/Cosine Rules, radian arc/sector formulas, unit-circle symmetries, `A sin(B(x - C)) + D` wave models, and trigonometric identities work?",
    "conceptual": "Why does defining angle in radians (`θ = s / r`) make circular motion on the unit circle generate smooth periodic wave relationships across time?",
    "debatable": "Should science and secondary mathematics replace `360°` Babylonian degrees entirely with natural dimensionless radians?",
    "concept_link": "Unit-circle coordinates bridge static **space** and rhythmic **change**, turning trigonometric **relationships** into universal harmonic **models**.",
    "gc_link": "Connected to **Orientation in space and time** (*scale, duration, frequency and variability*), tides, daylight hours, acoustic pitch, and AC power follow sinusoidal waves.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (testing the `[EXTENDED]` SSA ambiguous obtuse solution `180\u00b0 - \u03b8`) & Transfer (tidal/climate waves)",
    "intro": (
        "`SOH-CAH-TOA` requires a `90\u00b0` angle—yet real survey parcels, coastal bearings, and robot arms form "
        "**arbitrary acute and obtuse triangles**! Chapter 12 proves and applies **`Area = (1/2)ab sin C`**, the **Sine Rule**, "
        "and the **Cosine Rule**, unlocks the **`[EXTENDED]` SSA Ambiguous Case (`\u03b8` vs `180\u00b0 - \u03b8`)** and **radian measure "
        "(`s = r\u03b8, A = (1/2)r^2\u03b8`)**, and models tides, seasons, and AC electricity via **sinusoidal waves "
        "`y = a sin(b(x - c)) + d`**."
    ),
    "objectives": [
        "Prove and apply `Area = (1/2)ab sin C`, the **Sine Rule (`a/sin A = b/sin B`)**, and the **Cosine Rule (`c^2 = a^2 + b^2 - 2ab cos C`)** in 2D/bearings.",
        "**`[EXTENDED]`** Diagnose and solve both triangles (`B_1` acute and `B_2 = 180\u00b0 - B_1` obtuse) in the **SSA Ambiguous Case**.",
        "**`[EXTENDED]`** Convert between degrees and **radians (`\u03c0 rad = 180\u00b0`)**, use unit-circle coordinates `(cos \u03b8, sin \u03b8)`, and compute `s = r\u03b8` & `A = (1/2)r^2\u03b8`.",
        "Model periodic phenomena with `y = a sin(b(x - c)) + d` and `y = a cos(b(x - c)) + d`, and **`[EXTENDED]`** solve trigonometric equations on `[0, 2\u03c0]`.",
    ],
    "prior": "MYP 4 Chapters 11 & 12 (`SOH-CAH-TOA`, bearings, 3D trig, `sin^2\u03b8 + cos^2\u03b8 = 1` & degree sectors)",
    "warmup_diag": lambda c, x, y, w, h: D.non_right_trig(c, x, y, w, h, mode="triangle", sides=("9 cm", "12 cm", "c = ?"), angles=("64\u00b0", "B", "A")),
    "warmup_diag_h": 58,
    "explore": {
        "title": "Dropping ONE Altitude `h` Turns `SOH-CAH-TOA` Into Both the Sine Rule AND the Cosine Rule!",
        "intro": "In ANY triangle `\u25b3ABC` (acute or obtuse!), drop altitude `h` from vertex `B` perpendicular to `AC`:",
        "steps": [
            "From right `\u25b3ABH` and `\u25b3CBH`: **`h = c sin A`** AND **`h = a sin C`**! Equating `c sin A = a sin C` immediately gives **`a / sin A = c / sin C`** (`Sine Rule`) and **`Area = (1/2)b h = (1/2)bc sin A`**!",
            "By Pythagoras in `\u25b3CBH`: `a^2 = h^2 + (b - c cos A)^2 = c^2 sin^2 A + b^2 - 2bc cos A + c^2 cos^2 A`!",
            "Using **`sin^2 A + cos^2 A = 1`**, `c^2(sin^2 A + cos^2 A)` collapses to `c^2`, giving **`a^2 = b^2 + c^2 - 2bc cos A`** (`Cosine Rule`—Pythagoras generalised to ANY angle `A`!)!",
        ],
        "conjecture": "When `A = 90\u00b0`, `cos 90\u00b0 = 0` and the Cosine Rule becomes `a^2 = b^2 + c^2`; when `A > 90\u00b0`, `cos A < 0` makes `a^2 > b^2 + c^2`!",
    },
    "sections": [
        {
            "num": "12.1",
            "title": "Triangle Area `(1/2)ab sin C`, Sine Rule & Cosine Rule Decision Tree",
            "Badge": "CRITERION A, C  \u2666  SPACE  \u2666  STANDARD",
            "paragraphs": [
                "Which rule fits a non-right triangle?\n"
                "\u2022 **Cosine Rule (`c^2 = a^2 + b^2 - 2ab cos C` or `cos C = (a^2 + b^2 - c^2)/(2ab)`):** use for **`SAS`** (two sides + included angle) or **`SSS`** (all three sides—note `cos^{-1}` uniquely distinguishes acute vs obtuse `C \u2208 (0\u00b0, 180\u00b0)`!).\n"
                "\u2022 **Sine Rule (`a / sin A = b / sin B = c / sin C`):** use whenever you know a **matching opposite pair `(a, A)`** (`AAS, ASA, or SSA`)!\n"
                "\u2022 **Non-Right Area:** **`Area = (1/2)ab sin C`** (`two sides and their INCLUDED angle C`).",
            ],
            "key_terms": [
                ("Included angle (`SAS`)", "Angle sandwiched directly between the two known sides `a` and `b`."),
                ("Cosine Rule angle test", "`a^2 + b^2 < c^2 \u21d4 cos C < 0 \u21d4 C` is **obtuse** (`> 90\u00b0`)."),
            ],
        },
        {
            "num": "12.2",
            "title": "`[EXTENDED]` The Ambiguous Case (`SSA`: Two Valid Triangles!)",
            "Badge": "CRITERION A, B, C  \u2666  GENERALIZATION  \u2666  [EXTENDED]",
            "paragraphs": [
                "Why is `SSA` NOT a congruence theorem? Because **`sin(180\u00b0 - \u03b8) = sin \u03b8`**, `sin B = k` (`0 < k < 1`) has **TWO** supplementary solutions in `(0\u00b0, 180\u00b0)`: acute **`B_1 = sin^{-1}(k)`** AND obtuse **`B_2 = 180\u00b0 - B_1`**!\n"
                "Given acute `A`, adjacent `b`, and opposite `a`: if **`b sin A < a < b`**, swinging side `a` like a compass arc cuts the base line TWICE—producing **two distinct valid triangles** (`A + B_2 < 180\u00b0`!). Always check `A + (180\u00b0 - B_1) < 180\u00b0` whenever finding an angle via the Sine Rule!",
            ],
        },
        {
            "num": "12.3",
            "title": "`[EXTENDED]` Radian Measure (`\u03c0 rad = 180\u00b0`) & Unit-Circle Exact Values",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  [EXTENDED]",
            "paragraphs": [
                "One **radian** is the central angle subtended by an arc of length `r` (`2\u03c0 rad = 360\u00b0 \u21d4 \u03c0 rad = 180\u00b0`). In radians, circular formulas shed every `360\u00b0` clutter:\n"
                "**`Arc length s = r\u03b8`**,   **`Sector area A = (1/2)r^2\u03b8`**,   **`Segment area = (1/2)r^2(\u03b8 - sin \u03b8)`**!\n"
                "On the **unit circle `x^2 + y^2 = 1`**, ray angle `\u03b8` meets `(cos \u03b8, sin \u03b8)`, showing Quadrant signs (`All\u2013Sin\u2013Tan\u2013Cos`) and exact benchmarks at `\u03c0/6 (30\u00b0)`, `\u03c0/4 (45\u00b0)`, and `\u03c0/3 (60\u00b0)`!",
            ],
        },
        {
            "num": "12.4",
            "title": "Periodic Sinusoidal Models `y = a sin(b(x - c)) + d`",
            "Badge": "CRITERION A, D  \u2666  CHANGE  \u2666  WAVES",
            "paragraphs": [
                "For `y = a sin(b(t - c)) + d` (or `cos`):\n"
                "\u2022 **Principal axis (midline):** `y = d = (y_{max} + y_{min}) / 2`.\n"
                "\u2022 **Amplitude:** `|a| = (y_{max} - y_{min}) / 2`.\n"
                "\u2022 **Period `P`:** **`P = 2\u03c0 / |b|`** in radians (or **`360\u00b0 / |b|`** in degrees), so **`b = 2\u03c0 / P`**!\n"
                "\u2022 **Phase shift `c`:** `y = a cos(b(t - c)) + d` starts AT a peak at **`t = c`**—the cleanest way to fit real tidal/temperature data!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.non_right_trig(c, x, y, w, h, mode="wave", sides=("y = a sin(bt) + d",)),
                "h": 56,
                "cap": "Harmonic wave geometry: amplitude |a|, midline y = d, and fundamental period P = 2pi / b.",
            },
        },
        {
            "num": "12.5",
            "title": "`[EXTENDED]` Trigonometric Identities & Solving Trigonometric Equations on `[0, 2\u03c0]`",
            "crit": "A, C",
            "paragraphs": [
                "Because every point `(cos \u03b8, sin \u03b8)` lies on the unit circle `x^2 + y^2 = 1`, three core identities hold for all permissible `\u03b8`:\n"
                "\u2022 **Quotient & Pythagorean:** **`tan \u03b8 = sin \u03b8 / cos \u03b8`** (`cos \u03b8 \u2260 0`) and **`sin^2 \u03b8 + cos^2 \u03b8 = 1`** (`so cos^2 \u03b8 = 1 - sin^2 \u03b8` and `sin^2 \u03b8 = 1 - cos^2 \u03b8`).\n"
                "\u2022 **Double-Angle Identities:** **`sin(2\u03b8) = 2 sin \u03b8 cos \u03b8`** and **`cos(2\u03b8) = cos^2 \u03b8 - sin^2 \u03b8 = 2 cos^2 \u03b8 - 1 = 1 - 2 sin^2 \u03b8`**.\n"
                "**Proving Identities vs Solving Equations:** To **prove** an identity, transform ONE side (`usually the more complex LHS`) step-by-step until it matches the other—never cross-multiply across an unproved `=`! To **solve** `2 cos^2 x - sin x - 1 = 0` on `[0, 2\u03c0]`, substitute `cos^2 x = 1 - sin^2 x` to create a single-ratio quadratic in `sin x`, factorise, and use **unit-circle quadrant symmetry (`ASTC`)** to list ALL roots in `[0, 2\u03c0]`!",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "`[EXTENDED]` Solving a Quadratic Trigonometric Equation via `sin^2 x + cos^2 x = 1`",
            "problem": "Solve `2 cos^2 x - sin x - 1 = 0` for all exact radian values `x \u2208 [0, 2\u03c0]`.",
            "steps": [
                ("Replace `cos^2 x = 1 - sin^2 x` & factorise", "`2(1 - sin^2 x) - sin x - 1 = 0 \u21d2 2 sin^2 x + sin x - 1 = (2 sin x - 1)(sin x + 1) = 0`"),
                ("Find all unit-circle angles in `[0, 2\u03c0]`!", "`sin x = 1/2` (`Quadrants I & II`, ref `\u03c0/6`) `\u21d2 x = \u03c0/6, 5\u03c0/6`;   `sin x = -1 \u21d2 x = 3\u03c0/2`"),
            ],
            "answer": "`x = \u03c0/6,  5\u03c0/6,  3\u03c0/2`",
            "check": "Check `5\u03c0/6`: `cos(5\u03c0/6) = -\u221a3/2 \u21d2 2(3/4) - 1/2 - 1 = 3/2 - 3/2 = 0` \u2713!",
        },
        {
            "title": "Bearings & Cosine Rule Navigation",
            "problem": "Ship `P` sails `18 km` from port `O` on bearing `050\u00b0`, and Ship `Q` sails `24 km` from `O` on bearing `160\u00b0`. Find distance `PQ` (`3 s.f.`).",
            "steps": [
                ("Find included angle `\u2220POQ`", "`\u2220POQ = 160\u00b0 - 50\u00b0 = 110\u00b0` (`obtuse!`)"),
                ("Apply Cosine Rule (`cos 110\u00b0 < 0` ADDS to `a^2 + b^2`!)", "`PQ^2 = 18^2 + 24^2 - 2(18)(24) cos 110\u00b0 = 900 - 864(-0.34202) \u2248 1195.5 \u21d2 PQ \u2248 34.6 km`"),
            ],
            "answer": "`PQ \u2248 34.6 km` (`3 s.f.`)",
            "check": "Because `110\u00b0 > 90\u00b0`, `PQ = 34.6 km` MUST exceed the `3\u20134\u20135` right hypotenuse `30 km` \u2713!",
        },
        {
            "title": "Finding the Largest Angle of an `SSS` Triangle",
            "problem": "A triangular park has sides `70 m`, `90 m`, and `130 m`. Find its largest interior angle and its area (`3 s.f.`).",
            "steps": [
                ("Largest angle `C` sits opposite the longest side `130 m`!", "`cos C = (70^2 + 90^2 - 130^2)/(2 \u00d7 70 \u00d7 90) = (4900 + 8100 - 16900)/12600 = -3900/12600 \u21d2 C \u2248 108.0\u00b0`"),
                ("Compute `Area = (1/2)ab sin C`", "`Area = 0.5(70)(90) sin(108.03\u00b0) \u2248 2995 \u2248 3000 m^2` (`2995 m^2`)"),
            ],
            "answer": "Largest angle `108\u00b0`; `Area \u2248 3000 m^2` (`2995 m^2`)",
            "check": "Finding the largest angle via Cosine Rule FIRST avoids any Sine-Rule obtuse ambiguity!",
        },
        {
            "title": "`[EXTENDED]` Complete Solution of an Ambiguous `SSA` Pair",
            "problem": "In `\u25b3ABC`, `A = 34\u00b0`, `b = 15 cm`, and `a = 10 cm`. Find BOTH possible values of `\u2220B` and the corresponding third sides `c_1, c_2` (`3 s.f.`).",
            "steps": [
                ("Solve `sin B / 15 = sin 34\u00b0 / 10`", "`sin B = 1.5 sin 34\u00b0 \u2248 0.83879 \u21d2 B_1 = 57.0\u00b0` OR `B_2 = 180\u00b0 - 57.01\u00b0 = 123.0\u00b0` (`34\u00b0 + 123\u00b0 = 157\u00b0 < 180\u00b0` \u2713!)"),
                ("Find `C_i = 180\u00b0 - A - B_i` and `c_i = 10 sin C_i / sin 34\u00b0`", "`C_1 = 89.0\u00b0 \u21d2 c_1 \u2248 17.9 cm`; `C_2 = 23.0\u00b0 \u21d2 c_2 \u2248 6.98 cm`"),
            ],
            "answer": "Triangle 1: `B_1 = 57.0\u00b0, c_1 = 17.9 cm`; Triangle 2: `B_2 = 123.0\u00b0, c_2 = 6.98 cm`",
            "check": "Notice `c_1 + c_2 = 2b cos 34\u00b0 \u2248 24.87 cm` (`17.89 + 6.98 = 24.87`!)—pure Vieta quadratic beauty!",
        },
        {
            "title": "`[EXTENDED]` Radian Sector & Segment Geometry",
            "problem": "A circular arch window has radius `r = 80 cm` and central angle `\u03b8 = 2\u03c0/3 rad`. Find exact Perimeter of the sector and exact Area of the minor segment.",
            "steps": [
                ("Sector perimeter `= 2r + r\u03b8`", "`P = 160 + 80(2\u03c0/3) = (160 + 160\u03c0/3) cm`"),
                ("Minor segment area `= (1/2)r^2(\u03b8 - sin \u03b8)`", "`A_{seg} = (1/2)(6400)(2\u03c0/3 - \u221a3/2) = (6400\u03c0/3 - 1600\u221a3) cm^2 \u2248 3931 cm^2`"),
            ],
            "answer": "`P = 160 + 160\u03c0/3 cm`; `A_{seg} = 6400\u03c0/3 - 1600\u221a3 cm^2`",
            "check": "Ensure calculator is in `RAD` mode whenever evaluating `sin(2\u03c0/3)` numerically!",
        },
        {
            "title": "Fitting a Harbour Tidal Cosine Model from Extremes",
            "problem": "High tide of `9.4 m` occurs at `03:00` (`t = 3`) and the next low tide of `2.2 m` occurs at `09:00` (`t = 9`). Fit `h(t) = a cos(b(t - c)) + d` (`b` in radians/h).",
            "steps": [
                ("Compute midline `d` and amplitude `a`", "`d = (9.4 + 2.2)/2 = 5.8 m`; `a = (9.4 - 2.2)/2 = 3.6 m`"),
                ("Half-period (`peak \u2192 trough`) is `9 - 3 = 6 h \u21d2` full period `P = 12 h`!", "`b = 2\u03c0 / 12 = \u03c0/6`; peak at `t = 3 \u21d2 c = 3`"),
            ],
            "answer": "`h(t) = 3.6 cos((\u03c0/6)(t - 3)) + 5.8`",
            "check": "Check `t = 9`: `3.6 cos(\u03c0) + 5.8 = -3.6 + 5.8 = 2.2 m` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Solving `2 sin^2 x - sin x - 1 = 0` on `[0, 2\u03c0]`",
            "problem": "Find all exact solutions of `2 sin^2 x - sin x - 1 = 0` for `0 \u2264 x \u2264 2\u03c0`.",
            "steps": [
                ("Factor quadratic in `u = sin x`", "`(2u + 1)(u - 1) = 0 \u21d2 sin x = -1/2` or `sin x = 1`"),
                ("Locate all unit-circle angles in `[0, 2\u03c0]`!", "`sin x = 1 \u21d2 x = \u03c0/2`; `sin x = -1/2` (`QIII & QIV`, ref `\u03c0/6`) `\u21d2 x = 7\u03c0/6, 11\u03c0/6`"),
            ],
            "answer": "`x = \u03c0/2,  7\u03c0/6,  11\u03c0/6`",
            "check": "`3` distinct roots in `[0, 2\u03c0]`—never stop at a single calculator `sin^{-1}` output!",
        },
    ],
    "mispractices": [
        {"title": "Wrong Calculator Mode (`DEG` vs `RAD`)!", "work": "Evaluated `sin(\u03c0/3)` in `DEG` mode (`0.0183` instead of `0.8660`)!", "prompt": "Check angle units BEFORE pressing `sin/cos/tan`!", "fix": "Verify `sin(30\u00b0) = 0.5` (`DEG`) or `sin(\u03c0/2) = 1` (`RAD`) at the start of every problem."},
        {"title": "Sign Blunder on `-2ab cos C` When `C > 90\u00b0`!", "work": "`900 - 864(-0.342) = 900 - 295 = 605`.", "prompt": "Minus times minus (`cos 110\u00b0 < 0`) is **PLUS**!", "fix": "Opposite an obtuse angle, `c^2` MUST exceed `a^2 + b^2`!"},
        {"title": "Missing the Obtuse Second Solution `180\u00b0 - \u03b8` in `SSA`!", "work": "Reported only `B_1 = 57.0\u00b0` from `sin^{-1}`.", "fix": "Always test `B_2 = 180\u00b0 - B_1`: if `A + B_2 < 180\u00b0`, BOTH triangles exist!"},
        {"title": "Setting Period `P = 6 h` (`Peak-to-Trough`) Instead of `2 \u00d7 6 = 12 h` (`Peak-to-Peak`)!", "work": "High tide `03:00` to low tide `09:00 \u2192 P = 6 h`.", "prompt": "Peak to trough is only **HALF** a cycle!", "fix": "Double `(t_{trough} - t_{peak})` to get full period `P = 12 h`."},
        {"title": "Using `(1/2)ab sin C` With a NON-Included Angle!", "work": "Multiplied sides `a, b` by `sin A`.", "fix": "Angle MUST sit directly between the two multiplied sides (`a, b` with `C`; `b, c` with `A`)."},
        {"title": "Dividing Both Sides of `sin 2x = sin x` by `sin x` (Losing Roots `sin x = 0`!)!", "work": "Cancelled `sin x` and lost `x = 0, \u03c0, 2\u03c0`!", "fix": "Move to LHS and **factor** (`never divide by an expression that can equal 0`)."},
        {"title": "Using `s = r\u03b8` With `\u03b8` in Degrees (`r \u00d7 60 = 4800 cm`!)!", "work": "Multiplied `80 \u00d7 120` in `s = r\u03b8`.", "fix": "`s = r\u03b8` and `A = (1/2)r^2\u03b8` require `\u03b8` in **radians**!"},
        {"title": "Setting Amplitude `a = y_{max} - y_{min}` Instead of `(y_{max} - y_{min}) / 2`!", "work": "Wrote `a = 9.4 - 2.2 = 7.2`.", "fix": "Amplitude is **half** the peak-to-trough range (`3.6`)."},
    ],
    "challenge_spotlight": {
        "title": "`[EXTENDED]` Heron's Formula & Circumradius `2R = a / sin A` Unified!",
        "problem": "Combine Inscribed Angle Theorem (`Ch 7`) with right-triangle `sin` to prove that for ANY `\u25b3ABC` inscribed in a circle of radius `R`, **`a / sin A = b / sin B = c / sin C = 2R`**!",
        "hint": "Draw diameter `BD = 2R` through `O` and join `DC`: `\u2220BCD = 90\u00b0` (`semicircle`) and `\u2220BDC = \u2220A` (`same segment`)!",
        "solution_outline": "In right `\u25b3BCD`, `sin(\u2220BDC) = BC / BD = a / (2R)`. Since `\u2220BDC = \u2220A`, `sin A = a / (2R) \u21d4 a / sin A = 2R` (`Extended Law of Sines`!)!",
    },
    "applications_title": "Porto-Novo / Atlantic Tidal Shipping Windows, GPS Triangulation, Seasonal Daylight Curves & Musical Acoustics",
    "idu": ("Sciences (Physics — Simple Harmonic Motion & Sound Synthesis)", "Superposing sinusoidal pressure waves `y = a sin(2\u03c0 f t)` to explain musical octaves (`2f`) and noise-cancelling phase shifts (`\u0394\u03c6 = \u03c0`)."),
    "service": "Personal Project: Modelling monthly solar daylight hours and solar-panel tilt angles across the year for a community school.",
    "rubrics": default_rubrics(8, "Tidal Harmonic Modelling & Extended Law of Sines"),
    "summary": [
        "Non-right laws: `Area = (1/2)ab sin C`, `a/sin A = b/sin B = c/sin C`, and `c^2 = a^2 + b^2 - 2ab cos C`.",
        "**`[EXTENDED]`** SSA Ambiguous Case: when `b sin A < a < b` (`A` acute), BOTH `B_1` and `B_2 = 180\u00b0 - B_1` form valid triangles.",
        "**`[EXTENDED]`** Radians (`\u03c0 rad = 180\u00b0`): `s = r\u03b8`, `A_{sec} = (1/2)r^2\u03b8`, `A_{seg} = (1/2)r^2(\u03b8 - sin \u03b8)`.",
        "Periodic wave `y = a cos(b(t - c)) + d`: midline `d = (max+min)/2`, amplitude `|a| = (max-min)/2`, period `P = 2\u03c0/|b|`.",
    ],
    "glossary": [
        ("Radian", "SI unit of plane angle where arc length equals radius (`2\u03c0 rad = 360\u00b0`)."),
        ("Ambiguous case (`SSA`)", "Configuration `b sin A < a < b` yielding two distinct non-congruent triangles."),
        ("Amplitude", "Half the vertical distance `(y_{max} - y_{min})/2` from midline to peak."),
        ("Period `P`", "Smallest positive horizontal shift `P > 0` for which `f(t + P) = f(t)` for all `t`."),
    ],
    "reflections": [
        "How did Chapter 11's Semicircle & Same-Segment theorems reveal the geometric meaning of the Sine Rule ratio `a / sin A = 2R`?",
        "Why do calculus and physics use radians (`s = r\u03b8`) universally rather than arbitrary `360` Babylonian degrees?",
        "How can four numbers `(a, b, c, d)` capture the rhythm of ocean tides, seasons, and heartbeats?",
        "Next in Chapter 13: **Vectors in 2D/3D, the Scalar Product & `2 \u00d7 2` Transformation Matrices**!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
