"""MYP Mathematics 1 — Chapter 12: Sets, Logical Classification and Two-Set Venn Diagrams."""
import diagrams as D
from qgen_myp1 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 12,
    "branch": "Statistics and Probability",
    "unit_title": "Set Language, Subsets, Carroll Grids & Two-Set Venn Surveys",
    "title": "Sets, Logical Classification and Two-Set Venn Diagrams",
    "kicker": "STATISTICS & PROBABILITY  \u00b7  YEAR 1  \u00b7  SETS & VENN LOGIC",
    "key_concept": "Logic",
    "related_concepts": "Systems, Representation, Equivalence",
    "global_context": "Identities and relationships",
    "exploration": "competition and cooperation; teams, affiliation and leadership",
    "soi": "Logical set systems and Venn representations classify overlapping team affiliations cleanly while preserving total count equivalence.",
    "factual": "How do set symbols (`∈, ⊂, ∪, ∩, A'`) and two-set Venn or Carroll diagrams organise elements and survey counts?",
    "conceptual": "Why must the intersection count be subtracted when uniting two overlapping sets to keep the system's total equivalent?",
    "debatable": "Can crisp yes-or-no set systems ever represent complex human identities and group affiliations fairly?",
    "concept_link": "Set notation applies **logic** to classification **systems**, where Venn and Carroll **representations** maintain exact cardinality **equivalence**.",
    "gc_link": "Linked to **Identities and relationships** (*competition and cooperation; teams, affiliation and leadership*), Venn surveys map how students share clubs, languages, and teams.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (inside-out Venn deduction) & Communication (precise symbolic set notation)",
    "intro": (
        "Mathematics, computer databases, and biological taxonomy all begin by grouping objects into well-defined **sets**. "
        "Giving **Sets & Venn Diagrams** their own dedicated MYP 1 chapter builds rock-solid fluency with **set roster "
        "notation (`\u2208, \u2209, \u2205, U, n(A)`)**, **subsets (`\u2286, \u2282`), equal and disjoint sets**, **complements "
        "(`A'`), intersections (`A \u2229 B`), and unions (`A \u222a B`)**, **Carroll two-attribute tables**, and **two-set "
        "Venn survey problem solving**—directly preparing Chapter 13 Data Management and Chapter 14 Probability!"
    ),
    "objectives": [
        "Write finite sets in roster form `{ }`, determine **membership (`\u2208, \u2209`)** and **cardinality `n(A)`**, and identify the **empty set `\u2205`** and **universal set `U`**.",
        "Distinguish **subsets (`A \u2286 B`)**, **proper subsets (`A \u2282 B`)**, **equal sets**, and **disjoint sets (`A \u2229 B = \u2205`)**.",
        "Evaluate **complements (`A'`)**, **intersections (`A \u2229 B`)**, and **unions (`A \u222a B`)**, and translate between **Carroll diagrams** and **two-set Venn diagrams**.",
        "Solve community survey problems using the **inside-out Venn method** and **`n(A \u222a B) = n(A) + n(B) - n(A \u2229 B)`**.",
    ],
    "prior": "MYP 1 Chapters 1, 4 & 8 (Number properties, primes/factors/multiples & one-step linear equations)",
    "warmup_diag": lambda c, x, y, w, h: D.venn2(c, x, y, w, h, label_a="A", label_b="B", only_a="8", both="10", only_b="4", outside="3", u_label="U (25)"),
    "warmup_diag_h": 58,
    "explore": {
        "title": "How Can `18` French Speakers and `14` Spanish Speakers Fit in a `25`-Student Room?!",
        "intro": "In a `25`-student homeroom, `18` speak French (`F`), `14` speak Spanish (`S`), and `3` speak neither. Adding `18 + 14 + 3 = 35` exceeds `25` by `10`!",
        "steps": [
            "Students speaking at least one language: `n(F \u222a S) = 25 - 3 = 22`.",
            "Why did `18 + 14 = 32` overshoot `22` by `10`? Because the **`10` bilingual students** in `F \u2229 S` were counted **twice**!",
            "Fill the central lens **`10` FIRST**, then subtract: French only `= 18 - 10 = 8`, Spanish only `= 14 - 10 = 4` (`8 + 10 + 4 + 3 = 25` \u2713)!",
        ],
        "conjecture": "**Inclusion–Exclusion Principle:** **`n(A \u222a B) = n(A) + n(B) - n(A \u2229 B)`**!",
    },
    "sections": [
        {
            "num": "12.1",
            "title": "Sets, Elements (`\u2208, \u2209`), Cardinality `n(A)` & the Empty Set `\u2205`",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  SET NOTATION",
            "paragraphs": [
                "A **set** lists distinct **elements** inside curly braces `{ }`—order does not matter and duplicates are written only **once** (`letters of 'BANANA' = {B, A, N}`, so **`n = 3`**, NOT `6`!). Write `x \u2208 A` (*belongs to*) and `x \u2209 A` (*does not belong to*). The **empty set `\u2205`** (`or { }`) has **`n(\u2205) = 0`** (`note: {0} is NOT empty—it has n({0}) = 1`!).",
            ],
        },
        {
            "num": "12.2",
            "title": "Universal Set `U`, Subsets (`\u2286, \u2282`), Complements (`A'`) & Disjoint Sets",
            "Badge": "CRITERION A, B, C  \u2666  LOGIC  \u2666  SUBSETS & COMPLEMENTS",
            "paragraphs": [
                "Inside a **universal set `U`**:\n"
                "\u2022 **Complement `A'`:** all elements of `U` **not** in `A`, so **`n(A') = n(U) - n(A)`**.\n"
                "\u2022 **Subset `A \u2286 B`:** every element of `A` is also in `B` (`if A \u2260 B, write proper subset A \u2282 B`). A finite set of `k` elements has **`2^k` subsets** (including `\u2205` and itself!).\n"
                "\u2022 **Disjoint Sets:** share zero elements (`A \u2229 B = \u2205`, drawn as non-overlapping circles!).",
            ],
        },
        {
            "num": "12.3",
            "title": "Intersection (`A \u2229 B`), Union (`A \u222a B`) & Carroll Diagrams",
            "Badge": "CRITERION A, C  \u2666  SYSTEMS  \u2666  BOOLEAN LOGIC",
            "paragraphs": [
                "\u2022 **Intersection `A \u2229 B` (`AND`):** elements in **both** `A` and `B`.\n"
                "\u2022 **Union `A \u222a B` (`inclusive OR`):** elements in `A`, **or** `B`, **or both**!\n"
                "Lewis Carroll's `2 \u00d7 2` **Carroll diagram** (`rows: A / A'`; `columns: B / B'`) displays the exact same **four mutually exclusive regions** (`A \u2229 B`, `A \u2229 B'`, `A' \u2229 B`, `A' \u2229 B'`) as a two-circle Venn diagram!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.venn2(c, x, y, w, h, label_a="Primes", label_b="Odds", only_a="2", both="3, 5, 7", only_b="1, 9", outside="4, 6, 8, 10", u_label="U={1..10}"),
                "h": 58,
                "cap": "Classifying U = {1..10} into four disjoint regions across A = {primes} and B = {odds}.",
            },
        },
        {
            "num": "12.4",
            "title": "Solving Two-Set Venn Surveys (Inside-Out & Algebraic `x`)",
            "Badge": "CRITERION A, D  \u2666  LOGIC  \u2666  INCLUSION\u2013EXCLUSION",
            "paragraphs": [
                "**Golden Venn Rule:** ALWAYS place the overlap **`x = n(A \u2229 B)` in the centre lens FIRST**, write the crescents as **`n(A) - x`** (*A only*) and **`n(B) - x`** (*B only*), add `neither`, and set their sum equal to `n(U)`!",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Distinct Roster Elements & Cardinality Trap",
            "problem": "Write the set `M` of distinct letters in `'MATHEMATICS'` and state `n(M)`.",
            "steps": [
                ("Remove repeated `M, A, T`", "`M = {M, A, T, H, E, I, C, S}`"),
                ("Count distinct elements", "`n(M) = 8` (`not 11!`)"),
            ],
            "answer": "`{M, A, T, H, E, I, C, S}`, `n(M) = 8`",
            "check": "`3` duplicate letters (`M, A, T`) omitted \u2713.",
        },
        {
            "title": "Set Operations in `U = {1, 2, \u2026, 12}`",
            "problem": "Let `U = {1..12}`, `A = {factors of 12}`, and `B = {even numbers in U}`. Find `A \u2229 B`, `A \u222a B`, and `(A \u222a B)'`.",
            "steps": [
                ("List `A` and `B`", "`A = {1, 2, 3, 4, 6, 12}`, `B = {2, 4, 6, 8, 10, 12}`"),
                ("Intersect, unite & complement", "`A \u2229 B = {2, 4, 6, 12}`; `A \u222a B = {1, 2, 3, 4, 6, 8, 10, 12}`; `(A \u222a B)' = {5, 7, 9, 11}`"),
            ],
            "answer": "`A \u2229 B = {2, 4, 6, 12}`, `(A \u222a B)' = {5, 7, 9, 11}`",
            "check": "`n(A \u222a B) + n((A \u222a B)') = 8 + 4 = 12 = n(U)` \u2713!",
        },
        {
            "title": "Listing All Subsets of a `3`-Element Set",
            "problem": "List all subsets of `S = {r, g, b}` and verify `2^3 = 8`.",
            "steps": [
                ("Group by size `0, 1, 2, 3`", "Size `0`: `\u2205`; Size `1`: `{r},{g},{b}`; Size `2`: `{r,g},{r,b},{g,b}`; Size `3`: `{r,g,b}`"),
                ("Count total", "`1 + 3 + 3 + 1 = 8 = 2^3` subsets (`7` proper subsets)"),
            ],
            "answer": "`8` subsets",
            "check": "Every RGB pixel LED (`on/off`) gives `2 \u00d7 2 \u00d7 2 = 8` colour combinations \u2713!",
        },
        {
            "title": "Translating a Carroll Diagram Into Set Cardinalities",
            "problem": "Among `40` bicycles, `26` have lights (`L`), `19` have bells (`B`), and `8` have neither. Complete the four region counts.",
            "steps": [
                ("Union `n(L \u222a B) = 40 - 8 = 32`", "`n(L \u2229 B) = 26 + 19 - 32 = 13`"),
                ("Crescent counts", "Lights only `= 26 - 13 = 13`; Bells only `= 19 - 13 = 6`"),
            ],
            "answer": "Both `13`, Lights only `13`, Bells only `6`, Neither `8`",
            "check": "`13 + 13 + 6 + 8 = 40` \u2713!",
        },
        {
            "title": "Algebraic Venn Equation With Unknown Overlap `x`",
            "problem": "Of `60` MYP 1 students, `38` take Drama (`D`), `29` take Art (`A`), and `7` take neither. Find `x = n(D \u2229 A)` and **Drama only**.",
            "steps": [
                ("Sum `4` disjoint regions to `60`", "`(38 - x) + x + (29 - x) + 7 = 60 \u21d2 74 - x = 60`"),
                ("Solve for `x` & `38 - x`", "`x = 14`; Drama only `= 38 - 14 = 24`"),
            ],
            "answer": "`n(D \u2229 A) = 14`; Drama only `= 24`",
            "check": "`24 + 14 + 15 + 7 = 60` \u2713.",
        },
        {
            "title": "Subset Case When `B \u2282 A` (`Multiples of 6` Inside `Multiples of 3`)",
            "problem": "In `U = {1..30}`, let `A = {multiples of 3}` and `B = {multiples of 6}`. Explain the relationship between `A` and `B`, and state `n(A \u2229 B)` and `n(A \u222a B)`.",
            "steps": [
                ("Every multiple of `6` is a multiple of `3`!", "`B \u2282 A` (`concentric circle B inside A`), with `n(A) = 10` and `n(B) = 5`"),
                ("Evaluate intersection & union", "`A \u2229 B = B` (`n = 5`); `A \u222a B = A` (`n = 10`)"),
            ],
            "answer": "`B \u2282 A`; `n(A \u2229 B) = 5`, `n(A \u222a B) = 10`",
            "check": "`10 + 5 - 5 = 10` \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Putting Full `n(A) = 38` Into the `'A Only'` Crescent Without Subtracting Overlap!", "work": "Placed `38`, `14`, and `29` inside Venn regions.", "prompt": "Circle `A` ALREADY includes the overlap `14`!", "fix": "Subtract overlap first: `A only = 38 - 14 = 24`."},
        {"title": "Counting Repeated Letters in Set Cardinality (`n({B,A,N,A,N,A}) = 6`)!", "work": "Counted duplicates inside `{ }`.", "prompt": "Sets record **distinct** elements only!", "fix": "`{B, A, N}` has `n = 3`."},
        {"title": "Thinking `{0}` or `{\u2205}` Is the Empty Set!", "work": "Wrote `n({0}) = 0`.", "prompt": "`{0}` is a box containing the number `0`!", "fix": "Empty set is `\u2205` or `{ }`; `n({0}) = 1`."},
        {"title": "Confusing `\u2208` (`element of`) With `\u2286` (`subset of`)!", "work": "Wrote `3 \u2286 {1, 3, 5}`.", "prompt": "`3` is an element; `{3}` is a subset!", "fix": "`3 \u2208 {1, 3, 5}` and `{3} \u2286 {1, 3, 5}`."},
        {"title": "Swapping `\u2229` (`AND`) and `\u222a` (`OR`)!", "work": "Took `A \u2229 B` to mean everything in both circles.", "prompt": "`\u222a` looks like a **cup** that holds **all** elements together!", "fix": "`\u2229` = shared lens (**AND**); `\u222a` = combined union (**OR**)."},
        {"title": "Treating Mathematical `'OR'` as Exclusive (`excluding both`)!", "work": "Left `A \u2229 B` out of `A \u222a B`.", "prompt": "In mathematics, `A` or `B` ALWAYS includes **both** unless stated *'either\u2026or\u2026but not both'*!", "fix": "`A \u222a B` contains `A`-only, `B`-only, AND `A \u2229 B`."},
        {"title": "Forgetting the Outside Region `(A \u222a B)'` Inside Universal Box `U`!", "work": "Set `n(A \u222a B) = n(U)` when `7` students took neither.", "prompt": "Elements in `'neither'` still belong to `U`!", "fix": "`n(A \u222a B) = n(U) - n((A \u222a B)')`."},
        {"title": "Including `1` in `{primes}`!", "work": "Listed `A = {1, 2, 3, 5, 7}`.", "prompt": "A prime has **exactly `2`** distinct factors (`1` has only `1` factor)!", "fix": "Smallest prime is **`2`** (the only even prime!)."},
    ],
    "challenge_spotlight": {
        "title": "Search-Engine Boolean Queries: `AND`, `OR`, and `NOT`!",
        "problem": "A library database of `500` books has `120` tagged `'Solar'` (`S`), `95` tagged `'Wind'` (`W`), and `40` tagged **both**. How many results appear for: (a) `Solar AND Wind`; (b) `Solar OR Wind`; (c) `Solar NOT Wind`; (d) `NOT (Solar OR Wind)`?",
        "hint": "Map `AND \u2192 \u2229`, `OR \u2192 \u222a`, `Solar NOT Wind \u2192 S \u2229 W'`!",
        "solution_outline": "(a) `40`; (b) `120 + 95 - 40 = 175`; (c) `120 - 40 = 80`; (d) `500 - 175 = 325`!",
    },
    "applications_title": "Search-Engine Boolean Filters, Biological Taxonomy, Allergy Screening & Multilingual Club Timetabling",
    "idu": ("Digital Design & Sciences (Biology)", "Boolean database queries (`AND, OR, NOT`) and classifying organisms by shared vs exclusive traits."),
    "service": "Running an after-school club overlap Venn survey so student council schedules zero clashing club times.",
    "rubrics": default_rubrics(12, "After-School Club Clash-Free Venn Timetable Audit"),
    "summary": [
        "`x \u2208 A` (element), `A \u2286 B` (subset, `2^k` total subsets), `n(\u2205) = 0`, `n(A') = n(U) - n(A)`.",
        "`A \u2229 B` = both (`AND`); `A \u222a B` = at least one (`OR`); `n(A \u222a B) = n(A) + n(B) - n(A \u2229 B)`.",
        "Always fill two-set Venn diagrams **inside-out** starting from `n(A \u2229 B)`.",
    ],
    "glossary": [
        ("Cardinality `n(A)`", "Number of distinct elements in finite set `A`."),
        ("Empty set `\u2205`", "Unique set with zero elements (`n(\u2205) = 0`)."),
        ("Disjoint sets", "Sets with no common elements (`A \u2229 B = \u2205`)."),
        ("Complement `A'`", "Elements of universal set `U` that do not belong to `A`."),
    ],
    "reflections": [
        "Conceptual: Why do a `2 \u00d7 2` Carroll table and a `2`-circle Venn diagram always contain the exact same `4` numbers?",
        "Debatable: Can complex human identities ever be captured cleanly inside crisp yes/no set boundaries?",
        "Look Ahead: Chapter 13 visualises community survey counts with pictograms, bar/pie charts, line graphs, and averages!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
