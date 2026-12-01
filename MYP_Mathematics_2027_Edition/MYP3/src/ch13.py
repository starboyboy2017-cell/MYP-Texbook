"""MYP Mathematics 3 — Chapter 13: Cumulative Frequency, Histograms and Bivariate Scatter / Correlation."""
import diagrams as D
from qgen_myp3 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 13,
    "branch": "Statistics and Probability",
    "unit_title": "Continuous Distributions, Density & Bivariate Relationships",
    "title": "Sampling, Grouped Data, Cumulative Frequency, Histograms and Bivariate Scatter",
    "kicker": "STATISTICS  \u00b7  OGIVES, FREQUENCY DENSITY & SCATTER PLOTS",
    "key_concept": "Relationships",
    "related_concepts": "Representation, Validity, Change",
    "global_context": "Globalization and sustainability",
    "exploration": "human impact on the environment",
    "soi": "Unbiased statistical representations and scatter trends test the validity of relationships measuring human impact and environmental change.",
    "factual": "How do unbiased sampling, grouped frequency tables, cumulative-frequency ogives, histograms, and scatter lines of best fit analyse continuous data?",
    "conceptual": "Why can two environmental variables display a strong linear relationship on a scatter representation without one directly causing the change in the other?",
    "debatable": "When environmental datasets contain uncertainty, when is interpolating or extrapolating a trend line scientifically valid for policy action?",
    "concept_link": "Cumulative ogives and bivariate scatter **representations** quantify **relationships** of **change** while guarding statistical **validity** against bias and confounding.",
    "gc_link": "Anchored in **Globalization and sustainability** (*human impact on the environment*), air-quality histograms and emissions-versus-temperature plots inform climate stewardship.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (correlation `\u2260` causation & interpolation vs extrapolation) & Media-literacy",
    "intro": (
        "Extending MYP 2 Chapter 12's grouped tables and box plots, Chapter 13 plots smooth **cumulative frequency "
        "curves (`ogives`)** at upper class boundaries to read medians, quartiles, and percentiles of continuous data; "
        "masters **unequal-width histograms** where **bar AREA = frequency** via **`Frequency Density = f / class width`**; "
        "and transitions from one variable to **two** variables (`(x, y)` **bivariate scatter plots**, lines of best fit "
        "through `(x\u0304, y\u0304)`, interpolation vs extrapolation, and correlation vs causation)."
    ),
    "objectives": [
        "Construct cumulative frequency tables and curves (plotted at **upper boundaries**!) to estimate `Q_1, Median, Q_3, IQR`, and percentiles.",
        "Draw and interpret **unequal-width histograms** using `Frequency Density = Frequency / Class Width` (`Area = Frequency`).",
        "Plot **bivariate scatter diagrams**, classify correlation (direction, strength, linearity), and draw a **line of best fit** passing through `(x\u0304, y\u0304)`.",
        "Distinguish **interpolation** (reliable) from **extrapolation** (risky) and explain why **correlation does not imply causation**.",
    ],
    "prior": "MYP 2 Chapters 7 & 12 (`y = mx + c` linear models, grouped tables, quartiles & box plots)",
    "warmup_diag": lambda c, x, y, w, h: D.cum_freq_curve(c, x, y, w, h, xs=(0, 10, 20, 30, 40, 50), ys=(0, 8, 26, 48, 57, 60), xlab="Time (s)"),
    "warmup_diag_h": 64,
    "explore": {
        "title": "Why Plotting Raw Frequency on Unequal Class Widths Tells a Visual Lie!",
        "intro": "Suppose commutes (`min`) are `0\u2264t<10` (`f=12`), `10\u2264t<20` (`f=18`), and `20\u2264t<50` (`f=24`, a **`30`-minute wide** bin combining three `10`-minute intervals of `8` people each!).",
        "steps": [
            "If you plot bar height `= 24` across `[20, 50)`, that wide bar looks like the tallest peak (`24 > 18`), even though only **`8` people per `10` minutes** arrived in `[20, 50)`!",
            "Compute `Frequency Density = f / width`: `12/10 = 1.2`, `18/10 = 1.8`, and `24/30 = 0.8`!",
            "Multiply `width \u00d7 FD` for all three bars (`10\u00d71.2 = 12`, `10\u00d71.8 = 18`, `30\u00d70.8 = 24`): what represents **frequency** in a true histogram?",
        ],
        "conjecture": "In a continuous histogram, **AREA (not height!) represents frequency**, so vertical height MUST be **`Frequency Density = f / w`**!",
    },
    "sections": [
        {
            "num": "13.1",
            "title": "Cumulative Frequency Curves (`Ogives`), Percentiles & Box-Plot Link",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  QUANTILES",
            "paragraphs": [
                "Cumulative frequency keeps a running total of observations **`<` the upper boundary** of each class—so you **ALWAYS plot against UPPER class boundaries** (never midpoints!), starting from `(lower bound of Class 1, 0)`.",
                "For total sample `N` (continuous grouped): read across from **`0.25N`** for `Q_1`, **`0.50N`** for `Median`, **`0.75N`** for `Q_3`, and **`(k/100)N`** for the `k`-th percentile `P_k`! Projecting `(Min, Q_1, Med, Q_3, Max)` straight down beneath an ogive draws its companion box plot!",
            ],
            "key_terms": [
                ("Cumulative frequency", "Running total of frequencies less than a stated upper boundary."),
                ("Frequency density (`FD`)", "`Frequency \u00f7 Class Width`, plotted vertically so `Bar Area = Frequency`."),
            ],
        },
        {
            "num": "13.2",
            "title": "Unequal-Width Histograms (`FD = f / w` and `f = Area`)",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  DENSITY",
            "paragraphs": [
                "Unlike categorical bar charts (gaps between bars), continuous **histograms have zero gaps** and obey **`Frequency = Class Width \u00d7 Frequency Density`**. Even when vertical scale numbers are omitted on an exam puzzle, `1` known bar's frequency calibrates the area scale of every other bar!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.histogram_fd(c, x, y, w, h, bins=((0, 10, 1.4), (10, 20, 2.6), (20, 40, 1.5), (40, 70, 0.5))),
                "h": 64,
                "cap": "Unequal-width histogram where bar area = width \u00d7 frequency density equals frequency.",
            },
        },
        {
            "num": "13.3",
            "title": "Bivariate Scatter Plots, Correlation & the Mean Pivot `(x\u0304, y\u0304)`",
            "Badge": "CRITERION A, C  \u2666  RELATIONSHIPS  \u2666  TRENDS",
            "paragraphs": [
                "Classify scatter along three dimensions: **direction** (*positive* vs *negative*), **strength** (*strong*, *moderate*, *weak*, *zero*), and **form** (*linear* vs *non-linear curved*). When linear correlation is moderate/strong, draw a **straight line of best fit** passing **through the mean point `(x\u0304, y\u0304)`** (`NOT` forced through `(0, 0)`!) with roughly equal points above and below.",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.scatter_plot(c, x, y, w, h, pts=((2, 3.2), (3, 4.5), (4, 5.1), (5, 6.8), (6, 7.4), (7, 8.9)), fit=(1.1, 1.2)),
                "h": 66,
                "cap": "Strong positive linear scatter with line of best fit anchored through the mean point (x\u0304, y\u0304).",
            },
        },
        {
            "num": "13.4",
            "title": "Interpolation vs Extrapolation & Correlation `\u2260` Causation",
            "Badge": "CRITERION C, D  \u2666  VALIDITY  \u2666  CRITICAL THINKING",
            "paragraphs": [
                "**Interpolation** (predicting inside the observed `[x_{min}, x_{max}]` range) is reliable when correlation is strong; **extrapolation** (projecting outside `[x_{min}, x_{max}]`) is unreliable because linear trends often plateau, saturate, or reverse!",
                "**Correlation `\u2260` Causation:** High correlation between `X` and `Y` may stem from a hidden **confounding (lurking) variable `Z`** driving both (e.g., city shoe size vs reading score among children aged `5\u201315`\u2014driven by **age**!).",
            ],
        },
        {
            "num": "13.5",
            "title": "Sampling Reliability, Bias & Grouped Mean Estimation (`\u03a3fm / \u03a3f`)",
            "Badge": "CRITERION A, C, D  \u2666  APPROXIMATION  \u2666  SAMPLING & GROUPED MEAN",
            "paragraphs": [
                "\u2022 **Random vs Biased Samples:** a valid sample requires a **random** mechanism (`simple random` or `proportional stratified n_i = (N_i/N)n`) free from **convenience**, **self-selection**, and **leading-question** bias.\n"
                "\u2022 **Estimated Mean of Grouped Continuous Data:** represent each class `[a, b)` by its **midpoint `m = (a + b)/2`** and compute **`x\u0304 \u2248 \u03a3(f \u00b7 m) / \u03a3f`** (`an estimate because individual raw values within each interval are unknown`!).",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Reading Quartiles & Exceedance Counts Off an Ogive",
            "problem": "`80` seedlings have cumulative heights `(cm, CF)`: `(0,0), (10,12), (20,34), (30,62), (40,74), (50,80)`. Explain how to estimate the median and how many seedlings **exceed `30 cm`**.",
            "steps": [
                ("Median rank `0.5 \u00d7 80 = 40`", "Read horizontally from `CF = 40` to curve, then down (`lies in 20\u201330 cm`, `\u2248 22.1 cm` by linear interpolation)"),
                ("Exceeding `30 cm` (`subtract from 80`!)", "`80 - 62 = 18` seedlings (`NOT 62`!)"),
            ],
            "answer": "Median `\u2248 22 cm`; `18` seedlings exceed `30 cm`",
            "check": "Watch **'more than / exceed'** = `N - CF(x)`, whereas `'less than'` = `CF(x)`!",
        },
        {
            "title": "Constructing & Reading an Unequal-Width Histogram",
            "problem": "Speeds `v` (`km/h`): `20\u2264v<30` (`f=14`), `30\u2264v<35` (`f=15`), `35\u2264v<50` (`f=24`). Find all three frequency densities and the number of cars between `35` and `45 km/h`.",
            "steps": [
                ("Compute `FD = f / w`", "`14/10 = 1.4`; `15/5 = 3.0` (modal class!); `24/15 = 1.6`"),
                ("Sub-interval `[35, 45)` width `10 \u00d7 FD = 1.6`", "`10 \u00d7 1.6 = 16` cars"),
            ],
            "answer": "`FDs: 1.4, 3.0, 1.6`; `16` cars in `35\u201345 km/h`",
            "check": "Notice `30\u2264v<35` (`f=15`) is far denser (`FD=3.0`) than `35\u2264v<50` (`f=24, FD=1.6`)!",
        },
        {
            "title": "Finding Missing Frequency Scale From One Histogram Bar",
            "problem": "On an unlabelled-axis histogram, the bar `10 \u2264 x < 25` (`width 15`) is `4 cm` tall and represents `30` people. How many people does the bar `25 \u2264 x < 45` (`width 20`) of height `2.5 cm` represent?",
            "steps": [
                ("Calibrate `1` unit-width `\u00d7 1 cm` area", "`Area_1 = 15 \u00d7 4 = 60` grid units `= 30` people `\u21d2 0.5` people per unit"),
                ("Multiply `Area_2` by `0.5`", "`(20 \u00d7 2.5) \u00d7 0.5 = 50 \u00d7 0.5 = 25` people"),
            ],
            "answer": "`25` people",
            "check": "Pure proportionality of rectangle areas \u2713.",
        },
        {
            "title": "Line of Best Fit Through `(x\u0304, y\u0304)` & Interpolation",
            "problem": "Six study-hour/test-score pairs have `x\u0304 = 5 h`, `y\u0304 = 68%`, and line of best fit passing through `(1, 44)` and `(5, 68)`. Find its equation, interpret the slope, and estimate the score for `3.5 h` (`range 1\u20138 h`).",
            "steps": [
                ("Gradient & intercept", "`m = (68 - 44)/(5 - 1) = 6`; `y = 6x + 38`"),
                ("Interpret & interpolate at `x = 3.5`", "Each extra hour adds `~6%`; `y(3.5) = 6(3.5) + 38 = 59%` (reliable interpolation)"),
            ],
            "answer": "`y = 6x + 38`; `59%` at `3.5 h`",
            "check": "Notice extrapolating to `x = 15 h` gives `128% > 100%` (impossible!) \u2713.",
        },
        {
            "title": "Identifying Confounding Variables",
            "problem": "Data across `50` house fires shows a positive correlation between **number of firefighters deployed** and **total dollar fire damage**. Does sending fewer firefighters reduce damage?!",
            "steps": [
                ("Spot the lurking confounder", "**Initial size/severity of the blaze** causes BOTH more trucks to be dispatched AND higher property damage!"),
            ],
            "answer": "No! Blaze severity is the confounding variable driving both quantities",
            "check": "Classic real-world statistical literacy benchmark \u2713.",
        },
        {
            "title": "Percentile Threshold (`Top 10%` Qualification)",
            "problem": "On a cumulative frequency curve of `N = 160` applicants' scores, which cumulative frequency value corresponds to the minimum score needed to finish in the **top `10%`**?",
            "steps": [
                ("Top `10%` = `90`th percentile from bottom!", "`0.90 \u00d7 160 = 144` (`read across from CF = 144`, NOT `CF = 16`!)"),
            ],
            "answer": "Read score at `CF = 144` (`90`th percentile)",
            "check": "`160 - 144 = 16` top candidates (`10%` of `160`) \u2713.",
        },
    ],
    "mispractices": [
        {"title": "Plotting Cumulative Frequency at Midpoints Instead of Upper Boundaries!", "work": "Plotted `0 \u2264 t < 20` (`CF=12`) at `t = 10`.", "prompt": "At `t = 10`, have all `12` items occurred yet?", "fix": "No—all `12` are guaranteed only by **`t = 20`** (**upper boundary**)!"},
        {"title": "Plotting Raw Frequency Instead of Frequency Density on Unequal Bins!", "work": "Drew bar height `= f` across widths `5, 10, 30`.", "prompt": "Check `Area = width \u00d7 FD`!", "fix": "Divide every `f` by its class width `w` first."},
        {"title": "Forgetting `N - CF` on 'Greater Than / Exceeds' Ogive Questions!", "work": "`CF(30) = 62` out of `80 \u21d2 62` plants are taller than `30 cm`.", "prompt": "`CF(30)` counts `h \u2264 30`!", "fix": "Taller than `30 cm` is **`80 - 62 = 18`**!"},
        {"title": "Forcing Every Line of Best Fit Through `(0, 0)`!", "work": "Ruled line from `(0, 0)` missing half the cloud.", "prompt": "Through which single point MUST a line of best fit pass?", "fix": "**`(x\u0304, y\u0304)`**, NEVER `(0, 0)` unless physics/data dictate zero intercept!"},
        {"title": "Joining Scatter Points Dot-to-Dot Like a Zigzag!", "work": "Connected consecutive scatter points with jagged segments.", "prompt": "A scatter plot is NOT a time-series line graph!", "fix": "Draw **one single straight trend line** balancing residuals."},
        {"title": "Drawing a Line of Best Fit When Correlation Is Zero or U-Shaped!", "work": "Fitted a flat line across a clear quadratic parabola.", "prompt": "Inspect scatter **form** before fitting a line!", "fix": "Linear fit requires **linear** correlation."},
        {"title": "Extrapolating `y = 6x + 38` to `x = 20` Hours (`158%` Exam Score!)", "work": "Predicted `158%` without comment.", "prompt": "Always critique extrapolation!", "fix": "Flag predictions outside `[x_{min}, x_{max}]` as unreliable extrapolation."},
        {"title": "Inferring Causation From Observational Correlation", "work": "'Countries with more chocolate consumption win more Nobel Prizes, so eating chocolate causes Nobel Prizes'.", "prompt": "Name the socioeconomic confounder!", "fix": "National GDP / R&D university funding is a confounding variable."},
    ],
    "challenge_spotlight": {
        "title": "Simpson's Paradox Preview: When Grouped Totals Reverse Every Subgroup!",
        "problem": "Hospital A saves `90/100` (`90%`) mild cases and `30/100` (`30%`) severe trauma cases (`120/200 = 60%` overall). Local Clinic B saves `85/100` (`85%`) mild cases and `2/10` (`20%`) severe cases (`87/110 = 79.1%` overall!). Which hospital has the higher survival rate in **BOTH** categories, yet a **lower** overall percentage?!",
        "hint": "Look at who receives the `100` severe helicopter trauma cases vs `10`!",
        "solution_outline": "**Hospital A wins in BOTH mild (`90% > 85%`) AND severe (`30% > 20%`)**, yet loses overall (`60% < 79.1%`) because severity is a **confounding variable** (**Simpson's Paradox**)! Always stratify before aggregating!",
    },
    "applications_title": "Emergency Response Percentiles, Income Density Histograms, Epidemiology & Climate Scatter",
    "idu": ("Sciences (Biology / ESS) & Individuals & Societies", "Evaluating ecological species-diversity transects, climate `CO_2`–temperature scatter, and epidemiological confounders."),
    "service": "Community Project: Conducting a bivariate survey of walkability/shade vs pedestrian footfall to propose street-tree planting.",
    "rubrics": default_rubrics(11, "Ambulance Response Ogive & Crop-Yield Scatter Critique"),
    "summary": [
        "Cumulative frequency curves plot `(upper boundary, CF)`; read `Q_1, Med, Q_3` at `0.25N, 0.5N, 0.75N`.",
        "Unequal-width histograms plot **`FD = f / width`** so **`Bar Area = Frequency`**.",
        "Line of best fit passes through **`(x\u0304, y\u0304)`**; **interpolation** is reliable, **extrapolation** is risky.",
        "**Correlation `\u2260` causation** (watch for lurking confounding variables and Simpson's Paradox).",
    ],
    "glossary": [
        ("Ogive", "Smooth S-shaped cumulative frequency curve plotted against upper class boundaries."),
        ("Percentile (`P_k`)", "Value below which `k%` of observations fall."),
        ("Frequency density (`FD`)", "`f / w`, ensuring histogram bar area equals class frequency."),
        ("Interpolation vs extrapolation", "Predicting within `[x_{min}, x_{max}]` vs outside `[x_{min}, x_{max}]`."),
        ("Confounding variable", "Third variable influencing both `X` and `Y`, creating spurious correlation."),
    ],
    "reflections": [
        "Why did Simpson's Paradox completely reverse the hospital rankings when mild and severe cases were lumped together?",
        "How does `Frequency = Width \u00d7 Density` mirror `Mass = Volume \u00d7 Density` from MYP 2 Chapter 3?",
        "Why is distinguishing interpolation from extrapolation essential whenever newspapers project climate or economic trends?",
        "Finally, in Chapter 14, how does knowing Event `B` occurred shrink the sample space into **Conditional Probability `P(A \u2223 B)`**?",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
