"""MYP 1 Chapter 5: Fractions, Decimals and Equivalence."""
import diagrams as D
from chapter_builder import assemble_chapter, build_answers_table
from qgen_myp1 import build_chapter_qpack

SPEC = {
    "topic_short": "fractions, decimals and equivalence",
    "unit_test_min": 40,
    "meta": {
        "chapter_no": 5,
        "branch": "Number",
        "kicker": "Branch \u00b7 Number \u00b7 Rational Equivalence",
        "title": "Fractions, Decimals and Rational Operations",
        "title_lines": ["Fractions, Decimals and", "Rational Operations"],
        "lead": "Two different symbolic costumes\u2014ratios of integers `a/b` and base-10 decimal expansions\u2014reveal complementary strengths of the exact same rational numbers.",
        "soi": "In musical rhythm and craft, equivalent representations of fractional and decimal quantities reveal harmonious part-to-whole relationships.",
        "key_concept": "Relationships",
        "related": ["Equivalence", "Representation", "Quantity"],
        "global_context": "Personal and cultural expression",
        "lens": "artistry, craft, creation, beauty",
        "concept_link": "Switching between fractions and decimals uses **equivalence** of **representation** to compare part-whole **relationships** across any **quantity**.",
        "gc_link": "Grounded in **Personal and cultural expression** (*artistry, craft, creation, beauty*), fractional proportions shape musical time signatures, textiles, and ceramic glazes.",
        "factual": "How do we convert and compute with fractions and decimals, and which denominators produce terminating decimal representations?",
        "conceptual": "Why does multiplying by a reciprocal preserve the exact multiplicative relationship of dividing one fractional quantity by another?",
        "debatable": "Should modern craft, cooking, and engineering replace fractions completely with decimals, or do fractions express beauty and proportion more clearly?",
        "objectives": [
            "Generate equivalent fractions, simplify using `HCF`, and convert fluently between improper fractions and mixed numbers.",
            "Add, subtract, multiply, and divide positive and signed fractions with clear visual justifications.",
            "Convert between fractions and terminating or recurring decimals, proving termination via prime factors `{2, 5}`.",
            "Perform exact four-operation arithmetic with decimals in multi-step real-world problems.",
        ],
        "opener_art": D.opener_ch05,
        "art_caption": "Aligned equivalence fraction bars alongside a 2/3 \u00d7 3/4 rectangular area-overlap proof.",
    },
    "before_you_start": {
        "prereq_ref": "MYP 1 Chapters 1 & 4 (Decimal Place Value, HCF & LCM)",
        "intro": "Activate your `HCF` (for simplifying) and `LCM` (for common denominators) skills from Chapter 4 alongside decimal place value from Chapter 1.",
        "diag_fn": D.fraction_strip,
        "diag_h": 56,
        "diag_caption": "Multiplying numerator and denominator by k subdivides each part into k sub-parts without changing shaded length.",
    },
    "explore": {
        "title": "Folding Area Grids & Predicting Which Fractions Terminate",
        "scenario": "Fold a square sheet vertically into thirds, shade `2/3`, then fold horizontally into quarters and shade `3/4` in a contrasting direction. Next, divide `1 \u00f7 d` for denominators `d = 2, 3, 4, 5, 6, 8, 9, 10, 12, 16, 20, 25`.",
        "diag_fn": D.fraction_grid,
        "diag_h": 64,
        "diag_kwargs": {"a": (2, 3), "b": (3, 4)},
        "diag_caption": "Double-shaded region has 2\u00d73 = 6 sub-rectangles out of 3\u00d74 = 12, simplifying to 1/2.",
        "steps": [
            "Count the total small cells (`3 \u00d7 4 = 12`) and the double-shaded overlap cells (`2 \u00d7 3 = 6`) to verify `(2/3) \u00d7 (3/4) = 6/12 = 1/2`.",
            "Sort `d \u2208 {2, 3, 4, 5, 6, 8, 9, 10, 12, 16, 20, 25}` into **Terminating** vs **Recurring** decimals for `1/d`.",
            "Write the Chapter 4 prime factorisation of every denominator in the Terminating column.",
            "State a prime-factor criterion predicting whether a simplified fraction `a/b` terminates in base-10.",
        ],
        "discovery": "A simplified fraction `a/b` (`HCF(a,b)=1`) has a **terminating base-10 decimal** if and only if every prime factor of `b` belongs to **`{2, 5}`** (the prime factors of `10`), because only then can `b` scale into `10^k`!",
    },
    "sections": [
        {
            "num": "5.1",
            "title": "Equivalent Fractions, Simplest Form & Mixed Numbers",
            "crit": "A, C",
            "rel": ["Equivalence", "Representation"],
            "paragraphs": [
                "A **rational number** is any number expressible as `a/b` with integers `a, b` and `b \u2260 0`. Multiplying or dividing both numerator and denominator by any non-zero `k` multiplies the fraction by `k/k = 1`, leaving its value invariant: `a/b = (ak)/(bk)`. Dividing by `g = HCF(|a|, |b|)` yields **simplest (irreducible) form** in one step.",
                "An **improper fraction** (`|a| \u2265 |b|`, e.g., `17/5`) converts to a **mixed number** (`3 2/5`) via Euclidean division (`17 = 3\u00d75 + 2`). In multi-step multiplication, division, and algebra, improper fractions (`17/5`) are cleaner and far less error-prone than mixed numbers!",
            ],
            "did_you_know": ("Egyptian Unit Fractions & the Rhind Papyrus (1550 BCE)", "Ancient Egyptian scribe **Ahmes** wrote almost every fraction as a sum of distinct **unit fractions** `1/n` (for example, `3/4 = 1/2 + 1/4` and `2/5 = 1/3 + 1/15`), making fair bread division visually immediate!"),
            "worked_examples": [
                {
                    "title": "Simplifying via HCF & Ordering Rational Numbers",
                    "problem": "Simplify `84/126` using `HCF(84,126)`, and arrange `5/6`, `7/9`, and `13/18` in ascending order.",
                    "steps": [
                        ("Divide by HCF = 42", "84/126 = (84 \u00f7 42)/(126 \u00f7 42) = 2/3", "Irreducible since HCF(2,3)=1"),
                        ("Convert to LCD(6,9,18) = 18", "5/6 = 15/18,   7/9 = 14/18,   13/18 = 13/18", "Same unit 1/18"),
                        ("Compare numerators", "13/18 < 7/9 < 5/6", "13 < 14 < 15"),
                    ],
                    "answer": "`2/3`;  `13/18 < 7/9 < 5/6`",
                },
            ],
        },
        {
            "num": "5.2",
            "title": "Adding & Subtracting Fractions and Mixed Numbers",
            "crit": "A, C",
            "rel": ["Equivalence", "Quantity"],
            "paragraphs": [
                "You can only add or subtract quantities measured in the **same unit** (`3` metres `+ 2` centimetres `\u2260 5` of anything until converted!). Similarly, `a/b \u00b1 c/d` requires converting both fractions to their **Lowest Common Denominator** `LCD = LCM(b, d)`.",
            ],
            "key_idea": ("Fraction Addition & Subtraction Rule", [
                "Find `L = LCM(b, d)`, rewrite each fraction over `L`, add/subtract numerators while **keeping denominator `L`**, and simplify.",
                "For mixed numbers with borrowing (such as `4 1/6 - 1 3/4`), converting to improper fractions (`25/6 - 7/4 = 50/12 - 21/12 = 29/12 = 2 5/12`) avoids regrouping slips completely.",
            ]),
            "worked_examples": [
                {
                    "title": "Subtracting Mixed Numbers Cleanly",
                    "problem": "Evaluate `3 1/4 - 1 5/6 + 2/3`, giving your answer as both an improper fraction and a mixed number.",
                    "steps": [
                        ("Convert to improper fractions", "13/4 - 11/6 + 2/3", "3\u00d74+1 = 13; 1\u00d76+5 = 11"),
                        ("Use LCD(4, 6, 3) = 12", "39/12 - 22/12 + 8/12 = (39 - 22 + 8)/12 = 25/12", "Combine numerators"),
                        ("Write mixed form", "25/12 = 2 1/12", "Since 25 = 2\u00d712 + 1"),
                    ],
                    "answer": "`25/12 = 2 1/12`",
                },
            ],
        },
        {
            "num": "5.3",
            "title": "Multiplying & Dividing Fractions (Why Reciprocals Work)",
            "crit": "A, C",
            "rel": ["Relationships", "Simplification"],
            "paragraphs": [
                "Area overlap proves `(a/b) \u00d7 (c/d) = (ac)/(bd)`. Before multiplying large numbers, **cross-cancel** any common factor shared by a numerator and a denominator (`(9/14) \u00d7 (7/15) = (3/2) \u00d7 (1/5) = 3/10`).",
                "Two numbers whose product is `1` are **reciprocals** (multiplicative inverses): the reciprocal of `c/d` (`c \u2260 0`) is `d/c` because `(c/d)(d/c) = 1`.",
            ],
            "why_it_works": (
                "Algebraic Proof That `(a/b) \u00f7 (c/d) = (a/b) \u00d7 (d/c)`",
                "Write the division as a compound fraction `[(a/b)] / [(c/d)]`. Multiply top and bottom of the big fraction by `(d/c)` (multiplying by `1`!): the denominator becomes `(c/d) \u00d7 (d/c) = 1`, leaving `(a/b) \u00d7 (d/c)` on top!",
            ),
            "worked_examples": [
                {
                    "title": "Cross-Cancelling & Dividing Mixed Numbers",
                    "problem": "Calculate:  (a) `(15/28) \u00d7 (14/25)`   (b) `2 2/5 \u00f7 1 1/15`.",
                    "steps": [
                        ("Part (a) cross-cancel by 5 & 14", "(3/2) \u00d7 (1/5) = 3/10", "15\u00f75=3, 25\u00f75=5; 14\u00f714=1, 28\u00f714=2"),
                        ("Part (b) improper then reciprocal", "(12/5) \u00f7 (16/15) = (12/5) \u00d7 (15/16)", "Multiply by reciprocal 15/16"),
                        ("Cancel by 4 and 5", "(3/1) \u00d7 (3/4) = 9/4 = 2 1/4", "Exact simplified result"),
                    ],
                    "answer": "(a) `3/10`;  (b) `9/4 = 2 1/4`",
                },
            ],
        },
        {
            "num": "5.4",
            "title": "Terminating vs Recurring Decimals & Exact Decimal Operations",
            "crit": "A, B, C",
            "rel": ["Representation", "Equivalence"],
            "paragraphs": [
                "Dividing numerator by denominator (`a \u00f7 b`) either hits remainder `0` (**terminating decimal**, when simplified `b` has prime factors only in `{2, 5}`) or repeats a remainder within at most `b - 1` steps by the Pigeonhole Principle (**recurring decimal**, denoted with a dot or bar such as `5/12 = 0.41666\u2026 = 0.41\u03076`).",
                "For **decimal multiplication**, multiply the integers ignoring decimal points and place `(d_1 + d_2)` total decimal places (`0.14 \u00d7 0.3 = 0.042`, `2 + 1 = 3` places). For **decimal division**, scale dividend and divisor by `10^k` until the divisor is a whole number (`3.78 \u00f7 0.06 = 378 \u00f7 6 = 63`).",
            ],
            "worked_examples": [
                {
                    "title": "Testing Termination & Converting Recurring Decimals",
                    "problem": "Without dividing first, decide whether `21/120` and `7/18` terminate or recur, then write each as a decimal.",
                    "steps": [
                        ("Simplify 21/120 first!", "21/120 = 7/40, and 40 = 2^3 \u00d7 5 \u21d2 TERMINATES", "Cancelling 3 removed prime 3!"),
                        ("Evaluate 7/40", "7/40 = (7\u00d725)/(40\u00d725) = 175/1000 = 0.175", "Exact 3 d.p."),
                        ("Analyse 7/18", "18 = 2 \u00d7 3^2 (prime 3 remains) \u21d2 RECURS: 7 \u00f7 18 = 0.3888\u2026", "Written 0.3\u03078"),
                    ],
                    "answer": "`21/120 = 0.175` (terminates); `7/18 = 0.3888\u2026` (recurs)",
                },
                {
                    "title": "Decimal Multiplication & Integer-Divisor Scaling",
                    "problem": "Evaluate `(1.6 \u00d7 0.45) \u00f7 0.08` without a calculator.",
                    "steps": [
                        ("Multiply numerator", "16 \u00d7 45 = 720 \u2192 3 decimal places \u2192 0.720 = 0.72", "1 + 2 = 3 d.p."),
                        ("Scale division by 100", "0.72 \u00f7 0.08 = 72 \u00f7 8 = 9", "Integer divisor 8"),
                    ],
                    "answer": "`9`",
                },
                {
                    "title": "Multi-Step Remainder Fraction Modelling",
                    "problem": "A cyclist rides `2/5` of a trail before lunch and `3/4` **of the remaining distance** after lunch, leaving `9 km` for evening. Find the total trail length.",
                    "steps": [
                        ("Find post-lunch fraction", "Remaining at lunch = 3/5; afternoon = (3/4)\u00d7(3/5) = 9/20", "'of' means multiply"),
                        ("Find evening fraction", "Left = 3/5 - 9/20 = 12/20 - 9/20 = 3/20 of trail", "3/20 corresponds to 9 km"),
                        ("Unitary / reciprocal step", "Total = 9 \u00f7 (3/20) = 9 \u00d7 (20/3) = 60 km", "1/20 = 3 km \u21d2 20/20 = 60 km"),
                    ],
                    "answer": "`60 km`",
                    "diag_fn": D.bar_model,
                    "diag_h": 54,
                    "diag_kwargs": {"parts": (("Morning 8/20", 8), ("Afternoon 9/20", 9), ("9 km (3/20)", 3)), "total_lbl": "Total = 60 km"},
                },
            ],
        },
        {
            "num": "5.5",
            "title": "Combined Fraction\u2013Decimal BIDMAS & Recurring Decimal Dot Notation",
            "crit": "A, C",
            "rel": ["Equivalence", "Representation"],
            "paragraphs": [
                "When an expression mixes fractions and decimals (such as `3/8 + 0.45` or `(1.25 - 1/3) \u00d7 6`), convert to **exact fractions** whenever a recurring third/sixth/seventh appears (`since 1/3 = 0.333\u2026` loses accuracy if rounded!), and write recurring blocks compactly with over-dots (`5/12 = 0.416\u0307`, `3/11 = 0.2\u03077\u0307`).",
            ],
            "worked_examples": [
                {
                    "title": "Exact Mixed Fraction\u2013Decimal Calculation & Recurring Notation",
                    "problem": "(a) Evaluate `(1.5 - 2/3) \u00f7 0.25` exactly.  (b) Express `5/12` in recurring decimal dot notation.",
                    "steps": [
                        ("Part (a) convert 1.5 = 3/2 and 0.25 = 1/4", "(3/2 - 2/3) \u00f7 (1/4) = (9/6 - 4/6) \u00d7 4 = (5/6) \u00d7 4 = 10/3 = 3 1/3", "Zero rounding error!"),
                        ("Part (b) divide 5.000\u2026 \u00f7 12", "5 \u00f7 12 = 0.41666\u2026 = 0.416\u0307 (only digit 6 repeats!)", "Dot sits over 6 only"),
                    ],
                    "answer": "(a) `10/3` (`3 1/3`);  (b) `0.416\u0307`",
                },
            ],
        },
    ],
    "challenge_spotlight": (
        "Why `0.999\u2026 = 1` Exactly",
        "Since `1/3 = 0.333\u2026`, multiplying both sides by `3` gives `3/3 = 0.999\u2026`, i.e., `1 = 0.999\u2026`! No non-zero number can squeeze between `0.999\u2026` and `1`, so they are two representations of the exact same real number.",
    ),
    "mispractice": [
        {"title": "Adding Numerators and Adding Denominators (`1/3 + 1/4 = 2/7`)", "work": ["Calculate 1/3 + 1/4:", "(1+1)/(3+4) = 2/7."], "fix": "Line 2 error: `2/7 < 1/3`! Convert to `LCD = 12`: `4/12 + 3/12 = 7/12`."},
        {"title": "Multiplying Only Fractional Parts of Mixed Numbers", "work": ["Calculate 2 1/3 \u00d7 3 1/2:", "2\u00d73 + (1/3)\u00d7(1/2) = 6 1/6."], "fix": "Line 2 error: misses cross-products! Convert to improper fractions: `(7/3)\u00d7(7/2) = 49/6 = 8 1/6`."},
        {"title": "Inverting the Dividend Instead of the Divisor", "work": ["Calculate (3/5) \u00f7 (2/7):", "(5/3) \u00d7 (2/7) = 10/21."], "fix": "Line 2 error: invert the **second** fraction (divisor): `(3/5) \u00d7 (7/2) = 21/10 = 2 1/10`."},
        {"title": "Testing Termination Before Simplifying", "work": ["Does 6/15 terminate?", "15 = 3 \u00d7 5 has prime 3, so 6/15 recurs."], "fix": "Line 2 error: simplify first! `6/15 = 2/5 = 0.4`, which **terminates**."},
        {"title": "Decimal-Point Alignment Myth in Multiplication", "work": ["Calculate 0.3 \u00d7 0.3:", "0.9 (keeping 1 decimal place)."], "fix": "Line 2 error: `(3/10)\u00d7(3/10) = 9/100 = 0.09` (`1 + 1 = 2` decimal places)."},
        {"title": "Cancelling Across Addition (`(4 + 5)/4 = 1 + 5`)", "work": ["Simplify (4 + 5)/4:", "Cancel 4s \u2192 1 + 5 = 6."], "fix": "Line 2 error: you can cancel common **factors**, never summands! `(4+5)/4 = 9/4 = 2.25`."},
        {"title": "Writing `1/8 = 0.18`", "work": ["Convert 1/8 to a decimal:", "0.18."], "fix": "Line 2 error: `1 \u00f7 8 = 125/1000 = 0.125`, whereas `0.18 = 18/100 = 9/50`."},
        {"title": "Shifting Only One Number in Decimal Division", "work": ["Calculate 4.8 \u00f7 0.02:", "4.8 \u00f7 2 = 2.4."], "fix": "Line 2 error: multiply **both** numbers by `100`: `480 \u00f7 2 = 240`."},
    ],
    "applications": {
        "title": "Pythagorean Musical Intervals, Precision Joinery & Culinary Scaling",
        "intro": "Musical harmony was the birthplace of rational numbers: plucking `2/3` of a string raises pitch by a **perfect fifth** (`3:2`), `3/4` gives a **perfect fourth**, and `1/2` gives an **octave**, while time signatures (`3/4, 6/8, 5/4`) subdivide beats into exact fractional bars.",
        "diag_fn": D.fraction_strip,
        "diag_h": 58,
        "diag_kwargs": {"rows": ((1, 2, "Octave 1/2"), (2, 3, "Fifth 2/3"), (3, 4, "Fourth 3/4"))},
        "diag_caption": "Pythagorean monochord string ratios underpinning musical harmony across cultures.",
        "subject_links": [
            "**Arts (Music):** String length ratios (`1/2, 2/3, 3/4`) and rhythmic time signatures.",
            "**Sciences (Chemistry):** Molar stoichiometric ratios (`1/2 O_2`) and dilution concentrations.",
            "**Design:** Fractional imperial/metric drill-bit gauges (`3/8` inch `= 9.525 mm`).",
        ],
    },
    "atl_service": {
        "atl_category": "Communication & Thinking Skills",
        "atl_title": "Choosing Exact Fractions vs Decimals Strategically",
        "atl_text": "Keep intermediate calculations in exact simplified fractions (`7/3` rather than rounding early to `2.3`!) so zero rounding drift accumulates; convert to a rounded decimal only at the final line when reporting physical measurements.",
        "service_title": "Multilingual Community Nutrition & Recipe Conversion Guide",
        "service_text": "Translate local family recipes measured in cups/spoons (`1/3` cup, `3/4` tsp) into exact metric gram/millilitre tables scaled for school-meal kitchens serving `50` or `200` students.",
    },
    "close": {
        "summary": [
            "`a/b = (ak)/(bk)` (`k \u2260 0`); divide by `HCF(|a|,|b|)` for irreducible form.",
            "Add/subtract over `LCD = LCM(b, d)`; multiply via `(a/b)(c/d) = (ac)/(bd)` with cross-cancellation.",
            "Dividing by `c/d` equals multiplying by its reciprocal `d/c`: `(a/b) \u00f7 (c/d) = (ad)/(bc)`.",
            "Simplified `a/b` terminates in base-10 iff every prime factor of `b` lies in `{2, 5}`; otherwise it recurs periodically.",
            "Multiply decimals by summing decimal places; divide decimals by scaling the divisor to an integer.",
        ],
        "glossary": [
            ["Rational number", "Any number expressible as `a/b` with integers `a, b` and `b \u2260 0`."],
            ["Equivalent fractions", "Fractions representing the exact same point on the number line (`2/3 = 8/12`)."],
            ["Improper fraction", "A fraction `a/b` whose numerator magnitude `|a|` is at least `|b|`."],
            ["Mixed number", "The sum of a non-zero integer and a proper fraction (`2 3/5 = 13/5`)."],
            ["Reciprocal", "The multiplicative inverse `d/c` of `c/d`, satisfying `(c/d)(d/c) = 1`."],
            ["Terminating decimal", "A decimal expansion with finitely many non-zero digits after the decimal point."],
            ["Recurring decimal", "A decimal expansion in which a block of one or more digits repeats endlessly."],
            ["LCD", "The Lowest Common Denominator `LCM(b, d)` of two or more fractions."],
        ],
        "reflections": [
            "**Factual:** Why must `21/120` be simplified to `7/40` before testing whether its denominator contains prime `3`?",
            "**Conceptual:** How does dividing `6` pizzas into quarters (`6 \u00f7 1/4 = 24` slices) make multiplying by the reciprocal intuitive?",
            "**Debatable:** In base-12 (*duodecimal*), `1/3 = 0.4_{12}` and `1/4 = 0.3_{12}` both terminate! Would base-12 have been superior to base-10?",
        ],
        "next_note": "In **Chapter 6 (*Percentages and Introductory Ratios*)**, we standardize fractions out of `100` (`%`) and compare parts to parts and parts to wholes.",
    },
}

_QPACK = build_chapter_qpack(5, n_wes=7)
ANSWERS = build_answers_table(SPEC, _QPACK)
GLOSSARY = SPEC["close"]["glossary"]


def build(bk):
    assemble_chapter(bk, SPEC, _QPACK)
