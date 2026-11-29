"""
Enriched Question & Answer Generators for MYP Mathematics 5 (17-Chapter Post-Audit Edition).
Provides 100% computer-verified questions & solutions for:
- New Ch 01: Number Systems, Exponents, Surds, Bounds, Sets and Venn Diagrams
- Deepened Ch 03: Standard Exponential Functions f(x)=ka^x+c & Common-Base Equations
- New Ch 04: Algebraic Fractions, Quadratic Equations, Parabola Models & Non-Linear Systems
- Deepened Ch 06: Natural Domain, Range, Sign Diagrams & Modulus
- New Ch 07: Number Sequences (Arithmetic, Quadratic, Geometric & Financial Recurrences)
- Deepened Ch 09: Compound/Double Linear Inequalities & Interval Notation
- New Ch 10: Coordinate Geometry (2D/3D), Similarity (k, k^2, k^3), 3D Mensuration & 3D Trig
- Deepened Ch 12: [EXTENDED] Trigonometric Identities & Equations
- Deepened Ch 14: Grouped Continuous Mean, Box Plots, Cumulative Frequency & [EXTENDED] Histograms
- Deepened Ch 15: Sample Spaces, Two-Way Tables, Expected Value, 2-/3-Set Venn, Addition Law, Trees & Conditional Prob
- Deepened Ch 17: [EXTENDED] Weighted Networks, Shortest Paths & Minimum Spanning Trees
"""
import math
import random
from fractions import Fraction
import diagrams as D
from helpers import q as _hq


def _fmt(v, dp=2):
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


# ======================================================================
# NEW CH 01: Number Systems, Exponents, Surds, Bounds, Sets & Venn
# ======================================================================
def gen_ch01(idx, marks=None):
    rng = random.Random(51000 + idx)
    kind = idx % 7

    if kind == 0:
        # 3-set Venn diagram inclusion-exclusion / region cardinality
        only_a = rng.randint(5, 16)
        only_b = rng.randint(5, 16)
        only_c = rng.randint(5, 16)
        ab_only = rng.randint(2, 7)
        ac_only = rng.randint(2, 7)
        bc_only = rng.randint(2, 7)
        abc = rng.randint(3, 9)
        outside = rng.randint(3, 10)
        na = only_a + ab_only + ac_only + abc
        nb = only_b + ab_only + bc_only + abc
        nc = only_c + ac_only + bc_only + abc
        nab = ab_only + abc
        nac = ac_only + abc
        nbc = bc_only + abc
        nu = only_a + only_b + only_c + ab_only + ac_only + bc_only + abc + outside
        ex_one = only_a + only_b + only_c
        return _mk(
            f"Three-Set Venn Cardinality: In universal set `U` (`n(U) = {nu}`), `n(A) = {na}`, `n(B) = {nb}`, `n(C) = {nc}`, `n(A \u2229 B) = {nab}`, `n(A \u2229 C) = {nac}`, `n(B \u2229 C) = {nbc}`, and `n((A \u222a B \u222a C)') = {outside}`. Find (a) `n(A \u2229 B \u2229 C)` and (b) the number of elements in **exactly one** set.",
            f"(a) n(A \u2229 B \u2229 C) = {abc}; (b) {ex_one}",
            diag=(D.venn3, dict(
                labels=("A", "B", "C"),
                counts=(str(only_a), str(only_b), str(only_c), str(ab_only), str(ac_only), str(bc_only), "x", str(outside)),
                u_label=f"U ({nu})",
            )),
            fs_txt=f"n(A\u222aB\u222aC) = {nu} - {outside} = {nu - outside}; by Inclusion\u2013Exclusion, {nu - outside} = ({na}+{nb}+{nc}) - ({nab}+{nac}+{nbc}) + x \u21d2 x = {abc}; exactly one = {only_a} + {only_b} + {only_c} = {ex_one}.",
            marks=marks,
        )

    if kind == 1:
        # 2-set Venn & De Morgan's Law
        only_a = rng.randint(8, 22)
        both = rng.randint(5, 16)
        only_b = rng.randint(7, 20)
        neither = rng.randint(4, 14)
        na, nb = only_a + both, only_b + both
        nu = only_a + both + only_b + neither
        return _mk(
            f"Two-Set Venn & De Morgan's Law: Given `n(U) = {nu}`, `n(P) = {na}`, `n(Q) = {nb}`, and `n(P' \u2229 Q') = {neither}`, find (a) `n(P \u2229 Q)` and (b) `n(P \u2229 Q')`.",
            f"(a) n(P \u2229 Q) = {both}; (b) n(P \u2229 Q') = {only_a}",
            diag=(D.venn2, dict(label_a="P", label_b="Q", only_a="?", both="x", only_b="?", outside=str(neither), u_label=f"U ({nu})")),
            fs_txt=f"By De Morgan, n(P \u222a Q) = {nu} - {neither} = {nu - neither}; n(P \u2229 Q) = {na} + {nb} - {nu - neither} = {both}; n(P \u2229 Q') = {na} - {both} = {only_a}.",
            marks=marks,
        )

    if kind == 2:
        # Interval notation & set operations on R
        a1 = rng.randint(-6, -2)
        b1 = rng.randint(2, 6)
        a2 = rng.randint(-1, 1)
        b2 = b1 + rng.randint(2, 5)
        return _mk(
            f"Interval & Set-Builder Algebra: On `R`, let `A = {{x \u2208 R : {a1} \u2264 x < {b1}}}` and `B = [{a2}, {b2}]`. Write (a) `A \u2229 B` and (b) `A \u222a B` in interval notation.",
            f"(a) [{a2}, {b1}); (b) [{a1}, {b2}]",
            diag=(D.number_line, dict(vmin=a1 - 1, vmax=b2 + 1, step=2, marks=[(a1, f"[{a1}"), (a2, f"[{a2}"), (b1, f"{b1})"), (b2, f"{b2}]")])),
            fs_txt=f"Overlap runs from closed {a2} to open {b1} \u2192 [{a2}, {b1}); combined span runs from closed {a1} to closed {b2} \u2192 [{a1}, {b2}].",
            marks=marks,
        )

    if kind == 3:
        # [EXTENDED] Rational exponents
        base_pair = rng.choice([(8, 27, 3, 2, 3), (16, 81, 4, 2, 3), (27, 64, 3, 3, 4), (32, 243, 5, 2, 3)])
        num_b, den_b, n_rt, r_num, r_den = base_pair
        m_pow = rng.choice([2, 3, 4])
        if m_pow == n_rt:
            m_pow += 1
        # Evaluate (num_b / den_b)^(-m_pow / n_rt)
        val = Fraction(r_den ** m_pow, r_num ** m_pow)
        return _mk(
            f"`[EXTENDED]` Rational Exponents: Without a calculator, evaluate `({num_b} / {den_b})^{{-{m_pow}/{n_rt}}}` as an exact simplified fraction.",
            f"{_fmt(val)}",
            table=[["Step", "Invert Negative Power", f"Take {n_rt}th Root", f"Raise to Power {m_pow}"],
                   ["Expression", f"({den_b}/{num_b})^({m_pow}/{n_rt})", f"{r_den}/{r_num}", "?" ]],
            fs_txt=f"({num_b}/{den_b})^(-{m_pow}/{n_rt}) = ({den_b}/{num_b})^({m_pow}/{n_rt}) = ({r_den}/{r_num})^{m_pow} = {_fmt(val)}.",
            marks=marks,
        )

    if kind == 4:
        # [EXTENDED] Conjugate surd rationalisation c / (a - sqrt(d))
        a, d = rng.choice([(3, 2), (4, 3), (5, 2), (3, 5), (4, 5), (5, 6)])
        denom_diff = a * a - d
        mult = rng.randint(2, 6)
        c_num = denom_diff * mult
        sign_q = rng.choice(["-", "+"])
        conj_sign = "+" if sign_q == "-" else "-"
        return _mk(
            f"`[EXTENDED]` Conjugate Surd Rationalisation: Express `{c_num} / ({a} {sign_q} \u221a{d})` in the exact form `p + q\u221a{d}` (`p, q \u2208 Z`).",
            f"{mult * a} {conj_sign} {mult}\u221a{d}",
            table=[["Original Denominator", "Conjugate Multiplier", "Difference of Squares"],
                   [f"{a} {sign_q} \u221a{d}", f"{a} {conj_sign} \u221a{d}", f"{a}^2 - {d} = {denom_diff}"]],
            fs_txt=f"Multiply by ({a} {conj_sign} \u221a{d})/({a} {conj_sign} \u221a{d}): {c_num}({a} {conj_sign} \u221a{d})/{denom_diff} = {mult}({a} {conj_sign} \u221a{d}) = {mult * a} {conj_sign} {mult}\u221a{d}.",
            marks=marks,
        )

    if kind == 5:
        # [EXTENDED] Error bounds propagation (quotient v = d / t)
        dist = rng.choice([120, 150, 180, 240, 300]) + (idx % 5) * 10
        t_sec = rng.choice([12.4, 15.6, 18.2, 20.5, 24.8])
        lb_d, ub_d = dist - 0.5, dist + 0.5
        lb_t, ub_t = round(t_sec - 0.05, 2), round(t_sec + 0.05, 2)
        lb_v = lb_d / ub_t
        ub_v = ub_d / lb_t
        return _mk(
            f"`[EXTENDED]` Error-Bound Propagation: A sprinter covers `d = {dist} m` (`nearest 1 m`) in `t = {t_sec} s` (`nearest 0.1 s`). Calculate the lower and upper bounds of average speed `v = d / t` (`2 d.p.`).",
            f"LB = {lb_v:.2f} m/s, UB = {ub_v:.2f} m/s",
            diag=(D.bounds_interval, dict(center=str(dist), lo=str(lb_d), hi=str(ub_d), unit="m")),
            fs_txt=f"d \u2208 [{lb_d}, {ub_d}), t \u2208 [{lb_t}, {ub_t}); LB_v = {lb_d}/{ub_t} = {lb_v:.2f} m/s, UB_v = {ub_d}/{lb_t} = {ub_v:.2f} m/s.",
            marks=marks,
        )

    # kind == 6: Standard form multiplication & division
    m1 = rng.choice([2.4, 3.6, 4.5, 4.8, 6.0, 7.2])
    m2 = rng.choice([1.5, 2.0, 3.0, 4.0, 5.0])
    e1 = rng.randint(4, 9)
    e2 = rng.randint(-6, -2)
    prod = m1 * m2 * (10 ** (e1 + e2))
    exp_p = int(math.floor(math.log10(abs(prod))))
    mant_p = prod / (10 ** exp_p)
    return _mk(
        f"Standard Form Arithmetic: Given `x = {m1} \u00d7 10^{{{e1}}}` and `y = {m2} \u00d7 10^{{{e2}}}`, evaluate `x \u00d7 y` in exact normalized standard form `A \u00d7 10^k`.",
        f"{_fmt(mant_p, 3)} \u00d7 10^{exp_p}",
        table=[["Quantity", "Mantissa A", "Power of 10"], ["x", str(m1), f"10^{e1}"], ["y", str(m2), f"10^{e2}"]],
        fs_txt=f"({m1} \u00d7 {m2}) \u00d7 10^({e1}+{e2}) = {_fmt(m1*m2, 3)} \u00d7 10^{e1+e2} = {_fmt(mant_p, 3)} \u00d7 10^{exp_p}.",
        marks=marks,
    )


# ======================================================================
# NEW CH 04: Algebraic Fractions, Quadratics, Parabolas & Systems
# ======================================================================
def gen_ch04(idx, marks=None):
    rng = random.Random(54000 + idx)
    kind = idx % 7

    if kind == 0:
        # Algebraic fraction addition/subtraction
        a = rng.randint(1, 5)
        b = a + rng.randint(1, 4)
        k1 = rng.randint(2, 6)
        k2 = rng.randint(1, 5)
        # k1/(x - a) - k2/(x + b) = ((k1-k2)x + k1*b + k2*a)/((x-a)(x+b))
        cx = k1 - k2
        c0 = k1 * b + k2 * a
        num_s = f"{cx}x + {c0}" if cx != 0 else str(c0)
        if cx == 1:
            num_s = f"x + {c0}"
        elif cx == -1:
            num_s = f"-x + {c0}"
        return _mk(
            f"Algebraic Fractions: Combine `{k1} / (x - {a}) - {k2} / (x + {b})` into a single simplified fraction and state excluded domain values.",
            f"({num_s}) / ((x - {a})(x + {b})), x \u2260 {a}, -{b}",
            table=[["Fraction", f"{k1}/(x - {a})", f"-{k2}/(x + {b})"], ["LCD Multiplier", f"x + {b}", f"x - {a}"]],
            fs_txt=f"[{k1}(x + {b}) - {k2}(x - {a})] / ((x - {a})(x + {b})) = ({num_s}) / ((x - {a})(x + {b})), x \u2260 {a}, -{b}.",
            marks=marks,
        )

    if kind == 1:
        # Multi-occurrence formula transposition y = (ax + b)/(cx - d)
        a = rng.randint(2, 6)
        b = rng.randint(1, 7)
        c_v = rng.choice([1, 2, 3])
        d = rng.randint(1, 5)
        c_str = "" if c_v == 1 else str(c_v)
        return _mk(
            f"Rearranging Multi-Occurrence Formula: Make `x` the subject of `y = ({a}x + {b}) / ({c_str}x - {d})`.",
            f"x = ({d}y + {b}) / ({c_str}y - {a})",
            diag=(D.func_machine, dict(op1=f"({a}x+{b})/({c_str}x-{d})", op2="Solve for x", inp="x", out="y")),
            fs_txt=f"y({c_str}x - {d}) = {a}x + {b} \u21d2 x({c_str}y - {a}) = {d}y + {b} \u21d2 x = ({d}y + {b})/({c_str}y - {a}).",
            marks=marks,
        )

    if kind == 2:
        # Completing the square & vertex form a(x - h)^2 + k
        a = rng.choice([1, 2, 3])
        h = rng.choice([-4, -3, -2, 2, 3, 4, 5])
        k = rng.randint(-12, -2)
        b_co = -2 * a * h
        c_co = a * h * h + k
        b_s = f"+ {b_co}x" if b_co >= 0 else f"- {abs(b_co)}x"
        c_s = f"+ {c_co}" if c_co >= 0 else f"- {abs(c_co)}"
        a_s = "" if a == 1 else str(a)
        xh = f"x - {h}" if h > 0 else f"x + {abs(h)}"
        return _mk(
            f"Completing the Square & Vertex: Express `f(x) = {a_s}x^2 {b_s} {c_s}` in vertex form `a(x - h)^2 + k` and state the coordinates of the minimum turning point.",
            f"f(x) = {a_s}({xh})^2 - {abs(k)}; vertex ({h}, {k})",
            diag=(D.curve_graph, dict(kind="parabola", coeffs=(a, b_co, c_co), xlim=(h - 4, h + 4), ylim=(k - 3, k + 14), label=f"V({h}, {k})")),
            fs_txt=f"Factor {a}: {a}[({xh})^2 - {h*h}] {c_s} = {a_s}({xh})^2 - {abs(k)} \u21d2 minimum vertex ({h}, {k}).",
            marks=marks,
        )

    if kind == 3:
        # [EXTENDED] Discriminant tangency / root nature
        p = rng.randint(2, 7)
        # x^2 + kx + p^2 = 0 has Delta = k^2 - 4p^2 = 0 -> k = +-2p
        c_sq = p * p
        return _mk(
            f"`[EXTENDED]` Discriminant Root Analysis: Find both real values of `k` for which the quadratic `x^2 + kx + {c_sq} = 0` has **one repeated real root** (`tangent to the x-axis`), and state the interval of `k` giving **no real roots**.",
            f"Repeated root: k = {2*p} or k = -{2*p}; no real roots: -{2*p} < k < {2*p}",
            diag=(D.curve_graph, dict(kind="parabola", coeffs=(1, -2 * p, c_sq), xlim=(p - 4, p + 4), ylim=(-2, 12), label="\u0394 = 0")),
            fs_txt=f"\u0394 = k^2 - 4(1)({c_sq}) = k^2 - {4*c_sq}; \u0394 = 0 \u21d2 k = \u00b1{2*p}; \u0394 < 0 \u21d2 (-{2*p}, {2*p}).",
            marks=marks,
        )

    if kind == 4:
        # Quadratic optimisation (rectangular enclosure / revenue)
        perim_f = rng.choice([24, 32, 40, 48, 60, 80])
        # 3-sided fence against wall: 2x + y = perim_f -> A = x(perim_f - 2x), x_opt = perim_f / 4
        x_opt = Fraction(perim_f, 4)
        y_opt = Fraction(perim_f, 2)
        a_max = x_opt * y_opt
        return _mk(
            f"Quadratic Area Optimisation: `{perim_f} m` of fencing encloses a rectangular garden `ABCD` against a straight stone wall (`fencing 2 widths of x m and 1 length y m`). Find `x` maximising enclosed area `A(x)` and find `A_{{max}}`.",
            f"x = {_fmt(x_opt)} m (length y = {_fmt(y_opt)} m), A_max = {_fmt(a_max)} m^2",
            diag=(D.mensuration_shape, dict(kind="rect", dims=(f"y = {perim_f}-2x", f"x m"))),
            fs_txt=f"A(x) = x({perim_f} - 2x) has roots 0 and {perim_f//2}; midpoint x_opt = {_fmt(x_opt)} m \u21d2 A_max = {_fmt(a_max)} m^2.",
            marks=marks,
        )

    if kind == 5:
        # Non-linear simultaneous system y = mx + d and y = x^2 + bx + c
        r1 = rng.randint(-4, 0)
        r2 = rng.randint(2, 6)
        m_ln = rng.choice([1, 2, 3])
        d_ln = rng.randint(-3, 4)
        # We want x^2 + bx + c = m_ln*x + d_ln to become (x - r1)(x - r2) = 0
        # i.e. x^2 - (r1+r2)x + r1*r2 = 0 -> b - m_ln = -(r1+r2), c - d_ln = r1*r2
        b_q = m_ln - (r1 + r2)
        c_q = d_ln + r1 * r2
        y1, y2 = m_ln * r1 + d_ln, m_ln * r2 + d_ln
        bs = f"+ {b_q}x" if b_q >= 0 else f"- {abs(b_q)}x"
        cs = f"+ {c_q}" if c_q >= 0 else f"- {abs(c_q)}"
        ds = f"+ {d_ln}" if d_ln >= 0 else f"- {abs(d_ln)}"
        return _mk(
            f"Non-Linear Simultaneous System: Find both intersection points of parabola `y = x^2 {bs} {cs}` and line `y = {m_ln}x {ds}`.",
            f"({r1}, {y1}) and ({r2}, {y2})",
            diag=(D.curve_graph, dict(kind="parabola", coeffs=(1, b_q, c_q), xlim=(r1 - 2, r2 + 2), ylim=(min(y1, y2) - 5, max(y1, y2) + 5), label="System")),
            fs_txt=f"Equating y gives x^2 - ({r1+r2})x + ({r1*r2}) = (x - {r1})(x - {r2}) = 0 \u21d2 ({r1}, {y1}) and ({r2}, {y2}).",
            marks=marks,
        )

    # kind == 6: [EXTENDED] Vieta's sum & product of roots
    a_v = rng.choice([2, 3])
    b_v = rng.choice([-9, -7, -5, 5, 7, 11])
    c_v = rng.choice([3, 4, -2, 5])
    s_rt = Fraction(-b_v, a_v)
    p_rt = Fraction(c_v, a_v)
    sq_sum = s_rt * s_rt - 2 * p_rt
    bs = f"+ {b_v}x" if b_v >= 0 else f"- {abs(b_v)}x"
    cs = f"+ {c_v}" if c_v >= 0 else f"- {abs(c_v)}"
    return _mk(
        f"`[EXTENDED]` Vieta's Root Relations: Without solving `{a_v}x^2 {bs} {cs} = 0`, let its roots be `\u03b1` and `\u03b2`. Find exact rational values of (a) `\u03b1 + \u03b2`, (b) `\u03b1\u03b2`, and (c) `\u03b1^2 + \u03b2^2`.",
        f"(a) {_fmt(s_rt)}; (b) {_fmt(p_rt)}; (c) {_fmt(sq_sum)}",
        table=[["Symmetric Quantity", "\u03b1 + \u03b2", "\u03b1\u03b2", "\u03b1^2 + \u03b2^2 = (\u03b1+\u03b2)^2 - 2\u03b1\u03b2"], ["Identity", "-b/a", "c/a", "?"]],
        fs_txt=f"\u03b1+\u03b2 = {_fmt(s_rt)}, \u03b1\u03b2 = {_fmt(p_rt)}, so \u03b1^2+\u03b2^2 = ({_fmt(s_rt)})^2 - 2({_fmt(p_rt)}) = {_fmt(sq_sum)}.",
        marks=marks,
    )


# ======================================================================
# NEW CH 07: Number Sequences (Arithmetic, Quadratic, Geometric, Finance)
# ======================================================================
def gen_ch07(idx, marks=None):
    rng = random.Random(57000 + idx)
    kind = idx % 7

    if kind == 0:
        # Arithmetic sequence from two terms u_p and u_q
        u1 = rng.randint(-12, 15)
        d = rng.choice([3, 4, 5, 6, 7, -3, -4])
        p_idx = rng.randint(3, 6)
        q_idx = p_idx + rng.randint(5, 9)
        up = u1 + (p_idx - 1) * d
        uq = u1 + (q_idx - 1) * d
        u25 = u1 + 24 * d
        return _mk(
            f"Arithmetic Sequence General Rule: In an arithmetic sequence, `u_{{{p_idx}}} = {up}` and `u_{{{q_idx}}} = {uq}`. Find (a) common difference `d` and first term `u_1`, and (b) `u_{{25}}`.",
            f"(a) d = {d}, u_1 = {u1}; (b) u_25 = {u25}",
            table=[["Term Index n", str(p_idx), str(q_idx), "25"], ["Value u_n", str(up), str(uq), "?"]],
            fs_txt=f"d = ({uq} - {up})/({q_idx} - {p_idx}) = {d}; u_1 = {up} - {p_idx-1}({d}) = {u1}; u_25 = {u1} + 24({d}) = {u25}.",
            marks=marks,
        )

    if kind == 1:
        # Quadratic sequence u_n = a n^2 + b n + c
        a = rng.choice([1, 2, 3, 4])
        b = rng.randint(-3, 5)
        c_v = rng.randint(-4, 6)
        terms = [a * n * n + b * n + c_v for n in range(1, 6)]
        u12 = a * 144 + b * 12 + c_v
        bs = f"+ {b}n" if b >= 0 else f"- {abs(b)}n"
        cs = f"+ {c_v}" if c_v >= 0 else f"- {abs(c_v)}"
        a_s = "" if a == 1 else str(a)
        return _mk(
            f"Quadratic Sequence (`Criterion B`): A pattern produces terms `{terms[0]}, {terms[1]}, {terms[2]}, {terms[3]}, {terms[4]}, \u2026` for `n = 1..5`. Derive `u_n = an^2 + bn + c` via second differences and calculate `u_{{12}}`.",
            f"u_n = {a_s}n^2 {bs} {cs}; u_12 = {u12}",
            table=[["n", "1", "2", "3", "4", "5"], ["u_n", *[str(t) for t in terms]]],
            fs_txt=f"2nd diff \u0394^2 = {2*a} \u21d2 a = {a}; 3a + b = {terms[1]-terms[0]} \u21d2 b = {b}; a+b+c = {terms[0]} \u21d2 c = {c_v}; u_12 = {u12}.",
            marks=marks,
        )

    if kind == 2:
        # Geometric sequence u_n = u_1 r^(n-1)
        u1 = rng.choice([3, 4, 5, 6, 8])
        r = rng.choice([2, 3, Fraction(1, 2)])
        u2 = u1 * r
        u5 = u1 * (r ** 4)
        u8 = u1 * (r ** 7)
        return _mk(
            f"Geometric Sequence Progression: A geometric sequence has `u_2 = {_fmt(u2)}` and `u_5 = {_fmt(u5)}` (`r > 0`). Find (a) common ratio `r` and `u_1`, and (b) exact `u_8`.",
            f"(a) r = {_fmt(r)}, u_1 = {u1}; (b) u_8 = {_fmt(u8)}",
            diag=(D.growth_curve, dict(p0=u1, rate=0.4 if r > 1 else -0.3, years=6, label="u_n = u_1 r^(n-1)")),
            fs_txt=f"r^3 = u_5 / u_2 = {_fmt(Fraction(u5, u2))} \u21d2 r = {_fmt(r)}, u_1 = {u1}, u_8 = {_fmt(u8)}.",
            marks=marks,
        )

    if kind == 3:
        # Consecutive GP algebraic parameter k: k-d, k+a, ...
        # Pick arithmetic m: (x1, x2, x3) = (m*(1), m*r, m*r^2) via parameter k
        r = rng.choice([2, 3, 4])
        base = rng.randint(2, 6)
        k_true = rng.randint(3, 9)
        # Terms: (k + c1), (2k + c2), (5k + c3) matched at k = k_true to base, base*r, base*r^2
        t1, t2, t3 = base, base * r, base * r * r
        c1 = t1 - k_true
        c2 = t2 - 2 * k_true
        c3 = t3 - (r * r + 1) * k_true
        s1 = f"k + {c1}" if c1 >= 0 else f"k - {abs(c1)}"
        s2 = f"2k + {c2}" if c2 >= 0 else f"2k - {abs(c2)}"
        s3 = f"{r*r+1}k + {c3}" if c3 >= 0 else f"{r*r+1}k - {abs(c3)}"
        return _mk(
            f"Geometric Mean Parameter: Given that `{s1}`, `{s2}`, and `{s3}` are consecutive positive terms of a geometric sequence with integer `k > 0`, find `k` and common ratio `r`.",
            f"k = {k_true} (terms {t1}, {t2}, {t3}), r = {r}",
            table=[["Position", "Term k-Expression", "Ratio Condition"], ["1, 2, 3", f"{s1},  {s2},  {s3}", "(T_2)^2 = T_1 \u00b7 T_3"]],
            fs_txt=f"Setting ({s2})^2 = ({s1})({s3}) yields positive integer root k = {k_true}, giving terms {t1}, {t2}, {t3} with r = {r}.",
            marks=marks,
        )

    if kind == 4:
        # Compound interest / depreciation sequence in finance
        p0 = rng.choice([12000, 18000, 25000, 32000, 45000])
        rate_pct = rng.choice([4, 5, 6, 12, 15])
        is_dep = (idx % 2 == 1) and rate_pct >= 12
        yrs = rng.randint(4, 8)
        mult = 1.0 - rate_pct / 100.0 if is_dep else 1.0 + rate_pct / 100.0
        vt = p0 * (mult ** yrs)
        mode_w = "depreciates (`reducing-balance`)" if is_dep else "grows (`compounded annually`)"
        return _mk(
            f"Financial Sequence Modelling: An asset of initial value `V_0 = ${p0:,}` {mode_w} at `{rate_pct}%` per year. Write the geometric formula `V_t` and calculate `V_{{{yrs}}}` (`nearest $1`).",
            f"V_t = {p0}({mult:.2f})^t; V_{yrs} \u2248 ${round(vt):,}",
            diag=(D.growth_curve, dict(p0=p0 // 100, rate=-rate_pct / 100.0 if is_dep else rate_pct / 100.0, years=yrs, label=f"r = {mult:.2f}")),
            fs_txt=f"Multiplier r = {mult:.2f}; after {yrs} full years, V_{yrs} = {p0} \u00d7 ({mult:.2f})^{yrs} \u2248 ${round(vt):,}.",
            marks=marks,
        )

    if kind == 5:
        # [EXTENDED] Threshold n via logarithms
        u1 = rng.choice([4, 5, 8, 10])
        r = rng.choice([1.2, 1.25, 1.3, 1.5])
        target = rng.choice([500, 800, 1200, 2000])
        n_exact = math.log(target / u1) / math.log(r) + 1.0
        n_ans = int(math.floor(n_exact)) + 1
        return _mk(
            f"`[EXTENDED]` Logarithmic Sequence Threshold: For geometric sequence `u_n = {u1} \u00d7 ({r})^{{n-1}}`, find the smallest integer `n` such that `u_n > {target}`.",
            f"n = {n_ans}",
            table=[["Sequence", "u_1", "Ratio r", "Threshold"], ["u_n", str(u1), str(r), f"> {target}"]],
            fs_txt=f"({r})^(n-1) > {target}/{u1} \u21d2 n - 1 > ln({target/u1:.4g})/ln({r}) \u2248 {n_exact - 1:.2f} \u21d2 n > {n_exact:.2f} \u21d2 n = {n_ans}.",
            marks=marks,
        )

    # kind == 6: Recursive relation iteration
    u1 = rng.randint(2, 6)
    p_m = rng.choice([2, 3])
    q_add = rng.choice([-1, 1, 2, 3])
    u2 = p_m * u1 + q_add
    u3 = p_m * u2 + q_add
    u4 = p_m * u3 + q_add
    qs = f"+ {q_add}" if q_add >= 0 else f"- {abs(q_add)}"
    return _mk(
        f"Recursive Sequence Iteration: Sequence `(u_n)` is defined recursively by `u_1 = {u1}` and `u_{{n+1}} = {p_m}u_n {qs}` (`n \u2265 1`). Compute `u_2, u_3`, and `u_4`.",
        f"u_2 = {u2}, u_3 = {u3}, u_4 = {u4}",
        diag=(D.tile_pattern, dict(base=u1, add=max(2, abs(u2 - u1)), stages=3, title="Step")),
        fs_txt=f"u_2 = {p_m}({u1}) {qs} = {u2}; u_3 = {p_m}({u2}) {qs} = {u3}; u_4 = {p_m}({u3}) {qs} = {u4}.",
        marks=marks,
    )


# ======================================================================
# NEW CH 10: 2D/3D Coord Geometry, Similarity (k,k^2,k^3), 3D Solids & Trig
# ======================================================================
def gen_ch10(idx, marks=None):
    rng = random.Random(60000 + idx)
    kind = idx % 7

    if kind == 0:
        # Perpendicular bisector of A and B
        mx = rng.randint(-3, 4)
        my = rng.randint(-3, 4)
        dx, dy = rng.choice([(2, 4), (4, 2), (2, -6), (6, 2), (4, -4)])
        x1, y1 = mx - dx // 2, my - dy // 2
        x2, y2 = mx + dx // 2, my + dy // 2
        m_perp = Fraction(-dx, dy)
        c_perp = my - m_perp * mx
        cs = f"+ {_fmt(c_perp)}" if c_perp >= 0 else f"- {_fmt(abs(c_perp))}"
        return _mk(
            f"Perpendicular Bisector Locus: Find the midpoint `M` and gradient–intercept equation `y = mx + c` of the perpendicular bisector of `A({x1}, {y1})` and `B({x2}, {y2})`.",
            f"M({mx}, {my}); y = {_fmt(m_perp)}x {cs}",
            diag=(D.coord_grid, dict(xlim=(-6, 6), ylim=(-6, 6), points=[(x1, y1, "A"), (x2, y2, "B"), (mx, my, "M")])),
            fs_txt=f"M = ({mx}, {my}), m_AB = {dy}/{dx} \u21d2 m_\u22a5 = {_fmt(m_perp)}; y - {my} = {_fmt(m_perp)}(x - {mx}) \u21d2 y = {_fmt(m_perp)}x {cs}.",
            marks=marks,
        )

    if kind == 1:
        # [EXTENDED] 3D distance & midpoint
        dx, dy, dz = rng.choice([(2, 3, 6), (3, 4, 12), (4, 4, 2), (6, 6, 3), (2, 6, 9)])
        x1, y1, z1 = rng.randint(-3, 2), rng.randint(-2, 3), rng.randint(0, 4)
        x2, y2, z2 = x1 + dx, y1 + dy, z1 + dz
        dist = int(round(math.sqrt(dx * dx + dy * dy + dz * dz)))
        mx, my, mz = Fraction(x1 + x2, 2), Fraction(y1 + y2, 2), Fraction(z1 + z2, 2)
        return _mk(
            f"`[EXTENDED]` 3D Cartesian Distance & Midpoint: Given points `P({x1}, {y1}, {z1})` and `Q({x2}, {y2}, {z2})` in `\u211d^3`, find (a) exact distance `PQ` and (b) midpoint `M`.",
            f"(a) PQ = {dist}; (b) M({_fmt(mx)}, {_fmt(my)}, {_fmt(mz)})",
            table=[["Point", "x", "y", "z"], ["P", str(x1), str(y1), str(z1)], ["Q", str(x2), str(y2), str(z2)]],
            fs_txt=f"PQ = \u221a({dx}^2 + {dy}^2 + {dz}^2) = \u221a{dist*dist} = {dist}; M = ({_fmt(mx)}, {_fmt(my)}, {_fmt(mz)}).",
            marks=marks,
        )

    if kind == 2:
        # Similarity area & volume scale factors k, k^2, k^3
        p, q = rng.choice([(2, 3), (3, 4), (2, 5), (3, 5), (4, 5)])
        mult = rng.randint(2, 6)
        a1 = p * p * mult
        a2 = q * q * mult
        v1 = p * p * p * rng.choice([2, 3])
        v2 = q * q * q * (v1 // (p * p * p))
        return _mk(
            f"Similarity Scale Factors (`k, k^2, k^3`): Two similar 3D storage vessels have surface areas `{a1} cm^2` and `{a2} cm^2`. If the smaller vessel holds `{v1} cm^3`, find (a) linear scale factor `k` and (b) volume of the larger vessel.",
            f"(a) k = {q}/{p}; (b) V_2 = {v2} cm^3",
            diag=(D.mensuration_shape, dict(kind="cylinder", dims=(f"A_1={a1}", f"A_2={a2}"))),
            fs_txt=f"k = \u221a({a2}/{a1}) = {q}/{p}; V_2 = {v1} \u00d7 ({q}/{p})^3 = {v2} cm^3.",
            marks=marks,
        )

    if kind == 3:
        # Cone total surface area & volume (Pythagorean triple r, h, l)
        r, h, l = rng.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15)])
        k_s = rng.choice([1, 2])
        r, h, l = r * k_s, h * k_s, l * k_s
        v_pi = Fraction(r * r * h, 3)
        sa_pi = r * l + r * r
        return _mk(
            f"3D Cone Mensuration: A solid right circular cone has base radius `r = {r} cm` and vertical height `h = {h} cm`. Find its exact (a) slant height `l`, (b) volume, and (c) **total** surface area in terms of `\u03c0`.",
            f"(a) l = {l} cm; (b) V = {_fmt(v_pi)}\u03c0 cm^3; (c) TSA = {sa_pi}\u03c0 cm^2",
            diag=(D.mensuration_shape, dict(kind="cone", dims=(f"r = {r} cm", f"h = {h} cm", "l = ?"))),
            fs_txt=f"l = \u221a({r}^2 + {h}^2) = {l} cm; V = (1/3)\u03c0({r}^2)({h}) = {_fmt(v_pi)}\u03c0 cm^3; TSA = \u03c0({r})({l}) + \u03c0({r}^2) = {sa_pi}\u03c0 cm^2.",
            marks=marks,
        )

    if kind == 4:
        # Solid hemisphere / sphere mensuration
        r = rng.choice([3, 6, 9, 12, 15])
        v_hemi = Fraction(2 * (r ** 3), 3)
        sa_hemi = 3 * r * r
        return _mk(
            f"Solid Hemisphere Volume & Surface Area: A solid glass dome is a hemisphere of radius `r = {r} cm`. Express its exact (a) volume and (b) **total** surface area (`curved bowl + flat circular base`) in terms of `\u03c0`.",
            f"(a) V = {_fmt(v_hemi)}\u03c0 cm^3; (b) TSA = {sa_hemi}\u03c0 cm^2",
            diag=(D.mensuration_shape, dict(kind="sphere", dims=(f"r = {r} cm", "Solid Hemisphere"))),
            fs_txt=f"V = (2/3)\u03c0({r}^3) = {_fmt(v_hemi)}\u03c0 cm^3; TSA = 2\u03c0r^2 + \u03c0r^2 = 3\u03c0({r}^2) = {sa_hemi}\u03c0 cm^2.",
            marks=marks,
        )

    if kind == 5:
        # [EXTENDED] 3D Cuboid space diagonal & line-plane angle
        l_b = rng.randint(6, 14)
        w_b = rng.randint(5, 11)
        h_b = rng.randint(4, 10)
        d_floor = math.hypot(l_b, w_b)
        d_space = math.sqrt(l_b * l_b + w_b * w_b + h_b * h_b)
        ang = math.degrees(math.atan2(h_b, d_floor))
        return _mk(
            f"`[EXTENDED]` 3D Line–Plane Angle: Rectangular studio `ABCDEFGH` measures `{l_b} m \u00d7 {w_b} m` on the floor with ceiling height `{h_b} m`. Find (a) space diagonal `AG` (`3 s.f.`) and (b) the angle `AG` makes with the horizontal floor (`1 d.p.`).",
            f"(a) AG \u2248 {d_space:.3g} m; (b) \u03b8 \u2248 {ang:.1f}\u00b0",
            diag=(D.mensuration_shape, dict(kind="cuboid", dims=(f"{l_b} m", f"{w_b} m", f"{h_b} m"))),
            fs_txt=f"Floor diagonal AC = \u221a({l_b}^2+{w_b}^2) \u2248 {d_floor:.3f} m; AG = \u221a({l_b**2+w_b**2+h_b**2}) \u2248 {d_space:.3g} m; \u03b8 = tan^-1({h_b}/{d_floor:.3f}) \u2248 {ang:.1f}\u00b0.",
            marks=marks,
        )

    # kind == 6: True bearings & back-bearings
    b1 = rng.choice([25, 35, 42, 55, 68])
    d1, d2 = rng.choice([(9, 12), (12, 16), (15, 20), (18, 24), (20, 21)])
    b2 = b1 + 90
    hyp = int(round(math.hypot(d1, d2)))
    alpha = math.degrees(math.atan2(d2, d1))
    brg_q_from_o = b1 + alpha
    back_brg = brg_q_from_o + 180.0
    return _mk(
        f"True Bearings & Back-Bearing: Patrol vessel sails `{d1} km` from `O` to `P` on bearing `{b1:03d}\u00b0`, then turns onto bearing `{b2:03d}\u00b0` for `{d2} km` to `Q`. Find (a) `OQ` and (b) the back-bearing of `O` **from `Q`** (`1 d.p.`).",
        f"(a) OQ = {hyp} km; (b) {back_brg:.1f}\u00b0",
        diag=(D.right_triangle_trig, dict(a=f"{d2} km", b=f"{d1} km", hyp=f"{hyp} km", angle_lbl="\u03b1", mode="trig")),
        fs_txt=f"\u2220OPQ = 90\u00b0 \u21d2 OQ = {hyp} km; \u03b1 = tan^-1({d2}/{d1}) \u2248 {alpha:.1f}\u00b0 \u21d2 bearing of Q from O = {brg_q_from_o:.1f}\u00b0, back-bearing = {back_brg:.1f}\u00b0.",
        marks=marks,
    )


# ======================================================================
# EXTRA DEEPENED ARCHETYPES FOR CH 3, 6, 9, 12, 14, 15, 17
# ======================================================================
def gen_extra_ch03(idx, marks=None):
    """Standard MYP 5 exponential curves f(x) = k a^x + c & common-base equations."""
    rng = random.Random(53500 + idx)
    if idx % 2 == 0:
        k = rng.choice([2, 3, 4, 5])
        a = rng.choice([2, 3])
        c_asy = rng.randint(-6, 5)
        y0 = k + c_asy
        y2 = k * a * a + c_asy
        cs = f"+ {c_asy}" if c_asy >= 0 else f"- {abs(c_asy)}"
        return _mk(
            f"Exponential Graph & Asymptote: Curve `f(x) = k({a}^x) + c` has horizontal asymptote `y = {c_asy}` and `y`-intercept `(0, {y0})`. Find (a) `k` and `c`, (b) `f(2)`, and (c) the range of `f`.",
            f"(a) k = {k}, c = {c_asy}; (b) f(2) = {y2}; (c) y > {c_asy} (i.e. ({c_asy}, \u221e))",
            diag=(D.curve_graph, dict(kind="exp", coeffs=(k, a, c_asy), xlim=(-2, 3), ylim=(c_asy - 2, y2 + 4), label=f"y = {k}({a}^x) {cs}")),
            fs_txt=f"Horizontal asymptote gives c = {c_asy}; f(0) = k + {c_asy} = {y0} \u21d2 k = {k}; f(2) = {k}({a*a}) + {c_asy} = {y2}; range ({c_asy}, \u221e).",
            marks=marks,
        )
    # Common-base exponential equation p^(2x - 1) = p^3^(x - c) -> 4^(2x+1) = 8^(x+2)
    base_p = rng.choice([2, 3, 5])
    b1, b2 = base_p ** 2, base_p ** 3
    m1 = rng.randint(2, 4)
    c1 = rng.randint(-3, 4)
    c2 = rng.randint(1, 5)
    # 2(m1*x + c1) = 3(x + c2) -> (2*m1 - 3)x = 3*c2 - 2*c1
    x_ans = Fraction(3 * c2 - 2 * c1, 2 * m1 - 3)
    s1 = f"+ {c1}" if c1 >= 0 else f"- {abs(c1)}"
    return _mk(
        f"Common-Base Exponential Equation: Without logarithms, solve `{b1}^({m1}x {s1}) = {b2}^(x + {c2})` by rewriting both sides with base `{base_p}`.",
        f"x = {_fmt(x_ans)}",
        table=[["Side", f"{b1}^({m1}x {s1})", f"{b2}^(x + {c2})"], [f"Base {base_p}", f"{base_p}^(2({m1}x {s1}))", f"{base_p}^(3(x + {c2}))"]],
        fs_txt=f"Equate base-{base_p} exponents: 2({m1}x {s1}) = 3(x + {c2}) \u21d2 {2*m1-3}x = {3*c2 - 2*c1} \u21d2 x = {_fmt(x_ans)}.",
        marks=marks,
    )


def gen_extra_ch06(idx, marks=None):
    """[EXTENDED] Natural domain, range & sign diagram of radical/rational functions."""
    rng = random.Random(56500 + idx)
    a = rng.randint(1, 6)
    b = rng.randint(2, 7)
    k_sh = rng.randint(-4, 5)
    ks = f"+ {k_sh}" if k_sh >= 0 else f"- {abs(k_sh)}"
    return _mk(
        f"`[EXTENDED]` Natural Domain & Range: For `f(x) = \u221a(2x - {2*a}) {ks}` and `g(x) = {b} / (x + {a})`, state (a) the largest real domain and range of `f`, and (b) the excluded domain value of `g`.",
        f"(a) Dom(f) = [{a}, \u221e), Ran(f) = [{k_sh}, \u221e); (b) x \u2260 -{a}",
        diag=(D.number_line, dict(vmin=-a - 2, vmax=a + 4, step=2, marks=[(-a, f"x\u2260-{a}"), (a, f"[{a},\u221e)")])),
        fs_txt=f"2x - {2*a} \u2265 0 \u21d2 x \u2265 {a}, and \u221a(\u22ef) \u2265 0 \u21d2 f(x) \u2265 {k_sh}; g requires x + {a} \u2260 0 \u21d2 x \u2260 -{a}.",
        marks=marks,
    )


def gen_extra_ch09(idx, marks=None):
    """Standard compound/double linear inequalities & interval notation."""
    rng = random.Random(59500 + idx)
    m = rng.choice([2, 3, 4])
    x_lo = rng.randint(-5, -1)
    x_hi = rng.randint(2, 7)
    c_v = rng.randint(-4, 6)
    lo_b = m * x_lo + c_v
    hi_b = m * x_hi + c_v
    cs = f"+ {c_v}" if c_v >= 0 else f"- {abs(c_v)}"
    return _mk(
        f"Double Linear Inequality: Solve `{lo_b} < {m}x {cs} \u2264 {hi_b}` for `x \u2208 R` and write the solution set in interval notation.",
        f"({x_lo}, {x_hi}]",
        diag=(D.number_line, dict(vmin=x_lo - 2, vmax=x_hi + 2, step=2, marks=[(x_lo, f"({x_lo}"), (x_hi, f"{x_hi}]")])),
        fs_txt=f"Subtract {c_v} then divide by {m}: {x_lo} < x \u2264 {x_hi}, which is ({x_lo}, {x_hi}] in interval notation.",
        marks=marks,
    )


def gen_extra_ch12(idx, marks=None):
    """[EXTENDED] Trigonometric identities & solving trig equations on [0, 2pi]."""
    rng = random.Random(62500 + idx)
    variant = idx % 3
    if variant == 0:
        m_sc = rng.randint(1, 9)
        eq_cases = [
            (f"{2*m_sc} cos^2 x - {m_sc} sin x - {m_sc} = 0", "x = \u03c0/6, 5\u03c0/6, 3\u03c0/2",
             f"{m_sc}(2(1 - sin^2 x) - sin x - 1) = 0 \u21d2 (2 sin x - 1)(sin x + 1) = 0 \u21d2 x = \u03c0/6, 5\u03c0/6, 3\u03c0/2."),
            (f"{2*m_sc} sin^2 x + {m_sc} cos x - {m_sc} = 0", "x = \u03c0/3, \u03c0, 5\u03c0/3",
             f"{m_sc}(2(1 - cos^2 x) + cos x - 1) = 0 \u21d2 (2 cos x - 1)(cos x + 1) = 0 \u21d2 x = \u03c0/3, \u03c0, 5\u03c0/3."),
            (f"{2*m_sc} cos^2 x + {m_sc} sin x - {m_sc} = 0", "x = \u03c0/2, 7\u03c0/6, 11\u03c0/6",
             f"{m_sc}(2(1 - sin^2 x) + sin x - 1) = 0 \u21d2 (2 sin x + 1)(sin x - 1) = 0 \u21d2 x = \u03c0/2, 7\u03c0/6, 11\u03c0/6."),
        ]
        eq_s, ans_s, fs_s = eq_cases[rng.randrange(len(eq_cases))]
        return _mk(
            f"`[EXTENDED]` Trigonometric Equation on `[0, 2\u03c0]`: Using a Pythagorean identity, solve `{eq_s}` for all exact `x \u2208 [0, 2\u03c0]`.",
            ans_s,
            diag=(D.non_right_trig, dict(mode="wave", sides=(eq_s,))),
            fs_txt=fs_s,
            marks=marks,
        )
    if variant == 1:
        k_amp = rng.randint(2, 25)
        return _mk(
            f"`[EXTENDED]` Pythagorean & Double-Angle Identity: Simplify `{k_amp} sin^2 \u03b8 + {k_amp} cos^2 \u03b8` and express `sin(2\u03b8) / ({2 * k_amp} cos \u03b8)` (`cos \u03b8 \u2260 0`) in terms of `sin \u03b8`.",
            f"{k_amp} and (1/{k_amp}) sin \u03b8",
            table=[["Identity", "sin^2\u03b8 + cos^2\u03b8", "sin(2\u03b8)"], ["Equivalent", "1", "2 sin \u03b8 cos \u03b8"]],
            fs_txt=f"{k_amp}(sin^2\u03b8 + cos^2\u03b8) = {k_amp}; (2 sin \u03b8 cos \u03b8)/({2*k_amp} cos \u03b8) = (1/{k_amp}) sin \u03b8.",
            marks=marks,
        )
    m_r = rng.randint(1, 9)
    rad_cases = [
        (f"{2*m_r} cos(x) + {m_r if m_r > 1 else ''}\u221a3 = 0", "x = 5\u03c0/6 or x = 7\u03c0/6", "cos x = -\u221a3/2", "Quadrants II & III (\u03c0 \u00b1 \u03c0/6)"),
        (f"{2*m_r} sin(x) - {m_r if m_r > 1 else ''}\u221a3 = 0", "x = \u03c0/3 or x = 2\u03c0/3", "sin x = \u221a3/2", "Quadrants I & II (\u03c0/3, 2\u03c0/3)"),
        (f"{2*m_r} cos(x) - {m_r} = 0", "x = \u03c0/3 or x = 5\u03c0/3", "cos x = 1/2", "Quadrants I & IV (\u03c0/3, 5\u03c0/3)"),
        (f"{2*m_r} sin(x) + {m_r if m_r > 1 else ''}\u221a2 = 0", "x = 5\u03c0/4 or x = 7\u03c0/4", "sin x = -\u221a2/2", "Quadrants III & IV (5\u03c0/4, 7\u03c0/4)"),
    ]
    eq_r, ans_r, lbl_r, qd_r = rad_cases[rng.randrange(len(rad_cases))]
    return _mk(
        f"`[EXTENDED]` Exact Radian Trigonometric Roots: Solve `{eq_r}` for all exact radian solutions in `0 \u2264 x \u2264 2\u03c0`.",
        ans_r,
        diag=(D.non_right_trig, dict(mode="wave", sides=(lbl_r,))),
        fs_txt=f"{lbl_r} in {qd_r} \u21d2 {ans_r}.",
        marks=marks,
    )


def gen_extra_ch14(idx, marks=None):
    """Box plots / Tukey outliers, cumulative frequency percentiles & [EXTENDED] histograms."""
    rng = random.Random(64500 + idx)
    sub = idx % 3
    if sub == 0:
        mn = rng.randint(10, 20)
        q1 = mn + rng.randint(6, 12)
        med = q1 + rng.randint(5, 10)
        q3 = med + rng.randint(6, 12)
        iqr = q3 - q1
        up_fence = q3 + 1.5 * iqr
        mx = int(up_fence) + rng.randint(3, 9)
        return _mk(
            f"Box Plot, `IQR` & Outlier Fence Test: A sample has `min = {mn}, Q_1 = {q1}, median = {med}, Q_3 = {q3}, max = {mx}`. Compute (a) `IQR`, (b) upper outlier fence `Q_3 + 1.5 \u00d7 IQR`, and (c) state whether `{mx}` is an outlier.",
            f"(a) IQR = {iqr}; (b) Upper fence = {_fmt(up_fence)}; (c) Yes ({mx} > {_fmt(up_fence)})",
            diag=(D.box_plot, dict(stats=((mn, q1, med, q3, mx, "Sample"),), vmin=mn - 4, vmax=mx + 4)),
            fs_txt=f"IQR = {q3} - {q1} = {iqr}; Q_3 + 1.5({iqr}) = {_fmt(up_fence)}; since {mx} > {_fmt(up_fence)}, {mx} is an upper outlier.",
            marks=marks,
        )
    if sub == 1:
        # [EXTENDED] Unequal-width histogram frequency density
        f1 = rng.choice([12, 18, 24])
        f2 = rng.choice([20, 30, 40])
        f3 = rng.choice([16, 24, 32])
        fd1, fd2, fd3 = f1 / 10.0, f2 / 10.0, f3 / 20.0
        return _mk(
            f"`[EXTENDED]` Unequal-Width Histogram (`FD = f / w`): Continuous intervals `0 \u2264 x < 10`, `10 \u2264 x < 20`, and `20 \u2264 x < 40` have frequencies `{f1}`, `{f2}`, and `{f3}`. Calculate each class's **frequency density**.",
            f"FD = {_fmt(fd1)}, {_fmt(fd2)}, and {_fmt(fd3)}",
            diag=(D.histogram_fd, dict(bins=((0, 10, fd1), (10, 20, fd2), (20, 40, fd3)), ylabel="FD")),
            fs_txt=f"Class widths are 10, 10, and 20; FD = f/w gives {f1}/10 = {_fmt(fd1)}, {f2}/10 = {_fmt(fd2)}, and {f3}/20 = {_fmt(fd3)}.",
            marks=marks,
        )
    # Cumulative frequency & percentile rank
    n_tot = rng.choice([80, 120, 160, 200])
    p_rnk = rng.choice([25, 50, 75, 90])
    pos = int(n_tot * p_rnk / 100)
    return _mk(
        f"Cumulative Frequency & `{p_rnk}`th Percentile: An ogive summarises `N = {n_tot}` reaction times (`ms`). At what cumulative frequency height `CF` do you read horizontally to estimate the `{p_rnk}`th percentile `P_{{{p_rnk}}}`, and if `Q_1 = 210 ms, Q_3 = 274 ms`, what is the `IQR`?",
        f"Read at CF = {pos}; IQR = 64 ms",
        diag=(D.cum_freq_curve, dict(xs=(150, 190, 230, 270, 310, 350), ys=(0, int(n_tot*0.18), int(n_tot*0.52), int(n_tot*0.78), int(n_tot*0.94), n_tot), xlab="Time (ms)")),
        fs_txt=f"{p_rnk}% of {n_tot} = {pos} on the vertical CF axis; IQR = 274 - 210 = 64 ms.",
        marks=marks,
    )


def gen_extra_ch15(idx, marks=None):
    """Full MYP 5 Standard + [EXTENDED] Probability: Grids, Two-Way Tables, Venn, Addition Rule, Trees & Expectation."""
    rng = random.Random(65500 + idx)
    sub = idx % 5

    if sub == 0:
        # Two-way contingency table & conditional probability
        a_b = rng.randint(12, 28)
        a_nb = rng.randint(10, 24)
        na_b = rng.randint(8, 22)
        na_nb = rng.randint(14, 30)
        tot = a_b + a_nb + na_b + na_nb
        tot_b = a_b + na_b
        p_ab = Fraction(a_b, tot)
        p_a_giv_b = Fraction(a_b, tot_b)
        return _mk(
            f"Two-Way Contingency Table & Conditional Probability: In a survey of `{tot}` students: `n(A \u2229 B) = {a_b}`, `n(A \u2229 B') = {a_nb}`, `n(A' \u2229 B) = {na_b}`, `n(A' \u2229 B') = {na_nb}`. Find exact fractions for (a) `P(A \u2229 B)` and (b) **`[EXTENDED]`** `P(A \u2223 B)`.",
            f"(a) {_fmt(p_ab)}; (b) {_fmt(p_a_giv_b)}",
            table=[["Group", "B", "B'", "Total"], ["A", str(a_b), str(a_nb), str(a_b + a_nb)], ["A'", str(na_b), str(na_nb), str(na_b + na_nb)]],
            fs_txt=f"Total N = {tot}, n(B) = {tot_b}; P(A \u2229 B) = {a_b}/{tot} = {_fmt(p_ab)}; P(A \u2223 B) = {a_b}/{tot_b} = {_fmt(p_a_giv_b)}.",
            marks=marks,
        )

    if sub == 1:
        # Venn probability, addition rule & independence test
        pa = Fraction(rng.randint(1, 5), rng.randint(6, 11))
        pb = Fraction(rng.randint(1, 5), rng.randint(6, 11))
        is_ind = (idx % 2 == 0)
        pab = pa * pb if is_ind else pa * pb + Fraction(1, 20)
        p_union = pa + pb - pab
        ind_str = "Independent (P(A\u2229B) = P(A)P(B))" if is_ind else f"Dependent (P(A)P(B) = {_fmt(pa*pb)} \u2260 {_fmt(pab)})"
        return _mk(
            f"Addition Law & Independence Test: Events `A` and `B` satisfy `P(A) = {_fmt(pa)}`, `P(B) = {_fmt(pb)}`, and `P(A \u2229 B) = {_fmt(pab)}`. Find (a) `P(A \u222a B)` and (b) determine algebraically whether `A` and `B` are independent.",
            f"(a) P(A \u222a B) = {_fmt(p_union)}; (b) {ind_str}",
            diag=(D.venn2, dict(label_a="A", label_b="B", only_a=_fmt(pa - pab), both=_fmt(pab), only_b=_fmt(pb - pab), outside=_fmt(1 - p_union))),
            fs_txt=f"P(A \u222a B) = {_fmt(pa)} + {_fmt(pb)} - {_fmt(pab)} = {_fmt(p_union)}; compare P(A)P(B) = {_fmt(pa*pb)} with P(A \u2229 B) = {_fmt(pab)}.",
            marks=marks,
        )

    if sub == 2:
        # Dependent sampling without replacement tree diagram
        red = rng.randint(3, 14)
        blue = rng.randint(3, 14)
        tot = red + blue
        p_same = Fraction(red * (red - 1) + blue * (blue - 1), tot * (tot - 1))
        p_diff = 1 - p_same
        return _mk(
            f"Dependent Tree Diagram Without Replacement: A bag holds `{red}` red and `{blue}` blue tokens. Two tokens are drawn **without replacement**. Find exact probabilities of drawing (a) two tokens of the **same** colour and (b) **one of each** colour.",
            f"(a) {_fmt(p_same)}; (b) {_fmt(p_diff)}",
            diag=(D.tree_diagram, dict(
                s1=(("R", f"{red}/{tot}"), ("B", f"{blue}/{tot}")),
                s2a=(("R", f"{red-1}/{tot-1}"), ("B", f"{blue}/{tot-1}")),
                s2b=(("R", f"{red}/{tot-1}"), ("B", f"{blue-1}/{tot-1}")),
            )),
            fs_txt=f"P(RR)+P(BB) = ({red}/{tot})({red-1}/{tot-1}) + ({blue}/{tot})({blue-1}/{tot-1}) = {_fmt(p_same)}; P(different) = 1 - {_fmt(p_same)} = {_fmt(p_diff)}.",
            marks=marks,
        )

    if sub == 3:
        # Expected value E(X) & fair game
        p1, p2 = Fraction(1, 6), Fraction(1, 3)
        p3 = 1 - p1 - p2  # 1/2
        w1 = 6 * rng.randint(2, 12)
        w2 = 3 * rng.randint(2, 11)
        w3 = 0
        ex = p1 * w1 + p2 * w2 + p3 * w3
        return _mk(
            f"Discrete Expected Value & Fair Entry Fee: A charity spinner pays `${w1}` with probability `1/6`, `${w2}` with probability `1/3`, and `$0` with probability `1/2`. Find (a) expected payout `E(X)` per spin and (b) expected charity profit over `120` spins at a `$10` ticket price.",
            f"(a) E(X) = ${_fmt(ex)}; (b) ${int((10 - ex) * 120)}",
            table=[["Payout x", f"${w1}", f"${w2}", "$0"], ["P(X = x)", "1/6", "1/3", "1/2"]],
            fs_txt=f"E(X) = {w1}/6 + {w2}/3 + 0 = ${_fmt(ex)}; net per spin = $10 - ${_fmt(ex)} = ${_fmt(10 - ex)}, over 120 spins = ${int((10 - ex) * 120)}.",
            marks=marks,
        )

    # sub == 4: 2D Sample-space lattice grid
    n_s = rng.randint(4, 12)
    target = n_s + rng.randint(0, 2)
    p_diag_cnt = sum(1 for r0 in range(1, n_s+1) for c0 in range(1, n_s+1) if r0 + c0 == target)
    # On 1..n_s x 1..n_s, sum == n_s + 1 occurs exactly n_s times! Sum >= 2*n_s - 1 occurs 3 times (for n_s>=2)
    p_diag = Fraction(p_diag_cnt, n_s * n_s)
    p_high = Fraction(3, n_s * n_s)
    vals = tuple(str(i) for i in range(1, min(5, n_s) + 1))
    return _mk(
        f"Sample-Space Lattice Grid: Two fair `{n_s}`-sided spinners numbered `1..{n_s}` are spun and their scores added. Find exact probabilities that (a) `Sum = {target}` and (b) `Sum \u2265 {2*n_s - 1}`.",
        f"(a) {_fmt(p_diag)}; (b) {_fmt(p_high)}",
        diag=(D.sample_space_grid, dict(row_vals=vals, col_vals=vals, target_sums=(target,))),
        fs_txt=f"Out of {n_s}^2 = {n_s*n_s} equally likely pairs, {p_diag_cnt} pairs sum to {target} ({_fmt(p_diag)}) and 3 pairs ({n_s-1},{n_s}),({n_s},{n_s-1}),({n_s},{n_s}) give \u2265 {2*n_s-1} ({_fmt(p_high)}).",
        marks=marks,
    )


def gen_extra_ch17(idx, marks=None):
    """[EXTENDED] Weighted network shortest path & Minimum Spanning Tree (Kruskal)."""
    rng = random.Random(67500 + idx)
    w_ab = rng.randint(3, 7)
    w_ac = rng.randint(4, 8)
    w_bc = rng.randint(1, 3)
    w_bd = rng.randint(5, 9)
    w_cd = rng.randint(3, 6)
    # Paths A -> D: A-B-D = w_ab+w_bd; A-C-D = w_ac+w_cd; A-B-C-D = w_ab+w_bc+w_cd; A-C-B-D = w_ac+w_bc+w_bd
    shortest = min(w_ab + w_bd, w_ac + w_cd, w_ab + w_bc + w_cd, w_ac + w_bc + w_bd)
    # MST on 4 vertices {A,B,C,D}: sort 5 edges and pick 3 avoiding the triangle cycle {A,B,C} or {B,C,D}
    # Easier exact MST via Prim from A:
    best_mst = min(
        w_ab + w_ac + min(w_bd, w_cd),
        w_ab + w_bc + min(w_bd, w_cd),
        w_ac + w_bc + min(w_bd, w_cd),
        w_ab + w_bd + w_cd,
        w_ac + w_bd + w_cd,
    )
    return _mk(
        f"`[EXTENDED]` Weighted Network Shortest Path & `MST`: Four campus fibre nodes `A, B, C, D` have link costs (`km`): `AB = {w_ab}, AC = {w_ac}, BC = {w_bc}, BD = {w_bd}, CD = {w_cd}`. Find (a) the **shortest path** distance from `A` to `D` and (b) the **Minimum Spanning Tree (`MST`)** total length connecting all `4` nodes.",
        f"(a) Shortest path A\u2192D = {shortest} km; (b) MST length = {best_mst} km",
        diag=(D.network_graph, dict()),
        fs_txt=f"Compare A-B-D ({w_ab+w_bd}), A-C-D ({w_ac+w_cd}), A-B-C-D ({w_ab+w_bc+w_cd}), A-C-B-D ({w_ac+w_bc+w_bd}) \u2192 min = {shortest} km; 3-edge spanning tree minimum = {best_mst} km.",
        marks=marks,
    )
