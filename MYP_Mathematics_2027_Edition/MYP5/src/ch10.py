"""MYP Mathematics 5 — Chapter 10: Standard Deviation, Correlation, Linear Regression and Data Validity."""
import diagrams as D
from qgen_myp5 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics

QP = build_chapter_qpack(10)

SPEC = {
    "num": 10,
    "branch": "Statistics and Probability",
    "unit_title": "Root-Mean-Square Dispersion, Bivariate Regression & Normal Standardisation",
    "title": "Standard Deviation, Correlation, Linear Regression and Data Validity",
    "kicker": "STATISTICS & PROBABILITY  \u00b7  STANDARD & [EXTENDED]  \u00b7  SD, REGRESSION & NORMAL CURVE",
    "key_concept": "Relationships",
    "related_concepts": "Validity, Approximation, Change",
    "global_context": "Globalization and sustainability",
    "soi": "Standard deviation, correlation, and least-squares regression quantify variability and predictive trends while demanding critical scrutiny of outliers, extrapolation, and causation.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (correlation vs confounding causation & residual plot diagnostics) & Information literacy",
    "intro": (
        "`IQR` uses only `Q_1` and `Q_3`—how do we measure dispersion using **every single observation**? Chapter 10 "
        "develops **variance `\u03c3^2` & standard deviation `\u03c3`**, **linear coding laws (`y = ax + b \u21d2 \u03c3_y = |a|\u03c3_x`!)**, "
        "**Pearson's correlation `r \u2208 [-1, 1]`**, **least-squares regression `y = a + bx` through `(x\u0304, y\u0304)`**, **residuals**, "
        "and **`[EXTENDED]` standardised `z`-scores & the `68\u201395\u201399.7%` Normal distribution**."
    ),
    "objectives": [
        "Compute population variance `\u03c3^2 = \u03a3(x_i - \u03bc)^2 / N = (\u03a3 x_i^2)/N - \u03bc^2` and standard deviation `\u03c3` (`raw & frequency tables`).",
        "Prove and apply linear data-coding rules: for `y = ax + b`, **`\u03bc_y = a\u03bc_x + b`** while **`\u03c3_y = |a|\u03c3_x`** (`adding b leaves spread unchanged!`).",
        "Interpret **Pearson's `r`**, fit least-squares regression `y = a + bx` passing through centroid **`(x\u0304, y\u0304)`**, analyse **residuals `e = y - y\u0302`**, and critique extrapolation/causation.",
        "**`[EXTENDED]`** Standardise observations via **`z = (x - \u03bc)/\u03c3`** and model bell-shaped populations with **`X \u223c N(\u03bc, \u03c3^2)` (`68\u201395\u201399.7%` empirical rule)**.",
    ],
    "prior": "MYP 4 Chapter 11 (Stratified sampling, Tukey outlier fences, histograms & cumulative frequency)",
    "warmup_diag": lambda c, x, y, w, h: D.scatter_plot(c, x, y, w, h, pts=((1, 2.3), (2, 3.8), (3, 5.1), (4, 6.9), (5, 8.2), (6, 9.7)), fit=(0.8, 1.5), xlab="x", ylab="y"),
    "warmup_diag_h": 58,
    "explore": {
        "title": "Why Do Statisticians SQUARE Deviations `(x_i - \u03bc)^2`—and Why Does Adding `+100` Not Change `\u03c3` by a Single Hair?!",
        "intro": "Try summing raw signed deviations `\u03a3(x_i - \u03bc)` for `{4, 7, 10}` (`\u03bc = 7`):",
        "steps": [
            "`(4 - 7) + (7 - 7) + (10 - 7) = -3 + 0 + 3 = 0`—raw deviations cancel identically to ZERO for EVERY dataset!",
            "Squaring makes every deviation non-negative (`9 + 0 + 9 = 18`), averages to variance `\u03c3^2 = 6`, and taking `\u221a6 \u2248 2.45` restores the original units of `x`!",
            "Now add `+100` to every number (`{104, 107, 110}`, `\u03bc_{new} = 107`): every `x_i` AND `\u03bc` shift by `+100`, so `(x_i + 100) - (\u03bc + 100) = x_i - \u03bc` is **100% unchanged (`\u03c3_{new} = \u03c3`)**!",
        ],
        "conjecture": "Translation `x + b` shifts centre `\u03bc` without changing spread `\u03c3`; scaling `ax` scales centre by `a` and spread by `|a|` (`\u03c3 \u2265 0`)!",
    },
    "sections": [
        {
            "num": "10.1",
            "title": "Variance `\u03c3^2`, Standard Deviation `\u03c3` & Linear Coding Invariance",
            "Badge": "CRITERION A, C  \u2666  APPROXIMATION  \u2666  STANDARD",
            "paragraphs": [
                "For `N = \u03a3 f_i` observations with mean `\u03bc = (\u03a3 f_i x_i) / N`:\n"
                "**`\u03c3 = \u221a( \u03a3 f_i (x_i - \u03bc)^2 / N ) = \u221a( (\u03a3 f_i x_i^2)/N - \u03bc^2 )`** (**'mean of the squares minus square of the mean'**!).\n"
                "**Linear Coding Theorem (`y = ax + b`):** **`\u03bc_y = a\u03bc_x + b`**, **`\u03c3_y = |a|\u03c3_x`**, and **`\u03c3_y^2 = a^2 \u03c3_x^2`**! When distributions are **skewed or contain outliers**, prefer **median & `IQR`** (resistant); when **symmetric & outlier-free**, prefer **mean `\u03bc` & `\u03c3`**.",
            ],
            "key_terms": [
                ("Standard deviation `\u03c3`", "Root-mean-square distance of data values from their mean `\u03bc`, in the same units as `x`."),
                ("Variance `\u03c3^2`", "Average squared deviation from the mean (`squared units`)."),
            ],
        },
        {
            "num": "10.2",
            "title": "Pearson's Product–Moment Correlation `r \u2208 [-1, 1]`",
            "Badge": "CRITERION A, D  \u2666  RELATIONSHIPS  \u2666  BIVARIATE",
            "paragraphs": [
                "Pearson's **`r`** (`-1 \u2264 r \u2264 1`, dimensionless!) measures the **direction and strength of LINEAR association** (`r \u2248 \u00b11` very strong linear; `r \u2248 0` no linear trend—note a perfect parabola `y = x^2` on `[-3, 3]` has **`r = 0`** because `r` only detects *linear* association!).\n"
                "**Correlation `\u2260` Causation:** High `r` between ice-cream sales and sunburn reflects a **confounding variable** (`summer solar radiation`), NOT causation!",
            ],
        },
        {
            "num": "10.3",
            "title": "Least-Squares Regression `y` on `x`, Centroid `(x\u0304, y\u0304)` & Residuals",
            "Badge": "CRITERION A, C, D  \u2666  VALIDITY  \u2666  MODELLING",
            "paragraphs": [
                "The **least-squares regression line of `y` on `x`** (`y\u0302 = a + bx`) minimises the sum of squared vertical **residuals `\u03a3 e_i^2 = \u03a3(y_i - y\u0302_i)^2`** and **ALWAYS passes through the mean centroid `(x\u0304, y\u0304)`** (`y\u0304 = a + b x\u0304`)!\n"
                "\u2022 **Interpolation** (`x` within `[x_{min}, x_{max}]` when `|r|` is strong) is reliable; **extrapolation** far outside `[x_{min}, x_{max}]` is unreliable.\n"
                "\u2022 **Residual plot (`e_i` vs `x_i`):** random scatter around `0` validates a linear model; a curved U-pattern proves a **non-linear model** (`exp, log, power`) is needed!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.histogram_fd(c, x, y, w, h, bins=((-3, -2, 0.2), (-2, -1, 1.4), (-1, 0, 3.4), (0, 1, 3.4), (1, 2, 1.4), (2, 3, 0.2)), ylabel="N(0,1)"),
                "h": 56,
                "cap": "[EXTENDED] Standardised Normal bell curve Z ~ N(0, 1): 68% within +-1 SD, 95% within +-2 SD, 99.7% within +-3 SD.",
            },
        },
        {
            "num": "10.4",
            "title": "`[EXTENDED]` Standardised `z`-Scores & The `68\u201395\u201399.7%` Normal Rule",
            "Badge": "CRITERION A, C  \u2666  CHANGE  \u2666  [EXTENDED]",
            "paragraphs": [
                "The **`z`-score `z = (x - \u03bc) / \u03c3`** measures how many standard deviations `x` sits above (`+`) or below (`-`) its population mean (`\u03bc_z = 0, \u03c3_z = 1`).\n"
                "For a **Normal distribution `X \u223c N(\u03bc, \u03c3^2)`** (symmetric about `x = \u03bc`, where `mean = median = mode`):\n"
                "\u2022 **`\u03bc \u00b1 1\u03c3`:** **`68%`** (`34%` each side of `\u03bc`, `16%` in each outer tail `> \u03bc + \u03c3` or `< \u03bc - \u03c3`).\n"
                "\u2022 **`\u03bc \u00b1 2\u03c3`:** **`95%`** (`47.5%` each side of `\u03bc`, `2.5%` in each outer tail).\n"
                "\u2022 **`\u03bc \u00b1 3\u03c3`:** **`99.7%`** (`0.15%` in each extreme tail).",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Grouped Frequency Mean & Standard Deviation via `\u03a3 fx^2 / N - \u03bc^2`",
            "problem": "Commute times (`min`) for `N = 40` cyclists fall into classes `0\u201310 (6)`, `10\u201320 (18)`, `20\u201330 (12)`, `30\u201340 (4)`. Estimate `\u03bc` and `\u03c3` (`2 d.p.`).",
            "steps": [
                ("Use midpoints `x_i = 5, 15, 25, 35`", "`\u03a3 f x = 6(5)+18(15)+12(25)+4(35) = 740 \u21d2 \u03bc = 740/40 = 18.50 min`"),
                ("Compute `\u03a3 f x^2` & variance", "`\u03a3 f x^2 = 6(25)+18(225)+12(625)+4(1225) = 16,600 \u21d2 \u03c3 = \u221a(16600/40 - 18.5^2) = \u221a(415 - 342.25) = \u221a72.75 \u2248 8.53 min`"),
            ],
            "answer": "`\u03bc = 18.50 min`, `\u03c3 \u2248 8.53 min`",
            "check": "Midpoint estimates are approximations because exact intra-class values are unknown!",
        },
        {
            "title": "Linear Coding (`Celsius \u2192 Fahrenheit` `F = 1.8C + 32`)",
            "problem": "July daily highs in Porto-Novo have mean `28.5\u00b0C` and standard deviation `1.5\u00b0C`. Find the mean, standard deviation, and variance in `\u00b0F` (`F = 1.8C + 32`).",
            "steps": [
                ("Shift AND scale the mean", "`\u03bc_F = 1.8(28.5) + 32 = 51.3 + 32 = 83.3\u00b0F`"),
                ("Scale ONLY for `\u03c3` (`+32` vanishes!)", "`\u03c3_F = |1.8|(1.5) = 2.7\u00b0F`; variance `\u03c3_F^2 = 2.7^2 = 7.29 (\u00b0F)^2`"),
            ],
            "answer": "`\u03bc_F = 83.3\u00b0F`, `\u03c3_F = 2.7\u00b0F`, `\u03c3_F^2 = 7.29 (\u00b0F)^2`",
            "check": "Adding `+32` to `\u03c3_F` (`34.7\u00b0F`!) is one of the classic traps in statistics!",
        },
        {
            "title": "`[EXTENDED]` Pooled Mean & Pooled Standard Deviation of Two Groups!",
            "problem": "Class A (`20` students) has `\u03bc_A = 70, \u03c3_A = 6`; Class B (`30` students) has `\u03bc_B = 80, \u03c3_B = 8`. Find combined mean `\u03bc` and combined `\u03c3` (`2 d.p.`) of all `50` students!",
            "steps": [
                ("Find combined `\u03bc` and each group's `\u03a3 x^2 = n(\u03c3^2 + \u03bc^2)`!", "`\u03bc = (20\u00d770 + 30\u00d780)/50 = 3800/50 = 76`; `\u03a3 x_A^2 = 20(36 + 4900) = 98,720`; `\u03a3 x_B^2 = 30(64 + 6400) = 193,920`"),
                ("Combine `\u03a3 x_{all}^2 = 292,640`", "`\u03c3 = \u221a(292640/50 - 76^2) = \u221a(5852.8 - 5776) = \u221a76.8 \u2248 8.76`"),
            ],
            "answer": "Combined `\u03bc = 76.0`, combined `\u03c3 \u2248 8.76`",
            "check": "Notice `8.76 > 8` AND `> 6` because the `10`-mark gap between group means ADDS between-group variance!",
        },
        {
            "title": "Regression Line Through `(x\u0304, y\u0304)`, Residuals & Validity Critique",
            "problem": "Study hours `x \u2208 [2, 12]` (`x\u0304 = 6.5`) and test scores `y` (`y\u0304 = 71.0`) have regression gradient `b = 4.0` (`r = 0.91`). (a) Find `y\u0302 = a + bx`; (b) find residual at `(8, 80)`; (c) critique predicting `y` at `x = 25 h`.",
            "steps": [
                ("Use centroid `71.0 = a + 4.0(6.5)`", "(a) `a = 71 - 26 = 45 \u21d2 y\u0302 = 45 + 4x`; (b) `y\u0302(8) = 77 \u21d2 e = 80 - 77 = +3`"),
                ("Evaluate `x = 25` (`Criterion D`)", "(c) `y\u0302(25) = 145% > 100%` (**impossible!**)—severe extrapolation outside `[2, 12]` ignores score ceiling & fatigue!"),
            ],
            "answer": "(a) `y\u0302 = 45 + 4x`; (b) `e = +3`; (c) Invalid extrapolation (`145% > 100%`)",
            "check": "Quoting the impossible `145%` prediction earns instant Criterion D Level `7\u20138` credit!",
        },
        {
            "title": "`[EXTENDED]` Asymmetric Normal Interval via `68\u201395\u201399.7%` Symmetry",
            "problem": "Coffee-pack masses follow `X \u223c N(250 g, 4^2)`. Find (a) `P(246 < X < 258)` and (b) the `97.5`th percentile mass.",
            "steps": [
                ("Convert to `z`-scores!", "`246 = 250 - 1(4)` (`z = -1`) and `258 = 250 + 2(4)` (`z = +2`)"),
                ("Add half-bands from `\u03bc`", "(a) `P(-1 < Z < 0) + P(0 < Z < 2) = 34% + 47.5% = 81.5%`; (b) `97.5%` below `\u21d4 2.5%` above `\u21d4 \u03bc + 2\u03c3 = 258 g`"),
            ],
            "answer": "(a) `0.815` (`81.5%`); (b) `258 g`",
            "check": "`50%` below `\u03bc` + `47.5%` from `\u03bc` to `\u03bc + 2\u03c3` = `97.5%` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Solving for `\u03bc` and `\u03c3` from Two Normal Quantiles",
            "problem": "For `X \u223c N(\u03bc, \u03c3^2)`, `16%` of items weigh less than `42 g` and `2.5%` weigh more than `60 g`. Find `\u03bc` and `\u03c3`.",
            "steps": [
                ("Map tail percentages to `z`!", "`16%` left tail (`(100-68)/2`) `\u21d2 \u03bc - \u03c3 = 42`; `2.5%` right tail (`(100-95)/2`) `\u21d2 \u03bc + 2\u03c3 = 60`"),
                ("Subtract equations!", "`3\u03c3 = 18 \u21d2 \u03c3 = 6 g`, and `\u03bc = 42 + 6 = 48 g`"),
            ],
            "answer": "`\u03bc = 48 g, \u03c3 = 6 g`",
            "check": "`48 - 6 = 42` (`z = -1`) and `48 + 2(6) = 60` (`z = +2`) \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Adding `+b` to Standard Deviation Under `y = ax + b`!", "work": "`F = 1.8C + 32 \u21d2 \u03c3_F = 1.8(1.5) + 32 = 34.7`.", "prompt": "Shifting every data point right `+32` does NOT stretch distances between points!", "fix": "`\u03c3_y = |a| \u03c3_x` (never add `+b`, and always take `|a| \u2265 0`!)."},
        {"title": "Using `y`-on-`x` Regression Equation Backwards to Predict `x` From `y` when `|r|` Is Weak!", "work": "Solved `y\u0302 = a + bx` for `x` when `r = 0.35`.", "prompt": "`y` on `x` minimises VERTICAL residuals `(y - y\u0302)^2`, not horizontal `(x - x\u0302)^2`!", "fix": "Predicting `x` from `y` requires the separate `x`-on-`y` regression line unless `|r| \u2248 1`."},
        {"title": "Forgetting to Subtract `\u03bc^2` in `\u03c3 = \u221a(\u03a3 fx^2 / N - \u03bc^2)`!", "work": "Computed `\u221a(16600 / 40) = 20.37` instead of `8.53`!", "fix": "Mean of squares MINUS **square of the mean** (`415 - 18.5^2`)."},
        {"title": "Averaging `\u03c3_A` and `\u03c3_B` Directly `(6 + 8)/2 = 7` for Pooled Data!", "work": "Averaged standard deviations and missed between-group mean spread (`8.76`)!", "fix": "Always recover `\u03a3 x^2 = n(\u03c3^2 + \u03bc^2)` for each group first."},
        {"title": "Confusing Variance `\u03c3^2 = 16` With `\u03c3 = 16` in `N(250, 16)`!", "work": "Used `\u03c3 = 16` when IB notation `N(\u03bc, \u03c3^2)` lists **variance `\u03c3^2`** second!", "fix": "In `N(250, 16)` (`= N(250, 4^2)`), **`\u03c3 = \u221a16 = 4`**!"},
        {"title": "Claiming `r = -0.92` Is 'Weak Because It Is Negative'!", "work": "Said `-0.92` is weaker than `+0.50`.", "prompt": "Strength is **`|r|`** (`0.92 > 0.50`); the minus sign only means downward slope!", "fix": "`r = -0.92` is a **very strong negative** linear correlation."},
        {"title": "Writing Residual `e = y\u0302 - y` Instead of `Observed - Predicted (y - y\u0302)`!", "work": "Reversed sign of residual.", "fix": "Memory hook: **`O - P` (`Observed y minus Predicted y\u0302`)**—alphabetical order!"},
        {"title": "Assuming `r = 0` Means 'No Relationship of Any Kind'!", "work": "Concluded `x` and `y` are independent because `r = 0`.", "fix": "`r = 0` rules out **linear** trend only; always inspect the scatter/residual plot for curvature!"},
    ],
    "challenge_spotlight": {
        "title": "`[EXTENDED]` Chebyshev's Universal Theorem: Even WITHOUT Normality, `\u2265 1 - 1/k^2` Lies Within `\u00b1k\u03c3`!",
        "problem": "For ANY dataset on Earth (wildly skewed, multimodal, discrete—no Normal curve needed!), Chebyshev proved at least **`1 - 1/k^2`** of values lie within `\u03bc \u00b1 k\u03c3` (`k > 1`). Compare Chebyshev's universal floor at `k = 2` and `k = 3` against the Normal `95%` and `99.7%`!",
        "hint": "Evaluate `1 - 1/2^2` and `1 - 1/3^2`!",
        "solution_outline": "At `k = 2`, `1 - 1/4 = 75%` (`vs 95% Normal`); at `k = 3`, `1 - 1/9 \u2248 88.9%` (`vs 99.7% Normal`)—`\u03c3` universally bounds tail outliers in EVERY distribution!",
    },
    "applications_title": "Climate Anomaly `z`-Scores (`+3\u03c3` Heatwaves), Pharmaceutical Six-Sigma QC, Econometric Regression & Sports Analytics",
    "idu": ("Sciences (Environmental Systems — Attribution of `+3\u03c3` Climate Extremes)", "Quantifying how a `+1.5\u03c3` shift in mean summer temperature multiplies the frequency of formerly `0.15%` (`\u03bc + 3\u03c3`) extreme heatwaves more than `40`-fold!"),
    "service": "Personal Project: Conducting a bivariate correlation, residual, and outlier-cleaned study of sleep duration vs reaction-time testing.",
    "rubrics": default_rubrics(10, "Bivariate Regression Diagnostics & Normal z-Score Modelling"),
    "summary": [
        "Dispersion: `\u03c3 = \u221a(\u03a3 fx^2 / N - \u03bc^2)`; under `y = ax + b`, **`\u03bc_y = a\u03bc_x + b`** and **`\u03c3_y = |a|\u03c3_x`**.",
        "Bivariate linear model: `r \u2208 [-1, 1]` measures linear strength/direction; regression `y\u0302 = a + bx` passes through **`(x\u0304, y\u0304)`**; residual `e = y - y\u0302`.",
        "**`[EXTENDED]`** Standardisation `z = (x - \u03bc)/\u03c3`; for `X \u223c N(\u03bc, \u03c3^2)`, `68%` (`\u00b11\u03c3`), `95%` (`\u00b12\u03c3`), `99.7%` (`\u00b13\u03c3`).",
    ],
    "glossary": [
        ("Pearson's `r`", "Dimensionless linear correlation coefficient in `[-1, 1]`."),
        ("Residual `e_i`", "`y_i - y\u0302_i`, vertical signed vertical error between observed and predicted value."),
        ("Extrapolation", "Predicting `y` for `x` outside the observed domain `[x_{min}, x_{max}]`."),
        ("`z`-score", "`(x - \u03bc)/\u03c3`, signed count of standard deviations from the mean."),
    ],
    "reflections": [
        "Why is plotting residuals `e_i = y_i - y\u0302_i` often more revealing than staring at the original scatter plot?",
        "How does `N(\u03bc, \u03c3^2)` explain why a seemingly modest shift in global mean temperature triggers dramatic surges in tail extremes?",
        "Why must every Criterion D statistics report distinguish **correlation** from **causation**?",
        "Next in Chapter 11: **Bayes Trees, Reliability Networks, Permutations `^nP_r`, Combinations `^nC_r` & the Binomial Distribution**!",
    ],
}

ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
