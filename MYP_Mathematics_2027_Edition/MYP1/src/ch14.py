"""MYP 1 Chapter 14: Chance and Introductory Probability."""
import diagrams as D
from chapter_builder import assemble_chapter, build_answers_table
from qgen_myp1 import build_chapter_qpack

SPEC = {
    "topic_short": "theoretical probability, relative frequency and expected counts",
    "unit_test_min": 40,
    "meta": {
        "chapter_no": 14,
        "branch": "Statistics and Probability",
        "kicker": "Branch \u00b7 Statistics & Prob \u00b7 Quantifying Uncertainty",
        "title": "Chance, Sample Spaces and Introductory Probability",
        "title_lines": ["Chance, Sample Spaces and", "Introductory Probability"],
        "lead": "While no one can predict a single raindrop or a single die roll, rigorous probability models predict long-run patterns with astonishing precision.",
        "soi": "Probability models link long-run empirical patterns to theoretical relationships, supporting valid everyday lifestyle choices under uncertainty.",
        "key_concept": "Relationships",
        "related": ["Models", "Patterns", "Validity"],
        "global_context": "Identities and relationships",
        "lens": "health and well-being; lifestyle choices",
        "concept_link": "Comparing theoretical **models** with experimental **patterns** tests the **validity** of chance **relationships** as trial counts grow.",
        "gc_link": "Anchored in **Identities and relationships** (*health and well-being; lifestyle choices*), understanding everyday risk helps students evaluate safety, sport, and game fairness.",
        "factual": "How are sample spaces, theoretical probabilities, complementary events, and experimental relative frequencies calculated on the `0` to `1` scale?",
        "conceptual": "How can single random outcomes remain unpredictable while long-run frequency patterns converge toward a valid probability model?",
        "debatable": "Do probability models empower wiser health and lifestyle choices, or do people naturally trust personal stories over mathematical risk?",
        "objectives": [
            "Position events on the `[0, 1]` probability scale and express probabilities equivalently as fractions, decimals, and percentages.",
            "List finite sample spaces `S`, compute `P(A) = n(A)/n(S)` for equally likely outcomes, and apply `P(A') = 1 - P(A)`.",
            "Extract probabilities accurately from Venn diagrams, spinners, and two-way contingency tables.",
            "Calculate experimental relative frequency, estimate expected frequencies `E = N \u00d7 P(A)`, and evaluate game fairness.",
        ],
        "opener_art": D.opener_ch12,
        "art_caption": "Six-sector probability spinner alongside long-run relative frequency convergence to 0.5.",
    },
    "before_you_start": {
        "prereq_ref": "MYP 1 Chapters 5, 6 & 12 (Fractions, FDP Equivalence & Venn Sets)",
        "intro": "Activate your fraction simplification (`HCF`), `1 - p` subtraction, and Chapter 12 set counts `n(A)` and `n(U)`.",
        "diag_fn": D.prob_scale,
        "diag_h": 54,
        "diag_caption": "Every valid probability P(A) satisfies 0 \u2264 P(A) \u2264 1 (0% to 100%).",
    },
    "explore": {
        "title": "Order Emerging From Chaos \u2014 The Law of Large Numbers",
        "scenario": "Toss a fair coin `10` times: you might easily see `7` Heads (`0.70`)! Now continue to `50`, `200`, and `1,000` tosses and plot the running proportion of Heads.",
        "diag_fn": D.rel_freq_graph,
        "diag_h": 62,
        "diag_kwargs": {"trials": (10, 20, 40, 60, 80, 100), "freqs": (0.70, 0.60, 0.55, 0.48, 0.51, 0.50), "target": 0.5},
        "diag_caption": "Short-run wild swings dampen systematically toward P(Head) = 0.5 as trial count N grows.",
        "steps": [
            "Observe why `7/10 = 0.70` in `10` tosses does **not** prove a coin is biased.",
            "Compare the deviation from `0.50` at `N = 10` (`+0.20`) versus `N = 100` (`0.00\u20130.03`).",
            "If an asymmetrical thumbtack lands point-up `142` times in `200` drops, can symmetry tell us `P(point-up)`? What is our best estimate?",
            "Predict approximately how many times the thumbtack lands point-up in `1,000` drops.",
        ],
        "discovery": "By Jacob Bernoulli's **Law of Large Numbers** (1713), as independent trials `N` increase, experimental **relative frequency `f / N`** settles closer and closer to the true underlying probability `P(A)`!",
    },
    "sections": [
        {
            "num": "14.1",
            "title": "The `[0, 1]` Probability Scale, Sample Spaces & Equally Likely Outcomes",
            "crit": "A, C",
            "rel": ["Models", "Representation"],
            "paragraphs": [
                "The **sample space `S`** of a random experiment is the set of all possible elementary outcomes, and an **event `A \u2286 S`** is any subset of `S`. Every probability satisfies **`0 \u2264 P(A) \u2264 1`**, with `P(\u2205) = 0` (**impossible**) and `P(S) = 1` (**certain**). *(Never write a probability as a ratio `1 : 4`\u2014always write a fraction `1/4`, decimal `0.25`, or percentage `25%`!)*",
                "When symmetry guarantees that all `n(S)` outcomes in `S` are **equally likely** (a balanced die, well-shuffled cards, equal-angle spinner sectors), **theoretical probability** is **`P(A) = n(A) / n(S)`**.",
            ],
            "did_you_know": ("Cowrie Shells, Astragali & the Pascal\u2013Fermat Letters (1654)", "People across West Africa, Mesopotamia, and Asia played sophisticated chance games with cowrie shells and *astragali* ankle bones for millennia, before **Blaise Pascal** and **Pierre de Fermat** formalised mathematical probability in `1654`!"),
            "worked_examples": [
                {
                    "title": "Sample Space & Theoretical Probability on Numbered Cards",
                    "problem": "One card is drawn at random from `S = {1, 2, 3, \u2026, 15}`. Find:  (a) `P(multiple of 4)`   (b) `P(factor of 12)`   (c) `P(greater than 20)`.",
                    "steps": [
                        ("Identify n(S) = 15", "(a) Multiples of 4 in S: {4, 8, 12} \u21d2 P = 3/15 = 1/5", "Simplify by 3"),
                        ("Part (b) factors of 12", "{1, 2, 3, 4, 6, 12} \u21d2 P = 6/15 = 2/5", "All 6 lie inside 1..15"),
                        ("Part (c) impossible event", "No card exceeds 15 \u21d2 P(\u2205) = 0", "Zero favourable outcomes"),
                    ],
                    "answer": "(a) `1/5`;  (b) `2/5`;  (c) `0`",
                },
            ],
        },
        {
            "num": "14.2",
            "title": "Mutually Exclusive Exhaustive Events & the Complement Rule",
            "crit": "A, C",
            "rel": ["Logic", "Equivalence"],
            "paragraphs": [
                "Events `A` and `B` are **mutually exclusive** (disjoint) if they cannot occur on the same trial (`A \u2229 B = \u2205`), so **`P(A \u222a B) = P(A) + P(B)`**. If mutually exclusive outcomes cover the entire sample space (**exhaustive**), their probabilities sum to **`1`**.",
                "In particular, any event `A` and its **complement `A'`** (*'not `A`'* ) partition `S`, giving **`P(A') = 1 - P(A)`**.",
            ],
            "worked_examples": [
                {
                    "title": "Exhaustive Table With Algebraic Probabilities & Complements",
                    "problem": "A biased four-colour spinner lands on Red (`0.35`), Blue (`2k`), Green (`k`), or Yellow (`0.20`). Find `k`, `P(Blue)`, and `P(not Red)`.",
                    "steps": [
                        ("Sum exhaustive probabilities to 1", "0.35 + 2k + k + 0.20 = 1 \u21d2 3k + 0.55 = 1", "Mutually exclusive & exhaustive"),
                        ("Solve for k & P(Blue)", "3k = 0.45 \u21d2 k = 0.15 \u21d2 P(Blue) = 2(0.15) = 0.30", "Exact decimal"),
                        ("Complement of Red", "P(Red') = 1 - 0.35 = 0.65", "Faster than adding 0.30+0.15+0.20!"),
                    ],
                    "answer": "`k = 0.15`, `P(Blue) = 0.30`, `P(not Red) = 0.65`",
                },
            ],
        },
        {
            "num": "14.3",
            "title": "Probabilities From Venn Diagrams & Two-Way Contingency Tables",
            "crit": "A, C",
            "rel": ["Representation", "Systems"],
            "paragraphs": [
                "Dividing the counts in a **Venn diagram** or a **two-way table** by the grand total `N` turns set counts directly into probabilities! Notice how Chapter 12 inclusion\u2013exclusion becomes the **General Addition Rule**: **`P(A \u222a B) = P(A) + P(B) - P(A \u2229 B)`**.",
            ],
            "worked_examples": [
                {
                    "title": "Extracting Joint & Marginal Probabilities From a Two-Way Table",
                    "problem": "Among `80` hikers, `32` are Junior (`20` carry poles, `12` do not) and `48` are Senior (`30` carry poles, `18` do not). One hiker is chosen at random. Find `P(carry poles)` and `P(Junior and no poles)`.",
                    "steps": [
                        ("Total carrying poles", "20 + 30 = 50 \u21d2 P(poles) = 50/80 = 5/8", "Marginal column total / 80"),
                        ("Intersection cell", "Junior \u2229 No poles = 12 \u21d2 P = 12/80 = 3/20", "Single interior cell / 80"),
                    ],
                    "answer": "`P(poles) = 5/8`; `P(Junior \u2229 no poles) = 3/20`",
                },
                {
                    "title": "Venn Probability With Non-Empty Overlap",
                    "problem": "In a group of `50` musicians, `28` play piano (`P`), `21` play violin (`V`), and `9` play both. Find `P(P \u222a V)` and `P(neither)`.",
                    "steps": [
                        ("Apply general addition rule", "n(P \u222a V) = 28 + 21 - 9 = 40 \u21d2 P(P \u222a V) = 40/50 = 4/5", "Avoid double-counting the 9"),
                        ("Complement", "P(neither) = 1 - 4/5 = 1/5  (10/50)", "10 musicians play other instruments"),
                    ],
                    "answer": "`P(P \u222a V) = 4/5`, `P(neither) = 1/5`",
                },
            ],
        },
        {
            "num": "14.4",
            "title": "Experimental Relative Frequency, Expected Counts & Fairness",
            "crit": "A, D",
            "rel": ["Validity", "Models"],
            "paragraphs": [
                "When outcomes are **not** symmetric (weather, medical recovery, sports free-throws, weighted cones), we estimate `P(A)` empirically via **relative frequency `RF = f / N`**, always trusting the **largest available trial count `N`**.",
                "In `M` future independent trials, the **expected frequency** is **`E = M \u00d7 P(A)`** (which need not be an integer, because it represents a long-run average!). A game with entry fee `$c` and single prize `$W` won with probability `p` is **mathematically fair** when expected payout `p \u00d7 W` equals entry cost `c` (`net expectation = 0`). *(In MYP 2 Chapter 12, we extend single-stage experiments to `2`-stage sample-space grids and tree diagrams!)*",
            ],
            "worked_examples": [
                {
                    "title": "Testing Suspect Bias & Predicting Expected Occurrences",
                    "problem": "Three students test the same wooden die: Student A gets `3` sixes in `12` rolls; Student B gets `14` in `50` rolls; Student C gets `118` in `400` rolls. Whose estimate of `P(6)` is most reliable, does the die appear biased, and how many sixes are expected in `1,000` rolls?",
                    "steps": [
                        ("Compare sample sizes", "Student C has largest N = 400 \u21d2 RF = 118/400 = 0.295", "Law of Large Numbers"),
                        ("Compare against fair 1/6 \u2248 0.167", "0.295 is nearly double 0.167 over 400 rolls \u21d2 strong evidence of bias!", "Far beyond random noise"),
                        ("Expected count in 1,000 rolls", "1,000 \u00d7 0.295 = 295 sixes", "M \u00d7 RF"),
                    ],
                    "answer": "**Student C** (`0.295`); **Yes, likely biased** (`0.295 \u226b 0.167`); **`295` sixes**",
                },
                {
                    "title": "Auditing Charity Game Fairness",
                    "problem": "Players pay `$2` to spin an `8`-sector wheel (`1` Gold pays `$10`, `2` Silver pay `$3` each, `5` Blue pay `$0`). Over `80` spins, find the expected charity profit.",
                    "steps": [
                        ("Total ticket revenue", "80 \u00d7 $2 = $160", "Guaranteed intake"),
                        ("Expected prizes in 80 spins", "Gold: (1/8)\u00d780 = 10 wins \u00d7 $10 = $100;  Silver: (2/8)\u00d780 = 20 wins \u00d7 $3 = $60", "Total expected payout = $160!"),
                        ("Compare revenue & payout", "$160 - $160 = $0 (mathematically fair, so raise ticket to $3 to fund charity!)", "Critical model evaluation"),
                    ],
                    "answer": "Expected net profit `= $0` (perfectly fair game; charity earns `$0` unless rules/price adjust!)",
                },
            ],
        },
    ],
    "challenge_spotlight": (
        "The Gambler's Fallacy ('The Coin Has No Memory!')",
        "If a fair coin lands Heads `6` times in a row (`HHHHHH`), is Tails 'overdue' on toss `7`? **No!** A fair coin has zero physical memory: `P(Tails on toss 7) = 1/2` (`50%`) still! Long-run balance happens by *swamping* early streaks across thousands of future tosses, never by magical compensation.",
    ),
    "mispractice": [
        {"title": "'50-50 Because Either It Happens or It Doesn't' Fallacy", "work": ["Probability I roll a 6 on a fair die:", "Either I get a 6 or I don't \u2192 P(6) = 1/2."], "fix": "Line 2 error: `n(A)/n(S)` requires **equally likely** elementary outcomes (`1` six vs `5` non-sixes \u2192 `P(6) = 1/6`)!"},
        {"title": "Writing Probability as a Part-to-Part Ratio `2 : 5`", "work": ["2 red and 5 blue balls; P(red)?", "P(red) = 2 : 5 (or 2/5)."], "fix": "Line 2 error: total balls `= 2 + 5 = 7`, and probabilities are fractions/decimals/`%` in `[0,1]` \u2192 `P(red) = 2/7`."},
        {"title": "Accepting a Probability Greater Than `1` (or Negative)", "work": ["Calculates P(A) = 12/9 = 1.33."], "fix": "Any probability `< 0` or `> 1` is **mathematically impossible** (`n(A) \u2264 n(S)` always)\u2014instant self-check alarm!"},
        {"title": "Adding `P(A) + P(B)` When `A` and `B` Overlap!", "work": ["Draw 1..10: P(even or multiple of 3) = 5/10 + 3/10 = 8/10."], "fix": "Line 1 error: `6` is **both** even and a multiple of `3`! Subtract `P(6) = 1/10` \u2192 `7/10` (`{2,3,4,6,8,9,10}`)."},
        {"title": "Counting Unequal Spinner Sectors as Equally Likely", "work": ["Spinner has one 180\u00b0 Red sector and two 90\u00b0 Blue/Green sectors: P(Red) = 1/3."], "fix": "Line 1 error: weight by **central angle** `180\u00b0 / 360\u00b0 = 1/2`, not sector count `1/3`!"},
        {"title": "Treating Expected Frequency as a Guaranteed Exact Outcome", "work": ["Expected heads in 50 tosses = 25, so getting 28 proves bias."], "fix": "`E = 25` is the **long-run average** across many `50`-toss experiments; natural random fluctuation around `25` (`21\u201329`) is completely normal!"},
        {"title": "Averaging Unweighted Small & Large Sample Relative Frequencies", "work": ["10 trials give 0.60, 190 trials give 0.40 \u2192 overall RF = (0.60+0.40)/2 = 0.50."], "fix": "Pool raw successes and total trials: `(6 + 76) / (10 + 190) = 82 / 200 = 0.41`!"},
        {"title": "Including `1` Among Prime Outcomes on a Die", "work": ["Fair 1\u20136 die: primes are {1, 2, 3, 5} \u2192 P(prime) = 4/6."], "fix": "`1` is **not** prime! Primes on a standard die are `{2, 3, 5}` \u2192 `P(prime) = 3/6 = 1/2`."},
    ],
    "applications": {
        "title": "Meteorology, Insurance Actuarial Pools, Quality Control & Genetics",
        "intro": "When a weather app reports a *'`70%` chance of rain'*, it means that on `70%` of historical days with matching atmospheric conditions, measurable rain fell at your location\u2014blending massive observational datasets with relative-frequency modelling.",
        "diag_fn": D.spinner,
        "diag_h": 62,
        "diag_kwargs": {"sectors": ("Win", "Lose", "Lose", "Bonus", "Lose", "Win", "Lose", "Lose")},
        "diag_caption": "Eight-sector fair game wheel: P(Win) = 2/8 = 1/4, P(Bonus) = 1/8, P(Lose) = 5/8.",
        "subject_links": [
            "**Sciences (Biology & Physics):** Mendelian Punnett squares (`1/4, 1/2, 3/4` genotype probabilities) and radioactive decay.",
            "**Individuals & Societies:** Actuarial insurance risk pooling and flood return periods (`1-in-100-year` `P = 0.01`/yr).",
            "**Physical & Health Education:** Sports analytics free-throw/penalty conversion rates.",
        ],
    },
    "atl_service": {
        "atl_category": "Critical Thinking & Affective Skills",
        "atl_title": "Distinguishing Skill, Luck & Long-Run Expectation",
        "atl_text": "Probability literacy protects you from commercial lottery/micro-transaction traps (*loot boxes* with `0.5%` drop rates!) by teaching you to compute expected cost before spending money.",
        "service_title": "Transparent Charity Carnival Booth & Probability Literacy Stall",
        "service_text": "Design a school charity game with openly posted theoretical probabilities, expected payouts, and exact percentage of every ticket dedicated to your chosen community cause!",
    },
    "close": {
        "summary": [
            "Every probability obeys `0 \u2264 P(A) \u2264 1`; for equally likely outcomes, `P(A) = n(A) / n(S)`.",
            "**Complement Rule:** `P(A') = 1 - P(A)`; exhaustive mutually exclusive outcomes sum to `1`.",
            "**General Addition Rule:** `P(A \u222a B) = P(A) + P(B) - P(A \u2229 B)`.",
            "**Relative Frequency:** `RF = f / N` converges toward `P(A)` as `N` grows large; **Expected count:** `E = M \u00d7 P(A)`.",
        ],
        "glossary": [
            ["Sample space (`S`)", "The set of all possible outcomes of a random experiment."],
            ["Event (`A`)", "Any subset `A \u2286 S` of outcomes of interest."],
            ["Equally likely", "Outcomes having identical chances of occurring by physical symmetry."],
            ["Theoretical probability", "`P(A) = n(A) / n(S)` deduced from symmetric sample-space structure."],
            ["Mutually exclusive", "Events with `A \u2229 B = \u2205` that cannot happen simultaneously."],
            ["Exhaustive events", "A set of events whose union covers the entire sample space `S`."],
            ["Relative frequency", "Experimental ratio `f / N` of observed occurrences to total trials."],
            ["Expected frequency", "Predicted long-run average count `E = M \u00d7 P(A)` across `M` trials."],
        ],
        "reflections": [
            "**Factual:** Why is `P(A') = 1 - P(A)` often dramatically faster than counting `A'` directly?",
            "**Conceptual:** How do Chapters 5 (fractions), 6 (percentages), and 11 (sets) unite inside Chapter 12 probability?",
            "**Debatable:** Should video games sold to under-18s be legally required to display exact fractional probabilities on every randomised reward?",
        ],
        "next_note": "Congratulations on completing all `12` chapters of ***MYP Mathematics 1***! Test your cross-branch mastery on the **4 Cumulative Reviews** and **2 Full Mock Examinations** next, before advancing directly into ***MYP Mathematics 2*** (starting with `3`-part ratios, map scales, and direct/inverse proportion)!",
    },
}

_QPACK = build_chapter_qpack(14)
ANSWERS = build_answers_table(SPEC, _QPACK)
GLOSSARY = SPEC["close"]["glossary"]


def build(bk):
    assemble_chapter(bk, SPEC, _QPACK)
