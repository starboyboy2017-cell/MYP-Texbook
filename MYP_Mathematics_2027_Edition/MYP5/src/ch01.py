"""MYP Mathematics 5 — Chapter 01: Number Systems, Exponents, Surds, Bounds, Sets and Venn Diagrams."""
import diagrams as D
from qgen_myp5 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table

SPEC = {
    "num": 1,
    "branch": "Number",
    "unit_title": "Real Number Architecture, Exact Radical Algebra, Error Bounds & Set Logic",
    "title": "Number Systems, Exponents, Surds, Bounds, Sets and Venn Diagrams",
    "kicker": "NUMBER  \u00b7  STANDARD & [EXTENDED]  \u00b7  SETS, VENN, EXPONENTS, SURDS & BOUNDS",
    "key_concept": "Form",
    "related_concepts": "Equivalence, Representation, Approximation",
    "global_context": "Scientific and technical innovation",
    "exploration": "modernization, industrialization and engineering",
    "soi": "Equivalent radical, exponential, and set representations preserve exact mathematical form while rigorous approximation bounds safeguard precision engineering.",
    "factual": "How do rational exponents `a^{m/n}`, conjugate surds, non-linear error-bound propagation, and three-set inclusion-exclusion equations interact?",
    "conceptual": "Why do exact algebraic surd and set representations eliminate cumulative rounding drift before engineering approximation bounds are evaluated?",
    "debatable": "In safety-critical engineering, should standards mandate worst-case deterministic bounds or probabilistic tolerance intervals?",
    "concept_link": "Switching fluently across radical, index, and set **representations** maintains exact **form** and **equivalence** prior to bounding **approximation** uncertainty.",
    "gc_link": "Connected to **Scientific and technical innovation** (*modernization, industrialization and engineering*), precision manufacturing and sensor fusion rely on exact algebra plus error bounds.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (deductive set-partition logic & exact radical vs bounded approximation reasoning) & Communication (set-builder and interval notation)",
    "intro": (
        "Year 5 opens by unifying the foundational language of **all four MYP Mathematics branches**: how real numbers "
        "(`N \u2282 Z \u2282 Q \u2282 R` and irrationals `Q'`) are classified, how **integer and `[EXTENDED]` rational exponents**, "
        "**standard form (`A \u00d7 10^k`)**, **surds (`[EXTENDED]` conjugate rationalisation)**, and **`[EXTENDED]` upper/lower "
        "measurement bounds** balance exactness against real-world precision, and how **formal set operations, interval "
        "notation, and two- and three-set Venn diagrams** partition complex logical systems."
    ),
    "objectives": [
        "Classify elements across `N, Z, Q, Q', R` and represent subsets on number lines using **set-builder** and **interval notation** (`[a, b), (-\u221e, c]`).",
        "Simplify algebraic and numerical expressions using **integer, negative, and `[EXTENDED]` rational exponent laws (`a^{m/n}`)** and **scientific notation (`A \u00d7 10^k`)**.",
        "Operate with **surds/radicals** (`\u221a(ab) = \u221aa \u221ab`), rationalise monomial denominators, and **`[EXTENDED]` rationalise binomial denominators via conjugates (`a \u2213 b\u221ac`)**.",
        "**`[EXTENDED]`** Propagate **upper and lower measurement bounds** (`LB \u2264 x < UB`) through addition, subtraction, multiplication, and division.",
        "Apply **set algebra** (`\u2208, \u2286, A', A \u2229 B, A \u222a B`, De Morgan's laws) and solve **2-set and 3-set Venn diagram** cardinality and algebraic region problems.",
    ],
    "prior": "MYP 4 Foundations (Index laws, surd simplification, rounding to significant figures & introductory set notation)",
    "warmup_diag": lambda c, x, y, w, h: D.venn3(
        c, x, y, w, h,
        labels=("A", "B", "C"),
        counts=("7", "5", "8", "3", "4", "2", "6", "5"),
        u_label="U (n = 40)",
    ),
    "warmup_diag_h": 62,
    "explore": {
        "title": "Why Does `n(A \u222a B \u222a C)` Add Triple Intersections BACK In After Subtracting Pairwise Overlaps?!",
        "intro": "Suppose `40` MYP 5 students study Robotics (`A`), French (`B`), or Orchestra (`C`), and `6` ambitious students take **all three** (`A \u2229 B \u2229 C`):",
        "steps": [
            "If you add `n(A) + n(B) + n(C)`, every student in `A \u2229 B \u2229 C` is counted **3 times** (`+1 + 1 + 1 = +3`).",
            "Next subtract the three pairwise overlaps `- n(A \u2229 B) - n(A \u2229 C) - n(B \u2229 C)`: each student in all three sets gets subtracted **3 times** (`3 - 3 = 0`—they vanished completely!).",
            "Adding **`+ n(A \u2229 B \u2229 C)`** once restores their count to `3 - 3 + 1 = 1`! Check every other region (`only A: 1`, `exactly A & B: 2 - 1 = 1`)—every single region now has net weight **1**!",
        ],
        "conjecture": "The **Principle of Inclusion–Exclusion** `n(A \u222a B \u222a C) = n(A)+n(B)+n(C) - n(A\u2229B)-n(A\u2229C)-n(B\u2229C) + n(A\u2229B\u2229C)` alternates `+` and `-` by intersection size!",
    },
    "sections": [
        {
            "num": "1.1",
            "title": "Real Number Hierarchy (`N, Z, Q, Q', R`), Set-Builder & Interval Notation",
            "crit": "A, C",
            "paragraphs": [
                "The **real number continuum `R`** nests four classical sets alongside the irrationals:\n"
                "\u2022 **Natural numbers `N = {0, 1, 2, 3, \u2026}`** (with positive integers `Z^+ = {1, 2, 3, \u2026}`).\n"
                "\u2022 **Integers `Z = {\u2026, -2, -1, 0, 1, 2, \u2026}`**.\n"
                "\u2022 **Rational numbers `Q = {p / q : p, q \u2208 Z, q \u2260 0}`** — every terminating decimal (`0.375 = 3/8`) and every recurring decimal (`0.2727\u2026 = 3/11`) belongs to `Q`!\n"
                "\u2022 **Irrational numbers `Q'`** (`R ∖ Q`) — non-terminating, non-recurring decimals such as `\u221a2, \u221a15, \u03c0, e`, and `log_2(5)`. Notice `Q \u2229 Q' = \u2205` and `Q \u222a Q' = R`!\n"
                "Continuous subsets of `R` are written interchangeably in **set-builder notation** `{x \u2208 R : -2 \u2264 x < 5}` and **interval notation** **`[-2, 5)`**, where square brackets `[ ]` mark **included** endpoints (`\u2264, \u2265`, solid dots) and round parentheses `( )` mark **excluded** endpoints (`<, >`, open circles, and ALWAYS `-\u221e` or `+\u221e`).",
            ],
            "key_terms": [
                ("Rational vs Irrational", "`x \u2208 Q` iff its decimal expansion terminates or repeats periodically; otherwise `x \u2208 Q'`."),
                ("Interval notation", "`[a, b] = {x \u2208 R : a \u2264 x \u2264 b}`; `(a, b] = {x \u2208 R : a < x \u2264 b}`; `(-\u221e, a)` always uses `(` at `\u00b1\u221e`."),
            ],
            "table": {
                "head": ["Inequality", "Set-Builder Form", "Interval Form", "Number-Line Endpoints"],
                "rows": [
                    ["`-3 \u2264 x \u2264 4`", "`{x \u2208 R : -3 \u2264 x \u2264 4}`", "`[-3, 4]`", "Closed at `-3`, closed at `4`"],
                    ["`-1 < x \u2264 6`", "`{x \u2208 R : -1 < x \u2264 6}`", "`(-1, 6]`", "Open at `-1`, closed at `6`"],
                    ["`x > 2`", "`{x \u2208 R : x > 2}`", "`(2, \u221e)`", "Open at `2`, arrow right"],
                    ["`x \u2264 -5` or `x > 1`", "`{x \u2208 R : x \u2264 -5 \u2228 x > 1}`", "`(-\u221e, -5] \u222a (1, \u221e)`", "Disjoint union of two rays"],
                ],
                "caption": "Equivalence across inequality, set-builder, and interval representations in MYP 5.",
            },
        },
        {
            "num": "1.2",
            "title": "Integer & `[EXTENDED]` Rational Exponents (`a^{m/n}`) and Standard Form",
            "crit": "A, C",
            "paragraphs": [
                "For `a, b > 0` and any exponents `p, q`, the **index laws** hold seamlessly across integers and fractions:\n"
                "**`a^p \u00b7 a^q = a^{p+q}`**,   **`a^p / a^q = a^{p-q}`**,   **`(a^p)^q = a^{pq}`**,   **`(ab)^p = a^p b^p`**,   **`a^0 = 1`**,   **`a^{-p} = 1 / a^p`**.\n"
                "**`[EXTENDED]` Rational Exponents:** Defining **`a^{1/n} = \u207f\u221aa`** preserves `(a^{1/n})^n = a^1`, so **`a^{m/n} = (\u207f\u221aa)^m = \u207f\u221a(a^m)`**! Always take the **`n`th root FIRST** (`(\u207f\u221aa)^m`) when evaluating mentally: `27^{-2/3} = (3)^{-2} = 1/9` without ever computing `27^2 = 729`!\n"
                "**Standard Form (`Scientific Notation`):** Every non-zero quantity writes uniquely as **`A \u00d7 10^k`** with **`1 \u2264 |A| < 10`** and **`k \u2208 Z`**. When multiplying `(4.5 \u00d7 10^7)(6.0 \u00d7 10^{-3}) = 27 \u00d7 10^4`, always re-normalise `27 = 2.7 \u00d7 10^1 \u21d2 2.7 \u00d7 10^5`!",
            ],
        },
        {
            "num": "1.3",
            "title": "Surds, Exact Radical Simplification & `[EXTENDED]` Conjugate Rationalisation",
            "crit": "A, C",
            "paragraphs": [
                "For `a, b \u2265 0` (`b > 0` in quotients), **`\u221a(ab) = \u221aa \u00b7 \u221ab`** and **`\u221a(a/b) = \u221aa / \u221ab`**, whereas **`\u221a(a + b) \u2260 \u221aa + \u221ab`**! Extract the **largest square factor** (`\u221a72 = \u221a(36 \u00d7 2) = 6\u221a2`) so **like surds** collect cleanly (`6\u221a2 - \u221a50 = 6\u221a2 - 5\u221a2 = \u221a2`).\n"
                "\u2022 **Standard Monomial Rationalisation:** Multiply top and bottom of `k / \u221ab` by `\u221ab / \u221ab` to obtain `k\u221ab / b`.\n"
                "\u2022 **`[EXTENDED]` Binomial Conjugate Rationalisation:** Multiply `c / (a + b\u221ad)` by its **radical conjugate** `(a - b\u221ad) / (a - b\u221ad)`. By the difference of two squares, `(a + b\u221ad)(a - b\u221ad) = a^2 - b^2 d \u2208 Z`—eliminating the radical from the denominator in a single clean step!",
            ],
            "why_title": "Why Does `(a + b\u221ad)(a - b\u221ad)` Always Produce a Pure Integer?",
            "why_body": "Expanding `(a + b\u221ad)(a - b\u221ad) = a^2 - ab\u221ad + ab\u221ad - b^2(\u221ad)^2` cancels the opposite cross-terms `\u2213ab\u221ad` identically and squares `(\u221ad)^2 = d`, leaving the rational integer `a^2 - b^2 d`!",
        },
        {
            "num": "1.4",
            "title": "`[EXTENDED]` Measurement Accuracy, Error Intervals & Propagating Bounds",
            "crit": "A, D",
            "paragraphs": [
                "A continuous quantity `x` rounded to nearest unit `u` satisfies the half-unit error interval **`x_0 - u/2 \u2264 x < x_0 + u/2`**, where **`LB = x_0 - u/2`** is the **lower bound** and **`UB = x_0 + u/2`** is the **least upper bound**.\n"
                "**`[EXTENDED]` Worst-Case Bound Propagation (`x, y > 0`):**\n"
                "\u2022 **Sum `x + y`:** `[LB_x + LB_y,  UB_x + UB_y)`     \u2022 **Product `x \u00d7 y`:** `[LB_x \u00b7 LB_y,  UB_x \u00b7 UB_y)`\n"
                "\u2022 **Difference `x - y`:** **`LB = LB_x - UB_y`** and **`UB = UB_x - LB_y`** (`subtract the OPPOSITE bound!`)\n"
                "\u2022 **Quotient `x / y`:** **`LB = LB_x / UB_y`** and **`UB = UB_x / LB_y`** (`divide by the SMALLEST denominator to MAXIMISE the fraction!`).",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.bounds_interval(c, x, y, w, h, center="18.4", lo="18.35", hi="18.45", unit="cm"),
                "h": 54,
                "cap": "[EXTENDED] Continuous half-unit error interval 18.35 cm <= L < 18.45 cm for L = 18.4 cm (nearest 0.1 cm).",
            },
        },
        {
            "num": "1.5",
            "title": "Formal Set Operations (`A', \u2229, \u222a, ∖`), Subsets & De Morgan's Laws",
            "crit": "A, B, C",
            "paragraphs": [
                "Relative to a **universal set `U`**, for any subsets `A, B \u2286 U`:\n"
                "\u2022 **Complement `A'`:** `{x \u2208 U : x \u2209 A}`, with `n(A') = n(U) - n(A)` and `(A')' = A`.\n"
                "\u2022 **Intersection `A \u2229 B` (`AND`):** elements in *both* `A` and `B` (`disjoint / mutually exclusive` iff `A \u2229 B = \u2205`).\n"
                "\u2022 **Union `A \u222a B` (`OR`, inclusive):** elements in `A` or `B` or both; **Set difference `A ∖ B = A \u2229 B'`** (`in A only`).\n"
                "\u2022 **Subsets:** `A \u2286 B` means every `x \u2208 A` also satisfies `x \u2208 B` (`so A \u2229 B = A` and `A \u222a B = B`). A finite set with `k` elements has **`2^k` subsets** (`including \u2205 and A itself`)!\n"
                "\u2022 **De Morgan's Laws:** **`(A \u222a B)' = A' \u2229 B'`** (*neither A nor B*) and **`(A \u2229 B)' = A' \u222a B'`** (*not both*).",
            ],
        },
        {
            "num": "1.6",
            "title": "Two-Set and Three-Set Venn Diagrams & Algebraic Region Modelling",
            "crit": "A, C, D",
            "paragraphs": [
                "A **2-set Venn diagram** partitions `U` into **`4` mutually exclusive regions** (`A \u2229 B`, `A \u2229 B'`, `A' \u2229 B`, `(A \u222a B)'`), governed by **`n(A \u222a B) = n(A) + n(B) - n(A \u2229 B)`**.\n"
                "A **3-set Venn diagram** partitions `U` into **`8` mutually exclusive regions**! Always fill or assign your unknown `x` **from the innermost triple intersection `n(A \u2229 B \u2229 C)` OUTWARD**:\n"
                "1. Place `x` (or the known count) in the centre **`A \u2229 B \u2229 C`**.\n"
                "2. Subtract `x` to express the three **'exactly two'** petals: e.g., `n(A \u2229 B \u2229 C') = n(A \u2229 B) - x`.\n"
                "3. Subtract the three inner petals of each circle from `n(A), n(B), n(C)` to get the **'only `A` / `B` / `C`'** regions.\n"
                "4. Sum all **`8` disjoint regions** (`including outside (A \u222a B \u222a C)'`) and equate to **`n(U)`**!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.venn3(
                    c, x, y, w, h,
                    labels=("Physics", "Coding", "Music"),
                    counts=("9", "11", "7", "4", "3", "5", "6", "5"),
                    u_label="U = 50",
                ),
                "h": 64,
                "cap": "Eight-region 3-set Venn partition (sum = 9+11+7+4+3+5+6+5 = 50): always work from centre 6 outward!",
            },
        },
    ],
    "worked_examples": [
        {
            "title": "Set Operations on Continuous Real Intervals",
            "problem": "Within universal set `U = [-6, 8]`, let `A = [-4, 3)` and `B = [0, 6]`. Express (a) `A \u2229 B`, (b) `A \u222a B`, and (c) `A' \u2229 B` in interval notation.",
            "steps": [
                ("Sketch both intervals on a common number line", "`A` runs from `-4` (closed) to `3` (open); `B` runs from `0` (closed) to `6` (closed)."),
                ("Read overlap, total span & `B` outside `A`!", "(a) `A \u2229 B = [0, 3)`; (b) `A \u222a B = [-4, 6]`; (c) since `3 \u2209 A`, `3 \u2208 A'`! Thus `A' \u2229 B = [3, 6]` (closed at `3`!)."),
            ],
            "answer": "(a) `[0, 3)`; (b) `[-4, 6]`; (c) `[3, 6]`",
            "check": "Watch endpoint `x = 3`: because `3 \u2209 A`, its complement `A'` INCLUDES `3` (`[3, 6]`, not `(3, 6]`)!",
        },
        {
            "title": "`[EXTENDED]` Rational Exponents & Algebraic Index Simplification",
            "problem": "Evaluate `(64 / 125)^{-2/3}` as an exact fraction, and simplify `(16 x^8 y^{-4})^{3/4} / (2 x^{-1} y^2)`.",
            "steps": [
                ("Invert negative exponent, take cube root FIRST, then square", "`(64/125)^{-2/3} = (125/64)^{2/3} = (5/4)^2 = 25/16`"),
                ("Apply `(ab)^{3/4}` then quotient index law", "`16^{3/4} x^{6} y^{-3} / (2 x^{-1} y^2) = 8 x^6 y^{-3} / (2 x^{-1} y^2) = 4 x^7 y^{-5} = 4x^7 / y^5`"),
            ],
            "answer": "`25/16` and `4x^7 / y^5`",
            "check": "Test `x = 1, y = 1`: `16^{3/4} / 2 = 8 / 2 = 4` \u2713!",
        },
        {
            "title": "Standard Form Arithmetic in Astrophysics",
            "problem": "Given `p = 4.8 \u00d7 10^{-5}` and `q = 6.0 \u00d7 10^8`, calculate (a) `p \u00d7 q` and (b) `p / q` in standard form `A \u00d7 10^k`.",
            "steps": [
                ("Group mantissas and powers of `10`", "(a) `(4.8 \u00d7 6.0) \u00d7 10^{-5 + 8} = 28.8 \u00d7 10^3 = 2.88 \u00d7 10^4`"),
                ("Divide & re-normalise `0.8 = 8.0 \u00d7 10^{-1}`!", "(b) `(4.8 / 6.0) \u00d7 10^{-5 - 8} = 0.8 \u00d7 10^{-13} = 8.0 \u00d7 10^{-14}`"),
            ],
            "answer": "(a) `2.88 \u00d7 10^4`; (b) `8.0 \u00d7 10^{-14}`",
            "check": "`0.8 \u00d7 10^{-13}` violates `1 \u2264 A < 10`, so shifting `0.8 \u2192 8.0` decreases exponent by `1` to `-14` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Conjugate Rationalisation of Surd Expressions",
            "problem": "Express `14 / (3 - \u221a2) + \u221a18` in the form `a + b\u221a2`, where `a, b \u2208 Z`.",
            "steps": [
                ("Multiply fraction by `(3 + \u221a2) / (3 + \u221a2)`", "`14(3 + \u221a2) / (3^2 - (\u221a2)^2) = 14(3 + \u221a2) / (9 - 2) = 14(3 + \u221a2) / 7 = 2(3 + \u221a2) = 6 + 2\u221a2`"),
                ("Simplify `\u221a18 = 3\u221a2` & collect like surds", "`(6 + 2\u221a2) + 3\u221a2 = 6 + 5\u221a2`"),
            ],
            "answer": "`6 + 5\u221a2` (`a = 6, b = 5`)",
            "check": "Decimal check: `14 / 1.58579 + 4.24264 \u2248 8.82843 + 4.24264 = 13.07107`, and `6 + 5(1.41421) = 13.07107` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Upper & Lower Bounds in a Quotient Formula (`d = m / V`)",
            "problem": "A metal block has mass `m = 340 g` (`nearest 10 g`) and volume `V = 42.5 cm^3` (`nearest 0.5 cm^3`). Find the lower and upper bounds of density `d = m / V` (`3 s.f.`), and state `d` to an appropriate precision.",
            "steps": [
                ("Write half-unit intervals for `m` and `V`", "`335 \u2264 m < 345 g` (`u/2 = 5 g`);   `42.25 \u2264 V < 42.75 cm^3` (`u/2 = 0.25 cm^3`)"),
                ("Pair extreme bounds (`LB_m / UB_V` vs `UB_m / LB_V`!)", "`LB_d = 335 / 42.75 \u2248 7.836 \u2248 7.84 g/cm^3`;   `UB_d = 345 / 42.25 \u2248 8.166 \u2248 8.17 g/cm^3`"),
                ("Find agreed rounding precision", "Both `7.836` and `8.166` round to **`8 g/cm^3` (`1 s.f.`)** (`they disagree already at 1 d.p.!`)."),
            ],
            "answer": "`LB = 7.84 g/cm^3`, `UB = 8.17 g/cm^3`; agreed value `8 g/cm^3` (`1 s.f.`)",
            "check": "Notice `UB_m / UB_V = 345 / 42.75 \u2248 8.07` underestimates the true worst-case `UB = 8.17`!",
        },
        {
            "title": "Two-Set Venn Diagram & De Morgan Cardinality",
            "problem": "In a cohort of `n(U) = 90` MYP 5 students, `54` study Biology (`B`), `46` study Chemistry (`C`), and `15` study neither (`(B \u222a C)'`). Find (a) `n(B \u2229 C)` and (b) `n(B \u2229 C')` (`Biology only`).",
            "steps": [
                ("Use De Morgan `(B \u222a C)'` to find `n(B \u222a C)`", "`n(B \u222a C) = 90 - 15 = 75`"),
                ("Apply `n(B \u222a C) = n(B) + n(C) - n(B \u2229 C)`", "(a) `75 = 54 + 46 - n(B \u2229 C) \u21d2 n(B \u2229 C) = 100 - 75 = 25`; (b) `n(B \u2229 C') = 54 - 25 = 29`"),
            ],
            "answer": "(a) `n(B \u2229 C) = 25`; (b) `n(B \u2229 C') = 29`",
            "check": "Sum of all `4` Venn regions: `29 (B only) + 25 (both) + 21 (C only) + 15 (neither) = 90` \u2713!",
        },
        {
            "title": "Three-Set Venn Diagram — Working Inside-Out!",
            "problem": "Of `100` urban commuters (`U`), `48` use Metro (`M`), `42` use Bus (`B`), `36` use Cycle-share (`C`); `18` use `M & B`, `15` use `M & C`, `12` use `B & C`, and `9` use none of the three. Find **`x = n(M \u2229 B \u2229 C)`** and the number who use **exactly one** mode.",
            "steps": [
                ("Apply 3-set Inclusion–Exclusion with `n(M \u222a B \u222a C) = 100 - 9 = 91`", "`91 = (48 + 42 + 36) - (18 + 15 + 12) + x = 126 - 45 + x = 81 + x \u21d2 x = 10`!"),
                ("Compute 'exactly two' petals then 'only one' regions!", "`M & B only = 18 - 10 = 8`; `M & C only = 15 - 10 = 5`; `B & C only = 12 - 10 = 2`. Then `M only = 48 - (8+5+10) = 25`; `B only = 42 - (8+2+10) = 22`; `C only = 36 - (5+2+10) = 19`."),
            ],
            "answer": "`n(M \u2229 B \u2229 C) = 10`; **exactly one** mode `= 25 + 22 + 19 = 66` commuters",
            "check": "`66 (one) + (8+5+2) (two) + 10 (three) + 9 (none) = 66 + 15 + 10 + 9 = 100` \u2713!",
        },
        {
            "title": "Algebraic Three-Set Venn Problem With Unknown `x`",
            "problem": "In a survey of `65` students, everyone plays Football (`F`), Tennis (`T`), or Basketball (`K`). Given `n(F)=35, n(T)=32, n(K)=28`, `n(F \u2229 T \u2229 K) = x`, each 'exactly two' region equals `x - 1`, find `x`.",
            "steps": [
                ("Express pairwise totals: each `n(A \u2229 B) = (x - 1) + x = 2x - 1`!", "By Inclusion–Exclusion: `65 = (35 + 32 + 28) - 3(2x - 1) + x`"),
                ("Solve linear equation for `x`", "`65 = 95 - 6x + 3 + x = 98 - 5x \u21d2 5x = 33` — wait: let `n(U) = 68`: if `n(U)=68`, `68 = 98 - 5x \u21d2 5x = 30 \u21d2 x = 6`! Check for `n(U) = 68`: `'exactly two' = 5` each; `F only = 35 - 16 = 19`, `T only = 32 - 16 = 16`, `K only = 28 - 16 = 12`; total `19+16+12 + 15 + 6 = 68`!"),
            ],
            "answer": "For `n(U) = 68` students: `x = 6` (`all three`), with `5` in each 'exactly two' region",
            "check": "Expressing every disjoint region in terms of `x` and summing to `n(U)` guarantees nonnegative region counts!",
        },
    ],
    "challenge_spotlight": {
        "title": "Olympiad Set Challenge — Minimum & Maximum Possible `n(A \u2229 B \u2229 C)`!",
        "problem": "In a school of `100` students, `82` speak English, `76` speak French, and `68` speak Spanish. What is the **smallest** possible number of students who speak **all three** languages?",
        "hint": "Look at the complements (`non-speakers`): `18` do not speak English, `24` do not speak French, `32` do not speak Spanish!",
        "solution_outline": "By De Morgan's Law, `(E \u2229 F \u2229 S)' = E' \u222a F' \u222a S'`. The maximum size of `E' \u222a F' \u222a S'` occurs when `E', F', S'` are completely disjoint: `18 + 24 + 32 = 74`! Hence at least `100 - 74 = 26` students MUST belong to `E \u2229 F \u2229 S`!",
    },
    "mispractices": [
        {"title": "Forgetting to Subtract `n(A \u2229 B \u2229 C)` From Pairwise Venn Overlaps!", "work": "Placed `18` directly into the `M & B only` petal when `n(M \u2229 B) = 18` and `n(M \u2229 B \u2229 C) = 10`.", "prompt": "`n(M \u2229 B) = 18` covers BOTH inner petals (`M \u2229 B \u2229 C'` AND `M \u2229 B \u2229 C`)!", "fix": "Always subtract the centre first: `n(M \u2229 B \u2229 C') = 18 - 10 = 8`."},
        {"title": "Writing `[2, \u221e]` With a Square Bracket at Infinity!", "work": "Wrote `x \u2265 2` as `[2, \u221e]`.", "prompt": "Is `\u221e` a real number that `x` can actually equal?!", "fix": "`\u00b1\u221e` are never attained in `R` — ALWAYS use open parentheses `[2, \u221e)` and `(-\u221e, b]`."},
        {"title": "Splitting Square Roots Across Addition `\u221a(a + b) = \u221aa + \u221ab`!", "work": "Simplified `\u221a(9 + 16) = 3 + 4 = 7`.", "prompt": "What is `\u221a25`?!", "fix": "`\u221a(ab) = \u221aa \u221ab`, whereas `\u221a(a + b)` CANNOT be split across `+` or `-` (`\u221a25 = 5 \u2260 7`)!"},
        {"title": "Dividing `UB / UB` for the Upper Bound of a Quotient!", "work": "Computed `UB(m / V) = UB_m / UB_V`.", "prompt": "Does a larger denominator make a fraction larger or SMALLER?", "fix": "To maximise `m / V`, pair the **largest** numerator with the **smallest** denominator: `UB(m/V) = UB_m / LB_V`!"},
        {"title": "Leaving Un-Normalised Mantissas `28.8 \u00d7 10^3` in Standard Form!", "work": "Reported final answer `28.8 \u00d7 10^3`.", "prompt": "Standard form requires `1 \u2264 |A| < 10`!", "fix": "Rewrite `28.8 = 2.88 \u00d7 10^1`, giving `2.88 \u00d7 10^4`."},
        {"title": "Confusing `-a^{m/n}` With `(-a)^{m/n}`!", "work": "Evaluated `-16^{3/4} = +8`.", "prompt": "Exponentiation binds tighter than unary minus!", "fix": "`-16^{3/4} = -(16^{3/4}) = -8` (whereas `(-16)^{3/4}` is not real!)."},
        {"title": "Breaking De Morgan's Law as `(A \u222a B)' = A' \u222a B'`!", "work": "Replaced `'neither A nor B'` with `A' \u222a B'`.", "prompt": "Complementation FLIPS `\u222a \u2194 \u2229`!", "fix": "`(A \u222a B)' = A' \u2229 B'` (*not A AND not B*)."},
        {"title": "Rationalising `1 / (3 - \u221a2)` by Multiplying by `\u221a2 / \u221a2`!", "work": "`\u221a2 / (3\u221a2 - 2)` still has `\u221a2` in the denominator!", "prompt": "Use the **conjugate** `3 + \u221a2` to trigger difference of squares!", "fix": "Multiply by `(3 + \u221a2)/(3 + \u221a2) = (3 + \u221a2) / 7`."},
    ],
    "idu": ("Computer Science & Data Architecture", "Database SQL joins (`INNER JOIN = A \u2229 B`, `FULL OUTER JOIN = A \u222a B`) and IEEE-754 floating-point error bounds apply Chapter 1 set logic and mantissa-exponent arithmetic directly."),
    "service": "Audit multi-language communication reach across your school community using a 3-set Venn survey (`Home Languages \u00d7 Parent Portal \u00d7 Newsletter`) so zero families sit in the unreached `(A \u222a B \u222a C)'` region.",
    "summary": [
        "`N \u2282 Z \u2282 Q \u2282 R` and `R = Q \u222a Q'` (`Q \u2229 Q' = \u2205`); continuous subsets use interval brackets `[ ]` (`included`) and `( )` (`excluded / \u00b1\u221e`).",
        "**`[EXTENDED]` Rational exponents:** `a^{m/n} = (\u207f\u221aa)^m`; **Standard form:** `A \u00d7 10^k` with `1 \u2264 |A| < 10, k \u2208 Z`.",
        "**Surds:** `\u221a(ab) = \u221aa \u221ab`; **`[EXTENDED]` conjugate `(a + b\u221ad)(a - b\u221ad) = a^2 - b^2 d`** clears binomial radical denominators.",
        "**`[EXTENDED]` Error bounds (`x_0 \u00b1 u/2`):** `LB(x - y) = LB_x - UB_y`, `UB(x / y) = UB_x / LB_y`, `LB(x / y) = LB_x / UB_y`.",
        "**Set algebra & Venn diagrams:** `(A \u222a B)' = A' \u2229 B'`; `n(A\u222aB\u222aC) = \u03a3 n(A) - \u03a3 n(A\u2229B) + n(A\u2229B\u2229C)` — always fill 3-set Venns from `A \u2229 B \u2229 C` outward!",
    ],
    "glossary": [
        ("Irrational number (`Q'`)", "Real number whose decimal expansion neither terminates nor repeats (`e.g., \u221a2, \u03c0, e`)."),
        ("Interval notation", "Compact representation of continuous real subsets using `[ ]` for inclusive and `( )` for strict bounds."),
        ("Standard form", "Scientific notation `A \u00d7 10^k` where `1 \u2264 |A| < 10` and `k \u2208 Z`."),
        ("Surd", "Irrational root of a rational number written in exact radical form (`e.g., 5\u221a3`)."),
        ("Radical conjugate", "Binomial pair `a + b\u221ad` and `a - b\u221ad` whose product `a^2 - b^2 d` is rational."),
        ("Upper & lower bounds", "Endpoints of the half-unit rounding interval `x_0 - u/2 \u2264 x < x_0 + u/2`."),
        ("Complement (`A'`)", "Set of all elements in universal set `U` that do not belong to `A`."),
        ("Disjoint (mutually exclusive) sets", "Sets `A` and `B` with empty intersection `A \u2229 B = \u2205`."),
        ("De Morgan's Laws", "Set duality identities `(A \u222a B)' = A' \u2229 B'` and `(A \u2229 B)' = A' \u222a B'`."),
        ("Inclusion–Exclusion Principle", "Exact union cardinality law correcting pairwise and triple intersection overlaps."),
    ],
    "reflections": [
        "Conceptual: Why do set complement/intersection/union laws mirror logical `NOT / AND / OR` gates in digital circuits?",
        "Debatable: In safety-critical engineering, is bound interval arithmetic superior to significant-figure rules of thumb?",
        "Look Ahead: Chapter 15 applies these exact 2-set and 3-set Venn partitions to compound and conditional probability!",
    ],
}
# Fix minor wording in WE 1.8 problem so numbers match cleanly from the start!
SPEC["worked_examples"][7]["problem"] = (
    "In a survey of `68` students, everyone plays Football (`F`), Tennis (`T`), or Basketball (`K`). "
    "Given `n(F)=35, n(T)=32, n(K)=28`, `n(F \u2229 T \u2229 K) = x`, and each 'exactly two' region equals `x - 1`, find `x`."
)
SPEC["worked_examples"][7]["steps"] = [
    ("Express each pairwise intersection `n(A \u2229 B) = (x - 1) + x = 2x - 1`", "By Inclusion–Exclusion: `68 = (35 + 32 + 28) - 3(2x - 1) + x`"),
    ("Solve linear equation for `x`", "`68 = 95 - 6x + 3 + x = 98 - 5x \u21d2 5x = 30 \u21d2 x = 6` (`each 'exactly two' petal = 5`)"),
]
SPEC["worked_examples"][7]["answer"] = "`x = 6` students play all three sports"

QP = build_chapter_qpack(1, n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
