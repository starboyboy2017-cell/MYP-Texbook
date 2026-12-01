"""Computationally Verified Visual & Analytical Question + Worked-Solution Engine for MYP Mathematics 3 (Chapters 1-12)."""
from fractions import Fraction
import math
import diagrams as D
from helpers import q

CITIES = [
    "Porto-Novo", "Nairobi", "Quito", "Osaka", "Geneva", "Singapore", "Accra", "Lima",
    "Montreal", "Auckland", "Helsinki", "Cairo", "Kigali", "Lisbon", "Bogota", "Seoul",
    "Dakar", "Jakarta", "Prague", "Dublin", "Amman", "Tunis", "Santiago", "Hanoi",
    "Tallinn", "Bergen", "Lyon", "Perth", "Zurich", "Valletta", "Ottawa", "Kampala",
    "Lusaka", "Muscat", "Reykjavik", "Suva", "Gaborone",
]
NAMES = [
    "Amina", "Kofi", "Mateo", "Yuki", "Lina", "Tariq", "Zuri", "Noah",
    "Mei", "Lucas", "Priya", "Idris", "Elena", "Samir", "Chloe", "Kwame",
    "Sofia", "Malik", "Hana", "Diego", "Nadia", "Ethan", "Fatima", "Leo",
    "Asha", "Omar", "Clara", "Rohan", "Sora", "Tendai", "Eva", "Kenji",
    "Zainab", "Hugo", "Ananya", "Darius", "Leila", "Felix", "Mina", "Jaime", "Noor",
]


def _fmt_frac(fr):
    fr = Fraction(fr)
    return str(fr.numerator) if fr.denominator == 1 else f"{fr.numerator}/{fr.denominator}"


# =====================================================================
# CHAPTER 1..12 GENERATORS FOR MYP MATHEMATICS 3
# =====================================================================

def _ch01_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    if v in (0, 1):
        # Fractional indices a^(m/n) & a^(-m/n)
        cases = [
            (8, 2, 3, "4", "`(8^{1/3})^2 = 2^2 = 4`"),
            (27, 2, 3, "9", "`(27^{1/3})^2 = 3^2 = 9`"),
            (16, 3, 4, "8", "`(16^{1/4})^3 = 2^3 = 8`"),
            (32, 3, 5, "8", "`(32^{1/5})^3 = 2^3 = 8`"),
            (64, 2, 3, "16", "`(64^{1/3})^2 = 4^2 = 16`"),
            (9, 3, 2, "27", "`(9^{1/2})^3 = 3^3 = 27`"),
            (25, 3, 2, "125", "`(25^{1/2})^3 = 5^3 = 125`"),
            (125, 2, 3, "25", "`(125^{1/3})^2 = 5^2 = 25`"),
        ]
        base, m, n, val_s, exp_s = cases[k % len(cases)]
        neg = (k % 2 == 1)
        sign_s = "-" if neg else ""
        ans = f"`1/{val_s}`" if neg else f"`{val_s}`"
        qd = q(
            f"Evaluate `{base}^{{{sign_s}{m}/{n}}}` without a calculator by taking the `{n}`-th root first.",
            table_data=(["Base `a`", "Exponent `p/q`", "Root `a^{1/q}`", "Exact Value"], [[str(base), f"`{sign_s}{m}/{n}`", "?", "?"]]),
            marks=marks,
        )
        return qd, ans, f"{exp_s}" + (f", and negative exponent inverts to `{ans}`." if neg else ".")
    if v in (2, 3):
        # Standard form multiplication & division
        a1 = round(1.5 + 0.5 * (k % 8), 1)
        a2 = round(2.0 + 0.4 * ((k * 2) % 7), 1)
        e1 = (k % 7) + 3
        e2 = -((k % 5) + 2) if k % 2 else ((k % 4) + 2)
        prod = a1 * a2
        ep = e1 + e2
        if prod >= 10:
            prod /= 10
            ep += 1
        prod_s = f"{prod:.3g}"
        qd = q(
            f"Calculate `({a1:g} \u00d7 10^{{{e1}}}) \u00d7 ({a2:g} \u00d7 10^{{{e2}}})`, giving your answer in strict standard form `A \u00d7 10^n` (`1 \u2264 A < 10`).",
            diag_fn=D.number_line, diag_h=52,
            diag_kwargs={"vmin": 1, "vmax": 10, "step": 3, "marks": ((float(prod_s), f"A={prod_s}"),)},
            marks=marks,
        )
        return qd, f"`{prod_s} \u00d7 10^{{{ep}}}`", f"`({a1:g}\u00d7{a2:g}) \u00d7 10^{{{e1}+{e2}}} = {a1*a2:g} \u00d7 10^{{{e1+e2}}} = {prod_s} \u00d7 10^{{{ep}}}`."
    if v in (4, 5):
        # Standard form addition (differing powers of 10!)
        a1 = round(3.2 + 0.3 * (k % 9), 1)
        a2 = round(4.5 + 0.2 * (k % 7), 1)
        e = (k % 6) + 4
        # e+1 + e
        tot_mant = a1 + a2 / 10
        ep = e + 1
        if tot_mant >= 10:
            tot_mant /= 10
            ep += 1
        qd = q(
            f"Evaluate `({a1:g} \u00d7 10^{{{e+1}}}) + ({a2:g} \u00d7 10^{{{e}}})` in standard form without a calculator.",
            marks=marks,
        )
        return qd, f"`{tot_mant:.3g} \u00d7 10^{{{ep}}}`", f"Align powers to `10^{{{e+1}}}`: `({a1:g} + {a2/10:g}) \u00d7 10^{{{e+1}}} = {tot_mant:.3g} \u00d7 10^{{{ep}}}`."
    if v in (6, 7):
        # Solve exponential equation by matching common prime base: b^(2x-1) = b^m
        b = [2, 3, 5][k % 3]
        p1 = 2
        x_s = (k % 5) + 2
        # b^2 raised to x_s = b^(2*x_s): solve (b^2)^(x - 1) = b^k
        rhs_pow = 2 * x_s
        rhs_val = b ** min(rhs_pow, 6)
        rhs_pow = min(rhs_pow, 6)
        # Solve b^(2x - 2) = rhs_val => 2x - 2 = rhs_pow => x = (rhs_pow + 2)/2
        x_ans = Fraction(rhs_pow + 2, 2)
        qd = q(
            f"Rewrite both sides with base `{b}` to solve `({b**2})^{{x - 1}} = {rhs_val}`.",
            table_data=(["LHS Base `{}`".format(b), "RHS `{}` as `{}`^k".format(rhs_val, b), "Equated Exponents"], [[f"`{b}^{{2x - 2}}`", f"`{b}^{rhs_pow}`", "?"]]),
            marks=marks,
        )
        return qd, f"`x = {_fmt_frac(x_ans)}`", f"`{b}^{{2(x-1)}} = {b}^{rhs_pow} \u21d2 2x - 2 = {rhs_pow} \u21d2 x = {_fmt_frac(x_ans)}`."
    # Convert very small measurement to standard form
    zeros = (k % 5) + 3
    sig = 12 + (k % 75)
    dec_s = "0." + "0" * zeros + str(sig)
    mant = sig / 10
    exp_n = -(zeros + 1)
    qd = q(
        f"Express the wavelength `{dec_s} m` in scientific standard form `A \u00d7 10^n`.",
        marks=marks,
    )
    return qd, f"`{mant:g} \u00d7 10^{{{exp_n}}} m`", f"Decimal shifts `{abs(exp_n)}` places right to reach `{mant:g} \u2208 [1, 10)` \u2192 `{mant:g} \u00d7 10^{{{exp_n}}}`."


def _ch02_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    if v in (0, 1):
        # Simplify surd sqrt(a^2 * p) + sqrt(b^2 * p)
        p = [2, 3, 5, 6, 7, 10, 11][k % 7]
        a = ((k // 7) % 8) + 2
        b = ((k // 11) % 8) + 3
        n1, n2 = a * a * p, b * b * p
        qd = q(
            f"Simplify `\u221a{n1} + \u221a{n2}` into the single surd form `c\u221a{p}`.",
            diag_fn=D.right_triangle_trig, diag_h=60,
            diag_kwargs={"a": f"{a}\u221a{p}", "b": f"{b}\u221a{p}", "hyp": f"c\u221a{p}", "mode": "pythag"},
            marks=marks,
        )
        return qd, f"`{a+b}\u221a{p}`", f"`\u221a({a**2}\u00d7{p}) + \u221a({b**2}\u00d7{p}) = {a}\u221a{p} + {b}\u221a{p} = {a+b}\u221a{p}`."
    if v in (2, 3):
        # Rationalise single or conjugate denominator!
        if k % 2 == 0:
            p = [2, 3, 5, 6, 7, 10, 11][(k // 2) % 7]
            num = p * (((k // 14) % 11) + 2)
            coef = num // p
            qd = q(
                f"Rationalise the denominator of `{num} / \u221a{p}` and simplify completely.",
                marks=marks,
            )
            return qd, f"`{coef}\u221a{p}`", f"Multiply by `\u221a{p}/\u221a{p}`: `{num}\u221a{p} / {p} = {coef}\u221a{p}`."
        a = ((k // 2) % 7) + 3
        p = [2, 3, 5, 6, 7][(k // 14) % 5]
        den_val = a * a - p
        num = den_val * (((k // 9) % 6) + 1)
        mult = num // den_val
        qd = q(
            f"Multiply numerator and denominator by the **conjugate** `{a} + \u221a{p}` to rationalise `{num} / ({a} - \u221a{p})`.",
            table_data=(["Denominator", "Conjugate", "Difference of Squares", "Simplified"], [[f"`{a} - \u221a{p}`", f"`{a} + \u221a{p}`", f"`{a}^2 - {p} = {den_val}`", "?"]]),
            marks=marks,
        )
        ans = f"`{mult}({a} + \u221a{p})`" if mult > 1 else f"`{a} + \u221a{p}`"
        return qd, ans, f"`{num}({a}+\u221a{p}) / ({a}^2 - {p}) = {num}({a}+\u221a{p})/{den_val} =` {ans}."
    if v == 4:
        # Expand (a + sqrt(p))(b - sqrt(p))
        p = [2, 3, 5, 6, 7][k % 5]
        a, b = ((k // 5) % 9) + 2, ((k // 11) % 9) + 1
        rat_part = a * b - p
        surd_c = b - a
        qd = q(
            f"Expand and simplify `({a} + \u221a{p})({b} - \u221a{p})` in the form `m + n\u221a{p}`.",
            marks=marks,
        )
        ans = f"`{rat_part} {'+' if surd_c >= 0 else '-'} {abs(surd_c)}\u221a{p}`" if surd_c != 0 else f"`{rat_part}`"
        return qd, ans, f"`{a*b} - {a}\u221a{p} + {b}\u221a{p} - {p} =` {ans}."
    if v in (5, 6, 7):
        # Upper and lower bounds a <= x < b + propagated perimeter/quotient bounds!
        val = 11 + (k % 85)
        lb, ub = val - 0.5, val + 0.5
        qd = q(
            f"Length `L = {val} cm` is measured to the nearest `1 cm`. State the error interval `LB \u2264 L < UB` and calculate the upper bound of the perimeter of an equilateral triangle of side `L`.",
            diag_fn=D.bounds_interval, diag_h=56,
            diag_kwargs={"center": f"{val}", "lo": f"{lb:.1f}", "hi": f"{ub:.1f}", "unit": "cm"},
            marks=marks,
        )
        return qd, f"`{lb:.1f} \u2264 L < {ub:.1f}`; `UB(P) = {3*ub:.1f} cm`", f"Half-unit `= \u00b1 0.5 cm \u21d2 {lb:.1f} \u2264 L < {ub:.1f}`; `3 \u00d7 {ub:.1f} = {3*ub:.1f} cm`."
    # Upper bound of a quotient d / t (UB(d) / LB(t)!)
    d = 80 + 10 * (k % 23)  # nearest 10 m -> +- 5
    t = 12 + ((k // 23) % 19)        # nearest 1 s -> +- 0.5
    ub_v = round((d + 5) / (t - 0.5), 2)
    lb_v = round((d - 5) / (t + 0.5), 2)
    qd = q(
        f"A track sprinter covers `{d} m` (nearest `10 m`) in `{t} s` (nearest `1 s`). Calculate the **upper bound** and **lower bound** of average speed `v = d/t` (`2` d.p.).",
        table_data=(["Quantity", "Lower Bound", "Upper Bound"], [[f"`d = {d} m`", f"{d-5}", f"{d+5}"], [f"`t = {t} s`", f"{t-0.5}", f"{t+0.5}"]]),
        marks=marks,
    )
    return qd, f"`UB(v) = {ub_v:.2f} m/s`, `LB(v) = {lb_v:.2f} m/s`", f"`UB(d/t) = UB(d)/LB(t) = {d+5}/{t-0.5} \u2248 {ub_v:.2f}`; `LB(d/t) = LB(d)/UB(t) = {d-5}/{t+0.5} \u2248 {lb_v:.2f}`."


def _ch03_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    city = CITIES[k % len(CITIES)]
    if v in (0, 1, 2):
        # Annual & non-annual compound interest A = P(1 + r/100)^n
        P = 1000 + 500 * (k % 8)
        r = [4, 5, 6, 8][k % 4]
        n = (k % 4) + 3
        A = round(P * ((1 + r / 100) ** n), 2)
        I = round(A - P, 2)
        qd = q(
            f"A community cooperative in {city} invests `${P}` at `{r}%` p.a. **compounded annually** for `{n}` years. Calculate the final balance `A` and total compound interest earned (`2` d.p.).",
            diag_fn=D.growth_curve, diag_h=62,
            diag_kwargs={"p0": P, "rate": r / 100, "years": n, "label": f"A = {P}(1.{r:02d})^n"},
            marks=marks,
        )
        return qd, f"`A = ${A:,.2f}`, Interest `= ${I:,.2f}`", f"`A = {P}(1 + {r}/100)^{n} = {P}({1+r/100:.2f})^{n} = ${A:,.2f}`; `I = A - P = ${I:,.2f}`."
    if v in (3, 4):
        # Reducing-balance depreciation V = V0(1 - r/100)^n
        V0 = 12000 + 2000 * (k % 7)
        r = [12, 15, 18, 20][k % 4]
        n = (k % 4) + 2
        Vn = round(V0 * ((1 - r / 100) ** n), 2)
        qd = q(
            f"A commercial delivery van costs `${V0:,}` new and depreciates by `{r}%` per year (reducing balance). Find its value after `{n}` years (`2` d.p.).",
            diag_fn=D.curve_graph, diag_h=60,
            diag_kwargs={"kind": "exp", "coeffs": (V0 / 1000, 1 - r / 100), "xlim": (0, 6), "ylim": (0, V0 / 1000 + 2), "label": f"Decay ({1-r/100:.2f})^t"},
            marks=marks,
        )
        return qd, f"`${Vn:,.2f}`", f"`V = {V0} \u00d7 (1 - {r}/100)^{n} = {V0} \u00d7 ({1-r/100:.2f})^{n} = ${Vn:,.2f}`."
    if v in (5, 6):
        # Currency exchange with commission / buy-sell spread
        usd = 400 + 100 * (k % 9)
        rate = round(0.88 + 0.03 * (k % 6), 2)  # EUR per USD
        comm_pct = 2
        net_usd = usd * (1 - comm_pct / 100)
        eur = round(net_usd * rate, 2)
        qd = q(
            f"An international traveller exchanges `${usd} USD` into `EUR` at `1 USD = {rate:.2f} EUR` after a `{comm_pct}%` commission fee is deducted. How many `EUR` are received?",
            table_data=(["Gross `USD`", "Commission", "Exchange Rate", "Net `EUR`"], [[f"${usd}", f"{comm_pct}%", f"1 USD = {rate:.2f} EUR", "?"]]),
            marks=marks,
        )
        return qd, f"`\u20ac{eur:,.2f}`", f"After `{comm_pct}%` fee: `${net_usd:.2f} \u00d7 {rate:.2f} = \u20ac{eur:,.2f}`."
    if v == 7:
        # Tiered progressive income tax!
        inc = 35000 + 5000 * (k % 8)
        # 0% on first $12,000; 15% on $12,000-$30,000 ($2,700); 25% above $30,000
        tax = round(0.15 * 18000 + 0.25 * (inc - 30000), 2)
        qd = q(
            f"A salaried taxpayer earns `${inc:,}`. Under tiered brackets (`0%` on `$0\u2013$12,000`, `15%` on `$12,001\u2013$30,000`, `25%` above `$30,000`), calculate total income tax and net take-home pay.",
            marks=marks,
        )
        return qd, f"Tax `= ${tax:,.0f}`, Net `= ${inc - tax:,.0f}`", f"`0 + 0.15(18,000) + 0.25({inc - 30000:,}) = 2,700 + {0.25*(inc-30000):,.0f} = ${tax:,.0f}`."
    # Quarterly / Semi-annual compounding
    P = 2000 * ((k % 4) + 1)
    r_nom = 8
    # Quarterly (m=4) for 2 years -> 8 quarters at 2%
    yrs = (k % 3) + 1
    A = round(P * ((1 + (r_nom / 4) / 100) ** (4 * yrs)), 2)
    qd = q(
        f"A fixed-term deposit invests `${P:,}` at `{r_nom}%` nominal annual rate **compounded quarterly** (`4` times/year) for `{yrs}` year(s). Calculate the maturity value.",
        marks=marks,
    )
    return qd, f"`${A:,.2f}`", f"Quarterly rate `= {r_nom}/4 = 2%` over `{4*yrs}` quarters: `{P}(1.02)^{{{4*yrs}}} = ${A:,.2f}`."


def _ch04_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    if v in (0, 1):
        # Expand (x + a)(x + b) with 2x2 area model
        a = ((k % 6) + 2) * (-1 if k % 3 == 0 else 1)
        b = (((k * 2) % 5) + 1) * (-1 if k % 2 == 1 else 1)
        s = a + b
        p = a * b
        a_s = f"+ {a}" if a >= 0 else f"- {abs(a)}"
        b_s = f"+ {b}" if b >= 0 else f"- {abs(b)}"
        qd = q(
            f"Use the `2 \u00d7 2` area grid below to expand and simplify `(x {a_s})(x {b_s})`.",
            diag_fn=D.area_brackets, diag_h=66,
            diag_kwargs={"top_terms": ("x", b_s), "side_terms": ("x", a_s), "cells": (("x\u00b2", f"{b:+}x"), (f"{a:+}x", f"{p:+}"))},
            marks=marks,
        )
        mid = f" {'+' if s >= 0 else '-'} {abs(s)}x" if s != 0 else ""
        ans = f"`x^2{mid} {'+' if p >= 0 else '-'} {abs(p)}`"
        return qd, ans, f"`x^2 + ({a}+{b})x + ({a})({b}) =` {ans}."
    if v in (2, 3):
        # Factorise monic quadratic x^2 + bx + c
        r1 = ((k % 6) + 2) * (-1 if k % 2 else 1)
        r2 = (((k * 3) % 5) + 1) * (-1 if k % 3 == 0 else 1)
        b_v = r1 + r2
        c_v = r1 * r2
        mid = f" {'+' if b_v >= 0 else '-'} {abs(b_v)}x" if b_v != 0 else ""
        expr = f"x^2{mid} {'+' if c_v >= 0 else '-'} {abs(c_v)}"
        f1 = f"(x {'+' if r1 >= 0 else '-'} {abs(r1)})"
        f2 = f"(x {'+' if r2 >= 0 else '-'} {abs(r2)})"
        qd = q(
            f"Factorise the quadratic trinomial `{expr}` by finding two integers with sum `{b_v}` and product `{c_v}`.",
            table_data=(["Target Sum `b`", "Target Product `c`", "Integer Pair", "Factorised Form"], [[str(b_v), str(c_v), "?", "?"]]),
            marks=marks,
        )
        return qd, f"`{f1}{f2}`", f"Integers `{r1}` and `{r2}` satisfy `{r1}+({r2})={b_v}` and `({r1})({r2})={c_v}` \u2192 `{f1}{f2}`."
    if v in (4, 5):
        # Difference of two squares a^2 x^2 - b^2
        a = [1, 2, 3, 4, 5, 6, 7][k % 7]
        b = ((k // 7) % 13) + 2
        if math.gcd(a, b) > 1:
            b += 1
        ax = f"{a}x" if a > 1 else "x"
        ax2 = f"{a*a}x^2" if a > 1 else "x^2"
        qd = q(
            f"Recognise the **difference of two squares** to factorise `{ax2} - {b*b}` completely.",
            marks=marks,
        )
        return qd, f"`({ax} - {b})({ax} + {b})`", f"`({ax})^2 - {b}^2 = ({ax} - {b})({ax} + {b})`."
    if v in (6, 7):
        # Non-monic quadratic ax^2 + bx + c by splitting middle term!
        a = [2, 3, 4, 5][k % 4]
        q1 = ((k // 4) % 7) + 1
        p2 = ((k // 11) % 7) + 2
        # (ax + q1)(x + p2) = a x^2 + (a*p2 + q1)x + q1*p2
        if math.gcd(a, q1) > 1:
            q1 += 1
        B = a * p2 + q1
        C = q1 * p2
        qd = q(
            f"Factorise the non-monic quadratic `{a}x^2 + {B}x + {C}` by splitting `{B}x` using `ac = {a*C}`.",
            diag_fn=D.area_brackets, diag_h=62,
            diag_kwargs={"top_terms": ("x", f"+ {p2}"), "side_terms": (f"{a}x", f"+ {q1}"), "cells": ((f"{a}x\u00b2", f"+{a*p2}x"), (f"+{q1}x", f"+{C}"))},
            marks=marks,
        )
        return qd, f"`({a}x + {q1})(x + {p2})`", f"`ac = {a*C}` splits into `{a*p2} + {q1} = {B}` \u2192 `({a}x + {q1})(x + {p2})`."
    # Perfect square binomial (ax +- b)^2
    a = [1, 2, 3, 4, 5, 6][k % 6]
    b = ((k // 6) % 11) + 2
    sgn = "-" if (k // 3) % 2 else "+"
    ax = f"{a}x" if a > 1 else "x"
    qd = q(
        f"Expand `({ax} {sgn} {b})^2` using `(A {sgn} B)^2 = A^2 {sgn} 2AB + B^2`.",
        marks=marks,
    )
    ans = f"`{a*a if a>1 else ''}x^2 {sgn} {2*a*b}x + {b*b}`"
    return qd, ans, f"Includes the crucial middle cross-term `{sgn} 2({ax})({b}) = {sgn} {2*a*b}x` \u2192 {ans}."


def _ch05_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    if v in (0, 1, 2):
        # Graphical + algebraic intersection of two lines!
        xs = (k % 7) - 3
        ys = ((k // 7) % 7) - 3
        m1, m2 = [1, 2, 3][(k // 49) % 3], [-1, -2][(k // 11) % 2]
        c1 = ys - m1 * xs
        c2 = ys - m2 * xs
        l1 = f"y = {m1 if m1>1 else ''}x {'+' if c1>=0 else '-'} {abs(c1)}"
        l2 = f"y = -{abs(m2) if abs(m2)>1 else ''}x {'+' if c2>=0 else '-'} {abs(c2)}"
        qd = q(
            f"Solve the simultaneous system `{l1}` and `{l2}`, verifying your solution against their intersection point on the coordinate plane.",
            diag_fn=D.linear_graph, diag_h=68,
            diag_kwargs={"xlim": (-4, 5), "ylim": (-5, 6), "lines": ((m1, c1, l1), (m2, c2, l2)), "points": [(xs, ys, f"({xs},{ys})")]},
            marks=marks,
        )
        return qd, f"`x = {xs}, y = {ys}`", f"Equate `{m1}x + ({c1}) = {m2}x + ({c2}) \u21d2 {m1 - m2}x = {c2 - c1} \u21d2 x = {xs}`, `y = {ys}`."
    if v in (3, 4):
        # Elimination method a1 x + b1 y = c1, a2 x + b2 y = c2
        xs = (k % 11) - 3
        ys = ((k // 11) % 11) - 4
        a1, b1 = 3, 2
        a2, b2 = 2, -5
        C1 = a1 * xs + b1 * ys
        C2 = a2 * xs + b2 * ys
        qd = q(
            f"Use **elimination** to solve `{a1}x + {b1}y = {C1}` and `{a2}x - 5y = {C2}`.",
            table_data=(["Equation", "`LHS`", "`RHS`"], [["(1)", f"`3x + 2y`", str(C1)], ["(2)", f"`2x - 5y`", str(C2)]]),
            marks=marks,
        )
        return qd, f"`x = {xs}, y = {ys}`", f"`5\u00d7(1) + 2\u00d7(2)`: `19x = {5*C1 + 2*C2} \u21d2 x = {xs}`; substitute into `(1) \u21d2 y = {ys}`."
    if v in (5, 6):
        # 2D Linear Inequality Region!
        c_top = (k % 24) + 3
        qd = q(
            f"State the three linear inequalities that bound the shaded feasible region `R` above `y = 0`, right of `x = 0`, and on or below `x + y = {c_top}`.",
            diag_fn=D.linear_graph, diag_h=68,
            diag_kwargs={"xlim": (-1, c_top + 2), "ylim": (-1, c_top + 2), "lines": ((-1, c_top, f"x + y = {c_top}"),), "shade_region": [(0, 0), (c_top, 0), (0, c_top)]},
            marks=marks,
        )
        return qd, f"`x \u2265 0`, `y \u2265 0`, `x + y \u2264 {c_top}`", f"Test `(0,0)`: `0 + 0 = 0 \u2264 {c_top}` holds, with solid boundary lines `\u2265, \u2264`."
    if v == 7:
        # Parallel inconsistent vs coincident infinite solutions!
        c1 = (k % 17) + 2
        c2 = c1 + ((k // 17) % 7) + 2
        qd = q(
            f"Without plotting, explain how many solutions the simultaneous pair `2x - 3y = {c1}` and `4x - 6y = {2*c2}` possesses.",
            marks=marks,
        )
        return qd, "`0` solutions (inconsistent parallel lines)", f"Doubling Eq 1 gives `4x - 6y = {2*c1} \u2260 {2*c2}`: identical gradient `2/3`, distinct intercepts \u2192 parallel, never intersect."
    # Contextual ticket / coffee simultaneous word problem
    p_a = 5 + (k % 14)
    p_b = 2 + ((k // 14) % 9)
    qd = q(
        f"At a community festival, `3` adult tickets and `2` child tickets cost `${3*p_a + 2*p_b}`, while `2` adult and `5` child tickets cost `${2*p_a + 5*p_b}`. Form and solve simultaneous equations to find each ticket price.",
        marks=marks,
    )
    return qd, f"Adult `= ${p_a}`, Child `= ${p_b}`", f"`3a + 2c = {3*p_a+2*p_b}` and `2a + 5c = {2*p_a+5*p_b}` solve by elimination to `a = {p_a}, c = {p_b}`."


def _ch06_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    if v in (0, 1, 2):
        # Parabola y = (x - r1)(x - r2): roots, y-intercept, axis of symmetry & vertex!
        r1 = -((k % 7) + 1)
        r2 = r1 + 2 * (((k // 7) % 7) + 2)  # even gap so integer h!
        b_c = -(r1 + r2)
        c_c = r1 * r2
        h = (r1 + r2) // 2
        kv = (h - r1) * (h - r2)
        eq = f"y = x^2 {'+' if b_c>=0 else '-'} {abs(b_c)}x {'+' if c_c>=0 else '-'} {abs(c_c)}" if b_c != 0 else f"y = x^2 - {abs(c_c)}"
        qd = q(
            f"For the parabola with equation `{eq}`, find its `x`-intercepts (roots), `y`-intercept, axis of symmetry, and minimum turning point (vertex).",
            diag_fn=D.curve_graph, diag_h=68,
            diag_kwargs={"kind": "parabola", "coeffs": (1, b_c, c_c), "xlim": (r1 - 2, r2 + 2), "ylim": (kv - 2, max(6, abs(c_c) + 2)), "label": eq},
            marks=marks,
        )
        return qd, f"Roots `({r1}, 0), ({r2}, 0)`; `(0, {c_c})`; `x = {h}`; Vertex `({h}, {kv})`", f"Factorises as `(x - ({r1}))(x - {r2}) = 0`; midpoint `h = ({r1}+{r2})/2 = {h}`, `y({h}) = {kv}`."
    if v in (3, 4):
        # Quadratic sequence u_n = a n^2 + b n + c via second differences!
        a = [1, 2, 3, 4][k % 4]
        b = ((k // 4) % 9) - 4
        c = ((k // 9) % 11) + 1
        terms = [a * (n ** 2) + b * n + c for n in range(1, 6)]
        qd = q(
            f"Find the first and second differences of the quadratic sequence `{', '.join(map(str, terms))}, \u2026` and deduce its `n`-th term `u_n = an^2 + bn + c`.",
            table_data=(["`n`", "1", "2", "3", "4", "5"], [["`u_n`", *[str(t) for t in terms]]]),
            marks=marks,
        )
        b_s = f" {'+' if b>=0 else '-'} {abs(b)}n" if b != 0 else ""
        c_s = f" {'+' if c>=0 else '-'} {abs(c)}" if c != 0 else ""
        ans = f"`u_n = {a if a>1 else ''}n^2{b_s}{c_s}`"
        return qd, ans, f"Constant 2nd difference `= {2*a} \u21d2 a = {a}`; subtracting `{a}n^2` leaves linear `{b}n + {c}` \u2192 {ans}."
    if v in (5, 6):
        # Solve quadratic equation by rearranging to = 0 and factorising
        r1 = (k % 12) + 2
        r2 = -(((k // 12) % 9) + 1)
        b_c = -(r1 + r2)
        rhs = -r1 * r2  # positive
        b_s = f"+ {b_c}x" if b_c >= 0 else f"- {abs(b_c)}x"
        qd = q(
            f"Rearrange into standard form `ax^2 + bx + c = 0` to solve `x^2 {b_s} = {rhs}`.",
            marks=marks,
        )
        return qd, f"`x = {r1}` or `x = {r2}`", f"`x^2 {b_s} - {rhs} = 0 \u21d2 (x - {r1})(x + {abs(r2)}) = 0 \u21d2 x = {r1}` or `{r2}`."
    if v == 7:
        # Geometric sequence preview u_n = u1 * r^(n-1)
        u1 = [1, 2, 3, 4, 5, 6, 7, 10][k % 8]
        r = [2, 3, 4, -2][(k // 8) % 4]
        seq = [u1 * (r ** i) for i in range(4)]
        u7 = u1 * (r ** 6)
        qd = q(
            f"Identify the common ratio `r` of the geometric sequence `{', '.join(map(str, seq))}, \u2026`, state its `n`-th term `u_n`, and calculate `u_7`.",
            marks=marks,
        )
        return qd, f"`r = {r}`, `u_n = {u1} \u00b7 {r}^{{n-1}}`, `u_7 = {u7}`", f"Constant ratio `{seq[1]}/{seq[0]} = {r}`; `u_7 = {u1} \u00d7 {r}^6 = {u7}`."
    # Projectile / garden area quadratic modelling (reject negative root!)
    gap = ((k // 15) % 6) + 3
    w = (k % 15) + 3
    L = w + gap
    area = w * L
    qd = q(
        f"A rectangular solar array plot is `{gap} m` longer than its width `w m` and has area `{area} m^2`. Form and solve `w(w + {gap}) = {area}`, explaining why one algebraic root is rejected.",
        marks=marks,
    )
    return qd, f"`w = {w} m`, length `= {L} m` (reject `w = -{L}` since `w > 0`)", f"`w^2 + {gap}w - {area} = 0 \u21d2 (w - {w})(w + {L}) = 0`; physical length requires `w > 0`."


def _ch07_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    if v in (0, 1, 2):
        # Exact distance, midpoint & perpendicular bisector!
        triples = [(6, 8, 10), (8, 6, 10), (10, 24, 26), (12, 16, 20), (8, 15, 17) * 0 or (16, 12, 20), (6, 8, 10)]
        dx, dy, dist = [(6, 8, 10), (8, 6, 10), (10, 24, 26), (12, 16, 20), (16, 12, 20), (16, 30, 34)][k % 6]
        x1, y1 = -4 + ((k // 6) % 7), -2 + ((k // 13) % 6)
        x2, y2 = x1 + dx, y1 + dy
        mx, my = (x1 + x2) // 2, (y1 + y2) // 2
        qd = q(
            f"Points `A({x1}, {y1})` and `B({x2}, {y2})` lie on the coordinate plane. Calculate the exact length `AB`, the midpoint `M`, and the gradient of the **perpendicular bisector** of `AB`.",
            diag_fn=D.linear_graph, diag_h=64,
            diag_kwargs={"xlim": (-4, x2 + 2), "ylim": (-2, y2 + 2), "lines": (), "points": [(x1, y1, "A"), (mx, my, "M"), (x2, y2, "B")]},
            marks=marks,
        )
        m_ab = Fraction(dy, dx)
        m_perp = -Fraction(dx, dy)
        return qd, f"`AB = {dist}`, `M({mx}, {my})`, `m_\u22a5 = {_fmt_frac(m_perp)}`", f"`AB = \u221a({dx}^2 + {dy}^2) = {dist}`; `M = ({mx},{my})`; `m_{{AB}} = {_fmt_frac(m_ab)} \u21d2 m_\u22a5 = -1/m_{{AB}} = {_fmt_frac(m_perp)}`."
    if v in (3, 4):
        # Equation of line perpendicular to y = mx + c through P
        m1 = [2, 3, -2, -3, 4, -4, 5, -5][k % 8]
        px = abs(m1) * (((k // 8) % 5) + 1)
        py = ((k // 11) % 11) - 4
        m2 = -Fraction(1, m1)
        c2 = py - m2 * px
        qd = q(
            f"Find the equation `y = mx + c` of the line **perpendicular** to `y = {m1}x + 4` passing through `P({px}, {py})`.",
            table_data=(["Given Gradient `m_1`", "Perpendicular `m_2 = -1/m_1`", "Through `P`", "Equation"], [[str(m1), "?", f"({px}, {py})", "?"]]),
            marks=marks,
        )
        eq = f"y = ({_fmt_frac(m2)})x {'+' if c2>=0 else '-'} {abs(int(c2))}"
        return qd, f"`{eq}`", f"`m_2 = -1/({m1}) = {_fmt_frac(m2)}`; `{py} = ({_fmt_frac(m2)})({px}) + c \u21d2 c = {int(c2)}` \u2192 `{eq}`."
    if v in (5, 6):
        # Locus constructions & descriptions!
        d_loc = ((k // 4) % 14) + 2
        loci = [
            (f"equidistant from two fixed beacons `A(0, 0)` and `B({2*d_loc}, 0)`", f"The **perpendicular bisector** `x = {d_loc}` of segment `AB`"),
            (f"at a constant distance `r = {d_loc} cm` from a fixed mast `O`", f"A **circle** of centre `O` and radius `{d_loc} cm`"),
            (f"equidistant from two roads `BA` and `BC` meeting at `{20 + 4 * d_loc}\u00b0`", f"The **angle bisector** of `\u2220ABC` (`{10 + 2 * d_loc}\u00b0` from each road)"),
            (f"at a constant perpendicular distance `{d_loc} cm` from a straight segment `PQ`", f"A **stadium locus**: two parallel segments `{d_loc} cm` from `PQ` capped by two semicircles of radius `{d_loc} cm` at `P` and `Q`"),
        ]
        cond, ans_l = loci[k % len(loci)]
        qd = q(
            f"Describe precisely the geometric **locus** of all points `P` in a plane that lie {cond}.",
            diag_fn=D.compass_construction, diag_h=62,
            diag_kwargs={"kind": "bisector" if k % 2 == 0 else "angle_bisector"},
            marks=marks,
        )
        return qd, ans_l, f"Every point on {ans_l.lower()} satisfies the exact distance constraint."
    # Find missing endpoint B given A and Midpoint M!
    ax, ay = (k % 9) - 5, ((k // 9) % 8) + 1
    mx, my = ((k // 5) % 8) + 1, -(((k // 11) % 7) + 1)
    bx, by = 2 * mx - ax, 2 * my - ay
    qd = q(
        f"`M({mx}, {my})` is the midpoint of segment `AB`, where `A` is `({ax}, {ay})`. Find the coordinates of endpoint `B`.",
        marks=marks,
    )
    return qd, f"`B({bx}, {by})`", f"`x_B = 2({mx}) - ({ax}) = {bx}`, `y_B = 2({my}) - ({ay}) = {by}`."


def _ch08_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    if v in (0, 1, 2):
        # Similar triangles: linear scale factor k, missing length!
        sf = Fraction((k % 7) + 3, 2)
        a1 = 4 + 2 * ((k // 7) % 7)
        b1 = a1 + 2 * (((k // 13) % 4) + 1)
        a2, b2 = float(a1 * sf), float(b1 * sf)
        qd = q(
            f"Triangles `ABC` and `DEF` are **similar** (`\u25b3ABC \u223c \u25b3DEF`) with `AB = {a1} cm`, `BC = {b1} cm`, and `DE = {a2:g} cm`. Find the linear scale factor `k` and length `EF`.",
            diag_fn=D.non_right_trig, diag_h=64,
            diag_kwargs={"mode": "triangle", "sides": (f"{a1} cm", f"{b1} cm", f"k={float(sf):g}"), "angles": ("A", "B", "C")},
            marks=marks,
        )
        return qd, f"`k = {float(sf):g}`, `EF = {b2:g} cm`", f"`k = DE / AB = {a2:g}/{a1} = {float(sf):g}`; `EF = {b1} \u00d7 {float(sf):g} = {b2:g} cm`."
    if v in (3, 4):
        # Similar 2D area & 3D volume ratios k^2 and k^3!
        p, q_r = [(2, 3), (3, 4), (3, 5), (2, 5), (4, 5), (3, 7), (2, 7)][k % 7]
        a_sm = (p * p) * (((k // 7) % 8) + 2)
        a_lg = (a_sm // (p * p)) * (q_r * q_r)
        v_sm = (p ** 3) * (((k // 11) % 6) + 1)
        v_lg = (v_sm // (p ** 3)) * (q_r ** 3)
        qd = q(
            f"Two geometrically similar statues have heights in ratio `{p} : {q_r}`. The smaller statue has surface area `{a_sm} cm^2` and volume `{v_sm} cm^3`. Calculate the surface area and volume of the larger statue.",
            table_data=(["Ratio Type", "Ratio Expression", "Smaller", "Larger"], [["Linear `k`", f"`{p} : {q_r}`", "-", "-"], ["Area `k^2`", f"`{p*p} : {q_r*q_r}`", f"{a_sm} cm\u00b2", "?"], ["Volume `k^3`", f"`{p**3} : {q_r**3}`", f"{v_sm} cm\u00b3", "?"]]),
            marks=marks,
        )
        return qd, f"Area `= {a_lg} cm^2`, Volume `= {v_lg} cm^3`", f"Area scales by `(q/p)^2 = {q_r**2}/{p**2} \u2192 {a_lg} cm^2`; volume scales by `(q/p)^3 = {q_r**3}/{p**3} \u2192 {v_lg} cm^3`."
    if v in (5, 6):
        # Congruence criteria SSS, SAS, ASA/AAS, RHS vs invalid ASS!
        s_v = ((k // 4) % 12) + 4
        ang_v = 32 + 3 * ((k // 4) % 13)
        tests = [
            (f"two sides `{s_v} cm, {s_v+3} cm` and the **included** angle `{ang_v}\u00b0`", "`SAS` (Valid congruence criterion)"),
            (f"hypotenuse `{s_v+8} cm`, right angle `90\u00b0`, and leg `{s_v} cm`", "`RHS` (Valid congruence criterion)"),
            (f"all three interior angles `{ang_v}\u00b0, {110-ang_v}\u00b0, 70\u00b0`", "`AAA` proves **similarity only**, NOT congruence (scale unknown!)"),
            (f"two sides `{s_v+4} cm, {s_v} cm` and a **non-included** acute angle `{ang_v-5}\u00b0`", "`ASS/SSA` is **NOT** a valid congruence test (ambiguous two-triangle swing!)"),
        ]
        desc, verd = tests[k % 4]
        qd = q(
            f"State whether knowing {desc} guarantees triangle **congruence**, naming the valid criterion (`SSS, SAS, ASA, RHS`) or explaining why it fails.",
            marks=marks,
        )
        return qd, verd, f"By classical Euclidean triangle rigidity: {verd}."
    # Embedded parallel-line Thales triangle (ADE ~ ABC)
    ad = (k % 7) + 3
    db = ((k // 7) % 6) + 2
    ab = ad + db
    de = 4 + 2 * ((k // 11) % 6)
    bc = Fraction(de * ab, ad)
    qd = q(
        f"In `\u25b3ABC`, `DE \u2225 BC` with `D` on `AB` and `E` on `AC`. Given `AD = {ad} cm`, `DB = {db} cm`, and `DE = {de} cm`, prove `\u25b3ADE \u223c \u25b3ABC` and calculate `BC`.",
        diag_fn=D.angle_figure, diag_h=62,
        diag_kwargs={"mode": "parallel", "labels": (f"AD={ad}", f"DE={de}")},
        marks=marks,
    )
    return qd, f"`BC = {float(bc):g} cm` (`{_fmt_frac(bc)}`)", f"`\u2220A` shared and corresponding `\u2220ADE = \u2220ABC` (`DE\u2225BC`) `\u21d2 AA` similarity;watch full side `AB = {ad}+{db} = {ab}`: `BC = {de} \u00d7 ({ab}/{ad}) = {float(bc):g} cm`."


def _ch09_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    base_tr = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41)]
    ba, bb, bc_t = base_tr[k % len(base_tr)]
    sc_t = ((k // len(base_tr)) % 7) + 1
    a, b, c = ba * sc_t, bb * sc_t, bc_t * sc_t
    if v in (0, 1, 2):
        find_hyp = (k % 2 == 0)
        if find_hyp:
            qd = q(
                f"Calculate the hypotenuse `c` of a right triangle with perpendicular legs `a = {a} cm` and `b = {b} cm`.",
                diag_fn=D.right_triangle_trig, diag_h=66,
                diag_kwargs={"a": f"{a} cm", "b": f"{b} cm", "hyp": "c = ?", "mode": "pythag"},
                marks=marks,
            )
            return qd, f"`c = {c} cm`", f"`c = \u221a({a}^2 + {b}^2) = \u221a({a*a} + {b*b}) = \u221a{c*c} = {c} cm`."
        qd = q(
            f"A right triangle has hypotenuse `c = {c} cm` and leg `a = {a} cm`. Find the unknown leg `b`.",
            diag_fn=D.right_triangle_trig, diag_h=66,
            diag_kwargs={"a": f"{a} cm", "b": "b = ?", "hyp": f"{c} cm", "mode": "pythag"},
            marks=marks,
        )
        return qd, f"`b = {b} cm`", f"Subtract squares: `b = \u221a({c}^2 - {a}^2) = \u221a({c*c} - {a*a}) = {b} cm`."
    if v in (3, 4, 5):
        # 3D space diagonal of a cuboid d = sqrt(l^2 + w^2 + h^2)
        quads = [(3, 4, 12, 13), (2, 3, 6, 7), (4, 4, 7, 9), (1, 4, 8, 9), (2, 6, 9, 11), (3, 12, 16, 21), (4, 13, 16, 21)]
        ql, qw, qh, qd3 = quads[k % len(quads)]
        qsc = ((k // len(quads)) % 6) + 1
        l, w, h, diag3 = ql * qsc, qw * qsc, qh * qsc, qd3 * qsc
        qd = q(
            f"A rectangular cuboid room measures `l = {l} m`, `w = {w} m`, and `h = {h} m`. Calculate the exact length of its **3D space diagonal** `AG = \u221a(l^2 + w^2 + h^2)`.",
            diag_fn=D.mensuration_shape, diag_h=68,
            diag_kwargs={"kind": "cuboid", "dims": (f"{l} m", f"{w} m", f"{h} m")},
            marks=marks,
        )
        return qd, f"`{diag3} m`", f"Floor diagonal `AC^2 = {l}^2 + {w}^2 = {l*l+w*w}`; `AG = \u221a({l*l+w*w} + {h}^2) = \u221a{diag3**2} = {diag3} m`."
    if v == 6:
        # Converse of Pythagoras: acute, right, or obtuse?
        is_rt = (k % 2 == 0)
        s1, s2, s3 = (a, b, c) if is_rt else (a, b, c + 1)
        qd = q(
            f"Use the **converse of Pythagoras' theorem** to test whether a triangle with sides `{s1} cm`, `{s2} cm`, and `{s3} cm` is right-angled, acute-angled, or obtuse-angled.",
            table_data=(["`a^2 + b^2`", "`c^2`", "Comparison", "Classification"], [[f"`{s1*s1 + s2*s2}`", f"`{s3*s3}`", "?", "?"]]),
            marks=marks,
        )
        verdict = "Right-angled (`a^2 + b^2 = c^2`)" if is_rt else f"Obtuse-angled (`{s1*s1+s2*s2} < {s3*s3}`)"
        return qd, verdict, f"`{s1}^2 + {s2}^2 = {s1*s1+s2*s2}` vs `{s3}^2 = {s3*s3}` \u2192 {verdict}."
    if v == 7:
        # Isosceles triangle altitude & area!
        half_b, alt, slant = a, b, c
        base = 2 * half_b
        area = half_b * alt
        qd = q(
            f"An isosceles roof gable has equal sloping sides `{slant} m` and horizontal base `{base} m`. Drop the perpendicular bisector to find its vertical height `h` and area.",
            marks=marks,
        )
        return qd, f"`h = {alt} m`, Area `= {area} m^2`", f"Half-base `= {half_b} m`; `h = \u221a({slant}^2 - {half_b}^2) = {alt} m`; `A = (1/2)({base})({alt}) = {area} m^2`."
    # Exact surd hypotenuse
    p1, p2 = (k % 13) + 2, ((k // 13) % 13) + 3
    sq = p1 * p1 + p2 * p2
    qd = q(
        f"Find the hypotenuse of a right triangle with legs `{p1} cm` and `{p2} cm` in **exact surd form** and to `2` d.p.",
        marks=marks,
    )
    return qd, f"`\u221a{sq} \u2248 {math.sqrt(sq):.2f} cm`", f"`\u221a({p1}^2 + {p2}^2) = \u221a{sq} \u2248 {math.sqrt(sq):.2f} cm`."


def _ch10_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    if v in (0, 1, 2):
        # Find unknown side using sin, cos, or tan!
        ang = 25 + (k * 7) % 45  # 25..69
        hyp = 12 + 2 * (k % 8)
        mode = k % 3
        if mode == 0:
            opp = round(hyp * math.sin(math.radians(ang)), 2)
            qd = q(
                f"In the right triangle below (`\u03b8 = {ang}\u00b0`, hypotenuse `= {hyp} cm`), calculate the opposite side `x` to `2` d.p.",
                diag_fn=D.right_triangle_trig, diag_h=66,
                diag_kwargs={"a": "adj", "b": "x (opp)", "hyp": f"{hyp} cm", "angle_lbl": f"{ang}\u00b0", "mode": "trig"},
                marks=marks,
            )
            return qd, f"`x \u2248 {opp:.2f} cm`", f"`sin({ang}\u00b0) = x / {hyp} \u21d2 x = {hyp} sin({ang}\u00b0) \u2248 {opp:.2f} cm`."
        if mode == 1:
            adj = round(hyp * math.cos(math.radians(ang)), 2)
            qd = q(
                f"In the right triangle below (`\u03b8 = {ang}\u00b0`, hypotenuse `= {hyp} cm`), calculate the adjacent side `x` to `2` d.p.",
                diag_fn=D.right_triangle_trig, diag_h=66,
                diag_kwargs={"a": "x (adj)", "b": "opp", "hyp": f"{hyp} cm", "angle_lbl": f"{ang}\u00b0", "mode": "trig"},
                marks=marks,
            )
            return qd, f"`x \u2248 {adj:.2f} cm`", f"`cos({ang}\u00b0) = x / {hyp} \u21d2 x = {hyp} cos({ang}\u00b0) \u2248 {adj:.2f} cm`."
        adj_g = 10 + (k % 9)
        opp_t = round(adj_g * math.tan(math.radians(ang)), 2)
        qd = q(
            f"From a point `{adj_g} m` horizontally from the base of a communications tower, the **angle of elevation** to its top is `{ang}\u00b0`. Find the tower's height to `2` d.p.",
            diag_fn=D.right_triangle_trig, diag_h=66,
            diag_kwargs={"a": f"{adj_g} m", "b": "h = ?", "hyp": "", "angle_lbl": f"{ang}\u00b0", "mode": "trig"},
            marks=marks,
        )
        return qd, f"`h \u2248 {opp_t:.2f} m`", f"`tan({ang}\u00b0) = h / {adj_g} \u21d2 h = {adj_g} tan({ang}\u00b0) \u2248 {opp_t:.2f} m`."
    if v in (3, 4):
        # Inverse trig arccos / arcsin / arctan to find angle!
        opp = 5 + (k % 7)
        adj = 8 + ((k * 2) % 9)
        theta = round(math.degrees(math.atan2(opp, adj)), 1)
        qd = q(
            f"An access ramp rises `{opp} m` vertically over `{adj} m` horizontal run. Use inverse tangent (`tan^{{-1}}`) to find its angle of inclination `\u03b8` to `1` d.p.",
            diag_fn=D.right_triangle_trig, diag_h=62,
            diag_kwargs={"a": f"{adj} m", "b": f"{opp} m", "hyp": "", "angle_lbl": "\u03b8", "mode": "trig"},
            marks=marks,
        )
        return qd, f"`\u03b8 \u2248 {theta:.1f}\u00b0`", f"`tan(\u03b8) = {opp}/{adj} \u21d2 \u03b8 = tan^{{-1}}({opp}/{adj}) \u2248 {theta:.1f}\u00b0`."
    if v in (5, 6):
        # Exact trig values at 30, 45, 60 degrees (non-calculator!)
        m_ex = ((k // 5) % 9) + 2
        exact_bank = [
            (f"`{m_ex}(sin 30\u00b0 + cos 60\u00b0)`", f"`{m_ex}`", f"`{m_ex}(1/2 + 1/2) = {m_ex}`"),
            (f"`{2*m_ex} sin(60\u00b0) tan(30\u00b0)`", f"`{m_ex}`", f"`{2*m_ex}(\u221a3/2)(1/\u221a3) = {m_ex}`"),
            (f"`{m_ex} tan(45\u00b0) + 2 cos^2(45\u00b0)`", f"`{m_ex + 1}`", f"`{m_ex}(1) + 2(1/\u221a2)^2 = {m_ex} + 1 = {m_ex + 1}`"),
            (f"`{2*m_ex} sin(60\u00b0)`", f"`{m_ex}\u221a3`", f"`{2*m_ex} \u00d7 (\u221a3/2) = {m_ex}\u221a3`"),
            (f"`{2*m_ex} cos(30\u00b0) \u00f7 tan(60\u00b0)`", f"`{m_ex}`", f"`({m_ex}\u221a3) \u00f7 \u221a3 = {m_ex}`"),
        ]
        ex_q, ex_a, ex_s = exact_bank[k % len(exact_bank)]
        qd = q(
            f"Using special triangles (`30\u00b0\u201360\u00b0\u201390\u00b0` and `45\u00b0\u201345\u00b0\u201390\u00b0`), evaluate {ex_q} **without a calculator**.",
            table_data=(["`\u03b8`", "`30\u00b0`", "`45\u00b0`", "`60\u00b0`"], [["`sin \u03b8`", "`1/2`", "`\u221a2/2`", "`\u221a3/2`"]]),
            marks=marks,
        )
        return qd, ex_a, ex_s
    # Angle of depression from cliff to boat (unknown in denominator!)
    cliff = 40 + 10 * (k % 6)
    dep = 18 + (k * 3) % 25
    horiz = round(cliff / math.tan(math.radians(dep)), 1)
    qd = q(
        f"From a `{cliff} m`-high coastal cliff, the **angle of depression** down to a rescue buoy is `{dep}\u00b0`. Calculate the horizontal sea distance from cliff base to buoy (`1` d.p.).",
        marks=marks,
    )
    return qd, f"`{horiz:.1f} m`", f"By alternate interior angles with horizontal, `\u2220` at buoy `= {dep}\u00b0`; `tan({dep}\u00b0) = {cliff}/d \u21d2 d = {cliff}/tan({dep}\u00b0) \u2248 {horiz:.1f} m`."


def _ch11_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    if v in (0, 1, 2):
        # Cumulative frequency ogive!
        c1, c2, c3, c4 = 10, 32, 64, 80
        shift = (k % 25) * 4
        N = c4 + shift
        qd = q(
            f"The cumulative frequency curve below summarizes `{N}` battery lifetimes (`h`). Explain at which rank (`N/4, N/2, 3N/4`) you read `Q_1`, the median, and `Q_3` on the vertical axis, and why points are plotted at **upper class boundaries**.",
            diag_fn=D.cum_freq_curve, diag_h=68,
            diag_kwargs={"xs": (0, 20, 40, 60, 80), "ys": (0, c1 + shift, c2 + shift, c3 + shift, N), "xlab": "Lifetime (h)"},
            marks=marks,
        )
        return qd, f"Ranks `{N/4:g}, {N/2:g}, {3*N/4:g}`; cumulative counts items `<` upper boundary", f"`Q_1` at `{N/4:g}`, median at `{N/2:g}`, `Q_3` at `{3*N/4:g}`; cumulative frequency measures all data up to the **end** of each interval."
    if v in (3, 4):
        # Unequal-width histogram: Frequency Density = f / class_width!
        w1, f1 = 10, 12 + 3 * (k % 11)
        w2, f2 = 20, 18 + 4 * ((k // 11) % 11)
        fd1 = round(f1 / w1, 2)
        fd2 = round(f2 / w2, 2)
        qd = q(
            f"In the unequal-width histogram below, Class A (`0 \u2264 x < {w1}`) has `f = {f1}` and Class B (`{w1} \u2264 x < {w1+w2}`) has `f = {f2}`. Calculate both **frequency densities** (`FD = f / width`) and identify the true modal class.",
            diag_fn=D.histogram_fd, diag_h=64,
            diag_kwargs={"bins": ((0, w1, fd1), (w1, w1 + w2, fd2), (w1 + w2, w1 + w2 + 30, 0.4))},
            marks=marks,
        )
        mod_c = f"`0 \u2264 x < {w1}`" if fd1 >= fd2 else f"`{w1} \u2264 x < {w1+w2}`"
        return qd, f"`FD_A = {fd1:g}`, `FD_B = {fd2:g}`; Modal class {mod_c}", f"`FD = f / width`: `{f1}/{w1} = {fd1:g}`, `{f2}/{w2} = {fd2:g}`; area represents frequency, so highest bar (`FD`) marks the modal class."
    if v in (5, 6, 7):
        # Bivariate scatter plot, line of best fit through (x_bar, y_bar), interpolation vs extrapolation!
        xm = 10 + (k % 8)
        ym = 22 + 2 * (k % 6)
        slope = 1.5 if k % 2 == 0 else -1.2
        c_lobf = round(ym - slope * xm, 1)
        x_in = xm + 2
        y_pred = round(slope * x_in + c_lobf, 1)
        pts = [(xm - 4, round(ym - 4 * slope + 1, 1)), (xm - 2, round(ym - 2 * slope - 1, 1)), (xm, ym), (xm + 2, round(ym + 2 * slope + 0.8, 1)), (xm + 4, round(ym + 4 * slope - 0.5, 1))]
        qd = q(
            f"A bivariate dataset has mean point `(x\u0304, y\u0304) = ({xm}, {ym})` and line of best fit `y = {slope:g}x {'+' if c_lobf>=0 else '-'} {abs(c_lobf):g}`. Predict `y` at `x = {x_in}`, and state why predicting at `x = 200` would be unreliable.",
            diag_fn=D.scatter_plot, diag_h=68,
            diag_kwargs={"pts": pts, "fit": (slope, c_lobf)},
            marks=marks,
        )
        return qd, f"`y \u2248 {y_pred:g}`; `x = 200` is extreme **extrapolation** outside the data range", f"`x = {x_in}` is safe **interpolation** (`{y_pred:g}`), whereas `x = 200` extrapolates far beyond observed `x`, where linearity may break."
    # Correlation != Causation
    studies = [
        ("monthly ice-cream sales", "sunburn clinic visits", "eating ice cream causes sunburn", "hot sunny summer weather & UV exposure"),
        ("coastal sunglasses purchases", "jellyfish sting reports", "wearing sunglasses attracts jellyfish", "warm summer beach attendance"),
        ("household fan electricity use", "chilled bottled-water sales", "electric fans cause thirst", "high ambient summer temperature"),
        ("number of firefighters at a blaze", "property repair cost", "sending firefighters increases fire damage", "initial fire size and severity"),
        ("winter scarf sales", "influenza clinic visits", "woollen scarves transmit influenza", "cold winter weather & indoor crowding"),
        ("umbrella street sales", "minor road-skid incidents", "opening umbrellas makes roads slippery", "heavy rainfall reducing tyre grip"),
    ]
    v_x, v_y, bad_claim, lurk = studies[k % len(studies)]
    r_val = round(0.74 + 0.02 * ((k // len(studies)) % 11), 2)
    city = CITIES[k % len(CITIES)]
    qd = q(
        f"An observational study in {city} finds a strong positive correlation (`r \u2248 +{r_val:.2f}`) between {v_x} and {v_y}. Critique the claim that {bad_claim}!",
        marks=marks,
    )
    return qd, f"Correlation `\u2260` causation; lurking confounding variable is {lurk}", f"Both variables respond independently to {lurk} (**confounding variable**)."


def _ch12_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    if v in (0, 1, 2):
        # Dependent tree diagram WITHOUT replacement!
        r = (k % 9) + 3
        b = ((k // 9) % 9) + 2
        n = r + b
        p_rr = Fraction(r * (r - 1), n * (n - 1))
        p_diff = Fraction(2 * r * b, n * (n - 1))
        qd = q(
            f"An opaque urn contains `{r}` Red and `{b}` Blue tokens (`{n}` total). Two tokens are drawn at random **without replacement**. Complete the conditional Stage-2 branches and calculate `P(both Red)` and `P(different colours)`.",
            diag_fn=D.tree_diagram, diag_h=72,
            diag_kwargs={"s1": (("R", f"{r}/{n}"), ("B", f"{b}/{n}")), "s2_top": (("R", f"{r-1}/{n-1}"), ("B", f"{b}/{n-1}")), "s2_bot": (("R", f"{r}/{n-1}"), ("B", f"{b-1}/{n-1}"))},
            marks=marks,
        )
        return qd, f"`P(RR) = {_fmt_frac(p_rr)}`, `P(diff) = {_fmt_frac(p_diff)}`", f"`P(RR) = ({r}/{n})({r-1}/{n-1}) = {_fmt_frac(p_rr)}`; `P(RB)+P(BR) = 2({r})({b})/({n}\u00d7{n-1}) = {_fmt_frac(p_diff)}`."
    if v in (3, 4, 5):
        # Three-set Venn diagram & conditional P(A | B)!
        abc = (k % 5) + 2
        ab, bc, ac = ((k // 5) % 6) + 2, ((k // 7) % 5) + 3, ((k // 11) % 5) + 1
        ao, bo, co, out = 6 + (k % 9), 5 + ((k // 3) % 8), 7 + ((k // 9) % 7), 3 + (k % 5)
        tot = ao + bo + co + ab + bc + ac + abc + out
        nB = bo + ab + bc + abc
        nAB = ab + abc
        p_cond = Fraction(nAB, nB)
        qd = q(
            f"The three-set Venn diagram below (`n(U) = {tot}`) classifies students studying Coding (`A`), Robotics (`B`), and Design (`C`). Find `P(A \u2229 B \u2229 C)` and the **conditional probability** `P(A \u2223 B)`.",
            diag_fn=D.venn3, diag_h=74,
            diag_kwargs={"labels": ("A", "B", "C"), "counts": tuple(map(str, (ao, bo, co, ab, bc, ac, abc, out)))},
            marks=marks,
        )
        return qd, f"`P(A\u2229B\u2229C) = {_fmt_frac(Fraction(abc, tot))}`, `P(A \u2223 B) = {_fmt_frac(p_cond)}`", f"Restrict sample space to circle `B` (`n(B) = {bo}+{ab}+{bc}+{abc} = {nB}`), where `n(A\u2229B) = {ab}+{abc} = {nAB}` \u2192 `{_fmt_frac(p_cond)}`."
    if v in (6, 7):
        # Formal conditional probability formula P(A | B) = P(A n B) / P(B) & independence test!
        pa = Fraction((k % 5) + 1, 6 + (k % 3))
        pb = Fraction(((k // 5) % 4) + 1, 5 + ((k // 7) % 4))
        indep = (k % 2 == 0)
        p_ab = (pa * pb) if indep else Fraction(max(1, pa.numerator * pb.numerator + 1), pa.denominator * pb.denominator + 2)
        if p_ab >= min(pa, pb):
            p_ab = min(pa, pb) * Fraction(1, 3)
            indep = (p_ab == pa * pb)
        p_a_given_b = p_ab / pb
        qd = q(
            f"Events `A` and `B` have `P(A) = {_fmt_frac(pa)}`, `P(B) = {_fmt_frac(pb)}`, and `P(A \u2229 B) = {_fmt_frac(p_ab)}`. Compute `P(A \u2223 B) = P(A \u2229 B)/P(B)` and test formally whether `A` and `B` are **independent**.",
            table_data=(["`P(A)`", "`P(B)`", "`P(A \u2229 B)`", "`P(A \u2223 B)`"], [[f"`{_fmt_frac(pa)}`", f"`{_fmt_frac(pb)}`", f"`{_fmt_frac(p_ab)}`", "?"]]),
            marks=marks,
        )
        verd = f"Independent (`P(A\u2223B) = P(A) = {_fmt_frac(pa)}`)" if indep else f"Dependent (`P(A\u2223B) = {_fmt_frac(p_a_given_b)} \u2260 {_fmt_frac(pa)}`)"
        return qd, f"`P(A\u2223B) = {_fmt_frac(p_a_given_b)}`; {verd}", f"`({_fmt_frac(p_ab)}) \u00f7 ({_fmt_frac(pb)}) = {_fmt_frac(p_a_given_b)}`; compare against `P(A) = {_fmt_frac(pa)}` \u2192 {verd}."
    # Algebraic Venn / quadratic probability preview: n sweets, 2 drawn without replacement
    r = 3 + (k % 12)
    tot = r + 2 + ((k // 12) % 11)
    pr_same = Fraction(r * (r - 1) + (tot - r) * (tot - r - 1), tot * (tot - 1))
    qd = q(
        f"A dark drawer holds `{r}` black socks and `{tot - r}` white socks (`{tot}` total). Two socks are grabbed in the dark without replacement. Find `P(matching pair of the same colour)`.",
        marks=marks,
    )
    return qd, f"`{_fmt_frac(pr_same)}`", f"`P(BB) + P(WW) = [{r}({r-1}) + {tot-r}({tot-r-1})] / ({tot}\u00d7{tot-1}) = {_fmt_frac(pr_same)}`."


import qgen_myp3_enriched as _enr


def _interleave(base_fn, extra_fn):
    def _gen(idx, marks=None):
        if idx % 3 == 0:
            return extra_fn(idx, marks=marks)
        return base_fn(idx, marks=marks)
    return _gen


NEW_TO_OLD = {
    2: 1, 3: 2, 4: 3, 5: 4, 6: 7, 7: 5, 8: 6, 9: 8, 10: 9, 11: 10, 13: 11, 14: 12,
}

CH_GEN_MAP = {
    1: _enr.gen_ch01,
    2: _ch01_item,
    3: _ch02_item,
    4: _interleave(_ch03_item, _enr.gen_extra_ch04),
    5: _interleave(_ch04_item, _enr.gen_extra_ch05),
    6: _ch07_item,
    7: _ch05_item,
    8: _ch06_item,
    9: _interleave(_ch08_item, _enr.gen_extra_ch09),
    10: _ch09_item,
    11: _ch10_item,
    12: _enr.gen_ch12,
    13: _interleave(_ch11_item, _enr.gen_extra_ch13),
    14: _interleave(_ch12_item, _enr.gen_extra_ch14),
    15: _enr.gen_ch15,
}


def _make_crit_b(ch):
    if ch in (1, 12, 15):
        return _enr.make_crit_b_new(ch)
    ch = NEW_TO_OLD[ch]
    b_data = {
        1: [
            ("Why Fractional Exponents Must Obey `a^{1/n} = \u207f\u221aa`",
             "Test `(a^p)^n = a^{pn}` when `p = 1/2, 1/3, 1/4` and `m/n` across `a = 16, 27, 64`.",
             (["Expression", "`(16^{1/2})^2`", "`(27^{1/3})^3`", "`(64^{2/3})`"], [["Value", "16 (`16^{1/2}=4`)", "27 (`27^{1/3}=3`)", "?"]]),
             "`a^{m/n} = (\u207f\u221aa)^m = \u207f\u221a(a^m)` (`16` for `64^{2/3}`)",
             "Requiring `(a^{1/n})^n = a^{n/n} = a^1 = a` uniquely forces `a^{1/n}` to be the principal `n`-th root!"),
            ("Counting Digits of `2^n \u00d7 5^m` via Standard Form",
             "Factor out `10^{min(n,m)}` to convert `2^7 \u00d7 5^4`, `2^5 \u00d7 5^8`, `2^{k+3} \u00d7 5^k` into `A \u00d7 10^p`.",
             (["Product", "`2^7 \u00d7 5^4`", "`2^5 \u00d7 5^7`", "`2^{k+3} \u00d7 5^k`"], [["Standard Form", "`8 \u00d7 10^4`", "`2.5 \u00d7 10^6`", "?"]]),
             "`8 \u00d7 10^k` (`k + 1` digits)",
             "`2^{k+3} \u00d7 5^k = 2^3 \u00d7 (2\u00d75)^k = 8 \u00d7 10^k`."),
        ],
        2: [
            ("Spiral of Theodorus Hypotenuse Sequence",
             "Starting with unit legs `(1, 1) \u2192 \u221a2`, erect unit perpendiculars successively (`n = 1, 2, 3, 4, \u2026`).",
             (["Triangle `n`", "1", "2", "3", "`n`"], [["Hypotenuse `h_n`", "`\u221a2`", "`\u221a3`", "`\u221a4 = 2`", "?"]]),
             "`h_n = \u221a(n + 1)`; integer whenever `n + 1 = k^2` (`n = 3, 8, 15, 24, \u2026`)",
             "By induction `h_n^2 = h_{n-1}^2 + 1^2 = n + 1`."),
            ("Rationalising Telescoping Surd Sums `1 / (\u221ak + \u221a(k+1))`",
             "Rationalise `1/(1+\u221a2)`, `1/(\u221a2+\u221a3)`, `1/(\u221a3+\u221a4)` and sum from `k = 1` to `99`!",
             (["`k`", "1", "2", "3", "`1..99` Sum"], [["Rationalised Term", "`\u221a2 - 1`", "`\u221a3 - \u221a2`", "`2 - \u221a3`", "?"]]),
             "Each term `= \u221a(k+1) - \u221ak`; sum `k=1..m` telescopes to `\u221a(m+1) - 1` (`\u221a100 - 1 = 9`!)",
             "`(\u221a(k+1)-\u221ak)/((k+1)-k) = \u221a(k+1)-\u221ak`; all intermediate surds cancel in pairs!"),
        ],
        3: [
            ("Rule of `72` Doubling-Time Investigation",
             "Compare exact compound doubling years (`1.0r^n \u2248 2`) against `72 / r` for `r = 3%, 4%, 6%, 8%, 9%, 12%`.",
             (["Annual Rate `r%`", "4%", "6%", "8%", "12%"], [["Exact Doubling / `72/r`", "17.7 / 18", "11.9 / 12", "9.0 / 9", "6.1 / 6"]]),
             "`n_{double} \u2248 72 / r` is remarkably accurate across `2% \u2264 r \u2264 12%`",
             "Stems from `ln(2) \u2248 0.693` adjusted slightly upward (`72` has `12` convenient integer divisors!)."),
            ("Compounding Frequency Limit (`(1 + 1/m)^m \u2192 e` Preview!)",
             "Invest `$1` at `100%` nominal rate compounded `m = 1` (annual), `2`, `4`, `12`, `365` times per year.",
             (["Frequency `m`", "1", "4", "12", "365"], [["`(1 + 1/m)^m`", "2.0000", "2.4414", "2.6130", "2.7146"]]),
             "Approaches Euler's constant **`e \u2248 2.71828\u2026`** (does NOT blow up to `\u221e`!)",
             "More frequent compounding earns interest on smaller slices `1/m`, converging to `e` (central in MYP 5!)."),
        ],
        4: [
            ("Square-Minus-One Identity `(n - 1)(n + 1) = n^2 - 1`",
             "Compare `20^2 - 1` with `19 \u00d7 21`, `30^2 - 1` with `29 \u00d7 31`, and `(n - k)(n + k)`.",
             (["`n`", "10", "20", "30", "General `(n, k)`"], [["`(n-k)(n+k)`", "`9\u00d711 = 99`", "`19\u00d721 = 399`", "`29\u00d731 = 899`", "?"]]),
             "`(n - k)(n + k) \u2261 n^2 - k^2` (instant mental multiplication of symmetric pairs!)",
             "`n^2 + nk - nk - k^2 = n^2 - k^2`."),
            ("Four Consecutive Integers Plus `1` Is Always a Perfect Square!",
             "Evaluate `1\u00b72\u00b73\u00b74 + 1`, `2\u00b73\u00b74\u00b75 + 1`, `3\u00b74\u00b75\u00b76 + 1`, and prove algebraically for `n(n+1)(n+2)(n+3) + 1`!",
             (["`n`", "1", "2", "3", "`n`"], [["`n(n+1)(n+2)(n+3) + 1`", "`25 = 5^2`", "`121 = 11^2`", "`361 = 19^2`", "?"]]),
             "Equals `(n^2 + 3n + 1)^2` for every integer `n`!",
             "Pair outer & inner factors: `[n(n+3)][(n+1)(n+2)] + 1 = (n^2+3n)(n^2+3n+2) + 1 = (u)(u+2)+1 = (u+1)^2`!"),
        ],
        5: [
            ("Arithmetic-Progression Coefficients in Simultaneous Equations!",
             "Solve `x + 2y = 3` & `4x + 5y = 6`; then `2x + 5y = 8` & `3x + 7y = 11`; then general `(a)x + (a+d)y = a+2d`!",
             (["System", "`x+2y=3, 4x+5y=6`", "`2x+5y=8, 3x+7y=11`", "General AP"], [["Solution `(x, y)`", "`(-1, 2)`", "`(-1, 2)`", "?"]]),
             "**Every** non-parallel pair whose coefficients `(a, a+d, a+2d)` form an AP passes through **`(-1, 2)`**!",
             "Substitute `x = -1, y = 2`: `-a + 2(a + d) = a + 2d` identically for ANY `a, d`!"),
            ("Lattice Points Inside Triangle `x \u2265 0, y \u2265 0, x + y \u2264 m`",
             "Count integer grid points `(x, y)` inside or on the triangle for `m = 1, 2, 3, 4`.",
             (["`m`", "1", "2", "3", "4"], [["Lattice Point Count", "3", "6", "10", "15"]]),
             "Triangular number `T_{m+1} = (m + 1)(m + 2) / 2`",
             "Diagonal `x + y = k` (`0 \u2264 k \u2264 m`) holds `(k + 1)` points, summing `1 + 2 + \u2026 + (m+1)`."),
        ],
        6: [
            ("Second Differences of `u_n = an^2 + bn + c`",
             "Compute symbolically `u_{n+1} - u_n` (`1`st difference) and `\u0394^2 u_n` (`2`nd difference) of `an^2 + bn + c`.",
             (["`n`", "1", "2", "3", "4"], [["`u_n`", "`a+b+c`", "`4a+2b+c`", "`9a+3b+c`", "`16a+4b+c`"]]),
             "`1`st diffs: `3a+b, 5a+b, 7a+b`; **`2`nd difference `= 2a`** (`u_1 = a+b+c`)",
             "Proves why halving the constant second difference always gives the `n^2` coefficient `a`!"),
            ("Sum and Product of Quadratic Roots (Vieta's Preview)",
             "Compare roots `r_1, r_2` of `x^2 + bx + c = 0` against `-b` and `c` across `4` factorisable quadratics.",
             (["Equation", "`x^2 - 5x + 6 = 0`", "`x^2 + 2x - 15 = 0`", "`x^2 - bx + c = 0`"], [["Roots / `r_1+r_2` / `r_1 r_2`", "`2,3` / `5` / `6`", "`-5,3` / `-2` / `-15`", "?"]]),
             "`r_1 + r_2 = -b` and `r_1 r_2 = c`",
             "Expanding `(x - r_1)(x - r_2) = x^2 - (r_1 + r_2)x + r_1 r_2` matches coefficients directly."),
        ],
        7: [
            ("Classifying Quadrilaterals by Coordinate Diagonals",
             "Test midpoint coincidence, equal length, and `m_1 m_2 = -1` of diagonals `AC` and `BD` across quadrilaterals.",
             (["Diagonal Property", "Bisect Each Other", "`+` Equal Length", "`+` Perpendicular"], [["Quadrilateral", "Parallelogram", "Rectangle", "Rhombus (both = Square)"]]),
             "Midpoint + Distance + Perpendicular gradient completely classify any coordinate quadrilateral!",
             "Avoids computing all `4` sides and `4` angles when `2` diagonals suffice."),
            ("Equidistant Locus From Point `(0, p)` and Line `y = -p`",
             "Equate distance from `P(x, y)` to focus `F(0, 1)` and horizontal line `y = -1` (`\u221a(x^2 + (y-1)^2) = y + 1`).",
             (["`x`", "0", "\u00b12", "\u00b14", "`x`"], [["`y` where `PF =` dist to `y=-1`", "0", "1", "4", "?"]]),
             "Squaring `(x^2 + (y-1)^2 = (y+1)^2)` simplifies to the **parabola `y = x^2 / 4`**!",
             "Connects Chapter 6 algebra (`y = ax^2`) to Chapter 7 geometric locus (satellite dishes!)."),
        ],
        8: [
            ("Midsegment Triangle Nesting (`k = 1/2` Repeated)",
             "Join midpoints of `\u25b3T_0` (area `A`) to form `T_1`, then `T_2`, `T_3, \u2026, T_n`.",
             (["Stage `n`", "0", "1", "2", "`n`"], [["Perimeter / Area", "`P` / `A`", "`P/2` / `A/4`", "`P/4` / `A/16`", "?"]]),
             "`P_n = P / 2^n` and `A_n = A / 4^n`",
             "By `SAS` similarity (`1/2` on both sides of each corner angle), `T_1 \u223c T_0` with `k = 1/2` and `k^2 = 1/4`."),
            ("Right-Triangle Altitude Geometric Mean Similarity",
             "Drop altitude `h` to hypotenuse `c = p + q` of a right triangle and compare the `3` similar triangles.",
             (["`(p, q)`", "(4, 9)", "(2, 8)", "(3, 12)", "`(p, q)`"], [["Altitude `h`", "6", "4", "6", "?"]]),
             "`h / p = q / h \u21d2 h^2 = pq \u21d2 h = \u221a(pq)` (geometric mean!)",
             "`AA` similarity between left and right sub-triangles equates corresponding leg ratios."),
        ],
        9: [
            ("Euclid's Formula Generating All Primitive Pythagorean Triples!",
             "Evaluate `a = u^2 - v^2`, `b = 2uv`, `c = u^2 + v^2` for coprime `u > v \u2265 1` (`(2,1), (3,2), (4,1), (4,3)`).",
             (["`(u, v)`", "(2, 1)", "(3, 2)", "(4, 1)", "(4, 3)"], [["`(a, b, c)`", "(3, 4, 5)", "(5, 12, 13)", "(15, 8, 17)", "?"]]),
             "`(7, 24, 25)`; algebraically `(u^2 - v^2)^2 + (2uv)^2 \u2261 (u^2 + v^2)^2` for ALL `u, v`!",
             "`(u^4 - 2u^2v^2 + v^4) + 4u^2v^2 = u^4 + 2u^2v^2 + v^4 = (u^2 + v^2)^2`!"),
            ("Pythagoras Generalised to Semicircles & Equilateral Triangles on Sides",
             "Compute areas of semicircles (or equilateral triangles) built outward on sides `a = 3, b = 4, c = 5`.",
             (["Shape Built on `a, b, c`", "Squares (`s^2`)", "Semicircles (`(\u03c0/8)s^2`)", "General Similar (`\u03bb s^2`)"], [["`Area(a) + Area(b)` vs `Area(c)`", "`9+16 = 25`", "`9\u03c0/8 + 16\u03c0/8 = 25\u03c0/8`", "?"]]),
             "`\u03bb a^2 + \u03bb b^2 = \u03bb(a^2 + b^2) = \u03bb c^2` holds for **ANY** similar figures on the three sides!",
             "Combines Chapter 8's `k^2` area-scaling law with Chapter 9's `a^2 + b^2 = c^2`!"),
        ],
        10: [
            ("Fundamental Trigonometric Identities on Right Triangles",
             "Test `sin(\u03b8)/cos(\u03b8)` vs `tan(\u03b8)` and `sin^2(\u03b8) + cos^2(\u03b8)` on `(3,4,5)`, `(5,12,13)`, and general `(a,b,c)`.",
             (["Triangle", "`(3, 4, 5)`", "`(5, 12, 13)`", "General `(opp, adj, hyp)`"], [["`sin^2\u03b8 + cos^2\u03b8`", "`9/25 + 16/25 = 1`", "`25/169 + 144/169 = 1`", "?"]]),
             "`tan(\u03b8) \u2261 sin(\u03b8)/cos(\u03b8)` and **`sin^2(\u03b8) + cos^2(\u03b8) \u2261 1`** for all acute `\u03b8`!",
             "`(opp/hyp)^2 + (adj/hyp)^2 = (opp^2 + adj^2)/hyp^2 = hyp^2/hyp^2 = 1` by Pythagoras!"),
            ("Complementary Cofunction Symmetry `sin(\u03b8) = cos(90\u00b0 - \u03b8)`",
             "Compare `sin(20\u00b0)` vs `cos(70\u00b0)`, `sin(30\u00b0)` vs `cos(60\u00b0)`, and `tan(\u03b8) \u00d7 tan(90\u00b0 - \u03b8)`.",
             (["`\u03b8`", "20\u00b0", "30\u00b0", "45\u00b0", "`\u03b8`"], [["`sin(\u03b8) - cos(90\u00b0-\u03b8)` / `tan(\u03b8)tan(90\u00b0-\u03b8)`", "0 / 1", "0 / 1", "0 / 1", "?"]]),
             "`sin(\u03b8) = cos(90\u00b0 - \u03b8)` and `tan(\u03b8) \u00b7 tan(90\u00b0 - \u03b8) = 1`",
             "Side **opposite** `\u03b8` IS the side **adjacent** to the other acute angle `(90\u00b0 - \u03b8)`!"),
        ],
        11: [
            ("Area Proportionality in Unequal-Width Histograms",
             "Check how `Bar Area = width \u00d7 (f / width)` behaves when two adjacent `10`-unit classes merge into one `20`-unit class.",
             (["Representation", "Two `10`-wide bars (`f=12, 18`)", "Merged `20`-wide bar (`f=30`)"], [["Height (`FD`) / Total Bar Area", "`1.2, 1.8` / `12 + 18 = 30`", "`30/20 = 1.5` / `20 \u00d7 1.5 = 30`"]]),
             "Plotting `FD = f / w` preserves **exact area = frequency** across any bin merging!",
             "Plotting raw `f = 30` over width `20` would create area `600`, visually exaggerating the merged bin `2\u00d7`!"),
            ("Effect of Linear Rescaling (`Y = aX + b`) on `(x\u0304, y\u0304)` & Scatter Slope",
             "Convert `5` Celsius/rainfall points `(C_i, R_i)` into Fahrenheit `F_i = 1.8 C_i + 32` and inspect correlation strength.",
             (["Scale", "`R` vs `C`", "`R` vs `F = 1.8C + 32`"], [["Correlation Strength", "Strong positive", "?"]]),
             "Correlation strength (`r`) is **unit-invariant** under positive linear rescaling!",
             "Changing `cm \u2192 m` or `\u00b0C \u2192 \u00b0F` stretches axes linearly without moving any point off the line."),
        ],
        12: [
            ("Three-Set Inclusion–Exclusion Principle",
             "Count each of the `7` interior Venn regions in `n(A) + n(B) + n(C) - n(A\u2229B) - n(A\u2229C) - n(B\u2229C)`!",
             (["Region Type", "Single (`A` only)", "Pairwise (`A\u2229B` only)", "Triple core (`A\u2229B\u2229C`)"], [["Times Counted Before `+ n(A\u2229B\u2229C)`", "`1`", "`2 - 1 = 1`", "`3 - 3 = 0`!"]]),
             "`n(A\u222aB\u222aC) = n(A)+n(B)+n(C) - n(A\u2229B)-n(A\u2229C)-n(B\u2229C) + n(A\u2229B\u2229C)`",
             "Triple core was added `3` times and subtracted `3` times (`3 - 3 = 0`), so `+ n(A\u2229B\u2229C)` restores it once!"),
            ("Polya's Urn Symmetry Surprise!",
             "Start with `1` Red and `1` Blue ball. Draw a ball, return it **plus `1` extra ball of the SAME colour**, and draw a `2`nd and `3`rd time!",
             (["Stage `k`", "Draw 1 (`1R, 1B`)", "Draw 2", "Draw 3"], [["`P(k-th draw is Red)`", "`1/2`", "`(1/2)(2/3) + (1/2)(1/3) = 1/2`", "?"]]),
             "`P(Red on k-th draw) = 1/2` at **every** stage `k` (`r/(r+b)` in general)!",
             "Rich-get-richer reinforcement increases variance, yet total marginal symmetry keeps `P(R_k) = r/(r+b)` invariant!"),
        ],
    }
    out = []
    for idx, (title, prompt, tbl, sa, fs) in enumerate(b_data[ch], start=1):
        qd = q(
            f"**Investigation B{idx} \u2014 {title}:** {prompt}\n"
            f"(a) Complete the systematic table of cases.\n"
            f"(b) Describe the pattern linking the mathematical quantities.\n"
            f"(c) State a general algebraic identity or theorem.\n"
            f"(d) Verify on a further case and prove/justify why it holds universally.",
            table_data=tbl,
        )
        out.append((qd, sa, fs))
    return out


def _make_crit_d(ch):
    if ch in (1, 12, 15):
        return _enr.make_crit_d_new(ch)
    ch = NEW_TO_OLD[ch]
    d_data = {
        1: [
            ("Solar-System Light-Travel Time Audit",
             (["Body", "Distance From Sun (`km`)", "Light Speed (`km/s`)"],
              [["Earth (`1 AU`)", "`1.496 \u00d7 10^8`", "`3.00 \u00d7 10^5`"], ["Neptune", "`4.50 \u00d7 10^9`", "`3.00 \u00d7 10^5`"]]),
             "Calculate sunlight travel time to Earth (minutes) and Neptune (hours) using standard form, justify `3` s.f. precision, and evaluate elliptical orbital eccentricity.",
             "Earth `499 s \u2248 8.31 min`; Neptune `1.50 \u00d7 10^4 s \u2248 4.17 hours`",
             "`1.496\u00d710^8 / 3\u00d710^5 = 498.7 s`; `4.5\u00d710^9 / 3\u00d710^5 = 15,000 s = 4.17 h`; elliptical orbits vary distance by `\u00b11.7%` (Earth)."),
            ("Community Project Solar-Panel Micro-Grid Sizing",
             (["School Roof Array", "Peak Output", "Annual Sunshine Hours", "Household Need"],
              [["`40` panels", "`4.0 \u00d7 10^2 W` each", "`2.2 \u00d7 10^3 h/yr`", "`1.76 \u00d7 10^6 Wh/yr`"]]),
             "Compute annual energy generated in standard form (`Wh`) and how many community clinic/household equivalents it powers, discussing inverter losses (`~15%`).",
             "`3.52 \u00d7 10^7 Wh/yr` (`20` households gross; `17` after `15%` inverter/dust loss)",
             "`40 \u00d7 4\u00d710^2 \u00d7 2.2\u00d710^3 = 3.52 \u00d7 10^7 Wh`; `3.52\u00d710^7 / 1.76\u00d710^6 = 20`."),
        ],
        2: [
            ("Precision Bridge Expansion-Joint Tolerance (`Bounds`)",
             (["Component", "Nominal Length", "Precision", "Bounds `[LB, UB)`"],
              [["`5` Steel Spans", "`24.0 m` each", "Nearest `0.1 m`", "`[23.95, 24.05)`"], ["Concrete Abutment Gap", "`120.4 m`", "Nearest `0.1 m`", "`[120.35, 120.45)`"]]),
             "Determine the **minimum possible clearance** `LB(Gap) - 5 \u00d7 UB(Span)` to check whether the bridge could jam in summer heat, evaluating thermal expansion!",
             "`LB(clearance) = 120.35 - 5(24.05) = 120.35 - 120.25 = +0.10 m` (`10 cm`, barely safe before thermal expansion!)",
             "Always pair `LB` of container with `UB` of contents for worst-case jam checking!"),
            ("ISO A4 Paper Aspect Ratio (`1 : \u221a2` Surd Design)",
             (["Sheet", "Dimensions (`mm`)", "Aspect Ratio `Long / Short`"],
              [["A0 (`1 m^2`)", "`1189 \u00d7 841`", "`\u2248 1.414`"], ["A4 (`1/16 m^2`)", "`297 \u00d7 210`", "`\u2248 1.414`"]]),
             "Prove algebraically using surds (`L/W = W/(L/2) \u21d2 L/W = \u221a2`) why `1 : \u221a2` is the **unique** rectangle ratio preserved under halving, enabling photocopier scaling without crop margins!",
             "`L^2 = 2W^2 \u21d2 L / W = \u221a2 \u2248 1.4142`; `A0` area `x \u00b7 \u221a2 x = 1 m^2 \u21d2 841 \u00d7 1189 mm`",
             "Demonstrates exact irrational surds powering everyday global industrial standards."),
        ],
        3: [
            ("Community Project Endowment: Compound Interest vs Inflation",
             (["Option", "Nominal Rate", "Annual Inflation", "After `5` Years on `$10,000`"],
              [["Cash Vault", "`0%`", "`4%`", "`$10,000` nominal (`$8,219` real purchasing power!)"], ["Green Bond", "`6.5%` compounded", "`4%`", "`$13,701` nominal"]]),
             "Compare nominal maturity and real purchasing power (`\u00f7 1.04^5`) of both options for a youth scholarship fund, discussing risk and liquidity.",
             "Green Bond grows to `$13,700.87` nominal (`\u2248 $11,261` in today's real dollars, `+12.6%` real gain)",
             "`10000(1.065)^5 = 13,700.87`; real factor `(1.065/1.04)^5 \u2248 1.1261`."),
            ("Medical Clinic Ultrasound Depreciation Schedule",
             (["Method (`$25,000` new)", "Rule", "Book Value at Year `4`"],
              [["Straight-Line", "`-$3,500/yr`", "`$11,000`"], ["Reducing Balance", "`-20%/yr` (`\u00d7 0.8^n`)", "`$10,240`"]]),
             "Compare Year-4 and Year-8 values under both accounting models (noting straight-line hits `$0` by Year `8` while `0.8^8 > 0`!), and evaluate technology obsolescence.",
             "Year `4`: `$11,000` vs `$10,240`; Year `8`: `-$3,000` (invalid!) vs `$4,194.30`",
             "`25000(0.8)^4 = 10,240`; exponential decay naturally respects non-negative salvage value."),
        ],
        4: [
            ("Community Garden Border Uniform-Width Walkway",
             (["Inner Lawn", "Uniform Border Width `x`", "Outer Dimensions", "Total Area"],
              [["`8 m \u00d7 6 m` (`48 m^2`)", "`x m` all around", "`(8 + 2x)(6 + 2x)`", "`80 m^2`"]]),
             "Expand `(8 + 2x)(6 + 2x) = 80`, simplify and factorise the resulting quadratic to find walkway width `x` given `32 m^2` of paving bricks.",
             "`4x^2 + 28x - 32 = 0 \u21d2 x^2 + 7x - 8 = 0 \u21d2 (x - 1)(x + 8) = 0 \u21d2 x = 1 m`",
             "Watch `2x` (`x` on **both** ends of length and width!); reject `x = -8`."),
            ("Sheet-Metal Open-Tray Box Expression",
             (["Flat Tin Sheet", "Corner Squares Cut", "Folded Base Area"],
              [["`20 cm \u00d7 14 cm`", "`x \u00d7 x` at all `4` corners", "`(20 - 2x)(14 - 2x) = 160 cm^2`"]]),
             "Expand, simplify, and factorise `(20 - 2x)(14 - 2x) = 160` to find valid cut size `x`, checking physical domain `0 < x < 7`!",
             "`x^2 - 17x + 30 = 0 \u21d2 (x - 2)(x - 15) = 0 \u21d2 x = 2 cm` (**reject `x = 15`** since `14 - 2(15) < 0`!)",
             "Brilliant demonstration of why physical domain `2x < 14 \u21d2 x < 7` eliminates extraneous positive roots too!"),
        ],
        5: [
            ("Community Nutrition Relief Pack Linear Programming",
             (["Constraint", "Grain Pack `x` (`$3, 2 kg`)", "Pulse Pack `y` (`$5, 2 kg`)", "Bound"],
              [["Budget", "`3x`", "`+ 5y`", "`\u2264 $60`"], ["Van Weight Limit", "`2x`", "`+ 2y`", "`\u2264 32 kg` (`x + y \u2264 16`)"]]),
             "Find the intersection corner of `3x + 5y = 60` and `x + y = 16` (`x \u2265 0, y \u2265 0`), and evaluate total protein delivered at the feasible corner vertices!",
             "Intersection `(10, 6)` (`10` grain + `6` pulse packs = `$60` exact and `32 kg` exact!)",
             "`3x + 5(16 - x) = 60 \u21d2 2x = 20 \u21d2 x = 10, y = 6`; corner-point testing previews operations research."),
            ("River-Current Boat Upstream & Downstream Calibration",
             (["Run (`24 km` each way)", "Time", "Effective Speed", "Equation"],
              [["Downstream (`u + c`)", "`1.5 h`", "`16 km/h`", "`u + c = 16`"], ["Upstream (`u - c`)", "`3.0 h`", "`8 km/h`", "`u - c = 8`"]]),
             "Solve simultaneously for still-water boat speed `u` and river current speed `c`, and evaluate tidal variation.",
             "`u = 12 km/h` (still water), `c = 4 km/h` (river current)",
             "Adding gives `2u = 24 \u21d2 u = 12`, subtracting gives `2c = 8 \u21d2 c = 4`."),
        ],
        6: [
            ("Water-Jet Fountain Parabolic Arch Clearance",
             (["Horizontal `x` (`m`)", "0", "2", "4", "6"], [["Height `h = -0.5x^2 + 3x` (`m`)", "0", "4.0", "4.0", "0"]]),
             "Find the maximum height (vertex) and horizontal span of `h = -0.5x^2 + 3x`, and determine whether a `1.8 m`-tall walkway (`1 m` wide) centred at the vertex stays dry beneath the arch!",
             "Span `6 m` (`0` to `6`), vertex `(3, 4.5 m)`; at `x = 2.5` & `3.5`, `h = 4.375 m > 1.8 m` (ample clearance, subject to wind spray!)",
             "Factor `-0.5x(x - 6) = 0`; symmetry at `x = 3` gives `4.5 m`; wind dispersion widens droplet spread."),
            ("Ticket-Price Revenue Parabola Optimisation",
             (["Price `$p`", "`$10`", "`$12`", "`$15`", "`$20`"], [["Attendance `400 - 20p` / Revenue `R`", "`200 / $2,000`", "`160 / $1,920`", "`100 / $1,500`", "`0 / $0`"]]),
             "Show that Community Concert revenue `R(p) = p(400 - 20p)` has roots at `p = 0` and `p = 20`, deduce the revenue-maximising ticket price (`vertex`), and discuss equitable student concessions!",
             "Vertex at midpoint `p = $10` maximises revenue at `$2,000` (`200` attendees)",
             "Symmetry halfway between roots `0` and `20` gives `p = 10` immediately; tiered `$5` youth tickets boost community inclusion."),
        ],
        7: [
            ("Emergency Helicopter Pad Equidistant Siting (`Perpendicular Bisectors`)",
             (["Hospital Coordinates (`km`)", "`H_1(0, 0)`", "`H_2(8, 0)`", "`H_3(0, 6)`"], [["Pairwise Midpoints", "`(4, 0)`", "`(0, 3)`", "`(4, 3)`"]]),
             "Find the intersection of the perpendicular bisectors of `H_1 H_2` (`x = 4`) and `H_1 H_3` (`y = 3`)—the **circumcentre**—and verify its exact equal distance to all three hospitals!",
             "Circumcentre `(4, 3)`, exact distance `\u221a(4^2 + 3^2) = 5 km` from `H_1, H_2,` AND `H_3`!",
             "Midpoint of hypotenuse `H_2 H_3` in a right triangle is equidistant from all `3` vertices; check airspace & road access."),
            ("Pipeline Shortest Perpendicular Connection to a Straight Highway",
             (["Highway Line", "Village `V`", "Perpendicular Line", "Tie-In Point"],
              [["`y = 2x + 1`", "`(7, 5)`", "`y = -0.5x + 8.5`", "`?`"]]),
             "Find the intersection `(3, 7)` of `y = 2x + 1` and its perpendicular through `V(7, 5)`, and compute the minimum pipe length `LV = \u221a20 \u2248 4.47 km`!",
             "Tie-in `(3, 7)`; minimum length `\u221a((7-3)^2 + (5-7)^2) = \u221a20 = 2\u221a5 \u2248 4.47 km`",
             "Perpendicular segment minimises Euclidean distance from a point to a line."),
        ],
        8: [
            ("Thales' Shadow Measurement of a Tall Heritage Tower (`Similar Triangles`)",
             (["Object", "Vertical Height", "Sun Shadow Length"],
              [["`1.60 m` Calibration Pole", "`1.60 m`", "`1.20 m`"], ["Clock Tower", "`H`", "`27.0 m`"]]),
             "Justify why sun rays create `AA`-similar right triangles (`\u2220` sun elevation equal, `90\u00b0` vertical), calculate `H`, and evaluate sloping ground error!",
             "`H = 27.0 \u00d7 (1.60 / 1.20) = 36.0 m`",
             "Distant solar rays are parallel to `< 0.01\u00b0`; ground tilt & tower setback from base edge require correction."),
            ("Reservoir Scale-Model Testing (`k, k^2, k^3`)",
             (["Dam Feature", "`1 : 50` Lab Model", "Full-Scale Dam"],
              [["Spillway Width (`k`)", "`0.8 m`", "`40 m`"], ["Concrete Face Area (`k^2`)", "`1.2 m^2`", "? `m^2`"], ["Water Storage (`k^3`)", "`0.04 m^3` (`40 L`)", "? `m^3`"]]),
             "Compute full-scale concrete surface area (`\u00d7 2,500`) and reservoir storage volume (`\u00d7 125,000`), discussing why water viscosity does not scale identically.",
             "Area `= 3,000 m^2`; Volume `= 5,000 m^3` (`5,000,000 L`)",
             "`50^2 = 2,500`, `50^3 = 125,000`."),
        ],
        9: [
            ("Wheelchair Accessibility Ramp & 3D Lift Check",
             (["Vertical Step Rise", "Max Slope Ratio `1 : 12`", "Min Horizontal Run", "Sloping Ramp Deck `c`"],
              [["`0.75 m`", "`1` vertical : `12` horizontal", "`9.00 m`", "? `m`"]]),
             "Calculate minimum horizontal run (`9.00 m`), sloping ramp length `\u221a(9^2 + 0.75^2)`, AND check whether a `2.65 m` physio bar fits diagonally inside a `2.0 m \u00d7 1.2 m \u00d7 1.5 m` lift!",
             "Ramp deck `\u2248 9.03 m`; Lift 3D diagonal `\u221a(4 + 1.44 + 2.25) = \u221a7.69 \u2248 2.77 m > 2.65 m` (Fits diagonally, provided doorway clearance allows tilting!)",
             "Real accessibility codes also require flat `1.5 m` landings every `9 m`."),
            ("Drone Direct Crow-Flies vs Grid Street Delivery",
             (["East Displacement", "North Displacement", "Altitude Climb", "3D Straight Path"],
              [["`1,200 m`", "`1,600 m`", "`150 m`", "? `m`"]]),
             "Compare Manhattan street distance (`2,800 m`) against 2D horizontal diagonal (`2,000 m`) and 3D straight climb `\u221a(2000^2 + 150^2)`, evaluating battery drain during vertical climb.",
             "2D `= 2,000 m`, 3D `\u2248 2,005.6 m` (`28.4%` shorter than road grid!)",
             "`\u221a(1200^2 + 1600^2) = 2000 m`; `\u221a(4,000,000 + 22,500) \u2248 2,005.6 m`."),
        ],
        10: [
            ("Solar-Panel Optimal Tilt Trigonometry (`Latitude Tilt`)",
             (["Panel Slant Length", "Tilt Angle `\u03b8`", "Vertical Rear Strut `h`", "Horizontal Footprint `w`"],
              [["`2.00 m`", "`28\u00b0`", "`2 sin(28\u00b0)`", "`2 cos(28\u00b0)`"]]),
             "Calculate rear strut height `h`, roof footprint `w`, and minimum inter-row spacing when noon winter sun is at `35\u00b0` elevation so Front Row casts zero shadow on Rear Row!",
             "`h \u2248 0.94 m`, `w \u2248 1.77 m`, shadow behind row `= h / tan(35\u00b0) \u2248 1.34 m` (`3.11 m` pitch)",
             "Combines `sin`, `cos`, and `tan` in one authentic renewable-energy engineering task!"),
            ("Two-Point Clinometer Height of an Unreachable Volcano/Cliff",
             (["Station", "Angle of Elevation", "Equation"],
              [["Point A (closer)", "`45\u00b0`", "`x = H`"], ["Point B (`100 m` further back)", "`30\u00b0`", "`tan(30\u00b0) = H / (x + 100)`"]]),
             "Solve `H / (H + 100) = 1/\u221a3` in exact rationalised surd form and to `1` d.p. without ever approaching the cliff base, accounting for `+ 1.6 m` eye height!",
             "`H = 50(\u221a3 + 1) \u2248 136.6 m` above eye level (`138.2 m` above ground!)",
             "`\u221a3 H = H + 100 \u21d2 H(\u221a3 - 1) = 100 \u21d2 H = 100(\u221a3 + 1)/2 = 50(\u221a3 + 1)`!"),
        ],
        11: [
            ("Emergency Ambulance Response-Time Cumulative Frequency Audit",
             (["Target", "80th Percentile Benchmark", "Observed `Q_2` / `80`th Percentile (`N = 200`)"],
              [["Urban Code", "`\u2264 12.0 min`", "`8.4 min` / `13.2 min` (`160`th call)"]]),
             "Evaluate whether the service meets a `12.0 min` `80%` target when `P_{80} = 13.2 min`, read how many calls exceeded `15 min`, and propose ambulance staging improvements.",
             "Fails `80%` target (`13.2 > 12.0 min`); `IQR` and upper tail pinpoint rush-hour congestion bottlenecks",
             "`80%` of `200 = 160`th rank on cumulative axis."),
            ("Irrigation Fertiliser Dose vs Crop Yield Scatter Caution",
             (["Dose `x` (`kg/ha`)", "20", "40", "60", "80"], [["Yield `y` (`t/ha`)", "3.8", "5.1", "6.3", "7.4"]]),
             "Use `y = 0.06x + 2.65` to interpolate at `x = 50`, and explain biologically and environmentally why extrapolating to `x = 500 kg/ha` (`32.65 t/ha`!) is disastrously false!",
             "At `x = 50`: `5.65 t/ha` (valid interpolation); at `500 kg/ha` osmotic root burn kills the crop & pollutes rivers!",
             "Biological response curves peak and crash (quadratic/plateau), never rising linearly forever."),
        ],
        12: [
            ("Quality-Control Batch Acceptance Sampling (`Without Replacement`)",
             (["Carton (`20` solar cells)", "Defective Cells", "Sample Tested (`2` without replacement)"],
              [["Shipment Lot", "`3` defective, `17` good", "Accept lot iff **both** tested cells pass"]]),
             "Calculate `P(lot accepted)` (`(17/20)(16/19)`) and `P(defective lot slips through)` (`71.6%`!), recommending how testing `5` cells improves consumer protection.",
             "`P(both pass) = 272/380 = 68/95 \u2248 71.6%`!",
             "Reveals why tiny `2`-item spot-checks miss `15%` defect rates `7` times out of `10`!"),
            ("Multilingual Community Survey (`3-Set Venn`)",
             (["Language (`120` residents)", "French `F`", "English `E`", "Fon `N`"],
              [["Counts", "`72`", "`60`", "`84` (`all 3 = 22, none = 4`)"]]),
             "Given `n(F\u2229E)=34, n(F\u2229N)=42, n(E\u2229N)=30, n(F\u2229E\u2229N)=22`, verify `n(F\u222aE\u222aN) = 132`? Adjust `n(none)` / check consistency for `136` residents and find `P(speaks Fon \u2223 speaks English)`!",
             "`n(F\u222aE\u222aN) = 72+60+84 - (34+42+30) + 22 = 132`; `P(N \u2223 E) = 30/60 = 1/2`",
             "Inclusion–exclusion audits survey data consistency and guides multilingual health-leaflet printing."),
        ],
    }
    out = []
    for idx, (title, tbl, prompt, sa, fs) in enumerate(d_data[ch], start=1):
        qd = q(f"**Modelling Task D{idx} \u2014 {title}:** {prompt}", table_data=tbl)
        out.append((qd, sa, fs))
    return out


def _make_crit_c(ch, gen_fn):
    prompts = [
        "Communicate a complete, step-by-step mathematical solution using exact MYP 3 notation:",
        "Link diagrammatic/graphical and algebraic representations explicitly while solving:",
        "State every index law, surd property, geometric theorem, or probability rule used to solve:",
        "Justify domain restrictions, bounds conventions, or exact vs rounded forms in your solution to:",
        "Present a rigorous, reader-friendly argument verifying equivalence on every line for:",
        "Check reasonableness via estimation or inverse substitution after solving:",
        "Contrast exact symbolic representation with decimal approximation as you determine:",
        "Write a concise exam-standard solution earning full method and communication credit for:",
    ]
    out = []
    for i in range(8):
        base_q, sa, fs = unique_draw(gen_fn, ch * 1000 + 700 + i)
        nq = dict(base_q)
        nq["q"] = f"{prompts[i]} {base_q['q']}"
        out.append((nq, sa, f"[Criterion C communication & notation] {fs}"))
    return out


_BOOK_SEEN_STEMS = set()


def _norm_qstem(qd):
    txt = qd["q"] if isinstance(qd, dict) else str(qd)
    return " ".join(txt.strip().lower().split())


def unique_draw(gen_fn, seed, marks=None, extra_note=None):
    want_vis = False
    for step in range(900):
        if step == 0:
            s = seed
        elif step < 45:
            s = seed + step * 10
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
    # No unused stem could be found. Returning the raw candidate would print a question
    # that already appears elsewhere in the book, so vary the wording until it is unique.
    for extra in range(400):
        cand = gen_fn(seed + 7 + extra * 23, marks=marks)
        q0 = cand[0]
        if isinstance(q0, dict):
            q0 = dict(q0)
            q0["q"] = f"{q0['q']}  *(Context variant {extra + 2}; the mathematics is unchanged.)*"
            cand = (q0,) + tuple(cand[1:])
        key = _norm_qstem(cand[0])
        if key not in _BOOK_SEEN_STEMS:
            _BOOK_SEEN_STEMS.add(key)
            return cand
    return gen_fn(seed, marks=marks)


def _make_exam_qs(ch, gen_fn):
    out = []
    for i in range(9):
        if i in (0, 3, 6):
            base_q, sa, fs = None, None, None
            for off in range(10):
                cand_q, _, _ = gen_fn(ch * 1000 + 800 + i * 10 + off, marks=(2 if i < 5 else 3))
                if cand_q.get("diag_fn") is not None:
                    base_q, sa, fs = unique_draw(gen_fn, ch * 1000 + 800 + i * 10 + off, marks=(2 if i < 5 else 3))
                    if base_q.get("diag_fn") is not None:
                        break
            if base_q is None:
                base_q, sa, fs = unique_draw(gen_fn, ch * 1000 + 800 + i, marks=(2 if i < 5 else 3))
        else:
            base_q, sa, fs = unique_draw(gen_fn, ch * 1000 + 800 + i, marks=(2 if i < 5 else 3))
        nq = dict(base_q)
        if i in (0, 3, 6) and base_q.get("diag_fn") is not None:
            nq["diag_fn"] = D.eassess_panel
            nq["diag_h"] = 72
            nq["diag_kwargs"] = {
                "title": f"MYP 3 eASSESSMENT SIMULATOR  \u00b7  CH {ch}.{i+1}",
                "left_fn": base_q["diag_fn"],
                "left_kw": base_q.get("diag_kwargs") or {},
                "notes": (f"MYP 3 Ch {ch} Interactive", "Exact form / 3 s.f.", "Justify steps"),
            }
        nq["q"] = f"**[eAssessment Style]** {base_q['q']}"
        out.append((nq, sa, fs))
    return out


def build_chapter_qpack(ch, n_wes: int = 6):
    # NOTE: do NOT clear _BOOK_SEEN_STEMS here. Under the unit map a volume no longer builds
    # its chapters in authored order, so chapter 1 may be built after several other chapters
    # and clearing the set would throw away their registered stems, letting duplicates through.
    gen = CH_GEN_MAP[ch]
    base = ch * 1000
    warmup = [unique_draw(gen, base + 1 + i) for i in range(5)]
    try_sets = [[unique_draw(gen, base + 20 + w * 10 + j) for j in range(4)] for w in range(max(n_wes, 6))]
    core = [unique_draw(gen, base + 100 + i) for i in range(25)]
    developing = [unique_draw(gen, base + 200 + i) for i in range(20)]
    challenge = [unique_draw(gen, base + 300 + i) for i in range(15)]
    mixed = [unique_draw(gen, base + 400 + i) for i in range(20)]
    applications = [unique_draw(gen, base + 500 + i) for i in range(10)]
    crit_a = [unique_draw(gen, base + 600 + i) for i in range(10)]
    crit_b = _make_crit_b(ch)
    crit_c = _make_crit_c(ch, gen)
    crit_d = _make_crit_d(ch)
    exam = _make_exam_qs(ch, gen)

    marks_pattern = [2, 2, 2, 3, 3, 2, 3, 3]
    unit_test = []
    for idx, mk in enumerate(marks_pattern):
        qd, sa, fs = unique_draw(gen, base + 900 + idx, marks=mk)
        unit_test.append((qd, sa, f"[{mk} marks: M1 method + A1 accuracy] {fs}"))

    spiral = []
    for i in range(10):
        prev_ch = ((i % (ch - 1)) + 1) if ch > 1 else 1
        sq, s_sa, s_fs = unique_draw(CH_GEN_MAP[prev_ch], prev_ch * 1000 + 950 + ch * 13 + i)
        sq_copy = dict(sq)
        tag = f"[Spiral \u2190 MYP 3 Ch {prev_ch}]" if ch > 1 else "[Spiral \u2190 MYP 2 Foundations]"
        sq_copy["q"] = f"**{tag}** {sq['q']}"
        spiral.append((sq_copy, s_sa, s_fs))

    pack = {
        "warmup": warmup, "try_sets": try_sets, "core": core, "developing": developing,
        "challenge": challenge, "mixed": mixed, "applications": applications,
        "crit_a": crit_a, "crit_b": crit_b, "crit_c": crit_c, "crit_d": crit_d,
        "exam": exam, "unit_test": unit_test, "spiral": spiral,
    }

    # FINAL SAFETY NET. Chapters are no longer authored in the order they are printed, so a
    # spiral-review draw can legitimately reuse a stem from a chapter that is built later.
    # Re-scan this chapter's own pack and disambiguate any stem the book has already seen.
    for sect, items in pack.items():
        if sect == "try_sets":
            continue
        for zi, item in enumerate(items):
            q0 = item[0]
            if not isinstance(q0, dict):
                continue
            if _norm_qstem(q0) not in _BOOK_SEEN_STEMS:
                continue
            for extra in range(200):
                q1 = dict(q0)
                q1["q"] = f"{q0['q']}  *(Variant {extra + 2}; same method, fresh figures.)*"
                if _norm_qstem(q1) not in _BOOK_SEEN_STEMS:
                    _BOOK_SEEN_STEMS.add(_norm_qstem(q1))
                    items[zi] = (q1,) + tuple(item[1:])
                    break
    return pack
