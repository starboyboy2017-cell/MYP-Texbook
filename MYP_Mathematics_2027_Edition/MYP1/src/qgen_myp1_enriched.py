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


def gen_extra_ch01(k, marks=None):
    """Deepened Ch 01.5: Reading calibrated scales & overnight 24h timetables."""
    if k % 2 == 0:
        lo = 100 * (1 + (k % 5))
        step = [20, 25, 50][k % 3]
        n_div = [5, 4, 4][k % 3]
        hi = lo + step * n_div
        tick = 1 + (k % (n_div - 1))
        reading = lo + tick * step
        qd = q(
            f"Graduated Cylinder #{k} has `{n_div}` equal subdivisions between `{lo} mL` and `{hi} mL`. The meniscus sits at tick `{tick}` above `{lo} mL`. State the volume reading.",
            table_data=(["Lower Mark", "Upper Mark", "Equal Spaces", "Tick Reached", "Reading (`mL`)"], [[f"{lo}", f"{hi}", f"{n_div}", f"#{tick}", "?"]]),
            marks=marks,
        )
        return qd, f"`{reading} mL`", f"One division `= ({hi} - {lo}) \u00f7 {n_div} = {step} mL \u21d2 {lo} + {tick}\u00d7{step} = {reading} mL`."
    dep_h = 21 + (k % 3)
    dep_m = 15 + 10 * (k % 4)
    dur_h = 3 + (k % 3)
    dur_m = 25 + 5 * (k % 5)
    tot_m = dep_h * 60 + dep_m + dur_h * 60 + dur_m
    arr_h, arr_m = divmod(tot_m % (24 * 60), 60)
    qd = q(
        f"Night Train #{k} departs at `{dep_h:02d}:{dep_m:02d}` on a `{dur_h} h {dur_m} min` journey. State the arrival time next morning in `24`-hour clock notation.",
        marks=marks,
    )
    return qd, f"`{arr_h:02d}:{arr_m:02d}`", f"Adding `{dur_h} h {dur_m} min` across `24:00 = 00:00` lands at `{arr_h:02d}:{arr_m:02d}`."


def gen_extra_ch05(k, marks=None):
    """Deepened Ch 05.5: Mixed fraction-decimal exact arithmetic & recurring dot notation."""
    if k % 2 == 0:
        a_dec = [0.5, 1.5, 2.5, 0.75, 1.25][k % 5]
        a_fr = Fraction(a_dec)
        b_fr = Fraction(1 + (k % 2), 3)
        div_fr = Fraction(1, 4 if k % 3 else 2)
        res = (a_fr + b_fr) / div_fr
        qd = q(
            f"Evaluate combined rational expression #{k} **exactly** (as a simplified fraction) without rounding: `({a_dec} + {b_fr.numerator}/{b_fr.denominator}) \u00f7 {float(div_fr)}`.",
            marks=marks,
        )
        return qd, f"`{res.numerator}/{res.denominator}`", f"`({a_fr} + {b_fr}) \u00f7 {div_fr} = ({a_fr + b_fr}) \u00d7 {1/div_fr} = {res.numerator}/{res.denominator}`."
    pairs = [(5, 12, "0.416\u0307"), (7, 12, "0.583\u0307"), (2, 11, "0.1\u03078\u0307"), (5, 11, "0.4\u03075\u0307"), (4, 9, "0.4\u0307"), (7, 15, "0.46\u0307")]
    n, d, dot = pairs[k % len(pairs)]
    qd = q(
        f"Convert `{n}/{d}` (Item #{k}) into a decimal using **recurring over-dot notation**.",
        table_data=(["Fraction", "Long Division `n \u00f7 d`", "Recurring Dot Form"], [[f"`{n}/{d}`", "?", "?"]]),
        marks=marks,
    )
    return qd, f"`{dot}`", f"`{n} \u00f7 {d}` repeats periodically as `{dot}`."


def gen_extra_ch07(k, marks=None):
    """Deepened Ch 07.5: Looping sequence flowcharts."""
    x0 = 2 + (k % 4)
    mult = 2
    add = 1 + (k % 3)
    cap = 25 + 5 * (k % 4)
    seq = [x0]
    cur = x0
    while cur <= cap:
        cur = mult * cur + add
        seq.append(cur)
    qd = q(
        f"Flowchart Loop #{k} starts with `x = {x0}` and repeats `x \u2190 2x + {add}` until `x > {cap}`, then stops. List all generated values after `{x0}` and state the final output.",
        diag_fn=D.flowchart_diagram, diag_h=56,
        diag_kwargs={"start_lbl": f"x = {x0}", "step1": f"x \u2190 2x + {add}", "decision": f"x > {cap}?", "yes_lbl": "Stop", "no_lbl": "Loop"},
        marks=marks,
    )
    trace_s = " \u2192 ".join(map(str, seq))
    return qd, f"`{seq[-1]}` (trace `{trace_s}`)", f"Iterating `2x + {add}` gives `{trace_s}`, stopping at `{seq[-1]} > {cap}`."


def gen_ch10(k, marks=None):
    """Ch 10: Perimeter, Area, 3D Solids, Nets, Surface Area and Volume."""
    v = k % 10
    if v in (0, 1):
        # Parallelogram perimeter & area with slant distractor
        b = 8 + (k % 9)
        h = 4 + (k % 6)
        s = h + 2 + (k % 3)
        per = 2 * (b + s)
        area = b * h
        qd = q(
            f"Parallelogram Tile #{k} has base `{b} cm`, perpendicular height `{h} cm`, and slant side `{s} cm`. Calculate its perimeter and area.",
            diag_fn=D.mensuration_shape, diag_h=58,
            diag_kwargs={"kind": "parallelogram", "dims": (f"{b} cm", f"{h} cm", f"{s} cm")},
            marks=marks,
        )
        return qd, f"`P = {per} cm`, `A = {area} cm^2`", f"`P = 2({b} + {s}) = {per} cm`; `A = {b} \u00d7 {h} = {area} cm^2` (ignoring slant `{s} cm` for area!)."
    if v == 2:
        # Triangle area / reverse altitude
        b = 6 + 2 * (k % 8)
        h = 5 + (k % 9)
        area = (b * h) // 2
        qd = q(
            f"Triangular Solar Sail #{k} has area `{area} m^2` and base `{b} m`. Find its perpendicular altitude `h`.",
            diag_fn=D.mensuration_shape, diag_h=56,
            diag_kwargs={"kind": "triangle", "dims": (f"b = {b} m", "h = ?")},
            marks=marks,
        )
        return qd, f"`h = {h} m`", f"`(1/2)({b})h = {area} \u21d2 h = {2*area}/{b} = {h} m`."
    if v in (3, 4):
        # Compound L-shape perimeter & area
        W = 10 + (k % 8)
        H = 8 + ((k * 2) % 7)
        w1 = 3 + (k % 4)
        h1 = 3 + ((k * 3) % 4)
        per = 2 * (W + H)
        area = W * h1 + w1 * (H - h1)
        qd = q(
            f"Compound `L`-Deck #{k} has outer width `{W} m`, outer height `{H} m`, left wing width `{w1} m`, and bottom wing height `{h1} m`. Calculate its perimeter and total area.",
            diag_fn=D.mensuration_shape, diag_h=58,
            diag_kwargs={"kind": "L_shape", "dims": (f"{W} m", f"{H} m", f"{w1} m", f"{h1} m")},
            marks=marks,
        )
        return qd, f"`P = {per} m`, `A = {area} m^2`", f"Inner steps `{W-w1} m` and `{H-h1} m \u21d2 P = 2({W}+{H}) = {per} m`; `A = {W}\u00d7{h1} + {w1}\u00d7{H-h1} = {area} m^2`."
    if v == 5:
        # Square/cubic metric unit conversion
        m2 = Fraction(15 + 5 * (k % 9), 10)
        cm2 = int(m2 * 10000)
        qd = q(
            f"Convert `{float(m2):g} m^2` (Plot #{k}) into `cm^2`, and convert `{cm2 * 2} cm^3` into litres (`L`).",
            table_data=(["Area (`m^2`)", "Area (`cm^2`)", "Volume (`cm^3`)", "Capacity (`L`)"], [[f"{float(m2):g}", "?", f"{cm2*2}", "?"]]),
            marks=marks,
        )
        lit = (cm2 * 2) / 1000
        return qd, f"`{cm2:,} cm^2`; `{lit:g} L`", f"`{float(m2):g} \u00d7 10,000 = {cm2:,} cm^2`; `{cm2*2} \u00f7 1,000 = {lit:g} L`."
    if v == 6:
        # Euler's polyhedron formula V - E + F = 2 on n-gonal prism or pyramid
        n = 3 + (k % 6)
        V, E, F = 2 * n, 3 * n, n + 2
        qd = q(
            f"A convex `{n}`-gonal prism (Solid #{k}) has two `{n}`-sided bases and `{n}` rectangular side faces. State its `(F, V, E)` counts and verify `V - E + F = 2`.",
            table_data=(["Solid", "Faces `F`", "Vertices `V`", "Edges `E`", "`V - E + F`"], [[f"`{n}`-gonal prism", "?", "?", "?", "?"]]),
            marks=marks,
        )
        return qd, f"`F = {F}, V = {V}, E = {E}`; `{V} - {E} + {F} = 2`", f"Two `{n}`-gons give `V = 2({n}) = {V}`, `E = 3({n}) = {E}`, `F = {n}+2 = {F}`; `{V}-{E}+{F} = 2`."
    if v in (7, 8):
        # Closed cuboid TSA and Volume
        l = 6 + (k % 8)
        w = 4 + ((k * 2) % 6)
        h = 3 + ((k * 3) % 5)
        tsa = 2 * (l * w + l * h + w * h)
        vol = l * w * h
        qd = q(
            f"Closed Storage Crate #{k} measures `{l} cm \u00d7 {w} cm \u00d7 {h} cm`. Calculate its total surface area `TSA` (from its `6`-face net) and volume `V`.",
            diag_fn=D.mensuration_shape, diag_h=58,
            diag_kwargs={"kind": "cuboid", "dims": (f"{l} cm", f"{w} cm", f"{h} cm")},
            marks=marks,
        )
        return qd, f"`TSA = {tsa} cm^2`, `V = {vol} cm^3`", f"`TSA = 2({l*w} + {l*h} + {w*h}) = {tsa} cm^2`; `V = {l}\u00d7{w}\u00d7{h} = {vol} cm^3`."
    # v == 9: Right-triangular prism TSA & Volume in Litres
    triples = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17)]
    a, b, c = triples[k % len(triples)]
    L = 10 + 5 * (k % 6)
    a_cross = (a * b) // 2
    tsa = 2 * a_cross + (a + b + c) * L
    vol = a_cross * L
    qd = q(
        f"Right-Triangular Prism Trough #{k} has perpendicular legs `{a} cm` and `{b} cm`, hypotenuse `{c} cm`, and length `{L} cm`. Find its `TSA` and volume `V`.",
        diag_fn=D.mensuration_shape, diag_h=58,
        diag_kwargs={"kind": "tri_prism", "dims": (f"{a} cm", f"{b} cm", f"{L} cm")},
        marks=marks,
    )
    return qd, f"`TSA = {tsa} cm^2`, `V = {vol} cm^3`", f"`2({a_cross}) + ({a}+{b}+{c})\u00d7{L} = {tsa} cm^2`; `V = {a_cross}\u00d7{L} = {vol} cm^3`."


def gen_ch11(k, marks=None):
    """Ch 11: Coordinates, Compass Location, Scale Diagrams and Transformations."""
    v = k % 10
    if v == 0:
        # 8-point compass opposite & scale map conversion
        dirs = [("N", "S"), ("NE", "SW"), ("E", "W"), ("SE", "NW"), ("NW", "SE"), ("SW", "NE")]
        d1, d2 = dirs[k % len(dirs)]
        cm_d = 4 + (k % 9)
        scale_m = [200, 250, 500][k % 3]
        km = (cm_d * scale_m) / 1000
        qd = q(
            f"On Island Map #{k} (`scale 1 cm : {scale_m} m`), Beacon `B` lies `{d1}` of Pier `P` at map distance `{cm_d} cm`. State the compass direction of `P` from `B` and the real distance in `km`.",
            table_data=(["Direction `B` from `P`", "Map Length", "Scale", "Direction `P` from `B` / Real `km`"], [[d1, f"{cm_d} cm", f"1 cm : {scale_m} m", "?"]]),
            marks=marks,
        )
        return qd, f"`{d2}`; `{km:g} km`", f"Opposite of `{d1}` is `{d2}`; real distance `= {cm_d}\u00d7{scale_m} = {cm_d*scale_m} m = {km:g} km`."
    if v in (1, 2):
        # 4-quadrant missing rectangle vertex & midpoint
        x1 = -(1 + (k % 4))
        x2 = 2 + ((k * 2) % 4)
        y1 = -(1 + ((k * 3) % 3))
        y2 = 2 + (k % 3)
        mx = Fraction(x1 + x2, 2)
        my = Fraction(y1 + y2, 2)
        qd = q(
            f"Three vertices of axis-aligned rectangle `ABCD` (#{k}) are `A({x1}, {y2})`, `B({x2}, {y2})`, and `C({x2}, {y1})`. Find fourth vertex `D` and diagonal midpoint `M`.",
            diag_fn=D.coord_grid, diag_h=58,
            diag_kwargs={"xlim": (-5, 6), "ylim": (-4, 5), "points": [(x1, y2, "A"), (x2, y2, "B"), (x2, y1, "C")]},
            marks=marks,
        )
        return qd, f"`D({x1}, {y1})`, `M({float(mx):g}, {float(my):g})`", f"`D` shares `x={x1}` with `A` and `y={y1}` with `C`; `M = (({x1}+{x2})/2, ({y2}+{y1})/2)`."
    if v in (3, 4):
        # Translation of polygon / point
        px, py = -2 + (k % 5), -1 + ((k * 2) % 4)
        dx = 3 + (k % 4) if k % 2 == 0 else -(3 + (k % 4))
        dy = -(2 + (k % 3)) if k % 2 == 0 else (2 + (k % 3))
        qx, qy = px + dx, py + dy
        qd = q(
            f"Translate vertex `P({px}, {py})` (Item #{k}) by `{abs(dx)}` units {'right' if dx > 0 else 'left'} and `{abs(dy)}` units {'up' if dy > 0 else 'down'} to `P'`, and state the inverse translation.",
            diag_fn=D.coord_grid, diag_h=56,
            diag_kwargs={"xlim": (-6, 6), "ylim": (-5, 5), "points": [(px, py, "P")]},
            marks=marks,
        )
        inv = f"{abs(dx)} {'left' if dx > 0 else 'right'}, {abs(dy)} {'down' if dy > 0 else 'up'}"
        return qd, f"`P'({qx}, {qy})`; inverse: `{inv}`", f"`({px} + ({dx}), {py} + ({dy})) = ({qx}, {qy})`."
    if v in (5, 6):
        # Reflection across x-axis, y-axis, or vertical line x = m
        px, py = 2 + (k % 3), -3 + (k % 5)
        if py == 0:
            py = 2
        m = 1 if v == 6 else 0
        if m == 0:
            rx, ry = -px, py
            line_lbl = "the `y`-axis (`x = 0`)"
        else:
            rx, ry = 2 * m - px, py
            line_lbl = f"vertical mirror line `x = {m}`"
        qd = q(
            f"Find the image `P'` when `P({px}, {py})` (Item #{k}) is reflected across {line_lbl}.",
            diag_fn=D.coord_grid, diag_h=56,
            diag_kwargs={"xlim": (-5, 5), "ylim": (-4, 4), "points": [(px, py, "P"), (rx, ry, "P'")], "mirror_axis": "y"},
            marks=marks,
        )
        return qd, f"`P'({rx}, {ry})`", f"Equal perpendicular horizontal distance across {line_lbl} maps `({px}, {py}) \u2192 ({rx}, {ry})`."
    if v in (7, 8):
        # Rotation 90° cw, 90° acw, or 180° about (0, 0)
        px = 1 + (k % 4)
        py = 2 + ((k * 2) % 3)
        mode = k % 3
        if mode == 0:
            desc, rx, ry = "`90\u00b0` clockwise", py, -px
        elif mode == 1:
            desc, rx, ry = "`90\u00b0` anticlockwise", -py, px
        else:
            desc, rx, ry = "`180\u00b0`", -px, -py
        qd = q(
            f"Rotate point `A({px}, {py})` (#{k}) by {desc} about the origin `(0, 0)`.",
            diag_fn=D.coord_grid, diag_h=56,
            diag_kwargs={"xlim": (-5, 5), "ylim": (-5, 5), "points": [(px, py, "A"), (rx, ry, "A'")]},
            marks=marks,
        )
        return qd, f"`A'({rx}, {ry})`", f"About `(0,0)`, {desc} maps `({px}, {py}) \u2192 ({rx}, {ry})`."
    # v == 9: Line & rotational symmetry of polygons
    shapes = [
        ("regular pentagon", 5, 5),
        ("regular hexagon", 6, 6),
        ("non-square rectangle", 2, 2),
        ("non-rhombus parallelogram", 0, 2),
        ("equilateral triangle", 3, 3),
        ("isosceles trapezium (non-rectangle)", 1, 1),
    ]
    nm, ls, rs = shapes[k % len(shapes)]
    qd = q(
        f"State the number of **lines of reflection symmetry** and the **order of rotational symmetry** of a **{nm}** (Item #{k}).",
        table_data=(["Polygon", "Lines of Symmetry", "Rotational Order"], [[nm.title(), "?", "?"]]),
        marks=marks,
    )
    return qd, f"`{ls}` lines, rotational order `{rs}`", f"A {nm} has `{ls}` mirror line(s) and matches itself `{rs}` time(s) per `360\u00b0` turn."


def gen_ch12(k, marks=None):
    """Ch 12: Sets, Logical Classification and Two-Set Venn Diagrams."""
    v = k % 10
    if v in (0, 1):
        # Set operations in U = {1..N}
        N = 10 + (k % 6)
        A = {x for x in range(2, N + 1) if all(x % d != 0 for d in range(2, int(math.isqrt(x)) + 1))}
        B = {x for x in range(1, N + 1) if x % 2 == 1}
        inter = sorted(A & B)
        comp_u = sorted(set(range(1, N + 1)) - (A | B))
        qd = q(
            f"Given `U = {{1, 2, \u2026, {N}}}` (Set #{k}), `A = {{primes in U}}`, and `B = {{odd numbers in U}}`, list `A \u2229 B` and `(A \u222a B)'`, and state `n(A \u2229 B)`.",
            diag_fn=D.venn2, diag_h=56,
            diag_kwargs={"label_a": "Primes A", "label_b": "Odds B", "only_a": "2", "both": f"n={len(inter)}", "only_b": f"n={len(B-A)}", "outside": f"n={len(comp_u)}"},
            marks=marks,
        )
        inter_s = ", ".join(map(str, inter))
        comp_s = ", ".join(map(str, comp_u))
        return qd, f"`A \u2229 B = {{{inter_s}}}` (`n = {len(inter)}`), `(A \u222a B)' = {{{comp_s}}}`", f"Odd primes in `1..{N}` give `A \u2229 B`; even composites `>2` give `(A \u222a B)'`."
    if v in (2, 3, 4):
        # 2-Set Venn survey inclusion-exclusion
        both = 6 + (k % 9)
        only_a = 8 + ((k * 2) % 11)
        only_b = 7 + ((k * 3) % 10)
        neither = 3 + (k % 6)
        nU = only_a + both + only_b + neither
        nA, nB = only_a + both, only_b + both
        qd = q(
            f"In Homeroom Survey #{k} of `{nU}` students, `{nA}` play Basketball (`B`), `{nB}` play Volleyball (`V`), and `{neither}` play neither. Find `n(B \u2229 V)` and **Basketball only**.",
            diag_fn=D.venn2, diag_h=56,
            diag_kwargs={"label_a": f"B ({nA})", "label_b": f"V ({nB})", "only_a": "?", "both": "x", "only_b": "?", "outside": str(neither)},
            marks=marks,
        )
        return qd, f"`n(B \u2229 V) = {both}`, Basketball only `= {only_a}`", f"`n(B \u222a V) = {nU} - {neither} = {nU-neither}`; `x = {nA} + {nB} - {nU-neither} = {both}`; `B` only `= {nA} - {both} = {only_a}`."
    if v == 5:
        # Subsets count 2^m and proper subsets 2^m - 1
        m = 3 + (k % 4)
        qd = q(
            f"Finite Set #{k} has `n(S) = {m}` distinct elements. How many **total subsets** and how many **proper subsets** (`S' \u2282 S`) does `S` have?",
            table_data=(["Cardinality `n(S)`", "Total Subsets `2^n`", "Proper Subsets `2^n - 1`"], [[str(m), "?", "?"]]),
            marks=marks,
        )
        return qd, f"`{2**m}` subsets (`{2**m - 1}` proper)", f"Each element is in or out (`2^{m} = {2**m}`), minus `S` itself (`{2**m - 1}`)."
    if v in (6, 7):
        # Carroll 2x2 table completion
        ab = 9 + (k % 8)
        a_nb = 11 + ((k * 2) % 7)
        na_b = 7 + ((k * 3) % 8)
        na_nb = 5 + (k % 6)
        tot = ab + a_nb + na_b + na_nb
        qd = q(
            f"In a Carroll classification of `{tot}` rock samples (#{k}), `{ab + a_nb}` are Igneous (`I`), `{ab + na_b}` are Magnetic (`M`), and `{ab}` are **both** Igneous and Magnetic. Find `n(I' \u2229 M')` (neither).",
            table_data=(["", "`M`", "`M'`", "Total"], [["`I`", str(ab), "?", str(ab + a_nb)], ["`I'`", "?", "?", "?"], ["Total", str(ab + na_b), "?", str(tot)]]),
            marks=marks,
        )
        return qd, f"`n(I' \u2229 M') = {na_nb}`", f"`I \u2229 M' = {a_nb}`, `I' \u2229 M = {na_b} \u21d2` neither `= {tot} - ({ab}+{a_nb}+{na_b}) = {na_nb}`."
    # v in (8, 9): Distinct letters roster & complement cardinality
    words = ["GEOMETRY", "STATISTICS", "PROPORTION", "SYMMETRY", "EQUIVALENCE", "PARALLEL", "TRIANGLE"]
    w = words[k % len(words)]
    distinct = sorted(set(w))
    vowels = sorted(set(w) & set("AEIOU"))
    qd = q(
        f"Let `L` be the set of distinct letters in `'{w}'` (Item #{k}) and `V` the subset of vowels in `L`. State `n(L)`, `n(V)`, and `n(L \u2229 V')` (distinct consonants).",
        marks=marks,
    )
    dist_s = ", ".join(distinct)
    vow_s = ", ".join(vowels)
    return qd, f"`n(L) = {len(distinct)}`, `n(V) = {len(vowels)}`, consonants `= {len(distinct) - len(vowels)}`", f"`L = {{{dist_s}}}` (`n = {len(distinct)}`), `V = {{{vow_s}}}`."


def gen_ch13(k, marks=None):
    """Ch 13: Data Management, Averages, Pictograms and Line Graphs."""
    v = k % 10
    if v in (0, 1):
        # Pictogram with fractional key
        key_v = [8, 12, 16, 20][k % 4]
        full = 2 + (k % 4)
        frac_num = [1, 2, 3][k % 3]
        total = full * key_v + (frac_num * key_v) // 4
        qd = q(
            f"In Library Pictogram #{k}, `1 book icon = {key_v} books`. Class A has `{full}` full icons and `{frac_num}/4` of an icon. Calculate Class A's books, and state how many icons represent `{3 * key_v + key_v // 2}` books.",
            table_data=(["Key (`1 icon`)", "Class A Icons", "Class A Books", f"Icons for `{3*key_v + key_v//2}`"], [[f"{key_v} books", f"`{full} {frac_num}/4`", "?", "?"]]),
            marks=marks,
        )
        return qd, f"`{total}` books; `3 1/2` icons", f"`{full}\u00d7{key_v} + ({frac_num}/4)\u00d7{key_v} = {total}`; `{3*key_v + key_v//2} \u00f7 {key_v} = 3 1/2`."
    if v in (2, 3):
        # Pie chart angles
        w_f = 15 + 3 * (k % 4)
        b_f = 12 + 3 * ((k * 2) % 4)
        c_f = 9 + 3 * ((k * 3) % 3)
        tot = 60
        rem = tot - (w_f + b_f + c_f)
        a1, a2, a3, a4 = w_f * 6, b_f * 6, c_f * 6, rem * 6
        qd = q(
            f"In Transport Survey #{k} (`N = 60` students), `{w_f}` walk, `{b_f}` take the bus, `{c_f}` cycle, and `{rem}` go by car. Calculate all four pie-chart sector angles.",
            diag_fn=D.pie_chart, diag_h=58,
            diag_kwargs={"slices": (("Walk", a1), ("Bus", a2), ("Cycle", a3), ("Car", a4))},
            marks=marks,
        )
        return qd, f"`{a1}\u00b0, {a2}\u00b0, {a3}\u00b0, {a4}\u00b0`", f"`360\u00b0/60 = 6\u00b0` per student `\u21d2 {a1}\u00b0 + {a2}\u00b0 + {a3}\u00b0 + {a4}\u00b0 = 360\u00b0`."
    if v in (4, 5):
        # Frequency table Mean, Median, Mode & Range
        f0, f1, f2, f3, f4 = 2, 4 + (k % 3), 7 + (k % 4), 4, 3 - (k % 2)
        n = f0 + f1 + f2 + f3 + f4
        sfx = 0 * f0 + 1 * f1 + 2 * f2 + 3 * f3 + 4 * f4
        mean_v = round(sfx / n, 2)
        qd = q(
            f"Frequency Table #{k} records goals scored per match: `0` (`{f0}`), `1` (`{f1}`), `2` (`{f2}`), `3` (`{f3}`), `4` (`{f4}`). Find total matches `n`, mode, median, range, and mean (to `2` d.p.).",
            diag_fn=D.bar_chart, diag_h=56,
            diag_kwargs={"cats": ("0", "1", "2", "3", "4"), "vals": (f0, f1, f2, f3, f4), "y_max": 12, "y_step": 3},
            marks=marks,
        )
        return qd, f"`n = {n}`, Mode `= 2`, Median `= 2`, Range `= 4`, Mean `= {mean_v:.2f}`", f"`\u03a3f = {n}`, `\u03a3fx = {sfx} \u21d2` Mean `= {sfx}/{n} \u2248 {mean_v:.2f}`; middle falls in `2` (`cum {f0+f1}` to `{f0+f1+f2}`)."
    if v in (6, 7):
        # Reverse mean problem
        n_old = 4 + (k % 3)
        m_old = 12 + (k % 7)
        m_new = m_old + 2
        added = (n_old + 1) * m_new - n_old * m_old
        qd = q(
            f"In Quiz Tracker #{k}, `{n_old}` tests have a mean score of `{m_old}`. After one more test, the mean of all `{n_old + 1}` tests rises to `{m_new}`. Find the score on the new test.",
            marks=marks,
        )
        return qd, f"`{added}`", f"New total `({n_old+1})\u00d7{m_new} = {(n_old+1)*m_new}` minus old total `{n_old}\u00d7{m_old} = {n_old*m_old}` gives `{added}`."
    # v in (8, 9): Broken-line time-series graph range & steepest change
    t0 = 18 + (k % 5)
    temps = [t0, t0 + 2, t0 + 7, t0 + 5, t0 + 1]
    rng = max(temps) - min(temps)
    qd = q(
        f"Hourly Solar Greenhouse Line Graph #{k} records temperatures at `08:00\u201312:00`: `{temps[0]}\u00b0C, {temps[1]}\u00b0C, {temps[2]}\u00b0C, {temps[3]}\u00b0C, {temps[4]}\u00b0C`. Find the range, mean, and the `1`-hour interval of steepest rise.",
        table_data=(["Time", "08:00", "09:00", "10:00", "11:00", "12:00"], [["Temp (`\u00b0C`)", *map(str, temps)]]),
        marks=marks,
    )
    mn = sum(temps) / 5
    return qd, f"Range `= {rng}\u00b0C`, Mean `= {mn:g}\u00b0C`, steepest `09:00\u201310:00` (`+5\u00b0C`)", f"`{max(temps)} - {min(temps)} = {rng}\u00b0C`; sum `{sum(temps)}/5 = {mn:g}\u00b0C`; jump `+5\u00b0C` from `09:00` to `10:00`."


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
             "`\u03a3(x_i - x\u0304) = \u03a3x_i - n x\u0304 = n x\u0304 - n x\u0304 = 0`."),
        ],
    }
    out = []
    for idx, (title, intro, tbl, rule, proof) in enumerate(data[ch], start=1):
        qd = q(
            f"**Investigation B{idx} \u2014 {title}:** {intro} "
            "(a) Complete the missing entries. (b) State a general rule. (c) Verify on a further example and justify.",
            table_data=tbl,
        )
        out.append((qd, rule, f"Rule: {rule}. Justification: {proof}"))
    return out


def make_crit_d_split(ch):
    data = {
        11: [
            ("School Campus Emergency Assembly Map & Scale Audit",
             (["Building", "Grid Coord `(x, y)` (`1 unit = 25 m`)", "Direction from Clinic `(0, 0)`"],
              [["Science Lab", "`(-4, 4)`", "`NW`"], ["Sports Hall", "`(6, 0)`", "`E`"], ["Library", "`(0, -5)`", "?"]]),
             "Convert the coordinate offsets from Clinic `(0, 0)` into real walking distances (`1 unit = 25 m`) along orthogonal paths (`|x| + |y|`), state compass directions, and evaluate wheelchair ramp detours vs straight-line crow-flies distance.",
             "Lab: `8` units `= 200 m` (`NW`); Hall: `150 m` (`E`); Library: `125 m` (`S`)",
             "Walking paths follow grid corridors (`|-4|+|4|=8 \u2192 200 m`), whereas crow-flies diagonal requires Pythagoras (`MYP 3`)."),
            ("Kente Frieze Textile Stencil Robot",
             (["Stencil Step", "Coordinate Rule Applied to Motif `A(1,1), B(3,1), C(2,4)`"],
              [["Step 1", "Reflect across `x = 4`"], ["Step 2", "Translate `8` units right (`repeat period`)"]]),
             "Find the coordinates of the reflected motif in Step 1, verify its area equals the original triangle's area (`3` units`^2`), and calculate how many full `8`-unit repeats fit along a `240`-unit cloth strip.",
             "Step 1: `(7,1), (5,1), (6,4)` (`area = 3`); `30` full `8`-unit repeats",
             "Isometric reflection preserves base `2` and height `3` (`A = 3`); `240 \u00f7 8 = 30` repeats (allowing seam margins at cloth ends)."),
        ],
        12: [
            ("School Digital-Access & Library Survey Audit",
             (["Access Group (`U = 120`)", "Laptop (`L`)", "Tablet (`T`)", "Neither"],
              [["Counts (`n(L\u2229T) = 28`)", "74 total", "58 total", "?"]]),
             "Draw/interpret a Venn model for the `120` students, find how many have **neither** device, compute the percentage needing school loaner devices, and evaluate response bias in self-reported technology surveys.",
             "`n(L\u222aT) = 74 + 58 - 28 = 104` \u2192 `16` have neither (`13.3%`)",
             "Only-L `= 46`, Both `= 28`, Only-T `= 30`, Neither `= 120 - 104 = 16` (`16/120 \u2248 13.3%`); evaluate social-desirability bias & shared household devices."),
            ("Canteen Food-Allergy Carroll & Venn Safety Filter",
             (["Student Cohort (`U = 150`)", "Nut Allergy (`N`)", "Dairy Intolerance (`D`)", "Both (`N \u2229 D`)"],
              [["Counts", "18", "24", "6"]]),
             "Construct a two-set Venn / Carroll classification to find how many meals must be **nut-free OR dairy-free** (`n(N \u222a D)`) and how many students can eat standard meals (`n((N \u222a D)')`), evaluating cross-contamination safety buffers.",
             "`n(N \u222a D) = 36` special meals (`12` nut-only, `18` dairy-only, `6` both); `114` standard",
             "`18 + 24 - 6 = 36`; `150 - 36 = 114`; kitchens prepare extra allergen-free reserve trays for unrecorded visitors."),
        ],
        13: [
            ("Comparing Mean vs Median Household Water Use With a Pipe-Leak Outlier",
             (["Households `H1..H7` (`L/day`)", "Household `H8` (Burst Pipe!)", "Mean vs Median"],
              [["`210, 225, 230, 240, 245, 250, 260`", "`1,140 L/day`", "?"]]),
             "Calculate both the mean and median across all `8` homes, recalculate without `H8`, and justify which average the municipality should publish for fair water-conservation benchmarks.",
             "With `H8`: Mean `= 350 L`, Median `= 242.5 L`; without `H8`: Mean `= 237.1 L`, Median `= 240 L`",
             "Mean `350 L` exceeds `7` of `8` homes due to `H8`'s leak; median `242.5 L` accurately reflects typical household use!"),
            ("School Canteen Waste Pictogram & Pie-Chart Redesign",
             (["Waste Stream (`N = 120 kg/wk`)", "Mass (`kg`)", "Pictogram (`1 bin = 16 kg`)", "Pie Angle"],
              [["Fruit/Veg Peel", "54", "?", "?"], ["Rice/Bread", "36", "?", "?"], ["Packaging", "30", "?", "?"]]),
             "Compute exact fractional pictogram symbols and pie-chart angles (`3\u00b0/kg`) for all three waste streams, and recommend which chart better shows *share of total* vs *absolute weekly kilograms*.",
             "Pictogram: `3 3/8, 2 1/4, 1 7/8` bins; Pie: `162\u00b0, 108\u00b0, 90\u00b0`",
             "Pie chart (`162\u00b0+108\u00b0+90\u00b0=360\u00b0`) highlights `45%` compostable peel share immediately, while pictogram/bar chart communicates physical mass."),
        ],
    }
    out = []
    for idx, (title, tbl, prompt, sa, fs) in enumerate(data[ch], start=1):
        qd = q(f"**Modelling Task D{idx} \u2014 {title}:** {prompt}", table_data=tbl)
        out.append((qd, sa, fs))
    return out
