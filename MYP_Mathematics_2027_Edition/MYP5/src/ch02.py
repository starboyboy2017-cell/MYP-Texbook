"""MYP Mathematics 5 — Chapter 02: Exponentials, Logarithms and Continuous Models."""
import diagrams as D
from qgen_myp5 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics

QP = build_chapter_qpack(2)

SPEC = {
    "num": 2,
    "branch": "Number",
    "unit_title": "Continuous Exponential Processes, Logarithmic Algebra & Scientific Scales",
    "title": "Exponentials, Logarithms and Continuous Models",
    "kicker": "NUMBER  \u00b7  STANDARD & [EXTENDED]  \u00b7  EXPONENTIALS, LOGS & e^{kt} MODELS",
    "key_concept": "Form",
    "related_concepts": "Equivalence, Change, Quantity",
    "global_context": "Globalization and sustainability",
    "soi": "Logarithms invert exponential growth into additive linear structure, enabling exact time solutions and human-readable scales across orders of magnitude.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (translating multiplicative powers to additive logs) & Communication (domain restrictions `x > 0`)",
    "intro": (
        "In MYP 4 we solved exponential thresholds by table search or common-base luck (`2^x = 32`). What when a "
        "radioactive tracer or carbon budget asks **`1.06^t = 3`**? Chapter 2 introduces Euler's continuous base "
        "**`e \u2248 2.71828`** and **`[EXTENDED]` formal logarithms (`log_a x` and `ln x`)**—unlocking exact time solutions, "
        "condensing/expanding laws, change-of-base algebra, and the **pH, Richter, and decibel (`dB`) scales**."
    ),
    "objectives": [
        "Model continuous growth, cooling, and half-life decay using `P(t) = P_0 e^{kt}` and `P(t) = P_0 (1/2)^{t/T}`.",
        "**`[EXTENDED]`** Convert fluently between `a^y = x` and `y = log_a(x)` (`a > 0, a \u2260 1, x > 0`).",
        "**`[EXTENDED]`** Apply the product, quotient, power, and change-of-base (`log_b x = ln x / ln b`) laws of logarithms.",
        "**`[EXTENDED]`** Solve exponential (`b^{f(x)} = c`) and domain-checked logarithmic equations, and interpret `pH` / `dB` scales.",
    ],
    "prior": "MYP 4 Chapters 1, 2 & 6 (Index laws, compound growth/depreciation & exponential graphs)",
    "warmup_diag": lambda c, x, y, w, h: D.curve_graph(c, x, y, w, h, kind="log", coeffs=(1.0, 0), xlim=(0.1, 8), ylim=(-3, 3), label="y = ln(x)"),
    "warmup_diag_h": 58,
    "explore": {
        "title": "Compounding Every Month, Day, Second… Where Does `(1 + 1/n)^n` Converge?!",
        "intro": "Deposit `$1` at `100%` nominal annual interest compounded `n` times per year: `A_n = (1 + 1/n)^n`.",
        "steps": [
            "Evaluate `n = 1 \u2192 2.000`; `n = 12 \u2192 2.6130`; `n = 365 \u2192 2.7146`; `n = 100,000 \u2192 2.71827`!",
            "Instead of exploding to infinity, `(1 + 1/n)^n` converges to **Euler's irrational constant `e = 2.718281828\u2026`**!",
            "More generally, `lim_{n\u2192\u221e} (1 + r/n)^{nt} = e^{rt}`—the universal law of **continuous growth and decay**!",
        ],
        "conjecture": "`e^{rt}` models every natural process where change happens continuously at every instant rather than once a year!",
    },
    "sections": [
        {
            "num": "2.1",
            "title": "Euler's Base `e`, Continuous Growth/Decay `P_0 e^{kt}` & Half-Life",
            "Badge": "CRITERION A, D  \u2666  CHANGE  \u2666  STANDARD & [EXTENDED]",
            "paragraphs": [
                "A quantity changing continuously at instantaneous relative rate `k` obeys **`P(t) = P_0 e^{kt}`** (`k > 0` growth; `k < 0` decay). For radioactive isotopes and pharmacokinetics with **half-life `T_{1/2}`**, `P(T_{1/2}) = (1/2)P_0 \u21d2 e^{-k T_{1/2}} = 1/2`, linking the decay constant and half-life via **`k = ln(2) / T_{1/2} \u2248 0.6931 / T_{1/2}`**!",
            ],
            "key_terms": [
                ("Euler's constant `e`", "`lim_{n\u2192\u221e}(1 + 1/n)^n \u2248 2.71828`, base of the natural logarithm `ln(x)`."),
                ("Half-life `T_{1/2}`", "Constant time interval required for an exponentially decaying quantity to halve."),
            ],
        },
        {
            "num": "2.2",
            "title": "`[EXTENDED]` Formal Definition & Graphs of `log_a(x)` and `ln(x)`",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  [EXTENDED]",
            "paragraphs": [
                "For `a > 0, a \u2260 1` and **`x > 0`**, the **logarithm** is the inverse exponent:\n"
                "**`y = log_a(x)  \u21d4  a^y = x`**   (`log_{10} x` is written `log x`; `log_e x` is written **`ln x`**).\n"
                "Anchor identities: **`log_a(1) = 0`**, **`log_a(a) = 1`**, **`log_a(a^r) = r`**, and **`a^{log_a(x)} = x`**. Because `y = log_a(x)` reflects `y = a^x` across `y = x`, its **domain is strictly `(0, \u221e)`**, its **vertical asymptote is `x = 0`**, and its `x`-intercept is `(1, 0)`!",
            ],
        },
        {
            "num": "2.3",
            "title": "`[EXTENDED]` Laws of Logarithms & Change-of-Base Theorem",
            "Badge": "CRITERION A, C  \u2666  FORM  \u2666  [EXTENDED]",
            "paragraphs": [
                "Every index law translates into a matching logarithm law (`x, y > 0`):\n"
                "1. **Product Law:** `log_a(xy) = log_a(x) + log_a(y)`\n"
                "2. **Quotient Law:** `log_a(x / y) = log_a(x) - log_a(y)`\n"
                "3. **Power Law:** `log_a(x^p) = p \u00b7 log_a(x)`\n"
                "4. **Change of Base:** **`log_b(x) = ln(x) / ln(b) = log_{10}(x) / log_{10}(b)`**!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.func_machine(c, x, y, w, h, op1="ln( \u00b7 )", op2="\u00f7 ln(b)", inp="x > 0", out="log_b(x)"),
                "h": 54,
                "cap": "[EXTENDED] Change-of-Base Pipeline: computing log_b(x) = ln(x) / ln(b) on any scientific calculator.",
            },
        },
        {
            "num": "2.4",
            "title": "`[EXTENDED]` Exponential/Logarithmic Equations & Scientific Scales",
            "Badge": "CRITERION A, D  \u2666  QUANTITY  \u2666  [EXTENDED]",
            "paragraphs": [
                "When solving logarithmic equations such as `log_2(x) + log_2(x - 2) = 3`, **always test candidate roots in every original `log_a(\u22ef)` argument (`> 0`)**—extraneous negative roots arise routinely when condensing `log(u) + log(v) = log(uv)`!\n"
                "On scientific scales (**`pH = -log_{10}[H^+]`**, **decibels `L = 10 log_{10}(I / I_0)`**, **Richter `M = log_{10}(A / A_0)`**), adding `1` unit on a base-`10` log scale (`+1` Richter or `+10 dB`) multiplies raw physical intensity **`10`-fold**!",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "`[EXTENDED]` Exact Non-Calculator Logarithm Evaluation",
            "problem": "Evaluate `log_2(1/32) + log_9(27) - ln(e^4)` as an exact fraction.",
            "steps": [
                ("Rewrite each argument as a power of its base", "`1/32 = 2^{-5} \u21d2 log_2(1/32) = -5`; `27 = 3^3 = (9^{1/2})^3 = 9^{3/2} \u21d2 log_9(27) = 3/2`; `ln(e^4) = 4`"),
                ("Combine exact rationals", "`-5 + 3/2 - 4 = -9 + 3/2 = -15/2`"),
            ],
            "answer": "`-15/2` (`-7.5`)",
            "check": "Change of base confirms `log_9(27) = ln(3^3)/ln(3^2) = 3/2` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Solving Exponential Equations with Different Bases!",
            "problem": "Solve `5^{2x - 1} = 3^{x + 2}` for `x`, giving both an exact `ln` quotient and a `3 s.f.` decimal.",
            "steps": [
                ("Take `ln` of both sides & bring exponents down", "`(2x - 1) ln 5 = (x + 2) ln 3`"),
                ("Expand & collect `x` terms!", "`x(2 ln 5 - ln 3) = 2 ln 3 + ln 5 \u21d2 x = (2 ln 3 + ln 5) / (2 ln 5 - ln 3)`"),
            ],
            "answer": "`x = ln(45) / ln(25/3) \u2248 1.80` (`3 s.f.`)",
            "check": "`5^{2(1.7959)-1} \u2248 64.95` and `3^{1.7959+2} \u2248 64.95` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Domain-Checked Logarithmic Equation",
            "problem": "Solve `log_3(x + 6) + log_3(x - 2) = 2`.",
            "steps": [
                ("State domain FIRST: `x + 6 > 0` AND `x - 2 > 0 \u21d2 x > 2`!", "Condense: `log_3((x + 6)(x - 2)) = 2 \u21d2 (x + 6)(x - 2) = 3^2 = 9`"),
                ("Solve quadratic & filter against `x > 2`", "`x^2 + 4x - 21 = 0 \u21d2 (x + 7)(x - 3) = 0 \u21d2 x = 3` (**reject `x = -7 \u2264 2`**!)"),
            ],
            "answer": "`x = 3` only",
            "check": "`log_3(9) + log_3(1) = 2 + 0 = 2` \u2713 (`x = -7` gives `log_3(-1)`, undefined!).",
        },
        {
            "title": "Radiocarbon (`^{14}C`) Dating via Continuous Decay",
            "problem": "Carbon-`14` decays according to `N(t) = N_0 e^{-kt}` with half-life `5730` years. An ancient timber beam retains `38%` of living `^{14}C`. Estimate its age (`nearest 10 years`).",
            "steps": [
                ("Find decay constant `k`", "`k = ln(2) / 5730 \u2248 1.2097 \u00d7 10^{-4} yr^{-1}`"),
                ("Solve `0.38 = e^{-kt}`", "`-kt = ln(0.38) \u21d2 t = -ln(0.38) / (ln(2)/5730) \u2248 7998.5 \u2248 8000` years"),
            ],
            "answer": "`8000` years (`nearest 10 years`)",
            "check": "`38%` lies between `1` half-life (`50%`, `5730 yr`) and `2` half-lives (`25%`, `11,460 yr`) \u2713!",
        },
        {
            "title": "`[EXTENDED]` Quadratic Disguised in `e^x`!",
            "problem": "Solve `e^{2x} - 5e^x + 6 = 0` for exact `x`.",
            "steps": [
                ("Substitute `u = e^x` (`u > 0`)", "`u^2 - 5u + 6 = 0 \u21d2 (u - 2)(u - 3) = 0 \u21d2 u = 2` or `u = 3`"),
                ("Invert `e^x = u`", "`x = ln 2` or `x = ln 3` (both valid since `2 > 0` and `3 > 0`!)"),
            ],
            "answer": "`x = ln 2` or `x = ln 3`",
            "check": "If a root gave `u = -2`, `e^x = -2` would have NO real solution (`e^x > 0` always)!",
        },
        {
            "title": "`[EXTENDED]` Acoustic Decibel Difference Comparison",
            "problem": "Given `L = 10 log_{10}(I / I_0)`, by what exact factor is sound intensity `I` multiplied when volume rises from `65 dB` to `92 dB`?",
            "steps": [
                ("Subtract logarithmic equations", "`92 - 65 = 10 log_{10}(I_2 / I_1) \u21d2 log_{10}(I_2 / I_1) = 2.7`"),
                ("Exponentiate base `10`", "`I_2 / I_1 = 10^{2.7} \u2248 501` (`3 s.f.`)"),
            ],
            "answer": "`10^{2.7} \u2248 501` times as intense!",
            "check": "`+20 dB = \u00d7100` and `+30 dB = \u00d71000`, so `+27 dB \u2248 \u00d7501` \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Inventing False Distributivity `ln(x + y) = ln(x) + ln(y)`!", "work": "Expanded `ln(x + 6) = ln(x) + ln(6)`.", "prompt": "Test `x = 1, y = 1`: `ln(2) \u2260 0 + 0`!", "fix": "`ln(xy) = ln(x) + ln(y)`, whereas **`ln(x + y)` CANNOT be split**!"},
        {"title": "Confusing `ln(x) / ln(y)` with `ln(x - y)` or `ln(x / y)`!", "work": "`ln(12) / ln(3) = ln(4)`.", "prompt": "`ln(12) / ln(3)` is the **change-of-base** formula `log_3(12)`!", "fix": "`ln(12) - ln(3) = ln(4)`, whereas `ln(12)/ln(3) = log_3(12) \u2248 2.26`."},
        {"title": "Keeping Extraneous Negative Roots in Log Equations!", "work": "Reported `x = 3` AND `x = -7` for `log_3(x - 2) + \u2026`.", "prompt": "Is `log_3(-9)` defined in `\u211d`?!", "fix": "Always enforce `argument > 0` for every logarithm in the **original** equation."},
        {"title": "Writing `e^x = 0 \u21d2 x = 0`!", "work": "Solved `e^x(x - 4) = 0 \u21d2 x = 0` or `x = 4`.", "prompt": "`e^0 = 1`, NOT `0`! `e^x > 0` for all `x \u2208 \u211d`!", "fix": "Since `e^x \u2260 0` everywhere, divide by `e^x` to get `x = 4` alone."},
        {"title": "Pulling Exponents Outside `(ln x)^2` as `2 ln x`!", "work": "`(ln x)^2 = 2 ln x`.", "prompt": "`ln(x^2) = 2 ln x`, NOT `(ln x)^2 = (ln x)(ln x)`!", "fix": "Distinguish `ln(x^2)` (power inside argument) from `(ln x)^2` (whole log squared)."},
        {"title": "Rounding `k` Prematurely to `1 s.f.` in Exponential Models!", "work": "Rounded `k = ln(2)/5730 = 0.00012097` to `0.0001`, creating a `20%` dating error!", "prompt": "Exponentials amplify rounding errors!", "fix": "Keep exact `ln(2)/5730` in calculator memory until the final step."},
        {"title": "Dropping Signs in `pH = -log_{10}[H^+]`!", "work": "`[H^+] = 10^{-5} \u21d2 pH = -5`.", "prompt": "Notice the leading minus sign in `-log_{10}(10^{-5}) = -(-5) = +5`!", "fix": "Lower `pH` means **higher** `[H^+]` acidity (`pH 3` is `100\u00d7` more acidic than `pH 5`)."},
        {"title": "Treating `ln` as Multiplication (`ln(x) / ln = x`)!", "work": "'Cancelled `ln`' like a variable!", "prompt": "`ln` is a **function**, not a number!", "fix": "Undo `ln(u) = c` by exponentiating base `e`: **`u = e^c`**."},
    ],
    "challenge_spotlight": {
        "title": "`[EXTENDED]` Telescoping Logarithm Sum: Evaluating `\u03a3_{k=1}^{99} log_{10}((k + 1)/k)`!",
        "problem": "Without a calculator, find the exact integer value of `log_{10}(2/1) + log_{10}(3/2) + log_{10}(4/3) + \u22ef + log_{10}(100/99)`!",
        "hint": "Condense the entire sum into ONE single logarithm via the Product Law (or expand via Quotient Law)!",
        "solution_outline": "`log_{10}((2/1)(3/2)(4/3)\u22ef(100/99)) = log_{10}(100/1) = log_{10}(10^2) = 2`!",
    },
    "applications_title": "Archaeological Radiocarbon Dating, Pharmacokinetic Half-Lives, Acoustic Engineering & Ocean Acidification (`pH`)",
    "idu": ("Sciences (Chemistry — Ocean Acidification & `pH`)", "Showing why a drop in ocean `pH` from `8.2` to `8.1` actually represents a `10^{0.1} - 1 \u2248 +25.9%` surge in corrosive `[H^+]` ions!"),
    "service": "Personal Project: Calibrating smartphone sound-meter apps (`dB`) to map safe auditory zones in school workshops.",
    "rubrics": default_rubrics(2, "Continuous Cooling / Radiocarbon Model & Logarithmic Proof"),
    "summary": [
        "Continuous change `P(t) = P_0 e^{kt}` links half-life `T_{1/2}` and decay constant `k` via `k = ln(2) / T_{1/2}`.",
        "**`[EXTENDED]`** Equivalence: `y = log_a(x) \u21d4 a^y = x` (`a > 0, a \u2260 1, x > 0`; domain `(0, \u221e)`, asymptote `x = 0`).",
        "**`[EXTENDED]`** Laws: `log_a(xy) = log_a x + log_a y`, `log_a(x/y) = log_a x - log_a y`, `log_a(x^p) = p log_a x`, `log_b x = ln x / ln b`.",
        "**`[EXTENDED]`** Always reject extraneous solutions that make any original logarithm argument `\u2264 0`.",
    ],
    "glossary": [
        ("Natural logarithm (`ln x`)", "Logarithm to Euler's continuous base `e \u2248 2.71828`: `y = ln x \u21d4 e^y = x`."),
        ("Change-of-base formula", "Identity `log_b(x) = ln(x) / ln(b)` allowing evaluation in any base."),
        ("Extraneous root", "Algebraic solution violating the strict domain `argument > 0` of a logarithm."),
        ("Logarithmic scale", "Base-`10` compressed scale (`pH`, `dB`, Richter) where `+1` unit represents a `10\u00d7` factor."),
    ],
    "reflections": [
        "Why did John Napier's `1614` invention of logarithms double the working lifetime of astronomers overnight (`turning multiplication into addition`)?",
        "Why does ocean `pH` dropping by `'just 0.1'` alarm marine chemists (`+26%` `[H^+]` increase!)?",
        "How do `y = e^x` and `y = ln x` preview general inverse functions `f^{-1}(x)` in Chapter 4?",
        "Next in Chapter 3: **`[EXTENDED]` Polynomial division, the Remainder & Factor Theorems, and Rational Functions**!",
    ],
}

ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
