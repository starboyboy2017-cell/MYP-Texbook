"""Font registration with full DejaVuSans mathematical Unicode fallback."""
import os
from fontTools.ttLib import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont as RLTTFont

FONT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fonts")

_REGISTERED = False
TEXT_CMAP = set()

FACES = {
    "Playfair": "pf-400-60.ttf",
    "Playfair-Med": "pf-500-60.ttf",
    "Playfair-Semi": "pf-600-60.ttf",
    "Playfair-Bold": "pf-700-60.ttf",
    "PlayfairItalic": "pfi-400-60.ttf",
    "PlayfairItalic-Med": "pfi-500-60.ttf",
    "PlayfairItalic-Bold": "pfi-400-60.ttf",
    "Playfair-Display": "pf-400-96.ttf",
    "Playfair-DisplayMed": "pf-500-96.ttf",
    "SourceSerif": "ss-400-17.ttf",
    "SourceSerif-Med": "ss-500-17.ttf",
    "SourceSerif-Semi": "ss-600-17.ttf",
    "SourceSerif-Bold": "ss-700-17.ttf",
    "SourceSerifItalic": "ssi-400-17.ttf",
    "SourceSerifItalic-Med": "ssi-400-17.ttf",
    "SourceSerifItalic-Semi": "ssi-600-17.ttf",
    "SourceSerifItalic-Bold": "ssi-700-17.ttf",
    "Inter": "in-400-14.ttf",
    "Inter-Med": "in-500-14.ttf",
    "Inter-Semi": "in-600-14.ttf",
    "Inter-Bold": "in-700-14.ttf",
    "Sym": "DejaVuSansFull.ttf",
}


def register():
    global _REGISTERED, TEXT_CMAP
    if _REGISTERED:
        return
    for name, fn in FACES.items():
        pdfmetrics.registerFont(RLTTFont(name, os.path.join(FONT_DIR, fn)))

    from reportlab.lib.fonts import addMapping
    addMapping("Playfair", 0, 0, "Playfair")
    addMapping("Playfair", 0, 1, "PlayfairItalic")
    addMapping("Playfair", 1, 0, "Playfair-Semi")
    addMapping("Playfair", 1, 1, "PlayfairItalic-Bold")
    addMapping("SourceSerif", 0, 0, "SourceSerif")
    addMapping("SourceSerif", 0, 1, "SourceSerifItalic")
    addMapping("SourceSerif", 1, 0, "SourceSerif-Semi")
    addMapping("SourceSerif", 1, 1, "SourceSerifItalic-Bold")
    addMapping("Inter", 0, 0, "Inter")
    addMapping("Inter", 0, 1, "Inter")
    addMapping("Inter", 1, 0, "Inter-Semi")
    addMapping("Inter", 1, 1, "Inter-Semi")

    pdfmetrics.registerFontFamily("SourceSerif", normal="SourceSerif", bold="SourceSerif-Semi",
                                  italic="SourceSerifItalic", boldItalic="SourceSerifItalic-Bold")
    pdfmetrics.registerFontFamily("Playfair", normal="Playfair", bold="Playfair-Semi",
                                  italic="PlayfairItalic", boldItalic="PlayfairItalic-Bold")
    pdfmetrics.registerFontFamily("Inter", normal="Inter", bold="Inter-Semi",
                                  italic="Inter", boldItalic="Inter-Semi")

    # Compute intersection cmap across common faces so markup.inline wraps any outside symbol in Sym
    cmaps = []
    for base_fn in ("ss-400-17.ttf", "ss-600-17.ttf", "ssi-400-17.ttf", "in-400-14.ttf", "in-600-14.ttf"):
        tt = TTFont(os.path.join(FONT_DIR, base_fn), lazy=False)
        cm = set()
        for t in tt["cmap"].tables:
            cm.update(t.cmap.keys())
        cmaps.append(cm)
    TEXT_CMAP = set.intersection(*cmaps)
    _REGISTERED = True
