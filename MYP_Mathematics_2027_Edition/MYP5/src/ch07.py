"""MYP Mathematics 5 — Chapter 07: Number Sequences: Arithmetic, Quadratic, Geometric and Financial Recurrences."""
import diagrams as D
from qgen_myp5 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table

SPEC = {
    "num": 7,
    "branch": "Algebra",
    "unit_title": "Explicit & Recursive Generalisation, Difference/Ratio Proofs & Sequences in Finance",
    "title": "Number Sequences: Arithmetic, Quadratic, Geometric and Financial Recurrences",
    "kicker": "ALGEBRA  \u00b7  STANDARD & [EXTENDED]  \u00b7  SEQUENCES, RECURRENCES & FINANCE",
    "key_concept": "Relationships",
    "related_concepts": "Patterns, Generalization, Models",
    "global_context": "Fairness and development",
    "exploration": "human capability and development",
    "soi": "Generalizing discrete difference and ratio patterns into explicit and recursive models reveals long-term growth relationships for human capability and development.",
    "factual": "How do arithmetic, quadratic (`2a, 3a+b, a+b+c`), geometric, and affine recurrence (`u_{n+1} = r u_n + d`) sequences generate closed-form rules?",
    "conceptual": "Why does taking finite differences reduce polynomial degree by one at each stage while leaving geometric exponential patterns self-similar?",
    "debatable": "Should consumer loan contracts be legally required to display multi-year geometric recurrence tables alongside headline monthly payments?",
    "concept_link": "Finite-difference and ratio **patterns** yield explicit **generalizations**, linking discrete **relationships** to long-horizon financial and biological **models**.",
    "gc_link": "Anchored in **Fairness and development** (*human capability and development*), understanding compounding debt versus steady savings builds lifelong financial resilience.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (Criterion B progression: Predict \u2192 Generalise \u2192 Verify \u2192 Prove/Justify!) & Self-management",
    "intro": (
        "Before summing infinite series in Chapter 8, how do we **predict, generalise, verify, and deductively prove** "
        "the `n`th-term law `u_n` of **any** structured sequence—the heart of **Task 2 (`Criterion B: Investigating Patterns`)** "
        "on the MYP 5 eAssessment?! Chapter 7 develops **explicit vs recursive sequence definitions**, **linear/arithmetic "
        "sequences (`u_n = u_1 + (n-1)d`)**, **quadratic sequences (`u_n = an^2 + bn + c` via constant second differences `2a`)**, "
        "**geometric sequences (`u_n = u_1 r^{n-1}`)**, and **sequences in finance** (simple interest, compound growth, "
        "real-terms inflation, and reducing-balance depreciation)."
    ),
    "objectives": [
        "Distinguish **explicit (`position-to-term`)** formulae `u_n = f(n)` (`n \u2208 Z^+`) from **recursive (`term-to-term`)** relations `u_{n+1} = g(u_n)` with initial seed `u_1`.",
        "Derive, apply, and **prove** general rules for **arithmetic (linear) sequences** `u_n = u_1 + (n - 1)d` (`constant first difference d`).",
        "Identify, derive, verify, and **justify** `u_n = an^2 + bn + c` for **quadratic sequences** (`constant second difference \u0394^2 = 2a`).",
        "Derive and solve **geometric sequence** models `u_n = u_1 r^{n-1}` (`using logarithms [EXTENDED] or technology for threshold index n`).",
        "Model **financial sequences**: simple-interest arithmetic growth vs compound-interest, inflation, and depreciation geometric sequences (`[EXTENDED]` affine loan recurrences `u_{n+1} = r u_n - M`).",
    ],
    "prior": "MYP 4 Chapter 9 (Introductory sequence rules) & MYP 5 Chapter 3 (Exponential equations & `[EXTENDED]` logarithms)",
    "warmup_diag": lambda c, x, y, w, h: D.tile_pattern(c, x, y, w, h, base=2, add=4, stages=3, title="Stage"),
    "warmup_diag_h": 56,
    "explore": {
        "title": "Why Does Every Quadratic `an^2 + bn + c` Have Constant SECOND Difference Equal to `2a`?!",
        "intro": "Compute `u_1, u_2, u_3, u_4` symbolically for ANY quadratic `u_n = an^2 + bn + c`:",
        "steps": [
            "`u_1 = a + b + c`;   `u_2 = 4a + 2b + c`;   `u_3 = 9a + 3b + c`;   `u_4 = 16a + 4b + c`.",
            "Take **first differences `\u0394_n = u_{n+1} - u_n`**: `\u0394_1 = 3a + b`, `\u0394_2 = 5a + b`, `\u0394_3 = 7a + b` (`c` vanished, and `\u0394_n` is arithmetic!).",
            "Take **second differences `\u0394^2 = \u0394_{n+1} - \u0394_n`**: `(5a + b) - (3a + b) = 2a`, and `(7a + b) - (5a + b) = 2a` (`b` vanished too—leaving **constant `2a`** for ALL `n`!)!",
        ],
        "conjecture": "Three anchor equations read `a, b, c` straight off the difference table: **`2a = \u0394^2`**, **`3a + b = u_2 - u_1`**, and **`a + b + c = u_1`**!",
    },
    "sections": [
        {
            "num": "7.1",
            "title": "Explicit vs Recursive Sequences & The Criterion B Proof Ladder",
            "crit": "B, C",
            "paragraphs": [
                "A **sequence** is a function whose domain is the positive integers `Z^+ = {1, 2, 3, \u2026}`, mapping position `n` to term `u_n`:\n"
                "\u2022 **Explicit (`closed-form`) formula:** computes any term directly from `n` (e.g., `u_n = 3n^2 - 1 \u21d2 u_{50} = 7499` in one step).\n"
                "\u2022 **Recursive (`inductive`) relation:** specifies seed(s) `u_1` (or `u_1, u_2`) and transition law `u_{n+1} = g(u_n)` (e.g., Fibonacci `F_1 = 1, F_2 = 1, F_{n+2} = F_{n+1} + F_n`).\n"
                "**MYP 5 Criterion B Proof Standard:** Testing `n = 1, 2, 3, 4` **verifies** a rule on examples (`Level 5–6`), whereas **proving/justifying** (`Level 7–8`) requires an algebraic or geometric structure argument showing why `u_{n+1} - u_n` (or the diagram's `n`th construction) obeys your formula for **every integer `n \u2265 1`**!",
            ],
            "key_terms": [
                ("Explicit rule `u_n`", "Direct position-to-term formula expressing `u_n` as a function of `n`."),
                ("Recurrence relation", "Step-by-step rule linking `u_{n+1}` to preceding terms plus at least one initial condition."),
            ],
        },
        {
            "num": "7.2",
            "title": "Arithmetic (Linear) Sequences `u_n = u_1 + (n - 1)d` & Arithmetic Means",
            "crit": "A, B, C",
            "paragraphs": [
                "A sequence is **arithmetic** iff `u_{n+1} - u_n = d` is **constant** (`d > 0` increasing, `d < 0` decreasing). Stepping `(n - 1)` jumps of `d` from `u_1` proves:\n"
                "**`u_n = u_1 + (n - 1)d = dn + (u_1 - d)`** (`a discrete straight line of gradient d`!).\n"
                "Three consecutive terms `x, y, z` are in arithmetic progression iff `y - x = z - y \u21d4` **`y = (x + z) / 2`** (**arithmetic mean**). More generally, if `u_p` and `u_q` are known (`p \u2260 q`), **`d = (u_q - u_p) / (q - p)`** immediately!",
            ],
        },
        {
            "num": "7.3",
            "title": "Quadratic Sequences `u_n = an^2 + bn + c` & Second-Difference Proofs",
            "crit": "A, B, C",
            "paragraphs": [
                "When first differences `\u0394_1, \u0394_2, \u0394_3` are linear and **second differences `\u0394^2` are constant (`\u2260 0`)**, the sequence is **quadratic `u_n = an^2 + bn + c`**:\n"
                "1. Solve **`2a = \u0394^2`** for `a`.\n"
                "2. Either subtract `an^2` from `u_n` (`leaving linear residual bn + c`!) OR solve **`3a + b = u_2 - u_1`** and **`a + b + c = u_1`**.\n"
                "3. **Always verify** on `u_4` (or `u_5`) — a `n`-value not used in the `3` equations!\n"
                "Classic benchmark: **triangular numbers** `T_n = 1, 3, 6, 10, 15, \u2026` have `\u0394^2 = 1 \u21d2 a = 1/2`, giving **`T_n = n(n + 1) / 2 = (1/2)n^2 + (1/2)n`**!",
            ],
            "table": {
                "head": ["Index `n`", "`1`", "`2`", "`3`", "`4`", "Symbolic Anchor"],
                "rows": [
                    ["Term `u_n`", "`a + b + c`", "`4a + 2b + c`", "`9a + 3b + c`", "`16a + 4b + c`", "`a + b + c = u_1`"],
                    ["1st Diff `\u0394`", "`3a + b`", "`5a + b`", "`7a + b`", "—", "`3a + b = u_2 - u_1`"],
                    ["2nd Diff `\u0394^2`", "`2a`", "`2a`", "—", "—", "`2a = \u0394^2`"],
                ],
                "caption": "Symbolic difference table proving the three anchor formulas for u_n = an^2 + bn + c.",
            },
        },
        {
            "num": "7.4",
            "title": "Geometric Sequences `u_n = u_1 r^{n-1}` & Multiplicative Thresholds",
            "crit": "A, B, C",
            "paragraphs": [
                "A sequence with non-zero terms is **geometric** iff `u_{n+1} / u_n = r` (`r \u2260 0`) is **constant**:\n"
                "**`u_n = u_1 r^{n-1}`**.\n"
                "\u2022 `r > 1`: unbounded exponential growth (`if u_1 > 0`).     \u2022 `0 < r < 1`: monotonic decay toward `0`.\n"
                "\u2022 `r < 0`: **alternating signs** (`+, -, +, -`, oscillating!).\n"
                "Three positive terms `x, y, z` are in geometric progression iff `y / x = z / y \u21d4 y^2 = xz \u21d4` **`y = \u00b1\u221a(xz)`** (**geometric mean** — watch BOTH `+` and `-` signs if `r` can be negative!).",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.growth_curve(c, x, y, w, h, p0=100, rate=0.45, years=6, label="Geometric u_n vs Arithmetic"),
                "h": 56,
                "cap": "Multiplicative geometric sequences u_1 r^(n-1) overtake any additive arithmetic sequence u_1 + (n-1)d.",
            },
        },
        {
            "num": "7.5",
            "title": "Sequences in Finance: Compound Interest, Depreciation & `[EXTENDED]` Loan Recurrences",
            "crit": "A, D",
            "paragraphs": [
                "**Index Off-by-One Alert in Finance!** If `V_0 = P` is the initial deposit at **time `0` years (`before Year 1 finishes`)**, then after **`t` full years**:\n"
                "\u2022 **Simple interest (`arithmetic`):** `V_t = P + t(P r) = P(1 + rt)` (`adds constant d = Pr each year`).\n"
                "\u2022 **Compound interest (`geometric`):** **`V_t = P(1 + i / (100k))^{kt}`** (`i%` nominal rate compounded `k` times/yr; notice `V_t` is the **`(t + 1)`th** term `u_{t+1}` if `u_1 = V_0`!).\n"
                "\u2022 **Reducing-balance depreciation:** **`V_t = P(1 - i / 100)^t`**.\n"
                "\u2022 **`[EXTENDED]` Coupled Affine Recurrence (`Loans / Harvesting`):** `B_{t+1} = R \u00b7 B_t - M` (`R = 1 + i`, repayment `M`) has equilibrium fixed point `B_{eq} = M / (R - 1)` and closed form **`B_t = B_{eq} + (B_0 - B_{eq}) R^t`**!",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Finding `u_1, d` & Membership From Two Distant Arithmetic Terms",
            "problem": "In an arithmetic sequence, `u_5 = 23` and `u_{12} = 65`. Find (a) `d` and `u_1`, (b) `u_{30}`, and (c) whether `200` is a term of the sequence.",
            "steps": [
                ("Use `7` steps from `u_5` to `u_{12}`", "(a) `d = (65 - 23) / (12 - 5) = 42 / 7 = 6`; `u_1 = 23 - 4(6) = -1` (`so u_n = 6n - 7`)"),
                ("Evaluate `u_{30}` & test `6n - 7 = 200` for `n \u2208 Z^+`!", "(b) `u_{30} = 6(30) - 7 = 173`; (c) `6n = 207 \u21d2 n = 34.5 \u2209 Z^+` — **NO, `200` is not in the sequence** (`u_{34} = 197, u_{35} = 203`)!"),
            ],
            "answer": "(a) `d = 6, u_1 = -1`; (b) `u_{30} = 173`; (c) No (`n = 34.5 \u2209 Z^+`)",
            "check": "Membership ALWAYS requires `n` to be a **positive integer `n \u2208 {1, 2, 3, \u2026}`**!",
        },
        {
            "title": "Deriving, Verifying & Structurally Proving a Quadratic Sequence (`Criterion B`)",
            "problem": "Hexagonal truss stage `n` uses `u_1 = 6, u_2 = 15, u_3 = 28, u_4 = 45` steel rods (`composed of 2n^2 diagonal struts + (3n + 1) perimeter chords`). Derive `u_n`, verify on `n = 4`, and justify structurally.",
            "steps": [
                ("Compute 1st & 2nd differences", "`\u0394: 9, 13, 17` `\u2192 \u0394^2 = 4` (`constant!`) `\u21d2 2a = 4 \u21d2 a = 2`; `3(2) + b = 9 \u21d2 b = 3`; `2 + 3 + c = 6 \u21d2 c = 1 \u21d2 u_n = 2n^2 + 3n + 1`"),
                ("Verify on `n = 4` & justify structurally", "`u_4 = 2(16) + 3(4) + 1 = 45` (`matches given 45 \u2713!`); structurally, stage `n` builds two `n \u00d7 n` rhombi (`2n^2` struts) framed by `3` rails of length `n` plus `1` end-cap (`3n + 1`), summing to `2n^2 + 3n + 1` for all `n \u2208 Z^+`!"),
            ],
            "answer": "`u_n = 2n^2 + 3n + 1 = (2n + 1)(n + 1)`",
            "check": "Notice `u_1 = 3\u00d72 = 6, u_2 = 5\u00d73 = 15, u_3 = 7\u00d74 = 28, u_4 = 9\u00d75 = 45` \u2713!",
        },
        {
            "title": "Geometric Sequence With Two Possible Signs for `r`!",
            "problem": "In a geometric sequence of real numbers, `u_2 = 12` and `u_4 = 108`. Find ALL possible values of `r` and `u_7`.",
            "steps": [
                ("Divide `u_4 / u_2 = r^2`!", "`r^2 = 108 / 12 = 9 \u21d2 r = +3` OR **`r = -3`** (`even power admits BOTH signs!`)"),
                ("Evaluate `u_7 = u_4 \u00b7 r^3` for each branch", "If `r = +3`: `u_7 = 108(27) = 2916`; if `r = -3`: `u_7 = 108(-27) = -2916`!"),
            ],
            "answer": "`r = 3 \u21d2 u_7 = 2916`, OR `r = -3 \u21d2 u_7 = -2916`",
            "check": "Sequence 1: `4, 12, 36, 108, \u2026`; Sequence 2: `-4, 12, -36, 108, \u2026` — both satisfy `u_2 = 12, u_4 = 108`!",
        },
        {
            "title": "Algebraic Parameter `k` For Consecutive Geometric Terms",
            "problem": "The expressions `k - 1`, `2k + 2`, and `7k + 1` are consecutive terms of a geometric sequence with `r > 0`. Find `k` and common ratio `r`.",
            "steps": [
                ("Set equal ratios `(2k + 2)/(k - 1) = (7k + 1)/(2k + 2)`", "`(2k + 2)^2 = (k - 1)(7k + 1) \u21d2 4k^2 + 8k + 4 = 7k^2 - 6k - 1`"),
                ("Solve quadratic & check `r > 0`", "`3k^2 - 14k - 5 = (3k + 1)(k - 5) = 0 \u21d2 k = 5` (`terms 4, 12, 36 \u21d2 r = 3 > 0 \u2713`; whereas `k = -1/3` gives `-4/3, 4/3, -4/3 \u21d2 r = -1 < 0`, rejected!)."),
            ],
            "answer": "`k = 5`, `r = 3`",
            "check": "Testing `r > 0` eliminated the alternating `r = -1` root cleanly!",
        },
        {
            "title": "`[EXTENDED]` First Term Crossing a Threshold via Logarithms",
            "problem": "For geometric sequence `u_n = 5 \u00d7 (1.25)^{n-1}`, find the smallest integer `n` for which `u_n > 1000`.",
            "steps": [
                ("Isolate `(1.25)^{n-1} > 200` & apply `ln`", "`(n - 1) ln(1.25) > ln(200) \u21d2 n - 1 > ln(200) / ln(1.25) \u2248 23.74`"),
                ("Add `1` & round UP to next integer", "`n > 24.74 \u21d2 n = 25`"),
            ],
            "answer": "`n = 25` (`u_{24} \u2248 847.0`, `u_{25} \u2248 1058.8 > 1000`)",
            "check": "Watch `n - 1` vs `n`: forgetting `+1` gives `n = 24` (`847 < 1000`)!",
        },
        {
            "title": "Compound Depreciation & Real-Terms Purchasing Power",
            "problem": "A CNC delivery van costs `$48,000` new (`t = 0`) and depreciates by `15%` per year (`V_t = 48000(0.85)^t`). Find (a) its value after `5` years (`nearest $10`) and (b) after how many complete years its value first falls below `$15,000`.",
            "steps": [
                ("Evaluate `V_5` (`multiplier r = 1 - 0.15 = 0.85`)", "(a) `V_5 = 48000 \u00d7 0.85^5 \u2248 $21,297.86 \u2248 $21,300` (`nearest $10`)"),
                ("Solve `48000(0.85)^t < 15000` (`ln 0.85 < 0 flips < to >`!)", "(b) `0.85^t < 5/16 \u21d2 t > ln(5/16) / ln(0.85) \u2248 7.16 \u21d2 t = 8` complete years!"),
            ],
            "answer": "(a) `$21,300`; (b) `8` years (`V_7 \u2248 $15,388 > $15,000`, `V_8 \u2248 $13,080 < $15,000`)",
            "check": "Notice `V_5` uses power `5` (`NOT 4`!) because `$48,000` is `V_0` at `t = 0`!",
        },
        {
            "title": "`[EXTENDED]` Coupled Affine Loan Recurrence `B_{t+1} = 1.05 B_t - 1200`",
            "problem": "A `$10,000` micro-enterprise loan accrues `5%` annual interest and deducts `$1200` at the end of each year: `B_0 = 10000`, `B_{t+1} = 1.05 B_t - 1200`. Find `B_1, B_2, B_3` (`nearest cent`) and the equilibrium fixed point `B_{eq}`.",
            "steps": [
                ("Iterate year by year", "`B_1 = 10500 - 1200 = $9300.00`; `B_2 = 1.05(9300) - 1200 = $8565.00`; `B_3 = 1.05(8565) - 1200 = $7793.25`"),
                ("Solve `B_{eq} = 1.05 B_{eq} - 1200`", "`0.05 B_{eq} = 1200 \u21d2 B_{eq} = $24,000` (`since B_0 = 10,000 < 24,000, repayments exceed interest and pay the loan down!`)"),
            ],
            "answer": "`B_1 = $9300.00, B_2 = $8565.00, B_3 = $7793.25`; `B_{eq} = $24,000`",
            "check": "Closed form `24000 + (10000 - 24000)(1.05)^3 = 24000 - 14000(1.157625) = $7793.25` \u2713!",
        },
    ],
    "challenge_spotlight": {
        "title": "Simultaneous Arithmetic & Geometric Triples!",
        "problem": "Three distinct numbers `a, b, c` form an **arithmetic** sequence in the order `a, b, c` (`sum = 18`), while `a, b, c + 3` form a **geometric** sequence! Find all possible triples `(a, b, c)`.",
        "hint": "From `a + b + c = 18` and `a + c = 2b`, you know `3b = 18 \u21d2 b = 6` immediately! Write `a = 6 - d, c = 6 + d`!",
        "solution_outline": "With `b = 6`, geometric `(6 - d), 6, (9 + d)` satisfies `6^2 = (6 - d)(9 + d) \u21d2 36 = 54 - 3d - d^2 \u21d2 d^2 + 3d - 18 = (d + 6)(d - 3) = 0`. Since `d \u2260 0`, `d = 3 \u21d2 (3, 6, 9)` (`GP: 3, 6, 12`) or `d = -6 \u21d2 (12, 6, 0)` (`GP: 12, 6, 3`)!",
    },
    "mispractices": [
        {"title": "Using `u_1 + nd` Instead of `u_1 + (n - 1)d`!", "work": "Computed `u_{10} = 4 + 10(3) = 34` when `u_1 = 4, d = 3`.", "prompt": "Test `n = 1`: `4 + 1(3) = 7 \u2260 4`!", "fix": "Reaching `u_n` from `u_1` takes `(n - 1)` jumps: `u_{10} = 4 + 9(3) = 31`."},
        {"title": "Setting `a = \u0394^2` Instead of `2a = \u0394^2` in Quadratic Sequences!", "work": "Found second difference `6`, wrote `u_n = 6n^2 + \u22ef`.", "prompt": "Second difference of `an^2` is **`2a`**, NOT `a`!", "fix": "`2a = 6 \u21d2 a = 3` (`so u_n = 3n^2 + bn + c`)."},
        {"title": "Forgetting the Negative Common Ratio When `r^{even} = k`!", "work": "From `u_2 = 12, u_4 = 108`, wrote `r^2 = 9 \u21d2 r = 3` only.", "prompt": "`(-3)^2 = +9` too!", "fix": "Always keep `r = \u00b13` unless the problem explicitly restricts `r > 0` or specifies odd-indexed signs."},
        {"title": "Off-by-One Finance Trap (`V_5 = P r^4` vs `P r^5`)!", "work": "After `5` years from `V_0 = P`, computed `P(1.04)^4`.", "prompt": "At `t = 1` year, you already multiplied by `1.04^1`!", "fix": "Initial principal at `t = 0` is `V_0 = u_1`, so after `t` full years `V_t = u_{t+1} = P r^t` (`exponent t, not t - 1`!)."},
        {"title": "Claiming `4` Examples 'Prove' a Criterion B Formula!", "work": "'Since `u_n` works for `n = 1, 2, 3, 4`, the formula is proved for all `n`.'", "prompt": "`(n-1)(n-2)(n-3)(n-4) + 2n` matches `2n` at `n = 1..4` then jumps to `34` at `n = 5`!", "fix": "Examples **verify**; **proof** requires an algebraic/geometric derivation valid for general `n`."},
        {"title": "Forgetting to Flip `<` When Dividing by `ln(0.85) < 0`!", "work": "`t \u00b7 ln(0.85) < ln(5/16) \u21d2 t < 7.16`.", "prompt": "For `0 < b < 1`, `ln(b)` is **negative**!", "fix": "Dividing an inequality by negative `ln(0.85)` reverses `<` to `>`: `t > 7.16 \u21d2 t = 8`."},
        {"title": "Accepting Fractional `n = 34.5` as a Valid Sequence Term!", "work": "Concluded `200` is the `34.5`th term.", "prompt": "Sequence indices belong strictly to `Z^+ = {1, 2, 3, \u2026}`!", "fix": "`n \u2209 Z^+` proves `200` does NOT appear in the sequence."},
        {"title": "Subtracting `15%` Five Times (`1 - 5 \u00d7 0.15 = 0.25`) for Compound Depreciation!", "work": "Computed `$48,000 \u00d7 (1 - 0.75) = $12,000`.", "prompt": "After `7` years that linear formula would make the van worth **negative** money!", "fix": "Reducing-balance depreciation multiplies by `(1 - 0.15)^5 = 0.85^5 \u2248 0.4437`."},
    ],
    "idu": ("Economics & Public Policy", "Thomas Malthus compared linear arithmetic agricultural growth against geometric population growth; modern central banks model wage-price inflation spirals and pension sustainability via coupled recurrences."),
    "service": "Build a youth financial-literacy calculator comparing high-APR payday/credit-card debt (`geometric r = 1.24`) against cooperative savings (`r = 1.05`) for a school Personal or Community workshop.",
    "summary": [
        "**Explicit vs recursive:** `u_n = f(n)` (`n \u2208 Z^+`) jumps directly to term `n`; `u_{n+1} = g(u_n)` steps iteratively from `u_1`.",
        "**Arithmetic (linear):** Constant 1st difference `d`; **`u_n = u_1 + (n - 1)d`**; arithmetic mean `y = (x + z)/2`.",
        "**Quadratic:** Constant 2nd difference `\u0394^2`; **`u_n = an^2 + bn + c`** with **`2a = \u0394^2`**, **`3a + b = u_2 - u_1`**, **`a + b + c = u_1`**.",
        "**Geometric:** Constant ratio `r \u2260 0`; **`u_n = u_1 r^{n-1}`**; geometric mean `y = \u00b1\u221a(xz)`.",
        "**Sequences in finance:** Simple interest `V_t = P(1 + rt)` (`arithmetic`); compound growth/depreciation `V_t = P(1 \u00b1 i)^t` (`geometric`, exponent `t` after `t` full years!).",
    ],
    "glossary": [
        ("Sequence", "Ordered list of numbers defined as a function `u : Z^+ \u2192 R`."),
        ("Explicit formula", "Closed-form expression giving `u_n` directly in terms of index `n`."),
        ("Recurrence relation", "Equation defining `u_{n+1}` from one or more preceding terms plus initial condition(s)."),
        ("Arithmetic sequence", "Linear sequence with constant common difference `d = u_{n+1} - u_n`."),
        ("Quadratic sequence", "Polynomial degree-2 sequence `an^2 + bn + c` with constant non-zero second difference `2a`."),
        ("Geometric sequence", "Multiplicative sequence with constant non-zero common ratio `r = u_{n+1} / u_n`."),
        ("Arithmetic mean", "Middle value `(x + z)/2` of three terms in arithmetic progression."),
        ("Geometric mean", "Proportional middle value `\u00b1\u221a(xz)` satisfying `y^2 = xz`."),
        ("Reducing-balance depreciation", "Geometric asset decay `V_t = P(1 - i/100)^t`."),
        ("Fixed point (`equilibrium`)", "Steady-state value `B_{eq}` satisfying `B_{eq} = g(B_{eq})` so `B_{t+1} = B_t`."),
    ],
    "reflections": [
        "Conceptual: Why does taking first differences of a polynomial sequence act like a discrete derivative (`reducing degree by 1`)?",
        "Debatable: Should predatory high-interest consumer loans be required by law to display geometric sequence tables over `5` and `10` years?",
        "Look Ahead: Chapter 8 sums these exact arithmetic and geometric sequences into finite series `S_n`, sigma notation `\u03a3`, and infinite convergent sums `S_\u221e`!",
    ],
}

QP = build_chapter_qpack(7, n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
