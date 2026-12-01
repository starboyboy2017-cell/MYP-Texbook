"""MYP Mathematics 3 — Chapter 04: Financial Mathematics: Compound Interest, Depreciation, Tax and Currency Exchange."""
import diagrams as D
from qgen_myp3 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 4,
    "branch": "Number",
    "unit_title": "Exponential Growth, Decay & Global Finance",
    "title": "Ratios, Rates, Proportion, Time Zones and Financial Mathematics",
    "kicker": "NUMBER  \u00b7  COMPOUND INTEREST, DEPRECIATION, TAX & FX",
    "key_concept": "Relationships",
    "related_concepts": "Change, Models, Quantity",
    "global_context": "Globalization and sustainability",
    "exploration": "markets, commodities and commercialization",
    "soi": "Proportional and compound-multiplier models reveal how quantities change across global time zones, tax regimes, and interconnected financial markets.",
    "factual": "How are multi-part ratios, unit-rate conversions, UTC time-zone schedules, reverse percentages, compound interest, and depreciation computed?",
    "conceptual": "Why does compounding multiplicative change (`P(1 + r)^n`) diverge dramatically from additive simple-interest relationships over time?",
    "debatable": "Do globalised compound-interest markets reward patient savers fairly, or widen wealth gaps between borrowers and asset owners?",
    "concept_link": "Multiplier **models** connect proportional **relationships** and exponential **change**, tracking how financial and physical **quantities** evolve step by step.",
    "gc_link": "Anchored in **Globalization and sustainability** (*markets, commodities and commercialization*), UTC aviation timetables, VAT/GST, and currency rates link global commerce.",
    "criteria": "A, B, C, D",
    "atl_focus": "Self-management (long-horizon financial literacy) & Critical-thinking (nominal vs real purchasing power)",
    "intro": (
        "Advancing from MYP 2's linear simple interest (`P + Prt/100`), Chapter 4 unlocks **exponential compound "
        "interest** (`A = P(1 + r/(100k))^{kn}`), **reducing-balance depreciation** (`V = V_0(1 - r/100)^n`), "
        "**real vs nominal inflation-adjusted returns**, **progressive tiered income tax**, and **foreign-currency "
        "exchange** with buy/sell spreads and commissions."
    ),
    "objectives": [
        "Derive and apply `A = P(1 + r/100)^n` (annual) and `A = P(1 + r/(100k))^{kn}` (`k` compoundings/year).",
        "Model asset **depreciation** using `V = V_0(1 - r/100)^n` and contrast with straight-line depreciation.",
        "Calculate **progressive marginal income tax** across multi-band brackets.",
        "Convert international currencies incorporating percentage commissions and bank buy/sell spreads.",
    ],
    "prior": "MYP 2 Chapter 4 (Multipliers, reverse `%` & simple interest) and MYP 3 Chapter 2 (Exponents)",
    "warmup_diag": lambda c, x, y, w, h: D.growth_curve(c, x, y, w, h, p0=1000, rate=0.10, years=8, label="Compound 1.10^n vs Simple"),
    "warmup_diag_h": 62,
    "explore": {
        "title": "Why Does `10%` Compounded Beat `10%` Simple Interest More Dramatically Every Single Year?",
        "intro": "Invest `$1,000` in Account S (`10%` simple: `+$100` every year) and Account C (`10%` compounded: `\u00d7 1.10` every year).",
        "steps": [
            "Compare balances at Year `1` (`$1,100` vs `$1,100`), Year `5` (`$1,500` vs `$1,610.51`), Year `10` (`$2,000` vs `$2,593.74`), and Year `30` (`$4,000` vs **`$17,449.40`**!).",
            "Where did the extra `$13,449.40` at Year `30` come from?",
            "Now test `$1,000` at `8%` nominal compounded **quarterly** (`2%` per quarter for `4n` quarters): why does `(1.02)^4 = 1.08243` slightly beat `8.00%` annual?",
        ],
        "conjecture": "Compound growth multiplies by `(1 + r/(100k))` every period so prior interest itself earns interest, turning linear addition into an upward-curving exponential!",
    },
    "sections": [
        {
            "num": "4.1",
            "title": "Compound Interest (`Annual, Semi-Annual, Quarterly & Monthly`)",
            "Badge": "CRITERION A, B  \u2666  CHANGE  \u2666  EXPONENTIALS",
            "paragraphs": [
                "Multiplying principal `P` by `(1 + r/100)` once per year for `n` years gives **`A = P(1 + r/100)^n`** (compound interest `I = A - P`). When nominal annual rate `r%` is compounded `k` times per year (`k = 2` semi-annual, `4` quarterly, `12` monthly), each period applies rate `(r/k)%` across `k \u00b7 n` total periods: **`A = P(1 + r/(100k))^{kn}`**.",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.growth_curve(c, x, y, w, h, p0=2000, rate=0.12, years=10, label="A = 2000(1.12)^n"),
                "h": 64,
                "cap": "Exponential compounding diverging sharply upward from linear simple interest.",
            },
            "key_terms": [
                ("Compound interest", "Interest added to principal each period so future interest is earned on both principal and accumulated interest."),
                ("Effective annual rate (`EAR`)", "`(1 + r/(100k))^k - 1`, true single-year percentage yield."),
            ],
        },
        {
            "num": "4.2",
            "title": "Reducing-Balance Depreciation & Inflation Purchasing Power",
            "Badge": "CRITERION A, D  \u2666  MODEL  \u2666  DECAY",
            "paragraphs": [
                "Vehicles and machinery lose `r%` of their *current* value each year: **`V_n = V_0(1 - r/100)^n`**. Unlike straight-line depreciation (`V_0 - d \u00b7 n`), reducing-balance decay drops steeply at first and asymptotically approaches `$0` without ever turning negative!",
                "**Inflation (`i%` p.a.)** erodes what `$1` can buy: `$A` received `n` years from now has today's real purchasing power `A_{real} = A / (1 + i/100)^n`.",
            ],
        },
        {
            "num": "4.3",
            "title": "Progressive Tiered Income Tax Brackets",
            "Badge": "CRITERION A, D  \u2666  FAIRNESS  \u2666  PIECEWISE",
            "paragraphs": [
                "**Myth-Buster:** Moving into a higher `30%` tax bracket NEVER taxes your *entire* salary at `30%`! Progressive taxation slices income into horizontal bands: **only the dollars exceeding a band's threshold** pay that higher marginal rate!",
            ],
        },
        {
            "num": "4.4",
            "title": "Foreign Currency Exchange, Commissions & Buy/Sell Spreads",
            "Badge": "CRITERION A, D  \u2666  EQUIVALENCE  \u2666  GLOBALIZATION",
            "paragraphs": [
                "Always read exchange tables from the **bank's perspective** (*Bank Buys Foreign Currency* vs *Bank Sells Foreign Currency*), or track units (`USD \u00d7 (EUR/USD) = EUR`) so you never multiply when you meant to divide!",
            ],
        },
        {
            "num": "4.5",
            "title": "Direct & Inverse Proportion, Compound Rates & World UTC Time Zones",
            "Badge": "CRITERION A, D  \u2666  RELATIONSHIPS  \u2666  PROPORTION & TIME",
            "paragraphs": [
                "\u2022 **Direct Proportion (`y = kx`):** `y / x = k` stays constant. **Inverse Proportion (`y = k/x`):** product **`x \u00b7 y = k`** (`e.g. workers \u00d7 days = total person-days`) stays constant!\n"
                "\u2022 **Average Speed across Multi-Leg Journeys:** **`Average Speed = Total Distance \u00f7 Total Time`** (**NEVER** average the two speeds `v_1` and `v_2`!).\n"
                "\u2022 **24-Hour Timetables & UTC Time Zones:** convert departure local time to **UTC** first (`subtract UTC+k offset`), add flight duration, then apply destination UTC offset!",
            ],
            "key_terms": [
                ("Inverse proportion (`xy = k`)", "Relationship where doubling one quantity halves the other."),
                ("UTC offset", "Hours ahead (`+`) or behind (`-`) Coordinated Universal Time."),
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Annual vs Monthly Compounding Comparison",
            "problem": "`$5,000` is invested for `4` years at `6%` nominal p.a. Compare final value under `(a)` annual compounding (`k=1`) vs `(b)` monthly compounding (`k=12`).",
            "steps": [
                ("Annual (`k = 1, n = 4`)", "`5,000 \u00d7 (1.06)^4 = $6,312.38`"),
                ("Monthly (`6%/12 = 0.5%` for `48` months)", "`5,000 \u00d7 (1.005)^{48} = $6,352.45` (`$40.07` extra!)"),
            ],
            "answer": "Annual `$6,312.38`; Monthly `$6,352.45`",
            "check": "`(1.005)^{12} \u2248 1.06168` (`6.17%` effective annual rate) \u2713.",
        },
        {
            "title": "Finding Initial Principal `P` (Reverse Compounding)",
            "problem": "How much must a family invest today at `5%` p.a. compounded annually to reach `$20,000` for university fees in `6` years?",
            "steps": [
                ("Set up `P(1.05)^6 = 20,000`", "`P = 20,000 / (1.05)^6 \u2248 20,000 / 1.340096 \u2248 $14,924.31`"),
            ],
            "answer": "`$14,924.31`",
            "check": "`14,924.31 \u00d7 1.05^6 = $20,000.00` \u2713.",
        },
        {
            "title": "Finding Unknown Rate `r%` Using `n`-th Roots!",
            "problem": "An antique violin grew from `$4,000` to `$5,324` in `3` years of annual compounding. Find the annual percentage growth rate `r%`.",
            "steps": [
                ("Isolate `(1 + r/100)^3`", "`(1 + r/100)^3 = 5,324 / 4,000 = 1.331`"),
                ("Take cube root (`^{1/3}` from Ch 1!)", "`1 + r/100 = \u221b1.331 = 1.10 \u21d2 r = 10%`"),
            ],
            "answer": "`r = 10%` per annum",
            "check": "`4000 \u00d7 1.1^3 = 5,324` \u2713.",
        },
        {
            "title": "Multi-Stage Depreciation",
            "problem": "A `$28,000` electric car depreciates by `22%` in Year `1` and by `15%` per year in Years `2` and `3`. Find its value after `3` years.",
            "steps": [
                ("Chain multipliers", "`28,000 \u00d7 0.78 \u00d7 (0.85)^2 = 21,840 \u00d7 0.7225 = $15,779.40`"),
            ],
            "answer": "`$15,779.40` (`43.6%` total loss)",
            "check": "Steepest drop occurs in Year `1` (`-$6,160`), matching real car markets \u2713.",
        },
        {
            "title": "Progressive Marginal Income Tax",
            "problem": "Calculate total tax on `$52,000` given bands: `$0\u2013$15,000` at `0%`; `$15,001\u2013$40,000` at `20%`; above `$40,000` at `32%`.",
            "steps": [
                ("Slice `$52,000` into the `3` bands", "Band 1: `$15,000 \u00d7 0% = $0`; Band 2: `($40,000 - $15,000) \u00d7 20% = $5,000`; Band 3: `($52,000 - $40,000) \u00d7 32% = $3,840`"),
                ("Sum bands", "`$0 + $5,000 + $3,840 = $8,840` (`effective` overall rate `8840/52000 = 17.0%`, far below `32%`!)"),
            ],
            "answer": "`$8,840` tax (`$43,160` net pay)",
            "check": "Notice a `$1` pay rise across `$40,000` NEVER reduces take-home pay \u2713!",
        },
        {
            "title": "Round-Trip Currency Exchange With Commission",
            "problem": "Kofi converts `$1,000 USD` to Japanese Yen at `1 USD = 150 JPY` (`1.5%` commission), spends `90,000 JPY`, and converts the rest back at `155 JPY = 1 USD` (`no` fee). How many `USD` return?",
            "steps": [
                ("Outbound to `JPY`", "`1,000 \u00d7 0.985 \u00d7 150 = 147,750 JPY`"),
                ("Remaining `JPY` \u2192 `USD` (`\u00f7 155`!)", "`(147,750 - 90,000) \u00f7 155 = 57,750 \u00f7 155 \u2248 $372.58 USD`"),
            ],
            "answer": "`$372.58 USD`",
            "check": "Dimensional check: `JPY \u00f7 (JPY/USD) = USD` \u2713.",
        },
        {
            "title": "International Flight Arrival Across UTC Time Zones",
            "problem": "A flight departs Cotonou (`UTC+1`) at `21:40` on Tuesday and flies `11` hours `35` minutes to Tokyo (`UTC+9`). Find the local arrival time and day in Tokyo.",
            "steps": [
                ("Convert Cotonou departure to Tokyo clock (`+9 - (+1) = +8` hours ahead!)", "`21:40` Tue `+ 8 h = 05:40` Wednesday (Tokyo time at takeoff)"),
                ("Add `11 h 35 min` flight duration", "`05:40 + 11 h 35 min = 17:15` on **Wednesday**"),
            ],
            "answer": "`17:15` (`5:15 pm`) on Wednesday",
            "check": "Via UTC: `20:40` Tue UTC `+ 11:35 = 08:15` Wed UTC `+ 9 h = 17:15` Wed \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Confusing Final Amount `A` With Compound Interest `I`!", "work": "`$2,000 \u00d7 1.05^3 = $2,315.25` interest earned!", "prompt": "Did `$2,000` earn *more* than `$2,000` in 3 years at `5%`?!", "fix": "`A = $2,315.25` is the **total balance**; subtract `P`: **`I = A - P = $315.25`**!"},
        {"title": "Taxing Entire Salary at Top Marginal Bracket!", "work": "`$52,000 \u00d7 32% = $16,640` tax.", "prompt": "Only dollars **above `$40,000`** pay `32%`!", "fix": "Sum slice-by-slice (`$8,840`)."},
        {"title": "Using `(1 - 3 \u00d7 0.20)` for `3` Years of `20%` Depreciation", "work": "`3 \u00d7 20% = 60%` off (`\u00d7 0.40`).", "prompt": "After `5` years (`5 \u00d7 20% = 100%`), would the car vanish to `$0`?!", "fix": "`0.80^3 = 0.512` (`48.8%` off, NOT `60%`)."},
        {"title": "Forgetting to Divide Rate `r` by `k` in Quarterly Compounding!", "work": "`8%` quarterly for `2` yrs `\u21d2 P(1.08)^8` (`8%` every 3 months = `36%`/yr!).", "prompt": "Divide annual `8%` by `4` quarters!", "fix": "`P(1 + 0.08/4)^{4 \u00d7 2} = P(1.02)^8`."},
        {"title": "Multiplying Instead of Dividing on Reverse Currency Leg", "work": "`57,750 JPY \u00d7 155 = 8,951,250 USD` (instant millionaire!).", "prompt": "Write units on the rate!", "fix": "`57,750 JPY \u00f7 155 (JPY/USD) = $372.58`."},
        {"title": "Using `+` Instead of `\u00d7` in Depreciation (`1 + 0.15`!)", "work": "Car value grew from `$20k` to `$29.7k`!", "prompt": "Depreciation **reduces** value!", "fix": "Multiplier `1 - r/100 < 1`."},
        {"title": "Rounding `1 + r/100` to `2` d.p. Before Raising to Power `360`!", "work": "Rounded monthly `1 + 0.05/12 = 1.004166\u2026` to `1.00` (`1^{360} = 1`, zero interest!).", "prompt": "Never round inside a high power!", "fix": "Keep exact `(1 + 0.05/12)^{360}` in calculator!"},
        {"title": "Subtracting Inflation Rate Directly (`6.5% - 4% = 2.5%` Exact)", "work": "Treated Fisher equation as exact subtraction.", "prompt": "Compare `1.065 / 1.04 = 1.02404` (`2.40%` exact real return).", "fix": "Exact real growth multiplier is `(1 + r)/(1 + i)`."},
    ],
    "challenge_spotlight": {
        "title": "Trial-and-Improvement / Log Preview: When Does Depreciation Halve Value?",
        "problem": "A laptop depreciates by `24%` each year (`V_n = V_0 \u00d7 0.76^n`). After how many **whole years** is its value first **less than `25%`** of its new price?",
        "hint": "Notice `V_0` cancels out of `0.76^n < 0.25`! Test `n = 4, 5, 6`.",
        "solution_outline": "`0.76^4 \u2248 0.3336 > 0.25`; `0.76^5 \u2248 0.2536 > 0.25` (so close!); `0.76^6 \u2248 0.1927 < 0.25` \u2192 **`6` whole years**! (In MYP 4/5 logarithms will give `n = ln(0.25)/ln(0.76) \u2248 5.05` directly!)",
    },
    "applications_title": "Micro-Enterprise Endowments, Progressive Taxation Policy, Inflation & Global Trade FX",
    "idu": ("Individuals & Societies (Economics & Business Management)", "Evaluating progressive tax equity, central-bank inflation targets, and real vs nominal returns."),
    "service": "Community Project: Creating a transparent youth savings, mobile-money fee, and student-loan literacy guide for upper-school peers.",
    "rubrics": default_rubrics(3, "Scholarship Endowment & Clinic Depreciation Audit"),
    "summary": [
        "Compound interest (`k` times/yr): `A = P(1 + r/(100k))^{kn}`,  `I = A - P`.",
        "Reducing-balance depreciation: `V_n = V_0(1 - r/100)^n`.",
        "Progressive income tax sums `(band income) \u00d7 (marginal band rate)` slice-by-slice.",
        "Track currency units explicitly and never round `(1 + r/(100k))` before exponentiation!",
    ],
    "glossary": [
        ("Compound interest", "Exponential growth `A = P(1 + r/(100k))^{kn}` where interest earns interest."),
        ("Depreciation", "Loss in monetary value of an asset over time due to wear and obsolescence."),
        ("Marginal tax rate", "Tax percentage applied solely to income falling within a specific upper bracket."),
        ("Exchange-rate spread", "Difference between a dealer's buy rate and sell rate for foreign currency."),
        ("Real purchasing power", "Inflation-adjusted value `A / (1 + i/100)^n` measured in base-year goods."),
    ],
    "reflections": [
        "Why did Albert Einstein's popular quote dub compound interest a 'wonder' for savers yet a trap on `22%` credit-card debt?",
        "Why is debunking the 'moving into a higher tax bracket lowers net pay' myth vital civic literacy?",
        "How did Chapter 2's fractional exponent `^{1/n}` solve for unknown compound interest rates `r`?",
        "Now into Algebra: how do `2 \u00d7 2` area rectangles expand and factorise quadratics in Chapter 5?",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
