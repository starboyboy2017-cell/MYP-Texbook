"""MYP Mathematics 4 — Chapter 03: Exponential Growth & Decay, Compound Interest, Depreciation and Finance."""
import diagrams as D
from qgen_myp4 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 3,
    "branch": "Number",
    "unit_title": "Exponential Multipliers, Real Returns & Loan Amortisation",
    "title": "Direct & Inverse Proportion, Financial Mathematics and Exponential Growth",
    "kicker": "NUMBER  \u00b7  STANDARD & [EXTENDED]  \u00b7  PROPORTION, CURRENCY, EAR & FINANCE",
    "key_concept": "Relationships",
    "related_concepts": "Change, Models, Quantity",
    "global_context": "Fairness and development",
    "exploration": "rights, law, civic responsibility and the public sphere",
    "soi": "Power-proportion and compound exponential models clarify relationships of change among financial quantities, informing responsible civic choices.",
    "factual": "How are power variation (`y = kx^n, y = k/x^n`), compound interest, depreciation, inflation-adjusted real returns, and loan amortisation calculated?",
    "conceptual": "Why does Fisher's multiplicative relationship `(1 + r_real) = (1 + r_nom)/(1 + i)` measure purchasing-power change more accurately than simple subtraction?",
    "debatable": "Should financial regulations require every credit agreement in the public sphere to highlight effective annual rates and inflation-adjusted totals?",
    "concept_link": "Power-law and exponential **models** express non-linear **relationships** of **change** among physical and monetary **quantities**.",
    "gc_link": "Anchored in **Fairness and development** (*rights, law, civic responsibility and the public sphere*), transparent interest and inflation mathematics protects household equity.",
    "criteria": "A, B, C, D",
    "atl_focus": "Information-literacy (comparing nominal APR vs Effective Annual Rate) & Self-management",
    "intro": (
        "Advancing from MYP 3 Chapter 4's introductory compound interest, Chapter 3 builds full Year-4 fluency in "
        "**Effective Annual Rates (`EAR`, `[EXTENDED]`)**, **Fisher's exact inflation-adjusted real return**, "
        "**present-value discounting**, **loan amortisation recurrence schedules (`B_{n+1} = B_n(1 + r) - M`)**, and "
        "**`[EXTENDED]` threshold-time problems** (`minimum integer years to double/halve`)."
    ),
    "objectives": [
        "Model continuous-time/discrete exponential growth and decay `Q(t) = Q_0 (1 \u00b1 r/100)^t` and half-life/doubling models.",
        "**`[EXTENDED]`** Compute and compare **Effective Annual Rates** `EAR = (1 + r_{nom}/(100k))^k - 1` across compounding frequencies.",
        "Calculate **present value `P = A(1 + r/100)^{-n}`** and exact **Fisher real return `1 + r_{real} = (1 + r_{nom})/(1 + i)`**.",
        "Trace **loan amortisation tables** month-by-month and **`[EXTENDED]`** determine minimum integer periods `n` for target multiples.",
    ],
    "prior": "MYP 3 Chapter 4 (Compound interest `P(1+r/100)^n`, depreciation & tiered tax) and MYP 4 Chapter 2 (Exponents)",
    "warmup_diag": lambda c, x, y, w, h: D.growth_curve(c, x, y, w, h, p0=2000, rate=0.08, years=10, label="Compound vs Inflation"),
    "warmup_diag_h": 60,
    "explore": {
        "title": "The Minimum-Payment Trap on a `$5,000` Credit Balance!",
        "intro": "Suppose a credit card charges `1.5%` interest **per month** (`~19.56% EAR`!). Compare repaying `$80/month` vs `$200/month` on `$5,000`:",
        "steps": [
            "Month 1 interest is `5000 \u00d7 0.015 = $75`! If you pay `$80`, how many dollars actually reduce your `$5,000` principal (`$80 - $75 = $5`!!)?",
            "If instead you pay `$200`, `$125` attacks the principal in Month 1 (`25\u00d7` faster principal reduction!).",
            "What happens if someone pays only `$70/month` (`< $75` interest)?!",
        ],
        "conjecture": "In `B_{n+1} = B_n(1 + r) - M`, whenever payment `M \u2264 r B_0`, the debt **never** shrinks (`grows forever` if `M < r B_0`)!",
    },
    "sections": [
        {
            "num": "3.1",
            "title": "Direct & Inverse Proportion Including Power Laws (`y = kx^n` and `y = k / x^n`)",
            "Badge": "CRITERION A, D  \u2666  MODELS  \u2666  VARIATION",
            "paragraphs": [
                "Physical and economic laws frequently link two quantities via a **constant of proportionality `k`**:\n"
                "\u2022 **Direct proportion (`y \u221d x^n`):** **`y = k x^n`** (`passes through (0, 0)`: linear `y = kx`, braking distance `d = kv^2`, sphere mass `m = kr^3`). Multiplying `x` by factor `c` multiplies `y` by **`c^n`**!\n"
                "\u2022 **Inverse proportion (`y \u221d 1 / x^n`):** **`y = k / x^n`**, i.e. **`x^n y = k`** (`hyperbolic asymptotes x = 0, y = 0`: Boyle's law `PV = k`, inverse-square light intensity `I = k / d^2`). Multiplying `x` by `c` **divides `y` by `c^n`**!",
            ],
            "key_terms": [
                ("Direct power proportion", "`y = kx^n`: ratio `y / x^n = k` stays constant."),
                ("Inverse power proportion", "`y = k / x^n`: product `x^n y = k` stays constant."),
            ],
        },
        {
            "num": "3.2",
            "title": "Currency Exchange, Simple vs Compound Interest & Depreciation",
            "Badge": "CRITERION A, D  \u2666  CHANGE  \u2666  PERSONAL FINANCE",
            "paragraphs": [
                "\u2022 **Currency Exchange & Commission:** convert via unit rates (accounting for percentage **commission** or **buy/sell bid–ask spreads**—banks always buy foreign currency low and sell high!).\n"
                "\u2022 **Simple Interest (`arithmetic`):** `I = P r n / 100`, `A = P(1 + rn/100)` (`constant annual dollar step`).\n"
                "\u2022 **Compound Interest & Reducing-Balance Depreciation (`geometric`):** **`A = P(1 + r/(100k))^{kn}`** and **`V = V_0(1 - r/100)^n`**.",
            ],
        },
        {
            "num": "3.3",
            "title": "`[EXTENDED]` Nominal APR vs Effective Annual Rate (`EAR`)",
            "Badge": "CRITERION A, D  \u2666  EQUIVALENCE  \u2666  [EXTENDED]",
            "paragraphs": [
                "A nominal rate `r%` compounded `k` times per year multiplies your balance over `1` year by `(1 + r/(100k))^k`. Subtracting `1` gives the **Effective Annual Rate (`EAR` / `APY`)**: **`EAR = ((1 + r/(100k))^k - 1) \u00d7 100%`**. For example, `12%` compounded monthly (`1%` per month) actually yields `1.01^{12} - 1 = 12.68%`!",
            ],
            "key_terms": [
                ("Effective Annual Rate (`EAR`)", "True `1`-year percentage yield `((1 + r/(100k))^k - 1)\u00d7100%` after intra-year compounding."),
                ("Fisher real return", "`r_{real} = (1 + r_{nom})/(1 + i) - 1`, exact purchasing-power gain net of inflation `i`."),
            ],
        },
        {
            "num": "3.4",
            "title": "Present Value Discounting & Exact Inflation-Adjusted Returns",
            "Badge": "CRITERION A, D  \u2666  MODELS  \u2666  PURCHASING POWER",
            "paragraphs": [
                "Using negative exponents from Chapter 2, the **present value** needed today to fund future liability `A` in `n` years is **`P = A(1 + r/100)^{-n}`**. When nominal return is `r` and inflation is `i`, exact purchasing power multiplies by **`(1 + r)/(1 + i)`** each year (`naive r - i` is only an approximation!).",
            ],
        },
        {
            "num": "3.5",
            "title": "Loan Amortisation Schedules (`B_{n+1} = B_n(1 + r) - M`)",
            "Badge": "CRITERION A, C  \u2666  CHANGE  \u2666  RECURRENCE",
            "paragraphs": [
                "Each period on an amortising mortgage or student loan:\n"
                "1. **Interest charged** `I_n = r \u00d7 B_{n-1}`\n"
                "2. **Principal repaid** `= M - I_n`\n"
                "3. **Closing balance** `B_n = B_{n-1} + I_n - M = B_{n-1}(1 + r) - M`.\n"
                "As `B_n` drops each month, `I_n` shrinks and the principal-repaid share of fixed payment `M` accelerates!",
            ],
        },
        {
            "num": "3.6",
            "title": "`[EXTENDED]` Exponential Thresholds & Half-Life / Doubling Time",
            "Badge": "CRITERION A, B  \u2666  QUANTITY  \u2666  [EXTENDED]",
            "paragraphs": [
                "To find the smallest integer year `n` where `P(1 + r/100)^n \u2265 kP`, cancel `P` first (`(1 + r/100)^n \u2265 k`—notice **`P` never affects doubling time**!) and test integer powers systematically (or preview `n \u2265 log(k)/log(1 + r/100)`, formalised in MYP 5 Chapter 2!).",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.curve_graph(c, x, y, w, h, kind="exp", coeffs=(100, 0.82, 0), xlim=(0, 8), ylim=(0, 110), label="V(t) = 100(0.82)^t"),
                "h": 58,
                "cap": "Exponential decay approaches y = 0 asymptotically without ever turning negative.",
            },
        },
    ],
    "worked_examples": [
        {
            "title": "Inverse-Square Law (`I = k / d^2`) & Percentage Change",
            "problem": "Solar irradiance `I` (`W/m^2`) varies inversely as the square of distance `d` (`AU`) from a star. Given `I = 900 W/m^2` at `d = 2 AU`, find `(a) I` at `d = 3 AU` and `(b) d` when `I = 100 W/m^2`.",
            "steps": [
                ("Find constant `k = I \u00b7 d^2`", "`k = 900 \u00d7 2^2 = 3600 \u21d2 I = 3600 / d^2`"),
                ("Evaluate `(a)` and solve `(b)`", "`I(3) = 3600 / 9 = 400 W/m^2`; `100 = 3600 / d^2 \u21d2 d^2 = 36 \u21d2 d = 6 AU` (`d > 0`)"),
            ],
            "answer": "`(a) 400 W/m^2`, `(b) d = 6 AU`",
            "check": "Tripling `d` from `2` to `6 AU` divides `I` by `3^2 = 9` (`900 \u2192 100`) \u2713!",
        },
        {
            "title": "Currency Exchange With Commission vs Round-Trip Spread",
            "problem": "A traveller exchanges `$1,500 USD` into Euros at `1 USD = 0.92 EUR` after a `1.5%` bank commission. How many Euros are received (`2` d.p.)?",
            "steps": [
                ("Deduct `1.5%` commission (`multiply by 0.985`)", "`$1,500 \u00d7 0.985 = $1,477.50` net USD converted"),
                ("Multiply by exchange rate `0.92`", "`1477.50 \u00d7 0.92 = 1,359.30 EUR`"),
            ],
            "answer": "`1,359.30 EUR`",
            "check": "Commuting `1500 \u00d7 0.92 \u00d7 0.985 = 1359.30` gives the identical result \u2713.",
        },
        {
            "title": "`[EXTENDED]` Comparing Two Loan Offers via Effective Annual Rate (`EAR`)",
            "problem": "Lender A charges `8.2%` p.a. compounded annually. Lender B charges `8.0%` nominal p.a. compounded **monthly**. Which loan is cheaper?",
            "steps": [
                ("Compute Lender B's `EAR`", "`(1 + 0.08/12)^{12} - 1 = (1.006667)^{12} - 1 \u2248 0.08300 = 8.30%`"),
                ("Compare `8.20%` vs `8.30%`", "**Lender A (`8.20%`)** is cheaper despite the higher headline rate!"),
            ],
            "answer": "Lender A (`8.20% < 8.30% EAR`)",
            "check": "Monthly compounding added `0.30` percentage points onto Lender B's nominal `8.0%`!",
        },
        {
            "title": "Exact Fisher Real Rate of Return",
            "problem": "A bond pays `6.5%` p.a. during a year when inflation is `4.0%`. Find the exact real rate of return (`2` d.p.).",
            "steps": [
                ("Apply `(1 + r_{nom}) / (1 + i) - 1`", "`1.065 / 1.040 - 1 = 1.024038 - 1 = 0.024038`"),
            ],
            "answer": "`2.40%` (note naive `6.5% - 4.0% = 2.50%` overstates by `0.10%`!)",
            "check": "`$100 \u2192 $106.50` buys `106.50 / 1.04 = 102.40` base-year baskets \u2713!",
        },
        {
            "title": "Two-Month Mortgage Amortisation Trace",
            "problem": "A `$20,000` solar micro-grid loan charges `0.5%` per month (`6%` nominal p.a.) with `$600` monthly repayments. Find the balance after `2` months and total interest paid in those `2` months.",
            "steps": [
                ("Month 1", "`I_1 = 20000(0.005) = $100`; `B_1 = 20000 + 100 - 600 = $19,500`"),
                ("Month 2", "`I_2 = 19500(0.005) = $97.50`; `B_2 = 19500 + 97.50 - 600 = $18,997.50`"),
                ("Total interest (`I_1 + I_2`)", "`100 + 97.50 = $197.50`"),
            ],
            "answer": "`B_2 = $18,997.50`; Interest `= $197.50`",
            "check": "`$1,200` paid `- $197.50` interest `= $1,002.50` principal reduction (`20000 - 18997.50`) \u2713!",
        },
        {
            "title": "Present Value of a University Fee Liability",
            "problem": "Parents want `$30,000` available in `5` years in an account earning `4.5%` p.a. compounded quarterly. How much must they deposit today (`2` d.p.)?",
            "steps": [
                ("Quarterly rate `4.5%/4 = 1.125%`, `kn = 20` quarters", "`P = 30000 \u00d7 (1.01125)^{-20} \u2248 30000 / 1.25075 \u2248 $23,985.60`"),
            ],
            "answer": "`$23,985.60`",
            "check": "`23985.60 \u00d7 1.01125^{20} = $30,000.00` \u2713.",
        },
        {
            "title": "`[EXTENDED]` Minimum Years for Depreciation Below `25%` Scrap Value",
            "problem": "A `$48,000` electric bus battery depreciates by `18%` per year. After how many **complete years** is its value first below `$12,000`?",
            "steps": [
                ("Ratio `12000 / 48000 = 0.25`; test `0.82^n < 0.25`", "`0.82^6 \u2248 0.3040 > 0.25`; `0.82^7 \u2248 0.2493 < 0.25`!"),
            ],
            "answer": "`7` complete years (`$11,965.71 < $12,000`)",
            "check": "Even if continuous `t \u2248 6.98`, complete annual valuations cross at `n = 7`!",
        },
        {
            "title": "Radioactive / Pharmacokinetic Half-Life Model",
            "problem": "Caffeine in the bloodstream has a half-life of `5` hours (`M(t) = M_0 (0.5)^{t/5}`). If `160 mg` is consumed at `08:00`, how much remains at `20:30` (`12.5 h` later, `1` d.p.)?",
            "steps": [
                ("Evaluate `t / 5 = 12.5 / 5 = 2.5` half-lives!", "`M = 160 \u00d7 (0.5)^{2.5} = 160 / \u221a32 \u2248 28.3 mg`"),
            ],
            "answer": "`28.3 mg`",
            "check": "Between `2` half-lives (`40 mg`) and `3` half-lives (`20 mg`) \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Subtracting Payment `M` BEFORE Adding Monthly Interest!", "work": "`B_1 = (20000 - 600) \u00d7 1.005`.", "prompt": "You borrowed the full `$20,000` for all of Month 1!", "fix": "Interest accrues first (`20000 \u00d7 1.005 - 600`) unless payments are explicitly at the *start* of each month."},
        {"title": "Using Naive `r - i` When Exact Real Return Is Requested", "work": "`r_{real} = 10% - 6% = 4.00%`.", "prompt": "Divide multipliers `1.10 / 1.06 = 1.0377`!", "fix": "Exact real return is `3.77%`."},
        {"title": "Rounding `n = 6.12` Years DOWN to `6` Years for a Target Threshold!", "work": "`n = 6.12 \u2192 6` years to double.", "prompt": "Has it doubled yet at `t = 6.00`?!", "fix": "At `t = 6` it is still short! Always **round UP (`\u2308n\u2309 = 7`)** to reach/exceed a target."},
        {"title": "Forgetting `- 1` in `EAR = (1 + r/(100k))^k - 1`", "work": "Reported `EAR = 108.3%` instead of `8.3%`.", "prompt": "`1.083` is the **growth factor**, `0.083` is the **rate**!", "fix": "Subtract `1` (`8.30%`)."},
        {"title": "Thinking Doubling Time Depends on Starting Principal `$P`!", "work": "'`$10,000` takes twice as long to double as `$5,000`!'", "prompt": "Cancel `P` from `P(1+r)^n = 2P`!", "fix": "Doubling time depends **solely on `r`**, never on `P`!"},
        {"title": "Dividing Depreciation Rate by `12` Directly (`(1 - 0.18/12)` vs `0.82^{1/12}`)", "work": "Converted `18%` annual decay linearly.", "prompt": "Match `(1 - r_m)^{12} = 0.82`!", "fix": "Monthly decay factor is `0.82^{1/12}`."},
        {"title": "Assuming `4 \u00d7 25%` Annual Decay Reaches `$0`!", "work": "`100% - 4(25%) = 0%`.", "prompt": "`0.75^4 = 81/256 \u2248 31.6%`!", "fix": "Reducing-balance decay multiplies by `0.75` each year and never hits `$0`."},
        {"title": "Rounding `1 + r/1200` to `2` d.p. Before Raising to Power `240`!", "work": "`1.00417 \u2192 1.00 \u21d2 1.00^{240} = 1`!", "prompt": "A `20`-year mortgage has `240` powers!", "fix": "Keep full calculator precision inside `(1 + r/1200)^{240}`."},
    ],
    "challenge_spotlight": {
        "title": "`[EXTENDED]` The Rule of 72: Why Does `72 \u00f7 r` Predict Doubling Time So Well?!",
        "problem": "Test `72 / r` against exact doubling times `ln(2) / ln(1 + r/100)` at `r = 4%, 6%, 8%, 9%, 12%`!",
        "hint": "At small `r`, `ln(1 + r/100) \u2248 r/100` and `ln(2) \u2248 0.693` (`~69.3/r`, nudged to `72` because `72` has `12` integer divisors and `1 + r/100` curves slightly below `r/100`)!",
        "solution_outline": "At `r = 8%`: `72/8 = 9.0` yrs vs exact `9.006` yrs (`0.07%` error!!); at `r = 6%`: `12.0` vs `11.90` yrs!",
    },
    "applications_title": "Microfinance Ethics, Sovereign Green Bonds, Pharmacology Half-Lives & Mortgage Literacy",
    "idu": ("Individuals & Societies (Economics) & Sciences (Physics/Biology)", "Modelling central-bank real interest rates (`Fisher equation`) alongside Carbon-14 radiometric dating."),
    "service": "Community Project: Running a youth financial-literacy workshop exposing payday-loan `EAR` (`> 400%`!) vs credit-union rates.",
    "rubrics": default_rubrics(2, "Payday-Loan EAR Audit & Solar Micro-Grid Amortisation"),
    "summary": [
        "**`[EXTENDED]`** Effective Annual Rate: `EAR = ((1 + r/(100k))^k - 1) \u00d7 100%`.",
        "Present value: `P = A(1 + r/100)^{-n}`; Exact real return: `r_{real} = (1 + r_{nom})/(1 + i) - 1`.",
        "Loan amortisation recurrence: `B_{n+1} = B_n(1 + r) - M` (requires `M > r B_0` to amortise).",
        "Doubling/halving time `(1 \u00b1 r/100)^n = 2` or `0.5` is **independent** of initial amount `P`.",
    ],
    "glossary": [
        ("Effective Annual Rate (`EAR`)", "Actual annual percentage increase accounting for intra-year compounding."),
        ("Present value (`PV`)", "Current discounted lump sum equivalent to a future cash flow."),
        ("Amortisation", "Gradual extinction of a debt via periodic payments covering interest plus principal."),
        ("Half-life", "Constant time interval required for an exponentially decaying quantity to halve."),
    ],
    "reflections": [
        "Why should consumer-protection laws mandate displaying `EAR` alongside every advertised monthly loan rate?",
        "Why did `$80/month` barely dent a `$5,000` debt at `1.5%/month` while `$200/month` crushed it `25\u00d7` faster?",
        "How does `B_{n+1} = B_n(1 + r) - M` link Chapter 3 directly to Recursive Sequences in Chapter 9 and Annuities in MYP 5?",
        "Onward to Algebra in Chapter 4: algebraic fractions, rational equations, and rearranging complex formulas!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
