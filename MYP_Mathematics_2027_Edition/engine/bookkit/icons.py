"""Vector icons for the four MYP branches and pedagogical callout panels."""
import math


def draw_icon(c, kind, cx, cy, r, colour):
    c.saveState()
    c.setStrokeColor(colour)
    c.setFillColor(colour)
    c.setLineWidth(max(0.75, r * 0.22))
    if kind == "branch_number":
        s = r * 0.85
        c.rect(cx - s, cy - s, 2 * s, 2 * s, stroke=1, fill=0)
        c.line(cx, cy - s, cx, cy + s)
        c.line(cx - s, cy, cx + s, cy)
        q = s * 0.5
        d = s * 0.22
        # + in top-left, - in top-right, x in bottom-left, = in bottom-right
        c.line(cx - q - d, cy + q, cx - q + d, cy + q)
        c.line(cx - q, cy + q - d, cx - q, cy + q + d)
        c.line(cx + q - d, cy + q, cx + q + d, cy + q)
        c.line(cx - q - d * 0.8, cy - q - d * 0.8, cx - q + d * 0.8, cy - q + d * 0.8)
        c.line(cx - q - d * 0.8, cy - q + d * 0.8, cx - q + d * 0.8, cy - q - d * 0.8)
        c.line(cx + q - d, cy - q + d * 0.45, cx + q + d, cy - q + d * 0.45)
        c.line(cx + q - d, cy - q - d * 0.45, cx + q + d, cy - q - d * 0.45)
    elif kind == "branch_algebra":
        c.line(cx - r, cy - r * 0.85, cx + r, cy - r * 0.85)
        c.line(cx - r * 0.8, cy - r, cx - r * 0.8, cy + r)
        c.line(cx - r * 0.75, cy - r * 0.65, cx + r * 0.85, cy + r * 0.75)
    elif kind == "branch_geometry":
        p = c.beginPath()
        p.moveTo(cx - r * 0.9, cy - r * 0.75)
        p.lineTo(cx + r * 0.95, cy - r * 0.75)
        p.lineTo(cx + r * 0.15, cy + r * 0.88)
        p.close()
        c.drawPath(p, stroke=1, fill=0)
    elif kind == "branch_stats":
        bw = r * 0.42
        for i, hh in enumerate((0.6, 1.15, 1.65)):
            bx = cx - r * 0.85 + i * (bw + r * 0.2)
            c.rect(bx, cy - r * 0.85, bw, r * hh, stroke=0, fill=1)
    elif kind in ("keyidea", "why"):
        c.circle(cx, cy + r * 0.18, r * 0.68, stroke=1, fill=0)
        c.line(cx - r * 0.32, cy - r * 0.72, cx + r * 0.32, cy - r * 0.72)
        c.line(cx, cy + r * 0.86, cx, cy + r * 1.12)
    elif kind == "definition":
        c.rect(cx - r * 0.78, cy - r * 0.85, r * 1.56, r * 1.7, stroke=1, fill=0)
        c.line(cx - r * 0.42, cy + r * 0.32, cx + r * 0.42, cy + r * 0.32)
        c.line(cx - r * 0.42, cy - r * 0.12, cx + r * 0.42, cy - r * 0.12)
    elif kind == "didyouknow":
        for k in range(4):
            a = k * math.pi / 4.0
            c.line(cx - r * 0.85 * math.cos(a), cy - r * 0.85 * math.sin(a),
                   cx + r * 0.85 * math.cos(a), cy + r * 0.85 * math.sin(a))
    elif kind == "challenge":
        p = c.beginPath()
        p.moveTo(cx, cy + r)
        p.lineTo(cx + r * 0.88, cy)
        p.lineTo(cx, cy - r)
        p.lineTo(cx - r * 0.88, cy)
        p.close()
        c.drawPath(p, stroke=1, fill=0)
    elif kind == "atl":
        c.circle(cx, cy, r * 0.88, stroke=1, fill=0)
        c.circle(cx, cy, r * 0.28, stroke=0, fill=1)
    elif kind == "service":
        c.circle(cx - r * 0.32, cy + r * 0.18, r * 0.46, stroke=1, fill=0)
        c.circle(cx + r * 0.32, cy - r * 0.18, r * 0.46, stroke=1, fill=0)
    else:
        c.circle(cx, cy, r * 0.75, stroke=1, fill=0)
        c.line(cx - r * 0.35, cy, cx + r * 0.35, cy)
        c.line(cx, cy - r * 0.35, cx, cy + r * 0.35)
    c.restoreState()
