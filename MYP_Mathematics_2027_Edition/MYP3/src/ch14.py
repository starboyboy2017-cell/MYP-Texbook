"""MYP Mathematics 3 — Chapter 14: Conditional Probability, Dependent Tree Diagrams and Three-Set Venn Diagrams."""
import diagrams as D
from qgen_myp3 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 14,
    "branch": "Statistics and Probability",
    "unit_title": "Updating Belief When Evidence Arrives",
    "title": "Sample Spaces, Two-Way Tables, Conditional Probability, Tree Diagrams and Venn Diagrams",
    "kicker": "PROBABILITY  \u00b7  CONDITIONAL P(A|B), DEPENDENT TREES & 3-SET VENNS",
    "key_concept": "Logic",
    "related_concepts": "Systems, Validity, Models",
    "global_context": "Identities and relationships",
    "exploration": "moral reasoning and ethical judgment",
    "soi": "Conditional probability logic updates multi-stage models when new evidence arrives, supporting valid and ethical judgment in complex systems.",
    "factual": "How do two-way contingency tables, three-set Venn diagrams, dependent tree diagrams, and expected counts `E = np` evaluate conditional events?",
    "conceptual": "Why does conditioning on observed event `B` restrict the sample space and change branch probabilities in dependent systems without replacement?",
    "debatable": "Is it ethically defensible for medical or legal institutions to make high-stakes judgments from probabilistic models alone?",
    "concept_link": "Conditional **logic** refines probability **models** across dependent **systems**, testing the **validity** of claims once evidence restricts the sample space.",
    "gc_link": "Linked to **Identities and relationships** (*moral reasoning and ethical judgment*), screening tests, audit fairness, and risk communication demand sound conditional reasoning.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (restricting denominators to the given condition `B`!) & Communication (`3`-set Venn filling)",
    "intro": (
        "Culminating *MYP Mathematics 3* and bridging directly to the MYP 4–5 Standard/Extended pathways, "
        "Chapter 14 formalises **conditional probability `P(A \u2223 B) = P(A \u2229 B) / P(B)`**, solves **dependent "
        "without-replacement tree diagrams** (including algebraic probability equations!), and masters **three-set "
        "Venn diagrams** (`8` disjoint regions, always filling the innermost triple intersection `A \u2229 B \u2229 C` outward!)."
    ),
    "objectives": [
        "Populate and analyse **three-set Venn diagrams** from inside out (`n(A\u2229B\u2229C)` first) and apply three-set inclusion–exclusion.",
        "Calculate **conditional probabilities** `P(A \u2223 B) = n(A \u2229 B)/n(B) = P(A \u2229 B)/P(B)` from Venns, two-way tables, and formulas.",
        "Test formal statistical **independence** via `P(A \u2223 B) = P(A)` \u21d4 `P(A \u2229 B) = P(A)P(B)`.",
        "Solve **dependent (without-replacement) tree diagrams**, including reverse conditional `'given second outcome'` problems.",
    ],
    "prior": "MYP 1 Chapter 12 (2-set Venns) and MYP 2 Chapter 13 (Independent tree diagrams)",
    "warmup_diag": lambda c, x, y, w, h: D.venn3(c, x, y, w, h, labels=("A", "B", "C"), counts=("6", "5", "7", "3", "4", "2", "3", "5")),
    "warmup_diag_h": 70,
    "explore": {
        "title": "Why Fill a Three-Set Venn Diagram From the Very Centre Outward?",
        "intro": "In a survey of `50` students: `n(A)=24, n(B)=22, n(C)=20, n(A\u2229B)=10, n(B\u2229C)=9, n(A\u2229C)=8`, and **`n(A\u2229B\u2229C) = 4`**.",
        "steps": [
            "Write `4` in the central overlap `A \u2229 B \u2229 C` FIRST! Why would writing `10` in the `A \u2229 B` petal double-count those `4` students?",
            "Subtract `4` from each pairwise lens: `A\u2229B only = 10 - 4 = 6`, `B\u2229C only = 5`, `A\u2229C only = 4`.",
            "Now subtract the `3` overlapping pieces inside `A` from `24`: `A only = 24 - (6 + 4 + 4) = 10`! Complete `B only`, `C only`, and `outside` (`50 - 43 = 7`).",
        ],
        "conjecture": "Filling `A \u2229 B \u2229 C` outward (`centre \u2192 3 lenses \u2192 3 crescents \u2192 outside`) partitions `U` into `8` mutually exclusive regions with zero double-counting!",
    },
    "sections": [
        {
            "num": "14.1",
            "title": "Three-Set Venn Diagrams (`8` Regions) & Algebraic Unknowns",
            "Badge": "CRITERION A, C  \u2666  SYSTEMS  \u2666  INCLUSION–EXCLUSION",
            "paragraphs": [
                "Three sets `A, B, C` inside `U` partition `U` into `2^3 = 8` disjoint regions. Even when the central count is unknown, label the centre **`x`**, express every petal and crescent in terms of `x`, and equate the sum of all `8` regions to `n(U)`!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.venn3(c, x, y, w, h, labels=("Drama", "Music", "Art"), counts=("8", "7", "9", "4", "3", "2", "5", "6")),
                "h": 72,
                "cap": "Three-set Venn diagram partitioning n(U) = 44 into 8 mutually exclusive regions.",
            },
        },
        {
            "num": "14.2",
            "title": "Conditional Probability (`P(A \u2223 B) = P(A \u2229 B) / P(B)`)",
            "Badge": "CRITERION A, C  \u2666  LOGIC  \u2666  CONDITIONING",
            "paragraphs": [
                "Read the vertical bar `A \u2223 B` as **'`A` given that `B` has occurred'**. Knowing `B` occurred throws away everything outside `B`: `B` becomes our **new restricted sample space**, and only the part of `A` lying **inside `B`** (`A \u2229 B`) can succeed:\n"
                "**`P(A \u2223 B) = n(A \u2229 B) / n(B) = P(A \u2229 B) / P(B)`** (`P(B) > 0`).",
                "Cross-multiplying yields the **General Multiplication Law**: **`P(A \u2229 B) = P(A) \u00d7 P(B \u2223 A)`**—valid for *all* events, independent or dependent!",
            ],
            "key_terms": [
                ("Conditional probability `P(A \u2223 B)`", "Probability of `A` within the restricted sample space where `B` is known to hold."),
                ("Dependent events", "Events where `P(B \u2223 A) \u2260 P(B)` (occurrence of `A` alters `P(B)`)."),
            ],
        },
        {
            "num": "14.3",
            "title": "Dependent Tree Diagrams (`Without Replacement`) & Reverse Conditioning",
            "Badge": "CRITERION A, B  \u2666  SYSTEMS  \u2666  BAYES PREVIEW",
            "paragraphs": [
                "In a **without-replacement** tree, every Stage-2 branch is already a conditional probability `P(B_2 \u2223 A_1)`! Even better, trees answer **reverse-time questions** (*'Given the 2nd sweet was Red, find the probability the 1st was Blue'*): simply compute `P(B_1 \u2229 R_2) / P(R_2)` where `P(R_2) = P(R_1 \u2229 R_2) + P(B_1 \u2229 R_2)`!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.tree_diagram(c, x, y, w, h, s1=(("R", "4/7"), ("B", "3/7")), s2_top=(("R", "3/6"), ("B", "3/6")), s2_bot=(("R", "4/6"), ("B", "2/6"))),
                "h": 72,
                "cap": "Dependent tree diagram without replacement: Stage-2 denominators drop from 7 to 6.",
            },
        },
        {
            "num": "14.4",
            "title": "Testing Statistical Independence & Algebraic Probability",
            "Badge": "CRITERION A, D  \u2666  VALIDITY  \u2666  ALGEBRA",
            "paragraphs": [
                "Never guess independence by 'vibes': test the exact mathematical equation **`P(A \u2229 B) \u225f P(A) \u00d7 P(B)`** (or **`P(A \u2223 B) \u225f P(A)`**). If they match, `A` and `B` are independent; if they differ by even `0.001`, they are dependent!",
            ],
        },
        {
            "num": "14.5",
            "title": "Two-Way Contingency Tables, Sample-Space Grids & Expected Frequency",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  TABLES & EXPECTATION",
            "paragraphs": [
                "A **two-way contingency table** cross-tabulates two categorical attributes (`Row A/A'` by `Column B/B'`) with row, column, and grand totals `N`:\n"
                "\u2022 **Joint probability:** `P(A \u2229 B) = cell(A, B) / N`.\n"
                "\u2022 **Conditional probability:** `P(A \u2223 B) = cell(A, B) / total(B)` (`divide by the column total of B, NOT N`!).\n"
                "\u2022 **Expected Frequency:** in `n` independent trials of an event with probability `p`, **`Expected count = n \u00d7 p`**.",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Solving an Unknown Triple Overlap `x` in a 3-Set Venn",
            "problem": "`40` athletes all play Football (`22`), Basketball (`20`), or Track (`18`). `9` play `F & B`, `8` play `B & T`, `7` play `F & T`, and `0` play none. Find `x = n(F \u2229 B \u2229 T)`.",
            "steps": [
                ("Apply 3-set inclusion–exclusion", "`40 = 22 + 20 + 18 - (9 + 8 + 7) + x = 60 - 24 + x = 36 + x`"),
                ("Solve for `x`", "`x = 40 - 36 = 4` athletes play all three sports!"),
            ],
            "answer": "`n(F \u2229 B \u2229 T) = 4`",
            "check": "Petals `5, 4, 3`; onlys `10, 7, 7`: `4 + 12 + 24 = 40` \u2713!",
        },
        {
            "title": "Conditional Probability From Venn Regions (`P(A \u2223 B)` vs `P(B \u2223 A)`!)",
            "problem": "Using the `40` athletes above (`n(F)=22, n(B)=20, n(F\u2229B)=9`), find `(a) P(F \u2223 B)` and `(b) P(B \u2223 F)`.",
            "steps": [
                ("Part (a) restrict denominator to `n(B) = 20`", "`P(F \u2223 B) = 9 / 20 = 0.45`"),
                ("Part (b) restrict denominator to `n(F) = 22`", "`P(B \u2223 F) = 9 / 22 \u2248 0.409` (`notice P(F\u2223B) \u2260 P(B\u2223F)`!)"),
            ],
            "answer": "`(a) 9/20`, `(b) 9/22`",
            "check": "The letter **after `|`** ALWAYS sets the denominator!",
        },
        {
            "title": "Reverse Conditional Probability on a Dependent Tree",
            "problem": "A bag holds `5` Red and `3` Green sweets (`8` total). Two are eaten at random. Given that the **second** sweet eaten was Red, find the probability the **first** was Green!",
            "steps": [
                ("Total `P(R_2) = P(R_1 R_2) + P(G_1 R_2)`", "`(5/8)(4/7) + (3/8)(5/7) = 20/56 + 15/56 = 35/56 = 5/8`"),
                ("Divide `P(G_1 \u2229 R_2)` by `P(R_2)`", "`(15/56) \u00f7 (35/56) = 15 / 35 = 3/7`"),
            ],
            "answer": "`3/7`",
            "check": "Notice marginal `P(R_2) = 5/8 = P(R_1)` by symmetry \u2713!",
        },
        {
            "title": "Formal Independence Test With Union Formula",
            "problem": "Given `P(A) = 0.4`, `P(B) = 0.5`, and `P(A \u222a B) = 0.7`, determine whether `A` and `B` are independent.",
            "steps": [
                ("Recover `P(A \u2229 B)` from addition rule", "`P(A \u2229 B) = 0.4 + 0.5 - 0.7 = 0.20`"),
                ("Compare with `P(A) \u00d7 P(B)`", "`0.4 \u00d7 0.5 = 0.20 = P(A \u2229 B) \u21d2` **Yes, independent!**"),
            ],
            "answer": "Independent (`P(A \u2229 B) = 0.20 = P(A)P(B)`)",
            "check": "Also `P(A \u2223 B) = 0.20 / 0.50 = 0.40 = P(A)` \u2713.",
        },
        {
            "title": "Hannah's Sweets! (Algebraic Quadratic Tree Equation)",
            "problem": "A jar contains `n` sweets, of which `6` are orange. Two sweets are taken without replacement, and `P(both orange) = 1/3`. Form a quadratic equation to find `n`!",
            "steps": [
                ("Write dependent product `= 1/3`", "`(6 / n) \u00d7 (5 / (n - 1)) = 1/3 \u21d2 30 / (n(n - 1)) = 1/3`"),
                ("Cross-multiply & factorise (Ch 6!)", "`n^2 - n = 90 \u21d2 n^2 - n - 90 = 0 \u21d2 (n - 10)(n + 9) = 0 \u21d2 n = 10` (`reject -9`)"),
            ],
            "answer": "`n = 10` sweets",
            "check": "`(6/10) \u00d7 (5/9) = 30/90 = 1/3` \u2713 (famous exam synthesis of Probability + Quadratics!).",
        },
        {
            "title": "Three Draws Without Replacement",
            "problem": "From a deck of `4` Aces and `8` Kings (`12` cards), `3` cards are dealt without replacement. Find `P(at least one Ace)`.",
            "steps": [
                ("Use complement `1 - P(no Aces = all 3 Kings)`!", "`P(KKK) = (8/12) \u00d7 (7/11) \u00d7 (6/10) = 14/55`"),
                ("Subtract from `1`", "`1 - 14/55 = 41/55`"),
            ],
            "answer": "`41/55`",
            "check": "Avoids calculating `7` separate `3`-card branches!",
        },
    ],
    "mispractices": [
        {"title": "Dividing by `n(U)` Instead of `n(B)` in `P(A \u2223 B)`!", "work": "Found `P(A \u2229 B) = 9/40` when asked for `P(A \u2223 B)`.", "prompt": "`P(A \u2229 B)` is out of `U`; `P(A \u2223 B)` is out of **`B`**!", "fix": "Denominator MUST be `n(B)` (`9/20`, NOT `9/40`)!"},
        {"title": "Confusing `P(A \u2223 B)` With `P(B \u2223 A)` ('Prosecutor's Fallacy'!)", "work": "`P(Positive Test \u2223 Disease) = 99%`, so `P(Disease \u2223 Positive Test) = 99%`!", "prompt": "Compare `P(Pope \u2223 Catholic)` vs `P(Catholic \u2223 Pope)`!", "fix": "`P(A \u2223 B) \u2260 P(B \u2223 A)` unless `P(A) = P(B)`!"},
        {"title": "Writing Pairwise Total `10` Straight Into `A \u2229 B` Petal Without Subtracting `A \u2229 B \u2229 C`!", "work": "Put `10` in petal AND `4` in centre (`total A \u2229 B = 14 \u2260 10`!).", "prompt": "Start at the **centre** and subtract!", "fix": "Petal `A \u2229 B` only `= 10 - 4 = 6`."},
        {"title": "Forgetting to Reduce Stage-2 Denominator Without Replacement!", "work": "`(6/n) \u00d7 (5/n) = 1/3`.", "prompt": "One sweet was eaten, so how many remain?", "fix": "`n - 1` sweets remain: `(6/n)(5/(n-1))`!"},
        {"title": "Subtracting Pairwise Overlaps Without Adding Back `+ n(A \u2229 B \u2229 C)`!", "work": "`n(A\u222aB\u222aC) = n(A)+n(B)+n(C) - n(A\u2229B) - n(B\u2229C) - n(A\u2229C)`.", "prompt": "`3` additions minus `3` subtractions left the centre counted `0` times!", "fix": "Add **`+ n(A \u2229 B \u2229 C)`** at the end."},
        {"title": "Using `P(A \u2229 B) = P(A)P(B)` on Dependent Events!", "work": "Multiplied marginal probabilities without checking independence.", "prompt": "Use the **general** law `P(A) P(B \u2223 A)`!", "fix": "`P(A \u2229 B) = P(A)P(B)` holds **only** when independent."},
        {"title": "Forgetting the Outside Region `(A \u222a B \u222a C)'` in `n(U)`", "work": "Equated `7` circle regions to `n(U)` when `6` students chose none.", "prompt": "Count all **`8`** regions!", "fix": "Include `(A \u222a B \u222a C)'` in the rectangle."},
        {"title": "Keeping `n = -9` Sweets in Algebraic Probability", "work": "`n = 10` or `-9`.", "prompt": "Can a jar hold `-9` sweets?", "fix": "`n \u2208 \u2124^+` with `n \u2265 6 \u21d2 n = 10`."},
    ],
    "challenge_spotlight": {
        "title": "The Monty Hall Three-Door Puzzle!",
        "problem": "Behind `3` closed doors sit `1` Car and `2` Goats. You pick Door 1 (`P(Car) = 1/3`). The host—who **knows** where the Car is—opens one of the other doors (say Door 3) to reveal a Goat, and offers you the chance to **switch** to Door 2. Does switching keep `1/2`, or jump to **`2/3`**?!",
        "hint": "Draw the Stage-1 tree: `Car at D1 (1/3)` vs `Car NOT at D1 (2/3)`. Whenever the Car is NOT at D1 (`2/3` of the time!), the host's Goat reveal **forces** the remaining closed door to hold the Car!",
        "solution_outline": "Staying wins iff your initial pick was right (**`1/3`**); **switching** wins whenever your initial pick was a Goat (**`2/3`**)—switching **doubles** your winning probability!",
    },
    "applications_title": "Forensic DNA Evidence (`Prosecutor's Fallacy`), Batch Quality Control & Multilingual Surveys",
    "idu": ("Individuals & Societies (Law & Public Policy) & Sciences", "Avoiding the Prosecutor's Fallacy (`P(Match \u2223 Innocent)` vs `P(Innocent \u2223 Match)`) in courtroom DNA testimony and medical diagnostics."),
    "service": "Community Project: Using `3`-set Venn surveys to schedule school club/tutoring timetables that minimise student clashes.",
    "rubrics": default_rubrics(12, "Batch Acceptance Sampling & Multilingual Venn Survey"),
    "summary": [
        "Fill `3`-set Venns from **`A \u2229 B \u2229 C` outward**; `n(A\u222aB\u222aC) = \u03a3n(A) - \u03a3n(A\u2229B) + n(A\u2229B\u2229C)`.",
        "Conditional probability: **`P(A \u2223 B) = P(A \u2229 B) / P(B) = n(A \u2229 B) / n(B)`**.",
        "General multiplication law: `P(A \u2229 B) = P(A) \u00d7 P(B \u2223 A)`; independent `\u21d4 P(A \u2223 B) = P(A)`.",
        "Without replacement reduces both total denominator and selected count on subsequent branches.",
    ],
    "glossary": [
        ("Conditional probability `P(A \u2223 B)`", "Probability of `A` given that event `B` has occurred (`P(A\u2229B)/P(B)`)."),
        ("Dependent events", "Events where occurrence of one changes the probability of the other."),
        ("Inclusion–exclusion (`3` sets)", "`n(A\u222aB\u222aC) = n(A)+n(B)+n(C)-n(A\u2229B)-n(A\u2229C)-n(B\u2229C)+n(A\u2229B\u2229C)`."),
        ("Prosecutor's fallacy", "Fallaciously equating `P(Evidence \u2223 Innocent)` with `P(Innocent \u2223 Evidence)`."),
    ],
    "reflections": [
        "Why did Monty Hall baffle even seasoned mathematicians until conditional trees made `1/3` vs `2/3` undeniable?",
        "How did 'Hannah's Sweets' unite Chapter 14 conditional trees with Chapter 8 quadratic equations?",
        "Why is knowing the difference between `P(Positive \u2223 Sick)` and `P(Sick \u2223 Positive)` life-changing for doctors and patients?",
        "Congratulations on completing *MYP Mathematics 3*! You are now ready for **MYP 4 & 5 Standard and `[EXTENDED]` Mathematics**!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
