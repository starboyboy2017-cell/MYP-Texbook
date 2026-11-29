"""Enriched Computer-Verified Question Generators for MYP Mathematics 4 (16-Chapter Edition):
- Full generators for NEW Ch 01 (Sets, Real Numbers, Intervals & Venn) and NEW Ch 05 (Coordinate Geometry, Linear Systems & Inequalities)
- Interleaved generators for deepened Ch 02, Ch 03, Ch 10, Ch 11, Ch 13, Ch 14.
"""
import math
from fractions import Fraction
import diagrams as D
from helpers import q as _hq


def _mk(q, sa, fs, marks=None, diag=None, dh=56, table=None):
    td = (table[0], table[1:]) if table is not None else None
    return _hq(q, diag_fn=diag, diag_h=dh, table_data=td, marks=marks), sa, fs


def gen_ch01(idx, marks=None):
    v = idx % 8
    k = (idx // 8) * 131 + v * 17 + 7
    if v == 0:
        # Recurring decimal 0.ab ab ab... -> p/q
        two = [12, 15, 18, 24, 27, 36, 45, 54, 63, 72][k % 10]
        fr = Fraction(two, 99)
        q = f"Prove algebraically that `x = 0.{two:02d}{two:02d}{two:02d}\u2026` belongs to `\u211a` by writing it in lowest terms."
        sa = f"`{fr.numerator}/{fr.denominator}`"
        fs = f"`100x - x = {two} \u21d2 99x = {two} \u21d2 x = {two}/99 = {fr.numerator}/{fr.denominator}`."
        return _mk(q, sa, fs, marks, table=[["Step", "100x", "99x", "Lowest Terms"], ["Value", f"{two}.{two:02d}\u2026", str(two), "?"]])
    if v == 1:
        # Real number set classification
        sq = ((k % 5) + 2) ** 2
        irr = [2, 3, 5, 6, 7][k % 5]
        p, q0 = (k % 5) + 1, 8
        q = f"From `S = {{ -\u221a{sq},  0,  {p}/{q0},  \u221a{irr},  \u03c0 }}`, list all elements belonging to `\u211a` and all belonging to `\u211a'`."
        sa = f"`\u211a = {{-\u221a{sq}, 0, {p}/{q0}}}`, `\u211a' = {{\u221a{irr}, \u03c0}}`"
        fs = f"`-\u221a{sq} = -{int(math.isqrt(sq))} \u2208 \u2124 \u2282 \u211a`, `0, {p}/{q0} \u2208 \u211a`; `\u221a{irr}` and `\u03c0` are non-repeating irrationals in `\u211a'`."
        return _mk(q, sa, fs, marks, table=[["Element", f"-\u221a{sq}", "0", f"{p}/{q0}", f"\u221a{irr}", "\u03c0"], ["Set (\u211a or \u211a')", "?", "?", "?", "?", "?"]])
    if v == 2:
        # Interval intersection & union
        a = -(k % 4) - 2
        b = (k % 3) + 1
        c = b + (k % 3) + 2
        d = c + 2
        q = f"Let `A = [{a}, {c})` and `B = ({b}, {d}]`. State `A \u2229 B` and `A \u222a B` in interval notation."
        sa = f"`A \u2229 B = ({b}, {c})`, `A \u222a B = [{a}, {d}]`"
        fs = f"Overlap satisfies `{b} < x < {c} \u2192 ({b}, {c})`; combined span runs from `{a}` (included) to `{d}` (included) `\u2192 [{a}, {d}]`."
        return _mk(q, sa, fs, marks, diag=lambda cv, x, y, w, h, b=b: D.inequality_ray(cv, x, y, w, h, val=b, op=">", vmin=a-1, vmax=d+1, label=f"B = ({b}, {d}]"), dh=52)
    if v == 3:
        # De Morgan on finite universal set
        n_u = 10 + (k % 3) * 2
        U = set(range(1, n_u + 1))
        A = {x for x in U if x % 2 == 0}
        B = {x for x in U if x % 3 == 0}
        comp = sorted(U - (A | B))
        q = f"In `U = {{1, 2, \u2026, {n_u}}}`, `A = {{multiples of 2}}` and `B = {{multiples of 3}}`. List `(A \u222a B)' = A' \u2229 B'`."
        sa = f"`{{{', '.join(map(str, comp))}}}`"
        fs = f"`A \u222a B = {{{', '.join(map(str, sorted(A | B)))}}}`, so its complement in `U` is `{{{', '.join(map(str, comp))}}}` (`{len(comp)}` elements)."
        return _mk(q, sa, fs, marks, diag=lambda cv, x, y, w, h, ao=len(A-B), ab=len(A&B), bo=len(B-A), ou=len(comp): D.venn2(cv, x, y, w, h, label_a="A", label_b="B", only_a=str(ao), both=str(ab), only_b=str(bo), outside=str(ou)), dh=56)
    if v == 4:
        # Algebraic 2-set Venn
        both = 8 + (k % 9)
        ao = 14 + (k % 7)
        bo = 11 + ((k * 2) % 8)
        out = 5 + (k % 6)
        tot = ao + bo + both + out
        q = f"In a student survey of `{tot}` students, `{ao + both}` use Bus (`B`), `{bo + both}` use Metro (`M`), and `{out}` use neither. Find `n(B \u2229 M)` and `n(B \u2229 M')`."
        sa = f"`n(B \u2229 M) = {both}`, `n(B \u2229 M') = {ao}`"
        fs = f"`n(B \u222a M) = {tot} - {out} = {tot - out} \u21d2 n(B \u2229 M) = {ao+both} + {bo+both} - {tot-out} = {both}`; Bus only `= {ao+both} - {both} = {ao}`."
        return _mk(q, sa, fs, marks, diag=lambda cv, x, y, w, h, ao=ao, bo=bo, both=both, out=out: D.venn2(cv, x, y, w, h, label_a="B", label_b="M", only_a=f"{ao+both}-x", both="x", only_b=f"{bo+both}-x", outside=str(out)), dh=56)
    if v == 5:
        # 3-set Venn outward deduction
        abc = 3 + (k % 5)
        ab_o, bc_o, ac_o = 4 + (k % 4), 3 + (k % 3), 2 + (k % 4)
        a_o, b_o, c_o = 7 + (k % 6), 6 + (k % 5), 5 + (k % 5)
        out = 4 + (k % 5)
        nA = a_o + ab_o + ac_o + abc
        nB = b_o + ab_o + bc_o + abc
        nC = c_o + ac_o + bc_o + abc
        tot = a_o + b_o + c_o + ab_o + bc_o + ac_o + abc + out
        regs = {"A": a_o, "B": b_o, "C": c_o, "AB": ab_o, "BC": bc_o, "AC": ac_o, "ABC": abc, "out": out}
        q = f"In a school club audit (`n(U) = {tot}`): `n(A)={nA}, n(B)={nB}, n(C)={nC}`, `n(A\u2229B)={ab_o+abc}, n(B\u2229C)={bc_o+abc}, n(A\u2229C)={ac_o+abc}`, and `n(A\u2229B\u2229C)={abc}`. Find `(a) n(A only)` and `(b) n((A\u222aB\u222aC)')`."
        sa = f"`(a) {a_o}`, `(b) {out}`"
        fs = f"`A only = {nA} - ({ab_o} + {ac_o} + {abc}) = {a_o}`; `n(A\u222aB\u222aC) = {tot - out} \u21d2 outside = {tot} - {tot - out} = {out}`."
        return _mk(q, sa, fs, marks, diag=lambda cv, x, y, w, h, rg=regs, u=tot: D.venn3(cv, x, y, w, h, regions=rg, u_total=u), dh=78)
    if v == 6:
        # Subsets count 2^m and proper subsets 2^m - 1
        m = 4 + (k % 5)
        q = f"Set `K` contains `{m}` distinct prime numbers. How many `(a)` subsets and `(b)` proper subsets (`\u2282 K`) does `K` have?"
        sa = f"`(a) {2**m}`, `(b) {2**m - 1}`"
        fs = f"Each element is independently IN or OUT (`2^{m} = {2**m}` subsets); excluding `K` itself leaves `{2**m} - 1 = {2**m - 1}` proper subsets."
        return _mk(q, sa, fs, marks)
    # v == 7: Complement of open/half-open interval in R
    lo = -(k % 5) - 1
    hi = (k % 6) + 2
    q = f"Express the complement in `\u211d` of `J = [{lo}, {hi})` using interval notation and union `\u222a`."
    sa = f"`(-\u221e, {lo}) \u222a [{hi}, \u221e)`"
    fs = f"Since `{lo} \u2208 J`, `{lo} \u2209 J'` (`open`); since `{hi} \u2209 J`, `{hi} \u2208 J'` (`closed`): `J' = (-\u221e, {lo}) \u222a [{hi}, \u221e)`."
    return _mk(q, sa, fs, marks, diag=lambda cv, x, y, w, h, hi=hi: D.inequality_ray(cv, x, y, w, h, val=hi, op=">=", vmin=lo-2, vmax=hi+3, label=f"[{hi}, \u221e)"), dh=52)


def gen_ch05(idx, marks=None):
    v = idx % 8
    k = (idx // 8) * 131 + v * 17 + 7
    if v == 0:
        # Perpendicular bisector in general form Ax + By + C = 0
        x1, y1 = (k % 4) - 2, (k % 3) + 1
        dx, dy = 2 * ((k % 3) + 1), 2 * (((k + 1) % 3) + 1)
        x2, y2 = x1 + dx, y1 + dy
        mx, my = (x1 + x2) // 2, (y1 + y2) // 2
        g = math.gcd(dx, dy)
        A, B = dx // g, dy // g
        C = -(A * mx + B * my)
        c_str = f"+ {C}" if C >= 0 else f"- {-C}"
        q = f"Find the perpendicular bisector of `A({x1}, {y1})` and `B({x2}, {y2})` in general form `Ax + By + C = 0` with integer `A > 0`."
        sa = f"`{A}x + {B}y {c_str} = 0`"
        fs = f"`M = ({mx}, {my})`, `m_{{AB}} = {dy}/{dx} \u21d2 m_\u22a5 = -{A}/{B} \u21d2 y - {my} = (-{A}/{B})(x - {mx}) \u21d2 {A}x + {B}y {c_str} = 0`."
        return _mk(q, sa, fs, marks, diag=lambda cv, x, y, w, h, mx=mx, my=my: D.coord_plane(cv, x, y, w, h, xlim=(-4, 8), ylim=(-3, 9), pts=[(mx, my, f"M({mx},{my})")]), dh=56)
    if v == 1:
        # Distance & Midpoint exact surd
        x1, y1 = -(k % 4), (k % 5) - 2
        dx, dy = (k % 5) + 2, (k % 4) + 3
        x2, y2 = x1 + dx, y1 + dy
        d2 = dx * dx + dy * dy
        mx, my = Fraction(x1 + x2, 2), Fraction(y1 + y2, 2)
        q = f"For `P({x1}, {y1})` and `Q({x2}, {y2})`, find `(a)` midpoint `M` and `(b)` exact distance `PQ`."
        sa = f"`(a) ({mx}, {my})`, `(b) \u221a{d2}`" + (f" `= {int(math.isqrt(d2))}`" if math.isqrt(d2)**2 == d2 else "")
        fs = f"`M = (({x1}+{x2})/2, ({y1}+{y2})/2) = ({mx}, {my})`; `PQ = \u221a({dx}^2 + {dy}^2) = \u221a{d2}`."
        return _mk(q, sa, fs, marks)
    if v == 2:
        # Simultaneous linear equations elimination
        xv = (k % 7) - 2
        yv = ((k * 3) % 7) - 3
        a1, b1 = 2 + (k % 3), 3 + (k % 2)
        a2, b2 = 3 + ((k + 1) % 3), -(2 + (k % 3))
        if a1 * b2 == a2 * b1:
            b2 -= 1
        c1 = a1 * xv + b1 * yv
        c2 = a2 * xv + b2 * yv
        b2s = f"+ {b2}y" if b2 >= 0 else f"- {-b2}y"
        q = f"Solve the simultaneous equations `{a1}x + {b1}y = {c1}` and `{a2}x {b2s} = {c2}`."
        sa = f"`x = {xv}, y = {yv}`"
        fs = f"Eliminating `y` yields `({a1*abs(b2) + a2*b1})x = {c1*abs(b2) + c2*b1} \u21d2 x = {xv}`, and back-substituting gives `y = {yv}`."
        return _mk(q, sa, fs, marks, diag=lambda cv, x, y, w, h, xv=xv, yv=yv: D.coord_plane(cv, x, y, w, h, xlim=(-5, 6), ylim=(-5, 6), pts=[(xv, yv, f"({xv},{yv})")]), dh=56)
    if v == 3:
        # Ticket / Cafe modelling system
        adult = 12 + (k % 6)
        child = 7 + (k % 4)
        na = 20 + (k % 10) * 3
        nc = 15 + (k % 8) * 2
        tot_n = na + nc
        rev = na * adult + nc * child
        q = f"A campus benefit event sold `{tot_n}` tickets (`${adult}` adult, `${child}` student) for total revenue `${rev}`. Form and solve simultaneous equations to find how many of each ticket sold."
        sa = f"`{na}` adult, `{nc}` student"
        fs = f"`a + s = {tot_n}` and `{adult}a + {child}s = {rev} \u21d2 ({adult}-{child})a = {rev - child*tot_n} \u21d2 a = {na}, s = {nc}`."
        return _mk(q, sa, fs, marks, table=[["Ticket Type", "Adult ($" + str(adult) + ")", "Student ($" + str(child) + ")", "Total"], ["Count / Revenue", "a", "s", f"{tot_n} tickets / ${rev}"]])
    if v == 4:
        # Compound double inequality with negative x coefficient
        m = (k % 4) + 2
        c0 = (k % 7) + 3
        x_lo = -(k % 4) - 1
        x_hi = (k % 4) + 2
        left = c0 - m * x_hi
        right = c0 - m * x_lo
        q = f"Solve `{left} < {c0} - {m}x \u2264 {right}` and state the solution set in interval notation."
        sa = f"`[-{-x_lo if x_lo<0 else x_lo}, {x_hi})` i.e. `[{x_lo}, {x_hi})`"
        fs = f"Subtract `{c0}`: `{left - c0} < -{m}x \u2264 {right - c0}`; divide by `-{m}` (reversing signs!): `{x_hi} > x \u2265 {x_lo} \u21d2 [{x_lo}, {x_hi})`."
        return _mk(q, sa, fs, marks, diag=lambda cv, x, y, w, h, xl=x_lo: D.inequality_ray(cv, x, y, w, h, val=xl, op=">=", vmin=x_lo-2, vmax=x_hi+2, label=f"[{x_lo}, {x_hi})"), dh=52)
    if v == 5:
        # Parallel / Perpendicular line through point
        m1_n, m1_d = (k % 3) + 1, (k % 2) + 2
        px, py = m1_n * ((k % 3) + 1), (k % 5) - 1
        # perpendicular gradient = -m1_d / m1_n
        c_perp = py + (m1_d * px) // m1_n
        q = f"Line `L_1` has equation `y = ({m1_n}/{m1_d})x - 4`. Find `y = mx + c` for line `L_2` **perpendicular** to `L_1` through `({px}, {py})`."
        sa = f"`y = (-{m1_d}/{m1_n})x + {c_perp}`" if m1_n != 1 else f"`y = -{m1_d}x + {c_perp}`"
        fs = f"`m_2 = -1 / ({m1_n}/{m1_d}) = -{m1_d}/{m1_n}`; `{py} = (-{m1_d}/{m1_n})({px}) + c \u21d2 c = {c_perp}`."
        return _mk(q, sa, fs, marks)
    if v == 6:
        # Parameter k for parallel inconsistent system
        r = (k % 4) + 2
        b = (k % 3) + 2
        kv = 2 * r
        q = f"Find the value of `k` for which `kx + {r*b}y = 11` and `2x + {b}y = 7` have **no solution**."
        sa = f"`k = {kv}`"
        fs = f"Parallel gradients require `k / 2 = {r*b} / {b} = {r} \u21d2 k = {kv}`, while `11 / 7 \u2260 {r}` guarantees distinct parallel lines."
        return _mk(q, sa, fs, marks)
    # v == 7: [EXTENDED] Planar inequality feasible vertices maximization
    s = 20 + (k % 5) * 4
    cap = int(1.5 * s)
    vx = cap - s
    vy = s - vx
    px, py = 5 + (k % 3), 3
    p_opt = px * vx + py * vy
    q = f"**[EXTENDED]** Maximise `P = {px}x + {py}y` over `x \u2265 0, y \u2265 0, x + y \u2264 {s}, 2x + y \u2264 {cap}`."
    sa = f"`P_{{max}} = {p_opt}` at `({vx}, {vy})`"
    fs = f"Corner vertices `(0,0), ({cap//2},0), ({vx},{vy}), (0,{s})` give `P = 0, {px*(cap//2)}, {p_opt}, {py*s} \u21d2 P_{{max}} = {p_opt}` at `({vx}, {vy})`."
    return _mk(q, sa, fs, marks, diag=lambda cv, x, y, w, h, s=s, cap=cap, vx=vx, vy=vy: D.coord_plane(cv, x, y, w, h, xlim=(0, s+2), ylim=(0, s+2), lines=[(-1, s, f"x+y\u2264{s}", D.GREEN)], shade_region=[(0,0),(cap/2,0),(vx,vy),(0,s)]), dh=60)


def gen_extra_ch02(idx, marks=None):
    k = (idx // 3) * 131 + (idx % 3) * 17 + 7
    if idx % 2 == 0:
        b = [0.8, 0.9, 1.2, 1.5, 1.6, 1.8, 2.4][k % 7]
        mult_ab = ((k // 7) % 6) + 2
        a = round(b * mult_ab, 2)
        e1, e2 = -((k // 3) % 9) - 1, -((k // 11) % 9) - 6
        mant = round(a / b, 2)
        exp = e1 - e2
        q = f"Without a calculator, evaluate `({a} \u00d7 10^{{{e1}}}) \u00f7 ({b} \u00d7 10^{{{e2}}})` in standard form."
        sa = f"`{mant:.1f} \u00d7 10^{{{exp}}}`"
        fs = f"`({a} / {b}) \u00d7 10^{{{e1} - ({e2})}} = {mant:.1f} \u00d7 10^{{{exp}}}`."
        return _mk(q, sa, fs, marks)
    exact = 200 + 50 * (k % 15)
    approx = exact - (((k // 15) % 11) + 2)
    pct = abs(approx - exact) / exact * 100
    q = f"An engineer estimates `{approx} mm` for an exact shaft length of `{exact} mm`. Find `|approx - exact|` and the percentage error (`2` d.p.)."
    sa = f"`|{approx - exact}| = {abs(approx - exact)} mm`, `{pct:.2f}%`"
    fs = f"Absolute error `|{approx} - {exact}| = {abs(approx-exact)} mm`; `% error = ({abs(approx-exact)}/{exact}) \u00d7 100% = {pct:.2f}%`."
    return _mk(q, sa, fs, marks)


def gen_extra_ch03(idx, marks=None):
    k = (idx // 3) * 131 + (idx % 3) * 17 + 7
    if idx % 2 == 0:
        x1, x2 = [(2, 3), (2, 5), (3, 4), (3, 5), (4, 5)][k % 5]
        kv = (x1 * x1 * x2 * x2) * (((k // 5) % 8) + 1)
        y1 = kv // (x1 * x1)
        y2 = kv // (x2 * x2)
        q = f"`y` is inversely proportional to `x^2` (`y = k / x^2`), and `y = {y1}` when `x = {x1}`. Find `k` and `y` when `x = {x2}`."
        sa = f"`k = {kv}`, `y = {y2}`"
        fs = f"`k = y x^2 = {y1} \u00d7 {x1}^2 = {kv} \u21d2 y({x2}) = {kv} / {x2}^2 = {y2}`."
        return _mk(q, sa, fs, marks, table=[["x", str(x1), str(x2)], ["y = k/x^2", str(y1), "?"]])
    usd = 800 + (k % 7) * 200
    rate = [0.92, 0.79, 1.36][k % 3]
    cur = ["EUR", "GBP", "CAD"][k % 3]
    out = usd * 0.98 * rate
    q = f"Convert `${usd} USD` to `{cur}` at `1 USD = {rate} {cur}` after a `2%` exchange fee (`2` d.p.)."
    sa = f"`{out:.2f} {cur}`"
    fs = f"Net USD `= {usd} \u00d7 0.98 = {usd*0.98:.2f}`; `{usd*0.98:.2f} \u00d7 {rate} = {out:.2f} {cur}`."
    return _mk(q, sa, fs, marks)


def gen_extra_ch10(idx, marks=None):
    k = (idx // 3) * 131 + (idx % 3) * 17 + 7
    if idx % 2 == 0:
        br, bam = [(5, 4), (13, 12), (17, 15), (25, 24), (29, 21)][k % 5]
        sc = ((k // 5) % 7) + 1
        r, am = br * sc, bam * sc
        om = int(math.isqrt(r * r - am * am))
        q = f"In a circle of radius `{r} cm` with centre `O`, chord `AB` has length `{2*am} cm`. Find the perpendicular distance `OM` from `O` to `AB`."
        sa = f"`{om} cm`"
        fs = f"`OM \u22a5 AB` bisects `AB` (`AM = {am} cm`), so `OM = \u221a({r}^2 - {am}^2) = {om} cm`."
        return _mk(q, sa, fs, marks, diag=lambda cv, x, y, w, h: D.circle_theorem_fig(cv, x, y, w, h, mode="tangent"), dh=58)
    aob = 64 + (k % 28) * 4
    apb = 180 - aob
    q = f"Tangents from external point `P` touch a circle (centre `O`) at `A` and `B` with `\u2220AOB = {aob}\u00b0`. Find `\u2220APB` and `\u2220ACB` (`C` on major arc)."
    sa = f"`\u2220APB = {apb}\u00b0`, `\u2220ACB = {aob//2}\u00b0`"
    fs = f"`\u2220OAP = \u2220OBP = 90\u00b0 \u21d2 \u2220APB = 180\u00b0 - {aob}\u00b0 = {apb}\u00b0`; angle at circumference `\u2220ACB = {aob}\u00b0 / 2 = {aob//2}\u00b0`."
    return _mk(q, sa, fs, marks, diag=lambda cv, x, y, w, h: D.circle_theorem_fig(cv, x, y, w, h, mode="tangent"), dh=58)


def gen_extra_ch11(idx, marks=None):
    k = (idx // 3) * 131 + (idx % 3) * 17 + 7
    a = 6 + (k % 14)
    b = 9 + ((k // 14) % 13)
    C = [45, 60, 72, 75, 105, 110, 120, 135][(k // 7) % 8]
    c_val = math.sqrt(a * a + b * b - 2 * a * b * math.cos(math.radians(C)))
    area = 0.5 * a * b * math.sin(math.radians(C))
    q = f"**[EXTENDED]** In `\u25b3ABC`, `a = {a} m`, `b = {b} m`, and `\u2220C = {C}\u00b0`. Find `(a)` side `c` (`2` d.p.) and `(b)` area (`2` d.p.)."
    sa = f"`(a) {c_val:.2f} m`, `(b) {area:.2f} m^2`"
    fs = f"Cosine Rule: `c = \u221a({a}^2 + {b}^2 - 2({a})({b})cos {C}\u00b0) = {c_val:.2f} m`; Area `= 0.5({a})({b})sin {C}\u00b0 = {area:.2f} m^2`."
    return _mk(q, sa, fs, marks, diag=lambda cv, x, y, w, h, a=a, b=b, C=C: D.non_right_triangle(cv, x, y, w, h, a_lbl=f"{a} m", b_lbl=f"{b} m", c_lbl="c", A_lbl="", B_lbl="", C_lbl=f"{C}\u00b0"), dh=58)


def gen_extra_ch13(idx, marks=None):
    k = (idx // 3) * 131 + (idx % 3) * 17 + 7
    m = 1 + (k % 7)
    c0 = 2 + ((k // 7) % 13)
    sh = ((k // 13) % 5)
    xs = [2 + sh, 4 + sh, 6 + sh, 8 + sh, 10 + sh]
    ys = [m * x + c0 for x in xs]
    xb, yb = sum(xs) // 5, sum(ys) // 5
    xp = 5 + sh
    yp = m * xp + c0
    q = f"A bivariate study recorded `x = {xs}` and `y = {ys}`. Find `(a)` mean point `(x\u0304, y\u0304)`, `(b)` interpolated `y` at `x = {xp}`, and `(c)` why predicting `x = 30` is unsafe."
    sa = f"`(a) ({xb}, {yb})`, `(b) y = {yp}`, `(c)` extrapolation far outside `[2, 10]`"
    fs = f"`(x\u0304, y\u0304) = ({xb}, {yb})` on `y = {m}x + {c0} \u21d2 y({xp}) = {yp}`; `x = 30` extrapolates far beyond `[2, 10]`."
    pts = tuple(zip(xs, ys))
    return _mk(q, sa, fs, marks, diag=lambda cv, x, y, w, h, pts=pts, c0=c0, m=m: D.scatter_plot(cv, x, y, w, h, pts=pts, line_ab=(c0, m), r_lbl="Mean-point best fit"), dh=58)


def gen_extra_ch14(idx, marks=None):
    k = (idx // 3) * 131 + (idx % 3) * 17 + 7
    if idx % 2 == 0:
        d_sides = 6 + (k % 5)
        t = 5 + ((k // 5) % (d_sides + 2))
        fav = sum(1 for r in range(1, d_sides + 1) for c in range(1, d_sides + 1) if r + c >= t)
        fr = Fraction(fav, d_sides * d_sides)
        q = f"Two fair `{d_sides}`-sided dice (`1` to `{d_sides}`) are rolled. Find `P(sum \u2265 {t})` in simplest form."
        sa = f"`{fr.numerator}/{fr.denominator}`"
        fs = f"`{fav}` lattice cells out of `{d_sides*d_sides}` satisfy `r + c \u2265 {t} \u21d2 {fav}/{d_sides*d_sides} = {fr.numerator}/{fr.denominator}`."
        return _mk(q, sa, fs, marks, diag=lambda cv, x, y, w, h, t=t: D.sample_space_grid(cv, x, y, w, h, highlight_fn=lambda r, col, t=t: r + col >= t, title=f"Sum >= {t}: {fav}/36"), dh=64)
    a1, a2 = 12 + (k % 15), 9 + ((k // 15) % 13)
    b1, b2 = 10 + ((k // 7) % 14), 15 + ((k // 11) % 15)
    tot = a1 + a2 + b1 + b2
    fr = Fraction(a1, a1 + b1)
    q = f"In a two-way table (`N = {tot}`): Row `A` has `({a1} Yes, {a2} No)` and Row `A'` has `({b1} Yes, {b2} No)`. Find `P(A \u2223 Yes)` in lowest terms."
    sa = f"`{fr.numerator}/{fr.denominator}`"
    fs = f"Total `Yes = {a1} + {b1} = {a1+b1}`; `P(A \u2223 Yes) = {a1}/{a1+b1} = {fr.numerator}/{fr.denominator}`."
    return _mk(q, sa, fs, marks, table=[["Group", "Yes", "No", "Total"], ["A", str(a1), str(a2), str(a1+a2)], ["A'", str(b1), str(b2), str(b1+b2)]])
