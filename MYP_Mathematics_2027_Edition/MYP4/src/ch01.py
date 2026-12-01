"""MYP Mathematics 4 — Chapter 01: Number Systems, Sets, Interval Notation and Venn Diagrams."""
import diagrams as D
from qgen_myp4 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 1,
    "branch": "Number",
    "unit_title": "Real Number Sets, Intervals & Venn Logic",
    "title": "Number Systems, Sets, Interval Notation and Venn Diagrams",
    "kicker": "NUMBER  \u00b7  STANDARD & [EXTENDED]  \u00b7  SETS, INTERVALS & VENN DIAGRAMS",
    "key_concept": "Form",
    "related_concepts": "Representation, Equivalence, Systems",
    "global_context": "Personal and cultural expression",
    "exploration": "critical literacy, languages and linguistic systems",
    "soi": "Interval, set-builder, and Venn representations give real-number systems an unambiguous symbolic form and De Morgan equivalence.",
    "factual": "How do real-number hierarchies, interval and set-builder notations, De Morgan's laws, and algebraic three-set Venn equations operate?",
    "conceptual": "Why do open and closed interval endpoints and complement laws preserve exact logical equivalence across continuous and discrete systems?",
    "debatable": "Does mastering formal symbolic set language sharpen critical literacy in everyday argument as much as in pure mathematics?",
    "concept_link": "Set-builder and interval **forms** unify continuous and discrete **systems**, using multiple **representations** to prove De Morgan **equivalence**.",
    "gc_link": "Within **Personal and cultural expression** (*critical literacy, languages and linguistic systems*), precise quantifiers and set boundaries prevent logical fallacies.",
    "criteria": "A, B, C, D",
    "atl_focus": "Communication (precise set-builder & interval notation) & Critical-thinking (3-set Venn deduction)",
    "intro": (
        "Welcome to the **MYP 4\u20135 Standard and `[EXTENDED]` pathway**! Before tackling surds, functions, "
        "inequalities, and conditional probability, every mathematician needs crystal-clear fluency in the "
        "**hierarchy of real numbers (`\u2115 \u2282 \u2124 \u2282 \u211a \u2282 \u211d` and irrationals `\u211a'`)**, "
        "**converting recurring decimals to exact fractions**, **set-builder and interval notation (`[a, b)`, `(-\u221e, c]`)**, "
        "**set operations & De Morgan's laws**, and **two- and three-set Venn diagram problem solving**."
    ),
    "objectives": [
        "Classify numbers across `\u2115, \u2124, \u211a, \u211a', \u211d` and prove algebraically that recurring decimals belong to `\u211a`.",
        "Translate fluently between **inequalities**, **set-builder notation `{x \u2208 \u211d \u2223 \u2026}`**, **interval notation `[a, b)`**, and **number-line rays/segments**.",
        "Evaluate **subsets (`\u2286, \u2282`)**, **complements (`A'`)**, **intersections (`A \u2229 B`)**, **unions (`A \u222a B`)**, and **De Morgan's identities**.",
        "Solve **two-set** and **three-set Venn diagram** cardinality and algebraic region problems (`n(A \u222a B) = n(A) + n(B) - n(A \u2229 B)`).",
    ],
    "prior": "MYP 3 Chapters 1 & 14 (Prime factorisation, integer/fraction fluency & introductory Venn diagrams)",
    "opener_art": lambda c, x, y, w, h: D.chapter_opener_split(
        c, x, y, w, h,
        lambda c2, x2, y2, w2, h2: D.venn3(c2, x2, y2, w2, h2, labels=("A", "B", "C"), regions={"A": 8, "B": 6, "C": 5, "AB": 3, "BC": 2, "AC": 4, "ABC": 2, "out": 5}),
        lambda c2, x2, y2, w2, h2: D.inequality_ray(c2, x2, y2, w2, h2, val=-1, op=">=", vmin=-5, vmax=5, label="x \u2208 [-1, \u221e)"),
        left_title="THREE-SET VENN PARTITION",
        right_title="INTERVAL CONTINUUM [-1, \u221e)",
    ),
    "warmup_diag": lambda c, x, y, w, h: D.venn2(c, x, y, w, h, label_a="A", label_b="B", only_a="11", both="7", only_b="9", outside="5"),
    "warmup_diag_h": 60,
    "explore": {
        "title": "Is `0.999999\u2026` Slightly Less Than `1`—Or **EXACTLY Equal to `1`**?!",
        "intro": "Every student remembers `1/3 = 0.333\u2026`. Multiply both sides by `3`—or use algebra (`x = 0.999\u2026`)!",
        "steps": [
            "Let `x = 0.9999\u2026`. Multiply by `10`: `10x = 9.9999\u2026`.",
            "Subtract `x` from `10x`: every infinite tail digit cancels cleanly (`9.999\u2026 - 0.999\u2026 = 9`), giving `9x = 9 \u21d2 x = 1`!",
            "Generalise: why MUST **every** repeating decimal (`like 0.272727\u2026`) simplify to a fraction `p/q \u2208 \u211a`, whereas `\u221a2` and `\u03c0` never repeat?",
        ],
        "conjecture": "A real decimal is **rational (`\u2208 \u211a`)** if and only if its decimal expansion **terminates or eventually repeats**; non-terminating, non-repeating decimals form the **irrationals (`\u211a'`)**!",
    },
    "sections": [
        {
            "num": "1.1",
            "title": "The Real Number Hierarchy (`\u2115, \u2124, \u211a, \u211a', \u211d`) & Recurring Decimals",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  REAL SYSTEM",
            "paragraphs": [
                "Every real number belongs to nested sets:\n"
                "\u2022 **Natural numbers `\u2115 = {0, 1, 2, 3, \u2026}`** (with positive integers `\u2124^+ = {1, 2, 3, \u2026}`).\n"
                "\u2022 **Integers `\u2124 = {\u2026, -2, -1, 0, 1, 2, \u2026}`**.\n"
                "\u2022 **Rational numbers `\u211a = {p/q \u2223 p, q \u2208 \u2124, q \u2260 0}`**: all integers, fractions, terminating decimals, and **recurring decimals**!\n"
                "\u2022 **Irrational numbers `\u211a'`**: non-square surds (`\u221a2, \u221a5, 1 + \u221a3`), `\u03c0`, `e`.\n"
                "\u2022 **Real numbers `\u211d = \u211a \u222a \u211a'`** (`with \u211a \u2229 \u211a' = \u2205`).\n"
                "**Converting recurring decimals to `p/q`:** if `k` digits repeat, multiply `x` by `10^k` so the repeating tails align, subtract `10^k x - x`, and simplify!",
            ],
            "key_terms": [
                ("Rational vs Irrational", "`\u211a` = ratios `p/q` (`terminating/recurring`); `\u211a'` = non-repeating decimals (`\u221a3, \u03c0`)."),
                ("Universal & Empty sets", "`U` contains all elements under consideration; `\u2205 = {}` contains `0` elements (`n(\u2205) = 0`)."),
            ],
        },
        {
            "num": "1.2",
            "title": "Set-Builder Notation, Interval Notation & Number-Line Representations",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  INTERVALS",
            "paragraphs": [
                "In MYP 4\u20135 Functions (Chapter 7) and Inequalities (Chapter 5), domains and ranges are written in **set-builder** (`{x \u2208 \u211d \u2223 -2 \u2264 x < 5}`) or **interval notation**:\n"
                "\u2022 **Square bracket `[` or `]`** = endpoint **included** (`\u2264` or `\u2265`, **filled dot `\u25cf`**).\n"
                "\u2022 **Round parenthesis `(` or `)`** = endpoint **excluded** (`<` or `>`, **open circle `\u25cb`**).\n"
                "\u2022 **`\u00b1\u221e` ALWAYS takes a round parenthesis**: `x \u2265 3 \u2194 [3, \u221e)`, `x < -1 \u2194 (-\u221e, -1)`, `\u211d = (-\u221e, \u221e)`.\n"
                "\u2022 **Disjoint intervals** join with union `\u222a`: `{x \u2208 \u211d \u2223 x \u2260 4} = (-\u221e, 4) \u222a (4, \u221e)`.",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.inequality_ray(c, x, y, w, h, val=2, op="<", vmin=-3, vmax=6, label="x \u2208 (-\u221e, 2)"),
                "h": 54,
                "cap": "Open circle at x = 2 marks strict exclusion x < 2, written (-\u221e, 2).",
            },
        },
        {
            "num": "1.3",
            "title": "Subsets, Complements, Union, Intersection & De Morgan's Laws",
            "Badge": "CRITERION A, B  \u2666  LOGIC  \u2666  SET ALGEBRA",
            "paragraphs": [
                "\u2022 **Element vs Subset:** `3 \u2208 {1, 3, 5}` (`element`), whereas `{1, 3} \u2286 {1, 3, 5}` (`subset`; a finite set of `m` elements has **`2^m` subsets**!).\n"
                "\u2022 **Operations inside `U`:** **Complement `A'`** (`in U, not in A`), **Intersection `A \u2229 B`** (`in BOTH A and B`), **Union `A \u222a B`** (`in A OR B or both`).\n"
                "\u2022 **Disjoint (Mutually Exclusive) Sets:** `A \u2229 B = \u2205` (`n(A \u2229 B) = 0`).\n"
                "\u2022 **De Morgan's Laws:** **`(A \u222a B)' = A' \u2229 B'`** (*neither `A` nor `B`*) and **`(A \u2229 B)' = A' \u222a B'`** (*not both*).",
            ],
        },
        {
            "num": "1.4",
            "title": "Two-Set Venn Diagrams & Algebraic Inclusion–Exclusion",
            "Badge": "CRITERION A, D  \u2666  MODELS  \u2666  CARDINALITY",
            "paragraphs": [
                "To avoid double-counting the overlap `A \u2229 B`, always fill a Venn diagram **from the innermost intersection outward** and apply **Inclusion–Exclusion**:\n"
                "**`n(A \u222a B) = n(A) + n(B) - n(A \u2229 B)`**   and   **`n(U) = n(A \u222a B) + n((A \u222a B)')`**.\n"
                "When the overlap is unknown, set **`n(A \u2229 B) = x`**, write `'A only' = n(A) - x` and `'B only' = n(B) - x`, and sum all `4` disjoint regions to `n(U)`!",
            ],
        },
        {
            "num": "1.5",
            "title": "Three-Set Venn Diagrams: Region Shading & Survey Deductions",
            "Badge": "CRITERION A, C, D  \u2666  SYSTEMS  \u2666  THREE SETS",
            "paragraphs": [
                "Three overlapping sets `A, B, C` inside `U` create **`8` mutually exclusive regions**. Master the Golden Rule:\n"
                "1. Place the triple overlap **`n(A \u2229 B \u2229 C)`** first.\n"
                "2. **Subtract `n(A \u2229 B \u2229 C)` from each pairwise overlap** `n(A \u2229 B)`, `n(B \u2229 C)`, `n(A \u2229 C)` to find the `3` 'exactly-two' petals (`A \u2229 B \u2229 C'`, etc.)!\n"
                "3. Subtract the `3` inner pieces inside each circle from `n(A), n(B), n(C)` to get `'A only'`, `'B only'`, `'C only'`.\n"
                "**Full Inclusion–Exclusion:** **`n(A \u222a B \u222a C) = n(A)+n(B)+n(C) - n(A\u2229B)-n(B\u2229C)-n(A\u2229C) + n(A\u2229B\u2229C)`**.",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.venn3(c, x, y, w, h, labels=("Drama", "Choir", "Band"), regions={"A": 9, "B": 7, "C": 6, "AB": 4, "BC": 3, "AC": 2, "ABC": 5, "out": 4}, u_total=40),
                "h": 88,
                "cap": "Three-set Venn partition (n(U) = 40): work strictly outward from the central triple overlap 5.",
            },
        },
    ],
    "worked_examples": [
        {
            "title": "Converting a Mixed Recurring Decimal `0.41\u03078\u0307` (`0.4181818\u2026`) to Lowest Terms",
            "problem": "Prove algebraically that `x = 0.4181818\u2026` (`'18'` repeating, `'4'` non-repeating) is rational by writing it as a simplified fraction.",
            "steps": [
                ("Shift past non-repeating `'4'` (`10x`) and one full `'18'` cycle (`1000x`)", "`10x = 4.181818\u2026` and `1000x = 418.181818\u2026`"),
                ("Subtract `1000x - 10x` to cancel the infinite `.1818\u2026` tail!", "`990x = 414 \u21d2 x = 414 / 990 = 23 / 55` (dividing by `18`)"),
            ],
            "answer": "`23 / 55`",
            "check": "`23 \u00f7 55 = 0.4181818\u2026` \u2713!",
        },
        {
            "title": "Classifying Real Numbers Across `\u2115, \u2124, \u211a, \u211a', \u211d`",
            "problem": "From the set `S = { -\u221a36,  0,  2.\u03077\u0307,  \u221a12,  \u03c0/2,  24/6 }`, list all elements belonging to `(a) \u2115`, `(b) \u2124`, `(c) \u211a`, and `(d) \u211a'`.",
            "steps": [
                ("Simplify disguised values FIRST!", "`-\u221a36 = -6`; `2.\u03077\u0307 = 25/9`; `\u221a12 = 2\u221a3`; `24/6 = 4`"),
                ("Sort into nested sets", "`\u2115`: `{0, 24/6}`; `\u2124`: `{-\u221a36, 0, 24/6}`; `\u211a`: `{-\u221a36, 0, 2.\u03077\u0307, 24/6}`; `\u211a'`: `{\u221a12, \u03c0/2}`"),
            ],
            "answer": "`(a) {0, 24/6}`, `(b) {-\u221a36, 0, 24/6}`, `(c) {-\u221a36, 0, 2.\u03077\u0307, 24/6}`, `(d) {\u221a12, \u03c0/2}`",
            "check": "`\u211a` and `\u211a'` partition all `6` real elements with zero overlap \u2713.",
        },
        {
            "title": "Translating Compound Sets Into Interval Notation",
            "problem": "Given `A = {x \u2208 \u211d \u2223 -3 \u2264 x < 4}` and `B = {x \u2208 \u211d \u2223 x > 1}`, express `(a) A \u2229 B`, `(b) A \u222a B`, and `(c) B'` in interval notation.",
            "steps": [
                ("Overlap `A \u2229 B` (`must satisfy BOTH -3 \u2264 x < 4 AND x > 1`)", "`1 < x < 4 \u2192 (1, 4)` (note `1` is excluded from `B` and `4` is excluded from `A`!)"),
                ("Union `A \u222a B` & Complement `B'`", "`A \u222a B = [-3, \u221e)`; Complement of `x > 1` is `x \u2264 1 \u2192 (-\u221e, 1]`!"),
            ],
            "answer": "`(a) (1, 4)`, `(b) [-3, \u221e)`, `(c) (-\u221e, 1]`",
            "check": "Notice how complementing strict `>` flips it to inclusive `\u2264` (`]` bracket)!",
        },
        {
            "title": "Set Operations & Verifying De Morgan's Law on Finite Sets",
            "problem": "Let `U = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}`, `P = {primes in U}`, and `E = {even integers in U}`. Find `(P \u222a E)'` and verify `(P \u222a E)' = P' \u2229 E'`.",
            "steps": [
                ("List `P` and `E` (`remember 1 is NOT prime, 2 IS prime!`)", "`P = {2, 3, 5, 7}`, `E = {2, 4, 6, 8, 10}` \u21d2 `P \u222a E = {2, 3, 4, 5, 6, 7, 8, 10}`"),
                ("Complement in `U` & De Morgan check", "`(P \u222a E)' = {1, 9}`; meanwhile `P' = {1,4,6,8,9,10}` and `E' = {1,3,5,7,9}` \u21d2 `P' \u2229 E' = {1, 9}` \u2713!"),
            ],
            "answer": "`(P \u222a E)' = P' \u2229 E' = {1, 9}`",
            "check": "Odd non-primes in `1..10` are indeed `{1, 9}`!",
        },
        {
            "title": "Algebraic Two-Set Venn Problem (`Let Overlap = x`)",
            "problem": "In a Year 4 cohort of `85` students, `52` study French (`F`), `44` study Spanish (`S`), and `13` study neither. Find `(a)` how many study **both** languages and `(b)` how many study **exactly one** language.",
            "steps": [
                ("Let `n(F \u2229 S) = x`; express `'F only' = 52 - x` and `'S only' = 44 - x`", "`(52 - x) + x + (44 - x) + 13 = 85 \u21d2 109 - x = 85 \u21d2 x = 24`"),
                ("Exactly one `= (52 - 24) + (44 - 24)`", "`28 + 20 = 48` students"),
            ],
            "answer": "`(a) 24` study both; `(b) 48` study exactly one",
            "check": "`28 + 24 + 20 + 13 = 85` \u2713.",
        },
        {
            "title": "Full Three-Set Venn Survey Deduction (`Outward From the Centre`)",
            "problem": "Of `60` athletes: `28` swim (`S`), `30` cycle (`C`), `26` run (`R`); `12` do `S \u2229 C`, `11` do `C \u2229 R`, `9` do `S \u2229 R`, and `5` do all three (`triathletes`). Find `(a)` how many do **none** of the three and `(b)` how many do **cycling only**.",
            "steps": [
                ("Subtract `5` from each pairwise overlap!", "`S \u2229 C only = 12 - 5 = 7`; `C \u2229 R only = 11 - 5 = 6`; `S \u2229 R only = 9 - 5 = 4`"),
                ("Find solo regions", "`S only = 28 - (7+5+4) = 12`; `C only = 30 - (7+5+6) = 12`; `R only = 26 - (4+5+6) = 11`"),
                ("Sum union & subtract from `60`", "`n(S \u222a C \u222a R) = 12+12+11 + 7+6+4 + 5 = 57 \u21d2 Neither = 60 - 57 = 3`"),
            ],
            "answer": "`(a) 3` do none; `(b) 12` do cycling only",
            "check": "Inclusion–Exclusion check: `28 + 30 + 26 - 12 - 11 - 9 + 5 = 57` \u2713!",
        },
        {
            "title": "Finding an Unknown Triple Overlap `x` in a `3`-Set Venn Diagram",
            "problem": "Every one of `50` music students plays Piano (`P, 26`), Guitar (`G, 25`), or Drums (`D, 22`). Given `n(P \u2229 G) = 10`, `n(G \u2229 D) = 9`, `n(P \u2229 D) = 8`, and `n((P \u222a G \u222a D)') = 0`, find `n(P \u2229 G \u2229 D)`.",
            "steps": [
                ("Apply `3`-set Inclusion–Exclusion with `n(P \u222a G \u222a D) = 50` and `x = n(P \u2229 G \u2229 D)`", "`50 = (26 + 25 + 22) - (10 + 9 + 8) + x`"),
                ("Solve for `x`", "`50 = 73 - 27 + x = 46 + x \u21d2 x = 4`"),
            ],
            "answer": "`n(P \u2229 G \u2229 D) = 4`",
            "check": "`26 + 25 + 22 - 27 + 4 = 50` \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Writing `[-2, \u221e]` With a Square Bracket on `\u221e`!", "work": "`x \u2265 -2 \u2192 [-2, \u221e]`.", "prompt": "Is `\u221e` a reachable real number?!", "fix": "`\u00b1\u221e` ALWAYS takes a round parenthesis: **`[-2, \u221e)`**!"},
        {"title": "Forgetting to Subtract `n(A \u2229 B \u2229 C)` From Pairwise Overlaps!", "work": "Put `12` directly into the `S \u2229 C` petal when `5` were already in `S \u2229 C \u2229 R`.", "prompt": "Those `5` triathletes are ALREADY inside `n(S \u2229 C) = 12`!", "fix": "Write **`12 - 5 = 7`** in `S \u2229 C \u2229 R'`."},
        {"title": "Calling `1` a Prime Number or Forgetting `2` Is an Even Prime!", "work": "Listed `P = {1, 3, 5, 7}`.", "prompt": "A prime has **exactly `2` distinct positive factors** (`1` has only one; `2` has `{1, 2}`)!", "fix": "Primes start `2, 3, 5, 7, 11, \u2026`."},
        {"title": "Complementing `x > 1` as `x < 1` (`Losing Boundary Point x = 1`!)", "work": "Complement of `(1, \u221e)` written as `(-\u221e, 1)`.", "prompt": "Where did `x = 1` go?! Since `1 \u2209 (1, \u221e)`, `1` MUST belong to the complement!", "fix": "Complement of `(1, \u221e)` is **`(-\u221e, 1]`**."},
        {"title": "Confusing `(A \u222a B)'` With `A' \u222a B'`!", "work": "Expanded `(A \u222a B)' = A' \u222a B'`.", "prompt": "Complementing flips `\u222a \u2194 \u2229` (De Morgan's Law)!", "fix": "**`(A \u222a B)' = A' \u2229 B'`**."},
        {"title": "Multiplying `0.41818\u2026` by `100` Instead of Comparing `1000x` and `10x`!", "work": "`100x - x = 41.818\u2026 - 0.418\u2026` (tails `.818\u2026` vs `.418\u2026` DO NOT match!).", "prompt": "Align the decimal point **immediately before** and **immediately after** the repeating block!", "fix": "Use `1000x - 10x = 414 \u21d2 414/990 = 23/55`."},
        {"title": "Confusing Element `\u2208` With Subset `\u2286` (`Writing 3 \u2286 {1, 3, 5}`)!", "work": "`3 \u2286 {1, 3, 5}`.", "prompt": "`3` is an **element**, whereas `{3}` is a **set**!", "fix": "Write `3 \u2208 {1, 3, 5}` and `{3} \u2286 {1, 3, 5}`."},
        {"title": "Claiming `n({\u2205}) = 0` or Writing `{0}` for the Empty Set!", "work": "Wrote `\u2205 = {0}`.", "prompt": "`{0}` contains ONE element (`the number 0`)!", "fix": "The empty set is `\u2205 = {}` with `n(\u2205) = 0`."},
    ],
    "challenge_spotlight": {
        "title": "Why Does a Set With `m` Elements Have Exactly `2^m` Subsets?!",
        "problem": "List all subsets of `A = {a, b, c}` (`including \u2205 and A itself!`) and prove why ANY finite set of `m` elements has **`2^m` subsets**!",
        "hint": "When building a subset, how many binary choices (`IN` vs `OUT`) do you make for each of the `m` elements?",
        "solution_outline": "Each of the `m` elements independently chooses `IN` or `OUT` (`2` choices), giving `2 \u00d7 2 \u00d7 \u2026 \u00d7 2 = 2^m` subsets (`for m=3: \u2205, {a},{b},{c}, {a,b},{a,c},{b,c}, {a,b,c} = 8 = 2^3`)!",
    },
    "applications_title": "Database SQL Joins (`INNER/OUTER`), Medical Cohort Screening, Digital Logic Gates & Domain Notation",
    "idu": ("Digital Design (Computer Science — Boolean Logic & SQL Queries)", "Mapping `A', A \u2229 B, A \u222a B` directly onto `NOT, AND, OR` gates and relational database `JOIN / UNION` queries."),
    "service": "Community Project: Using `3`-set Venn overlaps to audit how many households lack clean water, solar lighting, or internet access simultaneously (`Chapter 16`).",
    "rubrics": default_rubrics(1, "Three-Set Community Access Audit & Real Number Classification"),
    "summary": [
        "Real hierarchy: `\u2115 \u2282 \u2124 \u2282 \u211a \u2282 \u211d` with `\u211d = \u211a \u222a \u211a'` and `\u211a \u2229 \u211a' = \u2205`; recurring decimals always simplify to `p/q \u2208 \u211a`.",
        "Intervals: `[` or `]` = included (`\u2264, \u2265`); `(` or `)` = excluded (`<, >, \u00b1\u221e`).",
        "De Morgan's Laws: `(A \u222a B)' = A' \u2229 B'` and `(A \u2229 B)' = A' \u222a B'`; a set of size `m` has `2^m` subsets.",
        "Inclusion–Exclusion: `n(A \u222a B) = n(A)+n(B)-n(A\u2229B)`; in `3`-set Venns, fill `n(A\u2229B\u2229C)` FIRST and work outward.",
    ],
    "glossary": [
        ("Interval notation", "Compact representation `[a, b), (-\u221e, c]` of continuous subsets of `\u211d`."),
        ("Set-builder notation", "Rule-based specification `{x \u2208 \u211d \u2223 condition(x)}`."),
        ("Complement (`A'`)", "Set `{x \u2208 U \u2223 x \u2209 A}` of all universal-set elements outside `A`."),
        ("Inclusion–exclusion", "Counting principle subtracting pairwise overlaps and adding back triple overlaps."),
    ],
    "reflections": [
        "Conceptual: Why do `NOT / AND / OR` in Python (`not`, `and`, `or`) obey the exact same De Morgan laws as `A', \u2229, \u222a`?",
        "Debatable: Is `\u221e` a number, a set boundary symbol, or a process of unbounded growth?",
        "Look Ahead: Chapter 5 uses interval notation for compound inequalities, Chapter 7 for function domains, and Chapter 14 for Venn probability!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
