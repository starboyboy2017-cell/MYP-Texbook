"""MYP 1 Chapter 11: Sets, Venn Diagrams and Data Representation."""
import diagrams as D
from chapter_builder import assemble_chapter, build_answers_table
from qgen_myp1 import build_chapter_qpack

SPEC = {
    "topic_short": "set notation, Venn diagrams, averages and data displays",
    "unit_test_min": 40,
    "meta": {
        "chapter_no": 11,
        "branch": "Statistics and Probability",
        "kicker": "Branch \u00b7 Statistics & Prob \u00b7 Reasoning With Data",
        "title": "Sets, Venn Diagrams and Data Representation",
        "title_lines": ["Sets, Venn Diagrams and", "Data Representation"],
        "lead": "Logical set language and honest statistical summaries turn messy observations into clear evidence about communities, health, and our shared planet.",
        "soi": "Logical set systems and valid visual representations enable communities to summarise relationships and expose misleading claims.",
        "key_concept": "Logic",
        "related": ["Representation", "Systems", "Validity"],
        "global_context": "Identities and relationships",
        "lens": "Community Surveys, Well-Being & Honest Data",
        "factual": "How do set symbols (`\u2208, \u2282, \u2229, \u222a, A'`), two-set Venn diagrams, averages, range, and statistical charts organise information?",
        "conceptual": "Why can the mean and median tell dramatically different stories about the exact same dataset when outliers are present?",
        "debatable": "Can a chart that plots `100%` accurate numbers still tell a visual lie?",
        "objectives": [
            "Use formal set notation (`{ }`, `\u2208`, `\u2209`, `\u2205`, `U`, `n(A)`, `\u2286`, `\u2282`, `A'`, `A \u2229 B`, `A \u222a B`) fluently.",
            "Construct two-set Venn diagrams and apply `n(A \u222a B) = n(A) + n(B) - n(A \u2229 B)` to survey problems.",
            "Classify categorical vs numerical (discrete/continuous) data and calculate mean, median, mode, and range (including from frequency tables) while assessing outlier impact.",
            "Construct and interpret bar charts, dot plots, pie charts (`360\u00b0` sectors), and line graphs, and critique misleading visualisations.",
        ],
        "opener_art": D.opener_ch11,
        "art_caption": "Two-set Venn classification alongside comparative bar and sector data displays.",
    },
    "before_you_start": {
        "prereq_ref": "MYP 1 Chapters 4, 6 & 9 (Venn Overlaps, Percentages & `360\u00b0` Angles)",
        "intro": "Recall prime Venn overlaps from Chapter 4, percentage fractions from Chapter 6, and `360\u00b0` around a point from Chapter 9.",
        "diag_fn": D.venn2,
        "diag_h": 58,
        "diag_caption": "Four mutually exclusive regions partition universal set U across two events/sets A and B.",
    },
    "explore": {
        "title": "Why `18 + 14` Students Can Fit Inside a `25`-Student Classroom!",
        "scenario": "In a `25`-student homeroom, `18` speak French (`F`), `14` speak Spanish (`S`), and `3` speak neither. Adding `18 + 14 + 3 = 35` exceeds `25` by `10`!",
        "diag_fn": D.venn2,
        "diag_h": 62,
        "diag_kwargs": {"label_a": "French (18)", "label_b": "Spanish (14)", "only_a": "8", "both": "10", "only_b": "4", "outside": "3", "u_label": "U (25)"},
        "diag_caption": "Filling the intersection n(F \u2229 S) = 10 FIRST resolves the double-counting immediately: 8 + 10 + 4 + 3 = 25.",
        "steps": [
            "How many students speak **at least one** of French or Spanish (`n(F \u222a S) = 25 - 3`)?",
            "Why did `18 + 14 = 32` exceed `n(F \u222a S) = 22` by exactly `10`?",
            "Fill the central overlap `10` first, then subtract `10` to find **French only** (`18 - 10 = 8`) and **Spanish only** (`14 - 10 = 4`).",
            "Write a general formula expressing `n(A \u222a B)` in terms of `n(A)`, `n(B)`, and `n(A \u2229 B)`.",
        ],
        "discovery": "Adding `n(A) + n(B)` counts every element in `A \u2229 B` **twice**; subtracting the overlap once yields the **Principle of Inclusion\u2013Exclusion**: **`n(A \u222a B) = n(A) + n(B) - n(A \u2229 B)`**.",
    },
    "sections": [
        {
            "num": "11.1",
            "title": "Set Notation, Subsets, Complements, Intersection & Union",
            "crit": "A, C",
            "rel": ["Systems", "Representation"],
            "paragraphs": [
                "A **set** is a well-defined collection of distinct objects (**elements**), where order and repetition inside `{ }` do not matter (`{2, 4, 6} = {6, 2, 4}`). Its **cardinality** `n(A)` counts its distinct elements; the **empty set** `\u2205` (or `{ }`) has `n(\u2205) = 0`.",
                "Relative to a **universal set `U`**: `A'` (**complement**) holds elements in `U` *not* in `A`; `A \u2229 B` (**intersection**, logical **AND**) holds elements in *both*; `A \u222a B` (**union**, logical **OR**—inclusive!) holds elements in `A` or `B` or both; and `A \u2286 B` (**subset**) means every element of `A` belongs to `B`.",
            ],
            "did_you_know": ("John Venn (1880) & Stained-Glass Logic at Cambridge", "British logician **John Venn** introduced overlapping circle diagrams in `1880` to visualise George Boole's symbolic logic—now commemorated in a famous stained-glass window at Gonville and Caius College, Cambridge!"),
            "worked_examples": [
                {
                    "title": "Listing Set Operations & Cardinalities",
                    "problem": "Given `U = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}`, `A = {primes in U}`, and `B = {odd numbers in U}`, list `A`, `A \u2229 B`, `A \u222a B`, and `(A \u222a B)'`, and state `n(A \u2229 B)`.",
                    "steps": [
                        ("List A and B", "A = {2, 3, 5, 7},   B = {1, 3, 5, 7, 9}", "Recall 1 is not prime, 2 is prime"),
                        ("Intersection & union", "A \u2229 B = {3, 5, 7};   A \u222a B = {1, 2, 3, 5, 7, 9}", "n(A \u2229 B) = 3"),
                        ("Complement in U", "(A \u222a B)' = {4, 6, 8, 10}", "Remaining even composites in U"),
                    ],
                    "answer": "`A \u2229 B = {3, 5, 7}` (`n = 3`), `A \u222a B = {1, 2, 3, 5, 7, 9}`, `(A \u222a B)' = {4, 6, 8, 10}`",
                },
            ],
        },
        {
            "num": "11.2",
            "title": "Two-Set Venn Diagrams & Inclusion\u2013Exclusion",
            "crit": "A, C, D",
            "rel": ["Logic", "Systems"],
            "paragraphs": [
                "Always populate a Venn diagram **from the inside out**: place `n(A \u2229 B)` in the lens first, subtract it from `n(A)` and `n(B)` to obtain the *'A only'* and *'B only'* crescents, and check that all four regions sum to `n(U)`!",
            ],
            "worked_examples": [
                {
                    "title": "Solving an Unknown Overlap `x` in a Survey Venn Diagram",
                    "problem": "Of `60` MYP 1 students, `38` take Drama (`D`), `29` take Art (`A`), and `7` take neither. Let `x = n(D \u2229 A)`. Express the regions in terms of `x` and find how many take **Drama only**.",
                    "steps": [
                        ("Write four disjoint regions", "D-only = 38 - x,  Both = x,  A-only = 29 - x,  Neither = 7", "Inside-out setup"),
                        ("Sum to n(U) = 60", "(38 - x) + x + (29 - x) + 7 = 60 \u21d2 74 - x = 60 \u21d2 x = 14", "Algebraic Venn equation"),
                        ("Find Drama only", "38 - 14 = 24 students", "Check: 24 + 14 + 15 + 7 = 60 \u2713"),
                    ],
                    "answer": "`n(D \u2229 A) = 14`; **Drama only** `= 24`",
                },
            ],
        },
        {
            "num": "11.3",
            "title": "Data Types, Measures of Centre, Range & Outliers",
            "crit": "A, C, D",
            "rel": ["Validity", "Quantity"],
            "paragraphs": [
                "Statistical variables divide into **categorical/qualitative** (e.g., blood group, transport mode) and **numerical/quantitative**, which further splits into **discrete** (counted: siblings, goals) and **continuous** (measured on an unbroken scale: height, time).",
                "Three averages summarise **centre** while **range** (`max - min`) summarises **spread**:\n\u2022 **Mean** `x\u0304 = (\u03a3x)/n` (or `(\u03a3fx)/(\u03a3f)` from a frequency table): uses every value, but is pulled strongly toward **outliers**.\n\u2022 **Median**: middle value at position `(n+1)/2` **after sorting** (`average of middle pair` when `n` is even); **resistant** to extreme outliers!\n\u2022 **Mode**: value(s) occurring with highest frequency (the *only* average valid for non-numeric categorical data!).",
            ],
            "worked_examples": [
                {
                    "title": "Mean, Median, Mode & Range From an Ungrouped Frequency Table",
                    "problem": "Students recorded books read last month: `0` books (`2` students), `1` (`5`), `2` (`8`), `3` (`4`), `4` (`1`). Find the total students, mode, median, range, and mean.",
                    "steps": [
                        ("Sum frequencies \u03a3f", "n = 2 + 5 + 8 + 4 + 1 = 20 students", "Even n \u2192 average 10th & 11th"),
                        ("Mode, median & range", "Mode = 2 (highest f=8); cumulative counts 2, 7, 15 place 10th & 11th in '2' \u21d2 Median = 2; Range = 4 - 0 = 4", "Sorted position check"),
                        ("Sum \u03a3fx for mean", "\u03a3fx = 0(2)+1(5)+2(8)+3(4)+4(1) = 0+5+16+12+4 = 37 \u21d2 Mean = 37/20 = 1.85", "Never divide by 5 rows!"),
                    ],
                    "answer": "`n = 20`, Mode `= 2`, Median `= 2`, Range `= 4`, Mean `= 1.85` books",
                },
                {
                    "title": "Reverse-Mean Problem",
                    "problem": "Five parcels have a mean mass of `4.2 kg`. When a sixth parcel is added, the mean of all six becomes `4.7 kg`. Find the mass of the sixth parcel.",
                    "steps": [
                        ("Total mass of 5 parcels", "5 \u00d7 4.2 = 21.0 kg", "Total = n \u00d7 mean"),
                        ("Total mass of 6 parcels", "6 \u00d7 4.7 = 28.2 kg", "New total"),
                        ("Subtract", "28.2 - 21.0 = 7.2 kg", "Exact mass of 6th parcel"),
                    ],
                    "answer": "`7.2 kg`",
                },
            ],
        },
        {
            "num": "11.4",
            "title": "Statistical Charts (`Bar, Dot, Pie, Line`) & Spotting Misleading Graphs",
            "crit": "C, D",
            "rel": ["Representation", "Validity"],
            "paragraphs": [
                "Match every display to its data type: **bar charts** (with uniform bar widths and gaps!) and **pie charts** (`angle = (f / N) \u00d7 360\u00b0`) display categorical or discrete shares; **dot plots** display small discrete distributions; and **line graphs** track trends over continuous **time**.",
                "Always audit graphs critically for three classic distortions: (1) a **truncated vertical axis** not starting at `0`, exaggerating small differences; (2) **2D/3D pictograms** scaling both width and height (`2\u00d7` height gives `4\u00d7` area!); and (3) **unequal time intervals** along the horizontal axis.",
            ],
            "worked_examples": [
                {
                    "title": "Constructing Pie-Chart Sector Angles",
                    "problem": "In a transport survey of `90` students, `35` walk, `27` take the bus, `18` cycle, and `10` travel by car. Calculate the four central angles and verify they sum to `360\u00b0`.",
                    "steps": [
                        ("Find degrees per student", "360\u00b0 \u00f7 90 = 4\u00b0 per student", "Unitary multiplier"),
                        ("Multiply each frequency by 4\u00b0", "Walk = 140\u00b0,  Bus = 108\u00b0,  Cycle = 72\u00b0,  Car = 40\u00b0", "Check: 140+108+72+40 = 360\u00b0 \u2713"),
                    ],
                    "answer": "`140\u00b0, 108\u00b0, 72\u00b0, 40\u00b0`",
                    "diag_fn": D.pie_chart,
                    "diag_h": 60,
                    "diag_kwargs": {"slices": (("Walk", 140), ("Bus", 108), ("Cycle", 72), ("Car", 40))},
                },
                {
                    "title": "Evaluating Mean vs Median With an Extreme Outlier",
                    "problem": "Seven café workers earn `$15, $16, $16, $17, $18, $18` per hour and the owner earns `$112` per hour. Compare the mean and median hourly pay and state which is fairer to quote in a job advert.",
                    "steps": [
                        ("Calculate mean", "(15+16+16+17+18+18+112) \u00f7 7 = 212 \u00f7 7 \u2248 $30.29/h", "Exceeds ALL 6 workers' pay!"),
                        ("Identify median (4th sorted)", "Median = $17.00/h", "Unaffected by $112 outlier"),
                    ],
                    "answer": "Mean `$30.29` vs Median `$17.00`; **Median `$17.00`** represents typical staff pay honestly.",
                },
            ],
        },
    ],
    "challenge_spotlight": (
        "De Morgan's Set Laws: `(A \u222a B)' = A' \u2229 B'` and `(A \u2229 B)' = A' \u222a B'`",
        "Shade the region outside `A \u222a B`: an element is in *neither* `A` nor `B`, meaning it is in `A'` **AND** in `B'` (`A' \u2229 B'`)! Augustus De Morgan's dualities govern every database query and digital logic gate.",
    ),
    "mispractice": [
        {"title": "Forgetting to Sort Data Before Picking the Middle Value for Median", "work": ["Find median of 12, 4, 19, 7, 15:", "Middle (3rd) number listed is 19."], "fix": "Line 2 error: **sort ascending first** (`4, 7, 12, 15, 19`) \u2192 middle value is `12`!"},
        {"title": "Forgetting to Subtract Overlap When Filling 'A Only' in a Venn Diagram", "work": ["n(A) = 20, n(B) = 15, n(A \u2229 B) = 6:", "Writes 20 in left crescent and 6 in overlap (\u21d2 A has 26!)."], "fix": "Line 2 error: left crescent is `A` **only** `= 20 - 6 = 14` (and `B` only `= 15 - 6 = 9`)."},
        {"title": "Dividing `\u03a3fx` by Number of Table Rows Instead of `\u03a3f`", "work": ["5 score rows with \u03a3f = 25 and \u03a3fx = 60:", "Mean = 60 \u00f7 5 = 12."], "fix": "Line 2 error: divide total score `60` by total students `\u03a3f = 25` \u2192 `60 \u00f7 25 = 2.4`."},
        {"title": "Writing `{0}` or `0` for the Empty Set `\u2205`", "work": ["Even multiples of 3 that are odd:", "Set = {0}, so n = 0."], "fix": "Line 2 error: `{0}` contains one element (`0`, so `n({0}) = 1`!). Write `\u2205` or `{ }`."},
        {"title": "Ignoring Zero Values When Computing the Mean", "work": ["Scores 0, 4, 5, 7:", "0 adds nothing, so 16 \u00f7 3 = 5.33."], "fix": "Line 2 error: `0` is a genuine observation (`n = 4`), so mean `= 16 \u00f7 4 = 4`."},
        {"title": "Multiplying Frequency by `100` Instead of `360\u00b0` for Pie Charts", "work": ["15 out of 60 students:", "Angle = (15/60) \u00d7 100 = 25\u00b0."], "fix": "Line 2 error: a full circle has `360\u00b0` (`25%` of `360\u00b0 = 90\u00b0`, not `25\u00b0`!)."},
        {"title": "Writing Range as `'4 to 19'` Instead of a Single Number `15`", "work": ["Range of {4, 8, 11, 19}:", "Range is 4\u201319."], "fix": "Line 2 error: in statistics, `Range = max - min = 19 - 4 = 15` (a single number)."},
        {"title": "Confusing `A \u2229 B` (AND) with `A \u222a B` (OR)", "work": ["Students in Music OR Drama:", "Takes overlap A \u2229 B only."], "fix": "Line 2 error: mathematical **OR** is inclusive union **`A \u222a B`** (Music only + Both + Drama only)."},
    ],
    "applications": {
        "title": "Public-Health Epidemiology, Climate Dashboards & Honest Journalism",
        "intro": "Epidemiologists classify symptoms and test results using Venn intersections, climate scientists compare multi-decade temperature means and medians, and data journalists verify baseline-zero axes before publishing.",
        "diag_fn": D.bar_chart,
        "diag_h": 62,
        "diag_kwargs": {"cats": ("Solar", "Wind", "Hydro", "Bio"), "vals": (14, 11, 9, 6), "y_max": 16, "y_step": 4},
        "diag_caption": "Honest zero-baseline bar chart preserving exact visual proportionality across categories.",
        "subject_links": [
            "**Sciences:** Taxonomic classification sets (`Mammals \u2282 Vertebrates`) and experimental repeat-trial means.",
            "**Individuals & Societies:** Income distribution skewness (median vs mean household income).",
            "**Language & Literature:** Critiquing rhetorical manipulation via truncated graphs in media texts.",
        ],
    },
    "atl_service": {
        "atl_category": "Information & Media Literacy Skills",
        "atl_title": "The Three-Point Honest-Graph Checklist",
        "atl_text": "Before trusting or publishing any statistical chart, check: (1) Does a bar-chart magnitude axis start at **`0`**? (2) Are sample size **`n`** and units stated clearly? (3) Could an outlier be distorting the quoted mean relative to the median?",
        "service_title": "Student Well-Being, Sleep & Active-Commute Anonymous Survey",
        "service_text": "Design an ethical, anonymous MYP survey on sleep hours and active travel to school, summarise findings honestly using Venn diagrams, dot plots, and pie charts, and share actionable recommendations with student leadership.",
    },
    "close": {
        "summary": [
            "Key set symbols: `\u2208` (element of), `\u2205` (empty set), `n(A)` (cardinality), `\u2286` (subset), `A'` (complement), `A \u2229 B` (intersection), `A \u222a B` (union).",
            "**Inclusion\u2013Exclusion:** `n(A \u222a B) = n(A) + n(B) - n(A \u2229 B)`; fill `A \u2229 B` first.",
            "Mean `= (\u03a3fx)/(\u03a3f)`; Median = sorted middle value (robust to outliers); Mode = most frequent; Range `= max - min`.",
            "Pie sector angle `= (f / N) \u00d7 360\u00b0`; bar charts require a `0` baseline to preserve visual proportion.",
        ],
        "glossary": [
            ["Universal set (`U`)", "The set of all elements under consideration in a given problem."],
            ["Intersection (`A \u2229 B`)", "The set of elements belonging to **both** `A` and `B`."],
            ["Union (`A \u222a B`)", "The set of elements belonging to `A`, or `B`, or both."],
            ["Complement (`A'`)", "The set of elements in `U` that do **not** belong to `A`."],
            ["Discrete vs Continuous", "Counted values vs measured values on an unbroken scale."],
            ["Mean / Median / Mode", "Arithmetic average / sorted middle value / most frequent value."],
            ["Range", "`Maximum - Minimum`, measuring overall data spread."],
            ["Outlier", "An extreme observation lying far from the main cluster of data."],
        ],
        "reflections": [
            "**Factual:** Why is `n(\u2205) = 0` while `n({0}) = 1`?",
            "**Conceptual:** Why does reporting *both* a measure of centre (median/mean) and a measure of spread (range) tell a far completer story than either one alone?",
            "**Debatable:** Should newspapers be legally required to start bar-chart axes at zero, or are zoomed-in line graphs justified for tiny daily currency shifts?",
        ],
        "next_note": "In **Chapter 12 (*Chance and Introductory Probability*)**, we divide set cardinalities `n(A)/n(S)` to quantify uncertainty and connect experimental relative frequency to theoretical probability.",
    },
}

_QPACK = build_chapter_qpack(11)
ANSWERS = build_answers_table(SPEC, _QPACK)
GLOSSARY = SPEC["close"]["glossary"]


def build(bk):
    assemble_chapter(bk, SPEC, _QPACK)
