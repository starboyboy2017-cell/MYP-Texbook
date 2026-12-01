"""MYP Mathematics 5 — Chapter 16: Rates of Change, Gradients of Curves and Pre-Calculus Foundations [EXTENDED]."""
import diagrams as D
from qgen_myp5 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 16,
    "branch": "Algebra",
    "unit_title": "Instantaneous Rates of Change, Derivatives, Stationary Points & Kinematics",
    "title": "Rates of Change, Gradients of Curves and Pre-Calculus Foundations [EXTENDED]",
    "kicker": "ALGEBRA  \u00b7  STANDARD & [EXTENDED]  \u00b7  RATES OF CHANGE & CALCULUS FOUNDATIONS",
    "key_concept": "Relationships",
    "related_concepts": "Change, Approximation, Models",
    "global_context": "Scientific and technical innovation",
    "exploration": "systems, models, methods; products, processes and solutions",
    "soi": "As secant approximations shrink toward zero, the derivative captures instantaneous relationships of change to optimize kinematic and engineering models.",
    "factual": "How do first-principles limits, the power rule `nx^{n-1}`, curve tangents/normals, stationary-point tests, kinematics (`s, v, a`), and optimization work?",
    "conceptual": "How does factoring out `h` before taking the limit `h → 0` resolve the paradox of measuring instantaneous change at a single instant?",
    "debatable": "Did Newton and Leibniz discover calculus as an inherent relationship of nature, or invent an approximation language tailored to physics?",
    "concept_link": "Shrinking secant **approximations** into exact derivatives unifies curve gradients, velocity **change**, and non-linear optimization **models** into one **relationship**.",
    "gc_link": "Through **Scientific and technical innovation** (*systems, models, methods; products, processes and solutions*), calculus minimises material waste and models motion.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (taking limits `h \u2192 0` after algebraic cancellation & classifying stationary points) & Transfer",
    "intro": (
        "How can a car have an **instantaneous speed of `90 km/h`** at a single snapshot `t = 4 s` when `'elapsed time = 0'`?! "
        "Newton and Leibniz's answer launched modern science. Chapter 16 connects **Standard** secant vs tangent gradients "
        "and **kinematics speed–time areas** with **`[EXTENDED]` first-principles limits `f'(x) = lim_{h\u21920}[f(x+h)-f(x)]/h`, "
        "power-rule differentiation `d/dx(ax^n) = nax^{n-1}`, tangent & normal lines, stationary turning points `f'(x) = 0`, "
        "and calculus optimization**—giving every student a rock-solid bridge into IB Diploma **AA & AI**!"
    ),
    "objectives": [
        "Distinguish **average rate of change** `(f(b) - f(a))/(b - a)` (`secant`) from **instantaneous rate of change** (`tangent gradient`), and compute distance from **area under speed–time graphs**.",
        "**`[EXTENDED]`** Derive `f'(x)` from **first principles** for quadratics and cubics using `lim_{h\u21920} [f(x + h) - f(x)] / h`.",
        "**`[EXTENDED]`** Differentiate sums of rational/negative powers `ax^n` (`n \u2208 \u211a`) via **`f'(x) = nax^{n-1}`**, and find equations of **tangents and normals**.",
        "**`[EXTENDED]`** Locate and classify **stationary points (`f'(x) = 0`)** via sign charts or `f''(x)`, solve **kinematics `s(t) \u2192 v(t) \u2192 a(t)`**, and optimise 2D/3D designs.",
    ],
    "prior": "MYP 4 Chapter 8 (Graphical tangent gradient estimates) & MYP 5 Chapters 1, 5 & 9 (Indices, polynomials & optimization)",
    "warmup_diag": lambda c, x, y, w, h: D.curve_graph(c, x, y, w, h, kind="parabola", coeffs=(1, -2, 1), xlim=(-1, 4), ylim=(-1, 10), label="y = (x - 1)^2, tangent at x = 2.5", tangent_x=2.5),
    "warmup_diag_h": 58,
    "explore": {
        "title": "Zooming In `1000\u00d7` on `f(x) = x^2` at `x = 3`: Watch `0 / 0` Resolve Into Exact `6`!",
        "intro": "Slide a second point `Q(3 + h, (3 + h)^2)` closer and closer to `P(3, 9)` (`h \u2260 0`):",
        "steps": [
            "Secant gradient `m_{PQ} = ((3 + h)^2 - 9) / h = (9 + 6h + h^2 - 9) / h = (6h + h^2) / h`!",
            "Because `h \u2260 0` before taking the limit, divide cleanly by `h`: **`m_{PQ} = 6 + h`** (`at h = 0.1 \u2192 6.1`; `h = 0.001 \u2192 6.001`)!",
            "Now let **`h \u2192 0`**: **`lim_{h\u21920} (6 + h) = 6`** (`and for general x: lim_{h\u21920} (2x + h) = 2x`)!",
        ],
        "conjecture": "Algebraic factorisation cancels `h` BEFORE letting `h \u2192 0`, turning indeterminate `0 / 0` into the exact derivative function `f'(x)`!",
    },
    "sections": [
        {
            "num": "16.1",
            "title": "Average vs Instantaneous Rate of Change & Speed–Time Trapezoidal Area",
            "Badge": "CRITERION A, D  \u2666  CHANGE  \u2666  STANDARD",
            "paragraphs": [
                "\u2022 **Average rate of change** of `y = f(t)` over `[t_1, t_2]` is the **secant chord gradient** **`\u0394y / \u0394t = (f(t_2) - f(t_1)) / (t_2 - t_1)`**.\n"
                "\u2022 **Instantaneous rate of change** at `t = t_0` is the **gradient of the tangent** to the curve at `(t_0, f(t_0))`.\n"
                "\u2022 **Kinematics Graphs:** On a **displacement–time** graph, gradient = **velocity**; on a **velocity–time** graph, **gradient = acceleration (`m s^{-2}`)** and **signed area under the graph = displacement (`m`)** (approximated for curved `v(t)` via **trapezoidal strips** `(h/2)(y_0 + 2y_1 + \u22ef + 2y_{n-1} + y_n)`)!",
            ],
            "key_terms": [
                ("Secant vs tangent", "Chord through two curve points vs limiting line touching locally with curve's exact slope."),
                ("Trapezoidal rule", "Approximating curved area under `v(t)` using `n` vertical trapeziums of width `\u0394t`."),
            ],
        },
        {
            "num": "16.2",
            "title": "`[EXTENDED]` First Principles & Power-Rule Differentiation (`dy/dx`)",
            "Badge": "CRITERION A, B, C  \u2666  GENERALIZATION  \u2666  [EXTENDED]",
            "paragraphs": [
                "**Definition of the Derivative:** **`f'(x) = dy/dx = lim_{h\u21920} [f(x + h) - f(x)] / h`**.\n"
                "**Power Rule & Linearity (`n \u2208 \u211a`):** **`d/dx(a x^n) = n a x^{n-1}`**, `d/dx(c) = 0`, and `d/dx(f(x) \u00b1 g(x)) = f'(x) \u00b1 g'(x)`!\n"
                "*Crucial Preparation:* Before differentiating, **always rewrite roots, fractions, and products as sums of `ax^n` terms** (`\u221ax = x^{1/2}`, `k/x^2 = k x^{-2}`, `(x + 2)(x - 3) = x^2 - x - 6`—never differentiate top and bottom separately!)!",
            ],
        },
        {
            "num": "16.3",
            "title": "`[EXTENDED]` Tangents, Normals & Stationary Points (`f'(x) = 0`)",
            "Badge": "CRITERION A, C  \u2666  MODELS  \u2666  [EXTENDED]",
            "paragraphs": [
                "At `P(x_0, y_0)` where `y_0 = f(x_0)` and **`m_T = f'(x_0)`**:\n"
                "\u2022 **Tangent line:** **`y - y_0 = m_T (x - x_0)`**;   **Normal line (`\u22a5` tangent):** **`m_N = -1 / m_T`** (`m_T \u2260 0`).\n"
                "\u2022 **Increasing / Decreasing:** `f'(x) > 0 \u21d2` strictly increasing; `f'(x) < 0 \u21d2` strictly decreasing.\n"
                "\u2022 **Stationary Points (`f'(x_0) = 0`):** classify via a **first-derivative sign chart** (`+ \u2192 0 \u2192 -` local max; `- \u2192 0 \u2192 +` local min; `+ \u2192 0 \u2192 +` stationary inflection!) or the **Second-Derivative Test (`f''(x_0) < 0 \u21d2` local max; `f''(x_0) > 0 \u21d2` local min; if `f''(x_0) = 0` inconclusive—use sign chart!)**.",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.curve_graph(c, x, y, w, h, kind="cubic", coeffs=(1, 0, -3, 0), xlim=(-2.4, 2.4), ylim=(-5, 5), label="Max (-1,2) & Min (1,-2)", tangent_x=-1.0),
                "h": 58,
                "cap": "[EXTENDED] Cubic f(x) = x^3 - 3x showing horizontal tangent f'(-1) = 0 at local maximum (-1, 2) and local minimum (1, -2).",
            },
        },
        {
            "num": "16.4",
            "title": "`[EXTENDED]` Calculus Kinematics (`v = ds/dt, a = dv/dt`) & Optimization",
            "Badge": "CRITERION A, D  \u2666  MODELS  \u2666  [EXTENDED]",
            "paragraphs": [
                "Along a straight line with position `s(t)`: **velocity `v(t) = s'(t) = ds/dt`** (`instantaneously at rest / reverses direction when v(t) = 0`!) and **acceleration `a(t) = v'(t) = s''(t)`**.\n"
                "**Five-Step Calculus Optimization:** (1) Express target `Q` in `2` variables; (2) use the given constraint (`volume, perimeter`) to eliminate `1` variable so `Q = Q(x)` with domain `x > 0`; (3) solve `Q'(x) = 0`; (4) **prove** max/min via `Q''(x) < 0` or `> 0`; (5) answer the exact question asked with units!",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "`[EXTENDED]` Differentiating `f(x) = 3x^2 - 4x` from First Principles",
            "problem": "Using `f'(x) = lim_{h\u21920} [f(x + h) - f(x)] / h`, prove from first principles that `f'(x) = 6x - 4`.",
            "steps": [
                ("Expand `f(x + h) - f(x)`", "`[3(x + h)^2 - 4(x + h)] - (3x^2 - 4x) = 3x^2 + 6xh + 3h^2 - 4x - 4h - 3x^2 + 4x = 6xh + 3h^2 - 4h`"),
                ("Divide by `h` (`h \u2260 0`) and let `h \u2192 0`!", "`lim_{h\u21920} (6x + 3h - 4) = 6x - 4` \u25a0"),
            ],
            "answer": "`f'(x) = 6x - 4`",
            "check": "Keep writing `lim_{h\u21920}` on every line UNTIL `h = 0` is actually evaluated—Criterion C gold standard!",
        },
        {
            "title": "`[EXTENDED]` Rewriting Radicals & Quotients Before Differentiating!",
            "problem": "Find `dy/dx` for `y = (4x^3 - 6\u221ax + 2) / x` (`x > 0`), and evaluate `dy/dx` at `x = 4`.",
            "steps": [
                ("Split over single denominator `x` into `ax^n` powers FIRST!", "`y = 4x^2 - 6x^{-1/2} + 2x^{-1}`"),
                ("Apply power rule term by term & plug `x = 4`", "`dy/dx = 8x + 3x^{-3/2} - 2x^{-2}`; at `x = 4`: `8(4) + 3/8 - 2/16 = 32 + 3/8 - 1/8 = 32.25` (`129/4`)"),
            ],
            "answer": "`dy/dx = 8x + 3 / x^{3/2} - 2 / x^2`; at `x = 4`, `dy/dx = 129/4 = 32.25`",
            "check": "Notice `d/dx(-6x^{-1/2}) = (-1/2)(-6)x^{-3/2} = +3x^{-3/2}` (`subtract 1 from -1/2 gives -3/2`, NOT `+1/2`!)!",
        },
        {
            "title": "`[EXTENDED]` Equation of the Normal Line to a Curve",
            "problem": "Find the equation of the **normal** to `y = x^3 - 5x + 3` at the point where `x = 2`.",
            "steps": [
                ("Find `y(2)` and tangent slope `m_T = y'(2)`", "`y(2) = 8 - 10 + 3 = 1 \u2192 P(2, 1)`; `y' = 3x^2 - 5 \u21d2 m_T = y'(2) = 7`"),
                ("Flip & negate for normal `m_N = -1/7`", "`y - 1 = (-1/7)(x - 2) \u21d4 x + 7y - 9 = 0` (`y = -x/7 + 9/7`)"),
            ],
            "answer": "`x + 7y - 9 = 0` (`or y = (-1/7)x + 9/7`)",
            "check": "`P(2, 1)` satisfies `2 + 7(1) - 9 = 0` and `m_T \u00b7 m_N = 7(-1/7) = -1` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Classifying Stationary Points & Intervals of Increase",
            "problem": "For `f(x) = x^3 - 6x^2 + 9x + 2`, find and classify all stationary points and state where `f` is strictly decreasing.",
            "steps": [
                ("Solve `f'(x) = 0`", "`f'(x) = 3x^2 - 12x + 9 = 3(x - 1)(x - 3) = 0 \u21d2 x = 1` or `x = 3`"),
                ("Classify with `f''(x) = 6x - 12`", "`f''(1) = -6 < 0 \u21d2` **local max `(1, 6)`**; `f''(3) = +6 > 0 \u21d2` **local min `(3, 2)`**; decreasing (`f' < 0`) on `(1, 3)`"),
            ],
            "answer": "Local max `(1, 6)`, local min `(3, 2)`; strictly decreasing on `1 < x < 3`",
            "check": "Drop from `y = 6` at `x = 1` down to `y = 2` at `x = 3` confirms `(1, 3)` is decreasing \u2713!",
        },
        {
            "title": "`[EXTENDED]` Cylindrical Can Minimum-Aluminium Optimization!",
            "problem": "A closed cylindrical beverage can (`V = \u03c0 r^2 h = 54\u03c0 cm^3`) has total surface area `A = 2\u03c0 r^2 + 2\u03c0 r h`. Find exact `(r, h)` that **minimises** `A`, and prove it is a minimum!",
            "steps": [
                ("Eliminate `h = 54 / r^2`", "`A(r) = 2\u03c0 r^2 + 2\u03c0 r(54/r^2) = 2\u03c0 r^2 + 108\u03c0 r^{-1}` (`r > 0`)"),
                ("Solve `A'(r) = 0` & verify `A''(r) > 0`!", "`A'(r) = 4\u03c0 r - 108\u03c0 r^{-2} = 0 \u21d2 r^3 = 27 \u21d2 r = 3 cm`, `h = 54/9 = 6 cm` (`height = diameter 2r!`); `A''(3) = 4\u03c0 + 216\u03c0/27 = 12\u03c0 > 0` (**minimum!**)"),
            ],
            "answer": "`r = 3 cm, h = 6 cm` (`h = 2r`), `A_{min} = 54\u03c0 cm^2`",
            "check": "Universal engineering result: every closed minimum-surface cylinder is **square in cross-section (`h = 2r`)**!",
        },
        {
            "title": "`[EXTENDED]` Kinematics: Displacement vs Total Distance Travelled!",
            "problem": "A particle moves along the `x`-axis with `s(t) = t^3 - 6t^2 + 9t` (`m`, `t \u2265 0 s`). Find (a) when it is instantaneously at rest, (b) acceleration at `t = 4 s`, and (c) **total distance travelled** in `0 \u2264 t \u2264 4`!",
            "steps": [
                ("Differentiate `v(t) = 3t^2 - 12t + 9 = 3(t - 1)(t - 3)` and `a(t) = 6t - 12`", "(a) Rest (`v = 0`) at `t = 1 s` and `t = 3 s`; (b) `a(4) = 12 m/s^2`"),
                ("Track turning positions `s(0)=0 \u2192 s(1)=4 \u2192 s(3)=0 \u2192 s(4)=4`!", "(c) Distance sums absolute legs: `|4 - 0| + |0 - 4| + |4 - 0| = 4 + 4 + 4 = 12 m` (whereas net displacement is only `4 m`!)"),
            ],
            "answer": "(a) `t = 1 s, 3 s`; (b) `12 m/s^2`; (c) Total distance `= 12 m`",
            "check": "Always check where `v(t) = 0` inside `[t_1, t_2]` before finding total distance travelled!",
        },
    ],
    "mispractices": [
        {"title": "Differentiating Numerator & Denominator Separately (`d/dx(u/v) \u2260 u'/v'`)!", "work": "`d/dx(4x^3 / x) = 12x^2 / 1 = 12x^2` (instead of `d/dx(4x^2) = 8x`!).", "fix": "Split fractions over a single monomial into `ax^n` powers FIRST before differentiating!"},
        {"title": "Subtracting `1` Wrong Way on Negative Exponents (`x^{-2} \u2192 -2x^{-1}`)!", "work": "`-2 - 1 = -1`.", "prompt": "On the number line, `-2 - 1 = -3`!", "fix": "`d/dx(x^{-2}) = -2x^{-3}` and `d/dx(x^{-1/2}) = (-1/2)x^{-3/2}`."},
        {"title": "Plugging `f'(x)` Expression Straight Into `y - y_0 = m(x - x_0)` as Slope!", "work": "Wrote `y - 1 = (3x^2 - 5)(x - 2)` (a cubic instead of a straight line!).", "prompt": "Tangent slope `m_T` at `x = 2` is a **NUMBER** `f'(2) = 7`!", "fix": "Evaluate `m_T = f'(x_0)` numerically FIRST, then write the linear equation."},
        {"title": "Assuming Every `f'(x_0) = 0` Is a Max or Min (`Forgetting x^3`!)!", "work": "For `f(x) = x^3`, solved `3x^2 = 0 \u21d2 x = 0` and called `(0,0)` a minimum (`f''(0) = 0`!).", "prompt": "`f'(x) = 3x^2 > 0` on BOTH sides of `0`!", "fix": "When `f''(x_0) = 0`, test the sign of `f'(x)` left & right (`(0,0)` is a stationary inflection!)."},
        {"title": "Omitting the Second-Derivative / Sign-Chart Proof in Optimization!", "work": "Found `r = 3` from `A'(r) = 0` and never verified it was a MINIMUM rather than a maximum!", "fix": "Always include `A''(3) > 0` (or sign chart `- \u2192 0 \u2192 +`) to earn the justification mark."},
        {"title": "Using Net Displacement `s(4) - s(0) = 4 m` for Total Distance (`12 m`)!", "work": "Ignored turnarounds at `t = 1` and `t = 3`.", "fix": "Split `[0, 4]` at every root of `v(t) = 0` and sum `|\u0394s|` across each sub-interval."},
        {"title": "Differentiating Constants Like `\u03c0^3` as `3\u03c0^2`!", "work": "`d/dx(x^2 + \u03c0^3) = 2x + 3\u03c0^2`.", "prompt": "`\u03c0^3 \u2248 31.006` is a **constant** (no `x`!)!", "fix": "Derivative of ANY constant (`5, e^2, \u03c0^3, ln 7`) with respect to `x` is **`0`**!"},
        {"title": "Setting `h = 0` BEFORE Cancelling `h` in First Principles!", "work": "Wrote `0 / 0 = 6x`.", "fix": "Factor and cancel `h` (`h \u2260 0`) FIRST, then evaluate `lim_{h\u21920}`."},
    ],
    "challenge_spotlight": {
        "title": "`[EXTENDED]` Preview of Integration (`Antiderivatives`): Reversing `v(t) = s'(t)`!",
        "problem": "If a rocket's vertical velocity is `v(t) = 12t^2 - 4t + 5` (`m/s`) and launchpad height at `t = 0` is `s(0) = 10 m`, reverse the power rule (`antiderivative + C`!) to recover exact position `s(t)`!",
        "hint": "Which function differentiates to `12t^2`? `4t^3`! Don't forget `+ C` determined by `s(0) = 10`!",
        "solution_outline": "`s(t) = 4t^3 - 2t^2 + 5t + C`; `s(0) = 10 \u21d2 C = 10`, so `s(t) = 4t^3 - 2t^2 + 5t + 10` (`and s(2) - s(0) = 34 m` equals the exact area under `v(t)`—the **Fundamental Theorem of Calculus** in IB DP!)!",
    },
    "applications_title": "Packaging Material Minimisation (`h = 2r`), Rocket Kinematics, Marginal Cost Economics `C'(q)` & Drug Peak-Concentration Timing",
    "idu": ("Individuals and Societies (Microeconomics — Profit Maximisation `MR = MC`)", "Proving why total profit `\u03a0(q) = R(q) - C(q)` reaches its peak when `\u03a0'(q) = R'(q) - C'(q) = 0 \u21d4` **Marginal Revenue `=` Marginal Cost**!"),
    "service": "Personal Project: Optimising container geometry for a zero-waste school refill station to minimise bioplastic surface area per litre.",
    "rubrics": default_rubrics(12, "First-Principles Derivative Investigation & Packaging Optimization"),
    "summary": [
        "Secant `(f(b) - f(a))/(b - a)` measures average rate of change; speed–time area gives distance travelled.",
        "**`[EXTENDED]`** First principles: `f'(x) = lim_{h\u21920}[f(x+h)-f(x)]/h`; Power Rule: `d/dx(ax^n) = nax^{n-1}`.",
        "**`[EXTENDED]`** Tangent `m_T = f'(x_0)`, Normal `m_N = -1/m_T`; stationary `f'(x_0) = 0` (`f'' < 0` max, `f'' > 0` min).",
        "**`[EXTENDED]`** Kinematics: `v(t) = s'(t)` and `a(t) = v'(t) = s''(t)` (`split at v = 0 for total distance`).",
    ],
    "glossary": [
        ("Derivative `f'(x)`", "Instantaneous rate of change / tangent gradient function `lim_{h\u21920}[f(x+h)-f(x)]/h`."),
        ("Normal line", "Line through `(x_0, f(x_0))` perpendicular to the curve's tangent (`m_N = -1 / f'(x_0)`)."),
        ("Stationary point", "Point `(x_0, f(x_0))` where `f'(x_0) = 0` (`local max, local min, or inflection`)."),
        ("Marginal rate", "Derivative `C'(q)` or `R'(q)` approximating change from producing one additional unit."),
    ],
    "reflections": [
        "How did factoring out `h` before letting `h \u2192 0` solve Zeno and Newton's `2,000`-year puzzle of instantaneous motion?",
        "Why do soup cans in supermarkets sometimes deviate slightly from `h = 2r` (`double-thick rims/lids change cost weights—Criterion D!`)?",
        "How did reversing `s'(t) = v(t)` give you your first glimpse of IB Diploma **Integral Calculus**?",
        "Next in Chapter 17: our grand finale—**The MYP Personal Project & On-Screen eAssessment Mastery (`Tasks 1, 2 & 3`)**!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
