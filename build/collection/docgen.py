# -*- coding: utf-8 -*-
"""Platypus framework for the collection — page templates & shared flowables."""
import os, sys, math
from decimal import Decimal
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak, Table, TableStyle, KeepTogether, CondPageBreak
from reportlab.platypus.flowables import Flowable
from reportlab.graphics.shapes import Drawing
from reportlab.lib.colors import HexColor, white, Color
from svglib.svglib import svg2rlg

import theme
from theme import INK, TEAL, SUN, TERRA, CREAM, PARCH, FOREST, PAPER_LN, STONE, CREAM_L, LEVEL_DOM

PAGE_W, PAGE_H = A4
M = 42  # side margin in pt (~14.8mm)
TOP = 54
BOT = 40

# ---------------- styles ----------------
def S(name, **kw):
    base = dict(fontName="Serif", fontSize=10.5, leading=15, textColor=INK, alignment=TA_LEFT, spaceAfter=4)
    base.update(kw)
    return ParagraphStyle(name, **base)

ST = {
 "title": S("title", fontName="Sans-Bold", fontSize=26, leading=31, textColor=INK, spaceAfter=6),
 "h1": S("h1", fontName="Sans-Bold", fontSize=17, leading=22, textColor=INK, spaceBefore=6, spaceAfter=4),
 "h2": S("h2", fontName="Sans-Bold", fontSize=12.5, leading=17, textColor=TEAL, spaceBefore=6, spaceAfter=3),
 "en": S("en", fontName="Serif-Italic", fontSize=9.5, leading=13, textColor=STONE),
 "body": S("body"),
 "body-sm": S("body-sm", fontSize=9, leading=13),
 "mono": S("mono", fontName="Mono", fontSize=7, leading=9.5, textColor=STONE),
 "cell": S("cell", fontSize=9, leading=12),
 "cell-b": S("cell-b", fontName="Sans-Bold", fontSize=9, leading=12),
 "white": S("white", fontName="Sans-Bold", fontSize=10, leading=14, textColor=white),
}

def P(text, style="body"):
    return Paragraph(text, ST[style])

# ---------------- flowables ----------------
class AbacusFig(Flowable):
    """Embed a generated abacus SVG scaled to width (pt)."""
    def __init__(self, number, width, rods=17, title=None):
        super().__init__()
        self.number = number; self.width_pt = width
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/../../assets")
        import abacus as ab
        import tempfile
        svg = ab.abacus_svg(number, rods=rods, title=title)
        with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False, prefix="amm_ab_") as f:
            f.write(svg); self._tmp = f.name
        self.d = svg2rlg(self._tmp)
        aspect = self.d.height / self.d.width
        self.d.scale(width / self.d.width, width / self.d.width)
        self.width = width
        self.height = width * aspect

    def wrap(self, availWidth, availHeight):
        return (self.width, self.height)

    def draw(self):
        # svglib drawings are positioned with their origin at (0,0)
        from reportlab.graphics import renderPDF
        renderPDF.draw(self.d, self.canv, 0, 0)

class HRule(Flowable):
    def __init__(self, width, color=INK, thick=1, pad=4):
        super().__init__(); self.width=width; self.color=color; self.thick=thick; self.pad=pad; self.height = thick + 2*pad
    def draw(self):
        self.canv.setStrokeColor(self.color); self.canv.setLineWidth(self.thick)
        self.canv.line(0, self.pad, self.width, self.pad)

class WritingLines(Flowable):
    def __init__(self, width, n=4, gap=18):
        super().__init__(); self.width=width; self.n=n; self.gap=gap; self.height = n*gap+6
    def draw(self):
        c = self.canv; c.setStrokeColor(PAPER_LN); c.setLineWidth(0.6)
        y = self.height - 6
        for _ in range(self.n):
            c.line(2, y, self.width-2, y); y -= self.gap

class Tag(Flowable):
    """Small rounded tag label."""
    def __init__(self, text, fill, textcol=white, padx=7, size=8):
        super().__init__(); self.text=text; self.fill=HexColor(fill) if isinstance(fill,str) else fill; self.textcol=textcol; self.size=size; self.padx=padx
        self.width = None; self.height = 16
    def wrap(self, availWidth, availHeight):
        from reportlab.pdfbase.pdfmetrics import stringWidth
        self.width = stringWidth(self.text, "Sans-Bold", self.size) + 2*self.padx
        return (self.width, self.height)
    def draw(self):
        c = self.canv
        c.setFillColor(self.fill); c.roundRect(0, 1, self.width, self.height-2, 8, fill=1, stroke=0)
        tcol = self.textcol if isinstance(self.textcol, Color) else HexColor(self.textcol)
        c.setFillColor(tcol)
        c.setFont("Sans-Bold", self.size); c.drawString(self.padx, 6, self.text)

def colored_box(text_flowables, bg, border, width, radius=9):
    t = Table([[text_flowables]], colWidths=[width])
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,-1), bg),
        ("BOX",(0,0),(-1,-1), 1.1, border),
        ("ROUNDEDCORNERS",[radius,radius,radius,radius]),
        ("LEFTPADDING",(0,0),(-1,-1),12),("RIGHTPADDING",(0,0),(-1,-1),12),
        ("TOPPADDING",(0,0),(-1,-1),8),("BOTTOMPADDING",(0,0),(-1,-1),8),
    ]))
    return t

def palier_bar(text, fill, width, textcol=INK):
    t = Table([[Paragraph(f"<b>{text}</b>", S("pb", fontName="Sans-Bold", fontSize=9.5, leading=13, textColor=textcol))]], colWidths=[width])
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,-1), HexColor(fill)),
        ("LEFTPADDING",(0,0),(-1,-1),10),("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3),
    ]))
    return t

# ---------------- header / footer ----------------
class BodyTemplate(PageTemplate):
    pass

def make_body_template(doc, level_label_fr, level_label_en, accent, book_title_fr):
    frame = Frame(M, BOT, PAGE_W - 2*M, PAGE_H - TOP - BOT, id="f", leftPadding=0, rightPadding=0, topPadding=4, bottomPadding=0)
    def on_page(canv, doc):
        canv.saveState()
        # header
        canv.setStrokeColor(INK); canv.setLineWidth(0.9)
        canv.line(M, PAGE_H - 40, PAGE_W - M, PAGE_H - 40)
        canv.setFillColor(INK); canv.setFont("Sans-Bold", 7.2)
        canv.drawString(M, PAGE_H - 31, level_label_fr)
        canv.setFont("Sans", 6.6)
        canv.drawRightString(PAGE_W - M, PAGE_H - 31, "ABACUS MENTAL MATH · ABACUS MENTAL MATH CENTER OF BENIN")
        # dominant-color eyelet
        canv.setFillColor(HexColor(accent))
        canv.circle(PAGE_W - M - 232, PAGE_H - 28.4, 4, fill=1, stroke=0)
        # footer
        canv.setStrokeColor(INK); canv.setLineWidth(0.7)
        canv.line(M, 33, PAGE_W - M, 33)
        canv.setFillColor(INK); canv.setFont("Serif-Italic", 7)
        canv.drawString(M, 21, book_title_fr)
        canv.setFont("Sans-Bold", 9)
        canv.drawRightString(PAGE_W - M, 20, str(doc.page))
        canv.restoreState()
    return PageTemplate(id="body", frames=[frame], onPage=on_page)

def make_plain_template(doc):
    frame = Frame(0, 0, PAGE_W, PAGE_H, id="f2", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    return PageTemplate(id="plain", frames=[frame], onPage=lambda c,d: None)

class AMMDoc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        super().__init__(filename, pagesize=A4, leftMargin=M, rightMargin=M, topMargin=TOP, bottomMargin=BOT, title=kw.get("title"), author="Moukoddim SADIKOU", subject="Abacus Mental Math")
