"""MYP Mathematics 2 — Chapter 04: Rational Numbers, Integer Indices, Significant Figures and Percentage Change."""
import diagrams as D
from qgen_myp2 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 4,
    "branch": "Number",
    "unit_title": "Precision, Error & Financial Multipliers",
    "title": "Rational Numbers, Integer Indices, Significant Figures and Percentage Change",
    "kicker": "NUMBER  \u00b7  NEGATIVE INDICES, % ERROR, REVERSE % & SIMPLE INTEREST",
    "key_concept": "Form",
    "related_concepts": "Approximation, Equivalence, Validity",
    "global_context": "Fairness and development",
    "exploration": "rights, law, civic responsibility and the public sphere",
    "soi": "Choosing equivalent multiplier forms and disciplined significant-figure approximations protects the validity of financial claims in public life.",
    "factual": "How do integer index laws, significant-figure rounding, percentage multipliers, reverse percentages, and simple interest operate?",
    "conceptual": "Why must dividing by `1 + r`—never subtracting `r%` from the final total—be used to recover an original pre-tax value validly?",
    "debatable": "Should consumer-protection law require merchants and lenders to state both exact multiplier forms and rounding assumptions publicly?",
    "concept_link": "Decimal multiplier **forms** preserve **equivalence** during calculation, while rounding only at the final step safeguards **approximation** and **validity**.",
    "gc_link": "Anchored in **Fairness and development** (*rights, law, civic responsibility and the public sphere*), reverse percentages and tax literacy protect informed citizens.",
    "criteria": "A, B, C, D",
    "atl_focus": "Self-management (retaining unrounded precision) & Critical-thinking (reverse percentages)",
    "intro": (
        "In MYP 1 we worked with positive powers, forward percentages, and `1` significant figure estimates. "
        "Now we extend arithmetic across the full field `\u211a` of **signed rational numbers**, push the index pattern "
        "past `a^0 = 1` into **negative integer exponents** (`a^{-n} = 1/a^n`), quantify experimental **percentage error**, "
        "recover pre-tax/pre-discount values via **reverse percentages**, and model **simple interest** (`I = Prt/100`)."
    ),
    "objectives": [
        "Compute fluently with signed rational numbers (`\u00b1 a/b`) across all four operations and powers.",
        "Evaluate zero and negative integer indices (`a^{-n} = 1/a^n` and `(a/b)^{-n} = (b/a)^n`).",
        "Round measurements to `k` significant figures (`k` s.f.) and compute absolute and percentage error.",
        "Solve reverse-percentage, successive-multiplier, profit/loss/tax, and simple-interest problems.",
    ],
    "prior": "MYP 1 Chapters 2, 3, 5 & 6 (Directed numbers, positive index laws, fractions & forward `%`)",
    "warmup_diag": lambda c, x, y, w, h: D.bar_model(c, x, y, w, h, parts=(("80% Sale = $96", 4), ("20% Off", 1)), total_lbl="Original 100% = $120"),
    "warmup_diag_h": 58,
    "explore": {
        "title": "Why Does `2^{-3}` Mean `1/8` and NOT `-8`?",
        "intro": "Continue the division-by-`2` staircase from MYP 1 Chapter 3 past `2^0 = 1` into negative exponents!",
        "steps": [
            "Write `2^3 = 8`, `2^2 = 4`, `2^1 = 2`, `2^0 = 1`. Divide by `2` three more times to find `2^{-1}`, `2^{-2}`, and `2^{-3}`.",
            "Check the quotient law `2^2 \u00f7 2^5 = 2^{2-5} = 2^{-3}` against cancelling `(2\u00d72)/(2\u00d72\u00d72\u00d72\u00d72) = 1/2^3 = 1/8`.",
            "Now test `(2/3)^{-2} = 1 / (2/3)^2 = 1 / (4/9)`: what happens to the fraction `2/3`?",
        ],
        "conjecture": "Negative exponents take **reciprocals**, never negative signs: `a^{-n} = 1/a^n` and `(a/b)^{-n} = (b/a)^n` (`a, b \u2260 0`).",
    },
    "sections": [
        {
            "num": "4.1",
            "title": "Signed Rational Arithmetic & Negative Integer Indices (`a^{-n}`)",
            "Badge": "CRITERION A, C  \u2666  FORM  \u2666  EQUIVALENCE",
            "paragraphs": [
                "Every non-zero rational `p/q` (`p, q \u2208 \u2124, q > 0`) combines directed-number sign rules with fraction rules: `-3/4 = (-3)/4 = 3/(-4)`, while `(-3)/(-4) = +3/4`.",
                "Extending `a^m \u00f7 a^n = a^{m-n}` to `m = 0` proves `a^{-n} = a^0 / a^n = 1 / a^n` (`a \u2260 0`). For a fraction, `(a/b)^{-n} = (b/a)^n`\u2014flip the base and make the exponent positive!",
            ],
            "key_terms": [
                ("Rational number (`\u211a`)", "Any number expressible as `p/q` with integers `p, q` and `q \u2260 0`."),
                ("Negative index law", "`a^{-n} = 1/a^n` and `(a/b)^{-n} = (b/a)^n` for `a, b \u2260 0`."),
            ],
        },
        {
            "num": "4.2",
            "title": "Significant Figures (`s.f.`), Bounds Preview & Percentage Error",
            "Badge": "CRITERION A, D  \u2666  APPROXIMATION  \u2666  VALIDITY",
            "paragraphs": [
                "Leading zeros (`0.00407`) are purely positional placeholders; counting significant figures begins at the **first non-zero digit** (`4, 0, 7` = `3` s.f.). Keep full calculator precision on intermediate steps and round only at the very end!",
                "When an approximation or measurement `v_A` is compared against a true exact value `v_E`, **percentage error** quantifies relative accuracy: `% Error = (|v_A - v_E| / |v_E|) \u00d7 100%`.",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.bounds_interval(c, x, y, w, h, center="4.6", lo="4.55", hi="4.65", unit="cm"),
                "h": 58,
                "cap": "Rounding to 2 s.f. (4.6 cm) represents every continuous value in [4.55, 4.65).",
            },
        },
        {
            "num": "4.3",
            "title": "Reverse Percentages & Successive Multiplier Chains",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  MULTIPLIERS",
            "paragraphs": [
                "If a jacket costs `$136` **after** a `15%` discount, `$136` is `85%` of the original price `P_0` (`P_0 \u00d7 0.85 = 136`), NOT `100%`! Dividing by the multiplier recovers the original value cleanly: `P_0 = 136 \u00f7 0.85 = $160`.",
                "For successive changes `+r_1%` then `-r_2%`, multiply their multipliers: `M = (1 + r_1/100)(1 - r_2/100)`.",
            ],
            "why_title": "Why Adding `15%` to `$136` Fails (`136 \u00d7 1.15 = $156.40 \u2260 $160`!)",
            "why_body": "The `15%` discount was `15%` of the **larger original `$160`** (`$24`), whereas `15%` of the smaller sale price `$136` is only `$20.40`! Always anchor percentages to the `100%` starting base via `New = Old \u00d7 m`.",
        },
        {
            "num": "4.4",
            "title": "Financial Mathematics: Profit, Tax, Commission & Simple Interest",
            "Badge": "CRITERION A, D  \u2666  VALIDITY  \u2666  FINANCE",
            "paragraphs": [
                "Percentage profit or loss is always measured relative to **cost price (`CP`)**: `% Profit = ((SP - CP)/CP) \u00d7 100%`.",
                "Under **simple interest**, interest is calculated each year on the **original principal `P` only**: `I = (P \u00d7 r \u00d7 t) / 100`, giving linear growth `A = P + I = P(1 + rt/100)` (preparing the contrast with exponential compound interest in MYP 3!).",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.growth_curve(c, x, y, w, h, p0=1000, rate=0.08, years=5, label="Simple vs Compound Preview"),
                "h": 62,
                "cap": "Financial balance accumulation over time.",
            },
        },
    ],
    "worked_examples": [
        {
            "title": "Negative Exponents on Integers & Fractions",
            "problem": "Evaluate `(a) 5^{-2} + 2^{-3}` and `(b) (3/4)^{-2}` as exact simplified fractions.",
            "steps": [
                ("Part (a) reciprocals", "`1/25 + 1/8 = (8 + 25)/200 = 33/200`"),
                ("Part (b) invert fraction", "`(3/4)^{-2} = (4/3)^2 = 16/9`"),
            ],
            "answer": "`(a) 33/200`, `(b) 16/9`",
            "check": "`(3/4)^2 \u00d7 (16/9) = (9/16)(16/9) = 1 = (3/4)^0` \u2713.",
        },
        {
            "title": "Signed Rational Mixed Expression",
            "problem": "Calculate `(-5/6) \u00f7 (10/9) - (-1/4)` in simplest form.",
            "steps": [
                ("Divide first (`\u00d7` reciprocal)", "`(-5/6) \u00d7 (9/10) = -3/4`"),
                ("Subtract `-1/4` (`+ 1/4`)", "`-3/4 + 1/4 = -2/4 = -1/2`"),
            ],
            "answer": "`-1/2`",
            "check": "Division precedes subtraction by order of operations \u2713.",
        },
        {
            "title": "Percentage Error in an Acceleration Experiment",
            "problem": "A student measures Earth's gravity `g` as `9.55 m/s^2` instead of the accepted exact benchmark `9.81 m/s^2`. Find the percentage error to `2` s.f.",
            "steps": [
                ("Absolute error", "`|9.55 - 9.81| = 0.26 m/s^2`"),
                ("Divide by exact `v_E` & `\u00d7 100%`", "`(0.26 / 9.81) \u00d7 100% \u2248 2.6503% \u2192 2.7%` (`2` s.f.)"),
            ],
            "answer": "`2.7%` (`2` s.f.)",
            "check": "Denominator is always the accepted **exact** value `9.81`, not `9.55` \u2713.",
        },
        {
            "title": "Reverse Percentage After Tax or Discount",
            "problem": "After an `8%` annual pay rise, an engineer earns `$62,100`. Find her salary before the pay rise.",
            "steps": [
                ("Write forward multiplier equation", "`S_0 \u00d7 1.08 = 62,100`"),
                ("Divide by `1.08`", "`S_0 = 62,100 \u00f7 1.08 = $57,500`"),
            ],
            "answer": "`$57,500`",
            "check": "`57,500 \u00d7 1.08 = 62,100` \u2713.",
        },
        {
            "title": "Successive Percentage Changes",
            "problem": "A bicycle's price rises by `25%` in spring and is cut by `20%` in autumn. Find the net percentage change.",
            "steps": [
                ("Multiply multipliers", "`1.25 \u00d7 0.80 = 1.00`"),
                ("Interpret `1.00`", "`(1.00 - 1) \u00d7 100% = 0%` (returns to exact starting price!)"),
            ],
            "answer": "`0%` net change",
            "check": "`$100 \u2192 $125`; `20%` off `$125` is `-$25 \u2192 $100` \u2713.",
        },
        {
            "title": "Simple Interest Time & Rate Inversion",
            "problem": "How many years `t` does it take `$2,400` invested at `4.5%` p.a. simple interest to earn `$324` in interest?",
            "steps": [
                ("Annual interest (`1` year)", "`2,400 \u00d7 0.045 = $108` per year"),
                ("Divide target interest by `$108`", "`t = 324 \u00f7 108 = 3` years"),
            ],
            "answer": "`3` years (final balance `$2,724`)",
            "check": "`I = (2400 \u00d7 4.5 \u00d7 3)/100 = $324` \u2713.",
        },
    ],
    "mispractices": [
        {"title": "Confusing Negative Exponent With Negative Sign", "work": "`3^{-2} = -9` (or `-6`).", "prompt": "Apply `a^{-n} = 1/a^n`.", "fix": "`3^{-2} = 1/3^2 = +1/9`."},
        {"title": "Reversing a Discount by Adding `%` of the Sale Price", "work": "`$80` after `20%` discount `\u21d2` original `= 80 \u00d7 1.20 = $96`.", "prompt": "Check `20%` off `$96`: `96 \u00d7 0.8 = $76.80 \u2260 $80`!", "fix": "Divide by `0.80`: `80 \u00f7 0.80 = $100`."},
        {"title": "Counting Leading Zeros as Significant Figures", "work": "`0.0052` has `4` s.f., so to `2` s.f. it is `0.0`!", "prompt": "Where does significance start?", "fix": "`0.0052` already has **`2` s.f.** (`5` and `2`)."},
        {"title": "Dividing by Measured Value in `% Error`", "work": "Measured `80`, exact `100 \u21d2 20/80 = 25%` error.", "prompt": "Which value goes in the denominator?", "fix": "Exact value `v_E`: `|80 - 100|/100 = 20%`."},
        {"title": "Premature Rounding in Multi-Step Calculations", "work": "Rounding `1/3 \u2248 0.3` on Step 1 before multiplying by `6,000` (`1,800` instead of `2,000`!).", "prompt": "How much error did early rounding inject?", "fix": "Keep exact fractions/unrounded memory until the final answer line."},
        {"title": "Forgetting Months \u2192 Years in Simple Interest", "work": "`$1,000` at `6%` p.a. for `9` months: `I = 1000 \u00d7 0.06 \u00d7 9 = $540`!", "prompt": "Is `9` months `9` years?", "fix": "`t = 9/12 = 0.75` years `\u21d2 I = $45`."},
        {"title": "Computing `% Profit` Over Selling Price Instead of Cost Price", "work": "Bought `$40`, sold `$50 \u21d2 10/50 = 20%` profit.", "prompt": "What is the base of profit/loss?", "fix": "Cost price `$40`: `(10/40)\u00d7100% = 25%` profit."},
        {"title": "`(-2)^{-2} = -1/4`", "work": "Dropped brackets around `-2`: `-1/2^2 = -1/4`.", "prompt": "Compare `(-2)^{-2}` vs `-2^{-2}`.", "fix": "`(-2)^{-2} = 1/((-2)^2) = +1/4`."},
    ],
    "challenge_spotlight": {
        "title": "Two Bikes Sold at `$300` Each: Profit or Loss?",
        "problem": "A shop sells Bike A for `$300` at a **`25%` profit** and Bike B for `$300` at a **`25%` loss**. Did the shop break even overall, or make a net profit or loss?",
        "hint": "Use reverse percentages to recover the two original cost prices `CP_A` and `CP_B`!",
        "solution_outline": "`CP_A = 300 \u00f7 1.25 = $240`; `CP_B = 300 \u00f7 0.75 = $400`. Total cost `= $640`, total revenue `= $600 \u21d2` **net loss of `$40`** (`6.25%` loss)!",
    },
    "applications_title": "Taxation & Accounting, Experimental Lab Error, Micro-Finance & Retail Pricing",
    "idu": ("Individuals & Societies (Economics & Consumer Literacy)", "Auditing VAT invoices, inflation indices, and predatory monthly vs annual interest rates."),
    "service": "Running a student-led financial-literacy workshop on discounts, hidden fees, and simple vs compound borrowing.",
    "rubrics": default_rubrics(3, "Pre-VAT Audit & Micro-Credit Interest Analysis"),
    "summary": [
        "`a^{-n} = 1/a^n` and `(a/b)^{-n} = (b/a)^n` (`a, b \u2260 0`).",
        "Leading zeros are never significant; `% Error = (|v_A - v_E| / |v_E|) \u00d7 100%`.",
        "Reverse percentage: `Original = New \u00f7 Multiplier` (never add/subtract `%` of the new value!).",
        "Simple interest: `I = Prt / 100` (`t` in years matching annual rate `r%`).",
    ],
    "glossary": [
        ("Rational number", "Number of form `p/q` (`p, q \u2208 \u2124, q \u2260 0`); decimal terminates or recurs."),
        ("Negative exponent", "`a^{-n} = 1/a^n`, representing repeated division (`n` reciprocal factors)."),
        ("Percentage error", "`(|Approx - Exact| / |Exact|) \u00d7 100%`."),
        ("Reverse percentage", "Dividing a post-change value by its multiplier `1 \u00b1 r/100` to find the original `100%` base."),
        ("Simple interest", "Linear interest `I = Prt/100` paid solely on initial principal `P`."),
        ("Principal (`P`)", "Initial sum of money invested or borrowed."),
    ],
    "reflections": [
        "Why did the `$300` bike puzzle produce a `$40` loss instead of `$0` break-even?",
        "How does `a^{-n} = 1/a^n` demonstrate the power of extending index patterns consistently?",
        "Why do scientists report `% error` rather than raw error alone when comparing a `2 cm` cell to a `2 km` bridge?",
        "How will numerical index laws carry directly into algebraic variables in Chapter 5?",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
