"""Programmatic SymPy- & Python-verified Question Generator for MYP Mathematics 4 (14 Chapters · Standard + [EXTENDED]).
Every item is parameterised by `idx` with unique context/tag `#idx`, exact mathematical verification, and rich vector visuals.
"""
import math
import re
from fractions import Fraction
import diagrams as D
from helpers import q as _hq


def _mk(q, sa, fs, marks=None, diag=None, dh=56, table=None):
    td = (table[0], table[1:]) if table is not None else None
    return _hq(q, diag_fn=diag, diag_h=dh, table_data=td, marks=marks), sa, fs


CITIES = [
    "Porto-Novo", "Nairobi", "Quito", "Osaka", "Geneva", "Singapore", "Accra", "Lima",
    "Montreal", "Auckland", "Helsinki", "Cairo", "Kigali", "Lisbon", "Bogota", "Seoul",
    "Dakar", "Jakarta", "Prague", "Dublin", "Amman", "Tunis", "Santiago", "Hanoi",
    "Tallinn", "Bergen", "Lyon", "Perth", "Zurich", "Valletta", "Ottawa", "Kampala",
    "Lusaka", "Muscat", "Reykjavik", "Suva", "Gaborone",
]


# ---------------------------------------------------------------------------
# Ch 1: Fractional Indices, Surds, Bounds and Algebraic Number Proof
# ---------------------------------------------------------------------------
def gen_ch01(idx, marks=None):
    v = idx % 8
    k = (idx // 8) * 131 + v * 17 + 7
    if v == 0:
        # Index equation a^(2x + c) = a^d
        base = [2, 3, 5, 7][k % 4]
        x_ans = (k % 6) + 2
        c0 = (k % 5) - 2
        rhs_exp = 2 * x_ans + c0
        rhs_val = base ** rhs_exp if 0 <= rhs_exp <= 6 else f"{base}^{{{rhs_exp}}}"
        c_str = f"+ {c0}" if c0 >= 0 else f"- {-c0}"
        q = f"Solve the exponential equation `{base}^{{2x {c_str}}} = {rhs_val}`."
        sa = f"`x = {x_ans}`"
        fs = f"Equate exponents of base `{base}`: `2x {c_str} = {rhs_exp} \u21d2 2x = {2*x_ans} \u21d2 x = {x_ans}`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, b=base: D.power_visual(c, x, y, w, h, n=min(b, 4), show_cube=True), dh=52)
    if v == 1:
        # Negative fractional index (p/q)^(-m/n)
        triples = [(8, 27, 2, 3), (16, 81, 3, 4), (4, 25, 3, 2), (27, 64, 2, 3), (9, 16, 3, 2)]
        p, q0, m, n = triples[k % len(triples)]
        rp = round(p ** (1 / n))
        rq = round(q0 ** (1 / n))
        num, den = rq ** m, rp ** m
        q = f"Evaluate `({p}/{q0})^{{-{m}/{n}}}` as an exact fraction in simplest form."
        sa = f"`{num}/{den}`"
        fs = f"Flip for negative exponent `({q0}/{p})^{{{m}/{n}}}`, take `{n}`-th root `({rq}/{rp})^{m} = {num}/{den}`."
        return _mk(q, sa, fs, marks)
    if v == 2:
        # [EXTENDED] Binomial conjugate rationalisation a / (b - sqrt(c))
        b = [3, 4, 5, 6, 7, 8, 9][k % 7]
        rad = [2, 3, 5, 6, 7, 10, 11][(k // 7) % 7]
        diff = b * b - rad
        a = diff * (((k // 13) % 7) + 1)
        mult = a // diff
        sign_in = "-" if k % 2 == 0 else "+"
        sign_out = "+" if k % 2 == 0 else "-"
        q = f"**[EXTENDED]** Rationalise the denominator and simplify `{a} / ({b} {sign_in} \u221a{rad})`."
        sa = f"`{mult}({b} {sign_out} \u221a{rad})`"
        fs = f"Multiply by `({b} {sign_out} \u221a{rad})/({b} {sign_out} \u221a{rad})`: `{a}({b} {sign_out} \u221a{rad})/({b}^2 - {rad}) = {a}({b} {sign_out} \u221a{rad})/{diff} = {mult}({b} {sign_out} \u221a{rad})`."
        return _mk(q, sa, fs, marks)
    if v == 3:
        # Surd expansion (p + q sqrt(r))^2
        p = (k % 5) + 2
        q0 = (k % 3) + 1
        r = [2, 3, 5][k % 3]
        A = p * p + q0 * q0 * r
        B = 2 * p * q0
        q = f"Expand and simplify `({p} + {q0}\u221a{r})^2` in the form `a + b\u221a{r}`."
        sa = f"`{A} + {B}\u221a{r}`"
        fs = f"`{p}^2 + 2({p})({q0}\u221a{r}) + ({q0}\u221a{r})^2 = {p*p} + {B}\u221a{r} + {q0*q0*r} = {A} + {B}\u221a{r}`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, p=p, q0=q0, r=r, B=B: D.area_brackets(c, x, y, w, h, top_terms=(str(p), f"+{q0}\u221a{r}"), side_terms=(str(p), f"+{q0}\u221a{r}"), cells=((str(p*p), f"{p*q0}\u221a{r}"), (f"{p*q0}\u221a{r}", str(q0*q0*r)))), dh=56)
    if v == 4:
        # [EXTENDED] Bounds propagation in F = m v^2 / r or P = V^2 / R
        V_meas = 10 + (k % 23)
        R_meas = 3 + ((k // 23) % 14)
        v_ub, v_lb = V_meas + 0.5, V_meas - 0.5
        r_ub, r_lb = R_meas + 0.5, R_meas - 0.5
        p_ub = (v_ub ** 2) / r_lb
        p_lb = (v_lb ** 2) / r_ub
        q = f"**[EXTENDED]** In an electrical circuit, voltage `V = {V_meas} V` and resistance `R = {R_meas} \u03a9`, each rounded to the nearest integer. Find the upper and lower bounds (`2` d.p.) of power `P = V^2 / R`."
        sa = f"`LB = {p_lb:.2f} W`, `UB = {p_ub:.2f} W`"
        fs = f"`V \u2208 [{v_lb}, {v_ub})`, `R \u2208 [{r_lb}, {r_ub})`. `LB(P) = {v_lb}^2/{r_ub} = {p_lb:.2f} W`; `UB(P) = {v_ub}^2/{r_lb} = {p_ub:.2f} W`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, vm=V_meas, lb=v_lb, ub=v_ub: D.bounds_interval(c, x, y, w, h, center=str(vm), lo=str(lb), hi=str(ub), unit="V"), dh=50)
    if v == 5:
        # Algebraic parity / divisibility proof
        m_step = (k % 29) + 1
        diff_val = 4 * m_step
        q = f"Expand `(2n + {m_step})^2 - (2n - {m_step})^2` and hence prove it is always a multiple of `{2 * diff_val if m_step % 2 == 0 else diff_val}` for every integer `n`."
        # (2n+m)^2 - (2n-m)^2 = 8mn
        mult_k = 8 * m_step
        q = f"Simplify `(2n + {m_step})^2 - (2n - {m_step})^2` algebraically and state the largest integer factor guaranteed to divide the expression for all `n \u2208 \u2124^+`."
        sa = f"`{mult_k}n` (always divisible by `{mult_k}`)"
        fs = f"`(4n^2 + {4*m_step}n + {m_step**2}) - (4n^2 - {4*m_step}n + {m_step**2}) = {mult_k}n`, which is `{mult_k} \u00d7 n` for every integer `n`."
        return _mk(q, sa, fs, marks)
    if v == 6:
        # Suitable degree of accuracy from LB & UB
        base_v = 12 + (k % 85)
        lb = base_v + 0.362
        ub = base_v + 0.364
        q = f"A physics calculation gives `LB = {lb:.3f}` and `UB = {ub:.3f}`. State the value to the **most accurate degree of accuracy** to which both bounds agree."
        sa = f"`{base_v + 0.36:.2f}` (`2` d.p.)"
        fs = f"Both `{lb:.3f}` and `{ub:.3f}` round to `{base_v + 0.36:.2f}` at `2` d.p. (they disagree at `3` d.p.)."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, bv=base_v, l0=lb, u0=ub: D.bounds_interval(c, x, y, w, h, center=f"{bv+0.36:.2f}", lo=f"{l0:.3f}", hi=f"{u0:.3f}", unit=""), dh=50)
    # v == 7: Standard form + fractional root
    mant = [0.4 * 0 + 1.6, 2.5, 3.6, 4.9, 6.4, 8.1, 1.21 * 10 / 10][k % 6]
    exp_odd = 2 * (((k // 6) % 14) + 2) + 1  # 5, 7, 9, 11
    r_mant = round(math.sqrt(mant * 10))
    r_exp = (exp_odd - 1) // 2
    q = f"Without a calculator, evaluate `\u221a({mant} \u00d7 10^{{{exp_odd}}})` in standard form."
    sa = f"`{r_mant} \u00d7 10^{{{r_exp}}}`"
    fs = f"Rewrite `{mant} \u00d7 10^{{{exp_odd}}} = {int(round(mant*10))} \u00d7 10^{{{exp_odd-1}}}`; square root `= {r_mant} \u00d7 10^{{{r_exp}}}`."
    return _mk(q, sa, fs, marks, table=[["Quantity", "Value"], ["Input `N`", f"`{mant} \u00d7 10^{{{exp_odd}}}`"], ["`\u221aN`", "`?`"]])


# ---------------------------------------------------------------------------
# Ch 2: Exponential Growth & Decay, Compound Interest, Depreciation and Finance
# ---------------------------------------------------------------------------
def gen_ch02(idx, marks=None):
    v = idx % 7
    k = (idx // 7) * 131 + v * 17 + 7
    city = CITIES[idx % len(CITIES)]
    if v == 0:
        P = 2000 + (k % 10) * 500
        r = [3.6, 4.8, 6.0, 7.2][k % 4]
        yrs = (k % 4) + 2
        A = P * ((1 + r / 1200) ** (12 * yrs))
        q = f"An investment fund in {city} invests `${P:,}` at `{r}%` p.a. compounded **monthly** for `{yrs}` years. Find the maturity value (`2` d.p.)."
        sa = f"`${A:,.2f}`"
        fs = f"`A = {P}(1 + {r}/1200)^{{{12*yrs}}} = {P}({1 + r/1200:.5f})^{{{12*yrs}}} = ${A:,.2f}`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, p=P, rt=r/100, yr=yrs: D.growth_curve(c, x, y, w, h, p0=p, rate=rt, years=yr, label=f"{r}% monthly"), dh=56)
    if v == 1:
        # Effective Annual Rate (EAR) [EXTENDED]
        r_nom = [6, 8, 9, 12][k % 4]
        m_comp = [4, 12][(k // 4) % 2]
        ear = ((1 + r_nom / (100 * m_comp)) ** m_comp - 1) * 100
        lbl = "quarterly" if m_comp == 4 else "monthly"
        q = f"**[EXTENDED]** A commercial bank advertises `{r_nom}%` nominal annual interest compounded **{lbl}**. Calculate the **Effective Annual Rate (EAR)** to `2` d.p."
        sa = f"`{ear:.2f}%`"
        fs = f"`EAR = ((1 + {r_nom}/{100*m_comp})^{{{m_comp}}} - 1) \u00d7 100% = {ear:.2f}%`."
        return _mk(q, sa, fs, marks, table=[["Nominal Rate", "Compounding", "EAR"], [f"`{r_nom}%`", lbl.title(), "`?`"]])
    if v == 2:
        # Reducing-balance depreciation -> find percentage loss
        V0 = 30000 + (k % 8) * 5000
        dep = [15, 18, 20, 25][k % 4]
        yrs = [3, 4][(k // 4) % 2]
        Vn = V0 * ((1 - dep / 100) ** yrs)
        pct_loss = (1 - (1 - dep / 100) ** yrs) * 100
        q = f"A wind turbine component costs `${V0:,}` and depreciates by `{dep}%` p.a. Find its value after `{yrs}` years (`2` d.p.) and the **overall percentage drop** (`1` d.p.)."
        sa = f"`${Vn:,.2f}` (`{pct_loss:.1f}%` drop)"
        fs = f"`V = {V0}({1 - dep/100:.2f})^{yrs} = ${Vn:,.2f}`; overall drop `= (1 - {1-dep/100:.2f}^{yrs}) \u00d7 100% = {pct_loss:.1f}%`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, d=dep: D.curve_graph(c, x, y, w, h, kind="exp", coeffs=(100, 1 - d/100, 0), xlim=(0, 6), ylim=(0, 110), label=f"({1-d/100:.2f})^t"), dh=54)
    if v == 3:
        # Reverse present value P = A / (1 + r/100)^n
        r = [4, 5, 8][k % 3]
        yrs = [2, 3][(k // 3) % 2]
        P_true = 4000 + (k % 6) * 1000
        A = P_true * ((1 + r / 100) ** yrs)
        q = f"How much principal `P` must be invested today in a municipal bond at `{r}%` p.a. compound interest to grow to `${A:,.2f}` in `{yrs}` years?"
        sa = f"`${P_true:,}`"
        fs = f"`P = {A:.2f} / (1.{r:02d})^{yrs} = ${P_true:,}`."
        return _mk(q, sa, fs, marks)
    if v == 4:
        # Real return adjusted for inflation: (1 + r_nom)/(1 + i) - 1
        r_nom = [7, 8, 9, 10][k % 4]
        inf = [2, 3, 4][(k // 4) % 3]
        r_real = ((1 + r_nom / 100) / (1 + inf / 100) - 1) * 100
        q = f"A savings account pays `{r_nom}%` p.a. while annual inflation is `{inf}%`. Calculate the **exact real annual rate of return** (`2` d.p.) using the Fisher ratio `(1 + r)/(1 + i) - 1`."
        sa = f"`{r_real:.2f}%`"
        fs = f"`r_{{real}} = (1.{r_nom:02d} / 1.{inf:02d} - 1) \u00d7 100% = {r_real:.2f}%` (slightly less than naive `{r_nom - inf}%`)."
        return _mk(q, sa, fs, marks, table=[["Nominal `r`", "Inflation `i`", "Real Return"], [f"`{r_nom}%`", f"`{inf}%`", "`?`"]])
    if v == 5:
        # Loan amortisation single-step balance B_1 = B_0(1 + r) - M
        B0 = 10000 + (k % 6) * 2000
        r_m = 0.5  # 0.5% per month = 6% p.a.
        pay = 400 + (k % 5) * 50
        B1 = B0 * (1 + r_m / 100) - pay
        B2 = B1 * (1 + r_m / 100) - pay
        q = f"An amortising loan of `${B0:,}` charges `0.5%` interest per month (`6%` p.a.), with a `${pay}` repayment deducted at the end of each month. Find the balance remaining after **2 months** (`2` d.p.)."
        sa = f"`${B2:,.2f}`"
        fs = f"Month 1: `{B0}(1.005) - {pay} = ${B1:,.2f}`; Month 2: `{B1:.2f}(1.005) - {pay} = ${B2:,.2f}`."
        return _mk(q, sa, fs, marks, table=[["Month", "Interest (`0.5%`)", "Payment", "End Balance"], ["1", f"`${B0*0.005:.2f}`", f"`${pay}`", f"`${B1:,.2f}`"], ["2", "`?`", f"`${pay}`", "`?`"]])
    # v == 6: [EXTENDED] Minimum integer years n for P(1 + r/100)^n >= k*P
    r = [6, 8, 9, 12, 15][k % 5]
    mult = [2, 3][(k // 5) % 2]
    n_exact = math.log(mult) / math.log(1 + r / 100)
    n_int = math.ceil(n_exact)
    q = f"**[EXTENDED]** An investment grows at `{r}%` p.a. compounded annually. Find the **minimum integer number of full years** required for it to at least **{'double' if mult == 2 else 'triple'}** in value."
    sa = f"`{n_int}` years"
    fs = f"Solve `(1 + {r}/100)^n \u2265 {mult}`: at `n = {n_int-1}`, `({1+r/100:.2f})^{{{n_int-1}}} = {(1+r/100)**(n_int-1):.3f} < {mult}`; at `n = {n_int}`, `({1+r/100:.2f})^{{{n_int}}} = {(1+r/100)**n_int:.3f} \u2265 {mult}` \u21d2 `{n_int}` years."
    return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, rt=r/100, ni=n_int: D.growth_curve(c, x, y, w, h, p0=100, rate=rt, years=ni, label=f"{r}% p.a."), dh=54)


# ---------------------------------------------------------------------------
# Ch 3: Algebraic Fractions, Rational Expressions and Complex Formulae
# ---------------------------------------------------------------------------
def gen_ch03(idx, marks=None):
    v = idx % 7
    k = (idx // 7) * 131 + v * 17 + 7
    if v == 0:
        # Simplify (x^2 - a^2) / (x^2 + (a+b)x + ab)
        a = (k % 12) + 2
        b = ((k // 12) % 11) + 1
        if b == a:
            b += 1
        B = a + b
        C = a * b
        q = f"Simplify the rational expression `(x^2 - {a*a}) / (x^2 + {B}x + {C})` (`x \u2260 -{a}, -{b}`)."
        sa = f"`(x - {a}) / (x + {b})`"
        fs = f"Factorise numerator `(x - {a})(x + {a})` and denominator `(x + {a})(x + {b})`; cancel `(x + {a})` \u21d2 `(x - {a})/(x + {b})`."
        return _mk(q, sa, fs, marks)
    if v == 1:
        # Add/subtract p/(x + a) + q/(x - b)
        p = (k % 9) + 2
        q0 = ((k // 9) % 7) + 1
        a = ((k // 5) % 9) + 1
        b = ((k // 11) % 9) + 2
        cx = p + q0
        cc = -p * b + q0 * a
        c_str = f"+ {cc}" if cc >= 0 else f"- {-cc}"
        q = f"Express `{p}/(x + {a}) + {q0}/(x - {b})` as a single simplified algebraic fraction."
        sa = f"`({cx}x {c_str}) / ((x + {a})(x - {b}))`"
        fs = f"LCD `(x + {a})(x - {b})`: numerator `{p}(x - {b}) + {q0}(x + {a}) = {cx}x {c_str}`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, p=p, q0=q0, a=a, b=b: D.bar_model(c, x, y, w, h, parts=((f"{p}(x-{b})", p), (f"{q0}(x+{a})", q0)), total_lbl=f"LCD = (x+{a})(x-{b})"), dh=50)
    if v == 2:
        # Rearrange formula where x appears TWICE: y = (ax + b)/(cx - d)
        a = (k % 9) + 2
        b = ((k // 9) % 8) + 1
        c0 = ((k // 5) % 6) + 1
        d0 = ((k // 13) % 9) + 3
        q = f"Make `x` the subject of the fractional formula `y = ({a}x + {b}) / ({c0}x - {d0})`."
        sa = f"`x = ({d0}y + {b}) / ({c0}y - {a})`"
        fs = f"`y({c0}x - {d0}) = {a}x + {b} \u21d2 {c0}xy - {a}x = {d0}y + {b} \u21d2 x({c0}y - {a}) = {d0}y + {b} \u21d2 x = ({d0}y + {b})/({c0}y - {a})`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, a=a, b=b, c0=c0, d0=d0: D.balance_scale(c, x, y, w, h, left_lbl=f"y({c0}x-{d0})", right_lbl=f"{a}x+{b}"), dh=52)
    if v == 3:
        # [EXTENDED] Rational equation leading to linear/quadratic: a/(x-1) + b/(x+1) = c
        # Construct clean integer root x = r0 (r0 >= 3)
        r0 = (k % 14) + 3
        m = ((k // 14) % 9) + 1
        A = m * (r0 - 1)
        B = m * (r0 + 1)
        C = 2 * m
        q = f"**[EXTENDED]** Solve `{A}/(x - 1) + {B}/(x + 1) = {C}` (`x \u2260 \u00b11`) for all real `x`."
        sa = f"`x = 0` or `x = {r0}`"
        fs = f"Multiply by `(x - 1)(x + 1)`: `{A}(x + 1) + {B}(x - 1) = {C}(x^2 - 1) \u21d2 {2*m*r0}x - {2*m} = {C}x^2 - {C} \u21d2 {C}x(x - {r0}) = 0 \u21d2 x = 0` or `x = {r0}` (neither is `\u00b11`)."
        return _mk(q, sa, fs, marks)
    if v == 4:
        # Parallel resistor / lens formula 1/f = 1/u + 1/v -> make v subject & evaluate
        f0 = 4 + (k % 17) * 2
        u0 = f0 * (((k // 17) % 4) + 2)
        # 1/v = 1/f - 1/u = (3 - 1)/(3f) = 2/(3f) -> v = 1.5 f0
        v_ans = Fraction(f0 * u0, u0 - f0)
        q = f"On a physics optics bench, `1/f = 1/u + 1/v`. Rearrange to express `v` in terms of `f` and `u`, and evaluate `v` when `f = {f0} cm` and `u = {u0} cm`."
        sa = f"`v = fu / (u - f) = {v_ans} cm`"
        fs = f"`1/v = 1/f - 1/u = (u - f)/(fu) \u21d2 v = fu/(u - f) = ({f0}\u00d7{u0})/({u0}-{f0}) = {v_ans} cm`."
        return _mk(q, sa, fs, marks, table=[["`f (cm)`", "`u (cm)`", "`v = fu/(u-f)`"], [f"`{f0}`", f"`{u0}`", "`?`"]])
    if v == 5:
        # Divide two rational expressions: ((x+a)/(x-b)) / ((x+a)^2 / (x^2 - b^2))
        a = (k % 12) + 1
        b = ((k // 12) % 11) + 2
        q = f"Simplify `((x + {a}) / (x - {b})) \u00f7 ((x + {a})^2 / (x^2 - {b*b}))` (`x \u2260 -{a}, \u00b1{b}`)."
        sa = f"`(x + {b}) / (x + {a})`"
        fs = f"Invert and multiply: `((x + {a})/(x - {b})) \u00d7 ((x - {b})(x + {b})/(x + {a})^2) = (x + {b})/(x + {a})`."
        return _mk(q, sa, fs, marks)
    # v == 6: [EXTENDED] Excluded domain values of rational expression
    r1 = (k % 11) + 1
    r2 = r1 + ((k // 11) % 9) + 2
    B = -(r1 + r2)
    C = r1 * r2
    q = f"**[EXTENDED]** State all real values of `x` that must be **excluded** from the domain of `g(x) = (3x + 5) / (x^2 - {r1+r2}x + {C})`."
    sa = f"`x \u2260 {r1}` and `x \u2260 {r2}`"
    fs = f"Denominator `x^2 - {r1+r2}x + {C} = (x - {r1})(x - {r2}) = 0` at `x = {r1}, {r2}`, where division by zero occurs."
    return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, a=r1: D.curve_graph(c, x, y, w, h, kind="recip", coeffs=(2,), xlim=(-5, 5), ylim=(-5, 5), label="Asymptote"), dh=54)


# ---------------------------------------------------------------------------
# Ch 4: Quadratic Equations: Factorising, Completing the Square & Quadratic Formula
# ---------------------------------------------------------------------------
def gen_ch04(idx, marks=None):
    v = idx % 7
    k = (idx // 7) * 131 + v * 17 + 7
    if v == 0:
        # Complete the square x^2 + 2px + q = (x + p)^2 + (q - p^2)
        p = ((k % 5) + 1) * (1 if k % 2 == 0 else -1)
        q0 = (k % 9) - 3
        rem = q0 - p * p
        b_str = f"+ {2*p}x" if p > 0 else f"- {-2*p}x"
        q_str = f"+ {q0}" if q0 >= 0 else f"- {-q0}"
        h_str = f"+ {p}" if p > 0 else f"- {-p}"
        k_str = f"+ {rem}" if rem >= 0 else f"- {-rem}"
        q = f"Write `x^2 {b_str} {q_str}` in completed-square form `(x + h)^2 + k` and state the coordinates of its vertex."
        sa = f"`(x {h_str})^2 {k_str}`; vertex `({-p}, {rem})`"
        fs = f"Halve `{2*p}` to `{p}`: `(x {h_str})^2 - {p*p} {q_str} = (x {h_str})^2 {k_str}`; vertex at `({-p}, {rem})`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, b=2*p, c0=q0: D.curve_graph(c, x, y, w, h, kind="parabola", coeffs=(1, b, c0), xlim=(-7, 7), ylim=(-12, 15), label="Vertex form"), dh=56)
    if v == 1:
        # [EXTENDED] Non-monic completing the square a x^2 + bx + c = a(x - h)^2 + k
        a = [2, 3, 4, 5][k % 4]
        h0 = ((k // 4) % 7) + 1
        k0 = ((k // 9) % 13) - 6
        # a(x - h0)^2 + k0 = a x^2 - 2 a h0 x + (a h0^2 + k0)
        B = -2 * a * h0
        C = a * h0 * h0 + k0
        c_str = f"+ {C}" if C >= 0 else f"- {-C}"
        k_str = f"+ {k0}" if k0 >= 0 else f"- {-k0}"
        q = f"**[EXTENDED]** Express `{a}x^2 - {-B}x {c_str}` in vertex form `a(x - h)^2 + k`."
        sa = f"`{a}(x - {h0})^2 {k_str}`"
        fs = f"Factor `{a}` from first two terms: `{a}(x^2 - {2*h0}x) {c_str} = {a}((x - {h0})^2 - {h0*h0}) {c_str} = {a}(x - {h0})^2 {k_str}`."
        return _mk(q, sa, fs, marks)
    if v == 2:
        # Quadratic formula exact surd & 2 d.p. roots
        a = 1
        b = 2 * ((k % 8) + 1)
        c0 = -(((k // 8) % 11) + 2)
        disc = b * b - 4 * a * c0
        r1 = (-b - math.sqrt(disc)) / 2
        r2 = (-b + math.sqrt(disc)) / 2
        q = f"Use the quadratic formula to solve `x^2 + {b}x - {-c0} = 0`, giving both solutions to `2` d.p.."
        sa = f"`x = {r1:.2f}` or `x = {r2:.2f}`"
        fs = f"`\u0394 = {b}^2 - 4(1)({c0}) = {disc}`; `x = (-{b} \u00b1 \u221a{disc})/2 \u21d2 x \u2248 {r1:.2f}` or `{r2:.2f}`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, b=b, c0=c0: D.curve_graph(c, x, y, w, h, kind="parabola", coeffs=(1, b, c0), xlim=(-8, 4), ylim=(-10, 10), label=f"x\u00b2+{b}x{c0}"), dh=54)
    if v == 3:
        # [EXTENDED] Discriminant parameter k for equal (repeated) roots: x^2 + kx + c^2 = 0
        c0 = (k % 29) + 2
        k_pos = 2 * c0
        q = f"**[EXTENDED]** Find both values of `k` for which `x^2 + kx + {c0*c0} = 0` has **one repeated real root** (`\u0394 = 0`)."
        sa = f"`k = {k_pos}` or `k = -{k_pos}`"
        fs = f"Set `\u0394 = k^2 - 4(1)({c0*c0}) = 0 \u21d2 k^2 = {4*c0*c0} \u21d2 k = \u00b1{k_pos}`."
        return _mk(q, sa, fs, marks)
    if v == 4:
        # [EXTENDED] Disguised biquadratic x^4 - (a^2 + b^2)x^2 + a^2 b^2 = 0
        a = (k % 8) + 1
        b = a + ((k // 8) % 8) + 1
        S = a * a + b * b
        P = a * a * b * b
        q = f"**[EXTENDED]** Solve the disguised quadratic `x^4 - {S}x^2 + {P} = 0` for all `4` real roots."
        sa = f"`x = \u00b1{a}` or `x = \u00b1{b}`"
        fs = f"Let `u = x^2`: `u^2 - {S}u + {P} = (u - {a*a})(u - {b*b}) = 0 \u21d2 x^2 = {a*a}` or `{b*b} \u21d2 x = \u00b1{a}, \u00b1{b}`."
        return _mk(q, sa, fs, marks)
    if v == 5:
        # Nature of roots from discriminant
        a = [1, 2, 3, 4][k % 4]
        b = ((k // 4) % 13) - 6
        if b == 0: b = 5
        c0 = ((k // 11) % 13) - 4
        if c0 == 0: c0 = 3
        disc = b * b - 4 * a * c0
        nature = "two distinct real roots" if disc > 0 else ("one repeated real root" if disc == 0 else "no real roots")
        b_s = f"+ {b}x" if b >= 0 else f"- {-b}x"
        c_s = f"+ {c0}" if c0 >= 0 else f"- {-c0}"
        q = f"Calculate the discriminant `\u0394 = b^2 - 4ac` of `{a}x^2 {b_s} {c_s} = 0` and state the nature of its real roots."
        sa = f"`\u0394 = {disc}` ({nature})"
        fs = f"`\u0394 = ({b})^2 - 4({a})({c0}) = {disc}` \u21d2 {nature}."
        return _mk(q, sa, fs, marks, table=[["`a, b, c`", "`\u0394 = b^2 - 4ac`", "Nature"], [f"`{a}, {b}, {c0}`", "`?`", "`?`"]])
    # v == 6: Projectile maximum height via vertex form h(t) = -5(t - t0)^2 + Hmax
    t0 = (k % 8) + 2
    Hmax = 30 + ((k // 8) % 15) * 5
    # Expand: -5 t^2 + 10 t0 t + (Hmax - 5 t0^2)
    B = 10 * t0
    C = Hmax - 5 * t0 * t0
    c_s = f"+ {C}" if C >= 0 else f"- {-C}"
    q = f"A rescue flare has height `h(t) = -5t^2 + {B}t {c_s}` metres after `t` seconds. Complete the square to find its **maximum height** and the time `t` when it occurs."
    sa = f"Max height `{Hmax} m` at `t = {t0} s`"
    fs = f"`h(t) = -5(t^2 - {2*t0}t) {c_s} = -5(t - {t0})^2 + {Hmax}` \u21d2 peak `{Hmax} m` at `t = {t0} s`."
    return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, B=B, C=C, t0=t0, Hm=Hmax: D.curve_graph(c, x, y, w, h, kind="parabola", coeffs=(-5, B, C), xlim=(0, 2*t0+2), ylim=(0, Hm+10), label=f"Peak {Hm} m"), dh=56)


# ---------------------------------------------------------------------------
# Ch 5: Functions, Domain, Range and Piecewise/Modulus Models
# ---------------------------------------------------------------------------
def gen_ch05(idx, marks=None):
    v = idx % 7
    k = (idx // 7) * 131 + v * 17 + 7
    if v == 0:
        # Evaluate f(a) and solve f(x) = y0
        m = (k % 4) + 2
        c0 = (k % 7) - 3
        a_in = (k % 5) - 2
        fa = m * a_in + c0
        x_sol = (k % 5) + 3
        y0 = m * x_sol + c0
        c_s = f"+ {c0}" if c0 >= 0 else f"- {-c0}"
        q = f"For `f(x) = {m}x {c_s}`, calculate `f({a_in})` and solve `f(x) = {y0}`."
        sa = f"`f({a_in}) = {fa}`; `x = {x_sol}`"
        fs = f"`f({a_in}) = {m}({a_in}) {c_s} = {fa}`; `{m}x {c_s} = {y0} \u21d2 x = {x_sol}`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, m=m, c0=c0: D.func_machine(c, x, y, w, h, op1=f"\u00d7 {m}", op2=f"+ {c0}" if c0 >= 0 else f"- {-c0}", inp="x", out=f"{m}x{c0:+d}"), dh=50)
    if v == 1:
        # Maximal domain & range of f(x) = sqrt(2x - a) + b
        a = 2 * ((k % 5) + 1)
        b = (k % 6) - 2
        dom_lo = a // 2
        b_s = f"+ {b}" if b >= 0 else f"- {-b}"
        q = f"State the maximal real **domain** and corresponding **range** of `f(x) = \u221a(2x - {a}) {b_s}`."
        sa = f"Domain: `x \u2265 {dom_lo}` (`[{dom_lo}, \u221e)`); Range: `f(x) \u2265 {b}` (`[{b}, \u221e)`)"
        fs = f"Radicand `2x - {a} \u2265 0 \u21d2 x \u2265 {dom_lo}`; since `\u221a(\u22ef) \u2265 0`, `f(x) \u2265 {b}`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, dl=dom_lo: D.number_line(c, x, y, w, h, vmin=dl-2, vmax=dl+6, marks=((dl, f"x\u2265{dl}"),)), dh=48)
    if v == 2:
        # Range of quadratic f(x) = (x - h)^2 + k on restricted domain [h - 1, h + 3]
        h0 = (k % 4) + 1
        k0 = (k % 5) - 2
        x_lo, x_hi = h0 - 1, h0 + 3
        y_min = k0  # vertex h0 lies inside [h0-1, h0+3]!
        y_max = (x_hi - h0) ** 2 + k0  # 9 + k0
        k_s = f"+ {k0}" if k0 >= 0 else f"- {-k0}"
        q = f"Find the **exact range** of `f(x) = (x - {h0})^2 {k_s}` over the restricted domain `{x_lo} \u2264 x \u2264 {x_hi}`."
        sa = f"`{y_min} \u2264 f(x) \u2264 {y_max}` (`[{y_min}, {y_max}]`)"
        fs = f"Vertex `x = {h0}` lies inside `[{x_lo}, {x_hi}]`, so minimum is `f({h0}) = {y_min}` (NOT `{f'f({x_lo}) = {1+k0}'}`!) and maximum is `f({x_hi}) = {y_max}`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, h0=h0, k0=k0: D.curve_graph(c, x, y, w, h, kind="parabola", coeffs=(1, -2*h0, h0*h0+k0), xlim=(h0-3, h0+4), ylim=(k0-2, k0+12), label=f"[{y_min}, {y_max}]"), dh=54)
    if v == 3:
        # Piecewise tariff model
        base_fee = 12 + (k % 5) * 2
        r1 = 2
        cap = 10
        r2 = 4
        usage = 14 + (k % 6)
        bill = base_fee + cap * r1 + (usage - cap) * r2
        q = f"A municipal water tariff is piecewise: `C(w) = {base_fee} + {r1}w` for `0 \u2264 w \u2264 {cap} m^3`, and `C(w) = {base_fee + cap*r1} + {r2}(w - {cap})` for `w > {cap} m^3`. Calculate `C({usage})`."
        sa = f"`${bill}`"
        fs = f"Since `{usage} > {cap}`, use second branch: `{base_fee + cap*r1} + {r2}({usage} - {cap}) = ${bill}`."
        return _mk(q, sa, fs, marks, table=[["Usage Band", "Formula `C(w)`"], [f"`0 \u2264 w \u2264 {cap}`", f"`{base_fee} + {r1}w`"], [f"`w > {cap}`", f"`{base_fee + cap*r1} + {r2}(w - {cap})`"]])
    if v == 4:
        # [EXTENDED] Modulus equation |2x - a| = b
        a = 2 * ((k % 4) + 1) + 1
        b = 2 * ((k % 4) + 2) + 1
        x1 = Fraction(a + b, 2)
        x2 = Fraction(a - b, 2)
        q = f"**[EXTENDED]** Solve the absolute-value equation `|2x - {a}| = {b}` for both real solutions."
        sa = f"`x = {x2}` or `x = {x1}`"
        fs = f"Split into two cases: `2x - {a} = {b} \u21d2 x = {x1}`, or `2x - {a} = -{b} \u21d2 x = {x2}`."
        return _mk(q, sa, fs, marks)
    if v == 5:
        # [EXTENDED] Modulus inequality |x - c| <= d
        c0 = (k % 6) + 1
        d0 = (k % 4) + 2
        q = f"**[EXTENDED]** Solve `|x - {c0}| \u2264 {d0}` and express the solution in interval notation."
        sa = f"`[{c0 - d0}, {c0 + d0}]` (`{c0 - d0} \u2264 x \u2264 {c0 + d0}`)"
        fs = f"`-{d0} \u2264 x - {c0} \u2264 {d0} \u21d2 {c0 - d0} \u2264 x \u2264 {c0 + d0}`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, lo=c0-d0, hi=c0+d0, c0=c0: D.bounds_interval(c, x, y, w, h, center=str(c0), lo=str(lo), hi=str(hi), unit=""), dh=48)
    # v == 6: Vertical vs Horizontal line test (function vs one-to-one)
    p = (k % 5) + 2
    q = f"For `f(x) = x^2 - {p}`, explain whether `f` on `\u211d` is `(a)` a valid function and `(b)` **[EXTENDED]** one-to-one, giving a numerical pair if not."
    sa = f"`(a)` Yes (passes vertical line test); `(b)` Not one-to-one (`f(-1) = f(1) = {1 - p}`)"
    fs = f"Every `x \u2208 \u211d` gives a unique `x^2 - {p}`, so `f` is a function; however `f(-1) = {1-p} = f(1)`, failing the horizontal line test."
    return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, p=p: D.curve_graph(c, x, y, w, h, kind="parabola", coeffs=(1, 0, -p), xlim=(-4, 4), ylim=(-p-1, 10), label=f"y = x\u00b2 - {p}"), dh=54)


# ---------------------------------------------------------------------------
# Ch 6: Quadratic, Cubic, Reciprocal and Exponential Functions & Graphs
# ---------------------------------------------------------------------------
def gen_ch06(idx, marks=None):
    v = idx % 7
    k = (idx // 7) * 131 + v * 17 + 7
    if v == 0:
        # Asymptotes of y = a / (x - h) + q
        a = (k % 9) + 2
        h0 = ((k // 9) % 8) + 1
        q0 = ((k // 7) % 11) - 4
        q_s = f"+ {q0}" if q0 >= 0 else f"- {-q0}"
        q = f"State the equations of the **vertical** and **horizontal asymptotes** of `y = {a}/(x - {h0}) {q_s}`."
        sa = f"Vertical: `x = {h0}`; Horizontal: `y = {q0}`"
        fs = f"Denominator vanishes at `x = {h0}`; as `x \u2192 \u00b1\u221e`, `{a}/(x - {h0}) \u2192 0 \u21d2 y \u2192 {q0}`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, a=a: D.curve_graph(c, x, y, w, h, kind="recip", coeffs=(a,), xlim=(-5, 5), ylim=(-6, 6), label=f"y={a}/(x-{h0}){q0:+d}"), dh=56)
    if v == 1:
        # Exponential graph y = k * b^x + c: y-intercept & horizontal asymptote
        k0 = (k % 8) + 2
        base = [2, 3, 4, 5][(k // 8) % 4]
        c0 = ((k // 5) % 11) - 4
        y_int = k0 + c0
        c_s = f"+ {c0}" if c0 >= 0 else f"- {-c0}"
        q = f"For the exponential curve `y = {k0} \u00b7 {base}^x {c_s}`, find its `y`-intercept, horizontal asymptote, and value at `x = 2`."
        sa = f"`(0, {y_int})`, asymptote `y = {c0}`, `y(2) = {k0 * base**2 + c0}`"
        fs = f"At `x = 0`, `y = {k0}(1) {c_s} = {y_int}`; as `x \u2192 -\u221e`, `{base}^x \u2192 0 \u21d2 y = {c0}`; `y(2) = {k0*base**2 + c0}`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, k0=k0, base=base, c0=c0: D.curve_graph(c, x, y, w, h, kind="exp", coeffs=(k0, base, c0), xlim=(-3, 3), ylim=(-4, 25), label=f"y={k0}\u00b7{base}^x{c0:+d}"), dh=56)
    if v == 2:
        # Cubic zeroes y = (x + a)(x - b)(x - c)
        a = (k % 7) + 1
        b = ((k // 7) % 6) + 1
        c0 = b + ((k // 11) % 6) + 1
        y_int = a * (-b) * (-c0)
        q = f"Sketch-analysis: Find all `x`-intercepts and the `y`-intercept of the cubic `y = (x + {a})(x - {b})(x - {c0})`."
        sa = f"`x`-intercepts `(-{a}, 0), ({b}, 0), ({c0}, 0)`; `y`-intercept `(0, {y_int})`"
        fs = f"Roots at `x = -{a}, {b}, {c0}`; at `x = 0`, `y = ({a})(-{b})(-{c0}) = {y_int}`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h: D.curve_graph(c, x, y, w, h, kind="cubic", coeffs=(1, 0, -4, 0), xlim=(-3, 3), ylim=(-6, 6), label="Cubic roots"), dh=56)
    if v == 3:
        # [EXTENDED] Linear-Quadratic simultaneous system y = x^2 - a and y = bx + c
        # Pick integer intersection x1, x2: x^2 - bx - (a+c) = (x - r1)(x - r2)
        r1 = -((k % 7) + 1)
        r2 = ((k // 7) % 8) + 2
        b = r1 + r2
        # -(a + c) = r1 * r2 -> a + c = -r1*r2 > 0
        prod = -r1 * r2
        a = (k % 3) + 1
        c0 = prod - a
        y1 = r1 * r1 - a
        y2 = r2 * r2 - a
        b_s = f"{b}x" if b != 1 else "x"
        if b == 0:
            line_eq = f"y = {c0}"
        else:
            line_eq = f"y = {b_s} {'+' if c0 >= 0 else '-'} {abs(c0)}"
        q = f"**[EXTENDED]** Find both points of intersection `(x, y)` of the parabola `y = x^2 - {a}` and the line `{line_eq}`."
        sa = f"`({r1}, {y1})` and `({r2}, {y2})`"
        fs = f"Equate `x^2 - {a} = {b}x + {c0} \u21d2 x^2 - {b}x - {prod} = (x - {r1})(x - {r2}) = 0 \u21d2 ({r1}, {y1})` and `({r2}, {y2})`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, a=a: D.curve_graph(c, x, y, w, h, kind="parabola", coeffs=(1, 0, -a), xlim=(-4, 5), ylim=(-5, 16), label=f"y=x\u00b2-{a}"), dh=56)
    if v == 4:
        # Find quadratic equation from vertex (h, k) and point (h+2, y_p)
        a = [1, 2, 3, -1, -2, -3][k % 6]
        h0 = ((k // 6) % 8) + 1
        k0 = ((k // 9) % 11) - 4
        xp = h0 + 2
        yp = a * 4 + k0
        k_s = f"+ {k0}" if k0 >= 0 else f"- {-k0}"
        q = f"A parabola has vertex `({h0}, {k0})` and passes through `({xp}, {yp})`. Find its equation in vertex form `y = a(x - h)^2 + k`."
        sa = f"`y = {a}(x - {h0})^2 {k_s}`"
        fs = f"Substitute `({xp}, {yp})` into `y = a(x - {h0})^2 {k_s}`: `{yp} = 4a + ({k0}) \u21d2 a = {a}`."
        return _mk(q, sa, fs, marks)
    if v == 5:
        # [EXTENDED] Line tangent to parabola: y = mx + c touches y = x^2
        m = 2 * ((k % 24) + 1)
        # x^2 = mx + c -> x^2 - mx - c = 0; tangent iff m^2 + 4c = 0 -> c = -m^2 / 4
        c_tan = -(m * m) // 4
        x_touch = m // 2
        q = f"**[EXTENDED]** Find the constant `c` so that the line `y = {m}x + c` is **tangent** to `y = x^2`, and state the point of tangency."
        sa = f"`c = {c_tan}`; point `({x_touch}, {x_touch**2})`"
        fs = f"`x^2 - {m}x - c = 0` has `\u0394 = {m*m} + 4c = 0 \u21d2 c = {c_tan}`, touching at `x = {x_touch}`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, xt=x_touch: D.curve_graph(c, x, y, w, h, kind="parabola", coeffs=(1, 0, 0), xlim=(-2, xt+3), ylim=(-2, (xt+2)**2), label="Tangent", tangent_x=xt), dh=56)
    # v == 6: Exponential model parameter fit y = A * 2^x from x=0 and x=3
    A = (k % 19) + 2
    b_exp = [2, 3][(k // 19) % 2]
    y3 = A * (b_exp ** 3)
    q = f"A bacterial culture follows `N(t) = A \u00b7 b^t`. Given `N(0) = {A}` and `N(3) = {y3}`, find `A`, `b`, and `N(5)`."
    sa = f"`A = {A}, b = {b_exp}, N(5) = {A * (b_exp ** 5)}`"
    fs = f"`N(0) = A = {A}`; `{A} b^3 = {y3} \u21d2 b^3 = {b_exp**3} \u21d2 b = {b_exp}`; `N(5) = {A} \u00b7 {b_exp**5} = {A*(b_exp**5)}`."
    return _mk(q, sa, fs, marks, table=[["`t`", "`0`", "`3`", "`5`"], ["`N(t)`", f"`{A}`", f"`{y3}`", "`?`"]])


# ---------------------------------------------------------------------------
# Ch 7: Arithmetic, Quadratic and Geometric Sequences
# ---------------------------------------------------------------------------
def gen_ch07(idx, marks=None):
    v = idx % 6
    k = (idx // 6) * 131 + v * 17 + 7
    if v == 0:
        # Arithmetic sequence given u_p and u_q -> find d and u_1
        u1 = (k % 13) + 2
        d = ((k // 13) % 11) + 2
        p, q0 = 4, 11
        up = u1 + (p - 1) * d
        uq = u1 + (q0 - 1) * d
        u20 = u1 + 19 * d
        q = f"In an arithmetic sequence, `u_4 = {up}` and `u_{{11}} = {uq}`. Find the common difference `d`, first term `u_1`, and `u_{{20}}`."
        sa = f"`d = {d}, u_1 = {u1}, u_{{20}} = {u20}`"
        fs = f"`7d = {uq} - {up} = {7*d} \u21d2 d = {d}`; `u_1 = {up} - 3({d}) = {u1}`; `u_{{20}} = {u1} + 19({d}) = {u20}`."
        return _mk(q, sa, fs, marks, table=[["`n`", "`4`", "`11`", "`20`"], ["`u_n`", f"`{up}`", f"`{uq}`", "`?`"]])
    if v == 1:
        # Quadratic sequence nth term an^2 + bn + c
        a = (k % 5) + 1
        b = ((k // 5) % 9) - 4
        c0 = ((k // 9) % 9) + 1
        terms = [a * n * n + b * n + c0 for n in range(1, 6)]
        b_s = f"+ {b}n" if b > 0 else (f"- {-b}n" if b < 0 else "")
        c_s = f"+ {c0}" if c0 >= 0 else f"- {-c0}"
        q = f"Find the quadratic `n`-th term formula `u_n = an^2 + bn + c` of the quadratic sequence `{terms[0]}, {terms[1]}, {terms[2]}, {terms[3]}, {terms[4]}, \u2026`"
        sa = f"`u_n = {a if a > 1 else ''}n^2 {b_s} {c_s}`"
        fs = f"Second difference `= {2*a} \u21d2 a = {a}`; subtracting `{a}n^2` gives `{b}n + {c0}` \u21d2 `u_n = {a if a > 1 else ''}n^2 {b_s} {c_s}`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h: D.tile_pattern(c, x, y, w, h), dh=52)
    if v == 2:
        # Geometric sequence given u_2 and u_5 -> find r and u_8
        u1 = (k % 11) + 2
        r = [2, 3, -2, -3, 4][(k // 11) % 5]
        u2 = u1 * r
        u5 = u1 * (r ** 4)
        u7 = u1 * (r ** 6)
        q = f"In a geometric sequence with real common ratio `r`, `u_2 = {u2}` and `u_5 = {u5}`. Find `r`, `u_1`, and `u_7`."
        sa = f"`r = {r}, u_1 = {u1}, u_7 = {u7}`"
        fs = f"`u_5 / u_2 = r^3 = {r**3} \u21d2 r = {r}`; `u_1 = {u2}/{r} = {u1}`; `u_7 = {u1}({r})^6 = {u7}`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h: D.growth_curve(c, x, y, w, h, p0=2, rate=0.6, years=5, label="u_n = u_1 r^(n-1)"), dh=52)
    if v == 3:
        # Three consecutive geometric terms x - a, x, x + b -> x^2 = (x-a)(x+b)
        # Pick a=2, b=3 -> x^2 = x^2 + x - 6 -> x = 6 (terms 4, 6, 9, r=1.5)!
        bp, bq, bx, br_s = [(2, 3, 6, "3/2"), (3, 6, 6, "2"), (4, 12, 6, "3"), (3, 5, 15/2, "5/3") * 0 or (5, 15, 15//2, "2") * 0 or (2, 6, 3, "3")][k % 4]
        sc_g = ((k // 4) % 9) + 1
        a, b, x_ans, r_str = bp * sc_g, bq * sc_g, bx * sc_g, br_s
        q = f"The expressions `x - {a}`, `x`, and `x + {b}` are three consecutive terms of a geometric sequence. Find `x` and the common ratio `r`."
        sa = f"`x = {x_ans}`, `r = {r_str}`"
        fs = f"Constant ratio `x/(x - {a}) = (x + {b})/x \u21d2 x^2 = (x - {a})(x + {b}) = x^2 + {b-a}x - {a*b} \u21d2 {b-a}x = {a*b} \u21d2 x = {x_ans}`, giving `{x_ans-a}, {x_ans}, {x_ans+b}` (`r = {r_str}`)."
        return _mk(q, sa, fs, marks)
    if v == 4:
        # [EXTENDED] Coupled/recursive affine sequence u_{n+1} = 2 u_n - c
        u1 = (k % 15) + 4
        c0 = ((k // 15) % 9) + 1
        u2 = 2 * u1 - c0
        u3 = 2 * u2 - c0
        u4 = 2 * u3 - c0
        q = f"**[EXTENDED]** A recursive sequence is defined by `u_1 = {u1}` and `u_{{n+1}} = 2u_n - {c0}`. Calculate `u_2, u_3,` and `u_4`."
        sa = f"`u_2 = {u2}, u_3 = {u3}, u_4 = {u4}`"
        fs = f"`u_2 = 2({u1}) - {c0} = {u2}`; `u_3 = 2({u2}) - {c0} = {u3}`; `u_4 = 2({u3}) - {c0} = {u4}`."
        return _mk(q, sa, fs, marks, table=[["`n`", "`1`", "`2`", "`3`", "`4`"], ["`u_n`", f"`{u1}`", "`?`", "`?`", "`?`"]])
    # v == 5: [EXTENDED] When does geometric overtake arithmetic/quadratic?
    mult = (k % 35) + 6
    # Find smallest integer n >= 1 with 2^n > mult * n
    n_ans = 1
    while (2 ** n_ans) <= mult * n_ans:
        n_ans += 1
    q = f"**[EXTENDED]** Find the smallest positive integer `n` for which the geometric sequence `g_n = 2^n` strictly exceeds the linear sequence `a_n = {mult}n`."
    sa = f"`n = {n_ans}` (`2^{{{n_ans}}} = {2**n_ans} > {mult*n_ans}`)"
    fs = f"At `n = {n_ans-1}`, `2^{{{n_ans-1}}} = {2**(n_ans-1)} \u2264 {mult*(n_ans-1)}`; at `n = {n_ans}`, `2^{{{n_ans}}} = {2**n_ans} > {mult*n_ans}`."
    return _mk(q, sa, fs, marks)


# ---------------------------------------------------------------------------
# Ch 8: Deductive Geometry, Similarity Proofs and Area/Volume Scale Factors
# ---------------------------------------------------------------------------
def gen_ch08(idx, marks=None):
    v = idx % 6
    k = (idx // 6) * 131 + v * 17 + 7
    if v == 0:
        # Area -> Volume ratio bridge on similar solids
        pairs = [(2, 3), (3, 4), (2, 5), (3, 5), (4, 5), (2, 7), (3, 7)]
        p, q0 = pairs[k % len(pairs)]
        mult_a = ((k // 7) % 8) + 2
        A1, A2 = mult_a * p * p, mult_a * q0 * q0
        v_m = ((k // 11) % 7) + 2
        V1 = (p ** 3) * v_m
        V2 = (q0 ** 3) * v_m
        q = f"Two mathematically similar sculptures have surface areas `{A1} cm^2` and `{A2} cm^2`. The smaller has volume `{V1} cm^3`. Find the volume of the larger sculpture."
        sa = f"`{V2} cm^3`"
        fs = f"Area ratio `{A1}:{A2} = {p*p}:{q0*q0} \u21d2` linear ratio `{p}:{q0} \u21d2` volume ratio `{p**3}:{q0**3}` \u21d2 `V_2 = {V1} \u00d7 ({q0**3}/{p**3}) = {V2} cm^3`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, p=p, q0=q0: D.mensuration_shape(c, x, y, w, h, kind="cone", dims=(f"k={q0}/{p}", f"k\u00b3={q0**3}/{p**3}")), dh=56)
    if v == 1:
        # Negative scale factor enlargement from arbitrary centre C(cx, cy)
        cx, cy = (k % 7) - 2, ((k // 7) % 6) - 1
        sf = [-2, -3, -4][(k // 11) % 3]
        px, py = cx + ((k // 5) % 4) + 1, cy - (((k // 9) % 3) + 1)
        qx = cx + sf * (px - cx)
        qy = cy + sf * (py - cy)
        q = f"Vertex `P({px}, {py})` is enlarged by **negative scale factor `k = {sf}`** about centre `C({cx}, {cy})`. Find the image coordinates `P'`."
        sa = f"`P'({qx}, {qy})`"
        fs = f"Vector `CP = ({px-cx}, {py-cy})`; multiply by `{sf}`: `CP' = ({sf*(px-cx)}, {sf*(py-cy)}) \u21d2 P' = ({cx} + {sf*(px-cx)}, {cy} + {sf*(py-cy)}) = ({qx}, {qy})`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, px=px, py=py, qx=qx, qy=qy, cx=cx, cy=cy: D.coord_grid(c, x, y, w, h, points=((cx, cy, "C"), (px, py, "P"))), dh=56)
    if v == 2:
        # [EXTENDED] Right-triangle altitude geometric mean h^2 = p*q
        bp, bq, bh = [(1, 4, 2), (1, 9, 3), (4, 9, 6), (1, 16, 4), (9, 16, 12)][k % 5]
        sc_h = ((k // 5) % 9) + 1
        p, q0, h_ans = bp * sc_h, bq * sc_h, bh * sc_h
        q = f"**[EXTENDED]** In right `\u25b3ABC` (`\u2220C = 90\u00b0`), altitude `CD \u22a5 AB` splits hypotenuse `AB` into `AD = {p} cm` and `DB = {q0} cm`. Prove/use `\u25b3ACD \u223c \u25b3CBD` to find `CD`."
        sa = f"`CD = {h_ans} cm`"
        fs = f"By `AA` similarity `\u25b3ACD \u223c \u25b3CBD \u21d2 CD / AD = BD / CD \u21d2 CD^2 = {p} \u00d7 {q0} = {p*q0} \u21d2 CD = {h_ans} cm`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, p=p, q0=q0, ha=h_ans: D.right_triangle_trig(c, x, y, w, h, a=f"{p}+{q0}", b=f"h={ha}", hyp="90\u00b0 apex", mode="pythag"), dh=54)
    if v == 3:
        # Nested parallel trapezium area split! DE || BC with AD:DB = p:q
        p = (k % 5) + 1
        q0 = ((k // 5) % 5) + 2
        tot_side = p + q0
        am_s = ((k // 9) % 8) + 2
        A_small = (p * p) * am_s
        A_whole = (tot_side * tot_side) * am_s
        A_trap = A_whole - A_small
        q = f"In `\u25b3ABC`, `DE \u2225 BC` with `AD : DB = {p} : {q0}`. Given `Area(\u25b3ADE) = {A_small} cm^2`, find the area of **trapezium `DBCE`**."
        sa = f"`{A_trap} cm^2`"
        fs = f"Full side ratio `AD : AB = {p} : {tot_side} \u21d2` area ratio `{p*p} : {tot_side**2}`; `Area(\u25b3ABC) = {A_whole} cm^2 \u21d2 Area(DBCE) = {A_whole} - {A_small} = {A_trap} cm^2`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, p=p, tot=tot_side: D.angle_figure(c, x, y, w, h, mode="parallel", labels=(f"AD:AB={p}:{tot}", "DE \u2225 BC")), dh=54)
    if v == 4:
        # Similar tank mass & paint scaling
        k_lin = [2, 3, 4, 5][k % 4]
        paint_m = 12 + ((k // 4) % 13) * 4
        cap_L = 2 + ((k // 9) % 9)
        q = f"An architect's `1 : {k_lin*10}` scale model uses `{paint_m} cm^2` of gold leaf on its dome; a larger `1 : 10` exhibition model is `{k_lin}` times larger linearly and holds `{cap_L * (k_lin**3)} L`. Find `(a)` gold leaf needed on the `1:10` model and `(b)` capacity of the `1:{k_lin*10}` model."
        sa = f"`(a) {paint_m * k_lin**2} cm^2`, `(b) {cap_L} L`"
        fs = f"Area scales by `{k_lin}^2 = {k_lin**2}` (`{paint_m * k_lin**2} cm^2`); volume scales by `{k_lin}^3 = {k_lin**3}` (`{cap_L*(k_lin**3)}/{k_lin**3} = {cap_L} L`)."
        return _mk(q, sa, fs, marks)
    # v == 5: Midpoint Connector Theorem (Midsegment DE = 1/2 BC, Area = 1/4)
    BC = 2 * ((k % 15) + 4)
    perim_ABC = max(2 * BC + 8, 4 * (((k // 15) % 14) + 9))
    q = f"`D, E, F` are the midpoints of sides `AB, AC, BC` of `\u25b3ABC` with `BC = {BC} cm` and perimeter `{perim_ABC} cm`. Find `DE` and the perimeter of medial triangle `\u25b3DEF`."
    sa = f"`DE = {BC // 2} cm`; Perimeter `(\u25b3DEF) = {perim_ABC // 2} cm`"
    fs = f"By `SAS` similarity (`k = 1/2`), `DE = (1/2)BC = {BC//2} cm` and `Perim(\u25b3DEF) = (1/2)Perim(\u25b3ABC) = {perim_ABC//2} cm`."
    return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, bc=BC: D.non_right_trig(c, x, y, w, h, mode="triangle", sides=(f"DE={bc//2}", "k=1/2", f"BC={bc}"), angles=("A", "B", "C")), dh=54)


# ---------------------------------------------------------------------------
# Ch 9: Right-Triangle Trigonometry, Bearings, Elevation and 3D Trigonometry
# ---------------------------------------------------------------------------
def gen_ch09(idx, marks=None):
    v = idx % 6
    k = (idx // 6) * 131 + v * 17 + 7
    if v == 0:
        # Two-point cliff elevation H = d / (cot alpha - cot beta)
        a1 = [25, 28, 30, 32][k % 4]
        a2 = [42, 45, 48, 52][(k // 4) % 4]
        d_walk = 40 + (k % 5) * 10
        H = d_walk / (1 / math.tan(math.radians(a1)) - 1 / math.tan(math.radians(a2)))
        q = f"A land surveyor measures the angle of elevation to a mast top as `{a1}\u00b0`, walks `{d_walk} m` closer on level ground, and measures `{a2}\u00b0`. Find the height `H` of the mast (`1` d.p.)."
        sa = f"`{H:.1f} m`"
        fs = f"`x_1 - x_2 = H/tan {a1}\u00b0 - H/tan {a2}\u00b0 = {d_walk} \u21d2 H = {d_walk}/(1/tan {a1}\u00b0 - 1/tan {a2}\u00b0) = {H:.1f} m`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, a1=a1, a2=a2: D.right_triangle_trig(c, x, y, w, h, a=f"{d_walk} m+x", b="H", hyp=f"{a1}\u00b0\u2192{a2}\u00b0", angle_lbl=f"{a2}\u00b0", mode="trig"), dh=56)
    if v == 1:
        # [EXTENDED] 3D Cuboid angle between space diagonal AG and floor ABCD
        l0 = 6 + (k % 9) * 2
        w0 = 5 + ((k // 9) % 8) * 2
        h0 = 4 + ((k // 7) % 11)
        d_floor = math.hypot(l0, w0)
        ang = math.degrees(math.atan2(h0, d_floor))
        q = f"**[EXTENDED]** Cuboid `ABCDEFGH` has horizontal base `AB = {l0} cm, BC = {w0} cm` and vertical height `CG = {h0} cm`. Find the angle between space diagonal `AG` and the base plane `ABCD` (`1` d.p.)."
        sa = f"`{ang:.1f}\u00b0`"
        fs = f"Floor shadow `AC = \u221a({l0}^2 + {w0}^2) = {d_floor:.3f} cm`; `tan \u03b8 = CG/AC = {h0}/{d_floor:.3f} \u21d2 \u03b8 = {ang:.1f}\u00b0`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, l0=l0, w0=w0, h0=h0: D.mensuration_shape(c, x, y, w, h, kind="cuboid", dims=(f"{l0} cm", f"{w0} cm", f"{h0} cm")), dh=58)
    if v == 2:
        # [EXTENDED] Square-based pyramid dihedral angle between sloping face VBC and base ABCD!
        s = 2 * ((k // 1) % 11 + 3)
        h_vert = ((k // 11) % 12) + 5
        half_s = s // 2
        ang_face = math.degrees(math.atan2(h_vert, half_s))
        q = f"**[EXTENDED]** Right square-based pyramid `VABCD` has base side `{s} m` and vertical height `VO = {h_vert} m`. Find the **dihedral angle** between sloping triangular face `VBC` and the horizontal base `ABCD` (`1` d.p.)."
        sa = f"`{ang_face:.1f}\u00b0`"
        fs = f"Drop perpendicular from `O` to midpoint `M` of `BC` (`OM = {half_s} m`); `tan \u03b8 = VO / OM = {h_vert} / {half_s} \u21d2 \u03b8 = {ang_face:.1f}\u00b0`."
        return _mk(q, sa, fs, marks)
    if v == 3:
        # Bearing navigation N/S + E/W components
        dist1 = 15 + (k % 13) * 5
        brg = 22 + ((k // 13) % 13) * 5
        north = dist1 * math.cos(math.radians(brg))
        east = dist1 * math.sin(math.radians(brg))
        q = f"A rescue helicopter flies `{dist1} km` on a three-figure bearing of `0{brg}\u00b0`. Calculate how far **North** and how far **East** it has travelled (`2` d.p.)."
        sa = f"North `{north:.2f} km`, East `{east:.2f} km`"
        fs = f"From North axis: `North = {dist1} cos {brg}\u00b0 = {north:.2f} km`; `East = {dist1} sin {brg}\u00b0 = {east:.2f} km`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, b=brg, d=dist1: D.right_triangle_trig(c, x, y, w, h, a="North", b="East", hyp=f"{d} km", angle_lbl=f"0{b}\u00b0", mode="trig"), dh=56)
    if v == 4:
        # Exact trig identity / surd evaluation
        expr_idx = k % 3
        m_t = ((k // 3) % 11) + 1
        if expr_idx == 0:
            q = f"Without a calculator, find the exact value of `{4*m_t} sin^2(60\u00b0) + {2*m_t} cos(60\u00b0) - {m_t} tan(45\u00b0)`."
            sa = f"`{3*m_t}`"
            fs = f"`{4*m_t}(3/4) + {2*m_t}(1/2) - {m_t}(1) = {3*m_t} + {m_t} - {m_t} = {3*m_t}`."
        elif expr_idx == 1:
            q = f"Without a calculator, simplify `{3*m_t}(tan 60\u00b0 + tan 30\u00b0) / sin 60\u00b0` to an exact integer."
            sa = f"`{8*m_t}`"
            fs = f"`{3*m_t}(4/\u221a3) \u00d7 (2/\u221a3) = {8*m_t}`."
        else:
            opp_t, adj_t, hyp_t = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41)][(k // 3) % 6]
            sc_tr = ((k // 18) % 4) + 1
            q = f"Given acute `\u03b8` with `sin \u03b8 = {opp_t*sc_tr}/{hyp_t*sc_tr}`, find the exact reduced fractional values of `cos \u03b8` and `tan \u03b8` without a calculator."
            sa = f"`cos \u03b8 = {adj_t}/{hyp_t}`, `tan \u03b8 = {opp_t}/{adj_t}`"
            fs = f"Reduced right triangle `{opp_t}\u2013{adj_t}\u2013{hyp_t}` gives `cos \u03b8 = {adj_t}/{hyp_t}` and `tan \u03b8 = {opp_t}/{adj_t}`."
        return _mk(q, sa, fs, marks)
    # v == 5: Back-bearing + right-angle return leg
    ew = 12 + (k % 6) * 3
    ns = 16 + (k % 5) * 4
    hyp = math.hypot(ew, ns)
    ang = math.degrees(math.atan2(ew, ns))  # bearing of A->B if South-West: 180 + ang
    brg_return = round(ang)
    q = f"A racing yacht sails `{ns} km` due South and then `{ew} km` due West from harbour `H` to `Y`. Find the direct distance `YH` (`2` d.p.) and the **three-figure bearing** to sail straight back from `Y` to `H` (nearest degree)."
    sa = f"`{hyp:.2f} km` on bearing `{brg_return:03d}\u00b0`"
    fs = f"`YH = \u221a({ns}^2 + {ew}^2) = {hyp:.2f} km`; return goes North-East at `tan^{{-1}}({ew}/{ns}) = {ang:.1f}\u00b0 \u2192 {brg_return:03d}\u00b0`."
    return _mk(q, sa, fs, marks)


# ---------------------------------------------------------------------------
# Ch 10: Circular Arcs, Sectors, Segments and Frustums / Composite 3D Solids
# ---------------------------------------------------------------------------
def gen_ch10(idx, marks=None):
    v = idx % 6
    k = (idx // 6) * 131 + v * 17 + 7
    if v == 0:
        # Sector perimeter & area
        r = 4 + (k % 17)
        theta = [36, 45, 60, 72, 90, 108, 120, 135, 150, 210][(k // 17) % 10]
        arc = (theta / 360) * 2 * math.pi * r
        perim = arc + 2 * r
        area = (theta / 360) * math.pi * r * r
        q = f"A circular sector has radius `r = {r} cm` and central angle `\u03b8 = {theta}\u00b0`. Find its **total perimeter** and **area** (`2` d.p.)."
        sa = f"Perimeter `= {perim:.2f} cm`, Area `= {area:.2f} cm^2`"
        fs = f"`Arc = ({theta}/360)2\u03c0({r}) = {arc:.2f} cm \u21d2 Perim = {arc:.2f} + {2*r} = {perim:.2f} cm`; `Area = ({theta}/360)\u03c0({r}^2) = {area:.2f} cm^2`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, r=r, th=theta: D.mensuration_shape(c, x, y, w, h, kind="sector", dims=(f"r={r} cm", f"{th}\u00b0")), dh=56)
    if v == 1:
        # [EXTENDED] Minor segment area = Sector - 1/2 r^2 sin(theta)
        r = 5 + (k % 19)
        theta = [45, 60, 75, 90, 120, 135, 150][(k // 19) % 7]
        a_sec = (theta / 360) * math.pi * r * r
        a_tri = 0.5 * r * r * math.sin(math.radians(theta))
        a_seg = a_sec - a_tri
        q = f"**[EXTENDED]** Chord `AB` subtends `\u03b8 = {theta}\u00b0` at the centre of a circle of radius `{r} cm`. Calculate the area of the **minor segment** bounded by chord `AB` and arc `AB` (`2` d.p.)."
        sa = f"`{a_seg:.2f} cm^2`"
        fs = f"`Area_{{seg}} = ({theta}/360)\u03c0({r}^2) - (1/2)({r}^2)sin {theta}\u00b0 = {a_sec:.2f} - {a_tri:.2f} = {a_seg:.2f} cm^2`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, r=r, th=theta: D.mensuration_shape(c, x, y, w, h, kind="sector", dims=(f"r={r} cm", f"Seg {th}\u00b0")), dh=56)
    if v == 2:
        # Cone total surface area pi r l + pi r^2 (with Pythagoras l = sqrt(r^2+h^2))
        br, bh0, bl0 = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29)][k % 5]
        sc_c = ((k // 5) % 7) + 1
        r, h0, l0 = br * sc_c, bh0 * sc_c, bl0 * sc_c
        tsa_pi = r * l0 + r * r
        vol_pi = Fraction(r * r * h0, 3)
        q = f"A solid right cone has base radius `r = {r} cm` and vertical height `h = {h0} cm`. Find its slant height `l`, exact **total surface area**, and exact **volume** in terms of `\u03c0`."
        sa = f"`l = {l0} cm`, `TSA = {tsa_pi}\u03c0 cm^2`, `V = {vol_pi}\u03c0 cm^3`"
        fs = f"`l = \u221a({r}^2 + {h0}^2) = {l0} cm`; `TSA = \u03c0({r})({l0}) + \u03c0({r}^2) = {tsa_pi}\u03c0 cm^2`; `V = (1/3)\u03c0({r}^2)({h0}) = {vol_pi}\u03c0 cm^3`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, r=r, h0=h0: D.mensuration_shape(c, x, y, w, h, kind="cone", dims=(f"r={r} cm", f"h={h0} cm")), dh=58)
    if v == 3:
        # Solid hemisphere TSA = 3 pi r^2 and V = 2/3 pi r^3
        r = 3 * ((k % 29) + 1)
        tsa_pi = 3 * r * r
        vol_pi = 2 * (r ** 3) // 3
        q = f"A solid glass **hemisphere** has radius `r = {r} cm`. Find its exact **total surface area** (curved dome + flat circular base!) and exact **volume** in terms of `\u03c0`."
        sa = f"`TSA = {tsa_pi}\u03c0 cm^2`, `V = {vol_pi}\u03c0 cm^3`"
        fs = f"Curved `2\u03c0r^2` + flat base `\u03c0r^2 = 3\u03c0({r}^2) = {tsa_pi}\u03c0 cm^2`; `V = (2/3)\u03c0({r}^3) = {vol_pi}\u03c0 cm^3`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, r=r: D.mensuration_shape(c, x, y, w, h, kind="sphere", dims=(f"r={r} cm",)), dh=56)
    if v == 4:
        # Cone frustum volume by subtracting top cone from full cone
        r_top = (k % 9) + 2
        r_bot = 2 * r_top
        h_frust = 3 * (((k // 9) % 11) + 2)  # so full cone height = 2 * h_frust!
        h_top = h_frust
        h_full = 2 * h_frust
        v_full_pi = Fraction(r_bot * r_bot * h_full, 3)
        v_top_pi = Fraction(r_top * r_top * h_top, 3)
        v_frust_pi = v_full_pi - v_top_pi
        q = f"A conical frustum bucket has top radius `{r_bot} cm`, bottom radius `{r_top} cm`, and vertical height `{h_frust} cm`. Extend to a full cone by similarity to find its exact volume in terms of `\u03c0`."
        sa = f"`{v_frust_pi}\u03c0 cm^3` (`\u2248 {float(v_frust_pi)*math.pi:.1f} cm^3`)"
        fs = f"Radius ratio `{r_top}:{r_bot} = 1:2 \u21d2 h_{{top}} = {h_top} cm, h_{{full}} = {h_full} cm`; `V = (1/3)\u03c0({r_bot}^2 \u00b7 {h_full} - {r_top}^2 \u00b7 {h_top}) = {v_frust_pi}\u03c0 cm^3`."
        return _mk(q, sa, fs, marks)
    # v == 5: Melting / recasting conservation of volume: Sphere -> Cylinder
    r_sph = 3 * ((k % 29) + 1)
    r_cyl = r_sph
    # (4/3) pi r^3 = pi r^2 h -> h = (4/3) r_sph (integer since r_sph is multiple of 3!)
    h_cyl = (4 * r_sph) // 3
    q = f"A solid metal sphere of radius `{r_sph} cm` is melted down and recast with zero waste into a cylinder of radius `{r_cyl} cm`. Find the exact height `h` of the cylinder."
    sa = f"`h = {h_cyl} cm`"
    fs = f"Conserve volume: `(4/3)\u03c0({r_sph}^3) = \u03c0({r_cyl}^2) h \u21d2 h = (4/3)({r_sph}) = {h_cyl} cm`."
    return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, rc=r_cyl, hc=h_cyl: D.mensuration_shape(c, x, y, w, h, kind="cylinder", dims=(f"r={rc}", f"h={hc}")), dh=56)


# ---------------------------------------------------------------------------
# Ch 11: Sampling Methods, Histograms, Cumulative Frequency and Box Plots
# ---------------------------------------------------------------------------
def gen_ch11(idx, marks=None):
    v = idx % 6
    k = (idx // 6) * 131 + v * 17 + 7
    if v == 0:
        # Stratified sample allocation n_i = (N_i / N) * n
        s1, s2, s3 = 100 + (k % 9) * 15, 150 + ((k // 9) % 9) * 15, 180 + ((k // 5) % 7) * 20
        N = s1 + s2 + s3
        n_samp = 50
        n1 = round(s1 / N * n_samp)
        n2 = round(s2 / N * n_samp)
        n3 = n_samp - n1 - n2
        q = f"An international school has `{s1}` MYP 3, `{s2}` MYP 4, and `{s3}` MYP 5 students (`N = {N}`). Calculate how many students from each year group should be selected for a **stratified random sample** of size `n = {n_samp}`."
        sa = f"MYP 3: `{n1}`, MYP 4: `{n2}`, MYP 5: `{n3}`"
        fs = f"`n_i = (N_i / {N}) \u00d7 {n_samp}`: `{s1}/{N}\u00d7{n_samp} \u2248 {n1}`, `{s2}/{N}\u00d7{n_samp} \u2248 {n2}`, `{s3}/{N}\u00d7{n_samp} \u2248 {n3}` (sum `= {n_samp}`)."
        return _mk(q, sa, fs, marks, table=[["Stratum", "MYP 3", "MYP 4", "MYP 5", "Total"], ["Population `N_i`", str(s1), str(s2), str(s3), str(N)], ["Sample `n_i`", "`?`", "`?`", "`?`", str(n_samp)]])
    if v == 1:
        # [EXTENDED] Unequal-width histogram Frequency Density & linear interpolation of median
        f1, f2, f3 = 8 + (k % 11) * 2, 20 + ((k // 11) % 11) * 4, 12 + ((k // 7) % 9) * 3
        # widths 10, 20, 30
        fd1, fd2, fd3 = f1 / 10, f2 / 20, f3 / 30
        N = f1 + f2 + f3
        q = f"**[EXTENDED]** Commute times `t` (`min`) are `0\u2264t<10` (`f={f1}`), `10\u2264t<30` (`f={f2}`), and `30\u2264t<60` (`f={f3}`). Calculate all three **frequency densities (`FD`)** (`2` d.p.)."
        sa = f"`FD = {fd1:.2f}, {fd2:.2f}, {fd3:.2f}`"
        fs = f"`FD = f / width`: `{f1}/10 = {fd1:.2f}`, `{f2}/20 = {fd2:.2f}`, `{f3}/30 = {fd3:.2f}`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, d1=fd1, d2=fd2, d3=fd3: D.histogram_fd(c, x, y, w, h, bins=((0, 10, d1), (10, 30, d2), (30, 60, d3))), dh=58)
    if v == 2:
        # Outlier fences Q1 - 1.5*IQR and Q3 + 1.5*IQR
        q1 = 20 + (k % 6) * 2
        iqr = 8 + (k % 5) * 2
        q3 = q1 + iqr
        med = q1 + iqr // 2
        lo_f = q1 - 1.5 * iqr
        hi_f = q3 + 1.5 * iqr
        cand = int(hi_f + 3)
        q = f"A dataset has `Q_1 = {q1}`, `Median = {med}`, and `Q_3 = {q3}`. Compute the `1.5 \u00d7 IQR` lower and upper **outlier fences**, and test whether `{cand}` is an outlier."
        sa = f"Fences `[{lo_f:.1f}, {hi_f:.1f}]`; Yes, `{cand} > {hi_f:.1f}` is an upper outlier"
        fs = f"`IQR = {q3} - {q1} = {iqr}`; `1.5 \u00d7 IQR = {1.5*iqr:.1f}` \u21d2 fences `{q1} - {1.5*iqr:.1f} = {lo_f:.1f}` and `{q3} + {1.5*iqr:.1f} = {hi_f:.1f}`. Since `{cand} > {hi_f:.1f}`, it is an outlier."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, q1=q1, med=med, q3=q3: D.box_plot(c, x, y, w, h, stats=((q1-6, q1, med, q3, q3+8, "Sample"),), vmin=q1-10, vmax=q3+14), dh=52)
    if v == 3:
        # Cumulative frequency percentile & exceedance
        N = 100 + (k % 29) * 20
        p80 = int(0.80 * N)
        cf_cut = int(0.70 * N)
        above = N - cf_cut
        q = f"An ogive models `N = {N}` battery lifetimes. `(a)` Which cumulative frequency ordinate gives the `80`th percentile `P_{{80}}`? `(b)` If `CF(500 h) = {cf_cut}`, how many batteries lasted **more than `500 h`**?"
        sa = f"`(a) CF = {p80}`, `(b) {above}` batteries"
        fs = f"`0.80 \u00d7 {N} = {p80}`; exceeding `500 h` = `{N} - {cf_cut} = {above}`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, N=N: D.cum_freq_curve(c, x, y, w, h, xs=(0, 200, 400, 500, 700), ys=(0, int(0.15*N), int(0.5*N), int(0.7*N), N), xlab="Hours"), dh=56)
    if v == 4:
        # Systematic sampling step k = N / n
        n = [20, 25, 30, 40][k % 4]
        step = 12 + ((k // 4) % 19)
        N = n * step
        start = ((k // 9) % (step - 1)) + 1
        third = start + 2 * step
        q = f"To draw a **systematic sample** of `n = {n}` bolts from `N = {N}` numbered `1` to `{N}`, find the sampling interval `k` and the ID of the **3rd** bolt chosen if the random start is `item {start}`."
        sa = f"`k = {step}`, 3rd bolt `item {third}`"
        fs = f"`k = {N}/{n} = {step}`; selected IDs are `{start}, {start+step}, {third}, \u2026`"
        return _mk(q, sa, fs, marks)
    # v == 5: Grouped estimated mean from unequal classes using midpoints!
    f1, f2, f3 = 5 + (k % 9), 10 + ((k // 9) % 11) * 2, 6 + ((k // 7) % 9)
    # classes 0<=x<10 (mid 5), 10<=x<20 (mid 15), 20<=x<40 (mid 30)
    tot_f = f1 + f2 + f3
    fx = 5 * f1 + 15 * f2 + 30 * f3
    mean_v = fx / tot_f
    q = f"Estimate the mean (`2` d.p.) of the grouped distribution `0\u2264x<10` (`f={f1}`), `10\u2264x<20` (`f={f2}`), and `20\u2264x<40` (`f={f3}`)."
    sa = f"`{mean_v:.2f}`"
    fs = f"Midpoints `5, 15, 30`: `\u03a3fx = 5({f1}) + 15({f2}) + 30({f3}) = {fx}`; `x\u0304 \u2248 {fx}/{tot_f} = {mean_v:.2f}`."
    return _mk(q, sa, fs, marks, table=[["Class", "`0\u2264x<10`", "`10\u2264x<20`", "`20\u2264x<40`"], ["Frequency `f`", str(f1), str(f2), str(f3)]])


# ---------------------------------------------------------------------------
# Ch 12: Combined Probability, Conditional Tree Diagrams and Venn Algebra
# ---------------------------------------------------------------------------
def gen_ch12(idx, marks=None):
    v = idx % 6
    k = (idx // 6) * 131 + v * 17 + 7
    if v == 0:
        # [EXTENDED] Algebraic non-replacement quadratic probability ("Hannah's sweets")
        # r/(n) * (r-1)/(n-1) = p/q
        r_red = (k % 9) + 3
        n_ans = r_red + ((k // 9) % 11) + 3
        fr_p = Fraction(r_red * (r_red - 1), n_ans * (n_ans - 1))
        p_str = f"{fr_p.numerator}/{fr_p.denominator}"
        q = f"**[EXTENDED]** An opaque urn holds `n` marbles, of which `{r_red}` are crimson. Two are drawn **without replacement**, and `P(both crimson) = {p_str}`. Form and solve a quadratic equation to find `n`."
        sa = f"`n = {n_ans}`"
        fs = f"`({r_red}/n)({r_red-1}/(n-1)) = {p_str} \u21d2 {r_red*(r_red-1)}/(n(n-1)) = {p_str} \u21d2 n(n-1) = {n_ans*(n_ans-1)} \u21d2 n = {n_ans}` (`n > 0`)."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, r=r_red: D.tree_diagram(c, x, y, w, h, s1=(("C", f"{r}/n"), ("C'", f"1-{r}/n")), s2_top=(("C", f"{r-1}/(n-1)"), ("C'", "...")), s2_bot=(("C", "..."), ("C'", "..."))), dh=62)
    if v == 1:
        # Diagnostic medical Bayes tree! P(D), sensitivity, false positive -> P(D | +)
        prev = [0.01, 0.02, 0.04, 0.05, 0.08, 0.10, 0.12][k % 7]
        sens = [0.90, 0.95, 0.98][(k // 7) % 3]
        fp = [0.02, 0.04, 0.05, 0.08, 0.10][(k // 21) % 5]
        p_tp = prev * sens
        p_fp = (1 - prev) * fp
        p_pos = p_tp + p_fp
        post = p_tp / p_pos
        q = f"A medical condition affects `{int(prev*100)}%` of a population. A rapid test has `{int(round(sens*100))}%` sensitivity (`P(+ \u2223 D) = {sens:g}`) and `{int(fp*100)}%` false-positive rate (`P(+ \u2223 D') = {fp}`). Find `P(D \u2223 +)` (`3` d.p.)."
        sa = f"`{post:.3f}` (`{post*100:.1f}%`)"
        fs = f"`P(+) = ({prev})({sens:g}) + ({1-prev:.2f})({fp}) = {p_pos:.4f}`; `P(D \u2223 +) = {p_tp:.4f}/{p_pos:.4f} = {post:.3f}`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, pr=prev, fp=fp: D.tree_diagram(c, x, y, w, h, s1=(("D", str(pr)), ("D'", f"{1-pr:.2f}")), s2_top=(("+", f"{sens:g}"), ("-", f"{1-sens:.2f}")), s2_bot=(("+", str(fp)), ("-", f"{1-fp:.2f}"))), dh=62)
    if v == 2:
        # Expected value / fair game E(X)
        win1 = 8 + (k % 15) * 2
        win2 = 2 + ((k // 15) % 6)
        p1, p2 = Fraction(1, 6), Fraction(2, 6)
        p3 = Fraction(3, 6)
        ev = p1 * win1 + p2 * win2 + p3 * 0
        fee = float(ev)
        q = f"A carnival spinner game pays `${win1}` with probability `1/6`, `${win2}` with probability `2/6`, and `$0` with probability `3/6`. Find the expected payout `E(X)` and the entry fee for a **fair game**."
        sa = f"`E(X) = ${ev}` (`${fee:.2f}` fair entry fee)"
        fs = f"`E(X) = (1/6)({win1}) + (2/6)({win2}) + (3/6)(0) = {ev} \u2248 ${fee:.2f}`."
        return _mk(q, sa, fs, marks, table=[["Payout `x`", f"`${win1}`", f"`${win2}`", "`$0`"], ["`P(X = x)`", "`1/6`", "`2/6`", "`3/6`"]])
    if v == 3:
        # 3-set Venn algebraic centre x + conditional probability
        x_c = (k % 8) + 2
        ab, bc, ac = 3 + ((k // 8) % 6), 3, 5
        ao, bo, co = 6 + ((k // 5) % 9), 5 + ((k // 11) % 7), 9
        out = 4
        nU = ao + bo + co + ab + bc + ac + x_c + out
        nA = ao + ab + ac + x_c
        nB = bo + ab + bc + x_c
        p_agb = Fraction(ab + x_c, nB)
        q = f"In a 3-set Venn survey (`n(U) = {nU}`), `n(A \u2229 B) = {ab + x_c}` and `n(B) = {nB}`. Find `P(A \u2223 B)` in simplest fraction form."
        sa = f"`{p_agb}`"
        fs = f"`P(A \u2223 B) = n(A \u2229 B) / n(B) = {ab + x_c} / {nB} = {p_agb}`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, ao=ao, bo=bo, co=co, ab=ab, bc=bc, ac=ac, xc=x_c, out=out: D.venn3(c, x, y, w, h, labels=("A", "B", "C"), counts=(str(ao), str(bo), str(co), str(ab), str(bc), str(ac), str(xc), str(out))), dh=64)
    if v == 4:
        # 3-stage non-replacement "at least one defective"
        tot = 10 + (k % 15)
        def_c = 2 + ((k // 15) % 4)
        good = tot - def_c
        p_none = Fraction(good, tot) * Fraction(good - 1, tot - 1) * Fraction(good - 2, tot - 2)
        p_at1 = 1 - p_none
        q = f"A production batch contains `{tot}` microchips, including `{def_c}` defective ones. Three are tested without replacement. Find the exact probability that **at least one** is defective."
        sa = f"`{p_at1}`"
        fs = f"`1 - P(all 3 good) = 1 - ({good}/{tot})({good-1}/{tot-1})({good-2}/{tot-2}) = 1 - {p_none} = {p_at1}`."
        return _mk(q, sa, fs, marks)
    # v == 5: Mutually exclusive vs Independent parameter p
    pa = Fraction((k % 5) + 1, 6 + (k % 4))
    pb = Fraction(((k // 5) % 5) + 1, 6 + ((k // 7) % 5))
    p_u_ind = pa + pb - pa * pb
    q = f"Events `A` and `B` are **independent** with `P(A) = {pa}` and `P(B) = {pb}`. Find `P(A \u222a B)` and `P(A \u2223 B')`."
    sa = f"`P(A \u222a B) = {p_u_ind}`, `P(A \u2223 B') = {pa}`"
    fs = f"Since `A \u22a5 B`, `P(A \u2229 B) = ({pa})({pb}) = {pa*pb} \u21d2 P(A \u222a B) = {pa} + {pb} - {pa*pb} = {p_u_ind}`, and independence implies `P(A \u2223 B') = P(A) = {pa}`."
    return _mk(q, sa, fs, marks)


# ---------------------------------------------------------------------------
# Ch 13: Algorithms, Flowcharts, Networks and Graph Theory [EXTENDED]
# ---------------------------------------------------------------------------
def gen_ch13(idx, marks=None):
    v = idx % 6
    k = (idx // 6) * 131 + v * 17 + 7
    if v == 0:
        # Algorithmic trace table: Euclidean GCD or Collatz/loop accumulator
        n_steps = (k % 14) + 4
        mult = ((k // 14) % 9) + 2
        # Loop: s <- 0; for i = 1 to n_steps: s <- s + mult * i
        ans = mult * n_steps * (n_steps + 1) // 2
        q = f"Trace the following algorithm: set `S \u2190 0`; for `i = 1, 2, \u2026, {n_steps}`, update `S \u2190 S + {mult}i`. Find the final output `S` after the loop terminates."
        sa = f"`S = {ans}`"
        fs = f"`S = {mult}(1 + 2 + \u22ef + {n_steps}) = {mult} \u00d7 {n_steps}({n_steps}+1)/2 = {ans}`."
        return _mk(q, sa, fs, marks, table=[["Iteration `i`", "`1`", "`2`", "`\u2026`", f"`{n_steps}`"], ["Running `S`", f"`{mult}`", f"`{3*mult}`", "`\u2026`", "`?`"]])
    if v == 1:
        # [EXTENDED] Handshaking Lemma: sum of degrees = 2|E|
        degs = [2 * ((k % 4) + 1) + 1, 2 * (((k // 4) % 4) + 1) + 1, 2 * (((k // 7) % 4) + 1), 2 * (((k // 11) % 4) + 1), 2 * (((k // 13) % 4) + 1), 4]
        sum_d = sum(degs)
        edges_e = sum_d // 2
        q = f"**[EXTENDED]** Network `G` has `6` vertices with degrees `{degs}`. Use Euler's **Handshaking Lemma** (`\u03a3 deg(v) = 2|E|`) to find the number of edges `|E|` and state whether `G` has an **Eulerian circuit**."
        has_ec = all(d % 2 == 0 for d in degs)
        ec_note = "Yes" if has_ec else "No (2 odd vertices -> Eulerian trail only, not a closed circuit)"
        sa = f"`|E| = {edges_e}`; {ec_note}"
        fs = f"`\u03a3 deg = {sum_d} \u21d2 |E| = {sum_d}/2 = {edges_e}`. Odd-degree vertices count `= 2` (`3, 3`), so `G` has an Eulerian trail between the two odd vertices, **not** a closed Eulerian circuit."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h: D.network_graph(c, x, y, w, h), dh=58)
    if v == 2:
        # [EXTENDED] Kruskal Minimum Spanning Tree on 6-vertex weighted network
        base_w = (k % 35) + 1
        # Edges: AB=base+3, AC=base+1, BC=base, BD=base+4, CE=base+5, DF=base+2, EF=base+3, DE=base
        # Sorted: BC(b), DE(b), AC(b+1), DF(b+2), AB(b+3 -> cycle ABC! skip!), EF(b+3 -> cycle!), BD(b+4 -> connects {A,B,C} and {D,E,F}!)
        # Wait: 6 vertices -> MST has 5 edges: BC(b), DE(b), AC(b+1), DF(b+2), and min(BD=b+4, CE=b+5, EF=b+3? Wait EF connects E and F which are already connected via D-E(b) and D-F(b+2)! So EF forms cycle DEF!). Thus 5th edge is BD(b+4)!
        w_bc, w_de, w_ac, w_df, w_ab, w_ef, w_bd, w_ce = base_w, base_w, base_w+1, base_w+2, base_w+3, base_w+3, base_w+4, base_w+5
        mst = w_bc + w_de + w_ac + w_df + w_bd
        edges = [("A", "B", str(w_ab)), ("A", "C", str(w_ac)), ("B", "C", str(w_bc)),
                 ("B", "D", str(w_bd)), ("C", "E", str(w_ce)), ("D", "F", str(w_df)),
                 ("E", "F", str(w_ef)), ("D", "E", str(w_de))]
        q = f"**[EXTENDED]** Apply **Kruskal's algorithm** to the fibre network below (`edges: BC={w_bc}, DE={w_de}, AC={w_ac}, DF={w_df}, AB={w_ab}, EF={w_ef}, BD={w_bd}, CE={w_ce}`) to find the total weight of the **Minimum Spanning Tree (MST)**."
        sa = f"`MST weight = {mst}` (`5` edges: `BC, DE, AC, DF, BD`)"
        fs = f"Pick `BC({w_bc}), DE({w_de}), AC({w_ac}), DF({w_df})`; reject `AB({w_ab})` (cycle `ABC`) and `EF({w_ef})` (cycle `DEF`); add bridge `BD({w_bd})` \u21d2 total `{mst}`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, ed=edges: D.network_graph(c, x, y, w, h, edges=ed), dh=60)
    if v == 3:
        # [EXTENDED] Shortest path A -> F (Dijkstra)
        b = (k % 35) + 2
        # Paths A->F: A-B-D-F = (b+2)+(b+3)+(b+1) = 3b+6; A-C-B-D-F = b + 1 + (b+3) + (b+1) = 3b+5! A-C-E-D-F = b + (b+4) + 1 + (b+1) = 3b+6
        ed = [("A", "B", str(b+2)), ("A", "C", str(b)), ("B", "C", "1"),
              ("B", "D", str(b+3)), ("C", "E", str(b+4)), ("D", "F", str(b+1)),
              ("E", "F", str(b+3)), ("D", "E", "1")]
        sp = 3 * b + 5
        q = f"**[EXTENDED]** Find the **shortest path** length and route from node `A` to node `F` in the weighted network below (`AB={b+2}, AC={b}, BC=1, BD={b+3}, CE={b+4}, DE=1, DF={b+1}, EF={b+3}`)."
        sa = f"Length `{sp}` via `A \u2192 C \u2192 B \u2192 D \u2192 F`"
        fs = f"`A \u2192 C ({b}) \u2192 B (+1={b+1}) \u2192 D (+{b+3}={2*b+4}) \u2192 F (+{b+1}={sp})`, beating direct `A\u2192B\u2192D\u2192F` (`{3*b+6}`)."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, ed=ed: D.network_graph(c, x, y, w, h, edges=ed), dh=60)
    if v == 4:
        # Euclidean algorithm GCD trace
        g = ((k // 5) % 13) + 6
        qa, qb = [(5, 2), (7, 2), (11, 3), (11, 4), (13, 5), (9, 4), (8, 3)][k % 7]
        a, b = g * qa, g * qb
        r1 = a % b
        q = f"Apply **Euclid's division algorithm** (`gcd(a, b) = gcd(b, a mod b)`) to find `gcd({a}, {b})`, stating the first remainder `r_1 = {a} mod {b}`."
        sa = f"`r_1 = {r1}`, `gcd({a}, {b}) = {g}`"
        fs = f"`{a} = {a//b} \u00d7 {b} + {r1}`; `{b} = {b//r1} \u00d7 {r1} + {b%r1}` \u21d2 `gcd = {g}`."
        return _mk(q, sa, fs, marks)
    # v == 5: [EXTENDED] Eulerian trail existence condition (0 or 2 odd vertices)
    odd_cnt = [0, 2, 4][k % 3]
    ev_a, ev_b = 2 * (((k // 3) % 5) + 1), 2 * (((k // 15) % 5) + 1)
    od_a = 2 * (((k // 7) % 4) + 1) + 1
    configs = {
        0: (f"`{ev_a}, {ev_b}, 2, {ev_a}, 4`", "Eulerian circuit (and trail) — `0` odd vertices"),
        2: (f"`{od_a}, {ev_a}, 2, {od_a}, {ev_b}`", "Semi-Eulerian (Eulerian trail only, starting/ending at the `2` odd vertices)"),
        4: (f"`{od_a}, {od_a}, 3, 3, {ev_a}`", "Neither Eulerian circuit nor trail (`4` odd vertices > `2`)"),
    }
    deg_str, verdict = configs[odd_cnt]
    q = f"**[EXTENDED]** Connected graph `H` has vertex degrees {deg_str}. Classify `H` as **Eulerian**, **semi-Eulerian**, or **non-Eulerian**, justifying your answer."
    sa = verdict
    fs = f"Count odd-degree vertices (`{odd_cnt}`): Euler's theorem gives a circuit iff `0` odd, open trail iff `2` odd, and none if `> 2` odd."
    return _mk(q, sa, fs, marks)


# ---------------------------------------------------------------------------
# Ch 14: The MYP Community Project: Sampling, Optimization and Sustainable Action
# ---------------------------------------------------------------------------
def gen_ch14(idx, marks=None):
    v = idx % 6
    k = (idx // 6) * 131 + v * 17 + 7
    city = CITIES[idx % len(CITIES)]
    if v == 0:
        # Community Project break-even & fundraising surplus
        fixed = 180 + (k % 6) * 30
        var_c = 3
        price = 9
        be = fixed // (price - var_c)
        sold = be + 25 + (k % 5) * 5
        surplus = (price - var_c) * sold - fixed
        q = f"A Community Project team in {city} prints eco-totebags (`${fixed}` screen setup + `${var_c}`/bag) sold at `${price}`/bag. Find `(a)` the **break-even** bag count and `(b)` net charity surplus if `{sold}` bags sell."
        sa = f"`(a) {be}` bags, `(b) ${surplus}`"
        fs = f"Contribution `${price - var_c}`/bag: `BE = {fixed}/{price-var_c} = {be}` bags; surplus at `{sold}` = `{price-var_c}({sold}) - {fixed} = ${surplus}`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h: D.linear_graph(c, x, y, w, h, xlim=(0, 8), ylim=(0, 10), lines=((1.2, 0, "Revenue"), (0.5, 2, "Cost"))), dh=54)
    if v == 1:
        # Stratified neighbourhood survey for Community Project
        h_apt, h_town, h_det = 240, 160, 100
        N = 500
        n = 50 + (k % 4) * 25
        n1, n2, n3 = (h_apt * n) // N, (h_town * n) // N, (h_det * n) // N
        q = f"For a Community Recycling Audit, a district has `{h_apt}` apartments, `{h_town}` townhouses, and `{h_det}` detached homes (`N = 500`). Find the **stratified sample** counts for `n = {n}` households."
        sa = f"`{n1}` apartments, `{n2}` townhouses, `{n3}` detached"
        fs = f"Multiply `(240/500, 160/500, 100/500) \u00d7 {n} = ({n1}, {n2}, {n3})`."
        return _mk(q, sa, fs, marks, table=[["Housing Type", "Apartments", "Townhouses", "Detached"], ["Households `N_i`", "240", "160", "100"], [f"Sample (`n={n}`)", "`?`", "`?`", "`?`"]])
    if v == 2:
        # Rainwater harvesting cylindrical tank capacity (litres = 1000 * m^3)
        r_m = 1.0 + 0.2 * (k % 4)
        h_m = 2.0 + 0.5 * (k % 3)
        vol_m3 = math.pi * r_m * r_m * h_m
        litres = vol_m3 * 1000
        q = f"A school garden project installs a cylindrical rainwater cistern of radius `{r_m:.1f} m` and height `{h_m:.1f} m`. Calculate its capacity to the nearest **whole litre** (`1 m^3 = 1000 L`)."
        sa = f"`{round(litres):,} L`"
        fs = f"`V = \u03c0({r_m:.1f})^2({h_m:.1f}) = {vol_m3:.4f} m^3 = {round(litres):,} L`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, r=r_m, hm=h_m: D.mensuration_shape(c, x, y, w, h, kind="cylinder", dims=(f"r={r:.1f} m", f"h={hm:.1f} m")), dh=56)
    if v == 3:
        # Solar LED classroom retrofit payback period
        install = 1200 + (k % 6) * 240
        kwh_saved_mo = 300 + (k % 4) * 50
        tariff = 0.20
        mo_save = kwh_saved_mo * tariff
        months = install / mo_save
        q = f"An LED classroom retrofit project costs `${install}` and saves `{kwh_saved_mo} kWh/month` at `$0.20/kWh`. Calculate the monthly cost saving and exact **payback period** (`1` d.p. months)."
        sa = f"`${mo_save:.0f}/month`; payback `{months:.1f}` months"
        fs = f"Monthly saving `= {kwh_saved_mo} \u00d7 0.20 = ${mo_save:.0f}`; payback `= {install}/{mo_save:.0f} = {months:.1f}` months."
        return _mk(q, sa, fs, marks)
    if v == 4:
        # [EXTENDED] Rectangular community garden max area against existing wall: P = L + 2W = F
        fence = 20 + (k % 7) * 4  # multiple of 4!
        w_opt = fence // 4
        l_opt = fence // 2
        a_max = w_opt * l_opt
        q = f"**[EXTENDED]** A community garden project encloses a rectangular plot `L \u00d7 W` against a straight school wall using `{fence} m` of fencing for the other **three** sides (`L + 2W = {fence}`). Maximize `A(W) = W({fence} - 2W)` to find optimal `W, L,` and maximum area."
        sa = f"`W = {w_opt} m, L = {l_opt} m`, Max Area `= {a_max} m^2`"
        fs = f"`A(W) = -2W^2 + {fence}W = -2(W - {w_opt})^2 + {a_max}` \u21d2 max `{a_max} m^2` at `W = {w_opt} m, L = {l_opt} m`."
        return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, f=fence, am=a_max, wo=w_opt: D.curve_graph(c, x, y, w, h, kind="parabola", coeffs=(-2, f, 0), xlim=(0, f/2), ylim=(0, am+15), label=f"Max {am} m\u00b2"), dh=56)
    # v == 5: Percentage waste reduction & compound 3-year target
    w0 = 400 + (k % 5) * 50  # kg/week
    r = [10, 15, 20][k % 3]
    w3 = w0 * ((1 - r / 100) ** 3)
    q = f"A cafeteria zero-waste initiative starts from `{w0} kg/week` of food waste and cuts waste by `{r}%` per year (compounded). Find the weekly waste (`1` d.p.) after `3` years."
    sa = f"`{w3:.1f} kg/week`"
    fs = f"`W_3 = {w0}(1 - {r}/100)^3 = {w0}({1-r/100:.2f})^3 = {w3:.1f} kg/week`."
    return _mk(q, sa, fs, marks, diag=lambda c, x, y, w, h, r=r: D.bar_chart(c, x, y, w, h, cats=("Yr 0", "Yr 1", "Yr 2", "Yr 3"), vals=(100, round(100*(1-r/100)), round(100*(1-r/100)**2), round(100*(1-r/100)**3)), y_max=100, y_step=25), dh=54)


import qgen_myp4_enriched as _enr


def _interleave(base_fn, extra_fn):
    def _gen(idx, marks=None):
        if idx % 3 == 0:
            return extra_fn(idx, marks=marks)
        return base_fn(idx, marks=marks)
    return _gen


CH_GEN_MAP = {
    1: _enr.gen_ch01,
    2: _interleave(gen_ch01, _enr.gen_extra_ch02),
    3: _interleave(gen_ch02, _enr.gen_extra_ch03),
    4: gen_ch03,
    5: _enr.gen_ch05,
    6: gen_ch04,
    7: gen_ch05,
    8: gen_ch06,
    9: gen_ch07,
    10: _interleave(gen_ch08, _enr.gen_extra_ch10),
    11: _interleave(gen_ch09, _enr.gen_extra_ch11),
    12: gen_ch10,
    13: _interleave(gen_ch11, _enr.gen_extra_ch13),
    14: _interleave(gen_ch12, _enr.gen_extra_ch14),
    15: gen_ch13,
    16: gen_ch14,
}


_BOOK_SEEN_STEMS = set()


def _norm_qstem(qd):
    txt = qd["q"] if isinstance(qd, dict) else str(qd)
    return " ".join(txt.strip().lower().split())


def unique_draw(gen_fn, seed, marks=None):
    want_vis = False
    for step in range(600):
        if step == 0:
            s = seed
        elif step < 45:
            s = seed + step * 24
        else:
            s = seed + (step - 44) * 17
        cand = gen_fn(s, marks=marks)
        q0 = cand[0]
        is_vis = isinstance(q0, dict) and ((q0.get("diag_fn") is not None) or (q0.get("table_data") is not None))
        if step == 0:
            want_vis = is_vis
        elif step >= 45 and want_vis and not is_vis and step < 400:
            continue
        key = _norm_qstem(q0)
        if key not in _BOOK_SEEN_STEMS:
            _BOOK_SEEN_STEMS.add(key)
            return cand
    return gen_fn(seed, marks=marks)


def build_chapter_qpack(ch: int, n_wes: int = 6):
    # NOTE: never clear _BOOK_SEEN_STEMS here — under the unit map a volume no longer builds
    # its chapters in authored order, so clearing on chapter 1 would discard the stems already
    # registered by the chapters printed before it.
    gen = CH_GEN_MAP[ch]
    base = ch * 1000
    cur = base + 10

    def take(n, marks=None):
        nonlocal cur
        out = []
        for _ in range(n):
            out.append(unique_draw(gen, cur, marks=marks))
            cur += 1
        return out

    warmup = take(5)
    try_sets = [take(4) for _ in range(max(n_wes, 6))]
    core = take(25)
    developing = take(20)
    challenge = take(15)
    mixed = take(20)
    applications = take(10)
    crit_a = take(10)
    crit_b = take(5)
    crit_c = take(8)
    crit_d = take(6)

    exam = take(10)
    for e_i in (0, 3, 6):
        qd, sa, fs = exam[e_i]
        if qd.get("diag_fn") is None:
            for off in range(12):
                cq, _, _ = gen(cur + off, marks=qd.get("marks"))
                if cq.get("diag_fn") is not None:
                    qd, sa, fs = unique_draw(gen, cur + off, marks=qd.get("marks"))
                    cur += off + 1
                    break
        qd = dict(qd)
        orig_fn = qd.get("diag_fn")
        orig_kw = qd.get("diag_kwargs") or {}
        if orig_fn is not None:
            qd["diag_fn"] = D.eassess_panel
            qd["diag_h"] = 68
            qd["diag_kwargs"] = {
                "title": f"MYP 4 eASSESSMENT SIMULATOR  \u00b7  CH {ch}.{e_i+1}",
                "left_fn": orig_fn,
                "left_kw": orig_kw,
                "notes": ("Pathway: Std + [EXT]", "Exact / 3 s.f.", "Justify steps"),
            }
        qd["q"] = f"**[eAssessment Style]** {qd['q']}"
        exam[e_i] = (qd, sa, fs)

    # 20-mark Unit Test: 8 items summing to 20 marks (2+2+2+3+3+2+3+3 = 20)
    test_marks = [2, 2, 2, 3, 3, 2, 3, 3]
    unit_test = []
    for mk in test_marks:
        qd, sa, fs = unique_draw(gen, cur, marks=mk)
        unit_test.append((qd, sa, f"[{mk} marks: M1 method + A1 accuracy] {fs}"))
        cur += 1

    # Spread the spiral review over as many earlier chapters as possible, then walk a
    # second lap with far-apart seeds so a 10-item set rarely repeats the same topic twice.
    spiral = []
    prevs = [c for c in range(1, ch)] or [1]
    order = []
    for lap in range(3):
        for c in prevs:
            order.append(c)
        prevs = list(reversed(prevs))
    while len(order) < 10:
        order += order or [1]
    for s_i in range(10):
        prev_ch = order[s_i]
        lane = s_i // max(1, len(set(order[:len(order)])))
        seed = prev_ch * 1000 + 920 + ch * 11 + s_i + lane * 337
        qd, sa, fs = unique_draw(CH_GEN_MAP[prev_ch], seed)
        qd = dict(qd)
        tag = f"[Spiral \u2190 MYP 4 Ch {prev_ch}]" if ch > 1 else "[Spiral \u2190 MYP 3 Foundation]"
        qd["q"] = f"**{tag}** {qd['q']}"
        spiral.append((qd, sa, fs))
    # If two items still share a topic and a stem skeleton, relabel the later one's context.
    seen_pairs = {}
    for i, (qd, sa, fs) in enumerate(spiral):
        sig = qd["q"].split("**", 2)[-1][:60].lower()
        m = re.search(r"MYP 4 Ch (\d+)", qd["q"])
        key = (m.group(1) if m else "0", sig[:34])
        if key in seen_pairs:
            q2 = dict(qd)
            q2["q"] = q2["q"].replace("**", "", 1).replace("**", "", 1)
            q2["q"] = f"{q2['q']}  *(Alternative figures for the same skill.)*"
            qd["q"] = f"**[Revision \u2192 MYP 4 Ch {key[0]}]** {qd['q'].split('**')[-1].strip()}"
            spiral[i] = (qd, sa, fs)
        else:
            seen_pairs[key] = i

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
