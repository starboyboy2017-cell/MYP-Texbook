"""MYP Mathematics 2 — Chapter 05: Algebraic Manipulation, Index Laws and Factorising Linear Expressions."""
import diagrams as D
from qgen_myp2 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 5,
    "branch": "Algebra",
    "unit_title": "Equivalent Forms & Reversing Distribution",
    "title": "Algebraic Manipulation, Index Laws and Factorising Linear Expressions",
    "kicker": "ALGEBRA  \u00b7  VARIABLE INDICES, HCF FACTORISING & ALGEBRAIC FRACTIONS",
    "key_concept": "Form",
    "related_concepts": "Equivalence, Simplification, Generalization",
    "global_context": "Scientific and technical innovation",
    "exploration": "mathematical puzzles, principles and discoveries",
    "soi": "Transforming algebraic forms through expansion, factorisation, and simplification uncovers equivalent generalizations behind mathematical puzzles.",
    "factual": "How do index laws, bracket expansion, and highest-common-factor factorisation rewrite algebraic expressions?",
    "conceptual": "Why are expanding brackets and factorising common factors inverse transformations that preserve universal algebraic equivalence?",
    "debatable": "Is an expression always clearer after simplification, or can unsimplified factorised forms reveal deeper mathematical discoveries?",
    "concept_link": "Switching between expanded and factorised **form** uses **simplification** and **equivalence** to prove algebraic **generalizations**.",
    "gc_link": "Through **Scientific and technical innovation** (*mathematical puzzles, principles and discoveries*), symbolic algebra turns number tricks into universal theorems.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (reversing processes: expand \u2194 factorise) & Communication (symbolic precision)",
    "intro": (
        "In MYP 1 Chapter 8 we expanded brackets forward (`3(2x + 5) = 6x + 15`). In MYP 2 we run that machine "
        "**in reverse**\u2014extracting Highest Common Factors (`HCF`) to **factorise** expressions (`6x^2 - 9xy = 3x(2x - 3y)`), "
        "applying all laws of indices to multi-variable monomials, and combining linear **algebraic fractions**."
    ),
    "objectives": [
        "Apply multiplication, division, power-of-a-power, and zero/negative index laws to algebraic monomials (`(3x^2y^3)^2`).",
        "Expand and simplify multi-bracket linear expressions involving negative multipliers.",
        "Factorise expressions completely by extracting numerical and algebraic `HCF`s (`ax + ay = a(x + y)`).",
        "Add, subtract, multiply, and cancel common factors in linear algebraic fractions.",
    ],
    "prior": "MYP 1 Chapters 3, 4 & 8 (Index laws, numerical HCF/LCM, expanding single brackets)",
    "warmup_diag": lambda c, x, y, w, h: D.area_brackets(c, x, y, w, h, top_terms=("2x", "+ 5"), side_terms=("3x",), cells=(("6x\u00b2", "+15x"),)),
    "warmup_diag_h": 58,
    "explore": {
        "title": "Reading the Area Rectangle Backwards!",
        "intro": "A partitioned rectangle has two interior sub-areas `12x` and `18`. What side height `h` gives the **simplest** integer top widths?",
        "steps": [
            "Test candidate heights `h = 2`, `h = 3`, and `h = 6` (`HCF(12, 18)`): write `2(6x + 9)`, `3(4x + 6)`, and `6(2x + 3)`.",
            "Why is `6(2x + 3)` called **completely factorised**, whereas `2(6x + 9)` is only partially factorised?",
            "Now find the common side of sub-areas `10x^2` and `-15xy`!",
        ],
        "conjecture": "Complete factorisation extracts the **Highest Common Factor (`HCF`)** of both numerical coefficients and shared variable powers (`5x(2x - 3y)`), leaving `HCF = 1` inside the bracket.",
    },
    "sections": [
        {
            "num": "5.1",
            "title": "Algebraic Index Laws on Multi-Variable Monomials",
            "Badge": "CRITERION A, C  \u2666  FORM  \u2666  SIMPLIFICATION",
            "paragraphs": [
                "When multiplying, dividing, or raising monomials like `(4a^3b^2)^3 \u00f7 (8a^5b)`, treat **numerical coefficients by ordinary arithmetic** (`4^3 \u00f7 8 = 64 \u00f7 8 = 8`) and **matching base variables by exponent laws** (`a^{9-5}b^{6-1} = a^4b^5`).",
                "Watch `(3x^2)^3`: the exponent `3` applies to *every factor inside the bracket*, giving `3^3 \u00b7 (x^2)^3 = 27x^6` (never `3x^6`!).",
            ],
            "key_terms": [
                ("Monomial", "Single algebraic product of a numerical coefficient and variable powers (`-5x^3y`)."),
                ("Factorise completely", "Rewrite a sum as a product extracting the full numerical and variable `HCF`."),
            ],
        },
        {
            "num": "5.2",
            "title": "Expanding Multi-Bracket Expressions & Subtracting Groups",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  SIGNS",
            "paragraphs": [
                "In `5(2x - 3) - 2(4x - 7)`, treat `-2` as the signed multiplier of the entire second bracket: `10x - 15 - 8x + 14 = 2x - 1`.",
                "We also preview expanding products of two binomials via a `2 \u00d7 2` area grid\u2014such as `(x + 3)(x - 3) = x^2 - 9`\u2014which blooms fully in MYP 3!",
            ],
        },
        {
            "num": "5.3",
            "title": "Factorising by Extracting the Highest Common Factor (`HCF`)",
            "Badge": "CRITERION A, B  \u2666  FORM  \u2666  REVERSIBILITY",
            "paragraphs": [
                "Factorising is the exact inverse of expanding: `ab + ac \u2261 a(b + c)`. To factorise `18x^2y - 12xy^2` completely: (1) numerical `HCF(18, 12) = 6`; (2) lowest power of `x` is `x^1`, of `y` is `y^1`, so common factor `= 6xy`; (3) divide each term by `6xy` to get `6xy(3x - 2y)`.",
                "Always check in `2` seconds by mentally re-expanding your bracket!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.area_brackets(c, x, y, w, h, top_terms=("3x", "- 2y"), side_terms=("6xy",), cells=(("18x\u00b2y", "-12xy\u00b2"),)),
                "h": 62,
                "cap": "Area model showing HCF extraction 18x\u00b2y - 12xy\u00b2 = 6xy(3x - 2y).",
            },
        },
        {
            "num": "5.4",
            "title": "Simplifying & Combining Linear Algebraic Fractions",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  FRACTIONS",
            "paragraphs": [
                "Algebraic fractions obey the **exact same rules** as numerical fractions! To add `(2x + 1)/3 - (x - 4)/5`, rewrite over `LCD = 15` using brackets around every numerator: `[5(2x + 1) - 3(x - 4)] / 15 = (7x + 17) / 15`.",
                "**Golden Cancellation Law:** You may cancel **common factors** of the *entire* numerator and denominator (`(6x + 9)/3 = 3(2x + 3)/3 = 2x + 3`), NEVER individual terms across `+` or `\u2212`!",
            ],
            "why_title": "Why `(x + 4) / 4` NEVER Equals `x + 1`!",
            "why_body": "Test `x = 8`: `(8 + 4)/4 = 12/4 = 3`, whereas `'cancelling the 4s'` gives `8 + 1 = 9 \u2260 3`! Division distributes over *every* term (`x/4 + 1`), so only factors of the **whole** numerator cancel.",
        },
    ],
    "worked_examples": [
        {
            "title": "Simplifying Multi-Variable Index Expressions",
            "problem": "Simplify `(6x^4y^2 \u00d7 3xy^5) / (9x^2y^3)`.",
            "steps": [
                ("Multiply numerator", "`18x^{4+1}y^{2+5} = 18x^5y^7`"),
                ("Divide by `9x^2y^3`", "`(18/9)x^{5-2}y^{7-3} = 2x^3y^4`"),
            ],
            "answer": "`2x^3y^4`",
            "check": "Test `x=2, y=1`: `(96 \u00d7 6)/36 = 16`, and `2(2^3)(1) = 16` \u2713.",
        },
        {
            "title": "Power of an Algebraic Bracket",
            "problem": "Simplify `(-2a^3b)^3`.",
            "steps": [
                ("Cube coefficient `(-2)^3`", "`(-2)^3 = -8`"),
                ("Multiply variable exponents by `3`", "`a^{3\u00d73}b^{1\u00d73} = a^9b^3`"),
            ],
            "answer": "`-8a^9b^3`",
            "check": "Odd power of negative coefficient stays negative \u2713.",
        },
        {
            "title": "Complete Factorisation With Negative Leading Term",
            "problem": "Factorise `(a) 15x^2 - 25x` and `(b) -8ab - 12b^2` completely.",
            "steps": [
                ("Part (a) extract `5x`", "`5x(3x - 5)`"),
                ("Part (b) extract `-4b`", "`-4b(2a + 3b)` (notice `-12b^2 \u00f7 (-4b) = +3b`!)"),
            ],
            "answer": "`(a) 5x(3x - 5)`, `(b) -4b(2a + 3b)`",
            "check": "Re-expanding `-4b(2a + 3b) = -8ab - 12b^2` \u2713.",
        },
        {
            "title": "Factorising to Cancel an Algebraic Fraction",
            "problem": "Simplify `(12x^2 + 8x) / (4x)` for `x \u2260 0`.",
            "steps": [
                ("Factorise numerator by `4x`", "`4x(3x + 2) / (4x)`"),
                ("Cancel common factor `4x`", "`3x + 2`"),
            ],
            "answer": "`3x + 2`",
            "check": "At `x = 5`: `(300 + 40)/20 = 17`, and `3(5)+2 = 17` \u2713.",
        },
        {
            "title": "Subtracting Algebraic Fractions Safely",
            "problem": "Express `(3x + 2)/4 - (2x - 5)/6` as a single simplified fraction.",
            "steps": [
                ("Rewrite over `LCD(4,6) = 12` with brackets", "`[3(3x + 2) - 2(2x - 5)] / 12`"),
                ("Expand carefully (`-2 \u00d7 -5 = +10`!)", "`(9x + 6 - 4x + 10) / 12 = (5x + 16) / 12`"),
            ],
            "answer": "`(5x + 16) / 12`",
            "check": "At `x = 2`: `8/4 - (-1)/6 = 2 + 1/6 = 13/6`, and `26/12 = 13/6` \u2713.",
        },
        {
            "title": "Multiplying & Dividing Algebraic Fractions",
            "problem": "Simplify `(5a^2 / (6b)) \u00f7 (10a / (9b^3))`.",
            "steps": [
                ("Multiply by reciprocal", "`(5a^2 / (6b)) \u00d7 (9b^3 / (10a)) = (45a^2b^3) / (60ab)`"),
                ("Cancel `15ab`", "`(3ab^2) / 4`"),
            ],
            "answer": "`(3ab^2) / 4`",
            "check": "Coefficients `45/60 = 3/4`; powers `a^{2-1}b^{3-1} = ab^2` \u2713.",
        },
    ],
    "mispractices": [
        {"title": "Forgetting to Raise the Numerical Coefficient", "work": "`(3x^4)^2 = 3x^8`.", "prompt": "What is `(3x^4)(3x^4)`?", "fix": "`3^2 x^8 = 9x^8`."},
        {"title": "Illegal Term-Cancellation Across Addition!", "work": "`(6x + 5) / 6 = x + 5`.", "prompt": "Test `x = 1`: `11/6` vs `6`!", "fix": "`6` does not divide `5`, so `(6x + 5)/6` cannot cancel (`x + 5/6`)."},
        {"title": "Partial Factorisation (`4(2x + 6)`)", "work": "Factorised `8x + 24` as `4(2x + 6)`.", "prompt": "Check `HCF(2, 6)` inside the bracket.", "fix": "Extract full `HCF(8,24) = 8 \u2192 8(x + 3)`."},
        {"title": "Dropping `+ 1` When Factoring Out a Whole Term", "work": "`7x^2 + 7x = 7x(x + 0) = 7x^2`!", "prompt": "What is `7x \u00f7 7x`?", "fix": "`7x \u00f7 7x = 1 \u21d2 7x(x + 1)`."},
        {"title": "Missing Invisible Brackets Over a Fraction Bar", "work": "`x/2 - (x - 3)/2 = (x - x - 3)/2 = -3/2`.", "prompt": "What does the minus sign in front of the fraction bar subtract?", "fix": "The **entire** numerator `(x - 3)`: `(x - (x - 3))/2 = +3/2`!"},
        {"title": "Adding Exponents When Adding Like Terms", "work": "`4x^3 + 5x^3 = 9x^6`.", "prompt": "Distinguish `+` from `\u00d7`.", "fix": "`4x^3 + 5x^3 = 9x^3`; only multiplication adds powers (`20x^6`)."},
        {"title": "Multiplying Exponents in `x^3 \u00d7 x^4`", "work": "`x^3 \u00d7 x^4 = x^{12}`.", "prompt": "Count total `x` factors.", "fix": "`x^{3+4} = x^7` (`(x^3)^4 = x^{12}`)."},
        {"title": "Leaving `x^0` Unsimplified or Equal to `0`", "work": "`8x^3 \u00f7 2x^3 = 4x^0 = 0`.", "prompt": "What is `(8 \u00d7 5^3) \u00f7 (2 \u00d7 5^3)`?", "fix": "`x^0 = 1` (`x \u2260 0`), so `8x^3 \u00f7 2x^3 = 4`!"},
    ],
    "challenge_spotlight": {
        "title": "Factorising by Grouping Preview",
        "problem": "Factorise the four-term expression `ax + ay + bx + by` into a product of two brackets.",
        "hint": "Factor `a` out of the first pair and `b` out of the second pair\u2014then spot the shared bracket `(x + y)`!",
        "solution_outline": "`a(x + y) + b(x + y) = (a + b)(x + y)`! Notice this reverses a `2 \u00d7 2` area grid.",
    },
    "applications_title": "Modular Engineering, Electrical Resistance Ratios, Computer Algebra & Structural Costing",
    "idu": ("Design & Computer Science", "Simplifying symbolic bounding-box expressions in responsive UI layout engines (`calc(3*w + 24px)`)."),
    "service": "Writing factored cutting-list formulas to minimise plywood offcuts in a community bookshelf build.",
    "rubrics": default_rubrics(4, "Acoustic Wall-Panel Factorisation & Cable Resistance Algebra"),
    "summary": [
        "`(cx^m y^n)^p = c^p x^{mp} y^{np}`.",
        "Factorise completely by extracting `HCF` of coefficients and lowest shared power of each variable.",
        "Always wrap fraction numerators in brackets before subtracting: `A/d - (B - C)/d = (A - B + C)/d`.",
        "Cancel **common factors** of the whole numerator and denominator, never individual summands.",
    ],
    "glossary": [
        ("Factorisation", "Rewriting an expanded sum of terms as an equivalent product of factors."),
        ("Algebraic HCF", "Largest numerical factor times highest power of each variable dividing every term."),
        ("Monomial", "Single-term product of a constant and non-negative integer powers of variables."),
        ("Algebraic fraction", "Quotient `P(x)/Q(x)` of algebraic expressions (`Q(x) \u2260 0`)."),
        ("Lowest common denominator (`LCD`)", "`LCM` of denominators used to add or subtract algebraic fractions."),
    ],
    "reflections": [
        "Why does substituting a quick test number like `x = 2` catch almost every illegal cancellation mistake instantly?",
        "How are expanding and factorising two directions along the exact same area model?",
        "Why is forgetting `+ 1` in `5x + 5 = 5(x + 1)` so easy unless you re-expand to check?",
        "How will clearing fraction denominators help us solve multi-step equations and inequalities in Chapter 6?",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
