"""MYP 1 Chapter 1: Number Systems, Place Value and Estimation."""
import diagrams as D
from chapter_builder import assemble_chapter, build_answers_table
from qgen_myp1 import build_chapter_qpack

SPEC = {
    "topic_short": "place value, rounding and estimation",
    "unit_test_min": 40,
    "meta": {
        "chapter_no": 1,
        "branch": "Number",
        "kicker": "Branch \u00b7 Number \u00b7 Positional Structure",
        "title": "Number Systems, Place Value, Scales and Time",
        "title_lines": ["Number Systems, Place Value,", "Scales and Time"],
        "lead": "How ten simple Hindu\u2013Arabic digits, the placeholder zero, metric scaling, and sensible rounding empower humanity to measure galaxies, molecules, and global timetables.",
        "soi": "Positional form and clear representations of quantity allow people to measure scale, duration, and sensible approximations across everyday life.",
        "key_concept": "Form",
        "related": ["Quantity", "Representation", "Approximation"],
        "global_context": "Orientation in space and time",
        "lens": "scale, duration, frequency and variability",
        "concept_link": "Notice how positional **form** and place-value **representation** let just ten digits express any **quantity** before **approximation** rounds to sensible precision.",
        "gc_link": "Exploring **Orientation in space and time** (*scale, duration, frequency and variability*), these problems use metric scales and 24-hour timetables to coordinate real journeys.",
        "factual": "How do base-ten place-value columns, metric units, and 24-hour clocks represent very large and very small quantities?",
        "conceptual": "Why does giving zero its own positional form turn simple digits into a universal representation of scale and duration?",
        "debatable": "When is a well-chosen approximation more honest and useful than reporting every exact digit of a measurement?",
        "objectives": [
            "Read, write, compare, and expand large whole numbers and decimals using powers of `10`.",
            "Contrast positional base-10 notation with historical Babylonian (base-60), Mayan (base-20), and Roman systems.",
            "Round whole numbers and decimals to specified decimal places (`d.p.`) and `1` significant figure (`s.f.`) to estimate results.",
            "Convert fluently across metric length, mass, and capacity units and solve 24-hour timetable problems.",
        ],
        "opener_art": D.opener_ch01,
        "art_caption": "Hindu\u2013Arabic base-10 positional place-value chart alongside calibrated decimal scales and rounding bounds.",
    },
    "before_you_start": {
        "prereq_ref": "Primary Years (PYP) Place Value & Four Operations",
        "intro": "Before extending positional notation to millions, thousandths, metric conversions, and error intervals, check your fluency with four-digit place value, mental multiplication by `10` and `100`, and clock arithmetic.",
        "diag_fn": D.place_value_chart,
        "diag_h": 62,
        "diag_caption": "Each column of a base-10 place-value chart holds a single digit (0\u20139); ten units in any column regroup into 1 unit in the next column left.",
    },
    "explore": {
        "title": "Why Ten Digits Can Name Every Quantity in the Universe",
        "scenario": "Imagine running a regional grain cooperative using only tally marks (`|`) or Roman numerals (`MCCXLV`). Now compare recording the same harvest in a 4-column positional place-value chart using digits `0\u20139`.",
        "diag_fn": D.place_value_chart,
        "diag_h": 68,
        "diag_kwargs": {"digits": (4, 0, 7, 2), "title": "HARVEST REGISTER: 4,072 KG"},
        "diag_caption": "Without a zero placeholder in the hundreds column, 4,072 would collapse into 472.",
        "steps": [
            "Write the value shown in the positional place-value chart (`4, 0, 7, 2`) and explain what happens to its magnitude if the empty hundreds column (`0`) is accidentally omitted.",
            "Shift every digit one column to the left (placing `0` in the ones column). By what factor has the number multiplied?",
            "Add `3` tens to the tens column (`7 + 3 = 10` tens). Describe how regrouping restores valid single-digit columns.",
            "Extend the pattern to the **right** of the ones column: what fractional power-of-ten values should the next two columns represent?",
        ],
        "discovery": "In a **positional base-10 system**, a digit's value equals `digit \u00d7 10^k`, where `k` is its column index (`\u2026, 10^2, 10^1, 10^0, 10^{-1}, 10^{-2}, \u2026`). Zero (`0`) holds empty columns open so every other digit keeps its true place value.",
    },
    "sections": [
        {
            "num": "1.1",
            "title": "Positional Number Systems & Whole-Number Place Value",
            "crit": "A, C",
            "rel": ["Form", "Representation"],
            "paragraphs": [
                "Early civilisations invented remarkable numeral systems. **Egyptian hieroglyphs** and **Roman numerals** (`I, V, X, L, C, D, M`) are largely *additive*: symbols carry fixed values regardless of position, making multiplication slow. By contrast, **Babylonian scribes** (~1900 BCE) used positional **base-60** (still visible in `60` seconds per minute and `360\u00b0` in a circle), **Mayan astronomers** used **base-20** with a shell glyph for zero, and **Indian mathematicians** perfected the ten-symbol **base-10 positional system** (`0\u20139`) transmitted globally via **Al-Khwarizmi** and **Al-Kindi**.",
                "In base-10, each step left multiplies place value by `10`, and each step right divides by `10`. Every integer can therefore be written uniquely in **expanded power-of-ten form**, such as `508,340 = 5\u00d710^5 + 0\u00d710^4 + 8\u00d710^3 + 3\u00d710^2 + 4\u00d710^1 + 0\u00d710^0`.",
            ],
            "definition": ("Positional Place Value", "In base `10`, the digit `d` standing `k` columns to the left of the ones column represents `d \u00d7 10^k` (with `10^0 = 1`)."),
            "did_you_know": ("Brahmagupta & the Rules of Zero (628 CE)", "In his *Brahmasphutasiddhanta*, Indian astronomer **Brahmagupta** treated `0` not merely as an empty space-holder, but as a true number with algebraic arithmetic laws."),
            "worked_examples": [
                {
                    "title": "Expanded Form & Historical Base-60 Conversion",
                    "problem": "(a) Write `3,048` in expanded power-of-ten form.  (b) Convert Babylonian `[4 ; 27]` (`4` sixties and `27` ones) into base-10.",
                    "steps": [
                        ("Identify base-10 columns", "3 thousands + 0 hundreds + 4 tens + 8 ones", "Read left to right"),
                        ("Write powers of 10", "3\u00d710^3 + 0\u00d710^2 + 4\u00d710^1 + 8\u00d710^0", "Since 10^0 = 1"),
                        ("Evaluate base-60 pair", "4 \u00d7 60^1 + 27 \u00d7 60^0 = 240 + 27 = 267", "Positional base-60 rule"),
                    ],
                    "answer": "(a) `3\u00d710^3 + 4\u00d710^1 + 8\u00d710^0`;  (b) `267`",
                    "check": "`3,000 + 40 + 8 = 3,048` and `267 \u00f7 60 = 4` remainder `27`.",
                    "diag_fn": D.place_value_chart,
                    "diag_h": 60,
                    "diag_kwargs": {"digits": (3, 0, 4, 8), "title": "3,048 IN BASE-10"},
                },
            ],
        },
        {
            "num": "1.2",
            "title": "Decimal Place Value, Ordering & Number Scales",
            "crit": "A, C",
            "rel": ["Quantity", "Equivalence"],
            "paragraphs": [
                "Extending the place-value symmetry to the right of the decimal point produces **tenths** (`1/10 = 0.1`), **hundredths** (`1/100 = 0.01`), and **thousandths** (`1/1000 = 0.001`). Appending trailing zeros after the last decimal digit does not alter value (`4.7 = 4.70 = 4.700`) because zero thousandths are added, yet it allows instant column-by-column comparison.",
                "To order decimals accurately, align the decimal points vertically, pad with trailing zeros to equal length, and compare digits from left (largest place value) to right.",
            ],
            "key_idea": ("Comparing Decimals Without Misconceptions", [
                "**Never** judge decimal size by digit length: `0.6 > 0.489` because `6` tenths (`600` thousandths) exceeds `4` tenths (`489` thousandths).",
                "Between any two distinct decimals (such as `3.4` and `3.5`) lie infinitely many further decimals (`3.41, 3.45, 3.475, \u2026`), a property called **density**.",
            ]),
            "worked_examples": [
                {
                    "title": "Ordering Decimals & Finding Midpoints on a Scale",
                    "problem": "Arrange `5.2`, `5.09`, `5.185`, `5.19` in ascending order and find the exact midpoint between the smallest and largest values.",
                    "steps": [
                        ("Equalise to 3 d.p.", "5.200,  5.090,  5.185,  5.190", "Pad with trailing zeros"),
                        ("Order thousandths", "5.090 < 5.185 < 5.190 < 5.200", "90 < 185 < 190 < 200"),
                        ("Compute midpoint", "(5.09 + 5.20) \u00f7 2 = 10.29 \u00f7 2 = 5.145", "Average of extremes"),
                    ],
                    "answer": "`5.09 < 5.185 < 5.19 < 5.2`; midpoint `= 5.145`",
                },
            ],
        },
        {
            "num": "1.3",
            "title": "Rounding, Significant Figures & Estimation",
            "crit": "A, D",
            "rel": ["Approximation", "Validity"],
            "paragraphs": [
                "Measurements from rulers, balances, and stopwatches are never infinitely exact. **Rounding** communicates a sensible level of precision and lets us mentally **estimate** answers before trusting a calculator.",
                "To round to a chosen place (or to **1 significant figure**, the leftmost non-zero digit), inspect ONLY the single **deciding digit** immediately to its right: if that digit is `0, 1, 2, 3, 4`, keep the target digit unchanged; if it is `5, 6, 7, 8, 9`, increase the target digit by `1`.",
            ],
            "why_it_works": (
                "Halfway Boundaries & Error Intervals",
                "Every measurement `x` that rounds to `14.5 cm` (to `1 d.p.`) lies at least halfway from `14.4` (`14.45`) and strictly below halfway to `14.6` (`14.55`), giving the half-open error interval `14.45 \u2264 x < 14.55`.",
                D.bounds_interval,
                "All values in [14.45, 14.55) round to 14.5 cm at 1 decimal place.",
                {"center": "14.5", "lo": "14.45", "hi": "14.55", "unit": "cm"},
            ),
            "worked_examples": [
                {
                    "title": "Rounding to Decimal Places",
                    "problem": "Round `38.6952` to:  (a) `1` decimal place;  (b) `2` decimal places.",
                    "steps": [
                        ("For 1 d.p., check 2nd d.p.", "38.6|952 \u2192 deciding digit is 9 \u2265 5 \u2192 38.7", "Tenths 6 increases to 7"),
                        ("For 2 d.p., check 3rd d.p.", "38.69|52 \u2192 deciding digit is 5 \u2265 5 \u2192 38.70", "Keep trailing 0 to show 2 d.p.!"),
                    ],
                    "answer": "(a) `38.7`;  (b) `38.70`",
                },
                {
                    "title": "One-Significant-Figure Estimation",
                    "problem": "Estimate `(412 \u00d7 28.7) \u00f7 19.4` by rounding every number to `1` significant figure.",
                    "steps": [
                        ("Round each to 1 s.f.", "412 \u2248 400,   28.7 \u2248 30,   19.4 \u2248 20", "Keep leftmost non-zero digit"),
                        ("Compute mentally", "(400 \u00d7 30) \u00f7 20 = 12,000 \u00f7 20 = 600", "Exact value \u2248 609.5, within 1.6%!"),
                    ],
                    "answer": "`600`",
                },
            ],
        },
        {
            "num": "1.4",
            "title": "Metric Unit Conversions & 24-Hour Time Calculations",
            "crit": "A, D",
            "rel": ["Quantity", "Systems"],
            "paragraphs": [
                "The **International System of Units (SI)** mirrors base-10 place value: **kilo-** (`\u00d7 1,000`), **centi-** (`\u00f7 100`), and **milli-** (`\u00f7 1,000`). Converting between metric units merely shifts the decimal point by powers of `10`.",
                "By contrast, **time** inherits Babylonian base-60 (`1 hour = 60 minutes`, `1 minute = 60 seconds`) and `24` hours per day (`00:00` to `23:59`). Never add or subtract times as base-10 decimals (`1 h 30 min = 1.5 h`, **not** `1.3 h`!).",
            ],
            "table": {
                "head": ["Quantity", "Large Unit \u2192 Base Unit", "Base Unit \u2192 Sub-Unit", "Key Equivalence"],
                "rows": [
                    ["Length", "`1 km = 1,000 m`", "`1 m = 100 cm = 1,000 mm`", "`1 cm = 10 mm`"],
                    ["Mass", "`1 tonne (t) = 1,000 kg`", "`1 kg = 1,000 g`", "`1 g = 1,000 mg`"],
                    ["Capacity", "`1 m^3 = 1,000 L`", "`1 L = 1,000 mL`", "`1 mL = 1 cm^3`"],
                ],
                "caption": "Core SI metric equivalences used across MYP Mathematics and Sciences.",
            },
            "worked_examples": [
                {
                    "title": "Multi-Step Metric Mass & Length Conversion",
                    "problem": "Express `3.45 km` in metres and centimetres, and find how many `250 g` seed packets can be filled from `6.5 kg` of seed.",
                    "steps": [
                        ("Convert 3.45 km", "3.45 \u00d7 1,000 = 3,450 m = 345,000 cm", "Shift decimal 3 then 2 places right"),
                        ("Unify mass units", "6.5 kg = 6,500 g \u21d2 6,500 \u00f7 250 = 26 packets", "Convert to grams before dividing"),
                    ],
                    "answer": "`3,450 m` (`345,000 cm`); `26` packets",
                },
                {
                    "title": "Elapsed Time Across Noon/Midnight on a 24-Hour Timetable",
                    "problem": "A regional ferry departs Cotonou Pier at `09:45` and arrives at `13:20`. Find the journey duration, and find when a `2 h 50 min` return crossing departing at `14:35` arrives.",
                    "steps": [
                        ("Bridge to whole hours", "09:45 \u2192 10:00 (15 min) \u2192 13:00 (3 h) \u2192 13:20 (20 min)", "Total = 3 h 35 min"),
                        ("Add return duration", "14:35 + 2 h = 16:35;  16:35 + 50 min = 17:25", "Regroup 85 min = 1 h 25 min"),
                    ],
                    "answer": "Duration `3 h 35 min`; return arrival `17:25`",
                },
            ],
        },
        {
            "num": "1.5",
            "title": "Reading Calibrated Scales, Dials & Multi-Zone Timetables",
            "crit": "A, C, D",
            "rel": ["Quantity", "Representation"],
            "paragraphs": [
                "Laboratory cylinders, speedometers, and kitchen balances rarely label every single tick mark! Always find the **value of one subdivision** first: `step = (difference between adjacent numbered marks) \u00f7 (number of equal spaces between them)` (`e.g. 5 spaces between 20 mL and 30 mL \u21d2 10 \u00f7 5 = 2 mL per tick`, NEVER `1 mL`!).",
                "For **12-hour vs 24-hour clocks**: `12:00 am` (midnight) is **`00:00`**, `12:00 pm` (noon) stays **`12:00`**, and afternoon times `1:00 pm\u201311:59 pm` add `+12` hours (`13:00\u201323:59`).",
            ],
            "worked_examples": [
                {
                    "title": "Subdivided Measuring Scale & Overnight Flight Timetable",
                    "problem": "(a) A measuring jug has `4` equal divisions between `200 mL` and `300 mL`; the liquid reaches the `3`rd tick above `200 mL`. State the volume.  (b) A flight leaves Nairobi at `22:40` and lands `4 h 35 min` later (same time zone). Find the arrival time in `24`-hour and `12`-hour notation.",
                    "steps": [
                        ("Part (a) subdivision size", "(300 - 200) \u00f7 4 = 25 mL per tick \u21d2 200 + 3(25) = 275 mL", "Count spaces (4), not inner ticks (3)!"),
                        ("Part (b) bridge across midnight 24:00 = 00:00", "22:40 \u2192 00:00 takes 1 h 20 min; remaining 3 h 15 min lands at 03:15 (`3:15 am`)", "Next morning"),
                    ],
                    "answer": "(a) `275 mL`;  (b) `03:15` (`3:15 am` next day)",
                },
            ],
        },
    ],
    "challenge_spotlight": (
        "When Rounding Direction Depends on Real-World Safety",
        "Nearest-integer rounding is not always valid in engineering! Maximum safe bridge load (`14.8` tonnes \u2192 `14` tonnes) must round **down** (*floor*), whereas emergency lifeboats (`4.2` boats \u2192 `5` boats) must round **up** (*ceiling*).",
    ),
    "mispractice": [
        {"title": "Longer-Is-Larger Decimal Trap", "work": ["Compare 0.45 and 0.8:", "Since 45 > 8, I conclude 0.45 > 0.8."], "fix": "Line 2 error: compare equal place-value columns (`0.45` vs `0.80`), so `0.45 < 0.8`."},
        {"title": "Double-Rounding Chain Error", "work": ["Round 6.448 to 1 d.p.:", "6.448 \u2192 6.45 (to 2 d.p.) \u2192 6.5 (to 1 d.p.)."], "fix": "Line 2 error: never chain-round! Look only at the hundredths digit `4 < 5` \u2192 `6.4`."},
        {"title": "Dropping Placeholder Zeros When Rounding Whole Numbers", "work": ["Round 4,820 to 1 significant figure:", "Leading digit 4, next digit 8 \u2265 5, so answer = 5."], "fix": "Line 2 error: placeholder zeros keep `5` in the thousands column \u2192 `5,000`, not `5`."},
        {"title": "Omitting Required Trailing Zero in Decimal Rounding", "work": ["Round 12.96 to 1 decimal place:", "9 tenths rounds up to 10 tenths, so answer = 13."], "fix": "Line 2 error: write `13.0` (with `.0`) to communicate `1` d.p. accuracy."},
        {"title": "Treating Hours & Minutes as Base-10 Decimals", "work": ["Find time from 08:50 to 10:20:", "10.20 - 8.50 = 1.70 = 1 hour 70 minutes."], "fix": "Line 2 error: `1` hour has `60` minutes, not `100`! Bridge `08:50 \u2192 09:00` (`10` min) + `1 h 20 min` = `1 h 30 min`."},
        {"title": "Multiplying Instead of Dividing in Metric Conversion", "work": ["Convert 450 m into km:", "Since kilo = 1,000, 450 \u00d7 1,000 = 450,000 km."], "fix": "Line 2 error: kilometres are larger units, so divide by `1,000`: `450 \u00f7 1,000 = 0.45 km`."},
        {"title": "Ignoring Zero Column in Expanded Form", "work": ["Write 7\u00d710^3 + 5\u00d710^1 + 9\u00d710^0 as a standard numeral:", "759."], "fix": "Line 2 error: `0 \u00d7 10^2` is missing, so put `0` in the hundreds column \u2192 `7,059`."},
        {"title": "Confusing `10^0` with `0`", "work": ["Evaluate 6\u00d710^2 + 3\u00d710^0:", "600 + 3\u00d70 = 600."], "fix": "Line 2 error: the ones place is `10^0 = 1`, so `600 + 3\u00d71 = 603`."},
    ],
    "applications": {
        "title": "Global Censuses, Precision Lab Scales & Transit Logistics",
        "intro": "From municipal water engineering in West Africa to international rail timetables and analytical chemistry balances, positional accuracy and sensible rounding underpin safe real-world decisions.",
        "diag_fn": D.bounds_interval,
        "diag_h": 58,
        "diag_kwargs": {"center": "25.0", "lo": "24.95", "hi": "25.05", "unit": "kg"},
        "diag_caption": "Industrial grain sack tolerance interval 24.95 kg \u2264 m < 25.05 kg when rounded to the nearest 0.1 kg.",
        "subject_links": [
            "**Sciences (Physics & Chemistry):** SI metric prefixes, balance precision, and reading meniscus graduations.",
            "**Individuals & Societies (Geography & History):** Population census rounding, UTC time zones, and ancient Babylonian/Mayan numeration.",
            "**Design:** Engineering tolerances (`\u00b10.5 mm`) on CAD laser-cut components.",
            "**Physical & Health Education:** Athletics sprint timing to hundredths (`0.01 s`) and thousandths (`0.001 s`) of a second.",
        ],
    },
    "atl_service": {
        "atl_category": "Self-Management & Thinking Skills",
        "atl_title": "The Three-Second 1-s.f. Reasonableness Check",
        "atl_text": "Before writing down any multi-digit or decimal answer, round the inputs mentally to `1` significant figure (`39.4 \u00d7 5.12 \u2248 40 \u00d7 5 = 200`). If your written or calculator answer is `20.1728` instead of `201.728`, your estimation habit catches the misplaced decimal point immediately!",
        "service_title": "School Canteen Food-Waste & Water-Use Audit",
        "service_text": "Partner with your school facilities team for one week to weigh daily compostable food waste (`kg` and `g`) and read water-meter digits (`m^3` and `L`). Present both exact daily totals and sensible rounded weekly benchmarks on an accessible infographic for younger PYP learners.",
    },
    "close": {
        "summary": [
            "In **positional base-10**, a digit `d` in column `k` has value `d \u00d7 10^k`, with `0` preserving empty columns.",
            "Decimal places extend powers of ten to the right: tenths (`0.1`), hundredths (`0.01`), thousandths (`0.001`).",
            "Order decimals by aligning decimal points, padding trailing zeros, and comparing from left to right.",
            "Round using **only** the single deciding digit immediately right of the target place (`0\u20134` stays, `5\u20139` rounds up).",
            "Metric conversions scale by powers of `10`, whereas 24-hour time uses `60` minutes per hour.",
            "In real-world modelling, safety constraints may require floor (rounding down) or ceiling (rounding up) rather than nearest-value rounding.",
        ],
        "glossary": [
            ["Positional system", "A numeral system in which a symbol's value depends on its column position."],
            ["Place value", "The numerical value represented by a digit because of its position (`d \u00d7 10^k`)."],
            ["Placeholder zero", "The digit `0` used to indicate an empty column so other digits retain their correct places."],
            ["Expanded form", "Writing a number as the sum of each digit multiplied by its power of `10`."],
            ["Decimal place (d.p.)", "The position of a digit to the right of the decimal point."],
            ["Significant figure (s.f.)", "Any digit from the leftmost non-zero digit onwards that conveys measurement precision."],
            ["Estimation", "Finding a quick, sensible approximation by rounding inputs (typically to `1` s.f.)."],
            ["Error interval", "The range `a \u2264 x < b` of true values that round to a given measurement."],
        ],
        "reflections": [
            "**Factual:** Why is `0.50` numerically equal to `0.5`, yet scientifically more informative on a laboratory report?",
            "**Conceptual:** How does the single idea of regrouping by `10` unify whole-number arithmetic, decimals, and metric conversions?",
            "**Debatable:** Should news headlines report exact census counts or rounded figures? Justify where precision helps and where it misleads.",
        ],
        "next_note": "In **Chapter 2 (*Directed Numbers and the Four Operations*)**, we mirror the base-10 number line across zero to explore negative integers and signed decimals.",
    },
}

_QPACK = build_chapter_qpack(1, n_wes=7)
ANSWERS = build_answers_table(SPEC, _QPACK)
GLOSSARY = SPEC["close"]["glossary"]


def build(bk):
    assemble_chapter(bk, SPEC, _QPACK)
