"""MYP Mathematics 2 — Chapter 02: Ratios, Proportions and Scale Drawings."""
import diagrams as D
from qgen_myp2 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 2,
    "branch": "Number",
    "unit_title": "Scaling Our Built & Natural Worlds",
    "title": "Ratios, Proportions and Scale Drawings",
    "kicker": "NUMBER  \u00b7  MULTI-PART RATIOS, PROPORTIONS & 1:n SCALES",
    "key_concept": "Relationships",
    "related_concepts": "Equivalence, Quantity, Space",
    "global_context": "Orientation in space and time",
    "exploration": "natural and human landscapes and resources",
    "soi": "Equivalent proportional relationships link map quantities to real spatial distances, letting planners design human landscapes accurately.",
    "factual": "How do part-to-part and part-to-whole ratios, unitary proportions, and `1 : n` scale drawings convert lengths and areas?",
    "conceptual": "Why does scaling linear dimensions by `1 : n` multiply spatial area quantities by `n^2` rather than `n`?",
    "debatable": "Can any flat two-dimensional scale map represent curved planetary landscapes without distorting spatial relationships?",
    "concept_link": "Scale ratios maintain proportional **relationships** and **equivalence** between blueprint **quantities** and full-size **space**.",
    "gc_link": "Exploring **Orientation in space and time** (*natural and human landscapes and resources*), architectural plans and park maps guide sustainable land use.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (transfer across linear & area scales) & Communication (scale notation)",
    "intro": (
        "Building directly on MYP 1 Chapter 6's two-part ratios, Chapter 2 extends proportional "
        "reasoning to three-part and chained ratios (`A : B` combined with `B : C`), algebraic proportions "
        "`a/b = c/d`, and `1 : n` topographic maps and architectural blueprints\u2014including the crucial "
        "discovery that scaling lengths by `n` scales areas by `n^2` and volumes by `n^3`."
    ),
    "objectives": [
        "Simplify three-part ratios with fractional/decimal or mixed-unit quantities and combine linked ratios `A : B` and `B : C`.",
        "Divide totals or differences proportionally and solve proportion equations `a/b = c/d`.",
        "Convert effortlessly between map/blueprint distances and real ground lengths using dimensionless scales `1 : n`.",
        "Calculate real ground areas from scaled plans using the area scale factor `n^2`.",
    ],
    "prior": "MYP 1 Chapter 6 (Simplest integer ratios, unitary method & metric conversions)",
    "warmup_diag": lambda c, x, y, w, h: D.bar_model(c, x, y, w, h, parts=(("2p", 2), ("3p", 3), ("5p", 5)), total_lbl="10 parts"),
    "warmup_diag_h": 58,
    "explore": {
        "title": "Doubling the Side vs Quadrupling the Tiles!",
        "intro": "Sketch a `1 cm \u00d7 1 cm` square and enlarge its sides by linear factors `k = 2, 3, 4` on centimetre grid paper.",
        "steps": [
            "Count how many `1 cm^2` grid squares fit inside the `2 cm \u00d7 2 cm`, `3 cm \u00d7 3 cm`, and `4 cm \u00d7 4 cm` squares.",
            "On a `1 : 500` school blueprint (`1 cm = 5 m`), calculate the real area represented by `1 cm^2` on paper (`5 m \u00d7 5 m = 25 m^2`, NOT `5 m^2`!).",
            "State a general rule linking linear scale `1 : n` to area scale `1 : ?` and 3D model volume scale `1 : ?`.",
        ],
        "conjecture": "When every linear dimension scales by `n`, every 2D area scales by `n^2` (`1 : n^2`) and every 3D volume scales by `n^3` (`1 : n^3`).",
    },
    "sections": [
        {
            "num": "2.1",
            "title": "Three-Part Ratios & Combining Chained Ratios (`A : B` and `B : C`)",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  REPRESENTATION",
            "paragraphs": [
                "A three-part ratio `a : b : c` is in simplest integer form when `a, b, c` are positive integers sharing `HCF(a, b, c) = 1`. When two separate ratios share a middle variable\u2014say `A : B = 3 : 4` and `B : C = 6 : 5`\u2014we cannot stitch them directly because `B` has `4` parts in the first and `6` parts in the second.",
                "Instead, match the shared term `B` to `LCM(4, 6) = 12`: multiply `3 : 4` by `3` (`9 : 12`) and `6 : 5` by `2` (`12 : 10`), revealing `A : B : C = 9 : 12 : 10`!",
            ],
            "why_title": "Why Matching `B` to `LCM(b_1, b_2)` Preserves Both Ratios",
            "why_body": "Scaling `A : B` by `k_1` leaves `A/B` unchanged, and scaling `B : C` by `k_2` leaves `B/C` unchanged. Once `B` represents the exact same unit-part count in both, a single common unit part measures `A`, `B`, and `C` simultaneously!",
            "key_terms": [
                ("Chained ratio", "Two ratios `A : B` and `B : C` linked through a common middle quantity `B`."),
                ("Unit part", "The value of `1` share in a proportional division."),
            ],
        },
        {
            "num": "2.2",
            "title": "Proportional Division From Totals, Differences & Partial Shares",
            "Badge": "CRITERION A, D  \u2666  QUANTITY  \u2666  PROPORTION",
            "paragraphs": [
                "Not every ratio problem hands you the grand total! Often you know **one person's share** or the **difference between two shares**. Always ask: *How many ratio parts correspond to the known number?*",
                "In `A : B : C = 2 : 5 : 8`, if `C` receives `$42` more than `A`, those `$42` correspond to `8 - 2 = 6` parts, so `1` part `= $7` and the total is `(2+5+8) \u00d7 $7 = $105`.",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.bar_model(c, x, y, w, h, parts=(("A (2p)", 2), ("B (5p)", 5), ("C (8p)", 8)), total_lbl="C - A = 6 parts = $42"),
                "h": 62,
                "cap": "Bar model showing how differences between shares isolate the exact value of 1 ratio part.",
            },
        },
        {
            "num": "2.3",
            "title": "Algebraic Proportions (`a/b = c/d`) & Cross-Multiplication",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  EQUIVALENCE",
            "paragraphs": [
                "A **proportion** states that two ratios are equal: `a : b = c : d`, or equivalently `a/b = c/d` (`b, d \u2260 0`). Multiplying both sides by the common denominator `bd` clears fractions in one clean step to give `ad = bc`.",
                "Even when an unknown appears inside a binomial\u2014such as `(x + 3)/4 = (2x - 1)/5`\u2014multiplying both sides by `20` produces `5(x + 3) = 4(2x - 1)`.",
            ],
            "why_title": "Cross-Multiplication Is Just Balance Multiplication by `bd`!",
            "why_body": "Never treat 'cross-multiplying' as an unexplained trick: multiplying both sides of `a/b = c/d` by `bd` gives `(a/b)(bd) = (c/d)(bd)`, which cancels to `ad = bc`!",
        },
        {
            "num": "2.4",
            "title": "Map Scales (`1 : n`), Blueprints & Area Scaling (`1 : n^2`)",
            "Badge": "CRITERION A, D  \u2666  SPACE  \u2666  SCALE",
            "paragraphs": [
                "A dimensionless ratio scale `1 : n` means **`1` unit on the map equals `n` of the exact same units on the ground**: on a `1 : 25,000` map, `1 cm` on paper equals `25,000 cm = 250 m = 0.25 km` in reality.",
                "Crucially, if `1 cm` represents `k m` linearly, then a `1 cm \u00d7 1 cm` square on the plan represents `k m \u00d7 k m = k^2 m^2`! Always square the linear factor when converting areas.",
            ],
            "key_terms": [
                ("Representative fraction (`1 : n`)", "Unit-free map scale where `1` unit drawn represents `n` identical units in reality."),
                ("Area scale factor (`n^2`)", "Ratio of real area to plan area when linear dimensions scale by `n`."),
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Combining Chained Ratios `A : B` and `B : C`",
            "problem": "Given `A : B = 2 : 5` and `B : C = 3 : 4`, find `A : B : C` in simplest integer form.",
            "steps": [
                ("Find LCM for shared term B", "`LCM(5, 3) = 15`"),
                ("Scale both ratios", "`A : B = (2\u00d73) : (5\u00d73) = 6 : 15` and `B : C = (3\u00d75) : (4\u00d75) = 15 : 20`"),
                ("Combine & check HCF", "`6 : 15 : 20` (`HCF = 1`, simplest form)"),
            ],
            "answer": "`A : B : C = 6 : 15 : 20`",
            "check": "`6/15 = 2/5` and `15/20 = 3/4` \u2713.",
        },
        {
            "title": "Finding Totals From a Share Difference",
            "problem": "Concrete mixes cement, sand, and gravel in ratio `1 : 3 : 5`. A builder uses `120 kg` more gravel than sand. Find the total concrete mass.",
            "steps": [
                ("Identify parts difference", "Gravel `\u2212` Sand `= 5 - 3 = 2` parts"),
                ("Value of 1 part", "`2` parts `= 120 kg \u21d2 1` part `= 60 kg`"),
                ("Multiply by total parts", "Total `= (1 + 3 + 5) \u00d7 60 = 9 \u00d7 60 = 540 kg`"),
            ],
            "answer": "`540 kg` (`60 kg` cement, `180 kg` sand, `300 kg` gravel)",
            "check": "`300 - 180 = 120 kg` and `60:180:300 = 1:3:5` \u2713.",
        },
        {
            "title": "Solving an Algebraic Proportion",
            "problem": "Solve `(x + 2) / 6 = (x - 1) / 4` for `x`.",
            "steps": [
                ("Multiply both sides by `LCM(6,4) = 12`", "`2(x + 2) = 3(x - 1)`"),
                ("Expand & isolate `x`", "`2x + 4 = 3x - 3 \u21d2 x = 7`"),
            ],
            "answer": "`x = 7`",
            "check": "`LHS = 9/6 = 1.5`, `RHS = 6/4 = 1.5` \u2713.",
        },
        {
            "title": "Converting Ground Distance & Map Scale `1 : n`",
            "problem": "On a `1 : 50,000` hiking map, two mountain huts are `7.4 cm` apart. Find the straight-line ground distance in `km`.",
            "steps": [
                ("Interpret `1 cm` in `km`", "`1 cm \u2194 50,000 cm = 500 m = 0.5 km`"),
                ("Scale by `7.4`", "`7.4 \u00d7 0.5 km = 3.7 km`"),
            ],
            "answer": "`3.7 km` (`3,700 m`)",
            "check": "`7.4 cm \u00d7 50,000 = 370,000 cm = 3.7 km` \u2713.",
        },
        {
            "title": "Expressing a Scale in Unit Form `1 : n`",
            "problem": "An `18 m` whale is drawn `12 cm` long in a marine textbook. Express the illustration scale as `1 : n`.",
            "steps": [
                ("Convert to identical units (`cm`)", "`12 cm : 1,800 cm`"),
                ("Divide both sides by `12`", "`1 : (1,800 \u00f7 12) = 1 : 150`"),
            ],
            "answer": "`1 : 150`",
            "check": "`12 cm \u00d7 150 = 1,800 cm = 18 m` \u2713.",
        },
        {
            "title": "Real Ground Area From a Scaled Plan",
            "problem": "A wetland reserve covers `14 cm^2` on a `1 : 20,000` map. Calculate its real ground area in `km^2`.",
            "steps": [
                ("Find linear `1 cm` equivalent", "`1 cm \u2194 20,000 cm = 200 m = 0.2 km`"),
                ("Square for `1 cm^2` area", "`1 cm^2 \u2194 (0.2 km)^2 = 0.04 km^2`"),
                ("Multiply by `14`", "`14 \u00d7 0.04 = 0.56 km^2` (`560,000 m^2`)"),
            ],
            "answer": "`0.56 km^2` (`56 hectares`)",
            "check": "Using `0.2` linearly (`14 \u00d7 0.2 = 2.8`) would be off by a factor of `5`!",
        },
    ],
    "mispractices": [
        {"title": "Stitching Unmatched Ratios (`2:3` & `4:5 \u2192 2:3:5`)", "work": "`A:B = 2:3` and `B:C = 4:5 \u21d2 A:B:C = 2 : 3 : 5`.", "prompt": "Find the flaw and combine properly.", "fix": "Match `B` to `LCM(3,4) = 12`: `8 : 12 : 15`."},
        {"title": "Forgetting to Convert Units Before `1 : n`", "work": "`4 cm` represents `2 km`, so scale is `1 : 0.5`.", "prompt": "Why is `1 : n` unit-free?", "fix": "`4 cm : 200,000 cm = 1 : 50,000`."},
        {"title": "Using Linear Scale `k` Instead of `k^2` for Area", "work": "Scale `1 cm : 10 m`, plan area `6 cm^2 \u21d2 6 \u00d7 10 = 60 m^2`.", "prompt": "What is the area of a `1 cm \u00d7 1 cm` square in reality?", "fix": "`1 cm^2 \u2194 10 m \u00d7 10 m = 100 m^2 \u21d2 600 m^2`."},
        {"title": "Dividing Difference by Total Parts", "work": "`A:B = 7:3`, difference `= $40 \u21d2 1` part `= 40 \u00f7 10 = $4`.", "prompt": "How many parts separate `A` and `B`?", "fix": "`7 - 3 = 4` parts `= $40 \u21d2 1` part `= $10` (total `$100`)."},
        {"title": "Multiplying вместо Dividing When Going Ground \u2192 Map", "work": "Real `600 m` at `1:10,000` (`1 cm = 100 m`) `\u21d2 600 \u00d7 100 = 60,000 cm` on map!", "prompt": "Should a pocket map be smaller or larger than reality?", "fix": "Divide by scale: `600 m \u00f7 100 m/cm = 6 cm`."},
        {"title": "Adding Constants to Both Sides of a Ratio", "work": "`3 : 5 = (3 + 4) : (5 + 4) = 7 : 9`.", "prompt": "Verify `3/5` vs `7/9`.", "fix": "Ratios preserve equivalence under **multiplication/division**, never addition (`3/5 = 0.6 \u2260 0.778`)."},
        {"title": "Incomplete Binomial Brackets in Cross-Multiplication", "work": "`(x + 4)/3 = 5/2 \u21d2 2x + 4 = 15`.", "prompt": "Which term missed `* 2`?", "fix": "`2(x + 4) = 15 \u21d2 2x + 8 = 15 \u21d2 x = 3.5`."},
        {"title": "Confusing `1 : 5,000` vs `1 : 50,000` Detail Level", "work": "`1 : 50,000` is 'larger scale' and more detailed than `1 : 5,000` because `50,000 > 5,000`.", "prompt": "Compare the fractions `1/5,000` and `1/50,000`.", "fix": "`1/5,000 > 1/50,000`, so `1 : 5,000` is the **larger-scale** (more zoomed-in) map!"},
    ],
    "challenge_spotlight": {
        "title": "Mixture Replacement Puzzle",
        "problem": "Jar X holds syrup and water in ratio `3 : 2` (`25 L` total). How many litres of pure water must be added to change the ratio to `3 : 4`?",
        "hint": "Notice the volume of pure syrup stays completely invariant while water increases!",
        "solution_outline": "Initially syrup `= (3/5)\u00d725 = 15 L`, water `= 10 L`. For `15 L` to represent `3` parts in `3 : 4`, `1` part `= 5 L`, so new water `= 4 \u00d7 5 = 20 L \u21d2` add **`10 L`** of water.",
    },
    "applications_title": "Cartography, Civil Engineering, Medical Dilutions & Architectural Modelling",
    "idu": ("Individuals & Societies (Cartography) & Design", "Designing a `1 : 250` scale relief model of a local watershed with accurate linear paths and `k^2` flood-retention basin areas."),
    "service": "Creating an accessible `1 : 200` tactile and colour-coded campus evacuation map for new students and visitors.",
    "rubrics": default_rubrics(1, "Scale Blueprint & Proportional Allocation"),
    "summary": [
        "Match shared variables via `LCM` to combine `A : B` and `B : C` into `A : B : C`.",
        "Always link the **known quantity** (total, single share, or difference) to its matching number of ratio parts.",
        "Proportion equivalence: `a/b = c/d \u21d4 ad = bc` (`b, d \u2260 0`).",
        "Under dimensionless scale `1 : n`, lengths scale by `n`, **areas scale by `n^2`**, and **volumes scale by `n^3`**.",
    ],
    "glossary": [
        ("Proportion", "An equation stating that two ratios are equivalent (`a/b = c/d`)."),
        ("Representative fraction (`1 : n`)", "Dimensionless map scale where `1` unit drawn equals `n` identical units on the ground."),
        ("Chained ratio", "Linked pair of ratios `A : B` and `B : C` combined via a common value of `B`."),
        ("Linear scale factor (`n`)", "Multiplier linking corresponding lengths between a scale drawing and reality."),
        ("Area scale factor (`n^2`)", "Square of the linear scale factor, linking plan areas to real areas."),
        ("Volume scale factor (`n^3`)", "Cube of the linear scale factor, linking 3D model volumes to real volumes."),
    ],
    "reflections": [
        "Why does squaring the linear scale factor (`n^2`) surprise people when estimating paint, turf, or flood area from a blueprint?",
        "Where did drawing a bar model clarify a share-difference problem faster than guessing equations?",
        "How do cartographers choose between `1 : 2,500` street plans and `1 : 1,000,000` aviation charts?",
        "How will linear scaling connect to rates and direct proportion `y = kx` in Chapter 3?",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
