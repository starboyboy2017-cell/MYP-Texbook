"""Book container with branch colour thumb-tabs, running heads, and folios."""
from reportlab.pdfgen import canvas as rl_canvas
from . import spec, typeset, icons
from .markup import plain
from .flow import Frame

ROMAN = ["", "i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x", "xi",
         "xii", "xiii", "xiv", "xv", "xvi", "xvii", "xviii", "xix", "xx",
         "xxi", "xxii", "xxiii", "xxiv"]


def _head_plain(text):
    """Plain-text cleanup for running heads: NO chapter-reference rewriting."""
    from bookkit.markup import _clean_latex
    import re as _re
    s = _clean_latex(str(text))
    s = s.replace("---", "\u2014").replace("--", "\u2013").replace("...", "\u2026")
    s = _re.sub(r"\^\{([^{}]*)\}", lambda m: m.group(1), s)
    s = _re.sub(r"`([^`]*)`", r"\1", s)
    s = _re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = _re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"\1", s)
    return s


class Book:
    def __init__(self, path, title="", author="", subject=""):
        from . import fonts
        fonts.register()
        self.c = rl_canvas.Canvas(path, pagesize=(spec.PAGE_W, spec.PAGE_H),
                                  initialFontName="SourceSerif", initialFontSize=10)
        self.canvas = self.c
        self.c.setTitle(title or spec.BOOK_TITLE)
        self.c.setAuthor(author or spec.BOOK_AUTHOR)
        self.c.setSubject(subject or spec.BOOK_SUBTITLE)
        self.c.setCreator(f"{spec.BOOK_TITLE} - {spec.BOOK_EDITION} ({spec.BOOK_AUTHOR})")
        self.pages = 0
        self.numbering = "roman"
        self.arabic_start = 0
        self.branch_name = "Number"
        self.part_label = ""
        self.chapter_label = ""
        self.frames = []
        self.margin_frame = None
        self.full_width = spec.TEXT_W
        self.main_w = spec.TEXT_W
        self.page_label = ""
        self.page_empty = False
        self.labels = {}
        self.suppress_marks = False
        self.toc_links = []
        self.c._toc_links = self.toc_links

    def start_frontmatter(self):
        self.numbering = "roman"

    def start_mainmatter(self):
        self.start_body()

    def start_body(self):
        self.numbering = "arabic"
        self.arabic_start = self.pages + 1

    def label_for(self, physical=None):
        p = physical if physical is not None else self.pages
        if self.numbering == "arabic":
            return str(p - self.arabic_start + 1)
        return ROMAN[p] if p < len(ROMAN) else str(p)

    def _margins(self):
        if self.pages % 2 == 1:
            return spec.MARGIN_INNER, spec.MARGIN_OUTER
        return spec.MARGIN_OUTER, spec.MARGIN_INNER

    def apply_layout(self, template):
        self.template = template
        left = self.left
        top = spec.PAGE_H - spec.MARGIN_TOP
        bottom = spec.MARGIN_BOTTOM
        h = top - bottom
        self.margin_frame = None
        if template in ("wide", "plain", "body", "body1"):
            self.full_width = spec.TEXT_W
            self.main_w = spec.TEXT_W
            self.frames = [Frame(left, bottom, spec.TEXT_W, h, 0)]
        else:
            self.frames = []
        return self

    def new_page(self, template="wide"):
        if self.pages:
            self.c.showPage()
        self.pages += 1
        self.page_empty = True
        self.page_label = self.label_for()
        self.labels[self.pages] = self.page_label
        left, right = self._margins()
        self.left, self.right = left, right
        top = spec.PAGE_H - spec.MARGIN_TOP
        bottom = spec.MARGIN_BOTTOM
        h = top - bottom
        self.template = template
        self.margin_frame = None

        if template in ("wide", "body", "body1"):
            self.full_width = spec.TEXT_W
            self.main_w = spec.TEXT_W
            self.frames = [Frame(left, bottom, spec.TEXT_W, h, 0)]
            self._running_head()
        elif template == "plain":
            self.full_width = spec.TEXT_W
            self.main_w = spec.TEXT_W
            self.frames = [Frame(left, bottom, spec.TEXT_W, h, 0)]
        else:
            self.frames = []
        return self

    def _running_head(self):
        if self.suppress_marks:
            return
        c = self.c
        br = spec.BRANCHES.get(self.branch_name, spec.BRANCHES["Number"])
        base = spec.HEAD_TEXT_Y
        c.saveState()
        # Outer-edge branch thumb tab
        recto = self.pages % 2 == 1
        tab_x = spec.PAGE_W - 10 if recto else 0
        c.setFillColor(br["dark"])
        c.rect(tab_x, base - 7, 10, 18, stroke=0, fill=1)

        left_used = 0.0
        right_w = 0.0
        # NOTE: the running head shows an ALREADY-renumbered label, so it must bypass the
        # chapter-reference rewriter (plain() would map chapter 11 back to authored 6).
        ch_txt = _head_plain(self.chapter_label) if self.chapter_label else ""
        if ch_txt:
            # right-hand chapter label: size it first so the left label can never collide
            avail = max(150.0, spec.TEXT_W * 0.56)
            ch_sz = 7.6
            for cand_sz in (7.6, 7.0, 6.4, 5.9, 5.4, 5.0, 4.6):
                if c.stringWidth(ch_txt, "SourceSerifItalic", cand_sz) <= avail:
                    ch_sz = cand_sz
                    break
            else:
                ch_sz = 4.6
            # hard-truncate with an ellipsis if even the smallest size overflows
            if c.stringWidth(ch_txt, "SourceSerifItalic", ch_sz) > avail:
                while ch_txt and c.stringWidth(ch_txt + "\u2026", "SourceSerifItalic", ch_sz) > avail:
                    ch_txt = ch_txt[:-1]
                ch_txt = ch_txt.rstrip(" ,;:\u00b7") + "\u2026"
            right_w = c.stringWidth(ch_txt, "SourceSerifItalic", ch_sz) + 12.0
        if self.part_label:
            p_str = _head_plain(self.part_label).upper()
            p_avail = max(70.0, spec.TEXT_W - right_w - 18.0)
            p_sz, p_trk = 6.3, 1.45
            for cand_sz, cand_trk in ((6.3, 1.45), (5.8, 1.1), (5.3, 0.8), (4.9, 0.5)):
                if typeset.width(p_str, "Inter-Semi", cand_sz, cand_trk) <= p_avail:
                    p_sz, p_trk = cand_sz, cand_trk
                    break
            if typeset.width(p_str, "Inter-Semi", p_sz, p_trk) > p_avail:
                while p_str and typeset.width(p_str + "\u2026", "Inter-Semi", p_sz, p_trk) > p_avail:
                    p_str = p_str[:-1]
                p_str = p_str.rstrip(" ,;:\u00b7") + "\u2026"
            icons.draw_icon(c, br["icon"], self.left + 4.5, base + 2.4, 3.8, br["dark"])
            typeset.draw(c, self.left + 13, base, p_str, "Inter-Semi", p_sz, br["dark"], p_trk)
            left_used = 18.0 + typeset.width(p_str, "Inter-Semi", p_sz, p_trk)
        if ch_txt:
            typeset.draw(c, spec.PAGE_W - self.right, base, ch_txt,
                         "SourceSerifItalic", ch_sz, spec.INK_MUTE, 0, "right")
        c.setStrokeColor(br["edge"])
        c.setLineWidth(0.55)
        c.line(self.left, spec.HEAD_RULE_Y + 3, spec.PAGE_W - self.right, spec.HEAD_RULE_Y + 3)
        c.restoreState()
        self._folio(br)

    def _folio(self, br):
        c = self.c
        recto = self.pages % 2 == 1
        foot_txt = f"{spec.BOOK_TITLE.upper()}  \u00b7  {spec.BOOK_EDITION.upper()}  \u00b7  {spec.BOOK_AUTHOR.upper()}"
        c.saveState()
        if recto:
            typeset.draw(c, spec.PAGE_W - self.right, spec.FOLIO_Y, self.page_label,
                         "Inter-Semi", 8.0, br["dark"], 0, "right")
            typeset.draw(c, self.left, spec.FOLIO_Y, foot_txt, "Inter", 6.2, spec.INK_MUTE, 1.15)
        else:
            typeset.draw(c, self.left, spec.FOLIO_Y, self.page_label,
                         "Inter-Semi", 8.0, br["dark"], 0)
            typeset.draw(c, spec.PAGE_W - self.right, spec.FOLIO_Y, foot_txt,
                         "Inter", 6.2, spec.INK_MUTE, 1.15, "right")
        c.setStrokeColor(spec.RULE_SOFT)
        c.setLineWidth(0.5)
        c.line(self.left, spec.FOLIO_Y + 11, spec.PAGE_W - self.right, spec.FOLIO_Y + 11)
        c.restoreState()

    def save(self):
        self.c.showPage()
        self.c.save()
        return self.pages


class Registry:
    def __init__(self, bk=None):
        self.bk = bk
        self.entries = []
        self.phys_pages = []

    def record(self, kind, ch, title, page_label, branch="Number", phys_page=None):
        self.entries.append((kind, ch, title, page_label, branch))
        if phys_page is None:
            phys_page = self.bk.pages if self.bk is not None else 1
        self.phys_pages.append(phys_page)

    @property
    def entries_with_phys(self):
        return [(*e, pp) for e, pp in zip(self.entries, self.phys_pages)]

