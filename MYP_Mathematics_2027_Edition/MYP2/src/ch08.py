"""MYP Mathematics 2 — Chapter 08: Geometric Reasoning: Parallel Lines, Polygon Angles and Bearings."""
import diagrams as D
from qgen_myp2 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 8,
    "branch": "Geometry and Trigonometry",
    "unit_title": "Deductive Proofs, Polygons & Navigation",
    "title": "Geometric Reasoning: Parallel Lines, Triangle Proofs, Constructions and Bearings",
    "kicker": "GEOMETRY  \u00b7  DEDUCTIVE PROOFS, POLYGONS & 3-FIGURE BEARINGS",
    "key_concept": "Logic",
    "related_concepts": "Space, Generalization, Validity",
    "global_context": "Orientation in space and time",
    "exploration": "civilizations and social histories, heritage, pilgrimage, migration, displacement and exchange",
    "soi": "Deductive logic transforms parallel-line and polygon properties into valid spatial generalizations that guided navigation across civilizations.",
    "factual": "How do parallel-line theorems, isosceles and exterior-angle proofs, polygon sums, locus constructions, and three-figure bearings work?",
    "conceptual": "Why does triangulating an `n`-gon from one vertex validly generalize the interior angle sum to `(n - 2) × 180°` for every polygon?",
    "debatable": "Did geometric navigation and bearing logic shape historical maritime exchange even more than shipbuilding materials?",
    "concept_link": "Chain-of-reason **logic** proves the **validity** of angle **generalizations** and three-figure bearings across planar **space**.",
    "gc_link": "Exploring **Orientation in space and time** (*civilizations and social histories, heritage, pilgrimage, migration, displacement and exchange*), bearings and loci steered sea and desert routes.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (multi-step deductive chains) & Communication (formal geometric reasons)",
    "intro": (
        "Advancing from MYP 1's foundational angle facts, Chapter 8 chains multiple theorems into formal "
        "**two-column deductive proofs**, solves algebraic interior/exterior polygon problems and semi-regular "
        "**tessellations**, and applies parallel North-line geometry to **three-figure compass bearings (`000\u00b0\u2013360\u00b0`)** "
        "and **back-bearings** used across aviation and maritime navigation."
    ),
    "objectives": [
        "Write rigorous multi-step deductive angle proofs citing formal geometric theorems (never colloquial F/Z/C letters).",
        "Solve algebraic angle problems in irregular and regular `n`-gons and prove semi-regular tessellations (`\u03a3\u03b8_v = 360\u00b0`).",
        "Measure, construct, and calculate three-figure bearings (`000\u00b0\u2013360\u00b0` clockwise from North).",
        "Deduce back-bearings (`\u03b8 \u00b1 180\u00b0`) using co-interior and alternate angles between parallel North lines.",
    ],
    "prior": "MYP 1 Chapter 9 (Parallel lines, triangle/polygon angle sums) and MYP 2 Chapter 2 (Scale drawings)",
    "warmup_diag": lambda c, x, y, w, h: D.angle_figure(c, x, y, w, h, mode="bearing", labels=("064\u00b0",)),
    "warmup_diag_h": 64,
    "explore": {
        "title": "Why Do Back-Bearings Always Differ by Exactly `180\u00b0`?",
        "intro": "Draw two vertical North arrows `N_A` and `N_B` at ports `A` and `B`, and join segment `AB` at bearing `065\u00b0` from `A`.",
        "steps": [
            "Why are the two North rays `N_A` and `N_B` treated as parallel lines on local navigation charts?",
            "Find the co-interior angle between `N_B` and `BA` (`180\u00b0 - 65\u00b0 = 115\u00b0`).",
            "Subtract `115\u00b0` from `360\u00b0` to get the clockwise bearing of `A` **from** `B` (`245\u00b0 = 65\u00b0 + 180\u00b0`)! Repeat when `B` from `A` is `230\u00b0` (`230\u00b0 - 180\u00b0 = 050\u00b0`).",
        ],
        "conjecture": "Parallel North lines ensure the back-bearing of `A` from `B` equals `\u03b8 + 180\u00b0` if `\u03b8 < 180\u00b0`, or `\u03b8 - 180\u00b0` if `\u03b8 \u2265 180\u00b0`.",
    },
    "sections": [
        {
            "num": "8.1",
            "title": "Multi-Step Deductive Proofs & Auxiliary Parallel Lines",
            "Badge": "CRITERION A, C  \u2666  LOGIC  \u2666  VALIDITY",
            "paragraphs": [
                "In MYP 2 and IB eAssessments, colloquial nicknames ('Z-angle', 'F-angle') earn **zero communication credit**: state the exact theorem (*alternate interior angles, `AB \u2225 CD`*; *co-interior angles sum to `180\u00b0`, `AB \u2225 CD`*; *exterior angle of `\u25b3`*).When a bend vertex sits between two parallel rails, draw an **auxiliary parallel line** right through the vertex to split the reflex/obtuse bend into two clean alternate angles!",
            ],
            "key_terms": [
                ("Deductive proof", "Chain of logical deductions from axioms/theorems that holds for *all* valid configurations."),
                ("Auxiliary line", "Extra construction line added to reveal hidden triangles or parallel transversals."),
            ],
        },
        {
            "num": "8.2",
            "title": "Algebraic Polygons & Regular/Semi-Regular Tessellations",
            "Badge": "CRITERION A, B  \u2666  GENERALIZATION  \u2666  TESSELLATION",
            "paragraphs": [
                "For any convex `n`-gon, interior sum `S_n = (n - 2) \u00d7 180\u00b0` and exterior sum `= 360\u00b0`. In a regular `n`-gon, each exterior angle is `\u03b8_e = 360\u00b0/n` and each interior angle is `\u03b8_i = 180\u00b0 - 360\u00b0/n`.",
                "Only **three** single regular polygons tessellate the plane edge-to-edge alone: equilateral triangles (`6 \u00d7 60\u00b0 = 360\u00b0`), squares (`4 \u00d7 90\u00b0 = 360\u00b0`), and regular hexagons (`3 \u00d7 120\u00b0 = 360\u00b0`), because `108\u00b0` (pentagon) does not divide `360\u00b0`! Mixing regular polygons gives **semi-regular** tessellations like `4.8.8` (`90\u00b0 + 135\u00b0 + 135\u00b0 = 360\u00b0`).",
            ],
        },
        {
            "num": "8.3",
            "title": "Three-Figure Bearings (`000\u00b0\u2013360\u00b0`) & Back-Bearings",
            "Badge": "CRITERION A, D  \u2666  SPACE  \u2666  NAVIGATION",
            "paragraphs": [
                "Every **three-figure bearing** obeys three strict conventions: (1) measure from **North** at the **'FROM'** point; (2) turn **clockwise**; (3) always write **three digits** (`045\u00b0`, never `45\u00b0`!).",
                "Watch the word **FROM**: *'the bearing of `B` **from** `A`'* puts your North arrow and protractor centre at **`A`**, whereas *'the bearing of `A` **from** `B`'* (the **back-bearing**) puts your North arrow at **`B`** (`\u03b8 \u00b1 180\u00b0`).",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.angle_figure(c, x, y, w, h, mode="bearing", labels=("072\u00b0",)),
                "h": 68,
                "cap": "Three-figure bearing 072\u00b0 measured clockwise from North at the origin station.",
            },
        },
        {
            "num": "8.4",
            "title": "Combining Scale Drawings & Bearings for Triangulation",
            "Badge": "CRITERION A, D  \u2666  SPACE  \u2666  MODELLING",
            "paragraphs": [
                "Combining Chapter 2's `1 : n` scale drawings with Chapter 8's bearings solves two-leg voyages and Coastguard radio triangulation before we learn formal trigonometry in MYP 3!",
            ],
        },
        {
            "num": "8.5",
            "title": "Isosceles/Exterior Angle Proofs & Ruler-and-Compass Bisectors",
            "Badge": "CRITERION A, C  \u2666  SPACE  \u2666  CONSTRUCTIONS",
            "paragraphs": [
                "\u2022 **Exterior Angle Theorem:** extending side `BC` of `\u25b3ABC` proves **`\u2220ACD = \u2220A + \u2220B`** (`since both equal 180\u00b0 - \u2220ACB`!).\n"
                "\u2022 **Compass Constructions (`never erase construction arcs!`):**\n"
                "  1. **Perpendicular Bisector of `AB`:** equal-radius arcs (`r > AB/2`) centred at `A` and `B` intersect at `P` and `Q`; line `PQ` is equidistant from `A` and `B`.\n"
                "  2. **Bisector of `\u2220XOY`:** arc from `O` cuts arms at `M, N`; equal arcs from `M` and `N` meet at `R`; ray `OR` is equidistant from arms `OX` and `OY`!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.compass_construction(c, x, y, w, h, kind="bisector"),
                "h": 58,
                "cap": "Classical ruler-and-compass bisector construction: leave equal-radius construction arcs visible.",
            },
        },
    ],
    "worked_examples": [
        {
            "title": "Auxiliary Parallel Line ('M-Angle') Proof",
            "problem": "Between parallel rails `AB \u2225 CD`, ray `AE` makes `38\u00b0` with `AB` and ray `CE` makes `54\u00b0` with `CD`, meeting at interior point `E`. Prove `\u2220AEC = 92\u00b0`.",
            "steps": [
                ("Construct auxiliary line", "Draw `EF \u2225 AB` (hence `EF \u2225 CD`) through vertex `E`"),
                ("Alternate interior pairs", "`\u2220AEF = 38\u00b0` (`AB \u2225 EF`) and `\u2220CEF = 54\u00b0` (`EF \u2225 CD`)"),
                ("Add adjacent angles", "`\u2220AEC = 38\u00b0 + 54\u00b0 = 92\u00b0`"),
            ],
            "answer": "`\u2220AEC = 92\u00b0`",
            "check": "Generalises to `\u2220AEC = \u03b1 + \u03b2` for any interior bend \u2713.",
        },
        {
            "title": "Finding `n` From Interior Angle Ratio",
            "problem": "In a regular polygon, each interior angle is `8` times each exterior angle. Find the number of sides `n`.",
            "steps": [
                ("Use `\u03b8_i + \u03b8_e = 180\u00b0`", "`8\u03b8_e + \u03b8_e = 180\u00b0 \u21d2 9\u03b8_e = 180\u00b0 \u21d2 \u03b8_e = 20\u00b0`"),
                ("Divide `360\u00b0` by `\u03b8_e`", "`n = 360\u00b0 / 20\u00b0 = 18` sides (`18`-gon)"),
            ],
            "answer": "`n = 18` sides (interior `160\u00b0`, exterior `20\u00b0`)",
            "check": "`160\u00b0 = 8 \u00d7 20\u00b0` and `(18-2)\u00d7180/18 = 160\u00b0` \u2713.",
        },
        {
            "title": "Proving Why Regular Pentagons Leave a `36\u00b0` Gap",
            "problem": "Three regular pentagons are placed vertex-to-vertex on a flat floor. Prove they cannot tessellate without a gap, and find the exact angular gap.",
            "steps": [
                ("Find one pentagon interior angle", "`(5 - 2) \u00d7 180\u00b0 / 5 = 108\u00b0`"),
                ("Compare `3` vs `4` pentagons around `360\u00b0`", "`3 \u00d7 108\u00b0 = 324\u00b0 < 360\u00b0` (gap `= 360\u00b0 - 324\u00b0 = 36\u00b0`), while `4 \u00d7 108\u00b0 = 432\u00b0 > 360\u00b0` (overlaps!)"),
            ],
            "answer": "Cannot tessellate; `3` pentagons leave an exact `36\u00b0` wedge gap",
            "check": "Folding those `3` pentagons upward turns that `36\u00b0` gap into a 3D dodecahedron corner!",
        },
        {
            "title": "Forward & Back-Bearings",
            "problem": "(a) The bearing of `Q` from `P` is `047\u00b0`. Find the bearing of `P` from `Q`. (b) The bearing of `Y` from `X` is `293\u00b0`. Find the bearing of `X` from `Y`.",
            "steps": [
                ("Part (a) `< 180\u00b0 \u2192 + 180\u00b0`", "`047\u00b0 + 180\u00b0 = 227\u00b0`"),
                ("Part (b) `\u2265 180\u00b0 \u2192 - 180\u00b0`", "`293\u00b0 - 180\u00b0 = 113\u00b0`"),
            ],
            "answer": "`(a) 227\u00b0`, `(b) 113\u00b0`",
            "check": "Both remain valid three-figure bearings in `[000\u00b0, 360\u00b0)` \u2713.",
        },
        {
            "title": "Interior Angles of a Navigation Triangle From Bearings",
            "problem": "Ship `S` sails from `A` to `B` on bearing `062\u00b0`, then turns at `B` onto bearing `142\u00b0` toward `C`. Find interior angle `\u2220ABC`.",
            "steps": [
                ("Find back-bearing of `A` from `B`", "`062\u00b0 + 180\u00b0 = 242\u00b0` clockwise from North at `B`"),
                ("Angle between rays `BC` (`142\u00b0`) and `BA` (`242\u00b0`)", "`242\u00b0 - 142\u00b0 = 100\u00b0`"),
            ],
            "answer": "`\u2220ABC = 100\u00b0`",
            "check": "Co-interior `180\u00b0 - 62\u00b0 = 118\u00b0` West of North; `360\u00b0 - 118\u00b0 - 142\u00b0 = 100\u00b0` \u2713.",
        },
        {
            "title": "Algebraic Angles in an Irregular Hexagon",
            "problem": "A convex hexagon has interior angles `x\u00b0`, `(x+20)\u00b0`, `(x+30)\u00b0`, `2x\u00b0`, `(2x-10)\u00b0`, and `120\u00b0`. Find `x` and the largest angle.",
            "steps": [
                ("Hexagon interior sum", "`(6 - 2) \u00d7 180\u00b0 = 720\u00b0`"),
                ("Sum terms & solve", "`7x + 160 = 720 \u21d2 7x = 560 \u21d2 x = 80`"),
                ("Evaluate largest (`2x`)", "`2(80)\u00b0 = 160\u00b0`"),
            ],
            "answer": "`x = 80`; largest angle `= 160\u00b0`",
            "check": "`80 + 100 + 110 + 160 + 150 + 120 = 720\u00b0` \u2713.",
        },
        {
            "title": "Isosceles Triangle + Exterior Angle Reasoning",
            "problem": "In isosceles `\u25b3ABC` with `AB = AC`, side `BC` is extended to `D` so that exterior angle `\u2220ACD = 128\u00b0`. Find `\u2220BAC`.",
            "steps": [
                ("Supplementary straight line at `C`", "`\u2220ACB = 180\u00b0 - 128\u00b0 = 52\u00b0` (`and \u2220ABC = 52\u00b0` since `AB = AC`!)"),
                ("Exterior angle `= \u2220B + \u2220A`", "`\u2220BAC = 128\u00b0 - 52\u00b0 = 76\u00b0`"),
            ],
            "answer": "`\u2220BAC = 76\u00b0`",
            "check": "`76\u00b0 + 52\u00b0 + 52\u00b0 = 180\u00b0` \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Measuring Bearing From the Wrong Point ('Of A FROM B'!)", "work": "Measured bearing of `A` from `B` by placing North arrow at `A`.", "prompt": "Which preposition marks the origin of the ray?", "fix": "**FROM `B`** means stand at **`B`**, face North, and turn clockwise toward `A`!"},
        {"title": "Measuring Anticlockwise or From East/South", "work": "Reported `30\u00b0` West of North as bearing `030\u00b0`.", "prompt": "Turn **clockwise** all the way around from North!", "fix": "`360\u00b0 - 30\u00b0 = 330\u00b0`."},
        {"title": "Omitting Leading Zero (`65\u00b0` Instead of `065\u00b0`)", "work": "Wrote aviation bearing `65\u00b0`.", "prompt": "Why do air-traffic controllers require `3` digits?", "fix": "`065\u00b0` prevents radio static confusing `65\u00b0` with `165\u00b0` or `265\u00b0`."},
        {"title": "Adding `180\u00b0` When `\u03b8 > 180\u00b0` (`250 + 180 = 430\u00b0`!)", "work": "Back-bearing of `250\u00b0` is `430\u00b0`.", "prompt": "Bearings lie in `[000\u00b0, 360\u00b0)`!", "fix": "Subtract `180\u00b0`: `250\u00b0 - 180\u00b0 = 070\u00b0`."},
        {"title": "Writing 'Z-Angle' in a Criterion C Proof", "work": "`x = 52\u00b0` because Z-angle.", "prompt": "State the formal geometric theorem + parallel lines!", "fix": "*Alternate interior angles are equal (`PQ \u2225 RS`)*."},
        {"title": "Using `n \u00d7 180\u00b0` Instead of `(n - 2) \u00d7 180\u00b0`", "work": "Hexagon sum `= 6 \u00d7 180\u00b0 = 1080\u00b0`.", "prompt": "How many triangles partition a `6`-gon from one vertex?", "fix": "`6 - 2 = 4` triangles `\u21d2 720\u00b0`."},
        {"title": "Assuming Alternate Angles Equal Without Parallelism!", "work": "Equated alternate angles on two non-parallel lines.", "prompt": "Does a transversal across arbitrary lines create equal alternate angles?", "fix": "Only **if and only if** the lines are parallel!"},
        {"title": "Taking Interior Angle `180\u00b0 - (\u03b8_2 - \u03b8_1)` Blindly at a Turn", "work": "Subtracted bearings without drawing a North arrow at the turning vertex `B`.", "prompt": "What single habit prevents `99%` of bearing errors?", "fix": "**Always sketch a fresh vertical North arrow at EVERY point!**"},
    ],
    "challenge_spotlight": {
        "title": "Closed Three-Leg Yacht Regatta Course",
        "problem": "Yachts sail an **equilateral triangle** course `A \u2192 B \u2192 C \u2192 A` clockwise. Leg `A \u2192 B` is on bearing `035\u00b0`. Find the three-figure bearings of Leg `B \u2192 C` and Leg `C \u2192 A`.",
        "hint": "At each vertex of a clockwise equilateral triangle, the yacht turns clockwise through the **exterior** angle `180\u00b0 - 60\u00b0 = 120\u00b0`!",
        "solution_outline": "`B \u2192 C`: `035\u00b0 + 120\u00b0 = 155\u00b0`; `C \u2192 A`: `155\u00b0 + 120\u00b0 = 275\u00b0` (check next `+120\u00b0 = 395\u00b0 \u2261 035\u00b0` \u2713!).",
    },
    "applications_title": "Maritime & Aviation Bearings, Islamic Geometric Tessellations, Geodesy & Structural Trusses",
    "idu": ("Arts & Individuals & Societies", "Analysing semi-regular polygonal symmetries in historic Alhambra and North African zellij tilework."),
    "service": "Designing an orienteering compass trail in a local park for younger scouts and primary students.",
    "rubrics": default_rubrics(7, "Search-and-Rescue Bearing Triangulation & Courtyard Tessellation"),
    "summary": [
        "Cite formal reasons (*alternate interior*, *corresponding*, *co-interior*, *exterior angle of `\u25b3`*) and name the parallel pair.",
        "Regular `n`-gon: `\u03b8_e = 360\u00b0/n`, `\u03b8_i = 180\u00b0 - 360\u00b0/n`; vertex tessellation requires `\u03a3\u03b8_v = 360\u00b0`.",
        "Bearings: **from North**, **clockwise**, **3 digits** (`000\u00b0\u2013360\u00b0`), placed at the **FROM** station.",
        "Back-bearing of `A` from `B`: `\u03b8 + 180\u00b0` (if `\u03b8 < 180\u00b0`) or `\u03b8 - 180\u00b0` (if `\u03b8 \u2265 180\u00b0`).",
    ],
    "glossary": [
        ("Three-figure bearing", "Clockwise angle `000\u00b0\u2013360\u00b0` measured from North at the reference point."),
        ("Back-bearing", "Reverse bearing of `A` from `B`, differing from `B` from `A` by `180\u00b0`."),
        ("Tessellation", "Gap-free, overlap-free tiling of a plane where angles around every vertex sum to `360\u00b0`."),
        ("Semi-regular tessellation", "Edge-to-edge tiling using two or more regular polygon types in identical vertex cyclic order."),
        ("Auxiliary line", "Constructed line (often parallel to given lines) used to complete a deductive proof."),
    ],
    "reflections": [
        "Why does drawing a miniature North arrow at every station make bearing problems visual instead of guesswork?",
        "Why do local harbour charts treat North lines as parallel while trans-oceanic flights must account for Earth's curvature?",
        "How did exterior angles (`+120\u00b0`) solve the regatta triangle in one step?",
        "How do polygons whose side count `n \u2192 \u221e` lead directly to circles (`2\u03c0r` and `\u03c0r^2`) in Chapter 9?",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
