"""MYP Mathematics 4 — Chapter 14: Combined Probability, Conditional Tree Diagrams and Venn Algebra."""
import diagrams as D
from qgen_myp4 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 14,
    "branch": "Statistics and Probability",
    "unit_title": "Diagnostic Bayes Trees, Expected Value & Algebraic Probability",
    "title": "Probability: Sample Spaces, Venn & Tree Diagrams, Conditional Events and Expectation",
    "kicker": "PROBABILITY  \u00b7  STANDARD & [EXTENDED]  \u00b7  GRIDS, VENNS, TREES, BAYES & E(X)",
    "key_concept": "Logic",
    "related_concepts": "Systems, Models, Validity",
    "global_context": "Identities and relationships",
    "exploration": "moral reasoning and ethical judgment",
    "soi": "Bayesian tree logic and expected-value models expose base-rate fallacies across uncertain systems, strengthening valid and ethical judgment.",
    "factual": "How do Bayes diagnostic trees, `P(A | B)` independence tests, expected value `E(X)`, and quadratic multi-stage probability equations operate?",
    "conceptual": "Why can a `99%` accurate test still produce mostly false positives when the underlying base rate in the population system is rare?",
    "debatable": "Is commercial gambling ethically acceptable when `E(X) < 0` guarantees long-run player loss by mathematical design?",
    "concept_link": "Conditional **logic** and expected-value **models** audit uncertain **systems**, proving the **validity** or fallacy of intuitive risk claims.",
    "gc_link": "Linked to **Identities and relationships** (*moral reasoning and ethical judgment*), diagnostic screening, insurance pricing, and fair games hinge on conditional expectation.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (base-rate fallacy in rare-disease screening!) & Thinking (`[EXTENDED]` quadratic probability)",
    "intro": (
        "Building on MYP 3 Chapter 14's conditional probability `P(A \u2223 B)` and `3`-set Venns, Chapter 14 steps up "
        "to **medical/forensic diagnostic Bayes trees** (`sensitivity`, `specificity`, and the shocking **base-rate "
        "paradox**!), **discrete expected value `E(X) = \u03a3 x P(X = x)` & fair games**, **algebraic Venn systems**, "
        "and **`[EXTENDED]` non-replacement probability equations leading to quadratics**."
    ),
    "objectives": [
        "Construct **two- and three-stage conditional / diagnostic Bayes trees** to compute total probability `P(+)` and posterior `P(D \u2223 +)`.",
        "Calculate **expected value `E(X) = \u03a3 x_i p_i`** of discrete payouts/insurance policies and determine fair entry fees.",
        "Solve **algebraic `2`- and `3`-set Venn equations** using inclusion–exclusion, De Morgan's laws `(A \u222a B)' = A' \u2229 B'`, and independence.",
        "**`[EXTENDED]`** Form and solve **quadratic equations arising from dependent sampling without replacement**.",
    ],
    "prior": "MYP 3 Chapter 14 (`P(A \u2223 B)`, dependent trees & `3`-set Venns) and MYP 4 Chapter 6 (Quadratics)",
    "warmup_diag": lambda c, x, y, w, h: D.tree_diagram(c, x, y, w, h, s1=(("D", "0.01"), ("D'", "0.99")), s2_top=(("+", "0.99"), ("-", "0.01")), s2_bot=(("+", "0.05"), ("-", "0.95"))),
    "warmup_diag_h": 64,
    "explore": {
        "title": "The Base-Rate Shock: You Test Positive on a `99%`-Accurate Test—Why Is Your Chance of Having the Rare Condition Only `16.7%`?!",
        "intro": "Suppose `1` in `100` people (`1%`) has a rare condition `D`. A test has `99%` sensitivity (`P(+ \u2223 D) = 0.99`) and `95%` specificity (`5%` false-positive rate `P(+ \u2223 D') = 0.05`). Imagine **`10,000` people** take the test:",
        "steps": [
            "Out of `10,000` people, `100` have `D` \u2192 `99` test **True Positive (`+`)**.",
            "Out of the **`9,900` healthy people**, `5%` test **False Positive (`+`)** \u2192 **`495` healthy people test `+`** (`5\u00d7` more than the `99` sick people!!).",
            "Out of all `99 + 495 = 594` positive results, what fraction actually has `D`? **`99 / 594 = 1/6 \u2248 16.7%`**!",
        ],
        "conjecture": "When prevalence `P(D)` is small, false positives from the huge healthy majority (`P(D')P(+ \u2223 D')`) swamp true positives—**Bayes' tree `P(D \u2223 +) = P(D \u2229 +)/P(+)`** is essential!",
    },
    "sections": [
        {
            "num": "14.1",
            "title": "Sample-Space Grids, Two-Way Contingency Tables & Addition Rule",
            "Badge": "CRITERION A, C  \u2666  SYSTEMS  \u2666  SAMPLE SPACES",
            "paragraphs": [
                "Before multi-stage trees, choose the cleanest visual organiser for two attributes or trials:\n"
                "\u2022 **2D Sample-Space Grid (`m \u00d7 n` equally likely pairs):** ideal for two dice or spinners (`count favourable lattice dots / mn`).\n"
                "\u2022 **Two-Way Contingency Table:** cross-classifies `N` individuals by Row (`A / A'`) and Column (`B / B'`), making joint `P(A \u2229 B) = n(A \u2229 B)/N` and **conditional `P(A \u2223 B) = n(A \u2229 B) / n(B)`** (`restrict denominator to column B!`) effortless!\n"
                "\u2022 **General Addition Rule:** **`P(A \u222a B) = P(A) + P(B) - P(A \u2229 B)`** (`collapsing to P(A)+P(B) iff A, B are mutually exclusive`).",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.sample_space_grid(c, x, y, w, h, rows=(1, 2, 3, 4), cols=(1, 2, 3, 4), highlight_fn=lambda r, col: r + col >= 6, title="4x4 Spinner Grid: Sum >= 6 (6/16 = 3/8)"),
                "h": 68,
                "cap": "2D sample-space grid highlighting the 6 outcomes with r + c >= 6 out of 16.",
            },
        },
        {
            "num": "14.2",
            "title": "With-Replacement vs Without-Replacement Tree Diagrams",
            "Badge": "CRITERION A, C  \u2666  MODELS  \u2666  SEQUENTIAL TREES",
            "paragraphs": [
                "On any sequential **tree diagram**:\n"
                "1. **Multiply ALONG branches** (`P(A \u2229 B) = P(A) \u00b7 P(B \u2223 A)`).\n"
                "2. **Add ACROSS mutually exclusive branch tips** satisfying the target event.\n"
                "**With replacement (`independent`):** denominators and numerators stay unchanged on Pick 2. **Without replacement (`dependent`):** total denominator drops by `1` (`N \u2192 N - 1`) on Pick 2, and the picked colour's count also drops by `1`!",
            ],
        },
        {
            "num": "14.3",
            "title": "Law of Total Probability & Diagnostic Bayes Trees",
            "Badge": "CRITERION A, D  \u2666  VALIDITY  \u2666  BAYES REASONING",
            "paragraphs": [
                "Partitioning by `D` and `D'` gives the **Law of Total Probability**: **`P(+) = P(D)P(+ \u2223 D) + P(D')P(+ \u2223 D')`**, and **Bayes' Rule**: **`P(D \u2223 +) = P(D)P(+ \u2223 D) / P(+)`**! Notice why doctors order a **second independent confirmatory test**: now the *new* prior entering Test 2 is `16.7%` (not `1%`), jumping `P(D \u2223 ++)` above `79%`!",
            ],
            "key_terms": [
                ("Expected value `E(X)`", "Probability-weighted long-run mean payout `\u03a3 x_i P(X = x_i)`."),
                ("Fair game", "Game whose net expected profit is `$0` (`E(payout) = entry fee`)."),
            ],
        },
        {
            "num": "14.4",
            "title": "Expected Value `E(X)` & Insurance / Fair-Game Modelling",
            "Badge": "CRITERION A, D  \u2666  MODELS  \u2666  FAIRNESS",
            "paragraphs": [
                "First verify `\u03a3 P(X = x_i) = 1`! Then **`E(X) = \u03a3 x_i P(X = x_i)`** represents the **long-run average per trial** as `N \u2192 \u221e` (note `E(X)` does NOT have to equal any single possible payout—just as the expected score of a fair die is `3.5`!). For net profit when paying entry fee `$F` upfront: **`E(Net) = E(Gross Payout) - F`** (`fair iff E(Net) = 0`).",
            ],
        },
        {
            "num": "14.5",
            "title": "De Morgan's Set Laws & Mutually Exclusive vs Independent Contrast",
            "Badge": "CRITERION A, C  \u2666  LOGIC  \u2666  SET ALGEBRA",
            "paragraphs": [
                "Master **De Morgan's Laws** on Venn diagrams: **`(A \u222a B)' = A' \u2229 B'`** (*neither `A` nor `B`*) and **`(A \u2229 B)' = A' \u222a B'`** (*not both*). And never confuse **mutually exclusive** (`P(A \u2229 B) = 0`: cannot happen together!) with **independent** (`P(A \u2229 B) = P(A)P(B)`): for non-zero `P(A), P(B) > 0`, **mutually exclusive events are NEVER independent** (`knowing A happened forces P(B \u2223 A) = 0 \u2260 P(B)`!)!",
            ],
        },
        {
            "num": "14.6",
            "title": "`[EXTENDED]` Algebraic Non-Replacement Quadratic Probability",
            "Badge": "CRITERION A, B  \u2666  SYSTEMS  \u2666  [EXTENDED]",
            "paragraphs": [
                "When a bag holds `x` red and `n - x` blue counters (or `6` red and `x` blue, total `x + 6`), 'same colour' vs 'different colours' without replacement yields clean rational equations like **`[6/(x+6)][5/(x+5)] + [x/(x+6)][(x-1)/(x+5)] = k`**, which clear into a **quadratic in `x`**!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.venn2(c, x, y, w, h, label_a="A", label_b="B", only_a="0.25", both="0.15", only_b="0.35", outside="0.25"),
                "h": 58,
                "cap": "De Morgan check: P((A \u222a B)') = P(A' \u2229 B') = 0.25 outside both circles.",
            },
        },
    ],
    "worked_examples": [
        {
            "title": "Two-Way Contingency Table: Joint vs Conditional Probability",
            "problem": "Among `120` commuters: `45` cycle (`36` arrive early, `9` late) and `75` drive (`44` arrive early, `31` late). Find `(a) P(Early)`, `(b) P(Cycle \u2229 Early)`, and `(c) P(Cycle \u2223 Early)`.",
            "steps": [
                ("Row/Column totals", "Total Early `= 36 + 44 = 80`; `P(Early) = 80/120 = 2/3`; `P(Cycle \u2229 Early) = 36/120 = 3/10`"),
                ("Conditional `P(Cycle \u2223 Early)` restricts denominator to the `80` early commuters!", "`36 / 80 = 9 / 20 = 0.45`"),
            ],
            "answer": "`(a) 2/3`, `(b) 3/10`, `(c) 9/20`",
            "check": "`P(Cycle \u2229 Early) / P(Early) = (36/120) / (80/120) = 36/80 = 9/20` \u2713!",
        },
        {
            "title": "Medical Screening Bayes Tree (`Sensitivity & Specificity`)",
            "problem": "`4%` of batteries from an assembly line have a micro-fault (`F`). An automated scanner flags `95%` of faulty batteries (`P(+ \u2223 F) = 0.95`) and mistakenly flags `2%` of good batteries (`P(+ \u2223 F') = 0.02`). Find `(a) P(+)` and `(b) P(F \u2223 +)` (`3` d.p.).",
            "steps": [
                ("Law of Total Probability", "`P(+) = (0.04)(0.95) + (0.96)(0.02) = 0.0380 + 0.0192 = 0.0572`"),
                ("Bayes ratio `P(F \u2229 +) / P(+)`", "`0.0380 / 0.0572 = 95 / 143 \u2248 0.664` (`66.4%`)"),
            ],
            "answer": "`(a) 0.0572`, `(b) 95/143 \u2248 0.664`",
            "check": "Even at `98%` specificity, `1/3` of flagged batteries are actually fine!",
        },
        {
            "title": "Charity Raffle Expected Profit & Fair Ticket Price",
            "problem": "A school sells `500` tickets at `$5` each for `1` grand prize of `$800`, `4` prizes of `$100`, and `10` prizes of `$20`. Find `(a)` a ticket buyer's expected net gain/loss, `(b)` the **fair** ticket price, and `(c)` the charity's total profit.",
            "steps": [
                ("Expected gross payout `E(W)`", "`800(1/500) + 100(4/500) + 20(10/500) = (800 + 400 + 200)/500 = $2.80`"),
                ("Net buyer gain & charity surplus", "`E(Net) = $2.80 - $5.00 = -$2.20` (`fair price = $2.80`); Charity raises `500 \u00d7 $2.20 = $1,100`!"),
            ],
            "answer": "`(a) -$2.20`/ticket, `(b) $2.80` fair price, `(c) $1,100` charity surplus",
            "check": "Revenue `$2,500` minus `$1,400` prizes `= $1,100` (`exact match!`) \u2713.",
        },
        {
            "title": "Proving Non-Zero Mutually Exclusive Events Cannot Be Independent!",
            "problem": "Given `P(A) = 0.3` and `P(B) = 0.4`. Find `P(A \u222a B)` if `(a)` `A, B` are mutually exclusive vs `(b)` `A, B` are independent.",
            "steps": [
                ("`(a)` Mutually exclusive (`P(A \u2229 B) = 0`)", "`P(A \u222a B) = 0.3 + 0.4 = 0.70`"),
                ("`(b)` Independent (`P(A \u2229 B) = 0.3 \u00d7 0.4 = 0.12`)", "`P(A \u222a B) = 0.3 + 0.4 - 0.12 = 0.58`"),
            ],
            "answer": "`(a) 0.70`, `(b) 0.58`",
            "check": "Crispest side-by-side contrast in probability—never mix up `0` vs `P(A)P(B)`!",
        },
        {
            "title": "`[EXTENDED]` Different-Colours Non-Replacement Quadratic!",
            "problem": "A box holds `3` Gold and `x` Silver coins (`total x + 3`). Two coins are drawn **without replacement**, and `P(one of each colour) = 1/2`. Find all possible values of `x`!",
            "steps": [
                ("Sum BOTH orders `GS + SG`!", "`[3/(x+3)][x/(x+2)] + [x/(x+3)][3/(x+2)] = 6x / ((x+3)(x+2)) = 1/2`"),
                ("Cross-multiply & factorise!", "`12x = x^2 + 5x + 6 \u21d2 x^2 - 7x + 6 = (x - 1)(x - 6) = 0 \u21d2 x = 1` **or** `x = 6`!"),
            ],
            "answer": "`x = 1` or `x = 6` (`BOTH` positive integers work!!)",
            "check": "Check `x=1` (`3G, 1S`): `2(3/4)(1/3) = 1/2` \u2713! Check `x=6` (`3G, 6S`): `2(3/9)(6/8) = 36/72 = 1/2` \u2713!!",
        },
        {
            "title": "Three-Stage Without-Replacement Conditional Question",
            "problem": "A box of `10` chocolates has `4` dark (`D`) and `6` milk (`M`). Three are eaten at random. Find `P(exactly two dark)`.",
            "steps": [
                ("Count all `3` orderings `DDM, DMD, MDD`!", "Each ordering has identical product `(4 \u00d7 3 \u00d7 6) / (10 \u00d7 9 \u00d7 8) = 72 / 720 = 1/10`!"),
                ("Multiply by `3` orderings", "`3 \u00d7 (1/10) = 3/10 = 0.30`"),
            ],
            "answer": "`3/10`",
            "check": "Notice why `DDM, DMD, MDD` have the exact same numerators `{4,3,6}` and denominators `{10,9,8}`—previewing `nCr` in MYP 5!",
        },
        {
            "title": "Set Algebra With De Morgan & Conditional Probability",
            "problem": "Given `P(A) = 0.45`, `P(B) = 0.35`, and `P(A' \u2229 B') = 0.32`, find `P(A \u2229 B)` and `P(B \u2223 A)`.",
            "steps": [
                ("By De Morgan, `P(A \u222a B) = 1 - P((A \u222a B)') = 1 - 0.32 = 0.68`", "`P(A \u2229 B) = 0.45 + 0.35 - 0.68 = 0.12`"),
                ("Compute `P(B \u2223 A)`", "`0.12 / 0.45 = 12/45 = 4/15`"),
            ],
            "answer": "`P(A \u2229 B) = 0.12`, `P(B \u2223 A) = 4/15`",
            "check": "Venn regions: `A` only `0.33`, overlap `0.12`, `B` only `0.23`, outside `0.32` (`sum = 1.00`) \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Forgetting the SECOND Ordering (`SG` Alongside `GS`!) in 'One of Each Colour'!", "work": "Wrote `(3/(x+3))(x/(x+2)) = 1/2` (`missed SG`, halving the numerator!).", "prompt": "'One Gold and one Silver' happens via **`GS` OR `SG`**!", "fix": "Double `(3x)/((x+3)(x+2)) \u2192 6x/((x+3)(x+2))`!"},
        {"title": "Equating Mutually Exclusive (`P(A \u2229 B) = 0`) With Independent (`P(A \u2229 B) = P(A)P(B)`)!", "work": "'Since `A` and `B` don't overlap, they have nothing to do with each other, so they're independent!'", "prompt": "If `A` and `B` can NEVER happen together, knowing `A` occurred forces `P(B \u2223 A) = 0` (**extreme dependence**!)!", "fix": "Disjoint `\u2260` independent!"},
        {"title": "Rounding `E(X) = $2.80` or `3.5` to an Integer Because Payouts Are Integers!", "work": "Rounded expected die roll `3.5 \u2192 4`.", "prompt": "`E(X)` is a **long-run average**, NOT a single outcome!", "fix": "Never round `E(X)` to an integer!"},
        {"title": "Forgetting to Subtract the Upfront Entry Fee `$F` When Asked for Expected NET Gain!", "work": "Reported gross `$2.80` as net gain when the ticket cost `$5.00`!", "prompt": "Net profit `= Payout - Ticket Cost`!", "fix": "`$2.80 - $5.00 = -$2.20`."},
        {"title": "Only Counting `DDM` (`1` Branch Instead of `3`: `DDM, DMD, MDD`)!", "work": "Found `(4/10)(3/9)(6/8) = 1/10` for 'two dark in `3` picks'.", "prompt": "Which pick was the milk chocolate—`1st, 2nd,` or `3rd`?", "fix": "Multiply by `3` (`DDM + DMD + MDD`)."},
        {"title": "Rejecting `x = 1` Automatically When **Both** Quadratic Roots Are Valid Integers!", "work": "Assumed one quadratic root must always be rejected.", "prompt": "In Worked Example 4, BOTH `x = 1` and `x = 6` are positive integers `\u2265 1`!", "fix": "Check domain constraints (`x \u2208 \u2124^+`); keep ALL roots that satisfy them!"},
        {"title": "Reading `P(A' \u2229 B')` as `1 - P(A \u2229 B)`!", "work": "`P(A' \u2229 B') = 1 - P(A \u2229 B)` (confused De Morgan!).", "prompt": "`A' \u2229 B' = (A \u222a B)'` (**outside the UNION**!), NOT `(A \u2229 B)'`!", "fix": "`P(A' \u2229 B') = 1 - P(A \u222a B)`."},
        {"title": "Ignoring Base Rate `P(D)` in Medical Screening (`95%` Test \u21d2 `95%` Sick)", "work": "Quoted `P(+ \u2223 D)` when asked for `P(D \u2223 +)`.", "fix": "Always build the `2`-branch `D / D'` Bayes tree!"},
    ],
    "challenge_spotlight": {
        "title": "Actuarial Science: How Insurance Companies Price `$100,000` Storm Policies Fairly + Sustainably!",
        "problem": "Each year a coastal home faces a `0.2%` (`0.002`) risk of a `$100,000` total loss and a `1.5%` (`0.015`) risk of a `$10,000` repair claim (`98.3%` `$0` claim). What is the **pure risk premium `E(Claim)`**, and what annual premium gives the insurer a `$60` operating/reserve margin per policy?",
        "hint": "`E(Claim) = 100000(0.002) + 10000(0.015) + 0(0.983)`!",
        "solution_outline": "`E(Claim) = $200 + $150 = $350`/year! Charging **`$410`/year** pools risk across `10,000` homeowners so catastrophic losses are covered while maintaining a `$60` safety reserve!",
    },
    "applications_title": "Medical Screening Protocols, Actuarial Climate Insurance, Spam Filters (`Naive Bayes`) & Quality Control",
    "idu": ("Sciences (Public Health Epidemiology) & Economics", "Designing two-stage HIV/cancer screening protocols and climate catastrophe-insurance pools."),
    "service": "Community Project: Designing transparent charity-raffle prize structures with guaranteed positive surplus (`Chapter 16`).",
    "rubrics": default_rubrics(12, "Two-Stage Medical Screening & Actuarial Storm Pool"),
    "summary": [
        "Law of Total Probability & Bayes: `P(D \u2223 +) = P(D)P(+ \u2223 D) / [P(D)P(+ \u2223 D) + P(D')P(+ \u2223 D')]`.",
        "Expected value: `E(X) = \u03a3 x_i P(X = x_i)`; Fair game `\u21d4 E(Gross) = Entry Fee` (`E(Net) = 0`).",
        "De Morgan: `(A \u222a B)' = A' \u2229 B'` and `(A \u2229 B)' = A' \u222a B'`; disjoint non-zero events are **never** independent.",
        "**`[EXTENDED]`** Algebraic non-replacement equations: count **all valid branch orders** (`GS + SG`) before solving the quadratic.",
    ],
    "glossary": [
        ("Sensitivity / Specificity", "`P(+ \u2223 D)` true-positive rate / `P(- \u2223 D')` true-negative rate of a diagnostic test."),
        ("Base-rate fallacy", "Ignoring low prior prevalence `P(D)` when interpreting a positive test."),
        ("Expected value (`E(X)`)", "Long-run theoretical mean `\u03a3 x_i p_i` of a discrete random variable."),
        ("De Morgan's laws", "Complement dualities `(A \u222a B)' = A' \u2229 B'` and `(A \u2229 B)' = A' \u222a B'`."),
    ],
    "reflections": [
        "Why does ordering a second independent test transform `P(D \u2223 +) = 16.7%` into `P(D \u2223 ++) > 79%`?",
        "How does `E(Claim) = $350` explain why insurance benefits BOTH the homeowner (avoiding ruin) AND the mutual pool?",
        "Next in Chapter 15: **`[EXTENDED]` Algorithms, Flowcharts, Eulerian Networks, Minimum Spanning Trees & Shortest Paths**!",
        "Notice how spam filters on your email (`Gmail!`) use this exact Chapter 14 Bayes formula on word frequencies!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
