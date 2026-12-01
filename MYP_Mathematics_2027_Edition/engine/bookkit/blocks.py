"""Composed textbook blocks: Headings, Callout Panels, Worked Examples, Splittable Visual Practice, Tables."""
from reportlab.platypus import Paragraph
from . import spec, typeset, icons
from .flow import Flow, Stack
from .markup import inline, plain, style


def label(c, x, y, text, colour=spec.GOLD_DEEP, size=spec.SZ_LABEL, font="Inter-Semi",
          tracking=1.45, align="left"):
    return typeset.draw(c, x, y, plain(text).upper(), font, size, colour, tracking, align)


class SectionHead(Flow):
    keep_with_next = True
    keep_room = 56

    def __init__(self, num, title, criterion=None, related=None, branch="Number",
                 space_before=16, space_after=4):
        self.num, self.title = num, title
        self.criterion = criterion
        self.related = related or []
        self.br = spec.BRANCHES.get(branch, spec.BRANCHES["Number"])
        self.space_before = space_before
        self.space_after = space_after
        self.h = 0

    @property
    def _wordy(self):
        return " " in self.num or len(self.num) > 5

    def wrap(self, w):
        if self._wordy:
            numw, tw = 0.0, w
        else:
            numw = typeset.width(self.num, "SourceSerif-Semi", 12.4) + 13
            tw = w - numw
        self._line = None
        if "[EXTENDED]" not in self.title and typeset.width(plain(self.title), "Playfair-Med", spec.SZ_H2) <= tw:
            self._line = plain(self.title)
            self._th = 21
        else:
            self._par = Paragraph(inline(self.title),
                                  style("h2", fontName="Playfair-Med", fontSize=spec.SZ_H2,
                                        leading=spec.SZ_H2 * 1.16, textColor=self.br["dark"],
                                        alignment=0, hyphenationLang="", embeddedHyphenation=0))
            self._th = self._par.wrap(tw, 1e6)[1] + 2
        self._numw = numw
        self._eyebrow = 14 if self._wordy else 0
        strip = 14 if (self.criterion or self.related) else 0
        self.h = 14 + self._eyebrow + self._th + strip + 7
        return self.h

    def draw(self, c, x, top, w):
        c.saveState()
        c.setStrokeColor(self.br["edge"])
        c.setLineWidth(0.6)
        c.line(x, top, x + w, top)
        c.restoreState()
        if self._wordy:
            typeset.draw(c, x, top - 11.5, self.num.upper(), "Inter-Semi", 6.6,
                         self.br["accent"], 1.45)
            ty = top - 14.5 - self._eyebrow
        else:
            typeset.draw(c, x, top - 14.0, self.num, "SourceSerif-Semi", 12.4, self.br["accent"])
            ty = top - 14.5
        if self._line:
            typeset.draw(c, x + self._numw, ty, self._line, "Playfair-Med", spec.SZ_H2, self.br["dark"])
        else:
            self._par.drawOn(c, x + self._numw, ty - self._par.height + 3)
        yy = ty - self._th
        if self.criterion or self.related:
            bits = []
            if self.criterion:
                bits.append(("CRITERION " + self.criterion, self.br["mid"]))
            for r in self.related:
                bits.append((r.upper(), spec.GOLD_DEEP))
            cx = x
            for text, col in bits:
                wd = typeset.draw(c, cx, yy - 8.5, text, "Inter-Semi", 6.1, col, 1.3)
                cx += wd + 8
                if (text, col) != bits[-1]:
                    typeset.draw(c, cx, yy - 8.5, "\u25c6", "Sym", 4.4, spec.GOLD, 0)
                    cx += 8
            yy -= 14
        c.saveState()
        c.setStrokeColor(spec.RULE)
        c.setLineWidth(0.5)
        c.line(x, yy - 4, x + w, yy - 4)
        c.restoreState()


class H3(Flow):
    keep_with_next = True
    keep_room = 42

    def __init__(self, text, space_before=9, colour=spec.GREEN, rule=True):
        self.par = Paragraph(inline(text), style("h3", fontName="SourceSerif-Semi",
                                                 fontSize=spec.SZ_H3, leading=14.6,
                                                 textColor=colour, alignment=0))
        self.space_before = space_before
        self.rule = rule
        self.h = 0

    def wrap(self, w):
        self.h = self.par.wrap(w, 1e6)[1] + 4
        return self.h

    def draw(self, c, x, top, w):
        self.par.drawOn(c, x, top - self.par.height)
        if self.rule:
            c.saveState()
            c.setStrokeColor(spec.RULE_SOFT)
            c.setLineWidth(0.5)
            c.line(x, top - self.h + 0.8, x + w, top - self.h + 0.8)
            c.restoreState()


class H4(Flow):
    keep_with_next = True
    keep_room = 32

    def __init__(self, text, space_before=7):
        self.par = Paragraph(inline(text), style("h4", fontName="Inter-Semi",
                                                 fontSize=spec.SZ_H4, leading=12.0,
                                                 textColor=spec.GOLD_DEEP, alignment=0))
        self.space_before = space_before
        self.h = 0

    def wrap(self, w):
        self.h = self.par.wrap(w, 1e6)[1] + 2
        return self.h

    def draw(self, c, x, top, w):
        self.par.drawOn(c, x, top - self.par.height)


class Lead(Flow):
    def __init__(self, text, space_before=3):
        self.par = Paragraph(inline(text), style("lead"))
        self.space_before = space_before
        self.h = 0

    def wrap(self, w):
        self.h = self.par.wrap(w, 1e6)[1]
        return self.h

    def draw(self, c, x, top, w):
        self.par.drawOn(c, x, top - self.par.height)


class Body(Flow):
    splittable = True

    def __init__(self, text, space_before=2, style_name="body", **kw):
        self.par = Paragraph(inline(text).replace("\n", "<br/>"), style(style_name, **kw))
        self.space_before = space_before
        self.space_after = 2
        self.h = 0

    def wrap(self, w):
        self.h = self.par.wrap(w, 1e6)[1]
        return self.h

    def draw(self, c, x, top, w):
        self.par.drawOn(c, x, top - self.h)

    def split(self, w, avail):
        parts = self.par.split(w, avail)
        if len(parts) < 2 or parts[0].wrap(w, avail)[1] <= 0.1:
            return None
        a = Body(""); a.par = parts[0]
        b = Body(""); b.par = parts[1]
        return a, b

    def min_split(self):
        return 2.1 * self.par.style.leading


class ListBlock(Flow):
    splittable = True

    def __init__(self, items, ordered=False, marker_colour=spec.TERRACOTTA,
                 space_before=3, space_after=4, style_name="body_l", gap=2.8,
                 bullet=None, start=1):
        self.items = items
        self.ordered = ordered
        self.marker_colour = marker_colour
        self.space_before = space_before
        self.space_after = space_after
        self.style_name = style_name
        self.gap = gap
        self.bullet = bullet
        self.start = start
        self.h = 0
        self._pars = None

    def _measure(self, w):
        self._pars, self._heights = [], []
        for it in self.items:
            p = Paragraph(inline(it).replace("\n", "<br/>"),
                          style(self.style_name, leftIndent=15.0, firstLineIndent=0))
            self._pars.append(p)
            self._heights.append(p.wrap(w, 1e6)[1])
        self.h = sum(self._heights) + self.gap * max(0, len(self.items) - 1)
        return self.h

    def wrap(self, w):
        return self._measure(w)

    def draw(self, c, x, top, w):
        if self._pars is None:
            self._measure(w)
        y = top
        for i, (p, h) in enumerate(zip(self._pars, self._heights)):
            marker = f"{i + self.start}." if self.ordered else (self.bullet or "\u2022")
            typeset.draw(c, x + 1.5, y - p.style.fontSize * 0.88, marker, "Inter-Semi",
                         7.5 if self.ordered else 8.5, self.marker_colour)
            p.drawOn(c, x, y - h)
            y -= h + self.gap

    def min_split(self):
        return 36

    def split(self, w, avail):
        self._measure(w)
        used, cut = 0.0, 0
        for h in self._heights:
            if used + h > avail:
                break
            used += h + self.gap
            cut += 1
        if cut < 1 or cut >= len(self.items):
            return None
        return (ListBlock(self.items[:cut], self.ordered, self.marker_colour, 0, 2,
                          self.style_name, self.gap, self.bullet, self.start),
                ListBlock(self.items[cut:], self.ordered, self.marker_colour, 0, self.space_after,
                          self.style_name, self.gap, self.bullet, self.start + cut))


PANEL_PRESETS = {
    "keyidea":    ("KEY IDEA",                    spec.MIST,       spec.GREEN,      "keyidea"),
    "definition": ("DEFINITION",                  spec.SAND,       spec.GOLD_DEEP,  "definition"),
    "why":        ("WHY IT WORKS",                spec.SLATE_PALE, spec.SLATE,      "why"),
    "didyouknow": ("DID YOU KNOW?",               spec.CREAM,      spec.GOLD_DEEP,  "didyouknow"),
    "challenge":  ("CHALLENGE SPOTLIGHT",         spec.BLUSH,      spec.TERRACOTTA, "challenge"),
    "atl":        ("APPROACHES TO LEARNING (ATL)",spec.SLATE_PALE, spec.SLATE,      "atl"),
    "service":    ("SERVICE AS ACTION",           spec.MIST,       spec.SAGE,       "service"),
    "criteria":   ("MYP ASSESSMENT CRITERIA",     spec.MIST,       spec.GREEN,      "criteria"),
    "note":       ("CONNECTIONS & CONTINUITY",    spec.CREAM_SOFT, spec.SLATE,      "note"),
}


class Panel(Flow):
    def __init__(self, kind="keyidea", text=None, title=None, items=None, ordered=False,
                 space_before=7, space_after=5, label_text=None, compact=False):
        lbl, fill, edge, ic = PANEL_PRESETS.get(kind, PANEL_PRESETS["note"])
        self.label_text = label_text or lbl
        self.fill, self.edge, self.icon_kind = fill, edge, ic
        self.title = title
        self.compact = compact
        self.space_before = space_before
        self.space_after = space_after
        self._px = 9.0 if compact else spec.PANEL_PAD_X
        flows = []
        if text:
            flows.append(Body(text, space_before=0, style_name="panel"))
        if items:
            flows.append(ListBlock(items, ordered=ordered, marker_colour=edge,
                                   space_before=2, space_after=0, style_name="panel", gap=2.4))
        self.content = Stack(flows, gap=4.0)
        self.h = 0

    def wrap(self, w):
        inner = w - 2 * self._px - spec.PANEL_RULE
        ch = self.content.wrap(inner) if self.content.flows else 0
        head = 0
        self._tp = None
        if self.title:
            self._tp = Paragraph(inline(self.title), style("pt", fontName="SourceSerif-Semi",
                                                           fontSize=10.3, leading=13.5,
                                                           textColor=spec.INK, alignment=0))
            head = self._tp.wrap(inner, 1e6)[1] + 4
        self.h = ch + head + 2 * (7.0 if self.compact else spec.PANEL_PAD_Y) + 13
        return self.h

    def draw(self, c, x, top, w):
        h = self.h
        c.saveState()
        c.setFillColor(self.fill)
        c.rect(x, top - h, w, h, stroke=0, fill=1)
        c.setFillColor(self.edge)
        c.rect(x, top - h, spec.PANEL_RULE, h, stroke=0, fill=1)
        c.setStrokeColor(spec.RULE_SOFT)
        c.setLineWidth(0.45)
        c.rect(x, top - h, w, h, stroke=1, fill=0)
        c.restoreState()

        tx = x + spec.PANEL_RULE + self._px
        tw = w - 2 * self._px - spec.PANEL_RULE
        y = top - (7.0 if self.compact else spec.PANEL_PAD_Y)
        icons.draw_icon(c, self.icon_kind, tx + 4.5, y - 3.0, 4.2, self.edge)
        trk = 1.3 if typeset.width(plain(self.label_text).upper(), "Inter-Semi", 6.2, 1.3) <= (tw - 18) else 0.5
        label(c, tx + 13, y - 5.2, self.label_text, self.edge, 6.2, tracking=trk)
        y -= 13.0
        if self.title:
            self._tp.drawOn(c, tx, y - self._tp.height)
            y -= self._tp.height + 4
        if self.content.flows:
            self.content.wrap(tw)
            self.content.draw(c, tx, y, tw)


class WorkedExample(Flow):
    def __init__(self, ref, title, problem, steps, answer=None, check=None,
                 branch="Number", diag_fn=None, diag_h=64, diag_kwargs=None, space_before=9):
        self.ref, self.title = ref, title
        self.problem = problem
        norm_steps = []
        for s in steps:
            if isinstance(s, (tuple, list)):
                if len(s) >= 3:
                    norm_steps.append(f"**{s[0]}:** `{s[1]}`  *({s[2]})*")
                elif len(s) == 2:
                    norm_steps.append(f"**{s[0]}:** {s[1]}")
                else:
                    norm_steps.append(str(s[0]))
            else:
                norm_steps.append(str(s))
        self.steps = norm_steps
        self.answer = answer
        self.check = check
        self.diag_fn = diag_fn
        self.diag_h = diag_h
        self.diag_kwargs = diag_kwargs or {}
        self.br = spec.BRANCHES.get(branch, spec.BRANCHES["Number"])
        self.space_before = space_before
        self.space_after = 5
        self.h = 0

    def wrap(self, w):
        pw = w - 26
        self._p = Paragraph(inline(self.problem).replace("\n", "<br/>"),
                            style("wp", fontSize=9.4, leading=13.2, alignment=0))
        self._ph = self._p.wrap(pw, 1e6)[1]
        self._steps = [Paragraph(inline(s).replace("\n", "<br/>"),
                                 style("ws", fontSize=9.2, leading=13.0, alignment=0))
                       for s in self.steps]
        self._sh = [p.wrap(pw - 18, 1e6)[1] for p in self._steps]
        dh = (self.diag_h + 8) if self.diag_fn else 0
        h = 20 + 7 + self._ph + dh + 7 + sum(self._sh) + 4.4 * max(0, len(self._sh) - 1)
        if self.answer:
            self._a = Paragraph(inline(self.answer), style("wa", fontName="SourceSerif-Semi",
                                                           fontSize=9.25, leading=13.0, alignment=0))
            h += 11 + self._a.wrap(pw - 52, 1e6)[1]
        if self.check:
            self._c = Paragraph(inline("Check: " + self.check),
                                style("wc", fontName="SourceSerifItalic", fontSize=8.6,
                                      leading=11.8, textColor=spec.INK_SOFT, alignment=0))
            h += 6 + self._c.wrap(pw, 1e6)[1]
        self.h = h + 14
        return self.h

    def draw(self, c, x, top, w):
        h = self.h
        c.saveState()
        c.setFillColor(spec.CREAM_SOFT)
        c.rect(x, top - h, w, h, stroke=0, fill=1)
        c.setFillColor(self.br["dark"])
        c.rect(x, top - 20, w, 20, stroke=0, fill=1)
        c.setStrokeColor(self.br["edge"])
        c.setLineWidth(0.55)
        c.rect(x, top - h, w, h, stroke=1, fill=0)
        c.restoreState()

        icons.draw_icon(c, "keyidea", x + 12, top - 10, 3.8, spec.GOLD)
        typeset.draw(c, x + 21, top - 13.2, f"WORKED EXAMPLE {self.ref}", "Inter-Bold",
                     6.4, spec.CREAM, 1.4)
        if self.title:
            ts = plain(self.title).upper()
            avail_ts = w - 148.0
            ts_sz, ts_trk = 6.1, 1.0
            for csz, ctrk in ((6.1, 1.0), (5.8, 0.55), (5.4, 0.25), (5.0, 0.1)):
                if typeset.width(ts, "Inter-Semi", csz, ctrk) <= avail_ts:
                    ts_sz, ts_trk = csz, ctrk
                    break
            else:
                ts_sz, ts_trk = 5.0, 0.1
                words = ts.split()
                while len(words) > 3 and typeset.width(" ".join(words) + "\u2026", "Inter-Semi", ts_sz, ts_trk) > avail_ts:
                    words.pop()
                ts = " ".join(words) + "\u2026"
            typeset.draw(c, x + w - 10, top - 13.2, ts, "Inter-Semi", ts_sz, spec.GOLD_PALE, ts_trk, "right")

        y = top - 27
        pw = w - 26
        label(c, x + 13, y - 5, "PROBLEM", spec.GOLD_DEEP, 6.1)
        y -= 8
        self._p.drawOn(c, x + 13, y - self._ph)
        y -= self._ph + 6
        if self.diag_fn:
            self.diag_fn(c, x + 24, y - self.diag_h, pw - 22, self.diag_h, **self.diag_kwargs)
            y -= self.diag_h + 7
        for i, (p, ph) in enumerate(zip(self._steps, self._sh)):
            c.saveState()
            c.setFillColor(self.br["accent"])
            c.circle(x + 20, y - 4.5, 5.1, stroke=0, fill=1)
            c.restoreState()
            typeset.draw(c, x + 20, y - 6.7, str(i + 1), "Inter-Bold", 6.0, spec.PAPER, 0, "center")
            p.drawOn(c, x + 29, y - ph)
            y -= ph + 4.4
        if self.answer:
            y -= 2
            c.saveState()
            c.setStrokeColor(spec.RULE)
            c.setLineWidth(0.45)
            c.line(x + 13, y + 4, x + 13 + pw, y + 4)
            c.restoreState()
            y -= 8
            typeset.draw(c, x + 13, y - 6, "ANSWER", "Inter-Bold", 6.1, self.br["dark"], 1.3)
            self._a.drawOn(c, x + 60, y - self._a.height)
            y -= self._a.height + 4
        if self.check:
            self._c.drawOn(c, x + 13, y - self._c.height - 1)


class DataTable(Flow):
    splittable = True

    def __init__(self, head, rows, widths=None, caption=None, space_before=7,
                 number=None, first_col_bold=True, font_size=None, stripe=True,
                 branch="Number"):
        self.head, self.rows = head, rows
        self.widths = widths
        self.caption = caption
        self.number = number
        self.space_before = space_before
        self.first_col_bold = first_col_bold
        self.font_size = font_size or spec.SZ_TABLE
        self.stripe = stripe
        self.branch = branch
        self.br = spec.BRANCHES.get(branch, spec.BRANCHES["Number"])
        self.space_after = 4
        self.splittable = len(rows) >= 4
        self.h = 0

    def wrap(self, w):
        n = len(self.head)
        if self.widths and len(self.widths) == n and sum(self.widths) > 0:
            tot = float(sum(self.widths))
            self.colw = [w * x / tot for x in self.widths]
        else:
            self.colw = [w / n] * n
        fs = self.font_size
        self._hp = [Paragraph(inline(str(h)), style("th", fontName="Inter-Semi",
                                                    fontSize=fs - 0.4, leading=fs * 1.3,
                                                    textColor=self.br["dark"], alignment=0))
                    for h in self.head]
        self._hh = [p.wrap(max(18, cw - 8), 1e6)[1] for p, cw in zip(self._hp, self.colw)]
        self.head_h = max(self._hh) + 9
        self._rows, self._rowh = [], []
        for row in self.rows:
            ps, hs = [], []
            for i in range(n):
                cell = row[i] if i < len(row) else ""
                bold = self.first_col_bold and i == 0 and n > 1
                p = Paragraph(inline(str(cell)).replace("\n", "<br/>"),
                              style("td", fontName="SourceSerif-Semi" if bold else "SourceSerif",
                                    fontSize=fs, leading=fs * 1.34, textColor=spec.INK, alignment=0))
                ps.append(p)
                hs.append(p.wrap(max(18, self.colw[i] - 8), 1e6)[1])
            self._rows.append(ps)
            self._rowh.append(max(hs) + 7)
        cap = 0
        self._cap = None
        if self.caption:
            self._cap = Paragraph(inline(self.caption),
                                  style("cap", fontName="Inter", fontSize=spec.SZ_CAPTION,
                                        leading=spec.LD_CAP, textColor=spec.INK_MUTE, alignment=0))
            self._capoff = (typeset.width(self.number.upper(), "Inter-Semi", 6.2, 1.2) + 8
                            if self.number else 0)
            cap = self._cap.wrap(max(60, w - self._capoff), 1e6)[1] + 7
        self.h = self.head_h + sum(self._rowh) + cap + 5
        return self.h

    def draw(self, c, x, top, w):
        y = top
        c.saveState()
        c.setFillColor(self.br["tint"])
        c.rect(x, y - self.head_h, w, self.head_h, stroke=0, fill=1)
        c.setStrokeColor(self.br["dark"])
        c.setLineWidth(0.95)
        c.line(x, y, x + w, y)
        c.restoreState()
        cx = x
        for p, cw in zip(self._hp, self.colw):
            p.drawOn(c, cx + 4, y - 5 - p.height)
            cx += cw
        y -= self.head_h
        c.saveState()
        c.setStrokeColor(self.br["edge"])
        c.setLineWidth(0.55)
        c.line(x, y, x + w, y)
        c.restoreState()
        for i, (ps, rh) in enumerate(zip(self._rows, self._rowh)):
            if self.stripe and i % 2 == 1:
                c.saveState()
                c.setFillColor(spec.CREAM_SOFT)
                c.rect(x, y - rh, w, rh, stroke=0, fill=1)
                c.restoreState()
            cx = x
            for p, cw in zip(ps, self.colw):
                p.drawOn(c, cx + 4, y - 4 - p.height)
                cx += cw
            y -= rh
            c.saveState()
            c.setStrokeColor(spec.RULE_SOFT)
            c.setLineWidth(0.4)
            c.line(x, y, x + w, y)
            c.restoreState()
        if self._cap:
            if self.number:
                label(c, x, y - 9, self.number, spec.GOLD_DEEP, 6.2, tracking=1.2)
            self._cap.drawOn(c, x + getattr(self, "_capoff", 0), y - 3 - self._cap.height)

    def min_split(self):
        return self.head_h + (self._rowh[0] if self._rowh else 24) + 12

    def split(self, w, avail):
        self.wrap(w)
        used, cut = self.head_h + 4, 0
        for rh in self._rowh:
            if used + rh > avail:
                break
            used += rh
            cut += 1
        if cut < 1 or cut >= len(self.rows):
            return None
        a = DataTable(self.head, self.rows[:cut], self.widths, None, 0, self.number,
                      self.first_col_bold, self.font_size, self.stripe, self.branch)
        b = DataTable(self.head, self.rows[cut:], self.widths, self.caption, 0, None,
                      self.first_col_bold, self.font_size, self.stripe, self.branch)
        return a, b


class PracticeTier(Flow):
    """Splittable exercise set supporting inline vector diagrams, inline tables, marks & tiers."""
    splittable = True

    def __init__(self, tier="Core", ref="1", items=None, space_before=7, start_num=1,
                 continued=False, custom_title=None, custom_sub=None):
        self.tier = tier
        self.ref = ref
        self.items = items or []
        self.space_before = space_before
        self.space_after = 4
        self.start_num = start_num
        self.continued = continued
        self.custom_title = custom_title
        self.custom_sub = custom_sub
        tname, tcol, ttint, tsub = spec.TIERS.get(tier, spec.TIERS["Core"])
        self.tname = custom_title or tname
        self.tcol = tcol
        self.ttint = ttint
        self.tsub = custom_sub if custom_sub is not None else tsub
        self.h = 0

    def _measure_item(self, it, w):
        qtxt = it["q"]
        if it.get("marks"):
            qtxt = f"{qtxt}  **`[{it['marks']} marks]`**" if it["marks"] > 1 else f"{qtxt}  **`[1 mark]`**"
        p = Paragraph(inline(qtxt).replace("\n", "<br/>"),
                      style("pi", fontSize=spec.SZ_ITEM, leading=spec.LD_ITEM,
                            leftIndent=19, firstLineIndent=0, alignment=0))
        ph = p.wrap(w - 4, 1e6)[1]
        extra = 0.0
        tbl_flow = None
        if it.get("diag_fn") is not None:
            extra += it.get("diag_h", 64) + 10
        if it.get("table_data") is not None:
            th, tr = it["table_data"]
            tbl_flow = DataTable(th, tr, widths=it.get("table_widths"),
                                 font_size=7.9, space_before=2)
            extra += tbl_flow.wrap(w - 24) + 6
        return p, ph, extra, tbl_flow

    def wrap(self, w):
        self._measured = [self._measure_item(it, w) for it in self.items]
        item_hs = [ph + ex for _, ph, ex, _ in self._measured]
        self._item_hs = item_hs
        self.h = 21 + sum(item_hs) + 4.8 * max(0, len(item_hs) - 1) + 4
        return self.h

    def draw(self, c, x, top, w):
        # Tier banner
        c.saveState()
        c.setFillColor(self.ttint)
        c.rect(x, top - 17, w, 17, stroke=0, fill=1)
        c.setFillColor(self.tcol)
        c.rect(x, top - 17, 3.2, 17, stroke=0, fill=1)
        c.restoreState()
        cont = " (CONTINUED)" if self.continued else ""
        if self.custom_title:
            hdr_left = f"{self.tname}{cont}"
        elif self.ref:
            hdr_left = f"{self.tname} {self.ref}{cont}"
        else:
            hdr_left = f"{self.tname}{cont}"
        typeset.draw(c, x + 9, top - 11.4, hdr_left.upper(), "Inter-Bold", 6.4, self.tcol, 1.35)
        if self.tsub and not self.continued:
            sub_u = plain(self.tsub).upper()
            left_w = typeset.width(hdr_left.upper(), "Inter-Bold", 6.4, 1.35)
            for s_sz, s_trk in ((5.8, 1.0), (5.4, 0.5), (5.0, 0.2)):
                if left_w + typeset.width(sub_u, "Inter-Semi", s_sz, s_trk) + 24 < w:
                    typeset.draw(c, x + w - 6, top - 11.2, sub_u, "Inter-Semi", s_sz, spec.INK_MUTE, s_trk, "right")
                    break

        y = top - 22
        for idx, (it, (p, ph, ex, tbl_flow)) in enumerate(zip(self.items, self._measured)):
            qnum = it.get("n", self.start_num + idx)
            c.saveState()
            c.setFillColor(self.tcol)
            c.roundRect(x + 1, y - 10.5, 13.5, 11.0, 2.0, stroke=0, fill=1)
            c.restoreState()
            typeset.draw(c, x + 7.75, y - 7.6, str(qnum), "Inter-Bold", 6.2, spec.PAPER, 0, "center")
            p.drawOn(c, x, y - ph)
            cy = y - ph - 3
            if it.get("diag_fn") is not None:
                dh = it.get("diag_h", 64)
                dw = min(it.get("diag_w") or (w - 28), w - 24)
                dx = x + 19
                c.saveState()
                c.setFillColor(spec.CREAM_SOFT)
                c.setStrokeColor(spec.RULE_SOFT)
                c.setLineWidth(0.45)
                c.roundRect(dx, cy - dh - 4, w - 21, dh + 4, 3, stroke=1, fill=1)
                pth = c.beginPath()
                pth.rect(dx + 1, cy - dh - 3.5, w - 23, dh + 3)
                c.clipPath(pth, stroke=0, fill=0)
                it["diag_fn"](c, dx + (w - 21 - dw) / 2, cy - dh - 2, dw, dh,
                              *it.get("diag_args", ()), **it.get("diag_kwargs", {}))
                c.restoreState()
                cy -= dh + 7
            if tbl_flow is not None:
                th_h = tbl_flow.wrap(w - 24)
                tbl_flow.draw(c, x + 19, cy, w - 24)
                cy -= th_h + 4
            y = cy - 1.8

    def min_split(self):
        if not getattr(self, "_item_hs", None):
            return 64
        return 24 + self._item_hs[0]

    def split(self, w, avail):
        self.wrap(w)
        used, cut = 22.0, 0
        for ih in self._item_hs:
            if used + ih + (4.8 if cut else 0) > avail:
                break
            used += ih + (4.8 if cut else 0)
            cut += 1
        if cut < 1 or cut >= len(self.items):
            return None
        head = PracticeTier(self.tier, self.ref, self.items[:cut], 0,
                            self.start_num, self.continued, self.custom_title, self.custom_sub)
        tail = PracticeTier(self.tier, self.ref, self.items[cut:], 4,
                            self.start_num + cut, True, self.custom_title, self.custom_sub)
        return head, tail


class MispracticeCard(Flow):
    def __init__(self, num, title, work, prompts=None, space_before=7):
        self.num = num
        self.title = title
        if isinstance(work, (list, tuple)):
            if len(work) == 1:
                self.work = f"**Student's Working:**  {work[0]}"
            else:
                self.work = "\n".join(f"**Line {i+1}:**  {ln}" for i, ln in enumerate(work))
        else:
            self.work = f"**Student's Working:**  {work}"
        self.prompts = prompts or [
            "Identify the exact step where the mathematical error occurs.",
            "Explain clearly *why* that step is invalid.",
            "Write out a complete, correct solution.",
        ]
        self.space_before = space_before
        self.space_after = 4
        self.h = 0

    def wrap(self, w):
        pw = w - 24
        self._wp = Paragraph(inline(self.work).replace("\n", "<br/>"),
                             style("mpw", fontSize=9.1, leading=13.0, alignment=0))
        self._wh = self._wp.wrap(pw - 12, 1e6)[1] + 10
        self._pl = ListBlock(self.prompts, ordered=True, marker_colour=spec.TERRACOTTA,
                             space_before=2, space_after=0, style_name="panel", gap=2.0)
        self._ph = self._pl.wrap(pw)
        self.h = 19 + 6 + self._wh + 6 + self._ph + 10
        return self.h

    def draw(self, c, x, top, w):
        h = self.h
        c.saveState()
        c.setFillColor(spec.BLUSH)
        c.rect(x, top - h, w, h, stroke=0, fill=1)
        c.setFillColor(spec.TERRACOTTA)
        c.rect(x, top - 19, w, 19, stroke=0, fill=1)
        c.setStrokeColor(spec.BLUSH_EDGE)
        c.setLineWidth(0.55)
        c.rect(x, top - h, w, h, stroke=1, fill=0)
        c.restoreState()

        icons.draw_icon(c, "challenge", x + 11, top - 9.5, 3.8, spec.CREAM)
        hdr = f"SPOT THE MISTAKE {self.num}  \u00b7  {plain(self.title).upper()}"
        avail_hdr = w - 30.0
        h_sz, h_trk = 6.3, 1.2
        for csz, ctrk in ((6.3, 1.2), (6.1, 0.6), (5.7, 0.3), (5.3, 0.1)):
            if typeset.width(hdr, "Inter-Bold", csz, ctrk) <= avail_hdr:
                h_sz, h_trk = csz, ctrk
                break
        else:
            h_sz, h_trk = 5.3, 0.1
            words = hdr.split()
            while len(words) > 4 and typeset.width(" ".join(words) + "\u2026", "Inter-Bold", h_sz, h_trk) > avail_hdr:
                words.pop()
            hdr = " ".join(words) + "\u2026"
        typeset.draw(c, x + 21, top - 12.6, hdr, "Inter-Bold", h_sz, spec.CREAM, h_trk)

        y = top - 25
        pw = w - 24
        c.saveState()
        c.setFillColor(spec.PAPER)
        c.setStrokeColor(spec.BLUSH_EDGE)
        c.setLineWidth(0.45)
        c.roundRect(x + 12, y - self._wh, pw, self._wh, 3, stroke=1, fill=1)
        c.restoreState()
        self._wp.drawOn(c, x + 18, y - self._wh + 5)
        y -= self._wh + 6
        self._pl.draw(c, x + 12, y, pw)


class Diagram(Flow):
    def __init__(self, height, fn, caption=None, number=None, space_before=8,
                 space_after=5, width=None, args=(), kwargs=None):
        self.height = height
        self.fn = fn
        self.caption = caption
        self.number = number
        self.space_before = space_before
        self.space_after = space_after
        self.width = width
        self.args = args
        self.kwargs = kwargs or {}
        self.h = 0

    def wrap(self, w):
        self.iw = min(self.width or (w - 8), w)
        cap = 0
        self._cap = None
        if self.caption:
            self._cap = Paragraph(inline(self.caption),
                                  style("cap", fontName="Inter", fontSize=spec.SZ_CAPTION,
                                        leading=spec.LD_CAP, textColor=spec.INK_MUTE, alignment=0))
            self._capoff = (typeset.width(self.number.upper(), "Inter-Semi", 6.2, 1.2) + 8
                            if self.number else 0)
            cap = self._cap.wrap(max(60, w - self._capoff), 1e6)[1] + 9
        self.h = self.height + 8 + cap + 4
        return self.h

    def draw(self, c, x, top, w):
        c.saveState()
        c.setFillColor(spec.CREAM_SOFT)
        c.setStrokeColor(spec.RULE_SOFT)
        c.setLineWidth(0.45)
        c.roundRect(x, top - self.height - 8, w, self.height + 8, 3.5, stroke=1, fill=1)
        pth = c.beginPath()
        pth.rect(x + 1, top - self.height - 7.5, w - 2, self.height + 7)
        c.clipPath(pth, stroke=0, fill=0)
        ix = x + (w - self.iw) / 2.0
        self.fn(c, ix, top - self.height - 4, self.iw, self.height, *self.args, **self.kwargs)
        c.restoreState()
        if self._cap or self.number:
            cy = top - self.height - 17
            if self.number:
                label(c, x, cy, self.number, spec.GOLD_DEEP, 6.2, tracking=1.2)
            if self._cap:
                self._cap.drawOn(c, x + getattr(self, "_capoff", 0), cy + 5 - self._cap.height)


class Stage(Flow):
    keep_with_next = True
    keep_room = 72

    def __init__(self, num, name, note=None, branch="Number", space_before=13):
        self.num, self.name, self.note = num, name, note
        self.br = spec.BRANCHES.get(branch, spec.BRANCHES["Number"])
        self.space_before = space_before
        self.space_after = 3
        self.h = 0

    def wrap(self, w):
        h = 16
        self._note = None
        if self.note:
            self._note = Paragraph(inline(self.note), style(
                "stg", fontName="SourceSerifItalic", fontSize=8.6, leading=11.6,
                textColor=spec.INK_MUTE, alignment=0))
            h += self._note.wrap(w, 1e6)[1] + 3
        self.h = h
        return self.h

    def draw(self, c, x, top, w):
        tag = f"STAGE {self.num}  \u00b7  {self.name}"
        tw = typeset.width(tag, "Inter-Bold", 6.4, 1.55) + 14
        c.saveState()
        c.setFillColor(self.br["tint"])
        c.roundRect(x, top - 13, min(tw, w), 14, 2.5, stroke=0, fill=1)
        c.setStrokeColor(self.br["edge"])
        c.setLineWidth(0.5)
        if tw + 8 < w:
            c.line(x + tw + 8, top - 6, x + w, top - 6)
        c.restoreState()
        typeset.draw(c, x + 7, top - 8.5, tag, "Inter-Bold", 6.4, self.br["dark"], 1.55)
        if self._note:
            self._note.drawOn(c, x, top - 16 - self._note.height)
