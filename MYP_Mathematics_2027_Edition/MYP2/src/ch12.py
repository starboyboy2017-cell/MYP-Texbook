"""MYP Mathematics 2 — Chapter 12: Univariate Statistics: Grouped Data, Stem-and-Leaf, Quartiles and Box Plots."""
import diagrams as D
from qgen_myp2 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 12,
    "branch": "Statistics and Probability",
    "unit_title": "Distribution Shape, Quartiles & Robust Comparison",
    "title": "Sampling, Categorical Graphs, Grouped Data, Stem-and-Leaf and Box Plots",
    "kicker": "STATISTICS  \u00b7  GROUPED MEAN, STEM-LEAF, QUARTILES & BOX PLOTS",
    "key_concept": "Relationships",
    "related_concepts": "Representation, Approximation, Validity",
    "global_context": "Identities and relationships",
    "exploration": "physical, psychological and social development; transitions",
    "soi": "Unbiased samples, quartile representations, and grouped-data approximations protect the validity of relationships compared across adolescent development.",
    "factual": "How do census-versus-sample designs, stem-and-leaf plots, grouped frequency tables, quartiles, IQR, and box plots summarise data?",
    "conceptual": "Why do median and interquartile range preserve comparative validity better than the mean when skewed data contain extreme outliers?",
    "debatable": "Can grouped midpoint approximations and five-number summaries ever tell the full story of student growth and well-being?",
    "concept_link": "Box-plot **representations** and grouped midpoint **approximations** safeguard statistical **validity** when comparing real population **relationships**.",
    "gc_link": "Anchored in **Identities and relationships** (*physical, psychological and social development; transitions*), growth, sleep, and study surveys require fair, outlier-resistant summaries.",
    "criteria": "A, B, C, D",
    "atl_focus": "Information-literacy (outlier-resistant summaries) & Communication (comparative context statements)",
    "intro": (
        "In MYP 1 Chapter 13 we computed means, medians, modes, and ranges of ungrouped discrete lists. "
        "Real environmental, medical, and economic datasets often contain hundreds of **continuous** measurements! "
        "Chapter 12 organises data into **back-to-back stem-and-leaf plots**, estimates means from **grouped "
        "continuous intervals** (`\u03a3fm / \u03a3f`), and introduces **quartiles (`Q_1, Q_2, Q_3`)**, the **interquartile "
        "range (`IQR = Q_3 - Q_1`)**, and parallel **box-and-whisker plots**."
    ),
    "objectives": [
        "Construct and interpret ordered and back-to-back stem-and-leaf diagrams (always with a clear Key!).",
        "Estimate the mean (`\u03a3fm / \u03a3f`), modal class, and median class of grouped continuous frequency tables.",
        "Calculate the five-number summary (`Min, Q_1, Median, Q_3, Max`), range, and `IQR = Q_3 - Q_1`, and test formal outliers (`< Q_1 - 1.5\u00b7IQR` or `> Q_3 + 1.5\u00b7IQR`).",
        "Draw and compare parallel box-and-whisker plots in context using **one centre criterion** (`median`) and **one consistency/spread criterion** (`IQR`).",
    ],
    "prior": "MYP 1 Chapter 13 (Discrete mean `\u03a3fx/\u03a3f`, median & range)",
    "warmup_diag": lambda c, x, y, w, h: D.box_plot(c, x, y, w, h, stats=((12, 22, 30, 41, 56, "Group A"), (18, 28, 35, 42, 50, "Group B")), vmin=10, vmax=60),
    "warmup_diag_h": 64,
    "explore": {
        "title": "Why Does `1` Billionaire Wreck the Range & Mean, While Leaving Median & `IQR` Untouched?",
        "intro": "Seven café workers earn annual salaries (`$000s`): `28, 30, 32, 34, 36, 38, 42`. Then the café chain's owner (`$1,400k`) walks into the room (`n = 8`, replace or compare).",
        "steps": [
            "For the `7` workers, find `Mean = 34.3`, `Median = 34`, `Range = 14`, and `IQR = Q_3 - Q_1 = 38 - 30 = 8`.",
            "If the top earner `42` jumps to `1,042`, recalculate all four statistics!",
            "Which pair (`Mean & Range` vs `Median & IQR`) stayed completely honest about a typical worker's pay?",
        ],
        "conjecture": "`Median` and `IQR = Q_3 - Q_1` depend only on the **middle `50%`** of ordered observations, making them **robust** (resistant) to extreme outliers and skewness!",
    },
    "sections": [
        {
            "num": "12.1",
            "title": "Ordered & Back-to-Back Stem-and-Leaf Plots",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  ORDER",
            "paragraphs": [
                "Unlike grouped histograms that discard individual digits, an **ordered stem-and-leaf plot** displays distribution shape **while retaining every exact raw value**! Two mandatory rules: (1) leaves must be sorted in ascending order outward from the stem (`leftward` on the left side of a back-to-back stem!); (2) always include a **Key** (`3 | 7 means 37 km/h` or `3.7 s`).",
            ],
            "key_terms": [
                ("Stem-and-leaf plot", "Visual table splitting values into leading stems and sorted trailing single-digit leaves."),
                ("Modal class", "Interval with highest frequency (or highest frequency density if widths differ)."),
            ],
        },
        {
            "num": "12.2",
            "title": "Grouped Continuous Data (`a \u2264 x < b`) & Estimated Mean (`\u03a3fm / \u03a3f`)",
            "Badge": "CRITERION A, C  \u2666  APPROXIMATION  \u2666  MIDPOINTS",
            "paragraphs": [
                "Continuous measurements use half-open inequalities (`10 \u2264 t < 20`, `20 \u2264 t < 30`) so boundary values like `20.0` belong unambiguously to **one** class (`midpoint m = (a + b)/2 = 15`, NOT `14.5`!).",
                "Because raw values inside each interval are unknown, we assume observations balance around each **midpoint `m`**: `Estimated Mean = (\u03a3 f \u00b7 m) / (\u03a3 f)`.",
            ],
        },
        {
            "num": "12.3",
            "title": "Quartiles (`Q_1, Q_2, Q_3`), Interquartile Range (`IQR`) & `1.5 \u00d7 IQR` Outliers",
            "Badge": "CRITERION A, B  \u2666  FORM  \u2666  QUANTILES",
            "paragraphs": [
                "Sorting `n` values splits the ordered list into **four quarters** (`25%` each): **`Q_2`** is the overall median; **`Q_1`** (lower quartile, `25`th percentile) is the median of the lower half (excluding `Q_2` when `n` is odd); **`Q_3`** (upper quartile, `75`th percentile) is the median of the upper half.",
                "The **Interquartile Range `IQR = Q_3 - Q_1`** spans the central `50%`. By Tukey's fence criterion, any value `< Q_1 - 1.5 \u00d7 IQR` or `> Q_3 + 1.5 \u00d7 IQR` is flagged as a statistical **outlier**.",
            ],
        },
        {
            "num": "12.4",
            "title": "Box-and-Whisker Plots & Two-Part Contextual Comparisons",
            "Badge": "CRITERION C, D  \u2666  VALIDITY  \u2666  COMPARISON",
            "paragraphs": [
                "A **box-and-whisker plot** graphs `(Min, Q_1, Median, Q_3, Max)` over a uniform number line. Remember: a **wider** quarter section does NOT contain *more* items\u2014every quarter (`Min\u2013Q_1`, `Q_1\u2013Q_2`, `Q_2\u2013Q_3`, `Q_3\u2013Max`) holds **`25%` of the dataset**, simply spread out more thinly!",
                "**Exam Gold Standard for Comparing Two Distributions:** Always write (1) a **centre** comparison in context (*'Battery B lasted longer on average because its median `42 h > 35 h`'*), AND (2) a **spread/consistency** comparison in context (*'Battery A was more consistent/reliable because its `IQR = 6 h < 14 h`'*).",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.box_plot(c, x, y, w, h, stats=((15, 28, 35, 34+6, 52, "Battery A"), (12, 31, 42, 45, 64, "Battery B")), vmin=10, vmax=68),
                "h": 68,
                "cap": "Parallel box plots comparing median centre and IQR consistency across two designs.",
            },
        },
        {
            "num": "12.5",
            "title": "Census vs Sample, Survey Bias & Comparative Categorical Charts",
            "Badge": "CRITERION C, D  \u2666  VALIDITY  \u2666  DATA COLLECTION",
            "paragraphs": [
                "A **census** surveys **every** member of a population (`100%` coverage, costly/slow), whereas a **sample** surveys a subset `n < N` (must be **random** and large enough to avoid selection bias!). For categorical comparisons across two groups of *different* sizes, convert raw counts to **percentages** or **pie-chart sector angles `(f / N) \u00d7 360\u00b0`** before comparing!",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Quartiles, `IQR` & Outlier Fence Test (`n` Odd vs Even)",
            "problem": "Find `Q_1, Q_2, Q_3`, `IQR`, and test whether `58` is an outlier for the `9` reaction scores: `19, 21, 22, 24, 25, 27, 29, 31, 58`.",
            "steps": [
                ("Median `Q_2` (`5`th of `9`)", "`Q_2 = 25`"),
                ("`Q_1` (median of lower `4`: `19,21,22,24`) & `Q_3` (upper `4`: `27,29,31,58`)", "`Q_1 = (21+22)/2 = 21.5`; `Q_3 = (29+31)/2 = 30` \u2192 `IQR = 30 - 21.5 = 8.5`"),
                ("Upper fence `Q_3 + 1.5 \u00d7 IQR`", "`30 + 1.5(8.5) = 42.75`; since `58 > 42.75`, **`58` is a statistical outlier**!"),
            ],
            "answer": "`Q_1 = 21.5`, `Q_2 = 25`, `Q_3 = 30`, `IQR = 8.5`; `58` is an outlier",
            "check": "Notice `IQR = 8.5` reflects core spread honestly despite `58` \u2713.",
        },
        {
            "title": "Estimated Mean & Median Class From Grouped Continuous Data",
            "problem": "Masses `m` (`g`) of `40` tomatoes: `60\u2264m<80` (`f=6`), `80\u2264m<100` (`f=16`), `100\u2264m<120` (`f=12`), `120\u2264m<160` (`f=6`). Find the modal class, median class, and estimated mean.",
            "steps": [
                ("Midpoints (watch unequal last width `40`!)", "`m = 70, 90, 110, 140`"),
                ("Compute `\u03a3fm / 40`", "`(6\u00d770 + 16\u00d790 + 12\u00d7110 + 6\u00d7140) / 40 = 4,020 / 40 = 100.5 g`"),
                ("Cumulative `6, 22, 34, 40` for `20.5`th item", "Median class (and modal class by density `16/20 = 0.8`) is **`80 \u2264 m < 100`**"),
            ],
            "answer": "Estimated mean `= 100.5 g`; modal & median class `80 \u2264 m < 100`",
            "check": "`100.5 g` lies centrally inside `60\u2013160 g` \u2713.",
        },
        {
            "title": "Back-to-Back Stem-and-Leaf Comparison",
            "problem": "For Stem `4` (`Key: 2 | 4 | 5` means `42` for Team X, `45` for Team Y), Team X leaves reading outward-left are `8, 5, 2` (`42, 45, 48`). Why must `2` sit closest to the central stem `4`?",
            "steps": [
                ("Order outward from stem", "Smallest digit always sits adjacent to the stem so leaves increase radially outward (`8  5  2 | 4 | 1  6  9`)."),
            ],
            "answer": "Smallest leaf `2` sits adjacent to stem `4` (`42 < 45 < 48`)",
            "check": "Guarantees correct rank counting from lowest to highest \u2713.",
        },
        {
            "title": "Reading Percentages Off a Box Plot",
            "problem": "`120` marathon runners have `Min = 145`, `Q_1 = 190`, `Median = 215`, `Q_3 = 248`, `Max = 310` (minutes). How many runners finished faster than `190` minutes, and how many took between `190` and `248` minutes?",
            "steps": [
                ("Below `Q_1` (`25%`)", "`0.25 \u00d7 120 = 30` runners"),
                ("Between `Q_1` and `Q_3` (`50%`)", "`0.50 \u00d7 120 = 60` runners"),
            ],
            "answer": "`30` runners (`< 190 min`); `60` runners (`190\u2013248 min`)",
            "check": "Each quartile gap holds `25% = 30` runners regardless of visual whisker width \u2713.",
        },
        {
            "title": "Writing Full-Marks Comparative Statements",
            "problem": "Compare Wheat Variety P (`Median = 5.4 t/ha, IQR = 0.6`) and Variety Q (`Median = 6.1 t/ha, IQR = 1.9`).",
            "steps": [
                ("Centre in context", "Variety Q produces a **higher typical yield** on average (`median 6.1 > 5.4 t/ha`)."),
                ("Consistency in context", "Variety P gives **more consistent/predictable harvests** across fields (`IQR 0.6 < 1.9 t/ha`)."),
            ],
            "answer": "Q higher average yield (`6.1 > 5.4`); P more consistent (`IQR 0.6 < 1.9`)",
            "check": "Both numerical values cited AND interpreted in farming context \u2713.",
        },
        {
            "title": "Skewness From Box-Plot Asymmetry",
            "problem": "In a household income box plot, `Q_2 - Q_1 = $8k` while `Q_3 - Q_2 = $29k` and the right whisker is `3\u00d7` longer than the left. Describe the skewness and state whether `Mean > Median` or `Mean < Median`.",
            "steps": [
                ("Identify tail direction", "Stretched upper box/right whisker `\u21d2` **positively (right) skewed**"),
                ("Effect on mean", "High-income tail pulls the balance point upward `\u21d2 Mean > Median`"),
            ],
            "answer": "Positively skewed; `Mean > Median`",
            "check": "Matches classic income distribution behaviour \u2713.",
        },
        {
            "title": "Pie-Chart Sector Angles & Identifying Sampling Bias",
            "problem": "In a school of `900` students, a student council surveys `60` students waiting outside the gym at `07:30` (`27` prefer football). Find the pie-chart angle for football and explain why this sample is biased.",
            "steps": [
                ("Sector angle `(27 / 60) \u00d7 360\u00b0`", "`0.45 \u00d7 360\u00b0 = 162\u00b0`"),
                ("Critique sampling frame", "**Convenience/selection bias:** students outside the gym at `07:30` over-represent early-morning athletes!"),
            ],
            "answer": "`162\u00b0`; biased toward early-morning sports students (use a stratified random sample across all tutor groups instead)",
            "check": "`27/60 = 45%` of `360\u00b0 = 162\u00b0` \u2713.",
        },
    ],
    "mispractices": [
        {"title": "Dividing `\u03a3fm` by Number of Rows (`4`) Instead of `\u03a3f` (`40`)!", "work": "`4,020 \u00f7 4 = 1,005 g` average tomato (a `1 kg` monster tomato!).", "prompt": "Sanity-check against `[60, 160]`!", "fix": "Always divide by **total frequency `\u03a3f = 40`** (`100.5 g`)!"},
        {"title": "Saying a Longer Whisker Has 'More Data Points'", "work": "`Q_3\u2013Max` is wider than `Min\u2013Q_1`, so more students scored above `Q_3`.", "prompt": "What percentage sits in EVERY quarter of a box plot?", "fix": "Exactly **`25%`** in each quarter\u2014wider means **more spread out**, not more people!"},
        {"title": "Omitting the Key on a Stem-and-Leaf Plot", "work": "Wrote `2 | 5` with no key (`25`? `2.5`? `0.25`? `250`?).", "prompt": "Can anyone read the scale without a Key?", "fix": "Always write **`Key: 2 | 5 = 25`** (automatic mark deduction if missing!)."},
        {"title": "Comparing Box Plots With Bare Numbers ('B's IQR is smaller')!", "work": "'Class A median is `72`, Class B median is `68`. Class A IQR is `10`, B is `16`.'", "prompt": "Did you interpret what that *means* in context?", "fix": "Translate numbers into **meaning**: *'scored higher on average'* and *'more consistent scores'*."},
        {"title": "Using Upper Class Boundary Instead of Midpoint", "work": "Multiplied `f` by `20` for `10 \u2264 t < 20`.", "prompt": "Would every runner in `[10, 20)` take `20` minutes?", "fix": "Use midpoint `(10 + 20)/2 = 15` (upper boundary biases every estimate upward!)."},
        {"title": "Confusing `IQR` With Range", "work": "`IQR = Max - Min`.", "prompt": "What does *inter-quartile* mean?", "fix": "`IQR = Q_3 - Q_1`; `Range = Max - Min`."},
        {"title": "Writing Overlapping Grouped Intervals (`0–10`, `10–20`)", "work": "Used `0-10` and `10-20` for continuous heights.", "prompt": "Where does `10.0` go?", "fix": "Use non-overlapping inequalities: `0 \u2264 h < 10`, `10 \u2264 h < 20`."},
        {"title": "Calling `\u03a3fm / \u03a3f` the 'Exact Mean'", "work": "Claimed grouped mean is exact.", "prompt": "Did we know the exact individual observations?", "fix": "It is an **estimated mean** assuming uniform midpoint centering."},
    ],
    "challenge_spotlight": {
        "title": "Reconstructing Missing Values From Five-Number Clues",
        "problem": "Seven distinct positive integers in ascending order `a < b < c < d < e < f < g` have `Min = 4`, `Q_1 = 9`, `Median = 14`, `IQR = 11`, `Range = 23`, and `Mean = 15`. Find all `7` integers if `c = 11` and `e = 18`!",
        "hint": "For `n = 7`, `Q_1 = b`, `Median = d`, `Q_3 = f`, `Min = a`, `Max = g`!",
        "solution_outline": "`a = 4`, `b = Q_1 = 9`, `c = 11`, `d = 14`, `e = 18`, `f = Q_1 + IQR = 9 + 11 = 20`, `g = 4 + 23 = 27`? Check sum: `4+9+11+14+18+20+27 = 103` (`103/7 \u2260 15`); wait: `7 \u00d7 15 = 105`, so if `e = 20` is impossible (`e < f`), adjust free inner pair `c + e = 105 - (4+9+14+20+27) = 31` (`c = 13, e = 18`) \u2192 **`4, 9, 13, 14, 18, 20, 27`**!",
    },
    "applications_title": "Air-Quality Policy Audits, Income Inequality Economics, Clinical Wait Times & Agronomy",
    "idu": ("Individuals & Societies (Development Economics) & Sciences", "Comparing income quartiles, health wait-time distributions, and urban particulate air-quality policies."),
    "service": "Analysing school canteen queue wait-times (`median` & `IQR`) before and after opening a grab-and-go counter.",
    "rubrics": default_rubrics(11, "Air-Quality Box-Plot Audit & Clinic Waiting-Time Study"),
    "summary": [
        "Ordered stem-and-leaf plots preserve exact values while showing shape; always include a **Key**.",
        "Grouped continuous data (`a \u2264 x < b`): `Estimated Mean = (\u03a3 f \u00b7 midpoint) / (\u03a3 f)`.",
        "Five-number summary `(Min, Q_1, Median, Q_3, Max)`; `IQR = Q_3 - Q_1` spans the middle `50%`.",
        "Compare two distributions using **Median (typical centre)** AND **`IQR` (consistency/spread)** in context.",
    ],
    "glossary": [
        ("Lower / Upper quartile (`Q_1, Q_3`)", "`25`th and `75`th percentiles bounding the middle `50%` of ordered data."),
        ("Interquartile range (`IQR`)", "`Q_3 - Q_1`, an outlier-resistant measure of spread."),
        ("Box-and-whisker plot", "Graphical five-number summary dividing data into four `25%` quarters."),
        ("Outlier", "Observation below `Q_1 - 1.5\u00b7IQR` or above `Q_3 + 1.5\u00b7IQR`."),
        ("Class midpoint", "`(a + b)/2`, representative centre of grouped interval `a \u2264 x < b`."),
    ],
    "reflections": [
        "Why do national statistical offices report **median** household income rather than **mean** household income?",
        "Why must a strong comparison always mention BOTH centre and spread?",
        "What information is gained and lost when collapsing `200` raw times into `5` grouped intervals?",
        "How do multi-stage experiments branch into sample grids and probability trees in Chapter 13?",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
