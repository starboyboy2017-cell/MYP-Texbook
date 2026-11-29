"""Enriched Computer-Verified Question Generators for MYP Mathematics 3 (15-Chapter Edition):
- Full generators + Criterion B & D suites for NEW Ch 01 (Sets, Real Numbers & Venn), NEW Ch 12 (Arcs, Sectors & 3D Solids), and NEW Ch 15 (Community Project)
- Interleaved generators for deepened Ch 04, Ch 05, Ch 09, Ch 13, Ch 14.
"""
import math
from fractions import Fraction
import diagrams as D
from helpers import q as _hq


def _mk(q_txt, sa, fs, marks=None, diag=None, dh=58, dkw=None, table=None):
    td = (table[0], table[1:]) if table is not None else None
    return _hq(q_txt, diag_fn=diag, diag_h=dh, diag_kwargs=dkw, table_data=td, marks=marks), sa, fs


def gen_ch01(idx, marks=None):
    v = idx % 8
    k = (idx // 8) * 131 + v * 17 + 7
    if v == 0:
        two = [12, 15, 18, 21, 24, 27, 36, 42, 45, 48, 51, 54, 63, 72, 75, 81, 84][k % 17]
        fr = Fraction(two, 99)
        return _mk(
            f"Convert the recurring decimal `0.{two:02d}{two:02d}\u2026` to a fraction in lowest terms.",
            f"`{fr.numerator}/{fr.denominator}`",
            f"`99x = {two} \u21d2 x = {two}/99 = {fr.numerator}/{fr.denominator}`.",
            marks,
        )
    if v == 1:
        sq = ((k % 12) + 2) ** 2
        irr = [2, 3, 5, 6, 7, 10, 11, 13, 14, 15][(k // 12) % 10]
        return _mk(
            f"Classify each element of `{{ -\u221a{sq},  0,  3/8,  \u221a{irr},  \u03c0 }}` as rational (`\u2208 \u211a`) or irrational (`\u2208 \u211a'`).",
            f"`\u211a: {{-\u221a{sq}, 0, 3/8}}`, `\u211a': {{\u221a{irr}, \u03c0}}`",
            f"`-\u221a{sq} = -{int(math.isqrt(sq))} \u2208 \u2124 \u2282 \u211a`; `\u221a{irr}` and `\u03c0` are non-terminating non-repeating irrationals.",
            marks,
            table=[["Number", f"-\u221a{sq}", "0", "3/8", f"\u221a{irr}", "\u03c0"], ["\u211a or \u211a'?", "?", "?", "?", "?", "?"]],
        )
    if v == 2:
        n_u = 10 + (k % 18) * 2
        U = set(range(1, n_u + 1))
        A = {x for x in U if n_u % x == 0}
        B = {x for x in U if x % 2 == 0}
        inter = sorted(A & B)
        uni = sorted(A | B)
        return _mk(
            f"In `U = {{1, \u2026, {n_u}}}`, `A = {{factors of {n_u}}}` and `B = {{even integers in U}}`. Find `A \u2229 B` and `n((A \u222a B)')`.",
            f"`A \u2229 B = {{{', '.join(map(str, inter))}}}`, `n((A \u222a B)') = {n_u - len(uni)}`",
            f"`A = {{{', '.join(map(str, sorted(A)))}}}`, `A \u222a B` has `{len(uni)}` elements, leaving `{n_u} - {len(uni)} = {n_u - len(uni)}` outside.",
            marks,
            diag=D.venn2,
            dkw={"label_a": "A", "label_b": "B", "only_a": str(len(A - B)), "both": str(len(inter)), "only_b": str(len(B - A)), "outside": str(n_u - len(uni))},
        )
    if v == 3:
        both = 6 + (k % 8)
        ao = 12 + (k % 6)
        bo = 9 + (k % 7)
        out = 4 + (k % 5)
        tot = ao + bo + both + out
        return _mk(
            f"In a class survey (`{tot}` students): `{ao+both}` play Chess (`C`), `{bo+both}` play Drama (`D`), and `{out}` do neither. Find `n(C \u2229 D)` and `n(C only)`.",
            f"`n(C \u2229 D) = {both}`, `n(C only) = {ao}`",
            f"`n(C \u222a D) = {tot} - {out} = {tot-out} \u21d2 x = {ao+both} + {bo+both} - {tot-out} = {both}`; `C only = {ao+both} - {both} = {ao}`.",
            marks,
            diag=D.venn2,
            dkw={"label_a": "C", "label_b": "D", "only_a": f"{ao+both}-x", "both": "x", "only_b": f"{bo+both}-x", "outside": str(out)},
        )
    if v == 4:
        abc = 3 + (k % 4)
        ab, bc, ac = 4 + (k % 3), 2 + (k % 3), 3 + (k % 3)
        ao, bo, co, out = 6 + (k % 5), 5 + (k % 4), 7 + (k % 4), 4 + (k % 4)
        tot = ao + bo + co + ab + bc + ac + abc + out
        return _mk(
            f"Three-Set Venn (`n(U) = {tot}`): given the `8` region counts shown, find `(a) n(A)` and `(b) n(A \u222a B)`.",
            f"`(a) {ao+ab+ac+abc}`, `(b) {ao+bo+ab+ac+bc+abc}`",
            f"`n(A) = {ao}+{ab}+{ac}+{abc} = {ao+ab+ac+abc}`; `n(A\u222aB) = {tot} - {co} - {out} = {ao+bo+ab+ac+bc+abc}`.",
            marks,
            diag=D.venn3,
            dh=72,
            dkw={"labels": ("A", "B", "C"), "counts": tuple(map(str, (ao, bo, co, ab, bc, ac, abc, out)))},
        )
    if v == 5:
        m = 2 + (k % 15)
        return _mk(
            f"How many subsets (including `\u2205` and the set itself) does a set `M` with `{m}` distinct elements possess?",
            f"`{2**m}`",
            f"Each of the `{m}` elements is either IN or OUT: `2^{m} = {2**m}` subsets.",
            marks,
        )
    if v == 6:
        lo = -(k % 11) - 1
        hi = ((k // 11) % 11) + 2
        els = list(range(lo, hi))
        return _mk(
            f"Write `P = {{x \u2208 \u2124 \u2223 {lo} \u2264 x < {hi}}}` in roster form and state `n(P)`.",
            f"`{{{', '.join(map(str, els))}}}`, `n(P) = {len(els)}`",
            f"Integers from `{lo}` (included) up to `{hi - 1}` (`{hi}` excluded): `{len(els)}` integers.",
            marks,
        )
    a_c = 8 + (k % 13)
    b_c = 7 + ((k // 13) % 12)
    return _mk(
        f"Disjoint sets `A` and `B` inside `U` (`n(U) = 40`) have `n(A) = {a_c}` and `n(B) = {b_c}`. Find `n(A \u222a B)` and `n((A \u222a B)')`.",
        f"`n(A \u222a B) = {a_c + b_c}`, `n((A \u222a B)') = {40 - a_c - b_c}`",
        f"Disjoint `\u21d2 n(A \u2229 B) = 0`, so `n(A \u222a B) = {a_c} + {b_c} = {a_c + b_c}` and complement `= 40 - {a_c+b_c} = {40 - a_c - b_c}`.",
        marks,
    )


def gen_ch12(idx, marks=None):
    v = idx % 8
    k = idx // 8
    if v == 0:
        r = 4 + (k % 19)
        ang = [30, 45, 60, 72, 90, 108, 120, 135, 150, 210, 240][(k // 19) % 11]
        arc = (ang / 360) * 2 * math.pi * r
        per = arc + 2 * r
        area = (ang / 360) * math.pi * r * r
        return _mk(
            f"A circular sector has radius `{r} cm` and central angle `{ang}\u00b0`. Find `(a)` sector area (`1` d.p.) and `(b)` total perimeter (`1` d.p.).",
            f"`(a) {area:.1f} cm^2`, `(b) {per:.1f} cm`",
            f"`Area = ({ang}/360)\u03c0({r}^2) = {area:.1f} cm^2`; `Perimeter = ({ang}/360)2\u03c0({r}) + 2({r}) = {per:.1f} cm`.",
            marks,
            diag=D.mensuration_shape,
            dkw={"kind": "sector", "dims": (f"r = {r} cm", f"\u03b8 = {ang}\u00b0")},
        )
    if v == 1:
        b_r, b_h, b_l = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)][k % 4]
        sc = ((k // 4) % 7) + 1
        r, h, l = b_r * sc, b_h * sc, b_l * sc
        vol_pi = (r * r * h) // 3 if (r * r * h) % 3 == 0 else f"{r*r*h}/3"
        tsa_pi = r * r + r * l
        return _mk(
            f"A solid right cone has base radius `{r} cm` and vertical height `{h} cm`. Find exact `(a)` volume and `(b)` total surface area in terms of `\u03c0`.",
            f"`(a) {vol_pi}\u03c0 cm^3`, `(b) {tsa_pi}\u03c0 cm^2`",
            f"Slant height `l = \u221a({r}^2 + {h}^2) = {l} cm`; `V = (1/3)\u03c0({r}^2)({h}) = {vol_pi}\u03c0`; `TSA = \u03c0({r}^2) + \u03c0({r})({l}) = {tsa_pi}\u03c0`.",
            marks,
            diag=D.mensuration_shape,
            dkw={"kind": "cone", "dims": (f"r = {r} cm", f"h = {h} cm", f"l = {l} cm")},
        )
    if v == 2:
        r = 3 * ((k % 16) + 1)
        vol_pi = (4 * (r ** 3)) // 3
        sa_pi = 4 * r * r
        return _mk(
            f"A sphere has radius `{r} cm`. Find its exact volume and surface area in terms of `\u03c0`.",
            f"`V = {vol_pi}\u03c0 cm^3`, `SA = {sa_pi}\u03c0 cm^2`",
            f"`V = (4/3)\u03c0({r}^3) = {vol_pi}\u03c0 cm^3`; `SA = 4\u03c0({r}^2) = {sa_pi}\u03c0 cm^2`.",
            marks,
            diag=D.mensuration_shape,
            dkw={"kind": "sphere", "dims": (f"r = {r} cm", f"SA = {sa_pi}\u03c0")},
        )
    if v == 3:
        r = 2 + (k % 29)
        tsa_pi = 3 * r * r
        return _mk(
            f"A **solid** glass hemisphere has diameter `{2*r} cm`. Find its exact total surface area in terms of `\u03c0`.",
            f"`{tsa_pi}\u03c0 cm^2`",
            f"Radius `r = {r} cm`; solid hemisphere `TSA = 2\u03c0r^2 + \u03c0r^2 = 3\u03c0({r}^2) = {tsa_pi}\u03c0 cm^2`.",
            marks,
        )
    if v == 4:
        bs, bh, blf = [(6, 4, 5), (10, 12, 13), (16, 15, 17), (14, 24, 25)][k % 4]
        sc = ((k // 4) % 6) + 1
        s, h, lf = bs * sc, bh * sc, blf * sc
        vol = (s * s * h) // 3 if (s * s * h) % 3 == 0 else round(s * s * h / 3, 2)
        tsa = s * s + 2 * s * lf
        return _mk(
            f"A square-based pyramid has base side `{s} m` and vertical height `{h} m`. Find `(a)` volume and `(b)` total surface area.",
            f"`(a) {vol} m^3`, `(b) {tsa} m^2`",
            f"`V = (1/3)({s}^2)({h}) = {vol} m^3`; slant face height `l_f = \u221a(({s//2})^2 + {h}^2) = {lf} m \u21d2 TSA = {s*s} + 4(0.5 \u00d7 {s} \u00d7 {lf}) = {tsa} m^2`.",
            marks,
        )
    if v == 5:
        r = 2 + (k % 11)
        h = 4 + ((k // 11) % 13)
        litres = math.pi * r * r * h * 1000
        return _mk(
            f"A cylindrical rainwater tank has internal radius `{r} m` and height `{h} m`. Find its full capacity in **litres** (`nearest litre`).",
            f"`{round(litres):,} L`",
            f"`V = \u03c0({r}^2)({h}) \u2248 {litres/1000:.3f} m^3 \u00d7 1000 = {round(litres):,} L`.",
            marks,
            diag=D.mensuration_shape,
            dkw={"kind": "cylinder", "dims": (f"r = {r} m", f"h = {h} m")},
        )
    if v == 6:
        mult = (k % 14) + 1
        R_use = 3 * mult
        v_sph = 4 * (R_use ** 3) // 3
        n_cones = v_sph // 12
        return _mk(
            f"A solid metal sphere of radius `{R_use} cm` is melted and recast into small cones of radius `3 cm` and height `4 cm`. How many complete cones are formed?",
            f"`{n_cones}` cones",
            f"`V_{{sphere}} = (4/3)\u03c0({R_use}^3) = {v_sph}\u03c0 cm^3` and `V_{{cone}} = (1/3)\u03c0(3^2)(4) = 12\u03c0 cm^3 \u21d2 {v_sph}\u03c0 / 12\u03c0 = {n_cones}` cones.",
            marks,
        )
    ang = 25 + (k % 13) * 15
    r = 6 + ((k // 13) % 14)
    arc = (ang / 360) * 2 * math.pi * r
    return _mk(
        f"An arc of a circle of radius `{r} cm` subtends `{ang}\u00b0` at the centre. Find the arc length (`2` d.p.).",
        f"`{arc:.2f} cm`",
        f"`L = ({ang}/360) \u00d7 2\u03c0({r}) = {arc:.2f} cm`.",
        marks,
    )


def gen_ch15(idx, marks=None):
    v = idx % 8
    k = idx // 8
    if v == 0:
        n1, n2, n3 = 150, 120, 90
        n_samp = 24 + (k % 19) * 12
        q1 = n1 * n_samp // 360
        q2 = n2 * n_samp // 360
        q3 = n3 * n_samp // 360
        return _mk(
            f"In a Community Project survey, a school has `{n1}` MYP 1, `{n2}` MYP 2, and `{n3}` MYP 3 students (`N = 360`). Find the proportional stratified quotas for a sample of `n = {n_samp}`.",
            f"`{q1}` MYP 1, `{q2}` MYP 2, `{q3}` MYP 3",
            f"`(150/360)\u00d7{n_samp} = {q1}`, `(120/360)\u00d7{n_samp} = {q2}`, `(90/360)\u00d7{n_samp} = {q3}` (`sum = {n_samp}`).",
            marks,
            table=[["Stratum", "MYP 1", "MYP 2", "MYP 3", "Total"], ["Population", "150", "120", "90", "360"], ["Sample Quota", "?", "?", "?", str(n_samp)]],
        )
    if v == 1:
        F = 56 + (k % 27) * 7
        p, vc = 5.0, 1.5
        be = math.ceil(F / (p - vc))
        return _mk(
            f"A school fundraiser has fixed table/poster cost `${F}`, unit ingredient cost `$1.50`, and selling price `$5.00`. Find the minimum whole number of items needed to break even.",
            f"`{be}` items",
            f"Margin `= $5.00 - $1.50 = $3.50`; `{F} / 3.50 = {F/3.5:.2f} \u2192 {be}` items (round UP).",
            marks,
            diag=D.coord_plane,
            dkw={"xlim": (0, be + 15), "ylim": (0, int(p * (be + 15))), "lines": [(p, 0, "R = 5x"), (vc, F, f"C = {F}+1.5x")], "pts": [(be, p * be, f"x={be}")]},
        )
    if v == 2:
        area = 35 + (k % 15) * 5
        rain = 18 + ((k // 15) % 13) * 4
        lit = int(round(area * rain * 0.80))
        return _mk(
            f"An eco-garden catchment roof (`{area} m^2`) captures `80%` (`0.80` runoff) of a `{rain} mm` rainfall. How many litres of rainwater are harvested?",
            f"`{lit:,} L`",
            f"`{area} m^2 \u00d7 {rain} mm \u00d7 0.80 = {lit:,} L`.",
            marks,
        )
    if v == 3:
        rise = 0.18 + (k % 29) * 0.03
        run_min = 12 * rise
        return _mk(
            f"In an accessibility audit, a doorway step rises `{rise:.2f} m`. Under the `1 : 12` maximum wheelchair-ramp gradient, find the minimum horizontal run (`2` d.p.).",
            f"`{run_min:.2f} m`",
            f"`Run \u2265 12 \u00d7 {rise:.2f} = {run_min:.2f} m` (`\u03b8 \u2264 4.76\u00b0`).",
            marks,
            diag=D.right_triangle_trig,
            dkw={"a": f"{run_min:.2f} m", "b": f"{rise:.2f} m", "hyp": "Ramp", "angle_lbl": "\u22644.8\u00b0", "mode": "trig"},
        )
    if v == 4:
        pre = 40 + (k % 15) * 8
        drop_pct = [15, 20, 24, 25, 30, 35, 40, 45][(k // 15) % 8]
        post = pre * (1 - drop_pct / 100)
        return _mk(
            f"Daily canteen food waste dropped from `{pre:.1f} kg/day` pre-campaign to `{post:.1f} kg/day` post-campaign. Verify the exact percentage reduction.",
            f"`{drop_pct}%` reduction",
            f"`(({pre:.1f} - {post:.1f}) / {pre:.1f}) \u00d7 100% = {drop_pct}%`.",
            marks,
            diag=D.bar_chart,
            dkw={"cats": ("Pre-Action", "Post-Action"), "vals": (int(pre), int(round(post))), "y_max": int(pre) + 10, "y_step": 20},
        )
    if v == 5:
        L_bed, W_bed, D_bed = 2.0, 1.2, 0.30
        n_beds = 2 + (k % 19)
        L_bed = round(1.6 + 0.2 * ((k // 19) % 6), 1)
        lit = n_beds * L_bed * W_bed * D_bed * 1000 * 1.10
        bags = math.ceil(lit / 50)
        return _mk(
            f"A community garden build constructs `{n_beds}` beds each `{L_bed:.1f} m \u00d7 1.2 m \u00d7 0.30 m`, adding `10%` for settling. How many `50 L` soil bags must be ordered?",
            f"`{bags}` bags",
            f"Volume `+ 10% = {lit:.1f} L`; `{lit:.1f} / 50 = {lit/50:.2f} \u2192 {bags}` bags (round UP!).",
            marks,
        )
    if v == 6:
        raw = 180 + (k % 37) * 15
        with_buf = raw * 1.15
        return _mk(
            f"A Community Project budget estimates `${raw}` in raw materials. Including a `15%` contingency reserve, state the total fundraising target.",
            f"`${with_buf:.2f}`",
            f"`${raw} \u00d7 1.15 = ${with_buf:.2f}`.",
            marks,
        )
    loc, grp = [
        ("outside the sports gym", "athletes"),
        ("inside the robotics lab", "STEM club members"),
        ("at the bicycle racks", "cyclists"),
        ("in the library study hall", "quiet-study readers"),
        ("at the music rehearsal room", "band and choir students"),
        ("outside the art studio", "visual-arts students"),
    ][k % 6]
    hr = 7 + ((k // 6) % 11)
    return _mk(
        f"In a community needs survey, a team proposes polling only students waiting {loc} at `{hr:02d}:30`. Identify the sampling bias and state a rigorous alternative.",
        f"Convenience / selection bias (over-represents {grp}); use stratified random sampling from full school roll",
        f"Polling {loc} skews toward {grp}; stratified random sampling gives every student equal representation.",
        marks,
    )


def gen_extra_ch04(idx, marks=None):
    k = (idx // 3) * 131 + (idx % 3) * 17 + 7
    if idx % 2 == 0:
        w1 = 4 + (k % 7)
        w2 = 3 + ((k // 7) % 8)
        if w2 == w1: w2 += 1
        d1 = w2 * (((k // 13) % 5) + 2)
        if (w1 * d1) % w2 != 0:
            d1 = w2 * 2
        d2 = (w1 * d1) // w2
        return _mk(
            f"Under inverse proportion, `{w1}` technicians wire a lab in `{d1}` days. At the same rate, how many days do `{w2}` technicians take?",
            f"`{d2}` days",
            f"Total person-days `= {w1} \u00d7 {d1} = {w1*d1} \u21d2 {w1*d1} / {w2} = {d2}` days.",
            marks,
        )
    dep_h = 6 + (k % 15)
    dur_h = 5 + ((k // 15) % 9)
    tz_diff = 4  # UTC+1 to UTC+5
    arr = (dep_h + tz_diff + dur_h) % 24
    day = "next day" if (dep_h + tz_diff + dur_h) >= 24 else "same day"
    return _mk(
        f"A direct flight leaves Porto-Novo (`UTC+1`) at `{dep_h:02d}:20` and flies `{dur_h}` hours to Karachi (`UTC+5`). Find the local arrival time in Karachi.",
        f"`{arr:02d}:20` ({day})",
        f"Karachi is `+4 h` ahead of `UTC+1`: `{dep_h}:20 + 4 h + {dur_h} h = {arr:02d}:20` ({day}).",
        marks,
    )


def gen_extra_ch05(idx, marks=None):
    k = (idx // 3) * 131 + (idx % 3) * 17 + 7
    a = 2 + (k % 14)
    b = 2 + ((k // 14) % 15)
    return _mk(
        f"Make `x` the subject of the formula `y = ({a}x + 1) / (x - {b})`.",
        f"`x = ({b}y + 1) / (y - {a})`",
        f"`xy - {b}y = {a}x + 1 \u21d2 x(y - {a}) = {b}y + 1 \u21d2 x = ({b}y + 1)/(y - {a})`.",
        marks,
        table=[["Given Formula", "Clear Fraction", "Factor Out x", "x ="], [f"y = ({a}x+1)/(x-{b})", f"y(x - {b}) = {a}x + 1", f"x(y - {a}) = {b}y + 1", "?"]],
    )


def gen_extra_ch09(idx, marks=None):
    k = idx // 3
    n = [5, 7, 8, 9, 10, 12, 15, 16, 18, 20, 24, 30, 36, 40, 45][k % 15]
    interior = round((n - 2) * 180 / n, 1)
    does = "Yes" if 360 % interior == 0 else "No"
    return _mk(
        f"Find the interior angle of a regular `{n}`-gon and prove whether congruent regular `{n}`-gons can tessellate the plane alone.",
        f"`{interior:g}\u00b0`; No (`360 \u00f7 {interior:g} = {360/interior:.2f}` is not an integer)",
        f"Interior angle `= ({n}-2)\u00d7180\u00b0/{n} = {interior:g}\u00b0`; since `{interior:g}` does not divide `360` evenly, gaps/overlaps occur.",
        marks,
    )


def gen_extra_ch13(idx, marks=None):
    k = idx // 3
    f1, f2, f3 = 4 + (k % 9), 8 + ((k // 9) % 11), 3 + ((k // 5) % 9)
    tot = f1 + f2 + f3
    mean = (f1 * 5 + f2 * 15 + f3 * 25) / tot
    return _mk(
        f"For a grouped dataset, `[0, 10)` has `f={f1}`, `[10, 20)` has `f={f2}`, `[20, 30)` has `f={f3}`. Estimate the mean (`2` d.p.) using class midpoints.",
        f"`{mean:.2f}`",
        f"Midpoints `5, 15, 25`: `({f1}\u00d75 + {f2}\u00d715 + {f3}\u00d725) / {tot} = {f1*5+f2*15+f3*25} / {tot} = {mean:.2f}`.",
        marks,
        table=[["Interval", "0 \u2264 x < 10", "10 \u2264 x < 20", "20 \u2264 x < 30"], ["Frequency f", str(f1), str(f2), str(f3)]],
    )


def gen_extra_ch14(idx, marks=None):
    k = idx // 3
    a1, a2 = 11 + (k % 13), 7 + ((k // 13) % 11)
    b1, b2 = 8 + ((k // 7) % 12), 12 + ((k // 11) % 13)
    fr = Fraction(a1, a1 + b1)
    return _mk(
        f"In a music-programme two-way table: Choir (`{a1}` Year 3, `{a2}` Year 2); Band (`{b1}` Year 3, `{b2}` Year 2). Given a chosen student is in **Year 3**, find `P(Choir \u2223 Year 3)`.",
        f"`{fr.numerator}/{fr.denominator}`",
        f"Total Year 3 `= {a1} + {b1} = {a1+b1}`; `P(Choir \u2223 Year 3) = {a1}/{a1+b1} = {fr.numerator}/{fr.denominator}`.",
        marks,
        table=[["Ensemble", "Year 3", "Year 2"], ["Choir", str(a1), str(a2)], ["Band", str(b1), str(b2)]],
    )


def make_crit_b_new(ch):
    data = {
        1: [
            ("Counting All Subsets of an `m`-Element Set", "List all subsets for `m = 1, 2, 3` and conjecture `f(m)`.", (["Set Size `m`", "1", "2", "3", "4"], [["Number of Subsets", "2", "4", "8", "?"]]), "`f(m) = 2^m` subsets (`2^m - 1` proper subsets)", "Each element independently doubles the subset count (`IN` vs `OUT`)."),
            ("Unit Fractions With Terminating vs Recurring Decimals", "Convert `1/n` for `n = 2, 3, 4, 5, 6, 8, 9, 10, 12` and inspect prime factors of `n`!", (["Denominator `n`", "2, 4, 5, 8, 10", "3, 6, 9, 12"], [["Decimal Type", "Terminating", "Recurring!"]]), "Reduced `p/q` terminates iff prime factors of `q` belong solely to `{2, 5}`!", "Because our base is `10 = 2 \u00d7 5`!"),
        ],
        12: [
            ("Archimedes' Cone : Sphere : Cylinder `1 : 2 : 3` Ratio", "Compare volumes of cone, sphere, and cylinder of radius `r` and height `H = 2r` for `r = 1, 2, 3`.", (["Radius `r` (`H=2r`)", "`V_{cone}`", "`V_{sphere}`", "`V_{cylinder}`"], [["`r = 3`", "`18\u03c0`", "`36\u03c0`", "`54\u03c0`"]]), "`V_{cone} : V_{sphere} : V_{cyl} = 1 : 2 : 3` universally", "`(2/3)\u03c0r^3 : (4/3)\u03c0r^3 : 2\u03c0r^3 = 1 : 2 : 3`."),
            ("Folding Sectors of Angle `\u03b8` Into Cones", "Fold sectors of radius `l = 12 cm` with `\u03b8 = 90\u00b0, 180\u00b0, 270\u00b0` into hollow cones and find base radius `r`.", (["Sector Angle `\u03b8`", "`90\u00b0`", "`180\u00b0`", "`270\u00b0`"], [["Cone Base Radius `r`", "`3 cm`", "`6 cm`", "?"]]), "`r / l = \u03b8 / 360\u00b0` (`so r = (\u03b8/360)l`)", "Arc length `(\u03b8/360)2\u03c0l` equals cone base circumference `2\u03c0r`!"),
        ],
        15: [
            ("Contribution Margin vs Break-Even Sensitivity", "Fix setup `F = $120` and variable cost `v = $2`, testing price `p = $3, $4, $5, $8`.", (["Selling Price `p`", "`$3`", "`$4`", "`$5`", "`$8`"], [["Break-Even `x = 120/(p-2)`", "120", "60", "40", "?"]]), "`x_{BE} = F / (p - v)` is **inversely proportional** to unit margin `m = p - v`!", "Doubling margin `(p - v)` halves break-even volume."),
            ("Sample Size vs Stratified Representation", "Compare strata quotas across total sample sizes `n = 30, 60, 90` for strata `200 : 150 : 100`.", (["Sample `n`", "`30`", "`60`", "`90`"], [["Quotas `(4 : 3 : 2)`", "`13, 10, 7`", "`27, 20, 13`", "`40, 30, 20`"]]), "Exact integer quotas occur whenever `n` is a multiple of simplified ratio sum `4+3+2 = 9`!", "Choosing `n` divisible by sum of ratio parts avoids rounding friction."),
        ],
    }
    out = []
    for idx, (title, prompt, tbl, sa, fs) in enumerate(data[ch], start=1):
        qd = _hq(
            f"**Investigation B{idx} \u2014 {title}:** {prompt}\n(a) Complete the table.\n(b) Describe the pattern.\n(c) State the general rule.\n(d) Verify and justify algebraically.",
            table_data=tbl,
        )
        out.append((qd, sa, fs))
    return out


def make_crit_d_new(ch):
    data = {
        1: [
            ("Multilingual Clinic Information Leaflet Audit", (["Group (`80` patients)", "French `F`", "Fon `N`", "Neither"], [["Count", "52", "46", "6"]]), "Use a 2-set Venn model to find how many patients read ONLY Fon (`needing Fon leaflets`) and evaluate oral/audio accessibility.", "`n(F\u2229N) = 24 \u21d2 Fon only = 22` patients", "`52 + 46 - x + 6 = 80 \u21d2 x = 24`; audio announcements reach the `6` reading neither."),
            ("School Eco-Club Three-Stream Overlap", (["Stream (`60` volunteers)", "Solar", "Compost", "Water"], [["Sign-ups", "`28`", "`25`", "`22` (`all 3 = 4`)"]]), "Given pairwise overlaps `9, 8, 7`, allocate solo team leads and discuss scheduling conflicts for overlapping volunteers.", "`56` active volunteers (`4` unassigned); overlapping members cannot attend simultaneous workshops!", "Inclusion–exclusion prevents double-booking volunteers."),
        ],
        12: [
            ("School Greenhouse Rainwater Cistern Design", (["Roof Area", "Design Storm", "Runoff", "Tank Radius"], [["`90 m^2`", "`50 mm`", "`0.85`", "`1.10 m`"]]), "Calculate harvested water (`L`) and minimum cylindrical tank height (`m`), evaluating dry-season evaporation and overflow.", "`3,825 L` (`3.825 m^3`) `\u21d2 h \u2265 1.01 m`", "`3.825 / (\u03c0 \u00d7 1.1^2) = 1.006 m`; covered lid prevents mosquito breeding & evaporation."),
            ("Biodegradable Ice-Cream Cone Packaging", (["Cone Radius `r`", "Height `h`", "Hemisphere Scoop"], [["`3 cm`", "`12 cm`", "`r = 3 cm` on top"]]), "Find total ice-cream volume (`cone + hemisphere`) in `mL` and waffle wrapper area `\u03c0rl`, discussing air-overrun in commercial ice cream.", "`V = 36\u03c0 + 18\u03c0 = 54\u03c0 \u2248 170 mL`; `CSA = 3\u03c0\u221a153 \u2248 116.6 cm^2`", "Real scoops pack `~10%` less due to air pockets."),
        ],
        15: [
            ("Zero-Deficit Community Solar-Lantern Project", (["Fixed Tooling", "Parts/Lantern", "Sponsor Donation/Unit", "Target"], [["`$180`", "`$6.50`", "`$12.50`", "`35` lanterns for elders"]]), "Determine break-even sponsorships and net surplus at `50` sponsors, evaluating maintenance battery-replacement costs.", "Break-even `= 30` sponsors; at `50` sponsors net surplus `= $120` (`funds spare batteries!`)", "`180 / (12.50 - 6.50) = 30`."),
            ("Courtyard Shade-Canopy Pre/Post Temperature Evaluation", (["Metric (`13:00`)", "Pre-Canopy (`15` days)", "Post-Canopy (`15` days)"], [["Median / `IQR`", "`36.4\u00b0C` / `3.2\u00b0C`", "`30.8\u00b0C` / `2.1\u00b0C`"]]), "Evaluate thermal impact in context and identify two meteorological confounding variables requiring control.", "`-5.6\u00b0C` cooler median + tighter consistency; control against ambient weather station & cloud cover!", "Comparing `(Courtyard - Shade-Free Reference)` isolates true canopy cooling!"),
        ],
    }
    out = []
    for idx, (title, tbl, prompt, sa, fs) in enumerate(data[ch], start=1):
        qd = _hq(f"**Modelling Task D{idx} \u2014 {title}:** {prompt}", table_data=tbl)
        out.append((qd, sa, fs))
    return out
