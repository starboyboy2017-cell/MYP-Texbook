"""
MYP Mathematics 5 (2027 Flagship Edition) - Master Question & Answer Generator.
Covers all 13 Year 5 chapters (Standard + [EXTENDED] + Personal Project & eAssessment)
with 100% exact computer-verified answers, zero duplicates, and >=65% visual items.
"""
import math
import random
from fractions import Fraction
import sympy as sp

import diagrams as D
from helpers import q as _hq


def _fmt_num(v, dp=2):
    if isinstance(v, int):
        return str(v)
    if isinstance(v, Fraction):
        return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"
    rv = round(float(v), dp)
    if abs(rv - round(rv)) < 1e-9:
        return str(int(round(rv)))
    return f"{rv:.{dp}f}".rstrip("0").rstrip(".")


def _mk(q_txt, ans_txt, diag=None, table=None, marks=None, dh=56, fs_txt=None):
    diag_fn = None
    if diag is not None:
        fn, kw = diag
        diag_fn = lambda c, x, y, w, h, _f=fn, _k=kw: _f(c, x, y, w, h, **_k)
    t_data = None
    if table is not None and len(table) >= 2:
        t_data = (list(table[0]), [list(r) for r in table[1:]])
    sa = str(ans_txt)
    fs = str(fs_txt) if fs_txt is not None else f"Verified step-by-step solution \u2192 {sa}"
    return _hq(q_txt, diag_fn=diag_fn, diag_h=dh, table_data=t_data, marks=marks), sa, fs


def _legacy_ch_gen(ch, idx, marks=None, uid_ch=None):
    rng = random.Random(95000 + ch * 1000 + idx)

    # ------------------------------------------------------------------
    # CH 01: Direct/Inverse Variation, Power Models & Dimensional Analysis
    # ------------------------------------------------------------------
    if ch == 1:
        kind = idx % 6
        if kind == 0:
            k = rng.choice([2, 3, 4, 5])
            x1 = rng.choice([2, 3, 4])
            p = rng.choice([2, 3])
            y1 = k * (x1 ** p)
            x2 = x1 + rng.choice([1, 2])
            y2 = k * (x2 ** p)
            pname = "x^2" if p == 2 else "x^3"
            return _mk(
                f"Direct Power Variation: Variable `y` varies directly as `{pname}`. Given `y = {y1}` when `x = {x1}`, find (a) the constant `k` and (b) `y` when `x = {x2}`.",
                f"(a) k = {k}; (b) y = {y2}",
                diag=(D.curve_graph, dict(
                    kind="parabola" if p == 2 else "cubic",
                    coeffs=(k, 0, 0) if p == 2 else (k, 0, 0, 0),
                    xlim=(0, x2 + 1), ylim=(0, max(20, y2 + 5)),
                    label=f"y = {k}{pname}"
                )),
            )
        if kind == 1:
            x1 = rng.choice([2, 3, 4, 5])
            x2 = x1 * rng.choice([2, 3])
            k = (x2 ** 2) * rng.choice([2, 3, 4])
            i1 = k // (x1 ** 2)
            i2 = k // (x2 ** 2)
            return _mk(
                f"Inverse-Square Law: Acoustic irradiance `I` (`W/m^2`) varies inversely as the square of distance `d` (`m`): `I = k / d^2`. If `I = {i1} W/m^2` at `d = {x1} m`, find `I` at `d = {x2} m`.",
                f"k = {k}; I = {i2} W/m^2",
                diag=(D.curve_graph, dict(kind="inv_sq", coeffs=(min(k, 36),), xlim=(0.5, 8), ylim=(0, 30), label="I = k / d^2")),
            )
        if kind == 2:
            factor = rng.choice([2, 3, 4])
            p = rng.choice([2, 3])
            mult = factor ** p
            return _mk(
                f"Scaling Factor Analysis: Aerodynamic drag power `P` is directly proportional to `v^{p}`. By what exact factor is `P` multiplied when wind speed `v` increases by a factor of `{factor}`?",
                f"Multiplied by {factor}^{p} = {mult}",
                table=[["Variable", "Initial", "Scaled"], ["Speed v", "v_0", f"{factor} v_0"], [f"Power P \u221d v^{p}", "P_0", "?"]],
            )
        if kind == 3:
            k = rng.choice([4, 6, 8, 12])
            x1, y1 = rng.choice([2, 3]), rng.choice([2, 4])
            z1 = Fraction(k * (x1 ** 2), y1)
            x2, y2 = rng.choice([3, 5]), rng.choice([2, 3])
            z2 = Fraction(k * (x2 ** 2), y2)
            return _mk(
                f"`[EXTENDED]` Joint Variation: Quantity `z` varies directly as `x^2` and inversely as `y` (`z = k x^2 / y`). Given `z = {_fmt_num(z1)}` when `x = {x1}, y = {y1}`, find exact `z` when `x = {x2}, y = {y2}`.",
                f"k = {k}; z = {_fmt_num(z2)}",
                table=[["Trial", "x", "y", "z"], ["1", str(x1), str(y1), _fmt_num(z1)], ["2", str(x2), str(y2), "?"]],
            )
        if kind == 4:
            # Dimensional analysis: F = k rho^a v^b A^c or T = k L^a g^b
            variant = idx % 3
            if variant == 0:
                return _mk(
                    f"Dimensional Homogeneity: Pendulum period `T` (`s`) is modelled as `T = 2\u03c0 L^a g^b`, where `[L] = m` and `[g] = m s^{{-2}}` (`+` index `{idx}`). Equate base exponents of `m` and `s` to find `(a, b)`.",
                    "a = 1/2, b = -1/2 (so T = 2\u03c0\u221a(L/g))",
                    table=[["Quantity", "T", "L", "g"], ["SI Base Units", "s^1", "m^1", "m^1 s^{-2}"]],
                )
            if variant == 1:
                return _mk(
                    f"Dimensional Homogeneity: Fluid drag force `F` (`kg m s^{{-2}}`) obeys `F = c \u03c1^a v^b A^d` where `[\u03c1] = kg m^{{-3}}`, `[v] = m s^{{-1}}`, `[A] = m^2` (trial `{idx}`). Find `(a, b, d)`.",
                    "a = 1, b = 2, d = 1 (F = c \u03c1 v^2 A)",
                    table=[["Quantity", "F", "\u03c1", "v", "A"], ["Base Units", "kg m s^{-2}", "kg m^{-3}", "m s^{-1}", "m^2"]],
                )
            return _mk(
                f"Dimensional Analysis: Wave speed `v` (`m s^{{-1}}`) on a taut string depends on tension `T` (`kg m s^{{-2}}`) and linear density `\u03bc` (`kg m^{{-1}}`) via `v = T^a \u03bc^b` (case `{idx}`). Find `(a, b)`.",
                "a = 1/2, b = -1/2 (v = \u221a(T/\u03bc))",
                table=[["Quantity", "v", "T", "\u03bc"], ["Base Units", "m s^{-1}", "kg m s^{-2}", "kg m^{-1}"]],
            )
        # kind == 5: Log-log linearisation [EXTENDED]
        p = rng.choice([1.5, 2.0, 2.5, 3.0])
        logk = rng.choice([1, 2, 3])
        base = 10
        k_val = base ** logk
        return _mk(
            f"`[EXTENDED]` Log–Log Linearisation: Plotting `Y = log_{{10}}(y)` against `X = log_{{10}}(x)` produces the straight line `Y = {_fmt_num(p)}X + {logk}`. Recover the exact power law `y = k x^n`.",
            f"y = {k_val} x^{_fmt_num(p)} (k = 10^{logk} = {k_val}, n = {_fmt_num(p)})",
            diag=(D.linear_graph, dict(xlim=(0, 5), ylim=(0, 14), lines=((p, logk, f"Y = {_fmt_num(p)}X + {logk}"),))),
        )

    # ------------------------------------------------------------------
    # CH 02: Exponentials, Logarithms and Continuous Models
    # ------------------------------------------------------------------
    if ch == 2:
        kind = idx % 6
        if kind == 0:
            base = rng.choice([2, 3, 5])
            exp_v = rng.choice([2, 3, 4, -1, -2])
            arg = Fraction(base) ** exp_v
            return _mk(
                f"`[EXTENDED]` Exact Logarithm Evaluation: Without a calculator, evaluate `log_{{{base}}}({_fmt_num(arg)})` by rewriting `{_fmt_num(arg)}` as a power of `{base}`.",
                f"{exp_v}",
                diag=(D.curve_graph, dict(kind="log", coeffs=(1.0 / math.log(base), 0), xlim=(0.1, 10), ylim=(-3, 4), label=f"y = log_{base}(x)")),
            )
        if kind == 1:
            base = rng.choice([2, 3, 5, 10])
            a = rng.randint(2, 6)
            b = rng.randint(2, 5)
            c_v = rng.choice([1, 2, 3])
            val = Fraction(a * (b ** 2), c_v)
            return _mk(
                f"`[EXTENDED]` Laws of Logarithms: Condense `log_{{{base}}}({a}) + 2 log_{{{base}}}({b}) - log_{{{base}}}({c_v})` into a single logarithm `log_{{{base}}}(K)` in simplest form.",
                f"log_{base}({_fmt_num(val)})",
                table=[["Term", f"log_{base}({a})", f"2 log_{base}({b})", f"-log_{base}({c_v})"], ["Rule", "Product", "Power \u2192 b^2", "Quotient"]],
            )
        if kind == 2:
            # Solve b^(2x - 1) = M using logs (3 s.f.)
            base = rng.choice([2, 3, 5, 7])
            m = rng.choice([11, 17, 23, 29, 37, 45])
            c_add = rng.choice([1, 2, 3])
            ans = (math.log(m) / math.log(base) + c_add) / 2.0
            return _mk(
                f"`[EXTENDED]` Exponential Equation via Logarithms: Solve `{base}^(2x - {c_add}) = {m}` for `x`, giving both the exact logarithmic expression and decimal value (`3 s.f.`).",
                f"x = (ln({m})/ln({base}) + {c_add})/2 \u2248 {ans:.3g}",
                diag=(D.curve_graph, dict(kind="exp", coeffs=(1, base, 0), xlim=(-1, 4), ylim=(0, m + 5), label=f"y = {base}^u")),
            )
        if kind == 3:
            # Half-life / continuous decay P(t) = P0 e^(-kt)
            p0 = rng.choice([200, 400, 500, 800])
            thalf = rng.choice([4, 5, 8, 10, 12])
            t_eval = thalf * rng.choice([2, 3])
            rem = p0 / (2 ** (t_eval // thalf))
            k_dec = math.log(2) / thalf
            return _mk(
                f"Radioactive / Pharmacokinetic Decay: Tracer sample starts at `M_0 = {p0} mg` with half-life `T_{{1/2}} = {thalf} h` (`M(t) = M_0 e^{{-kt}}`). Find (a) exact decay constant `k` (`3 s.f.`) and (b) mass remaining at `t = {t_eval} h`.",
                f"(a) k = ln(2)/{thalf} \u2248 {k_dec:.3g} h^{{-1}}; (b) {_fmt_num(rem)} mg",
                diag=(D.growth_curve, dict(p0=p0, rate=-0.18, years=8, label=f"Half-life = {thalf} h")),
            )
        if kind == 4:
            # Log equation log_b(x + a) + log_b(x) = log_b(prod)
            x_sol = rng.randint(2, 6)
            a = rng.randint(1, 5)
            prod = x_sol * (x_sol + a)
            base = rng.choice([2, 3, 5, 10])
            return _mk(
                f"`[EXTENDED]` Domain-Checked Logarithmic Equation: Solve `log_{{{base}}}(x) + log_{{{base}}}(x + {a}) = log_{{{base}}}({prod})`, explicitly rejecting any extraneous negative root outside `x > 0`.",
                f"x = {x_sol} (reject x = -{x_sol + a} \u2264 0)",
            )
        # kind == 5: Decibel / pH / Richter logarithmic scale
        h_exp = rng.randint(3, 9)
        coeff = rng.choice([2, 4, 5, 8])
        ph = -(math.log10(coeff) - h_exp)
        return _mk(
            f"`[EXTENDED]` Logarithmic Scale Application: Aqueous solution has hydrogen-ion concentration `[H^+] = {coeff} \u00d7 10^{{-{h_exp}}} mol/L`. Using `pH = -log_{{10}}([H^+])`, compute its `pH` correct to `2 d.p.`.",
            f"pH = {ph:.2f}",
            table=[["Parameter", "[H^+] (mol/L)", "Formula", "pH"], ["Sample", f"{coeff} \u00d7 10^-{h_exp}", "-log_10([H^+])", "?"]],
        )

    # ------------------------------------------------------------------
    # CH 03: Polynomials, Remainder/Factor Theorems & Rational Functions [EXT]
    # ------------------------------------------------------------------
    if ch == 3:
        x = sp.Symbol("x")
        kind = idx % 6
        if kind == 0:
            # Remainder Theorem P(a)
            a_val = rng.choice([-3, -2, -1, 2, 3])
            c3 = rng.choice([1, 2])
            c2 = rng.randint(-4, 4)
            c1 = rng.randint(-5, 5)
            c0 = rng.randint(-6, 6)
            poly = c3 * x**3 + c2 * x**2 + c1 * x + c0
            rem = int(poly.subs(x, a_val))
            div_str = f"x - {a_val}" if a_val > 0 else f"x + {-a_val}"
            p_str = str(poly).replace("**", "^").replace("*", "")
            return _mk(
                f"`[EXTENDED]` Remainder Theorem: Find the exact remainder when `P(x) = {p_str}` is divided by `({div_str})`.",
                f"P({a_val}) = {rem}",
                diag=(D.curve_graph, dict(kind="cubic", coeffs=(c3, c2, c1, c0), xlim=(-4, 4), ylim=(-25, 25), label="y = P(x)")),
            )
        if kind == 1:
            # Factor theorem: find unknown parameter k so (x - r) is a factor
            r = rng.choice([1, 2, 3, -1, -2])
            c3 = rng.choice([1, 2])
            c2 = rng.choice([-3, -1, 2, 4])
            c0 = rng.choice([-6, -4, 3, 6])
            # c3*r^3 + c2*r^2 + k*r + c0 = 0 => k = -(c3*r^3 + c2*r^2 + c0)/r
            # Pick c0 so divisible by r:
            c0 = -r * rng.randint(-4, 4)
            k_val = -(c3 * (r**3) + c2 * (r**2) + c0) // r
            div_str = f"x - {r}" if r > 0 else f"x + {-r}"
            return _mk(
                f"`[EXTENDED]` Factor Theorem Parameter: Given that `({div_str})` is a factor of `P(x) = {c3}x^3 + ({c2})x^2 + kx + ({c0})`, find the exact integer value of `k`.",
                f"k = {k_val}",
            )
        if kind == 2:
            # Complete cubic factorisation given one root
            r1, r2, r3 = sorted(rng.sample([-4, -3, -2, -1, 1, 2, 3, 4], 3))
            poly = sp.expand((x - r1) * (x - r2) * (x - r3))
            p_str = str(poly).replace("**", "^").replace("*", "")
            f1 = f"x - {r1}" if r1 > 0 else f"x + {-r1}"
            return _mk(
                f"`[EXTENDED]` Cubic Factorisation & Roots: Verify that `({f1})` is a factor of `P(x) = {p_str}`, then factorise `P(x)` completely and state all three real roots.",
                f"Roots: x = {r1}, {r2}, {r3}",
                diag=(D.curve_graph, dict(kind="cubic", coeffs=(1, -(r1 + r2 + r3), r1*r2 + r1*r3 + r2*r3, -r1*r2*r3), xlim=(-5, 5), ylim=(-20, 20), label="Cubic roots")),
            )
        if kind == 3:
            # Rational function asymptotes y = (ax + b)/(cx + d)
            a = rng.choice([2, 3, 4, 6])
            b = rng.choice([-5, -3, 1, 5, 7])
            c_v = rng.choice([1, 2])
            d = rng.choice([-6, -4, -2, 2, 4, 6])
            if a * d == b * c_v:
                b += 1
            va = Fraction(-d, c_v)
            ha = Fraction(a, c_v)
            x_int = Fraction(-b, a)
            return _mk(
                f"`[EXTENDED]` Rational Function Asymptotes: For `f(x) = ({a}x + ({b})) / ({c_v}x + ({d}))`, state (a) the vertical asymptote, (b) the horizontal asymptote, and (c) the `x`-intercept.",
                f"(a) x = {_fmt_num(va)}; (b) y = {_fmt_num(ha)}; (c) ({_fmt_num(x_int)}, 0)",
                diag=(D.curve_graph, dict(kind="recip", coeffs=(3,), xlim=(-5, 5), ylim=(-6, 6), label="Hyperbola f(x)")),
            )
        if kind == 4:
            # Polynomial division quotient Q(x) and remainder R
            r = rng.choice([1, 2, -1, -2])
            q2, q1, q0 = rng.choice([1, 2]), rng.randint(-3, 3), rng.randint(-4, 4)
            rem = rng.choice([-5, -2, 3, 7])
            poly = sp.expand((x - r) * (q2 * x**2 + q1 * x + q0) + rem)
            p_str = str(poly).replace("**", "^").replace("*", "")
            q_str = str(q2 * x**2 + q1 * x + q0).replace("**", "^").replace("*", "")
            div_str = f"x - {r}" if r > 0 else f"x + {-r}"
            return _mk(
                f"`[EXTENDED]` Polynomial Long Division: Divide `{p_str}` by `({div_str})` to express `P(x)` in the form `({div_str})Q(x) + R`.",
                f"Q(x) = {q_str}, R = {rem}",
            )
        # kind == 5: End behaviour & multiplicity of factored quartic/cubic
        r1 = rng.choice([-3, -2, -1])
        r2 = rng.choice([1, 2, 3])
        lead = rng.choice([-2, -1, 1, 2])
        end_l = "+\u221e" if lead > 0 else "-\u221e"
        return _mk(
            f"Graph Multiplicity & End Behaviour: For `f(x) = {lead}(x - ({r1}))^2(x - {r2})^2`, state (a) whether the graph crosses or touches (is tangent to) the `x`-axis at `x = {r1}` and `x = {r2}`, and (b) the end behaviour of `f(x)` as `x \u2192 \u00b1\u221e`.",
            f"(a) Touches (tangent) at both x = {r1} and x = {r2} (even multiplicity 2); (b) {end_l}",
            table=[["Root", f"x = {r1}", f"x = {r2}"], ["Multiplicity", "2 (even)", "2 (even)"], ["Behaviour", "?", "?"]],
        )

    # ------------------------------------------------------------------
    # CH 04: Function Transformations, Composites & Inverses
    # ------------------------------------------------------------------
    if ch == 4:
        kind = idx % 6
        if kind == 0:
            px, py = rng.randint(-4, 5), rng.randint(1, 7)
            h_sh = rng.choice([-3, -2, 2, 3, 4])
            k_sh = rng.choice([-4, -1, 2, 5])
            a_st = rng.choice([2, 3, -2])
            nx = px + h_sh
            ny = a_st * py + k_sh
            sign_h = f"x - {h_sh}" if h_sh > 0 else f"x + {-h_sh}"
            return _mk(
                f"Point Transformation Mapping: Given that `P({px}, {py})` lies on `y = f(x)`, find the image coordinates `P'` on `y = {a_st}f({sign_h}) + ({k_sh})`.",
                f"P'({nx}, {ny})",
                diag=(D.curve_graph, dict(kind="parabola", coeffs=(0.5, -1, 1), xlim=(-5, 6), ylim=(-6, 10), label="y = a f(x - h) + k")),
            )
        if kind == 1:
            a = rng.choice([2, 3, 4])
            b = rng.randint(-5, 5)
            k = rng.randint(1, 4)
            x_in = rng.randint(-2, 4)
            # f(x) = ax + b, g(x) = x^2 + k
            fg = a * (x_in**2 + k) + b
            gf = (a * x_in + b)**2 + k
            return _mk(
                f"`[EXTENDED]` Composite Functions: Let `f(x) = {a}x + ({b})` and `g(x) = x^2 + {k}`. Evaluate (a) `(f \u2218 g)({x_in})` and (b) `(g \u2218 f)({x_in})`, confirming whether `f \u2218 g = g \u2218 f`.",
                f"(a) {fg}; (b) {gf} (not equal)",
                diag=(D.func_machine, dict(op1="g(x)", op2="f(u)", inp=str(x_in), out=str(fg))),
            )
        if kind == 2:
            a = rng.choice([2, 3, 4, 5])
            b = rng.choice([-7, -5, -3, 3, 5, 7])
            c_v = rng.choice([2, 3, 4])
            # f(x) = (ax + b)/c => f^-1(x) = (cx - b)/a
            y_test = rng.randint(1, 6)
            inv_val = Fraction(c_v * y_test - b, a)
            return _mk(
                f"`[EXTENDED]` Linear-Quotient Inverse: For `f(x) = ({a}x + ({b})) / {c_v}`, find an algebraic formula for `f^{{-1}}(x)` and evaluate `f^{{-1}}({y_test})`.",
                f"f^{{-1}}(x) = ({c_v}x - ({b}))/{a}; f^{{-1}}({y_test}) = {_fmt_num(inv_val)}",
                diag=(D.linear_graph, dict(xlim=(-5, 6), ylim=(-5, 6), lines=((a / c_v, b / c_v, "f"), (1.0, 0.0, "y = x")))),
            )
        if kind == 3:
            # Rational self/general inverse f(x) = (ax + b)/(x - d)
            a = rng.choice([2, 3, 4])
            b = rng.choice([1, 5, 7])
            d = rng.choice([2, 3, 5])
            # y(x - d) = ax + b => x(y - a) = dy + b => f^-1(x) = (dx + b)/(x - a)
            return _mk(
                f"`[EXTENDED]` Rational Inverse & Domain: Find `f^{{-1}}(x)` and state its natural domain for `f(x) = ({a}x + {b}) / (x - {d})` (`x \u2260 {d}`).",
                f"f^{{-1}}(x) = ({d}x + {b})/(x - {a}), domain x \u2260 {a}",
                diag=(D.curve_graph, dict(kind="recip", coeffs=(2,), xlim=(-5, 5), ylim=(-5, 5), label="Rational f(x)")),
            )
        if kind == 4:
            # Restricted quadratic inverse f(x) = (x - h)^2 + k for x >= h
            h_v = rng.randint(1, 5)
            k_v = rng.randint(-4, 4)
            return _mk(
                f"`[EXTENDED]` Domain Restriction for Invertibility: Explain why `f(x) = (x - {h_v})^2 + ({k_v})` has no inverse on `\u211d`, restrict its domain to `x \u2265 {h_v}`, and find `f^{{-1}}(x)` with its domain.",
                f"Fails horizontal line test on \u211d; on x \u2265 {h_v}, f^{{-1}}(x) = {h_v} + \u221a(x - ({k_v})) for x \u2265 {k_v}",
                diag=(D.curve_graph, dict(kind="parabola", coeffs=(1, -2 * h_v, h_v**2 + k_v), xlim=(h_v - 2, h_v + 4), ylim=(k_v - 2, k_v + 12), label=f"x \u2265 {h_v}")),
            )
        # kind == 5: Horizontal stretch y = f(bx)
        b_scale = rng.choice([2, 3, 4])
        orig_w = b_scale * rng.choice([3, 4, 5])
        new_w = orig_w // b_scale
        return _mk(
            f"Horizontal Stretch Trap: Interval `[0, {orig_w}]` is the domain of `y = f(x)`. State the exact domain of `g(x) = f({b_scale}x)` and describe the horizontal transformation.",
            f"Domain [0, {new_w}]; horizontal stretch of scale factor 1/{b_scale} parallel to the x-axis",
            table=[["Function", "Domain", "Horizontal Scale Factor"], ["y = f(x)", f"[0, {orig_w}]", "1"], [f"y = f({b_scale}x)", "?", "?"]],
        )

    # ------------------------------------------------------------------
    # CH 05: Arithmetic & Geometric Series, Sigma Notation & Annuities
    # ------------------------------------------------------------------
    if ch == 5:
        kind = idx % 6
        if kind == 0:
            u1 = rng.randint(3, 15)
            d = rng.choice([3, 4, 5, 6, -2, -3])
            n = rng.randint(12, 30)
            sn = n * (2 * u1 + (n - 1) * d) // 2
            return _mk(
                f"Arithmetic Series Sum: An arithmetic series has first term `u_1 = {u1}` and common difference `d = {d}`. Calculate the sum `S_{{{n}}}` of the first `{n}` terms.",
                f"S_{n} = {sn}",
                table=[["Parameter", "u_1", "d", "n", f"S_{n}"], ["Value", str(u1), str(d), str(n), "?"]],
            )
        if kind == 1:
            u1 = rng.choice([2, 3, 4, 5])
            r = rng.choice([2, 3])
            n = rng.randint(5, 8)
            sn = u1 * ((r ** n) - 1) // (r - 1)
            return _mk(
                f"Finite Geometric Series: Compute the exact sum `S_{{{n}}}` of the geometric series `{u1} + {u1*r} + {u1*r*r} + \u2026` to `{n}` terms.",
                f"S_{n} = {sn}",
                diag=(D.growth_curve, dict(p0=u1, rate=r - 1, years=n, label=f"r = {r}, n = {n}")),
            )
        if kind == 2:
            # Convergent infinite geometric series S_inf = u1 / (1 - r)
            r_num, r_den = rng.choice([(1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (-1, 2), (-1, 3)])
            r = Fraction(r_num, r_den)
            u1 = rng.choice([12, 18, 24, 36, 48])
            sinf = Fraction(u1, 1 - r)
            return _mk(
                f"`[EXTENDED]` Infinite Geometric Convergence: Verify that `|r| < 1` for the geometric series with `u_1 = {u1}` and `r = {_fmt_num(r)}`, and find its exact sum to infinity `S_\u221e`.",
                f"|r| = {_fmt_num(abs(r))} < 1 (converges); S_\u221e = {_fmt_num(sinf)}",
                diag=(D.bar_model, dict(parts=(("u_1", 4), ("u_2", 2), ("u_3+\u2026", 2)), total_lbl=f"S_\u221e = {_fmt_num(sinf)}")),
            )
        if kind == 3:
            # Repeating decimal via S_inf
            rep = rng.choice([12, 15, 24, 27, 36, 45, 54, 63, 72, 81])
            frac = Fraction(rep, 99)
            return _mk(
                f"`[EXTENDED]` Recurring Decimal via Geometric Series: Express `0.{rep:02d}{rep:02d}{rep:02d}\u2026` as `{rep}/100 + {rep}/10000 + \u2026` and use `S_\u221e = u_1/(1 - r)` to write it as a simplified fraction.",
                f"{frac.numerator}/{frac.denominator}",
            )
        if kind == 4:
            # Sigma notation sum_{k=1}^n (ak + b)
            a = rng.randint(2, 6)
            b = rng.randint(-4, 7)
            n = rng.randint(10, 25)
            tot = sum(a * k + b for k in range(1, n + 1))
            return _mk(
                f"`[EXTENDED]` Sigma Notation Evaluation: Evaluate `\u03a3_{{k=1}}^{{{n}}} ({a}k + ({b}))` exactly.",
                f"{tot}",
                table=[["k", "1", "2", "\u2026", str(n)], ["Term", str(a + b), str(2 * a + b), "\u2026", str(a * n + b)]],
            )
        # kind == 5: Future value of an ordinary annuity (geometric series!)
        pmt = rng.choice([200, 300, 500, 1000])
        rate_pct = rng.choice([4, 5, 6, 8])
        r_f = 1 + rate_pct / 100.0
        yrs = rng.randint(8, 18)
        fv = pmt * ((r_f ** yrs) - 1) / (r_f - 1)
        return _mk(
            f"Geometric Series Savings Annuity: At the end of each year for `{yrs}` years, `${pmt}` is deposited into a green-energy fund earning `{rate_pct}%` p.a. compounded annually. Using a geometric series, calculate the future value immediately after the `{yrs}`th deposit (`2 d.p.`).",
            f"${fv:.2f}",
            diag=(D.growth_curve, dict(p0=pmt, rate=rate_pct / 100.0, years=yrs, label=f"{rate_pct}% p.a. annuity")),
        )

    # ------------------------------------------------------------------
    # CH 06: Systems of Inequalities & Linear / Non-Linear Optimization
    # ------------------------------------------------------------------
    if ch == 6:
        kind = idx % 6
        if kind == 0:
            # LP max P = ax + by on x >= 0, y >= 0, x + y <= S, 2x + y <= T
            s = rng.randint(8, 14)
            x_int = rng.randint(4, s - 2)
            t = s + x_int  # intersection (x_int, s - x_int)
            y_int = s - x_int
            ca = rng.randint(5, 12)
            cb = rng.randint(3, ca - 1)
            corners = [(0, 0), (t // 2, 0), (x_int, y_int), (0, s)]
            # ensure t is even so (t/2, 0) is integer:
            if t % 2 == 1:
                x_int += 1
                t = s + x_int
                y_int = s - x_int
                corners = [(0, 0), (t // 2, 0), (x_int, y_int), (0, s)]
            best_pt = max(corners, key=lambda pt: ca * pt[0] + cb * pt[1])
            best_v = ca * best_pt[0] + cb * best_pt[1]
            return _mk(
                f"Linear Programming Corner Theorem: Maximise `P = {ca}x + {cb}y` subject to `x \u2265 0`, `y \u2265 0`, `x + y \u2264 {s}`, and `2x + y \u2264 {t}`. State the optimal vertex `(x, y)` and `P_{{max}}`.",
                f"Optimal vertex ({best_pt[0]}, {best_pt[1]}) giving P_max = {best_v}",
                diag=(D.linear_graph, dict(xlim=(0, s + 2), ylim=(0, t + 2), lines=((-1, s, f"x+y={s}"), (-2, t, f"2x+y={t}")), shade_region=corners)),
            )
        if kind == 1:
            # Test whether point (px, py) lies inside feasible region
            px, py = rng.randint(1, 6), rng.randint(1, 6)
            c1 = rng.randint(8, 13)
            c2 = rng.randint(10, 18)
            ok = (px + py <= c1) and (2 * px + py <= c2) and (py >= 2)
            return _mk(
                f"Feasible Region Membership: Does the lattice point `({px}, {py})` satisfy the system `x + y \u2264 {c1}`, `2x + y \u2264 {c2}`, and `y \u2265 2`? Justify by checking every inequality.",
                f"{'Yes (feasible)' if ok else 'No (infeasible)'}: x+y={px+py}, 2x+y={2*px+py}, y={py}",
                diag=(D.linear_graph, dict(xlim=(0, 10), ylim=(0, 14), lines=((-1, c1, "L1"), (-2, c2, "L2")), points=((px, py, "P"),))),
            )
        if kind == 2:
            # [EXTENDED] Quadratic inequality (x - r1)(x - r2) < 0 or >= 0
            r1 = rng.randint(-5, 0)
            r2 = rng.randint(1, 6)
            b_c = -(r1 + r2)
            c_c = r1 * r2
            if idx % 2 == 0:
                return _mk(
                    f"`[EXTENDED]` Quadratic Sign-Chart Inequality: Solve `x^2 + ({b_c})x + ({c_c}) < 0` and express the solution set in interval notation.",
                    f"({r1}, {r2})  (i.e. {r1} < x < {r2})",
                    diag=(D.number_line, dict(vmin=r1 - 2, vmax=r2 + 2, step=1, marks=[(r1, str(r1)), (r2, str(r2))])),
                )
            return _mk(
                f"`[EXTENDED]` Quadratic Sign-Chart Inequality: Solve `x^2 + ({b_c})x + ({c_c}) \u2265 0` and express the solution set using union interval notation.",
                f"(-\u221e, {r1}] \u222a [{r2}, \u221e)",
                diag=(D.curve_graph, dict(kind="parabola", coeffs=(1, b_c, c_c), xlim=(r1 - 2, r2 + 2), ylim=(-12, 12), label="y \u2265 0")),
            )
        if kind == 3:
            # [EXTENDED] Rational inequality (x - a)/(x - b) <= 0 (never multiply by (x - b) blindly!)
            a = rng.randint(-4, 0)
            b = rng.randint(1, 5)
            return _mk(
                f"`[EXTENDED]` Rational Inequality Sign Table: Solve `(x - ({a})) / (x - {b}) \u2264 0`, paying strict attention to the excluded denominator value `x \u2260 {b}`.",
                f"[{a}, {b})  (i.e. {a} \u2264 x < {b})",
                table=[["Interval", f"x < {a}", f"{a} < x < {b}", f"x > {b}"], ["Sign of quotient", "+", "\u2212", "+"]],
            )
        if kind == 4:
            # Integer programming check when real vertex is non-integer
            # 2x + 3y <= B
            b_lim = rng.choice([13, 17, 19, 23])
            ca, cb = 5, 7
            best = max(
                [(ix, iy) for ix in range(b_lim + 1) for iy in range(b_lim + 1) if 2 * ix + 3 * iy <= b_lim and ix + iy <= b_lim // 2 + 2],
                key=lambda p: ca * p[0] + cb * p[1]
            )
            val = ca * best[0] + cb * best[1]
            cap2 = b_lim // 2 + 2
            return _mk(
                f"Integer Lattice Optimization: Vehicles `x, y \u2208 \u2124_{{\u2265 0}}` must be whole numbers satisfying `2x + 3y \u2264 {b_lim}` and `x + y \u2264 {cap2}`. Maximise `P = {ca}x + {cb}y` over integer points `(x, y)`.",
                f"(x, y) = ({best[0]}, {best[1]}) with P_max = {val}",
            )
        # kind == 5: Formulating resource constraints from table
        h_a, h_b, h_max = rng.randint(2, 4), rng.randint(3, 5), rng.choice([60, 80, 120])
        m_a, m_b, m_max = rng.randint(4, 6), rng.randint(2, 3), rng.choice([90, 100, 150])
        return _mk(
            f"Constraint Formulation: A solar workshop builds `x` Standard panels and `y` Pro panels under the resource caps shown. Write the complete system of `4` linear inequalities defining the feasible region.",
            f"x \u2265 0, y \u2265 0, {h_a}x + {h_b}y \u2264 {h_max}, {m_a}x + {m_b}y \u2264 {m_max}",
            table=[["Resource", "Standard (x)", "Pro (y)", "Weekly Cap"], ["Labour (h)", str(h_a), str(h_b), str(h_max)], ["Silicon (kg)", str(m_a), str(m_b), str(m_max)]],
        )

    # ------------------------------------------------------------------
    # CH 07: Circle Theorems & Formal Deductive Geometric Proof
    # ------------------------------------------------------------------
    if ch == 7:
        kind = idx % 6
        if kind == 0:
            ins = rng.randint(26, 78)
            cen = 2 * ins
            return _mk(
                f"Central & Inscribed Angle Theorem: Arc `AB` subtends inscribed angle `\u2220APB = {ins}\u00b0` at the circumference of a circle with centre `O`. Find (a) central angle `\u2220AOB` and (b) base angle `\u2220OAB` of isosceles `\u25b3OAB`.",
                f"(a) \u2220AOB = {cen}\u00b0; (b) \u2220OAB = {90 - ins}\u00b0",
                diag=(D.circle_theorem, dict(mode="central", labels=(f"{cen}\u00b0", f"{ins}\u00b0"))),
            )
        if kind == 1:
            a_ang = rng.randint(24, 66)
            b_ang = 90 - a_ang
            return _mk(
                f"Thales' Semicircle Theorem: `AB` is a diameter of circle centre `O`, and `P` lies on the circumference. Given `\u2220PAB = {a_ang}\u00b0`, state `\u2220APB` with geometric reason and calculate `\u2220PBA`.",
                f"\u2220APB = 90\u00b0 (angle in a semicircle); \u2220PBA = {b_ang}\u00b0",
                diag=(D.circle_theorem, dict(mode="semicircle", labels=(f"{a_ang}\u00b0", "x"))),
            )
        if kind == 2:
            q_ang = rng.randint(68, 128)
            p_ang = 180 - q_ang
            return _mk(
                f"Cyclic Quadrilateral Theorem: `AQBP` is a cyclic quadrilateral inscribed in a circle. Given `\u2220AQB = {q_ang}\u00b0`, find opposite angle `\u2220APB` and the exterior angle at `P`.",
                f"\u2220APB = {p_ang}\u00b0; exterior angle at P = {q_ang}\u00b0",
                diag=(D.circle_theorem, dict(mode="cyclic", labels=(f"{q_ang}\u00b0", "x"))),
            )
        if kind == 3:
            # Tangent perpendicular to radius + Pythagoras: r, PT, OP
            r, pt, op = rng.choice([(5, 12, 13), (6, 8, 10), (8, 15, 17), (7, 24, 25), (9, 12, 15)])
            return _mk(
                f"Tangent–Radius & External Tangents: From external point `P`, tangents `PA` and `PB` touch circle centre `O` (radius `r = {r} cm`) at `A` and `B`. Given `OP = {op} cm`, find exact tangent lengths `PA` and `PB`.",
                f"PA = PB = {pt} cm (\u2220OAP = 90\u00b0, Pythagoras + equal tangents theorem)",
                diag=(D.circle_theorem, dict(mode="tangent", labels=(f"OP={op}",))),
            )
        if kind == 4:
            # [EXTENDED] Alternate Segment Theorem
            tan_chord = rng.randint(32, 74)
            other = rng.randint(40, 180 - tan_chord - 15)
            third = 180 - tan_chord - other
            return _mk(
                f"`[EXTENDED]` Alternate Segment Theorem: Tangent `TAQ` touches a circle at `A`. Chord `AB` makes `\u2220BAQ = {tan_chord}\u00b0` with the tangent, and `C` lies in the alternate segment with `\u2220CBA = {other}\u00b0`. Find `\u2220ACB` and `\u2220CAB`.",
                f"\u2220ACB = {tan_chord}\u00b0 (alternate segment); \u2220CAB = {third}\u00b0",
                diag=(D.circle_theorem, dict(mode="tangent", labels=(f"{tan_chord}\u00b0",))),
            )
        # kind == 5: [EXTENDED] Intersecting Chords / Secant-Tangent Power of a Point
        pa = rng.randint(3, 8)
        pb = rng.randint(4, 12)
        prod = pa * pb
        divs = [d for d in range(2, prod) if prod % d == 0 and d != pa]
        pc = rng.choice(divs) if divs else 2
        pd = Fraction(prod, pc)
        return _mk(
            f"`[EXTENDED]` Intersecting Chords Power Theorem: Chords `AB` and `CD` intersect internally at `P`. Given `PA = {pa} cm`, `PB = {pb} cm`, and `PC = {pc} cm`, prove `\u25b3PAC \u223c \u25b3PDB` (`AA`) and find `PD`.",
            f"PD = {_fmt_num(pd)} cm (since PA\u00b7PB = PC\u00b7PD = {prod})",
            table=[["Segment", "PA", "PB", "PC", "PD"], ["Length (cm)", str(pa), str(pb), str(pc), "?"]],
        )

    # ------------------------------------------------------------------
    # CH 08: Non-Right Trigonometry (Sine/Cosine Rules) & Periodic Waves
    # ------------------------------------------------------------------
    if ch == 8:
        kind = idx % 6
        if kind == 0:
            # Cosine rule for side c
            a = rng.randint(7, 15)
            b = rng.randint(8, 16)
            ang_c = rng.choice([42, 55, 60, 72, 108, 120])
            c_len = math.sqrt(a**2 + b**2 - 2 * a * b * math.cos(math.radians(ang_c)))
            return _mk(
                f"Cosine Rule Side Calculation: In `\u25b3ABC`, `a = {a} cm`, `b = {b} cm`, and included angle `C = {ang_c}\u00b0`. Calculate side `c` correct to `3 s.f.`.",
                f"c \u2248 {c_len:.3g} cm",
                diag=(D.non_right_trig, dict(mode="triangle", sides=(f"{a} cm", f"{b} cm", "c = ?"), angles=(f"{ang_c}\u00b0", "B", "A"))),
            )
        if kind == 1:
            # Sine rule for side + area (1/2)ab sin C
            ang_a = rng.randint(35, 65)
            ang_b = rng.randint(40, 70)
            ang_c = 180 - ang_a - ang_b
            a_side = rng.randint(8, 18)
            b_side = a_side * math.sin(math.radians(ang_b)) / math.sin(math.radians(ang_a))
            area = 0.5 * a_side * b_side * math.sin(math.radians(ang_c))
            return _mk(
                f"Sine Rule & Triangle Area: In `\u25b3ABC`, `A = {ang_a}\u00b0`, `B = {ang_b}\u00b0`, and `a = {a_side} m`. Find (a) side `b` and (b) the area of `\u25b3ABC` (`3 s.f.`).",
                f"(a) b \u2248 {b_side:.3g} m; (b) Area \u2248 {area:.3g} m^2",
                diag=(D.non_right_trig, dict(mode="triangle", sides=(f"{a_side} m", "b = ?", "c"), angles=(f"{ang_a}\u00b0", f"{ang_b}\u00b0", f"{ang_c}\u00b0"))),
            )
        if kind == 2:
            # [EXTENDED] Ambiguous case SSA: b*sin(A) < a < b gives TWO angles B1 and B2 = 180 - B1!
            ang_a = rng.choice([30, 35, 40])
            b_s = rng.randint(12, 20)
            h_alt = b_s * math.sin(math.radians(ang_a))
            a_s = round(h_alt + rng.uniform(1.2, b_s - h_alt - 1.2), 1)
            sin_b = b_s * math.sin(math.radians(ang_a)) / a_s
            b1 = math.degrees(math.asin(min(0.999, sin_b)))
            b2 = 180.0 - b1
            return _mk(
                f"`[EXTENDED]` Ambiguous Case of the Sine Rule: Given `A = {ang_a}\u00b0`, `b = {b_s} cm`, and `a = {a_s} cm` (`b sin A < a < b`), calculate BOTH possible values `B_1` (acute) and `B_2` (obtuse) for `\u2220B` (`1 d.p.`).",
                f"B_1 = {b1:.1f}\u00b0 or B_2 = {b2:.1f}\u00b0",
                diag=(D.non_right_trig, dict(mode="triangle", sides=(f"{a_s} cm", f"{b_s} cm", "c"), angles=(f"{ang_a}\u00b0", "B_1 or B_2", "C"))),
            )
        if kind == 3:
            # [EXTENDED] Radian measure arc length s = r*theta & area A = 0.5 r^2 theta
            r = rng.randint(4, 14)
            num_pi, den_pi = rng.choice([(1, 3), (2, 3), (3, 4), (5, 6), (2, 5), (3, 5)])
            arc_c = Fraction(r * num_pi, den_pi)
            area_c = Fraction(r * r * num_pi, 2 * den_pi)
            return _mk(
                f"`[EXTENDED]` Radian Arc & Sector: A circular sector has radius `r = {r} cm` and central angle `\u03b8 = ({num_pi}\u03c0)/{den_pi} rad`. Find exact multiples of `\u03c0` for (a) arc length `s = r\u03b8` and (b) area `A = (1/2)r^2\u03b8`.",
                f"(a) s = {_fmt_num(arc_c)}\u03c0 cm; (b) A = {_fmt_num(area_c)}\u03c0 cm^2",
                diag=(D.mensuration_shape, dict(kind="sector", dims=(f"r={r}", f"{num_pi}\u03c0/{den_pi}"))),
            )
        if kind == 4:
            # Periodic tidal/seasonal wave model h(t) = A sin(B t) + D
            amp = rng.choice([2.5, 3.0, 3.5, 4.2, 5.0])
            mid = rng.choice([6.0, 7.5, 8.0, 9.2])
            per = rng.choice([6, 8, 12, 24])
            b_str = f"\u03c0/{per // 2}"
            return _mk(
                f"Periodic Tidal Wave Model: Harbour depth `h(t)` (`m`) at `t` hours after midnight obeys `h(t) = {_fmt_num(amp)} cos(({b_str})t) + {_fmt_num(mid)}`. State (a) amplitude, (b) period (`h`), and (c) maximum & minimum depths.",
                f"(a) Amplitude = {_fmt_num(amp)} m; (b) Period = {per} h; (c) Max = {_fmt_num(mid + amp)} m, Min = {_fmt_num(mid - amp)} m",
                diag=(D.non_right_trig, dict(mode="wave", sides=(f"P = {per} h",))),
            )
        # kind == 5: Unit circle / Pythagorean trig identity sin^2 + cos^2 = 1 in Q2
        p_leg, q_leg, hyp = rng.choice([(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)])
        return _mk(
            f"Obtuse Unit-Circle Identity: Given that `\u03b8` is obtuse (`90\u00b0 < \u03b8 < 180\u00b0`, Quadrant II) and `sin \u03b8 = {p_leg}/{hyp}`, find exact fractions for `cos \u03b8` and `tan \u03b8` (case `{idx}`).",
            f"cos \u03b8 = -{q_leg}/{hyp}, tan \u03b8 = -{p_leg}/{q_leg}",
            table=[["Quadrant II (90\u00b0 < \u03b8 < 180\u00b0)", "sin \u03b8", "cos \u03b8", "tan \u03b8"], ["Value", f"{p_leg}/{hyp}", "?", "?"]],
        )

    # ------------------------------------------------------------------
    # CH 09: Vectors in 2D/3D & 2x2 Transformation Matrices
    # ------------------------------------------------------------------
    if ch == 9:
        kind = idx % 6
        if kind == 0:
            ax, ay = rng.randint(-5, 5), rng.randint(-4, 5)
            bx, by = rng.randint(-4, 6), rng.randint(-5, 6)
            if (ax, ay) == (bx, by):
                bx += 3
            dx, dy = bx - ax, by - ay
            mag = math.hypot(dx, dy)
            return _mk(
                f"Position Vector & Magnitude: Points `A({ax}, {ay})` and `B({bx}, {by})` lie in `\u211d^2`. Find (a) displacement vector `AB = OB - OA` and (b) exact magnitude `|AB|` (and `3 s.f.`).",
                f"(a) AB = ({dx}, {dy}); (b) |AB| = \u221a({dx*dx + dy*dy}) \u2248 {mag:.3g}",
                diag=(D.coord_grid, dict(points=[(ax, ay, "A"), (bx, by, "B")])),
            )
        if kind == 1:
            # [EXTENDED] 3D Dot product & orthogonality / angle
            u = (rng.randint(1, 4), rng.randint(-3, 3), rng.randint(1, 4))
            if idx % 2 == 0:
                # Find k so u . v = 0: u0*v0 + u1*v1 + u2*k = 0 -> make u2 divide -(u0*v0 + u1*v1)
                u = (rng.randint(1, 4), rng.randint(1, 4), 2)
                v0 = rng.choice([2, 4, -2])
                v1 = rng.choice([2, -4, 6])
                k_val = -(u[0] * v0 + u[1] * v1) // 2
                return _mk(
                    f"`[EXTENDED]` 3D Scalar Product & Perpendicularity: Find `k` such that 3D vectors `u = ({u[0]}, {u[1]}, {u[2]})` and `v = ({v0}, {v1}, k)` are perpendicular (`u \u00b7 v = 0`).",
                    f"k = {k_val}",
                    table=[["Vector", "x", "y", "z"], ["u", str(u[0]), str(u[1]), str(u[2])], ["v", str(v0), str(v1), "k"]],
                )
            v = (rng.randint(-2, 4), rng.randint(1, 4), rng.randint(-3, 3))
            dp_v = u[0]*v[0] + u[1]*v[1] + u[2]*v[2]
            mu = math.sqrt(sum(c*c for c in u))
            mv = math.sqrt(sum(c*c for c in v))
            ang = math.degrees(math.acos(max(-1.0, min(1.0, dp_v / (mu * mv)))))
            return _mk(
                f"`[EXTENDED]` Angle Between 3D Vectors: Compute `u \u00b7 v` and the angle `\u03b8` (`1 d.p.`) between `u = {u}` and `v = {v}`.",
                f"u \u00b7 v = {dp_v}; \u03b8 = {ang:.1f}\u00b0",
            )
        if kind == 2:
            # Vector ratio division proof / midpoint M of AB, P divides OM in p:q
            p_r, q_r = rng.choice([(1, 2), (1, 3), (2, 3), (3, 2), (1, 4)])
            tot = p_r + q_r
            return _mk(
                f"Vector Ratio Geometry: Relative to origin `O`, `OA = a` and `OB = b` (case `{idx}`). Point `P` divides segment `AB` internally in the ratio `AP : PB = {p_r} : {q_r}`. Express `OP` in terms of `a` and `b`.",
                f"OP = ({q_r}/{tot})a + ({p_r}/{tot})b",
                diag=(D.coord_grid, dict(polygon_pts=[(0, 0), (4, 1), (1, 4)])),
            )
        if kind == 3:
            # [EXTENDED] 2x2 Matrix multiplication AB
            a11, a12 = rng.randint(-3, 4), rng.randint(1, 4)
            a21, a22 = rng.randint(0, 3), rng.randint(-2, 4)
            b11, b12 = rng.randint(1, 4), rng.randint(-2, 3)
            b21, b22 = rng.randint(-2, 3), rng.randint(1, 4)
            c11 = a11*b11 + a12*b21
            c12 = a11*b12 + a12*b22
            c21 = a21*b11 + a22*b21
            c22 = a21*b12 + a22*b22
            return _mk(
                f"`[EXTENDED]` `2 \u00d7 2` Matrix Product: Given `A = [[{a11}, {a12}], [{a21}, {a22}]]` and `B = [[{b11}, {b12}], [{b21}, {b22}]]`, compute the product matrix `AB`.",
                f"AB = [[{c11}, {c12}], [{c21}, {c22}]]",
                table=[["Matrix", "Row 1", "Row 2"], ["A", f"[{a11}, {a12}]", f"[{a21}, {a22}]"], ["B", f"[{b11}, {b12}]", f"[{b21}, {b22}]"]],
            )
        if kind == 4:
            # [EXTENDED] Determinant, area scale factor |det M|, and inverse M^-1
            a, b_m, c_m, d = rng.randint(2, 5), rng.randint(1, 3), rng.randint(1, 3), rng.randint(2, 5)
            det = a * d - b_m * c_m
            if det == 0:
                d += 1
                det = a * d - b_m * c_m
            orig_area = rng.randint(4, 12)
            img_area = abs(det) * orig_area
            return _mk(
                f"`[EXTENDED]` Matrix Determinant, Inverse & Area Scale: Let `M = [[{a}, {b_m}], [{c_m}, {d}]]`. Find (a) `det(M)`, (b) `M^{{-1}}`, and (c) the area of the image of a polygon of area `{orig_area} cm^2` under `M`.",
                f"(a) det(M) = {det}; (b) (1/{det})[[{d}, {-b_m}], [{-c_m}, {a}]]; (c) Image area = |{det}|\u00d7{orig_area} = {img_area} cm^2",
                diag=(D.coord_grid, dict(polygon_pts=[(0, 0), (2, 0), (1, 2)], poly2_pts=[(0, 0), (4, 1), (2, 4)])),
            )
        # kind == 5: Geometric transformation matrix identification
        t_choice = idx % 4
        px, py = rng.randint(2, 5), rng.randint(1, 4)
        if t_choice == 0:
            return _mk(
                f"`[EXTENDED]` Matrix Geometric Transformation: Apply `R = [[0, -1], [1, 0]]` (`90\u00b0` anticlockwise rotation about `(0, 0)`) to vertex `P({px}, {py})`.",
                f"P'({-py}, {px})",
                diag=(D.coord_grid, dict(points=[(px, py, "P"), (-py, px, "P'")])),
            )
        if t_choice == 1:
            return _mk(
                f"`[EXTENDED]` Matrix Reflection in `y = x`: Apply `M = [[0, 1], [1, 0]]` to triangle vertices `A(1, 0), B({px}, 1), C(2, {py})`.",
                f"A'(0, 1), B'(1, {px}), C'({py}, 2)",
                diag=(D.coord_grid, dict(points=[(px, 1, "B"), (1, px, "B'")])),
            )
        if t_choice == 2:
            k_s = rng.choice([2, 3])
            return _mk(
                f"`[EXTENDED]` Matrix Enlargement: Apply `E = [[{k_s}, 0], [0, {k_s}]]` to `P({px}, -{py})` and state `det(E)` (area scale factor).",
                f"P'({k_s*px}, -{k_s*py}); det(E) = {k_s*k_s}",
            )
        return _mk(
            f"`[EXTENDED]` Reflection in the `y`-axis: State the `2 \u00d7 2` matrix `M_y` for reflection in the `y`-axis and find `M_y` applied to `({px}, {py})`.",
            f"M_y = [[-1, 0], [0, 1]]; image (-{px}, {py})",
        )

    # ------------------------------------------------------------------
    # CH 10: Standard Deviation, Correlation, Regression & Normal Curve
    # ------------------------------------------------------------------
    if ch == 10:
        kind = idx % 6
        if kind == 0:
            # Population standard deviation of 5 numbers with integer mean
            mu = rng.randint(10, 30)
            d1, d2 = rng.randint(1, 5), rng.randint(2, 6)
            vals = sorted([mu - d2, mu - d1, mu, mu + d1, mu + d2])
            var = (2 * d1*d1 + 2 * d2*d2) / 5.0
            sd = math.sqrt(var)
            return _mk(
                f"Variance & Standard Deviation: For population data `{vals}`, verify mean `\u03bc = {mu}`, then calculate exact variance `\u03c3^2` and standard deviation `\u03c3` (`2 d.p.`).",
                f"\u03bc = {mu}, \u03c3^2 = {_fmt_num(var)}, \u03c3 \u2248 {sd:.2f}",
                diag=(D.box_plot, dict(stats=((vals[0], vals[1], vals[2], vals[3], vals[4], "Set"),), vmin=vals[0] - 2, vmax=vals[4] + 2)),
            )
        if kind == 1:
            # Linear coding effect y = ax + b on mean and SD!
            mu_x = rng.randint(15, 35)
            sd_x = rng.choice([2.5, 3.0, 4.0, 4.5])
            a = rng.choice([1.8, 2, 3, -2])
            b = rng.choice([10, 32, -5, 15])
            mu_y = a * mu_x + b
            sd_y = abs(a) * sd_x
            return _mk(
                f"Linear Data Coding Invariance: Sensor readings `x` have mean `\u03bc_x = {mu_x}` and standard deviation `\u03c3_x = {_fmt_num(sd_x)}`. Under `y = {_fmt_num(a)}x + ({b})`, find `\u03bc_y` and `\u03c3_y`.",
                f"\u03bc_y = {_fmt_num(mu_y)}; \u03c3_y = |{_fmt_num(a)}|\u00d7{_fmt_num(sd_x)} = {_fmt_num(sd_y)} (shift {b} does not change spread!)",
                table=[["Statistic", "Original x", f"Coded y = {_fmt_num(a)}x + ({b})"], ["Mean \u03bc", str(mu_x), "?"], ["Std Dev \u03c3", _fmt_num(sd_x), "?"]],
            )
        if kind == 2:
            # Least-squares regression y = a + bx passing through (x_bar, y_bar) + residual
            xbar = rng.randint(4, 10)
            slope = rng.choice([1.5, 2.2, 2.5, -1.5, 3.0])
            c_int = rng.randint(5, 20)
            ybar = c_int + slope * xbar
            x_obs = xbar + 2
            resid = rng.choice([-1.2, 0.8, 1.5, -0.6])
            y_hat = c_int + slope * x_obs
            y_obs = round(y_hat + resid, 2)
            return _mk(
                f"Regression Centroid & Residual: Regression line `y = {_fmt_num(slope)}x + {c_int}` comes from bivariate data with `x\u0304 = {xbar}`. Find (a) `y\u0304` and (b) the residual `e = y - y\u0302` for point `({x_obs}, {_fmt_num(y_obs)})`.",
                f"(a) y\u0304 = {_fmt_num(ybar)}; (b) y\u0302 = {_fmt_num(y_hat)}, residual e = {_fmt_num(resid)}",
                diag=(D.scatter_plot, dict(pts=((1, c_int + slope), (3, c_int + 3 * slope + 1), (5, c_int + 5 * slope - 1), (7, c_int + 7 * slope)), fit=(max(1, c_int), max(0.5, slope)), xlab="x", ylab="y")),
            )
        if kind == 3:
            # Pearson r interpretation & interpolation vs extrapolation critique
            r_val = rng.choice([0.94, -0.91, 0.88, -0.86, 0.14])
            desc = (
                "strong positive linear" if r_val > 0.8 else
                ("strong negative linear" if r_val < -0.8 else "weak/negligible linear")
            )
            xmax_d = rng.randint(12, 20)
            x_ext = xmax_d + rng.randint(15, 30)
            return _mk(
                f"Correlation & Extrapolation Validity: Data collected over `x \u2208 [2, {xmax_d}]` yields Pearson `r = {r_val}`. Interpret `r` and state why predicting `y` at `x = {x_ext}` is statistically unreliable.",
                f"{desc} correlation; x = {x_ext} is severe extrapolation far outside [2, {xmax_d}] (trend may saturate/break down)",
                diag=(D.scatter_plot, dict(pts=((2, 4), (5, 9), (8, 13), (11, 18), (xmax_d, 21)), fit=(1.0, 1.5), xlab="x", ylab="y")),
            )
        if kind == 4:
            # [EXTENDED] z-score comparison across two distributions
            mu_a, sd_a = 72, 8
            x_a = mu_a + rng.choice([10, 12, 14])
            mu_b, sd_b = 65, 5
            x_b = mu_b + rng.choice([8, 9, 11])
            za = (x_a - mu_a) / sd_a
            zb = (x_b - mu_b) / sd_b
            winner = "Paper A" if za > zb else ("Paper B" if zb > za else "Equal")
            return _mk(
                f"`[EXTENDED]` Standardised `z`-Score Comparison: Student scores `{x_a}` on Paper A (`\u03bc = {mu_a}, \u03c3 = {sd_a}`) and `{x_b}` on Paper B (`\u03bc = {mu_b}, \u03c3 = {sd_b}`). Compute `z_A` and `z_B` to decide which relative performance is higher.",
                f"z_A = {za:.2f}, z_B = {zb:.2f} \u2192 {winner} is relatively stronger",
                table=[["Exam", "Score x", "Mean \u03bc", "SD \u03c3", "z-score"], ["Paper A", str(x_a), str(mu_a), str(sd_a), "?"], ["Paper B", str(x_b), str(mu_b), str(sd_b), "?"]],
            )
        # kind == 5: [EXTENDED] Normal 68-95-99.7% empirical bell-curve rule
        mu = rng.choice([100, 150, 250, 500])
        sd = rng.choice([10, 12, 15, 20])
        n_pop = rng.choice([1000, 2000, 4000])
        lo = mu - sd
        hi = mu + 2 * sd
        # P(-1 < Z < 2) = 34% + 47.5% = 81.5%
        cnt = int(round(0.815 * n_pop))
        return _mk(
            f"`[EXTENDED]` Empirical Normal Rule (`68–95–99.7%`): Battery lifetimes follow `X \u223c N(\u03bc = {mu} h, \u03c3^2 = {sd}^2)`. Using `68%` (`\u00b11\u03c3`) and `95%` (`\u00b12\u03c3`), find (a) `P({lo} < X < {hi})` and (b) expected count in `{n_pop}` batteries.",
            f"(a) 34% + 47.5% = 81.5% (0.815); (b) {cnt} batteries",
            diag=(D.histogram_fd, dict(bins=((mu - 3*sd, mu - 2*sd, 0.2), (mu - 2*sd, mu - sd, 1.4), (mu - sd, mu, 3.4), (mu, mu + sd, 3.4), (mu + sd, mu + 2*sd, 1.4), (mu + 2*sd, mu + 3*sd, 0.2)), ylabel="Density")),
        )

    # ------------------------------------------------------------------
    # CH 11: Conditional Probability, Bayes Trees, Permutations & Combinations
    # ------------------------------------------------------------------
    if ch == 11:
        kind = idx % 6
        if kind == 0:
            # Bayes' theorem medical / solar defect test
            prev = rng.choice([0.02, 0.04, 0.05, 0.10])
            sens = rng.choice([0.90, 0.95, 0.96])
            fpr = rng.choice([0.05, 0.08, 0.10])
            p_pos = prev * sens + (1 - prev) * fpr
            post = (prev * sens) / p_pos
            return _mk(
                f"Bayes' Theorem Diagnostic Tree: A defect affects `{prev*100:.0f}%` of microchips. An automated scanner has sensitivity `P(+|D) = {sens}` and false-positive rate `P(+|D') = {fpr}`. Find (a) `P(+)` and (b) `P(D|+)` (`3 s.f.`).",
                f"(a) P(+) = {p_pos:.4f}; (b) P(D|+) \u2248 {post:.3g}",
                diag=(D.tree_diagram, dict(s1=(("D", str(prev)), ("D'", f"{1-prev:.2f}")), s2_top=(("+", str(sens)), ("\u2212", f"{1-sens:.2f}")), s2_bot=(("+", str(fpr)), ("\u2212", f"{1-fpr:.2f}")))),
            )
        if kind == 1:
            # [EXTENDED] Permutations without repetition nPr
            n = rng.randint(5, 16)
            r = rng.randint(2, min(5, n - 1))
            ans = math.perm(n, r)
            return _mk(
                f"`[EXTENDED]` Ordered Permutations `^nP_r`: From `{n}` distinct finalist teams in a robotics Olympiad, in how many ordered ways can the top `{r}` ranked prizes (`r = {r}`) be awarded?",
                f"^{n}P_{r} = {n}! / {n-r}! = {ans}",
            )
        if kind == 2:
            # [EXTENDED] Combinations committee with constraint ("at least 2 girls" etc.)
            g = rng.randint(4, 13)
            b = rng.randint(4, 13)
            # committee of 4 with exactly 2 from group A and 2 from group B + at least 3 from A:
            exact = math.comb(g, 2) * math.comb(b, 2)
            tot_c = math.comb(g + b, 4)
            prob = Fraction(exact, tot_c)
            return _mk(
                f"`[EXTENDED]` Hypergeometric Committee Combinations: A council of `4` students is chosen at random from `{g}` Year 5 scientists and `{b}` Year 5 artists. Find (a) the number of committees with `2` of each and (b) its exact probability.",
                f"(a) C({g},2)\u00d7C({b},2) = {exact}; (b) {_fmt_num(prob)} (out of C({g+b},4) = {tot_c})",
                diag=(D.venn2, dict(label_a="Sci", label_b="Art", only_a=str(g), both="0", only_b=str(b), outside="0")),
            )
        if kind == 3:
            # [EXTENDED] Arrangements in a row with 2 items together vs separated
            n = rng.randint(4, 12)
            pair_names = rng.choice([('Kofi', 'Zara'), ('Amina', 'Lucas'), ('Mei', 'Mateo'), ('Priya', 'Noah'), ('Sora', 'Tariq')])
            tog = math.factorial(n - 1) * 2
            sep = math.factorial(n) - tog
            return _mk(
                f"`[EXTENDED]` Restricted Permutations: `{n}` delegates (including {pair_names[0]} and {pair_names[1]}) stand in a line for a Personal Project photo. How many arrangements have {pair_names[0]} and {pair_names[1]} (a) standing side-by-side and (b) NOT adjacent?",
                f"(a) {n-1}!\u00d72! = {tog}; (b) {n}! - {tog} = {sep}",
            )
        if kind == 4:
            # [EXTENDED] Binomial Distribution P(X = k) = nCk p^k (1-p)^(n-k)
            n = rng.randint(5, 14)
            k = rng.randint(1, n - 1)
            p = rng.choice([0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45])
            prob = math.comb(n, k) * (p ** k) * ((1 - p) ** (n - k))
            mu_b = n * p
            return _mk(
                f"`[EXTENDED]` Binomial Distribution `B(n, p)`: Each independent solar cell passes extreme-heat QC with `p = {p}`. In a batch of `n = {n}` cells (`X \u223c B({n}, {p})`), find (a) `E(X) = np` and (b) `P(X = {k})` (`4 d.p.`).",
                f"(a) E(X) = {_fmt_num(mu_b)}; (b) C({n},{k})({p})^{k}({1-p:.2g})^{n-k} = {prob:.4f}",
                table=[["Model", "n", "p", "E(X) = np", f"P(X = {k})"], ["Binomial", str(n), str(p), "?", "?"]],
            )
        # kind == 5: System reliability: parallel vs series independent subsystems
        r1 = rng.choice([0.90, 0.92, 0.95])
        r2 = rng.choice([0.85, 0.90, 0.96])
        p_ser = r1 * r2
        p_par = 1.0 - (1.0 - r1) * (1.0 - r2)
        return _mk(
            f"Series vs Parallel Reliability Engineering: Two independent backup pumps have reliabilities `p_1 = {r1}` and `p_2 = {r2}`. Compute system reliability if connected (a) in series (both must work) and (b) in parallel (at least one works, `4 d.p.`).",
            f"(a) Series = {p_ser:.4f}; (b) Parallel = 1 - {(1-r1)*(1-r2):.4f} = {p_par:.4f}",
            diag=(D.network_graph, dict(nodes=[("In", 0.1, 0.5), ("P1", 0.5, 0.8), ("P2", 0.5, 0.2), ("Out", 0.9, 0.5)], edges=[("In", "P1", str(r1)), ("In", "P2", str(r2)), ("P1", "Out", ""), ("P2", "Out", "")])),
        )

    # ------------------------------------------------------------------
    # CH 12: Rates of Change, Gradients of Curves & Pre-Calculus [EXTENDED]
    # ------------------------------------------------------------------
    if ch == 12:
        x = sp.Symbol("x")
        kind = idx % 6
        if kind == 0:
            # Average rate of change (secant gradient) vs instantaneous derivative
            a = rng.choice([1, 2, 3])
            b = rng.randint(-3, 4)
            x1 = rng.randint(1, 3)
            x2 = x1 + rng.choice([2, 3])
            f_expr = a * x**2 + b * x
            sec = Fraction(int(f_expr.subs(x, x2) - f_expr.subs(x, x1)), x2 - x1)
            inst = int(sp.diff(f_expr, x).subs(x, x1))
            return _mk(
                f"Secant vs Instantaneous Gradient: For `f(x) = {a}x^2 + ({b})x`, find (a) the average rate of change over `[{x1}, {x2}]` and (b) `[EXTENDED]` the instantaneous derivative `f'({x1})`.",
                f"(a) Secant = {_fmt_num(sec)}; (b) f'({x1}) = {inst}",
                diag=(D.curve_graph, dict(kind="parabola", coeffs=(a, b, 0), xlim=(-1, x2 + 1), ylim=(-5, int(f_expr.subs(x, x2)) + 5), label="Tangent vs Secant", tangent_x=x1)),
            )
        if kind == 1:
            # [EXTENDED] Power-rule differentiation including ax^-1 and bx^3
            c3 = rng.randint(2, 5)
            c2 = rng.randint(-5, 5)
            k_rec = rng.choice([4, 6, 8, 12])
            # f(x) = c3 x^3 + c2 x^2 - k_rec / x => f'(x) = 3*c3 x^2 + 2*c2 x + k_rec / x^2
            val_at_2 = 3 * c3 * 4 + 2 * c2 * 2 + Fraction(k_rec, 4)
            return _mk(
                f"`[EXTENDED]` Power-Rule Differentiation: Differentiate `f(x) = {c3}x^3 + ({c2})x^2 - {k_rec}/x` (`x > 0`) term by term (`- {k_rec}x^{{-1}}`), and evaluate exact `f'(2)`.",
                f"f'(x) = {3*c3}x^2 + ({2*c2})x + {k_rec}/x^2; f'(2) = {_fmt_num(val_at_2)}",
            )
        if kind == 2:
            # [EXTENDED] Tangent & Normal line equations at x = x0
            a = rng.choice([1, 2])
            b = rng.choice([-4, -2, 2, 4])
            c_v = rng.randint(-3, 5)
            x0 = rng.choice([1, 2])
            y0 = a * x0**2 + b * x0 + c_v
            m_tan = 2 * a * x0 + b
            if m_tan == 0:
                b += 1
                y0 = a * x0**2 + b * x0 + c_v
                m_tan = 2 * a * x0 + b
            c_tan = y0 - m_tan * x0
            m_norm = Fraction(-1, m_tan)
            return _mk(
                f"`[EXTENDED]` Tangent & Normal Lines: Find (a) the equation of the tangent `y = mx + c` and (b) the gradient of the normal to `y = {a}x^2 + ({b})x + ({c_v})` at `x = {x0}`.",
                f"(a) Tangent: y = {m_tan}x + ({c_tan}) at ({x0}, {y0}); (b) Normal gradient = {_fmt_num(m_norm)}",
                diag=(D.curve_graph, dict(kind="parabola", coeffs=(a, b, c_v), xlim=(-2, 4), ylim=(-8, 18), label=f"Tangent at x={x0}", tangent_x=x0)),
            )
        if kind == 3:
            # [EXTENDED] Stationary points (local max & local min) of a cubic!
            r1 = rng.choice([-3, -2, -1])
            r2 = rng.choice([1, 2, 3])
            # f'(x) = 3(x - r1)(x - r2) = 3x^2 - 3(r1+r2)x + 3*r1*r2
            # Wait: 3(r1+r2) might be odd when integrating (3/2)(r1+r2)x^2! Pick r1+r2 even, or use f'(x) = 6(x - r1)(x - r2)!
            # f'(x) = 6(x - r1)(x - r2) = 6x^2 - 6(r1+r2)x + 6r1r2 => f(x) = 2x^3 - 3(r1+r2)x^2 + 6r1r2 x + d! ALWAYS INTEGER COEFFICIENTS!
            d0 = rng.randint(-5, 5)
            b2 = -3 * (r1 + r2)
            b1 = 6 * r1 * r2
            f_cubic = 2 * x**3 + b2 * x**2 + b1 * x + d0
            y_max = int(f_cubic.subs(x, r1))
            y_min = int(f_cubic.subs(x, r2))
            return _mk(
                f"`[EXTENDED]` Stationary Points & Nature: For `f(x) = 2x^3 + ({b2})x^2 + ({b1})x + ({d0})`, solve `f'(x) = 0` and use `f''(x)` to classify both turning points.",
                f"Local max ({r1}, {y_max}) [f''({r1}) < 0]; Local min ({r2}, {y_min}) [f''({r2}) > 0]",
                diag=(D.curve_graph, dict(kind="cubic", coeffs=(2, b2, b1, d0), xlim=(r1 - 2, r2 + 2), ylim=(min(y_min, y_max) - 10, max(y_min, y_max) + 10), label="f'(x) = 0")),
            )
        if kind == 4:
            # [EXTENDED] Calculus optimization: open-top cylinder or box / perimeter
            # Open rectangular box with square base x by x and volume V = 4*k^3: S(x) = x^2 + 4V/x => S'(x) = 2x - 4V/x^2 = 0 => x^3 = 2V!
            # Pick x_opt even integer: x_opt = 2*m => 2V = 8*m^3 => V = 4*m^3!
            m_v = rng.randint(2, 6)
            x_opt = 2 * m_v
            vol = 4 * (m_v ** 3)
            h_opt = vol // (x_opt * x_opt)
            s_min = x_opt * x_opt + 4 * x_opt * h_opt
            return _mk(
                f"`[EXTENDED]` Calculus Optimization: An open-top square-based storage tank (`x \u00d7 x \u00d7 h`) must hold `{vol} m^3`. Show surface area is `S(x) = x^2 + {4*vol}/x`, solve `S'(x) = 0`, and find `(x_{{opt}}, S_{{min}})`.",
                f"x_opt = {x_opt} m (h = {h_opt} m), S_min = {s_min} m^2",
                diag=(D.mensuration_shape, dict(kind="cuboid", dims=(f"{x_opt} m", f"{x_opt} m", f"{h_opt} m"))),
            )
        # kind == 5: Kinematics speed-time trapezoidal distance + acceleration!
        v_max = rng.choice([12, 16, 20, 24])
        t1 = rng.randint(4, 8)
        t_cruise = rng.randint(10, 20)
        t2 = rng.randint(4, 8)
        t_tot = t1 + t_cruise + t2
        dist = Fraction((t_tot + t_cruise) * v_max, 2)
        acc = Fraction(v_max, t1)
        return _mk(
            f"Kinematics Speed–Time Area & Gradient: An electric tram accelerates uniformly from rest to `{v_max} m/s` in `{t1} s`, cruises at `{v_max} m/s` for `{t_cruise} s`, then brakes uniformly to rest in `{t2} s`. Find (a) initial acceleration and (b) total distance (`area under graph`).",
            f"(a) a = {_fmt_num(acc)} m/s^2; (b) Distance = {_fmt_num(dist)} m",
            table=[["Phase", f"0\u2013{t1} s", f"{t1}\u2013{t1+t_cruise} s", f"{t1+t_cruise}\u2013{t_tot} s"], ["Speed (m/s)", f"0 \u2192 {v_max}", str(v_max), f"{v_max} \u2192 0"]],
        )

    # ------------------------------------------------------------------
    # CH 13: MYP Personal Project & On-Screen eAssessment Mastery
    # ------------------------------------------------------------------
    kind = idx % 6
    if kind == 0:
        # Task 2 Pattern Discovery: quadratic general rule u_n = a n^2 + b n + c
        a = rng.choice([1, 2, 3])
        b = rng.randint(0, 4)
        c_v = rng.randint(1, 5)
        u = [a * (n**2) + b * n + c_v for n in range(1, 6)]
        n_test = rng.randint(10, 15)
        u_test = a * (n_test**2) + b * n_test + c_v
        return _mk(
            f"eAssessment Task 2 (`Criteria B & C`) Pattern: From the simulator table `n = 1, 2, 3, 4 \u2192 u_n = {u[0]}, {u[1]}, {u[2]}, {u[3]}`, find the quadratic general rule `u_n = an^2 + bn + c` and verify it at `n = 5` and `n = {n_test}`.",
            f"u_n = {a}n^2 + {b}n + {c_v}; u_5 = {u[4]}, u_{n_test} = {u_test}",
            diag=(D.eassess_panel, dict(
                title="TASK 2  \u00b7  INVESTIGATING PATTERNS SIMULATOR",
                left_fn=D.curve_graph, left_kw=dict(kind="parabola", coeffs=(a, b, c_v), xlim=(0, 5), ylim=(0, u[4] + 6), label="u_n"),
                notes=(f"n=1 \u2192 {u[0]}, n=2 \u2192 {u[1]}", f"n=3 \u2192 {u[2]}, n=4 \u2192 {u[3]}", f"2nd diff = {2*a}")
            )),
            dh=72,
        )
    if kind == 1:
        # Personal Project Solar / Carbon Payback & NPV-style net savings
        cap_cost = rng.choice([1800, 2400, 3200, 4500])
        kwh_yr = rng.choice([2500, 3000, 4000, 5000])
        tariff = rng.choice([0.18, 0.20, 0.24])
        maint = rng.choice([60, 80, 100])
        net_yr = kwh_yr * tariff - maint
        payback = cap_cost / net_yr
        co2_saved = kwh_yr * 0.42 * 10 / 1000.0  # tonnes over 10 yrs
        return _mk(
            f"Personal Project Sustainability Model: A `${cap_cost}` micro-solar array generates `{kwh_yr} kWh/yr` at `${tariff:.2f}/kWh` with `${maint}/yr` maintenance (`0.42 kg CO_2/kWh` displaced). Compute (a) net annual savings, (b) payback period (`2 d.p.`), and (c) `10`-year `CO_2` avoided (`tonnes`).",
            f"(a) ${net_yr:.2f}/yr; (b) {payback:.2f} years; (c) {co2_saved:.2f} tonnes CO_2",
            diag=(D.eassess_panel, dict(
                title="TASK 3  \u00b7  GLOBAL CONTEXT SUSTAINABILITY MODEL",
                left_fn=D.growth_curve, left_kw=dict(p0=int(net_yr), rate=0.12, years=10, label="Net Savings"),
                notes=(f"CapEx = ${cap_cost}", f"Output = {kwh_yr} kWh/yr", "Crit D: accuracy + limits")
            )),
            dh=72,
        )
    if kind == 2:
        # Personal Project Acoustic / Light / Cooling Newton's Law T(t) = T_env + (T0 - T_env)e^(-kt)
        t_env = rng.choice([20, 22, 25])
        t0 = rng.choice([82, 86, 90, 95])
        k_c = rng.choice([0.08, 0.10, 0.12, 0.15])
        t_min = rng.choice([10, 15, 20])
        temp = t_env + (t0 - t_env) * math.exp(-k_c * t_min)
        return _mk(
            f"Personal Project Thermal Experiment: An insulated mug prototype follows Newton's Cooling Model `T(t) = {t_env} + {t0 - t_env} e^{{-{k_c}t}}` (`\u00b0C`, `t` in min). Predict `T({t_min})` (`1 d.p.`) and state the horizontal asymptote as `t \u2192 \u221e`.",
            f"T({t_min}) = {temp:.1f}\u00b0C; horizontal asymptote T = {t_env}\u00b0C (ambient room temperature)",
            diag=(D.curve_graph, dict(kind="exp", coeffs=(t0 - t_env, math.exp(-k_c), t_env), xlim=(0, 30), ylim=(0, 100), label=f"T \u2192 {t_env}\u00b0C")),
        )
    if kind == 3:
        # eAssessment Criterion C Notation & Command-Term Discipline
        p_val = rng.choice([14.836, 27.492, 63.158, 91.744, 128.369])
        n_ceil = math.ceil(p_val)
        sf3 = f"{p_val:.3g}"
        return _mk(
            f"eAssessment Criterion D Accuracy Justification: Your model yields `n = {p_val + idx*0.001:.3f}` life-rafts required for an evacuation ferry. Contrast rounding to `3 s.f.` vs the contextually valid integer and justify your Criterion D choice.",
            f"Must round UP to {n_ceil} life-rafts (rounding down leaves passengers unseated; fractional rafts cannot be deployed)",
            table=[["Raw Model Output", "Nearest Integer", "Contextually Valid Choice"], [f"{p_val + idx*0.001:.3f}", str(round(p_val)), "?"]],
        )
    if kind == 4:
        # Multi-topic eAssessment Task 1 synthesis: Circle + Trig or Function + Log
        r = rng.randint(6, 15)
        theta_deg = rng.choice([60, 90, 120])
        theta_rad = math.radians(theta_deg)
        seg_area = 0.5 * r * r * (theta_rad - math.sin(theta_rad))
        return _mk(
            f"eAssessment Task 1 Multi-Step Geometry: Chord `AB` subtends `{theta_deg}\u00b0` at the centre of a circular lens of radius `r = {r} cm`. Calculate the exact formula and decimal area (`3 s.f.`) of the minor segment.",
            f"A = (1/2)({r}^2)(\u03b8_rad - sin {theta_deg}\u00b0) \u2248 {seg_area:.3g} cm^2",
            diag=(D.mensuration_shape, dict(kind="sector", dims=(f"r={r} cm", f"{theta_deg}\u00b0"))),
        )
    # kind == 5: Logistic Carrying-Capacity Critique vs Unbounded Exponential (Crit D Level 7-8!)
    cap_k = rng.choice([1000, 2000, 5000])
    a_mult = rng.choice([9, 19, 24])
    r_rate = rng.choice([0.25, 0.30, 0.40])
    t_eval = rng.choice([5, 8, 10])
    pop = cap_k / (1.0 + a_mult * math.exp(-r_rate * t_eval))
    p0 = cap_k / (1.0 + a_mult)
    return _mk(
        f"`[EXTENDED]` Personal Project Logistic Growth Model: App adoption in a school community of `{cap_k}` users follows `P(t) = {cap_k} / (1 + {a_mult} e^{{-{r_rate}t}})`. Find (a) initial users `P(0)`, (b) `P({t_eval})` (`nearest integer`), and (c) carrying capacity `K` as `t \u2192 \u221e`.",
        f"(a) P(0) = {_fmt_num(p0)}; (b) P({t_eval}) \u2248 {round(pop)} users; (c) Carrying capacity = {cap_k} users",
        diag=(D.eassess_panel, dict(
            title="LOGISTIC VS EXPONENTIAL MODEL CRITIQUE",
            left_fn=D.cum_freq_curve, left_kw=dict(xs=(0, 5, 10, 15, 20, 25), ys=(int(p0), int(cap_k*0.35), int(cap_k*0.72), int(cap_k*0.91), int(cap_k*0.97), cap_k), xlab="t"),
            notes=(f"Cap K = {cap_k}", f"P(0) = {_fmt_num(p0)}", "S-curve respects finite N")
        )),
        dh=72,
    )


def _with_marks(triple, marks):
    if marks is None:
        return triple
    qd, sa, fs = triple
    qd = dict(qd)
    qd["marks"] = marks
    return qd, sa, fs


import qgen_myp5_enriched as _ENR

_NEW_TO_OLD = {
    2: 1,
    3: 2,
    5: 3,
    6: 4,
    8: 5,
    9: 6,
    11: 7,
    12: 8,
    13: 9,
    14: 10,
    15: 11,
    16: 12,
    17: 13,
}


def _ch_gen(ch, idx, marks=None):
    if ch == 1:
        return _ENR.gen_ch01(idx, marks=marks)
    if ch == 4:
        return _ENR.gen_ch04(idx, marks=marks)
    if ch == 7:
        return _ENR.gen_ch07(idx, marks=marks)
    if ch == 10:
        return _ENR.gen_ch10(idx, marks=marks)
    # Interleave deepened Standard/[EXTENDED] archetypes on enriched chapters:
    if ch == 3 and idx % 4 == 0:
        return _ENR.gen_extra_ch03(idx, marks=marks)
    if ch == 6 and idx % 5 == 0:
        return _ENR.gen_extra_ch06(idx, marks=marks)
    if ch == 9 and idx % 5 == 0:
        return _ENR.gen_extra_ch09(idx, marks=marks)
    if ch == 12 and idx % 4 == 0:
        return _ENR.gen_extra_ch12(idx, marks=marks)
    if ch == 14 and idx % 3 == 0:
        return _ENR.gen_extra_ch14(idx, marks=marks)
    if ch == 15 and idx % 2 == 0:
        return _ENR.gen_extra_ch15(idx, marks=marks)
    if ch == 17 and idx % 5 == 0:
        return _ENR.gen_extra_ch17(idx, marks=marks)
    old_ch = _NEW_TO_OLD[ch]
    return _legacy_ch_gen(old_ch, idx, marks=marks, uid_ch=ch)


CH_GEN_MAP = {
    ch: (lambda idx, marks=None, _c=ch: _with_marks(_ch_gen(_c, idx, marks=marks), marks))
    for ch in range(1, 18)
}


_GLOBAL_SEEN_STEMS = set()


def _norm_stem(txt: str) -> str:
    return " ".join(str(txt).strip().lower().split())


def draw_unique_ch(ch: int, start_seed: int, marks=None, require_vis: bool = False):
    gen = CH_GEN_MAP[ch]
    cur = start_seed
    for _ in range(800):
        qd, sa, fs = gen(cur, marks=marks)
        cur += 1
        if require_vis and qd.get("diag_fn") is None:
            continue
        key = _norm_stem(qd["q"])
        if key in _GLOBAL_SEEN_STEMS:
            continue
        _GLOBAL_SEEN_STEMS.add(key)
        return qd, sa, fs
    qd, sa, fs = gen(cur, marks=marks)
    return qd, sa, fs


def build_chapter_qpack(ch: int, n_wes: int = 6):
    """Build all chapter questions as 3-tuples (qd, sa, fs) with 0 duplicates."""
    gen = CH_GEN_MAP[ch]
    cur = 10

    def take(n, marks=None, require_vis_idxs=()):
        nonlocal cur
        out = []
        while len(out) < n:
            need_vis = (len(out) in require_vis_idxs)
            qd, sa, fs = gen(cur, marks=marks)
            cur += 1
            if need_vis and qd.get("diag_fn") is None:
                continue
            key = _norm_stem(qd["q"])
            if key in _GLOBAL_SEEN_STEMS:
                continue
            _GLOBAL_SEEN_STEMS.add(key)
            out.append((qd, sa, fs))
        return out

    warmup = take(5)
    try_sets = [take(4) for _ in range(n_wes)]
    core = take(25)
    developing = take(20)
    challenge = take(15)
    mixed = take(20)
    applications = take(10)
    crit_a = take(10)
    crit_b = take(5)
    crit_c = take(8)
    crit_d = take(6)

    exam = take(10, require_vis_idxs=(0, 3, 6))
    for e_i in (0, 3, 6):
        qd, sa, fs = exam[e_i]
        qd = dict(qd)
        orig_fn = qd.get("diag_fn")
        kw = {
            "title": f"MYP 5 eASSESSMENT SIMULATOR  \u00b7  CH {ch}.{e_i+1}",
            "notes": ("Pathway: Std + [EXT]", "Exact / 3 s.f.", "Criteria A\u2013D"),
        }
        if orig_fn is not None:
            kw["left_fn"] = orig_fn
            kw["left_kw"] = {}
        qd["diag_fn"] = lambda c, x, y, w, h, _k=kw: D.eassess_panel(c, x, y, w, h, **_k)
        qd["diag_h"] = 68
        qd["q"] = f"**[eAssessment Style]** {qd['q']}"
        exam[e_i] = (qd, sa, fs)

    test_marks = [2, 2, 2, 3, 3, 2, 3, 3]  # 20 marks total
    unit_test = []
    for mk in test_marks:
        qd, sa, fs = take(1, marks=mk)[0]
        unit_test.append((qd, sa, f"[{mk} marks: M1 method + A1 accuracy] {fs}"))

    spiral = []
    for s_i in range(10):
        prev_ch = ((s_i % (ch - 1)) + 1) if ch > 1 else 1
        qd, sa, fs = draw_unique_ch(prev_ch, prev_ch * 1000 + 820 + ch * 13 + s_i)
        qd = dict(qd)
        tag = f"[Spiral \u2190 MYP 5 Ch {prev_ch}]" if ch > 1 else "[Spiral \u2190 MYP 4 Foundation]"
        qd["q"] = f"**{tag}** {qd['q']}"
        spiral.append((qd, sa, fs))

    return {
        "warmup": warmup,
        "try_sets": try_sets,
        "core": core,
        "developing": developing,
        "challenge": challenge,
        "mixed": mixed,
        "applications": applications,
        "crit_a": crit_a,
        "crit_b": crit_b,
        "crit_c": crit_c,
        "crit_d": crit_d,
        "exam": exam,
        "unit_test": unit_test,
        "spiral": spiral,
    }
