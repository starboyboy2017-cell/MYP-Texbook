"""MYP Mathematics 4 — Chapter 09: Arithmetic, Quadratic and Geometric Sequences."""
import diagrams as D
from qgen_myp4 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 9,
    "branch": "Algebra",
    "unit_title": "Discrete Growth Laws, Difference Operators & Recurrence Systems",
    "title": "Arithmetic, Quadratic and Geometric Sequences",
    "kicker": "ALGEBRA  \u00b7  STANDARD & [EXTENDED]  \u00b7  ARITHMETIC, QUADRATIC, GEOMETRIC & RECURSIVE",
    "key_concept": "Relationships",
    "related_concepts": "Patterns, Generalization, Change",
    "global_context": "Globalization and sustainability",
    "exploration": "population and demography",
    "soi": "Generalizing arithmetic, quadratic, and geometric patterns clarifies how additive, accelerating, and compounding relationships of change shape demographic futures.",
    "factual": "How are explicit and recursive formulas derived for arithmetic (`u_1 + (n-1)d`), quadratic (`an^2 + bn + c`), and geometric (`u_1 r^{n-1}`) sequences?",
    "conceptual": "Why must any geometric sequence with `r > 1` eventually overtake every linear and quadratic generalization no matter how small its starting term?",
    "debatable": "Does Malthus's comparison between geometric population growth and arithmetic resource growth remain relevant to modern global demography?",
    "concept_link": "Difference and ratio **patterns** drive explicit `n`th-term **generalizations**, contrasting linear, polynomial, and exponential **relationships** of **change**.",
    "gc_link": "Anchored in **Globalization and sustainability** (*population and demography*), recurrence models project urbanisation, resource demand, and ecological carrying capacity.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (explicit `u_n` vs recursive `u_{n+1}` models) & Critical-thinking (Malthusian growth comparison)",
    "intro": (
        "Sequences are functions whose domain is the positive integers `\u2124^+ = {1, 2, 3, \u2026}`! Building on MYP 3 "
        "Chapter 6, Chapter 9 unifies **arithmetic (`u_n = u_1 + (n - 1)d`)**, **quadratic (`u_n = an^2 + bn + c`)**, "
        "and **geometric (`u_n = u_1 r^{n - 1}`)** sequences—solving simultaneous/algebraic parameter puzzles, "
        "introducing **`[EXTENDED]` affine recurrence relations (`u_{n+1} = p u_n + q` & equilibrium fixed points)**, "
        "and proving **long-run growth dominance**."
    ),
    "objectives": [
        "Use `u_n = u_1 + (n - 1)d` and simultaneous equations to recover `u_1, d`, or term index `n` in arithmetic sequences.",
        "Derive `u_n = an^2 + bn + c` via second differences (`2a`, `3a + b = u_2 - u_1`, `a + b + c = u_1`).",
        "Use `u_n = u_1 r^{n - 1}` (including alternating `r < 0` and algebraic consecutive terms `x - a, x, x + b`) in geometric sequences.",
        "**`[EXTENDED]`** Analyse **affine & coupled recurrences** `u_{n+1} = p u_n + q` (including fixed-point equilibrium `L = pL + q`) and compare growth orders.",
    ],
    "prior": "MYP 3 Chapter 8 (Introductory second differences & geometric ratio) and MYP 4 Chapters 3 & 6 (Exponentials & quadratics)",
    "warmup_diag": lambda c, x, y, w, h: D.tile_pattern(c, x, y, w, h, base=2, add=3, stages=4, title="Term n"),
    "warmup_diag_h": 58,
    "explore": {
        "title": "Arithmetic Mean vs Geometric Mean: Why Does `u_2` Sit Halfway vs Square-Root?!",
        "intro": "Suppose `u_1 = 4` and `u_3 = 36` (`both positive`). Find the middle term `u_2` if the sequence is `(a)` arithmetic vs `(b)` geometric!",
        "steps": [
            "**Arithmetic:** `u_2 - 4 = 36 - u_2 \u21d2 2u_2 = 40 \u21d2 u_2 = (4 + 36)/2 = 20` (**Arithmetic Mean**!).",
            "**Geometric:** `u_2 / 4 = 36 / u_2 \u21d2 u_2^2 = 144 \u21d2 u_2 = \u00b112` (**Geometric Mean** `\u221a(4 \u00d7 36) = 12`, **OR `-12`** if `r = -3`!).",
            "Notice `12 < 20`: prove `(a + b)/2 - \u221a(ab) = (\u221aa - \u221ab)^2 / 2 \u2265 0` (**AM–GM Inequality**!)!",
        ],
        "conjecture": "For any `a, b > 0`, **Arithmetic Mean `(a+b)/2 \u2265` Geometric Mean `\u221a(ab)`**, with equality iff `a = b`—and in a geometric sequence with even gap (`u_1` to `u_3`), **`r` can be positive OR negative**!",
    },
    "sections": [
        {
            "num": "9.1",
            "title": "Arithmetic Sequences (`u_n = u_1 + (n - 1)d`) & Simultaneous Recovery",
            "Badge": "CRITERION A, C  \u2666  PATTERNS  \u2666  LINEAR DIFFERENCES",
            "paragraphs": [
                "Jumping from `u_p` to `u_q` takes `(q - p)` steps of `d`: **`u_q - u_p = (q - p)d \u21d2 d = (u_q - u_p)/(q - p)`**—exact slope of a line! To test whether `K` is a term of `u_n`, solve `u_1 + (n - 1)d = K`: `K` belongs to the sequence **if and only if `n` is a positive integer (`n \u2208 \u2124^+`)**!",
            ],
            "key_terms": [
                ("Explicit (`deductive`) rule", "Formula `u_n = f(n)` computing the `n`-th term directly from `n`."),
                ("Recursive (`inductive`) rule", "Relation `u_{n+1} = g(u_n)` + seed `u_1` generating terms step-by-step."),
            ],
        },
        {
            "num": "9.2",
            "title": "Quadratic Sequences (`u_n = an^2 + bn + c`) — Two Fast Methods",
            "Badge": "CRITERION A, B  \u2666  GENERALIZATION  \u2666  SECOND DIFFERENCES",
            "paragraphs": [
                "Since `u_1 = a + b + c`, `u_2 = 4a + 2b + c`, `u_3 = 9a + 3b + c`, first differences begin **`3a + b, 5a + b, \u2026`** and constant second difference equals **`2a`**! Either:\n"
                "\u2022 **Subtract `an^2`:** subtract `an^2` from each term to leave a simple linear sequence `bn + c`; OR\n"
                "\u2022 **Anchor Trio:** solve `2a = \u0394^2` \u2192 `3a + b = u_2 - u_1` \u2192 `a + b + c = u_1` in `10` seconds!",
            ],
        },
        {
            "num": "9.3",
            "title": "Geometric Sequences (`u_n = u_1 r^{n - 1}`) & Sign Parity",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  CONSTANT RATIO",
            "paragraphs": [
                "Jumping from `u_p` to `u_q` multiplies by `r^{q - p}`: **`u_q / u_p = r^{q - p}`**! Watch the exponent parity:\n"
                "\u2022 **Odd power** (`u_5 / u_2 = r^3 = -8 \u21d2 r = -2`): **one** unique real ratio `r`.\n"
                "\u2022 **Even power** (`u_5 / u_1 = r^4 = 81 \u21d2 r = \u00b13`): **TWO valid real ratios** (`+3` and `-3`) unless all terms are stated positive!",
            ],
        },
        {
            "num": "9.4",
            "title": "`[EXTENDED]` Affine Recurrences (`u_{n+1} = p u_n + q`) & Growth Dominance",
            "Badge": "CRITERION B, D  \u2666  MODELS  \u2666  [EXTENDED]",
            "paragraphs": [
                "Drug dosing (`50%` cleared daily `+ 100 mg` morning tablet: `u_{n+1} = 0.5 u_n + 100`), stocked fish lakes, and Chapter 2 loan balances all obey **`u_{n+1} = p u_n + q`**! When `|p| < 1`, the sequence converges to a **long-run steady-state equilibrium `L`** found by setting `u_{n+1} = u_n = L`: **`L = pL + q \u21d2 L = q / (1 - p)`** (`for 0.5L + 100 = L \u21d2 L = 200 mg`)!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.growth_curve(c, x, y, w, h, p0=10, rate=0.55, years=7, label="Geometric >> Quadratic >> Linear"),
                "h": 58,
                "cap": "[EXTENDED] Any geometric sequence with r > 1 eventually overtakes every polynomial an^k.",
            },
        },
    ],
    "worked_examples": [
        {
            "title": "Recovering an Arithmetic Sequence & First Negative Term",
            "problem": "An arithmetic sequence has `u_5 = 43` and `u_{12} = 15`. Find `d`, `u_1`, and the index `n` of the **first negative term**.",
            "steps": [
                ("`7d = 15 - 43 = -28 \u21d2 d = -4`", "`u_1 = 43 - 4(-4) = 59 \u21d2 u_n = 59 - 4(n - 1) = 63 - 4n`"),
                ("Solve `63 - 4n < 0` (`n \u2208 \u2124^+`!)", "`4n > 63 \u21d2 n > 15.75 \u21d2` **`n = 16`** (`u_{16} = -1`)"),
            ],
            "answer": "`d = -4, u_1 = 59`; `16`th term (`u_{16} = -1`)",
            "check": "`u_{15} = +3 > 0`, `u_{16} = -1 < 0` \u2713!",
        },
        {
            "title": "Quadratic `n`-th Term via the Anchor Trio (`2a, 3a+b, a+b+c`)",
            "problem": "Find the `n`-th term of `5, 12, 25, 44, 69, \u2026`.",
            "steps": [
                ("First diffs: `7, 13, 19, 25`; Second diff: `6`", "`2a = 6 \u21d2 a = 3`"),
                ("Solve `3a + b = 7` & `a + b + c = 5`", "`9 + b = 7 \u21d2 b = -2`; `3 - 2 + c = 5 \u21d2 c = 4`"),
            ],
            "answer": "`u_n = 3n^2 - 2n + 4`",
            "check": "Test `n = 4`: `3(16) - 8 + 4 = 44` \u2713; `n = 5`: `75 - 10 + 4 = 69` \u2713!",
        },
        {
            "title": "Geometric Sequence With TWO Possible Common Ratios (`\u00b1r`!)",
            "problem": "In a real geometric sequence, `u_2 = 6` and `u_4 = 54`. Find **both** possible values of `r` and the corresponding `u_5`.",
            "steps": [
                ("`u_4 / u_2 = r^2 = 54 / 6 = 9`", "`r = +3` **or** `r = -3`!"),
                ("Compute `u_5 = u_4 \u00d7 r` for each case", "If `r = 3`, `u_5 = 162`; if `r = -3`, `u_5 = -162`"),
            ],
            "answer": "`r = 3 \u21d2 u_5 = 162`; OR `r = -3 \u21d2 u_5 = -162`",
            "check": "Sequences `2, 6, 18, 54, 162` and `-2, 6, -18, 54, -162` both satisfy `u_2=6, u_4=54` \u2713!",
        },
        {
            "title": "Algebraic Consecutive Terms in a Geometric Sequence",
            "problem": "`k - 1`, `2k`, and `5k + 3` are consecutive terms of a geometric sequence. Find both possible values of `k`.",
            "steps": [
                ("Equate ratios `(2k)/(k - 1) = (5k + 3)/(2k)`", "`(2k)^2 = (k - 1)(5k + 3) \u21d2 4k^2 = 5k^2 - 2k - 3`"),
                ("Solve quadratic `k^2 - 2k - 3 = 0`", "`(k - 3)(k + 1) = 0 \u21d2 k = 3` (`terms 2, 6, 18`) or `k = -1` (`terms -2, -2, -2, r = 1`!)"),
            ],
            "answer": "`k = 3` (`r = 3`) or `k = -1` (`r = 1`)",
            "check": "Check neither makes a term `0` (`0, 0, 0` has undefined ratio `0/0`)—both valid \u2713!",
        },
        {
            "title": "`[EXTENDED]` Medicine Steady-State Equilibrium (`u_{n+1} = p u_n + q`)",
            "problem": "Each `24` hours a patient's kidneys eliminate `40%` of a medication (`60%` remains), after which a `120 mg` maintenance dose is taken: `M_{n+1} = 0.6 M_n + 120` with `M_1 = 120 mg`. Find `M_2, M_3`, and the **long-run steady-state ceiling `L`**!",
            "steps": [
                ("Iterate `M_2` and `M_3`", "`M_2 = 0.6(120) + 120 = 192 mg`; `M_3 = 0.6(192) + 120 = 235.2 mg`"),
                ("Steady state `L = 0.6 L + 120`", "`0.4 L = 120 \u21d2 L = 300 mg` (`daily clearance 40% of 300 = 120 mg = dose`!)"),
            ],
            "answer": "`M_2 = 192 mg, M_3 = 235.2 mg`; steady-state limit `L = 300 mg`",
            "check": "Physical intuition: steady state occurs right when `40%` cleared equals the `120 mg` added \u2713!",
        },
        {
            "title": "`[EXTENDED]` Proving Exponential Overtakes Quadratic (`2^n` vs `10n^2`)",
            "problem": "At `n = 5`, `2^5 = 32` looks tiny next to `10(5^2) = 250`. Find the smallest integer `n ≥ 5` where `2^n > 10n^2`!",
            "steps": [
                ("Test `n = 9, 10, 11`", "`n = 9: 512 < 810`; `n = 10: 1024 > 1000`!!"),
            ],
            "answer": "`n = 10` (`2^{10} = 1024 > 10(10^2) = 1000`)",
            "check": "By `n = 20`, `2^{20} = 1,048,576` vs `4,000` (`262\u00d7` larger!) \u2713.",
        },
    ],
    "mispractices": [
        {"title": "Forgetting the Negative Ratio `r = -3` When `r^2 = 9` (or `r^4 = 81`)!", "work": "`r^2 = 9 \u21d2 r = 3` only.", "prompt": "Unless the question states 'all terms are positive', `(-3)^2 = +9` too!", "fix": "Give **both `\u00b13`** on even-index jumps!"},
        {"title": "Writing `u_n = u_1 r^n` Instead of `u_1 r^{n - 1}`!", "work": "Plugged `n = 5` into `u_1 r^5` (`1` extra factor of `r`!).", "prompt": "At `n = 1`, `u_1 r^{1 - 1} = u_1 r^0 = u_1`!", "fix": "`n`-th term uses **`n - 1`** jumps from `u_1`."},
        {"title": "Using `a = 6` Instead of `2a = 6 \u21d2 a = 3` on Second Differences!", "work": "Forgot to halve the second difference.", "prompt": "`(n+2)^2 - 2(n+1)^2 + n^2 = 2`, so `an^2` has second difference **`2a`**!", "fix": "Always divide `\u0394^2` by `2`."},
        {"title": "Accepting `n = 14.5` as a Term Position!", "work": "'Yes, `100` is the `14.5`-th term!'", "prompt": "Sequence positions are `1, 2, 3, \u2026` (`\u2124^+` only)!", "fix": "Non-integer `n` proves the number is **NOT** in the sequence."},
        {"title": "Solving `L = pL + q` When `|p| \u2265 1` (`Divergent Sequence`!)", "work": "Claimed `u_{n+1} = 2u_n + 6` converges to `L = -6` from `u_1 = 5`!", "prompt": "`5, 16, 38, 82 \u2192 +\u221e`!", "fix": "Equilibrium `L = q/(1 - p)` is **attracting/convergent ONLY when `|p| < 1`**!"},
        {"title": "Keeping `k` Value That Makes `u_1 = u_2 = u_3 = 0` in a Geometric Sequence!", "work": "`0, 0, 0` accepted with undefined `0/0` ratio.", "prompt": "Check every candidate `k` produces **non-zero** terms!", "fix": "Reject degenerate `0` terms where `u_2/u_1` divides by `0`."},
        {"title": "Computing `u_{12} - u_5 = 8d` (`Fencepost Off-by-One`!)", "work": "Counted inclusive terms `12 - 5 + 1 = 8`.", "prompt": "Jumps between `5` and `12` equal `12 - 5 = 7`!", "fix": "`u_q - u_p = (q - p)d`."},
        {"title": "Confusing Term `u_n` With Partial Sum `S_n`", "work": "Added `u_1 + \u22ef + u_n` when asked for the `n`-th term `u_n`.", "prompt": "`u_n` is the single `n`-th entry; **`S_n`** (`MYP 5 Ch 5`) is the sum!", "fix": "Read carefully: *`n`-th term* vs *sum of first `n` terms*."},
    ],
    "challenge_spotlight": {
        "title": "`[EXTENDED]` Explicit Formula for Any Affine Recurrence `u_{n+1} = p u_n + q`!",
        "problem": "How can we jump straight to `M_{30}` of `M_{n+1} = 0.6 M_n + 120` (`M_1 = 120, L = 300`) WITHOUT pressing `=` thirty times?!",
        "hint": "Subtract equilibrium `L = 300` from both sides: `M_{n+1} - 300 = 0.6(M_n - 300)`—so **`d_n = M_n - 300` is a pure geometric sequence** with ratio `0.6`!!",
        "solution_outline": "`M_n - 300 = (M_1 - 300)(0.6)^{n-1} = -180(0.6)^{n-1} \u21d2` **`M_n = 300 - 180(0.6)^{n-1}`**! Every affine recurrence is simply a shifted geometric sequence!",
    },
    "applications_title": "Pharmacokinetic Dosing Ceilings, Sustainable Fishery Quotas, Moore's Law & Malthusian Food–Population Models",
    "idu": ("Sciences (Environmental Systems & Societies) & Medicine", "Using `P_{n+1} = (1 + r)P_n - H` to find the maximum sustainable fish harvest `H` that preserves lake stocks (`P = L`)."),
    "service": "Community Project: Modelling cumulative tree-planting carbon sequestration across multi-year cohorts.",
    "rubrics": default_rubrics(7, "Sustainable Fishery Quota & Antibiotic Steady-State Dosing"),
    "summary": [
        "Arithmetic: `u_n = u_1 + (n - 1)d` (`d = (u_q - u_p)/(q - p)`).",
        "Quadratic: `u_n = an^2 + bn + c` (`2a = \u0394^2`, `3a + b = u_2 - u_1`, `a + b + c = u_1`).",
        "Geometric: `u_n = u_1 r^{n - 1}` (`u_q / u_p = r^{q - p}`; watch `\u00b1r` when `q - p` is even!).",
        "**`[EXTENDED]`** Affine recurrence `u_{n+1} = p u_n + q` converges for `|p| < 1` to steady state `L = q / (1 - p)`.",
    ],
    "glossary": [
        ("Arithmetic sequence", "Sequence with constant first difference `d = u_{n+1} - u_n`."),
        ("Geometric sequence", "Sequence with constant non-zero common ratio `r = u_{n+1} / u_n`."),
        ("Affine recurrence", "First-order linear difference equation `u_{n+1} = p u_n + q`."),
        ("Steady-state equilibrium (`L`)", "Fixed point `L = q/(1 - p)` approached when `|p| < 1`."),
    ],
    "reflections": [
        "How did shifting `M_n - L` turn a complicated recurrence `M_{n+1} = 0.6 M_n + 120` into a simple geometric sequence?",
        "Why did Thomas Malthus warn about geometric population growth (`r^n`) vs arithmetic resource growth (`dn`)?",
        "How do we **sum** `u_1 + u_2 + \u22ef + u_n` (and even infinite series `n \u2192 \u221e`!) in MYP 5 Chapter 8?",
        "Halfway through *MYP Mathematics 4*! Next up: Geometry & Trigonometry in Chapters 10–12!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
