"""MYP Mathematics 5 — Chapter 15: Conditional Probability, Bayes Trees, Permutations and Combinations."""
import diagrams as D
from qgen_myp5 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 15,
    "branch": "Statistics and Probability",
    "unit_title": "Bayesian Inference, Combinatorial Counting & Binomial Models",
    "title": "Compound Probability, Venn & Tree Diagrams, Conditional Events and Combinatorics",
    "kicker": "STATISTICS & PROBABILITY  \u00b7  STANDARD & [EXTENDED]  \u00b7  VENN, TREES, CONDITIONAL & COMBINATORICS",
    "key_concept": "Logic",
    "related_concepts": "Systems, Validity, Patterns",
    "global_context": "Identities and relationships",
    "exploration": "personal efficacy and agency",
    "soi": "Combinatorial counting patterns and Bayesian conditional logic evaluate uncertainty across complex systems, strengthening valid reasoning and personal agency.",
    "factual": "How do permutations `^nP_r`, combinations `^nC_r`, conditional probability `P(A | B)`, Bayes' theorem, and binomial models `B(n, p)` quantify chance?",
    "conceptual": "Why does dividing `^nP_r` by `r!` collapse ordered arrangements into unordered combinations and supply the exact pathway count in `B(n, p)`?",
    "debatable": "Why do even trained specialists misread conditional diagnostic risks until abstract probabilities are reframed as natural-frequency trees?",
    "concept_link": "Combinatorial **patterns** and Bayesian **logic** bring quantitative **validity** to multi-stage diagnostic, reliability, and decision **systems**.",
    "gc_link": "Linked to **Identities and relationships** (*personal efficacy and agency*), mastering conditional and binomial reasoning empowers clear-headed personal risk literacy.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (distinguishing mutually exclusive vs independent events, overcoming base-rate neglect & separating `nPr` from `nCr`)",
    "intro": (
        "Chapter 15 builds **complete MYP 5 Standard and `[EXTENDED]` probability mastery** from first principles to "
        "Bayesian inference and combinatorics: **sample-space lattices & two-way contingency tables**, **experimental "
        "relative frequency & discrete expected value `E(X)`**, **2-set and 3-set Venn diagram probability**, **mutually "
        "exclusive events & the General Addition Law `P(A \u222a B) = P(A) + P(B) - P(A \u2229 B)`**, **independent (`with "
        "replacement`) vs dependent (`without replacement`) multi-stage tree diagrams**, **`[EXTENDED]` formal conditional "
        "probability `P(A \u2223 B)` across Venn/tables/Bayes trees**, **engineering reliability**, and **`[EXTENDED]` "
        "permutations `^nP_r`, combinations `^nC_r`, and the Binomial Distribution `X \u223c B(n, p)`**."
    ),
    "objectives": [
        "Construct **2D sample-space grids** and **two-way contingency tables**, compare experimental relative frequency with theoretical probability, and compute **expected counts `np` & expected payout `E(X) = \u03a3 x_i P(X=x_i)`**.",
        "Solve **2-set and 3-set Venn probability** problems, apply complements `P(A') = 1 - P(A)` and the **General Addition Law**, and distinguish **mutually exclusive (`P(A\u2229B) = 0`)** from **independent (`P(A\u2229B) = P(A)P(B)`)** events.",
        "Model multi-stage **independent** and **dependent (`without replacement`)** experiments on **tree diagrams**.",
        "**`[EXTENDED]`** Apply **`P(A \u2223 B) = P(A \u2229 B) / P(B)`** across Venn diagrams, two-way tables, and **Bayes' Theorem** partitions, plus series/parallel reliability.",
        "**`[EXTENDED]`** Count sample spaces using `n!`, **permutations `^nP_r`**, **combinations `^nC_r`**, and **`X \u223c B(n, p)`**.",
    ],
    "prior": "MYP 4 Chapter 14 (2-stage conditional trees, Venn set algebra, De Morgan's laws & expected value `E(X)`)",
    "warmup_diag": lambda c, x, y, w, h: D.tree_diagram(c, x, y, w, h, s1=(("D", "0.02"), ("D'", "0.98")), s2_top=(("+", "0.95"), ("-", "0.05")), s2_bot=(("+", "0.04"), ("-", "0.96"))),
    "warmup_diag_h": 60,
    "explore": {
        "title": "The Base-Rate Paradox: Test `10,000` People (`0.5%` Prevalence, `98%` Accuracy) With Natural Frequencies!",
        "intro": "Instead of guessing, sort `10,000` people into Sick (`50`) vs Healthy (`9950`):",
        "steps": [
            "Of the `50` truly sick people, `98%` test `+`: **`49` true positives** (`and 1 false negative`).",
            "Of the `9950` healthy people, `2%` test falsely `+`: **`199` false positives** (`4\u00d7` more than the true positives!)!",
            "Total `+` tests `= 49 + 199 = 248`, so **`P(Sick \u2223 +) = 49 / 248 \u2248 19.8%`**—and a SECOND independent `+` test updates the prior from `0.5%` to `19.8%`, leaping posterior certainty to **`92.4%`**!",
        ],
        "conjecture": "Bayes' Theorem `P(D \u2223 +) = P(D)P(+ \u2223 D) / P(+)` is the mathematical engine of scientific diagnosis, spam filters, and AI inference!",
    },
    "sections": [
        {
            "num": "15.1",
            "title": "Sample Spaces, 2D Grids, Two-Way Contingency Tables, Relative Frequency & Expectation",
            "crit": "A, C, D",
            "paragraphs": [
                "For an equally-likely finite **sample space `S`**, **`P(A) = n(A) / n(S)`** (`0 \u2264 P(A) \u2264 1`, `P(S) = 1`, complement **`P(A') = 1 - P(A)`**). Two-dimensional **sample-space grids** display ordered pairs `(x, y)` of two simultaneous trials, while **two-way contingency tables** cross-classify survey counts by row/column totals.\n"
                "\u2022 **Experimental Relative Frequency & Law of Large Numbers:** `f_{rel} = k / N` converges toward theoretical `P(A)` as trial count `N` grows large (`a larger sample always yields a more reliable estimate!`).\n"
                "\u2022 **Expected Occurrences & Discrete Expected Value:** In `N` trials, expected count **`E = N \u00b7 P(A)`**; for numerical payoff `X` taking values `x_i`, **`E(X) = \u03a3 x_i P(X = x_i)`** (`a game is fair iff expected net gain E(Net) = 0`).",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.sample_space_grid(
                    c, x, y, w, h, row_vals=("1", "2", "3", "4"), col_vals=("1", "2", "3", "4"), target_sums=(5, 6), row_lbl="Spinner 1", col_lbl="Spinner 2"
                ),
                "h": 58,
                "cap": "16-outcome 2D sample-space lattice: shaded diagonals highlight sums equal to 5 or 6 (7/16).",
            },
        },
        {
            "num": "15.2",
            "title": "2-/3-Set Venn Probability, Mutually Exclusive Events & the General Addition Law",
            "crit": "A, C",
            "paragraphs": [
                "Dividing Chapter 1's Venn cardinalities by `n(U)` yields the **General Addition Law** for ANY two events:\n"
                "**`P(A \u222a B) = P(A) + P(B) - P(A \u2229 B)`**.\n"
                "\u2022 **Mutually Exclusive (`Disjoint`) Events:** Cannot occur together (`A \u2229 B = \u2205 \u21d4` **`P(A \u2229 B) = 0`**), simplifying union to `P(A \u222a B) = P(A) + P(B)`.\n"
                "\u2022 **Independent Events:** Knowing `B` occurred does NOT alter `A`'s probability (`P(A \u2223 B) = P(A)`), equivalent to the **Product Test for Independence**: **`P(A \u2229 B) = P(A) \u00b7 P(B)`**!\n"
                "**Crucial Warning:** Never confuse *mutually exclusive* with *independent*! If `P(A) > 0` and `P(B) > 0`, mutually exclusive events have `P(A \u2229 B) = 0 \u2260 P(A)P(B)` — they are **maximally DEPENDENT** (`if A happens, B is instantly impossible!`)!",
            ],
        },
        {
            "num": "15.3",
            "title": "Tree Diagrams (`With & Without Replacement`) & `[EXTENDED]` Conditional Probability `P(A \u2223 B)`",
            "crit": "A, C, D",
            "paragraphs": [
                "On a multi-stage **probability tree diagram**: **MULTIPLY along branches** for intersections (`AND`) and **ADD across mutually exclusive branch endpoints** (`OR`)! Always check whether sampling is **with replacement** (`denominators stay constant; stages independent`) or **without replacement** (`denominators drop by 1 and matching numerators drop by 1; stages dependent`)!\n"
                "**`[EXTENDED]` Formal Conditional Probability:** Given event `B` (`P(B) > 0`) has occurred, `B` becomes the **new restricted sample space**:\n"
                "**`P(A \u2223 B) = P(A \u2229 B) / P(B) = n(A \u2229 B) / n(B)`**!\n"
                "In a Venn diagram or two-way table, `P(A \u2223 B)` simply restricts your denominator to circle/column **`B`** and puts overlap **`A \u2229 B`** in the numerator!",
            ],
        },
        {
            "num": "15.4",
            "title": "`[EXTENDED]` Law of Total Probability, Bayes' Theorem & Engineering Reliability",
            "Badge": "CRITERION A, D  \u2666  VALIDITY  \u2666  STANDARD",
            "paragraphs": [
                "If mutually exclusive events `B_1, B_2, \u2026, B_m` partition `U` (`\u03a3 P(B_i) = 1`):\n"
                "\u2022 **Total Probability:** **`P(A) = \u03a3 P(B_i) P(A \u2223 B_i)`**.\n"
                "\u2022 **Bayes' Theorem:** **`P(B_k \u2223 A) = P(B_k) P(A \u2223 B_k) / \u03a3 P(B_i) P(A \u2223 B_i)`**.\n"
                "For independent components with working probabilities `p_1, p_2`: **Series** (`both required`) has `R_{ser} = p_1 p_2`; **Parallel** (`fails ONLY if all fail!`) has **`R_{par} = 1 - (1 - p_1)(1 - p_2)`**!",
            ],
            "key_terms": [
                ("Prior vs posterior", "Initial probability `P(D)` before evidence vs updated `P(D \u2223 +)` after evidence."),
                ("Parallel redundancy", "Backup architecture failing only when every parallel unit fails simultaneously."),
            ],
        },
        {
            "num": "15.5",
            "title": "`[EXTENDED]` Permutations `^nP_r` (`Order Matters`) vs Combinations `^nC_r` (`Unordered`)",
            "Badge": "CRITERION A, C  \u2666  LOGIC  \u2666  [EXTENDED]",
            "paragraphs": [
                "With `0! = 1` and `n! = n(n - 1)\u22ef 1`:\n"
                "\u2022 **Permutations (ordered lineups, codes, Gold–Silver–Bronze):** **`^nP_r = n! / (n - r)!`**.\n"
                "\u2022 **Combinations (unordered committees, lottery subsets, handshakes):** divide out `r!` internal rearrangements: **`^nC_r = n! / (r!(n - r)!)`** (symmetric **`^nC_r = ^nC_{n-r}`**!).",
            ],
        },
        {
            "num": "15.6",
            "title": "`[EXTENDED]` Restricted Counting (`Glue Together` & `Complement / Slotting`)",
            "Badge": "CRITERION B, C  \u2666  PATTERNS  \u2666  [EXTENDED]",
            "paragraphs": [
                "Three classic combinatorial strategies:\n"
                "1. **Must sit together (`Glue Block`):** tie the `k` grouped items into `1` super-block, permute `(n - k + 1)!` objects, then multiply by **`k!`** internal orders inside the block!\n"
                "2. **Must NOT sit together (`2` items):** `Total n! - Together (n-1)!2!` (for `3+` separated items, arrange the others first and choose **gaps** via `^mC_k \u00d7 k!`!).\n"
                "3. **'At least `1`' committee constraint:** either sum mutually exclusive cases OR subtract the forbidden `'0 chosen'` case from `^nC_r`!",
            ],
        },
        {
            "num": "15.7",
            "title": "`[EXTENDED]` The Binomial Distribution `X \u223c B(n, p)` & Pascal's Triangle",
            "Badge": "CRITERION A, C, D  \u2666  SYSTEMS  \u2666  [EXTENDED]",
            "paragraphs": [
                "Under **BINS** (`Binary success/failure`, `Independent trials`, `Fixed number n`, `Same probability p`), the count `X` of successes obeys **`X \u223c B(n, p)`**:\n"
                "**`P(X = k) = ^nC_k \u00b7 p^k \u00b7 (1 - p)^{n-k}`** (`k = 0, 1, \u2026, n`), with **`E(X) = np`** and **`\u03c3 = \u221a(np(1 - p))`**!\n"
                "Notice `^nC_k` are the exact entries of **Pascal's Triangle** in the Binomial Expansion `(a + b)^n = \u03a3_{k=0}^n (^nC_k) a^{n-k} b^k` (`setting a = 1 - p, b = p proves \u03a3 P(X = k) = (1 - p + p)^n = 1^n = 1`!)!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.bar_chart(c, x, y, w, h, cats=("k=0", "k=1", "k=2", "k=3", "k=4"), vals=(8, 31, 46, 31, 8), y_max=50, y_step=25, title="[EXT] Binomial B(4, 0.5) x 124"),
                "h": 58,
                "cap": "[EXTENDED] Symmetric Pascal weights 1 : 4 : 6 : 4 : 1 in Binomial distribution B(4, 0.5).",
            },
        },
    ],
    "worked_examples": [
        {
            "title": "Two-Way Contingency Table, `[EXTENDED]` Conditional Probability & Expected Value",
            "problem": "Of `120` commuters, `45` cycle (`36` arrive early, `9` late) and `75` drive (`44` arrive early, `31` late). (a) Find `P(Early)` and **`[EXTENDED]`** `P(Cycled \u2223 Early)`. (b) A fair `$5`-ticket raffle pays `$30` (`p = 1/12`), `$12` (`p = 1/6`), else `$0` — find expected net gain per player.",
            "steps": [
                ("(a) Read column total `n(Early) = 36 + 44 = 80`", "`P(Early) = 80/120 = 2/3`; restricting to the `80` early commuters gives `P(Cycled \u2223 Early) = 36 / 80 = 9 / 20`!"),
                ("(b) Compute `E(Payout) - $5`", "`E(Payout) = 30(1/12) + 12(1/6) + 0 = 2.50 + 2.00 = $4.50 \u21d2 E(Net) = 4.50 - 5.00 = -$0.50` (`unfair to player; +$0.50/ticket for charity!`)."),
            ],
            "answer": "(a) `P(Early) = 2/3`, `P(Cycled \u2223 Early) = 9/20`; (b) `-$0.50` per ticket",
            "check": "Notice `P(Early \u2223 Cycled) = 36/45 = 4/5 \u2260 P(Cycled \u2223 Early) = 9/20` — conditional direction matters!",
        },
        {
            "title": "Venn Probability, General Addition Law & Algebraic Independence Test",
            "problem": "Events `A` and `B` have `P(A) = 0.6`, `P(B) = 0.5`, and `P(A \u222a B) = 0.8`. Find (a) `P(A \u2229 B)`, (b) `P(A \u2229 B')`, and (c) test whether `A` and `B` are mutually exclusive or independent.",
            "steps": [
                ("Apply `P(A \u222a B) = P(A) + P(B) - P(A \u2229 B)`", "(a) `0.8 = 0.6 + 0.5 - P(A \u2229 B) \u21d2 P(A \u2229 B) = 0.30`; (b) `P(A \u2229 B') = 0.6 - 0.3 = 0.30`"),
                ("Test `P(A \u2229 B) = 0` vs `P(A)P(B)`!", "(c) `P(A \u2229 B) = 0.30 \u2260 0` (**NOT mutually exclusive**); `P(A)P(B) = 0.6 \u00d7 0.5 = 0.30 = P(A \u2229 B)` (**YES, independent!**)."),
            ],
            "answer": "(a) `0.30`; (b) `0.30`; (c) Not mutually exclusive, **independent** (`0.6 \u00d7 0.5 = 0.30`)",
            "check": "All four Venn regions `0.30 + 0.30 + 0.20 + 0.20 = 1.00` \u2713!",
        },
        {
            "title": "Dependent Sampling Without Replacement on a Two-Stage Tree Diagram",
            "problem": "A box contains `7` dark chocolates and `5` milk chocolates (`12` total). Two are eaten at random **without replacement**. Find (a) `P(one of each flavour)` and (b) **`[EXTENDED]`** `P(1st was Dark \u2223 2nd was Milk)`.",
            "steps": [
                ("Sum `DM` and `MD` branches (`denominators 12 \u2192 11`!)", "(a) `P(DM) + P(MD) = (7/12)(5/11) + (5/12)(7/11) = 35/132 + 35/132 = 70/132 = 35/66`"),
                ("Compute `P(M_2) = P(DM) + P(MM)` for conditional denominator", "(b) `P(M_2) = 35/132 + (5/12)(4/11) = 55/132 = 5/12`; hence `P(D_1 \u2223 M_2) = (35/132)/(55/132) = 35/55 = 7/11`!"),
            ],
            "answer": "(a) `35/66`; (b) `7/11`",
            "check": "Symmetry check: if the `2`nd chocolate is Milk, `7` of the remaining `11` chocolates were Dark — so `P(D_1 \u2223 M_2) = 7/11`!",
        },
        {
            "title": "Three-Factory Bayes' Theorem Partition",
            "problem": "Factories `F_1, F_2, F_3` supply `50%, 30%, 20%` of batteries with defect rates `1%, 2%, 5%`. Given a randomly chosen battery is defective (`D`), find `P(F_3 \u2223 D)`.",
            "steps": [
                ("Apply Law of Total Probability for `P(D)`", "`P(D) = 0.50(0.01) + 0.30(0.02) + 0.20(0.05) = 0.005 + 0.006 + 0.010 = 0.021`"),
                ("Divide `F_3` defective branch by `P(D)`", "`P(F_3 \u2223 D) = 0.010 / 0.021 = 10 / 21 \u2248 0.476`"),
            ],
            "answer": "`10/21 \u2248 0.476` (`47.6%`—nearly half of all defects come from the `20%` supplier!)",
            "check": "Notice `5/21 + 6/21 + 10/21 = 21/21 = 1` across the three posterior branches \u2713!",
        },
        {
            "title": "Hybrid Series–Parallel Spacecraft Avionics Reliability",
            "problem": "A flight computer (`p_C = 0.99`) feeds into TWO parallel redundant thrusters (`p_T = 0.95` each), all independent. Find overall mission success probability (`5 d.p.`).",
            "steps": [
                ("Compute parallel thruster block `R_{par}` first", "`R_{par} = 1 - (1 - 0.95)^2 = 1 - 0.0025 = 0.9975`"),
                ("Multiply in series with computer `p_C`", "`R_{sys} = 0.99 \u00d7 0.9975 = 0.987525 \u2248 0.98753`"),
            ],
            "answer": "`0.98753` (`98.75%`)",
            "check": "Parallel redundancy slashed thruster failure `20`-fold from `5%` down to `0.25%`!",
        },
        {
            "title": "`[EXTENDED]` Restricted Line Arrangements (`Glue` & `Gap-Slotting`)",
            "problem": "How many ways can `5` engineers and `3` designers stand in a row if (a) all `3` designers stand together, and (b) NO two designers stand adjacent?",
            "steps": [
                ("(a) Glue `3` designers into `1` super-block (`5 + 1 = 6` units)", "`6! \u00d7 3! = 720 \u00d7 6 = 4320`"),
                ("(b) Line up `5` engineers (`5!`), creating `6` gaps `_ E _ E _ E _ E _ E _`!", "Slot `3` designers into `3` of the `6` gaps: `5! \u00d7 ^6P_3 = 120 \u00d7 120 = 14,400`"),
            ],
            "answer": "(a) `4320`; (b) `14,400`",
            "check": "Watch out in (b): for **`3`** items, `'Total - All 3 Together'` (`8! - 4320 = 36,000`) is WRONG because it still includes `2` together + `1` apart! Gap-slotting is exact!",
        },
        {
            "title": "`[EXTENDED]` Committee Combinations With 'At Least One' Constraint",
            "problem": "From `6` MYP 5 girls and `5` MYP 5 boys, a `4`-member Personal Project panel must include **at least `1` girl and at least `1` boy**. How many panels are possible?",
            "steps": [
                ("Total unrestricted `4`-person panels from `11`", "`^{11}C_4 = 330`"),
                ("Subtract forbidden all-girl (`^6C_4`) and all-boy (`^5C_4`) panels!", "`330 - ^6C_4 - ^5C_4 = 330 - 15 - 5 = 310`"),
            ],
            "answer": "`310` panels",
            "check": "Case sum check: `^6C_1 ^5C_3 + ^6C_2 ^5C_2 + ^6C_3 ^5C_1 = 60 + 150 + 100 = 310` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Binomial Cumulative Probability `P(X \u2265 2)`",
            "problem": "Seeds germinate independently with probability `p = 0.85`. In a tray of `n = 6` seeds (`X \u223c B(6, 0.85)`), find (a) `P(X = 5)` and (b) `P(X \u2265 2)` (`4 d.p.`).",
            "steps": [
                ("Evaluate `P(X = 5)`", "`^6C_5 (0.85)^5 (0.15)^1 = 6(0.443705)(0.15) \u2248 0.3993`"),
                ("Use complement `1 - P(X = 0) - P(X = 1)` for `P(X \u2265 2)`!", "`1 - (0.15)^6 - 6(0.85)^1(0.15)^5 = 1 - 0.000011 - 0.000387 \u2248 0.9996`"),
            ],
            "answer": "(a) `0.3993`; (b) `0.9996`",
            "check": "Complement took `2` terms (`k = 0, 1`) instead of summing `5` terms (`k = 2,3,4,5,6`)!",
        },
        {
            "title": "`[EXTENDED]` Minimum Sample Size `n` Problem (`1 - q^n \u2265 0.99`)!",
            "problem": "Each deep-space radio packet arrives uncorrupted with `p = 0.35`. How many independent copies `n` must be sent so the probability **at least one** arrives cleanly is at least `0.99`?",
            "steps": [
                ("Use complement `P(X \u2265 1) = 1 - P(X = 0) = 1 - 0.65^n \u2265 0.99`", "`0.65^n \u2264 0.01`"),
                ("Take `ln` (`remember ln(0.65) < 0 flips \u2264 to \u2265!`)", "`n \u2265 ln(0.01) / ln(0.65) \u2248 -4.6052 / -0.43078 \u2248 10.69 \u21d2 n = 11` packets!"),
            ],
            "answer": "Minimum `n = 11` packets",
            "check": "Connects Chapter 3 logarithms (`ln 0.65 < 0`), Chapter 9 inequality sign flip, and Chapter 15 Binomial probability!",
        },
    ],
    "mispractices": [
        {"title": "Confusing `P(D \u2223 +)` With `P(+ \u2223 D)` (`Prosecutor's / Base-Rate Fallacy`)!", "work": "Claimed a `98%`-sensitive test means `P(D \u2223 +) = 98%`.", "prompt": "`P(+ \u2223 D) = 0.98` ignores how rare `D` is (`P(D) = 0.005`)!", "fix": "Always draw the two-stage tree or `10,000`-person frequency table before dividing."},
        {"title": "Using `Total - All 3 Together` for 'NO Two of 3 Adjacent'!", "work": "Subtracted `6!3!` from `8!` when `3` designers could still sit `2` together + `1` apart!", "fix": "'Total - Together' works ONLY for **`2`** items; for `3+` items use **gap-slotting**!"},
        {"title": "Using `^nP_r` When Order Does NOT Matter (Committees/Handshakes)!", "work": "Counted `^{11}P_4 = 7920` committees instead of `^{11}C_4 = 330`.", "fix": "Ask: *'If I swap Alice and Bob, is it a DIFFERENT outcome?'* Yes \u2192 `P`; No \u2192 `C`."},
        {"title": "Forgetting to Flip `\u2264` to `\u2265` When Dividing by `ln(0.65) < 0`!", "work": "`0.65^n \u2264 0.01 \u21d2 n \u2264 10.69`!", "prompt": "For `0 < q < 1`, **`ln(q) < 0`** is NEGATIVE!", "fix": "Dividing an inequality by `ln(0.65) < 0` reverses `\u2264` to **`\u2265`**."},
        {"title": "Applying Binomial `B(n, p)` to Draws WITHOUT Replacement from a Small Group!", "work": "Used `B(4, 6/11)` for choosing `4` students from `11`.", "prompt": "Without replacement, `p` changes on every draw (`hypergeometric`, use `^6C_k ^5C_{4-k} / ^{11}C_4`)!", "fix": "Verify **independence / constant `p`** before invoking `B(n, p)`."},
        {"title": "Forgetting `0! = 1` (Writing `0! = 0` and Dividing by Zero)!", "work": "`^6C_6 = 6! / (6! \u00d7 0!) = 720 / 0` (division by zero, undefined)!", "fix": "By empty-product definition, **`0! = 1`**, so `^nC_n = ^nC_0 = 1`."},
        {"title": "Excluding `k = 2` When Computing `1 - P(X \u2264 2)` for `P(X \u2265 2)`!", "work": "Wrote `P(X \u2265 2) = 1 - P(X \u2264 2)` (dropped `X = 2`!).", "fix": "Discrete integer complement of `X \u2265 2` is **`X \u2264 1`** (`k = 0, 1`)!"},
        {"title": "Forgetting Internal `k!` Permutations Inside a Glued Block!", "work": "Answered `6! = 720` instead of `6! \u00d7 3! = 4320`.", "fix": "Multiply block arrangements by **`k!`** ways to permute items inside the block."},
    ],
    "challenge_spotlight": {
        "title": "`[EXTENDED]` The Birthday Paradox: Why Just `23` Students Give `> 50%` Chance of a Shared Birthday!",
        "problem": "Assuming `365` equally likely birthdays, express the probability that `n` students all have **distinct** birthdays, and verify `1 - P(all distinct) > 0.5` at `n = 23`!",
        "hint": "`P(all distinct) = (365/365)(364/365)(363/365)\u22ef((365 - n + 1)/365) = ^{365}P_n / 365^n`!",
        "solution_outline": "With `23` students there are `^{23}C_2 = 253` pairs! `^{365}P_{23} / 365^{23} \u2248 0.4927`, so `P(match) = 1 - 0.4927 = 0.5073 > 50%`!",
    },
    "applications_title": "Clinical Diagnostic Screening, Aviation Triple-Modular Redundancy, Cryptographic Keyspaces & Packet Retransmission",
    "idu": ("Sciences & Medicine (Epidemiology — Positive Predictive Value in Mass Screening)", "Explaining why medical boards target high-risk cohorts (`higher prior P(D)`) rather than low-risk populations to prevent false-positive cascades."),
    "service": "Personal Project: Designing an interactive 'Beat Base-Rate Neglect' probability exhibit for a school science fair.",
    "rubrics": default_rubrics(11, "Bayesian Diagnostic Updating & Combinatorial/Binomial Proofs"),
    "summary": [
        "Bayes' Theorem: `P(B_k \u2223 A) = P(B_k)P(A \u2223 B_k) / \u03a3 P(B_i)P(A \u2223 B_i)`; parallel reliability `1 - \u03a0(1 - p_i)`.",
        "**`[EXTENDED]`** Counting: `^nP_r = n!/(n - r)!` (`ordered`), `^nC_r = n!/(r!(n - r)!)` (`unordered`, `0! = 1`).",
        "**`[EXTENDED]`** Binomial `X \u223c B(n, p)`: `P(X = k) = ^nC_k p^k (1 - p)^{n-k}`, `E(X) = np`, `\u03c3 = \u221a(np(1 - p))`.",
    ],
    "glossary": [
        ("Bayes' Theorem", "Formula inverting conditional probabilities from `P(+ \u2223 D)` and prior `P(D)` to posterior `P(D \u2223 +)`."),
        ("Permutation `^nP_r`", "Ordered arrangement of `r` distinct items chosen from `n`."),
        ("Combination `^nC_r`", "Unordered subset of `r` distinct items chosen from `n`."),
        ("Binomial distribution", "Discrete distribution `B(n, p)` counting successes in `n` independent Bernoulli trials."),
    ],
    "reflections": [
        "Why do even experienced doctors misjudge `P(Disease \u2223 +)` until they draw a natural-frequency `10,000`-person tree?",
        "How did `^{23}C_2 = 253` pairs demystify the `23`-person Birthday Paradox?",
        "Notice how `0.65^n \u2264 0.01` wove logarithms, inequalities, and probability into a single thread!",
        "Next in Chapter 16: crossing the threshold into **Differential Calculus & Rates of Change `[EXTENDED]`**!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
