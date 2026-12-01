"""MYP Mathematics 4 — Chapter 02: Fractional Indices, Surds, Bounds and Algebraic Number Proof."""
import diagrams as D
from qgen_myp4 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 2,
    "branch": "Number",
    "unit_title": "Exact Real Structure, Error Propagation & Deductive Number Proof",
    "title": "Indices, Standard Form, Surds, Bounds and Algebraic Number Proof",
    "kicker": "NUMBER  \u00b7  STANDARD & [EXTENDED]  \u00b7  INDICES, STANDARD FORM, SURDS & BOUNDS",
    "key_concept": "Logic",
    "related_concepts": "Equivalence, Approximation, Validity",
    "global_context": "Scientific and technical innovation",
    "exploration": "opportunity, risk, consequences and responsibility",
    "soi": "Deductive algebraic logic proves universal equivalences while propagated approximation bounds quantify engineering risk and valid safety margins.",
    "factual": "How do fractional exponents, conjugate surd rationalisation, standard form, propagated error bounds, and parity proofs `(2k, 2k+1)` work?",
    "conceptual": "Why can empirical examples suggest a number conjecture, yet only deductive algebraic logic establish its validity across infinitely many integers?",
    "debatable": "When engineering tolerances carry life-critical consequences, how wide a worst-case approximation bound should responsible designers demand?",
    "concept_link": "Algebraic proof uses deductive **logic** to guarantee **validity** and radical **equivalence**, while interval arithmetic bounds **approximation** error.",
    "gc_link": "Connected to **Scientific and technical innovation** (*opportunity, risk, consequences and responsibility*), error propagation governs spacecraft, dosage, and bridge safety.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (deductive proof vs finite examples) & Communication (`[EXTENDED]` bound accuracy)",
    "intro": (
        "Opening the **MYP 4\u20135 Standard & `[EXTENDED]` pathway**, Chapter 2 elevates Year 3 indices, surds, and "
        "error intervals to pre-Diploma rigour: solving **common-base exponential equations (`a^{f(x)} = a^{g(x)}`)**, "
        "**`[EXTENDED]` binomial-conjugate surd rationalisation**, **multi-step upper/lower bound propagation** to a "
        "**suitable degree of accuracy**, and **deductive parity & divisibility proofs** over `\u2124`."
    ),
    "objectives": [
        "Solve exponential equations by rewriting powers to a common prime base (`8^{x-1} = 4^{x+2} \u21d2 2^{3x-3} = 2^{2x+4}`).",
        "Expand surd binomials `(a + b\u221ac)(d + e\u221ac)` and **`[EXTENDED]`** rationalise `p / (q \u00b1 r\u221as)` via difference-of-squares conjugates.",
        "Prove parity, consecutive-integer, and divisibility theorems algebraically using `2n`, `2n + 1`, and factorised forms.",
        "**`[EXTENDED]`** Propagate upper and lower bounds through non-linear formulas (`P = V^2/R`, `T = 2\u03c0\u221a(L/g)`) and state answers to the **most accurate agreed precision**.",
    ],
    "prior": "MYP 3 Chapters 2 & 3 (Fractional indices `a^{m/n}`, surd rules & single-step rounding intervals)",
    "warmup_diag": lambda c, x, y, w, h: D.bounds_interval(c, x, y, w, h, center="12.0 V", lo="11.5 V", hi="12.5 V", unit=""),
    "warmup_diag_h": 58,
    "explore": {
        "title": "Why `1,000,000` Examples Never Prove a Theorem—Yet Two Lines of Algebra Do!",
        "intro": "Square five consecutive odd numbers (`1^2, 3^2, 5^2, 7^2, 9^2`) and divide each by `8`.",
        "steps": [
            "Check `1, 9, 25, 49, 81` modulo `8`: every single remainder is **`1`**!",
            "Write *any* odd integer as `2n + 1` (`n \u2208 \u2124`) and expand `(2n + 1)^2 = 4n^2 + 4n + 1 = 4n(n + 1) + 1`!",
            "Why MUST one of the two consecutive integers `n` or `n + 1` be **even** (`2k`), making `4n(n + 1) = 8k`?!",
        ],
        "conjecture": "Every odd square `(2n + 1)^2 = 8k + 1` leaves remainder `1` on division by `8` for **all infinitely many** odd integers!",
    },
    "sections": [
        {
            "num": "2.1",
            "title": "Common-Base Exponential Equations & Rational Index Algebra",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  STANDARD",
            "paragraphs": [
                "Because `f(x) = a^x` (`a > 0, a \u2260 1`) is strictly one-to-one, **`a^{u} = a^{v} \u21d4 u = v`**! Whenever an equation mixes powers of `4, 8, 16, 1/32` (or `9, 27, 1/81`), rewrite every factor as a power of the **same prime base** (`2` or `3`), combine exponents using index laws, and equate exponents!",
            ],
            "key_terms": [
                ("Prime-base reduction", "Rewriting `4^x, 8^y, (1/2)^z` as `2^{2x}, 2^{3y}, 2^{-z}` to equate exponents."),
                ("Agreed accuracy", "Finest decimal/s.f. precision to which `LB` and `UB` both round identically."),
            ],
        },
        {
            "num": "2.2",
            "title": "Surd Algebra & `[EXTENDED]` Binomial Conjugate Rationalisation",
            "Badge": "CRITERION A, C  \u2666  FORM  \u2666  [EXTENDED]",
            "paragraphs": [
                "In **`[EXTENDED]`** Mathematics, denominators of the form `p \u00b1 q\u221ar` or `\u221aa \u00b1 \u221ab` are cleared by multiplying numerator and denominator by the **conjugate** (`p \u2213 q\u221ar`), exploiting `(p - q\u221ar)(p + q\u221ar) = p^2 - q^2 r \u2208 \u211a`!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.area_brackets(c, x, y, w, h, top_terms=("3", "+\u221a5"), side_terms=("3", "-\u221a5"), cells=(("9", "+3\u221a5"), ("-3\u221a5", "-5"))),
                "h": 58,
                "cap": "[EXTENDED] Conjugate product (3 + \u221a5)(3 - \u221a5) = 9 - 5 = 4: cross-surds cancel identically.",
            },
        },
        {
            "num": "2.3",
            "title": "Deductive Algebraic Number Proofs (Parity, Consecutive & Multiples)",
            "Badge": "CRITERION B, C  \u2666  VALIDITY  \u2666  PROOF",
            "paragraphs": [
                "Standard proof representations over `n \u2208 \u2124`:\n"
                "\u2022 **Any even / odd integer:** `2n` / `2n + 1` (**two independent** evens/odds require **two letters** `2m` and `2n`!).\n"
                "\u2022 **Consecutive integers:** `n, n + 1, n + 2` (consecutive evens: `2n, 2n + 2`).\n"
                "\u2022 **Proving divisibility by `k`:** manipulate into **`k \u00d7 (integer expression)`** and state explicitly why the bracket is an integer!",
            ],
        },
        {
            "num": "2.4",
            "title": "`[EXTENDED]` Non-Linear Bound Propagation & Suitable Accuracy",
            "Badge": "CRITERION A, D  \u2666  APPROXIMATION  \u2666  [EXTENDED]",
            "paragraphs": [
                "For positive measurements in `P = V^2 / R`: **`UB(P) = (UB(V))^2 / LB(R)`** and **`LB(P) = (LB(V))^2 / UB(R)`**. When asked for the value of `P` *'to a suitable degree of accuracy'*, compare `LB(P)` and `UB(P)` digit-by-digit and round to the **finest place where both round to the exact same number**!",
            ],
        },
        {
            "num": "2.5",
            "title": "Standard Form (`A \u00d7 10^k`) Operations & Absolute Value (`|x|`)",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  SCIENTIFIC SCALE",
            "paragraphs": [
                "In **scientific notation (standard form) `A \u00d7 10^k`**, the mantissa MUST satisfy **`1 \u2264 |A| < 10`** with integer `k \u2208 \u2124`:\n"
                "\u2022 **Multiplication / Division:** multiply/divide mantissas, add/subtract powers of `10`, then **re-normalise** (`e.g. 24 \u00d7 10^7 = 2.4 \u00d7 10^8`; `0.4 \u00d7 10^{-5} = 4.0 \u00d7 10^{-6}`)!\n"
                "\u2022 **Addition / Subtraction:** rewrite to the **same power of `10`** before adding/subtracting mantissas (`3.8 \u00d7 10^6 + 4.5 \u00d7 10^5 = (3.8 + 0.45) \u00d7 10^6 = 4.25 \u00d7 10^6`).\n"
                "\u2022 **Absolute Value `|x|`:** distance from `0` on the real line (`|x| = x` if `x \u2265 0`, `-x` if `x < 0`), measuring **absolute error `|x_{approx} - x_{exact}|`** and **percentage error `(|x_{approx} - x_{exact}| / |x_{exact}|) \u00d7 100%`**!",
            ],
            "key_terms": [
                ("Standard form (`A \u00d7 10^k`)", "Scientific representation with `1 \u2264 |A| < 10` and `k \u2208 \u2124`."),
                ("Percentage error", "`(|approx - exact| / |exact|) \u00d7 100%`, always non-negative via `|\u00b7|`."),
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Solving a Multi-Base Exponential Equation",
            "problem": "Solve `9^{x+1} = 27^{2x-1}` without a calculator.",
            "steps": [
                ("Rewrite `9 = 3^2` and `27 = 3^3`", "`(3^2)^{x+1} = (3^3)^{2x-1} \u21d2 3^{2x+2} = 3^{6x-3}`"),
                ("Equate exponents of base `3`", "`2x + 2 = 6x - 3 \u21d2 4x = 5 \u21d2 x = 5/4 = 1.25`"),
            ],
            "answer": "`x = 5/4`",
            "check": "`9^{2.25} = 3^{4.5}` and `27^{1.5} = 3^{4.5}` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Equating Rational & Surd Parts",
            "problem": "Given `(3 + 2\u221a5)(a - \u221a5) = 2 + b\u221a5` where `a, b \u2208 \u2124`, find `a` and `b`.",
            "steps": [
                ("Expand LHS", "`3a - 3\u221a5 + 2a\u221a5 - 10 = (3a - 10) + (2a - 3)\u221a5`"),
                ("Match rational & `\u221a5` coefficients!", "`3a - 10 = 2 \u21d2 a = 4`; then `b = 2(4) - 3 = 5`"),
            ],
            "answer": "`a = 4, b = 5`",
            "check": "Since `\u221a5` is irrational, `p + q\u221a5 = r + s\u221a5` (`p,q,r,s \u2208 \u211a`) forces `p = r` AND `q = s`!",
        },
        {
            "title": "`[EXTENDED]` Rationalising Two-Surd Denominators",
            "problem": "Simplify `8 / (\u221a7 - \u221a3)` to exact surd form.",
            "steps": [
                ("Multiply by `(\u221a7 + \u221a3) / (\u221a7 + \u221a3)`", "`8(\u221a7 + \u221a3) / ((\u221a7)^2 - (\u221a3)^2) = 8(\u221a7 + \u221a3) / 4`"),
                ("Cancel factor `4`", "`2(\u221a7 + \u221a3)`"),
            ],
            "answer": "`2(\u221a7 + \u221a3)`",
            "check": "`2(\u221a7+\u221a3)(\u221a7-\u221a3) = 2(7-3) = 8` \u2713.",
        },
        {
            "title": "Deductive Divisibility Proof",
            "problem": "Prove algebraically that the difference between the squares of any two consecutive odd integers is always a multiple of `8`.",
            "steps": [
                ("Let consecutive odds be `2n - 1` and `2n + 1` (`n \u2208 \u2124`)", "`(2n + 1)^2 - (2n - 1)^2 = (4n^2 + 4n + 1) - (4n^2 - 4n + 1) = 8n`"),
                ("Conclude deductively", "Since `n \u2208 \u2124`, `8n` is `8 \u00d7 (integer)`, hence always a multiple of `8` \u25a0"),
            ],
            "answer": "`(2n+1)^2 - (2n-1)^2 \u2261 8n`",
            "check": "Test `n=3`: `7^2 - 5^2 = 49 - 25 = 24 = 8(3)` \u2713.",
        },
        {
            "title": "`[EXTENDED]` Bound Propagation & Suitable Degree of Accuracy",
            "problem": "Centripetal acceleration `a = v^2 / r`, where `v = 14.2 m/s` (`1` d.p.) and `r = 8.4 m` (`1` d.p.). Find `LB(a)`, `UB(a)`, and `a` to a **suitable degree of accuracy**.",
            "steps": [
                ("Bounds of inputs", "`v \u2208 [14.15, 14.25)`, `r \u2208 [8.35, 8.45)`"),
                ("Compute `LB` and `UB`", "`LB = 14.15^2 / 8.45 \u2248 23.695`; `UB = 14.25^2 / 8.35 \u2248 24.319`"),
                ("Compare rounding!", "At `2` s.f.: `23.695 \u2192 24` and `24.319 \u2192 24` (**agree!**); at `1` d.p. (`23.7` vs `24.3`) they disagree!"),
            ],
            "answer": "`a = 24 m/s^2` (`2` s.f., since both bounds round to `24`)",
            "check": "Never quote `24.01 m/s^2` when uncertainty spans `0.6 m/s^2`!",
        },
        {
            "title": "Negative Fractional Index With Mixed Number!",
            "problem": "Evaluate `(2 1/4)^{-3/2}` as an exact fraction.",
            "steps": [
                ("Convert mixed number to improper fraction FIRST!", "`2 1/4 = 9/4`"),
                ("Flip (`-`) \u2192 root (`/2`) \u2192 power (`3`)", "`(9/4)^{-3/2} = (4/9)^{3/2} = (2/3)^3 = 8/27`"),
            ],
            "answer": "`8/27`",
            "check": "Never apply exponents separately to `2` and `1/4` in `2 + 1/4`!",
        },
        {
            "title": "Non-Calculator Standard Form Quotient & Difference",
            "problem": "Without a calculator, give `(a) (3.6 \u00d7 10^{-4}) \u00f7 (9.0 \u00d7 10^{-8})` and `(b) (6.2 \u00d7 10^7) - (7.5 \u00d7 10^6)` in standard form.",
            "steps": [
                ("Part (a) divide mantissas & subtract exponents (`-4 - (-8) = +4`)", "`0.4 \u00d7 10^4 = 4.0 \u00d7 10^3` (re-normalising `0.4 \u2192 4.0 \u00d7 10^{-1}`!)"),
                ("Part (b) match `10^7` (`7.5 \u00d7 10^6 = 0.75 \u00d7 10^7`)", "`(6.2 - 0.75) \u00d7 10^7 = 5.45 \u00d7 10^7`"),
            ],
            "answer": "`(a) 4.0 \u00d7 10^3`, `(b) 5.45 \u00d7 10^7`",
            "check": "`0.00036 / 0.00000009 = 36000 / 9 = 4000 = 4.0 \u00d7 10^3` \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Using the SAME Letter `n` for 'Any Two Odd Numbers'!", "work": "Let the two odd numbers be `2n + 1` and `2n + 3`.", "prompt": "Wait—`2n+1` and `2n+3` are **consecutive** odds, NOT *any* two odds!", "fix": "For *any* two independent odd numbers, use **two variables** `2m + 1` and `2n + 1`!"},
        {"title": "Multiplying Bases `2^x \u00d7 4^x = 8^{2x}`!", "work": "`2^x \u00d7 4^x = 8^{2x}`.", "prompt": "Convert `4^x = 2^{2x}`!", "fix": "`2^x \u00d7 2^{2x} = 2^{3x} = 8^x`."},
        {"title": "Testing `n = 1, 2, 3` and Writing 'Hence Proved'!", "work": "Checked `3` numbers and claimed proof.", "prompt": "Euler's `n^2 + n + 41` is prime for `n = 0..39` and fails at `n = 40`!", "fix": "Universal proof over `\u2124` **requires general algebra**."},
        {"title": "Writing `(2 1/4)^{1/2} = \u221a2 + \u221a(1/4)`!", "work": "Split mixed number across `+`.", "prompt": "`2 1/4` means `2 + 1/4 = 9/4`!", "fix": "Always convert mixed numbers to `9/4` first (`\u221a(9/4) = 3/2`)."},
        {"title": "Quoting `UB` to `4` d.p. When Asked for 'Suitable Accuracy'", "work": "Gave midpoint `(LB + UB)/2 = 24.007`.", "prompt": "Check which digits are actually **certain** across `[LB, UB]`!", "fix": "Round to the finest precision where `LB` and `UB` round identically."},
        {"title": "Forgetting to Multiply the Numerator by the Conjugate", "work": "`8/(\u221a7-\u221a3) = 8/(7-3) = 2`.", "prompt": "Multiplying denominator alone changes the number!", "fix": "Multiply by `(\u221a7+\u221a3)/(\u221a7+\u221a3) = 1`."},
        {"title": "Using `UB / UB` for Upper Bound of a Quotient", "work": "`UB(V^2 / R) = UB(V)^2 / UB(R)`.", "prompt": "Smaller denominator \u2192 larger fraction!", "fix": "Divide `UB(V)^2` by **`LB(R)`**."},
        {"title": "Stopping Divisibility Proof at `8n + 16` Without Factorising `8(n + 2)`", "work": "Left `8n + 16` unfactorised.", "prompt": "Make the factor `8` explicit!", "fix": "Write `= 8(n + 2)`, where `n + 2 \u2208 \u2124`."},
    ],
    "challenge_spotlight": {
        "title": "`[EXTENDED]` Nested Radical Miracle: Simplifying `\u221a(7 + 4\u221a3)`!",
        "problem": "Can a square root of a surd collapse into a clean surd? Prove that `\u221a(7 + 4\u221a3) = 2 + \u221a3`!",
        "hint": "Square `(2 + \u221a3)^2` and confirm `2 + \u221a3 > 0`!",
        "solution_outline": "`(2 + \u221a3)^2 = 4 + 4\u221a3 + 3 = 7 + 4\u221a3`! Since `2 + \u221a3 > 0`, the principal square root `\u221a(7 + 4\u221a3) = 2 + \u221a3`!",
    },
    "applications_title": "Electrical Engineering Tolerances (`P = V^2/R`), Cryptography Number Proofs & Precision Metrology",
    "idu": ("Sciences (Physics — Uncertainty Propagation in Lab Reports)", "Comparing worst-case interval bounds `[LB, UB]` with percentage uncertainty rules (`2 \u00d7 %\u0394V + %\u0394R`)."),
    "service": "Community Project: Computing worst-case material bounds so timber and paint orders never run short mid-build.",
    "rubrics": default_rubrics(1, "Circuit Power Tolerance & Consecutive-Square Proof"),
    "summary": [
        "Common-base exponential law: `a^u = a^v \u21d4 u = v` (`a > 0, a \u2260 1`).",
        "**`[EXTENDED]`** Conjugate `(p - q\u221ar)(p + q\u221ar) = p^2 - q^2 r` clears binomial surd denominators.",
        "Algebraic proofs use `2n` (even), `2n+1` (odd), and factor `k(\u22ef)` for divisibility by `k`.",
        "**`[EXTENDED]`** Suitable accuracy is the finest precision to which `LB` and `UB` both round identically.",
    ],
    "glossary": [
        ("Common-base reduction", "Expressing powers of `4, 8, 16` as powers of `2` to equate exponents."),
        ("Surd conjugate", "Expression `p \u2213 q\u221ar` paired with `p \u00b1 q\u221ar` so their product is rational."),
        ("Deductive proof", "Logical algebraic derivation valid for every element of a domain."),
        ("Suitable degree of accuracy", "Most precise rounding shared by both `LB` and `UB`."),
    ],
    "reflections": [
        "Why must 'any two odd integers' use `2m + 1` and `2n + 1` rather than `2n + 1` and `2n + 3`?",
        "How does reporting `a = 24 m/s^2` (`agreed precision of LB and UB`) model intellectual honesty in science?",
        "How do common-base exponential equations prepare us for Continuous Growth & Logarithms in MYP 5?",
        "Next in Chapter 3: putting exponential multipliers to work across Effective Annual Rates, inflation, and loan amortisation!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
