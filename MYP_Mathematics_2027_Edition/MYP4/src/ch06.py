"""MYP Mathematics 4 — Chapter 06: Quadratic Equations: Factorising, Completing the Square & Quadratic Formula."""
import diagrams as D
from qgen_myp4 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 6,
    "branch": "Algebra",
    "unit_title": "Completing the Square, Universal Roots & Discriminant Logic",
    "title": "Quadratic Equations: Factorising, Completing the Square & Quadratic Formula",
    "kicker": "ALGEBRA  \u00b7  STANDARD & [EXTENDED]  \u00b7  VERTEX FORM, FORMULA & \u0394",
    "key_concept": "Logic",
    "related_concepts": "Equivalence, Generalization, Representation",
    "global_context": "Personal and cultural expression",
    "exploration": "histories of ideas, fields and disciplines",
    "soi": "Through completing-the-square logic, geometric area representations generalize into the universal quadratic formula and discriminant equivalence across mathematical history.",
    "factual": "How do factorisation, completing the square, the quadratic formula, the discriminant `Δ = b^2 - 4ac`, and disguised substitutions solve quadratics?",
    "conceptual": "Why does completing the square on general `ax^2 + bx + c = 0` logically prove both the quadratic formula and the three root regimes of `Δ`?",
    "debatable": "Did Al-Khwarizmi's geometric square-completion express the logic of quadratics more intuitively than modern symbolic manipulation?",
    "concept_link": "Completing-the-square **logic** links vertex and standard **representations** by **equivalence**, yielding one universal **generalization** for all quadratics.",
    "gc_link": "Exploring **Personal and cultural expression** (*histories of ideas, fields and disciplines*), Babylonian tables, Islamic geometry, and modern symbolism converged on `Δ`.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (proving the quadratic formula deductively) & Self-management (choosing the fastest method)",
    "intro": (
        "In MYP 3 Chapters 5 & 8 you solved factorisable quadratics. What when `x^2 + 6x - 4 = 0` has **irrational** "
        "roots? Around 820 CE in Baghdad, Muhammad ibn Musa al-Khwarizmi literally **completed a geometric square** "
        "to solve every quadratic! Chapter 6 masters **completing the square** (`(x + h)^2 + k` and **`[EXTENDED]`** "
        "`a(x - h)^2 + k`), **proves the Quadratic Formula from scratch**, analyses the **discriminant `\u0394 = b^2 - 4ac`**, "
        "and solves **`[EXTENDED]` parameter & disguised-quadratic equations**."
    ),
    "objectives": [
        "Complete the square for monic `x^2 + bx + c` and **`[EXTENDED]`** non-monic `ax^2 + bx + c = a(x - h)^2 + k` to read exact turning points and extrema.",
        "Derive and apply the **Quadratic Formula** `x = (-b \u00b1 \u221a(b^2 - 4ac)) / (2a)` (`a \u2260 0`) in exact surd and decimal forms.",
        "Use the **discriminant `\u0394 = b^2 - 4ac`** to classify roots (`\u0394 > 0`, `\u0394 = 0`, `\u0394 < 0`) and **`[EXTENDED]`** solve parameter problems.",
        "**`[EXTENDED]`** Recognise and solve **disguised quadratics** (`x^4 + px^2 + q = 0`, `x - 5\u221ax + 6 = 0`, `2^{2x} - 5\u00b72^x + 4 = 0`).",
    ],
    "prior": "MYP 3 Chapters 3, 5 & 8 (Surds, quadratic factorisation & parabola graphs)",
    "warmup_diag": lambda c, x, y, w, h: D.area_brackets(c, x, y, w, h, top_terms=("x", "+ 3"), side_terms=("x", "+ 3"), cells=(("x\u00b2", "3x"), ("3x", "+ 9!"))),
    "warmup_diag_h": 58,
    "explore": {
        "title": "Al-Khwarizmi's Missing Corner Tile: Proving the Quadratic Formula Yourself!",
        "intro": "Start with the completely general quadratic `ax^2 + bx + c = 0` (`a \u2260 0`) and divide through by `a`: `x^2 + (b/a)x + c/a = 0`.",
        "steps": [
            "Split the middle rectangle `(b/a)x` into two equal strips `(b/(2a))x + (b/(2a))x` along the sides of an `x \u00d7 x` square: what tiny corner square is missing to complete `(x + b/(2a))^2`? (**`(b/(2a))^2 = b^2 / (4a^2)`**!)",
            "Rewrite `(x + b/(2a))^2 = b^2 / (4a^2) - c/a = (b^2 - 4ac) / (4a^2)`!",
            "Take `\u00b1\u221a` of both sides (`\u221a(4a^2) = 2|a|`) and subtract `b/(2a)`: what timeless formula appears before your eyes?!",
        ],
        "conjecture": "**`x = (-b \u00b1 \u221a(b^2 - 4ac)) / (2a)`**—and the expression inside `\u221a(\u22ef)` (`\u0394 = b^2 - 4ac`) decides how many real solutions exist!",
    },
    "sections": [
        {
            "num": "6.1",
            "title": "Completing the Square & Vertex Form (`(x - h)^2 + k` & `[EXTENDED] a(x - h)^2 + k`)",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  STANDARD & [EXTENDED]",
            "paragraphs": [
                "For monic `x^2 + bx + c`: halve `b` to `b/2`, write `(x + b/2)^2`, and **subtract `(b/2)^2` immediately** so equivalence holds: **`x^2 + bx + c \u2261 (x + b/2)^2 - (b/2)^2 + c`**.",
                "**`[EXTENDED]` Non-monic (`a \u2260 1`):** factor `a` out of the first two terms ONLY (`2x^2 - 12x + 7 = 2[x^2 - 6x] + 7 = 2[(x - 3)^2 - 9] + 7 = 2(x - 3)^2 - 11`—watch `2 \u00d7 (-9) = -18`!). Because `(x - h)^2 \u2265 0` for all `x \u2208 \u211d`, vertex `(h, k)` is the **global minimum** (`a > 0`) or **global maximum** (`a < 0`)—without any calculus!",
            ],
            "key_terms": [
                ("Vertex form", "`a(x - h)^2 + k`, displaying turning point `(h, k)` and axis `x = h` by inspection."),
                ("Discriminant (`\u0394`)", "`\u0394 = b^2 - 4ac`, determining the number and rationality of roots."),
            ],
        },
        {
            "num": "6.2",
            "title": "The Quadratic Formula & Strategic Method Selection",
            "Badge": "CRITERION A, C  \u2666  GENERALIZATION  \u2666  EXACT & DECIMAL",
            "paragraphs": [
                "Before plugging into `x = (-b \u00b1 \u221a(b^2 - 4ac))/(2a)`, rearrange to **`ax^2 + bx + c = 0`** and read signs carefully (`for 3x^2 - 5x - 2 = 0: a = 3, b = -5, c = -2`, so `-b = +5` and `b^2 = (-5)^2 = +25`!).\n"
                "**Strategic choice:** `(1)` Quick inspection factorisation (`3` seconds if `\u0394` is a small square!); `(2)` Completing the square when vertex/range is also needed or `a = 1` with even `b`; `(3)` Quadratic formula for general coefficients or decimal roots.",
            ],
        },
        {
            "num": "6.3",
            "title": "The Discriminant `\u0394 = b^2 - 4ac` & `[EXTENDED]` Parameter Problems",
            "Badge": "CRITERION A, B  \u2666  LOGIC  \u2666  STANDARD & [EXTENDED]",
            "paragraphs": [
                "\u2022 **`\u0394 > 0`:** **Two distinct real roots** (`2` `x`-intercepts; rational iff `\u0394` is a perfect square for rational `a,b,c`!).\n"
                "\u2022 **`\u0394 = 0`:** **One repeated real root** `x = -b/(2a)` (parabola **touches** the `x`-axis tangentially!).\n"
                "\u2022 **`\u0394 < 0`:** **Zero real roots** (parabola floats strictly above or strictly below the `x`-axis).",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.curve_graph(c, x, y, w, h, kind="parabola", coeffs=(1, -4, 4), xlim=(-1, 5), ylim=(-2, 9), label="\u0394 = 0: touches at x = 2"),
                "h": 58,
                "cap": "When \u0394 = b\u00b2 - 4ac = 0, the vertex sits directly on the x-axis (repeated root).",
            },
        },
        {
            "num": "6.4",
            "title": "`[EXTENDED]` Disguised Quadratics (`u`-Substitution)",
            "Badge": "CRITERION A, C  \u2666  FORM  \u2666  [EXTENDED]",
            "paragraphs": [
                "Any three-term equation `a[g(x)]^2 + b[g(x)] + c = 0` where one power is **double** the other collapses via **`u = g(x)`**! Classic families: **biquadratics** (`u = x^2 \u2265 0`), **radical quadratics** (`u = \u221ax \u2265 0`), and **exponential quadratics** (`u = 2^x > 0`—reject any `u \u2264 0`!).",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "`[EXTENDED]` Non-Monic Completing the Square & Maximum Value",
            "problem": "Express `-2x^2 + 12x - 11` in the form `a(x - h)^2 + k` and state its maximum value.",
            "steps": [
                ("Factor `-2` from `x^2` and `x` terms!", "`-2(x^2 - 6x) - 11`"),
                ("Complete inside & distribute `-2`!", "`-2[(x - 3)^2 - 9] - 11 = -2(x - 3)^2 + 18 - 11 = -2(x - 3)^2 + 7`"),
            ],
            "answer": "`-2(x - 3)^2 + 7`; maximum value `7` at `x = 3`",
            "check": "Expand `-2(x^2 - 6x + 9) + 7 = -2x^2 + 12x - 11` \u2713!",
        },
        {
            "title": "Exact Surd & Decimal Roots via Quadratic Formula",
            "problem": "Solve `2x^2 - 6x - 3 = 0` in simplified surd form and to `2` d.p.",
            "steps": [
                ("Identify `a = 2, b = -6, c = -3` \u2192 `\u0394`", "`\u0394 = (-6)^2 - 4(2)(-3) = 36 + 24 = 60`"),
                ("Substitute & simplify `\u221a60 = 2\u221a15`!", "`x = (6 \u00b1 2\u221a15) / 4 = (3 \u00b1 \u221a15) / 2` (`x \u2248 3.44` or `-0.44`)"),
            ],
            "answer": "`x = (3 \u00b1 \u221a15) / 2` (`3.44` or `-0.44`)",
            "check": "Divide BOTH `6` AND `2\u221a15` by `2` when simplifying `/4` to `/2`!",
        },
        {
            "title": "`[EXTENDED]` Discriminant Parameter Problem (`Repeated Root`)",
            "problem": "Find all values of `k` for which `kx^2 + (2k + 2)x + (k + 3) = 0` (`k \u2260 0`) has **equal roots**.",
            "steps": [
                ("Set `\u0394 = b^2 - 4ac = 0`", "`(2k + 2)^2 - 4(k)(k + 3) = 0`"),
                ("Expand & solve", "`(4k^2 + 8k + 4) - (4k^2 + 12k) = 0 \u21d2 -4k + 4 = 0 \u21d2 k = 1` (`\u2260 0`)"),
            ],
            "answer": "`k = 1`",
            "check": "At `k = 1`: `x^2 + 4x + 4 = (x + 2)^2 = 0` (repeated root `x = -2`) \u2713!",
        },
        {
            "title": "`[EXTENDED]` Disguised Exponential Quadratic!",
            "problem": "Solve `3^{2x} - 12 \u00b7 3^x + 27 = 0`.",
            "steps": [
                ("Let `u = 3^x > 0` (`note 3^{2x} = (3^x)^2 = u^2`!)", "`u^2 - 12u + 27 = (u - 3)(u - 9) = 0 \u21d2 u = 3` or `u = 9`"),
                ("Undo substitution `3^x = u`!", "`3^x = 3^1 \u21d2 x = 1`, or `3^x = 3^2 \u21d2 x = 2`"),
            ],
            "answer": "`x = 1` or `x = 2`",
            "check": "Never stop at `u = 3, 9`—always back-substitute to find **`x`**!",
        },
        {
            "title": "`[EXTENDED]` Biquadratic Where One `u`-Branch Has No Real Roots",
            "problem": "Find all **real** solutions of `x^4 - 5x^2 - 36 = 0`.",
            "steps": [
                ("Let `u = x^2 \u2265 0`", "`u^2 - 5u - 36 = (u - 9)(u + 4) = 0 \u21d2 u = 9` or `u = -4`"),
                ("Solve `x^2 = 9` and reject `x^2 = -4` over `\u211d`!", "`x = \u00b13` (`only 2 real roots`, not `4`!)"),
            ],
            "answer": "`x = 3` or `x = -3`",
            "check": "`3^4 - 5(3^2) - 36 = 81 - 45 - 36 = 0` \u2713.",
        },
        {
            "title": "Revenue Optimization via Completing the Square",
            "problem": "A theatre sells `400` tickets at `$20` each. Every `$1` price rise (`p = 20 + x`) loses `10` patrons (`n = 400 - 10x`). Find the ticket price that **maximises revenue** and the maximum revenue.",
            "steps": [
                ("Model `R(x) = (20 + x)(400 - 10x)`", "`R(x) = -10x^2 + 200x + 8000 = -10(x^2 - 20x) + 8000 = -10(x - 10)^2 + 9000`"),
                ("Read peak at `x = 10`", "Optimal price `20 + 10 = $30` (`300` patrons), Max Revenue `= $9,000`!"),
            ],
            "answer": "Price `$30`, Maximum Revenue `$9,000`",
            "check": "Beats initial `$20 \u00d7 400 = $8,000` by `$1,000` \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Typing `-6^2 = -36` Instead of `(-6)^2 = +36` in `b^2 - 4ac`!", "work": "`b = -6 \u21d2 b^2 - 4ac = -36 - 4(2)(-3) = -12 < 0`!", "prompt": "`b^2` is ALWAYS `\u2265 0` for real `b`!", "fix": "Bracket **`(-6)^2 = +36`** every single time!"},
        {"title": "Dividing Only `-b` by `2a` (`-b/(2a) \u00b1 \u221a\u0394`!)", "work": "Short fraction bar missed `\u00b1\u221a\u0394`.", "prompt": "The ENTIRE `-b \u00b1 \u221a\u0394` sits over `2a`!", "fix": "`(-b \u00b1 \u221a\u0394) / (2a)`."},
        {"title": "Forgetting to Multiply `-(h^2)` by `a` in `a(x - h)^2 + k`!", "work": "`2(x^2 - 6x) + 7 = 2(x - 3)^2 - 9 + 7`!", "prompt": "`-9` was INSIDE `2[\u22ef]`!", "fix": "`2[(x - 3)^2 - 9] + 7 = 2(x - 3)^2 - 18 + 7 = 2(x - 3)^2 - 11`!"},
        {"title": "Reading Vertex `(3, -11)` Off `2(x - 3)^2 - 11` as `(-3, -11)`!", "work": "Flipped neither sign or flipped `k`'s sign.", "prompt": "Ask: what `x` makes `(x - 3)^2 = 0`?!", "fix": "`x = +3` (`h` flips sign inside `(x - h)^2`; `k = -11` keeps its sign)!"},
        {"title": "Stopping at `u = 3, 9` in a Disguised Quadratic!", "work": "Wrote `x = 3, 9` when `u = 3^x`.", "prompt": "Always check which variable was requested!", "fix": "Undo `3^x = 3 \u21d2 x = 1` and `3^x = 9 \u21d2 x = 2`."},
        {"title": "Cancelling `6` and `4` in `(6 \u00b1 \u221a60)/4 = (3 \u00b1 \u221a60)/2`!", "work": "Divided `6` and `4` by `2` without dividing `\u221a60`!", "prompt": "Simplify `\u221a60 = 2\u221a15` FIRST, then factor `2` from the whole numerator!", "fix": "`2(3 \u00b1 \u221a15)/4 = (3 \u00b1 \u221a15)/2`."},
        {"title": "Forgetting `-4ac` Turns POSITIVE When `c < 0`!", "work": "`36 - 4(2)(-3) = 36 - 24 = 12`.", "prompt": "Count negative signs in `-4 \u00d7 2 \u00d7 (-3)` (`two negatives = +24`)!", "fix": "`36 + 24 = 60`."},
        {"title": "Keeping `k = 0` When `kx^2 + \u22ef = 0` Was Stated as a Quadratic!", "work": "Included `k = 0` for two equal quadratic roots.", "prompt": "If `k = 0`, is `kx^2 + \u22ef` even quadratic (`degree 2`)?!", "fix": "Verify `a = k \u2260 0`!"},
    ],
    "challenge_spotlight": {
        "title": "`[EXTENDED]` Vieta's Root–Coefficient Formulas (`r_1 + r_2 = -b/a` & `r_1 r_2 = c/a`!)",
        "problem": "Without solving `2x^2 - 7x + 4 = 0` (whose roots `\u03b1, \u03b2` are messy surds!), find the **exact rational value** of `\u03b1^2 + \u03b2^2`!",
        "hint": "Expand `ax^2 + bx + c \u2261 a(x - \u03b1)(x - \u03b2) = a(x^2 - (\u03b1+\u03b2)x + \u03b1\u03b2)` \u21d2 `\u03b1 + \u03b2 = 7/2` and `\u03b1\u03b2 = 2`, then use `\u03b1^2 + \u03b2^2 = (\u03b1 + \u03b2)^2 - 2\u03b1\u03b2`!",
        "solution_outline": "`\u03b1^2 + \u03b2^2 = (7/2)^2 - 2(2) = 49/4 - 4 = 33/4`—in `10` seconds with zero square roots!",
    },
    "applications_title": "Ballistic Safety Envelopes, Pricing Revenue Optimization, Bridge Arch Paraboloids & Optics",
    "idu": ("Sciences (Physics — 2D Projectile Motion)", "Solving `y = x tan \u03b8 - g x^2 / (2 v_0^2 cos^2\u03b8)` as a quadratic in `x` (or `tan \u03b8`!)."),
    "service": "Community Project: Pricing charity concert tickets via quadratic demand curves to maximise scholarship funds.",
    "rubrics": default_rubrics(4, "Charity Concert Pricing & Projectile Clearance"),
    "summary": [
        "Vertex form: `ax^2 + bx + c = a(x - h)^2 + k` with vertex `(h, k)` (`h = -b/(2a)`).",
        "Quadratic formula: `x = (-b \u00b1 \u221a(b^2 - 4ac)) / (2a)` (`a \u2260 0`).",
        "Discriminant `\u0394 = b^2 - 4ac`: `> 0` (`2` real), `= 0` (`1` repeated / tangent), `< 0` (`0` real).",
        "**`[EXTENDED]`** Disguised quadratics `a[g(x)]^2 + b[g(x)] + c = 0`: substitute `u = g(x)` and check domain of `u`.",
    ],
    "glossary": [
        ("Completing the square", "Rewriting `ax^2 + bx + c` as `a(x - h)^2 + k` by forming a binomial square."),
        ("Discriminant (`\u0394`)", "`b^2 - 4ac`, governing multiplicity and nature of quadratic roots."),
        ("Disguised quadratic", "Equation reducible to `au^2 + bu + c = 0` via substitution `u = g(x)`."),
        ("Vieta's formulas", "Sum of roots `-b/a` and product of roots `c/a` of `ax^2 + bx + c = 0`."),
    ],
    "reflections": [
        "How did Al-Khwarizmi's visual `(x + b/(2a))^2` square turn a seemingly mysterious formula into pure geometry?",
        "Why does vertex form `a(x - h)^2 + k` find global maxima and minima instantly without needing calculus?",
        "How does `(x - h)^2 \u2265 0` dictate the **Range** of a quadratic function? Let's formalise **Functions, Domain & Range** in Chapter 7!",
        "Notice how Vieta's `\u03b1 + \u03b2 = -b/a` also confirms the axis of symmetry `x = (\u03b1 + \u03b2)/2 = -b/(2a)`!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
