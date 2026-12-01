"""MYP Mathematics 1 — Chapter 13: Data Management, Averages, Pictograms and Line Graphs."""
import diagrams as D
from qgen_myp1 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 13,
    "branch": "Statistics and Probability",
    "unit_title": "Statistical Displays, Pictograms, Line Graphs & Measures of Centre",
    "title": "Data Management, Averages, Pictograms and Line Graphs",
    "kicker": "STATISTICS & PROBABILITY  \u00b7  YEAR 1  \u00b7  CHARTS, AVERAGES & LINE GRAPHS",
    "key_concept": "Relationships",
    "related_concepts": "Representation, Validity, Quantity",
    "global_context": "Globalization and sustainability",
    "exploration": "data-driven decision-making",
    "soi": "Honest statistical representations and well-chosen averages reveal valid relationships among quantities for data-driven decision-making.",
    "factual": "How do bar charts, pictograms, pie charts, line graphs, and the mean, median, mode, and range summarise collected data?",
    "conceptual": "Why can changing the vertical scale or choosing a different average alter the apparent relationship without changing a single data quantity?",
    "debatable": "Should public media be required to start bar-chart axes at zero so visual representations never compromise validity?",
    "concept_link": "Matching chart **representation** and summary **quantities** to data type protects statistical **validity** when interpreting real **relationships**.",
    "gc_link": "Through **Globalization and sustainability** (*data-driven decision-making*), communities rely on truthful graphs to track water use, recycling, and transit trends.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (spotting truncated axes & outlier bias) & Communication (clear chart keys)",
    "intro": (
        "Every day news feeds, climate dashboards, and sports broadcasts bombard us with charts and averages. Giving "
        "**Data Management** its own dedicated MYP 1 chapter builds complete mastery of **categorical vs discrete/continuous "
        "data & tally tables**, **pictograms (including fractional icon keys!)**, **bar charts, dot plots, and `360\u00b0` "
        "pie charts**, **broken-line time-series and conversion graphs**, **mean, median, mode, and range** (from raw lists, "
        "frequency tables, and reverse-mean problems), and **exposing misleading graphs**!"
    ),
    "objectives": [
        "Classify **categorical**, **discrete numerical**, and **continuous numerical** data, and organise raw responses into **tally/frequency tables**.",
        "Construct and read **pictograms** (with fractional symbol keys), **bar/dual-bar charts**, **dot plots**, and **pie charts** (`(f/N)\u00d7360\u00b0`).",
        "Plot and interpret **broken-line time-series graphs** and **straight-line conversion graphs**.",
        "Calculate **mean (`\u03a3fx/\u03a3f`), median, mode, and range**, solve **reverse-mean** problems, and critique **misleading visualisations**.",
    ],
    "prior": "MYP 1 Chapters 1, 5, 6 & 9 (Decimals, fractions, percentages & `360\u00b0` angles around a point)",
    "warmup_diag": lambda c, x, y, w, h: D.bar_chart(c, x, y, w, h, cats=("Walk", "Bus", "Cycle", "Car"), vals=(14, 10, 8, 4), y_max=16, y_step=4),
    "warmup_diag_h": 58,
    "explore": {
        "title": "Seven Workers and One Billionaire Walk Into a Café—Mean vs Median!",
        "intro": "Six café baristas earn `$15, $16, $16, $17, $18, $18` per hour and the visiting owner earns `$112` per hour.",
        "steps": [
            "Compute the **mean**: `(15+16+16+17+18+18+112) \u00f7 7 = 212 \u00f7 7 \u2248 $30.29/h`—higher than **every single barista**!",
            "Find the **median** (`4`th sorted value): **`$17.00/h`**, and **mode**: `$16` & `$18` (bimodal).",
            "Which average honestly describes typical worker pay, and why?",
        ],
        "conjecture": "Extreme **outliers** pull the **mean** strongly toward the tail, whereas the **median** depends only on middle rank order and is **outlier-resistant**!",
    },
    "sections": [
        {
            "num": "13.1",
            "title": "Data Types, Tally Tables & Pictograms With Fractional Keys",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  PICTOGRAMS & TALLIES",
            "paragraphs": [
                "\u2022 **Data Classification:** **Categorical** (`eye colour, transport`) vs **Discrete numerical** (`counted: siblings, goals`) vs **Continuous numerical** (`measured: height, temperature`).\n"
                "\u2022 **Pictograms:** EVERY pictogram MUST state a **key** (e.g. `1 tree icon = 8 trees`, so `half icon = 4 trees`, `quarter icon = 2 trees`, `three-quarter icon = 6 trees`), with icons equally sized and aligned in neat columns!",
            ],
        },
        {
            "num": "13.2",
            "title": "Bar Charts, Dot Plots & `360\u00b0` Pie Charts",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  CATEGORICAL CHARTS",
            "paragraphs": [
                "**Bar charts** require uniform bar widths, equal gaps between discrete categories, and a vertical frequency axis **starting at `0`**! In a **pie chart** of total frequency `N`, each category of frequency `f` subtends central angle **`\u03b8 = (f / N) \u00d7 360\u00b0`** (`always check that all sector angles sum to 360\u00b0`!).",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.pie_chart(c, x, y, w, h, slices=(("Walk", 140), ("Bus", 108), ("Cycle", 72), ("Car", 40))),
                "h": 58,
                "cap": "Pie chart for N = 90 commuters (4\u00b0 per student): 140\u00b0 + 108\u00b0 + 72\u00b0 + 40\u00b0 = 360\u00b0.",
            },
        },
        {
            "num": "13.3",
            "title": "Broken-Line Time-Series Graphs & Conversion Graphs",
            "Badge": "CRITERION A, C, D  \u2666  RELATIONSHIPS  \u2666  TRENDS & CONVERSION",
            "paragraphs": [
                "\u2022 **Line Graphs (`Time Series`):** plot time at equal intervals along the horizontal axis and join consecutive measurements with straight segments to reveal **trends**, **seasonal peaks**, and **steepest rate of change**.\n"
                "\u2022 **Conversion Graphs:** a straight line linking two units (`km \u2194 miles`, `\u00b0C \u2194 \u00b0F`, `EUR \u2194 XOF`) lets you read horizontally/vertically in **both directions**!",
            ],
        },
        {
            "num": "13.4",
            "title": "Mean (`\u03a3fx/\u03a3f`), Median, Mode, Range & Spotting Misleading Graphs",
            "Badge": "CRITERION A, C, D  \u2666  VALIDITY  \u2666  AVERAGES & HONESTY",
            "paragraphs": [
                "\u2022 **Mean:** `x\u0304 = (\u03a3x)/n` or **`(\u03a3 f \u00b7 x) / (\u03a3 f)`** from a frequency table (`so Total Sum = n \u00d7 mean` for reverse-mean problems!).\n"
                "\u2022 **Median:** sort in ascending order FIRST, then take position **`(n + 1)/2`** (`if n is even, average the middle pair`).\n"
                "\u2022 **Misleading Graph Traps:** (1) **truncated `y`-axis** starting at `95` instead of `0` (makes a `2%` rise look `300%` taller!); (2) **2D/3D icon scaling** (`doubling height AND width quadruples area!`); (3) **omitted sample size `N`**.",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Reading & Constructing a Fractional-Key Pictogram",
            "problem": "In a reforestation pictogram where `1 leaf symbol = 12 saplings`, Grade 6 planted `3 3/4` symbols and Grade 7 planted `54` saplings. Find Grade 6's saplings and how many symbols Grade 7 needs.",
            "steps": [
                ("Grade 6 (`3 \u00d7 12 + 3/4 \u00d7 12`)", "`36 + 9 = 45` saplings"),
                ("Grade 7 (`54 \u00f7 12`)", "`54 / 12 = 4 6/12 = 4 1/2` symbols (`4 full + 1 half leaf`)"),
            ],
            "answer": "Grade 6: `45` saplings; Grade 7: `4 1/2` symbols",
            "check": "`4 \u00d7 12 + 6 = 54` \u2713!",
        },
        {
            "title": "Pie-Chart Sector Angles & Reverse Sector Frequency",
            "problem": "Out of `90` students, `27` take the bus. Find the bus sector angle; and if `'Cycle'` has angle `72\u00b0`, find how many students cycle.",
            "steps": [
                ("Bus angle `(27 / 90) \u00d7 360\u00b0`", "`(3/10) \u00d7 360\u00b0 = 108\u00b0` (`4\u00b0 per student`)"),
                ("Cycle frequency `(72\u00b0 / 360\u00b0) \u00d7 90`", "`(1/5) \u00d7 90 = 18` students"),
            ],
            "answer": "Bus `= 108\u00b0`; Cycle `= 18` students",
            "check": "`18 \u00d7 4\u00b0 = 72\u00b0` \u2713.",
        },
        {
            "title": "Mean, Median, Mode & Range From an Ungrouped Frequency Table",
            "problem": "Books read last month: `0` (`2` students), `1` (`5`), `2` (`8`), `3` (`4`), `4` (`1`). Find `n`, mode, median, range, and mean.",
            "steps": [
                ("`\u03a3f = 2+5+8+4+1 = 20`", "Mode `= 2` (`f=8`); `10`th & `11`th fall in `2` (`cum 2, 7, 15`) `\u21d2` Median `= 2`; Range `= 4 - 0 = 4`"),
                ("`\u03a3fx = 0+5+16+12+4 = 37`", "`Mean = 37 / 20 = 1.85` books"),
            ],
            "answer": "`n = 20`, Mode `= 2`, Median `= 2`, Range `= 4`, Mean `= 1.85`",
            "check": "`1.85` lies sensibly near `2` \u2713!",
        },
        {
            "title": "Reverse-Mean Problem (Adding a Sixth Score)",
            "problem": "Five parcels have mean mass `4.2 kg`. Adding a sixth parcel raises the mean of all six to `4.7 kg`. Find the sixth parcel's mass.",
            "steps": [
                ("Old total vs new total", "`5 \u00d7 4.2 = 21.0 kg`; `6 \u00d7 4.7 = 28.2 kg`"),
                ("Subtract", "`28.2 - 21.0 = 7.2 kg`"),
            ],
            "answer": "`7.2 kg`",
            "check": "`(21.0 + 7.2) \u00f7 6 = 4.7 kg` \u2713!",
        },
        {
            "title": "Interpreting a Hourly Temperature Line Graph",
            "problem": "Clinic fridge sensor readings from `08:00` to `12:00` are `3.2\u00b0C, 3.6\u00b0C, 5.4\u00b0C, 4.1\u00b0C, 3.5\u00b0C`. Find the range, identify the `1`-hour interval of steepest warming, and check whether vaccine safety (`2\u00b0C\u20138\u00b0C`) was maintained.",
            "steps": [
                ("Range & steepest jump", "Range `= 5.4 - 3.2 = 2.2\u00b0C`; steepest rise is `+1.8\u00b0C/h` between `09:00` and `10:00`"),
                ("Safety check", "All readings lie strictly inside `[2\u00b0C, 8\u00b0C]` \u21d2 safe!"),
            ],
            "answer": "Range `2.2\u00b0C`; steepest warming `09:00\u201310:00` (`+1.8\u00b0C`); safe",
            "check": "Door opening around `09:30` likely caused the temporary spike \u2713.",
        },
        {
            "title": "Auditing a Misleading Truncated-Axis Bar Chart",
            "problem": "An advert plots Brand X (`98%` reliability) and Brand Y (`96%`) on a bar chart whose `y`-axis starts at `95%`, claiming *'Brand X is three times as reliable!'* Expose the mathematical flaw.",
            "steps": [
                ("Compare visible bar heights above `95%`", "`98 - 95 = 3` units vs `96 - 95 = 1` unit (`3 : 1` visual illusion!)"),
                ("True ratio from `0%` baseline", "`98 / 96 \u2248 1.021`—only `2.1%` higher (`2` percentage points)!"),
            ],
            "answer": "Truncated `95%` baseline exaggerates a `2` percentage-point difference into a `3\u00d7` bar-height illusion; start the `y`-axis at `0%`!",
            "check": "Visual bar area MUST be proportional to true magnitude \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Finding the Median WITHOUT Sorting the List First!", "work": "`9, 2, 14, 5, 7 \u2192` middle number is `14`!", "prompt": "Position `3` of an unsorted list is arbitrary!", "fix": "Sort first (`2, 5, 7, 9, 14`) `\u2192` median is **`7`**."},
        {"title": "Dividing `\u03a3fx` by Number of Table Rows `5` Instead of `\u03a3f = 20`!", "work": "`Mean = 37 \u00f7 5 = 7.4` books (when max was `4`!).", "prompt": "Can the average exceed the **maximum value `4`**?!", "fix": "Always divide `\u03a3fx` by total frequency **`\u03a3f`** (`37/20 = 1.85`)."},
        {"title": "Saying `'Mode = 8'` When `8` Is the Highest Frequency!", "work": "Value `2` occurred `8` times `\u2192` mode `= 8`.", "prompt": "Mode is the **data value `x`**, NOT how many times it occurred!", "fix": "Mode `= 2` books (which had highest frequency `f = 8`)."},
        {"title": "Writing Range as `'2 to 14'` Instead of a Single Number `12`!", "work": "Left `Range = 2 - 14` unsubtracted.", "prompt": "Range is a single measure of spread `max - min`!", "fix": "`Range = 14 - 2 = 12`."},
        {"title": "Averaging Two Means Without Weighting by Group Size!", "work": "Class A (`10` students, mean `80`) & Class B (`30` students, mean `60`) `\u2192` overall `70`.", "prompt": "Class B has `3\u00d7` as many students!", "fix": "Combined mean `= (10\u00d780 + 30\u00d760) / 40 = 2600 / 40 = 65`."},
        {"title": "Drawing a Line Graph Across Unordered Categories (`Walk, Bus, Car`)!", "work": "Joined categorical bars with trend lines.", "prompt": "What could halfway between `'Bus'` and `'Car'` possibly mean?!", "fix": "Use **bar/pie charts** for categories; reserve **line graphs** for continuous time/scales."},
        {"title": "Ignoring `0` Values When Counting `n` for the Mean!", "work": "Dropped two `0` scores and divided by `18` instead of `20`.", "prompt": "Scoring `0` is a real observation that lowers the mean!", "fix": "Include all `0`s in total count `n`."},
        {"title": "Doubling Both Width AND Height of a Pictogram Icon!", "work": "Made a `2\u00d7` taller and `2\u00d7` wider barrel to show `2\u00d7` oil.", "prompt": "The viewer's eye sees **`2 \u00d7 2 = 4\u00d7` area** (`and 8\u00d7 volume`)!", "fix": "Repeat equal-sized icons (`2` barrels vs `1` barrel) instead of scaling icon dimensions."},
    ],
    "challenge_spotlight": {
        "title": "Detective Puzzle: Reconstruct ALL Five Integers From Their Four Summary Stats!",
        "problem": "Five positive integers in ascending order `a \u2264 b \u2264 c \u2264 d \u2264 e` have **Mode `= 4`** (unique!), **Median `= 6`**, **Range `= 9`**, and **Mean `= 7`**. Find all five numbers!",
        "hint": "Median puts `c = 6`; unique mode `4 < 6` forces `a = b = 4`! Now use `Range = e - 4 = 9` and `Sum = 5 \u00d7 7 = 35`!",
        "solution_outline": "`a = 4, b = 4, c = 6`, `e = 4 + 9 = 13`, and `d = 35 - (4 + 4 + 6 + 13) = 8` `\u21d2` **`4, 4, 6, 8, 13`** (`unique mode 4, median 6, range 9, sum 35 \u2713`)!",
    },
    "applications_title": "Climate & Rainfall Dashboards, Vaccine Cold-Chain Logs, Fair Wage Reporting & Media Fact-Checking",
    "idu": ("Individuals & Societies (Geography & Media Literacy)", "Constructing honest climographs (monthly rainfall bars + temperature line) and fact-checking media graphics."),
    "service": "Auditing school walk/cycle-to-school survey data and designing honest infographics for safe bike-rack funding.",
    "rubrics": default_rubrics(13, "School Sustainable Transport Survey & Honest Infographic"),
    "summary": [
        "Pictograms require a clear unit key; pie-chart angle `\u03b8 = (f / N) \u00d7 360\u00b0`; line graphs display continuous time/conversion trends.",
        "Mean `= (\u03a3fx)/(\u03a3f)` (`Total = n \u00d7 mean`); Median = sorted middle `(n+1)/2` (outlier-resistant!); Mode = most frequent value; Range `= max - min`.",
        "Audit charts for truncated `y`-axes (`\u2260 0`), area-distorted icons, and missing sample sizes.",
    ],
    "glossary": [
        ("Pictogram", "Chart using repeated equal-sized symbols and a stated key to represent frequencies."),
        ("Discrete vs Continuous", "Counted whole/fixed-step values vs measured values on an unbroken scale."),
        ("Outlier", "Extreme observation far from the rest of the dataset that pulls the mean."),
        ("Time-series line graph", "Graph plotting measurements at ordered time intervals to show trends."),
    ],
    "reflections": [
        "Conceptual: Why is the **mode** the ONLY average that works for favourite school lunch or blood group?",
        "Debatable: Should news broadcasters be legally required to start every bar-chart axis at `0`?",
        "Look Ahead: Chapter 14 turns Chapter 12 sets and Chapter 13 relative frequencies into mathematical **Probability**!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
