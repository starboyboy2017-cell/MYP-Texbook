"""MYP Mathematics 4 — Chapter 13: Sampling Methods, Histograms, Cumulative Frequency and Box Plots."""
import diagrams as D
from qgen_myp4 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 13,
    "branch": "Statistics and Probability",
    "unit_title": "Unbiased Sampling, Tukey Outlier Fences & Continuous Density",
    "title": "Sampling, Box Plots, Cumulative Frequency, Histograms and Bivariate Scatter",
    "kicker": "STATISTICS  \u00b7  STANDARD & [EXTENDED]  \u00b7  SAMPLING, OUTLIERS, FD & SCATTER",
    "key_concept": "Relationships",
    "related_concepts": "Representation, Validity, Approximation",
    "global_context": "Identities and relationships",
    "exploration": "health and well-being; lifestyle choices",
    "soi": "Stratified sampling, frequency-density representations, and regression approximations safeguard statistical validity when studying health and lifestyle relationships.",
    "factual": "How do stratified quotas, `1.5 × IQR` outlier fences, cumulative ogives, unequal-width frequency-density histograms, and `(x̄, ȳ)` regression lines work?",
    "conceptual": "Why must unequal-class histograms plot **frequency density** (`f / w`) so bar area—not bar height—validly represents relative frequency?",
    "debatable": "Should public-health guidelines rely on observational correlation studies when controlled lifestyle experiments are impractical?",
    "concept_link": "Area-proportional **representations** and regression **approximations** protect analytical **validity** when testing bivariate **relationships**.",
    "gc_link": "Anchored in **Identities and relationships** (*health and well-being; lifestyle choices*), clinical nutrition, sleep, and fitness studies demand bias-free statistical literacy.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (identifying selection/survivorship bias) & Communication (comparative distribution claims)",
    "intro": (
        "No amount of fancy graphing can rescue a biased sample! Chapter 13 opens with **sampling theory** "
        "(**simple random, systematic, stratified `n_i = (N_i/N)n`**, quota, and convenience sampling + famous historical "
        "biases), formalises **John Tukey's `1.5 \u00d7 IQR` outlier fences** on modified box plots, sharpens **ogive "
        "percentile & grouped-mean analysis**, and deepens **`[EXTENDED]` unequal-width histogram interpolation**."
    ),
    "objectives": [
        "Design **simple random**, **systematic (`k = N/n`)**, and **proportional stratified (`n_i = (N_i/N)n`)** samples, and critique sampling/non-response/survivorship bias.",
        "Apply **Tukey's `1.5 \u00d7 IQR` criterion** (`Q_1 - 1.5 IQR`, `Q_3 + 1.5 IQR`) to identify outliers and compare distributions in context (`centre + spread + skewness`).",
        "Estimate grouped means `\u03a3(f m)/\u03a3f` and read quartiles/percentiles/interpercentile ranges off **cumulative frequency curves**.",
        "**`[EXTENDED]`** Construct and interpolate **unequal-width histograms** (`FD = f/w`, `Area = f`, including estimating medians/counts across partial bars).",
    ],
    "prior": "MYP 2 Chapter 12 (Box plots & grouped tables) and MYP 3 Chapter 13 (Introductory ogives & frequency density)",
    "warmup_diag": lambda c, x, y, w, h: D.box_plot(c, x, y, w, h, stats=((14, 22, 27, 34, 46, "Clinic A"), (18, 25, 31, 37, 49, "Clinic B")), vmin=10, vmax=55),
    "warmup_diag_h": 60,
    "explore": {
        "title": "Abraham Wald's Returning Bombers: The Ultimate Lesson in Survivorship Bias!",
        "intro": "In 1943, military analysts mapped bullet holes on bombers **that returned safely to base**: wings and fuselage were peppered with holes, while **engines and cockpit had almost zero holes**. Generals proposed bolting heavy armour onto the wings!",
        "steps": [
            "Statistician Abraham Wald stopped them immediately: **which planes were MISSING from the sample**?!",
            "Why did returning planes have zero engine hits? Because planes hit in the **engines** crashed and **never made it back into the dataset**!",
            "Where did Wald put the armour—saving hundreds of aircrews?",
        ],
        "conjecture": "**Survivorship / selection bias** occurs whenever the sampling mechanism systematically excludes part of the target population—armour belongs on the **unscathed engines** of the survivors!",
    },
    "sections": [
        {
            "num": "13.1",
            "title": "Sampling Designs (`SRS, Systematic, Stratified`) & Sources of Bias",
            "Badge": "CRITERION C, D  \u2666  VALIDITY  \u2666  REPRESENTATIVENESS",
            "paragraphs": [
                "\u2022 **Simple Random Sample (`SRS`):** every subset of size `n` from a numbered **sampling frame** `1..N` has equal probability (via RNG).\n"
                "\u2022 **Systematic (`k = \u230aN/n\u230b`):** random start `r \u2208 {1..k}`, then every `k`-th item `r, r+k, r+2k, \u2026` (beware **periodic cycles** matching `k`!).\n"
                "\u2022 **Proportional Stratified:** partition heterogeneous population `N` into homogeneous strata `N_1, \u2026, N_m` and draw **`n_i = (N_i / N) \u00d7 n`** randomly inside each stratum (reconciling `1`-person rounding so `\u03a3n_i = n`!).",
            ],
            "key_terms": [
                ("Stratified sample", "Random sample within each subgroup proportional to population share `N_i / N`."),
                ("Outlier (`Tukey fence`)", "Observation `< Q_1 - 1.5\u00b7IQR` or `> Q_3 + 1.5\u00b7IQR`."),
            ],
        },
        {
            "num": "13.2",
            "title": "Tukey's `1.5 \u00d7 IQR` Outlier Fences, Skewness & Robust Statistics",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  ROBUSTNESS",
            "paragraphs": [
                "Compute **`IQR = Q_3 - Q_1`**: any point outside **`[Q_1 - 1.5\u00b7IQR,  Q_3 + 1.5\u00b7IQR]`** is flagged as a formal **outlier** (`plotted as \u00d7 / *`, with whiskers stopping at the most extreme **non-outlier** data values!). Notice why **Median & IQR are robust** to outliers (`a billionaire walking into a caf\u00e9 barely nudges the median, while exploding the mean and range`!).\n"
                "**Skewness:** **Right/positively skewed** (`long upper tail: Mean > Median`, `Q_3 - Med > Med - Q_1`); **Left/negatively skewed** (`Mean < Median`).",
            ],
        },
        {
            "num": "13.3",
            "title": "Grouped Means, Ogives & Two-Part Distribution Comparisons",
            "Badge": "CRITERION A, C  \u2666  APPROXIMATION  \u2666  IN CONTEXT",
            "paragraphs": [
                "Why is `\u03a3(f \u00b7 m) / \u03a3f` only an **estimate** of the mean of grouped continuous data? Because raw individual values inside each class are unknown, so we approximate every observation in `[a, b)` by its **midpoint `m = (a + b)/2`**!\n"
                "**Comparing two distributions (`2` marks every time):** `(1)` compare **central tendency** (*'Group B has a higher median reaction time of `31 ms` vs `27 ms`'*), AND `(2)` compare **spread/consistency** (*'Group A is more consistent because its `IQR = 12 ms` is smaller than Group B's `15 ms`'*—**always in context**, never bare numbers!).",
            ],
        },
        {
            "num": "13.4",
            "title": "`[EXTENDED]` Unequal-Width Histogram Interpolation (`Halving Total Area!`)",
            "Badge": "CRITERION A, B  \u2666  EQUIVALENCE  \u2666  [EXTENDED]",
            "paragraphs": [
                "Because **histogram area = frequency**, the **median** is the exact vertical line `x = M` that **splits total bar area `N` into `N/2` on each side**! If cumulative count up to `x = 20` is `18` out of `N = 50` (`need 25 - 18 = 7` more inside `[20, 40)` where `FD = 1.4`), then `width \u00d7 1.4 = 7 \u21d2 width = 5 \u21d2 Median \u2248 20 + 5 = 25`!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.histogram_fd(c, x, y, w, h, bins=((0, 10, 0.8), (10, 20, 1.0), (20, 40, 1.4), (40, 70, 0.467))),
                "h": 58,
                "cap": "[EXTENDED] Interpolating the median on a histogram: slice the median class so cumulative area = N/2.",
            },
        },
        {
            "num": "13.5",
            "title": "Bivariate Scatter Diagrams, Correlation, Mean-Point Best Fit & Extrapolation",
            "Badge": "CRITERION A, C, D  \u2666  RELATIONSHIPS  \u2666  BIVARIATE DATA",
            "paragraphs": [
                "When **two quantitative variables `(x, y)`** are measured on each unit (`e.g. altitude x and boiling point y`), plot a **scatter diagram** and classify **three attributes**:\n"
                "1. **Direction:** positive (`y` rises with `x`), negative (`y` falls as `x` rises), or zero/no correlation.\n"
                "2. **Form:** linear vs non-linear (`curved`).\n"
                "3. **Strength:** strong, moderate, or weak.\n"
                "**Drawing a Line of Best Fit by Eye:** compute the **bivariate mean point `(x\u0304, y\u0304)`**, plot `(x\u0304, y\u0304)` explicitly, and pivot your ruler **through `(x\u0304, y\u0304)`** balancing residuals above and below! Use the line only for **interpolation** (`within [x_{min}, x_{max}]`)—**extrapolation** far outside the observed domain is unreliable, and **correlation NEVER proves causation** (`confounding variable`, e.g. summer heat driving both ice-cream sales and sunburns)!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.scatter_plot(c, x, y, w, h, pts=((1, 2.2), (2, 3.8), (3, 5.1), (4, 6.9), (5, 8.0), (6, 9.8)), line_ab=(0.7, 1.5), r_lbl="Strong positive linear (passes through (x\u0304, y\u0304))"),
                "h": 62,
                "cap": "Scatter plot with line of best fit anchored through the bivariate mean point (x\u0304, y\u0304).",
            },
            "key_terms": [
                ("Mean point `(x\u0304, y\u0304)`", "Anchor point `(\u03a3x/n, \u03a3y/n)` through which every valid line of best fit must pass."),
                ("Interpolation vs Extrapolation", "Predicting within `[x_{min}, x_{max}]` (reliable) vs outside `[x_{min}, x_{max}]` (risky)."),
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Proportional Stratified Sample With Rounding Reconciliation",
            "problem": "A hospital has `52` doctors, `185` nurses, and `63` technicians (`N = 300`). Design a stratified sample of `n = 40` staff.",
            "steps": [
                ("Exact quotas `(N_i / 300) \u00d7 40`", "Doctors `= 6.93 \u2192 7`; Nurses `= 24.67 \u2192 25`; Techs `= 8.40 \u2192 8`"),
                ("Verify sum `= n`!", "`7 + 25 + 8 = 40` \u2713 (randomly draw that many inside each role)"),
            ],
            "answer": "`7` doctors, `25` nurses, `8` technicians",
            "check": "Always check `\u03a3 n_i = n` (`adjust largest/smallest remainder if rounding gave 39 or 41`)!",
        },
        {
            "title": "Tukey's `1.5 \u00d7 IQR` Outlier Test",
            "problem": "Daily rainfall (`mm`, `15` storm days) has `Min = 4, Q_1 = 12, Med = 17, Q_3 = 26, Max = 51` (second-highest `= 42`). Identify any outliers and state where the upper box-plot whisker ends.",
            "steps": [
                ("Compute `IQR` & fences", "`IQR = 26 - 12 = 14 \u21d2 1.5 \u00d7 14 = 21`; Lower `= 12 - 21 = -9`, Upper `= 26 + 21 = 47`"),
                ("Classify `51` and `42`", "`51 > 47` is an **upper outlier** (`plot * at 51`); `42 \u2264 47`, so upper whisker stops at **`42`**!"),
            ],
            "answer": "`51 mm` is an outlier (`> 47 mm`); upper whisker ends at `42 mm`",
            "check": "Modified whisker stops at the **highest non-outlier observation (`42`)**, NOT at the fence `47`!",
        },
        {
            "title": "Critiquing Convenience & Non-Response Bias",
            "problem": "To estimate teen screen-time across a city, a blogger posts an online poll on their gaming stream at `23:30` on a Tuesday. Give **two distinct statistical reasons** why the sample is biased.",
            "steps": [
                ("Reason 1 (`Undercoverage / Selection Bias`)", "Late-night gaming stream viewers are heavy screen users and exclude teens asleep or offline"),
                ("Reason 2 (`Voluntary Response Bias`)", "Self-selected respondents tend to hold extreme habits compared to randomly chosen teens"),
            ],
            "answer": "Selection bias (`late-night gamers only`) + voluntary-response self-selection bias",
            "check": "Always name the **mechanism** AND **how it skews the estimate** (`overestimates screen time`)!",
        },
        {
            "title": "`[EXTENDED]` Linear Interpolation of the Median From a Histogram",
            "problem": "For `N = 60` commuters: `0\u2264t<10` (`f=9`), `10\u2264t<20` (`f=13`), `20\u2264t<35` (`f=24`), `35\u2264t<60` (`f=14`). Estimate the median commute time (`2` d.p.).",
            "steps": [
                ("Target half-area `N/2 = 30`; cumulative to `t = 20` is `9 + 13 = 22`", "Need `30 - 22 = 8` commuters inside `[20, 35)` (`width 15, f = 24`)"),
                ("Take fraction `8 / 24` of class width `15`!", "`Median \u2248 20 + (8 / 24) \u00d7 15 = 20 + 5 = 25.00 min`"),
            ],
            "answer": "`25.00` minutes",
            "check": "`FD` in `[20, 35)` is `24/15 = 1.6`, and `5 \u00d7 1.6 = 8` area units (`22 + 8 = 30`) \u2713!",
        },
        {
            "title": "`[EXTENDED]` Partial-Bar Count Across a Threshold",
            "problem": "Using the same histogram (`20\u2264t<35` has `f = 24`, `35\u2264t<60` has `f = 14`), estimate how many commuters took **longer than `30` minutes**.",
            "steps": [
                ("Split `[20, 35)` at `t = 30` (`upper 5 min out of 15 min`!)", "`(5 / 15) \u00d7 24 = 8` commuters in `[30, 35)`"),
                ("Add `[35, 60)` (`f = 14`)", "`8 + 14 = 22` commuters"),
            ],
            "answer": "`22` commuters",
            "check": "Uniform density inside each bin makes sub-interval counts proportional to sub-width \u2713.",
        },
        {
            "title": "Model 2-Sentence Contextual Box-Plot Comparison",
            "problem": "Compare Seed Variety A (`Med = 42 cm, IQR = 8 cm`) and Variety B (`Med = 47 cm, IQR = 19 cm`).",
            "steps": [
                ("Centre in context", "On average, **Variety B grows taller** than Variety A (`median height 47 cm vs 42 cm`)"),
                ("Spread in context", "However, **Variety A grows much more uniformly/consistently** (`smaller IQR of 8 cm vs 19 cm`)"),
            ],
            "answer": "B has higher median height (`47 > 42 cm`); A has greater height consistency (`IQR 8 < 19 cm`)",
            "check": "Notice the word `'consistent/uniform'` paired with `'height'`—earns full Criterion C marks!",
        },
        {
            "title": "Mean-Point Line of Best Fit, Interpolation & Extrapolation Critique",
            "problem": "Five solar panels recorded daily sunshine `x \u2208 {2, 4, 5, 7, 12}` hours and output `y \u2208 {5, 9, 11, 15, 25}` kWh. `(a)` Find the mean point `(x\u0304, y\u0304)` and line of best fit if it also passes through `(2, 5)`, `(b)` estimate output at `x = 8` h, and `(c)` critique predicting `x = 24` h.",
            "steps": [
                ("Mean point `(x\u0304, y\u0304)` & gradient", "`x\u0304 = 30/5 = 6` h, `y\u0304 = 65/5 = 13` kWh; `m = (13 - 5)/(6 - 2) = 2 \u21d2 y = 2x + 1`"),
                ("Interpolate `x = 8` & critique `x = 24`", "`y(8) = 17` kWh (**reliable interpolation** inside `[2, 12]`); `x = 24` h is **extreme extrapolation** (and physically unrealistic at night/high panel heat)!"),
            ],
            "answer": "`(a) (6, 13)`, `y = 2x + 1`; `(b) 17` kWh; `(c)` unreliable extrapolation beyond `[2, 12]` h",
            "check": "Notice `(2,5),(4,9),(5,11),(7,15),(12,25)` all lie cleanly along `y = 2x + 1` \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Drawing the Modified Whisker Out to the Fence `47` Instead of Data Point `42`!", "work": "Stopped whisker at theoretical fence `Q_3 + 1.5 IQR = 47` (where NO data point exists!).", "prompt": "Whiskers must land on an **actual observed value** in the dataset!", "fix": "Stop the whisker at the **largest non-outlier observation (`42`)**."},
        {"title": "Dividing `\u03a3(f \u00d7 m)` by Number of Rows (`4`) Instead of Total Frequency `\u03a3f` (`60`)!", "work": "`\u03a3(fm) / 4 = 385` (`impossible mean > max = 60`!).", "prompt": "Check whether your mean lies between `x_{min}` and `x_{max}`!", "fix": "Always divide by **`\u03a3f = N`**!"},
        {"title": "Rounding Stratified Quotas so `\u03a3 n_i = 41 \u2260 40`!", "work": "Left `7 + 25 + 9 = 41` for a sample of `40`.", "prompt": "Sum MUST equal requested `n = 40`!", "fix": "Adjust the stratum closest to `.5` so `\u03a3n_i = n`."},
        {"title": "Calling Smaller `IQR` 'Higher Quality / Better' When It Means Consistently LOW!", "work": "'Team A (`Med = 15%, IQR = 2%`) performed better because it was more consistent!'", "prompt": "Consistently scoring `15%` is consistently *low*!", "fix": "Say **more consistent/less variable**, NOT 'better', when interpreting `IQR`!"},
        {"title": "Saying Systematic Sampling Is Unsafe Only Because `k` Is Even", "work": "Vague comment on `k = 10`.", "prompt": "Name the **exact periodic trap**!", "fix": "If every `7`-th day is a Sunday (`k = 7`), systematic sampling hits **only Sundays** (**periodicity bias**)!"},
        {"title": "Using Upper Class Boundaries Instead of Midpoints for Grouped Mean!", "work": "Multiplied `f` by `10, 20, 35, 60` (`overestimates every single class`!).", "prompt": "Upper boundaries are for **Ogives**; **Midpoints** are for **Grouped Means**!", "fix": "Keep the rule crystal clear: `Mean \u2192 Midpoint`; `Ogive \u2192 Upper Boundary`; `Histogram \u2192 Width \u00d7 FD`!"},
        {"title": "Calling Quota Sampling 'Random'", "work": "'Interviewer stops the first `20` men and `20` women on High Street = stratified random'.", "prompt": "Did every citizen have a known non-zero probability via a sampling frame?", "fix": "Street-corner quota selection is **non-random** (**quota**, not stratified random!)."},
        {"title": "Claiming Equal Box-Plot Widths Mean Equal Sample Sizes!", "work": "'Box B is wider, so Sample B had more people'.", "prompt": "Box width shows **spread (`IQR`)**, telling you **nothing** about sample size `N`!", "fix": "`N` cannot be read off a standard box plot."},
    ],
    "challenge_spotlight": {
        "title": "The 1936 *Literary Digest* Poll Disaster: Why `2,400,000` Biased Responses Lost to `50,000` Stratified Ones!",
        "problem": "In 1936, *Literary Digest* mailed `10 million` ballots drawn from **telephone directories and car registrations**, receiving **`2.4 million`** replies predicting Landon (`57%`) would crush Roosevelt (`43%`). Young George Gallup surveyed just **`50,000`** voters via proportional demographic quotas and predicted Roosevelt (`actual: Roosevelt 61% landslide`!). Why did `2.4 million` fail?!",
        "hint": "In the 1936 Great Depression, **who owned telephones and cars**—and who mailed back voluntary postcards?",
        "solution_outline": "**Massive selection bias** (affluent phone/car owners) + **`76%` non-response bias**! **A huge `N` NEVER cures sampling bias—it just gives a hyper-precise estimate of the WRONG population!**",
    },
    "applications_title": "Election Polling, Clinical-Trial Stratification, Epidemiological Outlier Detection & Income Skewness",
    "idu": ("Individuals & Societies (Psychology / Economics)", "Explaining why national statistical agencies report **median** household income rather than **mean** income (`right-skewed billionaire tail`), and designing unbiased psychology experiments."),
    "service": "Community Project: Designing a stratified student/parent needs-assessment survey (`Chapter 16`!).",
    "rubrics": default_rubrics(11, "Stratified Poll Audit & Skewed Income Density Analysis"),
    "summary": [
        "Stratified sample quota: **`n_i = (N_i / N) \u00d7 n`** (`check \u03a3n_i = n`); large `n` never fixes selection bias.",
        "Tukey outlier fences: **`[Q_1 - 1.5\u00b7IQR,  Q_3 + 1.5\u00b7IQR]`**; median & `IQR` are robust to outliers.",
        "Golden trio: **Grouped Mean \u2192 Midpoints**; **Ogive \u2192 Upper Boundaries**; **Histogram \u2192 `FD = f / width`**.",
        "**`[EXTENDED]`** Histogram median splits total bar area `N` into `N/2` on each side by linear interpolation.",
    ],
    "glossary": [
        ("Sampling frame", "Complete numbered list of every member of the target population."),
        ("Survivorship bias", "Selection bias arising from analysing only subjects that survived a filter."),
        ("Tukey fences", "Thresholds `Q_1 - 1.5\u00b7IQR` and `Q_3 + 1.5\u00b7IQR` flagging statistical outliers."),
        ("Robust statistic", "Measure (such as median or `IQR`) insensitive to extreme outliers."),
    ],
    "reflections": [
        "Why should Abraham Wald's returning-bombers story be taught to every data scientist, doctor, and business leader?",
        "Why do newspapers say 'average house price' (`mean`) vs 'typical household income' (`median`)?",
        "Next in Chapter 14: **Diagnostic Bayes Trees, Expected Payoffs & `[EXTENDED]` Quadratic Probability Algebra**!",
        "And in MYP 5 Chapter 14, we add **Standard Deviation `\u03c3` and Pearson's Regression `r`**!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
