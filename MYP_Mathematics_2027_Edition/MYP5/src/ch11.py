"""MYP Mathematics 5 — Chapter 11: Circle Theorems and Formal Deductive Geometric Proof."""
import diagrams as D
from qgen_myp5 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 11,
    "branch": "Geometry and Trigonometry",
    "unit_title": "Euclidean Circle Geometry, Cyclic Invariants & Deductive Proof",
    "title": "Circle Theorems and Formal Deductive Geometric Proof",
    "kicker": "GEOMETRY & TRIGONOMETRY  \u00b7  STANDARD & [EXTENDED]  \u00b7  CIRCLE THEOREMS & PROOF",
    "key_concept": "Logic",
    "related_concepts": "Space, Equivalence, Validity",
    "global_context": "Personal and cultural expression",
    "exploration": "analysis and argument",
    "soi": "From the single symmetry of equal radii, deductive logic builds an airtight argument proving valid angle and chord equivalences across circular space.",
    "factual": "How do the angle-at-the-centre, semicircle, same-segment, cyclic-quadrilateral, alternate-segment, and intersecting-chord/secant theorems work?",
    "conceptual": "How does one auxiliary line through the centre unify four seemingly separate circle theorems into one logical chain of isosceles-triangle equivalences?",
    "debatable": "Should formal Euclidean two-column proof remain the gold standard of mathematical analysis and argument in a dynamic-geometry era?",
    "concept_link": "Rigorous deductive **logic** establishes theorem **validity** by uncovering invariant angular and multiplicative chord **equivalence** in circular **space**.",
    "gc_link": "Grounded in **Personal and cultural expression** (*analysis and argument*), Euclidean circle proofs model how transparent axioms construct unshakeable deductive arguments.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (proving every circle theorem from isosceles radii `\u25b3OAP`) & Communication (exact theorem citations)",
    "intro": (
        "Why does an angle inscribed in a semicircle ALWAYS equal `90\u00b0`—and why do opposite angles of ANY cyclic "
        "quadrilateral sum to `180\u00b0`? Chapter 11 proves every **Standard** circle theorem deductively from isosceles "
        "radius triangles, then extends to the **`[EXTENDED]` Alternate Segment Theorem** and **Intersecting Chords / "
        "Secant–Tangent Power of a Point (`PA \u00b7 PB = PC \u00b7 PD = PT^2`)**."
    ),
    "objectives": [
        "Prove and apply the **Central Angle (`\u2220AOB = 2\u2220APB`)**, **Thales' Semicircle (`90\u00b0`)**, **Same-Segment**, and **Cyclic Quadrilateral (`\u03b1 + \u03b2 = 180\u00b0`)** theorems.",
        "Apply **Perpendicular Bisector of a Chord**, **Tangent `\u22a5` Radius (`90\u00b0`)**, and **Two Equal Tangents from an External Point (`PA = PB`)**.",
        "**`[EXTENDED]`** Prove and apply the **Alternate Segment Theorem** (`angle between tangent and chord = inscribed angle in alternate segment`).",
        "**`[EXTENDED]`** Prove via `AA` similarity and apply **Intersecting Chords & Secant–Tangent Power of a Point (`PA \u00b7 PB = PC \u00b7 PD = PT^2`)**.",
    ],
    "prior": "MYP 4 Chapter 10 (Congruence, `AA` similarity proofs & introductory circle theorems)",
    "warmup_diag": lambda c, x, y, w, h: D.circle_theorem(c, x, y, w, h, mode="central", labels=("128\u00b0", "64\u00b0")),
    "warmup_diag_h": 60,
    "explore": {
        "title": "One Auxiliary Radius `OP` Unlocks Every Circle Theorem in Euclid Book III!",
        "intro": "Draw a circle with centre `O` and points `A, B, P` on the circumference. Draw the auxiliary line `OP` extended to `Q`:",
        "steps": [
            "Because **`OA = OP = OB = r`** (`radii`), `\u25b3OAP` is isosceles (`\u2220OAP = \u2220OPA = \u03b1`) and `\u25b3OBP` is isosceles (`\u2220OBP = \u2220OPB = \u03b2`)!",
            "By the exterior angle theorem, `\u2220AOQ = 2\u03b1` and `\u2220BOQ = 2\u03b2`!",
            "Adding gives **`\u2220AOB = 2(\u03b1 + \u03b2) = 2\u2220APB`**—and from THIS single result follow Thales' `90\u00b0` (`180\u00b0/2`), same-segment equality, and cyclic quadrilateral `360\u00b0/2 = 180\u00b0`!",
        ],
        "conjecture": "Memorising `8` disconnected rules is fragile; seeing how ALL `8` flow from `OA = OB = OP = r` makes you unstoppable in proof questions!",
    },
    "sections": [
        {
            "num": "11.1",
            "title": "Arc & Inscribed-Angle Theorems (`Central, Semicircle, Same Segment, Cyclic`)",
            "Badge": "CRITERION A, B, C  \u2666  LOGIC  \u2666  STANDARD",
            "paragraphs": [
                "Four foundational angle theorems (always cite the bracketed reason in Criterion C proofs!):\n"
                "1. **Angle at Centre = `2 \u00d7` Angle at Circumference** on the same arc (`\u2220AOB = 2\u2220APB`).\n"
                "2. **Angle in a Semicircle = `90\u00b0`** (`AB` diameter `\u21d2 \u2220APB = 90\u00b0`).\n"
                "3. **Angles in the Same Segment Are Equal** (`\u2220APB = \u2220AQB` subtended by chord `AB`).\n"
                "4. **Opposite Angles of a Cyclic Quadrilateral Sum to `180\u00b0`** (`\u2220A + \u2220C = 180\u00b0`; hence exterior angle at `C` equals interior opposite `\u2220A`!).",
            ],
            "key_terms": [
                ("Cyclic quadrilateral", "Four-sided polygon with ALL four vertices lying on the circumference of one circle."),
                ("Subtended angle", "Angle formed at `O` or `P` by rays drawn from the endpoints of chord/arc `AB`."),
            ],
        },
        {
            "num": "11.2",
            "title": "Chords, Radii & Tangent Kite Geometry (`RHS` Congruence)",
            "Badge": "CRITERION A, C  \u2666  SPACE  \u2666  STANDARD",
            "paragraphs": [
                "5. **Perpendicular from Centre to a Chord Bisects the Chord** (`OM \u22a5 AB \u21d4 AM = MB`, by `RHS` in `\u25b3OMA \u2245 \u25b3OMB`).\n"
                "6. **Tangent `\u22a5` Radius at Point of Contact** (`\u2220OAT = 90\u00b0`).\n"
                "7. **Equal Tangents from an External Point `P`:** `PA = PB`, `OP` bisects `\u2220APB` and `\u2220AOB`, and `\u2220AOB + \u2220APB = 180\u00b0` (`kite OAPB` via `RHS` congruence `\u25b3OAP \u2245 \u25b3OBP`!).",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.circle_theorem(c, x, y, w, h, mode="tangent", labels=("OAT = 90\u00b0",)),
                "h": 58,
                "cap": "Tangent perpendicular to radius at point of contact, forming right-angled triangle OAP.",
            },
        },
        {
            "num": "11.3",
            "title": "`[EXTENDED]` The Alternate Segment Theorem (Proof & Recognition)",
            "Badge": "CRITERION B, C  \u2666  VALIDITY  \u2666  [EXTENDED]",
            "paragraphs": [
                "**Alternate Segment Theorem:** If line `TAQ` is tangent to a circle at `A` and `AB` is a chord, then the angle **`\u2220BAQ`** between tangent and chord equals ANY inscribed angle **`\u2220ACB`** subtended by `AB` in the **alternate segment**!\n"
                "*Three-line Proof:* Draw diameter `AD` and join `BD`. Then `\u2220ABD = 90\u00b0` (`semicircle`) and `\u2220DAQ = 90\u00b0` (`tangent \u22a5 radius`). Let `\u2220BAQ = \u03b8`: then `\u2220DAB = 90\u00b0 - \u03b8`, so in right `\u25b3ABD`, `\u2220ADB = \u03b8`—and `\u2220ACB = \u2220ADB = \u03b8` (`angles in same segment`) \u25a0!",
            ],
        },
        {
            "num": "11.4",
            "title": "`[EXTENDED]` Intersecting Chords & Secant–Tangent Power of a Point",
            "Badge": "CRITERION A, B, C  \u2666  EQUIVALENCE  \u2666  [EXTENDED]",
            "paragraphs": [
                "Join `AC` and `BD` where chords `AB` and `CD` meet at `P`: `\u2220CAP = \u2220DBP` (`same segment`) and `\u2220APC = \u2220DPB` (`vertically opposite`), so **`\u25b3PAC \u223c \u25b3PDB` (`AA`)**, giving `PA / PD = PC / PB \u21d4` **`PA \u00b7 PB = PC \u00b7 PD`**!\n"
                "For external secants `PAB`, `PCD` and tangent `PT` from outside point `P`, `AA` similarity (`via cyclic quad & alternate segment!`) gives the unified **Power of a Point Theorem**: **`PA \u00b7 PB = PC \u00b7 PD = PT^2`** (always multiply `whole external secant PB \u00d7 outside piece PA`!)!",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Multi-Step Central, Isosceles & Cyclic Quadrilateral Chase",
            "problem": "Points `A, B, C, D` lie on a circle with centre `O` (`B` and `D` on opposite sides of chord `AC`). Given `\u2220OAC = 32\u00b0`, find (a) `\u2220AOC`, (b) `\u2220ABC` (major arc), and (c) `\u2220ADC` (minor arc), citing every geometric reason.",
            "steps": [
                ("Use isosceles `\u25b3OAC` (`OA = OC = r`!)", "`\u2220OCA = 32\u00b0 \u21d2 \u2220AOC = 180\u00b0 - 64\u00b0 = 116\u00b0` (`isosceles triangle, equal radii`)"),
                ("Apply Central Angle & Cyclic Quad", "(b) `\u2220ABC = 116\u00b0 / 2 = 58\u00b0` (`angle at centre = 2 \u00d7 circumference`); (c) `\u2220ADC = 180\u00b0 - 58\u00b0 = 122\u00b0` (`cyclic quadrilateral ABCD`)"),
            ],
            "answer": "(a) `116\u00b0`; (b) `58\u00b0`; (c) `122\u00b0`",
            "check": "Notice reflex `\u2220AOC = 360\u00b0 - 116\u00b0 = 244\u00b0`, and `244\u00b0 / 2 = 122\u00b0 = \u2220ADC` \u2713!",
        },
        {
            "title": "Chord Length & Distance from Centre (`OM \u22a5 AB`)",
            "problem": "A circle of radius `13 cm` contains a chord `AB` of length `24 cm`. Find the perpendicular distance `OM` from centre `O` to `AB`.",
            "steps": [
                ("Bisect the chord (`OM \u22a5 AB \u21d2 AM = MB`)", "`AM = 24 / 2 = 12 cm`"),
                ("Apply Pythagoras in right `\u25b3OMA`", "`OM = \u221a(13^2 - 12^2) = \u221a(169 - 144) = \u221a25 = 5 cm`"),
            ],
            "answer": "`OM = 5 cm`",
            "check": "Classic `5\u201312\u201313` right triangle inside circle geometry!",
        },
        {
            "title": "External Tangent Kite Geometry",
            "problem": "Tangents `PA` and `PB` from `P` touch circle centre `O` (`r = 9 cm`) at `A` and `B` with `\u2220APB = 56\u00b0`. Find (a) `\u2220AOB`, (b) `\u2220OAB`, and (c) `PA` (`3 s.f.`).",
            "steps": [
                ("Use `90\u00b0` at `A` and `B` in kite `OAPB`", "(a) `\u2220AOB = 360\u00b0 - 90\u00b0 - 90\u00b0 - 56\u00b0 = 124\u00b0`; (b) in isosceles `\u25b3OAB`, `\u2220OAB = (180\u00b0 - 124\u00b0)/2 = 28\u00b0`"),
                ("Use right `\u25b3OAP` (`\u2220OPA = 28\u00b0`)", "(c) `tan 28\u00b0 = OA / PA = 9 / PA \u21d2 PA = 9 / tan 28\u00b0 \u2248 16.9 cm`"),
            ],
            "answer": "(a) `124\u00b0`; (b) `28\u00b0`; (c) `16.9 cm`",
            "check": "Notice `\u2220OAB = (1/2)\u2220APB = 28\u00b0` ALWAYS holds in a tangent kite!",
        },
        {
            "title": "`[EXTENDED]` Alternate Segment & Isosceles Chord Synthesis",
            "problem": "Line `TAQ` is tangent at `A`. Chord `AB = AC` (`isosceles \u25b3ABC` inscribed in the circle) and `\u2220BAQ = 68\u00b0`. Find all three interior angles of `\u25b3ABC`.",
            "steps": [
                ("Apply Alternate Segment Theorem", "`\u2220ACB = \u2220BAQ = 68\u00b0` (`angle in alternate segment`)"),
                ("Use `AB = AC \u21d2 \u2220ABC = \u2220ACB`", "`\u2220ABC = 68\u00b0`, so `\u2220BAC = 180\u00b0 - 2(68\u00b0) = 44\u00b0`"),
            ],
            "answer": "`\u2220ACB = 68\u00b0, \u2220ABC = 68\u00b0, \u2220BAC = 44\u00b0`",
            "check": "Also `\u2220TAP = 68\u00b0` on the other side, and `68\u00b0 + 44\u00b0 + 68\u00b0 = 180\u00b0` along straight tangent `TAQ` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Secant–Tangent Power of a Point (`PT^2 = PA \u00b7 PB`)",
            "problem": "From external point `P`, tangent `PT` has length `12 cm`, and secant `PAB` cuts the circle at `A` then `B` with `PA = 8 cm`. Find chord length `AB`.",
            "steps": [
                ("Apply `PT^2 = PA \u00b7 PB` (**PB is the WHOLE secant `8 + AB`, NOT `AB`!**)", "`12^2 = 8 \u00b7 PB \u21d2 144 = 8 PB \u21d2 PB = 18 cm`"),
                ("Subtract `PA` to isolate chord `AB`", "`AB = PB - PA = 18 - 8 = 10 cm`"),
            ],
            "answer": "`AB = 10 cm`",
            "check": "`PA \u00b7 PB = 8 \u00d7 (8 + 10) = 144 = 12^2` \u2713!",
        },
        {
            "title": "Formal Two-Triangle Deductive Proof (`Equal Tangents PA = PB`)",
            "problem": "Write a complete Euclidean proof that tangents `PA` and `PB` from external point `P` to circle centre `O` have equal length.",
            "steps": [
                ("Construct radii `OA, OB` and line `OP`", "`\u2220OAP = \u2220OBP = 90\u00b0` (`tangent \u22a5 radius`)"),
                ("Prove `\u25b3OAP \u2245 \u25b3OBP` (`RHS`)", "Hypotenuse `OP = OP` (`common`), right angles `90\u00b0`, and `OA = OB` (`radii`). Hence `\u25b3OAP \u2245 \u25b3OBP` (`RHS`), so corresponding sides `PA = PB` \u25a0"),
            ],
            "answer": "Proved via `RHS` congruence of `\u25b3OAP` and `\u25b3OBP`",
            "check": "State all `3` conditions (`R, H, S`) explicitly for full Criterion C marks!",
        },
    ],
    "mispractices": [
        {"title": "Treating `OABCD` (One Vertex at Centre `O`!) as a Cyclic Quadrilateral!", "work": "Claimed `\u2220AOC + \u2220ABC = 180\u00b0` when `O` is the **centre**!", "prompt": "A cyclic quadrilateral requires **ALL FOUR** vertices on the circumference!", "fix": "Here `\u2220AOC = 2\u2220ABC` (`central angle theorem`), NOT `180\u00b0 - \u2220ABC`!"},
        {"title": "Writing `PT^2 = PA \u00b7 AB` Instead of `PT^2 = PA \u00b7 PB` (`Outside \u00d7 Whole`)!", "work": "`12^2 = 8 \u00b7 AB \u21d2 AB = 18`.", "prompt": "Similar triangles `\u25b3PAT \u223c \u25b3PTB` use full side **`PB = PA + AB`**!", "fix": "`PT^2 = PA(PA + AB)` (**outside piece `\u00d7` whole secant**)."},
        {"title": "Assuming a Chord Passing Near `O` Is a Diameter (`90\u00b0`) Without Proof!", "work": "Used `\u2220APB = 90\u00b0` when `AB` was not given as passing through `O`.", "fix": "Only invoke Thales' Semicircle Theorem when `AB` is explicitly a diameter (or converse when `\u2220APB = 90\u00b0`)."},
        {"title": "Confusing Opposite Angles Sum to `180\u00b0` With 'Opposite Angles Are Equal'!", "work": "Set `\u2220A = \u2220C` in a cyclic quadrilateral (confused with parallelogram!).", "fix": "Cyclic quad: `\u2220A + \u2220C = 180\u00b0`; parallelogram: `\u2220A = \u2220C`."},
        {"title": "Matching Alternate Segment Angle With the ADJACENT Angle Instead of the Opposite Inscribed Angle!", "work": "Equated `\u2220BAQ` to `\u2220ABC` instead of `\u2220ACB`.", "prompt": "`\u2220BAQ` is formed with chord `AB`—look across to the angle **subtended by `AB`** (`\u2220ACB`)!", "fix": "Trace the two endpoints `A, B` of the chord to the third vertex `C`: `\u2220BAQ = \u2220ACB`."},
        {"title": "Overlooking Hidden Isosceles Radius Triangles (`OA = OB = r`)!", "work": "Got stuck because only ONE base angle `\u2220OAB` was marked.", "fix": "Mark tick-marks on EVERY radius immediately (`OA = OB = OC = r`)."},
        {"title": "Writing Vague Reasons Like 'Circle Rule' in Criterion C Proofs!", "work": "Wrote `\u2220APB = 58\u00b0` (circle theorem).", "fix": "Name the specific theorem (`angle at centre = 2 \u00d7 angle at circumference`)."},
        {"title": "Using Minor `\u2220AOB` Instead of Reflex `\u2220AOB` for Major-Arc Angles!", "work": "Halved `116\u00b0` instead of `244\u00b0` for an obtuse inscribed angle.", "fix": "Both angles must face the **same direction** toward the same arc!"},
    ],
    "challenge_spotlight": {
        "title": "`[EXTENDED]` Earth's Horizon Distance `d = \u221a(2Rh + h^2)` From Secant–Tangent Power of a Point!",
        "problem": "Stand atop a lighthouse at height `h` above sea level on spherical Earth (`radius R`). Your line of sight `PT` is tangent to Earth at the horizon `T`, and secant `PAB` passes straight through Earth's centre (`PA = h`, `PB = h + 2R`)! Derive the exact horizon formula!",
        "hint": "Apply `PT^2 = PA \u00b7 PB` directly!",
        "solution_outline": "`d^2 = PT^2 = h(h + 2R) = 2Rh + h^2 \u21d2 d = \u221a(2Rh + h^2) \u2248 \u221a(2Rh)` for `h \u226a R` (at `R = 6371 km`, `h = 0.05 km` gives `d \u2248 25.2 km`!)!",
    },
    "applications_title": "Satellite Horizon Coverage, Maritime Danger-Angle Navigation (`Same-Segment Arc!`), Arch Bridges & Optical Lenses",
    "idu": ("Individuals and Societies (History of Navigation — Horizontal Danger Angle)", "Showing how `18`th-century mariners steered safely past submerged reefs without GPS by keeping sextant angle `\u2220APB < \u03b8_{crit}` outside the reef's circumscribed danger circle!"),
    "service": "Personal Project: Designing an amphitheatre seating arc where every seat enjoys an equal viewing angle (`same-segment theorem`) of the stage.",
    "rubrics": default_rubrics(7, "Deductive Circle-Theorem Proofs & Horizon Geometry"),
    "summary": [
        "Arc/angle invariants: `\u2220AOB = 2\u2220APB`, semicircle `= 90\u00b0`, same-segment angles equal, cyclic quad opposite angles sum to `180\u00b0`.",
        "Chord & tangent invariants: `OM \u22a5 AB \u21d4 AM = MB`, `tangent \u22a5 radius`, external tangents `PA = PB` (`RHS`).",
        "**`[EXTENDED]`** Alternate Segment: tangent–chord angle `\u2220BAQ` equals inscribed angle `\u2220ACB` in alternate segment.",
        "**`[EXTENDED]`** Power of a Point: `PA \u00b7 PB = PC \u00b7 PD` (`internal/external`) and `PT^2 = PA \u00b7 PB` (`outside \u00d7 whole`).",
    ],
    "glossary": [
        ("Alternate segment", "Region of the circle on the side of chord `AB` opposite to the tangent–chord acute/obtuse angle."),
        ("Power of a point", "Invariant product `PA \u00b7 PB` (`= PT^2` externally) for secants/chords through `P`."),
        ("Concyclic points", "Set of points that all lie on a single common circle."),
        ("Thales' Theorem", "An angle inscribed in a semicircle is always a right angle (`90\u00b0`)."),
    ],
    "reflections": [
        "How did drawing ONE auxiliary line `OP` reveal that four seemingly separate circle theorems are really one theorem?",
        "Why did `18`th-century navigators trust the Same-Segment Theorem with their ships' lives?",
        "How does `PT^2 = h(2R + h)` compute Earth's horizon in one line without Pythagoras expansion?",
        "Next in Chapter 12: breaking free of `90\u00b0`—**Sine Rule, Cosine Rule, Radians & Periodic Trigonometric Waves**!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
