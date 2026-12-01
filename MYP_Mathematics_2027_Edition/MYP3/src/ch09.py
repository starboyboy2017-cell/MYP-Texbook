"""MYP Mathematics 3 — Chapter 09: Congruence (SSS, SAS, ASA, RHS), Similarity and Deductive Proofs."""
import diagrams as D
from qgen_myp3 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 9,
    "branch": "Geometry and Trigonometry",
    "unit_title": "Rigidity, Proportional Scaling & Euclidean Proof",
    "title": "Congruence, Similarity, Deductive Proofs and Tessellations",
    "kicker": "GEOMETRY  \u00b7  SSS/SAS/ASA/RHS CONGRUENCE & k, k\u00b2, k\u00b3 SIMILARITY",
    "key_concept": "Logic",
    "related_concepts": "Space, Equivalence, Validity",
    "global_context": "Personal and cultural expression",
    "exploration": "artistry, craft, creation, beauty",
    "soi": "Deductive logic proves triangle congruence and similarity equivalence across space, explaining the valid symmetries of tessellated art and architecture.",
    "factual": "Which four minimal conditions prove triangle congruence, how does angle-angle similarity scale lengths, areas, and volumes, and which polygons tessellate?",
    "conceptual": "Why does `SSA` fail to guarantee valid triangle congruence whereas `RHS` locks a right-angled triangle into a single rigid shape?",
    "debatable": "Do geometric tessellations in Islamic, gothic, and modern art derive their beauty from strict logical rules or from creative rule-breaking?",
    "concept_link": "Formal congruence and similarity proofs apply **logic** to **space**, certifying geometric **validity** and proportional **equivalence**.",
    "gc_link": "Grounded in **Personal and cultural expression** (*artistry, craft, creation, beauty*), edge-to-edge tessellations and similar architectural motifs unite proof with visual art.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (why `ASS` fails!) & Communication (vertex-correspondence order `\u25b3ABC \u2245 \u25b3DEF`)",
    "intro": (
        "Why does a triangular steel bridge truss stay completely rigid while a four-bar rectangle collapses into a "
        "parallelogram? Because three side lengths (`SSS`) uniquely lock a triangle! Chapter 9 masters the four "
        "**triangle congruence theorems (`SSS, SAS, ASA/AAS, RHS`)**, exposes why `AAA` and `ASS` fail congruence, "
        "proves quadrilateral theorems deductively, and extends **similarity (`\u223c`)** across `k, k^2,` and `k^3`."
    ),
    "objectives": [
        "Prove triangles congruent (`\u2245`) using `SSS`, `SAS` (included angle!), `ASA`/`AAS`, and `RHS`, respecting exact vertex order.",
        "Explain with counterexamples why `AAA` gives similarity only and why `SSA`/`ASS` is ambiguous.",
        "Prove triangle similarity (`AA`, `SAS` ratio, `SSS` ratio) including parallel-line (`Thales`) and bowtie configurations.",
        "Apply linear (`k`), area (`k^2`), and volume/mass (`k^3`) ratios to 2D and 3D similar solids and frustums.",
    ],
    "prior": "MYP 2 Chapters 2, 8 & 11 (Scale `k^2`, angle proofs & isometric/enlargement transformations)",
    "warmup_diag": lambda c, x, y, w, h: D.non_right_trig(c, x, y, w, h, mode="triangle", sides=("6 cm", "8 cm", "10 cm"), angles=("A", "B", "C")),
    "warmup_diag_h": 62,
    "explore": {
        "title": "The Swinging-Arm Trap: Why `SSA` (`Angle-Side-Side`) Creates TWO Different Triangles!",
        "intro": "Draw ray `AX` horizontally and ray `AY` at `30\u00b0` above `AX`. Mark `B` on `AY` at `AB = 10 cm`. Now set your compass to `BC = 6 cm` (`< 10`, `> 10 sin 30\u00b0 = 5`) and swing an arc from `B` across `AX`!",
        "steps": [
            "How many distinct points `C_1` and `C_2` does the `6 cm` compass arc cut along `AX`?",
            "Check `\u25b3ABC_1` (obtuse at `C_1`) and `\u25b3ABC_2` (acute at `C_2`): both have `\u2220A = 30\u00b0, AB = 10 cm, BC = 6 cm`, yet they are **NOT congruent**!",
            "Why does making `\u2220A = 90\u00b0` (`RHS`) eliminate the second swing point on the same ray?",
        ],
        "conjecture": "`SAS` requires the angle **included between** the two sides; non-included `SSA` is ambiguous unless the angle is `90\u00b0` (`RHS`) or the opposite side `\u2265` adjacent side!",
    },
    "sections": [
        {
            "num": "9.1",
            "title": "The Four Congruence Criteria (`SSS, SAS, ASA/AAS, RHS`) & Proofs",
            "Badge": "CRITERION A, C  \u2666  LOGIC  \u2666  VALIDITY",
            "paragraphs": [
                "Writing `\u25b3ABC \u2245 \u25b3PQR` asserts **six** simultaneous equalities in exact slot order (`A\u2194P, B\u2194Q, C\u2194R`). To prove congruence, establish **three** valid matching facts (`(S)`, `(A)`, `(R)`/`(H)`), cite the reason for each fact (*given*, *common side*, *alternate interior angles*, *radii of same circle*), and conclude with **`\u2234 \u25b3ABC \u2245 \u25b3PQR` (`SAS`)** + *CPCTC* (*corresponding parts of congruent triangles are equal*).",
            ],
            "key_terms": [
                ("Congruent (`\u2245`)", "Identical in all corresponding side lengths and angles (`k = 1`)."),
                ("Similar (`\u223c`)", "Equal corresponding angles and constant ratio `k` of corresponding sides."),
            ],
        },
        {
            "num": "9.2",
            "title": "Proving Triangle Similarity (`AA, SAS-Ratio, SSS-Ratio`)",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  PROPORTION",
            "paragraphs": [
                "Because triangle angles sum to `180\u00b0`, **two equal angle pairs (`AA`)** automatically force the third pair equal, proving `\u25b3ABC \u223c \u25b3DEF`! Watch the two classic exam configurations:\n"
                "1. **Nested Parallel (`Thales`):** `DE \u2225 BC` inside `\u25b3ABC` (`\u2220A` shared + corresponding angles) — **always use full side `AB = AD + DB`**, never `DB` alone when comparing `DE` to `BC`!\n"
                "2. **Bowtie / Hourglass Parallel:** `AB \u2225 DC` with diagonals crossing at `X` (vertically opposite at `X` + alternate interior `Z` pairs\u2014notice vertex reversal `\u25b3AXB \u223c \u25b3CXD`!).",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.angle_figure(c, x, y, w, h, mode="parallel", labels=("DE \u2225 BC", "AA")),
                "h": 62,
                "cap": "Parallel transversals create equal corresponding and alternate angles for AA similarity.",
            },
        },
        {
            "num": "9.3",
            "title": "Similar 2D Areas (`k^2`) & Similar 3D Volumes/Masses (`k^3`)",
            "Badge": "CRITERION A, B  \u2666  SPACE  \u2666  SCALING",
            "paragraphs": [
                "If similar solids `S_1 \u223c S_2` have linear ratio `L_1 : L_2 = p : q` (scale factor `k = q/p`), then:\n"
                "\u2022 **Any corresponding Areas** (`surface, base, paint`) are in ratio **`p^2 : q^2`** (`\u00d7 k^2`).\n"
                "\u2022 **Volumes, Capacities & Same-Material Masses** are in ratio **`p^3 : q^3`** (`\u00d7 k^3`).\n"
                "Going backwards? Take **`\u221a(A_2/A_1) = k`** FIRST, then cube `k^3` to reach volume!",
            ],
        },
        {
            "num": "9.4",
            "title": "Deductive Quadrilateral & Circle-Chord Proofs",
            "Badge": "CRITERION A, C  \u2666  PROOF  \u2666  DEDUCTION",
            "paragraphs": [
                "Congruence proves every familiar property you met informally in MYP 1: e.g., in parallelogram `ABCD`, diagonal `AC` creates `\u25b3ABC \u2245 \u25b3CDA` (`ASA`: two alternate interior pairs + common `AC`), proving opposite sides `AB = CD` and `BC = DA`!",
            ],
        },
        {
            "num": "9.5",
            "title": "Regular & Semi-Regular Tessellations (`The 360\u00b0 Vertex Proof`)",
            "Badge": "CRITERION A, B  \u2666  SPACE  \u2666  TESSELLATIONS",
            "paragraphs": [
                "A **tessellation (tiling)** covers the plane with congruent polygons with **zero gaps and zero overlaps**, meaning the interior angles meeting at every vertex MUST sum to **exactly `360\u00b0`**!\n"
                "\u2022 **Regular Tessellations (`single regular n-gon`):** interior angle `(n-2)\u00d7180\u00b0/n` must divide `360\u00b0` (`k` copies at each vertex), which holds ONLY for **`n = 3` (`6 \u00d7 60\u00b0`)**, **`n = 4` (`4 \u00d7 90\u00b0`)**, and **`n = 6` (`3 \u00d7 120\u00b0`)**! Regular pentagons (`108\u00b0`: `3\u00d7108\u00b0 = 324\u00b0 < 360\u00b0 < 432\u00b0`) NEVER tessellate alone!\n"
                "\u2022 **Semi-Regular Tessellations (`e.g. 4.8.8`):** combine two or more regular polygons identically at every vertex (`90\u00b0 + 135\u00b0 + 135\u00b0 = 360\u00b0` for a square and two regular octagons!).",
            ],
            "key_terms": [
                ("Tessellation", "Gapless, non-overlapping tiling of the plane where vertex angles sum to `360\u00b0`."),
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Formal Congruence Proof (Perpendicular From Circle Centre Bisects Chord)",
            "problem": "`O` is the centre of a circle, `AB` is a chord, and `OM \u22a5 AB` at `M`. Prove `AM = MB`.",
            "steps": [
                ("In right triangles `\u25b3OMA` and `\u25b3OMB`", "`\u2220OMA = \u2220OMB = 90\u00b0` (`given OM \u22a5 AB`) `(R)`"),
                ("Radii & shared leg", "`OA = OB` (`radii of same circle`) `(H)`; `OM = OM` (`common side`) `(S)`"),
                ("Conclude by `RHS`", "`\u2234 \u25b3OMA \u2245 \u25b3OMB` (`RHS`) `\u21d2 AM = MB` (`corresponding sides`)"),
            ],
            "answer": "`AM = MB` proved by `RHS` congruence",
            "check": "Previews MYP 4 Circle Theorems deductively \u2713!",
        },
        {
            "title": "Nested Parallel Triangle Trap (`AB = AD + DB`!)",
            "problem": "In `\u25b3ABC`, `DE \u2225 BC` (`D` on `AB`, `E` on `AC`). `AD = 6 cm, DB = 4 cm, DE = 9 cm`. Find `BC`.",
            "steps": [
                ("Prove `\u25b3ADE \u223c \u25b3ABC` (`AA`)", "Full side `AB = 6 + 4 = 10 cm`!"),
                ("Equate ratios `BC / DE = AB / AD`", "`BC / 9 = 10 / 6 \u21d2 BC = 90 / 6 = 15 cm`"),
            ],
            "answer": "`BC = 15 cm`",
            "check": "Using `DB = 4` (`9 \u00d7 4/6 = 6 cm < 9 cm`!) fails common sense immediately!",
        },
        {
            "title": "Hourglass / Bowtie Parallel Similarity",
            "problem": "`AB \u2225 CD` with `AC` and `BD` intersecting at `X`. `AB = 8 cm, CD = 12 cm, AX = 5 cm`. Find `XC` and `AC`.",
            "steps": [
                ("Match alternate vertices (`A \u2194 C, B \u2194 D`)", "`\u25b3AXB \u223c \u25b3CXD` (`AA`)"),
                ("Solve `XC / AX = CD / AB`", "`XC / 5 = 12 / 8 = 1.5 \u21d2 XC = 7.5 cm`; `AC = 5 + 7.5 = 12.5 cm`"),
            ],
            "answer": "`XC = 7.5 cm`, `AC = 12.5 cm`",
            "check": "Ratio `7.5 : 5 = 3 : 2 = 12 : 8` \u2713.",
        },
        {
            "title": "Bridging Area Ratio (`k^2`) to Volume Ratio (`k^3`)!",
            "problem": "Two similar perfume bottles have surface areas `54 cm^2` and `96 cm^2`. The smaller holds `135 mL`. Find the capacity of the larger bottle!",
            "steps": [
                ("Simplify area ratio `p^2 : q^2`", "`54 : 96 = 9 : 16` (`\u00f7 6`)"),
                ("Square-root for linear ratio `p : q`!", "`\u221a9 : \u221a16 = 3 : 4`"),
                ("Cube for volume ratio `p^3 : q^3 = 27 : 64`", "`V_{large} = 135 \u00d7 (64 / 27) = 5 \u00d7 64 = 320 mL`"),
            ],
            "answer": "`320 mL`",
            "check": "Two-step bridge `Area \u2192 \u221a(Linear) \u2192 ^3(Volume)` (`k^{3/2}`) works every time!",
        },
        {
            "title": "Volume of a Cone Frustum via Similarity!",
            "problem": "A right cone of height `12 cm` and volume `320 cm^3` has its top `6 cm` sliced off parallel to the base. Find the volume of the remaining **frustum**.",
            "steps": [
                ("Linear ratio small cone : whole cone", "`6 : 12 = 1 : 2 \u21d2` volume ratio `1^3 : 2^3 = 1 : 8`!"),
                ("Subtract top cone (`1/8`) from whole (`8/8`)", "`V_{top} = 320 / 8 = 40 cm^3 \u21d2 V_{frustum} = 320 - 40 = 280 cm^3` (`7/8` of the cone!)"),
            ],
            "answer": "`280 cm^3`",
            "check": "Half-height cone holds only **`1/8`** of the volume, NOT `1/2`!",
        },
        {
            "title": "Testing Similarity by `SAS-Ratio`",
            "problem": "Triangle `P` has sides `4 cm` and `6 cm` enclosing `55\u00b0`. Triangle `Q` has sides `9 cm` and `6 cm` enclosing `55\u00b0`. Are `P` and `Q` similar?",
            "steps": [
                ("Sort legs (`short/short` vs `long/long`!)", "`4 / 6 = 2/3` and `6 / 9 = 2/3` (`equal` ratio!) + included angle `55\u00b0 = 55\u00b0`"),
            ],
            "answer": "Yes, similar by `SAS` proportionality (`k = 1.5`)",
            "check": "Always match shortest-to-shortest and longest-to-longest when testing ratios \u2713!",
        },
        {
            "title": "Semi-Regular Tessellation Deduction (`Regular Dodecagons + ?`)",
            "problem": "Two congruent regular `12`-gons (`dodecagons`) meet edge-to-edge at a vertex in a semi-regular tessellation. Which regular `m`-gon fills the remaining gap seamlessly?",
            "steps": [
                ("Interior angle of regular `12`-gon", "`(12 - 2) \u00d7 180\u00b0 / 12 = 150\u00b0`"),
                ("Subtract two `150\u00b0` angles from `360\u00b0`", "`360\u00b0 - 2(150\u00b0) = 60\u00b0 \u21d2` an **equilateral triangle (`m = 3`)** (`3.12.12` tiling)!"),
            ],
            "answer": "Equilateral triangle (`60\u00b0 + 150\u00b0 + 150\u00b0 = 360\u00b0`)",
            "check": "All shared edges match cleanly around every vertex \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Using `DB` Instead of Full Side `AB = AD + DB` in Nested Triangles!", "work": "`DE / BC = AD / DB` (`9/BC = 6/4`).", "prompt": "Is `DB` a side of `\u25b3ABC`?!", "fix": "`DB` is a trapezium leg! Use **`AD / AB = 6 / 10`**!"},
        {"title": "Using `ASS` (`SSA`) as a Congruence Proof!", "work": "Matched `2` sides and a non-included `40\u00b0` angle `\u21d2 SAS`.", "prompt": "Where must the angle sit for `SAS`?", "fix": "**Strictly included** at the vertex where the two known sides meet!"},
        {"title": "Multiplying Volume by Area Ratio (`96/54`) Instead of `(4/3)^3`!", "work": "`135 \u00d7 (16/9) = 240 mL`.", "prompt": "Go down to linear `k` first (`\u221a`), THEN cube (`k^3`)!", "fix": "`135 \u00d7 (4/3)^3 = 320 mL`."},
        {"title": "Saying Half-Height Drink Cone Is 'Half Full' (`50%`)!", "work": "Filled conical cup to half its height `\u21d2 1/2` volume.", "prompt": "Cube `(1/2)^3`!", "fix": "Half-height cone holds only **`1/8 = 12.5%`** of full capacity (`87.5%` lies in the top half)!"},
        {"title": "Scrambled Vertex Order `\u25b3AXB \u223c \u25b3DXC` on Bowtie", "work": "Paired `AX` with `DX` instead of `CX`.", "prompt": "Trace alternate interior angles along the straight diagonal `AC`!", "fix": "`A` matches `C` (`\u25b3AXB \u223c \u25b3CXD`)."},
        {"title": "Claiming `AAA` Proves Congruence", "work": "Two equilateral triangles have `60\u00b0, 60\u00b0, 60\u00b0`, so they are congruent.", "prompt": "Can one have side `2 cm` and the other `2 km`?", "fix": "`AAA` (`AA`) proves **similarity**, never congruence."},
        {"title": "Circular Proof (Assuming What You Were Asked to Prove!)", "work": "Used `AM = MB` as Step 2 while proving `AM = MB`.", "prompt": "Use only *given* hypotheses + independent theorems!", "fix": "Cite radii `OA = OB`, `90\u00b0`, and shared `OM`."},
        {"title": "Assuming All Rectangles Are Similar!", "work": "`2 \u00d7 10` rectangle `\u223c 5 \u00d7 6` rectangle because all angles are `90\u00b0`.", "prompt": "In polygons with `n \u2265 4` sides, equal angles alone do NOT force proportional sides!", "fix": "`2/5 \u2260 10/6`; polygons (`n \u2265 4`) require BOTH equal angles AND proportional sides!"},
    ],
    "challenge_spotlight": {
        "title": "Galileo's Square–Cube Law: Why Can't an Ant Be Scaled Up `100\u00d7` to Elephant Size?",
        "problem": "If a creature is scaled up isometrically in every dimension by factor `k = 100`, by what factor does the **cross-sectional strength of its leg bones** (`area`) increase, and by what factor does its **body weight** (`volume`) increase?",
        "hint": "Compare `k^2` (`bone cross-section`) against `k^3` (`mass`)!",
        "solution_outline": "Leg strength grows by `100^2 = 10,000\u00d7`, whereas body weight grows by `100^3 = 1,000,000\u00d7`! Every square centimetre of bone would carry **`100\u00d7` greater stress** and snap instantly—which is why elephants evolved thick pillar legs while ants have spindly legs!",
    },
    "applications_title": "Structural Bridge Trusses, Photogrammetry, Biomechanics Square–Cube Law & Scale Hydrodynamics",
    "idu": ("Sciences (Biology — Galileo's Square–Cube Allometry & Heat Loss)", "Explaining why tiny shrews lose body heat rapidly (`high SA/V \u221d 1/k`) while whales retain heat (`low SA/V`)."),
    "service": "Community Project: Using Thales' shadow/mirror similarity to survey shade-tree heights around school courtyards without climbing.",
    "rubrics": default_rubrics(8, "Thales Shadow Surveying & Dam Scale-Model Ratios"),
    "summary": [
        "Four valid congruence criteria: **`SSS`, `SAS` (included!), `ASA`/`AAS`, `RHS`** (`AAA` and `SSA` are NOT valid).",
        "Triangle similarity: `AA`, `SAS-ratio`, or `SSS-ratio` (polygons `n \u2265 4` need both angles AND side ratios).",
        "In nested `\u25b3ADE \u223c \u25b3ABC` (`DE \u2225 BC`), always use full side `AB = AD + DB`.",
        "Similar solids (`linear ratio p : q`): **Areas `p^2 : q^2`**, **Volumes & Masses `p^3 : q^3`**.",
    ],
    "glossary": [
        ("Congruence (`\u2245`)", "Exact equality of shape and size (`SSS, SAS, ASA/AAS, RHS`)."),
        ("Included angle", "Angle formed directly between two specified sides (`SAS`)."),
        ("Hypotenuse (`RHS`)", "Side opposite the `90\u00b0` angle in a right-angled triangle."),
        ("Frustum", "Portion of a cone or pyramid remaining after slicing off the apex parallel to the base."),
        ("Square–Cube Law", "Scaling by `k` multiplies area by `k^2` and volume/mass by `k^3`, so `SA/V` scales by `1/k`."),
    ],
    "reflections": [
        "How does Galileo's Square–Cube Law connect geometry directly to biology, architecture, and cooking times?",
        "Why do triangles uniquely enjoy `AA \u21d2` similarity while rectangles (`90\u00b0` everywhere) do not?",
        "How does `AA` similarity inside a right triangle with an altitude prove **Pythagoras' Theorem** in Chapter 10?!",
        "Check that proof out on the very next page!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
