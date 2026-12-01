"""MYP Mathematics 5 — Chapter 02: Direct and Inverse Variation, Power Models and Dimensional Analysis."""
import diagrams as D
from qgen_myp5 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 2,
    "branch": "Number",
    "unit_title": "Scaling Laws, Power Models & Physical Dimensional Homogeneity",
    "title": "Direct and Inverse Variation, Power Models and Dimensional Analysis",
    "kicker": "NUMBER  \u00b7  STANDARD & [EXTENDED]  \u00b7  VARIATION, SCALING & DIMENSIONS",
    "key_concept": "Relationships",
    "related_concepts": "Change, Models, Generalization",
    "global_context": "Scientific and technical innovation",
    "exploration": "the natural world and its laws",
    "soi": "Power-law models and dimensional generalizations uncover universal scaling relationships governing how physical quantities change across nature.",
    "factual": "How do direct/inverse power laws (`y = kx^n, y = k/x^n`), joint variation, percentage propagation (`Δy/y ≈ n Δx/x`), and `[M^a L^b T^c]` analysis work?",
    "conceptual": "How can dimensional homogeneity determine the form of a physical scaling relationship—such as pendulum period `T ∝ √(L/g)`—before solving differential equations?",
    "debatable": "Are universal power-law relationships like Kepler's `T^2 ∝ R^3` and Kleiber's `B ∝ M^{3/4}` deep laws of nature or statistical idealisations?",
    "concept_link": "Power-variation **models** and dimensional **generalizations** reveal invariant **relationships** of relative **change** across biology, physics, and astronomy.",
    "gc_link": "Exploring **Scientific and technical innovation** (*the natural world and its laws*), inverse-square radiation, orbital mechanics, and metabolic scaling obey power laws.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (dimensional verification of formulas) & Transfer (log-log linearisation in lab investigations)",
    "intro": (
        "Opening **MYP Mathematics 5 (Standard & `[EXTENDED]`)**, Chapter 2 connects algebraic proportion to the "
        "scaling laws governing gravity, acoustics, aerodynamics, and biology: **direct power variation (`y = kx^n`)**, "
        "**inverse power laws (`y = k / x^n`)**, **multiplier scaling without solving for `k`**, **`[EXTENDED]` joint "
        "variation (`z = kx^p / y^q`)**, **dimensional homogeneity** in SI base units, and **`[EXTENDED]` log-log linearisation**."
    ),
    "objectives": [
        "Formulate and solve direct power (`y = kx^n`) and inverse power (`y = k/x^n`, `y = k/\u221ax`) variation models.",
        "Determine exact scaling multipliers when an input variable doubles, triples, or changes by `p%` without computing `k`.",
        "Verify physical formulas and deduce unknown exponents using **SI base-unit dimensional homogeneity** (`m, kg, s, A`).",
        "**`[EXTENDED]`** Model joint variation `z = kx^p / y^q` and recover `(k, n)` from linearised `log(y)` vs `log(x)` plots.",
    ],
    "prior": "MYP 4 Chapter 3 (Direct & inverse power proportion) & MYP 5 Chapter 1 (Fractional indices & bounds)",
    "warmup_diag": lambda c, x, y, w, h: D.curve_graph(c, x, y, w, h, kind="inv_sq", coeffs=(16,), xlim=(0.5, 6), ylim=(0, 25), label="I = k / d^2"),
    "warmup_diag_h": 58,
    "explore": {
        "title": "Galileo's Square-Cube Law: Why Ants Carry `50\u00d7` Their Body Mass Yet Giants Would Collapse!",
        "intro": "Scale every linear dimension `L` of an organism or bridge up by a factor `\u03bb` (`L \u2192 \u03bbL`).",
        "steps": [
            "Bone/pillar cross-sectional **strength** scales with cross-sectional **area**: `A = k_1 L^2 \u2192 \u03bb^2 A`.",
            "Body/structure **weight** scales with **volume**: `M = k_2 L^3 \u2192 \u03bb^3 M`!",
            "Compute the **stress ratio** `Weight / Strength \u221d L^3 / L^2 = L`: scaling `L` by `\u03bb = 10` multiplies weight by `1000` (`10^3`) while bone strength grows only `100`-fold (`10^2`)!",
        ],
        "conjecture": "Non-linear power exponents (`n = 2` vs `n = 3`) explain why scale models cannot simply be enlarged linearly without structural redesign!",
    },
    "sections": [
        {
            "num": "2.1",
            "title": "Direct & Inverse Power Variation (`y = kx^n` and `y = k / x^n`)",
            "Badge": "CRITERION A, D  \u2666  MODELS  \u2666  STANDARD",
            "paragraphs": [
                "Read the wording with surgical care! *'`y` varies directly as the cube of `x`'* means **`y = kx^3`** (NOT `y = kx`!), and *'`I` is inversely proportional to the square of `d`'* means **`I = k / d^2`**. Substitute one known pair `(x_1, y_1)` to lock in the **constant of proportionality `k`**, write the explicit law, and then predict any target value.",
                "**Scale-Factor Shortcut:** If `y = kx^n` and `x` is multiplied by `\u03bb`, then **`y_{new} = k(\u03bb x)^n = \u03bb^n y_{old}`**; if `y = k / x^n`, then **`y_{new} = y_{old} / \u03bb^n`**!",
            ],
            "key_terms": [
                ("Inverse-square law", "`I = k / d^2`: doubling distance `d` cuts intensity `I` to `1/4` (`2^{-2}`)."),
                ("Scaling multiplier", "Factor `\u03bb^n` (direct) or `\u03bb^{-n}` (inverse) when `x \u2192 \u03bbx`."),
            ],
        },
        {
            "num": "2.2",
            "title": "`[EXTENDED]` Joint & Combined Variation (`z = kx^p / y^q`)",
            "Badge": "CRITERION A, C  \u2666  RELATIONSHIPS  \u2666  [EXTENDED]",
            "paragraphs": [
                "Real engineering quantities depend on multiple inputs simultaneously: Ohm–Pouillet wire resistance `R = \u03c1 L / A = k L / d^2`, Newton's gravity `F = G m_1 m_2 / r^2`, and ideal gas pressure `P = k T / V`. Combine all direct factors in the numerator and all inverse factors in the denominator with **one single constant `k`**!",
            ],
        },
        {
            "num": "2.3",
            "title": "Dimensional Analysis & SI Base-Unit Homogeneity",
            "Badge": "CRITERION B, C  \u2666  EQUIVALENCE  \u2666  PROOF",
            "paragraphs": [
                "Every valid physical equation must be **dimensionally homogeneous**: the powers of base units (`[L] = m`, `[M] = kg`, `[T] = s`) on the left-hand side MUST match every additive term on the right-hand side! Express derived units in base form—velocity `m s^{-1}`, acceleration `m s^{-2}`, force `N = kg m s^{-2}`, energy `J = kg m^2 s^{-2}`, density `kg m^{-3}`—and equate exponents of `kg`, `m`, and `s` via simultaneous linear equations!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.bar_model(c, x, y, w, h, parts=(("[kg]^1", 2), ("[m]^1", 2), ("[s]^-2", 3)), total_lbl="1 Newton (N) = kg^1 m^1 s^-2"),
                "h": 56,
                "cap": "Decomposing Force [F] = kg m s^-2 into independent base dimensions to solve unknown power-law exponents.",
            },
        },
        {
            "num": "2.4",
            "title": "`[EXTENDED]` Log–Log Linearisation of Experimental Power Laws",
            "Badge": "CRITERION B, D  \u2666  CHANGE  \u2666  [EXTENDED]",
            "paragraphs": [
                "How do scientists tell whether noisy data follows `y = kx^{1.5}` (Kepler's Third Law `T^2 = k R^3 \u21d4 T = c R^{1.5}`) vs `y = kx^2`? Take base-`10` (or natural) logarithms of `y = kx^n`:\n"
                "**`log_{10}(y) = n \u00b7 log_{10}(x) + log_{10}(k)`** (`Y = nX + C`)!\n"
                "Plotting `Y = log_{10}(y)` against `X = log_{10}(x)` turns ANY power curve into a **straight line** whose **gradient is the exponent `n`** and whose **vertical intercept `C` gives `k = 10^C`**!",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Inverse-Square Solar Irradiance Model",
            "problem": "Solar flux `I` (`W/m^2`) varies inversely as the square of orbital radius `r` (`AU`). At Earth (`r = 1.0 AU`), `I = 1360 W/m^2`. Find (a) `I` at Mars (`r = 1.52 AU`, `3 s.f.`) and (b) `r` where `I = 85 W/m^2`.",
            "steps": [
                ("Find constant `k`", "`I = k / r^2 \u21d2 1360 = k / 1.0^2 \u21d2 k = 1360`"),
                ("Evaluate at Mars & solve inverse", "(a) `I = 1360 / 1.52^2 \u2248 589 W/m^2`; (b) `r^2 = 1360 / 85 = 16 \u21d2 r = 4.0 AU` (`r > 0`)"),
            ],
            "answer": "(a) `589 W/m^2`; (b) `r = 4.0 AU`",
            "check": "At `4\u00d7` Earth's distance, flux drops by `4^2 = 16` (`1360 / 16 = 85`) \u2713!",
        },
        {
            "title": "Percentage Scaling Multiplier Without Knowing `k`!",
            "problem": "Wind-turbine electrical power `P` varies directly as the cube of wind speed `v` (`P = kv^3`). By what percentage does `P` increase when `v` increases by `20%`?",
            "steps": [
                ("Write multiplier `\u03bb = 1.20`", "`v_{new} = 1.20 v \u21d2 P_{new} = k(1.20 v)^3 = (1.20)^3 kv^3 = 1.728 P`"),
                ("Convert multiplier to `%` change", "`(1.728 - 1) \u00d7 100% = +72.8%`!"),
            ],
            "answer": "`+72.8%` increase in turbine power!",
            "check": "Notice a modest `20%` breeze boost nearly `+73%` boosts power—why wind-farm siting is critical!",
        },
        {
            "title": "`[EXTENDED]` Joint Variation in Electrical Cabling",
            "problem": "Cable resistance `R` (`\u03a9`) varies directly as length `L` (`m`) and inversely as the square of diameter `d` (`mm`). A `50 m` cable of diameter `2 mm` has `R = 0.85 \u03a9`. Find `R` for a `120 m` cable of diameter `4 mm`.",
            "steps": [
                ("Set up joint model `R = kL / d^2`", "`0.85 = k(50) / 2^2 \u21d2 50k = 3.4 \u21d2 k = 0.068`"),
                ("Substitute `L = 120, d = 4`", "`R = 0.068(120) / 4^2 = 8.16 / 16 = 0.51 \u03a9`"),
            ],
            "answer": "`R = 0.51 \u03a9`",
            "check": "`L` scales `\u00d7 2.4` and `1/d^2` scales `\u00d7 1/4`: `0.85 \u00d7 2.4 / 4 = 0.51` \u2713!",
        },
        {
            "title": "Deriving Centripetal Force via Dimensional Analysis",
            "problem": "Suppose centripetal force `F` (`kg m s^{-2}`) on an orbiting satellite depends on mass `m` (`kg`), speed `v` (`m s^{-1}`), and radius `r` (`m`) via `F = m^a v^b r^c`. Find `(a, b, c)`.",
            "steps": [
                ("Substitute SI base units", "`kg^1 m^1 s^{-2} = (kg)^a (m s^{-1})^b (m)^c = kg^a m^{b+c} s^{-b}`"),
                ("Equate base exponents", "`[kg]: a = 1`; `[s]: -b = -2 \u21d2 b = 2`; `[m]: b + c = 1 \u21d2 2 + c = 1 \u21d2 c = -1`"),
            ],
            "answer": "`a = 1, b = 2, c = -1` (`F = mv^2 / r`!)",
            "check": "Pure dimensional algebra recovered `mv^2 / r` from units alone!",
        },
        {
            "title": "`[EXTENDED]` Recovering Kepler's Law from a Log–Log Graph",
            "problem": "A plot of `Y = log_{10}(T)` against `X = log_{10}(R)` passes through `(1, 1.8)` and `(3, 4.8)`. Find the exact power law `T = k R^n` (`k` to `3 s.f.`).",
            "steps": [
                ("Compute gradient `n` and intercept `C`", "`n = (4.8 - 1.8)/(3 - 1) = 1.5`; `1.8 = 1.5(1) + C \u21d2 C = 0.3`"),
                ("Invert `log_{10}(k) = 0.3`", "`k = 10^{0.3} \u2248 2.00 \u21d2 T = 10^{0.3} R^{1.5} \u2248 2.00 R^{1.5}`"),
            ],
            "answer": "`T = 10^{0.3} R^{1.5} \u2248 2.00 R^{3/2}`",
            "check": "Check `X=3` (`R = 1000`): `log_{10}(10^{0.3} \u00b7 1000^{1.5}) = 0.3 + 4.5 = 4.8` \u2713!",
        },
        {
            "title": "Inverse Square-Root Pendulum Frequency",
            "problem": "Oscillation frequency `f` (`Hz`) varies inversely as `\u221aL`. If `f = 1.5 Hz` when `L = 16 cm`, find `L` required to achieve `f = 0.5 Hz`.",
            "steps": [
                ("Find `k` from `f = k / \u221aL`", "`1.5 = k / \u221a16 = k / 4 \u21d2 k = 6`"),
                ("Solve `0.5 = 6 / \u221aL`", "`\u221aL = 6 / 0.5 = 12 \u21d2 L = 144 cm`"),
            ],
            "answer": "`L = 144 cm`",
            "check": "Cutting `f` to `1/3` requires multiplying `\u221aL` by `3`, so `L` multiplies by `3^2 = 9` (`16 \u00d7 9 = 144`) \u2713.",
        },
    ],
    "mispractices": [
        {"title": "Ignoring 'Square' or 'Cube' in Variation Statements!", "work": "'`y` varies inversely as `x^2`' written as `y = k / x`.", "prompt": "Read the power noun ('square', 'cube', 'square root')!", "fix": "Write `y = k / x^2` immediately before substituting values."},
        {"title": "Saying `+20%` Speed Gives `+20%` Cubic Power!", "work": "`v \u2192 1.2v \u21d2 P = kv^3 \u2192 1.2P`.", "prompt": "Cube the multiplier `1.2^3`, not `1 + 0.2`!", "fix": "`(1.2)^3 = 1.728 \u2192 +72.8%`."},
        {"title": "Using TWO Constants `k_1` and `k_2` in Joint Variation!", "work": "`z = (k_1 x^2) / (k_2 y)`.", "prompt": "`k_1 / k_2` is just ONE combined constant `k`!", "fix": "Always write a single constant `z = k x^2 / y`."},
        {"title": "Assuming Dimensional Analysis Finds Dimensionless Constants Like `2\u03c0` or `1/2`!", "work": "Claimed dimensional analysis proves `KE = mv^2` instead of `(1/2)mv^2`.", "prompt": "Pure numbers (`1/2, 2\u03c0`) have dimension `[1]`!", "fix": "Note that dimensional homogeneity determines unit exponents up to a dimensionless factor `c`."},
        {"title": "Setting `k = C` Instead of `k = 10^C` on a Log–Log Plot!", "work": "`log_{10}(y) = 2 log_{10}(x) + 3 \u21d2 y = 3x^2`.", "prompt": "The intercept `3` equals `log_{10}(k)`, NOT `k`!", "fix": "`k = 10^3 = 1000 \u21d2 y = 1000 x^2`."},
        {"title": "Forgetting to Square `\u221aL = 12` (or Taking `\u221a12`)!", "work": "`\u221aL = 12 \u21d2 L = \u221a12`.", "prompt": "Inverse of square root is **squaring**!", "fix": "`L = 12^2 = 144`."},
        {"title": "Adding Units of Different Dimensions (`v + a`)", "work": "Proposed model `d = vt + a`.", "prompt": "`[vt] = m`, while `[a] = m s^{-2}`!", "fix": "Every added term must carry identical dimensions (`d = vt + (1/2)at^2`, both in `m`)."},
        {"title": "Extrapolating Inverse Laws to `x = 0`!", "work": "Predicted infinite sound energy `I = k / 0^2 = \u221e` inside a speaker.", "prompt": "Point-source inverse-square models break down at `d \u2192 0` (finite speaker radius)!", "fix": "Critique domain limits (`d \u226b source radius`) for Criterion D Level `7\u20138`."},
    ],
    "challenge_spotlight": {
        "title": "`[EXTENDED]` G. I. Taylor's Dimensional Miracle: Estimating Energy From Length & Time Alone!",
        "problem": "Suppose shockwave radius `R` (`m`) depends ONLY on released energy `E` (`J = kg m^2 s^{-2}`), air density `\u03c1` (`kg m^{-3}`), and time `t` (`s`): `R = c E^a \u03c1^b t^d`. Find exact `(a, b, d)`!",
        "hint": "Match `[kg]^0 [m]^1 [s]^0 = (kg m^2 s^{-2})^a (kg m^{-3})^b (s)^d`!",
        "solution_outline": "`[kg]: a + b = 0 \u21d2 b = -a`; `[s]: -2a + d = 0 \u21d2 d = 2a`; `[m]: 2a - 3b = 1 \u21d2 5a = 1 \u21d2 a = 1/5, b = -1/5, d = 2/5` (`R = c(E t^2 / \u03c1)^{1/5}`)!",
    },
    "applications_title": "Astrophysics Inverse-Square Photometry, Wind-Power Cubic Scaling & Biomechanical Allometry",
    "idu": ("Sciences (Physics & Biology — Kleiber's `M^{3/4}` Metabolic Scaling Law)", "Investigating why mammalian basal metabolic rate scales as `B = k M^{0.75}` via log-log regression across `6` orders of magnitude from shrew to blue whale."),
    "service": "Personal Project Preview: Designing acoustic baffling for a school library using measured decibel inverse-square data.",
    "rubrics": default_rubrics(1, "Log-Log Scaling Law Discovery & Dimensional Proof"),
    "summary": [
        "Direct & inverse power laws: `y = kx^n` (`x \u2192 \u03bbx \u21d2 y \u2192 \u03bb^n y`) and `y = k / x^n` (`y \u2192 y / \u03bb^n`).",
        "**`[EXTENDED]`** Joint variation combines multiple powers with a single constant: `z = kx^p / y^q`.",
        "Dimensional homogeneity requires matching exponents of base units (`kg, m, s`) across every equation term.",
        "**`[EXTENDED]`** Log–log linearisation: `log_{10}(y) = n log_{10}(x) + log_{10}(k)` has slope `n` and `k = 10^{intercept}`.",
    ],
    "glossary": [
        ("Power model", "Relationship of the form `y = kx^n` (`n \u2208 \u211d, n \u2260 0`)."),
        ("Inverse-square law", "Variation `y = k / x^2` governing gravity, light, and sound intensity."),
        ("Dimensional homogeneity", "Principle that all valid physical terms share identical SI base-unit exponents."),
        ("Log-log linearisation", "Plotting `log(y)` vs `log(x)` to turn `y = kx^n` into a line of slope `n`."),
    ],
    "reflections": [
        "How does `P = kv^3` explain why engineers build taller wind-turbine towers to capture slightly faster high-altitude winds?",
        "Why is dimensional homogeneity the fastest error-detector you can run during any science or math examination?",
        "How did logarithms transform curved power data into straight-line geometry in Section `1.4`?",
        "Next in Chapter 3: mastering **logarithms (`log_a` and `ln`) and continuous exponential `e^{kt}` models** in full!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
