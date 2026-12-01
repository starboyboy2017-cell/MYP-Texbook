"""MYP Mathematics 3 — Chapter 03: Irrational Numbers, Surds and Measurement Bounds."""
import diagrams as D
from qgen_myp3 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 3,
    "branch": "Number",
    "unit_title": "Exact Irrationals & Continuous Error Intervals",
    "title": "Irrational Numbers, Surds and Measurement Bounds",
    "kicker": "NUMBER  \u00b7  REAL NUMBERS \u211d, SURDS & PROPAGATED BOUNDS",
    "key_concept": "Form",
    "related_concepts": "Equivalence, Approximation, Validity",
    "global_context": "Scientific and technical innovation",
    "exploration": "modernization, industrialization and engineering",
    "soi": "Distinguishing equivalent radical forms from continuous approximation bounds ensures structural validity in precision engineering.",
    "factual": "How do we simplify surds, rationalise denominators, and calculate upper and lower bounds `LB ≤ x < UB` across operations?",
    "conceptual": "Why does dividing a maximum upper bound by a minimum lower bound determine the worst-case tolerance of an engineered quotient?",
    "debatable": "In modern industrial engineering, do exact irrational surd forms ever matter on the factory floor, or do error intervals rule everything?",
    "concept_link": "Exact surd **forms** preserve algebraic **equivalence**, whereas half-unit bounds quantify **approximation** limits to certify engineering **validity**.",
    "gc_link": "Connected to **Scientific and technical innovation** (*modernization, industrialization and engineering*), machining tolerances and safety factors depend on worst-case bounds.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (worst-case `UB/LB` division pairing) & Communication (conjugate rationalisation)",
    "intro": (
        "Completing the real number line `\u211d = \u211a \u222a \u211a'`, Chapter 3 proves why `\u221a2` cannot be written as any fraction "
        "`p/q`, builds complete algebraic fluency with **surds** (simplifying, expanding, and **rationalising** single and "
        "conjugate denominators), and masters **upper and lower measurement bounds (`LB \u2264 x < UB`)** propagated through "
        "addition, subtraction, multiplication, and division."
    ),
    "objectives": [
        "Classify real numbers (`\u2115 \u2282 \u2124 \u2282 \u211a \u2282 \u211d`) and distinguish rational from irrational numbers (`\u221a2, \u03c0`).",
        "Simplify surds using `\u221a(ab) = \u221aa \u00b7 \u221ab`, collect like surds, and expand binomial surd brackets.",
        "Rationalise denominators of the form `k/\u221ap` and `k/(a \u00b1 \u221ap)` using **conjugate pairs**.",
        "Write continuous error intervals `LB \u2264 x < UB` and calculate worst-case bounds of `x \u00b1 y`, `xy`, and `x/y`.",
    ],
    "prior": "MYP 2 Chapter 4 (Significant figures & `%` error) and MYP 3 Chapter 2 (`a^{1/2} = \u221aa`)",
    "warmup_diag": lambda c, x, y, w, h: D.bounds_interval(c, x, y, w, h, center="12.4", lo="12.35", hi="12.45", unit="m"),
    "warmup_diag_h": 58,
    "explore": {
        "title": "Why Does `(3 - \u221a5)(3 + \u221a5)` Make the Square Root Vanish Completely?",
        "intro": "Try multiplying `(3 - \u221a5)` by `(3 - \u221a5)` first (`9 - 6\u221a5 + 5 = 14 - 6\u221a5`\u2014the surd survived!). Now multiply `(3 - \u221a5)` by **`(3 + \u221a5)`**!",
        "steps": [
            "Expand `(3 - \u221a5)(3 + \u221a5) = 9 + 3\u221a5 - 3\u221a5 - (\u221a5)^2`: what happens to the two middle surd terms?",
            "Test `(a - \u221ab)(a + \u221ab)` symbolically for any integers `a, b > 0`.",
            "How can multiplying top and bottom of `8 / (3 - \u221a5)` by `(3 + \u221a5)/(3 + \u221a5) = 1` eliminate the root from the denominator?",
        ],
        "conjecture": "Conjugate pairs `(a - \u221ab)(a + \u221ab) = a^2 - b` cancel cross-surds identically, rationalising any binomial surd denominator!",
    },
    "sections": [
        {
            "num": "3.1",
            "title": "Rational vs Irrational Numbers & Proof That `\u221a2` Is Irrational",
            "Badge": "CRITERION A, C  \u2666  FORM  \u2666  PROOF",
            "paragraphs": [
                "Rational numbers (`\u211a`) have terminating or recurring decimals; **irrational numbers** (`\u221a2, \u221a3, \u03c0`) have infinite **non-recurring** decimal expansions. By contradiction: if `\u221a2 = p/q` in lowest terms (`HCF(p,q)=1`), then `p^2 = 2q^2` (`p` is even, say `p = 2k`), forcing `4k^2 = 2q^2 \u21d2 q^2 = 2k^2` (`q` is ALSO even!)\u2014contradicting `HCF(p,q) = 1`!",
            ],
            "key_terms": [
                ("Surd", "Exact irrational root expression (`3\u221a5`, `2 - \u221a3`) that cannot be simplified to a rational."),
                ("Conjugate", "Pair `a + \u221ab` and `a - \u221ab` whose product `a^2 - b` is rational."),
            ],
        },
        {
            "num": "3.2",
            "title": "Surd Laws (`\u221a(ab) = \u221aa\u221ab`), Simplifying & Expanding Brackets",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  ALGEBRA",
            "paragraphs": [
                "For `a, b \u2265 0` (`b > 0` in division), **`\u221a(ab) = \u221aa \u00b7 \u221ab`** and **`\u221a(a/b) = \u221aa / \u221ab`**. Hunt for the **largest square factor** (`4, 9, 16, 25, 36, 49, \u2026`): `\u221a72 = \u221a(36 \u00d7 2) = 6\u221a2`. Like surds add just like algebra (`6\u221a2 - 2\u221a2 = 4\u221a2`), whereas **`\u221a(a + b) \u2260 \u221aa + \u221ab`**!",
            ],
        },
        {
            "num": "3.3",
            "title": "Rationalising Monomial & Conjugate Surd Denominators",
            "Badge": "CRITERION A, C  \u2666  FORM  \u2666  CONJUGATES",
            "paragraphs": [
                "Standard mathematical form writes fractions with **integer denominators**: multiply `c/\u221ap` by `\u221ap/\u221ap = (c\u221ap)/p`, and multiply `c/(a - \u221ap)` by `(a + \u221ap)/(a + \u221ap) = c(a + \u221ap)/(a^2 - p)`.",
            ],
        },
        {
            "num": "3.4",
            "title": "Measurement Error Intervals (`LB \u2264 x < UB`) & Propagated Bounds",
            "Badge": "CRITERION A, D  \u2666  APPROXIMATION  \u2666  VALIDITY",
            "paragraphs": [
                "If a continuous quantity `x` is rounded to accuracy unit `u`, its true value lies in **`x - u/2 \u2264 x < x + u/2`** (`LB` inclusive, `UB` strict `<`, though we substitute `UB` directly to find supremum calculation bounds!).",
                "**Subtraction & Division Require Opposite Bounds!** To **maximise** `x - y` or `x / y`, make `x` as **large** as possible (`UB(x)`) and `y` as **small** as possible (`LB(y)`): **`UB(x - y) = UB(x) - LB(y)`** and **`UB(x / y) = UB(x) / LB(y)`**!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.bounds_interval(c, x, y, w, h, center="8.50", lo="8.495", hi="8.505", unit="kg"),
                "h": 58,
                "cap": "Half-unit error interval [8.495, 8.505) for a measurement rounded to 2 d.p. (0.01 kg).",
            },
        },
    ],
    "worked_examples": [
        {
            "title": "Simplifying & Combining Surd Sums",
            "problem": "Simplify `2\u221a45 - \u221a20 + 3\u221a5` into the form `k\u221a5`.",
            "steps": [
                ("Extract square factors `9` and `4`", "`2(3\u221a5) - 2\u221a5 + 3\u221a5 = 6\u221a5 - 2\u221a5 + 3\u221a5`"),
                ("Collect like surds", "`(6 - 2 + 3)\u221a5 = 7\u221a5`"),
            ],
            "answer": "`7\u221a5`",
            "check": "`7 \u00d7 2.236 \u2248 15.65`, matching decimal evaluation \u2713.",
        },
        {
            "title": "Expanding Surd Binomials",
            "problem": "Expand and simplify `(4 - \u221a3)(2 + 3\u221a3)` in the form `a + b\u221a3`.",
            "steps": [
                ("Distribute all 4 products", "`8 + 12\u221a3 - 2\u221a3 - 3(\u221a3)^2`"),
                ("Use `(\u221a3)^2 = 3`", "`8 + 10\u221a3 - 9 = -1 + 10\u221a3`"),
            ],
            "answer": "`-1 + 10\u221a3`",
            "check": "Watch `-3 \u00d7 3 = -9` \u2713.",
        },
        {
            "title": "Rationalising With a Conjugate Denominator",
            "problem": "Express `14 / (5 - \u221a11)` in the form `a + b\u221a11`.",
            "steps": [
                ("Multiply top & bottom by `5 + \u221a11`", "`14(5 + \u221a11) / (25 - 11) = 14(5 + \u221a11) / 14`"),
                ("Cancel factor `14`", "`5 + \u221a11`"),
            ],
            "answer": "`5 + \u221a11`",
            "check": "`(5 + \u221a11)(5 - \u221a11) = 25 - 11 = 14` \u2713.",
        },
        {
            "title": "Bounds of a Difference (`Clearance Gap`)",
            "problem": "A `90 cm` doorway (nearest `1 cm`) receives an `86.4 cm` fridge (nearest `0.1 cm`). Find the **minimum** possible side-clearance.",
            "steps": [
                ("Write both bounds", "Door `[89.5, 90.5)`; Fridge `[86.35, 86.45)`"),
                ("Pair `LB(Door) - UB(Fridge)`!", "`89.5 - 86.45 = 3.05 cm`"),
            ],
            "answer": "`3.05 cm` minimum clearance",
            "check": "Smallest doorway minus widest fridge gives true worst-case tightest fit \u2713.",
        },
        {
            "title": "Bounds of Density `\u03c1 = m / V` & Suitable Accuracy",
            "problem": "A block has mass `m = 42.0 g` (`3` s.f.) and volume `V = 15 cm^3` (`2` s.f.). Find `LB(\u03c1)`, `UB(\u03c1)`, and state `\u03c1` to a degree of accuracy justified by both bounds!",
            "steps": [
                ("Individual bounds", "`41.95 \u2264 m < 42.05`; `14.5 \u2264 V < 15.5`"),
                ("Cross-pair for quotient!", "`LB(\u03c1) = 41.95 / 15.5 \u2248 2.706 g/cm^3`; `UB(\u03c1) = 42.05 / 14.5 = 2.900 g/cm^3`"),
                ("Agreeing digits (`both` round to `3` at `1` s.f., disagree at `2` s.f.: `2.7` vs `2.9`!)", "`3 g/cm^3` (`1` s.f.) is the highest precision guaranteed by both bounds!"),
            ],
            "answer": "`LB = 2.71`, `UB = 2.90 g/cm^3`; `3 g/cm^3` (`1` s.f. guaranteed)",
            "check": "Classic IB exam question: report the finest rounding to which BOTH `LB` and `UB` agree!",
        },
        {
            "title": "Truncated vs Rounded Error Intervals!",
            "problem": "Contrast the error interval of `x = 4.7` (a) **rounded** to `1` d.p. vs (b) **truncated** (chopped) to `1` d.p.",
            "steps": [
                ("Rounded (`\u00b1 0.05`)", "`4.65 \u2264 x < 4.75`"),
                ("Truncated (`4.70, 4.71, \u2026, 4.7999\u2026` all chop to `4.7`!)", "`4.7 \u2264 x < 4.8`"),
            ],
            "answer": "Rounded: `4.65 \u2264 x < 4.75`; Truncated: `4.7 \u2264 x < 4.8`",
            "check": "`4.69` rounds to `4.7`, whereas truncating `4.69` gives `4.6` \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Splitting Square Roots Across Addition (`\u221a(9+16) = 3+4`!)", "work": "`\u221a(9 + 16) = \u221a9 + \u221a16 = 7`.", "prompt": "What is `\u221a25`?", "fix": "`\u221a25 = 5 \u2260 7`! Roots distribute over `\u00d7` and `\u00f7` ONLY, never `+` or `\u2212`."},
        {"title": "Computing `UB(x / y)` as `UB(x) / UB(y)`!", "work": "Divided largest `d` by largest `t` to get maximum speed.", "prompt": "Does dividing by a *bigger* time make speed bigger or smaller?", "fix": "Smaller denominator maximises quotient: **`UB(x/y) = UB(x) / LB(y)`**!"},
        {"title": "Computing `LB(x - y)` as `LB(x) - LB(y)`!", "work": "`89.5 - 86.35 = 3.15` for minimum clearance.", "prompt": "What if the fridge is at its *largest* (`86.45`)?", "fix": "**`LB(x - y) = LB(x) - UB(y)`** (`89.5 - 86.45 = 3.05`)!"},
        {"title": "Writing `UB` as `12.44` Instead of `12.45`!", "work": "`12.4` (`1` d.p.) has upper bound `12.44`.", "prompt": "What does `12.4499` round to at `1` d.p.?", "fix": "`12.4`! Use **`< 12.45`** (`UB = 12.45`)."},
        {"title": "Multiplying `1/(3 - \u221a2)` by `(3 - \u221a2)/(3 - \u221a2)`", "work": "Got `(3 - \u221a2) / (11 - 6\u221a2)` — surd still in denominator!", "prompt": "Flip the middle sign for the conjugate!", "fix": "Multiply by `(3 + \u221a2)/(3 + \u221a2) = (3 + \u221a2) / 7`."},
        {"title": "Adding Unlike Surds (`\u221a2 + \u221a3 = \u221a5`!)", "work": "`\u221a2 + \u221a3 = \u221a5`.", "prompt": "`1.41 + 1.73 = 3.14`, whereas `\u221a5 \u2248 2.24`!", "fix": "`\u221a2 + \u221a3` cannot combine further."},
        {"title": "Saying `\u03c0 = 22/7` So `\u03c0` Is Rational!", "work": "`22/7` is a fraction, so `\u03c0 \u2208 \u211a`.", "prompt": "`22/7 \u2248 3.142857\u2026 \u2260 \u03c0`!", "fix": "`22/7` is merely a rational *approximation* to irrational `\u03c0`."},
        {"title": "Confusing Truncation Bounds With Rounding Bounds", "work": "Age `14` years (completed years) `\u21d2 13.5 \u2264 age < 14.5`.", "prompt": "Does a `13.6`-year-old say they are `14`?", "fix": "Ages truncate: `14.0 \u2264 age < 15.0`!"},
    ],
    "challenge_spotlight": {
        "title": "Nested Radical Surprise: Simplify `\u221a(7 + 4\u221a3)`!",
        "problem": "Find positive integers `a, b` such that `(a + b\u221a3)^2 = 7 + 4\u221a3`, and hence simplify `\u221a(7 + 4\u221a3)`!",
        "hint": "Expand `(a + b\u221a3)^2 = (a^2 + 3b^2) + 2ab\u221a3` and match `2ab = 4`!",
        "solution_outline": "`2ab = 4 \u21d2 ab = 2`; testing `a = 2, b = 1` gives `a^2 + 3b^2 = 4 + 3 = 7`! Since `2 + \u221a3 > 0`, **`\u221a(7 + 4\u221a3) = 2 + \u221a3`**!",
    },
    "applications_title": "Structural Tolerance Engineering, ISO Paper Standards, Crystallography & Metrology",
    "idu": ("Design & Sciences (Engineering Metrology)", "Propagating CNC machining tolerances (`\u00b1 0.05 mm`) across multi-part assemblies and proving ISO `1 : \u221a2` paper scaling."),
    "service": "Community Project: Checking timber and bolt tolerances on student-built outdoor benches for a neighbourhood playground.",
    "rubrics": default_rubrics(2, "Bridge Clearance Bounds & ISO Surd Aspect Ratio"),
    "summary": [
        "`\u211d = \u211a \u222a \u211a'`; `\u221a(ab) = \u221aa\u221ab`, `\u221a(a/b) = \u221aa/\u221ab`, whereas `\u221a(a+b) \u2260 \u221aa + \u221ab`.",
        "Rationalise `c/(a - \u221ap)` by multiplying top and bottom by the conjugate `a + \u221ap` (`a^2 - p`).",
        "Rounded to unit `u`: `x - u/2 \u2264 x < x + u/2`; truncated: `x \u2264 x_{true} < x + u`.",
        "`UB(x - y) = UB(x) - LB(y)`, `LB(x - y) = LB(x) - UB(y)`, `UB(x/y) = UB(x)/LB(y)`, `LB(x/y) = LB(x)/UB(y)`.",
    ],
    "glossary": [
        ("Irrational number", "Real number that cannot be expressed as `p/q` (`p,q \u2208 \u2124, q\u22600`); infinite non-recurring decimal."),
        ("Surd", "Exact root of a positive rational that is irrational (`\u221a5, 3\u221b2`)."),
        ("Conjugate surds", "`a + b\u221ap` and `a - b\u221ap`, whose product `a^2 - b^2 p` is rational."),
        ("Lower / Upper bound (`LB, UB`)", "Endpoints of the half-open continuous error interval `LB \u2264 x < UB`."),
        ("Truncation", "Chopping off digits past a decimal place without rounding (`[x, x + u)`)."),
    ],
    "reflections": [
        "Why was Hippasus' ancient discovery that `\u221a2` is irrational such a philosophical shock to the Pythagoreans?",
        "Why do subtraction and division require pairing `UB` with `LB` rather than `UB` with `UB`?",
        "How does agreeing-digits checking between `LB` and `UB` justify final significant figures scientifically?",
        "How do exponential multipliers `(1 \u00b1 r/100)^n` power compound finance in Chapter 4?",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
