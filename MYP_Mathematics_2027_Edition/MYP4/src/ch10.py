"""MYP Mathematics 4 — Chapter 10: Deductive Geometry, Similarity Proofs and Area/Volume Scale Factors."""
import diagrams as D
from qgen_myp4 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 10,
    "branch": "Geometry and Trigonometry",
    "unit_title": "Negative Enlargements, Geometric-Mean Proofs & 3D Scaling",
    "title": "Deductive Geometry, Similarity Scale Factors and Circle Theorems",
    "kicker": "GEOMETRY  \u00b7  STANDARD & [EXTENDED]  \u00b7  SIMILARITY, k\u00b2/k\u00b3 & CIRCLE THEOREMS",
    "key_concept": "Logic",
    "related_concepts": "Space, Equivalence, Validity",
    "global_context": "Personal and cultural expression",
    "exploration": "artistry, craft, creation, beauty",
    "soi": "Deductive logic proves valid similarity equivalence and cyclic invariants across space, explaining optical projection in camera obscuras and classical art.",
    "factual": "How do signed enlargements (`k < 0`), altitude geometric-mean theorems, `k : k^2 : k^3` scaling, and circle chord/angle theorems work?",
    "conceptual": "Why does drawing radii to form isosceles triangles logically prove the validity of the angle-at-the-centre and cyclic-quadrilateral theorems?",
    "debatable": "Did Renaissance perspective craft and optical geometry transform visual art through mathematical logic more than any stylistic movement?",
    "concept_link": "Formal deductive **logic** proves similarity **equivalence** and cyclic angle **validity** across two- and three-dimensional **space**.",
    "gc_link": "Grounded in **Personal and cultural expression** (*artistry, craft, creation, beauty*), pinhole optics (`k < 0`), domes, and sculptural scale models rest on geometric proof.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (`[EXTENDED]` geometric-mean altitude proof) & Communication (two-column/paragraph rigour)",
    "intro": (
        "Advancing from MYP 3 Chapter 9's foundational congruence and positive similarity, Chapter 10 introduces "
        "**fractional and negative scale-factor enlargements (`k < 0`, pinhole-camera inversion!)** about arbitrary "
        "centres, **multi-step deductive similarity proofs** (`Midsegment Theorem`, **`[EXTENDED]` Right-Triangle "
        "Altitude Geometric Mean `h^2 = pq`**), and **compound `k \u2194 k^2 \u2194 k^3` frustum & liquid-depth problems**."
    ),
    "objectives": [
        "Perform and describe **fractional (`0 < |k| < 1`)** and **negative (`k < 0`)** enlargements from any centre `C(a, b)` via `CP' = k \u00b7 CP`.",
        "Write multi-step deductive proofs (`Triangle Midsegment Theorem`, quadrilateral midpoint Varignon parallelogram).",
        "**`[EXTENDED]`** Prove `\u25b3ACD \u223c \u25b3CBD \u223c \u25b3ABC` for altitude `CD` onto hypotenuse `AB`, deriving `CD^2 = AD \u00b7 DB` and `AC^2 = AD \u00b7 AB`.",
        "Solve synthesis problems combining `k, k^2,` and `k^3` across nested trapezium strips, conical liquid depths, and frustums.",
    ],
    "prior": "MYP 2 Chapter 11 (Positive enlargements) and MYP 3 Chapters 9 & 10 (`AA/SAS/SSS` similarity & Pythagoras)",
    "warmup_diag": lambda c, x, y, w, h: D.angle_figure(c, x, y, w, h, mode="parallel", labels=("AD:AB = p:(p+q)", "Area p\u00b2:(p+q)\u00b2")),
    "warmup_diag_h": 60,
    "explore": {
        "title": "`[EXTENDED]` One Altitude Creates THREE Mutually Similar Right Triangles—and Proves Pythagoras Without Squares!",
        "intro": "In right `\u25b3ABC` (`\u2220C = 90\u00b0`), drop perpendicular `CD \u22a5 AB` splitting hypotenuse `c = AB` into `p = AD` and `q = DB` (`c = p + q`).",
        "steps": [
            "Let `\u2220A = \u03b1`, so `\u2220B = 90\u00b0 - \u03b1`. Check `\u25b3ACD`: angles `\u03b1, 90\u00b0, 90\u00b0 - \u03b1`! Check `\u25b3CBD`: angles `\u03b1, 90\u00b0, 90\u00b0 - \u03b1`! All **three** triangles (`\u25b3ACD \u223c \u25b3CBD \u223c \u25b3ABC`) are `AA`-similar!",
            "From `\u25b3ACD \u223c \u25b3ABC`: `b / c = p / b \u21d2 b^2 = pc`! From `\u25b3CBD \u223c \u25b3ABC`: `a / c = q / a \u21d2 a^2 = qc`!",
            "Add those two equations (`a^2 + b^2 = qc + pc = (q + p)c = c^2`): you just proved **Pythagoras' Theorem** purely by similarity!!",
        ],
        "conjecture": "Altitude-on-hypotenuse similarity yields **`h^2 = pq`** (`altitude theorem`), **`b^2 = pc, a^2 = qc`** (`leg theorems`), AND **`a^2 + b^2 = c^2`**!",
    },
    "sections": [
        {
            "num": "10.1",
            "title": "Negative & Fractional Scale-Factor Enlargements (`CP' = k \u00b7 CP`)",
            "Badge": "CRITERION A, C  \u2666  SPACE  \u2666  SIGNED SCALING",
            "paragraphs": [
                "Under enlargement of scale factor `k` about centre `C`, every vector from `C` multiplies by `k`: **`CP' = k \u00b7 CP`**. When **`k < 0`**, rays shoot **through `C` to the opposite side**, inverting the image by `180\u00b0` and scaling lengths by `|k|` and areas by **`k^2 = |k|^2 > 0`**! Regardless of sign, connecting each image vertex `P'` to its object vertex `P` makes all rays **intersect at the centre of enlargement `C`**!",
            ],
            "key_terms": [
                ("Negative enlargement (`k < 0`)", "Homothety sending `P` through `C` to the opposite side at distance `|k| \u00b7 CP` (`180\u00b0` inverted)."),
                ("Geometric mean", "`\u221a(pq)`, realised geometrically by the altitude `h` onto hypotenuse `p + q`."),
            ],
        },
        {
            "num": "10.2",
            "title": "Midsegment Theorem & Multi-Step Deductive Proofs",
            "Badge": "CRITERION A, C  \u2666  VALIDITY  \u2666  DEDUCTION",
            "paragraphs": [
                "**Triangle Midsegment Theorem:** Joining the midpoints `D` of `AB` and `E` of `AC` gives `AD/AB = AE/AC = 1/2` with shared `\u2220A` (`SAS` similarity!), proving **`DE \u2225 BC`**, **`DE = (1/2)BC`**, and **`Area(\u25b3ADE) = (1/4)Area(\u25b3ABC)`** (so trapezium `DBCE` has **`3/4`** of `\u25b3ABC`'s area!).",
            ],
        },
        {
            "num": "10.3",
            "title": "`[EXTENDED]` Right-Triangle Altitude & Geometric-Mean Theorems",
            "Badge": "CRITERION A, B  \u2666  EQUIVALENCE  \u2666  [EXTENDED]",
            "paragraphs": [
                "In right `\u25b3ABC` (`\u2220C = 90\u00b0`, `CD \u22a5 AB`, `AD = p, DB = q, CD = h`): **`h^2 = pq`**, **`AC^2 = p(p + q)`**, and **`BC^2 = q(p + q)`**. Notice this gives a ruler-and-compass construction for **`\u221an`** for ANY `n > 0`: draw a semicircle on diameter `1 + n` and erect a perpendicular at the `1 | n` split—its height is `h = \u221a(1 \u00d7 n) = \u221an`!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.right_triangle_trig(c, x, y, w, h, a="p + q", b="h = \u221a(pq)", hyp="b = \u221a(pc)", mode="pythag"),
                "h": 58,
                "cap": "[EXTENDED] Altitude-on-hypotenuse similarity: h\u00b2 = pq and b\u00b2 = p(p+q).",
            },
        },
        {
            "num": "10.4",
            "title": "Trapezium Strips, Conical Liquid Depths & `k \u2194 k^2 \u2194 k^3` Synthesis",
            "Badge": "CRITERION A, D  \u2666  MODELS  \u2666  3D CAPACITY",
            "paragraphs": [
                "When water stands at depth `d` inside an inverted cone of total height `H`, the water cone is **similar** to the vessel (`k = d/H`), so `V_{water} / V_{cone} = (d / H)^3`—meaning **filling a cone to `50%` of its volume requires depth `(0.5)^{1/3} H \u2248 0.794 H` (`79.4%` of the height!)**!",
            ],
        },
        {
            "num": "10.5",
            "title": "Core Circle Theorems: Semicircle, Chord Bisector & Tangent Properties",
            "Badge": "CRITERION A, C  \u2666  LOGIC  \u2666  CIRCLE DEDUCTION",
            "paragraphs": [
                "Four foundational **circle theorems** launch Year 4\u20135 deductive circle geometry (extended to cyclic quadrilaterals, alternate segments, and intersecting chords in MYP 5 Chapter 11!):\n"
                "1. **Thales' Angle in a Semicircle:** if `AB` is a diameter and `P` lies on the circle, **`\u2220APB = 90\u00b0`**.\n"
                "2. **Angle at Centre vs Circumference:** **`\u2220AOB = 2 \u00d7 \u2220APB`** subtended by the same arc `AB` (`so angles in the same segment are equal`!).\n"
                "3. **Perpendicular From Centre to a Chord:** `OM \u22a5 AB` **bisects** chord `AB` (`AM = MB`, by `RHS` congruence of `\u25b3OMA \u2245 \u25b3OMB`!).\n"
                "4. **Radius–Tangent & Two-Tangent Theorems:** a tangent at `T` is **perpendicular to radius `OT` (`\u2220OTP = 90\u00b0`)**, and two tangents drawn from an external point `P` have **equal length (`PA = PB`)** with `PO` bisecting `\u2220APB`!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.circle_theorem_fig(c, x, y, w, h, mode="tangent"),
                "h": 66,
                "cap": "Radius-tangent perpendicularity (\u2220OTP = 90\u00b0) and equal external tangents PA = PB.",
            },
            "key_terms": [
                ("Thales' theorem", "Any angle inscribed in a semicircle (`subtended by a diameter`) is `90\u00b0`."),
                ("Tangent to a circle", "Line touching a circle at exactly one point `T`, perpendicular to radius `OT`."),
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Enlargement With Negative Scale Factor `k = -2`",
            "problem": "Enlarge `\u25b3ABC` with `A(3, 2), B(5, 2), C(3, 5)` by scale factor `k = -2` about centre `E(2, 3)`.",
            "steps": [
                ("Vectors from `E(2, 3)`", "`EA = (1, -1), EB = (3, -1), EC = (1, 2)`"),
                ("Multiply by `-2` and add to `E(2, 3)`", "`A' = (2-2, 3+2) = (0, 5)`; `B' = (2-6, 3+2) = (-4, 5)`; `C' = (2-2, 3-4) = (0, -1)`"),
            ],
            "answer": "`A'(0, 5), B'(-4, 5), C'(0, -1)`; `Area(\u25b3A'B'C') = (-2)^2 \u00d7 3 = 12`",
            "check": "Area is ALWAYS positive (`k^2 = +4`), even when `k = -2 < 0`!",
        },
        {
            "title": "Nested Parallel Trapezium Strip Area (`Don't Forget Subtracting!`)",
            "problem": "In `\u25b3PQR`, `ST \u2225 QR` with `PS : SQ = 2 : 3`. Given `Area(trapezium SQR T) = 63 cm^2`, find `Area(\u25b3PST)` and `Area(\u25b3PQR)`!",
            "steps": [
                ("Full side ratio `PS : PQ = 2 : (2 + 3) = 2 : 5`!", "Area ratio `\u25b3PST : \u25b3PQR = 2^2 : 5^2 = 4 : 25`"),
                ("Trapezium share `= 25 - 4 = 21` parts `= 63 cm^2`!", "`1` part `= 3 cm^2 \u21d2 Area(\u25b3PST) = 12 cm^2`, `Area(\u25b3PQR) = 75 cm^2`"),
            ],
            "answer": "`Area(\u25b3PST) = 12 cm^2`, `Area(\u25b3PQR) = 75 cm^2`",
            "check": "`75 - 12 = 63 cm^2` and `12 / 75 = 4 / 25 = (2/5)^2` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Right-Triangle Altitude Geometric Mean",
            "problem": "In right `\u25b3ABC` (`\u2220C = 90\u00b0`), `CD \u22a5 AB` with `AD = 4 cm` and `CD = 6 cm`. Find `DB`, `AB`, `AC`, and `BC`.",
            "steps": [
                ("Use `CD^2 = AD \u00d7 DB`", "`36 = 4 \u00d7 DB \u21d2 DB = 9 cm \u21d2 AB = 4 + 9 = 13 cm`"),
                ("Legs via `AC^2 = AD \u00b7 AB` & `BC^2 = DB \u00b7 AB`", "`AC = \u221a(4 \u00d7 13) = 2\u221a13 cm`; `BC = \u221a(9 \u00d7 13) = 3\u221a13 cm`"),
            ],
            "answer": "`DB = 9 cm, AB = 13 cm, AC = 2\u221a13 cm, BC = 3\u221a13 cm`",
            "check": "`(2\u221a13)^2 + (3\u221a13)^2 = 52 + 117 = 169 = 13^2` \u2713!",
        },
        {
            "title": "Depth of Liquid When an Inverted Cone Is Half Full by Volume!",
            "problem": "An inverted conical funnel of height `24 cm` holds water up to **half of its maximum volume**. Find the depth `d` of the water (`2` d.p.).",
            "steps": [
                ("Volume ratio `(d / 24)^3 = 1/2`!", "`d / 24 = \u00b3\u221a(0.5) \u2248 0.79370 \u21d2 d \u2248 19.05 cm`"),
            ],
            "answer": "`19.05 cm` (`79.4%` of total height!)",
            "check": "If the cone stands **upright** (`point at top`) and is half full, empty top air cone has `1/2` volume \u21d2 water depth `= 24(1 - \u00b3\u221a0.5) \u2248 4.95 cm`!",
        },
        {
            "title": "Varignon's Theorem: Midpoints of ANY Quadrilateral Form a Parallelogram!",
            "problem": "Let `P, Q, R, S` be the midpoints of sides `AB, BC, CD, DA` of **any** quadrilateral `ABCD` (even concave or skew!). Prove `PQRS` is a parallelogram.",
            "steps": [
                ("Draw diagonal `AC`!", "In `\u25b3ABC`, midsegment `PQ \u2225 AC` and `PQ = (1/2)AC`"),
                ("In `\u25b3ADC`, midsegment `SR \u2225 AC` and `SR = (1/2)AC`", "Hence `PQ \u2225 SR` and `PQ = SR` \u21d2 `PQRS` is a parallelogram \u25a0"),
            ],
            "answer": "`PQ \u2225 AC \u2225 SR` and `PQ = SR = (1/2)AC`",
            "check": "Stunning surprise: even a wildly irregular `4`-gon has a perfect parallelogram of midpoints!",
        },
        {
            "title": "Recovering Linear Scale From Mass Ratio",
            "problem": "Two solid bronze statues are geometrically similar (`same density`) with masses `250 g` and `2,000 g`. If the smaller is `15 cm` tall, find the height and paint-area ratio of the larger.",
            "steps": [
                ("Mass ratio `= Volume ratio = 2000 / 250 = 8 = k^3`", "`k = \u00b3\u221a8 = 2`"),
                ("Height `\u00d7 k`, Paint area `\u00d7 k^2`", "Height `= 15 \u00d7 2 = 30 cm`; Paint ratio `= 1 : 4`"),
            ],
            "answer": "Height `30 cm`; paint area ratio `1 : 4`",
            "check": "Same material density \u21d2 mass ratio equals volume ratio `k^3` \u2713.",
        },
        {
            "title": "Chord Bisector & External Tangent Circle Deduction",
            "problem": "In a circle of radius `13 cm` with centre `O`, chord `AB` has length `24 cm`, and tangents from external point `P` touch the circle at `A` and `B`. Find `(a)` distance `OM` from `O` to chord `AB`, and `(b) \u2220APB` if `\u2220AOB = 134.8\u00b0`.",
            "steps": [
                ("Part (a) `OM \u22a5 AB` bisects `AB` (`AM = 12 cm`)", "`OM = \u221a(13^2 - 12^2) = \u221a(169 - 144) = 5 cm`"),
                ("Part (b) quadrilateral `OAPB` has `\u2220OAP = \u2220OBP = 90\u00b0` (`radius \u22a5 tangent`!)", "`\u2220APB = 360\u00b0 - 90\u00b0 - 90\u00b0 - 134.8\u00b0 = 180\u00b0 - 134.8\u00b0 = 45.2\u00b0`"),
            ],
            "answer": "`(a) OM = 5 cm`, `(b) \u2220APB = 45.2\u00b0`",
            "check": "Notice `\u2220APB + \u2220AOB = 180\u00b0` ALWAYS holds for two tangents from `P`!",
        },
    ],
    "mispractices": [
        {"title": "Saying Negative Scale Factor `k = -2` Gives a NEGATIVE Area (`-4 \u00d7 A`)!", "work": "`Area' = -2^2 A` or `-4A`.", "prompt": "`(-2)^2 = +4 > 0`—geometric area is positive!", "fix": "Area always multiplies by **`k^2 = |k|^2 > 0`**."},
        {"title": "Using Ratio `PS : SQ = 2 : 3` Instead of `PS : PQ = 2 : 5`!", "work": "Area ratio `= 4 : 9`.", "prompt": "`SQ` is NOT a triangle side; `PQ = 2 + 3 = 5` is!", "fix": "Area ratio of `\u25b3PST : \u25b3PQR` is `4 : 25` (so trapezium is `21` parts, NOT `5` parts!)."},
        {"title": "Treating an Upright Cone Like an Inverted Cone!", "work": "Applied `(d/H)^3` to the bottom frustum of an upright cone!", "prompt": "The **frustum** at the bottom is NOT similar to the whole cone—the **empty air cone at the top** IS!", "fix": "Always apply `k^3` to the **apex-containing cone**, then subtract from `1` for the frustum!"},
        {"title": "Enlarging From `(0, 0)` Instead of Given Centre `E(2, 3)`!", "work": "Multiplied `(3, 2)` directly by `-2` to `(-6, -4)`.", "prompt": "Subtract `E` first, multiply by `k`, then add `E` back!", "fix": "`P' = E + k(P - E)`."},
        {"title": "Reporting `k = +2` Instead of `k = -2` When Image Is Inverted Across `C`!", "work": "Measured length ratio `2` and forgot the `-` sign.", "prompt": "Check whether `P` and `P'` lie on the **same side** (`k > 0`) or **opposite sides** (`k < 0`) of `C`!", "fix": "Opposite sides of `C` (`180\u00b0` inverted) \u21d2 **`k = -2`**."},
        {"title": "Mixing Up `h^2 = pq` With `h^2 = p(p + q)`!", "work": "Used full hypotenuse `c` in the altitude rule.", "prompt": "Match legs in `\u25b3ACD \u223c \u25b3CBD`: `h/p = q/h`!", "fix": "Altitude uses the **two segments `p \u00d7 q`**; each **leg** uses `adjacent segment \u00d7 whole hypotenuse c`!"},
        {"title": "Forgetting ALL THREE Pieces (`Scale k`, `Centre C`, `'Enlargement'`) When Describing a Transformation!", "work": "Wrote 'Enlargement by `-2`' without naming the centre `(2, 3)`.", "prompt": "Exam mark schemes award `3` separate marks: `'Enlargement' + 'scale factor k' + 'centre (a, b)'`!", "fix": "Always state all three attributes."},
        {"title": "Assuming Mass Scales by `k^3` When Materials Have DIFFERENT Densities!", "work": "Plastic `1:10` model vs solid steel bridge scaled purely by `10^3`.", "prompt": "`Mass = Density \u00d7 Volume`!", "fix": "Multiply `k^3` by the density ratio `\u03c1_2 / \u03c1_1` if materials differ."},
    ],
    "challenge_spotlight": {
        "title": "Champagne Flute Illusion: When Your Glass Looks Half Empty, How Much Have You Actually Drunk?!",
        "problem": "A conical champagne flute is filled to the brim (`height H`). You sip until the liquid level drops **halfway down** to `0.5 H`. Have you drunk `50%` of your drink—or **`87.5%`**?!",
        "hint": "Remaining liquid is an inverted cone of height `0.5 H` \u2192 `(0.5)^3 = 0.125`!",
        "solution_outline": "Only `12.5%` (`1/8`) remains in the bottom half—you already drank **`7/8 = 87.5%`** of the glass in the wide top half!",
    },
    "applications_title": "Camera Obscura / Retinal Optics (`k < 0`), Wind-Tunnel Reynolds Scaling, Beverage Glassware & Surveying",
    "idu": ("Sciences (Physics — Optics Magnification `m = -v/u`)", "Connecting pinhole/thin-lens inverted magnification `m < 0` directly to negative scale-factor enlargements."),
    "service": "Community Project: Designing calibrated rain-gauge cones where small millimeter rainfall produces amplified, easy-to-read depth marks near the narrow apex!",
    "rubrics": default_rubrics(8, "Calibrated Conical Rain-Gauge & Pinhole Camera Geometry"),
    "summary": [
        "Enlargement of scale factor `k` about `C`: `CP' = k \u00b7 CP` (`k < 0` inverts across `C`; `Area' = k^2 \u00d7 Area`).",
        "Midsegment joining midpoints of `AB, AC` is parallel to `BC`, length `(1/2)BC`, cutting off `(1/4)` of the area.",
        "**`[EXTENDED]`** Right-triangle altitude onto hypotenuse `c = p + q`: `h^2 = pq`, `b^2 = pc`, `a^2 = qc`.",
        "Always apply `k^3` to the **apex-containing** cone/pyramid, subtracting from `1` for any frustum.",
    ],
    "glossary": [
        ("Homothety (`enlargement`)", "Central dilation `P \u21a6 C + k(P - C)` scaling distances by `|k|`."),
        ("Midsegment", "Segment joining the midpoints of two sides of a triangle."),
        ("Varignon parallelogram", "Parallelogram formed by the four side-midpoints of any quadrilateral."),
        ("Geometric mean (`\u221a(pq)`)", "Positive root of the product `pq`, equal to right-triangle altitude `h`."),
    ],
    "reflections": [
        "Why does a conical rain gauge make light `1 mm` drizzle super easy to read at the narrow bottom tip?",
        "How did similarity (`b^2 = pc` + `a^2 = qc`) give a brand-new algebraic proof of Pythagoras' Theorem?!",
        "Next in Chapter 11: taking right-angled trigonometry into **multi-triangle bearings and 3D planes**!",
        "Notice how every camera lens (`including the human eye!`) forms an enlargement with `k < 0` on the retina!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
