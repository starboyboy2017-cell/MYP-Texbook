"""MYP 1 Chapter 6: Percentages and Introductory Ratios."""
import diagrams as D
from chapter_builder import assemble_chapter, build_answers_table
from qgen_myp1 import build_chapter_qpack

SPEC = {
    "topic_short": "percentages, multipliers and proportional ratios",
    "unit_test_min": 40,
    "meta": {
        "chapter_no": 6,
        "branch": "Number",
        "kicker": "Branch \u00b7 Number \u00b7 Proportional Equivalence",
        "title": "Percentages and Introductory Ratios",
        "title_lines": ["Percentages and", "Introductory Ratios"],
        "lead": "Standardising comparisons per hundred (`%`) and partitioning quantities by ratio (`a : b`) unlock fair taxation, discounts, scientific mixtures, and global development indicators.",
        "soi": "Comparing proportional relationships through equivalent percentages and ratios of quantity helps communities judge relative change and address inequality fairly.",
        "key_concept": "Relationships",
        "related": ["Equivalence", "Quantity", "Change"],
        "global_context": "Fairness and development",
        "lens": "inequality, difference and inclusion",
        "concept_link": "Percentages and ratios express proportional **relationships** by scaling **quantities** to a common base of `100`, making relative **change** and **equivalence** transparent.",
        "gc_link": "Through **Fairness and development** (*inequality, difference and inclusion*), proportional comparisons test whether discounts, taxes, and school budgets treat groups equitably.",
        "factual": "How do fractions, decimals, percentages, multipliers, and simplified ratios convert into equivalent comparisons of quantity?",
        "conceptual": "Why does an equal percentage increase and decrease never return a changing quantity to its original starting value?",
        "debatable": "Can percentage headlines in news reports hide inequality when the underlying base quantities are left out?",
        "objectives": [
            "Convert effortlessly among fractions, decimals, and percentages (`FDP` fluency), including `< 1%` and `> 100%`.",
            "Calculate percentages of quantities, express one quantity as a percentage of another, and apply single decimal multipliers for `%` increase/decrease.",
            "Simplify ratios (including mixed units and decimals) and connect part-to-part ratios `a : b` with part-to-whole fractions `a/(a+b)`.",
            "Solve proportional sharing and unitary scaling problems using bar models and multiplicative reasoning.",
        ],
        "opener_art": D.opener_ch06,
        "art_caption": "Proportional bar-model sharing in ratio 3 : 2 alongside percentage sector representations.",
    },
    "before_you_start": {
        "prereq_ref": "MYP 1 Chapters 4 & 5 (HCF Simplification, Fractions & Decimals)",
        "intro": "Refresh simplifying fractions via `HCF`, multiplying by `100`, and decimal multiplication before unifying percentages and ratios.",
        "diag_fn": D.bar_model,
        "diag_h": 56,
        "diag_caption": "A 5-part bar model bridges ratio 3 : 2 directly to fractions 3/5 (60%) and 2/5 (40%).",
    },
    "explore": {
        "title": "Two Stores, Two Discount Sequences\u2014Which Deal Wins?",
        "scenario": "A `$200` solar backpack is offered at **Store P** with *'Increase by `25%`, then slash `25%` off!'* vs **Store Q** with *'Two successive `12.5%` discounts'* vs **Store R** with *'Flat `25%` off'*.",
        "diag_fn": D.bar_model,
        "diag_h": 58,
        "diag_kwargs": {"parts": (("100% = $200", 4), ("+25% = +$50", 1)), "total_lbl": "Raised price = $250, then -25% of $250 = -$62.50!"},
        "diag_caption": "25% of $250 ($62.50) is larger than 25% of $200 ($50), leaving $187.50 instead of $200!",
        "steps": [
            "Calculate Store P's final price: raise `$200` by `25%` (`$250`), then subtract `25%` of `$250`. Why didn't it return to `$200`?",
            "Compute decimal multipliers: `1.25 \u00d7 0.75 = 0.9375`. What net percentage change does `0.9375` represent?",
            "Compare Store Q (`$200 \u00d7 0.875 \u00d7 0.875`) with Store R (`$200 \u00d7 0.75`). Which store is cheapest?",
            "Explain why every percentage **must** specify *'percentage of what base quantity'*.",
        ],
        "discovery": "Percentages are **multiplicative operators** (`1 \u00b1 p/100`), not additive constants! Because the second percentage acts on the **new** base, multipliers multiply (`m_1 \u00d7 m_2`) rather than add.",
    },
    "sections": [
        {
            "num": "6.1",
            "title": "Fraction\u2013Decimal\u2013Percentage (`FDP`) Equivalence",
            "crit": "A, C",
            "rel": ["Equivalence", "Representation"],
            "paragraphs": [
                "*Per cent* literally means **'out of 100'** (`p% = p/100 = 0.01p`). Hence `0.5% = 0.5/100 = 1/200 = 0.005` (tiny!) and `135% = 135/100 = 27/20 = 1.35` (exceeding one whole!).",
                "To convert any fraction or decimal into a percentage, multiply by `100%` (since `100% = 100/100 = 1`). Memorising benchmark equivalences (`1/8 = 0.125 = 12.5%`, `1/3 = 33.\u03073%`, `3/5 = 0.6 = 60%`) accelerates mental verification.",
            ],
            "table": {
                "head": ["Fraction", "Decimal", "Percentage", "Fraction", "Decimal", "Percentage"],
                "rows": [
                    ["`1/2`", "`0.5`", "`50%`", "`1/8`", "`0.125`", "`12.5%`"],
                    ["`1/4` / `3/4`", "`0.25` / `0.75`", "`25%` / `75%`", "`3/8` / `5/8`", "`0.375` / `0.625`", "`37.5%` / `62.5%`"],
                    ["`1/5` / `2/5`", "`0.2` / `0.4`", "`20%` / `40%`", "`1/3` / `2/3`", "`0.\u03073` / `0.\u03076`", "`33.\u03073%` / `66.\u03076%`"],
                ],
                "caption": "Essential FDP benchmark equivalences.",
            },
            "worked_examples": [
                {
                    "title": "FDP Conversions & Expressing A as a Percentage of B",
                    "problem": "(a) Convert `0.045` to a `%` and a simplified fraction.  (b) Express `42 minutes` as a percentage of `2 hours`.",
                    "steps": [
                        ("Part (a)", "0.045 \u00d7 100% = 4.5%;   45/1000 = 9/200", "Divide top & bottom by 5"),
                        ("Unify units in (b)", "2 hours = 120 minutes \u21d2 (42 / 120) \u00d7 100%", "Both must be in minutes!"),
                        ("Simplify & evaluate", "(7 / 20) \u00d7 100% = 35%", "Divide by HCF(42,120) = 6"),
                    ],
                    "answer": "(a) `4.5% = 9/200`;  (b) `35%`",
                },
            ],
        },
        {
            "num": "6.2",
            "title": "Percentage of a Quantity, Multipliers & Percentage Change",
            "crit": "A, D",
            "rel": ["Change", "Quantity"],
            "paragraphs": [
                "Instead of finding `p%` and adding/subtracting in two separate steps, professional mathematicians use a **single decimal multiplier**: increasing by `p%` multiplies by **`1 + p/100`**, while decreasing by `p%` multiplies by **`1 - p/100`**.",
                "To find **percentage change**, always divide the change by the **original** value: `%\text{ change} = ((New - Original) / Original) \u00d7 100%`.",
            ],
            "key_idea": ("Single-Multiplier & Percentage-Change Laws", [
                "**Increase by `18%`:** multiply by `1 + 0.18 = 1.18`.",
                "**Decrease by `18%`:** multiply by `1 - 0.18 = 0.82`.",
                "**Percentage Change:** `((New - Old) / Old) \u00d7 100%` *(never divide by `New`!)*. ",
            ]),
            "worked_examples": [
                {
                    "title": "Decimal Multipliers & Percentage Change",
                    "problem": "(a) Decrease `$360` by `15%` using a single multiplier.  (b) School recycling rose from `80 kg` to `108 kg`/week; find the percentage increase.",
                    "steps": [
                        ("Part (a) multiplier", "1 - 0.15 = 0.85 \u21d2 $360 \u00d7 0.85 = $306", "85% of $360 remains"),
                        ("Part (b) change over old", "((108 - 80) / 80) \u00d7 100% = (28 / 80) \u00d7 100% = 35%", "Divide by original 80 kg"),
                    ],
                    "answer": "(a) `$306`;  (b) `35%` increase",
                },
            ],
        },
        {
            "num": "6.3",
            "title": "Introductory Ratios: Simplifying, Units & Fraction Links",
            "crit": "A, C",
            "rel": ["Equivalence", "Relationships"],
            "paragraphs": [
                "A **ratio** `a : b` compares part to part in a definite **order** (`3 : 2 \u2260 2 : 3`). Because a ratio is a pure multiplicative comparison, both parts must first be expressed in the **same unit** (`45 cm : 1.5 m = 45 cm : 150 cm = 3 : 10`) before dividing by `HCF`.",
                "Crucially, distinguish **part-to-part** (`3 : 2` cordial to water) from **part-to-whole** (`3/(3+2) = 3/5 = 60%` cordial, **not** `3/2`!).",
            ],
            "why_it_works": (
                "Connecting Ratio `a : b` to Fractions `a/(a+b)` and `b/(a+b)`",
                "If a mixture has `a` equal parts of X and `b` equal parts of Y, the whole mixture comprises `a + b` identical parts. Therefore X constitutes `a/(a+b)` of the total and Y constitutes `b/(a+b)` of the total, summing to `(a+b)/(a+b) = 1` (`100%`).",
                D.bar_model,
                "Ratio 3 : 5 has 3 + 5 = 8 total parts, so the shares are 3/8 (37.5%) and 5/8 (62.5%).",
                {"parts": (("3 parts (3/8)", 3), ("5 parts (5/8)", 5)), "total_lbl": "Whole = 8 parts (100%)"},
            ),
            "worked_examples": [
                {
                    "title": "Simplifying Mixed-Unit & Decimal Ratios",
                    "problem": "Simplify to lowest integer form:  (a) `750 mL : 2 L`   (b) `1.2 : 0.45`.",
                    "steps": [
                        ("Convert 2 L to mL", "750 : 2,000 \u2192 divide by HCF = 250 \u2192 3 : 8", "Unit-free simplest ratio"),
                        ("Clear decimals (\u00d7100)", "120 : 45 \u2192 divide by HCF = 15 \u2192 8 : 3", "Never leave decimals in simplest integer ratio"),
                    ],
                    "answer": "(a) `3 : 8`;  (b) `8 : 3`",
                },
            ],
        },
        {
            "num": "6.4",
            "title": "Proportional Sharing & The Unitary Method",
            "crit": "A, D",
            "rel": ["Quantity", "Equivalence"],
            "paragraphs": [
                "Ratio word problems fall into three crisp structures, all transparent on a **bar model**: (1) **Total given** (`$240` shared `3:5` \u2192 `8` parts `= $240`, `1` part `= $30`); (2) **One share given** (`3` parts `= $90` \u2192 `1` part `= $30`); (3) **Difference between shares given** (`5 - 3 = 2` parts `= $60` \u2192 `1` part `= $30`)!",
                "In direct proportional scaling (recipes, currency, unit rates), the **unitary method** finds the value of **`1` unit** first (`\u00f7`), then scales to any desired quantity (`\u00d7`). *(In MYP 2 Chapters 1\u20132, we extend this to three-way ratios `a:b:c`, map scales `1:n`, and inverse proportion!)*",
            ],
            "worked_examples": [
                {
                    "title": "Sharing a Total in a Three-Part Ratio",
                    "problem": "Share `$540` of community arts funding among Drama, Choir, and Dance in the ratio `4 : 3 : 2`.",
                    "steps": [
                        ("Sum total parts", "4 + 3 + 2 = 9 equal parts", "Whole = 9 parts"),
                        ("Find 1 part", "$540 \u00f7 9 = $60 per part", "Unitary bar value"),
                        ("Multiply for each group", "Drama = 4\u00d7$60 = $240;  Choir = $180;  Dance = $120", "Check: 240+180+120 = $540"),
                    ],
                    "answer": "`$240`, `$180`, and `$120`",
                },
                {
                    "title": "Ratio Problem When Difference Between Shares Is Given",
                    "problem": "Amira and Kofi share harvested cocoa pods in the ratio `7 : 4`. Amira receives `36` more pods than Kofi. How many pods were harvested altogether?",
                    "steps": [
                        ("Equate part gap to 36", "7 - 4 = 3 parts = 36 pods \u21d2 1 part = 12 pods", "Difference = 3 parts!"),
                        ("Find total (11 parts)", "(7 + 4) \u00d7 12 = 11 \u00d7 12 = 132 pods", "Amira 84, Kofi 48; 84-48 = 36"),
                    ],
                    "answer": "`132` pods",
                },
                {
                    "title": "Unitary Scaling for Best-Buy Comparison",
                    "problem": "Jar A holds `400 g` of honey for `$5.60`; Jar B holds `650 g` for `$8.45`. Compare cost per `100 g` to determine better value.",
                    "steps": [
                        ("Unit rate for Jar A", "$5.60 \u00f7 4 = $1.40 per 100 g", "400 g = 4 \u00d7 100 g"),
                        ("Unit rate for Jar B", "$8.45 \u00f7 6.5 = $1.30 per 100 g", "650 g = 6.5 \u00d7 100 g"),
                    ],
                    "answer": "**Jar B** (`$1.30/100 g` vs `$1.40/100 g`)",
                },
            ],
        },
    ],
    "challenge_spotlight": (
        "Percentage Points vs Relative Percentage Change",
        "If solar electricity rises from `10%` of a nation's grid to `15%`, that is a **`5` percentage-point** rise, but a **`(15 - 10)/10 \u00d7 100% = 50%` relative increase**! Distinguishing the two prevents media misinterpretation.",
    ),
    "mispractice": [
        {"title": "Confusing Ratio `2 : 5` with Fraction `2/5` of the Whole", "work": ["Paint mixes red : white = 2 : 5. Fraction of red?", "2/5 of the paint is red."], "fix": "Line 2 error: total parts `= 2 + 5 = 7`, so red is `2/7` of the mixture (while red is `2/5` *of the white*)."},
        {"title": "Ignoring Different Units in Ratio Simplification", "work": ["Simplify 30 minutes : 2 hours:", "Divide by 2 \u2192 15 : 1."], "fix": "Line 2 error: convert `2 hours = 120 minutes` first \u2192 `30 : 120 = 1 : 4`."},
        {"title": "Dividing by the New Value in Percentage Change", "work": ["Price rises from $80 to $100. % increase?", "(20 / 100) \u00d7 100% = 20%."], "fix": "Line 2 error: always divide by **original** `$80`: `(20/80) \u00d7 100% = 25%`."},
        {"title": "Writing Multiplier `1.5` for a `5%` Increase", "work": ["Increase $200 by 5%:", "$200 \u00d7 1.5 = $300."], "fix": "Line 2 error: `5% = 0.05` (`1.5` is `+50%`!), so multiplier is `1.05`: `$200 \u00d7 1.05 = $210`."},
        {"title": "Adding Successive Percentages (`+10%` then `+20% = +30%`)", "work": ["Raise $100 by 10%, then by 20%:", "10% + 20% = 30% \u2192 $130."], "fix": "Line 2 error: multiply multipliers `1.10 \u00d7 1.20 = 1.32` \u2192 `$132` (`+32%`)."},
        {"title": "Using Total-Parts Method When Only One Share Is Given", "work": ["Ratio A:B = 3:5, and A receives $45. Find B:", "$45 \u00f7 8 = $5.625 \u2192 B = $28.125."], "fix": "Line 2 error: `$45` is `A`'s `3` parts (`1` part `= $15`), NOT the `8`-part total! `B = 5 \u00d7 $15 = $75`."},
        {"title": "Misconverting `0.8%` as `0.8`", "work": ["Write 0.8% as a decimal:", "0.8."], "fix": "Line 2 error: divide by `100` \u2192 `0.8 \u00f7 100 = 0.008` (`0.8` is `80%`)."},
        {"title": "Reversing Ratio Order", "work": ["18 girls and 12 boys. Ratio of boys to girls:", "18 : 12 = 3 : 2."], "fix": "Line 2 error: **boys : girls** must list boys first \u2192 `12 : 18 = 2 : 3`."},
    ],
    "applications": {
        "title": "Fair Trade Pricing, Renewable Grid Mixes, Alloys & Nutritional Labelling",
        "intro": "Every nutrition label (`% Daily Value`), municipal tax bracket, bronze/brass alloy specification, and cooperative harvest dividend relies on transparent percentage and ratio models.",
        "diag_fn": D.pie_chart,
        "diag_h": 62,
        "diag_kwargs": {"slices": (("Farmer 45%", 162), ("Processing 25%", 90), ("Logistics 20%", 72), ("Co-op Reserve 10%", 36))},
        "diag_caption": "Fair-trade cocoa revenue breakdown translated from percentages to 360\u00b0 pie sectors (1% = 3.6\u00b0).",
        "subject_links": [
            "**Individuals & Societies:** GDP growth rates, VAT/sales taxes, and demographic ratios.",
            "**Sciences:** Solution mass percentages (`% w/v`), alloy compositions, and energy efficiency `(E_{useful}/E_{in})\u00d7100%`.",
            "**Visual Arts:** Aspect ratios (`16 : 9`, `4 : 3`) and pigment mixing ratios.",
        ],
    },
    "atl_service": {
        "atl_category": "Critical Thinking & Media Literacy",
        "atl_title": "Always Ask: 'Percentage of What Base?'",
        "atl_text": "Whenever you read an advertisement (*'Up to 50% more!'*) or news headline (*'Risk doubles by 100%!'*), identify the **original base value**. Doubling a `0.01%` risk to `0.02%` is a `100%` relative rise, yet only a `0.01` percentage-point change!",
        "service_title": "Fair-Pricing & Bulk-Unit-Cost Consumer Guide",
        "service_text": "Survey staple foods at local shops, compute unit prices per `100 g` or `1 L`, and design a pocket consumer literacy card helping families spot genuine bulk savings versus deceptive packaging.",
    },
    "close": {
        "summary": [
            "`p% = p/100`; convert any fraction/decimal to `%` by multiplying by `100%`.",
            "Single multipliers: `+p% \u2192 \u00d7(1 + p/100)`; `-p% \u2192 \u00d7(1 - p/100)`.",
            "Percentage change `= ((New - Original) / Original) \u00d7 100%`.",
            "Ratios `a : b` require identical units before dividing by `HCF`; in `a : b`, the fractional shares of the whole are `a/(a+b)` and `b/(a+b)`.",
            "Bar models unify total-given, one-share-given, and difference-given ratio problems.",
        ],
        "glossary": [
            ["Percentage (`%`)", "A proportion standardised out of `100` (`p% = p/100`)."],
            ["Decimal multiplier", "The single factor `1 \u00b1 p/100` scaling an original amount to its new amount."],
            ["Percentage change", "Change divided by the original value, expressed out of `100%`."],
            ["Percentage point", "The arithmetic difference between two percentages (`15% - 10% = 5` percentage points)."],
            ["Ratio (`a : b`)", "An ordered multiplicative comparison of two or more quantities in identical units."],
            ["Simplest integer ratio", "An equivalent ratio `a : b` of positive integers with `HCF(a, b) = 1`."],
            ["Unitary method", "Scaling by first finding the value corresponding to `1` single unit or `1` part."],
            ["Proportional sharing", "Dividing a whole into parts proportional to a given ratio `a : b`."],
        ],
        "reflections": [
            "**Factual:** Why is `1.04` (not `1.4`) the multiplier for a `4%` increase?",
            "**Conceptual:** How are fractions, decimals, percentages, and ratios four dialects of one single language of multiplicative comparison?",
            "**Debatable:** Is a flat `15%` sales tax fair because everyone pays the same percentage, or unfair because low-income households spend a higher fraction of income on essentials?",
        ],
        "next_note": "Having completed the **Number** branch for Year 1, **Chapter 7 (*Patterns, Sequences and Generalisation*)** launches **Algebra** by turning numerical patterns into general rules `u_n`.",
    },
}

_QPACK = build_chapter_qpack(6)
ANSWERS = build_answers_table(SPEC, _QPACK)
GLOSSARY = SPEC["close"]["glossary"]


def build(bk):
    assemble_chapter(bk, SPEC, _QPACK)
