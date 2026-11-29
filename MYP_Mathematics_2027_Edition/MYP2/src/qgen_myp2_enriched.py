"""Enriched Verified Question Generators for MYP Mathematics 2 (13-Chapter 2027 Edition):
- Brand-new Ch 01: Integers, Divisibility, Prime Factorisation (HCF & LCM) and Rational Numbers
- Deepened sub-topic generators for Ch 03, 06, 07, 08, 12, 13
"""
import math
from fractions import Fraction
import diagrams as D
from helpers import q


def _prime_form(n):
    parts = []
    d = 2
    m = n
    while d * d <= m:
        if m % d == 0:
            e = 0
            while m % d == 0:
                m //= d
                e += 1
            parts.append(f"{d}^{e}" if e > 1 else f"{d}")
        d += 1
    if m > 1:
        parts.append(str(m))
    return " \u00d7 ".join(parts)


def gen_ch01(k, marks=None):
    """Ch 01: Integers, Divisibility, Prime Factorisation (HCF & LCM) and Rational Numbers."""
    v = k % 10
    k = (k // 10) * 131 + v * 17 + 7
    if v == 0:
        # BIDMAS with negative powers & absolute value
        a = 12 + 3 * (k % 6)
        b = 2 + (k % 4)
        c = 2 + ((k * 3) % 4)
        inside = -a // 3 - b
        val = abs(inside) - (c * c)
        qd = q(
            f"Evaluate without a calculator: `|-{a} \u00f7 3 - {b}| - (-{c})^2`.",
            diag_fn=D.number_line, diag_h=46,
            diag_kwargs={"vmin": -15, "vmax": 15, "step": 5, "marks": ((inside, "P"), (val, "Ans"))},
            marks=marks,
        )
        return qd, f"`{val}`", f"`|{-a//3} - {b}| - (+{c*c}) = |{inside}| - {c*c} = {abs(inside)} - {c*c} = {val}`."
    if v == 1:
        # Temperature / Altitude absolute difference |a - b|
        lo = -(8 + (k * 3) % 19)
        hi = 11 + (k * 5) % 22
        diff = hi - lo
        qd = q(
            f"An alpine weather station records an overnight low of `{lo}\u00b0C` and a daytime high of `+{hi}\u00b0C`. Find the temperature rise `|{hi} - ({lo})|` and the midpoint temperature.",
            table_data=(["Overnight Low", "Daytime High", "Rise `|\u0394T|`", "Midpoint"], [[f"`{lo}\u00b0C`", f"`+{hi}\u00b0C`", "?", "?"]]),
            marks=marks,
        )
        mid = Fraction(lo + hi, 2)
        return qd, f"Rise `= {diff}\u00b0C`, Midpoint `= {float(mid):g}\u00b0C`", f"`|{hi} - ({lo})| = {diff}\u00b0C`; midpoint `= ({lo} + {hi})/2 = {float(mid):g}\u00b0C`."
    if v == 2:
        # Divisibility by 3, 4, 9, 11
        # Construct 4-digit multiple of 9 or 11 with missing digit d
        a = 2 + (k % 7)
        b = 1 + ((k * 3) % 8)
        c = 3 + ((k * 5) % 6)
        rem = (a + b + c) % 9
        d_dig = (9 - rem) % 9
        qd = q(
            f"Four-digit code `{a}{b}d{c}` is divisible by `9`. Find the missing digit `d \u2208 {{0, 1, \u2026, 8}}`.",
            marks=marks,
        )
        return qd, f"`d = {d_dig}`", f"Digit sum `{a} + {b} + d + {c} = {a+b+c} + d` must be a multiple of `9 \u21d2 d = {d_dig}` (`sum = {a+b+c+d_dig}`)."
    if v == 3:
        # Prime-power factorisation + factor tree
        pairs = [
            (60, (6, 10), ((2, 3), (2, 5))),
            (72, (8, 9), ((2, 4), (3, 3))),
            (96, (12, 8), ((3, 4), (2, 4))),
            (126, (14, 9), ((2, 7), (3, 3))),
            (132, (12, 11), ((3, 4), (11, 1))),
            (168, (24, 7), ((3, 8), (7, 1))),
            (200, (20, 10), ((4, 5), (2, 5))),
            (216, (24, 9), ((3, 8), (3, 3))),
            (84, (12, 7), ((3, 4), (7, 1))),
            (90, (9, 10), ((3, 3), (2, 5))),
            (108, (12, 9), ((3, 4), (3, 3))),
            (120, (12, 10), ((3, 4), (2, 5))),
            (140, (14, 10), ((2, 7), (2, 5))),
            (150, (15, 10), ((3, 5), (2, 5))),
            (180, (18, 10), ((3, 6), (2, 5))),
        ]
        n, p1, lvs = pairs[k % len(pairs)]
        pf = _prime_form(n)
        qd = q(
            f"Express `{n}` uniquely as a product of prime powers in index form.",
            diag_fn=D.factor_tree, diag_h=58,
            diag_kwargs={"root": n, "pair1": p1, "leaves": lvs},
            marks=marks,
        )
        return qd, f"`{n} = {pf}`", f"Factoring `{n}` down to primes gives `{pf}`."
    if v in (4, 5):
        # HCF & LCM via Venn diagram + verify HCF * LCM = a * b
        a_pool = [24, 30, 36, 40, 42, 45, 48, 54, 60, 72]
        b_pool = [36, 45, 48, 56, 60, 63, 72, 84, 90, 108]
        a = a_pool[k % len(a_pool)]
        b = b_pool[(k * 3 + 1) % len(b_pool)]
        if a == b:
            b += 12
        g = math.gcd(a, b)
        l = (a * b) // g
        qd = q(
            f"Find `HCF({a}, {b})` and `LCM({a}, {b})`, and verify that `HCF \u00d7 LCM = {a} \u00d7 {b}`.",
            diag_fn=D.venn2, diag_h=58,
            diag_kwargs={"label_a": str(a), "label_b": str(b), "only_a": str(a // g), "both": f"HCF={g}", "only_b": str(b // g), "outside": f"LCM={l}"},
            marks=marks,
        )
        return qd, f"`HCF = {g}`, `LCM = {l}`", f"`{a} = {_prime_form(a)}`, `{b} = {_prime_form(b)} \u21d2 HCF = {g}`, `LCM = {l}`, and `{g}\u00d7{l} = {a*b}` \u2713."
    if v == 6:
        # Word problem: LCM lighthouse/bus cycles OR HCF equal relief packs
        t1 = 12 + 6 * (k % 4)
        t2 = 16 + 4 * ((k * 2) % 4)
        lcm_t = (t1 * t2) // math.gcd(t1, t2)
        hrs, mins = divmod(lcm_t, 60)
        qd = q(
            f"Two shuttle buses leave Central Station together at `08:00`, returning every `{t1}` minutes and `{t2}` minutes respectively. After how many minutes (and at what clock time) do they next depart together?",
            table_data=(["Route A Period", "Route B Period", "`LCM` (min)", "Next Joint Departure"], [[f"`{t1}` min", f"`{t2}` min", "?", "?"]]),
            marks=marks,
        )
        clk = f"{8 + hrs:02d}:{mins:02d}"
        return qd, f"`{lcm_t}` min (`{clk}`)", f"`LCM({t1}, {t2}) = {lcm_t}` min `= {hrs} h {mins} min \u21d2 {clk}`."
    if v == 7:
        # Signed mixed-number addition/subtraction
        w1, n1, d1 = 1 + (k % 3), 1 + (k % 2), 3
        w2, n2, d2 = 1 + ((k * 2) % 3), 1 + ((k * 3) % 3), 4
        f1 = -Fraction(w1 * d1 + n1, d1)
        f2 = -Fraction(w2 * d2 + n2, d2)
        res = f1 - f2  # f1 - (-|f2|) = f1 + |f2|
        qd = q(
            f"Evaluate the signed rational expression as a simplified improper fraction: `-{w1} {n1}/{d1} - (-{w2} {n2}/{d2})`.",
            marks=marks,
        )
        return qd, f"`{res.numerator}/{res.denominator}`", f"Improper fractions first: `{f1.numerator}/{f1.denominator} + {-f2.numerator}/{f2.denominator} = {res.numerator}/{res.denominator}`."
    if v == 8:
        # Signed fraction multiplication / division
        f1 = Fraction(-(2 + (k % 7)), 3 + (k % 5))
        f2 = Fraction(-(3 + ((k * 2) % 5)), 4 + ((k * 3) % 5))
        res = f1 / f2
        qd = q(
            f"Compute the exact quotient in lowest terms: `({f1.numerator}/{f1.denominator}) \u00f7 ({f2.numerator}/{f2.denominator})`.",
            marks=marks,
        )
        return qd, f"`{res.numerator}/{res.denominator}`", f"`(-) \u00f7 (-) = (+)`: `({abs(f1.numerator)}/{f1.denominator}) \u00d7 ({f2.denominator}/{abs(f2.numerator)}) = {res.numerator}/{res.denominator}`."
    # v == 9: Terminating vs recurring decimal test (with sneaky reducible fraction!)
    cases = [
        (6, 15, True, "2/5 = 0.4 (`5 = 5^1`)"),
        (14, 35, True, "2/5 = 0.4 (`factor 7 cancels`)"),
        (3, 16, True, "3/16 = 0.1875 (`16 = 2^4`)"),
        (17, 40, True, "17/40 = 0.425 (`40 = 2^3 \u00d7 5`)"),
        (5, 24, False, "5/24 (`factor 3 remains`)"),
        (9, 28, False, "9/28 (`factor 7 remains`)"),
        (19, 30, False, "19/30 (`factor 3 remains`)"),
        (22, 55, True, "2/5 = 0.4 (`factor 11 cancels`)"),
        (15, 24, True, "5/8 = 0.625 (`8 = 2^3`)"),
        (21, 28, True, "3/4 = 0.75 (`4 = 2^2`)"),
        (9, 40, True, "9/40 = 0.225 (`40 = 2^3 \u00d7 5`)"),
        (7, 30, False, "7/30 = 0.2333\u2026 (`factor 3 remains`)"),
        (11, 24, False, "11/24 = 0.458333\u2026 (`factor 3 remains`)"),
        (18, 45, True, "2/5 = 0.4 (`factor 9 cancels!`)"),
        (13, 35, False, "13/35 (`factor 7 remains`)"),
    ]
    num, den, term, why = cases[k % len(cases)]
    verdict = "Terminating" if term else "Recurring"
    qd = q(
        f"Without long division, determine whether `{num}/{den}` produces a **terminating** or **recurring** decimal, justifying via reduced-denominator primes.",
        table_data=(["Fraction", "Lowest Terms", "Denominator Primes", "Decimal Type"], [[f"`{num}/{den}`", "?", "?", "?"]]),
        marks=marks,
    )
    return qd, f"{verdict} (`{why}`)", f"Reduce `{num}/{den}` first \u2192 `{why}` \u2192 **{verdict}**."


def gen_extra_ch03(k, marks=None):
    """Deepened Ch 03.5: Travel graphs & foreign currency conversion."""
    if k % 2 == 0:
        d = 12 + 2 * ((k // 2) % 23)
        t_out = 0.5
        t_rest = 0.5
        t_back = 1.0
        v_avg = round((2 * d) / (t_out + t_rest + t_back), 2)
        qd = q(
            f"A bicycle courier cycles `{d} km` in `30` min, waits `30` min at a depot (`flat segment`), and cycles `{d} km` back in `60` min. Find the outbound speed and whole-journey average speed (`km/h`).",
            table_data=(["Outbound (`0.5 h`)", "Rest (`0.5 h`)", "Return (`1.0 h`)", "Whole-Trip `v_{avg}`"], [[f"`{d} km`", "`0 km`", f"`{d} km`", "?"]]),
            marks=marks,
        )
        return qd, f"Outbound `{2*d} km/h`; average `{v_avg:g} km/h`", f"Outbound `{d}/0.5 = {2*d} km/h`; whole trip `{2*d} / 2.0 = {v_avg:g} km/h`."
    eur = 115 + 15 * ((k // 2) % 29)
    rate = 1.08
    usd = round(eur * rate, 2)
    qd = q(
        f"At exchange rate `1 EUR = 1.08 USD`, convert `{eur} EUR` into `USD`, and convert `270 USD` back into `EUR`.",
        marks=marks,
    )
    return qd, f"`{usd:.2f} USD`; `250 EUR`", f"`{eur} \u00d7 1.08 = {usd:.2f} USD`; `270 \u00f7 1.08 = 250 EUR`."


def gen_extra_ch06(k, marks=None):
    """Deepened Ch 06.5: Flowcharts & backtracking inverse machines."""
    x_v = 2 + (k % 23)
    a = 2 + (k % 4)
    b = 3 + ((k * 2) % 5)
    c = 4 + ((k * 3) % 6)
    out_v = a * (x_v + b) - c
    qd = q(
        f"An algebraic flowchart machine takes input `x`, adds `{b}`, multiplies by `{a}`, and subtracts `{c}` to output `{out_v}`. Write the algebraic equation and backtrack to find `x`.",
        diag_fn=D.flowchart_diagram, diag_h=58,
        diag_kwargs={"start_lbl": "Input x", "step1": f"{a}(x + {b}) - {c}", "decision": f"Output = {out_v}?", "yes_lbl": "Backtrack!", "no_lbl": "Check"},
        marks=marks,
    )
    return qd, f"`x = {x_v}`", f"`{a}(x + {b}) - {c} = {out_v} \u21d2 ({out_v} + {c}) \u00f7 {a} - {b} = {x_v}`."


def gen_extra_ch07(k, marks=None):
    """Deepened Ch 07.5: Linear sequences nth term & membership test."""
    d = 3 + (k % 5)
    c = 2 + ((k * 2) % 7)
    t1, t2, t3 = d + c, 2 * d + c, 3 * d + c
    n_hit = 20 + (k % 15)
    cand = d * n_hit + c + (1 if k % 2 == 1 else 0)
    is_mem = (cand - c) % d == 0
    verdict = f"Yes (`n = {(cand-c)//d}`)" if is_mem else "No (`n` is not an integer)"
    qd = q(
        f"Find the explicit `n`-th term `u_n` of the arithmetic sequence `{t1}, {t2}, {t3}, \u2026` and test whether `{cand}` is a term.",
        table_data=(["`n`", "1", "2", "3", "`n`"], [["`u_n`", str(t1), str(t2), str(t3), "?"]]),
        marks=marks,
    )
    return qd, f"`u_n = {d}n + {c}`; {verdict}", f"First difference `d = {d}`, zeroth term `= {c} \u21d2 u_n = {d}n + {c}`; solving `{d}n + {c} = {cand}` gives `{verdict}`."


def gen_extra_ch08(k, marks=None):
    """Deepened Ch 08.5: Isosceles/exterior proofs & compass constructions."""
    base_ang = 28 + 2 * (k % 29)
    ext_ang = 180 - base_ang
    apex = 180 - 2 * base_ang
    qd = q(
        f"In isosceles `\u25b3ABC` with `AB = AC`, side `BC` is extended to `D` with exterior `\u2220ACD = {ext_ang}\u00b0`. Find `\u2220ACB` and apex `\u2220BAC`, and state the locus of points equidistant from `A` and `B`.",
        diag_fn=D.compass_construction, diag_h=56,
        diag_kwargs={"kind": "bisector"},
        marks=marks,
    )
    return qd, f"`\u2220ACB = {base_ang}\u00b0`, `\u2220BAC = {apex}\u00b0`; perpendicular bisector of `AB`", f"`180\u00b0 - {ext_ang}\u00b0 = {base_ang}\u00b0`; apex `= 180\u00b0 - 2({base_ang}\u00b0) = {apex}\u00b0`; equidistant locus is the perpendicular bisector."


def gen_extra_ch12(k, marks=None):
    """Deepened Ch 12.5: Pie-chart angles & census vs biased sample."""
    n_tot = 60
    fav = 6 + 3 * (k % 17)
    ang = (fav * 360) // n_tot
    qd = q(
        f"In a transport survey of `{n_tot}` commuters, `{fav}` cycle to work. Calculate the pie-chart sector angle for cyclists, and explain why surveying only outside a bike shop creates **sampling bias**.",
        table_data=(["Sample Size `N`", "Cyclists `f`", "Percentage", "Pie Angle"], [[str(n_tot), str(fav), "?", "?"]]),
        marks=marks,
    )
    return qd, f"`{ang}\u00b0` (`{fav*100//n_tot}%`); convenience/selection bias", f"`({fav}/{n_tot}) \u00d7 360\u00b0 = {ang}\u00b0`; surveying near a bike shop over-represents cyclists vs a random sample."


def gen_extra_ch13(k, marks=None):
    """Deepened Ch 13.5: 2-set Venn probability & relative-frequency expected count."""
    n_u = 45 + (k % 19)
    a_only = 9 + (k % 11)
    both = 5 + (k % 5)
    b_only = 8 + ((k * 2) % 6)
    neither = n_u - (a_only + both + b_only)
    qd = q(
        f"In a group of `{n_u}` students, `{a_only + both}` play Chess (`C`), `{b_only + both}` play Robotics (`R`), and `{both}` do both. Find `n(neither)` and `P(C \u222a R)`.",
        diag_fn=D.venn2, diag_h=56,
        diag_kwargs={"label_a": "C", "label_b": "R", "only_a": str(a_only), "both": str(both), "only_b": str(b_only), "outside": str(neither)},
        marks=marks,
    )
    union = a_only + both + b_only
    fr = Fraction(union, n_u)
    return qd, f"`n(neither) = {neither}`, `P(C \u222a R) = {union}/{n_u} = {fr.numerator}/{fr.denominator}`", f"Union `= {a_only} + {both} + {b_only} = {union}`, neither `= {n_u} - {union} = {neither}`."


def make_crit_b_new(ch):
    assert ch == 1
    b_items = [
        (
            "Counting Divisors `d(n)` From Prime Exponents!",
            "Factor `n = 6, 12, 18, 24, 36` into `2^a \u00d7 3^b` and count ALL positive factors `d(n)` of each integer.",
            (["`n = 2^a \u00d7 3^b`", "`6 = 2^1 3^1`", "`12 = 2^2 3^1`", "`24 = 2^3 3^1`", "`36 = 2^2 3^2`"], [["Divisor Count `d(n)`", "4", "6", "?", "?"]]),
            "`d(p^a q^b) = (a + 1)(b + 1)` (`8` for `24`, `9` for `36`—odd iff `n` is a square!)",
            "Every divisor chooses exponent `0..a` (`a+1` choices) for `p` and `0..b` (`b+1` choices) for `q`!",
        ),
        (
            "Period Length of Unit Fractions `1 / p`",
            "Convert `1/3, 1/7, 1/11, 1/13, 1/37` to recurring decimals and record the repeating block length `L`.",
            (["Prime `p`", "3", "7", "11", "13", "37"], [["Recurring Block / Length `L`", "`0.3\u0307` (`1`)", "`0.1\u030742857\u0307` (`6`)", "`0.0\u03079\u0307` (`2`)", "? (`6`)", "? (`3`)"]]),
            "Repeating length `L` always divides `p - 1` (`L | (p - 1)`!)",
            "Long division by `p` has at most `p - 1` non-zero remainders `{1, 2, \u2026, p - 1}`, and `11 \u00d7 9 = 99`, `37 \u00d7 27 = 999`!",
        ),
    ]
    out = []
    for idx, (title, intro, tbl, rule, proof) in enumerate(b_items, start=1):
        qd = q(
            f"**Investigation B{idx} \u2014 {title}:** {intro} "
            "(a) Complete the missing entries. (b) State a general rule. (c) Test on a further example and justify.",
            table_data=tbl,
        )
        out.append((qd, rule, f"Rule: {rule}. Justification: {proof}"))
    return out


def make_crit_d_new(ch):
    assert ch == 1
    d_items = [
        (
            "Emergency Hygiene Relief-Kit `HCF` Allocation",
            (["Donated Supply", "Quantity", "Items per Equal Kit (`\u00f7 HCF`)"],
             [["Soap Bars", "252", "?"], ["Toothbrushes", "180", "?"], [" Water-Purification Packs", "324", "?"]]),
            "Calculate `HCF(252, 180, 324)` to find the maximum number of identical family kits with zero leftovers, state each kit's contents, and discuss household-size fairness.",
            "`HCF = 36` kits (`7` soaps, `5` toothbrushes, `9` water packs per kit)",
            "`252 = 2^2\u00d73^2\u00d77`, `180 = 2^2\u00d73^2\u00d75`, `324 = 2^2\u00d73^4 \u21d2 HCF = 36`; large families (`6+` members) may need `2` kits.",
        ),
        (
            "Bicycle Drivetrain Gear-Wear & Coprime Teeth (`HCF = 1`)",
            (["Setup", "Front Chainring", "Rear Cog", "`HCF` / Repeat Cycle (`LCM`)"],
             [["Design A (`Bad`)", "42 teeth", "14 teeth", "`HCF = 14` / `42` teeth"], ["Design B (`Coprime`)", "43 teeth", "14 teeth", "? / ?"]]),
            "Compare how many distinct rear-cog positions a damaged chain link hits on Design A (`42 : 14`) vs coprime Design B (`43 : 14`), explaining why mechanical engineers choose prime chainrings!",
            "Design A hits the SAME spot every `3` crank turns (`LCM = 42`), concentrating wear `14\u00d7` faster than coprime Design B (`HCF = 1`, `LCM = 602` teeth)!",
            "Coprime tooth counts spread grit/link wear evenly across every single tooth combination before repeating.",
        ),
    ]
    out = []
    for idx, (title, tbl, prompt, sa, fs) in enumerate(d_items, start=1):
        qd = q(f"**Modelling Task D{idx} \u2014 {title}:** {prompt}", table_data=tbl)
        out.append((qd, sa, fs))
    return out
