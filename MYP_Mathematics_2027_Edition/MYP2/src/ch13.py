"""MYP Mathematics 2 — Chapter 13: Sample-Space Grids, Tree Diagrams and Probability Simulations."""
import diagrams as D
from qgen_myp2 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 13,
    "branch": "Statistics and Probability",
    "unit_title": "Compound Chance, Trees & Monte Carlo Simulation",
    "title": "Venn Diagrams, Two-Way Tables, Sample-Space Grids, Tree Diagrams and Experimental Probability",
    "kicker": "PROBABILITY  \u00b7  SAMPLE GRIDS, TREE DIAGRAMS & SIMULATIONS",
    "key_concept": "Logic",
    "related_concepts": "Systems, Models, Validity",
    "global_context": "Identities and relationships",
    "exploration": "personal efficacy and agency",
    "soi": "Structuring compound chance systems through Venn tables, grids, and tree models strengthens valid reasoning and personal agency.",
    "factual": "How do two-set Venn diagrams, two-way tables, sample-space grids, tree diagrams, and simulations compute compound probabilities?",
    "conceptual": "Why does logical multiplication along tree branches (`AND`) pair with addition across mutually exclusive paths (`OR`) in multi-stage models?",
    "debatable": "How many experimental trials are enough before empirical relative frequency validly challenges an assumed theoretical model?",
    "concept_link": "Tree and Venn **models** apply multiplicative and additive **logic** to multi-stage **systems**, testing the **validity** of intuition against simulation.",
    "gc_link": "Linked to **Identities and relationships** (*personal efficacy and agency*), clear probabilistic reasoning helps young people make confident, evidence-based choices.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (AND-multiply vs OR-add) & Research (Monte Carlo simulation design)",
    "intro": (
        "Closing *MYP Mathematics 2*, Chapter 13 steps up from MYP 1's single-stage experiments to **compound "
        "two- and three-stage experiments**: systematic **2D sample-space grids** (`m \u00d7 n` outcomes), **independent "
        "events** (`P(A \u2229 B) = P(A) \u00d7 P(B)`), **probability tree diagrams** (`multiply along branches, add between "
        "exclusive paths`), the `'at least one'` complement shortcut (`1 - P(none)`), and **Monte Carlo simulations**."
    ),
    "objectives": [
        "Construct 2D sample-space grids (`m \u00d7 n` cells) for two-dice, two-spinner, and coin-spinner experiments.",
        "Distinguish **mutually exclusive** events (`P(A \u222a B) = P(A) + P(B)`) from **independent** events (`P(A \u2229 B) = P(A) \u00d7 P(B)`).",
        "Draw and calculate compound probabilities from two-stage **tree diagrams** (with replacement / independent trials, plus previewing without replacement!).",
        "Use `P(at least one) = 1 - P(none)` and design random-digit **Monte Carlo simulations**.",
    ],
    "prior": "MYP 1 Chapters 12 & 14 (Single-stage probability, complements & Venn diagrams) and MYP 1 Chapter 5 (Fraction multiplication)",
    "warmup_diag": lambda c, x, y, w, h: D.tree_diagram(c, x, y, w, h, s1=(("R", "2/5"), ("B", "3/5")), s2_top=(("R", "2/5"), ("B", "3/5")), s2_bot=(("R", "2/5"), ("B", "3/5"))),
    "warmup_diag_h": 68,
    "explore": {
        "title": "Why Is Sum `7` Six Times More Likely Than Sum `12` on Two Fair Dice?",
        "intro": "A friend claims: *'Two dice can sum to `2, 3, 4, \u2026, 12` (`11` totals), so `P(sum = 7) = 1/11` and `P(sum = 12) = 1/11`!'*",
        "steps": [
            "Draw the `6 \u00d7 6` sample-space grid where rows are Red Die (`1..6`) and columns are Blue Die (`1..6`): how many equally likely ordered pairs `(r, b)` exist?",
            "Circle every cell summing to `7`: `(1,6), (2,5), (3,4), (4,3), (5,2), (6,1)` (`6` cells) vs `(6,6)` (`1` cell)!",
            "Explain why `(2, 5)` and `(5, 2)` are **two distinct cells**, whereas `(6, 6)` is **one single cell**.",
        ],
        "conjecture": "Ordered pairs `(r, b)` on an `m \u00d7 n` grid are equally likely (`1/36` each), NOT collapsed sums: `P(sum = 7) = 6/36 = 1/6`, whereas `P(sum = 12) = 1/36`!",
    },
    "sections": [
        {
            "num": "13.1",
            "title": "Two-Dimensional Sample-Space Grids (`m \u00d7 n` Outcomes)",
            "Badge": "CRITERION A, C  \u2666  SYSTEMS  \u2666  ENUMERATION",
            "paragraphs": [
                "When Stage 1 has `m` equally likely outcomes and Stage 2 has `n` equally likely outcomes, the **Multiplication Principle** produces `m \u00d7 n` equally likely ordered pairs `(x, y)` in a rectangular grid.",
                "Colouring the dice in your head (*Red Die, Blue Die*) instantly prevents the classic trap of counting `{3, 4}` once instead of twice (`(3, 4)` and `(4, 3)`).",
            ],
            "key_terms": [
                ("Independent events", "Occurrence of `A` does not alter `P(B)`: `P(A \u2229 B) = P(A) \u00d7 P(B)`."),
                ("Tree diagram", "Branching diagram where probabilities along a branch **multiply** (`AND`) and separate end-paths **add** (`OR`)."),
            ],
        },
        {
            "num": "13.2",
            "title": "Independent Events (`AND \u2192 \u00d7`) vs Mutually Exclusive (`OR \u2192 +`)",
            "Badge": "CRITERION A, C  \u2666  LOGIC  \u2666  LAWS",
            "paragraphs": [
                "Two events `A` and `B` are **independent** when knowing `A` happened leaves `P(B)` completely unchanged (e.g., rolling a die twice, or drawing **with replacement**): **`P(A and B) = P(A) \u00d7 P(B)`**.",
                "Do NOT confuse *independent* with *mutually exclusive*! Two events with non-zero probabilities **cannot be both**: if `A` and `B` are mutually exclusive, knowing `A` occurred forces `P(B)` down to **`0`** (extreme dependence!).",
            ],
            "why_title": "Why Do Branch Probabilities Multiply (`2/5 \u00d7 3/4`)?",
            "why_body": "Think of `1` unit square of probability area: `A` claims `2/5` of the width, and within that column `B` claims `3/4` of the height\u2014their intersection rectangle has area `(2/5) \u00d7 (3/4) = 6/20` (`3/4` **of** `2/5`)!",
        },
        {
            "num": "13.3",
            "title": "Probability Tree Diagrams & the `'At Least One'` Complement Shortcut",
            "Badge": "CRITERION A, B  \u2666  SYSTEMS  \u2666  TREES",
            "paragraphs": [
                "Every set of branches leaving **one node** must sum to **`1`**, and all `2^k` terminal path probabilities at the right edge must also sum to **`1`**! Multiply horizontally **along** branches (`AND`); add vertically **between** desired terminal paths (`OR`).",
                "Whenever a question asks for **`P(at least one success)`** across `n` stages, subtract the single `'all fail'` branch from `1`: **`P(\u2265 1) = 1 - P(none)`**!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.tree_diagram(c, x, y, w, h, s1=(("Win", "0.7"), ("Loss", "0.3")), s2_top=(("Win", "0.7"), ("Loss", "0.3")), s2_bot=(("Win", "0.7"), ("Loss", "0.3"))),
                "h": 70,
                "cap": "Two-stage tree diagram: P(at least 1 Win) = 1 - P(LL) = 1 - 0.09 = 0.91.",
            },
        },
        {
            "num": "13.4",
            "title": "Previewing Without-Replacement Trees & Monte Carlo Simulations",
            "Badge": "CRITERION C, D  \u2666  MODEL  \u2666  SIMULATION",
            "paragraphs": [
                "Notice what changes if a drawn marble is **NOT replaced**: both the total denominator (`N \u2192 N - 1`) and the chosen colour's count drop by `1` on Stage 2 (previewing MYP 3 conditional probability!).",
                "When multi-stage systems grow complex, scientists run **Monte Carlo simulations**: assign random digits `0\u20139` (or `00\u201399`) in exact proportion to each outcome's probability and run hundreds of simulated trials!",
            ],
        },
        {
            "num": "13.5",
            "title": "Two-Set Venn Probability, Two-Way Tables & Relative-Frequency Convergence",
            "Badge": "CRITERION A, C, D  \u2666  REPRESENTATION  \u2666  VENN & CONVERGENCE",
            "paragraphs": [
                "\u2022 **Two-Set Venn & Two-Way Table Probability:** divide favourable region count by `n(U)`, using **`P(A \u222a B) = P(A) + P(B) - P(A \u2229 B)`** so the overlap is never counted twice!\n"
                "\u2022 **Experimental Relative Frequency (`f / n`) & Law of Large Numbers:** over `n` trials, relative frequency `f / n` fluctuates wildly at small `n = 10` but **stabilises toward theoretical probability `p` as `n` grows large** (`and expected count in N trials = N \u00d7 p`)!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.rel_freq_graph(c, x, y, w, h),
                "h": 58,
                "cap": "Relative frequency settling toward theoretical probability as trial count n increases.",
            },
        },
    ],
    "worked_examples": [
        {
            "title": "Two-Dice Product Sample-Space Grid",
            "problem": "Two fair `1\u20136` dice are rolled and their scores are **multiplied**. Find `P(product \u2265 20)` and `P(product is odd)`.",
            "steps": [
                ("Count cells `\u2265 20` out of `36`", "`(4,5),(4,6),(5,4),(5,5),(5,6),(6,4),(6,5),(6,6)` = `8` cells \u2192 `8/36 = 2/9`"),
                ("Odd product requires BOTH dice odd (`3/6 \u00d7 3/6`)", "`9/36 = 1/4`"),
            ],
            "answer": "`P(\u2265 20) = 2/9`; `P(odd product) = 1/4`",
            "check": "`3/4` of all products are even because just *one* even factor makes the product even!",
        },
        {
            "title": "Independent Two-Stage Tree Diagram",
            "problem": "Amara catches the bus (`P(late) = 0.2`) and then a train (`P(late) = 0.1`), independently. Find `(a) P(both on time)` and `(b) P(late on exactly one leg)`.",
            "steps": [
                ("Part (a) `P(On, On)`", "`0.8 \u00d7 0.9 = 0.72`"),
                ("Part (b) `P(Late, On) + P(On, Late)`", "`(0.2 \u00d7 0.9) + (0.8 \u00d7 0.1) = 0.18 + 0.08 = 0.26`"),
            ],
            "answer": "`(a) 0.72`, `(b) 0.26`",
            "check": "Add `P(both late) = 0.2 \u00d7 0.1 = 0.02`: `0.72 + 0.26 + 0.02 = 1.00` \u2713!",
        },
        {
            "title": "Three-Trial 'At Least One' Complement Shortcut",
            "problem": "A germination seed has `0.8` probability of sprouting. Three seeds are planted independently. Find `P(at least one sprouts)`.",
            "steps": [
                ("Find `P(none sprout) = P(F, F, F)`", "`0.2 \u00d7 0.2 \u00d7 0.2 = 0.008`"),
                ("Subtract from `1`", "`1 - 0.008 = 0.992` (`99.2%`!)"),
            ],
            "answer": "`0.992`",
            "check": "Adding `7` separate branches out of `8` gives the exact same `0.992` in `10\u00d7` the time!",
        },
        {
            "title": "With Replacement vs Without Replacement Contrast",
            "problem": "A box holds `3` Gold and `2` Silver coins (`5` total). Two coins are drawn. Compare `P(both Gold)` (a) **with** replacement vs (b) **without** replacement.",
            "steps": [
                ("With replacement (`5` stays `5`)", "`(3/5) \u00d7 (3/5) = 9/25 = 0.36`"),
                ("Without replacement (`3/5` then `2/4` left!)", "`(3/5) \u00d7 (2/4) = 6/20 = 3/10 = 0.30`"),
            ],
            "answer": "With replacement `9/25` (`0.36`); Without replacement `3/10` (`0.30`)",
            "check": "Removing `1` Gold coin lowers the second Gold chance from `60%` to `50%` \u2713.",
        },
        {
            "title": "Designing & Scoring a Random-Digit Simulation",
            "problem": "Rain falls on `30%` of days. Using digits `0, 1, 2` = Rain and `3\u20139` = Dry, interpret the `5` simulated `3`-day weekends: `418, 027, 953, 601, 224` to estimate `P(at least 1 rainy day)`.",
            "steps": [
                ("Score each `3`-digit block for presence of `0, 1,` or `2`", "`418` (`1`=Rain \u2713), `027` (`0,2` \u2713), `953` (Dry \u2717), `601` (`0,1` \u2713), `224` (`2,2` \u2713)"),
                ("Relative frequency vs theory", "Simulated `= 4/5 = 0.80`; Theoretical `= 1 - 0.7^3 = 0.657` (small `n = 5` sample variance!)"),
            ],
            "answer": "Simulated `4/5 = 0.80` (theoretical `0.657`)",
            "check": "Running `n = 1,000` simulated weekends converges tightly to `0.657` \u2713.",
        },
        {
            "title": "Natural-Frequency Cohort Tree (Diagnostic Screening)",
            "problem": "`5%` of components have a micro-crack. An ultrasonic scanner detects `96%` of cracked parts, and falsely flags `2%` of good parts. Out of `10,000` parts, how many flagged parts are genuinely cracked?",
            "steps": [
                ("Split `10,000` into `500` Cracked & `9,500` Good", "True positives `= 0.96 \u00d7 500 = 480`; False positives `= 0.02 \u00d7 9,500 = 190`"),
                ("Divide true positives by all flagged (`480 + 190`)", "`480 / 670 = 48/67 \u2248 71.6%`"),
            ],
            "answer": "`48/67 \u2248 71.6%` (`480` out of `670` flagged parts)",
            "check": "Natural frequencies turn tricky conditional rates into elementary counting!",
        },
        {
            "title": "Two-Set Venn Diagram Probability",
            "problem": "In a class of `30` students, `18` study French (`F`), `14` study Spanish (`S`), and `5` study neither. Find `n(F \u2229 S)` and `P(French only)`.",
            "steps": [
                ("Union `n(F \u222a S) = 30 - 5 = 25`", "`n(F \u2229 S) = 18 + 14 - 25 = 7`"),
                ("French only `= 18 - 7 = 11`", "`P(French only) = 11 / 30`"),
            ],
            "answer": "`n(F \u2229 S) = 7`; `P(French only) = 11/30`",
            "check": "Regions `11 + 7 + 7 + 5 = 30` \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Adding Along Tree Branches Instead of Multiplying!", "work": "`P(Heads and Heads) = 0.5 + 0.5 = 1.0` (guaranteed two Heads?!).", "prompt": "Can two coin tosses be `100%` certain to land `HH`?!", "fix": "Multiply along branches (`AND`): `0.5 \u00d7 0.5 = 0.25`."},
        {"title": "Forgetting Both Orderings `RB` and `BR` for 'One of Each'!", "work": "`P(one Red, one Blue) = P(RB) = (2/5)(3/5) = 6/25`.", "prompt": "What about Blue first, THEN Red (`BR`)?", "fix": "Add **both** exclusive paths `P(RB) + P(BR) = 6/25 + 6/25 = 12/25`!"},
        {"title": "Counting `(3, 5)` and `(5, 3)` as One Outcome on Two Dice", "work": "Listed `21` unordered pairs on two dice.", "prompt": "Are `(Red=3, Blue=5)` and `(Red=5, Blue=3)` equally likely to `(Red=4, Blue=4)`?", "fix": "Always use the full **`36`-cell ordered grid** (`(3,5)` + `(5,3)` = `2/36`, `(4,4)` = `1/36`)."},
        {"title": "Assuming Faulty Redundant Backups Are Independent When Sharing Power!", "work": "Multiplied `0.05 \u00d7 0.05` when both servers plug into the **same** wall breaker.", "prompt": "If the breaker trips, do both fail together?", "fix": "`P(A \u2229 B) = P(A)P(B)` requires genuine physical **independence**."},
        {"title": "Confusing Mutually Exclusive (`P(A\u2229B)=0`) With Independent (`P(A\u2229B)=P(A)P(B)`)", "work": "'Rolling `2` and rolling `5` on one roll are independent so `P(both) = 1/36`'.", "prompt": "Can one single die show `2` AND `5` simultaneously?", "fix": "On **one** roll they are **mutually exclusive** (`P(2 \u2229 5) = 0`)!"},
        {"title": "Computing `P(At Least One)` as `1 - P(All Succeed)`!", "work": "`P(\u2265 1 win) = 1 - P(all win)`.", "prompt": "What is the exact logical opposite of 'at least `1` win'?", "fix": "**Zero wins** (`all lose`): `P(\u2265 1 win) = 1 - P(no wins)`!"},
        {"title": "Keeping Denominator `10` on Second Draw *Without* Replacement", "work": "`(4/10) \u00d7 (3/10)` when sweets are eaten!", "prompt": "How many sweets remain in the bag after eating `1`?", "fix": "`9` sweets remain: `(4/10) \u00d7 (3/9)`."},
        {"title": "Branches From a Node Not Summing to `1`", "work": "Top branch `0.65`, bottom branch `0.45` (`sum = 1.10`!).", "prompt": "Check every node before multiplying!", "fix": "Complement branch `= 1 - 0.65 = 0.35`."},
    ],
    "challenge_spotlight": {
        "title": "The Birthday Surprise Preview (3 People in a 4-Season Year!)",
        "problem": "Three strangers meet. Assuming all `4` birth seasons (Spring, Summer, Autumn, Winter) are equally likely (`1/4` each) and independent, what is the probability that **at least two** of them were born in the **same season**?",
        "hint": "Use the complement `1 - P(all 3 born in DIFFERENT seasons)`: `1`st person can have any season (`4/4`), `2`nd has `3/4` choices left, `3`rd has `2/4`!",
        "solution_outline": "`P(all different) = (4/4) \u00d7 (3/4) \u00d7 (2/4) = 24/64 = 3/8`. Hence `P(at least two share a season) = 1 - 3/8 = 5/8 = 62.5%`! (With `365` days, just `23` people exceed `50%`!)",
    },
    "applications_title": "Redundant Safety Engineering, Medical Screening Trees, Genetics Punnett Grids & Monte Carlo Risk",
    "idu": ("Sciences (Biology — Mendelian Genetics)", "Recognising `2 \u00d7 2` Punnett squares (`Aa \u00d7 Aa \u2192 1/4 AA, 1/2 Aa, 1/4 aa`) as exact two-stage probability sample-space grids!"),
    "service": "Explaining vaccination herd-protection and medical screening test accuracy using clear `1,000`-person frequency trees.",
    "rubrics": default_rubrics(12, "Hospital Backup Reliability & Malaria Screening Tree"),
    "summary": [
        "An `m \u00d7 n` sample-space grid has `mn` equally likely ordered pairs.",
        "Independent events: `P(A \u2229 B) = P(A) \u00d7 P(B)`; Mutually exclusive: `P(A \u222a B) = P(A) + P(B)`.",
        "Tree diagrams: **multiply** along branches (`AND`), **add** between exclusive terminal paths (`OR`).",
        "Complement shortcut: `P(at least 1) = 1 - P(none)`.",
    ],
    "glossary": [
        ("Sample-space grid", "Rectangular `m \u00d7 n` array listing every ordered pair of a two-stage experiment."),
        ("Independent events", "Events where `P(A \u2229 B) = P(A) \u00d7 P(B)`."),
        ("Probability tree diagram", "Multi-stage branching diagram multiplying along paths and summing across outcomes."),
        ("With vs without replacement", "Returning vs keeping drawn items (preserving vs altering Stage-2 probabilities)."),
        ("Monte Carlo simulation", "Estimating complex probabilities via repeated random-number trials."),
    ],
    "reflections": [
        "Why does `P(\u2265 1) = 1 - P(none)` save so much work on `3`-, `4`-, and `10`-stage trees?",
        "How are biology's `Aa \u00d7 Aa` Punnett squares and two-coin sample-space grids mathematically identical?",
        "Why did `10,000`-person natural-frequency trees make false-positive medical tests crystal clear?",
        "Looking ahead to *MYP Mathematics 3*, how are you ready for standard form, surds, quadratics, Pythagoras, right-triangle trigonometry, and conditional probability?",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
