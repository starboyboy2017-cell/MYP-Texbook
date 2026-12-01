"""MYP Mathematics 2 — Chapter 01: Integers, Divisibility, Prime Factorisation (HCF & LCM) and Rational Numbers."""
import diagrams as D
from qgen_myp2 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 1,
    "branch": "Number",
    "unit_title": "Signed Integers, Prime Building Blocks & Rational Fluency",
    "title": "Integers, Divisibility, Prime Factorisation (HCF & LCM) and Rational Numbers",
    "kicker": "NUMBER  \u00b7  YEAR 2  \u00b7  INTEGERS, HCF/LCM & SIGNED RATIONALS",
    "key_concept": "Form",
    "related_concepts": "Equivalence, Quantity, Representation",
    "global_context": "Personal and cultural expression",
    "exploration": "histories of ideas, fields and disciplines",
    "soi": "Across the history of mathematical ideas, prime factorizations and signed rational representations reveal equivalent forms of quantity.",
    "factual": "How do absolute value, divisibility tests, prime factor trees, and signed fraction and recurring-decimal operations work together?",
    "conceptual": "Why can every rational quantity be written in equivalent fractional and terminating-or-recurring decimal forms?",
    "debatable": "Are prime numbers timeless truths awaiting discovery, or cultural forms shaped by the history of human counting?",
    "concept_link": "Prime factorisation and rational conversions change numerical **form** and **representation** while keeping exact **quantity** and **equivalence** intact.",
    "gc_link": "Within **Personal and cultural expression** (*histories of ideas, fields and disciplines*), thinkers from Euclid to modern number theorists built one unified rational language.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (prime-exponent Venn HCF/LCM) & Self-management (BIDMAS sign discipline)",
    "intro": (
        "Welcome to **MYP Mathematics 2**! Every ratio, algebraic fraction, linear equation, and coordinate gradient "
        "in Year 2 relies on rock-solid mastery of **directed integers and absolute value `|x|`**, **divisibility "
        "tests (`2, 3, 4, 5, 6, 8, 9, 10, 11`)**, **prime-factor-tree and Venn-diagram `HCF` & `LCM`**, and **all four "
        "operations on negative fractions, mixed numbers, and terminating vs recurring decimals**."
    ),
    "objectives": [
        "Evaluate multi-step **directed integer expressions** (`BIDMAS` with powers and brackets) and interpret **absolute value `|x|`** as distance on the number line.",
        "Apply fast **divisibility tests** (`2, 3, 4, 5, 6, 8, 9, 10, 11`) and express any composite integer uniquely as a **product of prime powers**.",
        "Calculate **`HCF` and `LCM`** of two or three integers via **prime-factor Venn diagrams** or exponent min/max rules, verifying `HCF(a, b) \u00d7 LCM(a, b) = a \u00d7 b`.",
        "Add, subtract, multiply, and divide **signed fractions and mixed numbers**, and distinguish **terminating vs recurring decimals**.",
    ],
    "prior": "MYP 1 Chapters 2, 4 & 5 (Introductory directed numbers, factor pairs & positive fraction operations)",
    "warmup_diag": lambda c, x, y, w, h: D.factor_tree(c, x, y, w, h, root=84, pair1=(12, 7), leaves=((3, 4), (7, 1))),
    "warmup_diag_h": 62,
    "explore": {
        "title": "Why Does `HCF(a, b) \u00d7 LCM(a, b)` ALWAYS Equal `a \u00d7 b`?!",
        "intro": "Place the prime factors of `a = 24 = 2 \u00d7 2 \u00d7 2 \u00d7 3` and `b = 36 = 2 \u00d7 2 \u00d7 3 \u00d7 3` into a two-circle Venn diagram!",
        "steps": [
            "Shared overlap (`in BOTH circles`): `2 \u00d7 2 \u00d7 3 = 12 = HCF(24, 36)`!",
            "Entire union (`all primes across both circles`): `(2) \u00d7 (2 \u00d7 2 \u00d7 3) \u00d7 (3) = 72 = LCM(24, 36)`!",
            "Multiply `HCF \u00d7 LCM = 12 \u00d7 72 = 864`, and check `24 \u00d7 36 = 864`! Why did that work?",
        ],
        "conjecture": "`LCM` multiplies every Venn region **once**, while `HCF` multiplies the **overlap** a second time—accounting for every prime factor of `a` and `b` (`HCF(a, b) \u00d7 LCM(a, b) = ab`)!",
    },
    "sections": [
        {
            "num": "1.1",
            "title": "Directed Integers, Powers of Negatives & Absolute Value `|x|`",
            "Badge": "CRITERION A, C  \u2666  QUANTITY  \u2666  SIGNED ORDER",
            "paragraphs": [
                "\u2022 **Absolute Value `|x|`:** distance of `x` from `0` on the number line (`|-7| = 7`, `|7| = 7`), so the distance between ANY two points `a` and `b` is **`|a - b|`** (`e.g. from -12\u00b0C to +19\u00b0C is |19 - (-12)| = 31\u00b0C`).\n"
                "\u2022 **Sign Rules & Powers:** `(-) \u00d7 (-) = (+)`, `(-) \u00f7 (+) = (-)`. Watch brackets on powers: **`(-4)^2 = (-4)(-4) = +16`**, whereas **`-4^2 = -(4 \u00d7 4) = -16`** (`exponent binds to 4 before the minus sign!`)!",
            ],
            "key_terms": [
                ("Absolute value `|x|`", "Non-negative distance of `x` from `0` on the number line."),
                ("Fundamental Theorem of Arithmetic", "Every integer `n \u2265 2` factors uniquely into primes up to order."),
            ],
        },
        {
            "num": "1.2",
            "title": "Divisibility Tests & Unique Prime-Power Factorisation",
            "Badge": "CRITERION A, B  \u2666  FORM  \u2666  DIVISIBILITY",
            "paragraphs": [
                "Instant divisibility checks save minutes on non-calculator papers:\n"
                "\u2022 **`3` / `9`:** sum of digits is divisible by `3` / `9`.\n"
                "\u2022 **`4` / `8`:** last `2` digits divisible by `4` / last `3` digits divisible by `8`.\n"
                "\u2022 **`6`:** divisible by **both** `2` AND `3` (`coprime`!).\n"
                "\u2022 **`11`:** `(sum of odd-place digits) - (sum of even-place digits)` is `0` or a multiple of `11` (`e.g. 5,841: (5+4)-(8+1) = 0 \u2713`)!",
            ],
        },
        {
            "num": "1.3",
            "title": "`HCF` & `LCM` via Prime-Factor Venn Diagrams and Exponent Laws",
            "Badge": "CRITERION A, D  \u2666  EQUIVALENCE  \u2666  CYCLES & TILING",
            "paragraphs": [
                "Write `a` and `b` in prime-power index form (say `a = 2^3 \u00d7 3^2 \u00d7 5^0` and `b = 2^1 \u00d7 3^4 \u00d7 5^1`):\n"
                "\u2022 **`HCF` (`Highest Common Factor`):** take the **MINIMUM** exponent of each prime (**`2^1 \u00d7 3^2 = 18`**) — solves *largest equal tile / equal gift-pack* problems!\n"
                "\u2022 **`LCM` (`Lowest Common Multiple`):** take the **MAXIMUM** exponent of each prime (**`2^3 \u00d7 3^4 \u00d7 5^1 = 3,240`**) — solves *simultaneous bus/lighthouse cycle* problems!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.venn2(c, x, y, w, h, label_a="24", label_b="36", only_a="2", both="2, 2, 3", only_b="3", outside="HCF=12, LCM=72"),
                "h": 60,
                "cap": "Prime-factor Venn diagram for 24 and 36: overlap product = HCF (12); union product = LCM (72).",
            },
        },
        {
            "num": "1.4",
            "title": "Signed Rational Operations & Terminating vs Recurring Decimals",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  RATIONALS",
            "paragraphs": [
                "**Signed Mixed-Number Golden Rule:** convert mixed numbers to **improper fractions FIRST** (`-2 3/4 = -11/4`, NEVER `-2 + 3/4 = -5/4`!), then use `LCM` common denominators for `+ / -` and reciprocal `'Keep-Change-Flip'` (`\u00f7 c/d = \u00d7 d/c`) with cross-cancellation for `\u00d7 / \u00f7`!\n"
                "A simplified fraction `p / q` produces a **terminating decimal** if and only if the prime factors of `q` are **only `2`s and/or `5`s** (`since 10 = 2 \u00d7 5`); any other prime factor (`3, 7, 11\u2026`) forces a **recurring decimal**!",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "BIDMAS With Negative Powers & Absolute Value",
            "problem": "Evaluate `|-18 \u00f7 3 - 4| - (-3)^2 + (-2)^3`.",
            "steps": [
                ("Inside `|\u00b7|` and powers (`watch (-3)^2 = +9` and `(-2)^3 = -8`!)", "`|-6 - 4| - 9 + (-8) = |-10| - 9 - 8`"),
                ("Apply `|-10| = 10`", "`10 - 9 - 8 = -7`"),
            ],
            "answer": "`-7`",
            "check": "Even power of negative is `+9`, odd power is `-8` \u2713!",
        },
        {
            "title": "`HCF` & `LCM` of Three Numbers by Prime Exponents",
            "problem": "Find the `HCF` and `LCM` of `72`, `108`, and `180`.",
            "steps": [
                ("Prime-power factorisations", "`72 = 2^3 \u00d7 3^2`, `108 = 2^2 \u00d7 3^3`, `180 = 2^2 \u00d7 3^2 \u00d7 5^1`"),
                ("Min powers (`HCF`) & Max powers (`LCM`)", "`HCF = 2^2 \u00d7 3^2 = 36`; `LCM = 2^3 \u00d7 3^3 \u00d7 5^1 = 8 \u00d7 27 \u00d7 5 = 1,080`"),
            ],
            "answer": "`HCF = 36`, `LCM = 1,080`",
            "check": "`36` divides all three (`2, 3, 5` coprime!), and `1080 = 15(72) = 10(108) = 6(180)` \u2713!",
        },
        {
            "title": "Synchronised Ferry Timetable (`LCM` in Context)",
            "problem": "Three harbour ferries depart together at `07:30`, returning every `18`, `24`, and `30` minutes respectively. At what time do all three next depart together?",
            "steps": [
                ("Find `LCM(18, 24, 30)`", "`18 = 2\u00d73^2`, `24 = 2^3\u00d73`, `30 = 2\u00d73\u00d75 \u21d2 LCM = 2^3 \u00d7 3^2 \u00d7 5 = 360` minutes"),
                ("Convert `360` minutes `= 6` hours", "`07:30 + 6` hours `= 13:30` (`1:30 pm`)"),
            ],
            "answer": "`13:30`",
            "check": "`20`, `15`, and `12` round trips completed respectively \u2713.",
        },
        {
            "title": "Subtracting Negative Mixed Numbers Safely!",
            "problem": "Evaluate `-2 2/3 - (-1 3/4)` as a mixed number.",
            "steps": [
                ("Improper fractions FIRST + `-- \u2192 +`!", "`-8/3 + 7/4`"),
                ("Common denominator `12`", "`(-32 + 21) / 12 = -11/12`"),
            ],
            "answer": "`-11/12`",
            "check": "`-2.667 + 1.750 = -0.917 = -11/12` \u2713!",
        },
        {
            "title": "Dividing Signed Mixed Numbers With Cross-Cancellation",
            "problem": "Evaluate `(-3 3/5) \u00f7 (-2 1/4)` as an improper fraction and mixed number.",
            "steps": [
                ("Convert to improper (`(-) \u00f7 (-) = (+)`)!", "`(-18/5) \u00f7 (-9/4) = +(18/5) \u00d7 (4/9)`"),
                ("Cross-cancel `18` and `9` by `9`", "`(2/5) \u00d7 (4/1) = 8/5 = 1 3/5`"),
            ],
            "answer": "`8/5` (`1 3/5`)",
            "check": "`3.6 \u00f7 2.25 = 1.6 = 8/5` \u2713!",
        },
        {
            "title": "Predicting Terminating vs Recurring Decimals Without Dividing!",
            "problem": "Without long division, determine which of `7/40`, `15/24`, and `11/30` terminate.",
            "steps": [
                ("REDUCE to lowest terms FIRST!", "`7/40` (`40 = 2^3 \u00d7 5`); `15/24 = 5/8` (`8 = 2^3`, factor `3` cancelled!!); `11/30` (`30 = 2 \u00d7 3 \u00d7 5`)"),
                ("Inspect prime factors of reduced denominator", "`7/40` (`0.175`) and `15/24 = 5/8` (`0.625`) **terminate**; `11/30` (`0.3666\u2026`) **recurs** (`factor 3 remains`)!"),
            ],
            "answer": "`7/40` and `15/24` terminate; `11/30` recurs",
            "check": "Testing `15/24` BEFORE cancelling `3` would falsely say 'recurs'—always simplify first!",
        },
    ],
    "mispractices": [
        {"title": "Confusing `-4^2 = -16` With `(-4)^2 = +16`!", "work": "Wrote `-4^2 = +16`.", "prompt": "Without brackets, `^2` squares ONLY `4`, keeping the `-` in front!", "fix": "`-4^2 = -16`, whereas `(-4)^2 = +16`."},
        {"title": "Converting `-2 3/4` as `(-2 \u00d7 4 + 3)/4 = -5/4`!", "work": "`-2 + 3/4 = -5/4`.", "prompt": "`-2 3/4` means **`-(2 + 3/4)`**, NOT `-2 + 3/4`!", "fix": "Ignore the `-`, convert `2 3/4 = 11/4`, then put `-` in front: **`-11/4`**!"},
        {"title": "Testing Terminating Decimals BEFORE Simplifying `15/24`!", "work": "`24 = 2^3 \u00d7 3` has factor `3`, so `15/24` recurs.", "prompt": "`15/24 = 5/8 = 0.625`!", "fix": "**Reduce `p/q` to lowest terms FIRST**, then check denominator primes."},
        {"title": "Using `HCF` Instead of `LCM` on Synchronised Cycle Problems!", "work": "Buses every `18` and `24` min meet again in `HCF = 6` min!", "prompt": "Has EITHER bus even finished `1` loop after `6` minutes?!", "fix": "Future cycle alignment `>=` each period requires **`LCM = 72` min**!"},
        {"title": "Multiplying `HCF(a, b, c) \u00d7 LCM(a, b, c) = a \u00d7 b \u00d7 c` for THREE Numbers!", "work": "Assumed `HCF \u00d7 LCM = abc` holds for `3` integers.", "prompt": "Check `(2, 2, 2)`: `HCF\u00d7LCM = 2\u00d72 = 4 \u2260 8`!", "fix": "`HCF \u00d7 LCM = ab` is a **two-number** theorem; for `3` numbers use prime exponents directly!"},
        {"title": "Including `1` in a Prime Factorisation (`72 = 1 \u00d7 2^3 \u00d7 3^2`)!", "work": "Wrote `1` as a prime factor.", "prompt": "`1` is **neither prime nor composite**!", "fix": "Use primes `\u2265 2` only."},
        {"title": "Flipping the FIRST Fraction Instead of the SECOND in Division!", "work": "`(3/4) \u00f7 (2/5) = (4/3) \u00d7 (2/5)`.", "prompt": "Dividing by `2/5` multiplies by the reciprocal of the **divisor `2/5`**!", "fix": "`(3/4) \u00d7 (5/2) = 15/8`."},
        {"title": "Saying `|-5 - 3| = |-5| - |3| = 2`!", "work": "Distributed `|\u00b7|` across subtraction.", "prompt": "Evaluate INSIDE `|\u00b7|` first!", "fix": "`|-5 - 3| = |-8| = 8`."},
    ],
    "challenge_spotlight": {
        "title": "Cicada Evolution: Why Did Nature Pick PRIME Life Cycles (`13` and `17` Years)?!",
        "problem": "Periodical cicadas emerge underground only every **`13` years** or **`17` years**. Suppose a predator species has a `4`-year or `6`-year population boom cycle. Compare how often `12`-year cicadas vs **`13`-year prime cicadas** collide with a `4`-year or `6`-year predator!",
        "hint": "Compare `LCM(12, 4)` and `LCM(12, 6)` against `LCM(13, 4)` and `LCM(13, 6)`!",
        "solution_outline": "`12`-year cicadas get eaten **every single emergence** (`LCM(12,4)=12, LCM(12,6)=12`), whereas prime `13`-year cicadas collide only every **`52` years** (`13\u00d74`) and **`78` years** (`13\u00d76`)! Prime numbers maximise `LCM`!",
    },
    "applications_title": "Gear-Tooth Wear (`Coprime HCF = 1`), Transit Scheduling (`LCM`), Evolutionary Biology & Cryogenic Thermometry",
    "idu": ("Sciences (Biology & Mechanical Engineering)", "Explaining prime-numbered cicada emergence cycles and why engineers design meshing gears with **coprime** tooth counts (`HCF = 1`, so every tooth meets every other tooth evenly!)."),
    "service": "Assembling maximum equal emergency hygiene kits (`HCF`) from donated soap, toothbrushes, and bandages with zero items wasted.",
    "rubrics": default_rubrics(1, "Emergency Relief Kit HCF Packing & Transit LCM Schedule"),
    "summary": [
        "Distance on `\u211d` is `|a - b|`; `(-a)^2 = +a^2` whereas `-a^2 = -(a^2)`.",
        "`HCF` = product of shared primes with **minimum** exponents; `LCM` = all primes with **maximum** exponents; `HCF(a,b)\u00d7LCM(a,b) = ab`.",
        "Convert signed mixed numbers to improper fractions (`-2 3/4 = -11/4`) BEFORE operating.",
        "Simplified `p/q` terminates iff prime factors of `q` belong to `{2, 5}`.",
    ],
    "glossary": [
        ("Coprime (relatively prime)", "Two integers whose highest common factor is `HCF(a, b) = 1`."),
        ("Prime-power form", "Canonical representation `p_1^{e_1} p_2^{e_2} \u22ef` of an integer."),
        ("Terminating decimal", "Decimal with a finite number of digits after the decimal point."),
        ("Recurring decimal", "Decimal in which a digit or block of digits repeats infinitely."),
    ],
    "reflections": [
        "Conceptual: Why do engineers pick `23` teeth and `40` teeth (`HCF = 1`) on bicycle/clock gears instead of `20` and `40`?",
        "Debatable: Should schools teach prime-factor Venn diagrams BEFORE fraction common denominators?",
        "Look Ahead: Chapter 2 puts `HCF` simplification straight to work simplifying multi-part ratios and map scales!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
