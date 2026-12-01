"""Enriched Verified Question Generators for MYP Mathematics 1 (14-Chapter 2027 Edition):
- Deepened sub-topic generators for Ch 01 (Scales & Timetables), Ch 05 (Mixed FDP & Recurring), Ch 07 (Flowcharts)
- Dedicated split Ch 10: Perimeter, Area, 3D Solids, Nets, Surface Area and Volume
- Dedicated split Ch 11: Coordinates, Compass Location, Scale Diagrams and Transformations
- Dedicated split Ch 12: Sets, Logical Classification and Two-Set Venn Diagrams
- Dedicated split Ch 13: Data Management, Averages, Pictograms and Line Graphs
"""
import math
from fractions import Fraction
import diagrams as D
from helpers import q

_CITIES = [
    "Nairobi", "Geneva", "Singapore", "Toronto", "Kigali", "Osaka", "porto-Novo", "Auckland",
    "Lisbon", "Santiago", "Dublin", "Seoul", "Dakar", "Tallinn", "Montevideo", "helsinki",
    "Ottawa", "Lyon", "Perth", "Zurich", "Accra", "Bergen", "Lima", "Valletta",
]
_CITIES = [c[0].upper() + c[1:] for c in _CITIES]


def gen_extra_ch01(k, marks=None):
    """Deepened Ch 01.5: Reading calibrated scales & overnight 24h timetables."""
    city = _CITIES[(k * 5) % len(_CITIES)]
    s = k // 2
    if k % 2 == 0:
        lo = 50 * (2 + (s % 17))
        step = [15, 20, 25, 40, 50][(s * 3) % 5]
        n_div = [4, 5, 6, 8][(s * 5) % 4]
        hi = lo + step * n_div
        tick = 1 + (s % (n_div - 1))
        reading = lo + tick * step
        qd = q(
            f"A graduated laboratory cylinder in {city} has `{n_div}` equal subdivisions between `{lo} mL` and `{hi} mL`. The liquid meniscus sits `{tick}` division{'s' if tick != 1 else ''} above `{lo} mL`. State the volume reading.",
            table_data=(["Lower Mark", "Upper Mark", "Equal Spaces", "Divisions Above Lower", "Reading (`mL`)"],
                        [[f"{lo}", f"{hi}", f"{n_div}", f"{tick}", "?"]]),
            marks=marks,
        )
        return qd, f"`{reading} mL`", f"One division `= ({hi} - {lo}) \u00f7 {n_div} = {step} mL \u21d2 {lo} + {tick}\u00d7{step} = {reading} mL`."
    dep_h = 20 + (s % 4)
    dep_m = 5 * (1 + ((s * 3) % 11))
    dur_h = 3 + ((s * 5) % 6)
    dur_m = 5 * (1 + ((s * 7) % 11))
    tot_m = dep_h * 60 + dep_m + dur_h * 60 + dur_m
    arr_h, arr_m = divmod(tot_m % (24 * 60), 60)
    qd = q(
        f"An overnight sleeper train departs {city} Central at `{dep_h:02d}:{dep_m:02d}` on a `{dur_h} h {dur_m} min` journey. State the arrival time next morning in `24`-hour clock notation.",
        marks=marks,
    )
    return qd, f"`{arr_h:02d}:{arr_m:02d}`", f"Adding `{dur_h} h {dur_m} min` across `24:00 = 00:00` lands at `{arr_h:02d}:{arr_m:02d}`."


def gen_extra_ch05(k, marks=None):
    """Deepened Ch 05.5: Mixed fraction-decimal exact arithmetic & recurring dot notation."""
    s = k // 2
    if k % 2 == 0:
        a_dec = [0.25, 0.5, 0.75, 1.25, 1.5, 1.75, 2.25, 2.5, 3.25, 3.5][s % 10]
        a_fr = Fraction(a_dec)
        b_num = 1 + ((s * 3) % 5)
        b_den = [3, 5, 7, 9][(s * 5) % 4]
        if math.gcd(b_num, b_den) != 1:
            b_num = 1
        b_fr = Fraction(b_num, b_den)
        div_fr = [Fraction(1, 2), Fraction(1, 4), Fraction(3, 4), Fraction(1, 5), Fraction(2, 5)][(s * 7) % 5]
        res = (a_fr + b_fr) / div_fr
        qd = q(
            f"Evaluate the combined rational expression **exactly** as a simplified fraction without rounding: `({a_dec} + {b_fr.numerator}/{b_fr.denominator}) \u00f7 {float(div_fr):g}`.",
            marks=marks,
        )
        ans_s = f"`{res.numerator}/{res.denominator}`" if res.denominator != 1 else f"`{res.numerator}`"
        return qd, ans_s, f"`({a_fr} + {b_fr}) \u00f7 {div_fr} = ({a_fr + b_fr}) \u00d7 {1/div_fr} = {res}`."
    pairs = [
        (1, 3, "0.3\u0307"), (2, 3, "0.6\u0307"), (1, 6, "0.16\u0307"), (5, 6, "0.83\u0307"),
        (1, 9, "0.1\u0307"), (2, 9, "0.2\u0307"), (4, 9, "0.4\u0307"), (5, 9, "0.5\u0307"),
        (7, 9, "0.7\u0307"), (8, 9, "0.8\u0307"), (1, 11, "0.0\u03079\u0307"), (2, 11, "0.1\u03078\u0307"),
        (3, 11, "0.2\u03077\u0307"), (5, 11, "0.4\u03075\u0307"), (7, 11, "0.6\u03073\u0307"), (9, 11, "0.8\u03071\u0307"),
        (5, 12, "0.416\u0307"), (7, 12, "0.583\u0307"), (11, 12, "0.916\u0307"),
        (2, 15, "0.13\u0307"), (7, 15, "0.46\u0307"), (8, 15, "0.53\u0307"), (11, 15, "0.73\u0307"), (13, 15, "0.86\u0307"),
    ]
    n, d, dot = pairs[s % len(pairs)]
    whole = s // len(pairs)
    n_tot = whole * d + n
    dot_full = f"{whole}.{dot.split('.')[1]}"
    qd = q(
        f"Convert the rational fraction `{n_tot}/{d}` into a decimal using **recurring over-dot notation**.",
        table_data=(["Fraction", "Division `n \u00f7 d`", "Recurring Dot Form"], [[f"`{n_tot}/{d}`", "?", "?"]]),
        marks=marks,
    )
    return qd, f"`{dot_full}`", f"`{n_tot} \u00f7 {d}` repeats periodically as `{dot_full}`."


def gen_extra_ch07(k, marks=None):
    """Deepened Ch 07.5: Looping sequence flowcharts."""
    x0 = 1 + (k % 9)
    mult = 2 if k % 3 != 0 else 3
    add = 1 + ((k * 5) % 7)
    cap = 24 + 5 * ((k * 7) % 17)
    seq = [x0]
    cur = x0
    while cur <= cap:
        cur = mult * cur + add
        seq.append(cur)
    qd = q(
        f"An algorithmic flowchart loop begins with `x = {x0}` and repeatedly applies `x \u2190 {mult}x + {add}` until `x > {cap}`, then halts. List all generated values after `{x0}` and state the final output.",
        diag_fn=D.flowchart_diagram, diag_h=56,
        diag_kwargs={"start_lbl": f"x = {x0}", "step1": f"x \u2190 {mult}x + {add}", "decision": f"x > {cap}?", "yes_lbl": "Stop", "no_lbl": "Loop"},
        marks=marks,
    )
    trace_s = " \u2192 ".join(map(str, seq))
    return qd, f"`{seq[-1]}` (trace `{trace_s}`)", f"Iterating `{mult}x + {add}` gives `{trace_s}`, stopping at `{seq[-1]} > {cap}`."


def gen_ch10(k, marks=None):
    """Ch 10: Perimeter, Area, 3D Solids, Nets, Surface Area and Volume."""
    v = k % 10
    s = k // 10
    city = _CITIES[(k * 3) % len(_CITIES)]
    if v in (0, 1):
        b = 7 + ((s * 5 + v * 3) % 21)
        h = 4 + ((s * 7 + v * 2) % 14)
        sl = h + 2 + ((s + v) % 5)
        per = 2 * (b + sl)
        area = b * h
        qd = q(
            f"A ceramic parallelogram tile in {city} has base `{b} cm`, perpendicular height `{h} cm`, and slant side `{sl} cm`. Calculate its perimeter and area.",
            diag_fn=D.mensuration_shape, diag_h=58,
            diag_kwargs={"kind": "parallelogram", "dims": (f"{b} cm", f"{h} cm", f"{sl} cm")},
            marks=marks,
        )
        return qd, f"`P = {per} cm`, `A = {area} cm^2`", f"`P = 2({b} + {sl}) = {per} cm`; `A = {b} \u00d7 {h} = {area} cm^2` (ignoring slant `{sl} cm` for area!)."
    if v == 2:
        b = 6 + 2 * (s % 16)
        h = 5 + ((s * 5) % 17)
        area = (b * h) // 2
        qd = q(
            f"A triangular solar canopy in {city} has area `{area} m^2` and base `{b} m`. Find its perpendicular altitude `h`.",
            diag_fn=D.mensuration_shape, diag_h=56,
            diag_kwargs={"kind": "triangle", "dims": (f"b = {b} m", "h = ?")},
            marks=marks,
        )
        return qd, f"`h = {h} m`", f"`(1/2)({b})h = {area} \u21d2 h = {2*area}/{b} = {h} m`."
    if v in (3, 4):
        W = 10 + ((s * 3 + v) % 16)
        H = 9 + ((s * 5 + v * 2) % 14)
        w1 = 3 + ((s + v) % 5)
        h1 = 3 + ((s * 2 + v) % 5)
        per = 2 * (W + H)
        area = W * h1 + w1 * (H - h1)
        qd = q(
            f"A compound `L`-shaped timber deck in {city} has outer width `{W} m`, outer height `{H} m`, left wing width `{w1} m`, and bottom wing height `{h1} m`. Calculate its outer perimeter and total floor area.",
            diag_fn=D.mensuration_shape, diag_h=58,
            diag_kwargs={"kind": "L_shape", "dims": (f"{W} m", f"{H} m", f"{w1} m", f"{h1} m")},
            marks=marks,
        )
        return qd, f"`P = {per} m`, `A = {area} m^2`", f"Inner steps `{W-w1} m` and `{H-h1} m \u21d2 P = 2({W}+{H}) = {per} m`; `A = {W}\u00d7{h1} + {w1}\u00d7{H-h1} = {area} m^2`."
    if v == 5:
        m2 = Fraction(12 + 3 * (s % 23), 10)
        cm2 = int(m2 * 10000)
        cm3_val = cm2 * (2 + (s % 3))
        qd = q(
            f"Convert a garden bed area of `{float(m2):g} m^2` into `cm^2`, and convert a tank volume of `{cm3_val} cm^3` into litres (`L`).",
            table_data=(["Area (`m^2`)", "Area (`cm^2`)", "Volume (`cm^3`)", "Capacity (`L`)"], [[f"{float(m2):g}", "?", f"{cm3_val}", "?"]]),
            marks=marks,
        )
        lit = cm3_val / 1000
        return qd, f"`{cm2:,} cm^2`; `{lit:g} L`", f"`{float(m2):g} \u00d7 10,000 = {cm2:,} cm^2`; `{cm3_val} \u00f7 1,000 = {lit:g} L`."
    if v == 6:
        n = 3 + (s % 18)
        if (s // 18) % 2 == 0:
            V, E, F = 2 * n, 3 * n, n + 2
            solid_desc = f"convex `{n}`-gonal prism (with two `{n}`-sided bases and `{n}` rectangular side faces)"
            row_lbl = f"`{n}`-gonal prism"
        else:
            V, E, F = n + 1, 2 * n, n + 1
            solid_desc = f"convex `{n}`-gonal pyramid (with one `{n}`-sided base and `{n}` triangular lateral faces)"
            row_lbl = f"`{n}`-gonal pyramid"
        qd = q(
            f"A {solid_desc} is modelled for an architecture display. State its `(F, V, E)` counts and verify Euler's polyhedron formula `V - E + F = 2`.",
            table_data=(["Solid", "Faces `F`", "Vertices `V`", "Edges `E`", "`V - E + F`"], [[row_lbl, "?", "?", "?", "?"]]),
            marks=marks,
        )
        return qd, f"`F = {F}, V = {V}, E = {E}`; `{V} - {E} + {F} = 2`", f"Counting faces, vertices, and edges gives `V = {V}`, `E = {E}`, `F = {F}`, confirming `{V} - {E} + {F} = 2`."
    if v in (7, 8):
        l = 6 + ((s * 3 + v) % 17)
        w = 4 + ((s * 5 + v * 2) % 13)
        h = 3 + ((s * 7 + v) % 11)
        tsa = 2 * (l * w + l * h + w * h)
        vol = l * w * h
        qd = q(
            f"A closed rectangular storage crate in {city} measures `{l} cm \u00d7 {w} cm \u00d7 {h} cm`. Calculate its total surface area `TSA` (from its `6`-face net) and volume `V`.",
            diag_fn=D.mensuration_shape, diag_h=58,
            diag_kwargs={"kind": "cuboid", "dims": (f"{l} cm", f"{w} cm", f"{h} cm")},
            marks=marks,
        )
        return qd, f"`TSA = {tsa} cm^2`, `V = {vol} cm^3`", f"`TSA = 2({l*w} + {l*h} + {w*h}) = {tsa} cm^2`; `V = {l}\u00d7{w}\u00d7{h} = {vol} cm^3`."
    triples = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (7, 24, 25)]
    a, b, c = triples[s % len(triples)]
    L = 10 + 3 * ((s * 5) % 19)
    a_cross = (a * b) // 2
    tsa = 2 * a_cross + (a + b + c) * L
    vol = a_cross * L
    qd = q(
        f"A right-triangular prism drainage trough has perpendicular legs `{a} cm` and `{b} cm`, hypotenuse `{c} cm`, and length `{L} cm`. Find its total surface area `TSA` and volume `V`.",
        diag_fn=D.mensuration_shape, diag_h=58,
        diag_kwargs={"kind": "tri_prism", "dims": (f"{a} cm", f"{b} cm", f"{L} cm")},
        marks=marks,
    )
    return qd, f"`TSA = {tsa} cm^2`, `V = {vol} cm^3`", f"`2({a_cross}) + ({a}+{b}+{c})\u00d7{L} = {tsa} cm^2`; `V = {a_cross}\u00d7{L} = {vol} cm^3`."


def gen_ch11(k, marks=None):
    """Ch 11: Coordinates, Compass Location, Scale Diagrams and Transformations."""
    v = k % 10
    s = k // 10
    city = _CITIES[(k * 7) % len(_CITIES)]
    if v == 0:
        dirs = [("N", "S"), ("NE", "SW"), ("E", "W"), ("SE", "NW"), ("NW", "SE"), ("SW", "NE"), ("S", "N"), ("W", "E")]
        d1, d2 = dirs[s % len(dirs)]
        cm_d = 3 + ((s * 5) % 17)
        scale_m = [150, 200, 250, 400, 500][(s * 3) % 5]
        km = (cm_d * scale_m) / 1000
        qd = q(
            f"On a harbour navigation chart near {city} (`scale 1 cm : {scale_m} m`), Beacon `B` lies `{d1}` of Pier `P` at map distance `{cm_d} cm`. State the compass direction of `P` from `B` and the real distance in `km`.",
            table_data=(["Direction `B` from `P`", "Map Length", "Scale", "Direction `P` from `B` / Real `km`"], [[d1, f"{cm_d} cm", f"1 cm : {scale_m} m", "?"]]),
            marks=marks,
        )
        return qd, f"`{d2}`; `{km:g} km`", f"Opposite of `{d1}` is `{d2}`; real distance `= {cm_d}\u00d7{scale_m} = {cm_d*scale_m} m = {km:g} km`."
    if v in (1, 2):
        x1 = -(1 + ((s * 3 + v) % 7))
        x2 = 2 + ((s * 5 + v * 2) % 7)
        y1 = -(1 + ((s * 7 + v) % 6))
        y2 = 2 + ((s * 2 + v) % 6)
        mx = Fraction(x1 + x2, 2)
        my = Fraction(y1 + y2, 2)
        qd = q(
            f"Three vertices of an axis-aligned rectangle `ABCD` are `A({x1}, {y2})`, `B({x2}, {y2})`, and `C({x2}, {y1})`. Find the fourth vertex `D` and the diagonal midpoint `M`.",
            diag_fn=D.coord_grid, diag_h=58,
            diag_kwargs={"xlim": (-8, 9), "ylim": (-7, 8), "points": [(x1, y2, "A"), (x2, y2, "B"), (x2, y1, "C")]},
            marks=marks,
        )
        return qd, f"`D({x1}, {y1})`, `M({float(mx):g}, {float(my):g})`", f"`D` shares `x={x1}` with `A` and `y={y1}` with `C`; `M = (({x1}+{x2})/2, ({y2}+{y1})/2)`."
    if v in (3, 4):
        px = -4 + ((s * 3 + v) % 9)
        py = -3 + ((s * 5 + v * 2) % 8)
        dx = (2 + (s % 6)) if v == 3 else -(2 + ((s * 2) % 6))
        dy = -(1 + ((s * 3) % 5)) if v == 3 else (1 + ((s * 4) % 5))
        qx, qy = px + dx, py + dy
        qd = q(
            f"Translate vertex `P({px}, {py})` by `{abs(dx)}` units {'right' if dx > 0 else 'left'} and `{abs(dy)}` units {'up' if dy > 0 else 'down'} to `P'`, and state the inverse translation.",
            diag_fn=D.coord_grid, diag_h=56,
            diag_kwargs={"xlim": (-9, 9), "ylim": (-8, 8), "points": [(px, py, "P")]},
            marks=marks,
        )
        inv = f"{abs(dx)} {'left' if dx > 0 else 'right'}, {abs(dy)} {'down' if dy > 0 else 'up'}"
        return qd, f"`P'({qx}, {qy})`; inverse: `{inv}`", f"`({px} + ({dx}), {py} + ({dy})) = ({qx}, {qy})`."
    if v in (5, 6):
        px = 2 + ((s * 3 + v) % 7)
        py = -5 + ((s * 5 + v * 2) % 10)
        if py == 0:
            py = 3
        if v == 5:
            if s % 2 == 0:
                rx, ry = -px, py
                line_lbl = "the `y`-axis (`x = 0`)"
            else:
                rx, ry = px, -py
                line_lbl = "the `x`-axis (`y = 0`)"
        else:
            m = 1 + (s % 4)
            rx, ry = 2 * m - px, py
            line_lbl = f"the vertical mirror line `x = {m}`"
        dkw_ref = {"xlim": (-8, 8), "ylim": (-6, 6), "points": [(px, py, "P"), (rx, ry, "P'")]}
        if v == 5:
            dkw_ref["mirror_axis"] = "y" if s % 2 == 0 else "x"
        qd = q(
            f"Find the image coordinates `P'` when point `P({px}, {py})` is reflected across {line_lbl}.",
            diag_fn=D.coord_grid, diag_h=56,
            diag_kwargs=dkw_ref,
            marks=marks,
        )
        return qd, f"`P'({rx}, {ry})`", f"Equal perpendicular distance across {line_lbl} maps `({px}, {py}) \u2192 ({rx}, {ry})`."
    if v in (7, 8):
        px = 1 + ((s * 3 + v) % 8)
        py = 2 + ((s * 5 + v * 2) % 7)
        if px == py:
            py += 1
        mode = (s + v) % 3
        if mode == 0:
            desc, rx, ry = "`90\u00b0` clockwise", py, -px
        elif mode == 1:
            desc, rx, ry = "`90\u00b0` anticlockwise", -py, px
        else:
            desc, rx, ry = "`180\u00b0`", -px, -py
        qd = q(
            f"Rotate point `A({px}, {py})` by {desc} about the origin `(0, 0)` and state the coordinates of its image `A'`.",
            diag_fn=D.coord_grid, diag_h=56,
            diag_kwargs={"xlim": (-9, 9), "ylim": (-9, 9), "points": [(px, py, "A"), (rx, ry, "A'")]},
            marks=marks,
        )
        return qd, f"`A'({rx}, {ry})`", f"About `(0,0)`, {desc} maps `({px}, {py}) \u2192 ({rx}, {ry})`."
    shapes = [
        ("equilateral triangle", 3, 3, 3),
        ("square", 4, 4, 4),
        ("regular pentagon", 5, 5, 5),
        ("regular hexagon", 6, 6, 6),
        ("regular heptagon", 7, 7, 7),
        ("regular octagon", 8, 8, 8),
        ("regular nonagon", 9, 9, 9),
        ("regular decagon", 10, 10, 10),
        ("regular dodecagon", 12, 12, 12),
        ("non-square rhombus", 2, 2, 4),
    ]
    nm, ls, rs, nsides = shapes[s % len(shapes)]
    side_cm = 4 + ((s * 3) % 19)
    perim = nsides * side_cm
    art = "An" if nm[0].lower() in "aeiou" else "A"
    qd = q(
        f"{art} **{nm}** has side length `{side_cm} cm`. State its number of **lines of reflection symmetry**, its **order of rotational symmetry**, and its perimeter.",
        table_data=(["Polygon", "Lines of Symmetry", "Rotational Order", "Perimeter (`cm`)"], [[nm.title(), "?", "?", "?"]]),
        marks=marks,
    )
    return qd, f"`{ls}` lines, order `{rs}`, `P = {perim} cm`", f"A {nm} has `{ls}` mirror lines, rotational order `{rs}`, and perimeter `{nsides} \u00d7 {side_cm} = {perim} cm`."


def gen_ch12(k, marks=None):
    """Ch 12: Sets, Logical Classification and Two-Set Venn Diagrams."""
    v = k % 10
    s = k // 10
    city = _CITIES[(k * 5) % len(_CITIES)]
    if v in (0, 1):
        N = 9 + ((s * 3 + v * 5) % 22)
        A = {x for x in range(2, N + 1) if all(x % d != 0 for d in range(2, int(math.isqrt(x)) + 1))}
        B = {x for x in range(1, N + 1) if x % 2 == 1} if v == 0 else {x for x in range(1, N + 1) if x % 3 == 0}
        b_lbl = "odd numbers" if v == 0 else "multiples of 3"
        inter = sorted(A & B)
        comp_u = sorted(set(range(1, N + 1)) - (A | B))
        qd = q(
            f"Given universal set `U = {{1, 2, \u2026, {N}}}`, `A = {{primes in U}}`, and `B = {{{b_lbl} in U}}`, list `A \u2229 B` and `(A \u222a B)'`, and state `n(A \u2229 B)`.",
            diag_fn=D.venn2, diag_h=56,
            diag_kwargs={"label_a": "Primes A", "label_b": "Set B", "only_a": f"n={len(A-B)}", "both": f"n={len(inter)}", "only_b": f"n={len(B-A)}", "outside": f"n={len(comp_u)}"},
            marks=marks,
        )
        inter_s = ", ".join(map(str, inter))
        comp_s = ", ".join(map(str, comp_u))
        return qd, f"`A \u2229 B = {{{inter_s}}}` (`n = {len(inter)}`), `(A \u222a B)' = {{{comp_s}}}`", f"Common elements in `1..{N}` give `A \u2229 B = {{{inter_s}}}`; elements outside `A \u222a B` give `(A \u222a B)'`."
    if v in (2, 3, 4):
        both = 5 + ((s * 3 + v) % 14)
        only_a = 7 + ((s * 5 + v * 2) % 17)
        only_b = 6 + ((s * 7 + v * 3) % 16)
        neither = 2 + ((s * 2 + v) % 9)
        nU = only_a + both + only_b + neither
        nA, nB = only_a + both, only_b + both
        qd = q(
            f"In a survey of `{nU}` students in {city}, `{nA}` play Basketball (`B`), `{nB}` play Volleyball (`V`), and `{neither}` play neither sport. Find `n(B \u2229 V)` and the number who play **Basketball only**.",
            diag_fn=D.venn2, diag_h=56,
            diag_kwargs={"label_a": f"B ({nA})", "label_b": f"V ({nB})", "only_a": "?", "both": "x", "only_b": "?", "outside": str(neither)},
            marks=marks,
        )
        return qd, f"`n(B \u2229 V) = {both}`, Basketball only `= {only_a}`", f"`n(B \u222a V) = {nU} - {neither} = {nU-neither}`; `x = {nA} + {nB} - {nU-neither} = {both}`; `B` only `= {nA} - {both} = {only_a}`."
    if v == 5:
        m = 2 + (s % 12)
        topics = [
            "elective robotics sensors", "laboratory metal specimens", "musical scale notes",
            "herbarium leaf species", "geometric transformation tiles", "primary pigment canisters",
        ]
        ctx = topics[(s // 12 + s) % len(topics)]
        qd = q(
            f"A finite set `S` of {ctx} contains `n(S) = {m}` distinct elements. How many **total subsets** and how many **proper subsets** (`S' \u2282 S`) does `S` have?",
            table_data=(["Cardinality `n(S)`", "Total Subsets `2^n`", "Proper Subsets `2^n - 1`"], [[str(m), "?", "?"]]),
            marks=marks,
        )
        return qd, f"`{2**m}` subsets (`{2**m - 1}` proper)", f"Each element is in or out (`2^{m} = {2**m}`), minus `S` itself (`{2**m - 1}`)."
    if v in (6, 7):
        ab = 8 + ((s * 3 + v) % 13)
        a_nb = 10 + ((s * 5 + v * 2) % 15)
        na_b = 6 + ((s * 7 + v) % 14)
        na_nb = 4 + ((s * 2 + v) % 11)
        tot = ab + a_nb + na_b + na_nb
        qd = q(
            f"In a geology Carroll classification of `{tot}` mineral specimens in {city}, `{ab + a_nb}` are Igneous (`I`), `{ab + na_b}` are Magnetic (`M`), and `{ab}` are **both** Igneous and Magnetic. Find `n(I' \u2229 M')` (neither).",
            table_data=(["", "`M`", "`M'`", "Total"], [["`I`", str(ab), "?", str(ab + a_nb)], ["`I'`", "?", "?", "?"], ["Total", str(ab + na_b), "?", str(tot)]]),
            marks=marks,
        )
        return qd, f"`n(I' \u2229 M') = {na_nb}`", f"`I \u2229 M' = {a_nb}`, `I' \u2229 M = {na_b} \u21d2` neither `= {tot} - ({ab}+{a_nb}+{na_b}) = {na_nb}`."
    words = [
        "GEOMETRY", "STATISTICS", "PROPORTION", "SYMMETRY", "EQUIVALENCE", "PARALLEL", "TRIANGLE",
        "FRACTION", "ALGEBRAIC", "QUOTIENT", "PERIMETER", "CYLINDER", "COORDINATE", "ROTATION",
        "REFLECTION", "BISECTOR", "POLYGONAL", "HEXAGONAL", "OCTAGONAL", "PENTAGON", "NUMERATOR",
        "DENOMINATOR", "ESTIMATION", "INTERVALS", "CAPACITY", "FREQUENCY", "HISTOGRAM", "RATIONAL",
        "SEQUENCE", "VARIABLES", "EQUATIONS", "MULTIPLES", "CARDINAL", "COMPOSITE", "CENTIMETRE", "KILOMETRE",
    ]
    w = words[(s * 2 + (v - 8)) % len(words)]
    distinct = sorted(set(w))
    vowels = sorted(set(w) & set("AEIOU"))
    qd = q(
        f"Let `L` be the set of distinct letters in the word `'{w}'` and `V` the subset of vowels in `L`. State `n(L)`, `n(V)`, and `n(L \u2229 V')` (distinct consonants).",
        marks=marks,
    )
    dist_s = ", ".join(distinct)
    vow_s = ", ".join(vowels)
    return qd, f"`n(L) = {len(distinct)}`, `n(V) = {len(vowels)}`, consonants `= {len(distinct) - len(vowels)}`", f"`L = {{{dist_s}}}` (`n = {len(distinct)}`), `V = {{{vow_s}}}`."


def gen_ch13(k, marks=None):
    """Ch 13: Data Management, Averages, Pictograms and Line Graphs."""
    v = k % 10
    s = k // 10
    city = _CITIES[(k * 3) % len(_CITIES)]
    if v in (0, 1):
        key_v = [8, 12, 16, 20, 24, 28][(s + v) % 6]
        full = 2 + ((s * 3 + v) % 7)
        frac_num = [1, 2, 3][(s * 5 + v) % 3]
        total = full * key_v + (frac_num * key_v) // 4
        target_icons = 3 + (s % 4)
        target_books = target_icons * key_v + key_v // 2
        qd = q(
            f"In a {city} school library pictogram, `1 book icon = {key_v} books`. Homeroom A has `{full}` full icons and `{frac_num}/4` of an icon. Calculate Homeroom A's books, and state how many icons represent `{target_books}` books.",
            table_data=(["Key (`1 icon`)", "Homeroom A Icons", "Homeroom A Books", f"Icons for `{target_books}`"], [[f"{key_v} books", f"`{full} {frac_num}/4`", "?", "?"]]),
            marks=marks,
        )
        return qd, f"`{total}` books; `{target_icons} 1/2` icons", f"`{full}\u00d7{key_v} + ({frac_num}/4)\u00d7{key_v} = {total}`; `{target_books} \u00f7 {key_v} = {target_icons} 1/2`."
    if v in (2, 3):
        tot = [60, 72, 90, 120][(s + v) % 4]
        deg_per = 360 // tot
        w_f = (tot // 4) + ((s * 2 + v) % 7)
        b_f = (tot // 5) + ((s * 3 + v) % 6)
        c_f = (tot // 6) + ((s + v) % 5)
        rem = tot - (w_f + b_f + c_f)
        a1, a2, a3, a4 = w_f * deg_per, b_f * deg_per, c_f * deg_per, rem * deg_per
        qd = q(
            f"In a morning transport survey of `N = {tot}` students in {city}, `{w_f}` walk, `{b_f}` take the bus, `{c_f}` cycle, and `{rem}` travel by car. Calculate all four pie-chart sector angles.",
            diag_fn=D.pie_chart, diag_h=58,
            diag_kwargs={"slices": (("Walk", a1), ("Bus", a2), ("Cycle", a3), ("Car", a4))},
            marks=marks,
        )
        return qd, f"`{a1}\u00b0, {a2}\u00b0, {a3}\u00b0, {a4}\u00b0`", f"`360\u00b0/{tot} = {deg_per}\u00b0` per student `\u21d2 {a1}\u00b0 + {a2}\u00b0 + {a3}\u00b0 + {a4}\u00b0 = 360\u00b0`."
    if v in (4, 5):
        f0 = 1 + ((s + v) % 4)
        f1 = 3 + ((s * 2 + v) % 5)
        f2 = 9 + ((s * 3 + v) % 6)
        f3 = 3 + ((s * 5 + v) % 5)
        f4 = 1 + ((s * 7 + v) % 4)
        n = f0 + f1 + f2 + f3 + f4
        sfx = 0 * f0 + 1 * f1 + 2 * f2 + 3 * f3 + 4 * f4
        mean_v = round(sfx / n, 2)
        # Compute exact median from cumulative counts
        counts = [(0, f0), (1, f1), (2, f2), (3, f3), (4, f4)]
        expanded = []
        for val_x, cnt in counts:
            expanded.extend([val_x] * cnt)
        med = expanded[n // 2] if n % 2 == 1 else (expanded[n // 2 - 1] + expanded[n // 2]) / 2
        qd = q(
            f"A football tournament frequency table in {city} records goals scored per match: `0` (`{f0}`), `1` (`{f1}`), `2` (`{f2}`), `3` (`{f3}`), `4` (`{f4}`). Find total matches `n`, mode, median, range, and mean (to `2` d.p.).",
            diag_fn=D.bar_chart, diag_h=56,
            diag_kwargs={"cats": ("0", "1", "2", "3", "4"), "vals": (f0, f1, f2, f3, f4), "y_max": 16, "y_step": 4},
            marks=marks,
        )
        return qd, f"`n = {n}`, Mode `= 2`, Median `= {med:g}`, Range `= 4`, Mean `= {mean_v:.2f}`", f"`\u03a3f = {n}`, `\u03a3fx = {sfx} \u21d2` Mean `= {sfx}/{n} \u2248 {mean_v:.2f}`."
    if v in (6, 7):
        n_old = 3 + ((s + v) % 7)
        m_old = 11 + ((s * 3 + v * 2) % 15)
        jump = 1 + ((s * 2 + v) % 4)
        m_new = m_old + jump
        added = (n_old + 1) * m_new - n_old * m_old
        qd = q(
            f"Across `{n_old}` mathematics quizzes in {city}, a student's mean score is `{m_old}`. After one additional quiz, the mean of all `{n_old + 1}` quizzes rises to `{m_new}`. Find the score earned on the additional quiz.",
            marks=marks,
        )
        return qd, f"`{added}`", f"New total `({n_old+1})\u00d7{m_new} = {(n_old+1)*m_new}` minus old total `{n_old}\u00d7{m_old} = {n_old*m_old}` gives `{added}`."
    t0 = 14 + ((s * 3 + v) % 13)
    d1 = 1 + ((s + v) % 3)
    d2 = 5 + ((s * 2 + v) % 5)
    temps = [t0, t0 + d1, t0 + d1 + d2, t0 + d1 + d2 - 2, t0 + 1]
    rng = max(temps) - min(temps)
    qd = q(
        f"A solar greenhouse line graph in {city} records hourly temperatures from `08:00` to `12:00`: `{temps[0]}\u00b0C, {temps[1]}\u00b0C, {temps[2]}\u00b0C, {temps[3]}\u00b0C, {temps[4]}\u00b0C`. Find the range, mean, and the `1`-hour interval of steepest temperature rise.",
        table_data=(["Time", "08:00", "09:00", "10:00", "11:00", "12:00"], [["Temp (`\u00b0C`)", *map(str, temps)]]),
        marks=marks,
    )
    mn = sum(temps) / 5
    return qd, f"Range `= {rng}\u00b0C`, Mean `= {mn:g}\u00b0C`, steepest `09:00\u201310:00` (`+{d2}\u00b0C`)", f"`{max(temps)} - {min(temps)} = {rng}\u00b0C`; sum `{sum(temps)}/5 = {mn:g}\u00b0C`; jump `+{d2}\u00b0C` from `09:00` to `10:00`."


def make_crit_b_split(ch):
    data = {
        10: [
            ("Fixed-Perimeter Rectangles & Maximum Area", "List integer-sided rectangles `(w, l)` of fixed perimeter `P = 24 cm` and compare their areas.",
             (["`w \u00d7 l (cm)`", "1\u00d711", "2\u00d710", "3\u00d79", "4\u00d78", "6\u00d76"], [["Area (`cm^2`)", "11", "20", "27", "?", "?"]]),
             "`4\u00d78 = 32 cm^2`, `6\u00d76 = 36 cm^2` (maximum at square `w = l = P/4`)",
             "`(6 - d)(6 + d) = 36 - d^2 \u2264 36`, maximised when `d = 0`."),
            ("Painted `n \u00d7 n \u00d7 n` Cube Faces", "Paint the outside of an `n \u00d7 n \u00d7 n` cube (`n = 2, 3, 4, 5`) and slice into `n^3` unit cubes.",
             (["`n`", "2", "3", "4", "5"], [["`3` faces / `2` faces / `0` faces", "8 / 0 / 0", "8 / 12 / 1", "8 / 24 / 8", "?"]]),
             "`3` faces `= 8`, `2` faces `= 12(n-2)`, `0` faces `= (n-2)^3`",
             "Corners (`8`), edges (`12(n-2)`), faces (`6(n-2)^2`), and interior `(n-2)^3` sum to `n^3`."),
        ],
        11: [
            ("Repeated `90\u00b0` Anticlockwise Rotations Around `(0, 0)`", "Rotate `P(a, b) = (3, 1)` repeatedly by `90\u00b0` anticlockwise `1, 2, 3, 4` times.",
             (["Quarter-Turns `k`", "0", "1 (`90\u00b0`)", "2 (`180\u00b0`)", "3 (`270\u00b0`)", "4 (`360\u00b0`)"], [["Coordinates", "(3, 1)", "(-1, 3)", "(-3, -1)", "?", "?"]]),
             "Period-`4` cycle `(a,b) \u2192 (-b,a) \u2192 (-a,-b) \u2192 (b,-a) \u2192 (a,b)` (`(1, -3)` at `k=3`)",
             "Four `90\u00b0` turns complete `360\u00b0`, so `k` turns depends only on `k mod 4`!"),
            ("Two Parallel Mirror Lines `x = 0` Then `x = m`", "Reflect `P(1, 2)` across `x = 0` (`y`-axis), then reflect that image across `x = m` for `m = 2, 3, 4, 5`.",
             (["Second Mirror `x = m`", "`m = 2`", "`m = 3`", "`m = 4`", "`m = 5`"], [["Final `P''` / Net Shift from `P(1,2)`", "(5, 2) / +4", "(7, 2) / +6", "? / ?", "? / ?"]]),
             "Net single transformation is a horizontal translation by `+2m` (`(9,2)` and `(11,2)`)",
             "`x \u2192 -x \u2192 2m - (-x) = x + 2m`: two reflections across parallel mirrors separated by `m` translate by `2m`!"),
        ],
        12: [
            ("Subsets of a Finite Set of Size `n`", "Count all subsets (including `\u2205` and the set itself) for sets of size `n = 0, 1, 2, 3, 4`.",
             (["Set size `n`", "0", "1", "2", "3", "4"], [["Number of Subsets", "1", "2", "4", "?", "?"]]),
             "Total subsets `= 2^n` (`8` for `n=3`, `16` for `n=4`)",
             "Each new element doubles subsets (`with` vs `without` that element)."),
            ("De Morgan Complement Discovery on `U = {1..10}`", "Compare `(A \u222a B)'` against `A' \u2229 B'` and `(A \u2229 B)'` against `A' \u222a B'` across three test pairs `(A, B)`.",
             (["Identity Tested", "`(A \u222a B)'`", "`A' \u2229 B'`", "`(A \u2229 B)'`", "`A' \u222a B'`"], [["Venn Regions", "Outside", "Outside", "3 non-lens regions", "?"]]),
             "`(A \u222a B)' = A' \u2229 B'` and `(A \u2229 B)' = A' \u222a B'` identically!",
             "'Neither A nor B' means 'not A AND not B', proving De Morgan's first law visually."),
        ],
        13: [
            ("Effect of Linear Scaling `y = kx + c` on Mean & Range", "Transform `{2, 5, 6, 11}` (`mean 6, range 9`) by adding `+4`, multiplying `\u00d73`, and applying `3x + 4`.",
             (["Dataset", "Original", "`x + 4`", "`3x`", "`3x + 4`"], [["Mean / Range", "6 / 9", "10 / 9", "18 / 27", "? / ?"]]),
             "New Mean `= k\u00b7mean + c` (`22`), New Range `= k\u00b7range` (`27`—unaffected by `+c`!)",
             "Shifting every score by `+c` shifts both max and min equally (`(max+c)-(min+c) = max-min`)."),
            ("Deviations From the Mean `(x_i - x\u0304)`", "Compute signed deviations `(x_i - x\u0304)` and their sum `\u03a3(x_i - x\u0304)` for `{3, 4, 8}`, `{2, 5, 7, 10}`, and any third list.",
             (["List", "`{3, 4, 8}` (`x\u0304=5`)", "`{2, 5, 7, 10}` (`x\u0304=6`)", "Your List"], [["Deviations / Sum", "`-2,-1,+3` / `0`", "`-4,-1,+1,+4` / `?`", "? / ?"]]),
             "`\u03a3(x_i - x\u0304) = 0` for **every** dataset (the mean is the exact balance fulcrum!)",
             "`\u03a3(x_i - x\u0304) = \u03a3x_i - n x\u0304 = n x\u00af - n x\u00af = 0`." if False else "`\u03a3(x_i - x\u0304) = \u03a3x_i - n x\u0304 = n x\u0304 - n x\u0304 = 0`."),
        ],
    }
    out = []
    for idx, (title, intro, tbl, short_a, full_s) in enumerate(data[ch], start=1):
        qd = q(
            f"**Investigation B{idx} \u2014 {title}:** {intro}\n"
            "(a) Complete the missing entries in the pattern table.\n"
            "(b) Describe the mathematical pattern in clear words.\n"
            "(c) State a general rule or formula.\n"
            "(d) Verify your general rule on a new test case and justify why it always holds.",
            table_data=tbl,
        )
        out.append((qd, short_a, full_s))
    return out


def make_crit_d_split(ch):
    data = {
        10: [
            ("School Rainwater Harvesting Tank & Protective Coating",
             "A school eco-team designs a closed rectangular concrete rainwater tank measuring `4.0 m \u00d7 2.5 m \u00d7 1.8 m`.\n"
             "(a) Calculate the storage capacity in `m^3` and in **litres** (`1 m^3 = 1,000 L`).\n"
             "(b) Find the exterior total surface area `TSA` and the number of `5 m^2` waterproof-coating tins required (rounding appropriately).\n"
             "(c) Justify your degree of accuracy and state two real-life engineering factors not captured by an ideal thin-walled cuboid.",
             D.mensuration_shape, {"kind": "cuboid", "dims": ("4.0 m", "2.5 m", "1.8 m")},
             "`18,000 L`; `TSA = 43.4 m^2 \u2192 9` tins",
             "`V = 18 m^3 = 18,000 L`; `TSA = 2(10 + 7.2 + 4.5) = 43.4 m^2 \u21d2 \u230843.4/5\u2309 = 9` tins; wall thickness, inlet pipes, sediment volume."),
            ("Modular Solar Roof Triangular Prism Array",
             "A community clinic mounts a right-triangular prism solar frame with base `3 m`, height `4 m`, slant roof `5 m`, and length `12 m`.\n"
             "(a) Calculate the slanted `5 m \u00d7 12 m` solar-panel area and the maximum electrical output at `0.20 kW/m^2`.\n"
             "(b) Calculate the enclosed attic volume (`m^3`) for thermal ventilation planning.\n"
             "(c) Evaluate how seasonal sun angle and panel spacing affect your energy model.",
             D.mensuration_shape, {"kind": "tri_prism", "dims": ("3 m", "4 m", "12 m")},
             "`60 m^2 \u2192 12 kW`; `V = 72 m^3`",
             "Slant face `= 5\u00d712 = 60 m^2 \u21d2 12.0 kW`; `V = ((3\u00d74)/2)\u00d712 = 72 m^3`; real output varies with cloud cover, latitude, and inverter efficiency."),
        ],
        11: [
            ("Drone Search-and-Rescue Coordinate Grid",
             "On a Cartesian search grid (`1 unit = 250 m`), Base Camp is at `O(0, 0)`. A rescue drone translates `(+4, +3)` to Beacon `A`, then rotates `90\u00b0` anticlockwise about `O` to Beacon `B`.\n"
             "(a) State the coordinates of `A` and `B`, and state the compass octant of `A` from `O`.\n"
             "(b) If a map uses scale `1 cm : 250 m` and `AB` measures `7.1 cm`, estimate the real distance `AB` in `km`.\n"
             "(c) Discuss wind drift, elevation terrain, and battery reserve limitations in a flat 2D grid model.",
             D.coord_grid, {"xlim": (-5, 5), "ylim": (-2, 5), "points": [(0, 0, "O"), (4, 3, "A"), (-3, 4, "B")]},
             "`A(4, 3)`, `B(-3, 4)`; `AB \u2248 1.78 km`",
             "`(4,3)` rotates `90\u00b0` acw to `(-3,4)`; `7.1 \u00d7 0.25 = 1.775 \u2248 1.78 km`; mountain altitude and headwinds alter flight time."),
            ("Symmetric Cultural Floor-Mosaic Tessellation",
             "An artisan reflects a corner motif with vertices `(1, 1), (4, 1), (2, 3)` across both the `y`-axis and the `x`-axis to tile all four quadrants.\n"
             "(a) Write the vertex coordinates of the three reflected motifs in Quadrants II, III, and IV.\n"
             "(b) State the total lines of reflection symmetry and rotational symmetry order of the completed 4-motif design.\n"
             "(c) Explain how grout-line width and tile-cutting waste modify total material orders.",
             D.coord_grid, {"xlim": (-5, 5), "ylim": (-4, 4), "polygon_pts": [(1, 1), (4, 1), (2, 3)], "poly2_pts": [(-1, 1), (-4, 1), (-2, 3)], "mirror_axis": "y"},
             "`2` mirror lines (`x`- & `y`-axes), rotational order `2` (`180\u00b0`)",
             "QII `(-1,1),(-4,1),(-2,3)`, QIII `(-1,-1),(-4,-1),(-2,-3)`, QIV `(1,-1),(4,-1),(2,-3)`; `2` mirror axes + `180\u00b0` half-turn symmetry."),
        ],
        12: [
            ("Bilingual Youth Summit Workshop Scheduling",
             "At an international summit of `120` delegates, `74` speak French (`F`), `68` speak Spanish (`S`), and `14` speak neither.\n"
             "(a) Model the summit with a 2-set Venn diagram to find `n(F \u2229 S)` (bilingual delegates) and `n(F \u2229 S')`.\n"
             "(b) Determine how many translation headsets are needed if simultaneous English interpretation is required only for the `14` delegates speaking neither.\n"
             "(c) Evaluate whether self-reported fluency levels (`A2` vs `C1`) challenge a binary yes/no set model.",
             D.venn2, {"label_a": "French (74)", "label_b": "Spanish (68)", "only_a": "38", "both": "36", "only_b": "32", "outside": "14"},
             "`n(F \u2229 S) = 36`, `F` only `= 38`",
             "`n(F \u222a S) = 120 - 14 = 106 \u21d2 x = 74 + 68 - 106 = 36`; fluency is a spectrum rather than a crisp binary set."),
            ("Hospital Blood-Antigen Screening (`A` and `B` Antigens)",
             "Out of `200` voluntary donors, `82` carry Antigen `A`, `46` carry Antigen `B`, and `18` carry **both** (`Type AB`).\n"
             "(a) Construct a Carroll/Venn model to find how many donors are `Type A only`, `Type B only`, and `Type O` (`neither A nor B`).\n"
             "(b) Express the proportion of `Type O` donors as a percentage.\n"
             "(c) Explain why adding the Rhesus (`Rh+ / Rh-`) factor requires refining a 2-set Venn diagram into `3` sets.",
             D.venn2, {"label_a": "Antigen A", "label_b": "Antigen B", "only_a": "64", "both": "18", "only_b": "28", "outside": "90"},
             "`Type A = 64`, `Type B = 28`, `Type O = 90` (`45%`)",
             "`200 - (64 + 18 + 28) = 90` (`90/200 = 45%`); Rh factor doubles `4` regions into `8` blood groups."),
        ],
        13: [
            ("School Cafeteria Daily Waiting-Time Audit",
             "Ten students record lunch-queue waiting times (minutes): `3, 4, 4, 5, 5, 6, 6, 7, 8, 32` (one till froze for the last student).\n"
             "(a) Calculate the **mean**, **median**, **mode**, and **range** of all `10` waiting times.\n"
             "(b) Recalculate the mean and range if the `32`-minute technical outlier is excluded.\n"
             "(c) Recommend with mathematical justification whether the **mean** or **median** more fairly represents typical student waiting time.",
             D.dot_plot, {"data_counts": ((3, 1), (4, 2), (5, 2), (6, 2), (7, 1), (8, 1)), "axis_label": "Minutes (excl. 32)"},
             "Mean `= 8.0 min`, Median `= 5.5 min` (excl. `32`: Mean `= 5.33 min`, Range `= 5 min`)",
             "Sum `= 80 \u21d2` Mean `8.0`, middle of `5` & `6` is `5.5`; the outlier `32` inflates the mean above `9` of the `10` students, so the median `5.5 min` is fairer."),
            ("Municipal Solar Streetlight Energy Comparison",
             "Five neighbourhoods generate monthly solar savings (`kWh`): `North 420`, `East 360`, `South 540`, `West 300`, `Central 180` (`Total = 1,800 kWh`).\n"
             "(a) Calculate the **mean** savings per neighbourhood and the **pie-chart sector angles** for all five districts.\n"
             "(b) Explain why a bar chart with a vertical axis starting at `150 kWh` visually exaggerates South's lead over Central.\n"
             "(c) Discuss population size and streetlight count per district before ranking neighbourhood efficiency.",
             D.pie_chart, {"slices": (("North", 84), ("East", 72), ("South", 108), ("West", 60), ("Central", 36))},
             "Mean `= 360 kWh`; angles `84\u00b0, 72\u00b0, 108\u00b0, 60\u00b0, 36\u00b0`",
             "`1,800/5 = 360 kWh`; `360\u00b0/1,800 = 0.2\u00b0` per `kWh`; truncating `y=0` makes `540-150=390` look `13\u00d7` taller than `180-150=30` instead of `3\u00d7`!"),
        ],
    }
    out = []
    for idx, (title, stem, dfn, dkw, short_a, full_s) in enumerate(data[ch], start=1):
        qd = q(f"**Modelling Task D{idx} \u2014 {title}:** {stem}", diag_fn=dfn, diag_h=60, diag_kwargs=dkw)
        out.append((qd, short_a, full_s))
    return out
