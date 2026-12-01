"""Comprehensive 5-Year Vector Diagram Library for MYP Mathematics 1-5 (2027 Edition)."""
import math
from bookkit import spec, typeset

SAGE   = spec.SAGE
INDIGO = spec.BRANCHES["Algebra"]["mid"]
OCHRE  = spec.BRANCHES["Geometry and Trigonometry"]["mid"]
TERRA  = spec.TERRACOTTA
SLATE  = spec.SLATE
GREEN  = spec.GREEN
GOLD_D = spec.GOLD_DEEP
GOLD   = spec.GOLD_DEEP
GOLD_DEEP = spec.GOLD_DEEP
BLUSH_TINT = spec.BLUSH
MINT_TINT = spec.MIST
PAPER  = spec.PAPER
MIST   = spec.MIST
SAND   = spec.SAND
BLUSH  = spec.BLUSH
INK    = spec.INK
SOFT   = spec.INK_SOFT
MUTE   = spec.INK_MUTE
RULE   = spec.RULE
NAVY   = INDIGO
INK_MUTE = MUTE
GOLD_PALE = SAND
RULE_SOFT = spec.RULE_SOFT if hasattr(spec, "RULE_SOFT") else spec.RULE
GREEN_TINT = MIST
NAVY_TINT = MIST
PLUM   = SLATE


# =====================================================================
# 0. VECTOR DRAWING PRIMITIVES
# =====================================================================
def line(c, x1, y1, x2, y2, col=INK, lw=0.85, dash=None):
    c.saveState()
    c.setStrokeColor(col)
    c.setLineWidth(lw)
    if dash:
        c.setDash(*dash)
    c.line(x1, y1, x2, y2)
    c.restoreState()


def arrow(c, x1, y1, x2, y2, col=INK, lw=0.95, head=4.2, both=False):
    line(c, x1, y1, x2, y2, col, lw)
    ang = math.atan2(y2 - y1, x2 - x1)
    c.saveState()
    c.setFillColor(col)
    for (px, py, a) in ([(x2, y2, ang)] + ([(x1, y1, ang + math.pi)] if both else [])):
        p = c.beginPath()
        p.moveTo(px, py)
        p.lineTo(px - head * math.cos(a - 0.45), py - head * math.sin(a - 0.45))
        p.lineTo(px - head * math.cos(a + 0.45), py - head * math.sin(a + 0.45))
        p.close()
        c.drawPath(p, stroke=0, fill=1)
    c.restoreState()


def rect(c, x, y, w, h, fill=None, stroke=INK, lw=0.8, r=0, hatch=False):
    c.saveState()
    if fill is not None:
        c.setFillColor(fill)
    if stroke is not None:
        c.setStrokeColor(stroke)
        c.setLineWidth(lw)
    sf = 1 if stroke is not None else 0
    ff = 1 if fill is not None else 0
    if r > 0:
        c.roundRect(x, y, w, h, r, stroke=sf, fill=ff)
    else:
        c.rect(x, y, w, h, stroke=sf, fill=ff)
    if hatch and w > 4 and h > 4:
        p = c.beginPath()
        p.rect(x, y, w, h)
        c.clipPath(p, stroke=0, fill=0)
        c.setStrokeColor(stroke or INK)
        c.setLineWidth(0.32)
        step = 5.5
        d = -h
        while d < w + h:
            c.line(x + d, y, x + d + h, y + h)
            d += step
    c.restoreState()


def poly(c, pts, fill=None, stroke=INK, lw=0.85, close=True):
    c.saveState()
    if fill is not None:
        c.setFillColor(fill)
    if stroke is not None:
        c.setStrokeColor(stroke)
        c.setLineWidth(lw)
    p = c.beginPath()
    p.moveTo(*pts[0])
    for px, py in pts[1:]:
        p.lineTo(px, py)
    if close:
        p.close()
    c.drawPath(p, stroke=1 if stroke is not None else 0, fill=1 if fill is not None else 0)
    c.restoreState()


def dot(c, x, y, r=2.6, fill=TERRA, stroke=INK, lw=0.65):
    c.saveState()
    if fill is not None:
        c.setFillColor(fill)
    if stroke is not None:
        c.setStrokeColor(stroke)
        c.setLineWidth(lw)
    c.circle(x, y, r, stroke=1 if stroke is not None else 0, fill=1 if fill is not None else 0)
    c.restoreState()


def txt(c, x, y, s, sz=7.5, font="Inter", col=INK, align="left"):
    typeset.draw(c, x, y, str(s), font, sz, col, 0.0, align)


# =====================================================================
# 1. NUMBER DIAGRAMS (MYP 1-5)
# =====================================================================
def place_value_chart(c, x, y, w, h, digits=(3, 0, 4, 8), labels=("10\u00b3", "10\u00b2", "10\u00b9", "10\u2070"),
                      title="POSITIONAL PLACE-VALUE & POWERS TABLE", base=10):
    rect(c, x + 6, y + 3, w - 12, h - 6, fill=SAND, stroke=GOLD_D, lw=0.8, r=4)
    txt(c, x + w / 2, y + h - 13, title, 6.5, "Inter-Bold", GOLD_D, "center")
    n = max(1, len(digits))
    gx, gy = x + 14, y + 15
    gw, gh = w - 28, max(26, h - 32)
    cw = gw / n
    rh = gh / 3.0
    powers = [base ** (n - 1 - i) for i in range(n)]
    expanded_vals = [int(d) * pw for d, pw in zip(digits, powers)]
    for i, (d, lb, ev) in enumerate(zip(digits, labels, expanded_vals)):
        cx0 = gx + i * cw
        # Top row: positional power header
        rect(c, cx0 + 1, gy + 2 * rh, cw - 2, rh - 1, fill=GREEN, stroke=RULE, lw=0.5, r=1.5)
        txt(c, cx0 + cw / 2, gy + 2 * rh + rh * 0.30, str(lb), 6.4, "Inter-Bold", PAPER, "center")
        # Middle row: digit
        rect(c, cx0 + 1, gy + rh, cw - 2, rh - 1, fill=PAPER, stroke=GOLD_D, lw=0.6, r=1.5)
        txt(c, cx0 + cw / 2, gy + rh + rh * 0.28, str(d), 8.2, "Inter-Bold", TERRA, "center")
        # Bottom row: expanded positional value
        rect(c, cx0 + 1, gy, cw - 2, rh - 1, fill=GOLD_PALE, stroke=RULE, lw=0.5, r=1.5)
        txt(c, cx0 + cw / 2, gy + rh * 0.28, f"{ev:,}".replace(",", " "), 6.1, "Inter-Semi", INK, "center")
    tot = sum(expanded_vals)
    sum_parts = " + ".join(f"{ev:,}".replace(",", " ") for ev in expanded_vals if ev > 0) or "0"
    txt(c, x + w / 2, y + 5.5, f"Expanded sum: {sum_parts} = {tot:,}".replace(",", " "),
        6.1, "Inter-Bold", GREEN, "center")


def number_line(c, x, y, w, h, vmin=-5, vmax=5, step=1, marks=((-3, "A"), (2, "B")),
                jumps=None, ray=None):
    mid = y + h * 0.44
    x0, x1 = x + 22, x + w - 22
    arrow(c, x0 - 8, mid, x1 + 8, mid, INK, 1.0, both=True)
    span = max(1e-6, float(vmax - vmin))
    v = vmin
    guard = 0
    while v <= vmax + 1e-6 and guard < 40:
        guard += 1
        px = x0 + (v - vmin) / span * (x1 - x0)
        line(c, px, mid - 3.8, px, mid + 3.8, INK, 0.75)
        lbl = str(int(round(v))) if abs(v - round(v)) < 1e-6 else f"{v:g}"
        txt(c, px, mid - 12.5, lbl, 6.5, "Inter", SOFT, "center")
        v += step
    if marks:
        for mv, ml in marks:
            px = x0 + (mv - vmin) / span * (x1 - x0)
            dot(c, px, mid, 3.0, fill=TERRA, stroke=INK)
            if ml:
                txt(c, px, mid + 7, str(ml), 7.2, "Inter-Bold", TERRA, "center")
    if jumps:
        for j0, j1, jlbl in jumps:
            px0 = x0 + (j0 - vmin) / span * (x1 - x0)
            px1 = x0 + (j1 - vmin) / span * (x1 - x0)
            ym = mid + 18
            p = c.beginPath()
            p.moveTo(px0, mid + 4)
            p.curveTo((px0 + px1) / 2, ym + 6, (px0 + px1) / 2, ym + 6, px1, mid + 4)
            c.saveState()
            c.setStrokeColor(INDIGO)
            c.setLineWidth(1.0)
            c.drawPath(p, stroke=1, fill=0)
            c.restoreState()
            dot(c, px1, mid + 4, 2.0, fill=INDIGO, stroke=INDIGO)
            txt(c, (px0 + px1) / 2, ym + 2, jlbl, 6.8, "Inter-Bold", INDIGO, "center")
    if ray:
        # ray = (val, 'gt'|'lt', closed_bool, lbl)
        rv, rdir, closed = ray[0], ray[1], ray[2]
        rlbl = ray[3] if len(ray) > 3 else ""
        px = x0 + (rv - vmin) / span * (x1 - x0)
        ry = mid + 11
        tx = x1 + 4 if rdir == "gt" else x0 - 4
        arrow(c, px, ry, tx, ry, TERRA, 1.5)
        dot(c, px, ry, 3.2, fill=TERRA if closed else PAPER, stroke=TERRA)
        if rlbl:
            txt(c, (px + tx) / 2, ry + 5, rlbl, 7.0, "Inter-Bold", TERRA, "center")


def integer_chips(c, x, y, w, h, pos=5, neg=3, caption="Zero pairs (+1 and -1) cancel to 0"):
    cy1, cy2 = y + h * 0.68, y + h * 0.34
    pairs = min(pos, neg)
    start_x = x + 28
    for i in range(max(pos, neg)):
        cx = start_x + i * 26
        if i < pairs:
            rect(c, cx - 10, cy2 - 9, 20, (cy1 - cy2) + 18, fill=SAND, stroke=GOLD_D, lw=0.6, r=4)
        if i < pos:
            dot(c, cx, cy1, 7.5, fill=MIST, stroke=GREEN)
            txt(c, cx, cy1 - 2.8, "+", 8.5, "Inter-Bold", GREEN, "center")
        if i < neg:
            dot(c, cx, cy2, 7.5, fill=BLUSH, stroke=TERRA)
            txt(c, cx, cy2 - 2.8, "\u2212", 8.5, "Inter-Bold", TERRA, "center")
    txt(c, x + w - 16, y + h * 0.50, caption, 7.2, "Inter-Semi", INK, "right")


def power_visual(c, x, y, w, h, n=3, show_cube=True):
    # n x n square grid on left, isometric cube description on right
    sz = min(h - 20, 48)
    sx = x + 24
    sy = y + (h - sz) / 2 + 4
    cs = sz / max(1, n)
    for r in range(n):
        for col in range(n):
            rect(c, sx + col * cs, sy + r * cs, cs, cs,
                 fill=MIST if (r + col) % 2 == 0 else PAPER, stroke=GREEN, lw=0.65)
    txt(c, sx + sz / 2, y + 4, f"{n}\u00b2 = {n*n} unit squares", 7.0, "Inter-Bold", GREEN, "center")
    if show_cube:
        bx, by = x + w * 0.56, y + 16
        s = min(h - 32, 34)
        dx, dy = s * 0.42, s * 0.30
        rect(c, bx, by, s, s, fill=SAND, stroke=OCHRE, lw=0.85)
        poly(c, [(bx, by + s), (bx + dx, by + s + dy), (bx + s + dx, by + s + dy), (bx + s, by + s)],
             fill=PAPER, stroke=OCHRE, lw=0.8)
        poly(c, [(bx + s, by), (bx + s + dx, by + dy), (bx + s + dx, by + s + dy), (bx + s, by + s)],
             fill=BLUSH, stroke=OCHRE, lw=0.8)
        txt(c, bx + s * 0.65, y + 4, f"{n}\u00b3 = {n**3} unit cubes", 7.0, "Inter-Bold", OCHRE, "center")


def factor_tree(c, x, y, w, h, root=60, pair1=(6, 10), leaves=((2, 3), (2, 5))):
    cx = x + w * 0.46
    top_y = y + h - 13
    mid_y = y + h * 0.52
    bot_y = y + 13
    lx, rx = cx - 64, cx + 64
    line(c, cx, top_y - 6, lx, mid_y + 6, INK, 0.85)
    line(c, cx, top_y - 6, rx, mid_y + 6, INK, 0.85)
    rect(c, cx - 16, top_y - 7, 32, 14, fill=SAND, stroke=GOLD_D, r=3)
    txt(c, cx, top_y - 2.5, str(root), 7.6, "Inter-Bold", INK, "center")
    for bx, val, lpair in ((lx, pair1[0], leaves[0]), (rx, pair1[1], leaves[1])):
        is_p = (lpair is None or len(lpair) == 0)
        rect(c, bx - 14, mid_y - 6, 28, 13, fill=MIST if is_p else PAPER, stroke=GREEN if is_p else INK, r=3)
        txt(c, bx, mid_y - 2, str(val), 7.2, "Inter-Bold", INK, "center")
        if not is_p:
            for j, lv in enumerate(lpair):
                px = bx + (-22 if j == 0 else 22)
                line(c, bx, mid_y - 6, px, bot_y + 7, INK, 0.8)
                dot(c, px, bot_y, 7.5, fill=MIST, stroke=GREEN)
                txt(c, px, bot_y - 2.5, str(lv), 7.0, "Inter-Bold", GREEN, "center")


def fraction_strip(c, x, y, w, h, rows=((3, 4, "3/4"), (6, 8, "6/8"))):
    nr = len(rows)
    bh = min(18.0, (h - 12) / max(1, nr) - 4)
    bw = w - 86
    for idx, (num, den, lbl) in enumerate(rows):
        ry = y + h - 10 - (idx + 1) * (bh + 5)
        cw = bw / max(1, den)
        for k in range(den):
            rect(c, x + 14 + k * cw, ry, cw, bh,
                 fill=MIST if k < num else PAPER, stroke=GREEN, lw=0.65, hatch=(k < num and idx % 2 == 1))
        txt(c, x + 22 + bw, ry + bh * 0.28, lbl, 7.6, "Inter-Bold", GREEN)


def fraction_grid(c, x, y, w, h, a=(2, 3), b=(3, 4)):
    n1, d1 = a
    n2, d2 = b
    gw, gh = min(130, w * 0.44), h - 22
    gx, gy = x + 24, y + 14
    cw, ch = gw / d2, gh / d1
    for r in range(d1):
        for col in range(d2):
            in_a = (r < n1)
            in_b = (col < n2)
            fl = TERRA if (in_a and in_b) else (MIST if in_a else (SAND if in_b else PAPER))
            rect(c, gx + col * cw, gy + (d1 - 1 - r) * ch, cw, ch, fill=fl, stroke=INK, lw=0.6,
                 hatch=(in_a and in_b))
    txt(c, gx + gw + 18, y + h * 0.58, f"({n1}/{d1}) \u00d7 ({n2}/{d2})", 8.2, "Inter-Bold", INK)
    txt(c, gx + gw + 18, y + h * 0.34, f"= {n1*n2}/{d1*d2} shaded cells", 7.5, "Inter-Semi", TERRA)


def bar_model(c, x, y, w, h, parts=(("3 parts", 3), ("2 parts", 2)), total_lbl="Total = $120"):
    tot = sum(p[1] for p in parts)
    bw = w - 44
    bx, by = x + 22, y + h * 0.42
    bh = min(22.0, h * 0.36)
    cx = bx
    cols = [(MIST, True), (SAND, False), (BLUSH, True), (spec.SLATE_PALE, False)]
    for i, (plbl, pval) in enumerate(parts):
        pw = bw * pval / max(1e-6, tot)
        fl, ht = cols[i % len(cols)]
        rect(c, cx, by, pw, bh, fill=fl, stroke=INK, lw=0.8, hatch=ht)
        txt(c, cx + pw / 2, by + bh * 0.32, plbl, 7.0, "Inter-Bold", INK, "center")
        cx += pw
    arrow(c, bx, by - 8, bx + bw, by - 8, GOLD_D, 0.85, both=True)
    txt(c, bx + bw / 2, by - 18, total_lbl, 7.2, "Inter-Bold", GOLD_D, "center")


def bounds_interval(c, x, y, w, h, center="14.5", lo="14.45", hi="14.55", unit="cm"):
    mid = y + h * 0.45
    x0, x1 = x + 44, x + w - 44
    arrow(c, x0 - 18, mid, x1 + 18, mid, INK, 0.9, both=True)
    xm = (x0 + x1) / 2
    line(c, x0, mid + 10, x1, mid + 10, TERRA, 1.8)
    dot(c, x0, mid + 10, 3.4, fill=TERRA, stroke=TERRA)
    dot(c, x1, mid + 10, 3.4, fill=PAPER, stroke=TERRA)
    for px, lbl in ((x0, f"LB = {lo} {unit}"), (xm, f"{center} {unit}"), (x1, f"UB = {hi} {unit}")):
        line(c, px, mid - 4, px, mid + 4, INK, 0.8)
        txt(c, px, mid - 14, lbl, 6.8, "Inter-Semi", INK, "center")
    txt(c, xm, mid + 17, f"{lo} \u2264 x < {hi}", 7.2, "Inter-Bold", TERRA, "center")


def growth_curve(c, x, y, w, h, p0=1000, rate=0.15, years=8, label="Compound vs Simple"):
    ox, oy = x + 42, y + 15
    gw, gh = w - 62, h - 26
    arrow(c, ox, oy, ox, oy + gh + 4, INK, 0.85)
    arrow(c, ox, oy, ox + gw + 6, oy, INK, 0.85)
    ymax = p0 * ((1 + rate) ** years) * 1.06
    pts_c = [(ox + t / years * gw, oy + (p0 * ((1 + rate) ** t)) / ymax * gh) for t in range(years + 1)]
    pts_s = [(ox + t / years * gw, oy + (p0 * (1 + rate * t)) / ymax * gh) for t in range(years + 1)]
    for i in range(years):
        line(c, pts_s[i][0], pts_s[i][1], pts_s[i + 1][0], pts_s[i + 1][1], INDIGO, 0.9, dash=(3, 2))
        line(c, pts_c[i][0], pts_c[i][1], pts_c[i + 1][0], pts_c[i + 1][1], TERRA, 1.25)
    for px, py in pts_c[::2]:
        dot(c, px, py, 2.1, fill=TERRA, stroke=INK)
    txt(c, ox + gw - 4, oy + gh - 8, label, 7.0, "Inter-Bold", TERRA, "right")
    txt(c, ox + gw / 2, y + 3, "Time (periods n)", 6.4, "Inter", MUTE, "center")


# =====================================================================
# 2. ALGEBRA DIAGRAMS (MYP 1-5)
# =====================================================================
def tile_pattern(c, x, y, w, h, base=1, add=3, stages=3, title="Stage"):
    sw = (w - 24) / max(1, stages)
    for s in range(1, stages + 1):
        cnt = base + add * (s - 1) if base >= 0 else add * s
        sx = x + 14 + (s - 1) * sw
        cols = min(5, max(2, int(math.ceil(math.sqrt(cnt)))))
        ts = min(11.0, (h - 26) / max(2, math.ceil(cnt / cols)))
        for k in range(cnt):
            rr, cc = divmod(k, cols)
            rect(c, sx + 14 + cc * (ts + 1.5), y + 18 + rr * (ts + 1.5), ts, ts,
                 fill=MIST if k < base else SAND, stroke=INDIGO, lw=0.6)
        txt(c, sx + 26, y + 6, f"{title} {s} ({cnt})", 6.8, "Inter-Bold", INDIGO, "center")


def func_machine(c, x, y, w, h, op1="\u00d7 3", op2="+ 2", inp="x", out="3x + 2"):
    cy = y + h * 0.50
    txt(c, x + 22, cy - 3, str(inp), 8.2, "SourceSerifItalic", INK, "center")
    arrow(c, x + 36, cy, x + 76, cy, INDIGO, 1.0)
    rect(c, x + 78, cy - 13, 66, 26, fill=spec.SLATE_PALE, stroke=INDIGO, lw=0.9, r=4)
    txt(c, x + 111, cy - 3, str(op1), 8.0, "Inter-Bold", INDIGO, "center")
    if op2:
        arrow(c, x + 146, cy, x + 178, cy, INDIGO, 1.0)
        rect(c, x + 180, cy - 13, 66, 26, fill=SAND, stroke=GOLD_D, lw=0.9, r=4)
        txt(c, x + 213, cy - 3, str(op2), 8.0, "Inter-Bold", GOLD_D, "center")
        arrow(c, x + 248, cy, x + 284, cy, TERRA, 1.0)
        txt(c, x + 292, cy - 3, str(out), 8.2, "SourceSerif-Semi", TERRA)
    else:
        arrow(c, x + 146, cy, x + 190, cy, TERRA, 1.0)
        txt(c, x + 200, cy - 3, str(out), 8.2, "SourceSerif-Semi", TERRA)


def area_brackets(c, x, y, w, h, top_terms=("x", "+ 4"), side_terms=("3",),
                  cells=(("3x", "12"),)):
    nr, nc = len(side_terms), len(top_terms)
    gw, gh = min(190, w - 90), h - 24
    gx, gy = x + 48, y + 6
    cw, ch = gw / max(1, nc), gh / max(1, nr)
    for j, tt in enumerate(top_terms):
        txt(c, gx + (j + 0.5) * cw, gy + gh + 5, str(tt), 7.6, "Inter-Bold", INDIGO, "center")
    for i, st in enumerate(side_terms):
        ry = gy + (nr - 1 - i) * ch
        txt(c, gx - 8, ry + ch * 0.42, str(st), 7.6, "Inter-Bold", INDIGO, "right")
        for j in range(nc):
            fl = MIST if (i + j) % 2 == 0 else SAND
            rect(c, gx + j * cw, ry, cw, ch, fill=fl, stroke=INDIGO, lw=0.8)
            val = cells[i][j] if i < len(cells) and j < len(cells[i]) else ""
            txt(c, gx + (j + 0.5) * cw, ry + ch * 0.40, str(val), 7.8, "SourceSerif-Semi", INK, "center")


def balance_scale(c, x, y, w, h, left_lbl="2x + 3", right_lbl="11"):
    cx = x + w * 0.50
    by = y + 8
    poly(c, [(cx - 16, by), (cx + 16, by), (cx, by + 20)], fill=GOLD_D, stroke=INK, lw=0.8)
    beam_y = by + 22
    line(c, cx - 96, beam_y, cx + 96, beam_y, INK, 1.4)
    for px, lbl, fl in ((cx - 72, left_lbl, MIST), (cx + 72, right_lbl, SAND)):
        line(c, px, beam_y, px - 28, beam_y + 10, SOFT, 0.65)
        line(c, px, beam_y, px + 28, beam_y + 10, SOFT, 0.65)
        rect(c, px - 38, beam_y + 10, 76, 19, fill=fl, stroke=INDIGO, lw=0.85, r=3)
        txt(c, px, beam_y + 16.5, str(lbl), 8.0, "SourceSerif-Semi", INK, "center")
    txt(c, cx, beam_y + 15, "=", 10.0, "Inter-Bold", TERRA, "center")


def linear_graph(c, x, y, w, h, xlim=(-5, 5), ylim=(-5, 5),
                 lines=((1, 1, "y = x + 1"),), points=None, shade_region=None):
    ox, oy = x + w * 0.22, y + 10
    gw, gh = min(w * 0.56, h * 1.35), h - 18
    x0, x1 = xlim
    y0, y1 = ylim
    def mp(vx, vy):
        return (ox + (vx - x0) / (x1 - x0) * gw, oy + (vy - y0) / (y1 - y0) * gh)
    rect(c, ox, oy, gw, gh, fill=PAPER, stroke=RULE, lw=0.5)
    for gx in range(int(math.ceil(x0)), int(math.floor(x1)) + 1):
        px, _ = mp(gx, 0)
        line(c, px, oy, px, oy + gh, RULE, 0.35)
    for gy in range(int(math.ceil(y0)), int(math.floor(y1)) + 1):
        _, py = mp(0, gy)
        line(c, ox, py, ox + gw, py, RULE, 0.35)
    if x0 <= 0 <= x1:
        zx, _ = mp(0, 0)
        arrow(c, zx, oy, zx, oy + gh + 3, INK, 0.85)
    if y0 <= 0 <= y1:
        _, zy = mp(0, 0)
        arrow(c, ox, zy, ox + gw + 4, zy, INK, 0.85)
    if shade_region:
        poly(c, [mp(px, py) for px, py in shade_region], fill=MIST, stroke=GREEN, lw=0.8)
    cols = [INDIGO, TERRA, GREEN, OCHRE]
    c.saveState()
    pclip = c.beginPath(); pclip.rect(ox, oy, gw, gh); c.clipPath(pclip, stroke=0, fill=0)
    for idx, lspec in enumerate(lines):
        m, b = lspec[0], lspec[1]
        p1, p2 = mp(x0, m * x0 + b), mp(x1, m * x1 + b)
        line(c, p1[0], p1[1], p2[0], p2[1], cols[idx % len(cols)], 1.25)
    c.restoreState()
    for idx, lspec in enumerate(lines):
        if len(lspec) > 2 and lspec[2]:
            txt(c, ox + gw + 10, oy + gh - 12 - idx * 13, str(lspec[2]),
                7.2, "Inter-Bold", cols[idx % len(cols)])
    if points:
        for px, py, plbl in points:
             sx, sy = mp(px, py)
             dot(c, sx, sy, 2.5, fill=TERRA, stroke=INK)
             if plbl:
                 txt(c, sx + 4, sy + 3, str(plbl), 6.6, "Inter-Bold", INK)


def curve_graph(c, x, y, w, h, kind="parabola", coeffs=(1, -2, -3),
                xlim=(-3, 5), ylim=(-5, 6), label="y = x\u00b2 - 2x - 3", tangent_x=None):
    ox, oy = x + w * 0.20, y + 10
    gw, gh = min(w * 0.54, h * 1.35), h - 18
    x0, x1 = xlim
    y0, y1 = ylim
    def mp(vx, vy):
        return (ox + (vx - x0) / (x1 - x0) * gw, oy + (vy - y0) / (y1 - y0) * gh)
    def f(vx):
        if kind == "parabola":
            a, b, cc = coeffs
            return a * vx * vx + b * vx + cc
        if kind == "cubic":
            a, b, cc, d = coeffs
            return a * (vx ** 3) + b * vx * vx + cc * vx + d
        if kind == "exp":
            k, base = coeffs[0], coeffs[1]
            c0 = coeffs[2] if len(coeffs) > 2 else 0
            return k * (base ** vx) + c0
        if kind == "log":
            return coeffs[0] * math.log(max(1e-3, vx)) + (coeffs[1] if len(coeffs) > 1 else 0)
        if kind == "recip":
            return coeffs[0] / vx if abs(vx) > 0.08 else None
        if kind == "inv_sq":
            return coeffs[0] / (vx * vx) if abs(vx) > 0.12 else None
        return vx
    rect(c, ox, oy, gw, gh, fill=PAPER, stroke=RULE, lw=0.5)
    if x0 <= 0 <= x1:
        zx, _ = mp(0, 0); arrow(c, zx, oy, zx, oy + gh + 3, INK, 0.8)
    if y0 <= 0 <= y1:
        _, zy = mp(0, 0); arrow(c, ox, zy, ox + gw + 4, zy, INK, 0.8)
    c.saveState()
    pclip = c.beginPath(); pclip.rect(ox, oy, gw, gh); c.clipPath(pclip, stroke=0, fill=0)
    steps = 90
    prev_pt = None
    for i in range(steps + 1):
        vx = x0 + (x1 - x0) * i / steps
        if kind == "log" and vx <= 0.05:
            prev_pt = None; continue
        vy = f(vx)
        if vy is None or abs(vy) > max(abs(y0), abs(y1)) * 4:
            prev_pt = None; continue
        cur_pt = mp(vx, vy)
        if prev_pt is not None:
            line(c, prev_pt[0], prev_pt[1], cur_pt[0], cur_pt[1], INDIGO, 1.3)
        prev_pt = cur_pt
    if tangent_x is not None:
        h_eps = 1e-4
        y_t = f(tangent_x)
        slope = (f(tangent_x + h_eps) - f(tangent_x - h_eps)) / (2 * h_eps)
        p1 = mp(x0, y_t + slope * (x0 - tangent_x))
        p2 = mp(x1, y_t + slope * (x1 - tangent_x))
        line(c, p1[0], p1[1], p2[0], p2[1], TERRA, 1.0, dash=(3, 2))
        tx_p, ty_p = mp(tangent_x, y_t)
        dot(c, tx_p, ty_p, 2.7, fill=TERRA, stroke=INK)
    c.restoreState()
    if label:
        txt(c, ox + gw + 10, oy + gh - 14, label, 7.2, "Inter-Bold", INDIGO)


def network_graph(c, x, y, w, h, nodes=None, edges=None):
    nodes = nodes or [("A", 0.12, 0.50), ("B", 0.42, 0.84), ("C", 0.42, 0.16),
                      ("D", 0.74, 0.84), ("E", 0.74, 0.16), ("F", 0.92, 0.50)]
    edges = edges or [("A", "B", "4"), ("A", "C", "3"), ("B", "C", "2"),
                      ("B", "D", "5"), ("C", "E", "6"), ("D", "F", "3"), ("E", "F", "4"), ("D", "E", "2")]
    pos = {nm: (x + fx * (w - 24) + 12, y + fy * (h - 20) + 10) for nm, fx, fy in nodes}
    for u, v, wt in edges:
        x1, y1 = pos[u]; x2, y2 = pos[v]
        line(c, x1, y1, x2, y2, SLATE, 1.0)
        if wt:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            rect(c, mx - 6, my - 5, 12, 10, fill=PAPER, stroke=None)
            txt(c, mx, my - 2.5, str(wt), 6.5, "Inter-Bold", TERRA, "center")
    for nm, (px, py) in pos.items():
        dot(c, px, py, 7.5, fill=SAND, stroke=INDIGO)
        txt(c, px, py - 2.6, nm, 7.0, "Inter-Bold", INK, "center")


# =====================================================================
# 3. GEOMETRY & TRIGONOMETRY DIAGRAMS (MYP 1-5)
# =====================================================================
def angle_figure(c, x, y, w, h, mode="line", labels=("128\u00b0", "x"), split_deg=52):
    cx, cy = x + w * 0.48, y + h * 0.24
    if mode == "line":
        line(c, cx - 95, cy, cx + 95, cy, INK, 1.05)
        rad = math.radians(split_deg)
        line(c, cx, cy, cx + 68 * math.cos(rad), cy + 68 * math.sin(rad), OCHRE, 1.15)
        dot(c, cx, cy, 2.3, fill=INK)
        txt(c, cx - 32, cy + 12, labels[0], 7.4, "Inter-Bold", INK, "center")
        txt(c, cx + 28, cy + 10, labels[1], 7.4, "Inter-Bold", TERRA, "center")
    elif mode == "right":
        line(c, cx - 30, cy, cx + 70, cy, INK, 1.05)
        line(c, cx - 30, cy, cx - 30, cy + 56, INK, 1.05)
        rect(c, cx - 30, cy, 9, 9, fill=None, stroke=INK, lw=0.7)
        rad = math.radians(split_deg)
        line(c, cx - 30, cy, cx - 30 + 64 * math.cos(rad), cy + 64 * math.sin(rad), OCHRE, 1.1)
        txt(c, cx + 6, cy + 8, labels[0], 7.2, "Inter-Bold", INK)
        txt(c, cx - 18, cy + 32, labels[1], 7.2, "Inter-Bold", TERRA)
    elif mode == "vert":
        cy = y + h * 0.50
        line(c, cx - 80, cy - 26, cx + 80, cy + 26, INK, 1.05)
        line(c, cx - 72, cy + 28, cx + 72, cy - 28, OCHRE, 1.05)
        txt(c, cx, cy + 12, labels[0], 7.3, "Inter-Bold", INK, "center")
        txt(c, cx, cy - 19, labels[1], 7.3, "Inter-Bold", TERRA, "center")
    elif mode == "parallel":
        y1, y2 = y + h * 0.28, y + h * 0.72
        arrow(c, cx - 95, y1, cx + 95, y1, INK, 1.0)
        arrow(c, cx - 95, y2, cx + 95, y2, INK, 1.0)
        line(c, cx - 32, y + 6, cx + 34, y + h - 6, TERRA, 1.1)
        txt(c, cx + 22, y2 - 12, labels[0], 7.2, "Inter-Bold", INK)
        txt(c, cx + 4, y1 + 5, labels[1], 7.2, "Inter-Bold", TERRA)
    elif mode == "bearing":
        nx, ny = cx - 40, y + h * 0.32
        arrow(c, nx, ny, nx, y + h - 8, GREEN, 1.0)
        txt(c, nx, y + h - 6, "N", 7.2, "Inter-Bold", GREEN, "center")
        bx, by = nx + 92, ny + 26
        line(c, nx, ny, bx, by, TERRA, 1.15)
        dot(c, nx, ny, 2.5, fill=INK); dot(c, bx, by, 2.5, fill=TERRA)
        txt(c, nx + 24, ny + 20, labels[0], 7.2, "Inter-Bold", TERRA)
        if len(labels) > 1:
            txt(c, bx + 8, by - 3, labels[1], 7.0, "Inter-Semi", INK)
    else:  # triangle / ext_angle
        pts = [(cx - 72, y + 10), (cx + 62, y + 10), (cx - 10, y + h - 10)]
        poly(c, pts, fill=SAND, stroke=OCHRE, lw=1.0)
        if mode == "ext_angle":
            line(c, pts[1][0], pts[1][1], pts[1][0] + 44, pts[1][1], INK, 1.0)
        lbls = list(labels) + [""] * 3
        txt(c, pts[0][0] + 18, pts[0][1] + 6, lbls[0], 7.0, "Inter-Bold", INK)
        txt(c, pts[1][0] - 24, pts[1][1] + 6, lbls[1], 7.0, "Inter-Bold", TERRA)
        txt(c, pts[2][0] - 3, pts[2][1] - 16, lbls[2], 7.0, "Inter-Bold", INDIGO, "center")


def compass_construction(c, x, y, w, h, kind="bisector"):
    cx, cy = x + w * 0.48, y + h * 0.50
    if kind == "bisector":
        ax, bx = cx - 54, cx + 54
        line(c, ax, cy, bx, cy, INK, 1.2)
        dot(c, ax, cy, 2.5, fill=INK); dot(c, bx, cy, 2.5, fill=INK)
        txt(c, ax - 9, cy - 3, "A", 7.4, "Inter-Bold", INK)
        txt(c, bx + 5, cy - 3, "B", 7.4, "Inter-Bold", INK)
        line(c, cx, y + 6, cx, y + h - 6, TERRA, 1.0, dash=(4, 2))
        rect(c, cx, cy, 7, 7, fill=None, stroke=TERRA, lw=0.7)
        for sign in (-1, 1):
            iy = cy + sign * (h * 0.36)
            line(c, cx - 9, iy - 5, cx + 9, iy + 5, OCHRE, 0.85)
            line(c, cx - 9, iy + 5, cx + 9, iy - 5, OCHRE, 0.85)
    else:
        ox, oy = cx - 64, y + 14
        line(c, ox, oy, ox + 124, oy, INK, 1.1)
        line(c, ox, oy, ox + 92, oy + h - 24, INK, 1.1)
        line(c, ox, oy, ox + 118, oy + (h - 24) * 0.46, TERRA, 1.05, dash=(4, 2))
        dot(c, ox, oy, 2.5, fill=INK)
        txt(c, ox - 10, oy - 2, "O", 7.4, "Inter-Bold", INK)


def coord_grid(c, x, y, w, h, xlim=(-5, 5), ylim=(-4, 4), points=None,
               polygon_pts=None, poly2_pts=None, mirror_axis=None, vectors=None):
    gw, gh = min(w * 0.62, h * 1.45), h - 14
    ox = x + (w - gw) / 2
    oy = y + 7
    x0, x1 = xlim; y0, y1 = ylim
    def mp(vx, vy):
        return (ox + (vx - x0) / (x1 - x0) * gw, oy + (vy - y0) / (y1 - y0) * gh)
    rect(c, ox, oy, gw, gh, fill=PAPER, stroke=RULE, lw=0.5)
    for gx in range(x0, x1 + 1):
        px, _ = mp(gx, 0); line(c, px, oy, px, oy + gh, RULE, 0.32)
    for gy in range(y0, y1 + 1):
        _, py = mp(0, gy); line(c, ox, py, ox + gw, py, RULE, 0.32)
    zx, zy = mp(0, 0)
    arrow(c, ox, zy, ox + gw + 4, zy, INK, 0.85)
    arrow(c, zx, oy, zx, oy + gh + 4, INK, 0.85)
    if mirror_axis == "y":
        line(c, zx, oy, zx, oy + gh, TERRA, 1.1, dash=(3, 2))
    elif mirror_axis == "x":
        line(c, ox, zy, ox + gw, zy, TERRA, 1.1, dash=(3, 2))
    if polygon_pts:
        poly(c, [mp(px, py) for px, py in polygon_pts], fill=MIST, stroke=GREEN, lw=1.0)
    if poly2_pts:
        poly(c, [mp(px, py) for px, py in poly2_pts], fill=BLUSH, stroke=TERRA, lw=1.0)
    if vectors:
        for vec in vectors:
            vx0, vy0, vx1, vy1 = vec[:4]
            vlbl = vec[4] if len(vec) > 4 else ""
            p0, p1 = mp(vx0, vy0), mp(vx1, vy1)
            arrow(c, p0[0], p0[1], p1[0], p1[1], INDIGO, 1.3)
            if vlbl:
                txt(c, (p0[0] + p1[0]) / 2 + 4, (p0[1] + p1[1]) / 2 + 3, vlbl, 7.0, "Inter-Bold", INDIGO)
    if points is None and not polygon_pts and not vectors:
        points = [(-3, 2, "A(-3,2)"), (2, 3, "B(2,3)"), (4, -2, "C(4,-2)")]
    if points:
        for pt in points:
            px, py = pt[0], pt[1]
            lbl = pt[2] if len(pt) > 2 else ""
            sx, sy = mp(px, py)
            dot(c, sx, sy, 2.5, fill=TERRA, stroke=INK)
            if lbl:
                txt(c, sx + 4, sy + 3, str(lbl), 6.5, "Inter-Bold", INK)


def mensuration_shape(c, x, y, w, h, kind="L_shape", dims=("10 cm", "7 cm", "4 cm", "3 cm")):
    cx, cy = x + w * 0.44, y + 12
    d = list(dims) + ["", "", "", ""]
    if kind == "L_shape":
        pts = [(cx - 56, cy), (cx + 48, cy), (cx + 48, cy + 24), (cx - 12, cy + 24),
               (cx - 12, cy + h - 22), (cx - 56, cy + h - 22)]
        poly(c, pts, fill=SAND, stroke=OCHRE, lw=1.0)
        txt(c, cx - 4, cy - 9, d[0], 6.8, "Inter-Bold", INK, "center")
        txt(c, cx - 62, cy + (h - 22) / 2, d[1], 6.8, "Inter-Bold", INK, "right")
        txt(c, cx - 34, cy + h - 18, d[2], 6.8, "Inter-Bold", TERRA, "center")
        txt(c, cx + 53, cy + 10, d[3], 6.8, "Inter-Bold", TERRA)
    elif kind == "parallelogram":
        pts = [(cx - 60, cy + 4), (cx + 36, cy + 4), (cx + 58, cy + h - 22), (cx - 38, cy + h - 22)]
        poly(c, pts, fill=MIST, stroke=GREEN, lw=1.0)
        line(c, cx - 38, cy + 4, cx - 38, cy + h - 22, TERRA, 0.9, dash=(3, 2))
        rect(c, cx - 38, cy + 4, 7, 7, fill=None, stroke=TERRA, lw=0.6)
        txt(c, cx - 12, cy - 6, d[0], 7.0, "Inter-Bold", INK, "center")
        txt(c, cx - 33, cy + (h - 22) * 0.45, d[1], 7.0, "Inter-Bold", TERRA)
    elif kind == "trapezium":
        pts = [(cx - 64, cy + 4), (cx + 64, cy + 4), (cx + 34, cy + h - 22), (cx - 34, cy + h - 22)]
        poly(c, pts, fill=SAND, stroke=OCHRE, lw=1.0)
        line(c, cx - 34, cy + 4, cx - 34, cy + h - 22, TERRA, 0.9, dash=(3, 2))
        txt(c, cx, cy - 6, d[0], 7.0, "Inter-Bold", INK, "center")
        txt(c, cx, cy + h - 18, d[1], 7.0, "Inter-Bold", INK, "center")
        txt(c, cx - 29, cy + (h - 22) * 0.45, d[2], 7.0, "Inter-Bold", TERRA)
    elif kind == "triangle":
        pts = [(cx - 60, cy + 4), (cx + 60, cy + 4), (cx - 10, cy + h - 20)]
        poly(c, pts, fill=MIST, stroke=GREEN, lw=1.0)
        line(c, cx - 10, cy + 4, cx - 10, cy + h - 20, TERRA, 0.9, dash=(3, 2))
        rect(c, cx - 10, cy + 4, 7, 7, fill=None, stroke=TERRA, lw=0.6)
        txt(c, cx, cy - 6, d[0], 7.0, "Inter-Bold", INK, "center")
        txt(c, cx - 5, cy + (h - 20) * 0.45, d[1], 7.0, "Inter-Bold", TERRA)
    elif kind in ("circle", "sector"):
        r = min(h * 0.40, 32)
        oy_c = y + h * 0.50
        if kind == "circle":
            dot(c, cx, oy_c, r, fill=SAND, stroke=OCHRE)
            line(c, cx, oy_c, cx + r, oy_c, TERRA, 1.1)
            dot(c, cx, oy_c, 2.2, fill=INK)
            txt(c, cx + r / 2, oy_c + 4, d[0], 7.0, "Inter-Bold", TERRA, "center")
        else:
            deg = 110.0
            p = c.beginPath(); p.moveTo(cx, oy_c - 6)
            for k in range(17):
                a = math.radians(deg * k / 16.0)
                p.lineTo(cx + r * 1.15 * math.cos(a), oy_c - 6 + r * 1.15 * math.sin(a))
            p.close()
            c.saveState(); c.setFillColor(SAND); c.setStrokeColor(OCHRE); c.setLineWidth(1.0)
            c.drawPath(p, stroke=1, fill=1); c.restoreState()
            txt(c, cx + r * 0.6, oy_c - 15, d[0], 7.0, "Inter-Bold", INK)
            txt(c, cx + 14, oy_c + 4, d[1], 7.0, "Inter-Bold", TERRA)
    elif kind in ("cylinder", "cone", "sphere"):
        oy_c = y + h * 0.50
        if kind == "cylinder":
            rw, rh = 34, 8
            bh_c = h - 28
            rect(c, cx - rw, y + 12, 2 * rw, bh_c, fill=MIST, stroke=GREEN, lw=0.9)
            c.saveState(); c.setFillColor(SAND); c.setStrokeColor(GREEN); c.setLineWidth(0.9)
            c.ellipse(cx - rw, y + 12 + bh_c - rh, cx + rw, y + 12 + bh_c + rh, stroke=1, fill=1)
            c.ellipse(cx - rw, y + 12 - rh, cx + rw, y + 12 + rh, stroke=1, fill=0)
            c.restoreState()
            line(c, cx, y + 12 + bh_c, cx + rw, y + 12 + bh_c, TERRA, 1.0)
            txt(c, cx + rw / 2, y + 14 + bh_c, d[0], 6.8, "Inter-Bold", TERRA, "center")
            txt(c, cx + rw + 6, y + 12 + bh_c / 2, d[1], 6.8, "Inter-Bold", INK)
        elif kind == "cone":
            rw, rh = 34, 8
            poly(c, [(cx - rw, y + 14), (cx + rw, y + 14), (cx, y + h - 10)], fill=SAND, stroke=OCHRE, lw=0.95)
            c.saveState(); c.setFillColor(PAPER); c.setStrokeColor(OCHRE); c.setLineWidth(0.85)
            c.ellipse(cx - rw, y + 14 - rh, cx + rw, y + 14 + rh, stroke=1, fill=1)
            c.restoreState()
            line(c, cx, y + 14, cx, y + h - 10, TERRA, 0.85, dash=(3, 2))
            line(c, cx, y + 14, cx + rw, y + 14, INDIGO, 0.95)
            txt(c, cx + rw / 2, y + 6, d[0], 6.8, "Inter-Bold", INDIGO, "center")
            txt(c, cx - 4, y + h * 0.48, d[1], 6.8, "Inter-Bold", TERRA, "right")
        else:
            r = min(h * 0.40, 30)
            dot(c, cx, oy_c, r, fill=MIST, stroke=INDIGO)
            c.saveState(); c.setStrokeColor(INDIGO); c.setLineWidth(0.7); c.setDash(3, 2)
            c.ellipse(cx - r, oy_c - r * 0.3, cx + r, oy_c + r * 0.3, stroke=1, fill=0)
            c.restoreState()
            line(c, cx, oy_c, cx + r, oy_c, TERRA, 1.0)
            txt(c, cx + r / 2, oy_c + 4, d[0], 7.0, "Inter-Bold", TERRA, "center")
    elif kind == "net_cuboid":
        s = min(13.0, (h - 14) / 4.0)
        gx, gy = cx - 40, y + 8
        for rx, ry, rw_u, rh_u, fl in (
            (0, s, 1.6, 1, SAND), (1.6, s, 1, 1, MIST), (2.6, s, 1.6, 1, SAND), (4.2, s, 1, 1, MIST),
            (1.6, 2 * s, 1, 1.2, BLUSH), (1.6, -0.2 * s, 1, 1.2, BLUSH)
        ):
            rect(c, gx + rx * s, gy + ry, rw_u * s, rh_u * s, fill=fl, stroke=OCHRE, lw=0.75)
        txt(c, gx + 75, y + h * 0.50, f"Net: {d[0]} \u00d7 {d[1]} \u00d7 {d[2]}", 7.0, "Inter-Semi", INK)
    elif kind == "tri_prism":
        poly(c, [(cx - 56, cy + 4), (cx - 4, cy + 4), (cx - 30, cy + h - 22)], fill=MIST, stroke=GREEN, lw=1.0)
        poly(c, [(cx - 4, cy + 4), (cx + 52, cy + 18), (cx + 26, cy + h - 8), (cx - 30, cy + h - 22)],
             fill=SAND, stroke=GREEN, lw=0.9)
        txt(c, cx - 30, cy - 6, d[0], 6.8, "Inter-Bold", INK, "center")
        txt(c, cx + 32, cy + 3, d[1], 6.8, "Inter-Bold", TERRA)
    else:  # cuboid
        bw_c, bh_c = 68, h - 32
        dx, dy = 24, 14
        rect(c, cx - 44, cy + 4, bw_c, bh_c, fill=SAND, stroke=OCHRE, lw=0.95)
        poly(c, [(cx - 44, cy + 4 + bh_c), (cx - 44 + dx, cy + 4 + bh_c + dy),
                 (cx - 44 + bw_c + dx, cy + 4 + bh_c + dy), (cx - 44 + bw_c, cy + 4 + bh_c)],
             fill=PAPER, stroke=OCHRE, lw=0.85)
        poly(c, [(cx - 44 + bw_c, cy + 4), (cx - 44 + bw_c + dx, cy + 4 + dy),
                 (cx - 44 + bw_c + dx, cy + 4 + bh_c + dy), (cx - 44 + bw_c, cy + 4 + bh_c)],
             fill=BLUSH, stroke=OCHRE, lw=0.85)
        txt(c, cx - 10, cy - 6, d[0], 6.8, "Inter-Bold", INK, "center")
        txt(c, cx + 38, cy + 3, d[1], 6.8, "Inter-Bold", TERRA)
        txt(c, cx + 54, cy + 14 + bh_c / 2, d[2], 6.8, "Inter-Bold", INDIGO)


def right_triangle_trig(c, x, y, w, h, a="6 cm", b="8 cm", hyp="c = ?", angle_lbl="\u03b8", mode="pythag"):
    x0, y0 = x + w * 0.30, y + 12
    tw, th = 96, h - 24
    pts = [(x0, y0), (x0 + tw, y0), (x0, y0 + th)]
    poly(c, pts, fill=SAND, stroke=OCHRE, lw=1.05)
    rect(c, x0, y0, 8, 8, fill=None, stroke=INK, lw=0.7)
    txt(c, x0 - 6, y0 + th / 2, str(a), 7.2, "Inter-Bold", INK, "right")
    txt(c, x0 + tw / 2, y0 - 9, str(b), 7.2, "Inter-Bold", INK, "center")
    txt(c, x0 + tw * 0.56, y0 + th * 0.56, str(hyp), 7.2, "Inter-Bold", TERRA)
    if mode != "pythag" and angle_lbl:
        txt(c, x0 + tw - 24, y0 + 6, str(angle_lbl), 7.4, "Inter-Bold", INDIGO)


def circle_theorem(c, x, y, w, h, mode="central", labels=("116\u00b0", "x")):
    cx, cy = x + w * 0.44, y + h * 0.50
    r = min(h * 0.42, 34)
    dot(c, cx, cy, r, fill=PAPER, stroke=INK)
    pA = (cx - r * 0.82, cy - r * 0.57)
    pB = (cx + r * 0.82, cy - r * 0.57)
    pP = (cx + r * 0.18, cy + r * 0.98)
    if mode == "central":
        line(c, pA[0], pA[1], cx, cy, OCHRE, 1.0)
        line(c, pB[0], pB[1], cx, cy, OCHRE, 1.0)
        line(c, pA[0], pA[1], pP[0], pP[1], INDIGO, 1.0)
        line(c, pB[0], pB[1], pP[0], pP[1], INDIGO, 1.0)
        dot(c, cx, cy, 2.2, fill=INK)
        txt(c, cx, cy - 11, labels[0], 6.8, "Inter-Bold", OCHRE, "center")
        txt(c, pP[0], pP[1] - 13, labels[1], 7.0, "Inter-Bold", TERRA, "center")
    elif mode == "semicircle":
        line(c, cx - r, cy, cx + r, cy, INK, 1.1)
        line(c, cx - r, cy, pP[0], pP[1], INDIGO, 1.0)
        line(c, cx + r, cy, pP[0], pP[1], INDIGO, 1.0)
        dot(c, cx, cy, 2.2, fill=INK)
        txt(c, cx - r + 14, cy + 4, labels[0], 6.8, "Inter-Bold", INK)
        txt(c, cx + r - 20, cy + 4, labels[1], 6.8, "Inter-Bold", TERRA)
    elif mode == "tangent":
        tx_pt, ty_pt = cx, cy - r
        line(c, cx - r - 18, ty_pt, cx + r + 18, ty_pt, TERRA, 1.1)
        line(c, cx, cy, tx_pt, ty_pt, INDIGO, 1.0)
        line(c, cx, cy, cx + r + 12, ty_pt, INK, 0.95)
        rect(c, tx_pt, ty_pt, 6, 6, fill=None, stroke=INK, lw=0.6)
        dot(c, cx, cy, 2.2, fill=INK)
        txt(c, cx + r + 16, ty_pt + 4, labels[0], 6.8, "Inter-Bold", TERRA)
    else:  # cyclic
        pQ = (cx - r * 0.45, cy - r * 0.89)
        pts = [pA, pQ, pB, pP]
        poly(c, pts, fill=SAND, stroke=OCHRE, lw=0.95)
        txt(c, pQ[0] + 4, pQ[1] + 6, labels[0], 6.8, "Inter-Bold", INK)
        txt(c, pP[0] - 4, pP[1] - 12, labels[1], 6.8, "Inter-Bold", TERRA)


def non_right_trig(c, x, y, w, h, mode="triangle", sides=("9 cm", "11 cm", "c"), angles=("48\u00b0", "B", "C")):
    if mode == "wave":
        ox, oy = x + 32, y + h * 0.50
        gw, gh = w - 52, h * 0.38
        arrow(c, ox, oy, ox + gw + 6, oy, INK, 0.85)
        arrow(c, ox, y + 6, ox, y + h - 6, INK, 0.85)
        pts = [(ox + i / 60.0 * gw, oy + math.sin(2 * math.pi * i / 60.0) * gh) for i in range(61)]
        for i in range(60):
            line(c, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], INDIGO, 1.2)
        txt(c, ox + gw - 4, oy + gh - 2, sides[0], 7.0, "Inter-Bold", INDIGO, "right")
    else:
        pts = [(x + w * 0.25, y + 10), (x + w * 0.72, y + 10), (x + w * 0.56, y + h - 10)]
        poly(c, pts, fill=MIST, stroke=GREEN, lw=1.05)
        txt(c, (pts[0][0] + pts[1][0]) / 2, y + 2, sides[2], 7.0, "Inter-Bold", INK, "center")
        txt(c, (pts[0][0] + pts[2][0]) / 2 - 14, y + h * 0.52, sides[1], 7.0, "Inter-Bold", INK, "right")
        txt(c, (pts[1][0] + pts[2][0]) / 2 + 8, y + h * 0.52, sides[0], 7.0, "Inter-Bold", TERRA)
        txt(c, pts[0][0] + 18, pts[0][1] + 5, angles[0], 7.0, "Inter-Bold", INDIGO)


# =====================================================================
# 4. STATISTICS & PROBABILITY DIAGRAMS (MYP 1-5)
# =====================================================================
def bar_chart(c, x, y, w, h, cats=("Walk", "Bus", "Cycle", "Car"), vals=(12, 9, 6, 5),
              y_max=15, y_step=5, y_start=0, title=""):
    ox, oy = x + 36, y + 14
    gw, gh = w - 54, h - (26 if title else 20)
    if title:
        txt(c, ox + gw / 2, y + h - 10, title, 7.0, "Inter-Bold", INK, "center")
    line(c, ox, oy, ox, oy + gh, INK, 0.85)
    line(c, ox, oy, ox + gw, oy, INK, 0.85)
    span = max(1e-6, float(y_max - y_start))
    yv = y_start
    while yv <= y_max + 1e-6:
        py = oy + (yv - y_start) / span * gh
        line(c, ox - 3, py, ox + gw, py, RULE, 0.35)
        txt(c, ox - 5, py - 2.5, str(yv), 6.2, "Inter", MUTE, "right")
        yv += max(1, y_step)
    n = len(cats)
    slot = gw / max(1, n)
    bw = slot * 0.56
    for i, (cat, val) in enumerate(zip(cats, vals)):
        bx = ox + i * slot + (slot - bw) / 2
        bh = max(1.0, (val - y_start) / span * gh)
        rect(c, bx, oy, bw, bh, fill=MIST if i % 2 == 0 else SAND, stroke=GREEN, lw=0.75, hatch=(i % 2 == 0))
        txt(c, bx + bw / 2, oy - 10, str(cat), 6.4, "Inter-Semi", INK, "center")


def dot_plot(c, x, y, w, h, data_counts=((0, 2), (1, 5), (2, 7), (3, 4), (4, 1), (5, 1)), axis_label="Score"):
    ox, oy = x + 32, y + 18
    gw = w - 64
    line(c, ox, oy, ox + gw, oy, INK, 0.9)
    n = len(data_counts)
    max_c = max(cnt for _, cnt in data_counts) if data_counts else 1
    step_y = min(7.2, (h - 28) / max(1, max_c))
    for i, (val, cnt) in enumerate(data_counts):
        px = ox + (i + 0.5) * gw / max(1, n)
        line(c, px, oy - 3, px, oy + 3, INK, 0.7)
        txt(c, px, oy - 11, str(val), 6.5, "Inter-Semi", INK, "center")
        for k in range(cnt):
            dot(c, px, oy + 6 + k * step_y, 2.5, fill=TERRA, stroke=INK)
    txt(c, ox + gw + 8, oy - 2, axis_label, 6.6, "Inter-Bold", SOFT)


def pie_chart(c, x, y, w, h, slices=(("Sport", 150), ("Music", 90), ("Drama", 60), ("Art", 60))):
    cx, cy = x + w * 0.34, y + h * 0.50
    r = min(h * 0.42, 34)
    cols = [(MIST, True), (SAND, False), (BLUSH, True), (spec.SLATE_PALE, False), (PAPER, False)]
    a0 = 90.0
    for i, (lbl, deg) in enumerate(slices):
        fl, ht = cols[i % len(cols)]
        p = c.beginPath(); p.moveTo(cx, cy)
        for k in range(13):
            a = math.radians(a0 - deg * k / 12.0)
            p.lineTo(cx + r * math.cos(a), cy + r * math.sin(a))
        p.close()
        c.saveState(); c.setFillColor(fl); c.setStrokeColor(INK); c.setLineWidth(0.75)
        c.drawPath(p, stroke=1, fill=1); c.restoreState()
        a0 -= deg
        # Legend on right
        ly = y + h - 15 - i * 13
        rect(c, x + w * 0.56, ly - 2, 9, 8, fill=fl, stroke=INK, lw=0.5, hatch=ht)
        txt(c, x + w * 0.56 + 14, ly - 1, f"{lbl} ({deg}\u00b0)", 6.8, "Inter-Semi", INK)


def box_plot(c, x, y, w, h, stats=((12, 18, 24, 31, 40, "Set A"),), vmin=10, vmax=45, unit=""):
    ox, oy = x + 36, y + 16
    gw = w - 88
    line(c, ox, oy, ox + gw, oy, INK, 0.85)
    span = max(1e-6, float(vmax - vmin))
    for k in range(6):
        tv = vmin + span * k / 5.0
        px = ox + (tv - vmin) / span * gw
        line(c, px, oy - 3, px, oy + 3, INK, 0.7)
        txt(c, px, oy - 11, f"{tv:g}{unit}", 6.2, "Inter", SOFT, "center")
    nb = len(stats)
    row_h = (h - 24) / max(1, nb)
    for idx, (mn, q1, med, q3, mx, lbl) in enumerate(stats):
        by = oy + 8 + idx * row_h + row_h * 0.35
        bh = min(13.0, row_h * 0.55)
        def mp(v):
            return ox + (v - vmin) / span * gw
        line(c, mp(mn), by, mp(q1), by, INK, 0.9)
        line(c, mp(q3), by, mp(mx), by, INK, 0.9)
        line(c, mp(mn), by - bh / 2, mp(mn), by + bh / 2, INK, 0.9)
        line(c, mp(mx), by - bh / 2, mp(mx), by + bh / 2, INK, 0.9)
        rect(c, mp(q1), by - bh / 2, mp(q3) - mp(q1), bh,
             fill=MIST if idx == 0 else SAND, stroke=INDIGO if idx == 0 else TERRA, lw=0.9)
        line(c, mp(med), by - bh / 2, mp(med), by + bh / 2, TERRA, 1.4)
        txt(c, ox + gw + 8, by - 2.5, lbl, 6.8, "Inter-Bold", INK)


def histogram_fd(c, x, y, w, h, bins=((0, 10, 1.2), (10, 20, 2.8), (20, 40, 1.6), (40, 60, 0.7)),
                 ylabel="FD"):
    ox, oy = x + 38, y + 15
    gw, gh = w - 58, h - 23
    line(c, ox, oy, ox, oy + gh, INK, 0.85)
    line(c, ox, oy, ox + gw, oy, INK, 0.85)
    xmin = bins[0][0]; xmax = bins[-1][1]
    ymax = max(b[2] for b in bins) * 1.15
    for i, (a, b, fd) in enumerate(bins):
        bx = ox + (a - xmin) / (xmax - xmin) * gw
        bw = (b - a) / (xmax - xmin) * gw
        bh = fd / ymax * gh
        rect(c, bx, oy, bw, bh, fill=MIST if i % 2 == 0 else SAND, stroke=INDIGO, lw=0.8)
        txt(c, bx, oy - 10, str(a), 6.0, "Inter", SOFT, "center")
    txt(c, ox + gw, oy - 10, str(xmax), 6.0, "Inter", SOFT, "center")
    txt(c, ox - 6, oy + gh - 5, ylabel, 6.4, "Inter-Bold", INDIGO, "right")


def cum_freq_curve(c, x, y, w, h, xs=(0, 10, 20, 30, 40, 50), ys=(0, 6, 22, 46, 56, 60), xlab="x"):
    ox, oy = x + 38, y + 15
    right_pad = max(24, int(len(str(xlab)) * 4.2) + 12)
    gw, gh = w - 38 - right_pad, h - 23
    line(c, ox, oy, ox, oy + gh, INK, 0.85)
    line(c, ox, oy, ox + gw, oy, INK, 0.85)
    xmax, ymax = max(xs), max(ys)
    pts = [(ox + vx / xmax * gw, oy + vy / ymax * gh) for vx, vy in zip(xs, ys)]
    for i in range(len(pts) - 1):
        line(c, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], TERRA, 1.2)
    for px, py in pts:
        dot(c, px, py, 2.1, fill=TERRA, stroke=INK)
    my = oy + 0.5 * gh
    line(c, ox, my, ox + gw * 0.55, my, GREEN, 0.8, dash=(3, 2))
    txt(c, ox - 5, oy + gh - 3, str(ymax), 6.2, "Inter", SOFT, "right")
    txt(c, ox + gw + 5, oy - 2, xlab, 6.2, "Inter-Semi", SOFT)


def scatter_plot(c, x, y, w, h, pts=((1, 2.1), (2, 3.4), (3, 4.2), (4, 5.8), (5, 6.9), (6, 8.1)),
                 fit=(1.0, 1.2), xlab="x", ylab="y"):
    ox, oy = x + 36, y + 14
    gw, gh = w - 64, h - 22
    line(c, ox, oy, ox, oy + gh, INK, 0.85)
    line(c, ox, oy, ox + gw, oy, INK, 0.85)
    xs_v = [p[0] for p in pts]
    ys_v = [p[1] for p in pts]
    xmin = min(0.0, min(xs_v))
    xmax = max(xs_v) * 1.15 if max(xs_v) > 0 else 1.0
    ymin = min(0.0, min(ys_v))
    ymax = max(ys_v) * 1.15 if max(ys_v) > 0 else 1.0
    xspan = max(xmax - xmin, 1e-6)
    yspan = max(ymax - ymin, 1e-6)

    def _map_pt(vx, vy):
        return ox + (vx - xmin) / xspan * gw, oy + (vy - ymin) / yspan * gh

    if fit is not None and len(pts) >= 2:
        a, b = fit
        err_cm = sum((py - (a + b * px)) ** 2 for px, py in pts)
        err_mc = sum((py - (b + a * px)) ** 2 for px, py in pts)
        c0, m0 = (a, b) if err_cm <= err_mc else (b, a)
        x_lo = max(xmin, min(xs_v) - 0.12 * (max(xs_v) - min(xs_v) + 1))
        x_hi = min(xmax, max(xs_v) + 0.12 * (max(xs_v) - min(xs_v) + 1))
        # Clip segment endpoints strictly inside [ymin, ymax]
        seg = []
        for vx in (x_lo, x_hi):
            vy = c0 + m0 * vx
            if ymin <= vy <= ymax:
                seg.append((vx, vy))
        if abs(m0) > 1e-9:
            for vy_b in (ymin, ymax):
                vx_b = (vy_b - c0) / m0
                if x_lo <= vx_b <= x_hi:
                    seg.append((vx_b, vy_b))
        seg = sorted(set((round(u, 5), round(v, 5)) for u, v in seg))
        if len(seg) >= 2:
            p0 = _map_pt(*seg[0])
            p1 = _map_pt(*seg[-1])
            c.saveState()
            pth = c.beginPath()
            pth.rect(ox, oy, gw, gh)
            c.clipPath(pth, stroke=0, fill=0)
            line(c, p0[0], p0[1], p1[0], p1[1], GREEN, 0.95, dash=(4, 2))
            c.restoreState()
    for vx, vy in pts:
        px, py = _map_pt(vx, vy)
        dot(c, px, py, 2.4, fill=TERRA, stroke=INK)
    txt(c, ox + gw + 6, oy - 2, xlab, 6.5, "Inter-Bold", SOFT)
    txt(c, ox - 6, oy + gh - 4, ylab, 6.5, "Inter-Bold", SOFT, "right")


def venn2(c, x, y, w, h, label_a="A", label_b="B", only_a="5", both="3", only_b="7", outside="4", u_label="U"):
    vw = min(w - 24, 210)
    vx = x + (w - vw) / 2
    rect(c, vx, y + 4, vw, h - 8, fill=PAPER, stroke=INK, lw=0.8, r=3)
    txt(c, vx + 6, y + h - 13, str(u_label), 6.8, "Inter-Bold", INK)
    cy = y + h * 0.46
    r = min((h - 22) * 0.44, 30)
    c1, c2 = vx + vw * 0.39, vx + vw * 0.61
    c.saveState()
    c.setFillColor(MIST); c.setStrokeColor(GREEN); c.setLineWidth(0.9)
    c.circle(c1, cy, r, stroke=1, fill=1)
    c.setFillColor(BLUSH); c.setStrokeColor(TERRA)
    c.circle(c2, cy, r, stroke=0, fill=0)
    c.setStrokeColor(TERRA); c.circle(c2, cy, r, stroke=1, fill=0)
    c.setStrokeColor(GREEN); c.circle(c1, cy, r, stroke=1, fill=0)
    c.restoreState()
    txt(c, c1 - r * 0.45, cy + r + 3, str(label_a), 6.8, "Inter-Bold", GREEN, "center")
    txt(c, c2 + r * 0.45, cy + r + 3, str(label_b), 6.8, "Inter-Bold", TERRA, "center")
    txt(c, c1 - r * 0.44, cy - 3, str(only_a), 7.6, "Inter-Bold", INK, "center")
    txt(c, (c1 + c2) / 2, cy - 3, str(both), 7.6, "Inter-Bold", INK, "center")
    txt(c, c2 + r * 0.44, cy - 3, str(only_b), 7.6, "Inter-Bold", INK, "center")
    txt(c, vx + vw - 10, y + 9, str(outside), 7.2, "Inter-Semi", SOFT, "right")


def venn3(c, x, y, w, h, labels=("A", "B", "C"), counts=("4", "5", "6", "2", "3", "1", "2", "5"), u_label="U"):
    # counts = (onlyA, onlyB, onlyC, AB_only, AC_only, BC_only, ABC, outside)
    vw = min(w - 24, 210)
    vx = x + (w - vw) / 2
    rect(c, vx, y + 3, vw, h - 6, fill=PAPER, stroke=INK, lw=0.8, r=3)
    txt(c, vx + 6, y + h - 12, str(u_label), 6.6, "Inter-Bold", INK)
    cx, cy = vx + vw * 0.50, y + h * 0.48
    r = min(h * 0.28, 22)
    cA = (cx - r * 0.58, cy + r * 0.34)
    cB = (cx + r * 0.58, cy + r * 0.34)
    cC = (cx, cy - r * 0.52)
    for (px, py), col in ((cA, GREEN), (cB, INDIGO), (cC, TERRA)):
        c.saveState(); c.setStrokeColor(col); c.setLineWidth(0.9)
        c.circle(px, py, r, stroke=1, fill=0); c.restoreState()
    txt(c, cA[0] - r, cA[1] + r * 0.7, labels[0], 6.6, "Inter-Bold", GREEN)
    txt(c, cB[0] + r * 0.7, cB[1] + r * 0.7, labels[1], 6.6, "Inter-Bold", INDIGO)
    txt(c, cC[0] + r + 4, cC[1] - r * 0.6, labels[2], 6.6, "Inter-Bold", TERRA)
    pts_lbl = [
        (cA[0] - r * 0.4, cA[1] + r * 0.2, counts[0]),
        (cB[0] + r * 0.4, cB[1] + r * 0.2, counts[1]),
        (cC[0], cC[1] - r * 0.45, counts[2]),
        (cx, cy + r * 0.45, counts[3]),
        (cx - r * 0.42, cy - r * 0.15, counts[4]),
        (cx + r * 0.42, cy - r * 0.15, counts[5]),
        (cx, cy + r * 0.02, counts[6]),
        (vx + vw - 10, y + 7, counts[7]),
    ]
    for px, py, s in pts_lbl:
        txt(c, px, py - 2, str(s), 6.4, "Inter-Bold", INK, "center")


def prob_scale(c, x, y, w, h, events=(("Impossible", 0.0), ("Unlikely", 0.25),
                                      ("Even chance", 0.5), ("Likely", 0.75), ("Certain", 1.0))):
    mid = y + h * 0.48
    x0, x1 = x + 28, x + w - 28
    line(c, x0, mid, x1, mid, INK, 1.05)
    for frac_s, pval in (("0 (0%)", 0.0), ("1/4 (0.25)", 0.25), ("1/2 (0.5)", 0.5),
                         ("3/4 (0.75)", 0.75), ("1 (100%)", 1.0)):
        px = x0 + pval * (x1 - x0)
        line(c, px, mid - 4, px, mid + 4, INK, 0.8)
        txt(c, px, mid - 13, frac_s, 6.4, "Inter", SOFT, "center")
    for lbl, pval in events:
        px = x0 + pval * (x1 - x0)
        dot(c, px, mid, 3.0, fill=TERRA, stroke=INK)
        txt(c, px, mid + 7, str(lbl), 6.7, "Inter-Bold", TERRA, "center")


def spinner(c, x, y, w, h, sectors=("A", "A", "B", "C", "A", "B")):
    cx, cy = x + w * 0.36, y + h * 0.50
    r = min(h * 0.42, 33)
    n = len(sectors)
    deg = 360.0 / max(1, n)
    pal = {"A": MIST, "B": SAND, "C": BLUSH, "Win": MIST, "Lose": PAPER,
           "Gold": SAND, "Silver": spec.SLATE_PALE, "1": MIST, "2": SAND, "3": BLUSH}
    for i, lbl in enumerate(sectors):
        a0 = 90.0 - i * deg
        fl = pal.get(str(lbl), PAPER if i % 2 else SAND)
        p = c.beginPath(); p.moveTo(cx, cy)
        for k in range(9):
            a = math.radians(a0 - deg * k / 8.0)
            p.lineTo(cx + r * math.cos(a), cy + r * math.sin(a))
        p.close()
        c.saveState(); c.setFillColor(fl); c.setStrokeColor(INK); c.setLineWidth(0.7)
        c.drawPath(p, stroke=1, fill=1); c.restoreState()
        am = math.radians(a0 - deg / 2.0)
        txt(c, cx + r * 0.62 * math.cos(am), cy + r * 0.62 * math.sin(am) - 2.5,
            str(lbl), 7.0, "Inter-Bold", INK, "center")
    arrow(c, cx - r * 0.3, cy - r * 0.2, cx + r * 0.4, cy + r * 0.26, TERRA, 1.3)
    dot(c, cx, cy, 2.4, fill=INK)
    txt(c, cx + r + 18, cy + 3, f"Equal sectors: {n}", 7.2, "Inter-Semi", INK)
    txt(c, cx + r + 18, cy - 9, "Random spin", 6.6, "Inter", SOFT)


def rel_freq_graph(c, x, y, w, h, trials=(10, 20, 40, 60, 80, 100),
                   freqs=(0.70, 0.60, 0.55, 0.48, 0.51, 0.50), target=0.50):
    ox, oy = x + 36, y + 14
    gw, gh = w - 54, h - 22
    line(c, ox, oy, ox, oy + gh, INK, 0.85)
    line(c, ox, oy, ox + gw, oy, INK, 0.85)
    for pv in (0.0, 0.5, 1.0):
        py = oy + pv * gh
        line(c, ox - 3, py, ox + gw, py, RULE, 0.35)
        txt(c, ox - 5, py - 2.5, f"{pv:.1f}", 6.2, "Inter", MUTE, "right")
    ty = oy + target * gh
    line(c, ox, ty, ox + gw, ty, SAGE, 0.95, dash=(4, 2))
    txt(c, ox + gw - 4, ty + 3.5, f"Target P = {target:.2f}", 6.4, "Inter-Semi", SAGE, "right")
    tmax = max(trials)
    pts = [(ox + t / tmax * gw, oy + f * gh) for t, f in zip(trials, freqs)]
    for i in range(len(pts) - 1):
        line(c, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], TERRA, 1.1)
    for (px, py), t in zip(pts, trials):
        dot(c, px, py, 2.2, fill=TERRA, stroke=INK)
        txt(c, px, oy - 10, str(t), 6.0, "Inter", MUTE, "center")


def tree_diagram(c, x, y, w, h, s1=(("R", "3/5"), ("B", "2/5")),
                 s2_top=(("R", "2/4"), ("B", "2/4")), s2_bot=(("R", "3/4"), ("B", "1/4")),
                 s2a=None, s2b=None):
    if s2a is not None:
        s2_top = s2a
    if s2b is not None:
        s2_bot = s2b
    x0, x1, x2 = x + 22, x + w * 0.42, x + w * 0.78
    cy = y + h * 0.50
    y_t, y_b = y + h * 0.74, y + h * 0.26
    ys2 = [y + h * 0.88, y + h * 0.62, y + h * 0.38, y + h * 0.12]
    dot(c, x0, cy, 2.3, fill=INK)
    for idx, ((lbl, pr), yy, sub) in enumerate([(s1[0], y_t, s2_top), (s1[1], y_b, s2_bot)]):
        line(c, x0, cy, x1 - 10, yy, INDIGO, 0.95)
        txt(c, (x0 + x1) / 2 - 6, (cy + yy) / 2 + (3 if idx == 0 else -8), str(pr), 6.4, "Inter-Bold", TERRA, "center")
        txt(c, x1 - 4, yy - 2.5, str(lbl), 7.2, "Inter-Bold", INK, "center")
        for j, (l2, p2) in enumerate(sub):
            y2 = ys2[idx * 2 + j]
            line(c, x1 + 4, yy, x2 - 10, y2, GREEN, 0.85)
            txt(c, (x1 + x2) / 2, (yy + y2) / 2 + (2 if j == 0 else -7), str(p2), 6.2, "Inter-Bold", OCHRE, "center")
            txt(c, x2 - 2, y2 - 2.5, f"{lbl}{l2}", 6.8, "Inter-Bold", INK)


def eassess_panel(c, x, y, w, h, title="ON-SCREEN SIMULATOR  \u00b7  MEDIA PANEL",
                  left_fn=None, left_kw=None, notes=("Parameter k = 3", "Output = 14", "Drag slider to test n")):
    rect(c, x + 4, y + 2, w - 8, h - 4, fill=PAPER, stroke=INDIGO, lw=0.9, r=4)
    rect(c, x + 4, y + h - 16, w - 8, 14, fill=INDIGO, stroke=None, r=3)
    txt(c, x + 12, y + h - 11.5, title, 6.2, "Inter-Bold", PAPER)
    if left_fn is not None:
        left_fn(c, x + 10, y + 4, w * 0.56, h - 22, **(left_kw or {}))
    rx = x + w * 0.60
    rect(c, rx, y + 7, w * 0.37, h - 26, fill=spec.SLATE_PALE, stroke=RULE, lw=0.5, r=3)
    ny = y + h - 28
    for nt in notes:
        txt(c, rx + 7, ny, f"\u25b8  {nt}", 6.5, "Inter-Semi", INK)
        ny -= 12


# =====================================================================
# 5. PARAMETERISED DUAL-PANEL CHAPTER OPENERS (ALL 5 BOOKS)
# =====================================================================
def make_dual_opener(left_title, left_fn, left_kw, right_title, right_fn, right_kw):
    def _draw(c, x, y, w, h):
        hw = w * 0.485
        rect(c, x, y, hw, h, fill=PAPER, stroke=RULE, lw=0.6, r=4)
        txt(c, x + 8, y + h - 12, left_title.upper(), 6.3, "Inter-Bold", GREEN)
        left_fn(c, x + 6, y + 4, hw - 12, h - 20, **(left_kw or {}))

        rx = x + w - hw
        rect(c, rx, y, hw, h, fill=PAPER, stroke=RULE, lw=0.6, r=4)
        txt(c, rx + 8, y + h - 12, right_title.upper(), 6.3, "Inter-Bold", TERRA)
        right_fn(c, rx + 6, y + 4, hw - 12, h - 20, **(right_kw or {}))
    return _draw


opener_ch01 = make_dual_opener("Positional Powers-of-Ten Chart", place_value_chart, dict(digits=(3, 0, 4, 8)),
                               "Rounding & Estimation Scale", number_line, dict(vmin=3000, vmax=3100, step=20, marks=[(3048, "3 048")]))
opener_ch02 = make_dual_opener("Directed Elevation & Depth", number_line, dict(vmin=-150, vmax=150, step=50, marks=[(-120, "ROV"), (90, "Peak")]),
                               "Zero-Pair Integer Model", integer_chips, dict(pos=5, neg=3))
opener_ch03 = make_dual_opener("Geometric Squares & Cubes", power_visual, dict(n=3),
                               "Exponential Doubling Growth", growth_curve, dict(p0=1, rate=1.0, years=5, label="2\u207f Growth"))
opener_ch04 = make_dual_opener("Unique Prime Factor Tree", factor_tree, dict(root=60, pair1=(6, 10), leaves=((2, 3), (2, 5))),
                               "HCF & LCM Prime Venn Diagram", venn2, dict(label_a="Factors 24", label_b="Factors 36", only_a="2", both="2,2,3", only_b="3", outside="1"))
opener_ch05 = make_dual_opener("Equivalent Fraction Strips", fraction_strip, dict(rows=((3, 4, "3/4"), (6, 8, "6/8"), (9, 12, "9/12"))),
                               "Area Model of Fraction Product", fraction_grid, dict(a=(2, 3), b=(3, 4)))
opener_ch06 = make_dual_opener("Proportional Ratio Sharing", bar_model, dict(parts=(("Solar 3", 3), ("Wind 2", 2)), total_lbl="450 kWh"),
                               "Percentage Multiplier Comparison", bar_chart, dict(cats=("Orig", "+20%", "-15%"), vals=(100, 120, 85), y_max=140, y_step=35))
opener_ch07 = make_dual_opener("Growing Geometric Tile Sequence", tile_pattern, dict(base=1, add=3, stages=3),
                               "Algebraic Function Machine", func_machine, dict(op1="\u00d7 3", op2="\u2212 2", inp="n", out="3n \u2212 2"))
opener_ch08 = make_dual_opener("Distributive Area Model", area_brackets, dict(top_terms=("x", "+ 5"), side_terms=("4",), cells=(("4x", "20"),)),
                               "Two-Pan Equation Balance", balance_scale, dict(left_lbl="3x + 4", right_lbl="19"))
opener_ch09 = make_dual_opener("Parallel Transversal Angles", angle_figure, dict(mode="parallel", labels=("115\u00b0", "65\u00b0")),
                               "Perpendicular Bisector Construction", compass_construction, dict(kind="bisector"))
opener_ch10 = make_dual_opener("4-Quadrant Mirror Reflection", coord_grid, dict(polygon_pts=[(-4, 1), (-1, 1), (-2, 3)], poly2_pts=[(4, 1), (1, 1), (2, 3)], mirror_axis="y"),
                               "3D Rectangular Rainwater Prism", mensuration_shape, dict(kind="cuboid", dims=("5 m", "3 m", "2 m")))
opener_ch11 = make_dual_opener("Club Membership Venn Set", venn2, dict(label_a="French (F)", label_b="Coding (C)", only_a="11", both="7", only_b="9", outside="5"),
                               "Morning Transport Bar Survey", bar_chart, dict(cats=("Walk", "Bus", "Bike", "Car"), vals=(14, 11, 8, 5), y_max=15, y_step=5))
opener_ch12 = make_dual_opener("Fair 6-Sector Game Spinner", spinner, dict(sectors=("Win", "Lose", "Win", "Lose", "Win", "Lose")),
                               "Long-Run Relative Frequency", rel_freq_graph, dict(target=0.50))


def sample_space_grid(c, x, y, w, h, row_vals=("1", "2", "3", "4"), col_vals=("1", "2", "3", "4"),
                      target_sums=(5, 6), row_lbl="Die A", col_lbl="Die B"):
    """2D sample-space outcome lattice with shaded target outcomes."""
    nr, nc = len(row_vals), len(col_vals)
    gx, gy = x + 36, y + 18
    gw, gh = max(60, w - 48), max(32, h - 26)
    cw, ch_cell = gw / nc, gh / nr
    txt(c, gx + gw / 2, y + 4, col_lbl, 6.8, "Inter-Bold", NAVY, "center")
    txt(c, x + 2, gy + gh / 2, row_lbl, 6.6, "Inter-Bold", TERRA, "left")
    for j, cv in enumerate(col_vals):
        txt(c, gx + (j + 0.5) * cw, gy - 8, str(cv), 6.5, "Inter-Semi", INK_MUTE, "center")
    for i, rv in enumerate(row_vals):
        ry = gy + (nr - 1 - i) * ch_cell
        txt(c, gx - 6, ry + ch_cell * 0.32, str(rv), 6.5, "Inter-Semi", INK_MUTE, "right")
        for j, cv in enumerate(col_vals):
            cx = gx + j * cw
            try:
                hit = (int(rv) + int(cv)) in target_sums
            except ValueError:
                hit = (i == j)
            fill_c = GOLD_PALE if hit else PAPER
            stroke_c = TERRA if hit else RULE
            rect(c, cx + 1, ry + 1, cw - 2, ch_cell - 2, fill=fill_c, stroke=stroke_c, lw=0.65, r=1.5)
            lbl = f"({rv},{cv})"
            txt(c, cx + cw / 2, ry + ch_cell * 0.30, lbl, 5.8, "Inter-Bold" if hit else "Inter", INK, "center")


def flowchart_diagram(c, x, y, w, h, start_lbl="Input x", step1="Multiply by 3",
                      decision="Result > 20?", yes_lbl="Subtract 5", no_lbl="Add 4", end_lbl="Output y"):
    """Algorithmic flowchart with start/process/decision diamond/branching arrows."""
    cy = y + h * 0.54
    xs = [x + w * p for p in (0.09, 0.30, 0.54, 0.78, 0.93)]
    bw, bh = w * 0.16, min(22, h * 0.36)
    # Start oval/rounded pill
    rect(c, xs[0] - bw * 0.48, cy - bh / 2, bw * 0.96, bh, fill=GREEN_TINT, stroke=GREEN, lw=0.85, r=8)
    txt(c, xs[0], cy - 2.5, start_lbl, 6.2, "Inter-Bold", GREEN, "center")
    # Process box
    rect(c, xs[1] - bw * 0.55, cy - bh / 2, bw * 1.10, bh, fill=PAPER, stroke=NAVY, lw=0.85, r=2)
    txt(c, xs[1], cy - 2.5, step1, 6.0, "Inter-Semi", INK, "center")
    # Decision diamond
    dw, dh = bw * 0.68, bh * 0.78
    poly(c, [(xs[2] - dw, cy), (xs[2], cy + dh), (xs[2] + dw, cy), (xs[2], cy - dh)],
         fill=GOLD_PALE, stroke=TERRA, lw=0.85)
    txt(c, xs[2], cy - 2.2, decision, 5.7, "Inter-Bold", TERRA, "center")
    # Yes / No branches
    y_hi, y_lo = cy + h * 0.24, cy - h * 0.26
    rect(c, xs[3] - bw * 0.52, y_hi - bh * 0.42, bw * 1.04, bh * 0.84, fill=PAPER, stroke=GREEN, lw=0.75, r=2)
    txt(c, xs[3], y_hi - 2.2, yes_lbl, 5.8, "Inter-Semi", GREEN, "center")
    rect(c, xs[3] - bw * 0.52, y_lo - bh * 0.42, bw * 1.04, bh * 0.84, fill=PAPER, stroke=PLUM, lw=0.75, r=2)
    txt(c, xs[3], y_lo - 2.2, no_lbl, 5.8, "Inter-Semi", PLUM, "center")
    # Output pill
    rect(c, xs[4] - bw * 0.42, cy - bh / 2, bw * 0.84, bh, fill=NAVY_TINT, stroke=NAVY, lw=0.85, r=8)
    txt(c, xs[4], cy - 2.5, end_lbl, 6.0, "Inter-Bold", NAVY, "center")
    # Connectors
    arrow(c, xs[0] + bw * 0.48, cy, xs[1] - bw * 0.55, cy, INK, 0.8, 3.4)
    arrow(c, xs[1] + bw * 0.55, cy, xs[2] - dw, cy, INK, 0.8, 3.4)
    arrow(c, xs[2], cy + dh, xs[3] - bw * 0.52, y_hi, GREEN, 0.75, 3.2)
    txt(c, (xs[2] + xs[3]) * 0.48, y_hi + 3, "Yes", 5.6, "Inter-Bold", GREEN, "center")
    arrow(c, xs[2], cy - dh, xs[3] - bw * 0.52, y_lo, PLUM, 0.75, 3.2)
    txt(c, (xs[2] + xs[3]) * 0.48, y_lo - 7, "No", 5.6, "Inter-Bold", PLUM, "center")
    arrow(c, xs[3] + bw * 0.52, y_hi, xs[4] - bw * 0.42, cy + 4, INK, 0.75, 3.2)
    arrow(c, xs[3] + bw * 0.52, y_lo, xs[4] - bw * 0.42, cy - 4, INK, 0.75, 3.2)


def pictograph_chart(c, x, y, w, h, rows=(("Solar", 4.5), ("Wind", 3.0), ("Hydro", 2.5), ("Biomass", 1.5)),
                     key_lbl="Key: 1 full icon = 10 GWh"):
    """Clean vector pictogram with whole and half circular tokens."""
    n = len(rows)
    top_y = y + h - 12
    row_h = (h - 22) / max(1, n)
    lx = x + 58
    line(c, lx, y + 14, lx, top_y + 4, INK, 0.8)
    for idx, (cat, count) in enumerate(rows):
        cy = top_y - (idx + 0.5) * row_h
        txt(c, lx - 6, cy - 2.5, cat, 6.8, "Inter-Semi", INK, "right")
        whole = int(count)
        frac = count - whole
        r = min(5.2, row_h * 0.34)
        for k in range(whole):
            cx = lx + 12 + k * (2.5 * r)
            dot(c, cx, cy, r=r, fill=TERRA, stroke=GREEN)
        if frac >= 0.25:
            cx = lx + 12 + whole * (2.5 * r)
            c.saveState()
            c.setFillColor(GOLD_PALE)
            c.setStrokeColor(GREEN)
            c.setLineWidth(0.75)
            c.wedge(cx - r, cy - r, cx + r, cy + r, 90, 180, stroke=1, fill=1)
            c.restoreState()
    txt(c, lx, y + 3, key_lbl, 6.2, "Inter-Bold", NAVY, "left")


def select_topic_opener(title, branch, ch=1):
    """Return a bespoke topic-matched dual-panel chapter opener illustration."""
    t = title.lower()
    if "venn" in t or ("set" in t and "offset" not in t):
        return make_dual_opener(
            "Three-Set Logical Partition", venn3,
            dict(labels=("A", "B", "C"), counts=("6", "5", "7", "3", "2", "4", "3", "4")),
            "Interval & Error-Bound Continuum", bounds_interval,
            dict(center="12.5", lo="12.45", hi="12.55", unit="u"),
        )
    if "probabil" in t or "chance" in t or "combinat" in t or "bayes" in t:
        return make_dual_opener(
            "Two-Stage Conditional Tree", tree_diagram,
            dict(s1=(("A", "3/5"), ("A'", "2/5")), s2a=(("B", "3/4"), ("B'", "1/4")), s2b=(("B", "1/3"), ("B'", "2/3"))),
            "Sample-Space Lattice", sample_space_grid,
            dict(row_vals=("1", "2", "3", "4"), col_vals=("1", "2", "3", "4"), target_sums=(5, 6)),
        )
    if "statistic" in t or "univariate" in t or "bivariate" in t or "histogram" in t or "data" in t or "cumulative" in t:
        return make_dual_opener(
            "Cumulative Frequency & Quartiles", cum_freq_curve,
            dict(xs=(0, 10, 20, 30, 40, 50), ys=(0, 7, 24, 47, 56, 60), xlab="Score"),
            "Bivariate Regression Trend", scatter_plot,
            dict(pts=((1, 2.2), (2, 3.5), (3, 4.4), (4, 5.9), (5, 7.1), (6, 8.3))),
        )
    if "circle theorem" in t:
        return make_dual_opener(
            "Central vs Inscribed Angle Theorem", circle_theorem,
            dict(mode="central", labels=("124\u00b0", "62\u00b0")),
            "Cyclic Quadrilateral Geometry", circle_theorem,
            dict(mode="cyclic", labels=("108\u00b0", "72\u00b0")),
        )
    if "trigonomet" in t or "sine" in t or "pythag" in t or "bearing" in t:
        return make_dual_opener(
            "Right-Angled & 3D Elevation", right_triangle_trig,
            dict(a="7.5 m", b="10.0 m", hyp="12.5 m", angle_lbl="\u03b8", mode="trig"),
            "General Sine & Cosine Triangle", non_right_trig,
            dict(mode="triangle", sides=("9 cm", "12 cm", "c"), angles=("52\u00b0", "B", "C")),
        )
    if "vector" in t or "matri" in t or "transform" in t:
        return make_dual_opener(
            "Planar Geometric Transformation", coord_grid,
            dict(polygon_pts=[(-4, 1), (-1, 1), (-2, 3)], poly2_pts=[(1, -1), (4, -1), (2, -3)], mirror_axis="y"),
            "Directed Vector Resultant", linear_graph,
            dict(xlim=(0, 6), ylim=(0, 5), lines=[((2/3), 0, "u + v", TERRA)], points=[(3, 2, "P"), (6, 4, "Q")]),
        )
    if "cone" in t or "sphere" in t or "cylinder" in t or "mensuration" in t or "surface area" in t or "perimeter" in t:
        return make_dual_opener(
            "3D Tapered & Curved Solids", mensuration_shape,
            dict(kind="cone", dims=("r = 6 cm", "h = 8 cm", "l = 10 cm")),
            "Composite Cross-Section Prism", mensuration_shape,
            dict(kind="cylinder", dims=("r = 5 cm", "h = 12 cm")),
        )
    if "coordinate" in t or "simultaneous" in t or "inequalit" in t or "linear programming" in t:
        return make_dual_opener(
            "Intersecting Linear System", linear_graph,
            dict(xlim=(-1, 6), ylim=(-1, 6), lines=[(-1, 5, "x + y = 5", GREEN), (1, -1, "y = x - 1", TERRA)], points=[(3, 2, "(3, 2)")]),
            "Feasible Half-Plane Region", linear_graph,
            dict(xlim=(0, 6), ylim=(0, 6), lines=[(-1, 5, "x + y <= 5", NAVY)], shade_region=[(0, 0), (5, 0), (0, 5)]),
        )
    if "sequence" in t or "series" in t or "sigma" in t or "pattern" in t:
        return make_dual_opener(
            "Structured Pattern Progression", tile_pattern,
            dict(base=2, add=3, stages=3, title="Term"),
            "Geometric Convergence & Growth", growth_curve,
            dict(p0=100, rate=0.35, years=6, label="u_n = u_1 r^(n-1)"),
        )
    if "exponent" in t or "logarithm" in t or "financial" in t or "rate" in t or "proportion" in t or "variation" in t:
        return make_dual_opener(
            "Exponential Growth Trajectory", growth_curve,
            dict(p0=500, rate=0.22, years=7, label="f(x) = k a^x"),
            "Proportional Allocation Model", bar_model,
            dict(parts=(("Part A", 5), ("Part B", 3)), total_lbl="Proportional Split"),
        )
    if "quadratic" in t or "parabola" in t or "polynomial" in t or "function" in t or "calculus" in t or "derivative" in t:
        return make_dual_opener(
            "Parabola Turning Point & Roots", curve_graph,
            dict(kind="parabola", coeffs=(1, -2, -3), xlim=(-3, 5), ylim=(-5, 6)),
            "Composite Mapping Architecture", func_machine,
            dict(op1="g(x)", op2="f(u)", inp="x", out="f(g(x))"),
        )
    if "network" in t or "algorithm" in t or "project" in t or "eassessment" in t:
        return make_dual_opener(
            "Weighted Network Optimization", network_graph, dict(),
            "Algorithmic Decision Structure", flowchart_diagram, dict(),
        )
    if "angle" in t or "polygon" in t or "congruen" in t or "similar" in t or "deductive" in t:
        return make_dual_opener(
            "Parallel & Polygon Angle Reasoning", angle_figure,
            dict(mode="parallel", labels=("118\u00b0", "62\u00b0")),
            "Euclidean Locus Construction", compass_construction,
            dict(kind="bisector"),
        )
    if "fraction" in t or "decimal" in t or "percent" in t or "ratio" in t:
        return make_dual_opener(
            "Rational Equivalence Model", fraction_strip,
            dict(rows=((3, 4, "3/4"), (6, 8, "6/8"), (9, 12, "9/12"))),
            "Proportional Bar Structure", bar_model,
            dict(parts=(("3", 3), ("2", 2)), total_lbl="100%"),
        )
    if "surd" in t or "index" in t or "indices" in t or "bound" in t or "integer" in t or "prime" in t:
        return make_dual_opener(
            "Measurement Accuracy Interval", bounds_interval,
            dict(center="25.0", lo="24.95", hi="25.05", unit="cm"),
            "Prime & Radical Structure", factor_tree,
            dict(root=72, pair1=(8, 9), leaves=((2, 4), (3, 3))),
        )
    if "place value" in t or "number base" in t or "whole number" in t:
        return opener_ch01
    return make_dual_opener(
        "Number Line & Order Structure", number_line,
        dict(vmin=-5, vmax=5, step=1, marks=[(-3, "A"), (2, "B")]),
        "Coordinate & Functional Mapping", linear_graph,
        dict(lines=((1.0, 1.0, "y = x + 1"), (-0.5, 2.0, "y = 2 \u2212 0.5x"))),
    )


# =====================================================================
# UNIVERSAL COMPATIBILITY ADAPTERS ACROSS ALL VOLUMES (MYP 1-5)
# =====================================================================
_orig_venn3 = venn3
def venn3(c, x, y, w, h, labels=("A", "B", "C"), counts=("4", "5", "6", "2", "3", "1", "2", "5"),
          u_label="U", regions=None, u_total=None):
    if regions is not None:
        counts = tuple(str(regions.get(k, "")) for k in ("A", "B", "C", "AB", "BC", "AC", "ABC", "out"))
    if u_total is not None and u_label == "U":
        u_label = f"U (n = {u_total})"
    return _orig_venn3(c, x, y, w, h, labels=labels, counts=counts, u_label=u_label)


_orig_ssg = sample_space_grid
def sample_space_grid(c, x, y, w, h, row_vals=("1", "2", "3", "4"), col_vals=("1", "2", "3", "4"),
                      target_sums=(5, 6), row_lbl="Die A", col_lbl="Die B",
                      rows=None, cols=None, highlight_fn=None, title=None):
    if rows is not None:
        row_vals = tuple(str(v) for v in rows)
    if cols is not None:
        col_vals = tuple(str(v) for v in cols)
    if highlight_fn is not None:
        ts = set()
        for rv in row_vals:
            for cv in col_vals:
                try:
                    ri, ci = int(rv), int(cv)
                    if highlight_fn(ri, ci):
                        ts.add(ri + ci)
                except Exception:
                    pass
        if ts:
            target_sums = tuple(sorted(ts))
    if title is not None:
        col_lbl = title
    return _orig_ssg(c, x, y, w, h, row_vals=row_vals, col_vals=col_vals,
                     target_sums=target_sums, row_lbl=row_lbl, col_lbl=col_lbl)


def chapter_opener_split(c, x, y, w, h, left_fn, right_fn, left_title="Visual Model A", right_title="Visual Model B"):
    return make_dual_opener(left_title, left_fn, {}, right_title, right_fn, {})(c, x, y, w, h)


def inequality_ray(c, x, y, w, h, val=0, op=">=", vmin=-5, vmax=5, label=""):
    rdir = "gt" if ">" in op else "lt"
    closed = "=" in op
    step = max(1, int(round((vmax - vmin) / 8)))
    return number_line(c, x, y, w, h, vmin=vmin, vmax=vmax, step=step, marks=(), ray=(val, rdir, closed, label))


def coord_plane(c, x, y, w, h, xlim=(-5, 5), ylim=(-5, 5), lines=(), pts=None, points=None, shade_region=None):
    norm_lines = tuple((ls[0], ls[1], ls[2] if len(ls) > 2 else "") for ls in lines) if lines else ()
    return linear_graph(c, x, y, w, h, xlim=xlim, ylim=ylim, lines=norm_lines,
                        points=(pts if pts is not None else points), shade_region=shade_region)


def circle_theorem_fig(c, x, y, w, h, mode="tangent", labels=("90\u00b0", "PA = PB")):
    m = mode if mode in ("central", "semicircle", "tangent", "cyclic") else "tangent"
    return circle_theorem(c, x, y, w, h, mode=m, labels=labels)


def non_right_triangle(c, x, y, w, h, a_lbl="a", b_lbl="b", c_lbl="c", A_lbl="A", B_lbl="B", C_lbl="C"):
    return non_right_trig(c, x, y, w, h, mode="triangle", sides=(a_lbl, b_lbl, c_lbl), angles=(C_lbl or A_lbl, B_lbl, A_lbl))


_orig_scatter = scatter_plot
def scatter_plot(c, x, y, w, h, pts=((1, 2.1), (2, 3.4), (3, 4.2), (4, 5.8), (5, 6.9), (6, 8.1)),
                 fit=(1.0, 1.2), xlab="x", ylab="y", line_ab=None, r_lbl=None):
    if line_ab is not None:
        fit = line_ab
    return _orig_scatter(c, x, y, w, h, pts=pts, fit=fit, xlab=xlab, ylab=ylab)





# =====================================================================
# MYP 4 — UNIT CIRCLE, TRIGONOMETRIC CURVES & PERIODIC MOTION
# =====================================================================
def _axes(c, ox, oy, gw, gh, xlab="", ylab=""):
    arrow(c, ox - 6, oy, ox + gw + 8, oy, INK, 0.75)
    arrow(c, ox, oy - 6, ox, oy + gh + 8, INK, 0.75)
    if xlab:
        txt(c, ox + gw + 6, oy - 9, xlab, 6.4, "Inter-Semi", INK_MUTE)
    if ylab:
        txt(c, ox - 4, oy + gh + 10, ylab, 6.4, "Inter-Semi", INK_MUTE, "right")


def unit_circle(c, x, y, w, h, angle=52, show_sin=True, show_cos=True,
                extra_angle=None, labels=True):
    """Unit circle with a radius at `angle` degrees marked with its sine and cosine legs."""
    # NOTE: reportlab's y-axis points UP, so a positive angle must be drawn with +sin.
    r = max(18.0, min(h / 2.0 - 17.0, w * 0.22))
    ox = x + w / 2.0
    cy = y + h / 2.0 - 2.0
    dot(c, ox, cy, r, fill=PAPER, stroke=RULE, lw=0.8)
    line(c, ox - r - 10, cy, ox + r + 10, cy, INK, 0.6)
    line(c, ox, cy - r - 10, ox, cy + r + 10, INK, 0.6)
    for quad in (0, 90, 180, 270):
        rad0 = math.radians(quad)
        dot(c, ox + r * math.cos(rad0), cy + r * math.sin(rad0), 1.6, fill=INK)
    if labels:
        txt(c, ox + r + 3, cy + 4, "1", 6.2, "Inter-Semi", INK_MUTE)
        txt(c, ox - r - 9, cy + 4, "-1", 6.2, "Inter-Semi", INK_MUTE)
        txt(c, ox - 9, cy + r + 4, "-1", 6.2, "Inter-Semi", INK_MUTE)
        txt(c, ox + 16, cy + r - 3, "1", 6.2, "Inter-Semi", INK_MUTE)
        txt(c, ox + r + 24, cy - 7, "x", 6.4, "Inter-Semi", INK_MUTE)
        txt(c, ox + 4, cy + r + 13, "y", 6.4, "Inter-Semi", INK_MUTE)
    rad = math.radians(angle)
    px, py = ox + r * math.cos(rad), cy + r * math.sin(rad)
    if show_cos:
        line(c, ox, cy, px, cy, OCHRE, 1.5)
        # keep the leg label on the side away from the radius, or it collides below the axis
        cos_y = cy + 9.5 if py < cy else cy - 9.0
        txt(c, (ox + px) / 2.0, cos_y, "cos \u03b8", 6.6, "Inter-Bold", OCHRE, "center")
    if show_sin:
        line(c, px, cy, px, py, TERRA, 1.5)
        if px >= ox:
            txt(c, px + 5, (cy + py) / 2.0 - 2, "sin \u03b8", 6.6, "Inter-Bold", TERRA)
        else:
            txt(c, px - 5, (cy + py) / 2.0 - 2, "sin \u03b8", 6.6, "Inter-Bold", TERRA, "right")
    line(c, ox, cy, px, py, GREEN, 1.25)
    dot(c, px, py, 2.4, fill=GREEN)
    pts = [(ox + r * 0.30 * math.cos(math.radians(a)),
            cy + r * 0.30 * math.sin(math.radians(a)))
           for a in range(0, int(angle) + 1, 2)] or []
    for i in range(len(pts) - 1):
        line(c, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], INDIGO, 0.8)
    txt(c, ox + r * 0.34, cy + r * 0.13, f"\u03b8 = {angle}\u00b0", 6.6, "Inter-Bold", INDIGO)
    if extra_angle is not None:
        rad2 = math.radians(extra_angle)
        qx, qy = ox + r * math.cos(rad2), cy + r * math.sin(rad2)
        line(c, ox, cy, qx, qy, GOLD_DEEP, 1.0)
        dot(c, qx, qy, 2.0, fill=GOLD_DEEP)
        txt(c, qx + 4, qy + 4, f"{extra_angle}\u00b0", 6.2, "Inter-Semi", GOLD_DEEP)
    txt(c, ox, cy - r - 12, "THE UNIT CIRCLE", 6.2, "Inter-Semi", INK_MUTE, "center")


def trig_curve(c, x, y, w, h, fn="sin", amp=1.0, period=360.0, phase=0.0, vshift=0.0,
               degrees=True, xmax=360.0, label=None, show_axes=True, colour=None):
    """Plot y = a trig(bx + c) + d on clean axes (degrees or radians)."""
    # NOTE: reportlab y grows UP, so the vertical scale is +, never -.
    span = max(abs(amp) + abs(vshift), 0.6) * 1.28
    gh = min(h - 24.0, (h - 24.0) / (2.0 * span) * (2.0 * span))
    top_pad = 13.0 if label else 8.0
    gh = min(h - top_pad - 15.0, gh)
    ox, oy = x + 30.0, y + 15.0 + gh / 2.0
    gw = w - 62.0
    def mp(vx, vy):
        return (ox + (vx / xmax) * gw, oy + (vy / span) * (gh / 2.0))
    rect(c, ox, oy - gh / 2.0, gw, gh, fill=PAPER, stroke=RULE_SOFT, lw=0.4)
    if show_axes:
        line(c, ox - 4, oy, ox + gw + 6, oy, INK, 0.7)
        arrow(c, ox, oy - gh / 2.0 - 2, ox, oy + gh / 2.0 + 9, INK, 0.7, both=True)
    step = 90 if degrees else (math.pi / 2)
    ticks = int(round(xmax / step))
    for i in range(ticks + 1):
        vx = i * step
        px, _ = mp(vx, 0)
        line(c, px, oy - 2.2, px, oy + 2.2, INK, 0.6)
        lab = (f"{vx:g}\u00b0" if degrees else
               ("\u03c0" if abs(vx - math.pi) < 1e-9 else
                (f"{vx / math.pi:.4g}\u03c0" if vx else "0")))
        if i == 0:
            txt(c, px + 3.0, oy - 10.0, lab, 5.6, "Inter-Semi", INK_MUTE)
        else:
            txt(c, px, oy - 10.0, lab, 5.6, "Inter-Semi", INK_MUTE, "center")
        if i:
            line(c, px, oy - gh / 2.0, px, oy + gh / 2.0, RULE_SOFT, 0.3)
    # midline
    if abs(vshift) > 1e-9:
        my = mp(0, vshift)[1]
        c.saveState(); c.setStrokeColor(GOLD_DEEP); c.setLineWidth(0.5)
        c.setDash(1.6, 1.8)
        c.line(ox, my, ox + gw, my)
        c.restoreState()
        txt(c, ox + gw - 2, my + 4, f"y = {vshift:g}", 5.6, "Inter-Semi", GOLD_DEEP, "right")
    col = colour or INDIGO
    pts = []
    n = 260
    for i in range(n + 1):
        vx = xmax * i / n
        arg = math.radians(vx) if degrees else vx
        arg = arg * (360.0 / period if degrees else (2 * math.pi / period)) + \
              (math.radians(phase) if degrees else phase)
        f = math.sin(arg) if fn == "sin" else (math.cos(arg) if fn == "cos" else math.tan(arg))
        vy = amp * f + vshift
        if abs(vy) > span * 1.25:
            pts.append(None)
            continue
        pts.append(mp(vx, vy))
    prev = None
    for pnt in pts:
        if pnt is None:
            prev = None
            continue
        if prev is not None:
            line(c, prev[0], prev[1], pnt[0], pnt[1], col, 1.25)
        prev = pnt
    if label:
        txt(c, ox + 4, oy + gh / 2.0 + 5.5, label, 6.8, "Inter-Bold", col)


def periodic_motion(c, x, y, w, h, kind="wave", amp=3.0, period=12.0, vshift=6.0):
    """A cosine-shaped periodic model with the amplitude, period and midline marked."""
    # NOTE: reportlab y grows UP. The horizontal axis sits at the model's MEAN value and
    # is labelled with that mean, so the wave never appears to swing down to zero height.
    xmax = period * 1.5
    span = max(abs(amp) * 1.18, 1e-6)
    gw = w - 58.0
    gh = h - 38.0
    ox = x + 30.0
    oy = y + 16.0 + gh / 2.0
    def mp(vx, vy):
        return (ox + vx / xmax * gw, oy + (vy - vshift) / span * (gh / 2.0))
    line(c, ox - 4, oy, ox + gw + 8, oy, INK, 0.7)
    arrow(c, ox, oy - gh / 2.0 - 1, ox, oy + gh / 2.0 + 6, INK, 0.7)
    for vx in (period, xmax):
        px = ox + vx / xmax * gw
        line(c, px, oy - 2.2, px, oy + 2.2, INK, 0.6)
        txt(c, px, oy - 9.5, f"{vx:g}", 5.6, "Inter-Semi", INK_MUTE, "center")
    txt(c, ox + gw + 10, oy + 3.5, "t", 6.2, "Inter-Semi", INK_MUTE)
    pts = []
    for i in range(181):
        vx = xmax * i / 180.0
        vy = vshift + amp * math.cos(2 * math.pi * vx / period)
        pts.append(mp(vx, vy))
    for i in range(len(pts) - 1):
        line(c, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], INDIGO, 1.15)
    y_mid = mp(0, vshift)[1]
    c.saveState(); c.setStrokeColor(GOLD_DEEP); c.setLineWidth(0.45); c.setDash(1.4, 1.6)
    c.line(ox, y_mid, ox + gw, y_mid)
    c.restoreState()
    txt(c, ox + gw, y_mid + 7.5, f"midline = {vshift:g}", 5.8, "Inter-Semi", GOLD_DEEP, "right")
    # amplitude arrow from the midline up to a crest (a full period along)
    cxm = ox + (period / xmax) * gw
    cyc = mp(period, vshift)[1]
    crest = mp(period, vshift + amp)[1]
    line(c, cxm, cyc, cxm, crest, TERRA, 0.9)
    for yy in (cyc, crest):
        line(c, cxm - 2.6, yy, cxm + 2.6, yy, TERRA, 0.9)
    txt(c, cxm - 4.5, (cyc + crest) / 2.0 - 2, f"amplitude {amp:g}", 5.9, "Inter-Bold", TERRA, "right")
    ty = oy - gh / 2.0 - 7.0
    q0, q1 = mp(0, vshift), mp(period, vshift)
    line(c, q0[0], ty, q1[0], ty, GREEN, 0.9)
    for qx in (q0[0], q1[0]):
        line(c, qx, ty - 3, qx, ty + 3, GREEN, 0.9)
    txt(c, (q0[0] + q1[0]) / 2.0, ty - 8.0, f"period = {period:g}", 6.0, "Inter-Bold", GREEN, "center")


# ---------------------------------------------------------------------------
# Tolerate a redundant `h=` keyword so figure calls never crash on layout
# ---------------------------------------------------------------------------
def _h_tolerant(fn):
    import functools
    @functools.wraps(fn)
    def inner(c, x, y, w, h, *a, **kw):
        kw.pop("h", None)
        return fn(c, x, y, w, h, *a, **kw)
    return inner

for _nm in ("angle_figure', 'coord_grid', 'linear_graph', 'curve_graph', 'network_graph', 'mensuration_shape', 'right_triangle_trig', 'circle_theorem', 'non_right_trig', 'bar_chart', 'dot_plot', 'pie_chart', 'box_plot', 'histogram_fd', 'cum_freq_curve', 'scatter_plot', 'venn2', 'venn3', 'spinner', 'rel_freq_graph', 'tree_diagram', 'sample_space_grid', 'flowchart_diagram', 'pictograph_chart', 'number_line', 'factor_tree', 'fraction_strip', 'bar_model', 'bounds_interval', 'growth_curve', 'func_machine', 'area_brackets', 'balance_scale', 'unit_circle', 'trig_curve', 'periodic_motion', 'circle_theorem_fig"):
    if _nm in globals():
        globals()[_nm] = _h_tolerant(globals()[_nm])
