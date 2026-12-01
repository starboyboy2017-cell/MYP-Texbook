"""MYP Mathematics 3 — Chapter 05: Expanding Binomials and Factorising Quadratics."""
import diagrams as D
from qgen_myp3 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 5,
    "branch": "Algebra",
    "unit_title": "Quadratic Equivalence & Polynomial Structure",
    "title": "Linear Equations, Formulae, Algebraic Fractions, Binomials and Factorising",
    "kicker": "ALGEBRA  \u00b7  BINOMIALS, TRINOMIALS, DOTS & AC-SPLITTING",
    "key_concept": "Form",
    "related_concepts": "Equivalence, Simplification, Patterns",
    "global_context": "Scientific and technical innovation",
    "exploration": "mathematical puzzles, principles and discoveries",
    "soi": "Rewriting linear, fractional, and quadratic forms through simplification and binomial patterns preserves equivalence while unlocking hidden solutions.",
    "factual": "How do we solve fractional equations, transpose multi-step formulae, simplify algebraic fractions, and expand or factorise monic quadratics?",
    "conceptual": "Why may common binomial factors be cancelled across an algebraic fraction, whereas individual added terms can never be cancelled?",
    "debatable": "Are special algebraic identities like the difference of two squares discovered geometric truths or clever symbolic shortcuts?",
    "concept_link": "Factorising and transposing reshape symbolic **form** via binomial **patterns** and **simplification** while safeguarding universal **equivalence**.",
    "gc_link": "Through **Scientific and technical innovation** (*mathematical puzzles, principles and discoveries*), reversible algebraic identities turn complex formulae inside out.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (sum-and-product search & AC-splitting) & Self-management (re-expansion checking)",
    "intro": (
        "Extending MYP 2 Chapter 5's single-bracket `HCF` factorisation, Chapter 5 unlocks **products of two "
        "binomials** `(ax + b)(cx + d)`, the three **special quadratic identities** (`(a \u00b1 b)^2` and `a^2 - b^2`), "
        "factorising monic trinomials `x^2 + bx + c`, **non-monic quadratics `ax^2 + bx + c`** by splitting the middle "
        "term (`ac`-method), and simplifying quadratic algebraic fractions."
    ),
    "objectives": [
        "Expand products of two or three binomials and apply `(a \u00b1 b)^2 = a^2 \u00b1 2ab + b^2` and `(a - b)(a + b) = a^2 - b^2`.",
        "Factorise monic quadratics `x^2 + bx + c` into `(x + p)(x + q)` where `p + q = b` and `pq = c`.",
        "Factorise differences of two squares (`a^2 x^2 - b^2`) and two-stage `HCF + quadratic` expressions (`3x^2 - 27`).",
        "Factorise non-monic quadratics `ax^2 + bx + c` by splitting `bx` using factor pairs of `ac`, and cancel quadratic rational fractions.",
    ],
    "prior": "MYP 2 Chapter 5 (HCF factorisation & area brackets)",
    "warmup_diag": lambda c, x, y, w, h: D.area_brackets(c, x, y, w, h, top_terms=("x", "+ 5"), side_terms=("x", "+ 3"), cells=(("x\u00b2", "+5x"), ("+3x", "+15"))),
    "warmup_diag_h": 64,
    "explore": {
        "title": "Inside the `2 \u00d7 2` Area Grid of `(x + p)(x + q)`!",
        "intro": "Draw a square of side `(x + p)` by `(x + q)` partitioned into `4` sub-rectangles: `x^2`, `px`, `qx`, and `pq`.",
        "steps": [
            "Combine the two diagonal `x`-rectangles: why is the middle coefficient `b` always the **sum** `p + q` while the corner constant `c` is always the **product** `p \u00d7 q`?",
            "What happens when `q = -p` (`(x + p)(x - p)`): why do the two `x`-rectangles annihilate each other to `0x`?",
            "Now inspect `(2x + 3)(x + 4)` (`cells: 2x^2, 8x, 3x, 12`): compare the product of **both** diagonals `(2x^2)(12)` and `(8x)(3x)` (`24x^2 = 24x^2`!)—why does `ac`-splitting work?!",
        ],
        "conjecture": "In every `2 \u00d7 2` multiplication grid, the two diagonal products are identically equal (`(ax^2)(c) = (m_1 x)(m_2 x)`), explaining both `p+q=b, pq=c` (`a=1`) and `m_1+m_2=b, m_1 m_2 = ac` (`a \u2260 1`)!",
    },
    "sections": [
        {
            "num": "5.1",
            "title": "Expanding Two Binomials & the Three Special Identities",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  IDENTITIES",
            "paragraphs": [
                "Distributing `(x + a)(x + b) = x(x + b) + a(x + b) = x^2 + (a + b)x + ab`. Commit the three **Special Quadratic Identities** to instant visual memory:\n"
                "\u2022 **Perfect Squares:** `(a + b)^2 \u2261 a^2 + 2ab + b^2`  and  `(a - b)^2 \u2261 a^2 - 2ab + b^2` (NEVER forget `\u00b1 2ab`!)\n"
                "\u2022 **Difference of Two Squares (`DOTS`):** `(a - b)(a + b) \u2261 a^2 - b^2`.",
            ],
            "key_terms": [
                ("Quadratic trinomial", "Degree-`2` polynomial `ax^2 + bx + c` (`a \u2260 0`)."),
                ("Difference of two squares", "`A^2 - B^2 \u2261 (A - B)(A + B)` (note `A^2 + B^2` does NOT factorise over `\u211d`!)."),
            ],
        },
        {
            "num": "5.2",
            "title": "Factorising Monic Quadratics (`x^2 + bx + c`) & Two-Stage `HCF` First!",
            "Badge": "CRITERION A, B  \u2666  PATTERN  \u2666  FACTORISATION",
            "paragraphs": [
                "**Step 0 of EVERY factorisation:** always check for a **common factor (`HCF`) FIRST**! For `2x^2 - 10x + 12`, extracting `2` gives `2(x^2 - 5x + 6) = 2(x - 2)(x - 3)`.",
                "Sign guide for `x^2 + bx + c = (x + p)(x + q)`: if `c > 0`, `p` and `q` have the **same sign** (matching `b`); if `c < 0`, `p` and `q` have **opposite signs** (larger magnitude matches `b`).",
            ],
        },
        {
            "num": "5.3",
            "title": "Factorising Non-Monic Quadratics (`ax^2 + bx + c`) by `ac`-Splitting",
            "Badge": "CRITERION A, C  \u2666  FORM  \u2666  GROUPING",
            "paragraphs": [
                "To factorise `6x^2 + 11x - 10`: (1) multiply `a \u00d7 c = 6 \u00d7 (-10) = -60`; (2) find two integers summing to `+11` with product `-60` (`+15` and `-4`); (3) split `11x` and factor by grouping: `6x^2 + 15x - 4x - 10 = 3x(2x + 5) - 2(2x + 5) = (3x - 2)(2x + 5)`!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.area_brackets(c, x, y, w, h, top_terms=("2x", "+ 5"), side_terms=("3x", "- 2"), cells=(("6x\u00b2", "+15x"), ("-4x", "-10"))),
                "h": 64,
                "cap": "2x2 area grid showing diagonal balance (6x\u00b2)(-10) = (15x)(-4x) = -60x\u00b2.",
            },
        },
        {
            "num": "5.4",
            "title": "Factorising to Simplify Quadratic Algebraic Fractions",
            "Badge": "CRITERION A, C  \u2666  SIMPLIFICATION  \u2666  DOMAINS",
            "paragraphs": [
                "To simplify `(x^2 - 9) / (x^2 + x - 6)`, factorise numerator AND denominator **completely** first: `((x - 3)(x + 3)) / ((x + 3)(x - 2)) = (x - 3) / (x - 2)` (`x \u2260 -3, 2`).",
            ],
        },
        {
            "num": "5.5",
            "title": "Fractional Linear Equations, Inequalities & Changing the Subject of a Formula",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  REARRANGEMENT",
            "paragraphs": [
                "\u2022 **Clearing Algebraic Denominators:** multiply every term on both sides by the **`LCM` of denominators**, wrapping multi-term numerators in brackets so `-` distributes across every term (`(2x+1)/3 - (x-4)/2 = 5 \u21d2 2(2x+1) - 3(x-4) = 30`)!\n"
                "\u2022 **Multi-Step Linear Inequalities:** remember that multiplying or dividing by a **negative** number **reverses `< \u2194 >`**.\n"
                "\u2022 **Rearranging Formulae (`Subject Appearing Twice`):** expand, collect **all terms containing target `x` on one side**, **factor `x` out** (`x(\u22ef) = \u22ef`), and divide!",
            ],
            "key_terms": [
                ("Subject of a formula", "Single isolated variable expressed in terms of all remaining variables."),
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Perfect Squares & Difference of Squares Mental Arithmetic",
            "problem": "Without a calculator, use algebraic identities to evaluate `(a) 103^2` and `(b) 74^2 - 26^2`.",
            "steps": [
                ("Part (a) `(100 + 3)^2`", "`100^2 + 2(100)(3) + 3^2 = 10,000 + 600 + 9 = 10,609`"),
                ("Part (b) `(74 - 26)(74 + 26)`", "`48 \u00d7 100 = 4,800`"),
            ],
            "answer": "`(a) 10,609`, `(b) 4,800`",
            "check": "Zero long multiplication needed \u2713!",
        },
        {
            "title": "Expanding Three Brackets `(x + 2)(x - 3)(2x + 1)`",
            "problem": "Expand and simplify `(x + 2)(x - 3)(2x + 1)`.",
            "steps": [
                ("Expand first pair `(x + 2)(x - 3)`", "`x^2 - x - 6`"),
                ("Multiply by `(2x + 1)`", "`2x(x^2 - x - 6) + 1(x^2 - x - 6) = 2x^3 - 2x^2 - 12x + x^2 - x - 6 = 2x^3 - x^2 - 13x - 6`"),
            ],
            "answer": "`2x^3 - x^2 - 13x - 6`",
            "check": "Test `x = 1`: `(3)(-2)(3) = -18`, and `2 - 1 - 13 - 6 = -18` \u2713.",
        },
        {
            "title": "Two-Stage `HCF` + `DOTS` Factorisation",
            "problem": "Factorise `3x^3 - 48x` completely.",
            "steps": [
                ("Extract common factor `3x` FIRST!", "`3x(x^2 - 16)`"),
                ("Apply `DOTS` to `x^2 - 4^2`", "`3x(x - 4)(x + 4)`"),
            ],
            "answer": "`3x(x - 4)(x + 4)`",
            "check": "Stopping at `3x(x^2 - 16)` loses half the marks for 'factorise completely'!",
        },
        {
            "title": "Monic Quadratic With Negative Constant",
            "problem": "Factorise `x^2 - 5x - 24`.",
            "steps": [
                ("Seek `pq = -24` and `p + q = -5`", "Factors of `-24`: `(-8)(+3) = -24` and `-8 + 3 = -5`"),
                ("Write binomials", "`(x - 8)(x + 3)`"),
            ],
            "answer": "`(x - 8)(x + 3)`",
            "check": "`x^2 + 3x - 8x - 24 = x^2 - 5x - 24` \u2713.",
        },
        {
            "title": "Non-Monic Quadratic via `ac`-Splitting",
            "problem": "Factorise `4x^2 - 8x - 5`.",
            "steps": [
                ("Compute `ac = 4 \u00d7 (-5) = -20`", "Pair with sum `-8`: `-10` and `+2`"),
                ("Split `-8x` & group", "`4x^2 - 10x + 2x - 5 = 2x(2x - 5) + 1(2x - 5) = (2x + 1)(2x - 5)`"),
            ],
            "answer": "`(2x + 1)(2x - 5)`",
            "check": "`4x^2 - 10x + 2x - 5 = 4x^2 - 8x - 5` \u2713.",
        },
        {
            "title": "Simplifying a Rational Quadratic Expression",
            "problem": "Simplify `(2x^2 + 7x + 3) / (4x^2 - 1)`.",
            "steps": [
                ("Factorise numerator (`ac=6 \u2192 6,1`) & `DOTS` denominator", "`[(2x + 1)(x + 3)] / [(2x - 1)(2x + 1)]`"),
                ("Cancel `(2x + 1)` (`x \u2260 -1/2`)", "`(x + 3) / (2x - 1)`"),
            ],
            "answer": "`(x + 3) / (2x - 1)`",
            "check": "At `x = 2`: `25 / 15 = 5/3`, and `5 / 3 = 5/3` \u2713.",
        },
        {
            "title": "Making `x` the Subject When `x` Appears Twice",
            "problem": "Make `x` the subject of `y = (3x - 2) / (x + 4)`.",
            "steps": [
                ("Multiply by `(x + 4)` and expand", "`y(x + 4) = 3x - 2 \u21d2 xy + 4y = 3x - 2`"),
                ("Collect `x`-terms on one side & factorise `x`!", "`4y + 2 = 3x - xy = x(3 - y) \u21d2 x = (4y + 2) / (3 - y)`"),
            ],
            "answer": "`x = (4y + 2) / (3 - y)` (`y \u2260 3`)",
            "check": "Test `x = 2 \u2192 y = 4/6 = 2/3`; formula gives `(8/3 + 2)/(7/3) = (14/3)/(7/3) = 2` \u2713!",
        },
    ],
    "mispractices": [
        {"title": "'Freshman's Dream': `(x + 4)^2 = x^2 + 16`!", "work": "Squared each term separately and dropped `+ 8x`.", "prompt": "Draw the `(x+4) \u00d7 (x+4)` square: where did the two `4x` strips go?!", "fix": "`(x + 4)^2 = x^2 + 8x + 16`!"},
        {"title": "Cancelling `x^2` Across `+` and `-`!", "work": "`(x^2 - 9) / (x^2 - 3x) = -9 / (-3x) = 3/x`.", "prompt": "Factorise BEFORE cancelling!", "fix": "`(x - 3)(x + 3) / [x(x - 3)] = (x + 3) / x`."},
        {"title": "Trying to Factorise a **Sum** of Two Squares `x^2 + 9`!", "work": "`x^2 + 9 = (x + 3)(x + 3)` (or `(x-3)(x+3)`).", "prompt": "Expand both guesses!", "fix": "`x^2 + 9` is **irreducible** over the real numbers!"},
        {"title": "Swapping Signs in `x^2 - 5x - 24 \u2192 (x + 8)(x - 3)`", "work": "Got `+5x` instead of `-5x`.", "prompt": "Always FOIL/check middle term!", "fix": "Larger magnitude takes the `-` sign: `(x - 8)(x + 3)`."},
        {"title": "Forgetting `2` in `(4x^2 - 9) = (4x - 3)(4x + 3)`!", "work": "Didn't square-root `4`!", "prompt": "`(4x)(4x) = 16x^2 \u2260 4x^2`!", "fix": "`(2x)^2 - 3^2 = (2x - 3)(2x + 3)`."},
        {"title": "Sign Error Grouping Negative Second Pair (`-4x - 10`)", "work": "`6x^2 + 15x - 4x - 10 = 3x(2x+5) - 2(2x-5)` (brackets don't match!).", "prompt": "Check `-2 \u00d7 (+5) = -10`!", "fix": "`-2(2x + 5)` makes both brackets `(2x + 5)`."},
        {"title": "Dropping Extracted `HCF` `2` After Factorising!", "work": "`2x^2 - 8 = x^2 - 4 = (x - 2)(x + 2)`.", "prompt": "Is this an equation `= 0` or an **expression**?", "fix": "You CANNOT divide an expression by `2`! Keep `2`: **`2(x - 2)(x + 2)`**."},
        {"title": "Putting `ac`-Split Numbers Straight Into `(x + 15)(x - 4)` When `a = 6`!", "work": "`6x^2 + 11x - 10 = (x + 15)(x - 4)`.", "prompt": "`(x)(x) = x^2 \u2260 6x^2`!", "fix": "Use `15` and `-4` to **split `11x`**, then group into `(3x - 2)(2x + 5)`."},
    ],
    "challenge_spotlight": {
        "title": "Sophie Germain's Clever Factorisation of `n^4 + 4`!",
        "problem": "Prove that `n^4 + 4` is **composite** (never prime!) for **every integer `n > 1`** by completing the square `+ 4n^2 - 4n^2`!",
        "hint": "Rewrite `n^4 + 4 = (n^4 + 4n^2 + 4) - 4n^2 = (n^2 + 2)^2 - (2n)^2` and apply `DOTS`!",
        "solution_outline": "`(n^2 + 2 - 2n)(n^2 + 2 + 2n) = ((n - 1)^2 + 1)((n + 1)^2 + 1)`. For every `n > 1`, both factors are integers `> 1`, so `n^4 + 4` is composite! (`n=1` gives `1^4+4 = 5`, the sole prime!)",
    },
    "applications_title": "Garden Walkway Borders, Sheet-Metal Fabrication, Cryptography & Area Identities",
    "idu": ("Design & Computer Science", "Optimising rectangular packaging layouts and understanding RSA prime-factorisation asymmetry."),
    "service": "Community Project: Designing uniform-border raised vegetable beds and paving budgets for a neighbourhood garden.",
    "rubrics": default_rubrics(4, "Garden Border & Sheet-Metal Tray Quadratic Design"),
    "summary": [
        "`(a \u00b1 b)^2 \u2261 a^2 \u00b1 2ab + b^2`;  `a^2 - b^2 \u2261 (a - b)(a + b)`.",
        "**Always extract `HCF` first** before looking for `DOTS` or trinomial factorisation.",
        "Monic `x^2 + bx + c = (x + p)(x + q)` where `p + q = b` and `pq = c`.",
        "Non-monic `ax^2 + bx + c`: find `m_1 + m_2 = b` with `m_1 m_2 = ac`, split `bx`, and group.",
    ],
    "glossary": [
        ("Binomial", "Two-term algebraic expression such as `2x - 5`."),
        ("Monic quadratic", "Quadratic `x^2 + bx + c` with leading `x^2` coefficient `a = 1`."),
        ("Non-monic quadratic", "Quadratic `ax^2 + bx + c` with leading coefficient `a \u2260 1`."),
        ("Difference of two squares (`DOTS`)", "Identity `A^2 - B^2 \u2261 (A - B)(A + B)`."),
        ("Irreducible over `\u211d`", "Cannot be factored into lower-degree polynomials with real coefficients (`x^2 + 4`)."),
    ],
    "reflections": [
        "Why does substituting `x = 2` or `x = 3` into both your original expression and factored answer guarantee `99.9%` self-checking accuracy?",
        "How did Sophie Germain turn a sum `n^4 + 4` into a *difference* of two squares?",
        "Why can you divide an *equation* `2x^2 - 8 = 0` by `2`, yet NEVER drop `2` from the *expression* `2x^2 - 8`?",
        "Before we solve simultaneous systems in Chapter 7 and quadratics in Chapter 8, let's master coordinate distance, perpendicular lines, and loci in Chapter 6!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
