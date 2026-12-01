"""MYP Mathematics 5 — Chapter 08: Arithmetic and Geometric Series, Sigma Notation and Annuities."""
import diagrams as D
from qgen_myp5 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 8,
    "branch": "Algebra",
    "unit_title": "Finite & Infinite Series, Sigma Summation & Financial Annuities",
    "title": "Arithmetic & Geometric Series, Sigma Notation [EXTENDED] and Annuities",
    "kicker": "ALGEBRA  \u00b7  STANDARD & [EXTENDED]  \u00b7  SERIES, SIGMA & ANNUITIES",
    "key_concept": "Logic",
    "related_concepts": "Patterns, Generalization, Quantity",
    "global_context": "Fairness and development",
    "exploration": "imagining a hopeful future",
    "soi": "Convergence logic and closed-form generalizations sum finite and infinite series patterns into exact quantities for sustainable pensions and future funds.",
    "factual": "How do arithmetic sums `S_n`, sigma notation `∑`, finite geometric sums, infinite convergence (`|r| < 1`, `S_∞ = u_1/(1-r)`), and annuities work?",
    "conceptual": "How can adding infinitely many positive geometric terms logically converge to a finite quantity `u_1/(1 - r)` whenever `|r| < 1`?",
    "debatable": "In designing intergenerational endowment and pension annuities for a hopeful future, how sensitive are fair payouts to small shifts in discount rate `r`?",
    "concept_link": "Pairing/telescoping **logic** compresses recurring series **patterns** into closed-form **generalizations** that evaluate thousand-term or infinite **quantities**.",
    "gc_link": "Through **Fairness and development** (*imagining a hopeful future*), geometric series govern scholarships, green-infrastructure bonds, and equitable retirement annuities.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (proving `S_n` by reversal/telescoping & checking `|r| < 1` before invoking `S_\u221e`) & Self-management",
    "intro": (
        "Chapter 7 established explicit and recursive laws for individual sequence terms `u_n`; Chapter 8 sums them into "
        "**series (`S_n = u_1 + u_2 + \u22ef + u_n`)**! "
        "We derive **Gauss's arithmetic series formula**, the **finite geometric series formula**, **`[EXTENDED]` Sigma (`\u03a3`) "
        "summation algebra**, **`[EXTENDED]` convergent infinite geometric series `S_\u221e = u_1 / (1 - r)` (`|r| < 1`)** (resolving "
        "Zeno's paradox & recurring decimals!), and **retirement savings annuities & perpetuities**."
    ),
    "objectives": [
        "Derive and apply arithmetic series sums `S_n = (n/2)(u_1 + u_n) = (n/2)(2u_1 + (n - 1)d)`.",
        "Derive and apply finite geometric series sums `S_n = u_1(r^n - 1)/(r - 1) = u_1(1 - r^n)/(1 - r)` (`r \u2260 1`).",
        "**`[EXTENDED]`** Translate between expanded sums and **Sigma notation `\u03a3_{k=m}^n a_k`**, using linearity properties.",
        "**`[EXTENDED]`** Prove convergence for **`|r| < 1`**, evaluate **`S_\u221e = u_1 / (1 - r)`**, and model multi-year **annuities**.",
    ],
    "prior": "MYP 5 Chapter 7 (Arithmetic, quadratic, geometric & financial sequences) & Chapter 3 (`[EXTENDED]` Logarithms)",
    "warmup_diag": lambda c, x, y, w, h: D.bar_model(c, x, y, w, h, parts=(("1/2", 4), ("1/4", 2), ("1/8", 1), ("1/16+\u2026", 1)), total_lbl="Zeno's Sum: 1/2 + 1/4 + 1/8 + \u2026 = 1"),
    "warmup_diag_h": 56,
    "explore": {
        "title": "Young Gauss (`Age 9`) & Zeno's Dichotomy: Adding `100` Terms—and Then `Infinitely Many`—in Seconds!",
        "intro": "Pair `S_{100} = 1 + 2 + \u22ef + 100` with itself reversed, then cut a `1 \u00d7 1` unit square repeatedly in half:",
        "steps": [
            "Writing `S_{100}` forwards and backwards gives `100` vertical pairs `(1+100), (2+99), \u2026, (100+1)`, each summing to `101`: **`2S_{100} = 100 \u00d7 101 \u21d2 S_{100} = 5050`**!",
            "Inside a `1 \u00d7 1` square of area `1`, shade `1/2`, then half the remainder (`1/4`), then `1/8`, `1/16\u2026`",
            "After `n` steps the unshaded corner has area `(1/2)^n \u2192 0` as `n \u2192 \u221e`, proving **`1/2 + 1/4 + 1/8 + \u22ef = 1`**!",
        ],
        "conjecture": "Adding infinitely many positive numbers CAN yield a finite exact sum whenever the common ratio shrinks strictly inside `|r| < 1`!",
    },
    "sections": [
        {
            "num": "8.1",
            "title": "Arithmetic Series (`S_n`) & Recovering `u_n = S_n - S_{n-1}`",
            "Badge": "CRITERION A, B, C  \u2666  GENERALIZATION  \u2666  STANDARD",
            "paragraphs": [
                "Reversing and adding `S_n = u_1 + (u_1 + d) + \u22ef + u_n` proves:\n"
                "**`S_n = (n / 2)(u_1 + u_n) = (n / 2)(2u_1 + (n - 1)d)`**.\n"
                "**Universal Partial-Sum Identity:** For ANY sequence (`arithmetic, geometric, or arbitrary`), `u_1 = S_1` and **`u_n = S_n - S_{n-1}`** for all `n \u2265 2`!",
            ],
            "key_terms": [
                ("Partial sum `S_n`", "Sum `u_1 + u_2 + \u22ef + u_n` of the first `n` terms of a sequence."),
                ("Series vs sequence", "A sequence lists terms `u_1, u_2, \u2026`; a series adds them `u_1 + u_2 + \u2026`."),
            ],
        },
        {
            "num": "8.2",
            "title": "Finite Geometric Series (`S_n`) & Telescoping Multiplication Proof",
            "Badge": "CRITERION A, B, C  \u2666  PATTERNS  \u2666  STANDARD",
            "paragraphs": [
                "Multiply `S_n = u_1 + u_1 r + u_1 r^2 + \u22ef + u_1 r^{n-1}` by `r` and subtract: every interior term cancels!\n"
                "`(1 - r)S_n = u_1 - u_1 r^n \u21d2` **`S_n = u_1(1 - r^n)/(1 - r) = u_1(r^n - 1)/(r - 1)`** (`r \u2260 1`; if `r = 1`, `S_n = n u_1`). Use the `(r^n - 1)/(r - 1)` form when `r > 1` and `(1 - r^n)/(1 - r)` when `r < 1` to keep denominators positive!",
            ],
        },
        {
            "num": "8.3",
            "title": "`[EXTENDED]` Sigma (`\u03a3`) Notation & Convergent Infinite Series `S_\u221e`",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  [EXTENDED]",
            "paragraphs": [
                "**Counting Terms in `\u03a3_{k=m}^n`:** There are **`n - m + 1`** terms (e.g., `\u03a3_{k=4}^{15}` has `15 - 4 + 1 = 12` terms, NOT `11`!). Linearity: `\u03a3(c a_k + b_k) = c \u03a3 a_k + \u03a3 b_k` and `\u03a3_{k=1}^n c = nc`.\n"
                "**Infinite Geometric Convergence (`|r| < 1`):** Since `r^n \u2192 0` as `n \u2192 \u221e` **if and only if `-1 < r < 1` (`|r| < 1`)**, the finite formula `u_1(1 - r^n)/(1 - r)` approaches **`S_\u221e = u_1 / (1 - r)`**! If `|r| \u2265 1`, the infinite series **diverges**.",
            ],
        },
        {
            "num": "8.4",
            "title": "Financial Annuities, Sinking Funds & `[EXTENDED]` Perpetuities",
            "Badge": "CRITERION A, D  \u2666  QUANTITY  \u2666  FINANCE",
            "paragraphs": [
                "Depositing `$P` at the end of every period at periodic interest rate `i` (`r = 1 + i`) for `n` periods builds a **geometric series** of compounded deposits (`$P` just deposited + `$P(1+i)` + `\u22ef` + `$P(1+i)^{n-1}`):\n"
                "**`FV = P \u00b7 ((1 + i)^n - 1) / i`**!\n"
                "Conversely, a scholarship endowment paying `$D` at the end of every year forever at rate `i` has present value **`PV_\u221e = D/(1+i) + D/(1+i)^2 + \u22ef = [D/(1+i)] / [1 - 1/(1+i)] = D / i`** (**perpetuity**!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.growth_curve(c, x, y, w, h, p0=500, rate=0.07, years=12, label="Annuity FV = P((1+i)^n - 1)/i"),
                "h": 56,
                "cap": "Compound growth of periodic annuity contributions summed via a finite geometric series.",
            },
        },
    ],
    "worked_examples": [
        {
            "title": "Finding `n` in an Arithmetic Series Exceeding a Target",
            "problem": "An arithmetic series `7 + 11 + 15 + \u22ef` first exceeds `1000` after `n` terms. Find the least integer `n`.",
            "steps": [
                ("Substitute `u_1 = 7, d = 4` into `S_n`", "`S_n = (n/2)(14 + 4(n - 1)) = (n/2)(4n + 10) = 2n^2 + 5n > 1000`"),
                ("Solve `2n^2 + 5n - 1000 = 0`", "`n = (-5 + \u221a(25 + 8000))/4 = (-5 + \u221a8025)/4 \u2248 21.15 \u21d2` round UP to **`n = 22`**!"),
            ],
            "answer": "`n = 22` terms (`S_{21} = 987 < 1000`, `S_{22} = 1078 > 1000`)",
            "check": "Checking both `S_{21}` and `S_{22}` guarantees Criterion C precision!",
        },
        {
            "title": "Recovering `u_n` From a Quadratic Partial-Sum Formula `S_n`!",
            "problem": "Given `S_n = 3n^2 - 2n` for all `n \u2265 1`, find `u_1`, derive `u_n` (`n \u2265 2`), and prove the sequence is arithmetic.",
            "steps": [
                ("Compute `u_1 = S_1` and `u_n = S_n - S_{n-1}`", "`u_1 = 3(1)^2 - 2(1) = 1`; `u_n = (3n^2 - 2n) - (3(n-1)^2 - 2(n-1)) = 6n - 5`"),
                ("Check constant difference", "`u_n - u_{n-1} = (6n - 5) - (6n - 11) = 6` (`constant d = 6`!)"),
            ],
            "answer": "`u_n = 6n - 5` (`u_1 = 1, d = 6`)",
            "check": "`S_3 = 3(9)-6 = 21`, and `u_1 + u_2 + u_3 = 1 + 7 + 13 = 21` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Infinite Geometric Series With Unknown `r`",
            "problem": "A convergent geometric series has first term `u_1 = 18` and sum to infinity `S_\u221e = 12`. Find common ratio `r` and `S_4`.",
            "steps": [
                ("Solve `S_\u221e = u_1 / (1 - r)`", "`12 = 18 / (1 - r) \u21d2 1 - r = 3/2 \u21d2 r = -1/2` (confirm `|-1/2| = 0.5 < 1` \u2713!)"),
                ("Evaluate `S_4`", "`S_4 = 18(1 - (-1/2)^4)/(1 - (-1/2)) = 18(15/16)/(3/2) = 45/4 = 11.25`"),
            ],
            "answer": "`r = -1/2`; `S_4 = 45/4 = 11.25`",
            "check": "Alternating ratios `-1 < r < 0` make `S_\u221e < u_1` (`18 - 9 + 4.5 - 2.25 = 11.25`) \u2713!",
        },
        {
            "title": "`[EXTENDED]` Parameter `x` for Geometric Convergence!",
            "problem": "For what real values of `x` does `1 + (2x - 3) + (2x - 3)^2 + \u22ef` converge, and for which `x` does `S_\u221e = 4`?",
            "steps": [
                ("Enforce `|r| < 1` on `r = 2x - 3`", "`-1 < 2x - 3 < 1 \u21d2 2 < 2x < 4 \u21d2 1 < x < 2`"),
                ("Solve `S_\u221e = 1 / (1 - (2x - 3)) = 4`", "`1 / (4 - 2x) = 4 \u21d2 4 - 2x = 1/4 \u21d2 2x = 15/4 \u21d2 x = 15/8 = 1.875 \u2208 (1, 2)` \u2713!"),
            ],
            "answer": "Converges for `1 < x < 2`; `S_\u221e = 4` at `x = 15/8`",
            "check": "At `x = 15/8`, `r = 3/4` and `1 / (1 - 3/4) = 4` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Shifted-Index Sigma Summation",
            "problem": "Evaluate `\u03a3_{k=5}^{12} 3 \u00b7 2^{k-4}`.",
            "steps": [
                ("Write first two terms & count terms!", "`k = 5 \u2192 u_1 = 3(2^1) = 6`; `k = 6 \u2192 12` (`r = 2`); term count `N = 12 - 5 + 1 = 8` terms!"),
                ("Apply finite geometric formula", "`S_8 = 6(2^8 - 1)/(2 - 1) = 6(255) = 1530`"),
            ],
            "answer": "`1530`",
            "check": "`N = 12 - 5 + 1 = 8` (NOT `7`!) is the most common Sigma trap on IB papers!",
        },
        {
            "title": "Retirement Savings Annuity via Geometric Series",
            "problem": "Amara invests `$3000` at the end of every year for `25` years at `6%` p.a. compounded annually. Find her accumulated fund immediately after the `25`th deposit (`2 d.p.`) and total interest earned.",
            "steps": [
                ("Sum geometric series `3000(1 + 1.06 + \u22ef + 1.06^{24})`", "`FV = 3000(1.06^{25} - 1) / 0.06 \u2248 $164,593.54`"),
                ("Subtract `25 \u00d7 $3000 = $75,000` principal", "`Interest = 164,593.54 - 75,000 = $89,593.54` (compound interest exceeds her own deposits!)"),
            ],
            "answer": "`FV = $164,593.54` (`$89,593.54` interest earned)",
            "check": "Starting `10` years earlier nearly doubles retirement wealth via `(1.06)^n`!",
        },
    ],
    "mispractices": [
        {"title": "Plug-and-Pray Into `S_\u221e = u_1/(1 - r)` When `|r| \u2265 1`!", "work": "For `1 + 2 + 4 + 8 + \u22ef` (`r = 2`), wrote `S_\u221e = 1/(1 - 2) = -1`!", "prompt": "Adding positive numbers CANNOT give `-1`—`2^n` explodes!", "fix": "`S_\u221e = u_1/(1 - r)` is valid **ONLY when `|r| < 1`**!"},
        {"title": "Counting `n - m` Instead of `n - m + 1` Terms in `\u03a3_{k=m}^n`!", "work": "Said `\u03a3_{k=5}^{12}` has `12 - 5 = 7` terms.", "prompt": "Count on fingers: `5,6,7,8,9,10,11,12` is **`8`** integers!", "fix": "Inclusive term count is ALWAYS **`top - bottom + 1`**."},
        {"title": "Using `u_n` Formula When the Question Asked for `S_n` (Total/Cumulative)!", "work": "Found `20`th year salary instead of `20`-year total earnings.", "fix": "Highlight keywords: *'in the nth year'* = `u_n`; *'altogether over n years'* = `S_n`."},
        {"title": "Dropping Parentheses Around Negative `r` (`-1/2^4` vs `(-1/2)^4`)!", "work": "Typed `-0.5^4 = -0.0625` instead of `(-0.5)^4 = +0.0625`.", "fix": "Always bracket negative common ratios `(r)^n`."},
        {"title": "Assuming `r > 0` When Solving `r^2 = 1/4`!", "work": "`u_3 / u_1 = 1/4 \u21d2 r = 1/2` only.", "prompt": "Even powers hide signs: `r = +1/2` OR `r = -1/2`!", "fix": "Keep both `\u00b1` unless told all terms are positive."},
        {"title": "Writing `\u03a3_{k=1}^n 5 = 5` Instead of `5n`!", "work": "Treated constant sum as `5`.", "prompt": "`5 + 5 + \u22ef + 5` (`n` copies) equals `5n`!", "fix": "`\u03a3_{k=1}^n c = nc`."},
        {"title": "Rounding `n = 21.15` Down to `21` When Exceeding a Target!", "work": "Rounded to nearest integer `21`, where `S_{21} = 987 < 1000`!", "fix": "Test `S_{21}` and `S_{22}`; to exceed `1000`, round UP to `22`."},
        {"title": "Confusing Beginning-of-Year vs End-of-Year Annuity Deposits!", "work": "Added an extra `(1 + i)` factor to an ordinary end-of-year deposit.", "fix": "End-of-year deposit `n` earns `0` years of interest (`1`st term of `FV` is `P`, not `P(1+i)`)."},
    ],
    "challenge_spotlight": {
        "title": "`[EXTENDED]` Koch Snowflake Paradox: Finite Area Enclosed by an INFINITE Perimeter!",
        "problem": "Start with an equilateral triangle of perimeter `3` and area `A_0 = 1`. At each step `k \u2265 1`, perimeter multiplies by `4/3`, while `3 \u00b7 4^{k-1}` tiny triangles each of area `(1/9)^k` are added. Find `lim_{n\u2192\u221e} Perimeter_n` and exact `Area_\u221e`!",
        "hint": "Sum `A_\u221e = 1 + 3(1/9) + 3\u00b74(1/9)^2 + 3\u00b74^2(1/9)^3 + \u22ef` (`geometric tail with u_1 = 1/3, r = 4/9`)!",
        "solution_outline": "`Perimeter_n = 3(4/3)^n \u2192 \u221e`, yet `Area_\u221e = 1 + (1/3)/(1 - 4/9) = 1 + (1/3)/(5/9) = 1 + 3/5 = 8/5 = 1.6`!",
    },
    "applications_title": "Bouncing-Ball Rebound Distances, Pharmacokinetic Steady-State Dosing, Fractals & Pension Annuities",
    "idu": ("Individuals and Societies (Economics — Keynesian Fiscal Multiplier `1/(1 - MPC)`)", "Deriving why `$1B` of infrastructure spending with marginal propensity to consume `MPC = 0.8` generates `$1B / (1 - 0.8) = $5B` of total economic activity via `S_\u221e`!"),
    "service": "Personal Project: Designing a transparent micro-scholarship endowment calculator (`PV = D / i`) for a school alumni fund.",
    "rubrics": default_rubrics(5, "Fractal Area/Perimeter Limits & Annuity Wealth Investigation"),
    "summary": [
        "Arithmetic series: `S_n = (n/2)(u_1 + u_n) = (n/2)(2u_1 + (n - 1)d)`; partial-sum link `u_n = S_n - S_{n-1}`.",
        "Finite geometric series: `S_n = u_1(r^n - 1)/(r - 1)` (`r \u2260 1`); ordinary annuity `FV = P((1 + i)^n - 1)/i`.",
        "**`[EXTENDED]`** `\u03a3_{k=m}^n` has `n - m + 1` terms; infinite geometric series converges **iff `|r| < 1`** with **`S_\u221e = u_1 / (1 - r)`**.",
    ],
    "glossary": [
        ("Convergent series", "Infinite series whose partial sums `S_n` approach a finite limit `S_\u221e` as `n \u2192 \u221e`."),
        ("Divergent series", "Infinite series whose partial sums fail to approach a finite limit (`|r| \u2265 1`)."),
        ("Annuity", "Sequence of equal periodic payments compounded over `n` periods."),
        ("Perpetuity", "Infinite stream of equal periodic payments `D` with present value `PV = D / i`."),
    ],
    "reflections": [
        "How does the Koch Snowflake (`infinite perimeter wrapping finite area 8/5`) challenge everyday geometric intuition?",
        "Why is checking `|r| < 1` BEFORE writing `S_\u221e = u_1 / (1 - r)` non-negotiable in higher mathematics?",
        "How does the Keynesian multiplier `1 / (1 - MPC)` turn pure geometric series into macroeconomic policy?",
        "Next in Chapter 9: **Systems of Inequalities, Linear Programming & `[EXTENDED]` Non-Linear Sign-Chart Inequalities**!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
