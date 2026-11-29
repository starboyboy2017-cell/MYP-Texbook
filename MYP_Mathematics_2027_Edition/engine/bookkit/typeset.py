"""High quality text drawing with GPOS kerning, letterspacing & automatic Sym fallback."""
import os
from fontTools.ttLib import TTFont
from reportlab.pdfbase.pdfmetrics import stringWidth
from . import fonts

FONT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fonts")

_FACE_FILES = {
    "Playfair": "pf-400-60.ttf", "Playfair-Med": "pf-500-60.ttf",
    "Playfair-Semi": "pf-600-60.ttf", "Playfair-Bold": "pf-700-60.ttf",
    "Playfair-Display": "pf-400-96.ttf", "Playfair-DisplayMed": "pf-500-96.ttf",
    "PlayfairItalic": "pfi-400-60.ttf", "PlayfairItalic-Med": "pfi-500-60.ttf",
    "PlayfairItalic-Bold": "pfi-400-60.ttf",
    "SourceSerif": "ss-400-17.ttf", "SourceSerif-Med": "ss-500-17.ttf",
    "SourceSerif-Semi": "ss-600-17.ttf", "SourceSerif-Bold": "ss-700-17.ttf",
    "SourceSerifItalic": "ssi-400-17.ttf", "SourceSerifItalic-Bold": "ssi-700-17.ttf",
    "Inter": "in-400-14.ttf", "Inter-Med": "in-500-14.ttf",
    "Inter-Semi": "in-600-14.ttf", "Inter-Bold": "in-700-14.ttf",
    "Sym": "DejaVuSansFull.ttf",
}

_cache = {}


class Face:
    def __init__(self, path):
        f = TTFont(path, lazy=False)
        self.upem = f["head"].unitsPerEm
        self.cmap = {}
        for t in f["cmap"].tables:
            self.cmap.update(t.cmap)
        self.hmtx = f["hmtx"]
        self.kern = {}
        if "GPOS" in f:
            try:
                self._load_gpos(f["GPOS"].table)
            except Exception:
                pass

    def _load_gpos(self, gpos):
        for lookup in gpos.LookupList.Lookup:
            if lookup.LookupType == 2:
                for st in lookup.SubTable:
                    self._load_pair(st)
            elif lookup.LookupType == 9:
                for st in lookup.SubTable:
                    for sub in getattr(st, "ExtSubTable", []) or []:
                        self._load_pair(sub)

    def _load_pair(self, st):
        if st.Format == 1:
            cov = st.Coverage.glyphs
            for first, pset in zip(cov, st.PairSet):
                d = self.kern.setdefault(first, {})
                for pv in pset.PairValueRecord:
                    if pv.Value1 and getattr(pv.Value1, "XAdvance", 0):
                        d[pv.SecondGlyph] = pv.Value1.XAdvance
        elif st.Format == 2:
            cov = st.Coverage.glyphs
            c1 = st.ClassDef1.classDefs
            c2 = st.ClassDef2.classDefs
            recs = st.Class1Record
            for first in cov:
                a = c1.get(first, 0)
                if a >= len(recs):
                    continue
                d = self.kern.setdefault(first, {})
                for glyph in cov:
                    b = c2.get(glyph, 0)
                    if b >= len(recs[a].Class2Record):
                        continue
                    v = recs[a].Class2Record[b].Value1
                    if v and getattr(v, "XAdvance", 0):
                        d[glyph] = v.XAdvance

    def adv(self, ch):
        g = self.cmap.get(ord(ch))
        if g is None:
            return 0.56 * self.upem
        return self.hmtx[g][0]

    def kern_pts(self, a, b, size):
        ga = self.cmap.get(ord(a))
        gb = self.cmap.get(ord(b))
        if ga is None or gb is None:
            return 0.0
        d = self.kern.get(ga)
        return (d.get(gb, 0) / self.upem * size) if d else 0.0


def face(name):
    if name not in _cache:
        _cache[name] = Face(os.path.join(FONT_DIR, _FACE_FILES[name]))
    return _cache[name]


def width(text, name, size, tracking=0.0):
    fonts.register()
    text = str(text)
    try:
        f = face(name)
        sym_f = face("Sym")
    except KeyError:
        return stringWidth(text, name, size)
    w = 0.0
    prev = None
    for ch in text:
        if ord(ch) in f.cmap:
            if prev is not None:
                w += f.kern_pts(prev, ch, size)
            w += f.adv(ch) / f.upem * size + tracking
            prev = ch
        else:
            w += sym_f.adv(ch) / sym_f.upem * size + tracking
            prev = None
    return w - tracking if text else 0.0


def draw(c, x, y, text, name, size, colour, tracking=0.0, align="left"):
    fonts.register()
    text = str(text)
    if not text:
        return 0.0
    try:
        f = face(name)
        sym_f = face("Sym")
    except KeyError:
        f, sym_f = None, None
    w = width(text, name, size, tracking)
    if align == "right":
        x -= w
    elif align == "center":
        x -= w / 2.0

    c.saveState()
    c.setFillColor(colour)
    if f is None:
        c.setFont(name, size)
        c.drawString(x, y, text)
        c.restoreState()
        return w

    has_missing = any(ord(ch) not in f.cmap for ch in text)
    if not has_missing and not f.kern and abs(tracking) < 0.001:
        c.setFont(name, size)
        c.drawString(x, y, text)
        c.restoreState()
        return w

    cx = x
    prev = None
    for ch in text:
        if ord(ch) in f.cmap:
            if prev is not None:
                cx += f.kern_pts(prev, ch, size)
            c.setFont(name, size)
            c.drawString(cx, y, ch)
            cx += f.adv(ch) / f.upem * size + tracking
            prev = ch
        else:
            c.setFont("Sym", size * 0.92)
            c.drawString(cx, y, ch)
            cx += sym_f.adv(ch) / sym_f.upem * size + tracking
            prev = None
    c.restoreState()
    return w
