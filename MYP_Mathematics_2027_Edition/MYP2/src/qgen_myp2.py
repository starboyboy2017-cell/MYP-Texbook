"""Computationally Verified Visual & Analytical Question + Worked-Solution Engine for MYP Mathematics 2 (Chapters 1-12)."""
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
# CHAPTER 1..12 GENERATORS FOR MYP MATHEMATICS 2
# =====================================================================

def _ch01_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    city = CITIES[k % len(CITIES)]
    if v in (0, 1):
        a, b, c = (k % 4) + 2, ((k * 2) % 4) + 3, ((k * 3) % 4) + 1
        unit = 15 + 5 * (k % 9)
        tot = (a + b + c) * unit
        qd = q(
            f"Divide `${tot}` among Solar, Wind, and Hydro micro-grants in {city} in the three-part ratio `{a} : {b} : {c}`.",
            diag_fn=D.bar_model, diag_h=58,
            diag_kwargs={"parts": ((f"{a}p", a), (f"{b}p", b), (f"{c}p", c)), "total_lbl": f"Total = ${tot}"},
            marks=marks,
        )
        return qd, f"`${a*unit}`, `${b*unit}`, `${c*unit}`", f"Sum parts `= {a+b+c}`; `1` part `= ${tot}\u00f7{a+b+c} = ${unit}` \u2192 `${a*unit}, ${b*unit}, ${c*unit}`."
    if v == 2:
        # Combine a:b and b:c
        a, b1 = (k % 4) + 2, (k % 3) + 2
        b2, c = ((k * 2) % 3) + 3, (k % 5) + 2
        lcm_b = math.lcm(b1, b2)
        A, B, C = a * (lcm_b // b1), lcm_b, c * (lcm_b // b2)
        g = math.gcd(math.gcd(A, B), C)
        A, B, C = A // g, B // g, C // g
        qd = q(
            f"In a metallurgical alloy, `A : B = {a} : {b1}` and `B : C = {b2} : {c}`. Combine these into a single simplest integer ratio `A : B : C`.",
            table_data=(["Component", "`A`", "`B`", "`C`"], [["Ratio 1", str(a), str(b1), "-"], ["Ratio 2", "-", str(b2), str(c)], ["Combined", "?", "?", "?"]]),
            marks=marks,
        )
        return qd, f"`{A} : {B} : {C}`", f"Match `B` to `LCM({b1},{b2}) = {lcm_b}` and simplify \u2192 `{A} : {B} : {C}`."
    if v in (3, 4):
        scale_n = [500, 2000, 5000, 10000, 25000, 50000][k % 6]
        map_cm = round(2.5 + 0.5 * (k % 13), 1)
        real_m = map_cm * scale_n / 100
        real_km = real_m / 1000
        qd = q(
            f"On a `1 : {scale_n:,}` topographic map of {city}, two solar wells lie `{map_cm} cm` apart. Calculate the real ground distance in metres (`m`) and kilometres (`km`).",
            diag_fn=D.number_line, diag_h=54,
            diag_kwargs={"vmin": 0, "vmax": int(map_cm) + 2, "step": 1, "marks": ((0, "W1"), (map_cm, f"W2 ({map_cm}cm)"))},
            marks=marks,
        )
        return qd, f"`{real_m:g} m` (`{real_km:g} km`)", f"`{map_cm} \u00d7 {scale_n:,} = {map_cm*scale_n:g} cm = {real_m:g} m = {real_km:g} km`."
    if v in (5, 6):
        # Area scaling k^2 on plans!
        s_m = [2, 4, 5, 10, 20][k % 5]  # 1 cm : s_m m
        plan_area = (k % 8) + 3
        real_area = plan_area * (s_m ** 2)
        qd = q(
            f"An architectural floor plan uses linear scale `1 cm : {s_m} m`. A courtyard has area `{plan_area} cm^2` on the plan. Find its true ground area in `m^2`, explaining why the scale factor is squared.",
            diag_fn=D.mensuration_shape, diag_h=58,
            diag_kwargs={"kind": "parallelogram", "dims": (f"{plan_area} cm\u00b2", f"1cm:{s_m}m", "Area?")},
            marks=marks,
        )
        return qd, f"`{real_area} m^2`", f"`1 cm^2` on the plan represents `{s_m} m \u00d7 {s_m} m = {s_m**2} m^2`, so `{plan_area} \u00d7 {s_m**2} = {real_area} m^2`."
    if v == 7:
        p1, p2 = (k % 5) + 4, (k % 3) + 1
        diff = (p1 - p2) * (8 + 2 * (k % 7))
        unit = diff // (p1 - p2)
        tot = (p1 + p2) * unit
        qd = q(
            f"Two schools share seedlings in ratio `{p1} : {p2}`. The larger share exceeds the smaller by `{diff}` seedlings. Find the total seedlings distributed.",
            marks=marks,
        )
        return qd, f"`{tot}` seedlings", f"`{p1} - {p2} = {p1-p2}` parts `= {diff} \u21d2 1` part `= {unit}`; total `= {p1+p2} \u00d7 {unit} = {tot}`."
    if v == 8:
        a = (k % 5) + 2
        b = (k % 6) + 3
        c = ((k * 2) % 7) + 4
        x_v = Fraction(b * c, a)
        qd = q(
            f"Solve the proportion `{a} / {b} = {c} / x` for `x`, giving an exact simplified fraction or integer.",
            marks=marks,
        )
        return qd, f"`x = {_fmt_frac(x_v)}`", f"Cross-multiply `{a}x = {b*c} \u21d2 x = {b*c}/{a} = {_fmt_frac(x_v)}`."
    real_len_m = 30 + 15 * (k % 10)
    drawn_cm = 6 + 3 * (k % 5)
    n_val = Fraction(real_len_m * 100, drawn_cm)
    qd = q(
        f"A `{real_len_m} m` bridge span is drawn `{drawn_cm} cm` long on an architectural blueprint. Express the scale in the form `1 : n`.",
        marks=marks,
    )
    return qd, f"`1 : {float(n_val):g}`", f"`{drawn_cm} cm : {real_len_m*100} cm \u21d2 1 : {_fmt_frac(n_val)}` (`1 : {float(n_val):g}`)."


def _ch02_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    city = CITIES[k % len(CITIES)]
    if v in (0, 1):
        spd = 40 + 10 * (k % 7)
        hrs = Fraction((k % 5) + 2, 2)
        dist = spd * hrs
        qd = q(
            f"An electric coach from {city} travels at an average speed of `{spd} km/h` for `{float(hrs):g} hours`. Calculate the distance covered, and convert `{spd} km/h` into `m/s` (to `2` d.p. if needed).",
            diag_fn=D.linear_graph, diag_h=62,
            diag_kwargs={"xlim": (0, 5), "ylim": (0, int(spd * 4)), "lines": ((spd, 0, f"d = {spd}t"),)},
            marks=marks,
        )
        ms = round(spd / 3.6, 2)
        return qd, f"`{float(dist):g} km`; `{ms:g} m/s`", f"`d = s \u00d7 t = {spd} \u00d7 {float(hrs):g} = {float(dist):g} km`; `{spd} \u00f7 3.6 \u2248 {ms:g} m/s`."
    if v == 2:
        # Two-stage average speed (total d / total t, NOT average of speeds!)
        d1, s1 = 60, [30, 40, 60][k % 3]
        d2, s2 = 60, [20, 30, 24][(k + 1) % 3]
        t_tot = Fraction(d1, s1) + Fraction(d2, s2)
        avg_s = Fraction(d1 + d2, 1) / t_tot
        qd = q(
            f"A road cyclist rides `{d1} km` uphill at `{s1} km/h` and returns `{d2} km` downhill at `{s2} km/h`. Calculate the true average speed for the `{d1+d2} km` round trip.",
            table_data=(["Leg", "Distance (`km`)", "Speed (`km/h`)", "Time (`h`)"], [["Outward", str(d1), str(s1), "?"], ["Return", str(d2), str(s2), "?"]]),
            marks=marks,
        )
        return qd, f"`{_fmt_frac(avg_s)} km/h` (`{float(avg_s):.2f} km/h`)", f"Times `{d1}/{s1} + {d2}/{s2} = {_fmt_frac(t_tot)} h`; `v_{{avg}} = 120 \u00f7 ({_fmt_frac(t_tot)}) = {_fmt_frac(avg_s)} km/h`."
    if v in (3, 4):
        # Direct proportion y = kx
        k_const = Fraction((k % 7) + 3, 2)
        x1 = 4 + 2 * (k % 5)
        y1 = k_const * x1
        x2 = x1 + 6
        y2 = k_const * x2
        qd = q(
            f"`y` is directly proportional to `x` (`y \u221d x`), and `y = {float(y1):g}` when `x = {x1}`. Find the proportionality equation `y = kx` and calculate `y` when `x = {x2}`.",
            diag_fn=D.linear_graph, diag_h=60,
            diag_kwargs={"xlim": (0, x2 + 2), "ylim": (0, int(float(y2)) + 5), "lines": ((float(k_const), 0, f"y = {float(k_const):g}x"),)},
            marks=marks,
        )
        return qd, f"`y = {float(k_const):g}x`; `y = {float(y2):g}`", f"`k = {float(y1):g}/{x1} = {float(k_const):g}` \u2192 `y = {float(k_const):g}x`; at `x = {x2}`, `y = {float(y2):g}`."
    if v in (5, 6):
        # Inverse proportion xy = k (workers & time, pumps & hours)
        pumps1 = (k % 4) + 3
        hrs1 = ((k * 2) % 5) + 4
        prod = pumps1 * hrs1
        pumps2 = [2, 3, 4, 6][k % 4]
        hrs2 = Fraction(prod, pumps2)
        qd = q(
            f"`{pumps1}` identical solar pumps empty an irrigation reservoir in `{hrs1} hours` (`t \u221d 1/p`). Assuming constant pump rates, how long will `{pumps2}` pumps take?",
            diag_fn=D.curve_graph, diag_h=60,
            diag_kwargs={"kind": "recip", "coeffs": (prod,), "xlim": (1, 10), "ylim": (0, prod), "label": f"p \u00b7 t = {prod}"},
            marks=marks,
        )
        return qd, f"`{float(hrs2):g} hours`", f"Inverse constant `k = {pumps1} \u00d7 {hrs1} = {prod}` pump-hours; `t = {prod}/{pumps2} = {float(hrs2):g} h`."
    if v == 7:
        # Density = mass / volume
        vol = 20 + 10 * (k % 8)
        dens = round(1.5 + 0.4 * (k % 12), 1)
        mass = round(vol * dens, 1)
        qd = q(
            f"A metal laboratory specimen has volume `{vol} cm^3` and density `{dens} g/cm^3`. Calculate its mass in grams and kilograms.",
            marks=marks,
        )
        return qd, f"`{mass:g} g` (`{mass/1000:g} kg`)", f"`m = \u03c1V = {dens} \u00d7 {vol} = {mass:g} g = {mass/1000:g} kg`."
    if v == 8:
        # Pressure = Force / Area
        force = 300 + 60 * (k % 10)
        area = round(0.4 + 0.2 * (k % 6), 1)
        press = Fraction(force, 1) / Fraction(str(area))
        qd = q(
            f"A supply crate exerts a downward weight force of `{force} N` over a rectangular contact area of `{area} m^2`. Calculate the pressure `P = F/A` in `N/m^2` (`Pa`).",
            marks=marks,
        )
        return qd, f"`{float(press):g} Pa`", f"`P = F / A = {force} / {area} = {float(press):g} N/m^2`."
    litres = 180 + 30 * (k % 9)
    mins = 12 + 3 * (k % 5)
    rate = Fraction(litres, mins)
    qd = q(
        f"A water-filtration pipe delivers `{litres} L` in `{mins} minutes`. Find the flow rate in `L/min` and the volume delivered in `1.5 hours`.",
        marks=marks,
    )
    vol90 = rate * 90
    return qd, f"`{float(rate):g} L/min`; `{float(vol90):g} L`", f"Rate `= {litres}/{mins} = {float(rate):g} L/min`; in `90` min: `{float(rate):g} \u00d7 90 = {float(vol90):g} L`."


def _ch03_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    if v in (0, 1):
        # Reverse percentage!
        orig = 120 + 40 * (k % 12)
        pct = [10, 15, 20, 25][k % 4]
        disc = (k % 2 == 0)
        mult = Fraction(100 - pct if disc else 100 + pct, 100)
        sale = orig * mult
        word = f"after a `{pct}%` discount" if disc else f"including `{pct}%` VAT tax"
        qd = q(
            f"A solar inverter unit costs `${float(sale):g}` {word}. Use a reverse-percentage multiplier equation to find its original pre-change price.",
            diag_fn=D.bar_model, diag_h=56,
            diag_kwargs={"parts": ((f"{100-pct if disc else 100}%", 4), (f"{pct}%", 1)), "total_lbl": f"New = ${float(sale):g}"},
            marks=marks,
        )
        return qd, f"`${orig}`", f"`P_0 \u00d7 {float(mult):.2f} = {float(sale):g} \u21d2 P_0 = {float(sale):g} \u00f7 {float(mult):.2f} = ${orig}`."
    if v == 2:
        # Significant figures rounding (2 s.f. and 3 s.f.)
        val = round(0.003456 + 0.000713 * (k % 25), 6)
        sf2 = float(f"{val:.2g}")
        qd = q(
            f"Round the laboratory concentration `{val:.6f} mol/L` to `2` significant figures, noting why leading zeros are not significant.",
            diag_fn=D.bounds_interval, diag_h=54,
            diag_kwargs={"center": f"{sf2:g}", "lo": f"{sf2 - 0.00005:.5f}", "hi": f"{sf2 + 0.00005:.5f}", "unit": "M"},
            marks=marks,
        )
        return qd, f"`{sf2:g}`", f"First non-zero digit begins after `0.00...`, so 2 s.f. rounding gives `{sf2:g}`."
    if v == 3:
        # Percentage error = |approx - exact| / exact * 100%
        exact = 80 + 20 * (k % 8)
        meas = exact + ((-1) ** k) * ((k % 5) + 2)
        err_pct = Fraction(abs(meas - exact) * 100, exact)
        qd = q(
            f"A physics student measures a `{exact} cm` pendulum string as `{meas} cm`. Calculate the percentage error to `2` decimal places.",
            table_data=(["Measured", "True Exact", "Absolute Error", "`% Error`"], [[f"{meas} cm", f"{exact} cm", f"{abs(meas-exact)} cm", "?"]]),
            marks=marks,
        )
        return qd, f"`{float(err_pct):.2f}%`", f"`(|{meas} - {exact}| / {exact}) \u00d7 100% = ({abs(meas-exact)}/{exact})\u00d7100% = {float(err_pct):.2f}%`."
    if v in (4, 5):
        # Negative integer indices preview / evaluation
        base = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12][k % 11]
        exp = -(((k // 11) % 4) + 1)
        shift_e = ((k // 44) % 5) + 3
        fr = Fraction(1, base ** abs(exp))
        qd = q(
            f"Evaluate `{base}^{{{exp}}}` as an exact unit fraction and simplify `{base}^{{{exp + shift_e}}} \u00d7 {base}^{{{exp}}}`.",
            marks=marks,
        )
        prod_e = 2 * exp + shift_e
        return qd, f"`{_fmt_frac(fr)}`; `{base}^{{{prod_e}}}`", f"`{base}^{{{exp}}} = 1/{base}^{abs(exp)} = {_fmt_frac(fr)}`; adding exponents gives `{base}^{{{prod_e}}}`."
    if v == 6:
        # Simple interest I = Prt / 100
        P = 400 + 150 * (k % 23)
        r = [3, 4, 5, 6, 7, 8, 9][(k // 23) % 7]
        t = ((k // 5) % 6) + 2
        I = Fraction(P * r * t, 100)
        I_s = f"{int(I)}" if I.denominator == 1 else f"{float(I):.2f}"
        A_s = f"{int(P + I)}" if I.denominator == 1 else f"{float(P + I):.2f}"
        qd = q(
            f"A community savings bond invests `${P}` at `{r}%` per annum **simple interest** for `{t}` years. Find the interest `I` earned and the total final balance `A`.",
            diag_fn=D.growth_curve, diag_h=58,
            diag_kwargs={"p0": P, "rate": r / 100, "years": t, "label": f"Simple Interest {r}% p.a."},
            marks=marks,
        )
        return qd, f"`I = ${I_s}`, `A = ${A_s}`", f"`I = P \u00d7 (r/100) \u00d7 t = {P} \u00d7 {r/100} \u00d7 {t} = ${I_s}`; `A = ${A_s}`."
    if v == 7:
        # Successive percentage changes
        p0 = 120 + 40 * (k % 19)
        r1 = [10, 15, 20, 25, 30][(k // 19) % 5]
        r2 = [5, 10, 15, 20, 25][(k // 7) % 5]
        m = Fraction(100 + r1, 100) * Fraction(100 - r2, 100)
        fin = p0 * m
        net_pct = (m - 1) * 100
        qd = q(
            f"An item priced at `${p0}` rises by `{r1}%` and is later discounted by `{r2}%`. Find the final price and the single net percentage change.",
            marks=marks,
        )
        return qd, f"`${float(fin):g}` (`{float(net_pct):+g}%`)", f"Combined multiplier `= {(100+r1)/100:.2f} \u00d7 {(100-r2)/100:.2f} = {float(m):g}` (`{float(net_pct):+g}%`); `${p0} \u00d7 {float(m):g} = ${float(fin):g}`."
    if v == 8:
        # Signed rational arithmetic
        f1 = -Fraction((k % 5) + 1, 6)
        f2 = Fraction((k % 4) + 1, 4)
        res = f1 - f2
        qd = q(
            f"Evaluate the signed rational expression `({_fmt_frac(f1)}) - ({_fmt_frac(f2)})` in lowest terms.",
            marks=marks,
        )
        return qd, f"`{_fmt_frac(res)}`", f"Over `LCD = 12`: `{f1.numerator*2}/12 - {f2.numerator*3}/12 = {_fmt_frac(res)}`."
    # Signed fraction product/quotient
    f1 = -Fraction((k % 4) + 2, 5)
    f2 = -Fraction(3, (k % 5) + 4)
    res = f1 * f2
    qd = q(
        f"Compute `({_fmt_frac(f1)}) \u00d7 ({_fmt_frac(f2)})`, justifying the positive sign.",
        marks=marks,
    )
    return qd, f"`{_fmt_frac(res)}`", f"Two negative rationals multiply to positive: `{_fmt_frac(res)}`."


def _ch04_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    if v in (0, 1):
        # Factorising linear expressions via HCF area model
        g = (k % 6) + 2
        a = (k % 4) + 2
        b = ((k * 2) % 5) + 3
        if math.gcd(a, b) > 1:
            b += 1
        t1, t2 = g * a, g * b
        qd = q(
            f"Factorise `{t1}x + {t2}` completely by extracting `HCF({t1}, {t2})` using the area model below.",
            diag_fn=D.area_brackets, diag_h=58,
            diag_kwargs={"top_terms": (f"{a}x", f"+ {b}"), "side_terms": (f"{g}",), "cells": ((f"{t1}x", f"+{t2}"),)},
            marks=marks,
        )
        return qd, f"`{g}({a}x + {b})`", f"`HCF({t1}, {t2}) = {g}`; factoring out `{g}` gives `{g}({a}x + {b})`."
    if v == 2:
        # Factorise with algebraic variable factor, e.g., 6x^2 - 9xy
        g = (k % 5) + 2
        a, b = (k % 3) + 2, ((k * 2) % 4) + 3
        if math.gcd(a, b) > 1:
            b += 1
        qd = q(
            f"Factorise `{g*a}x^2 - {g*b}xy` completely, checking by re-expanding.",
            marks=marks,
        )
        return qd, f"`{g}x({a}x - {b}y)`", f"Common factor of `{g*a}x^2` and `{g*b}xy` is `{g}x` \u2192 `{g}x({a}x - {b}y)`."
    if v in (3, 4):
        # Algebraic index laws: (c x^m)(d x^n) / (e x^p)
        c1 = [2, 3, 4][k % 3]
        c2 = [3, 4, 6][(k + 1) % 3]
        m, n, p_e = (k % 4) + 3, ((k * 2) % 4) + 2, (k % 3) + 1
        coef = (c1 * c2) // 2
        qd = q(
            f"Simplify `({c1}x^{m} \u00d7 {c2}x^{n}) / (2x^{p_e})`.",
            table_data=(["Numerator", "Denominator", "Simplified `ax^k`"], [[f"{c1}x^{m} \u00b7 {c2}x^{n}", f"2x^{p_e}", "?"]]),
            marks=marks,
        )
        return qd, f"`{coef}x^{{{m+n-p_e}}}`", f"Coefficients `({c1}\u00d7{c2})/2 = {coef}`; exponents `{m}+{n}-{p_e} = {m+n-p_e}` \u2192 `{coef}x^{{{m+n-p_e}}}`."
    if v == 5:
        # Power of algebraic monomial (ax^m y^n)^2 or ^3
        a = (k % 4) + 2
        m, n = (k % 3) + 2, ((k * 2) % 3) + 1
        pw = 2 if k % 2 == 0 else 3
        qd = q(
            f"Expand `({a}x^{m}y^{n})^{pw}` completely.",
            marks=marks,
        )
        return qd, f"`{a**pw}x^{{{m*pw}}}y^{{{n*pw}}}`", f"Raise numerical coefficient `{a}^{pw} = {a**pw}` and multiply each variable exponent by `{pw}`."
    if v == 6:
        # Expand & simplify a(bx + c) - d(ex - f)
        a, b, c = (k % 4) + 2, (k % 3) + 2, (k % 5) + 1
        d, e, f = (k % 3) + 2, 1, (k % 6) + 2
        cx = a * b - d * e
        cc = a * c + d * f
        qd = q(
            f"Expand and simplify `{a}({b}x + {c}) - {d}(x - {f})`, watching the double-negative term.",
            marks=marks,
        )
        return qd, f"`{cx}x + {cc}`", f"`{a*b}x + {a*c} - {d}x + {d*f} = {cx}x + {cc}`."
    if v == 7:
        # Add/subtract algebraic fractions with integer denominators
        d1, d2 = [3, 4][k % 2], [2, 5][(k + 1) % 2]
        lcd = math.lcm(d1, d2)
        m1, m2 = lcd // d1, lcd // d2
        cx = m1 + m2
        cc = m1 * ((k % 4) + 1) - m2 * 1
        a_const = (k % 4) + 1
        qd = q(
            f"Combine `(x + {a_const})/{d1} + (x - 1)/{d2}` into a single simplified fraction over `{lcd}`.",
            marks=marks,
        )
        ans_num = f"{cx}x {'+' if cc >= 0 else '-'} {abs(cc)}" if cc != 0 else f"{cx}x"
        return qd, f"`({ans_num})/{lcd}`", f"`[{m1}(x+{a_const}) + {m2}(x-1)]/{lcd} = ({ans_num})/{lcd}`."
    if v == 8:
        # Simplify algebraic fraction by cancelling common factor
        g = (k % 5) + 2
        a = (k % 4) + 2
        qd = q(
            f"Factorise the numerator to simplify `({g*a}x + {g}) / {g}`, explaining why cancelling only one summand would fail.",
            diag_fn=D.area_brackets, diag_h=54,
            diag_kwargs={"top_terms": (f"{a}x", "+ 1"), "side_terms": (f"{g}",), "cells": ((f"{g*a}x", f"+{g}"),)},
            marks=marks,
        )
        return qd, f"`{a}x + 1`", f"Factor out `{g}`: `{g}({a}x + 1)/{g} = {a}x + 1`."
    # Perimeter & area algebraic simplification
    a = (k % 4) + 2
    b = (k % 5) + 3
    qd = q(
        f"A rectangle has width `{a} cm` and length `(2x + {b}) cm`. Write expanded expressions for its area and its perimeter.",
        marks=marks,
    )
    return qd, f"Area `= {2*a}x + {a*b}`; Perimeter `= 4x + {2*(a+b)}`", f"`A = {a}(2x+{b}) = {2*a}x + {a*b}`; `P = 2({a} + 2x + {b}) = 4x + {2*(a+b)}`."


def _ch05_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    if v in (0, 1):
        # Unknowns on both sides
        x_sol = ((k % 9) + 2) * (-1 if k % 3 == 0 else 1)
        a = (k % 4) + 5
        c = (k % 3) + 2
        b = (k % 7) - 3
        d = (a - c) * x_sol + b
        b_s = f"+ {b}" if b >= 0 else f"- {abs(b)}"
        d_s = f"+ {d}" if d >= 0 else f"- {abs(d)}"
        qd = q(
            f"Solve `{a}x {b_s} = {c}x {d_s}` with unknowns on both sides, and verify your root.",
            diag_fn=D.balance_scale, diag_h=60,
            diag_kwargs={"left_lbl": f"{a}x {b_s}", "right_lbl": f"{c}x {d_s}"},
            marks=marks,
        )
        return qd, f"`x = {x_sol}`", f"Subtract `{c}x`: `{a-c}x {b_s} = {d} \u21d2 {a-c}x = {d-b} \u21d2 x = {x_sol}`."
    if v in (2, 3):
        # Solve & graph linear inequality on number line!
        a = (k % 4) + 2
        bound = (k % 5) - 1
        b = (k % 6) + 1
        rhs = a * bound + b
        strict = (k % 2 == 0)
        op = "<" if strict else "\u2264"
        qd = q(
            f"Solve the linear inequality `{a}x + {b} {op} {rhs}`, represent the solution ray on the number line, and state the largest integer satisfying it.",
            diag_fn=D.number_line, diag_h=56,
            diag_kwargs={"vmin": -4, "vmax": 6, "step": 2, "marks": (), "ray": (bound, "left", not strict)},
            marks=marks,
        )
        max_int = (bound - 1) if strict else bound
        return qd, f"`x {op} {bound}`; max integer `= {max_int}`", f"`{a}x {op} {rhs - b} \u21d2 x {op} {bound}`; largest integer is `{max_int}`."
    if v == 4:
        # Dividing inequality by a NEGATIVE flips sign!
        a = -((k % 4) + 2)
        sol = (k % 6) + 2
        b = 20 + (k % 9)
        rhs = b + a * sol
        qd = q(
            f"Solve `{b} - {abs(a)}x \u2265 {rhs}`, explaining why dividing by `{a}` reverses the inequality direction.",
            marks=marks,
        )
        return qd, f"`x \u2264 {sol}`", f"`-{abs(a)}x \u2265 {rhs - b}`; dividing both sides by negative `{a}` reverses order \u2192 `x \u2264 {sol}`."
    if v in (5, 6):
        # Changing the subject of a linear formula
        formulas = [
            ("v = u + at", "t", "t = (v - u)/a", "Subtract `u`, then divide by `a`"),
            ("P = 2l + 2w", "w", "w = (P - 2l)/2", "Subtract `2l`, then divide by `2`"),
            ("C = 5(F - 32)/9", "F", "F = (9C)/5 + 32", "Multiply by `9`, divide by `5`, add `32`"),
            ("A = (1/2)(a + b)h", "a", "a = (2A)/h - b", "Multiply by `2`, divide by `h`, subtract `b`"),
            ("y = mx + c", "x", "x = (y - c)/m", "Subtract `c`, then divide by `m`"),
        ]
        f_eq, subj, ans_f, steps_s = formulas[k % len(formulas)]
        val_test = (k % 7) + 3
        qd = q(
            f"Rearrange the formula `{f_eq}` (parameter `{val_test}`) to make `{subj}` the subject.",
            table_data=(["Original Formula", "Target Subject", "Rearranged Formula"], [[f"`{f_eq}`", f"`{subj}`", "?"]]),
            marks=marks,
        )
        return qd, f"`{ans_f}`", f"{steps_s} \u2192 `{ans_f}`."
    if v == 7:
        # Fractional equation (x + a)/2 = (x + b)/3
        x_s = (k % 9) + 4
        b = (k % 5) + 1
        # Make 3(x_s + a) == 2(x_s + b) => 3a = 2b - x_s; pick x_s so divisible by 3!
        x_s = 3 * ((k % 5) + 2)
        b = 3 * ((k % 3) + 1)
        a = (2 * b - x_s) // 3
        a_s = f"+ {a}" if a >= 0 else f"- {abs(a)}"
        qd = q(
            f"Clear denominators by multiplying by `6` to solve `(x {a_s})/2 = (x + {b})/3`.",
            marks=marks,
        )
        return qd, f"`x = {x_s}`", f"`3(x {a_s}) = 2(x + {b}) \u21d2 3x + {3*a} = 2x + {2*b} \u21d2 x = {x_s}`."
    if v == 8:
        # Compound double inequality a < 2x + 1 <= b
        lo_x = -((k % 3) + 1)
        hi_x = (k % 4) + 2
        c_v = (k % 4) + 1
        qd = q(
            f"Solve the double inequality `{2*lo_x + c_v} < 2x + {c_v} \u2264 {2*hi_x + c_v}` and list all integer solutions.",
            marks=marks,
        )
        ints = list(range(lo_x + 1, hi_x + 1))
        return qd, f"`{lo_x} < x \u2264 {hi_x}`; integers `{ints}`", f"Subtract `{c_v}` then divide all three parts by `2`: `{lo_x} < x \u2264 {hi_x}`."
    # Word equation with brackets on both sides
    x_s = (k % 7) + 5
    qd = q(
        f"`4` identical packs of `(x - 2)` pens hold the same total as `2` packs of `(x + {x_s - 4})` pens. Solve `4(x - 2) = 2(x + {x_s - 4})` for `x`.",
        marks=marks,
    )
    return qd, f"`x = {x_s}`", f"`4x - 8 = 2x + {2*(x_s-4)} \u21d2 2x = {2*x_s} \u21d2 x = {x_s}`."


def _ch06_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    if v in (0, 1, 2):
        m = [-2, -1, 1, 2, 3][k % 5]
        c_v = ((k * 2) % 7) - 3
        lbl = f"y = {m}x {'+' if c_v >= 0 else '-'} {abs(c_v)}" if c_v != 0 else f"y = {m}x"
        qd = q(
            f"For the straight line through `(0, {c_v})` and `(1, {m + c_v})` shown below, state its gradient `m`, its equation in the form `y = mx + c`, and verify that `({3 + k % 7}, {(3 + k % 7)*m + c_v})` lies on the line.",
            diag_fn=D.linear_graph, diag_h=68,
            diag_kwargs={"xlim": (-4, 4), "ylim": (-6, 6), "lines": ((m, c_v, lbl),), "points": [(0, c_v, f"(0,{c_v})"), (1, m + c_v, "")]},
            marks=marks,
        )
        return qd, f"`m = {m}`, `(0, {c_v})`, `{lbl}`, Yes", f"Gradient `m = {m}`, intercept `c = {c_v}` \u2192 `{lbl}`; substituting confirms the point lies on the line."
    if v in (3, 4):
        x1, y1 = -((k % 3) + 1), (k % 4) - 2
        m = ((k % 4) + 1) * (-1 if k % 2 else 1)
        dx = (k % 3) + 2
        x2, y2 = x1 + dx, y1 + m * dx
        c_v = y1 - m * x1
        qd = q(
            f"Calculate the gradient `m = (y_2 - y_1)/(x_2 - x_1)` of the line through `A({x1}, {y1})` and `B({x2}, {y2})`, and write its equation `y = mx + c`.",
            table_data=(["Point", "`x`", "`y`"], [["`A`", str(x1), str(y1)], ["`B`", str(x2), str(y2)]]),
            marks=marks,
        )
        eq = f"y = {m}x {'+' if c_v >= 0 else '-'} {abs(c_v)}" if c_v != 0 else f"y = {m}x"
        return qd, f"`m = {m}`; `{eq}`", f"`m = ({y2} - ({y1}))/({x2} - ({x1})) = {y2-y1}/{dx} = {m}`; `c = {y1} - ({m})({x1}) = {c_v}` \u2192 `{eq}`."
    if v == 5:
        # Parallel line through a given point
        m = (k % 4) + 2
        c0 = (k % 5) + 1
        px, py = (k % 4) + 1, (k % 7) - 2
        c_new = py - m * px
        qd = q(
            f"Find the equation of the line **parallel** to `y = {m}x + {c0}` that passes through `({px}, {py})`.",
            marks=marks,
        )
        eq = f"y = {m}x {'+' if c_new >= 0 else '-'} {abs(c_new)}" if c_new != 0 else f"y = {m}x"
        return qd, f"`{eq}`", f"Parallel lines share gradient `m = {m}`; `{py} = {m}({px}) + c \u21d2 c = {c_new}` \u2192 `{eq}`."
    if v == 6:
        # x- and y-intercepts of Ax + By = C
        a = [2, 3, 4][k % 3]
        b = [3, 5, 2][(k + 1) % 3]
        C = a * b * ((k % 3) + 1)
        xi, yi = C // a, C // b
        qd = q(
            f"Find both axis intercepts (`x`-intercept and `y`-intercept) and the gradient of `{a}x + {b}y = {C}`.",
            marks=marks,
        )
        m_f = -Fraction(a, b)
        return qd, f"`({xi}, 0)`, `(0, {yi})`, `m = {_fmt_frac(m_f)}`", f"Set `y=0 \u21d2 x={xi}`; set `x=0 \u21d2 y={yi}`; `y = ({_fmt_frac(m_f)})x + {yi}`."
    if v == 7:
        # Horizontal & vertical lines
        xv = (k % 7) - 3
        yv = ((k * 2) % 7) - 2
        qd = q(
            f"State the equations and gradients of the horizontal line and the vertical line intersecting at `P({xv}, {yv})`.",
            marks=marks,
        )
        return qd, f"Horizontal `y = {yv}` (`m = 0`); Vertical `x = {xv}` (`m` undefined)", f"`y = {yv}` has rise `0` (`m=0`); `x = {xv}` has run `0` (`\u00f70` undefined)."
    # Real-life linear cost/tank model C = mt + c
    c0 = 25 + 5 * (k % 6)
    rate = 12 + 3 * (k % 5)
    t_v = (k % 6) + 3
    tot = rate * t_v + c0
    qd = q(
        f"A solar technician callout service charges a fixed fee of `${c0}` plus `${rate}` per hour `t` (`C = {rate}t + {c0}`). Interpret the gradient and `C`-intercept in context, and find `t` when `C = ${tot}`.",
        diag_fn=D.func_machine, diag_h=52,
        diag_kwargs={"op1": f"\u00d7 {rate}", "op2": f"+ {c0}", "inp": "t", "out": f"{rate}t + {c0}"},
        marks=marks,
    )
    return qd, f"Gradient `= ${rate}/h`, intercept `= ${c0}` callout; `t = {t_v} h`", f"`{rate}t + {c0} = {tot} \u21d2 {rate}t = {tot - c0} \u21d2 t = {t_v} h`."


def _ch07_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    if v in (0, 1, 2):
        # Three-figure compass bearings & back-bearings!
        brg = 25 + (k * 13) % 145  # 025 to 169
        back = brg + 180
        qd = q(
            f"From Lighthouse `A`, Vessel `B` lies on a three-figure bearing of `{brg:03d}\u00b0`. Calculate the **back-bearing** of `A` from `B`, justifying via co-interior North lines.",
            diag_fn=D.angle_figure, diag_h=68,
            diag_kwargs={"mode": "bearing", "labels": (f"{brg:03d}\u00b0",)},
            marks=marks,
        )
        return qd, f"`{back:03d}\u00b0`", f"North lines at `A` and `B` are parallel; co-interior angle `= 180\u00b0 - {brg}\u00b0 = {180-brg}\u00b0`, so clockwise from North at `B` is `360\u00b0 - {180-brg}\u00b0 = {back:03d}\u00b0` (`{brg:03d}\u00b0 + 180\u00b0`)."
    if v in (3, 4):
        a = 42 + (k * 7) % 82
        qd = q(
            f"Parallel beams `PQ \u2225 RS` are crossed by a brace at `{a}\u00b0`. Prove step-by-step the size of alternate angle `x` and co-interior angle `y`.",
            diag_fn=D.angle_figure, diag_h=64,
            diag_kwargs={"mode": "parallel", "labels": (f"{a}\u00b0", "x")},
            marks=marks,
        )
        return qd, f"`x = {a}\u00b0`, `y = {180-a}\u00b0`", f"Alternate interior (`PQ \u2225 RS`) `\u21d2 x = {a}\u00b0`; co-interior `\u21d2 y = 180\u00b0 - {a}\u00b0 = {180-a}\u00b0`."
    if v in (5, 6):
        n = [6, 8, 9, 10, 12, 15, 18, 20, 24, 30][k % 10]
        ext = 360 // n
        intr = 180 - ext
        qd = q(
            f"A regular polygon has exterior angle `{ext}\u00b0`. Find the number of sides `n`, one interior angle, and the total interior angle sum.",
            table_data=(["Exterior `\u03b8_e`", "Sides `n`", "Interior `\u03b8_i`", "Total Sum"], [[f"{ext}\u00b0", "?", "?", "?"]]),
            marks=marks,
        )
        return qd, f"`n = {n}`, Int `= {intr}\u00b0`, Sum `= {(n-2)*180}\u00b0`", f"`n = 360\u00b0/{ext}\u00b0 = {n}`; interior `= 180\u00b0 - {ext}\u00b0 = {intr}\u00b0`; sum `= ({n}-2)\u00d7180\u00b0 = {(n-2)*180}\u00b0`."
    if v == 7:
        # Irregular pentagon/hexagon algebraic angles
        x_v = 20 + (k % 12)
        # Pentagon sum = 540: angles 2x, 3x, 2x+10, 3x-20, c_last
        s4 = 10 * x_v - 10
        last = 540 - s4
        qd = q(
            f"The five interior angles of a convex pentagon are `2x\u00b0`, `3x\u00b0`, `(2x + 10)\u00b0`, `(3x - 20)\u00b0`, and `{last}\u00b0`. Solve for `x`.",
            marks=marks,
        )
        return qd, f"`x = {x_v}`", f"Pentagon sum `= (5-2)\u00d7180\u00b0 = 540\u00b0`: `10x - 10 + {last} = 540 \u21d2 10x = {550 - last} \u21d2 x = {x_v}`."
    if v == 8:
        a1, a2 = 38 + (k * 3) % 45, 47 + (k * 5) % 45
        qd = q(
            f"Use the Exterior Angle Theorem on a triangle with remote interior angles `{a1}\u00b0` and `{a2}\u00b0` to find the exterior angle `e`.",
            diag_fn=D.angle_figure, diag_h=60,
            diag_kwargs={"mode": "ext_angle", "labels": (f"{a1}\u00b0", f"{a2}\u00b0", "e")},
            marks=marks,
        )
        return qd, f"`e = {a1+a2}\u00b0`", f"`e = {a1}\u00b0 + {a2}\u00b0 = {a1+a2}\u00b0` (exterior angle of triangle)."
    brg_b = 195 + (k * 11) % 150
    back_b = brg_b - 180
    qd = q(
        f"A reconnaissance aircraft flies on bearing `{brg_b:03d}\u00b0` from Airport `P` to `Q`. State the three-figure return bearing from `Q` to `P`.",
        marks=marks,
    )
    return qd, f"`{back_b:03d}\u00b0`", f"Since `{brg_b}\u00b0 > 180\u00b0`, subtract `180\u00b0`: `{brg_b} - 180 = {back_b:03d}\u00b0`."


def _ch08_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    if v in (0, 1, 2):
        r = (k % 11) + 3
        c_ex = 2 * r
        a_ex = r * r
        c_num = round(2 * math.pi * r, 2)
        a_num = round(math.pi * r * r, 2)
        qd = q(
            f"A circular disc has radius `r = {r} cm`. Calculate its circumference `C` and area `A` both in **exact `\u03c0` form** and rounded to `2` d.p.",
            diag_fn=D.mensuration_shape, diag_h=62,
            diag_kwargs={"kind": "circle", "dims": (f"r = {r} cm",)},
            marks=marks,
        )
        return qd, f"`C = {c_ex}\u03c0 \u2248 {c_num:.2f} cm`; `A = {a_ex}\u03c0 \u2248 {a_num:.2f} cm^2`", f"`C = 2\u03c0({r}) = {c_ex}\u03c0 \u2248 {c_num:.2f} cm`; `A = \u03c0({r})^2 = {a_ex}\u03c0 \u2248 {a_num:.2f} cm^2`."
    if v in (3, 4):
        a = 10 + 2 * (k % 8)
        b = 6 + 2 * ((k * 2) % 6)
        h = 5 + (k % 7)
        area = Fraction((a + b) * h, 2)
        qd = q(
            f"A trapezium canal cross-section has parallel sides `a = {a} m`, `b = {b} m`, and perpendicular depth `h = {h} m`. Calculate its cross-sectional area.",
            diag_fn=D.mensuration_shape, diag_h=62,
            diag_kwargs={"kind": "trapezium", "dims": (f"{a} m", f"{b} m", f"{h} m")},
            marks=marks,
        )
        return qd, f"`{float(area):g} m^2`", f"`A = (1/2)(a + b)h = (1/2)({a} + {b})({h}) = {float(area):g} m^2`."
    if v == 5:
        # Semicircle perimeter (curved arc + diameter!) & area
        r = 4 + 2 * (k % 7)
        perim = round(math.pi * r + 2 * r, 2)
        area = round(0.5 * math.pi * r * r, 2)
        qd = q(
            f"A semicircular arch window has radius `r = {r} cm` (diameter `{2*r} cm`). Calculate its **total perimeter** (including straight base!) and area to `2` d.p.",
            marks=marks,
        )
        return qd, f"`P = {r}\u03c0 + {2*r} \u2248 {perim:.2f} cm`, `A \u2248 {area:.2f} cm^2`", f"Arc `= \u03c0r = {r}\u03c0` plus straight diameter `{2*r}` \u2192 `{perim:.2f} cm`; `A = (1/2)\u03c0r^2 \u2248 {area:.2f} cm^2`."
    if v == 6:
        # Kite / Rhombus area = (1/2) d1 * d2
        d1 = 8 + 2 * (k % 9)
        d2 = 6 + 2 * ((k * 3) % 8)
        area = (d1 * d2) // 2
        qd = q(
            f"A kite sail has perpendicular diagonals `d_1 = {d1} cm` and `d_2 = {d2} cm`. Calculate its area using `A = (1/2) d_1 d_2`.",
            table_data=(["Diagonal `d_1`", "Diagonal `d_2`", "Kite Area"], [[f"{d1} cm", f"{d2} cm", "?"]]),
            marks=marks,
        )
        return qd, f"`{area} cm^2`", f"Enclosing rectangle is `{d1}\u00d7{d2}`; kite occupies half: `(1/2)({d1})({d2}) = {area} cm^2`."
    if v in (7, 8):
        # Annulus (concentric ring) area pi(R^2 - r^2)
        r_in = (k % 6) + 3
        R_out = r_in + (k % 4) + 2
        diff_sq = R_out ** 2 - r_in ** 2
        num_a = round(math.pi * diff_sq, 2)
        qd = q(
            f"A circular stone walkway surrounds a pond of inner radius `{r_in} m` with outer radius `{R_out} m`. Find the shaded ring area in exact `\u03c0` form and to `2` d.p.",
            diag_fn=D.mensuration_shape, diag_h=60,
            diag_kwargs={"kind": "circle", "dims": (f"R={R_out}, r={r_in}",)},
            marks=marks,
        )
        return qd, f"`{diff_sq}\u03c0 \u2248 {num_a:.2f} m^2`", f"`\u03c0(R^2 - r^2) = \u03c0({R_out}^2 - {r_in}^2) = {diff_sq}\u03c0 \u2248 {num_a:.2f} m^2`."
    # Reverse circle: find radius from exact area or circumference
    r = (k % 12) + 4
    qd = q(
        f"A circular solar collector dish has exact area `{r*r}\u03c0 m^2`. Find its radius `r` and exact circumference `C`.",
        marks=marks,
    )
    return qd, f"`r = {r} m`, `C = {2*r}\u03c0 m`", f"`\u03c0r^2 = {r*r}\u03c0 \u21d2 r = {r} m`; `C = 2\u03c0({r}) = {2*r}\u03c0 m`."


def _ch09_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    if v in (0, 1, 2):
        r = (k % 7) + 3
        h = ((k * 2) % 9) + 5
        vol_ex = r * r * h
        tsa_ex = 2 * r * r + 2 * r * h
        vol_n = round(math.pi * vol_ex, 2)
        tsa_n = round(math.pi * tsa_ex, 2)
        qd = q(
            f"A closed cylindrical grain silo has radius `r = {r} cm` and height `h = {h} cm`. Calculate its volume `V = \u03c0r^2h` and total surface area `TSA = 2\u03c0r^2 + 2\u03c0rh` in exact `\u03c0` form and to `1` d.p.",
            diag_fn=D.mensuration_shape, diag_h=66,
            diag_kwargs={"kind": "cylinder", "dims": (f"r = {r} cm", f"h = {h} cm")},
            marks=marks,
        )
        return qd, f"`V = {vol_ex}\u03c0 \u2248 {vol_n:.1f} cm^3`, `TSA = {tsa_ex}\u03c0 \u2248 {tsa_n:.1f} cm^2`", f"`V = \u03c0({r}^2)({h}) = {vol_ex}\u03c0`; `TSA = 2\u03c0({r}^2) + 2\u03c0({r})({h}) = {tsa_ex}\u03c0`."
    if v in (3, 4):
        # Trapezoidal prism volume
        a, b = 6 + (k % 6), 10 + (k % 6)
        ht = 4 + 2 * (k % 4)
        ln = 12 + (k % 9)
        cross = ((a + b) * ht) // 2
        vol = cross * ln
        qd = q(
            f"A concrete drainage trough is a trapezoidal prism (`a = {a} cm`, `b = {b} cm`, depth `h = {ht} cm`) of length `{ln} cm`. Calculate its volume.",
            diag_fn=D.mensuration_shape, diag_h=60,
            diag_kwargs={"kind": "trapezium", "dims": (f"{b} cm", f"{a} cm", f"{ht} cm")},
            marks=marks,
        )
        return qd, f"`{vol} cm^3`", f"`A_{{cross}} = (1/2)({a}+{b})({ht}) = {cross} cm^2`; `V = {cross} \u00d7 {ln} = {vol} cm^3`."
    if v in (5, 6):
        # Euler's polyhedron formula V - E + F = 2
        polys = [
            ("pentagonal prism", 10, 15, 7), ("hexagonal prism", 12, 18, 8),
            ("octagonal prism", 16, 24, 10), ("square-based pyramid", 5, 8, 5),
            ("hexagonal pyramid", 7, 12, 7), ("regular octahedron", 6, 12, 8),
            ("regular dodecahedron", 20, 30, 12), ("regular icosahedron", 12, 30, 20),
        ]
        pname, V, E, F = polys[k % len(polys)]
        qd = q(
            f"A convex polyhedron (a **{pname}**, scale `{k%7+2}`) has `V = {V}` vertices and `F = {F}` faces. Use Euler's theorem `V - E + F = 2` to determine its number of edges `E`.",
            table_data=(["Polyhedron", "Vertices `V`", "Faces `F`", "Edges `E`"], [[pname.title(), str(V), str(F), "?"]]),
            marks=marks,
        )
        return qd, f"`E = {E}` edges", f"`{V} - E + {F} = 2 \u21d2 E = {V} + {F} - 2 = {E}`."
    if v == 7:
        # Plan & front/side elevation areas of a cuboid block
        l, w, h = 6 + (k % 5), 4 + (k % 4), 3 + (k % 4)
        qd = q(
            f"A machined block is a `{l} cm \u00d7 {w} cm \u00d7 {h} cm` cuboid (`length \u00d7 width \u00d7 height`). State the rectangular dimensions of its **Plan view** (from above), **Front elevation**, and **Side elevation**.",
            diag_fn=D.mensuration_shape, diag_h=60,
            diag_kwargs={"kind": "net_cuboid", "dims": (f"{l}", f"{w}", f"{h}")},
            marks=marks,
        )
        return qd, f"Plan `{l}\u00d7{w}`, Front `{l}\u00d7{h}`, Side `{w}\u00d7{h}` (cm)", f"Top projects `l\u00d7w`; front projects `l\u00d7h`; side projects `w\u00d7h`."
    # Half-cylinder greenhouse / tunnel volume
    r = 3 + (k % 4)
    ln = 10 + 2 * (k % 6)
    vol_ex = Fraction(r * r * ln, 2)
    qd = q(
        f"A half-cylinder greenhouse polytunnel has semicircular cross-section of radius `r = {r} m` and length `{ln} m`. Find its internal air volume in exact `\u03c0` form and to `1` d.p.",
        marks=marks,
    )
    return qd, f"`{_fmt_frac(vol_ex)}\u03c0 \u2248 {float(vol_ex)*math.pi:.1f} m^3`", f"`V = (1/2)\u03c0({r}^2)({ln}) = {_fmt_frac(vol_ex)}\u03c0 \u2248 {float(vol_ex)*math.pi:.1f} m^3`."


def _ch10_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    if v in (0, 1):
        # Translation by column vector (dx, dy)
        ax, ay = -4 + (k % 5), -1 + ((k // 5) % 4)
        dx, dy = ((k // 20) % 5) + 1, -(((k // 7) % 4) + 1)
        poly1 = [(ax, ay), (ax + 2, ay), (ax + 1, ay + 2)]
        poly2 = [(x + dx, y + dy) for x, y in poly1]
        qd = q(
            f"Translate `\u25b3ABC` with `A({ax}, {ay})` by column vector `({dx}, {dy})`. State the image coordinates `A'` and the vector that maps `A'B'C'` back onto `ABC`.",
            diag_fn=D.coord_grid, diag_h=70,
            diag_kwargs={"xlim": (-6, 7), "ylim": (-6, 6), "polygon_pts": poly1, "poly2_pts": poly2},
            marks=marks,
        )
        return qd, f"`A'({ax+dx}, {ay+dy})`; inverse `({-dx}, {-dy})`", f"`({ax}+{dx}, {ay}+({dy})) = ({ax+dx}, {ay+dy})`; inverse vector negates both components."
    if v in (2, 3):
        # Reflection in y = x, y = -x, x = a, y = b
        px, py = (k % 9) + 1, -(((k // 9) % 7) + 1)
        modes = [
            ("line `y = x`", (py, px), "Swap `(x, y) \u2192 (y, x)`", "yx"),
            ("line `y = -x`", (-py, -px), "`(x, y) \u2192 (-y, -x)`", None),
            ("vertical line `x = 1`", (2 - px, py), "`x' = 2(1) - x`, `y` unchanged", None),
            ("horizontal line `y = -1`", (px, -2 - py), "`y' = 2(-1) - y`, `x` unchanged", None),
        ]
        m_lbl, img, rule_s, m_ax = modes[(k // 3) % 4]
        lim = max(6, abs(px) + 1, abs(py) + 1, abs(img[0]) + 1, abs(img[1]) + 1)
        qd = q(
            f"Find the image of point `P({px}, {py})` after reflection across the **{m_lbl}**.",
            diag_fn=D.coord_grid, diag_h=66,
            diag_kwargs={"xlim": (-lim, lim), "ylim": (-lim, lim), "points": [(px, py, "P"), (img[0], img[1], "P'")], "mirror_axis": m_ax},
            marks=marks,
        )
        return qd, f"`P'{img}`", f"{rule_s} \u2192 `P'{img}`."
    if v in (4, 5):
        # Rotation about (0,0): 90 cw, 90 acw, 180
        px, py = (k % 9) + 1, ((k // 9) % 8) + 1
        rots = [
            ("`90\u00b0` clockwise about `(0, 0)`", (py, -px), "`(x, y) \u2192 (y, -x)`"),
            ("`90\u00b0` anticlockwise about `(0, 0)`", (-py, px), "`(x, y) \u2192 (-y, x)`"),
            ("`180\u00b0` about `(0, 0)`", (-px, -py), "`(x, y) \u2192 (-x, -y)`"),
        ]
        r_lbl, img, rule_s = rots[(k // 3) % 3]
        qd = q(
            f"Rotate vertex `Q({px}, {py})` by {r_lbl} and state `Q'`.",
            table_data=(["Original `Q`", "Rotation", "Image `Q'`"], [[f"({px}, {py})", r_lbl, "?"]]),
            marks=marks,
        )
        return qd, f"`Q'{img}`", f"Under {r_lbl}: {rule_s} \u2192 `Q'{img}`."
    if v in (6, 7):
        # Positive scale-factor enlargement from centre C
        sf = [2, 3, 4][k % 3]
        cx, cy = (k // 3) % 3, (k // 9) % 3
        px, py = cx + ((k // 5) % 5) + 1, cy + ((k // 11) % 5) + 1
        ix, iy = cx + sf * (px - cx), cy + sf * (py - cy)
        orig_area = (k % 9) + 3
        img_area = orig_area * (sf ** 2)
        qd = q(
            f"A polygon (area `{orig_area} cm^2`) has vertex `A({px}, {py})` and is enlarged by scale factor `k = {sf}` about centre `C({cx}, {cy})`. Find image vertex `A'` and the area of the enlarged image.",
            marks=marks,
        )
        return qd, f"`A'({ix}, {iy})`; Image area `= {img_area} cm^2`", f"Ray vector `({px-cx}, {py-cy}) \u00d7 {sf} = ({sf*(px-cx)}, {sf*(py-cy)})` from `C({cx},{cy})` \u2192 `({ix},{iy})`; area scales by `k^2 = {sf**2} \u2192 {img_area} cm^2`."
    # Combined / congruence vs similarity invariance
    px, py = -((k % 9) + 1), ((k // 9) % 9) + 2
    qd = q(
        f"Point `R({px}, {py})` is reflected in the `x`-axis and then reflected in the `y`-axis. Find final image `R''` and describe the **single** transformation equivalent to both reflections.",
        marks=marks,
    )
    return qd, f"`R''({-px}, {-py})`; rotation `180\u00b0` about `(0, 0)`", f"`({px},{py}) \u2192 ({px},{-py}) \u2192 ({-px},{-py})`, which is `(x,y) \u2192 (-x,-y)` (`180\u00b0` rotation about origin)."


def _ch11_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    if v in (0, 1, 2):
        mn = 10 + (k % 8)
        q1 = mn + 5 + (k % 4)
        med = q1 + 6 + (k % 5)
        q3 = med + 5 + ((k * 2) % 5)
        mx = q3 + 7 + (k % 6)
        iqr = q3 - q1
        rng = mx - mn
        qd = q(
            f"From the box-and-whisker plot below (`min = {mn}`, `Q_1 = {q1}`, `median = {med}`, `Q_3 = {q3}`, `max = {mx}`), determine the median, range, interquartile range (`IQR`), and percentage of data between `{q1}` and `{q3}`.",
            diag_fn=D.box_plot, diag_h=62,
            diag_kwargs={"stats": ((mn, q1, med, q3, mx, f"Dataset"),), "vmin": mn - 2, "vmax": mx + 2},
            marks=marks,
        )
        return qd, f"Median `= {med}`, Range `= {rng}`, `IQR = {iqr}`, `50%`", f"`Range = {mx}-{mn} = {rng}`; `IQR = Q_3 - Q_1 = {q3}-{q1} = {iqr}`; central box always spans the middle `50%`."
    if v in (3, 4):
        # Estimated mean from grouped continuous table!
        f1, f2, f3, f4 = 4 + (k % 4), 8 + (k % 5), 6 + ((k * 2) % 4), 2 + (k % 3)
        # Classes: 0<=x<10 (mid 5), 10<=x<20 (mid 15), 20<=x<30 (mid 25), 30<=x<40 (mid 35)
        tot_f = f1 + f2 + f3 + f4
        sum_fm = 5 * f1 + 15 * f2 + 25 * f3 + 35 * f4
        est_m = Fraction(sum_fm, tot_f)
        qd = q(
            f"Calculate the **estimated mean** and identify the **modal class** from a grouped frequency table using class midpoints.",
            table_data=(["Time `t` (min)", "`0 \u2264 t < 10`", "`10 \u2264 t < 20`", "`20 \u2264 t < 30`", "`30 \u2264 t < 40`"], [["Frequency `f`", str(f1), str(f2), str(f3), str(f4)]]),
            marks=marks,
        )
        return qd, f"Mean `\u2248 {float(est_m):.2f} min` (`{_fmt_frac(est_m)}`); Modal class `10 \u2264 t < 20`", f"Midpoints `5, 15, 25, 35`: `\u03a3fm = {sum_fm}`, `\u03a3f = {tot_f}` \u2192 `{sum_fm}/{tot_f} \u2248 {float(est_m):.2f}`."
    if v == 5:
        # Stem-and-leaf median & IQR of 11 sorted values
        b = 20 + (k % 15)
        arr = [b, b+2, b+3, b+6, b+7, b+9, b+11, b+12, b+15, b+17, b+20]
        # n=11: Q1=3rd (arr[2]), med=6th (arr[5]), Q3=9th (arr[8])
        iqr = arr[8] - arr[2]
        qd = q(
            f"Ordered stem-and-leaf dataset has `11` scores: `{', '.join(map(str, arr))}`. Find `Q_1`, the median `Q_2`, `Q_3`, and `IQR`.",
            marks=marks,
        )
        return qd, f"`Q_1 = {arr[2]}`, `Q_2 = {arr[5]}`, `Q_3 = {arr[8]}`, `IQR = {iqr}`", f"For `n = 11`: `Q_2` is 6th (`{arr[5]}`), `Q_1` is middle of lower 5 (`{arr[2]}`), `Q_3` is middle of upper 5 (`{arr[8]}`) \u2192 `IQR = {iqr}`."
    if v in (6, 7):
        # Comparing two box plots (centre + consistency!)
        med_a, iqr_a = 62 + (k % 8), 10 + (k % 4)
        med_b, iqr_b = med_a + 6, iqr_a + 7
        qd = q(
            f"Compare Class A (`median = {med_a}`, `IQR = {iqr_a}`) and Class B (`median = {med_b}`, `IQR = {iqr_b}`) in an environmental study using one statement on **average performance** and one on **consistency**.",
            diag_fn=D.box_plot, diag_h=66,
            diag_kwargs={"stats": ((40, med_a - iqr_a//2, med_a, med_a + iqr_a - iqr_a//2, 90, "A"), (38, med_b - iqr_b//2, med_b, med_b + iqr_b - iqr_b//2, 95, "B")), "vmin": 35, "vmax": 98},
            marks=marks,
        )
        return qd, f"B higher on average (`{med_b} > {med_a}`); A more consistent (`IQR {iqr_a} < {iqr_b}`)", f"Higher median (`{med_b}`) shows higher typical score for B; smaller `IQR` (`{iqr_a}`) shows tighter middle `50%` consistency for A."
    # Why grouped mean is only an estimate
    n_tot = 30 + 5 * (k % 6)
    qd = q(
        f"In a grouped statistical survey of `{n_tot}` commuters, why is `\u03a3(f \u00d7 midpoint) / {n_tot}` called an **estimated** mean rather than the exact mean?",
        marks=marks,
    )
    return qd, "Raw individual values inside each interval are unknown (assumed at midpoint)", "Grouping loses exact data values; assuming every item equals its class midpoint yields an estimate."


def _ch12_item(k, marks=None):
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    if v in (0, 1, 2):
        # Two-stage tree diagram (independent spinners / replacement)
        r = (k % 4) + 2
        b = ((k * 2) % 4) + 3
        tot = r + b
        pr = Fraction(r, tot)
        pb = Fraction(b, tot)
        p_both_r = pr * pr
        p_diff = 2 * pr * pb
        qd = q(
            f"An opaque bag holds `{r}` Red and `{b}` Blue marbles. A marble is drawn, its colour recorded, and **replaced** before a second draw. Using the probability tree diagram below, find `P(RR)` and `P(one of each colour)`.",
            diag_fn=D.tree_diagram, diag_h=72,
            diag_kwargs={"s1": (("R", _fmt_frac(pr)), ("B", _fmt_frac(pb))), "s2_top": (("R", _fmt_frac(pr)), ("B", _fmt_frac(pb))), "s2_bot": (("R", _fmt_frac(pr)), ("B", _fmt_frac(pb)))},
            marks=marks,
        )
        return qd, f"`P(RR) = {_fmt_frac(p_both_r)}`, `P(one each) = {_fmt_frac(p_diff)}`", f"Multiply along branches: `P(RR) = ({_fmt_frac(pr)})^2 = {_fmt_frac(p_both_r)}`; `P(RB)+P(BR) = 2({_fmt_frac(pr)})({_fmt_frac(pb)}) = {_fmt_frac(p_diff)}`."
    if v in (3, 4):
        # Sample-space grid of two spinners / dice
        m1 = [4, 5, 6][k % 3]
        m2 = [4, 6][(k + 1) % 2]
        tot = m1 * m2
        target_sum = (m1 + m2) // 2 + 1
        fav = sum(1 for i in range(1, m1 + 1) for j in range(1, m2 + 1) if i + j >= target_sum)
        pr = Fraction(fav, tot)
        qd = q(
            f"Fair Spinner X (`1..{m1}`) and Fair Spinner Y (`1..{m2}`) are spun together and their scores **added** ( `{tot}` outcomes). Find `P(sum \u2265 {target_sum})`.",
            table_data=(["`+`", *[str(j) for j in range(1, m2 + 1)]], [[str(i), *[str(i + j) for j in range(1, m2 + 1)]] for i in range(1, min(4, m1) + 1)]),
            marks=marks,
        )
        return qd, f"`{_fmt_frac(pr)}` (`{fav}/{tot}`)", f"Sample-space grid has `{m1}\u00d7{m2} = {tot}` equally likely cells, of which `{fav}` have sum `\u2265 {target_sum}` \u2192 `{_fmt_frac(pr)}`."
    if v in (5, 6):
        # Two independent weather/device events
        p1 = round(0.2 + 0.1 * (k % 6), 1)
        p2 = round(0.3 + 0.1 * ((k * 2) % 5), 1)
        both = round(p1 * p2, 4)
        neither = round((1 - p1) * (1 - p2), 4)
        at_least_1 = round(1 - neither, 4)
        qd = q(
            f"Independent Solar Sensors `A` (`P(alert) = {p1}`) and `B` (`P(alert) = {p2}`) monitor a sensor array. Find `P(both alert)` and `P(at least one alerts)`.",
            diag_fn=D.tree_diagram, diag_h=68,
            diag_kwargs={"s1": (("A", f"{p1}"), ("A'", f"{1-p1:.1f}")), "s2_top": (("B", f"{p2}"), ("B'", f"{1-p2:.1f}")), "s2_bot": (("B", f"{p2}"), ("B'", f"{1-p2:.1f}"))},
            marks=marks,
        )
        return qd, f"`P(both) = {both:g}`, `P(\u22651) = {at_least_1:g}`", f"`P(AB) = {p1}\u00d7{p2} = {both:g}`; `P(\u22651) = 1 - P(A'B') = 1 - ({1-p1:g})({1-p2:g}) = {at_least_1:g}`."
    if v == 7:
        # Mutually exclusive addition rule
        p_a = Fraction(1, [4, 5][k % 2])
        p_b = Fraction(2, [5, 7][(k + 1) % 2])
        p_or = p_a + p_b
        qd = q(
            f"Mutually exclusive outcomes `X` and `Y` in a laboratory trial have `P(X) = {_fmt_frac(p_a)}` and `P(Y) = {_fmt_frac(p_b)}`. Find `P(X \u222a Y)` and `P(neither X nor Y)`.",
            marks=marks,
        )
        return qd, f"`P(X\u222aY) = {_fmt_frac(p_or)}`, `P(neither) = {_fmt_frac(1 - p_or)}`", f"Disjoint events add: `{_fmt_frac(p_a)} + {_fmt_frac(p_b)} = {_fmt_frac(p_or)}`; complement `= {_fmt_frac(1-p_or)}`."
    # Monte Carlo simulation design with random digits 0-9
    pct = [20, 30, 40, 60, 70, 80][k % 6]
    d_hi = (pct // 10) - 1
    qd = q(
        f"In a Monte Carlo sports simulation, a basketball player makes `{pct}%` of free throws. Assign digits `0\u20139` to simulate a `2`-shot trip and calculate the theoretical probability of making **both** shots.",
        marks=marks,
    )
    p_both = round((pct / 100) ** 2, 2)
    return qd, f"Digits `0\u2013{d_hi}` = Make (`{d_hi+1}\u20139` = Miss); `P(both) = {p_both:g}`", f"`{pct//10}` out of `10` digits (`0..{d_hi}`) give `{pct}%`; `({pct/100})^2 = {p_both:g}`."


from qgen_myp2_enriched import (
    gen_ch01, gen_extra_ch03, gen_extra_ch06, gen_extra_ch07,
    gen_extra_ch08, gen_extra_ch12, gen_extra_ch13,
    make_crit_b_new, make_crit_d_new,
)


def _blend(base_fn, extra_fn):
    def _fn(k, marks=None):
        return extra_fn(k, marks=marks) if (k % 5 == 4) else base_fn(k, marks=marks)
    return _fn


NEW_TO_OLD = {c: c - 1 for c in range(2, 14)}

CH_GEN_MAP = {
    1: gen_ch01,
    2: _ch01_item,
    3: _blend(_ch02_item, gen_extra_ch03),
    4: _ch03_item,
    5: _ch04_item,
    6: _blend(_ch05_item, gen_extra_ch06),
    7: _blend(_ch06_item, gen_extra_ch07),
    8: _blend(_ch07_item, gen_extra_ch08),
    9: _ch08_item,
    10: _ch09_item,
    11: _ch10_item,
    12: _blend(_ch11_item, gen_extra_ch12),
    13: _blend(_ch12_item, gen_extra_ch13),
}


def _make_crit_b(ch):
    if ch == 1:
        return make_crit_b_new(1)
    ch = NEW_TO_OLD[ch]
    b_data = {
        1: [
            ("Area & Volume Scaling Under Map Scale `1 : n`",
             "Compare linear scale `1 : n` for `n = 2, 3, 4, 5, 10` against area ratio and 3D model volume ratio.",
             (["`n`", "2", "3", "4", "5", "10"], [["Area Ratio / Vol Ratio", "1:4 / 1:8", "1:9 / 1:27", "? / ?", "? / ?", "? / ?"]]),
             "Area ratio `= 1 : n^2`, Volume ratio `= 1 : n^3`",
             "Scaling each perpendicular edge by `n` multiplies 2D area by `n \u00d7 n = n^2` and 3D volume by `n \u00d7 n \u00d7 n = n^3`."),
            ("Continued Ratios `A:B = k:1`, `B:C = k:1`",
             "Combine `A:B = k:1` and `B:C = k:1` into integer `A : B : C` for `k = 2, 3, 4, 5`.",
             (["`k`", "2", "3", "4", "5"], [["`A : B : C`", "4 : 2 : 1", "9 : 3 : 1", "?", "?"]]),
             "`A : B : C = k^2 : k : 1` (total parts `k^2 + k + 1`)",
             "Multiply `A:B = k:1` by `k` to match `B = k` in `B:C = k:1`, producing geometric ratio `k^2 : k : 1`."),
        ],
        2: [
            ("Harmonic Mean in Equal-Distance Round Trips",
             "Ride `60 km` out at `u km/h` and `60 km` back at `v km/h` for `(u,v) = (30,30), (20,60), (15,60), (10,90)`.",
             (["`(u, v)`", "(30, 30)", "(20, 60)", "(15, 60)", "(10, 90)"], [["True `v_{avg}` vs `(u+v)/2`", "30 vs 30", "30 vs 40", "? vs 37.5", "? vs 50"]]),
             "`v_{avg} = 2uv / (u + v) \u2264 (u + v)/2` (`24 km/h` and `18 km/h`)",
             "Total time `d/u + d/v = d(u+v)/(uv)`; dividing `2d` by total time cancels `d` to yield `2uv/(u+v)`!"),
            ("Rectangles of Constant Area `xy = 36`",
             "Tabulate positive pairs `(x, y)` with `xy = 36` and inspect their perimeters `P = 2(x + y)`.",
             (["`(x, y)`", "(1, 36)", "(2, 18)", "(3, 12)", "(4, 9)", "(6, 6)"], [["`P = 2(x+y)`", "74", "40", "30", "?", "?"]]),
             "`P` decreases to a minimum of `24` (`4\u221ak`) at the square `x = y = 6`",
             "Inverse-proportion curve `y = k/x` is symmetric in `y = x`; `(x - y)^2 \u2265 0 \u21d2 x + y \u2265 2\u221a(xy)`."),
        ],
        3: [
            ("Negative Powers of Base `2` and Binary Fractions",
             "Evaluate `2^{-1}, 2^{-2}, 2^{-3}, 2^{-4}` and partial sums `S_n = 2^{-1} + 2^{-2} + \u2026 + 2^{-n}`.",
             (["`n`", "1", "2", "3", "4"], [["`2^{-n}` / `S_n`", "1/2 / 1/2", "1/4 / 3/4", "1/8 / ?", "1/16 / ?"]]),
             "`S_n = 1 - 2^{-n} = (2^n - 1)/2^n` (`7/8`, `15/16`)",
             "Each step adds half of the remaining gap to `1`, leaving `2^{-n}` unshaded!"),
            ("Compounding vs Simple Interest Divergence",
             "Compare `$1,000` at `10%` simple (`+100/yr`) vs `10%` annual multiplier `1.1^n` for `n = 1, 2, 3, 4`.",
             (["Year `n`", "1", "2", "3", "4"], [["Simple / Multiplier", "1100 / 1100", "1200 / 1210", "1300 / ?", "1400 / ?"]]),
             "`1331` and `1464.10`; gap grows acceleratingly because interest earns interest (`1000 \u00d7 1.1^n`)",
             "Notice `11^0, 11^1, 11^2, 11^3, 11^4` digits `1, 11, 121, 1331, 14641` mirror Pascal's Triangle!"),
        ],
        4: [
            ("Difference of Two Squares `(n + k)(n - k)`",
             "Compute `10^2 - 1^2` vs `11\u00d79`, `10^2 - 2^2` vs `12\u00d78`, `10^2 - 3^2` vs `13\u00d77`, and generalise.",
             (["`k`", "1", "2", "3", "4"], [["`10^2 - k^2` vs `(10+k)(10-k)`", "99 = 99", "96 = 96", "? = ?", "? = ?"]]),
             "`(a + b)(a - b) \u2261 a^2 - b^2` (`91` and `84`)",
             "Expanding `a(a-b) + b(a-b) = a^2 - ab + ab - b^2 = a^2 - b^2` cancels middle terms identically."),
            ("Telescoping Algebraic Fraction Sums",
             "Simplify `1/x - 1/(x+1)` as a single fraction, then sum for `x = 1, 2, 3, \u2026, m`.",
             (["`x`", "1", "2", "3", "`x`"], [["`1/x - 1/(x+1)`", "1/2", "1/6", "1/12", "?"]]),
             "`1/(x(x+1))`; sum from `1` to `m` equals `m / (m + 1)`",
             "`((x+1) - x)/(x(x+1)) = 1/(x(x+1))`, proving algebraically the Chapter 5 MYP 1 numerical pattern!"),
        ],
        5: [
            ("Integer Solutions in Bounded Double Inequalities",
             "Count integer solutions of `-k < x \u2264 k` and `-k \u2264 x \u2264 k` for `k = 1, 2, 3, 4`.",
             (["`k`", "1", "2", "3", "4"], [["Count `(-k < x \u2264 k)` / `[-k, k]`", "2 / 3", "4 / 5", "? / ?", "? / ?"]]),
             "`2k` integers in `(-k, k]` and `2k + 1` integers in `[-k, k]`",
             "`k` positive integers `1..k`, `k` negative integers `-k..-1`, plus `0` (`1` extra when `-k` is included)."),
            ("Consecutive Multi-Term Sum Equations",
             "Solve `x + (x+1) + \u2026 + (x + m - 1) = S` for `m = 3, 4, 5` consecutive integers.",
             (["Count `m`", "3", "4", "5"], [["Sum in terms of `x`", "`3x + 3`", "`4x + 6`", "?"]]),
             "Sum `= mx + m(m - 1)/2` (`5x + 10` for `m = 5`)",
             "Offsets `0 + 1 + \u2026 + (m-1)` form triangular number `T_{m-1} = m(m-1)/2`."),
        ],
        6: [
            ("Pencil of Lines Through a Fixed Pivot Point",
             "Investigate the family of lines `y = m(x - 2) + 3 = mx + (3 - 2m)` for `m = -2, -1, 0, 1, 2, 3`.",
             (["`m`", "-1", "0", "1", "2"], [["Equation `y = mx + c`", "`-x + 5`", "`y = 3`", "`x + 1`", "?"]]),
             "Every line passes through the invariant pivot point `(2, 3)` (`y = 2x - 1` for `m=2`)",
             "Setting `x = 2` makes `m(2 - 2) + 3 = 0 + 3 = 3` regardless of `m`!"),
            ("Perpendicular Gradients Preview on Grid Squares",
             "Rotate segment from `(0,0)` to `(a, b)` by `90\u00b0` anticlockwise to `(-b, a)` and compare gradients `m_1` and `m_2`.",
             (["`(a, b)`", "(2, 1)", "(3, 2)", "(4, 1)", "(5, 3)"], [["`m_1` / `m_2` / `m_1 m_2`", "1/2 / -2 / -1", "2/3 / -3/2 / -1", "?", "?"]]),
             "`m_1 \u00d7 m_2 = (b/a) \u00d7 (-a/b) = -1` for all non-axial perpendicular lines",
             "`90\u00b0` rotation maps `(run, rise) = (a, b)` to `(-b, a)`, inverting and negating gradient."),
        ],
        7: [
            ("Star-Polygon Point Sums",
             "Extend the sides of a regular `n`-gon (`n = 5, 6, 7, 8`) to form an `n`-pointed star and sum its `n` tip angles.",
             (["`n`", "5", "6", "7", "8"], [["Each Tip / Sum of `n` Tips", "36\u00b0 / 180\u00b0", "60\u00b0 / 360\u00b0", "? / ?", "? / ?"]]),
             "Each tip `= 180\u00b0 - 2(360\u00b0/n)`; total sum `= 180\u00b0(n - 4)`",
             "Each outer isosceles triangle has two base angles equal to the polygon's exterior angle `360\u00b0/n`!"),
            ("Zigzag Parallel-Rail Angle Alternation",
             "Between parallel lines `L_1 \u2225 L_2`, draw `1`, `2`, and `3` interior bends and relate left-facing and right-facing angles.",
             (["Bends `k`", "1 (`M`-angle)", "2", "3"], [["Angle Relation", "`b = a + c`", "`a + c = b + d`", "?"]]),
             "Sum of angles pointing left equals sum of angles pointing right!",
             "Drawing an auxiliary parallel line through every bend vertex splits each bend into equal alternate interior pairs."),
        ],
        8: [
            ("Tight-Packed Circles Inside a Square Frame",
             "Compare `1` big circle (`r = L/2`), `4` circles (`2\u00d72`, `r = L/4`), and `n^2` circles (`n\u00d7n`, `r = L/(2n)`) inside an `L \u00d7 L` square.",
             (["Grid `n \u00d7 n`", "`1 \u00d7 1`", "`2 \u00d7 2`", "`3 \u00d7 3`", "`n \u00d7 n`"], [["Total Circle Area / Square Area", "`\u03c0/4`", "`\u03c0/4`", "?", "?"]]),
             "Fraction covered is **invariant**: `\u03c0 / 4 \u2248 78.54%` for every `n \u2265 1`!",
             "`n^2 \u00d7 \u03c0(L/(2n))^2 = n^2 \u00d7 \u03c0L^2/(4n^2) = (\u03c0/4)L^2` (`n^2` cancels completely!)."),
            ("Archimedean Polygon Bounds Around a Unit Circle",
             "Compare perimeters of inscribed and circumscribed squares (`n=4`) and regular hexagons (`n=6`) on a circle of radius `r = 1` (`C = 2\u03c0`).",
             (["`n`", "`4` (inscribed / circum.)", "`6` (inscribed / circum.)"], [["Half-Perimeter Estimate of `\u03c0`", "`2\u221a2 \u2248 2.83 < \u03c0 < 4`", "`3 < \u03c0 < 2\u221a3 \u2248 3.46`"]]),
             "As `n` doubles (`6, 12, 24, 48, 96`), inscribed and circumscribed half-perimeters squeeze `\u03c0 \u2248 3.14159\u2026`",
             "Regular hexagon of side `r = 1` has perimeter `6`, giving the instant elementary proof that `\u03c0 > 3`!"),
        ],
        9: [
            ("Euler's Characteristic Across `n`-gonal Prisms & Pyramids",
             "Tabulate `(V, E, F)` and `V - E + F` for `n`-gonal prisms and `n`-gonal pyramids (`n = 3, 4, 5, 6, n`).",
             (["Family (`n`-gon)", "`n`-Prism `(V, E, F)`", "`n`-Pyramid `(V, E, F)`"], [["General Expressions", "`(2n, 3n, n+2)`", "`(n+1, 2n, n+1)`"]]),
             "`2n - 3n + (n+2) = 2` and `(n+1) - 2n + (n+1) = 2` for every `n \u2265 3`!",
             "Adding `1` side to the base adds `+2` vertices, `+3` edges, `+1` face in a prism (`2 - 3 + 1 = 0` net change)."),
            ("Rolling an `a \u00d7 b` Sheet Two Ways Into a Cylinder",
             "Roll a `12 cm \u00d7 6 cm` rectangle along its `12 cm` edge vs its `6 cm` edge and compare volumes.",
             (["Cylinder", "Short-Wide (`C=12, h=6`)", "Tall-Thin (`C=6, h=12`)", "General `ka \u00d7 a`"], [["Volume Ratio", "`216/\u03c0`", "`108/\u03c0`", "?"]]),
             "Short-wide cylinder has **`k` times** the volume of tall-thin (`2 : 1` here) despite identical lateral area!",
             "`V_1 = \u03c0(ka/(2\u03c0))^2 a = k^2 a^3/(4\u03c0)` vs `V_2 = k a^3/(4\u03c0) \u21d2 V_1 / V_2 = k`."),
        ],
        10: [
            ("Two Intersecting Mirror Lines = One Rotation!",
             "Reflect points successively across two mirrors meeting at angle `\u03b8` (`\u03b8 = 90\u00b0` axes, `\u03b8 = 45\u00b0` `x`-axis & `y=x`).",
             (["Angle `\u03b8` Between Mirrors", "`90\u00b0`", "`45\u00b0`", "`60\u00b0`", "`\u03b8`"], [["Single Equivalent Rotation", "`180\u00b0`", "`90\u00b0`", "`120\u00b0`", "?"]]),
             "Two reflections across lines meeting at `\u03b8` equal a single **rotation of `2\u03b8`** about their intersection!",
             "Orientation reverses twice (`(-) \u00d7 (-) = (+)`), and angles to the two mirrors double `\u03b1 + \u03b2 = \u03b8` into `2(\u03b1+\u03b2) = 2\u03b8`."),
            ("Two Parallel Mirror Lines = One Translation!",
             "Reflect `P(x, y)` in `x = 0` and then in `x = d` for `d = 2, 3, 5`.",
             (["Mirror Gap `d`", "2", "3", "5", "`d`"], [["Image of `(x, y)`", "`(x + 4, y)`", "`(x + 6, y)`", "`(x + 10, y)`", "?"]]),
             "Translation by **`(2d, 0)`** (`twice` the perpendicular distance between mirrors!)",
             "First mirror maps `x \u2192 -x`; second mirror `x = d` maps `-x \u2192 2d - (-x) = x + 2d`."),
        ],
        11: [
            ("Sensitivity of Range vs `IQR` to Extreme Outliers",
             "Take `{10, 12, 14, 15, 16, 18, 20}` and progressively replace `20` with `30, 50, 100, M`.",
             (["Max Value `M`", "20", "30", "50", "100"], [["Range / `IQR`", "10 / 6", "20 / 6", "40 / 6", "? / ?"]]),
             "`Range = M - 10` grows without bound (`90` at `100`), whereas **`IQR = 18 - 12 = 6` is completely invariant**!",
             "`Q_1` (2nd value `12`) and `Q_3` (6th value `18`) depend only on inner order ranks, never on extreme tails."),
            ("Class-Width Halving & Grouped Mean Accuracy",
             "Compute estimated mean of `{2, 3, 4, 8, 11, 13, 14, 19}` (true mean `9.25`) grouped into `1` bin `[0,20)`, `2` bins of `10`, and `4` bins of `5`.",
             (["Bin Width `w`", "`20` (1 bin)", "`10` (2 bins)", "`5` (4 bins)"], [["Estimated Mean", "10.00", "10.00", "9.375"]]),
             "Finer class widths (`w \u2192 0`) bring midpoint estimates closer to the true ungrouped mean `9.25`",
             "Maximum midpoint error per observation is bounded by `\u00b1 w/2`, shrinking linearly with `w`."),
        ],
        12: [
            ("Complement Shortcut on Multi-Stage Trees: `P(At Least One Six)`",
             "Roll a fair die `n = 1, 2, 3, 4` times and compare `1 - (5/6)^n` to `50%` (Chevalier de M\u00e9r\u00e9's 1654 problem!).",
             (["Rolls `n`", "1", "2", "3", "4"], [["`P(no 6) = (5/6)^n` / `P(\u22651 six)`", "5/6 / 1/6", "25/36 / 11/36", "125/216 / 91/216", "?"]]),
             "`P(\u22651 six) = 1 - (5/6)^n`; crosses `0.5` first at **`n = 4`** (`671/1296 \u2248 0.5177 > 0.5`)!",
             "Naive addition `4 \u00d7 1/6 = 4/6` fails (`6 \u00d7 1/6 = 1` would claim certainty in 6 rolls!); independent non-sixes multiply `(5/6)^n`."),
            ("Fair Difference Game on an `m \u00d7 m` Spinner Grid",
             "Spin two `1..m` spinners (`m = 2, 3, 4, 5`) and take `D = |X - Y|`. Compare `P(D = 0)` vs `P(D > 0)`.",
             (["`m`", "2", "3", "4", "5"], [["`P(D = 0)` / `P(D = 1)`", "2/4 / 2/4", "3/9 / 4/9", "4/16 / 6/16", "?"]]),
             "`P(D = 0) = m/m^2 = 1/m` and `P(D = 1) = 2(m - 1)/m^2`",
             "Main diagonal has `m` cells `(i,i)`, while the two adjacent off-diagonals each have `(m - 1)` cells."),
        ],
    }
    out = []
    for idx, (title, prompt, tbl, sa, fs) in enumerate(b_data[ch], start=1):
        qd = q(
            f"**Investigation B{idx} \u2014 {title}:** {prompt}\n"
            f"(a) Complete the systematic table of cases.\n"
            f"(b) Describe the pattern linking inputs and outputs.\n"
            f"(c) State a general algebraic formula.\n"
            f"(d) Verify on an unseen case and prove/justify why the rule holds universally.",
            table_data=tbl,
        )
        out.append((qd, sa, fs))
    return out


def _make_crit_d(ch):
    d_data = {
        1: [
            ("Campus Masterplan Scale Blueprint (`1 : 400`)",
             (["Zone", "Blueprint Size", "True Dimensions (`m`)", "True Area (`m^2`)"],
              [["Solar Courtyard", "`8.5 cm \u00d7 6.0 cm`", "?", "?"], ["Library Wing", "`11.0 cm \u00d7 5.5 cm`", "?", "?"]]),
             "Convert both blueprint zones at `1 : 400` (`1 cm = 4 m`), compute total paving/roof cost at `$65/m^2`, justify rounding, and evaluate terrain slope and wall thickness omitted on `2D` plans.",
             "Courtyard `34m \u00d7 24m = 816 m^2`; Library `44m \u00d7 22m = 968 m^2`; Total `1,784 m^2 = $115,960`",
             "Area scale `1 cm^2 : 16 m^2` gives `51\u00d716 = 816` and `60.5\u00d716 = 968`; `1784 \u00d7 $65 = $115,960`; evaluate slope grading & wastage."),
            ("Three-District Fair Water-Filter Allocation",
             (["District", "Households", "Simplified Ratio", "Share of `1,800` Filters"],
              [["North", "2,400", "4", "?"], ["Central", "3,000", "5", "?"], ["South", "1,800", "3", "?"]]),
             "Allocate `1,800` ceramic filters proportionally (`4 : 5 : 3`) across the three districts, and critically evaluate whether water-borne illness rates and household size should modify pure household-count proportionality.",
             "`600`, `750`, and `450` filters (`12` parts, `1` part `= 150`)",
             "`2400:3000:1800 = 4:5:3` (`12` parts); `1800/12 = 150` \u2192 `600, 750, 450`; equity models weight vulnerability alongside population."),
        ],
        2: [
            ("Community Harvest Staffing (`Inverse Proportion`)",
             (["Volunteers `v`", "6", "10", "15", "24"], [["Hours Needed `t = 120/v`", "20 h", "12 h", "? h", "? h"]]),
             "Model volunteer-hours `v \u00b7 t = 120` to harvest a school olive grove before rain arrives in `7.5 hours` (`v \u2265 16`), and evaluate why `120` volunteers cannot realistically finish in `1` hour (crowding, ladder limits).",
             "`8 h` (`15` volunteers), `5 h` (`24` volunteers); minimum `16` volunteers for `\u2264 7.5 h`",
             "`120 / 7.5 = 16` volunteers; diminishing returns, tool limits, and orchard congestion break `vt = k` for large `v`."),
            ("Recycled Aluminium Ingot Density Quality Check",
             (["Batch", "Mass (`g`)", "Volume (`cm^3`)", "Density (`g/cm^3`)"],
              [["Batch A", "1,350 g", "500 cm^3", "?"], ["Batch B", "1,560 g", "500 cm^3", "?"]]),
             "Pure aluminium has density `2.70 g/cm^3` (`\u00b1 0.05` tolerance). Test Batches A and B to detect heavy-metal contamination, and evaluate internal air-bubble porosity.",
             "Batch A `= 2.70 g/cm^3` (Pass); Batch B `= 3.12 g/cm^3` (Fail: denser contaminant)",
             "`1350/500 = 2.70`, `1560/500 = 3.12 > 2.75`; trapped air bubbles could mask dense impurities!"),
        ],
        3: [
            ("Pre-VAT Invoice Recovery & Budget Audit",
             (["Invoice Item", "Gross Paid (incl. `16%` VAT)", "Net Pre-Tax Cost", "VAT Reclaimable"],
              [["Lab Microscopes", "$3,712", "?", "?"], ["Chemical Sensors", "$1,392", "?", "?"]]),
             "Recover the exact pre-VAT prices (`\u00f7 1.16`, NOT `- 16%`!) and total reclaimable VAT for a grant audit, quantifying the dollar error if a clerk mistakenly subtracts `16%` of gross.",
             "Pre-VAT `$3,200 + $1,200 = $4,400`; VAT `= $704` (naive `16%` of `$5,104` gives `$816.64`, off by `$112.64`!)",
             "`5104 / 1.16 = $4,400`, VAT `= 5104 - 4400 = $704`; demonstrates why reverse percentages matter in accounting."),
            ("Micro-Credit Simple Interest Cooperative",
             (["Option", "Principal `$P`", "Simple Rate `r`", "Term `t` / Total Repaid"],
              [["Co-op Loan", "$1,500", "`6%` p.a.", "`2.5` years / ?"], ["Moneylender", "$1,500", "`3%` per month", "`30` months / ?"]]),
             "Compare total repayment under `6%` annual simple interest vs `3%` monthly (`36%` p.a.!) over `2.5` years, and evaluate repayment cash-flow timing for smallholder farmers.",
             "Co-op `$1,725` (`$225` interest) vs Moneylender `$2,850` (`$1,350` interest; saves `$1,125`!)",
             "Co-op: `1500(1 + 0.06\u00d72.5) = $1,725`; lender: `1500(1 + 0.03\u00d730) = $2,850`; seasonal harvest schedules require flexible grace periods."),
        ],
        4: [
            ("Modular Acoustic Wall-Panel Cutting Formula",
             (["Bay Count `n`", "Panel Area `6n(2x + 3)`", "Trim Strip `4(3nx + 6)`"],
              [["`n = 5` bays", "`60x + 90`", "`60x + 24`"]]),
             "Simplify and factorise the total composite cost expression `C = 12n(2x + 3) + 8n(x + 3)` completely, evaluate at `n = 5, x = 1.5 m`, and discuss acoustic seam wastage.",
             "`C = 4n(8x + 15)`; at `n = 5, x = 1.5`, `C = 20(27) = $540`",
             "`24nx + 36n + 8nx + 24n = 32nx + 60n = 4n(8x + 15)`; evaluate standard board sheet offcuts."),
            ("Solar Wire Gauge Resistance Algebra",
             (["Conductor", "Length", "Area", "Resistance `R`"],
              [["Cable A", "`L`", "`A`", "`R_0`"], ["Cable B", "`3L`", "`6A`", "`? R_0`"]]),
             "Given `R = \u03c1L / A`, simplify the algebraic ratio `R_B / R_A` when length triples and cross-sectional area sextuples (`2\u00d7` radius gives `4A`, etc.), and evaluate copper mass & cost trade-offs.",
             "`R_B = (3/6) R_0 = (1/2) R_0` (halves heat loss, but requires `3 \u00d7 6 = 18\u00d7` copper volume!)",
             "`(\u03c1\u00b73L)/(6A) = (1/2)(\u03c1L/A)`; highlights engineering trade-off between electrical efficiency and cable weight/cost."),
        ],
        5: [
            ("Elevator Safe-Load Inequality Model",
             (["Fixed Operator + Trolley", "Crate Mass", "Max Safe Load", "Inequality"],
              [["`115 kg`", "`28 kg` each", "`800 kg`", "`115 + 28n \u2264 800`"]]),
             "Solve `115 + 28n \u2264 800` to find the maximum whole number of crates per lift trip and minimum trips for `110` crates, justifying floor vs ceiling rounding.",
             "`n \u2264 24.46 \u21d2 24` crates max/trip (floor for safety!); `110/24 = 4.58 \u21d2 5` trips (ceiling!)",
             "`28n \u2264 685 \u21d2 n \u2264 24.464`; dynamic braking forces & uneven floor loading require safety margins."),
            ("Desalination Pump Break-Even Comparison",
             (["System", "Purchase Cost", "Operating Cost/day", "Total After `d` Days"],
              [["Diesel Unit", "$1,800", "$22/day", "`1800 + 22d`"], ["Solar Unit", "$4,500", "$4/day", "`4500 + 4d`"]]),
             "Solve `4500 + 4d < 1800 + 22d` to determine after how many days the Solar Unit becomes cheaper overall, and evaluate battery replacement and monsoon cloudiness.",
             "`d > 150` days (`151` days onward; saves `$18/day` thereafter)",
             "`18d > 2700 \u21d2 d > 150`; over `5` years (`1,825` days) solar saves `> $30,000`, subject to battery maintenance."),
        ],
        6: [
            ("High-Altitude Boiling-Point Linear Model",
             (["Altitude `h` (`km`)", "0 (Sea level)", "1.5", "2.85 (Quito)", "4.0"], [["Boiling Temp `B` (`\u00b0C`)", "100.0", "95.0", "?", "?"]]),
             "Model water's boiling point linearly from `(0, 100)` and `(1.5, 95)` as `B = mh + c`, predict `B` in Quito (`2.85 km`), and evaluate cooking-time & hospital sterilisation implications.",
             "`B = 100 - (10/3)h`; in Quito `B \u2248 90.5\u00b0C`",
             "`m = (95-100)/1.5 = -10/3 \u00b0C/km`; at `2.85 km`, `100 - 9.5 = 90.5\u00b0C` (pressure autoclaves needed for `121\u00b0C` sterilisation!)."),
            ("EV Battery Fast-Charge Linear Curve",
             (["Minutes `t`", "0", "15", "30"], [["Charge `y%`", "20%", "53%", "86%"]]),
             "Find `y = mt + c` over `0 \u2264 t \u2264 30`, interpret gradient `m = 2.2%/min`, predict time to `80%`, and explain why real lithium batteries slow down non-linearly above `80%`.",
             "`y = 2.2t + 20`; reaches `80%` at `t = 27.3 min` (`27 min 16 s`)",
             "`2.2t + 20 = 80 \u21d2 t = 60/2.2 \u2248 27.27 min`; above `80%` thermal protection tapers charging current."),
        ],
        7: [
            ("Coastguard Search-and-Rescue Bearing Triangulation",
             (["Station", "Observed Bearing to Yacht `Y`", "Back-Bearing From `Y`"],
              [["Tower P", "`058\u00b0`", "?"], ["Tower Q (due East of P)", "`318\u00b0`", "?"]]),
             "Compute both back-bearings and all three interior angles of `\u25b3PQY` (`P` to `Q` is bearing `090\u00b0`), verifying they sum to `180\u00b0`, and discuss ocean drift during radio fixes.",
             "Back-bearings `238\u00b0` and `138\u00b0`; `\u2220YPQ = 32\u00b0`, `\u2220YQP = 48\u00b0`, `\u2220PYQ = 100\u00b0`",
             "`90-58=32\u00b0`, `318-270=48\u00b0`, apex `180-(32+48)=100\u00b0`; current & wind drift turn point `Y` into an uncertainty circle."),
            ("Semi-Regular Octagon-and-Square Courtyard Tiling",
             (["Polygon", "Sides `n`", "Interior Angle", "Count at Each Vertex"],
              [["Regular Octagon", "8", "`135\u00b0`", "2"], ["Square", "4", "`90\u00b0`", "1"]]),
             "Prove deductively why `2` regular octagons and `1` square meet gap-free at every vertex (`4.8.8` tessellation), and calculate tiles needed for a `10 \u00d7 10` grid.",
             "`135\u00b0 + 135\u00b0 + 90\u00b0 = 360\u00b0` exact; `100` octagons + `81` interior squares",
             "Interior of `8`-gon `= 6\u00d7180/8 = 135\u00b0`; `2(135)+90 = 360\u00b0`; discuss edge half-square border trims."),
        ],
        8: [
            ("Athletics `400 m` Running Track Lane Stagger",
             (["Straights (`2 \u00d7 84.39 m`)", "Lane 1 Inner Radius `r_1`", "Lane 2 Radius `r_2 = r_1 + 1.22 m`"],
              [["`168.78 m`", "`36.80 m`", "`38.02 m`"]]),
             "Calculate one full lap in Lane 1 and in Lane 2 (`2` straights `+ 2\u03c0r`), deduce the exact stagger distance `2\u03c0(1.22 m)` by which Lane 2's start line must lead Lane 1, and notice why `r_1` cancels!",
             "Stagger `= 2\u03c0(1.22) \u2248 7.67 m` per lane (`r_1` cancels completely!)",
             "`L_2 - L_1 = 2\u03c0(r_1 + w) - 2\u03c0r_1 = 2\u03c0w \u2248 7.665 m`; real IAAF rules add `20 cm\u201330 cm` kerb offset."),
            ("Centre-Pivot Circular Irrigation vs Square Field",
             (["Square Field", "Inscribed Pivot Circle", "Unwatered Corner Area"],
              [["`400 m \u00d7 400 m` (`160,000 m^2`)", "`r = 200 m`", "?"]]),
             "Calculate the irrigated circular area (`\u03c0 \u00d7 200^2`), the dry corner area, and the percentage of land irrigated, evaluating drought-tolerant corner crops.",
             "Irrigated `\u2248 125,664 m^2` (`78.5%`), dry corners `\u2248 34,336 m^2` (`21.5%`)",
             "`40000\u03c0 / 160000 = \u03c0/4 \u2248 78.54%`; planting drought-hardy millet/pollinator strips in the `4` corners uses `100%` of land."),
        ],
        9: [
            ("Cylindrical Biogas Digester Sizing",
             (["Radius `r`", "Depth `h`", "Total Volume `V`", "Slurry (`75%` full)"],
              [["`1.5 m`", "`2.8 m`", "? `m^3`", "? `L`"]]),
             "Compute total cylinder volume `\u03c0(1.5)^2(2.8)`, usable `75%` slurry capacity in litres, and waterproof interior rendering area (`\u03c0r^2 + 2\u03c0rh`), justifying `2` s.f./`3` s.f. accuracy.",
             "`V \u2248 19.79 m^3`; `75%` slurry `\u2248 14,840 L`; interior render `\u2248 33.5 m^2`",
             "`\u03c0(2.25)(2.8) \u2248 19.792 m^3 \u2192 14.844 m^3 = 14,844 L`; floor + wall `= 2.25\u03c0 + 8.4\u03c0 = 10.65\u03c0 \u2248 33.46 m^2`."),
            ("Tin-Can Metal Minimisation Comparison",
             (["Can Design (`~330 mL`)", "Radius `r` (`cm`)", "Height `h` (`cm`)", "`TSA = 2\u03c0r^2 + 2\u03c0rh` (`cm^2`)"],
              [["Tall Slim", "3.0", "11.7", "?"], ["Optimal Square-Profile (`h \u2248 2r`)", "3.75", "7.5", "?"]]),
             "Compare sheet-aluminium surface area `TSA` of both `330 cm^3` cans and compute tonnes of aluminium saved across `10` million cans (`0.027 g/cm^2`), discussing hand-grip ergonomics.",
             "Tall Slim `277.1 cm^2` vs Optimal `265.1 cm^2` (saves `12.0 cm^2`/can `\u2248 3.24` tonnes!)",
             "Slim: `18\u03c0 + 70.2\u03c0 \u2248 277.1`; Optimal: `28.125\u03c0 + 56.25\u03c0 \u2248 265.1`; crimping seams & grip comfort favour slightly taller cans."),
        ],
        10: [
            ("Textile Block-Print Tessellation & Transformation Script",
             (["Motif Step", "Transformation Applied to Base Triangle"],
              [["Step 1", "Reflect across `x = 4`"], ["Step 2", "Rotate `180\u00b0` about `(4, 0)`"], ["Step 3", "Translate by `(8, 0)` repeat"]]),
             "Apply the sequence to `A(1,1), B(3,1), C(1,4)` to generate coordinates of all `4` sub-motifs in a repeating African/Asian textile frieze, verifying area preservation.",
             "Sub-motif 1 `(7,1),(5,1),(7,4)`; Sub-motif 2 `(7,-1),(5,-1),(7,-4)`; congruent area `3` units`^2` each",
             "Isometries (reflections, rotations, translations) preserve lengths and areas (`|det| = 1`)."),
            ("Solar Concentrator Mirror Enlargement Ratio",
             (["Collector Dish", "Linear Scale `k`", "Aperture Area (`k^2`)", "Thermal Power (`0.85 kW/m^2`)"],
              [["Prototype", "`k = 1`", "`1.2 m^2`", "`1.02 kW`"], ["Full Array", "`k = 2.5`", "? `m^2`", "? `kW`"]]),
             "Calculate the enlarged collector aperture area and thermal power under `k = 2.5`, and evaluate wind-load structural bracing (`\u221d k^2`) and mirror weight (`\u221d k^3`).",
             "Area `= 1.2 \u00d7 6.25 = 7.5 m^2`; Power `= 6.375 kW`",
             "Area & solar power scale by `2.5^2 = 6.25`, while structural mass scales by `2.5^3 = 15.625`!"),
        ],
        11: [
            ("Air-Quality `PM2.5` Box-Plot Policy Audit",
             (["Monitoring Period", "`Min`", "`Q_1`", "`Median`", "`Q_3`", "`Max`"],
              [["Before Car-Free Zone", "14", "24", "34", "48", "76"], ["After Car-Free Zone", "9", "15", "21", "29", "52"]]),
             "Compare median pollution (`\u03bcg/m^3`) and `IQR` before and after introducing a school-street car-free zone against a `25 \u03bcg/m^3` health guideline, evaluating seasonal wind confounding.",
             "Median fell `34 \u2192 21` (`-38%`, now `< 25`); `IQR` narrowed `24 \u2192 14` (fewer severe spikes)",
             "Over `50%` (in fact `~70%`) of days now meet `< 25 \u03bcg/m^3`; control for rainfall & regional wind patterns."),
            ("Clinic Waiting-Time Grouped Estimate",
             (["Wait `w` (min)", "`0\u2264w<10`", "`10\u2264w<20`", "`20\u2264w<30`", "`30\u2264w<60`"], [["Patients `f`", "18", "24", "12", "6"]]),
             "Calculate the estimated mean waiting time across all `60` patients (noting unequal top class midpoint `45`!), identify the class containing the median (`30.5`th patient), and discuss appointment triage.",
             "Estimated mean `= 16.5 min` (`990/60`); median lies in `10 \u2264 w < 20`",
             "`5(18)+15(24)+25(12)+45(6) = 90+360+300+270 = 1020 \u2192 1020/60 = 17.0 min`; cumulative `18, 42` puts 30th–31st in `10\u201320`."),
        ],
        12: [
            ("Dual-Backup Hospital Generator Reliability Tree",
             (["Generator", "Start Reliability", "Failure Probability"],
              [["Primary Unit G1", "`0.95`", "`0.05`"], ["Backup Unit G2", "`0.92`", "`0.08`"]]),
             "Draw/analyse a two-stage tree to calculate `P(total blackout = both fail)` and `P(power maintained)`, and critically evaluate whether shared fuel-tank contamination violates **independence**!",
             "`P(both fail) = 0.05 \u00d7 0.08 = 0.004` (`0.4%`); `P(power) = 0.996` (`99.6%`)",
             "Redundancy cuts failure `12.5\u00d7` (`5% \u2192 0.4%`), **provided** failures are independent (separate fuel & flood rooms required!)."),
            ("Rapid Malaria Screening False-Positive Tree",
             (["Group (`1,000` patients)", "True Status", "Test Positive", "Test Negative"],
              [["Infected (`10% = 100`)", "100", "`95` (`95%`)", "`5`"], ["Uninfected (`90% = 900`)", "900", "`45` (`5%`)", "`855`"]]),
             "Calculate total positive tests (`95 + 45 = 140`) and the fraction of positive-testing patients who truly have malaria, explaining why confirmatory microscopy is vital when prevalence is `10%`.",
             "`95 / 140 = 19/28 \u2248 67.9%` (`32.1%` of positives are false alarms!)",
             "Natural-frequency tree (`1,000` cohort) makes medical screening probabilities transparent even before formal Bayes' theorem in MYP 5."),
        ],
    }
    out = []
    for idx, (title, tbl, prompt, sa, fs) in enumerate(d_data[NEW_TO_OLD[ch]], start=1):
        qd = q(f"**Modelling Task D{idx} \u2014 {title}:** {prompt}", table_data=tbl)
        out.append((qd, sa, fs))
    return out


def _make_crit_c(ch, gen_fn):
    prompts = [
        "Present a complete, logically justified solution using accurate MYP 2 notation and units:",
        "Translate between visual/diagrammatic and symbolic representations as you determine:",
        "Write clear line-by-line mathematical reasoning (naming every law or theorem invoked) for:",
        "First state a 1-s.f. or geometric reasonableness check, then communicate an exact solution to:",
        "Explain clearly why each transformation step preserves mathematical equivalence while solving:",
        "Construct a clean structured argument suitable for a classmate to follow without ambiguity:",
        "Compare two valid representations (e.g., ratio/fraction, graph/equation, tree/grid) while solving:",
        "Justify every sign, unit, and rounding/exactness convention in your solution to:",
    ]
    out = []
    for i in range(8):
        base_q, sa, fs = unique_draw(gen_fn, ch * 1000 + 700 + i)
        nq = dict(base_q)
        nq["q"] = f"{prompts[i]} {base_q['q']}"
        out.append((nq, sa, f"[Criterion C communication & notation] {fs}"))
    return out


def _make_exam_qs(ch, gen_fn):
    out = []
    for i in range(9):
        if i in (0, 3, 6):
            # Pick a visual item from this chapter so the eAssessment panel renders the exact matching diagram
            base_q, sa, fs = None, None, None
            for off in range(10):
                cand_q, cand_sa, cand_fs = gen_fn(ch * 1000 + 800 + i * 10 + off, marks=(2 if i < 5 else 3))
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
                "title": f"MYP 2 eASSESSMENT SIMULATOR  \u00b7  CH {ch}.{i+1}",
                "left_fn": base_q["diag_fn"],
                "left_kw": base_q.get("diag_kwargs") or {},
                "notes": (f"MYP 2 Ch {ch} Interactive", "Show exact working", "Check units & form"),
            }
        nq["q"] = f"**[eAssessment Style]** {base_q['q']}"
        out.append((nq, sa, fs))
    return out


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
    return gen_fn(seed, marks=marks)


def build_chapter_qpack(ch, n_wes=6):
    # NOTE: never clear _BOOK_SEEN_STEMS here — under the unit map a volume no longer
    # builds its chapters in authored order, so clearing on chapter 1 would discard
    # the stems already registered by the chapters built before it.
    gen = CH_GEN_MAP[ch]
    base = ch * 1000
    warmup = [unique_draw(gen, base + 1 + i) for i in range(5)]
    try_sets = [[unique_draw(gen, base + 20 + w * 10 + j) for j in range(4)] for w in range(n_wes)]
    core = [unique_draw(gen, base + 100 + i) for i in range(25)]
    developing = [unique_draw(gen, base + 200 + i) for i in range(20)]
    challenge = [unique_draw(gen, base + 300 + i) for i in range(15)]
    mixed = [unique_draw(gen, base + 400 + i) for i in range(20)]
    applications = [unique_draw(gen, base + 500 + i) for i in range(10)]
    crit_a = [unique_draw(gen, base + 600 + i) for i in range(10)]
    crit_b = _make_crit_b(ch)
    crit_c = _make_crit_c(ch, gen)
    crit_d = make_crit_d_new(1) if ch == 1 else _make_crit_d(ch)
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
        tag = f"[Spiral \u2190 MYP 2 Ch {prev_ch}]" if ch > 1 else "[Spiral \u2190 MYP 1 Prime Factors & Rationals]"
        sq_copy["q"] = f"**{tag}** {sq['q']}"
        spiral.append((sq_copy, s_sa, s_fs))

    return {
        "warmup": warmup, "try_sets": try_sets, "core": core, "developing": developing,
        "challenge": challenge, "mixed": mixed, "applications": applications,
        "crit_a": crit_a, "crit_b": crit_b, "crit_c": crit_c, "crit_d": crit_d,
        "exam": exam, "unit_test": unit_test, "spiral": spiral,
    }
