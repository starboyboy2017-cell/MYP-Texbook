"""Computationally Verified Visual & Analytical Question + Worked-Solution Engine for MYP Mathematics 1 (Chapters 1-12)."""
from fractions import Fraction
import math
import diagrams as D
from helpers import q

CITIES = [
    "Porto-Novo", "Nairobi", "Quito", "Osaka", "Geneva", "Singapore", "Accra", "Lima",
    "Montreal", "Auckland", "Helsinki", "Cairo", "Kigali", "Lisbon", "Bogota", "Seoul",
    "Dakar", "Jakarta", "Prague", "Dublin", "Amman", "Tunis", "Santiago", "Hanoi",
    "Tallinn", "Bergen", "Lyon", "Perth", "Zurich", "Valletta", "Ottawa", "kampala".capitalize(),
    "Lusaka", "Muscat", "Reykjavik", "Suva", "Gaborone",
]
NAMES = [
    "Amina", "Kofi", "Mateo", "Yuki", "Lina", "Tariq", "Zuri", "Noah",
    "Mei", "Lucas", "Priya", "Idris", "Elena", "Samir", "Chloe", "Kwame",
    "Sofia", "Malik", "Hana", "Diego", "Nadia", "Ethan", "Fatima", "Leo",
    "Asha", "omar".capitalize(), "Clara", "Rohan", "Sora", "Tendai", "Eva", "Kenji",
    "Zainab", "hugo".capitalize(), "Ananya", "Darius", "Leila", "felix".capitalize(), "Mina", "jaime".capitalize(), "Noor",
]


def _prime_factors_dict(n):
    d = {}
    x = n
    p = 2
    while p * p <= x:
        while x % p == 0:
            d[p] = d.get(p, 0) + 1
            x //= p
        p += 1
    if x > 1:
        d[x] = d.get(x, 0) + 1
    return d


def _fmt_pf(n):
    pf = _prime_factors_dict(n)
    parts = [f"{p}^{e}" if e > 1 else f"{p}" for p, e in sorted(pf.items())]
    return " \u00d7 ".join(parts)


def _fmt_frac(fr):
    fr = Fraction(fr)
    if fr.denominator == 1:
        return str(fr.numerator)
    return f"{fr.numerator}/{fr.denominator}"


# =====================================================================
# CHAPTER-SPECIFIC ITEM GENERATORS (k is a unique integer seed >= 1)
# Returns (q_dict, short_answer_str, full_worked_solution_str)
# =====================================================================

def _ch01_item(k, marks=None):
    variant = k % 10
    k = (k // 10) * 131 + variant * 17 + 7
    city = CITIES[k % len(CITIES)]
    name = NAMES[(k * 3) % len(NAMES)]
    if variant == 0:
        d3 = (k % 7) + 2
        d2 = (k * 3) % 8
        d1 = ((k * 5) % 8) + 1
        d0 = (k * 7) % 9
        val = d3 * 1000 + d2 * 100 + d1 * 10 + d0
        exp_str = f"{d3}\u00d710^3 + {d2}\u00d710^2 + {d1}\u00d710^1 + {d0}\u00d710^0"
        qd = q(
            f"Read the base-10 positional place-value chart recorded by {name} at the {city} census desk and write the number both in standard numerals and in expanded power-of-ten form.",
            diag_fn=D.place_value_chart, diag_h=64,
            diag_kwargs={"digits": (d3, d2, d1, d0), "title": "POSITIONAL PLACE-VALUE REGISTER"},
            marks=marks,
        )
        return qd, f"`{val:,}` = `{exp_str}`", f"Read thousands `{d3}`, hundreds `{d2}`, tens `{d1}`, ones `{d0}` \u2192 `{val:,}` (`{exp_str}`)."
    if variant == 1:
        whole = 12 + (k * 7) % 85
        used = {int(c) for c in str(whole)}
        avail = [d for d in range(1, 10) if d not in used]
        t1 = avail[k % len(avail)]
        avail2 = [d for d in avail if d != t1]
        t2 = avail2[(k * 3) % len(avail2)]
        avail3 = [d for d in avail2 if d != t2]
        t3 = avail3[(k * 7) % len(avail3)]
        s_num = f"{whole}.{t1}{t2}{t3}"
        val = round(float(s_num), 2)
        ans = f"{val:.2f}"
        qd = q(
            f"A laboratory balance in {city} displays `{s_num} g`. Round this mass to `2` decimal places and state the place value of the digit `{t2}`.",
            diag_fn=D.bounds_interval, diag_h=56,
            diag_kwargs={"center": ans, "lo": f"{val - 0.005:.3f}", "hi": f"{val + 0.005:.3f}", "unit": "g"},
            marks=marks,
        )
        return qd, f"`{ans} g`; hundredths (`{t2}/100`)", f"Digit `{t2}` is in the hundredths column (`{t2}/100`). Since the thousandths digit is `{t3}`, `{s_num}` rounds to `{ans} g` (2 d.p.)."
    if variant == 2:
        a = 180 + (k * 13) % 620
        b = 25 + (k * 7) % 64
        exact = a * b
        ra = round(a, -2) if a >= 150 else round(a, -1)
        rb = round(b, -1)
        est = ra * rb
        qd = q(
            f"{name} orders `{b}` solar study lamps at `${a}` each for {city} Community School. Round each number to `1` significant figure to estimate the bill, then compute the exact cost.",
            marks=marks,
        )
        return qd, f"Estimate `${est:,}`; Exact `${exact:,}`", f"1 s.f. rounding gives `{ra} \u00d7 {rb} = ${est:,}` [M1]; exact product `{a} \u00d7 {b} = ${exact:,}` [A1]."
    if variant == 3:
        km_val = round(1.25 + 0.35 * (k % 23) + 0.04 * ((k // 5) % 9), 2)
        m_val = int(round(km_val * 1000))
        cm_val = m_val * 100
        qd = q(
            f"Convert a cycling trail segment of `{km_val} km` near {city} into metres (`m`) and into centimetres (`cm`).",
            table_data=(["Unit", "Conversion Factor", "Trail Segment Value"], [["Kilometres", "\u00d7 1", f"{km_val} km"], ["Metres", "\u00d7 1,000", "? m"], ["Centimetres", "\u00d7 100,000", "? cm"]]),
            marks=marks,
        )
        return qd, f"`{m_val:,} m` = `{cm_val:,} cm`", f"Multiply by `1,000`: `{km_val} \u00d7 1,000 = {m_val:,} m`; multiply by `100` again: `{cm_val:,} cm`."
    if variant == 4:
        dep_h = 6 + (k % 12)
        dep_m = 5 * ((k * 3) % 11)
        dur_h = 1 + (k % 4)
        dur_m = 15 + 5 * ((k * 7) % 8)
        tot_m = dep_h * 60 + dep_m + dur_h * 60 + dur_m
        arr_h = (tot_m // 60) % 24
        arr_m = tot_m % 60
        dep_s = f"{dep_h:02d}:{dep_m:02d}"
        arr_s = f"{arr_h:02d}:{arr_m:02d}"
        qd = q(
            f"An express train departs {city} Central at `{dep_s}` (24-hour clock) and travels for `{dur_h} hours {dur_m} minutes`. Find its scheduled arrival time in 24-hour format.",
            marks=marks,
        )
        return qd, f"`{arr_s}`", f"Add minutes: `{dep_m} + {dur_m} = {dep_m + dur_m}` min (`{(dep_m+dur_m)//60}` h `{(dep_m+dur_m)%60}` min). Add hours: `{dep_h} + {dur_h} + {(dep_m+dur_m)//60} = {arr_h:02d}:{arr_m:02d}`."
    if variant == 5:
        n_mil = (k * 17 + 34) * 1000 + ((k * 9) % 900 + 100)
        r_10k = round(n_mil, -4)
        qd = q(
            f"The annual rainwater harvest in the {city} reservoir basin is `{n_mil:,}` litres. Round this quantity to the nearest `10,000` litres and write the rounded value in words.",
            marks=marks,
        )
        return qd, f"`{r_10k:,}` litres", f"Inspect the thousands digit of `{n_mil:,}`; rounding to the nearest `10,000` yields `{r_10k:,}` litres."
    if variant == 6:
        base_v = 10 * ((k % 9) + 1)
        p_a = base_v + 2
        p_b = base_v + 7
        qd = q(
            f"Identify the values marked `A` and `B` on the calibrated scale from `{base_v}` to `{base_v + 10}` below and calculate their midpoint `(A + B) \u00f7 2`.",
            diag_fn=D.number_line, diag_h=54,
            diag_kwargs={"vmin": base_v, "vmax": base_v + 10, "step": 1, "marks": ((p_a, "A"), (p_b, "B"))},
            marks=marks,
        )
        mid = (p_a + p_b) / 2
        return qd, f"`A = {p_a}`, `B = {p_b}`, midpoint `= {mid}`", f"Reading directly from ticks of `1`: `A = {p_a}`, `B = {p_b}`, midpoint `= ({p_a}+{p_b})/2 = {mid}`."
    if variant == 7:
        g_per = 125 + 15 * (k % 19)
        packs = 8 + (k % 11)
        tot_g = g_per * packs
        tot_kg = tot_g / 1000
        qd = q(
            f"{name} packs `{packs}` grain pouches of `{g_per} g` each into a shipping crate. Express the total net mass in kilograms (`kg`) as an exact decimal.",
            marks=marks,
        )
        return qd, f"`{tot_kg:.3f} kg`".rstrip("0").rstrip(".") + (" kg" if False else ""), f"`{packs} \u00d7 {g_per} = {tot_g:,} g`; divide by `1,000` \u2192 `{tot_g/1000:g} kg`."
    if variant == 8:
        # Ordering decimals
        b = 3 + (k % 8)
        d_list = [f"{b}.0{k%7+2}", f"{b}.{k%7+2}0", f"{b}.0{k%7+1}9", f"{b}.{k%7+1}9"]
        vals = sorted(d_list, key=float)
        qd = q(
            f"Arrange the four timing measurements in ascending order from smallest to largest: `{', '.join(d_list)}`.",
            marks=marks,
        )
        return qd, "`" + " < ".join(vals) + "`", f"Align decimal places to thousandths and compare left-to-right: `{' < '.join(vals)}`."
    # variant == 9: Roman/Mayan/Babylonian historical positional comparison
    sixties = (k % 5) + 1
    ones = 11 + (k * 3) % 47
    tot = 60 * sixties + ones
    qd = q(
        f"In Babylonian base-60 positional notation, a clay tablet in {city} Museum shows `{sixties}` in the sixties place (`60^1`) and `{ones}` in the units place (`60^0`). Convert this value into modern base-10 numerals.",
        table_data=(["Place (`60^1`)", "Place (`60^0`)", "Base-10 Equivalent"], [[str(sixties), str(ones), "?"]]),
        marks=marks,
    )
    return qd, f"`{tot}`", f"`{sixties} \u00d7 60 + {ones} \u00d7 1 = {60*sixties} + {ones} = {tot}`."


def _ch02_item(k, marks=None):
    variant = k % 10
    k = (k // 10) * 131 + variant * 17 + 7
    city = CITIES[k % len(CITIES)]
    if variant == 0:
        pos = (k % 7) + 2
        neg = ((k * 3) % 8) + 1
        if pos == neg:
            neg += 2
        res = pos - neg
        qd = q(
            f"Write the addition calculation modelled by `+{pos}` positive and `-{neg}` negative counters in the tray below and find the resulting integer after cancelling all zero pairs.",
            diag_fn=D.integer_chips, diag_h=62,
            diag_kwargs={"pos": pos, "neg": neg, "caption": f"Zero-pair model: +{pos} and -{neg}"},
            marks=marks,
        )
        return qd, f"`(+{pos}) + (-{neg}) = {res}`", f"`{min(pos, neg)}` zero pairs cancel to `0`, leaving `{res}`."
    if variant == 1:
        start = -((k % 6) + 2)
        jump = (k * 2) % 9 + 3
        end = start + jump
        qd = q(
            f"Starting at `{start}` on the number line, apply the directed jump `+{jump}` and state the landing coordinate.",
            diag_fn=D.number_line, diag_h=58,
            diag_kwargs={"vmin": -9, "vmax": 9, "step": 2, "marks": ((start, "Start"), (end, "End")), "jumps": ((start, end, f"+{jump}"),)},
            marks=marks,
        )
        return qd, f"`{end}`", f"Move `{jump}` units right from `{start}`: `{start} + {jump} = {end}`."
    if variant == 2:
        a = -((k % 14) + 3)
        b = -(((k * 5) % 13) + 2)
        res = a - b
        qd = q(
            f"Evaluate `{a} - ({b})` by rewriting subtraction of a negative integer as addition of its additive inverse.",
            marks=marks,
        )
        return qd, f"`{res}`", f"Subtracting `{b}` adds `{-b}`: `{a} + {-b} = {res}`."
    if variant == 3:
        t_night = -((k % 11) + 2) - 0.5 * (k % 2)
        t_noon = ((k * 3) % 14) + 4 + 0.5 * ((k + 1) % 2)
        rise = t_noon - t_night
        qd = q(
            f"At the {city} alpine weather station, the midnight temperature was `{t_night:g}\u00b0C` and the noon temperature was `+{t_noon:g}\u00b0C`. Calculate the temperature rise from midnight to noon.",
            table_data=(["Station", "Midnight (\u00b0C)", "Noon (\u00b0C)", "Change (\u00b0C)"], [[f"{city} Station", f"{t_night:g}", f"+{t_noon:g}", "?"]]),
            marks=marks,
        )
        return qd, f"`+{rise:g}\u00b0C`", f"`T_{{noon}} - T_{{night}} = {t_noon:g} - ({t_night:g}) = {t_noon:g} + {-t_night:g} = +{rise:g}\u00b0C`."
    if variant == 4:
        a = -((k % 8) + 2)
        b = ((k * 3) % 7) + 3
        c_val = -((k % 5) + 2)
        prod = a * b * c_val
        qd = q(
            f"Calculate the signed product `({a}) \u00d7 ({b}) \u00d7 ({c_val})`, justifying the sign of your final answer.",
            marks=marks,
        )
        return qd, f"`{prod}`", f"`({a}) \u00d7 ({b}) = {a*b}` (negative \u00d7 positive = negative); `({a*b}) \u00d7 ({c_val}) = {prod}` (two negatives give positive)."
    if variant == 5:
        q_ans = -((k % 9) + 3)
        div = -(((k * 2) % 7) + 2)
        num = q_ans * div
        res = num // div
        qd = q(
            f"Evaluate `{num} \u00f7 ({div}) - {k % 7 + 2}`, following the order of operations carefully.",
            marks=marks,
        )
        final = res - (k % 7 + 2)
        return qd, f"`{final}`", f"First divide: `{num} \u00f7 ({div}) = {res}` (positive \u00f7 negative = negative); then `{res} - {k%7+2} = {final}`."
    if variant == 6:
        elev_a = -(120 + (k * 11) % 340)
        elev_b = 85 + (k * 7) % 260
        diff = elev_b - elev_a
        qd = q(
            f"A submersible research probe ascends from `{elev_a} m` (below sea level) to a drone dock at `+{elev_b} m`. Find the total vertical change in metres.",
            marks=marks,
        )
        return qd, f"`{diff} m`", f"Vertical change `= +{elev_b} - ({elev_a}) = {elev_b} + {-elev_a} = {diff} m`."
    if variant == 7:
        x = -((k % 5) + 2)
        y = (k % 6) + 2
        val = x * x - 3 * x * y
        qd = q(
            f"Given `x = {x}` and `y = {y}`, evaluate `x^2 - 3xy` showing each signed substitution step.",
            marks=marks,
        )
        return qd, f"`{val}`", f"`x^2 = ({x})^2 = {x*x}`; `-3xy = -3({x})({y}) = {-3*x*y}`; sum `= {x*x} + {-3*x*y} = {val}`."
    if variant == 8:
        a = -round(1.4 + 0.3 * (k % 9), 1)
        b = round(2.5 + 0.4 * ((k * 2) % 8), 1)
        res = round(a - b, 1)
        qd = q(
            f"Calculate `{a} - {b}` on a decimal number line and state whether the result lies to the left or right of `{int(a) - 2}`.",
            diag_fn=D.number_line, diag_h=54,
            diag_kwargs={"vmin": -8, "vmax": 4, "step": 2, "marks": ((a, f"{a}"), (res, "Ans"))},
            marks=marks,
        )
        side = "left" if res < (int(a) - 2) else "right"
        return qd, f"`{res}` ({side})", f"`{a} - {b} = {res}`, which lies to the {side} of `{int(a) - 2}`."
    # variant == 9: Bank balance ledger
    bal0 = 150 - 25 * (k % 11)
    dep = 40 + 10 * (k % 6)
    wd = 95 + 15 * ((k * 3) % 7)
    fin = bal0 + dep - wd
    qd = q(
        f"A cooperative account in {city} opens at `${bal0}`, receives a deposit of `+${dep}`, and pays an invoice of `-${wd}`. Find the closing directed balance.",
        table_data=(["Opening", "Deposit", "Invoice", "Closing Balance"], [[f"${bal0}", f"+${dep}", f"-${wd}", "?"]]),
        marks=marks,
    )
    return qd, f"`${fin}`", f"`{bal0} + {dep} - {wd} = {bal0 + dep} - {wd} = ${fin}`."


def _ch03_item(k, marks=None):
    variant = k % 10
    k = (k // 10) * 131 + variant * 17 + 7
    if variant == 0:
        n = (k % 5) + 2
        sq = n * n
        cb = n * n * n
        qd = q(
            f"Using the geometric square and cube array for `n = {n}` with additive offset `+{k%4 + 1}`, evaluate `{n}^2 + {n}^3 + {k%4 + 1}`.",
            diag_fn=D.power_visual, diag_h=62,
            diag_kwargs={"n": n, "show_cube": True},
            marks=marks,
        )
        ans = sq + cb + (k % 4 + 1)
        return qd, f"`{ans}`", f"`{n}^2 = {sq}`, `{n}^3 = {cb}`, so `{sq} + {cb} + {k%4+1} = {ans}`."
    if variant == 1:
        base = [2, 3, 5, 7, 10][k % 5]
        e1 = (k % 5) + 2
        e2 = ((k * 3) % 4) + 2
        e3 = (k % 3) + 1
        res_e = e1 + e2 - e3
        qd = q(
            f"Simplify `({base}^{e1} \u00d7 {base}^{e2}) \u00f7 {base}^{e3}`, leaving your answer in index form `{base}^k`.",
            table_data=(["Base", "Numerator Product", "Divisor", "Simplified Index Form"], [[str(base), f"{base}^{e1} \u00d7 {base}^{e2}", f"{base}^{e3}", "?"]]),
            marks=marks,
        )
        return qd, f"`{base}^{res_e}`", f"Add exponents on multiplication (`{e1}+{e2}={e1+e2}`) and subtract on division (`{e1+e2}-{e3}={res_e}`) \u2192 `{base}^{res_e}`."
    if variant == 2:
        base = [2, 3, 5, 6, 11][k % 5]
        m = (k % 4) + 2
        n = ((k * 2) % 3) + 2
        qd = q(
            f"Apply the power-of-a-power law and zero-exponent law to simplify `({base}^{m})^{n} + ({k + 7})^0` as `a^p + 1`.",
            marks=marks,
        )
        return qd, f"`{base}^{m*n} + 1`", f"`({base}^{m})^{n} = {base}^{{{m}\u00d7{n}}} = {base}^{m*n}` and `({k+7})^0 = 1`."
    if variant == 3:
        s1 = (k % 11) + 4
        c1 = (k % 5) + 2
        val = s1 + c1
        qd = q(
            f"Evaluate `\u221a{s1*s1} + \u221b{c1**3}` without a calculator.",
            marks=marks,
        )
        return qd, f"`{val}`", f"`\u221a{s1*s1} = {s1}` and `\u221b{c1**3} = {c1}`, so `{s1} + {c1} = {val}`."
    if variant == 4:
        # Non-square surd between consecutive integers
        m = (k % 10) + 3
        non_sq = m * m + (k % (2 * m - 1)) + 1
        qd = q(
            f"Locate `\u221a{non_sq}` between two consecutive integers `m` and `m + 1` on the number line, and state which integer it is closer to.",
            diag_fn=D.number_line, diag_h=54,
            diag_kwargs={"vmin": m - 1, "vmax": m + 2, "step": 1, "marks": ((math.sqrt(non_sq), f"\u221a{non_sq}"),)},
            marks=marks,
        )
        closer = m if (non_sq - m * m) < ((m + 1) ** 2 - non_sq) else (m + 1)
        return qd, f"Between `{m}` and `{m+1}` (closer to `{closer}`)", f"`{m}^2 = {m*m} < {non_sq} < {(m+1)**2} = (m+1)^2`; distances `{non_sq - m*m}` vs `{(m+1)**2 - non_sq}`, so closer to `{closer}`."
    if variant == 5:
        a = (k % 6) + 3
        b = (k % 4) + 2
        c_v = (k % 5) + 2
        res = a * (b ** 2 + c_v) - 2 ** 3
        qd = q(
            f"Evaluate `{a} \u00d7 ({b}^2 + {c_v}) - 2^3`, showing every stage of the hierarchy of operations.",
            marks=marks,
        )
        return qd, f"`{res}`", f"Brackets & powers first: `{b}^2 + {c_v} = {b*b + c_v}` and `2^3 = 8`; multiply `{a} \u00d7 {b*b+c_v} = {a*(b*b+c_v)}`; subtract `8` \u2192 `{res}`."
    if variant == 6:
        num = ((k % 6) + 3) ** 2 + (2 * (k % 4) + 3)
        den = (k % 3) + 2
        # Make divisible or exact fraction
        rem = num % den
        adj = (den - rem) % den
        b_add = (2 * (k % 4) + 3) + adj
        s_base = (k % 6) + 3
        num_exact = s_base ** 2 + b_add
        ans = num_exact // den
        qd = q(
            f"Treat the fraction bar as a grouping symbol to calculate `({s_base}^2 + {b_add}) / {den}`.",
            marks=marks,
        )
        return qd, f"`{ans}`", f"Numerator `{s_base}^2 + {b_add} = {s_base**2} + {b_add} = {num_exact}`; divide by `{den}` \u2192 `{ans}`."
    if variant == 7:
        neg_b = -((k % 4) + 2)
        p_even = 2
        p_odd = 3
        val = (neg_b ** p_even) + (neg_b ** p_odd)
        qd = q(
            f"Distinguish brackets carefully to evaluate `({neg_b})^2 + ({neg_b})^3 + {k % 9}`.",
            marks=marks,
        )
        tot = val + (k % 9)
        return qd, f"`{tot}`", f"`({neg_b})^2 = {neg_b**2}`, `({neg_b})^3 = {neg_b**3}`, so `{neg_b**2} + ({neg_b**3}) + {k%9} = {tot}`."
    if variant == 8:
        gen = (k % 4) + 3
        mult = [2, 3][k % 2]
        cells = mult ** gen
        qd = q(
            f"In a laboratory culture dish, a single cell divides into `{mult}` daughter cells every hour. How many cells exist after `{gen}` hours? Represent both as a power and as a whole number.",
            table_data=(["Hour `t`", "0", "1", "2", f"{gen}"], [["Cell Count", "1", str(mult), str(mult**2), "?"]]),
            marks=marks,
        )
        return qd, f"`{mult}^{gen} = {cells}`", f"After `{gen}` doublings/triplings: `{mult}^{gen} = {cells}` cells."
    side = (k % 8) + 5
    area = side * side
    perim = 4 * side
    qd = q(
        f"A square courtyard tile has area `{area} cm^2`. Find its side length `\u221a{area}` and its perimeter.",
        diag_fn=D.power_visual, diag_h=58,
        diag_kwargs={"n": min(5, side), "show_cube": False},
        marks=marks,
    )
    return qd, f"Side `{side} cm`, Perimeter `{perim} cm`", f"Side `= \u221a{area} = {side} cm`; perimeter `= 4 \u00d7 {side} = {perim} cm`."


def _ch04_item(k, marks=None):
    variant = k % 10
    k = (k // 10) * 131 + variant * 17 + 7
    p_choices = [(6, 10, (2, 3), (2, 5)), (6, 14, (2, 3), (2, 7)), (9, 10, (3, 3), (2, 5)),
                 (4, 15, (2, 2), (3, 5)), (6, 15, (2, 3), (3, 5)), (8, 9, (2, 4), (3, 3)),
                 (10, 14, (2, 5), (2, 7)), (12, 15, (3, 4), (3, 5))]
    if variant in (0, 1):
        b1, b2, lv1, lv2 = p_choices[k % len(p_choices)]
        scale = [1, 2, 3, 5, 7][(k // 8) % 5]
        root = b1 * b2 * scale
        pf_s = _fmt_pf(root)
        qd = q(
            f"Complete the prime factorisation of `{root}`, writing your final answer in canonical index form.",
            diag_fn=D.factor_tree, diag_h=68,
            diag_kwargs={"root": b1 * b2, "pair1": (b1, b2), "leaves": (lv1, lv2)},
            marks=marks,
        )
        return qd, f"`{root} = {pf_s}`", f"Factor `{b1 * b2} = {_fmt_pf(b1*b2)}` and multiply by `{scale}` \u2192 `{root} = {pf_s}`."
    if variant in (2, 3):
        a = 12 + 6 * (k % 11)
        b = 18 + 8 * ((k * 3) % 9)
        if a == b:
            b += 10
        g = math.gcd(a, b)
        l = (a * b) // g
        qd = q(
            f"Use a prime-factor Venn diagram to find both `HCF({a}, {b})` and `LCM({a}, {b})`, and verify that `HCF \u00d7 LCM = {a} \u00d7 {b}`.",
            diag_fn=D.venn2, diag_h=68,
            diag_kwargs={"label_a": f"{a}", "label_b": f"{b}", "only_a": str(a // g), "both": str(g), "only_b": str(b // g), "outside": "1", "u_label": "Primes"},
            marks=marks,
        )
        return qd, f"`HCF = {g}`, `LCM = {l}`", f"`{a} = {_fmt_pf(a)}`, `{b} = {_fmt_pf(b)}` \u2192 intersection `HCF = {g}`, union product `LCM = {l}`; check `{g} \u00d7 {l} = {g*l} = {a*b}`."
    if variant == 4:
        # Divisibility by 3 and 9
        d_sum_base = 14 + (k % 13)
        n_val = 2000 + 137 * k
        s_dig = sum(int(ch) for ch in str(n_val))
        div3 = (n_val % 3 == 0)
        div9 = (n_val % 9 == 0)
        qd = q(
            f"Without performing long division, test whether `{n_val}` is divisible by `3` and whether it is divisible by `9`, justifying via its digit sum.",
            marks=marks,
        )
        ans = f"Digit sum `= {s_dig}`: div by 3 is `{'Yes' if div3 else 'No'}`, div by 9 is `{'Yes' if div9 else 'No'}`"
        return qd, ans, f"Sum of digits of `{n_val}` is `{s_dig}`. `{s_dig}` is {'a' if div3 else 'not a'} multiple of `3` and {'a' if div9 else 'not a'} multiple of `9`."
    if variant == 5:
        t1 = 6 + 2 * (k % 7)
        t2 = 9 + 3 * ((k * 2) % 6)
        lcm_v = (t1 * t2) // math.gcd(t1, t2)
        qd = q(
            f"Two coastal beacons at a coastal harbour flash every `{t1}` seconds and every `{t2}` seconds respectively. If they flash together at `08:00:00`, after how many seconds will they next flash simultaneously?",
            marks=marks,
        )
        return qd, f"`{lcm_v}` seconds", f"`LCM({t1}, {t2}) = ({t1} \u00d7 {t2}) / HCF({t1},{t2}) = {lcm_v}` seconds."
    if variant == 6:
        w = 24 + 12 * (k % 6)
        ln = 36 + 16 * ((k * 3) % 5)
        hcf_v = math.gcd(w, ln)
        tiles = (w // hcf_v) * (ln // hcf_v)
        qd = q(
            f"A rectangular solar panel frame measures `{w} cm` by `{ln} cm` and is tiled completely with identical largest-possible square cells without cutting. Find the side length of each square cell and the total number of cells.",
            table_data=(["Frame Width", "Frame Length", "Max Square Side (`HCF`)", "Total Cells"], [[f"{w} cm", f"{ln} cm", "? cm", "?"]]),
            marks=marks,
        )
        return qd, f"`{hcf_v} cm` side; `{tiles}` cells", f"`HCF({w}, {ln}) = {hcf_v} cm`; number of cells `= ({w}/{hcf_v}) \u00d7 ({ln}/{hcf_v}) = {tiles}`."
    if variant == 7:
        # Smallest multiplier k to make n*k a perfect square
        n_val = [12, 18, 20, 24, 27, 28, 32, 45, 48, 50, 54, 63, 72, 75, 80, 98][k % 16] * ([1, 2, 3, 5][(k // 16) % 4])
        pf = _prime_factors_dict(n_val)
        mult = 1
        for p_f, exp in pf.items():
            if exp % 2 == 1:
                mult *= p_f
        root = int(math.isqrt(n_val * mult))
        qd = q(
            f"Use prime factorisation to find the smallest positive integer `m` such that `{n_val} \u00d7 m` is a perfect square, and state `\u221a({n_val}m)`.",
            marks=marks,
        )
        return qd, f"`m = {mult}`, `\u221a({n_val}m) = {root}`", f"`{n_val} = {_fmt_pf(n_val)}`. Pair all odd exponents by multiplying by `m = {mult}` \u2192 `{n_val*mult} = {root}^2`."
    if variant == 8:
        lo = 20 + 10 * (k % 8)
        hi = lo + 10
        primes = [x for x in range(lo, hi + 1) if all(x % d != 0 for d in range(2, int(math.isqrt(x)) + 1))]
        qd = q(
            f"List all prime numbers in the closed interval `[{lo}, {hi}]` and calculate their sum.",
            marks=marks,
        )
        p_str = ", ".join(map(str, primes)) if primes else "None"
        return qd, f"Primes: `{p_str}`; Sum `= {sum(primes)}`", f"Eliminating multiples of `2, 3, 5, 7` in `[{lo}, {hi}]` leaves `{p_str}`, summing to `{sum(primes)}`."
    n_f = 18 + 6 * (k % 12)
    pf = _prime_factors_dict(n_f)
    num_div = 1
    for e in pf.values():
        num_div *= (e + 1)
    qd = q(
        f"Express `{n_f}` in prime-power form and determine the total number of positive factors of `{n_f}`.",
        marks=marks,
    )
    return qd, f"`{_fmt_pf(n_f)}`; `{num_div}` factors", f"`{n_f} = {_fmt_pf(n_f)}`; divisor count `= " + " \u00d7 ".join(f"({e}+1)" for e in pf.values()) + f" = {num_div}`."


def _ch05_item(k, marks=None):
    variant = k % 10
    k = (k // 10) * 131 + variant * 17 + 7
    dens = [3, 4, 5, 6, 8, 9, 10, 12]
    if variant == 0:
        d = dens[k % 6]
        num = (k % (d - 1)) + 1
        mult = (k % 3) + 2
        qd = q(
            f"Inspect the aligned fraction strips showing `{num}/{d}` and an equivalent fraction partitioned `/{d*mult}`, then calculate `{num}/{d} + 1/{d*mult}` in simplest form.",
            diag_fn=D.fraction_strip, diag_h=60,
            diag_kwargs={"rows": ((num, d, f"{num}/{d}"), (num * mult, d * mult, f"{num*mult}/{d*mult}"))},
            marks=marks,
        )
        res = Fraction(num, d) + Fraction(1, d * mult)
        return qd, f"`{_fmt_frac(res)}`", f"`{num}/{d} = {num*mult}/{d*mult}`; adding `1/{d*mult}` gives `{num*mult + 1}/{d*mult}` = `{_fmt_frac(res)}`."
    if variant == 1:
        a_d = [3, 4, 5][k % 3]
        b_d = [4, 5, 6][(k + 1) % 3]
        a_n = (k % (a_d - 1)) + 1
        b_n = ((k * 2) % (b_d - 1)) + 1
        res = Fraction(a_n, a_d) * Fraction(b_n, b_d)
        qd = q(
            f"Use the rectangular area-overlap grid to find the product `({a_n}/{a_d}) \u00d7 ({b_n}/{b_d})` in lowest terms.",
            diag_fn=D.fraction_grid, diag_h=66,
            diag_kwargs={"a": (a_n, a_d), "b": (b_n, b_d)},
            marks=marks,
        )
        return qd, f"`{_fmt_frac(res)}`", f"Overlap cells `= {a_n}\u00d7{b_n} = {a_n*b_n}` out of `{a_d}\u00d7{b_d} = {a_d*b_d}`, simplifying to `{_fmt_frac(res)}`."
    if variant == 2:
        f1 = Fraction((k % 5) + 1, [3, 4, 6, 8][k % 4])
        f2 = Fraction(((k * 3) % 4) + 1, [5, 6, 9, 10][(k + 1) % 4])
        res = f1 + f2
        qd = q(
            f"Calculate `{_fmt_frac(f1)} + {_fmt_frac(f2)}`, expressing your answer as a simplified fraction.",
            diag_fn=D.fraction_strip, diag_h=56,
            diag_kwargs={"rows": ((min(f1.numerator, f1.denominator), f1.denominator, _fmt_frac(f1)), (min(f2.numerator, f2.denominator), f2.denominator, _fmt_frac(f2)))},
            marks=marks,
        )
        lcd = math.lcm(f1.denominator, f2.denominator)
        return qd, f"`{_fmt_frac(res)}`", f"Common denominator `LCD = {lcd}`: `{f1.numerator*(lcd//f1.denominator)}/{lcd} + {f2.numerator*(lcd//f2.denominator)}/{lcd} = {_fmt_frac(res)}`."
    if variant == 3:
        w1 = (k % 4) + 2
        w2 = (k % 2) + 1
        f1 = Fraction(w1 * 4 + ((k % 3) + 1), 4)
        f2 = Fraction(w2 * 6 + ((k * 2) % 5 + 1), 6)
        if f1 <= f2:
            f1 += 2
        res = f1 - f2
        qd = q(
            f"Evaluate the mixed-number difference `{f1.numerator//4} {f1.numerator%4}/4 - {f2.numerator//6} {f2.numerator%6}/6`, giving your answer in simplest form.",
            marks=marks,
        )
        return qd, f"`{_fmt_frac(res)}`", f"Convert to improper fractions: `{_fmt_frac(f1)} - {_fmt_frac(f2)} = {_fmt_frac(res)}`."
    if variant == 4:
        f1 = Fraction((k % 7) + 2, [3, 5, 7, 9][k % 4])
        f2 = Fraction(((k * 2) % 5) + 2, [4, 7, 8, 10][(k + 2) % 4])
        res = f1 / f2
        qd = q(
            f"Divide `{_fmt_frac(f1)} \u00f7 {_fmt_frac(f2)}` by multiplying by the reciprocal, and simplify fully.",
            marks=marks,
        )
        return qd, f"`{_fmt_frac(res)}`", f"Multiply by reciprocal `{f2.denominator}/{f2.numerator}`: `({_fmt_frac(f1)}) \u00d7 ({f2.denominator}/{f2.numerator}) = {_fmt_frac(res)}`."
    if variant == 5:
        den = [8, 16, 20, 25, 40, 50, 6, 12, 15, 18][k % 10]
        num = (k * 3) % (den - 1) + 1
        fr = Fraction(num, den)
        pf = _prime_factors_dict(fr.denominator)
        terminates = set(pf.keys()).issubset({2, 5})
        qd = q(
            f"Simplify `{num}/{den}` and use the prime factors of its simplified denominator to prove whether its decimal expansion terminates or recurs.",
            marks=marks,
        )
        verdict = "Terminates" if terminates else "Recurs"
        return qd, f"`{_fmt_frac(fr)}` ({verdict})", f"Simplified `{_fmt_frac(fr)}` has denominator `{fr.denominator} = {_fmt_pf(fr.denominator) if fr.denominator > 1 else '1'}`, whose primes {'are only 2 and/or 5 (terminates)' if terminates else 'include primes other than 2, 5 (recurs)'}."
    if variant == 6:
        tot = 60 + 12 * (k % 9)
        f_a = Fraction(1, [3, 4][k % 2])
        f_b = Fraction(2, 5) if (tot % 5 == 0) else Fraction(1, 6)
        rem = (1 - f_a - f_b) * tot
        qd = q(
            f"A community orchard in {CITIES[k % len(CITIES)]} harvests `{tot} kg` of mangoes. `{_fmt_frac(f_a)}` goes to school lunches and `{_fmt_frac(f_b)}` is dried. How many kilograms remain for market sale?",
            diag_fn=D.bar_model, diag_h=56,
            diag_kwargs={"parts": ((f"{_fmt_frac(f_a)}", 3), (f"{_fmt_frac(f_b)}", 2), ("Market ?", 3)), "total_lbl": f"Total = {tot} kg"},
            marks=marks,
        )
        return qd, f"`{_fmt_frac(rem)} kg`", f"Remaining fraction `= 1 - {_fmt_frac(f_a)} - {_fmt_frac(f_b)} = {_fmt_frac(1 - f_a - f_b)}`; `{_fmt_frac(1 - f_a - f_b)} \u00d7 {tot} = {_fmt_frac(rem)} kg`."
    if variant == 7:
        a = round(1.25 + 0.15 * (k % 14), 2)
        b = round(0.4 + 0.2 * ((k * 3) % 7), 1)
        prod = round(a * b, 4)
        qd = q(
            f"Compute the exact decimal product `{a} \u00d7 {b}` without a calculator.",
            marks=marks,
        )
        return qd, f"`{prod:g}`", f"Multiply integers `{int(round(a*100))} \u00d7 {int(round(b*10))} = {int(round(a*b*1000))}`, then place `3` decimal digits \u2192 `{prod:g}`."
    if variant == 8:
        # Decimal division
        q_exact = round(2.4 + 0.5 * (k % 13), 1)
        div = round(0.2 * ((k % 4) + 2), 1)
        dividend = round(q_exact * div, 2)
        qd = q(
            f"Rewrite `{dividend:g} \u00f7 {div:g}` with an integer divisor by scaling numerator and denominator by `10`, then state the exact quotient.",
            marks=marks,
        )
        return qd, f"`{q_exact:g}`", f"Multiply both by `10`: `{dividend*10:g} \u00f7 {int(round(div*10))} = {q_exact:g}`."
    # variant == 9: Locate fractions on number line
    f1 = Fraction((k % 3) + 1, 4)
    f2 = Fraction((k % 4) + 3, 4)
    mid = (f1 + f2) / 2
    qd = q(
        f"Points `P = {_fmt_frac(f1)}` and `Q = {_fmt_frac(f2)}` are plotted on the number line. Find the exact fraction halfway between `P` and `Q`.",
        diag_fn=D.number_line, diag_h=54,
        diag_kwargs={"vmin": 0, "vmax": 2, "step": 1, "marks": ((float(f1), "P"), (float(f2), "Q"))},
        marks=marks,
    )
    return qd, f"`{_fmt_frac(mid)}`", f"Midpoint `= ({_fmt_frac(f1)} + {_fmt_frac(f2)}) \u00f7 2 = {_fmt_frac(f1+f2)} \u00f7 2 = {_fmt_frac(mid)}`."


def _ch06_item(k, marks=None):
    variant = k % 10
    k = (k // 10) * 131 + variant * 17 + 7
    city = CITIES[k % len(CITIES)]
    if variant == 0:
        r1 = (k % 4) + 2
        r2 = ((k * 2) % 5) + 3
        if math.gcd(r1, r2) > 1:
            r2 += 1
        unit_v = 12 + 4 * (k % 11)
        tot = (r1 + r2) * unit_v
        s1, s2 = r1 * unit_v, r2 * unit_v
        qd = q(
            f"Divide `${tot}` between Project Alpha and Project Beta in the ratio `{r1} : {r2}` using the bar model below.",
            diag_fn=D.bar_model, diag_h=58,
            diag_kwargs={"parts": ((f"{r1} parts", r1), (f"{r2} parts", r2)), "total_lbl": f"Total = ${tot}"},
            marks=marks,
        )
        return qd, f"`${s1}` and `${s2}`", f"Total parts `= {r1} + {r2} = {r1+r2}`; `1` part `= ${tot} \u00f7 {r1+r2} = ${unit_v}` \u2192 `${s1}` and `${s2}`."
    if variant == 1:
        pct = [12, 15, 18, 24, 35, 45, 65, 85][k % 8]
        qty = 40 * ((k % 9) + 2)
        val = Fraction(pct * qty, 100)
        qd = q(
            f"Calculate `{pct}%` of `{qty} L` of purified water in a storage tank, and express `{pct}%` as a simplified fraction.",
            diag_fn=D.fraction_strip, diag_h=54,
            diag_kwargs={"rows": ((pct // 5, 20, f"{pct}%"),)},
            marks=marks,
        )
        fr = Fraction(pct, 100)
        return qd, f"`{_fmt_frac(val)} L`; `{_fmt_frac(fr)}`", f"`{pct}% = {_fmt_frac(fr)}`; `{_fmt_frac(fr)} \u00d7 {qty} = {_fmt_frac(val)} L`."
    if variant == 2:
        orig = 80 + 20 * (k % 14)
        pct = [10, 15, 20, 25, 30][k % 5]
        inc = k % 2 == 0
        mult = Fraction(100 + pct if inc else 100 - pct, 100)
        new_v = orig * mult
        word = "increased" if inc else "discounted"
        qd = q(
            f"A scientific calculator priced at `${orig}` in a {city} electronics store is {word} by `{pct}%`. State the single decimal multiplier and compute the new price.",
            marks=marks,
        )
        return qd, f"Multiplier `{float(mult):.2f}`; `${_fmt_frac(new_v)}`", f"Multiplier `= 1 {'+' if inc else '-'} {pct}/100 = {float(mult):.2f}`; `${orig} \u00d7 {float(mult):.2f} = ${_fmt_frac(new_v)}`."
    if variant == 3:
        # Express A as % of B
        den = [20, 25, 40, 50, 80][k % 5]
        num = (k * 3) % (den - 3) + 3
        pct = Fraction(num * 100, den)
        qd = q(
            f"In a school sustainability audit, `{num}` out of `{den}` classrooms achieved zero plastic waste. Express this proportion as a simplified fraction, a decimal, and a percentage.",
            table_data=(["Fraction", "Decimal", "Percentage"], [[f"{num}/{den} = ?", "?", "? %"]]),
            marks=marks,
        )
        fr = Fraction(num, den)
        return qd, f"`{_fmt_frac(fr)}` = `{float(fr):g}` = `{float(pct):g}%`", f"Simplify `{num}/{den} = {_fmt_frac(fr)}`; multiply by `100%` \u2192 `{float(pct):g}%`."
    if variant == 4:
        g = (k % 7) + 3
        a, b = g * ((k % 4) + 2), g * (((k * 2) % 5) + 3)
        gg = math.gcd(a, b)
        qd = q(
            f"Simplify the ratio `{a} : {b}` to its simplest integer form.",
            marks=marks,
        )
        return qd, f"`{a//gg} : {b//gg}`", f"Divide both parts by `HCF({a}, {b}) = {gg}` \u2192 `{a//gg} : {b//gg}`."
    if variant == 5:
        # Unitary recipe scaling
        serv0 = [4, 5, 6][k % 3]
        flour0 = serv0 * (35 + 5 * (k % 7))
        serv1 = serv0 + (k % 5) + 2
        flour1 = (flour0 // serv0) * serv1
        qd = q(
            f"A bakery recipe in {city} uses `{flour0} g` of millet flour for `{serv0}` loaves. Using the unitary method, find the flour required for `{serv1}` loaves.",
            marks=marks,
        )
        return qd, f"`{flour1} g`", f"`1` loaf uses `{flour0} \u00f7 {serv0} = {flour0//serv0} g`; `{serv1}` loaves use `{serv1} \u00d7 {flour0//serv0} = {flour1} g`."
    if variant == 6:
        # Ratio given one share, find the other
        p1 = (k % 4) + 2
        p2 = ((k * 3) % 5) + 3
        one_part = 9 + 3 * (k % 8)
        s1 = p1 * one_part
        s2 = p2 * one_part
        qd = q(
            f"A bronze alloy casting mixes copper and tin in the ratio `{p1} : {p2}`. If `{s1} g` of copper is used, find the mass of tin required and the total mass of the alloy.",
            diag_fn=D.bar_model, diag_h=56,
            diag_kwargs={"parts": ((f"Cu: {p1}p = {s1}g", p1), (f"Sn: {p2}p = ?", p2)), "total_lbl": "Total alloy = ?"},
            marks=marks,
        )
        return qd, f"Tin `{s2} g`; Total `{s1+s2} g`", f"`1` part `= {s1} \u00f7 {p1} = {one_part} g`; tin `= {p2} \u00d7 {one_part} = {s2} g`; total `= {s1+s2} g`."
    if variant == 7:
        # Percentage change
        old_v = 50 * ((k % 6) + 2)
        diff = (k % 9 + 2) * (old_v // 50)
        new_v = old_v + diff
        pct_c = Fraction(diff * 100, old_v)
        qd = q(
            f"Ridership on the {city} tramway rose from `{old_v}` to `{new_v}` passengers per hour. Calculate the percentage increase.",
            marks=marks,
        )
        return qd, f"`{float(pct_c):g}%`", f"Increase `= {new_v} - {old_v} = {diff}`; percentage increase `= ({diff}/{old_v}) \u00d7 100% = {float(pct_c):g}%`."
    if variant == 8:
        # Equivalent unit-free ratio with mixed metric units
        cm_v = 40 + 20 * (k % 7)
        m_v = (k % 3) + 1
        m_in_cm = m_v * 100
        gg = math.gcd(cm_v, m_in_cm)
        qd = q(
            f"Write the scale comparison `{cm_v} cm : {m_v} m` as a unit-free ratio in simplest integer form.",
            marks=marks,
        )
        return qd, f"`{cm_v//gg} : {m_in_cm//gg}`", f"Convert `{m_v} m = {m_in_cm} cm` \u2192 `{cm_v} : {m_in_cm}`; divide by `{gg}` \u2192 `{cm_v//gg} : {m_in_cm//gg}`."
    # Pie chart % connection
    pct = [15, 20, 25, 30, 35, 40][k % 6]
    deg = Fraction(pct * 360, 100)
    qd = q(
        f"In a {city} municipal budget pie chart, renewable energy receives `{pct}%` of total funding. Calculate the exact sector angle (in degrees) representing this share.",
        diag_fn=D.pie_chart, diag_h=64,
        diag_kwargs={"slices": (("Solar", int(deg)), ("Other", 360 - int(deg)))},
        marks=marks,
    )
    return qd, f"`{float(deg):g}\u00b0`", f"`{pct}%` of `360\u00b0 = ({pct}/100) \u00d7 360\u00b0 = {float(deg):g}\u00b0`."


def _ch07_item(k, marks=None):
    variant = k % 10
    k = (k // 10) * 131 + variant * 17 + 7
    if variant in (0, 1):
        base = (k % 4) + 1
        add = ((k * 2) % 5) + 2
        n_ask = 15 + (k % 16)
        u_ask = base + (n_ask - 1) * add
        c_const = base - add
        rule = f"{add}n {'+' if c_const >= 0 else '-'} {abs(c_const)}" if c_const != 0 else f"{add}n"
        qd = q(
            f"Study the growing tile pattern (`Stage 1 = {base}`, adding `{add}` tiles per stage). Find the algebraic `n`-th term formula `u_n` and calculate the number of tiles in Stage `{n_ask}`.",
            diag_fn=D.tile_pattern, diag_h=62,
            diag_kwargs={"base": base, "add": add, "stages": 3, "title": "Stage "},
            marks=marks,
        )
        return qd, f"`u_n = {rule}`; `u_{{{n_ask}}} = {u_ask}`", f"Common difference `d = {add}`, first term `u_1 = {base}` \u2192 `u_n = {base} + {add}(n-1) = {rule}`; for `n = {n_ask}`, `u_{{{n_ask}}} = {u_ask}`."
    if variant in (2, 3):
        m = (k % 6) + 2
        c_v = ((k * 3) % 9) - 3
        inp_v = (k % 8) + 3
        out_v = m * inp_v + c_v
        op2_s = f"+ {c_v}" if c_v >= 0 else f"- {abs(c_v)}"
        expr_s = f"{m}x {op2_s}" if c_v != 0 else f"{m}x"
        qd = q(
            f"A two-step function machine multiplies an input `x` by `{m}` and then applies `{op2_s}`. State the algebraic output for `x`, evaluate the output when `x = {inp_v}`, and find the input that produces `{out_v + 2*m}`.",
            diag_fn=D.func_machine, diag_h=54,
            diag_kwargs={"op1": f"\u00d7 {m}", "op2": op2_s, "inp": "x", "out": expr_s},
            marks=marks,
        )
        return qd, f"`{expr_s}`; out `= {out_v}`; in `= {inp_v + 2}`", f"Rule `y = {expr_s}`; at `x={inp_v}`, `y = {out_v}`; reversing `{out_v + 2*m}` gives `({out_v+2*m} - ({c_v}))/{m} = {inp_v + 2}`."
    if variant == 4:
        # Decreasing linear sequence
        u1 = 50 + 5 * (k % 12)
        d = -((k % 5) + 2)
        terms = [u1 + i * d for i in range(4)]
        c_v = u1 - d
        n_zero_check = (u1 // abs(d)) + 2
        u_n_val = u1 + (n_zero_check - 1) * d
        qd = q(
            f"Find the `n`-th term of the decreasing arithmetic sequence `{terms[0]}, {terms[1]}, {terms[2]}, {terms[3]}, \u2026` and calculate term `u_{{{n_zero_check}}}`.",
            table_data=(["Position `n`", "1", "2", "3", "4", str(n_zero_check)], [["Term `u_n`", str(terms[0]), str(terms[1]), str(terms[2]), str(terms[3]), "?"]]),
            marks=marks,
        )
        return qd, f"`u_n = {c_v} - {abs(d)}n`; `u_{{{n_zero_check}}} = {u_n_val}`", f"Constant difference `{d}` \u2192 `u_n = {d}n + {c_v}`; substituting `n = {n_zero_check}` gives `{u_n_val}`."
    if variant == 5:
        # Membership check: is target in sequence an + b?
        a = (k % 5) + 3
        b = (k % (a - 1)) + 1
        good = (k % 2 == 0)
        n_true = 14 + (k % 12)
        target = a * n_true + b if good else a * n_true + b + 1
        qd = q(
            f"A linear sequence has `n`-th term `u_n = {a}n + {b}`. Determine algebraically whether `{target}` is a term of this sequence, justifying your decision.",
            marks=marks,
        )
        if good:
            return qd, f"Yes (`n = {n_true}`)", f"Solve `{a}n + {b} = {target} \u21d2 {a}n = {target - b} \u21d2 n = {n_true}`, which is a positive integer, so `{target}` is the `{n_true}`-th term."
        return qd, f"No (`n = {(target-b)}/{a}` is not an integer)", f"Solve `{a}n + {b} = {target} \u21d2 {a}n = {target - b} \u21d2 n = {target-b}/{a}`, not an integer, so `{target}` is not in the sequence."
    if variant == 6:
        # Triangular numbers T_n = n(n+1)/2
        n_v = 8 + (k % 13)
        t_v = n_v * (n_v + 1) // 2
        qd = q(
            f"The triangular numbers `T_n = 1, 3, 6, 10, \u2026` satisfy `T_n = n(n + 1)/2`. Calculate `T_{{{n_v}}}` and verify that `T_{{{n_v}}} + T_{{{n_v + 1}}} = ({n_v + 1})^2`.",
            marks=marks,
        )
        t_next = (n_v + 1) * (n_v + 2) // 2
        return qd, f"`T_{{{n_v}}} = {t_v}`; sum `= {(n_v+1)**2}`", f"`T_{{{n_v}}} = {n_v}\u00d7{n_v+1}/2 = {t_v}`; `T_{{{n_v+1}}} = {t_next}`; `{t_v} + {t_next} = {t_v+t_next} = ({n_v+1})^2`."
    if variant == 7:
        # Fibonacci-style recurrence
        f1 = (k % 4) + 1
        f2 = ((k * 2) % 5) + 2
        seq = [f1, f2]
        for _ in range(5):
            seq.append(seq[-1] + seq[-2])
        qd = q(
            f"In a Lucas-type additive sequence, each term from the third onwards equals the sum of the two preceding terms: `{seq[0]}, {seq[1]}, {seq[2]}, {seq[3]}, \u2026`. Find the `6`th and `7`th terms.",
            marks=marks,
        )
        return qd, f"`u_6 = {seq[5]}`, `u_7 = {seq[6]}`", f"`u_5 = {seq[2]}+{seq[3]} = {seq[4]}`; `u_6 = {seq[3]}+{seq[4]} = {seq[5]}`; `u_7 = {seq[4]}+{seq[5]} = {seq[6]}`."
    if variant == 8:
        m = (k % 3) + 1
        c_v = (k % 4) - 1
        lbl = f"y = {m}x {'+' if c_v >= 0 else '-'} {abs(c_v)}" if c_v != 0 else f"y = {m}x"
        pts = [(n_i, m * n_i + c_v, f"n={n_i}") for n_i in (1, 2, 3)]
        qd = q(
            f"Plot and interpret the sequence points `(n, u_n)` for `u_n = {m}n {'+' if c_v>=0 else '-'} {abs(c_v)}` shown on the coordinate grid. Find `u_{{12}}` and explain why the points are collinear.",
            diag_fn=D.linear_graph, diag_h=68,
            diag_kwargs={"xlim": (0, 5), "ylim": (-2, 14), "lines": ((m, c_v, lbl),), "points": pts},
            marks=marks,
        )
        u12 = m * 12 + c_v
        return qd, f"`u_{{12}} = {u12}` (constant rate `{m}` per step)", f"`u_{{12}} = {m}(12) + ({c_v}) = {u12}`; every `+1` increase in `n` adds constant `{m}`, giving a constant gradient."
    # Geometric sequence preview
    a0 = (k % 3) + 2
    r = [2, 3][k % 2]
    n_t = 5 + (k % 3)
    val = a0 * (r ** (n_t - 1))
    qd = q(
        f"Describe the term-to-term multiplier of the geometric pattern `{a0}, {a0*r}, {a0*r*r}, \u2026` and calculate its `{n_t}`-th term.",
        marks=marks,
    )
    return qd, f"Multiply by `{r}`; `u_{{{n_t}}} = {val}`", f"Common ratio `r = {r}`; `u_{{{n_t}}} = {a0} \u00d7 {r}^{n_t - 1} = {val}`."


def _ch08_item(k, marks=None):
    variant = k % 10
    k = (k // 10) * 131 + variant * 17 + 7
    if variant in (0, 1):
        a = (k % 5) + 2
        x_sol = (k % 9) + 2
        b = ((k * 3) % 8) + 1
        rhs = a * x_sol + b
        qd = q(
            f"The two-pan balance scale below models the linear equation `{a}x + {b} = {rhs}` in equilibrium. Solve for `x` by applying inverse operations to both pans and verify by substitution.",
            diag_fn=D.balance_scale, diag_h=62,
            diag_kwargs={"left_lbl": f"{a}x + {b}", "right_lbl": f"{rhs}"},
            marks=marks,
        )
        return qd, f"`x = {x_sol}`", f"Subtract `{b}` from both sides: `{a}x = {rhs - b}` [M1]; divide by `{a}`: `x = {x_sol}` [A1]. Check: `{a}({x_sol}) + {b} = {rhs}`."
    if variant in (2, 3):
        coef = (k % 6) + 2
        k_in = ((k * 2) % 9) + 2
        sign = "+" if k % 2 == 0 else "-"
        c_term = coef * k_in if sign == "+" else -coef * k_in
        qd = q(
            f"Use the rectangular area model below to expand `{coef}(x {sign} {k_in})` and then evaluate your expanded expression when `x = {(k % 5) + 4}`.",
            diag_fn=D.area_brackets, diag_h=58,
            diag_kwargs={"top_terms": ("x", f"{sign} {k_in}"), "side_terms": (f"{coef}",), "cells": ((f"{coef}x", f"{c_term:+d}"),)},
            marks=marks,
        )
        xv = (k % 5) + 4
        ev = coef * xv + c_term
        exp_s = f"{coef}x {'+' if c_term >= 0 else '-'} {abs(c_term)}"
        return qd, f"`{exp_s}`; value `= {ev}`", f"Distribute `{coef}` across both terms: `{exp_s}`; at `x = {xv}`, `{coef}({xv}) + ({c_term}) = {ev}`."
    if variant == 4:
        # Collect like terms
        a1, a2 = (k % 6) + 3, -((k % 4) + 1)
        b1, b2 = ((k * 3) % 7) + 2, -((k % 5) + 3)
        ca, cb = a1 + a2, b1 + b2
        qd = q(
            f"Simplify `{a1}m + {b1}n {a2:+d}m {b2:+d}n` by collecting like terms.",
            marks=marks,
        )
        res_s = f"{ca}m {'+' if cb >= 0 else '-'} {abs(cb)}n" if cb != 0 else f"{ca}m"
        return qd, f"`{res_s}`", f"Group `m`-terms `({a1}{a2:+d})m = {ca}m` and `n`-terms `({b1}{b2:+d})n = {cb}n` \u2192 `{res_s}`."
    if variant == 5:
        # Expand & simplify two single brackets
        a = (k % 4) + 2
        b = (k % 5) + 1
        c_v = (k % 3) + 2
        d = (k % 6) + 1
        cx = a + c_v
        cc = a * b - c_v * d
        qd = q(
            f"Expand and simplify `{a}(x + {b}) + {c_v}(x - {d})`.",
            marks=marks,
        )
        ans_s = f"{cx}x {'+' if cc >= 0 else '-'} {abs(cc)}" if cc != 0 else f"{cx}x"
        return qd, f"`{ans_s}`", f"`{a}x + {a*b} + {c_v}x - {c_v*d} = {ans_s}`."
    if variant == 6:
        # Fractional two-step equation (x + a)/b = c
        b = (k % 5) + 2
        c_v = ((k * 2) % 7) + 3
        a = (k % 8) - 3
        x_sol = b * c_v - a
        op_s = f"+ {a}" if a >= 0 else f"- {abs(a)}"
        qd = q(
            f"Solve the equation `(x {op_s}) / {b} = {c_v}`, showing both inverse steps.",
            marks=marks,
        )
        return qd, f"`x = {x_sol}`", f"Multiply both sides by `{b}`: `x {op_s} = {b*c_v}`; isolate `x = {b*c_v} - ({a}) = {x_sol}`."
    if variant == 7:
        # Formula substitution (physics / geometry)
        u = 4 + (k % 9)
        acc = (k % 4) + 2
        t = (k % 6) + 3
        s_val = u * t + Fraction(acc * t * t, 2)
        qd = q(
            f"Using the kinematics formula `s = ut + (1/2)at^2`, calculate displacement `s` when `u = {u} m/s`, `a = {acc} m/s^2`, and `t = {t} s`.",
            table_data=(["`u (m/s)`", "`a (m/s^2)`", "`t (s)`", "`s (m)`"], [[str(u), str(acc), str(t), "?"]]),
            marks=marks,
        )
        return qd, f"`s = {_fmt_frac(s_val)} m`", f"`s = ({u})({t}) + (1/2)({acc})({t}^2) = {u*t} + {_fmt_frac(Fraction(acc*t*t, 2))} = {_fmt_frac(s_val)} m`."
    if variant == 8:
        # Construct & solve perimeter equation
        x_v = (k % 8) + 4
        extra = (k % 5) + 2
        perim = 2 * (x_v + (x_v + extra))
        qd = q(
            f"A rectangle has width `w cm`, length `(w + {extra}) cm`, and perimeter `{perim} cm`. Form an algebraic equation in `w` and solve it to find both dimensions.",
            diag_fn=D.mensuration_shape, diag_h=60,
            diag_kwargs={"kind": "parallelogram", "dims": (f"w + {extra}", f"w", f"P = {perim}")},
            marks=marks,
        )
        return qd, f"`w = {x_v} cm`, length `= {x_v + extra} cm`", f"`2(w + w + {extra}) = {perim} \u21d2 4w + {2*extra} = {perim} \u21d2 4w = {perim - 2*extra} \u21d2 w = {x_v} cm`, length `= {x_v+extra} cm`."
    # Signed substitution into algebraic fraction
    p_v = -((k % 4) + 2)
    q_v = (k % 5) + 3
    num = p_v * p_v + 2 * q_v
    qd = q(
        f"Substitute `p = {p_v}` and `q = {q_v}` into `E = p^2 + 2q - pq` and evaluate `E`.",
        marks=marks,
    )
    val = num - p_v * q_v
    return qd, f"`E = {val}`", f"`p^2 = {p_v*p_v}`, `2q = {2*q_v}`, `-pq = -({p_v})({q_v}) = {-p_v*q_v}`; total `E = {val}`."


def _ch09_item(k, marks=None):
    variant = k % 10
    k = (k // 10) * 131 + variant * 17 + 7
    if variant == 0:
        a = 38 + (k * 7) % 105
        x_v = 180 - a
        qd = q(
            f"Find angle `x` adjacent to `{a}°` on the straight line in the figure below, stating the exact geometric reason.",
            diag_fn=D.angle_figure, diag_h=62,
            diag_kwargs={"mode": "line", "labels": (f"{a}\u00b0", "x"), "split_deg": min(140, max(40, x_v))},
            marks=marks,
        )
        return qd, f"`x = {x_v}\u00b0` (supplementary angles on a straight line)", f"Angles on a straight line sum to `180\u00b0`: `x = 180\u00b0 - {a}\u00b0 = {x_v}\u00b0`."
    if variant == 1:
        a = 44 + (k * 5) % 88
        supp = 180 - a
        qd = q(
            f"Two straight lines intersect in the figure below with one angle equal to `{a}\u00b0`. Find the vertically opposite angle `x` and the adjacent obtuse/acute angle `y`.",
            diag_fn=D.angle_figure, diag_h=62,
            diag_kwargs={"mode": "vert", "labels": (f"{a}\u00b0", "x")},
            marks=marks,
        )
        return qd, f"`x = {a}\u00b0`, `y = {supp}\u00b0`", f"Vertically opposite angles are equal (`x = {a}\u00b0`); adjacent angles on a straight line sum to `180\u00b0` (`y = {supp}\u00b0`)."
    if variant in (2, 3):
        a = 48 + (k * 6) % 76
        co_int = 180 - a
        qd = q(
            f"A transversal crosses two parallel rails in the diagram below, forming an interior angle of `{a}\u00b0`. Find the alternate interior angle `x` and the co-interior angle `z`, naming each parallel-line theorem.",
            diag_fn=D.angle_figure, diag_h=66,
            diag_kwargs={"mode": "parallel", "labels": (f"{a}\u00b0", "x")},
            marks=marks,
        )
        return qd, f"`x = {a}\u00b0` (alternate), `z = {co_int}\u00b0` (co-interior)", f"Alternate angles between parallel lines are equal (`x = {a}\u00b0`); co-interior angles sum to `180\u00b0` (`z = 180\u00b0 - {a}\u00b0 = {co_int}\u00b0`)."
    if variant == 4:
        a1 = 36 + (k * 5) % 52
        a2 = 42 + (k * 7) % 48
        ext = a1 + a2
        third = 180 - ext
        qd = q(
            f"In a triangle, two interior angles measure `{a1}\u00b0` and `{a2}\u00b0`. Calculate the third interior angle and the exterior angle adjacent to that third vertex.",
            diag_fn=D.angle_figure, diag_h=62,
            diag_kwargs={"mode": "ext_angle", "labels": (f"{a1}\u00b0", f"{a2}\u00b0", "ext")},
            marks=marks,
        )
        return qd, f"Interior `= {third}\u00b0`; Exterior `= {ext}\u00b0`", f"Interior sum `= 180\u00b0 \u21d2 {third}\u00b0`; exterior angle equals sum of opposite interior angles `{a1}\u00b0 + {a2}\u00b0 = {ext}\u00b0`."
    if variant == 5:
        # Isosceles triangle
        vertex = 24 + 4 * (k % 28)
        base_ang = (180 - vertex) // 2
        qd = q(
            f"An isosceles triangle has apex angle `{vertex}\u00b0` between its two equal sides. Find each base angle.",
            marks=marks,
        )
        return qd, f"`{base_ang}\u00b0`", f"Base angles are equal: `(180\u00b0 - {vertex}\u00b0) \u00f7 2 = {180 - vertex}\u00b0 \u00f7 2 = {base_ang}\u00b0`."
    if variant == 6:
        n_sides = [5, 6, 8, 9, 10, 12, 15, 18, 20, 24][k % 10]
        sum_int = (n_sides - 2) * 180
        each_int = Fraction(sum_int, n_sides)
        each_ext = Fraction(360, n_sides)
        qd = q(
            f"For a regular `{n_sides}`-sided polygon, calculate the sum of all interior angles, one exterior angle, and one interior angle.",
            table_data=(["Sides `n`", "Interior Sum `(n-2)\u00d7180\u00b0`", "Each Exterior", "Each Interior"], [[str(n_sides), "?", "?", "?"]]),
            marks=marks,
        )
        return qd, f"Sum `{sum_int}\u00b0`, Ext `{float(each_ext):g}\u00b0`, Int `{float(each_int):g}\u00b0`", f"Sum `= ({n_sides}-2)\u00d7180\u00b0 = {sum_int}\u00b0`; exterior `= 360\u00b0/{n_sides} = {float(each_ext):g}\u00b0`; interior `= 180\u00b0 - {float(each_ext):g}\u00b0 = {float(each_int):g}\u00b0`."
    if variant == 7:
        # Algebraic angles on straight line or right angle
        x_v = 12 + (k % 18)
        c1, c2 = 2, 3
        const = 180 - (c1 + c2) * x_v
        qd = q(
            f"Two supplementary angles on a straight line measure `({c1}x)\u00b0` and `({c2}x {'+' if const>=0 else '-'} {abs(const)})\u00b0`. Form an equation to find `x` and state both angles.",
            marks=marks,
        )
        return qd, f"`x = {x_v}`; angles `{c1*x_v}\u00b0` and `{180 - c1*x_v}\u00b0`", f"`{c1}x + {c2}x + ({const}) = 180 \u21d2 5x = {180 - const} \u21d2 x = {x_v}`; angles `{c1*x_v}\u00b0` and `{180 - c1*x_v}\u00b0`."
    if variant == 8:
        seg_len = 6 + 2 * (k % 8)
        half = seg_len // 2
        qd = q(
            f"The compass-and-straightedge construction below shows the perpendicular bisector of segment `AB` of length `{seg_len} cm` intersecting `AB` at `M`. State `AM`, angle `PMA` (for any point `P` on the bisector), and explain why `PA = PB`.",
            diag_fn=D.compass_construction, diag_h=68,
            diag_kwargs={"kind": "bisector"},
            marks=marks,
        )
        return qd, f"`AM = {half} cm`, `\u2220PMA = 90\u00b0`, `PA = PB` (equidistant locus)", f"`M` is the midpoint (`AM = {seg_len}/2 = {half} cm`), the bisector meets `AB` at `90\u00b0`, and `\u25b3PMA \u2245 \u25b3PMB` (SAS) so `PA = PB`."
    #Angles around a point
    a1 = 85 + (k * 7) % 60
    a2 = 95 + (k * 5) % 55
    a3 = 65 + (k * 3) % 45
    a4 = 360 - (a1 + a2 + a3)
    qd = q(
        f"Four rays meet at a point `O`, forming angles of `{a1}\u00b0`, `{a2}\u00b0`, `{a3}\u00b0`, and `w`. Calculate `w`.",
        marks=marks,
    )
    return qd, f"`w = {a4}\u00b0`", f"Angles around a point sum to `360\u00b0`: `w = 360\u00b0 - ({a1} + {a2} + {a3})\u00b0 = {a4}\u00b0`."


def _ch10_item(k, marks=None):
    variant = k % 10
    k = (k // 10) * 131 + variant * 17 + 7
    if variant in (0, 1):
        ax = -((k % 4) + 1)
        ay = (k % 3) + 1
        w = (k % 3) + 2
        h = ((k * 2) % 3) + 2
        pts_poly = [(ax, ay), (ax + w, ay), (ax + w, ay - h), (ax, ay - h)]
        area = w * h
        perim = 2 * (w + h)
        qd = q(
            f"Rectangle `ABCD` is plotted on the 4-quadrant Cartesian plane with vertices `{pts_poly[0]}, {pts_poly[1]}, {pts_poly[2]}, {pts_poly[3]}`. Calculate its perimeter, area, and the coordinates of `A` after reflection in the `y`-axis.",
            diag_fn=D.coord_grid, diag_h=72,
            diag_kwargs={"xlim": (-5, 5), "ylim": (-4, 4), "polygon_pts": pts_poly, "points": [(ax, ay, "A"), (-ax, ay, "A'")], "mirror_axis": "y"},
            marks=marks,
        )
        return qd, f"Perimeter `= {perim}`, Area `= {area}`, `A' = ({-ax}, {ay})`", f"Width `= {w}`, height `= {h}` \u2192 `P = 2({w}+{h}) = {perim}`, `A = {w}\u00d7{h} = {area}`; reflecting `(x,y)` in `y`-axis gives `(-x,y) = ({-ax},{ay})`."
    if variant == 2:
        W = 10 + (k % 9)
        H = 7 + (k % 7)
        w1 = 4 + (k % 4)
        h1 = 3 + (k % 3)
        area = W * h1 + w1 * (H - h1)
        perim = 2 * (W + H)
        qd = q(
            f"Calculate both the total area and the outer perimeter of the compound L-shaped courtyard with outer width `{W} m`, outer height `{H} m`, left arm width `{w1} m`, and bottom strip height `{h1} m`.",
            diag_fn=D.mensuration_shape, diag_h=68,
            diag_kwargs={"kind": "L_shape", "dims": (f"{W} m", f"{H} m", f"{w1} m", f"{h1} m")},
            marks=marks,
        )
        return qd, f"Area `= {area} m^2`, Perimeter `= {perim} m`", f"Split into `{W}\u00d7{h1} = {W*h1}` and `{w1}\u00d7({H}-{h1}) = {w1*(H-h1)}` \u2192 Area `= {area} m^2`; orthogonal L-perimeter `= 2({W}+{H}) = {perim} m`."
    if variant == 3:
        base = 8 + 2 * (k % 9)
        ht = 5 + (k % 8)
        sl = ht + 2
        area = base * ht
        perim = 2 * (base + sl)
        qd = q(
            f"A parallelogram floor tile has base `{base} cm`, perpendicular height `{ht} cm`, and slant side `{sl} cm`. Find its area and its perimeter, explaining clearly which length is used in each.",
            diag_fn=D.mensuration_shape, diag_h=62,
            diag_kwargs={"kind": "parallelogram", "dims": (f"{base} cm", f"{ht} cm", f"{sl} cm")},
            marks=marks,
        )
        return qd, f"Area `= {area} cm^2`, Perimeter `= {perim} cm`", f"Area uses perpendicular height: `{base} \u00d7 {ht} = {area} cm^2`; perimeter uses slant edge: `2({base} + {sl}) = {perim} cm`."
    if variant == 4:
        base = 6 + 2 * (k % 10)
        ht = 4 + 2 * ((k * 2) % 7)
        area = (base * ht) // 2
        qd = q(
            f"A triangular sail has base `{base} m` and perpendicular altitude `{ht} m`. Calculate its area.",
            diag_fn=D.mensuration_shape, diag_h=60,
            diag_kwargs={"kind": "triangle", "dims": (f"{base} m", f"{ht} m")},
            marks=marks,
        )
        return qd, f"`{area} m^2`", f"`A = (1/2) \u00d7 b \u00d7 h = (1/2) \u00d7 {base} \u00d7 {ht} = {area} m^2`."
    if variant in (5, 6):
        ln = 5 + (k % 7)
        w = 3 + ((k * 2) % 5)
        h = 2 + ((k * 3) % 5)
        sa = 2 * (ln * w + ln * h + w * h)
        vol = ln * w * h
        qd = q(
            f"A rectangular rainwater tank has length `{ln} m`, width `{w} m`, and height `{h} m`. Calculate its total external surface area and its volume (in `m^3` and litres).",
            diag_fn=D.mensuration_shape, diag_h=64,
            diag_kwargs={"kind": "net_cuboid", "dims": (f"{ln}m", f"{w}m", f"{h}m")},
            marks=marks,
        )
        return qd, f"`SA = {sa} m^2`, `V = {vol} m^3 = {vol*1000:,} L`", f"`SA = 2({ln}\u00d7{w} + {ln}\u00d7{h} + {w}\u00d7{h}) = {sa} m^2`; `V = {ln}\u00d7{w}\u00d7{h} = {vol} m^3 = {vol*1000:,} L`."
    if variant == 7:
        b = 6 + 2 * (k % 6)
        ht = 4 + 2 * (k % 4)
        length = 9 + (k % 8)
        cross = (b * ht) // 2
        vol = cross * length
        qd = q(
            f"A triangular-prism roof beam has a triangular cross-section of base `{b} cm` and height `{ht} cm`, extruded along a length of `{length} cm`. Find its volume.",
            diag_fn=D.mensuration_shape, diag_h=64,
            diag_kwargs={"kind": "tri_prism", "dims": (f"{b} cm", f"{ht} cm", f"{length} cm")},
            marks=marks,
        )
        return qd, f"`{vol} cm^3`", f"`A_{{cross}} = (1/2)({b})({ht}) = {cross} cm^2`; `V = A_{{cross}} \u00d7 L = {cross} \u00d7 {length} = {vol} cm^3`."
    if variant == 8:
        # Symmetry of regular polygons / shapes
        shapes = [
            ("regular pentagon", 5, 5), ("regular hexagon", 6, 6), ("non-square rectangle", 2, 2),
            ("non-square rhombus", 2, 2), ("equilateral triangle", 3, 3), ("regular octagon", 8, 8),
            ("isosceles trapezium", 1, 1), ("general parallelogram", 0, 2),
        ]
        sname, lines_s, rot_s = shapes[k % len(shapes)]
        qd = q(
            f"For a **{sname}** of side scale `{k % 29 + 3} cm`, state the number of lines of reflection symmetry and the order of rotational symmetry.",
            marks=marks,
        )
        return qd, f"`{lines_s}` lines; rotational order `{rot_s}`", f"A {sname} maps onto itself across `{lines_s}` mirror axes and `{rot_s}` times in a full `360\u00b0` turn."
    # Midpoint / quadrant reasoning
    x1, y1 = -((k % 6) + 2), (k % 5) + 2
    x2, y2 = (k % 6) + 4, -((k % 5) + 4)
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    qd = q(
        f"State the quadrants containing `P({x1}, {y1})` and `Q({x2}, {y2})`, and find the coordinates of their midpoint `M`.",
        marks=marks,
    )
    return qd, f"`P` in QII, `Q` in QIV; `M = ({mx:g}, {my:g})`", f"`P(-,+)` lies in Quadrant II, `Q(+,-)` lies in Quadrant IV; `M = (({x1}+{x2})/2, ({y1}+{y2})/2) = ({mx:g}, {my:g})`."


def _ch11_item(k, marks=None):
    variant = k % 10
    k = (k // 10) * 131 + variant * 17 + 7
    city = CITIES[k % len(CITIES)]
    if variant in (0, 1):
        only_a = 6 + (k % 11)
        both = 3 + ((k * 2) % 8)
        only_b = 5 + ((k * 3) % 10)
        out = 2 + (k % 6)
        tot = only_a + both + only_b + out
        union_v = only_a + both + only_b
        qd = q(
            f"The Venn diagram below summarizes `{tot}` students in {city} surveyed on Coding Club (`C`) and Robotics (`R`). Find `n(C)`, `n(C \u2229 R)`, `n(C \u222a R)`, and `n((C \u222a R)')`.",
            diag_fn=D.venn2, diag_h=68,
            diag_kwargs={"label_a": "C", "label_b": "R", "only_a": str(only_a), "both": str(both), "only_b": str(only_b), "outside": str(out), "u_label": f"U ({tot})"},
            marks=marks,
        )
        return qd, f"`n(C)={only_a+both}`, `n(C\u2229R)={both}`, `n(C\u222aR)={union_v}`, `n((C\u222aR)')={out}`", f"`n(C) = {only_a}+{both} = {only_a+both}`; intersection `= {both}`; union `= {only_a}+{both}+{only_b} = {union_v}`; outside `= {out}`."
    if variant == 2:
        # Inclusion-exclusion missing intersection
        na = 18 + (k % 12)
        nb = 15 + ((k * 2) % 11)
        both = 5 + (k % 7)
        out = 3 + (k % 5)
        tot = na + nb - both + out
        qd = q(
            f"In a group of `{tot}` learners, `{na}` play football (`F`), `{nb}` play basketball (`B`), and `{out}` play neither. Use inclusion\u2013exclusion to find `n(F \u2229 B)`.",
            marks=marks,
        )
        return qd, f"`n(F \u2229 B) = {both}`", f"`n(F \u222a B) = {tot} - {out} = {tot - out}`; `n(F \u2229 B) = n(F) + n(B) - n(F \u222a B) = {na} + {nb} - {tot - out} = {both}`."
    if variant == 3:
        v1 = 8 + (k % 6)
        v2 = 11 + ((k * 2) % 6)
        v3 = 6 + ((k * 3) % 7)
        v4 = 9 + (k % 5)
        tot = v1 + v2 + v3 + v4
        mean_v = Fraction(tot, 4)
        qd = q(
            f"The bar chart below shows books borrowed across four genres in {city} Library (`Sci = {v1}`, `Fic = {v2}`, `Hist = {v3}`, `Art = {v4}`). Find the total borrowings, the mode genre, and the mean per genre.",
            diag_fn=D.bar_chart, diag_h=68,
            diag_kwargs={"cats": ("Sci", "Fic", "Hist", "Art"), "vals": (v1, v2, v3, v4), "y_max": 20, "y_step": 5},
            marks=marks,
        )
        modes = [g for g, v in zip(("Sci", "Fic", "Hist", "Art"), (v1, v2, v3, v4)) if v == max(v1, v2, v3, v4)]
        return qd, f"Total `= {tot}`, Mode `= {'/'.join(modes)}`, Mean `= {float(mean_v):g}`", f"Sum `= {v1}+{v2}+{v3}+{v4} = {tot}`; highest bar is `{'/'.join(modes)}`; mean `= {tot}/4 = {float(mean_v):g}`."
    if variant == 4:
        c0, c1, c2, c3, c4 = 2, 3 + (k % 4), 5 + ((k * 2) % 4), 3 + (k % 3), 2
        data = [0]*c0 + [1]*c1 + [2]*c2 + [3]*c3 + [4]*c4
        n_tot = len(data)
        s_tot = sum(data)
        med = (data[(n_tot - 1)//2] + data[n_tot//2]) / 2
        qd = q(
            f"From the dot plot below showing goals scored per match (counts `{c0}, {c1}, {c2}, {c3}, {c4}` for `0–4` goals), determine the number of matches `n`, the mode, the median, and the exact mean.",
            diag_fn=D.dot_plot, diag_h=62,
            diag_kwargs={"data_counts": ((0, c0), (1, c1), (2, c2), (3, c3), (4, c4)), "axis_label": "Goals Scored"},
            marks=marks,
        )
        mean_f = Fraction(s_tot, n_tot)
        return qd, f"`n={n_tot}`, Mode `= 2`, Median `= {med:g}`, Mean `= {_fmt_frac(mean_f)}` (`{float(mean_f):.2f}`)", f"Count dots `n = {n_tot}`; sum `= {s_tot}` \u2192 mean `= {_fmt_frac(mean_f)}`; middle value(s) give median `{med:g}`."
    if variant == 5:
        # Mean, median, mode, range of 7 integers
        base = 10 + (k % 15)
        arr = sorted([base, base + 2, base + 2, base + 5, base + 7, base + 8, base + 11])
        mean_v = sum(arr) // 7
        med_v = arr[3]
        rng_v = arr[-1] - arr[0]
        qd = q(
            f"Calculate the mean, median, mode, and range of the dataset `{', '.join(map(str, arr))}`.",
            marks=marks,
        )
        return qd, f"Mean `= {mean_v}`, Median `= {med_v}`, Mode `= {base+2}`, Range `= {rng_v}`", f"Sum `= {sum(arr)}`, `{sum(arr)}/7 = {mean_v}`; 4th value `= {med_v}`; repeated value `= {base+2}`; `{arr[-1]} - {arr[0]} = {rng_v}`."
    if variant == 6:
        # Reverse mean problem
        n_prev = 4
        m_prev = 14 + (k % 12)
        m_new = m_prev + 2
        fifth = 5 * m_new - 4 * m_prev
        qd = q(
            f"The mean score of `4` quizzes is `{m_prev}`. What score must be achieved on the `5`th quiz to raise the overall mean to `{m_new}`?",
            marks=marks,
        )
        return qd, f"`{fifth}`", f"Original total `= 4 \u00d7 {m_prev} = {4*m_prev}`; required 5-quiz total `= 5 \u00d7 {m_new} = {5*m_new}`; 5th score `= {5*m_new} - {4*m_prev} = {fifth}`."
    if variant == 7:
        # Pie chart angle -> frequency
        tot_n = 72
        ang = [60, 75, 90, 105, 120, 135, 150][k % 7]
        freq = (ang * tot_n) // 360
        qd = q(
            f"In a survey of `{tot_n}` commuters in {city}, the Cycling sector has central angle `{ang}\u00b0`. Calculate how many commuters cycle.",
            diag_fn=D.pie_chart, diag_h=64,
            diag_kwargs={"slices": (("Cycle", ang), ("Bus", 140), ("Walk", 220 - ang if 220 - ang > 20 else 70))},
            marks=marks,
        )
        return qd, f"`{freq}` commuters", f"`({ang}\u00b0 / 360\u00b0) \u00d7 {tot_n} = {freq}` commuters."
    if variant == 8:
        # Set operations on explicit finite universal set
        top_u = 10 + (k % 5)
        U = set(range(1, top_u + 1))
        A = {x for x in U if x % 2 == 0}
        B = {x for x in U if x % 3 == 0}
        inter = sorted(A & B)
        comp_u = sorted(U - (A | B))
        qd = q(
            f"Let `U = {{1, 2, \u2026, {top_u}}}`, `A = {{even numbers in U}}`, and `B = {{multiples of 3 in U}}`. List the elements of `A \u2229 B` and `(A \u222a B)'`.",
            marks=marks,
        )
        return qd, f"`A \u2229 B = {{{', '.join(map(str, inter))}}}`, `(A \u222a B)' = {{{', '.join(map(str, comp_u))}}}`", f"Multiples of `6` give `A \u2229 B = {{{', '.join(map(str, inter))}}}`; numbers coprime to `6` in `U` give `(A \u222a B)' = {{{', '.join(map(str, comp_u))}}}`."
    # Misleading truncated vertical axis critique
    y0 = 50 + 5 * (k % 6)
    va, vb = y0 + 4, y0 + 8
    ratio_true = Fraction(vb, va)
    qd = q(
        f"A promotional bar graph starts its vertical axis at `{y0}` instead of `0`, making Brand B (`{vb}`) look twice as tall as Brand A (`{va}`). Calculate the true ratio `Brand B : Brand A` and explain why truncating the axis misleads readers.",
        table_data=(["Brand", "True Value", "Bar Height Above Baseline"], [["Brand A", str(va), str(va - y0)], ["Brand B", str(vb), str(vb - y0)]]),
        marks=marks,
    )
    return qd, f"True ratio `{vb}:{va}` (`{float(ratio_true):.2f}\u00d7`, not `2\u00d7`)", f"Bar heights `{vb-y0}` vs `{va-y0}` are `2:1`, exaggerating the true ratio `{vb}/{va} \u2248 {float(ratio_true):.2f}` because `0` was omitted."


def _ch12_item(k, marks=None):
    variant = k % 10
    k = (k // 10) * 131 + variant * 17 + 7
    city = CITIES[k % len(CITIES)]
    if variant in (0, 1):
        n_sec = [6, 8][k % 2]
        a_cnt = (k % (n_sec - 3)) + 2
        b_cnt = n_sec - a_cnt - 1
        secs = tuple(["A"] * a_cnt + ["B"] * b_cnt + ["C"])
        pa = Fraction(a_cnt, n_sec)
        p_not_a = 1 - pa
        qd = q(
            f"A fair game spinner is divided into `{n_sec}` equal sectors `{secs}`. Find `P(A)`, `P(C)`, and `P(A')` in simplest fraction form.",
            diag_fn=D.spinner, diag_h=68,
            diag_kwargs={"sectors": secs},
            marks=marks,
        )
        return qd, f"`P(A) = {_fmt_frac(pa)}`, `P(C) = 1/{n_sec}`, `P(A') = {_fmt_frac(p_not_a)}`", f"`{a_cnt}` of `{n_sec}` equal sectors are `A` \u2192 `P(A) = {_fmt_frac(pa)}`; `P(C) = 1/{n_sec}`; complement `P(A') = 1 - {_fmt_frac(pa)} = {_fmt_frac(p_not_a)}`."
    if variant == 2:
        p_num = (k % 7) + 1
        p_val = round(p_num / 8, 3)
        qd = q(
            f"Event `E_{{{k}}}` has probability `P(E_{{{k}}}) = {p_num}/8 = {p_val:g}`. Mark `P(E_{{{k}}})` and its complement `P(E_{{{k}}}')` on the `[0, 1]` Probability Scale and describe `E_{{{k}}}` in words.",
            diag_fn=D.prob_scale, diag_h=54,
            diag_kwargs={"events": ((f"E={p_num}/8", p_num / 8), (f"E'={8-p_num}/8", (8 - p_num) / 8))},
            marks=marks,
        )
        word = "even chance" if p_num == 4 else ("unlikely" if p_num < 4 else "likely")
        return qd, f"`P(E') = {8-p_num}/8`; `{word}`", f"`P(E') = 1 - {p_num}/8 = {8-p_num}/8`; since `{p_num}/8` is {'= 1/2' if p_num==4 else ('< 1/2' if p_num<4 else '> 1/2')}, `E` is {word}."
    if variant == 3:
        r = 4 + (k % 7)
        b = 3 + ((k * 2) % 6)
        g = 2 + ((k * 3) % 5)
        tot = r + b + g
        pr = Fraction(r, tot)
        p_not_g = Fraction(r + b, tot)
        qd = q(
            f"An opaque bag contains `{r}` red, `{b}` blue, and `{g}` green counters. One counter is drawn at random. Find `P(red)` and `P(not green)`.",
            marks=marks,
        )
        return qd, f"`P(red) = {_fmt_frac(pr)}`, `P(not green) = {_fmt_frac(p_not_g)}`", f"Total `n(S) = {r}+{b}+{g} = {tot}`; `P(red) = {r}/{tot} = {_fmt_frac(pr)}`; `P(not green) = ({r}+{b})/{tot} = {_fmt_frac(p_not_g)}`."
    if variant == 4:
        # Relative frequency & expected count
        trials = 50 * ((k % 4) + 2)
        hits = int(trials * 0.3) + (k % 9)
        rf = Fraction(hits, trials)
        future = 400 + 100 * (k % 5)
        exp_c = rf * future
        qd = q(
            f"In `{trials}` spins of a biased carnival wheel in {city}, sector Gold appeared `{hits}` times. Calculate the experimental relative frequency of Gold and estimate how many times Gold will appear in `{future}` future spins.",
            diag_fn=D.rel_freq_graph, diag_h=64,
            diag_kwargs={"trials": (20, 40, 60, 80, 100), "freqs": (0.45, 0.38, round(float(rf)+0.03, 2), round(float(rf)-0.01, 2), round(float(rf), 2)), "target": round(float(rf), 2)},
            marks=marks,
        )
        return qd, f"Rel. freq `= {_fmt_frac(rf)}` (`{float(rf):.3f}`); Expected `\u2248 {float(exp_c):g}`", f"`RF = {hits}/{trials} = {_fmt_frac(rf)}`; expected hits in `{future}` spins `= ({_fmt_frac(rf)}) \u00d7 {future} = {float(exp_c):g}`."
    if variant == 5:
        # Two-way table probability
        a11 = 8 + (k % 7)
        a12 = 6 + ((k * 2) % 6)
        a21 = 5 + ((k * 3) % 7)
        a22 = 7 + (k % 5)
        tot = a11 + a12 + a21 + a22
        p_both = Fraction(a11, tot)
        p_row1 = Fraction(a11 + a12, tot)
        qd = q(
            f"The two-way contingency table below classifies `{tot}` eco-club members by Grade and Workshop choice. If one member is chosen at random, find `P(MYP 1 and Solar)` and `P(MYP 1)`.",
            table_data=(["Group", "Solar", "Hydro", "Total"], [["MYP 1", str(a11), str(a12), str(a11+a12)], ["MYP 2", str(a21), str(a22), str(a21+a22)], ["Total", str(a11+a21), str(a12+a22), str(tot)]]),
            marks=marks,
        )
        return qd, f"`P(MYP 1 \u2229 Solar) = {_fmt_frac(p_both)}`, `P(MYP 1) = {_fmt_frac(p_row1)}`", f"`n(S) = {tot}`; `P(MYP 1 \u2229 Solar) = {a11}/{tot} = {_fmt_frac(p_both)}`; `P(MYP 1) = {a11+a12}/{tot} = {_fmt_frac(p_row1)}`."
    if variant == 6:
        # Venn probability
        oa = 7 + (k % 8)
        bo = 4 + (k % 5)
        ob = 6 + ((k * 2) % 7)
        ou = 3 + (k % 4)
        tot = oa + bo + ob + ou
        p_int = Fraction(bo, tot)
        p_uni = Fraction(oa + bo + ob, tot)
        qd = q(
            f"A student is picked at random from `{tot}` students (`{oa}` in `A` only, `{bo}` in both, `{ob}` in `B` only) in the Venn diagram below. Find `P(A \u2229 B)` and `P(A \u222a B)` in simplest form.",
            diag_fn=D.venn2, diag_h=64,
            diag_kwargs={"label_a": "A", "label_b": "B", "only_a": str(oa), "both": str(bo), "only_b": str(ob), "outside": str(ou), "u_label": f"U={tot}"},
            marks=marks,
        )
        return qd, f"`P(A\u2229B) = {_fmt_frac(p_int)}`, `P(A\u222aB) = {_fmt_frac(p_uni)}`", f"`P(A\u2229B) = {bo}/{tot} = {_fmt_frac(p_int)}`; `P(A\u222aB) = ({oa}+{bo}+{ob})/{tot} = {_fmt_frac(p_uni)}`."
    if variant == 7:
        # Exhaustive mutually exclusive outcomes summing to 1
        p1 = round(0.15 + 0.05 * (k % 4), 2)
        p2 = round(0.25 + 0.05 * ((k * 2) % 4), 2)
        p3 = round(1.0 - p1 - p2, 2)
        n_games = 200
        exp3 = int(round(p3 * n_games))
        qd = q(
            f"A board game token can land on **Advance** (`P = {p1}`), **Hold** (`P = {p2}`), or **Bonus** (`P = x`). Find `x` and the expected number of **Bonus** landings in `{n_games}` turns.",
            marks=marks,
        )
        return qd, f"`x = {p3:g}`; Expected `= {exp3}`", f"Exhaustive probabilities sum to `1`: `x = 1 - ({p1} + {p2}) = {p3:g}`; `{n_games} \u00d7 {p3:g} = {exp3}`."
    if variant == 8:
        # Number-card sample space (primes / factors)
        top_c = 12 + (k % 13)
        primes = [x for x in range(2, top_c + 1) if all(x % d != 0 for d in range(2, int(math.isqrt(x)) + 1))]
        pr = Fraction(len(primes), top_c)
        qd = q(
            f"Cards numbered `1` to `{top_c}` are shuffled and one card is drawn at random. Find `P(prime number)` in lowest terms.",
            marks=marks,
        )
        return qd, f"`{_fmt_frac(pr)}` (`{len(primes)}/{top_c}`)", f"Primes in `1..{top_c}` are `{primes}` (`{len(primes)}` cards, noting `1` is not prime) \u2192 `{len(primes)}/{top_c} = {_fmt_frac(pr)}`."
    # Fairness evaluation of carnival game
    win_sectors = 2
    tot_sectors = [6, 8, 10][k % 3]
    ticket = 3
    prize = [6, 9, 12][k % 3]
    n_pl = tot_sectors * 10
    rev = n_pl * ticket
    pay = (n_pl * win_sectors // tot_sectors) * prize
    net = rev - pay
    qd = q(
        f"A charity fair booth charges `${ticket}` per spin on a fair `{tot_sectors}`-sector wheel with `{win_sectors}` winning sectors paying `${prize}` each. Over `{n_pl}` players, find the expected charity surplus and state whether the game is mathematically fair.",
        marks=marks,
    )
    fair_s = "Fair (zero surplus)" if net == 0 else (f"Unfair in charity's favour (+${net})" if net > 0 else f"Unfair in player's favour (${net})")
    return qd, f"Net `${net}` ({fair_s})", f"Revenue `= {n_pl}\u00d7${ticket} = ${rev}`; expected wins `= {n_pl}\u00d7({win_sectors}/{tot_sectors}) = {n_pl*win_sectors//tot_sectors}`, payout `= ${pay}`; surplus `= ${net}`."


from qgen_myp1_enriched import (
    gen_extra_ch01, gen_extra_ch05, gen_extra_ch07,
    gen_ch10, gen_ch11, gen_ch12, gen_ch13,
    make_crit_b_split, make_crit_d_split,
)


def _blend(base_fn, extra_fn):
    def _fn(k, marks=None):
        return extra_fn(k, marks=marks) if (k % 5 == 4) else base_fn(k, marks=marks)
    return _fn


CH_GEN_MAP = {
    1: _blend(_ch01_item, gen_extra_ch01),
    2: _ch02_item,
    3: _ch03_item,
    4: _ch04_item,
    5: _blend(_ch05_item, gen_extra_ch05),
    6: _ch06_item,
    7: _blend(_ch07_item, gen_extra_ch07),
    8: _ch08_item,
    9: _ch09_item,
    10: gen_ch10,
    11: gen_ch11,
    12: gen_ch12,
    13: gen_ch13,
    14: _ch12_item,
}


# =====================================================================
# DEDICATED CRITERION B INVESTIGATIONS, CRITERION C, CRITERION D & eASSESSMENT
# =====================================================================

def _make_crit_b(ch):
    """Two full multi-part Criterion B pattern investigations per chapter with tables/diagrams & full solutions."""
    if ch in (10, 11, 12, 13):
        return make_crit_b_split(ch)
    if ch == 14:
        ch = 12
    if ch == 1:
        q1 = q(
            "**Investigation B1 \u2014 Palindromic Place-Value Differences:** Choose two-digit numbers `AB` (`10A + B` with `A > B`) and subtract their digit-reversals `BA` (`10B + A`).\n"
            "(a) Complete the missing entries in the table for `52 - 25`, `71 - 17`, `83 - 38`, and `94 - 49`.\n"
            "(b) Describe the numerical pattern linking the difference `(AB - BA)` to the digit gap `(A - B)`.\n"
            "(c) State a general algebraic rule for `AB - BA` in terms of `A` and `B`.\n"
            "(d) Verify your rule on a new pair `82 - 28` and prove algebraically why every such difference is a multiple of `9`.",
            table_data=(["Number `AB`", "Reversal `BA`", "`A - B`", "Difference `AB - BA`"],
                        [["52", "25", "3", "27"], ["71", "17", "6", "?"], ["83", "38", "5", "?"], ["94", "49", "5", "?"]]),
        )
        s1 = "`71-17=54`, `83-38=45`, `94-49=45` [B-i]; pattern: difference is `9` times `(A-B)` [B-ii]; rule `AB - BA = 9(A - B)`; check `82-28=54=9(6)`; proof `(10A+B)-(10B+A) = 9A-9B = 9(A-B)` [B-iii]."
        q2 = q(
            "**Investigation B2 \u2014 Powers of Ten Minus One:** Calculate `10^1 - 1`, `10^2 - 1`, `10^3 - 1`, and `10^4 - 1`.\n"
            "(a) Record the four results, the number of `9`s in each, and the digit sum of each result.\n"
            "(b) Predict the number of digits and the digit sum of `10^n - 1` for any positive integer `n`.\n"
            "(c) Verify your formula for `n = 6` and explain using place-value regrouping why subtracting `1` from `10^n` always produces `n` nines.",
            diag_fn=D.place_value_chart, diag_h=58, diag_kwargs={"digits": (0, 9, 9, 9), "title": "10^3 - 1 = 999"},
        )
        s2 = "Values `9, 99, 999, 9999` with digit sums `9, 18, 27, 36`; general rule: `10^n - 1` has `n` nines and digit sum `9n`; for `n=6`, `999,999` has digit sum `54 = 9\u00d76`; regrouping `10^n` cascades across all `n` columns."
        return [(q1, "`9(A - B)`", s1), (q2, "Digit sum `= 9n`", s2)]

    # Parameterised rigorous Criterion B investigations tailored to chapters 2..12
    b_specs = {
        2: (
            ("Signed Consecutive Alternating Sums", "Evaluate `S_n = 1 - 2 + 3 - 4 + \u2026` up to `n` terms for `n = 1, 2, 3, 4, 5, 6`.",
             (["`n`", "1", "2", "3", "4", "5", "6"], [["`S_n`", "1", "-1", "2", "-2", "?", "?"]]),
             "`S_5 = 3, S_6 = -3`; for even `n = 2k`, `S_{2k} = -k = -n/2`",
             "Each consecutive pair `(2m-1) - 2m = -1`, so `k` pairs sum to `-k`; for odd `n = 2k-1`, `S_n = (n+1)/2`."),
            ("Products of Negatives Along Chains", "Investigate `P_n = (-2)^n` for `n = 1, 2, 3, 4, 5` on a directed scale.",
             (["`n`", "1", "2", "3", "4", "5"], [["`(-2)^n`", "-2", "+4", "-8", "?", "?"]]),
             "`P_4 = +16, P_5 = -32`; sign is `(-1)^n` and magnitude is `2^n`",
             "Even `n` pairs all negative factors into positives (`+2^n`); odd `n` leaves one unpaired negative (`-2^n`)."),
        ),
        3: (
            ("Sums of Consecutive Odd Numbers", "Compute `1`, `1+3`, `1+3+5`, `1+3+5+7`, and `1+3+5+7+9` using L-shaped gnomon layers.",
             (["Terms `n`", "1", "2", "3", "4", "5"], [["Sum", "1", "4", "9", "?", "?"]]),
             "Sum of first `n` odd integers `= n^2` (`16` and `25`)",
             "Adding the `(n+1)`-th odd number `(2n+1)` borders an `n\u00d7n` square with `n + n + 1` unit tiles to form `(n+1)^2`."),
            ("Last Digits of Powers `3^n`", "Tabulate `3^n` and its units digit for `n = 1, 2, 3, 4, 5, 6, 7, 8`.",
             (["`n`", "1", "2", "3", "4", "5", "6"], [["Units digit of `3^n`", "3", "9", "7", "1", "?", "?"]]),
             "Cycle `3, 9, 7, 1` of period `4`; units digit of `3^{50}` is `9`",
             "`50 = 4(12) + 2`, so `3^{50}` shares the units digit of `3^2 = 9` because `3^4 = 81 \u2261 1 (mod 10)`."),
        ),
        4: (
            ("Numbers with Exactly Three Factors", "Count all positive factors of every integer from `2` to `25` and isolate those with **exactly `3`** factors.",
             (["Integer", "4", "9", "16", "25", "49"], [["Factors", "1,2,4", "1,3,9", "?", "?", "?"]]),
             "Only squares of prime numbers `p^2` have exactly `3` factors (`{1, p, p^2}`)",
             "By the divisor formula, `d(n) = 3` (prime) forces `n = p^{3-1} = p^2` for prime `p`; e.g., `16 = 2^4` has `5` factors, not `3`!"),
            ("HCF and LCM of Consecutive Integers", "Calculate `HCF(n, n+1)` and `LCM(n, n+1)` for `n = 3, 4, 5, 6, 7`.",
             (["`n, n+1`", "3, 4", "4, 5", "5, 6", "6, 7"], [["`HCF` / `LCM`", "1 / 12", "1 / 20", "? / ?", "? / ?"]]),
             "`HCF(n, n+1) = 1` and `LCM(n, n+1) = n(n+1)` for all integers `n \u2265 1`",
             "Any common divisor `d` of `n` and `n+1` divides `(n+1) - n = 1`, so `d = 1`, hence `LCM = n(n+1)/1 = n(n+1)`."),
        ),
        5: (
            ("Unit-Fraction Telescoping Sums", "Evaluate `S_n = 1/(1\u00d72) + 1/(2\u00d73) + \u2026 + 1/(n(n+1))` for `n = 1, 2, 3, 4`.",
             (["`n`", "1", "2", "3", "4"], [["`S_n`", "1/2", "2/3", "3/4", "?"]]),
             "`S_n = n/(n + 1)` (`S_4 = 4/5`, `S_{20} = 20/21`)",
             "Since `1/(k(k+1)) = 1/k - 1/(k+1)`, intermediate fractions cancel in pairs, leaving `1 - 1/(n+1) = n/(n+1)`."),
            ("Ninths & Recurring Digit Blocks", "Convert `1/9, 2/9, 4/9, 7/9` and `1/99, 13/99, 47/99` to decimals.",
             (["Fraction", "1/9", "4/9", "13/99", "47/99"], [["Decimal", "0.111\u2026", "0.444\u2026", "0.1313\u2026", "?"]]),
             "`k/9 = 0.kkk\u2026` and `ab/99 = 0.abab\u2026` (`47/99 = 0.4747\u2026`)",
             "If `x = 0.abab\u2026`, then `100x - x = 99x = ab \u21d2 x = ab/99`."),
        ),
        6: (
            ("Symmetric Percentage Rise then Fall", "Increase `$100` by `p%` and then decrease the result by `p%` for `p = 10, 20, 30, 50`.",
             (["`p%`", "10%", "20%", "30%", "50%"], [["Final Value ($)", "99", "96", "?", "?"]]),
             "Final value `= 100 - (p/10)^2` (`$91` for `30%`, `$75` for `50%`)",
             "`100(1 + p/100)(1 - p/100) = 100(1 - p^2/10000) = 100 - p^2/100 < 100` because the decrease acts on a larger base."),
            ("Golden-Style Ratio Convergence", "Compute ratios `F_{n+1}/F_n` of consecutive Fibonacci terms `1, 1, 2, 3, 5, 8, 13, 21` to `3` d.p.",
             (["Pair", "3/2", "5/3", "8/5", "13/8", "21/13"], [["Decimal", "1.500", "1.667", "1.600", "?", "?"]]),
             "`13/8 = 1.625`, `21/13 \u2248 1.615`; ratios oscillate toward `\u03c6 \u2248 1.618`",
             "Odd/even terms alternate below and above `\u03c6 = (1+\u221a5)/2` with shrinking differences."),
        ),
        7: (
            ("Hexagonal Honeycomb Border Rings", "Ring `1` has `6` cells around a central cell; Ring `2` has `12`; Ring `3` has `18`.",
             (["Ring `n`", "1", "2", "3", "4", "5"], [["Cells in Ring `R_n`", "6", "12", "18", "?", "?"]]),
             "`R_n = 6n` (`R_4 = 24, R_5 = 30`); cumulative cells incl. centre `= 1 + 3n(n+1)`",
             "Each outward hexagonal step adds `1` cell along each of the `6` sides, increasing the perimeter count by `6`."),
            ("Matchstick `1 \u00d7 n` Grid Ladders", "Count matchsticks `M_n` needed to build a row of `n` connected unit squares for `n = 1, 2, 3, 4`.",
             (["Squares `n`", "1", "2", "3", "4"], [["Matchsticks `M_n`", "4", "7", "10", "?"]]),
             "`M_n = 3n + 1` (`M_4 = 13`, `M_{25} = 76`)",
             "Start with `1` left vertical matchstick and attach `n` C-shapes of `3` matchsticks each \u2192 `1 + 3n`."),
        ),
        8: (
            ("2 \u00d7 2 Calendar Square Cross-Sums", "On a standard `7`-column monthly calendar, pick `2 \u00d7 2` blocks of dates `[[x, x+1], [x+7, x+8]]`.",
             (["Top-Left `x`", "3", "9", "14", "`x`"], [["Opposite Sum `(x)+(x+8)` vs `(x+1)+(x+7)`", "14 vs 14", "26 vs 26", "? vs ?", "?"]]),
             "Both diagonal sums always equal `2x + 8` and Total `T = 4x + 16`",
             "`x + (x+8) = 2x + 8` and `(x+1) + (x+7) = 2x + 8` identically for every valid top-left date `x`."),
            ("Difference of Consecutive Squares", "Evaluate `(n + 1)^2 - n^2` for `n = 1, 2, 3, 4, 5`.",
             (["`n`", "1", "2", "3", "4", "5"], [["`(n+1)^2 - n^2`", "3", "5", "7", "?", "?"]]),
             "`(n + 1)^2 - n^2 = 2n + 1` (`9` for `n=4`, `11` for `n=5`)",
             "Expanding `(n+1)(n+1) - n^2 = n^2 + 2n + 1 - n^2 = 2n + 1`, which equals `n + (n + 1)`."),
        ),
        9: (
            ("Diagonals and Triangulation of `n`-gons", "From one vertex of a convex `n`-gon (`n = 3, 4, 5, 6, 7`), draw all non-overlapping diagonals.",
             (["Sides `n`", "3", "4", "5", "6", "7"], [["Triangles Formed", "1", "2", "3", "?", "?"]]),
             "Triangles `= n - 2`; interior angle sum `S_n = 180\u00b0(n - 2)`",
             "One vertex connects to `(n - 3)` non-adjacent vertices, slicing the `n`-gon into `(n - 2)` triangles of `180\u00b0` each."),
            ("Total Diagonals `D_n` in Convex Polygons", "Count *all* diagonals `D_n` in polygons with `n = 3, 4, 5, 6, 7` sides.",
             (["`n`", "3", "4", "5", "6", "7"], [["Total Diagonals `D_n`", "0", "2", "5", "9", "?"]]),
             "`D_n = n(n - 3)/2` (`D_7 = 14`, `D_{10} = 35`)",
             "Each of `n` vertices initiates `(n - 3)` diagonals, counting every diagonal from both endpoints, so divide by `2`."),
        ),
        10: (
            ("Fixed-Perimeter Rectangles & Max Area", "List all integer-sided rectangles `(w, l)` with fixed perimeter `P = 24 cm` and compute their areas.",
             (["`w \u00d7 l (cm)`", "1\u00d711", "2\u00d710", "3\u00d79", "4\u00d78", "6\u00d76"], [["Area (`cm^2`)", "11", "20", "27", "?", "?"]]),
             "`4\u00d78 = 32 cm^2`, `6\u00d76 = 36 cm^2` (maximum at the square `w = l = P/4`)",
             "Write `w = 6 - d` and `l = 6 + d`: `A = (6-d)(6+d) = 36 - d^2 \u2264 36`, maximised uniquely when `d = 0`."),
            ("Painted `n \u00d7 n \u00d7 n` Cube Faces", "Paint the outside of an `n \u00d7 n \u00d7 n` cube (`n = 2, 3, 4, 5`) and slice into `n^3` unit cubes.",
             (["`n`", "2", "3", "4", "5"], [["`3` faces / `2` faces / `0` faces", "8 / 0 / 0", "8 / 12 / 1", "8 / 24 / 8", "?"]]),
             "`3` faces `= 8`, `2` faces `= 12(n-2)`, `1` face `= 6(n-2)^2`, `0` faces `= (n-2)^3`",
             "Corners (`8`), inner edge cubes (`12` edges `\u00d7 (n-2)`), inner face squares (`6(n-2)^2`), and interior core `(n-2)^3` partition `n^3`."),
        ),
        11: (
            ("Subsets of a Finite Set of Size `n`", "List all subsets (including `\u2205` and the set itself) for sets of size `n = 0, 1, 2, 3, 4`.",
             (["Set size `n`", "0", "1", "2", "3", "4"], [["Number of Subsets", "1", "2", "4", "?", "?"]]),
             "Total subsets `= 2^n` (`8` for `n=3`, `16` for `n=4`, `64` for `n=6`)",
             "Adding a new `(n+1)`-th element doubles subsets: keep old subsets without it (`2^n`) plus copies containing it (`2^n`)."),
            ("Effect of Linear Transformations on Mean & Range", "Take `{2, 5, 6, 11}` (mean `6`, range `9`), first add `+c` to each value, then multiply each by `k`.",
             (["Set", "Original", "Add `+4`", "Multiply `\u00d73`", "`3x + 4`"], [["Mean / Range", "6 / 9", "10 / 9", "18 / 27", "? / ?"]]),
             "For `y = kx + c` (`k > 0`), new Mean `= k\u00b7mean + c` (`22`) and new Range `= k\u00b7range` (`27`)",
             "Adding `c` shifts all values equally so spread is unchanged; scaling by `k` scales both centre and spread by `k`."),
        ),
        12: (
            ("Sample-Space Size for `n` Fair Coin Tosses", "List all equally likely `H/T` strings for `n = 1, 2, 3, 4` coin tosses and find `P(at least one H)`.",
             (["Tosses `n`", "1", "2", "3", "4"], [["`n(S)` / `P(at least 1 H)`", "2 / 1/2", "4 / 3/4", "8 / 7/8", "? / ?"]]),
             "`n(S) = 2^n` and `P(\u22651 H) = 1 - 1/2^n = (2^n - 1)/2^n`",
             "Only `1` string (`TT\u2026T`) out of `2^n` equally likely strings has zero heads, so complement rule gives `1 - 1/2^n`."),
            ("Sum Distribution of Two `m`-Sided Dice", "Compare two `4`-sided dice (`1..4`) and two `6`-sided dice (`1..6`) to find the most likely sum and its probability.",
             (["Die Faces `m`", "3", "4", "5", "6"], [["Modal Sum / Probability", "4 / 3/9", "5 / 4/16", "6 / ?", "7 / ?"]]),
             "Modal sum `= m + 1` with `P = m / m^2 = 1/m` (`6` with `5/25 = 1/5`; `7` with `6/36 = 1/6`)",
             "Exactly `m` ordered pairs `(1,m), (2,m-1), \u2026, (m,1)` along the main anti-diagonal of the `m \u00d7 m` grid sum to `m + 1`."),
        ),
    }
    out = []
    for idx, (title, prompt, tbl, short_a, full_s) in enumerate(b_specs[ch], start=1):
        qd = q(
            f"**Investigation B{idx} \u2014 {title}:** {prompt}\n"
            f"(a) Complete the systematic table of cases below.\n"
            f"(b) Describe the pattern in clear mathematical language.\n"
            f"(c) State the general algebraic rule in terms of `n` (or the given parameter).\n"
            f"(d) Verify your general rule on a new test case beyond the table and prove/justify why the rule always holds.",
            table_data=tbl,
        )
        out.append((qd, short_a, full_s))
    return out


def _make_crit_d(ch):
    """Two full real-life modelling Criterion D tasks per chapter with tables/diagrams & complete evaluation."""
    if ch in (11, 12, 13):
        return make_crit_d_split(ch)
    if ch == 14:
        ch = 12
    d_specs = {
        1: [
            ("Emergency Water Purification Fleet", CITIES[0],
             (["Community", "Population", "Daily Need (`3.5 L`/person)", "Tankers (`12,000 L` each)"],
              [["Zone A", "4,850", "16,975 L", "?"], ["Zone B", "7,420", "?", "?"], ["Zone C", "3,190", "?", "?"]]),
             "Calculate exact daily water demand across Zones A\u2013C (`15,460` residents `\u00d7 3.5 L = 54,110 L/day`), determine the integer number of `12,000 L` tanker trips required per day, justify why rounding *up* (ceiling) is essential, and evaluate two real-life factors (evaporation/spillage, hospital priority) not captured by the constant `3.5 L` model.",
             "`54,110 L/day` \u2192 `5` full tanker trips (`60,000 L` capacity)",
             "Total residents `= 4,850+7,420+3,190 = 15,460`; `15,460 \u00d7 3.5 = 54,110 L` [D-i,ii]; `54,110 / 12,000 = 4.509\u2026 \u21d2 5` tankers (rounding down to `4` leaves a `6,110 L` deficit!) [D-iv]; evaluate spillage/distribution losses & emergency reserves [D-v]."),
            ("Cross-Time-Zone Solar Micro-Satellite Pass", CITIES[3],
             (["Ground Station", "UTC Offset", "Pass Start (UTC)", "Local 24-h Time"],
              [["Quito", "UTC - 5", "13:45", "?"], ["Geneva", "UTC + 1", "13:45", "?"], ["Osaka", "UTC + 9", "13:45", "?"]]),
             "Convert the `13:45 UTC` telemetry window (`28`-minute duration) into local 24-hour start and finish times for Quito, Geneva, and Osaka, check whether school students (`08:30\u201316:00` local) can observe live at each site, and evaluate limitations such as daylight-saving shifts and horizon cloud cover.",
             "Quito `08:45\u201309:13` (Yes), Geneva `14:45\u201315:13` (Yes), Osaka `22:45\u201323:13` (No, night)",
             "Apply signed UTC offsets (`08:45`, `14:45`, `22:45`) and add `28` min; compare against `08:30\u201316:00` school window and critique DST/elevation angle assumptions."),
        ],
        2: [
            ("Glacial Mass-Balance Budget", "Andes Station",
             (["Month", "Accumulation (`cm`)", "Melt (`cm`)", "Net Change (`cm`)"],
              [["May", "+42", "-18", "+24"], ["June", "+55", "-12", "?"], ["July", "+18", "-49", "?"], ["Aug", "+10", "-64", "?"]]),
             "Compute each monthly signed balance and the 4-month cumulative elevation change from an initial marker at `-15 cm`, justify appropriate precision, and evaluate why point-stake readings across a single altitude may not represent the entire glacier.",
             "Cumulative change `-18 cm`; final marker `-33 cm`",
             "Monthly nets: `+24, +43, -31, -54 cm`; sum `= -18 cm`; `-15 + (-18) = -33 cm`; critique spatial snow-drift and ice-density variation."),
            ("Cold-Chain Vaccine Freezer Telemetry", "Nairobi Hub",
             (["Hour", "0", "1", "2", "3", "4"], [["Temp (`\u00b0C`)", "-22.0", "-19.5", "-17.0", "?", "?"]]),
             "During a power outage a vaccine freezer warms steadily from `-22.0\u00b0C` at `+2.5\u00b0C` per hour while vaccines spoil above `-15.0\u00b0C`. Model the temperature `T(h)`, determine the maximum safe outage duration, and evaluate real-life factors (door openings, thermal mass, ambient heat).",
             "Reaches `-15.0\u00b0C` at `h = 2.8 hours` (`2 h 48 min`)",
             "`-22.0 + 2.5h = -15.0 \u21d2 2.5h = 7.0 \u21d2 h = 2.8 h` (`2` h `48` min); in practice warming is non-linear (Newton's law of cooling) and opening doors accelerates heat gain."),
        ],
        3: [
            ("Modular Solar Roof Cube Storage", "Accra Campus",
             (["Battery Module", "Edge (`dm`)", "Volume `s^3` (`L`)", "Energy (`0.4 kWh/L`)"],
              [["Model S", "3", "27 L", "10.8 kWh"], ["Model M", "4", "? L", "? kWh"], ["Model L", "5", "? L", "? kWh"]]),
             "Calculate the volume and energy capacity of Models M and L (`1 dm^3 = 1 L`), determine the fewest Model M units needed to power a `150 kWh` clinic backup for `1` night, justify integer rounding, and evaluate battery depth-of-discharge & inverter efficiency losses.",
             "Model M: `64 L = 25.6 kWh`; `6` units required (`153.6 kWh`)",
             "`4^3 = 64 L \u2192 25.6 kWh`; `5^3 = 125 L \u2192 50 kWh`; `150 / 25.6 = 5.859\u2026 \u21d2 6` units; critique `85\u201390%` usable DoD and inverter heat loss."),
            ("Viral Community Tree-Pledge Cascade", "Kigali Youth Drive",
             (["Round `r`", "0", "1", "2", "3", "4"], [["New Pledges `3^r`", "1", "3", "9", "27", "81"]]),
             "Each organiser recruits `3` new tree-planters every week (`3^r` in Round `r`). Find total trees pledged across Rounds `0\u20135` if each participant plants `2` saplings, and critically evaluate why pure exponential recruitment eventually saturates in a real school/city.",
             "`1 + 3 + 9 + 27 + 81 + 243 = 364` planters `\u00d7 2 = 728` saplings",
             "Sum powers `3^0..3^5 = 364`; `364 \u00d7 2 = 728` trees; real networks overlap and finite population caps exponential growth."),
        ],
        4: [
            ("Zero-Waste Relief Kit Packaging", "Porto-Novo Red Cross",
             (["Supply Item", "Quantity Available", "Prime Factorisation", "Per Identical Kit"],
              [["Water Filters", "180", "2^2 \u00d7 3^2 \u00d7 5", "?"], ["Soap Bars", "252", "2^2 \u00d7 3^2 \u00d7 7", "?"], ["Solar Torches", "144", "2^4 \u00d7 3^2", "?"]]),
             "Find the maximum number of identical family relief kits (`HCF(180, 252, 144)`) that leave zero leftover items, state the exact contents of each kit, and evaluate whether maximum kit count or minimum family-size adequacy is more important in disaster logistics.",
             "`36` kits (`5` filters, `7` soaps, `4` torches per kit)",
             "`HCF = 2^2 \u00d7 3^2 = 36` kits; divide each stock by `36` \u2192 `5, 7, 4`; evaluate household size variations and damaged stock."),
            ("Synchronised Transit Hub Scheduling", "Geneva Tramway",
             (["Line", "Headway (min)", "First Departure", "Next Simultaneous"],
              [["Green A", "12 min", "06:30", "?"], ["Blue B", "15 min", "06:30", "?"], ["Gold C", "18 min", "06:30", "?"]]),
             "Calculate `LCM(12, 15, 18)` to find every time between `06:30` and `13:00` when all three lines depart Platform 1 together, and evaluate platform crowding and traffic-delay perturbations.",
             "`LCM = 180 min` (`3 h`) \u2192 `06:30, 09:30, 12:30`",
             "`12=2^2\u00d73, 15=3\u00d75, 18=2\u00d73^2 \u21d2 LCM = 2^2\u00d73^2\u00d75 = 180` min; simultaneous departures at `06:30, 09:30, 12:30`; traffic variance & safety dwell times prevent exact 3-train simultaneous berthing."),
        ],
        5: [
            ("Drip-Irrigation Cistern Allocation", "Amman School Farm",
             (["Plot", "Share of `2,400 L` Cistern", "Litres Allocated"],
              [["Olive Trees", "3/8", "?"], ["Tomatoes", "5/12", "?"], ["Herbs (Remainder)", "?", "?"]]),
             "Determine the fraction and exact litres remaining for the Herb plot from a `2,400 L` cistern, calculate how many `7.5 L` watering cans that represents, and evaluate evaporation and soil-absorption differences.",
             "Herbs receive `5/24` = `500 L` (`66` full `7.5 L` cans, `66.7` exact)",
             "`1 - 3/8 - 5/12 = (24 - 9 - 10)/24 = 5/24`; `(5/24)\u00d72400 = 500 L`; `500 / 7.5 = 66.67` cans (`67` trips or `66` full cans); critique pipe leakage & rainfall."),
            ("Precision Carpentry Saw-Kerf Loss", "Helsinki Design Lab",
             (["Plank Length", "Shelf Length", "Blade Kerf Loss/Cut", "Max Shelves"],
              [["`2.40 m` (`240 cm`)", "`3/8 m` (`37.5 cm`)", "`0.3 cm`", "?"]]),
             "A `2.40 m` birch plank is cut into `3/8 m` (`37.5 cm`) shelves, losing `0.3 cm` (`3/10 cm`) of sawdust per cut. Find the maximum number of full shelves obtainable and the leftover offcut length, comparing against naive division without kerf.",
             "`6` full shelves (`6 \u00d7 37.5 + 5 \u00d7 0.3 = 226.5 cm`, offcut `13.5 cm`)",
             "`6` shelves need `5` cuts (`6` cuts if trimmed): `225 + 1.5 = 226.5 cm \u2264 240 cm` (`7` shelves would need `262.5 cm > 240 cm`); leftover `= 13.5 cm`; wood knots & end-squaring reduce usable length."),
        ],
        6: [
            ("Solar Canteen Grant & Bulk Discount Audit", "Dakar Lyc\u00e9e",
             (["Option", "List Price (`$4,800`)", "Discount / Grant", "Final Net Cost"],
              [["Supplier A", "$4,800", "`15%` trade discount + `$250` shipping", "?"], ["Supplier B", "$4,800", "`20%` eco-grant (free shipping)", "?"]]),
             "Compare the total net payable cost under Supplier A and Supplier B, express the savings as a percentage of the `$4,800` list price, and evaluate warranty, local maintenance, and panel lifespan beyond upfront cost.",
             "Supplier A `$4,330` vs Supplier B `$3,840` (saves `$490`, `10.2%` of list)",
             "A: `4800\u00d70.85 + 250 = 4080 + 250 = $4,330`; B: `4800\u00d70.80 = $3,840`; savings `$490` (`490/4800 \u2248 10.21%`); evaluate warranty & local technician support."),
            ("Nutrient NPK Compost Ratio Formulation", "Bogota Urban Farm",
             (["Component", "Ratio Parts (`5 : 3 : 2`)", "Mass in `350 kg` Batch", "Cost/kg"],
              [["Leaf Mould", "5", "? kg", "$0.40"], ["Compost", "3", "? kg", "$0.80"], ["Biochar", "2", "? kg", "$1.50"]]),
             "Calculate the exact mass of each ingredient in a `350 kg` batch mixed in ratio `5 : 3 : 2` and compute total batch cost and cost per `10 kg` bag, evaluating moisture variation in organic materials.",
             "`175 kg, 105 kg, 70 kg`; Total `$259.00` (`$7.40` per `10 kg` bag)",
             "`10` parts `= 350 kg \u21d2 1` part `= 35 kg` \u2192 `175, 105, 70 kg`; cost `= 175(0.4)+105(0.8)+70(1.5) = 70+84+105 = $259`; `$259/35 = $7.40` per `10 kg` bag."),
        ],
        7: [
            ("Modular Auditorium Seating Expansion", "Singapore Arts Hall",
             (["Row `n`", "1", "2", "3", "4", "`18`"], [["Seats `u_n`", "14", "18", "22", "26", "?"]]),
             "Row `1` has `14` seats and each subsequent row adds `4` seats. Derive `u_n`, find seats in Row `18`, determine which row has exactly `66` seats, and evaluate wheelchair aisle cutouts in real auditorium design.",
             "`u_n = 4n + 10`; `u_{18} = 82` seats; `u_{14} = 66` (Row `14`)",
             "`u_n = 14 + 4(n-1) = 4n + 10`; `u_{18} = 82`; `4n + 10 = 66 \u21d2 n = 14`; fire aisles and accessible bays alter pure arithmetic counts."),
            ("Community Bike-Share Tariff Comparison", "Montreal Eco-Mobility",
             (["Plan", "Monthly Fee", "Per-Ride Charge", "Cost for `n` Rides"],
              [["Flexi", "$6", "$2.50", "`2.5n + 6`"], ["Commuter", "$21", "$1.00", "`n + 21`"]]),
             "Write linear rules for `n` rides per month under both plans, tabulate `n = 5, 10, 15`, find the break-even number of rides, and advise two riders (`7` rides/month vs `18` rides/month) while evaluating overtime surcharges.",
             "Break-even at `n = 10` rides (`$31`); Flexi for `7`, Commuter for `18`",
             "`2.5n + 6 = n + 21 \u21d2 1.5n = 15 \u21d2 n = 10` rides (`$31`); evaluate `>30`-min trip surcharges and winter weather seasonality."),
        ],
        8: [
            ("School Greenhouse Aluminium Framing Budget", "Dublin Eco-Club",
             (["Frame Strut", "Count", "Algebraic Length (`m`)", "Total Strut Length"],
              [["Rafters", "6", "`x + 0.8`", "`6(x + 0.8)`"], ["Posts", "8", "`x`", "`8x`"]]),
             "An aluminium supplier delivers `46.8 m` of framing bar at `$12.50/m` plus a fixed `$45` delivery charge. Solve `6(x + 0.8) + 8x = 46.8` for post height `x`, compute the total framing invoice, and evaluate cutting wastage and corner brackets.",
             "`x = 3.0 m`, rafter `= 3.8 m`; Total bill `= $630.00`",
             "`6x + 4.8 + 8x = 46.8 \u21d2 14x = 42.0 \u21d2 x = 3.0 m`; cost `= 46.8 \u00d7 12.50 + 45 = 585 + 45 = $630.00`; offcuts require buying standard `6 m` stock lengths."),
            ("Solar Water-Heater Energy Formula", "Cairo Rooftop Lab",
             (["Mass `m` (`kg`)", "Specific Heat `c`", "Temp Rise `\u0394T` (`\u00b0C`)", "Energy `Q = mc\u0394T` (`kJ`)"],
              [["150", "`4.2 kJ/(kg\u00b7\u00b0C)`", "`T - 22`", "`22,050 kJ`"]]),
             "Substitute into `Q = mc(T - 22)` to form and solve an equation for the final water temperature `T` when `Q = 22,050 kJ` is absorbed by `150 kg` of water starting at `22\u00b0C`, and critique heat losses to evening wind.",
             "`T = 57\u00b0C` (rise `\u0394T = 35\u00b0C`)",
             "`150 \u00d7 4.2 \u00d7 (T - 22) = 22,050 \u21d2 630(T - 22) = 22,050 \u21d2 T - 22 = 35 \u21d2 T = 57\u00b0C`; evaluate pipe heat loss & cloud intermittency."),
        ],
        9: [
            ("Hexagonal Pavilion Roof Truss Angles", "Lisbon Park",
             (["Polygon Zone", "Sides `n`", "Interior Angle", "Angles Meeting at Vertex"],
              [["Central Hexagon", "6", "`120\u00b0`", "`1` hex + `2` squares + `?` triangle"]]),
             "An architect tiles a courtyard around a regular hexagonal skylight using `1` regular hexagon, `2` squares, and `1` regular polygon `P` at every vertex without gaps (`360\u00b0`). Find the interior angle of `P`, identify `P`, and evaluate mortar expansion joints.",
             "Remaining angle `= 360\u00b0 - (120\u00b0 + 90\u00b0 + 90\u00b0) = 60\u00b0` \u2192 Equilateral Triangle",
             "Sum at vertex `= 360\u00b0 \u21d2 120 + 90 + 90 + \u03b8 = 360 \u21d2 \u03b8 = 60\u00b0`, which is a regular `3`-gon; real paving needs `3\u20135 mm` grout joints for thermal expansion."),
            ("Wheelchair Access Ramp Inclination Check", "Auckland Civic Library",
             (["Element", "Measured Angle", "Safety Standard"],
              [["Ramp inclination to horizontal", "`4.5\u00b0`", "`\u2264 5.0\u00b0`"], ["Vertical post to ramp", "`?`", "Right-triangle check"]]),
             "A ramp rises at `4.5\u00b0` to horizontal ground against a vertical `90\u00b0` support post, with a handrail parallel to the ramp. Find all angles formed where the vertical post meets the ramp and handrail, verify accessibility compliance, and discuss wet-surface grip.",
             "Post-to-ramp acute angle `= 85.5\u00b0`, obtuse co-interior `= 94.5\u00b0` (Compliant)",
             "Right triangle gives `90\u00b0 - 4.5\u00b0 = 85.5\u00b0`; parallel handrail gives co-interior `180\u00b0 - 85.5\u00b0 = 94.5\u00b0`; `4.5\u00b0 \u2264 5.0\u00b0` passes, though rest landings & non-slip tread also matter."),
        ],
        10: [
            ("Community Rainwater Cistern Coating & Capacity", "Lima Hillside",
             (["Tank Design", "Dimensions (`L \u00d7 W \u00d7 H`)", "Volume (`m^3`)", "Open-Top Interior Area (`m^2`)"],
              [["Design A", "`4 m \u00d7 3 m \u00d7 2 m`", "`24 m^3`", "`40 m^2`"], ["Design B", "`6 m \u00d7 2 m \u00d7 2 m`", "`24 m^3`", "?"]]),
             "Both open-top concrete cisterns hold `24 m^3` (`24,000 L`), and waterproof epoxy liner costs `$18/m^2` on the floor plus four walls (`LW + 2LH + 2WH`). Compare liner costs of Designs A and B and evaluate site footprint constraints on narrow terraces.",
             "Design A: `40 m^2 = $720` vs Design B: `44 m^2 = $792` (A saves `$72`)",
             "A: `12 + 16 + 12 = 40 m^2 \u2192 $720`; B: `12 + 24 + 8 = 44 m^2 \u2192 $792`; compact Design A uses less liner, though steep narrow terraces may require `2 m`-wide Design B."),
            ("Eco-Park Path Paving Around Rectangular Lawn", "Prague School",
             (["Region", "Outer (`m`)", "Inner Lawn (`m`)", "Paved Border Area (`m^2`)"],
              [["Courtyard", "`18 m \u00d7 12 m`", "`14 m \u00d7 8 m` (`2 m` path)", "?"]]),
             "A uniform `2 m`-wide stone path surrounds a `14 m \u00d7 8 m` lawn (`18 m \u00d7 12 m` overall). Calculate the path area, number of `0.5 m \u00d7 0.5 m` pavers needed including `8%` cutting allowance, and evaluate drainage slope requirements.",
             "Path area `= 104 m^2`; `416` net pavers \u2192 `450` pavers with `8%` wastage",
             "`18\u00d712 - 14\u00d78 = 216 - 112 = 104 m^2`; each paver `= 0.25 m^2 \u21d2 416` pavers; `416 \u00d7 1.08 = 449.28 \u21d2 450` pavers."),
        ],
        11: [
            ("School Digital-Access & Library Survey Audit", "Tunis Academy",
             (["Access Group (`U = 120`)", "Laptop (`L`)", "Tablet (`T`)", "Neither"],
              [["Counts (`n(L\u2229T) = 28`)", "74 total", "58 total", "?"]]),
             "Draw/interpret a Venn model for the `120` students, find how many have **neither** device, compute the percentage needing school loaner devices, and evaluate response bias in self-reported technology surveys.",
             "`n(L\u222aT) = 74 + 58 - 28 = 104` \u2192 `16` have neither (`13.3%`)",
             "Only-L `= 46`, Both `= 28`, Only-T `= 30`, Neither `= 120 - 104 = 16` (`16/120 \u2248 13.3%`); evaluate social-desirability bias & shared household devices."),
            ("Comparing Mean vs Median Household Water Use", "Santiago Neighbourhood",
             (["Household (`L/day`)", "H1..H7", "H8 (Leak!)", "Mean vs Median"],
              [["Readings", "`210, 225, 230, 240, 245, 250, 260`", "`1,140`", "?"]]),
             "Calculate both the mean and median of all `8` households, compare them if H8's burst-pipe outlier (`1,140 L`) is repaired/excluded, and justify which measure of centre better guides neighbourhood tariff policy.",
             "With outlier: Mean `= 350 L`, Median `= 242.5 L`; without H8: Mean `= 237.1 L`, Median `= 240 L`",
             "Sum `= 2,800 \u21d2` mean `350 L` (above `7` of `8` homes!); median `(240+245)/2 = 242.5 L` is robust against the burst-pipe outlier."),
        ],
        12: [
            ("Eco-Fundraiser Spinner Game Design", "Hanoi International School",
             (["Sector", "Count (out of `12`)", "Prize Paid", "Ticket Price = `$4`"],
              [["Grand Tree", "1", "$20", "Net?"], ["Eco Badge", "3", "$4", "Net?"], ["Thank You", "8", "$0", "Net?"]]),
             "Calculate theoretical probabilities for all three outcomes on the `12`-sector wheel, compute expected revenue, payout, and charity profit across `240` spins, and evaluate wheel friction/human spin bias in practice.",
             "Revenue `$960` - Expected Payout `$640` = `+$320` for tree-planting",
             "In `240` spins: expected `20` Grand (`20\u00d7$20=$400`), `60` Badge (`60\u00d7$4=$240`), `160` `$0`; net `960 - 640 = $320` (`$1.33`/spin); discuss peg friction & player perception."),
            ("Seed Germination Quality-Control Testing", "Nairobi Seed Bank",
             (["Sample Size", "25 seeds", "100 seeds", "400 seeds"],
              [["Sprouted / Rel. Freq.", "`21` (`0.84`)", "`89` (`0.89`)", "`348` (`0.87`)"]]),
             "Compare the three experimental germination frequencies, justify which estimate best predicts how many seeds sprout in a `5,000`-seed farm sack, calculate that expected sprout count, and evaluate field soil/weather differences vs lab trays.",
             "Best estimate `0.87` (`n = 400`, largest trial) \u2192 `4,350` expected sprouts",
             "Law of Large Numbers favours `n = 400` (`348/400 = 0.87`); `0.87 \u00d7 5,000 = 4,350` sprouts; field pests & drought reduce germination below controlled lab trays."),
        ],
    }
    out = []
    for idx, (title, loc, tbl, prompt, short_a, full_s) in enumerate(d_specs[ch], start=1):
        qd = q(
            f"**Modelling Task D{idx} \u2014 {title} ({loc}):** {prompt}",
            table_data=tbl,
        )
        out.append((qd, short_a, full_s))
    return out


def _make_crit_c(ch, gen_fn):
    """8 Criterion C questions emphasizing notation, multiple representations, critique & formal reasoning."""
    prompts = [
        "Write a complete step-by-step mathematical explanation using precise IB notation, and verify your result using a second representation:",
        "Communicate every logical step clearly (`=`, units, and mathematical justification on each line) as you solve:",
        "Translate the visual/tabular representation into symbolic notation and explain your reasoning concisely:",
        "Critique reasonableness first by estimating, then present a fully justified exact calculation for:",
        "State all mathematical definitions/theorems used alongside your working as you determine:",
        "Show clearly how a visual model and an symbolic calculation produce the exact same result for:",
        "Present a structured, unambiguous solution suitable for peer review (zero unlabelled numbers) to:",
        "Justify every transformation step in words and symbols to establish the exact answer to:",
    ]
    out = []
    for i in range(8):
        seed = ch * 1000 + 700 + i
        base_q, sa, fs = unique_draw(gen_fn, seed)
        new_q = dict(base_q)
        new_q["q"] = f"{prompts[i]} {base_q['q']}"
        out.append((new_q, sa, f"[Notation & Justification communicated clearly] {fs}"))
    return out


def _make_exam_qs(ch, gen_fn):
    """9 MYP eAssessment-style questions featuring interactive-style visual media panels & multi-step items."""
    out = []
    for i in range(9):
        seed = ch * 1000 + 800 + i
        base_q, sa, fs = unique_draw(gen_fn, seed, marks=(2 if i < 5 else 3))
        new_q = dict(base_q)
        if i in (0, 3, 6):
            new_q["diag_fn"] = D.eassess_panel
            new_q["diag_h"] = 72
            new_q["diag_kwargs"] = {
                "title": f"MYP eASSESSMENT MEDIA PANEL  \u00b7  CH {ch} ITEM {i+1}",
                "left_fn": base_q.get("diag_fn") or {
                    1: D.place_value_chart, 2: D.number_line, 3: D.power_visual, 4: D.factor_tree,
                    5: D.fraction_strip, 6: D.bar_model, 7: D.func_machine, 8: D.balance_scale,
                    9: D.angle_figure, 10: D.mensuration_shape, 11: D.coord_grid, 12: D.venn2,
                    13: D.bar_chart, 14: D.spinner,
                }.get(ch, D.bar_model),
                "left_kw": base_q.get("diag_kwargs") or {},
                "notes": (f"Task {ch}.{i+1} interactive view", "Record exact notation", "Check units & accuracy"),
            }
        new_q["q"] = f"**[eAssessment Style]** {base_q['q']}"
        out.append((new_q, sa, fs))
    return out


_BOOK_SEEN_STEMS = set()


def _norm_qstem(qd):
    txt = qd["q"] if isinstance(qd, dict) else str(qd)
    return " ".join(txt.strip().lower().split())


def unique_draw(gen_fn, seed, marks=None):
    """Draw a mathematically distinct item while preserving visual density."""
    want_vis = False
    for step in range(500):
        if step == 0:
            s = seed
        elif step < 40:
            s = seed + step * 10
        else:
            s = seed + (step - 39) * 17
        cand = gen_fn(s, marks=marks)
        q0 = cand[0]
        is_vis = isinstance(q0, dict) and ((q0.get("diag_fn") is not None) or (q0.get("table_data") is not None))
        if step == 0:
            want_vis = is_vis
        elif step >= 40 and want_vis and not is_vis and step < 340:
            continue
        key = _norm_qstem(q0)
        if key not in _BOOK_SEEN_STEMS:
            _BOOK_SEEN_STEMS.add(key)
            return cand
    return gen_fn(seed, marks=marks)


def build_chapter_qpack(ch, n_wes=6):
    """Assemble all computationally verified question & worked-solution sets for Chapter `ch` (1..14)."""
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
    crit_d = _make_crit_d(ch)
    exam = _make_exam_qs(ch, gen)

    marks_pattern = [2, 2, 2, 3, 3, 2, 3, 3]  # Total = 20 marks!
    unit_test = []
    for idx, mk in enumerate(marks_pattern):
        qd, sa, fs = unique_draw(gen, base + 900 + idx, marks=mk)
        unit_test.append((qd, sa, f"[{mk} marks: M1 method + A1 accuracy] {fs}"))

    # Spiral review: draws across Chapters 1..ch (and foundational PYP numeracy for Ch 1)
    spiral = []
    for i in range(10):
        prev_ch = ((i % ch) + 1) if ch > 1 else 1
        p_gen = CH_GEN_MAP[prev_ch]
        sq, s_sa, s_fs = unique_draw(p_gen, prev_ch * 1000 + 950 + ch * 11 + i)
        sq_copy = dict(sq)
        tag = f"[Spiral \u2190 Ch {prev_ch}]" if ch > 1 else "[Spiral \u2190 PYP Numeracy]"
        sq_copy["q"] = f"**{tag}** {sq['q']}"
        spiral.append((sq_copy, s_sa, s_fs))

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
