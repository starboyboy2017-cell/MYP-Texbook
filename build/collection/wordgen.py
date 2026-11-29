# -*- coding: utf-8 -*-
"""Minimal Word (.docx) helpers for the Abacus Mental Math collection."""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

INK = "22303A"; TEAL = "155E75"; STONE = "8A8A7A"; PARCH = "EDE6D6"; GOLD = "C9A227"; CREAM = "FBF7EF"

def on_band(dom):
    """Return 'FFFFFF' or INK, whichever contrasts better with dominant colour dom (hex without #)."""
    def lum(h):
        h = h.lstrip("#").lstrip("#")
        vals = []
        for i in (0, 2, 4):
            v = int(h[i:i+2], 16) / 255.0
            vals.append(v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4)
        return 0.2126 * vals[0] + 0.7152 * vals[1] + 0.0722 * vals[2]
    def ratio(l1, l2):
        hi, lo = max(l1, l2), min(l1, l2)
        return (hi + 0.05) / (lo + 0.05)
    band_l = lum(dom)
    return "FFFFFF" if ratio(band_l, 1.0) > ratio(band_l, lum(INK)) else INK

def _rgb(hexstr):
    return RGBColor.from_string(hexstr)

def shade(cell, hexfill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = tcPr.find(qn('w:shd'))
    if shd is None:
        shd = OxmlElement('w:shd')
        tcPr.append(shd)
    shd.set(qn('w:fill'), hexfill)
    shd.set(qn('w:val'), 'clear')

def set_col_widths(table, widths_cm):
    table.autofit = False
    table.layout_columns if hasattr(table, "layout_columns") else None
    grid = table._tbl.find(qn('w:tblGrid'))
    for gc, w in zip(grid.findall(qn('w:gridCol')), widths_cm):
        gc.set(qn('w:w'), str(int(Cm(w).twips)))
    for row in table.rows:
        for i, cell in enumerate(row.cells):
            if i < len(widths_cm):
                cell.width = Cm(widths_cm[i])

def set_cell_margins(cell, top=60, bottom=60, left=80, right=80):
    tcPr = cell._tc.get_or_add_tcPr()
    mar = OxmlElement('w:tcMar')
    for tag, val in (('top', top), ('bottom', bottom), ('start', left), ('end', right)):
        el = OxmlElement(f'w:{tag}')
        el.set(qn('w:w'), str(val)); el.set(qn('w:type'), 'dxa')
        mar.append(el)
    tcPr.append(mar)

def add_field_run(paragraph, fieldcode):
    fld = OxmlElement('w:fldSimple')
    fld.set(qn('w:instr'), fieldcode)
    r = OxmlElement('w:r')
    t = OxmlElement('w:t')
    t.text = "1"
    r.append(t)
    fld.append(r)
    paragraph._p.append(fld)

def new_doc():
    doc = Document()
    sec = doc.sections[0]
    sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
    sec.top_margin, sec.bottom_margin = Cm(1.8), Cm(1.6)
    sec.left_margin, sec.right_margin = Cm(1.8), Cm(1.8)
    st = doc.styles['Normal']
    st.font.name = 'Georgia'; st.font.size = Pt(9.5); st.font.color.rgb = _rgb(INK)
    st.paragraph_format.space_after = Pt(5); st.paragraph_format.space_before = Pt(0)
    def mk(name, size, bold, color, before, after, italic=False, mono=False, caps=False):
        s = doc.styles[name]
        s.font.name = 'Consolas' if mono else ('Georgia' if not bold else 'Georgia')
        s.font.size = Pt(size); s.font.bold = bold; s.font.italic = italic
        s.font.color.rgb = _rgb(color)
        if caps:
            s.font.all_caps = True
        s.paragraph_format.space_before = Pt(before); s.paragraph_format.space_after = Pt(after)
        s.paragraph_format.line_spacing = 1.12
        return s
    mk('Title', 26, True, INK, 2, 6)
    mk('Heading 1', 17, True, INK, 14, 6)
    mk('Heading 2', 12.5, True, TEAL, 10, 4)
    mk('Heading 3', 10.5, True, INK, 8, 3)
    mk('Heading 4', 9.5, True, TEAL, 6, 2)
    for nm, sz, col in [('Intense Quote', 8, STONE)]:
        pass
    # custom small-caps caption style
    from docx.styles.style import ParagraphStyle
    from docx.enum.style import WD_STYLE_TYPE
    small = doc.styles.add_style('AMM small', WD_STYLE_TYPE.PARAGRAPH)
    small.font.name = 'Georgia'; small.font.size = Pt(7.5); small.font.italic = True
    small.font.color.rgb = _rgb(STONE); small.paragraph_format.space_after = Pt(4)
    mono = doc.styles.add_style('AMM mono', WD_STYLE_TYPE.PARAGRAPH)
    mono.font.name = 'Consolas'; mono.font.size = Pt(7.0); mono.font.color.rgb = _rgb(STONE)
    mono.paragraph_format.space_after = Pt(2)
    return doc

def add_footer_page(doc, left_text):
    sec = doc.sections[0]
    p = sec.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r1 = p.add_run(left_text + "  —  ")
    r1.font.size = Pt(7); r1.font.color.rgb = _rgb(STONE); r1.font.name = 'Georgia'
    add_field_run(p, "PAGE")

def h1(doc, text): doc.add_paragraph(text, style='Heading 1')
def h2(doc, text): doc.add_paragraph(text, style='Heading 2')
def h3(doc, text): doc.add_paragraph(text, style='Heading 3')
def h4(doc, text): doc.add_paragraph(text, style='Heading 4')
def body(doc, text): doc.add_paragraph(text)
def small(doc, text): doc.add_paragraph(text, style='AMM small')
def mono(doc, text): doc.add_paragraph(text, style='AMM mono')
def bilingual(doc, fr, en):
    doc.add_paragraph(fr)
    small(doc, en)

def hrule(doc, thick=True):
    p = doc.add_paragraph()
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    el = OxmlElement('w:bottom')
    el.set(qn('w:val'), 'single'); el.set(qn('w:sz'), '10' if thick else '4')
    el.set(qn('w:space'), '1'); el.set(qn('w:color'), 'C9C0AC')
    pBdr.append(el); pPr.append(pBdr)
    p.paragraph_format.space_after = Pt(6)

def band(doc, text, fill, text_color, size=13, bold=True, before=2, after=2):
    t = doc.add_table(rows=1, cols=1)
    cell = t.cell(0, 0)
    shade(cell, fill); set_cell_margins(cell, top=120, bottom=120, left=160, right=160)
    set_col_widths(t, [17.4])
    p = cell.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.font.name = 'Georgia'; r.font.bold = bold; r.font.size = Pt(size); r.font.color.rgb = _rgb(text_color)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def col_table(doc, rows, widths, header_bg=None, size=9):
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            cell = t.cell(ri, ci)
            set_cell_margins(cell, top=40, bottom=40, left=70, right=70)
            p = cell.paragraphs[0]
            r = p.add_run(str(val))
            r.font.size = Pt(size); r.font.name = 'Georgia'
            r.font.color.rgb = _rgb(INK)
            if header_bg and ri == 0:
                shade(cell, header_bg); r.font.bold = True
    set_col_widths(t, widths)
    return t

def exercise_block(doc, items, kg=False):
    """items with id/stimulus; tier labels preserved via groups."""
    for tier, label in [("E", "E — Échauffement · Warm-up"), ("C", "C — Entraînement · Core"), ("D", "D — Défi · Challenge")]:
        grp = [it for it in items if it.get("palier") == tier]
        if not grp:
            continue
        band(doc, label, PARCH, INK, size=9)
        cols = 1 if kg else 2
        rows = []
        for i in range(0, len(grp), cols):
            row = []
            for it in grp[i:i+cols]:
                row.append(f"{it['id']}   {it['stimulus']}  =  __________")
            while len(row) < cols:
                row.append("")
            rows.append(row)
        col_table(doc, rows, [17.4/cols]*cols, size=8.5)
