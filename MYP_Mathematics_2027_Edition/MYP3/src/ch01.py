"""MYP Mathematics 3 — Chapter 01: Sets, Real Numbers and Venn Diagrams."""
import diagrams as D
from qgen_myp3 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 1,
    "branch": "Number",
    "unit_title": "Set Language, Real Numbers & Venn Problem Solving",
    "title": "Sets, Real Numbers and Venn Diagrams",
    "kicker": "NUMBER  \u00b7  YEAR 3  \u00b7  SETS, REAL NUMBERS & VENN LOGIC",
    "key_concept": "Logic",
    "related_concepts": "Systems, Representation, Equivalence",
    "global_context": "Personal and cultural expression",
    "exploration": "critical literacy, languages and linguistic systems",
    "soi": "Formal set logic and Venn representations act as a precise symbolic language, classifying real-number systems and equivalent partitions without ambiguity.",
    "factual": "How do real-number subsets (`N, Z, Q, Q', R`), set operations, and two- or three-set Venn diagrams classify elements and counts?",
    "conceptual": "How does translating everyday words like 'and', 'or', and 'neither' into set symbols guarantee logical equivalence across three-set systems?",
    "debatable": "Is mathematical set notation the purest universal linguistic system humanity has ever created?",
    "concept_link": "Set operations bring deductive **logic** and visual Venn **representations** together, proving region **equivalence** across nested number **systems**.",
    "gc_link": "Within **Personal and cultural expression** (*critical literacy, languages and linguistic systems*), symbolic set grammar eliminates the ambiguity of everyday speech.",
    "criteria": "A, B, C, D",
    "atl_focus": "Communication (exact set symbols `\u2208, \u2286, \u2229, \u222a, A'`) & Critical-thinking (Venn deduction)",
    "intro": (
        "Year 3 bridges middle-years arithmetic to upper-MYP algebra, geometry, and probability! Chapter 1 opens by "
        "organising the entire **real number family (`\u2115 \u2282 \u2124 \u2282 \u211a \u2282 \u211d` and irrationals `\u211a'`)**, "
        "mastering **roster and set-builder notation**, evaluating **subsets (`\u2286`), complements (`A'`), "
        "intersections (`A \u2229 B`), and unions (`A \u222a B`)**, and solving **two-set and introductory three-set "
        "Venn diagram** survey problems."
    ),
    "objectives": [
        "Classify integers, terminating/recurring decimals, fractions, surds, and `\u03c0` across `\u2115, \u2124, \u211a, \u211a', \u211d`.",
        "Write sets in **roster form** and **set-builder form**, using `\u2208, \u2209, \u2286, \u2282, \u2205, U,` and cardinality `n(A)`.",
        "Perform **complement (`A'`)**, **intersection (`A \u2229 B`)**, and **union (`A \u222a B`)** operations and shade Venn regions.",
        "Solve **two-set** and **three-set Venn diagram** word problems using `n(A \u222a B) = n(A) + n(B) - n(A \u2229 B)` and algebraic unknowns.",
    ],
    "prior": "MYP 1 & MYP 2 (Factors, multiples, primes, fractions/decimals & two-set sorting)",
    "warmup_diag": lambda c, x, y, w, h: D.venn2(c, x, y, w, h, label_a="A", label_b="B", only_a="9", both="6", only_b="11", outside="4"),
    "warmup_diag_h": 60,
    "explore": {
        "title": "The Double-Counting Trap: How Can `18` Footballers + `15` Swimmers Fit Inside a Class of `25`?!",
        "intro": "In a Year 3 class of `25` students, `18` play Football (`F`), `15` swim (`S`), and `3` do neither.",
        "steps": [
            "Wait: `18 + 15 + 3 = 36`, which is **`11` more than `25`**! Where did those `11` 'extra' people come from?!",
            "Every student who does **both** `F \u2229 S` got counted **twice**—once in `18` and once again in `15`!",
            "Check: `F only = 18 - 11 = 7`, `Both = 11`, `S only = 15 - 11 = 4`, `Neither = 3` \u2192 `7 + 11 + 4 + 3 = 25`!",
        ],
        "conjecture": "**Inclusion–Exclusion Principle:** `n(A \u222a B) = n(A) + n(B) - n(A \u2229 B)` subtracts the overlap once so every element is counted **exactly once**!",
    },
    "sections": [
        {
            "num": "1.1",
            "title": "Classifying Real Numbers (`\u2115, \u2124, \u211a, \u211a', \u211d`) & Recurring Decimals",
            "Badge": "CRITERION A, C  \u2666  SYSTEMS  \u2666  NUMBER FAMILIES",
            "paragraphs": [
                "As mathematics grows, each new operation forces us to expand our number universe:\n"
                "\u2022 **Natural numbers `\u2115 = {0, 1, 2, 3, \u2026}`** (counting; `\u2124^+ = {1, 2, 3, \u2026}`).\n"
                "\u2022 **Integers `\u2124 = {\u2026, -2, -1, 0, 1, 2, \u2026}`** (closed under subtraction!).\n"
                "\u2022 **Rational numbers `\u211a = {p/q \u2223 p, q \u2208 \u2124, q \u2260 0}`**: all fractions, terminating decimals (`0.375 = 3/8`), and **recurring decimals** (`0.\u03074\u0307 = 4/9`, `0.\u03072\u03077\u0307 = 27/99 = 3/11`).\n"
                "\u2022 **Irrational numbers `\u211a'`**: decimals that **never terminate and never repeat**, such as `\u221a2, \u221a5` (studied deeply in Chapter 3!) and `\u03c0`.\n"
                "\u2022 **Real numbers `\u211d = \u211a \u222a \u211a'`**.",
            ],
            "key_terms": [
                ("Rational number (`\u2208 \u211a`)", "Any number expressible as `p/q` with integers `p, q` (`q \u2260 0`)."),
                ("Cardinality `n(A)`", "Number of distinct elements inside a finite set `A`."),
            ],
        },
        {
            "num": "1.2",
            "title": "Set Notation, Subsets (`\u2286`), Empty Set (`\u2205`) & Universal Set (`U`)",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  SET GRAMMAR",
            "paragraphs": [
                "A **set** is an unordered collection of **distinct** objects (`{2, 4, 4, 6}` is simply `{2, 4, 6}`, so `n = 3`!):\n"
                "\u2022 **Element of:** `5 \u2208 {1, 3, 5, 7}`, `4 \u2209 {1, 3, 5, 7}`.\n"
                "\u2022 **Subset (`A \u2286 B`):** every element of `A` is also in `B` (`\u2205 \u2286 B` for every set `B`!). Proper subset **`A \u2282 B`** means `A \u2286 B` and `A \u2260 B`.\n"
                "\u2022 **Set-builder notation:** `{x \u2208 \u2124 \u2223 -2 \u2264 x < 3}` reads *'the set of all integers `x` such that `-2 \u2264 x < 3`'*, which equals `{-2, -1, 0, 1, 2}`.",
            ],
        },
        {
            "num": "1.3",
            "title": "Complement (`A'`), Intersection (`A \u2229 B`), Union (`A \u222a B`) & Disjoint Sets",
            "Badge": "CRITERION A, B  \u2666  EQUIVALENCE  \u2666  OPERATIONS",
            "paragraphs": [
                "Inside a universal set `U`:\n"
                "\u2022 **Complement `A'`**: elements in `U` **not** in `A` (`n(A') = n(U) - n(A)`).\n"
                "\u2022 **Intersection `A \u2229 B`**: elements in **`A` AND `B`** (`shared overlap`). If `A \u2229 B = \u2205`, `A` and `B` are **disjoint (mutually exclusive)**.\n"
                "\u2022 **Union `A \u222a B`**: elements in **`A` OR `B` (or both)**.\n"
                "\u2022 **De Morgan's Visual Truth:** the region outside both circles `(A \u222a B)'` is identical to `A' \u2229 B'`!",
            ],
        },
        {
            "num": "1.4",
            "title": "Two-Set & Introductory Three-Set Venn Problem Solving",
            "Badge": "CRITERION A, D  \u2666  MODELS  \u2666  SURVEY LOGIC",
            "paragraphs": [
                "Always populate Venn diagrams **from the innermost overlap outward**! When `n(A \u2229 B)` is unknown, call it **`x`**, write `A only = n(A) - x` and `B only = n(B) - x`, and solve:\n"
                "**`(n(A) - x) + x + (n(B) - x) + n((A \u222a B)') = n(U)`**.\n"
                "In **three-set Venn diagrams** (`deepened in Chapter 14 for conditional probability!`), place the central **`n(A \u2229 B \u2229 C)`** first and subtract it from each pairwise overlap before finding solo regions!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.venn3(c, x, y, w, h, labels=("Coding", "Robotics", "Chess"), counts=("7", "5", "6", "3", "2", "4", "3", "5")),
                "h": 72,
                "cap": "Three-set club Venn diagram (n(U) = 35): start from the central triple overlap 3.",
            },
        },
    ],
    "worked_examples": [
        {
            "title": "Sorting Numbers Across `\u2115, \u2124, \u211a, \u211a'`",
            "problem": "Sort `{-4,  0,  3/5,  \u221a9,  \u221a7,  0.\u03076\u0307}` into `(a) \u2115`, `(b) \u2124`, `(c) \u211a`, and `(d) \u211a'`.",
            "steps": [
                ("Simplify `\u221a9 = 3` and `0.\u03076\u0307 = 2/3`", "`\u2115 = {0, \u221a9}`; `\u2124 = {-4, 0, \u221a9}`"),
                ("Separate rationals vs irrationals", "`\u211a = {-4, 0, 3/5, \u221a9, 0.\u03076\u0307}`; `\u211a' = {\u221a7}`"),
            ],
            "answer": "`\u2115: {0, \u221a9}`; `\u2124: {-4, 0, \u221a9}`; `\u211a: {-4, 0, 3/5, \u221a9, 0.\u03076\u0307}`; `\u211a': {\u221a7}`",
            "check": "Never judge `\u221a9` by its radical sign—simplify `\u221a9 = 3` first!",
        },
        {
            "title": "Converting Recurring Decimal `0.363636\u2026` to a Fraction",
            "problem": "Express `x = 0.363636\u2026` as a simplified fraction `p/q`.",
            "steps": [
                ("Two repeating digits \u2192 multiply by `10^2 = 100`", "`100x = 36.3636\u2026`"),
                ("Subtract `x` and simplify by `HCF = 9`", "`99x = 36 \u21d2 x = 36/99 = 4/11`"),
            ],
            "answer": "`4/11`",
            "check": "`4 \u00f7 11 = 0.363636\u2026` \u2713!",
        },
        {
            "title": "Translating Set-Builder Form & Performing Set Operations",
            "problem": "Let `U = {x \u2208 \u2124 \u2223 1 \u2264 x \u2264 12}`, `A = {factors of 12}`, and `B = {even numbers in U}`. Find `(a) A \u2229 B`, `(b) A \u222a B`, and `(c) n((A \u222a B)')`.",
            "steps": [
                ("List `A` and `B`", "`A = {1, 2, 3, 4, 6, 12}`, `B = {2, 4, 6, 8, 10, 12}`"),
                ("Intersect, unite & count complement", "`A \u2229 B = {2, 4, 6, 12}`; `A \u222a B = {1, 2, 3, 4, 6, 8, 10, 12}` (`8` elements) `\u21d2 n((A \u222a B)') = 12 - 8 = 4` (`{5, 7, 9, 11}`)"),
            ],
            "answer": "`(a) {2, 4, 6, 12}`, `(b) {1, 2, 3, 4, 6, 8, 10, 12}`, `(c) 4`",
            "check": "`n(A)+n(B)-n(A\u2229B) = 6 + 6 - 4 = 8` \u2713!",
        },
        {
            "title": "Algebraic Two-Set Venn Survey (`Finding Unknown Overlap x`)",
            "problem": "Of `50` households in a neighbourhood, `34` compost food waste (`C`), `27` harvest rainwater (`R`), and `6` do neither. Find how many do **both** and how many do **composting only**.",
            "steps": [
                ("Let `n(C \u2229 R) = x`", "`(34 - x) + x + (27 - x) + 6 = 50 \u21d2 67 - x = 50 \u21d2 x = 17`"),
                ("Composting only `= 34 - 17`", "`17` households"),
            ],
            "answer": "Both `= 17`; Composting only `= 17`",
            "check": "`17 + 17 + 10 + 6 = 50` \u2713!",
        },
        {
            "title": "Three-Set Venn Deduction From the Centre Outward",
            "problem": "In `U` (`45` students): `n(M)=22, n(P)=20, n(C)=19`, `n(M\u2229P)=8, n(P\u2229C)=7, n(M\u2229C)=6`, and `n(M\u2229P\u2229C)=3`. Find `(a)` Maths only and `(b)` none of the three.",
            "steps": [
                ("Subtract `3` from pairwise overlaps", "`M\u2229P only = 5`, `P\u2229C only = 4`, `M\u2229C only = 3`"),
                ("Solo regions & outside", "`M only = 22 - (5+3+3) = 11`; `P only = 20 - (5+3+4) = 8`; `C only = 19 - (3+3+4) = 9`; `Union = 11+8+9+5+4+3+3 = 43 \u21d2 Neither = 45 - 43 = 2`"),
            ],
            "answer": "`(a) 11`, `(b) 2`",
            "check": "`22 + 20 + 19 - 8 - 7 - 6 + 3 = 43` \u2713!",
        },
        {
            "title": "Counting Subsets of a Finite Set",
            "problem": "List all subsets of `T = {x, y}` and state how many subsets a `5`-topping pizza menu offers.",
            "steps": [
                ("List all `2^2 = 4` subsets of `{x, y}`", "`\u2205, {x}, {y}, {x, y}`"),
                ("Apply `2^m` for `m = 5`", "`2^5 = 32` distinct topping combinations (from plain `\u2205` to all `5`!)"),
            ],
            "answer": "`\u2205, {x}, {y}, {x, y}`; `32` combinations",
            "check": "Each topping has `2` choices (`Yes` / `No`) \u2713.",
        },
    ],
    "mispractices": [
        {"title": "Listing Duplicate Elements in a Set `{2, 3, 3, 5} \u21d2 n = 4`!", "work": "Counted repeated `3` twice.", "prompt": "Sets contain **distinct** elements only!", "fix": "`{2, 3, 5}` has `n = 3`."},
        {"title": "Classifying `\u221a16` as Irrational Because of the `\u221a` Symbol!", "work": "Put `\u221a16` in `\u211a'`.", "prompt": "Simplify `\u221a16 = 4` first!", "fix": "Perfect-square roots `\u221a16 = 4 \u2208 \u2115 \u2282 \u211a`."},
        {"title": "Adding `n(A) + n(B)` Without Subtracting `n(A \u2229 B)`!", "work": "`n(A \u222a B) = 34 + 27 = 61` inside a group of `50`!", "prompt": "Can a subset of `U` be larger than `n(U)`?!", "fix": "Subtract `n(A \u2229 B)` via Inclusion–Exclusion."},
        {"title": "Forgetting to Subtract `n(A \u2229 B \u2229 C)` From Pairwise Petals!", "work": "Wrote `8` instead of `8 - 3 = 5` in `M \u2229 P \u2229 C'`.", "prompt": "`n(M \u2229 P) = 8` ALREADY includes the `3` in the centre!", "fix": "Always fill the centre `3` first and subtract."},
        {"title": "Writing `\u2205 = {0}`!", "work": "Said `{0}` is empty.", "prompt": "`0` is a valid number—so `{0}` has `1` element!", "fix": "Empty set is `\u2205 = {}` (`n(\u2205) = 0`)."},
        {"title": "Confusing `\u2208` (`Element`) With `\u2286` (`Subset`)!", "work": "Wrote `{2} \u2208 {1, 2, 3}` or `2 \u2286 {1, 2, 3}`.", "prompt": "Elements use `\u2208`; sets of elements use `\u2286`!", "fix": "`2 \u2208 {1, 2, 3}` and `{2} \u2286 {1, 2, 3}`."},
        {"title": "Calling `0.333\u2026` Irrational Because It Goes On Forever!", "work": "'Infinite decimals are irrational'.", "prompt": "`0.333\u2026 = 1/3` **repeats**!", "fix": "Only **non-terminating AND non-repeating** decimals are irrational."},
        {"title": "Forgetting the Outside Region `(A \u222a B)'` When Summing to `n(U)`!", "work": "Solved `(34 - x) + x + (27 - x) = 50` ignoring the `6` doing neither.", "prompt": "Every member of `U` must be accounted for!", "fix": "Include `+ 6` before equating to `50`."},
    ],
    "challenge_spotlight": {
        "title": "Hilbert's Grand Hotel Preview: Can an Infinite Set Equal Same Size as Its Own Proper Subset?!",
        "problem": "Match every natural number `n \u2208 {1, 2, 3, 4, \u2026}` one-to-one with its double `2n \u2208 {2, 4, 6, 8, \u2026}`! Even though `{2, 4, 6, \u2026}` throws away HALF the positive integers, is any even number left unpaired?!",
        "hint": "Pair `1 \u2194 2`, `2 \u2194 4`, `3 \u2194 6`, \u2026, `k \u2194 2k`!",
        "solution_outline": "Every positive integer `k` pairs uniquely with `2k` (**Georg Cantor's bijection**)—defining what makes an **infinite set** fundamentally different from every finite set!",
    },
    "applications_title": "Search-Engine Boolean Filters (`AND / OR / NOT`), Medical Allergy Screening & Community Needs Audits",
    "idu": ("Digital Design (Search Algorithms & Databases)", "Using Boolean `AND (\u2229)`, `OR (\u222a)`, and `NOT (')` filters to query library and medical records."),
    "service": "Community Project: Using Venn overlaps (`Chapter 15`) to identify students interested in multiple service-action teams.",
    "rubrics": default_rubrics(1, "Neighbourhood Sustainability Venn Audit & Real Number Classification"),
    "summary": [
        "`\u2115 \u2282 \u2124 \u2282 \u211a \u2282 \u211d` and `\u211d = \u211a \u222a \u211a'`; terminating and recurring decimals belong to `\u211a`.",
        "`x \u2208 A` (element), `A \u2286 B` (subset), `A'` (complement), `A \u2229 B` (both), `A \u222a B` (either or both).",
        "Inclusion–Exclusion: `n(A \u222a B) = n(A) + n(B) - n(A \u2229 B)`.",
        "Always fill `2`-set and `3`-set Venn diagrams **from the innermost overlap outward**.",
    ],
    "glossary": [
        ("Universal set (`U`)", "Set containing all objects under consideration in a given context."),
        ("Disjoint sets", "Two sets with empty intersection `A \u2229 B = \u2205`."),
        ("Irrational number (`\u2208 \u211a'`)", "Real number that cannot be written as `p/q` (`non-terminating, non-repeating decimal`)."),
        ("Proper subset (`A \u2282 B`)", "Subset `A \u2286 B` with `A \u2260 B`."),
    ],
    "reflections": [
        "Conceptual: Why does the decimal expansion of `p / q` ALWAYS have to terminate or repeat within at most `q - 1` steps of long division?",
        "Debatable: Were negative and irrational numbers *discovered* in nature or *invented* by mathematicians?",
        "Look Ahead: Chapter 3 explores exact irrational surds, and Chapter 14 turns `3`-set Venns into conditional probabilities!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
