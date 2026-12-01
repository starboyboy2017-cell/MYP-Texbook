"""MYP Mathematics 3 — Chapter 02: Integer & Fractional Indices and Standard Form (A × 10^n)."""
import diagrams as D
from qgen_myp3 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 2,
    "branch": "Number",
    "unit_title": "Rational Powers & Cosmic/Atomic Magnitudes",
    "title": "Integer & Fractional Indices and Standard Form (A \u00d7 10^n)",
    "kicker": "NUMBER  \u00b7  FRACTIONAL INDICES a^(m/n) & STANDARD FORM",
    "key_concept": "Form",
    "related_concepts": "Representation, Quantity, Simplification",
    "global_context": "Orientation in space and time",
    "exploration": "epochs, eras, turning points and \"big history\"",
    "soi": "Negative indices and scientific standard form achieve extreme simplification, representing quantities from sub-atomic wavelengths to cosmic big history.",
    "factual": "How do zero, negative, and unit-fraction exponents combine with standard form `A × 10^k` in multiplication, division, and addition?",
    "conceptual": "Why does preserving the division index pattern across decreasing powers compel `a^0 = 1` and `a^{-n} = 1/a^n` in exponential form?",
    "debatable": "Does compressing vast cosmic timescales and microscopic quantities into powers of ten make them easier to grasp, or numb our sense of awe?",
    "concept_link": "Standard **form** (`A × 10^k`) and integer exponent laws apply **simplification** to extreme **quantities** through one consistent power-of-ten **representation**.",
    "gc_link": "Exploring **Orientation in space and time** (*epochs, eras, turning points and \"big history\"*), scientific notation spans geological epochs, light-years, and atomic radii.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (generalising integer laws to rational powers) & Communication (strict scientific form)",
    "intro": (
        "Picking up directly from MYP 2 Chapter 4's negative integer exponents (`a^{-n} = 1/a^n`), *MYP Mathematics 3* "
        "opens by asking: **what could `a^{1/2}` or `8^{2/3}` possibly mean?** Requiring the power-of-a-power law "
        "`(a^p)^q = a^{pq}` to stay unbroken forces `a^{1/n} = \u207f\u221aa` and `a^{m/n} = (\u207f\u221aa)^m`! Alongside rational "
        "indices, we master **scientific standard form `A \u00d7 10^n`** (`1 \u2264 A < 10`) and common-base exponential equations."
    ),
    "objectives": [
        "Define and evaluate fractional and negative-fractional indices `a^{1/n} = \u207f\u221aa`, `a^{m/n} = (\u207f\u221aa)^m`, and `a^{-m/n} = 1/(\u207f\u221aa)^m`.",
        "Convert numbers of any magnitude into and out of strict standard form `A \u00d7 10^n` (`1 \u2264 A < 10, n \u2208 \u2124`).",
        "Multiply, divide, add, and subtract numbers in standard form (with and without a calculator).",
        "Solve exponential equations (`4^{x-1} = 32`) by rewriting both sides over a common prime base.",
    ],
    "prior": "MYP 2 Chapters 4 & 5 (Negative integer indices `a^{-n}` and algebraic index laws)",
    "warmup_diag": lambda c, x, y, w, h: D.number_line(c, x, y, w, h, vmin=1, vmax=10, step=3, marks=((3.2, "A = 3.2"),)),
    "warmup_diag_h": 54,
    "explore": {
        "title": "Why Does `(9^{1/2})^2 = 9^1` Force `9^{1/2} = \u221a9 = 3`?",
        "intro": "Suppose we insist that `(a^p)^q = a^{p \u00d7 q}` continues to hold even when `p` is a fraction!",
        "steps": [
            "Evaluate `(9^{1/2})^2` using `(a^p)^q = a^{pq}`: since `(1/2) \u00d7 2 = 1`, its square must equal `9^1 = 9`!",
            "What positive number squared equals `9` (`\u221a9 = 3`)? Now test `(8^{1/3})^3 = 8^1 = 8` (`\u221b8 = 2`).",
            "Compare computing `27^{2/3}` as `\u221b(27^2) = \u221b729` vs `(\u221b27)^2 = 3^2 = 9`: why is **root first, power second** dramatically easier mentally?",
        ],
        "conjecture": "Denominator = **root**, numerator = **power**, minus sign = **reciprocal**: `a^{-m/n} = 1 / (\u207f\u221aa)^m`!",
    },
    "sections": [
        {
            "num": "2.1",
            "title": "Unit-Fraction & Rational Exponents (`a^{1/n}` and `a^{\u00b1 m/n}`)",
            "Badge": "CRITERION A, B  \u2666  FORM  \u2666  EQUIVALENCE",
            "paragraphs": [
                "For `a > 0` and integer `n \u2265 2`, `a^{1/n} = \u207f\u221aa` and `a^{m/n} = (\u207f\u221aa)^m = \u207f\u221a(a^m)`. Always take the **`n`-th root FIRST** (`(\u207f\u221aa)^m`) so numbers shrink before you raise them to power `m`: `64^{-2/3} = 1 / (\u221b64)^2 = 1 / 4^2 = 1/16`!",
            ],
            "key_terms": [
                ("Fractional index", "`a^{m/n} = (\u207f\u221aa)^m`: denominator `n` takes the root, numerator `m` raises to the power."),
                ("Standard form", "`A \u00d7 10^n` where mantissa `1 \u2264 A < 10` and exponent `n \u2208 \u2124`."),
            ],
        },
        {
            "num": "2.2",
            "title": "Common-Base Exponential Equations (`a^{f(x)} = a^{g(x)}`)",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  PRIMES",
            "paragraphs": [
                "Because `y = a^x` (`a > 0, a \u2260 1`) is strictly one-to-one, `a^u = a^v \u21d4 u = v`! Whenever bases belong to the same prime-power family (`2, 4, 8, 16, 32` or `3, 9, 27, 81`), rewrite both sides over that common prime: `9^{x+1} = 27^x \u21d2 (3^2)^{x+1} = (3^3)^x \u21d2 2x + 2 = 3x \u21d2 x = 2`.",
            ],
        },
        {
            "num": "2.3",
            "title": "Standard Form (`A \u00d7 10^n`) — Representation & Ordering",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  MAGNITUDE",
            "paragraphs": [
                "A positive number is in **strict standard form** `A \u00d7 10^n` if and only if **`1 \u2264 A < 10`** and `n` is an integer (`24 \u00d7 10^5` and `0.7 \u00d7 10^{-3}` are **NOT** in standard form!). To compare two numbers in standard form, compare **exponent `n` first** (`9.8 \u00d7 10^6 < 1.2 \u00d7 10^7`), and compare `A` only when exponents tie.",
            ],
        },
        {
            "num": "2.4",
            "title": "Multiplying, Dividing & Adding/Subtracting in Standard Form",
            "Badge": "CRITERION A, D  \u2666  QUANTITY  \u2666  OPERATIONS",
            "paragraphs": [
                "**Multiply/Divide:** group mantissas and powers of `10`, then re-normalise if `A \u2265 10` or `A < 1` (`(4 \u00d7 10^5)(6 \u00d7 10^3) = 24 \u00d7 10^8 = 2.4 \u00d7 10^9`).",
                "**Add/Subtract:** you **cannot** add exponents! Factor out the larger power of `10` (aligning place value): `5.2 \u00d7 10^7 + 6.0 \u00d7 10^6 = (5.2 + 0.6) \u00d7 10^7 = 5.8 \u00d7 10^7`.",
            ],
            "why_title": "Why `24 \u00d7 10^8` Becomes `2.4 \u00d7 10^9` (Not `10^7`!)",
            "why_body": "Dividing `24` by `10` (`2.4`) must be compensated by **multiplying** `10^8` by `10` (`10^9`) so the product `(24 \u00f7 10) \u00d7 (10^8 \u00d7 10)` stays completely unchanged!",
        },
    ],
    "worked_examples": [
        {
            "title": "Negative Fractional Exponents on Fractions",
            "problem": "Evaluate `(a) 32^{-3/5}` and `(b) (27/8)^{-2/3}` without a calculator.",
            "steps": [
                ("Part (a) 5th root of 32 = 2", "`1 / (32^{1/5})^3 = 1 / 2^3 = 1/8`"),
                ("Part (b) flip fraction, cube-root, then square", "`(8/27)^{2/3} = (2/3)^2 = 4/9`"),
            ],
            "answer": "`(a) 1/8`, `(b) 4/9`",
            "check": "`(27/8)^{2/3} = 9/4`, reciprocal is `4/9` \u2713.",
        },
        {
            "title": "Algebraic Simplification With Fractional Indices",
            "problem": "Simplify `(16x^8 y^{-4})^{3/4}` with positive indices only.",
            "steps": [
                ("Apply `3/4` to `16`, `x^8`, and `y^{-4}`", "`16^{3/4} \u00b7 x^{8 \u00d7 3/4} \u00b7 y^{-4 \u00d7 3/4} = 2^3 x^6 y^{-3}`"),
                ("Rewrite `y^{-3}` in denominator", "`8x^6 / y^3`"),
            ],
            "answer": "`8x^6 / y^3`",
            "check": "`(\u2074\u221a16)^3 = 2^3 = 8` \u2713.",
        },
        {
            "title": "Solving an Index Equation via Prime Base `2`",
            "problem": "Solve `8^{x - 1} = 1 / 16`.",
            "steps": [
                ("Rewrite `8 = 2^3` and `1/16 = 2^{-4}`", "`(2^3)^{x - 1} = 2^{-4} \u21d2 2^{3x - 3} = 2^{-4}`"),
                ("Equate exponents", "`3x - 3 = -4 \u21d2 3x = -1 \u21d2 x = -1/3`"),
            ],
            "answer": "`x = -1/3`",
            "check": "`8^{-4/3} = 1 / (\u221b8)^4 = 1 / 2^4 = 1/16` \u2713!",
        },
        {
            "title": "Multiplying & Dividing in Standard Form",
            "problem": "Calculate `(a) (4.5 \u00d7 10^{-4}) \u00d7 (6 \u00d7 10^9)` and `(b) (2.4 \u00d7 10^5) \u00f7 (8 \u00d7 10^{-3})` in standard form.",
            "steps": [
                ("Part (a) product & re-normalise", "`27 \u00d7 10^5 = 2.7 \u00d7 10^6`"),
                ("Part (b) quotient (`5 - (-3) = +8`!) & re-normalise", "`0.3 \u00d7 10^8 = 3.0 \u00d7 10^7`"),
            ],
            "answer": "`(a) 2.7 \u00d7 10^6`, `(b) 3 \u00d7 10^7`",
            "check": "Watch `5 - (-3) = 8`, then `0.3 = 3 \u00d7 10^{-1} \u2192 10^7` \u2713.",
        },
        {
            "title": "Adding & Subtracting Numbers in Standard Form",
            "problem": "Evaluate `(7.4 \u00d7 10^8) - (6.5 \u00d7 10^7)` in standard form.",
            "steps": [
                ("Rewrite `6.5 \u00d7 10^7` as `0.65 \u00d7 10^8`", "`(7.4 - 0.65) \u00d7 10^8 = 6.75 \u00d7 10^8`"),
            ],
            "answer": "`6.75 \u00d7 10^8`",
            "check": "`740,000,000 - 65,000,000 = 675,000,000` \u2713.",
        },
        {
            "title": "Atomic Mass & Avogadro Scale Calculation",
            "problem": "One carbon-12 atom has mass `1.99 \u00d7 10^{-23} g`. How many carbon atoms are in a `0.6 g` pencil-lead sample (`3` s.f.)?",
            "steps": [
                ("Divide total mass by mass per atom", "`0.6 / (1.99 \u00d7 10^{-23}) \u2248 0.3015 \u00d7 10^{23}`"),
                ("Normalise to `[1, 10)`", "`3.02 \u00d7 10^{22}` atoms"),
            ],
            "answer": "`3.02 \u00d7 10^{22}` atoms",
            "check": "Half of `12 g` (`1` mole `\u2248 6.02 \u00d7 10^{23}`) divided by `10` is `~3 \u00d7 10^{22}` \u2713.",
        },
    ],
    "mispractices": [
        {"title": "Inverting Numerator & Denominator Roles in `8^{2/3}`", "work": "`8^{2/3} = (\u221a8)^3`.", "prompt": "Which part of `2/3` is the root?", "fix": "Denominator `3` is the **cube root**: `(\u221b8)^2 = 2^2 = 4`."},
        {"title": "Leaving `35 \u00d7 10^6` as 'Standard Form'", "work": "Stopped at `35 \u00d7 10^6`.", "prompt": "Check `1 \u2264 A < 10`!", "fix": "`3.5 \u00d7 10^7`."},
        {"title": "Adjusting Negative Exponents the Wrong Way!", "work": "`0.4 \u00d7 10^{-5} = 4 \u00d7 10^{-4}`.", "prompt": "`0.4 = 4 \u00d7 10^{-1}`!", "fix": "`4 \u00d7 10^{-1} \u00d7 10^{-5} = 4 \u00d7 10^{-6}`."},
        {"title": "Copying Calculator `3.2E-05` Syntax on Exam Paper", "work": "Wrote `3.2E-05` (or `3.2^{ -5 }`!).", "prompt": "Use formal mathematical notation!", "fix": "Always write **`3.2 \u00d7 10^{-5}`** (`3.2^{-5}` is a completely different tiny number!)."},
        {"title": "Adding Exponents When Adding Standard Form!", "work": "`(3\u00d710^4) + (2\u00d710^3) = 5 \u00d7 10^7`.", "prompt": "`30,000 + 2,000` is NOT `50,000,000`!", "fix": "`(3 + 0.2) \u00d7 10^4 = 3.2 \u00d7 10^4`."},
        {"title": "Multiplying Bases `2^x \u00d7 4^x = 8^{2x}`", "work": "Multiplied bases AND added exponents.", "fix": "`2^x \u00d7 (2^2)^x = 2^{3x} = 8^x`."},
        {"title": "Applying Fractional Power Only to Variable in `(9x^4)^{1/2}`", "work": "`(9x^4)^{1/2} = 9x^2`.", "prompt": "Take `\u221a9` as well!", "fix": "`9^{1/2} (x^4)^{1/2} = 3x^2`."},
        {"title": "Subtracting Negative Exponent Without Brackets", "work": "`10^4 \u00f7 10^{-3} = 10^{4-3} = 10^1`.", "prompt": "Compute `4 - (-3)`!", "fix": "`10^{4 - (-3)} = 10^7`."},
    ],
    "challenge_spotlight": {
        "title": "Which Is Larger: `2^{300}` or `3^{200}`?",
        "problem": "Without any calculator, prove decisively which giant integer is larger: `2^{300}` or `3^{200}`!",
        "hint": "Rewrite both powers with the **same outer exponent `100`** using `a^{mn} = (a^m)^n`!",
        "solution_outline": "`2^{300} = (2^3)^{100} = 8^{100}`, whereas `3^{200} = (3^2)^{100} = 9^{100}`. Since `9 > 8 > 1`, **`3^{200} > 2^{300}`**!",
    },
    "applications_title": "Astrophysics Light-Times, Chemistry Avogadro Moles & Community Solar Sizing",
    "idu": ("Sciences (Chemistry & Astrophysics)", "Computing photon wavelengths, molar masses, and planetary orbital scales in standard form."),
    "service": "MYP Year 3 Community Project: Calculating annual `Wh` clean-energy savings in standard form for a school solar-lighting proposal.",
    "rubrics": default_rubrics(1, "Standard-Form Astrophysics & Solar Micro-Grid Sizing"),
    "summary": [
        "`a^{1/n} = \u207f\u221aa`,  `a^{m/n} = (\u207f\u221aa)^m`,  `a^{-m/n} = 1 / (\u207f\u221aa)^m` (`a > 0`).",
        "Common-base equations: rewrite over a shared prime base `p` and equate exponents (`p^u = p^v \u21d4 u = v`).",
        "Strict standard form: `A \u00d7 10^n` with `1 \u2264 A < 10` and `n \u2208 \u2124`.",
        "Align to a common power of `10` before adding or subtracting in standard form.",
    ],
    "glossary": [
        ("Rational exponent", "Fractional power `m/n` combining `n`-th root extraction and `m`-th power."),
        ("Standard form (Scientific notation)", "Unique representation `A \u00d7 10^n` (`1 \u2264 A < 10, n \u2208 \u2124`)."),
        ("Mantissa (`A`)", "Coefficient in `[1, 10)` carrying all significant digits in `A \u00d7 10^n`."),
        ("Order of magnitude", "Power-of-ten scale `10^n` used for rapid cosmic/atomic comparison."),
        ("Exponential equation", "Equation in which the unknown variable appears in an exponent."),
    ],
    "reflections": [
        "How did preserving `(a^p)^q = a^{pq}` leave us *zero choice* other than defining `a^{1/n} = \u207f\u221aa`?",
        "Why is writing `3.2 \u00d7 10^{-8} m` far safer against zero-counting errors than `0.000000032 m`?",
        "When `a^{1/2}` is irrational (`2^{1/2} = \u221a2`), how do we manipulate exact roots symbolically? Welcome to Chapter 3!",
        "How can standard-form data strengthen your Year 3 MYP Community Project evidence?",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
