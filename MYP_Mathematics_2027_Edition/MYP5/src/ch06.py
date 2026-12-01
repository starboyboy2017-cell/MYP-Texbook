"""MYP Mathematics 5 — Chapter 06: Function Transformations, Composites f(g(x)) and Inverses f^{-1}(x)."""
import diagrams as D
from qgen_myp5 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 6,
    "branch": "Algebra",
    "unit_title": "Functional Transformations, Composition Pipelines & Invertibility",
    "title": "Relations, Functions, Domain & Range, Transformations, Composites and Inverses",
    "kicker": "ALGEBRA  \u00b7  STANDARD & [EXTENDED]  \u00b7  FUNCTIONS, TRANSFORMATIONS, COMPOSITES & INVERSES",
    "key_concept": "Relationships",
    "related_concepts": "Change, Representation, Equivalence",
    "global_context": "Identities and relationships",
    "exploration": "identity formation; self-esteem; status; roles and role models",
    "soi": "Transformations, compositions, and inverse symmetries organize functional relationships through equivalent algebraic and geometric representations of reversible change.",
    "factual": "How do maximal domains/ranges, combined transformations `a f(b(x - h)) + k`, composite pipelines `(f ∘ g)(x)`, and inverse reflections `f^{-1}(x)` work?",
    "conceptual": "Why do input changes inside `f(b(x - h))` act inversely along the horizontal axis, and why does `y = x` reflection require one-to-one bijectivity?",
    "debatable": "In digital identity verification, why must cryptographic one-way functions be easy to compute forward yet practically non-invertible without a key?",
    "concept_link": "Mapping pipelines and `y = x` symmetry reveal **relationships** of **change** and inverse **equivalence** across algebraic and graphical **representations**.",
    "gc_link": "Linked to **Identities and relationships** (*identity formation; self-esteem; status; roles and role models*), bijective encodings protect digital identities and reversible credentials.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (inside-x inverse horizontal operations vs outside-y direct operations) & Communication",
    "intro": (
        "Every graph in IB Mathematics—parabola, hyperbola, exponential, logarithm, or sine wave—moves by the **same "
        "four geometric rules**! Chapter 6 unifies **translations, reflections, and vertical/horizontal stretches** "
        "`y = a f(b(x - h)) + k`, and builds the **`[EXTENDED]` algebra of composite functions `(f \u2218 g)(x)`**, "
        "**one-to-one domain restrictions**, and **inverse functions `f^{-1}(x)`**."
    ),
    "objectives": [
        "Map coordinates, domains, ranges, and asymptotes under `y = a f(b(x - h)) + k` (`translations, reflections & stretches`).",
        "**`[EXTENDED]`** Form and evaluate composite functions `(f \u2218 g)(x) = f(g(x))`, state composite domains, and show `f \u2218 g \u2260 g \u2218 f`.",
        "**`[EXTENDED]`** Apply the **Horizontal Line Test** to determine one-to-one invertibility and restrict domains of quadratics (`x \u2265 h`).",
        "**`[EXTENDED]`** Derive `f^{-1}(x)` for linear, rational, exponential/logarithmic, and domain-restricted quadratic functions, using `Dom(f^{-1}) = Ran(f)` and reflection in `y = x`.",
    ],
    "prior": "MYP 4 Chapter 7 (Function notation, domain, range & modulus) & MYP 5 Chapter 3 (`e^x` and `ln x` as inverses)",
    "warmup_diag": lambda c, x, y, w, h: D.linear_graph(c, x, y, w, h, xlim=(-5, 6), ylim=(-5, 6), lines=((2.0, -2.0, "y = f(x)"), (0.5, 1.0, "y = f^-1(x)"), (1.0, 0.0, "y = x"))),
    "warmup_diag_h": 58,
    "explore": {
        "title": "Why Does `f(x - 3)` Shift RIGHT `+3` and `f(2x)` Compress by `1/2` (`Everything Inside x Acts Backwards!`)?",
        "intro": "Suppose `f(u)` hits its peak when its input bracket `u = 0`.",
        "steps": [
            "In `g(x) = f(x - 3)`, when does the bracket `x - 3` equal `0`? At **`x = +3`** (`shifted RIGHT 3`)!",
            "In `h(x) = f(2x)`, when does `2x` reach `10`? Already at **`x = 5`** (`compressed horizontally by scale factor 1/2`)!",
            "Meanwhile **outside** operations act directly on `y`: `3f(x) + 4` multiplies `y` by `3` and adds `4` (`(x, y) \u2192 (x/b + h,  ay + k)`)!",
        ],
        "conjecture": "Every `x`-change inside `f(\u22ef)` solves for the new `x` that reproduces the old input—explaining why horizontal operations invert!",
    },
    "sections": [
        {
            "num": "6.1",
            "title": "Relations vs Functions, Function Notation `f(x)`, `[EXTENDED]` Domain, Range & Modulus `|f(x)|`",
            "crit": "A, C",
            "paragraphs": [
                "A **relation** is any set of ordered pairs `(x, y)`; it is a **function** iff every input `x` maps to **at most one** output `y` (**Vertical Line Test** — e.g., circle `x^2 + y^2 = 9` fails, whereas `y = x^2` passes as a many-to-one function!).\n"
                "\u2022 **`[EXTENDED]` Natural Domain & Range:** Unless restricted, `Dom(f)` excludes division by zero (`Q(x) \u2260 0`), negative even radicands (`g(x) \u2265 0` inside `\u221ag(x)`), and non-positive logarithm arguments (`h(x) > 0` inside `log h(x)`). A **sign diagram** marks zeros (`0`) and vertical asymptotes (`undefined` dashed ticks) along a number line to display `+` and `-` intervals at a glance.\n"
                "\u2022 **`[EXTENDED]` Modulus Transformations:** **`y = |f(x)|`** keeps points where `f(x) \u2265 0` unchanged and **reflects negative dips below the `x`-axis upward** across `y = 0`; **`y = f(|x|)`** erases `x < 0` and mirrors the right half (`x \u2265 0`) symmetrically across the `y`-axis!",
            ],
            "key_terms": [
                ("Vertical Line Test", "Graph represents a function iff no vertical line `x = c` intersects it more than once."),
                ("Sign diagram", "Number-line summary showing roots, undefined points, and positive/negative intervals of `f(x)`."),
            ],
        },
        {
            "num": "6.2",
            "title": "`[EXTENDED]` Master Transformation Law: Translations, Reflections & Stretches",
            "Badge": "CRITERION A, C  \u2666  REPRESENTATION  \u2666  STANDARD",
            "paragraphs": [
                "Starting from parent point `P(x_0, y_0)` on `y = f(x)`:\n"
                "\u2022 **Translation `(h, k)`:** `y = f(x - h) + k \u2192 (x_0 + h, y_0 + k)`.\n"
                "\u2022 **Reflections:** `y = -f(x)` reflects in the **`x`-axis** `(x_0, -y_0)`; `y = f(-x)` reflects in the **`y`-axis** `(-x_0, y_0)`.\n"
                "\u2022 **Stretches:** `y = a f(x)` stretches **vertically** by factor `|a|` (`(x_0, a y_0)`); `y = f(bx)` stretches **horizontally** parallel to the `x`-axis by factor **`1/|b|`** (`(x_0 / b, y_0)`)!",
            ],
            "key_terms": [
                ("Horizontal scale factor", "`y = f(bx)` scales all `x`-coordinates by `1/b` (NOT `b`!)."),
                ("Invariant point", "Point unchanged by a transformation (e.g., `x`-intercepts under `y = a f(x)`)."),
            ],
        },
        {
            "num": "6.3",
            "title": "`[EXTENDED]` Composite Functions `(f \u2218 g)(x) = f(g(x))`",
            "Badge": "CRITERION A, C  \u2666  RELATIONSHIPS  \u2666  [EXTENDED]",
            "paragraphs": [
                "The composite **`(f \u2218 g)(x) = f(g(x))`** feeds `x` into **`g` FIRST**, then feeds output `g(x)` into **`f` SECOND**! Composition is **NOT commutative** (`f(g(x)) \u2260 g(f(x))` in general), and `x` belongs to `Dom(f \u2218 g)` if and only if **`x \u2208 Dom(g)` AND `g(x) \u2208 Dom(f)`**!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.func_machine(c, x, y, w, h, op1="g (first!)", op2="f (second!)", inp="x", out="f(g(x))"),
                "h": 54,
                "cap": "[EXTENDED] Inside-out execution order of (f o g)(x) = f(g(x)): g acts first, then f.",
            },
        },
        {
            "num": "6.4",
            "title": "`[EXTENDED]` One-to-One Functions & Inverse Algebra `f^{-1}(x)`",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  [EXTENDED]",
            "paragraphs": [
                "A function `f` possesses an inverse function **`f^{-1}`** (`f(f^{-1}(x)) = x` and `f^{-1}(f(x)) = x`) **if and only if `f` is one-to-one**—meaning every horizontal line cuts `y = f(x)` **at most once** (**Horizontal Line Test**).\n"
                "**Four-Step Inverse Algorithm:** (1) Write `y = f(x)`; (2) interchange `x \u2194 y`; (3) solve algebraically for `y = f^{-1}(x)`; (4) record **`Dom(f^{-1}) = Ran(f)`** and **`Ran(f^{-1}) = Dom(f)`**! Geometrically, `y = f^{-1}(x)` is the **exact reflection of `y = f(x)` in the mirror line `y = x`**.",
            ],
        },
        {
            "num": "6.5",
            "title": "`[EXTENDED]` Domain Restriction & Self-Inverse Functions",
            "Badge": "CRITERION B, C  \u2666  CHANGE  \u2666  [EXTENDED]",
            "paragraphs": [
                "Many-to-one quadratics `f(x) = a(x - h)^2 + k` become invertible once we **restrict the domain at the vertex `x = h`**: choosing **`x \u2265 h`** selects the right branch `f^{-1}(x) = h + \u221a((x - k)/a)`, whereas **`x \u2264 h`** selects `h - \u221a((x - k)/a)`!\n"
                "A function satisfying **`f^{-1}(x) \u2261 f(x)`** (so `f(f(x)) = x`, graph symmetric across `y = x`, e.g., `f(x) = k/x` or `(ax + b)/(cx - a)`) is called **self-inverse**!",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "`[EXTENDED]` Natural Domain, Range & Sign Diagram of a Radical–Rational Function",
            "problem": "Find the natural real domain of `f(x) = \u221a(x + 4) / (x - 2)` and construct the sign diagram of `g(x) = (x + 3)(x - 1) / (x - 4)`.",
            "steps": [
                ("Combine radical (`\u2265 0`) and denominator (`\u2260 0`) constraints for `f`", "`x + 4 \u2265 0 \u21d2 x \u2265 -4` AND `x - 2 \u2260 0 \u21d2 x \u2260 2`, giving `Dom(f) = [-4, 2) \u222a (2, \u221e)`!"),
                ("Mark zeros `-3, 1` and undefined VA `4` on `g`'s sign line", "Testing `x = -4 (-), 0 (+), 2 (-), 5 (+)` gives `g(x) > 0` on `(-3, 1) \u222a (4, \u221e)` and `g(x) < 0` on `(-\u221e, -3) \u222a (1, 4)`!"),
            ],
            "answer": "`Dom(f) = [-4, 2) \u222a (2, \u221e)`; `g` has zeros `-3, 1`, VA `x = 4`, signs `- | + | - | +`",
            "check": "Sign diagrams prevent every algebraic sign slip before graphing or solving Chapter 9 inequalities!",
        },
        {
            "title": "Tracking a Turning Point Through Combined Transformations",
            "problem": "Curve `y = f(x)` has a local maximum at `M(-4, 6)`. Find the image of `M` on `y = -2 f((1/2)x - 1) + 5` (first rewrite inside as `f((1/2)(x - 2))`!).",
            "steps": [
                ("Factor `b = 1/2` inside `f`!", "`(1/2)x - 1 = (1/2)(x - 2)`: horizontal stretch `\u00d7 2` then shift `+2` `\u21d2 x' = 2(-4) + 2 = -6` (check: `(1/2)(-6) - 1 = -4` \u2713!)"),
                ("Apply vertical `-2y + 5`", "`y' = -2(6) + 5 = -7` (reflection turns max into a **local minimum**!)"),
            ],
            "answer": "Local minimum at `M'(-6, -7)`",
            "check": "Setting `(1/2)x' - 1 = -4 \u21d2 x' = -6` never misses horizontal order of operations!",
        },
        {
            "title": "`[EXTENDED]` Solving a Composite Equation `(f \u2218 g)(x) = k`",
            "problem": "Given `f(x) = 2x - 5` and `g(x) = x^2 - 3x`, solve `(f \u2218 g)(x) = 3`.",
            "steps": [
                ("Form `f(g(x))`", "`f(x^2 - 3x) = 2(x^2 - 3x) - 5 = 2x^2 - 6x - 5`"),
                ("Set equal to `3` & factorise", "`2x^2 - 6x - 8 = 0 \u21d2 x^2 - 3x - 4 = 0 \u21d2 (x - 4)(x + 1) = 0 \u21d2 x = 4` or `x = -1`"),
            ],
            "answer": "`x = 4` or `x = -1`",
            "check": "`g(4) = 4 \u2192 f(4) = 3` \u2713; `g(-1) = 4 \u2192 f(4) = 3` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Inverse of a Rational Function `(ax + b)/(cx + d)`",
            "problem": "For `f(x) = (4x + 3)/(x - 2)` (`x \u2260 2`), find `f^{-1}(x)` and state its domain and range.",
            "steps": [
                ("Swap `x \u2194 y` and cross-multiply", "`x = (4y + 3)/(y - 2) \u21d2 xy - 2x = 4y + 3`"),
                ("Collect `y` on LHS & factor!", "`y(x - 4) = 2x + 3 \u21d2 f^{-1}(x) = (2x + 3)/(x - 4)`"),
            ],
            "answer": "`f^{-1}(x) = (2x + 3)/(x - 4)`, domain `x \u2260 4`, range `y \u2260 2`",
            "check": "Notice `Dom(f^{-1}): x \u2260 4` matches `HA(f): y = 4`, and `Ran(f^{-1}): y \u2260 2` matches `Dom(f): x \u2260 2` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Inverse of a Domain-Restricted Quadratic",
            "problem": "Let `f(x) = x^2 - 6x + 11` for `x \u2264 3`. Express `f` in vertex form, state its range, and find `f^{-1}(x)` with its domain.",
            "steps": [
                ("Complete the square", "`f(x) = (x - 3)^2 + 2`; since `(x - 3)^2 \u2265 0`, `Ran(f)` is `y \u2265 2`"),
                ("Solve `x = (y - 3)^2 + 2` choosing the `y \u2264 3` branch!", "`(y - 3)^2 = x - 2 \u21d2 y - 3 = -\u221a(x - 2)` (**minus sign** because `y \u2264 3`!) `\u21d2 f^{-1}(x) = 3 - \u221a(x - 2)`"),
            ],
            "answer": "`f^{-1}(x) = 3 - \u221a(x - 2)` for `x \u2265 2`",
            "check": "Test `x = 1` in `f`: `f(1) = 6`, and `f^{-1}(6) = 3 - \u221a4 = 1` \u2713 (`+` sign would give `5 \u2269 3`!).",
        },
        {
            "title": "`[EXTENDED]` Intersection of `y = f(x)` and `y = f^{-1}(x)` Shortcut!",
            "problem": "For `f(x) = x^2 - 2x + 4` (`x \u2265 1`), find the coordinates where `y = f(x)` intersects `y = f^{-1}(x)`.",
            "steps": [
                ("Use symmetry across `y = x` (`f` strictly increasing on `x \u2265 1`)!", "Instead of squaring ugly radicals in `f(x) = f^{-1}(x)`, solve **`f(x) = x`** on `x \u2265 1`!"),
                ("Solve `x^2 - 2x + 4 = x`", "`x^2 - 3x + 4 = 0 \u21d2 \u0394 = 9 - 16 = -7 < 0` \u21d2 **no intersection points**!"),
            ],
            "answer": "The graphs of `f` and `f^{-1}` do NOT intersect (`f(x) > x` for all `x \u2265 1`)",
            "check": "Vertex `(1, 3)` lies strictly above `y = x`, and its reflection `(3, 1)` lies strictly below `y = x`!",
        },
        {
            "title": "`[EXTENDED]` Finding Composite Domain Restrictions",
            "problem": "Given `f(x) = \u221a(x - 4)` and `g(x) = 10 - 2x`, find `(f \u2218 g)(x)` and its largest real domain.",
            "steps": [
                ("Form `f(g(x))`", "`f(10 - 2x) = \u221a((10 - 2x) - 4) = \u221a(6 - 2x)`"),
                ("Require `g(x) \u2208 Dom(f)` (`g(x) \u2265 4`)", "`6 - 2x \u2265 0 \u21d2 2x \u2264 6 \u21d2 x \u2264 3`"),
            ],
            "answer": "`(f \u2218 g)(x) = \u221a(6 - 2x)` with domain `(-\u221e, 3]`",
            "check": "At `x = 4`, `g(4) = 2`, and `f(2) = \u221a(-2)` is not real \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Confusing `f^{-1}(x)` (Inverse Function) With `1 / f(x)` (Reciprocal)!", "work": "`f(x) = 3x + 2 \u21d2 f^{-1}(x) = 1/(3x + 2)`.", "prompt": "In function notation `-1` means **functional inverse**, NOT exponent `-1`!", "fix": "`f^{-1}(x) = (x - 2)/3`, whereas `(f(x))^{-1} = 1/(3x + 2)`."},
        {"title": "Evaluating `fg(x)` Left-to-Right Instead of Inside-Out!", "work": "Computed `g(f(x))` when asked for `(f \u2218 g)(x)`.", "prompt": "`(f \u2218 g)(x)` means **`f(g(x))`**—`g` is closest to `x`!", "fix": "Always write parentheses `f(g(x))` first."},
        {"title": "Multiplying `x` by `b` Instead of `1/b` in `y = f(bx)`!", "work": "`y = f(3x)` stretched `x`-coordinates `\u00d7 3`.", "prompt": "Solve `3x_{new} = x_{old} \u21d2 x_{new} = x_{old} / 3`!", "fix": "`y = f(bx)` has horizontal scale factor **`1/b`**."},
        {"title": "Forgetting to Factor `b` in `f(bx - c) = f(b(x - c/b))`!", "work": "Said `f(2x - 6)` shifts right `6`.", "prompt": "`2x - 6 = 2(x - 3)`—when `x = 3`, bracket is `0`!", "fix": "Factor `b` first: stretch `1/2` then shift `+3`."},
        {"title": "Picking `+` Automatically on `y - h = \u00b1\u221a(\u22ef)` When `Dom(f)` Was `x \u2264 h`!", "work": "Wrote `f^{-1}(x) = 3 + \u221a(x - 2)` when `Dom(f)` was `x \u2264 3`.", "prompt": "`Ran(f^{-1})` MUST equal `Dom(f)` (`\u2264 3`)!", "fix": "Match `\u00b1` to the restricted domain branch (`x \u2264 h \u2192 -`, `x \u2265 h \u2192 +`)."},
        {"title": "Leaving `y` on BOTH Sides of Rational Inverse!", "work": "`x = (4y+3)/(y-2) \u21d2 y = x(y-2)/4 - 3/4`.", "prompt": "`f^{-1}(x)` must depend ONLY on `x`!", "fix": "Expand `xy - 2x = 4y + 3` and factor `y(x - 4) = 2x + 3`."},
        {"title": "Writing `f^2(x) = (f(x))^2` When IB Notation Defines `f^2(x) = f(f(x))`!", "work": "Squared `f(x)` instead of composing `f` with itself.", "fix": "Check problem notation carefully: in function iteration `f^2(x) = (f \u2218 f)(x)`."},
        {"title": "Omitting the Domain of `f^{-1}(x)`!", "work": "Wrote `f^{-1}(x) = 3 - \u221a(x - 2)` with no domain.", "fix": "Always state `Dom(f^{-1}) = Ran(f)` (`x \u2265 2`)."},
    ],
    "challenge_spotlight": {
        "title": "`[EXTENDED]` When Does `f(x) = (ax + b)/(cx + d)` Become Its Own Inverse (`f^{-1} \u2261 f`)?!",
        "problem": "Prove that `f(x) = (ax + b)/(cx + d)` (`ad - bc \u2260 0, c \u2260 0`) is **self-inverse** if and only if **`d = -a`**!",
        "hint": "Compare `f^{-1}(x) = (-dx + b)/(cx - a) = (dx - b)/(-cx + a)` or compute `f(f(x)) = x`!",
        "solution_outline": "Swapping `x \u2194 y` gives `f^{-1}(x) = (-dx + b)/(cx - a) = (dx - b)/(-cx + a)`; matching `f^{-1}(x) \u2261 (ax + b)/(cx + d)` with `c \u2260 0` forces `-d = a`, i.e. **`d = -a`** (e.g., `(3x + 5)/(x - 3)`)!",
    },
    "applications_title": "Public-Key Cryptography (`Encryption E` & `Decryption E^{-1}`), Currency/Tax Pipelines & Signal Processing",
    "idu": ("Design (Digital Cryptography & Reversible Ciphers)", "Modelling encryption–decryption protocols as one-to-one bijections `D = E^{-1}` so `D(E(m)) = m` recovers every plaintext message uniquely."),
    "service": "Personal Project: Building a multi-currency + shipping + VAT composite cost calculator for a student fair-trade cooperative.",
    "rubrics": default_rubrics(4, "Self-Inverse Rational Families & Transformation Geometry"),
    "summary": [
        "Master mapping: `P(x_0, y_0)` on `y = f(x)` maps to `(x_0 / b + h,  a y_0 + k)` on `y = a f(b(x - h)) + k`.",
        "**`[EXTENDED]`** Composite `(f \u2218 g)(x) = f(g(x))` executes `g` first, then `f` (`f \u2218 g \u2260 g \u2218 f`).",
        "**`[EXTENDED]`** `f^{-1}` exists iff `f` is one-to-one (Horizontal Line Test); `Dom(f^{-1}) = Ran(f)`, `Ran(f^{-1}) = Dom(f)`, and `y = f^{-1}(x)` reflects `y = f(x)` in `y = x`.",
    ],
    "glossary": [
        ("Composite function", "`(f \u2218 g)(x) = f(g(x))`, applying `g` first and `f` to its output."),
        ("One-to-one (injective)", "Function where `f(x_1) = f(x_2) \u21d2 x_1 = x_2` (passes Horizontal Line Test)."),
        ("Inverse function `f^{-1}`", "Unique function satisfying `f^{-1}(f(x)) = x` and `f(f^{-1}(y)) = y`."),
        ("Self-inverse function", "Function identical to its own inverse (`f^{-1}(x) \u2261 f(x)`, symmetric in `y = x`)."),
    ],
    "reflections": [
        "Why does setting the input bracket `b(x - h)` equal to the old `x_0` clarify every horizontal transformation instantly?",
        "Why must encryption functions in cybersecurity ALWAYS be one-to-one (`bijective`) on their message domain?",
        "How did `Dom(f^{-1}) = Ran(f)` rescue the minus sign in `3 - \u221a(x - 2)`?",
        "Next in Chapter 7: **Number Sequences: Arithmetic, Quadratic, Geometric & Financial Recurrences**!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
