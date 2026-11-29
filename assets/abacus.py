# -*- coding: utf-8 -*-
"""
Abacus Mental Math — generator of drawn abacuses (SVG).
Générateur d'abacus dessiné — jamais dessiné à la main.

Stylized 17-rod abacus: on every rod one heaven bead (value 5) and four earth
beads (value 1). Heaven bead height differs from earth beads for grayscale
photocopy legibility (shape + hatch, not colour alone).

Public API
----------
abacus_svg(number, rods=17, ...)        -> SVG string
state_for(number, rods=17)              -> per-rod bead counts
value_from_state(state)                 -> int/Decimal (round-trip check)
save(svg, path)

CLI
---
python3 assets/abacus.py --selftest     -> exhaustive round-trip on all ints 0..99999 + decimals
python3 assets/abacus.py --demo out.svg 123.45
"""
import sys, argparse
from decimal import Decimal

HEAVEN = "#C8442C"      # terracotta — bille ciel (5)
EARTH  = "#155E75"      # deep teal — bille terre (1)
ROD    = "#8A8A7A"
BAR    = "#3F4A3C"
FRAME  = "#22303A"
BG     = "#FFFFFF"
FRAME_TOP = "#EDE6D6"

# ------------------------------------------------------------ state math
def state_for(number, rods=17):
    """Return {rod_index: (heaven_active(0/1), earth_count(0..4))} for `number`.
    rods indexed 0 (left) .. rods-1 (right). Units rod is positioned so that
    the fractional rods hold the decimals of `number`."""
    d = Decimal(str(number))
    if d < 0:
        raise ValueError("abacus shows magnitudes only; keep sign outside")
    nd = max(0, -d.as_tuple().exponent) if d == d else 0
    units = rods - 1 - nd          # rod index of the units place
    if units < 0:
        raise ValueError("too many decimals for the rod length")
    # build digit map by place value
    places = {}
    s = format(d, 'f')
    ip, _, fp = s.partition('.')
    ip_digits = [int(c) for c in ip]
    for i, ch in enumerate(reversed(ip_digits)):
        places[units - i] = int(ch)
    for j, ch in enumerate(fp):
        places[units + 1 + j] = int(ch)
    state = {}
    for i in range(rods):
        digit = places.get(i, 0)
        heaven = 1 if digit >= 5 else 0
        earth = digit - 5 * heaven
        state[i] = (heaven, earth)
    return state, units

def value_from_state(state, units):
    total = Decimal(0)
    for i, (heaven, earth) in state.items():
        place = Decimal(10) ** (units - i)
        total += place * (5 * heaven + earth)
    return total

# ------------------------------------------------------------ drawing
W_ROD   = 46          # horizontal pitch per rod
TOP     = 44          # top frame y
BAR_Y   = 128         # reckoning bar y
BOTTOM  = 268
BEAD_H  = 26
BEAD_W  = 40
E_GAP   = 6

def _rod_x(i):
    return 40 + i * W_ROD + W_ROD / 2

def _heaven_y(active):
    return BAR_Y - 32 if active else TOP + 22

def abacus_svg(number, rods=17, show_value=False, title=None, width=None, bg=None):
    state, units = state_for(number, rods)
    nd = rods - 1 - units
    total_w = int(40 * 2 + rods * W_ROD)
    height = BOTTOM + 58
    p = []
    p.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{total_w}" height="{height}" viewBox="0 0 {total_w} {height}" font-family="DejaVu Sans, sans-serif">')
    if bg:
        p.append(f'<rect x="0" y="0" width="{total_w}" height="{height}" fill="{bg}"/>')
    # frame
    p.append(f'<rect x="14" y="{TOP-14}" width="{total_w-28}" height="{BOTTOM-TOP+34}" rx="14" fill="{FRAME_TOP}" stroke="{FRAME}" stroke-width="4"/>')
    p.append(f'<rect x="14" y="{BAR_Y-7}" width="{total_w-28}" height="14" fill="{BAR}"/>')
    for i in range(rods):
        x = _rod_x(i)
        p.append(f'<line x1="{x}" y1="{TOP}" x2="{x}" y2="{BOTTOM}" stroke="{ROD}" stroke-width="5"/>')
    # mark units rod with a dot
    ux = _rod_x(units)
    p.append(f'<circle cx="{ux}" cy="{BOTTOM+12}" r="6" fill="{FRAME}"/>')
    if title:
        p.append(f'<text x="{total_w/2}" y="{BOTTOM+40}" text-anchor="middle" font-size="17" fill="{FRAME}" font-weight="bold">{title}</text>')
    if show_value:
        p.append(f'<text x="{total_w/2}" y="18" text-anchor="middle" font-size="15" fill="{FRAME}">{format(Decimal(str(number)), "f")}</text>')
    # beads
    for i in range(rods):
        x = _rod_x(i)
        heaven, earth = state[i]
        # heaven bead
        hy = _heaven_y(heaven)
        _bead(p, x, hy, HEAVEN, heaven, heaven_bead=True)
        # earth beads: active beads pushed up toward the bar; the rest rest at the bottom
        top_slot = BAR_Y + 22        # center y of the slot just below the bar
        pitch = BEAD_H + E_GAP
        for k in range(4):
            if k < earth:
                y = top_slot + k * pitch
            else:
                m = k - earth        # 0 = lowest inactive bead
                y = BOTTOM - BEAD_H / 2 - 6 - m * pitch
            _bead(p, x, y, EARTH, 1, heaven_bead=False)
    p.append('</svg>')
    return "\n".join(p)

def _bead(p, x, cy, color, active, heaven_bead=False):
    """Bead centered at (x, cy). Heaven bead: rounded triangle-ish trapezoid silhouette.
    Grayscale backup: heaven bead carries a dot, earth bead a horizontal line."""
    if heaven_bead:
        w, h = BEAD_W, BEAD_H
        y = cy
        path = (f"M {x-w/2} {y+h/2} "
                f"Q {x-w/2} {y-h/2+2} {x} {y-h/2} "
                f"Q {x+w/2} {y-h/2+2} {x+w/2} {y+h/2} Z")
        p.append(f'<path d="{path}" fill="{color}" stroke="#1d1d1d" stroke-width="2.4"/>')
        p.append(f'<circle cx="{x}" cy="{y}" r="3.1" fill="#F5E9D0"/>')
    else:
        w, h = BEAD_W, BEAD_H - 2
        p.append(f'<ellipse cx="{x}" cy="{cy}" rx="{w/2}" ry="{h/2}" fill="{color}" stroke="#1d1d1d" stroke-width="2.4"/>')
        p.append(f'<line x1="{x-w/4}" y1="{cy}" x2="{x+w/4}" y2="{cy}" stroke="#F5E9D0" stroke-width="2"/>')

def save(svg, path):
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)
    return path

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--demo", metavar="OUT.svg")
    ap.add_argument("number", nargs="?", default="123.45")
    ap.add_argument("--rods", type=int, default=17)
    args = ap.parse_args()
    if args.selftest:
        fails = []
        for n in range(0, 100000):
            st, u = state_for(n, 17)
            if value_from_state(st, u) != Decimal(n):
                fails.append(n)
        for dec in ["0.5", "12.75", "123.45", "999.99", "3.14159"[:5], "88.8"]:
            st, u = state_for(dec, 17)
            if value_from_state(st, u) != Decimal(dec):
                fails.append(dec)
        print("selftest failures:", len(fails), fails[:10])
        sys.exit(1 if fails else 0)
    if args.demo:
        save(abacus_svg(args.number, args.rods, title=f"Abacus — {args.number}"), args.demo)
        print("saved", args.demo)
