"""Full-page plates: Front Cover, Chapter Opening Spread Plate, and Back Cover."""
import math
from reportlab.lib.colors import Color
from reportlab.platypus import Paragraph
from . import spec, typeset, icons
from .markup import inline, plain, style

T = typeset.draw


def _blend_color(bg, fg, alpha):
    return Color(
        (1.0 - alpha) * bg.red + alpha * fg.red,
        (1.0 - alpha) * bg.green + alpha * fg.green,
        (1.0 - alpha) * bg.blue + alpha * fg.blue,
    )


def _golden_spiral_motif(c, x, y, w, h, stroke_col, alpha=0.22, bg_col=None):
    # Pre-blend onto opaque background colour so zero PDF transparency groups are emitted
    col = _blend_color(bg_col or spec.GREEN, stroke_col, alpha)
    c.saveState()
    c.setStrokeColor(col)
    c.setFillColor(col)
    c.setLineWidth(0.55)
    # Subtle coordinate grid
    steps = 10
    for i in range(steps + 1):
        gx = x + w * i / steps
        gy = y + h * i / steps
        c.line(gx, y, gx, y + h)
        c.line(x, gy, x + w, gy)
    # Concentric circles + inscribed heptagon
    cx, cy = x + w * 0.56, y + h * 0.44
    for rr in (0.18, 0.32, 0.46, 0.62):
        c.circle(cx, cy, min(w, h) * rr, stroke=1, fill=0)
    r_poly = min(w, h) * 0.46
    pts = [(cx + r_poly * math.cos(2 * math.pi * k / 7 + 0.3),
            cy + r_poly * math.sin(2 * math.pi * k / 7 + 0.3)) for k in range(7)]
    p = c.beginPath()
    p.moveTo(*pts[0])
    for px, py in pts[1:]:
        p.lineTo(px, py)
    p.close()
    c.drawPath(p, stroke=1, fill=0)
    for px, py in pts:
        c.circle(px, py, 2.2, stroke=0, fill=1)
    c.restoreState()


def _spine_branch_bars(c, x):
    bh = spec.PAGE_H / 4.0
    order = ["Statistics and Probability", "Geometry and Trigonometry", "Algebra", "Number"]
    c.saveState()
    for i, bname in enumerate(order):
        c.setFillColor(spec.BRANCHES[bname]["accent"])
        c.rect(x, i * bh, 11, bh + 0.5, stroke=0, fill=1)
    c.restoreState()


def cover(c):
    W, H = spec.PAGE_W, spec.PAGE_H
    c.saveState()
    c.setFillColor(spec.GREEN)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    c.restoreState()

    _spine_branch_bars(c, 0)
    _golden_spiral_motif(c, 260, 100, 290, 330, spec.GOLD, 0.22)

    L, R = 58, W - 52
    c.saveState()
    c.setStrokeColor(spec.GOLD)
    c.setLineWidth(0.75)
    c.line(L, H - 46, R, H - 46)
    c.line(L, 112, R, 112)
    c.line(L, 42, R, 42)
    c.restoreState()

    T(c, L, H - 68, "INTERNATIONAL BACCALAUREATE  \u00b7  MIDDLE YEARS PROGRAMME",
      "Inter-Semi", 6.8, spec.CREAM, 1.85)
    T(c, L, H - 82, spec.BOOK_PATHWAY, "Inter-Semi", 6.3, spec.GOLD_PALE, 1.55)

    # Edition badge top-right
    c.saveState()
    c.setStrokeColor(spec.GOLD)
    c.setLineWidth(0.7)
    c.roundRect(R - 98, H - 82, 98, 20, 3, stroke=1, fill=0)
    c.restoreState()
    T(c, R - 49, H - 75, spec.BOOK_EDITION.upper(), "Inter-Bold", 6.6, spec.GOLD, 1.6, "center")

    T(c, L, 626, "MYP", "Playfair-Med", 28, spec.GOLD, 1.5)
    T(c, L, 566, f"Mathematics {spec.BOOK_LEVEL}", "Playfair-Display", 54, spec.PAPER, 0.2)
    c.saveState()
    c.setStrokeColor(spec.GOLD)
    c.setLineWidth(1.2)
    c.line(L, 546, L + 148, 546)
    c.restoreState()
    T(c, L, 520, "Student Coursebook", "Playfair-Med", 18.5, spec.CREAM)

    sub1 = "Concept-driven inquiry across Number, Algebra,"
    sub2 = "Geometry and Trigonometry, and Statistics and Probability."
    if spec.BOOK_LEVEL >= 4:
        sub1 = "Complete Standard and [EXTENDED] pathways across Number, Algebra,"
    T(c, L, 496, sub1, "SourceSerifItalic", 10.2, spec.GOLD_PALE)
    T(c, L, 481, sub2, "SourceSerifItalic", 10.2, spec.GOLD_PALE)

    # Four branch pills
    by = 398
    for bname in ("Number", "Algebra", "Geometry and Trigonometry", "Statistics and Probability"):
        br = spec.BRANCHES[bname]
        c.saveState()
        c.setFillColor(spec.GREEN_DEEP)
        c.setStrokeColor(spec.GOLD)
        c.setLineWidth(0.45)
        c.roundRect(L, by, 224, 22, 3, stroke=1, fill=1)
        c.setFillColor(br["accent"])
        c.roundRect(L, by, 6, 22, 2, stroke=0, fill=1)
        c.restoreState()
        icons.draw_icon(c, br["icon"], L + 17, by + 11, 4.2, spec.GOLD)
        T(c, L + 28, by + 8, bname.upper(), "Inter-Semi", 6.6, spec.CREAM, 1.5)
        by -= 29

    T(c, L, 84, spec.BOOK_AUTHOR, "Playfair-Med", 21.5, spec.PAPER, 0.2)
    T(c, L, 67, f"AUTHOR  \u00b7  {spec.BOOK_EDITION.upper()}", "Inter-Semi", 6.5, spec.GOLD, 1.75)
    T(c, R, 67, "MYP MATHEMATICS SERIES  1\u20135", "Inter-Semi", 6.5, spec.GOLD_PALE, 1.55, "right")


def chapter_opener(c, meta):
    W, H = spec.PAGE_W, spec.PAGE_H
    br = spec.BRANCHES[meta["branch"]]
    c.saveState()
    c.setFillColor(br["dark"])
    c.rect(0, 0, W, H, stroke=0, fill=1)
    c.restoreState()

    L, R = 54, W - 54
    c.saveState()
    c.setStrokeColor(spec.GOLD)
    c.setLineWidth(0.6)
    c.line(L, H - 56, R, H - 56)
    c.line(L, 46, R, 46)
    c.restoreState()

    icons.draw_icon(c, br["icon"], L + 5, H - 44, 4.4, spec.GOLD)
    T(c, L + 16, H - 47, f"BRANCH  \u00b7  {meta['branch'].upper()}", "Inter-Semi", 6.6, spec.GOLD, 1.65)
    T(c, R, H - 47, f"CHAPTER {meta['chapter_no']}  \u00b7  {spec.BOOK_TITLE.upper()}",
      "Inter-Semi", 6.6, spec.GOLD_PALE, 1.5, "right")

    # Big chapter number + kicker + title
    ch_s = f"{meta['chapter_no']:02d}"
    T(c, L, H - 122, ch_s, "Playfair-Bold", 48, spec.GOLD)
    kicker = meta.get("kicker", meta["branch"]).upper()
    k_avail = R - (L + 96)
    k_sz, trk = 6.6, 1.6
    for c_sz, c_trk in ((6.6, 1.6), (6.4, 0.9), (6.0, 0.5), (5.5, 0.2)):
        if typeset.width(kicker, "Inter-Semi", c_sz, c_trk) <= k_avail:
            k_sz, trk = c_sz, c_trk
            break
    else:
        k_sz, trk = 5.2, 0.1
    T(c, L + 96, H - 84, kicker, "Inter-Semi", k_sz, spec.GOLD_PALE, trk)

    tlines = meta.get("title_lines") or [meta["title"]]
    ty = H - 112
    avail_tw = R - (L + 96)
    for ln in tlines:
        sz = 27.0
        for cand in (27.0, 23.5, 20.5, 18.0):
            if typeset.width(ln, "Playfair-Med", cand) <= avail_tw:
                sz = cand
                break
        else:
            sz = 17.0
        T(c, L + 96, ty, ln, "Playfair-Med", sz, spec.PAPER)
        ty -= sz * 1.15

    # Bespoke contextual vector illustration card
    card_top = min(ty - 8, H - 166)
    card_h = 204
    card_y = card_top - card_h
    c.saveState()
    c.setFillColor(spec.CREAM)
    c.setStrokeColor(spec.GOLD)
    c.setLineWidth(0.85)
    c.roundRect(L, card_y, R - L, card_h, 5, stroke=1, fill=1)
    c.restoreState()
    art_fn = meta.get("opener_art") or meta.get("opener_fn")
    if art_fn:
        art_fn(c, L + 16, card_y + 22, (R - L) - 32, card_h - 32)
    if meta.get("art_caption"):
        cap_s = plain(meta["art_caption"])
        cap_sz = 6.4
        for csz in (6.4, 6.0, 5.6, 5.2):
            if typeset.width(cap_s, "Inter", csz) <= (R - L - 28):
                cap_sz = csz
                break
        T(c, L + 14, card_y + 8, cap_s, "Inter", cap_sz, spec.INK_MUTE)

    # Lead paragraph
    ly = card_y - 16
    lp = Paragraph(inline(meta.get("lead") or meta.get("subtitle", "")),
                   style("oplead", fontName="SourceSerifItalic", fontSize=10.4,
                         leading=14.6, textColor=spec.CREAM, alignment=0))
    lh = lp.wrap(R - L, 120)[1]
    lp.drawOn(c, L, ly - lh)

    # Statement of Inquiry card
    sy = ly - lh - 14
    soi_p = Paragraph(inline(meta["soi"]),
                      style("opsoi", fontName="SourceSerif", fontSize=9.8,
                            leading=13.8, textColor=spec.INK, alignment=0))
    sh = soi_p.wrap(R - L - 28, 100)[1] + 28
    c.saveState()
    c.setFillColor(spec.CREAM)
    c.roundRect(L, sy - sh, R - L, sh, 4, stroke=0, fill=1)
    c.setFillColor(spec.GOLD)
    c.rect(L, sy - sh, 4, sh, stroke=0, fill=1)
    c.restoreState()
    T(c, L + 14, sy - 13, "STATEMENT OF INQUIRY", "Inter-Semi", 6.3, spec.GOLD_DEEP, 1.55)
    soi_p.drawOn(c, L + 14, sy - sh + 8)

    # Three MYP concept boxes
    by = sy - sh - 12
    bw = (R - L - 16) / 3.0
    rel_list = meta.get("related") or meta.get("related_concepts", [])
    gc_raw = meta["global_context"]
    lens_raw = meta.get("lens", "Personal, Local & Global")
    if "(" in gc_raw or not lens_raw or lens_raw.lower() in gc_raw.lower():
        gc_disp = gc_raw
    else:
        gc_disp = f"{gc_raw} ({lens_raw})"
    boxes = [
        ("KEY CONCEPT", meta["key_concept"]),
        ("RELATED CONCEPTS", ", ".join(rel_list)),
        ("GLOBAL CONTEXT", gc_disp),
    ]
    built_bps = []
    for blbl, bval in boxes:
        bp = None
        bph = 0
        for fsz, ldg in ((8.2, 10.6), (7.6, 9.8), (7.0, 9.0), (6.5, 8.3)):
            bp = Paragraph(inline(bval), style(f"opbx_{fsz}", fontName="SourceSerif", fontSize=fsz,
                                               leading=ldg, textColor=spec.PAPER, alignment=0))
            bph = bp.wrap(bw - 18, 90)[1]
            if bph <= 34:
                break
        built_bps.append((blbl, bp, bph))
    bh = max(48, max(x[2] for x in built_bps) + 20)
    for i, (blbl, bp, bph) in enumerate(built_bps):
        bx = L + i * (bw + 8)
        c.saveState()
        c.setFillColor(br["mid"])
        c.setStrokeColor(spec.GOLD)
        c.setLineWidth(0.45)
        c.roundRect(bx, by - bh, bw, bh, 3.5, stroke=1, fill=1)
        c.restoreState()
        T(c, bx + 9, by - 12, blbl, "Inter-Semi", 5.9, spec.GOLD_PALE, 1.35)
        bp.drawOn(c, bx + 9, by - 16 - bph)

    T(c, L, 30, spec.BOOK_AUTHOR, "Inter", 6.8, spec.GOLD_PALE, 1.1)
    T(c, R, 30, f"{spec.BOOK_TITLE.upper()}  \u00b7  {spec.BOOK_EDITION.upper()}",
      "Inter-Semi", 6.5, spec.GOLD, 1.4, "right")


def back_cover(c):
    W, H = spec.PAGE_W, spec.PAGE_H
    c.saveState()
    c.setFillColor(spec.GREEN)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    c.restoreState()

    _spine_branch_bars(c, W - 11)
    _golden_spiral_motif(c, 250, 500, 270, 290, spec.GOLD, 0.16)

    L, R = 58, W - 58
    T(c, L, H - 72, f"{spec.BOOK_TITLE.upper()}  \u00b7  {spec.BOOK_EDITION.upper()}",
      "Inter-Semi", 6.8, spec.GOLD, 1.8)

    T(c, L, H - 116, "Understand why every rule works.", "Playfair-Med", 25.5, spec.PAPER)
    T(c, L, H - 146, "Reason, model and communicate.", "Playfair-Med", 25.5, spec.CREAM)

    blurb = spec.LEVEL_META[spec.BOOK_LEVEL][3]
    bp = Paragraph(inline(blurb), style("bcp", fontName="SourceSerif", fontSize=10.0,
                                        leading=15.0, textColor=spec.CREAM, alignment=0))
    bh = bp.wrap(R - L - 20, 200)[1]
    bp.drawOn(c, L, H - 170 - bh)

    fy = H - 196 - bh
    T(c, L, fy, "KEY FEATURES OF THE 2027 FLAGSHIP EDITION", "Inter-Semi", 6.6, spec.GOLD, 1.65)
    feats = [
        "Complete IB MYP coverage across Number, Algebra, Geometry & Trigonometry, and Statistics & Probability",
        "Aligned with the IB MYP Mathematics Subject Guide and the 2027 Enhanced MYP curriculum framework",
        "Over 2,400 verified questions per book with 65%+ visual diagrams, tables, constructions & graphs",
        "6+ graded Worked Examples with 'Try it yourself' drills, Criteria A\u2013D sets, eAssessment & Unit Tests",
        "Cumulative Reviews, 2 Full Mock Exams, Formula Reference, Complete Worked Solutions, Glossary & Index",
    ]
    fy -= 16
    for ft in feats:
        T(c, L + 2, fy, f"\u2022  {ft}", "SourceSerif", 8.8, spec.CREAM)
        fy -= 14.5

    sy = fy - 24
    T(c, L, sy, "THE FIVE-BOOK SERIES BY SADIKOU MOUKODDIM", "Inter-Semi", 6.6, spec.GOLD, 1.65)
    bw = (R - L - 32) / 5.0
    tags = ["FOUNDATION", "FOUNDATION", "COMM. PROJECT", "STD & [EXT]", "STD & [EXT]"]
    for idx in range(5):
        lvl = idx + 1
        bx = L + idx * (bw + 8)
        active = (lvl == spec.BOOK_LEVEL)
        c.saveState()
        c.setFillColor(spec.GOLD if active else spec.GREEN_DEEP)
        c.setStrokeColor(spec.GOLD)
        c.setLineWidth(0.65)
        c.roundRect(bx, sy - 42, bw, 32, 3.5, stroke=1, fill=1)
        c.restoreState()
        T(c, bx + bw / 2, sy - 23, f"MYP {lvl}", "Inter-Bold", 8.2,
          spec.GREEN_DEEP if active else spec.PAPER, 1.1, "center")
        T(c, bx + bw / 2, sy - 34, "THIS BOOK" if active else tags[idx], "Inter-Semi", 5.4,
          spec.GREEN_DEEP if active else spec.GOLD_PALE, 1.0, "center")

    c.saveState()
    c.setStrokeColor(spec.GOLD)
    c.setLineWidth(0.65)
    c.line(L, 128, R, 128)
    c.restoreState()
    T(c, L, 102, spec.BOOK_AUTHOR, "Playfair-Med", 19.5, spec.PAPER)
    T(c, L, 85, f"AUTHOR  \u00b7  {spec.BOOK_TITLE.upper()}  \u00b7  {spec.BOOK_EDITION.upper()}",
      "Inter-Semi", 6.4, spec.GOLD, 1.65)
    T(c, L, 56, "Independent educational publication. Not published by, sponsored by, endorsed by, or affiliated",
      "Inter", 6.5, spec.GOLD_PALE)
    T(c, L, 45, "with the International Baccalaureate Organization. IB and MYP are registered trademarks of the IBO.",
      "Inter", 6.5, spec.GOLD_PALE)


front_cover = cover



def unit_divider(c, unit):
    """Full-page unit divider plate introducing one IB MYP unit."""
    W, H = spec.PAGE_W, spec.PAGE_H
    c.saveState()
    c.setFillColor(spec.GREEN)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    c.restoreState()

    # slim four-branch spine strip (thin, not blocky)
    bh = H / 4.0
    for i, bname in enumerate(["Statistics and Probability", "Geometry and Trigonometry",
                               "Algebra", "Number"]):
        c.saveState()
        c.setFillColor(spec.BRANCHES[bname]["accent"])
        c.rect(0, i * bh, 4.5, bh + 0.5, stroke=0, fill=1)
        c.restoreState()

    _golden_spiral_motif(c, 250, 260, 300, 330, spec.GOLD, 0.11)

    L, R = 58, W - 52
    c.saveState()
    c.setStrokeColor(spec.GOLD)
    c.setLineWidth(0.75)
    c.line(L, H - 46, R, H - 46)
    c.line(L, 66, R, 66)
    c.restoreState()

    T(c, L, H - 66, f"{spec.BOOK_TITLE.upper()}  \u00b7  {spec.BOOK_EDITION.upper()}",
      "Inter-Semi", 6.6, spec.GOLD, 1.8)
    T(c, R, H - 66, unit.get("range_label", ""), "Inter-Semi", 6.6, spec.GOLD_PALE, 1.8, "right")

    T(c, L, H - 112, "IB MYP UNIT", "Inter-Semi", 7.2, spec.GOLD_PALE, 2.2)

    # Unit number, then the title on its own full-width block
    lab = unit.get("label", "Unit")
    T(c, L, H - 186, lab, "Playfair-Display", 60, spec.GOLD, 0.3)
    if unit.get("duration"):
        nw = typeset.width(lab, "Playfair-Display", 60)
        T(c, L + nw + 18, H - 176, unit["duration"].upper(), "Inter-Semi", 7.0, spec.PAPER, 1.7)

    ty = H - 214
    for ln in _wrap_title(unit["title"], R - L - 6, "Playfair-Display", 26.5, max_lines=3):
        T(c, L, ty, ln, "Playfair-Display", 26.5, spec.PAPER, 0.2)
        ty -= 31

    # Statement of Inquiry panel
    py = ty - 20
    p_w = R - L
    soi = Paragraph(inline(unit.get("soi", "")),
                    style("uso", fontName="SourceSerifItalic", fontSize=11.6, leading=16.2,
                          textColor=spec.INK))
    soi_h = soi.wrap(p_w - 36, 220)[1]
    box_h = soi_h + 50
    c.saveState()
    c.setFillColor(spec.CREAM)
    c.roundRect(L, py - box_h, p_w, box_h, 4, stroke=0, fill=1)
    c.setFillColor(spec.GOLD)
    c.rect(L, py - box_h, 4.5, box_h, stroke=0, fill=1)
    c.restoreState()
    T(c, L + 18, py - 17, "STATEMENT OF INQUIRY", "Inter-Semi", 6.3, spec.GOLD_DEEP, 1.7)
    soi.drawOn(c, L + 20, py - 34 - soi_h)
    py -= box_h + 20

    # Key / Related / Global context strip
    cells = [("KEY CONCEPT", [unit.get("key_concept", "")]),
             ("RELATED CONCEPTS", [r for r in unit.get("related", [])]),
             ("GLOBAL CONTEXT", [unit.get("global_context", "")])]
    cw = (p_w - 16) / 3.0
    for i, (hdr, vals) in enumerate(cells):
        cx0 = L + i * (cw + 8)
        c.saveState()
        c.setFillColor(spec.GREEN_DEEP)
        c.setStrokeColor(spec.GOLD)
        c.setLineWidth(0.45)
        c.roundRect(cx0, py - 56, cw, 56, 3, stroke=1, fill=1)
        c.restoreState()
        T(c, cx0 + 11, py - 16, hdr, "Inter-Semi", 5.9, spec.GOLD, 1.6)
        yy = py - 30
        for v in vals[:3]:
            for ln in _wrap_title(v, cw - 20, "SourceSerif", 8.4, max_lines=1):
                T(c, cx0 + 11, yy, ln, "SourceSerif", 8.4, spec.CREAM)
                yy -= 10.6
    py -= 56 + 18

    if unit.get("exploration"):
        T(c, L, py, "GLOBAL CONTEXT EXPLORATION", "Inter-Semi", 5.9, spec.GOLD, 1.6)
        yy = py - 13
        for ln in _wrap_title(unit["exploration"], p_w - 30, "SourceSerifItalic", 9.2, max_lines=2):
            T(c, L, yy, ln, "SourceSerifItalic", 9.2, spec.GOLD_PALE)
            yy -= 11.6
        py = yy - 8

    chapters = unit.get("chapters") or []
    if chapters:
        c.saveState()
        c.setStrokeColor(spec.GOLD)
        c.setLineWidth(0.4)
        c.line(L, py, R, py)
        c.restoreState()
        py -= 15
        T(c, L, py, "IN THIS UNIT", "Inter-Semi", 5.9, spec.GOLD, 1.6)
        yy = py - 15
        for num, title in chapters[:6]:
            T(c, L, yy, f"{num:02d}", "Playfair-Bold", 10.0, spec.GOLD)
            first = True
            for ln in _wrap_title(title, p_w - 40, "SourceSerif", 9.0, max_lines=2):
                T(c, L + 26, yy, ln, "SourceSerif", 9.0, spec.PAPER if first else spec.GOLD_PALE)
                yy -= 11.2
                first = False
            yy -= 2.6

    T(c, L, 44, spec.BOOK_AUTHOR, "Inter-Semi", 6.4, spec.GOLD, 1.6)
    T(c, R, 44, f"{unit.get('label', 'Unit').upper()}  \u00b7  {spec.BOOK_TITLE.upper()}",
      "Inter-Semi", 6.4, spec.GOLD_PALE, 1.6, "right")


def _wrap_title(text, max_w, font, size, max_lines=3):
    words = str(text).split()
    lines, cur = [], []
    for w in words:
        trial = " ".join(cur + [w])
        if cur and typeset.width(trial, font, size) > max_w:
            lines.append(" ".join(cur))
            cur = [w]
        else:
            cur.append(w)
    if cur:
        lines.append(" ".join(cur))
    # shrink to fit rather than truncate
    if len(lines) > max_lines and max_lines >= 3:
        return lines[:max_lines - 1] + [" ".join(lines[max_lines - 1:])]
    return lines[:max_lines]
