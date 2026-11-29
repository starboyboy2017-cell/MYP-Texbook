"""Export recorded Chapter & Back-Matter AST to a richly styled Microsoft Word (.docx) edition."""
import io
import re
import importlib
import fitz
from PIL import Image
from reportlab.pdfgen import canvas as rl_canvas
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

from . import spec, fonts
from .markup import plain

_PNG_CACHE = {}


def _rgb(rl_color):
    return RGBColor(
        int(round(rl_color.red * 255)),
        int(round(rl_color.green * 255)),
        int(round(rl_color.blue * 255)),
    )


def _hex(rl_color):
    return "{:02X}{:02X}{:02X}".format(
        int(round(rl_color.red * 255)),
        int(round(rl_color.green * 255)),
        int(round(rl_color.blue * 255)),
    )


def _shade_cell(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))


def _cell_margins(cell, top=80, bottom=80, left=120, right=120):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def _table_borders(tbl, border_hex="D8D3C6"):
    tblPr = tbl._tbl.tblPr
    tblPr.append(parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
        f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="{border_hex}"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
        f'<w:left w:val="none"/><w:right w:val="none"/><w:insideV w:val="none"/>'
        f'</w:tblBorders>'
    ))


def _render_diag_png(fn, width_pt, height_pt, args=(), kwargs=None, dpi=135):
    kwargs = kwargs or {}
    key = (id(fn), round(width_pt, 1), round(height_pt, 1), repr(args), repr(sorted(kwargs.items())))
    if key in _PNG_CACHE:
        return _PNG_CACHE[key]
    fonts.register()
    buf = io.BytesIO()
    c = rl_canvas.Canvas(buf, pagesize=(width_pt, height_pt))
    c.setFillColor(spec.PAPER)
    c.rect(0, 0, width_pt, height_pt, stroke=0, fill=1)
    fn(c, 0, 0, width_pt, height_pt, *args, **kwargs)
    c.showPage()
    c.save()
    doc = fitz.open(stream=buf.getvalue(), filetype="pdf")
    pix = doc[0].get_pixmap(dpi=dpi, alpha=False)
    img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
    q_img = img.quantize(colors=32, method=Image.Quantize.MEDIANCUT)
    out = io.BytesIO()
    q_img.save(out, format="PNG", optimize=True)
    doc.close()
    png_bytes = out.getvalue()
    _PNG_CACHE[key] = png_bytes
    return png_bytes


_TOKEN_RE = re.compile(
    r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`|\^[0-9A-Za-z+\-()]+|\^\{[^}]+\}|_[0-9A-Za-z+\-()]+|_\{[^}]+\})"
)


def _clean_math_token(tok):
    # Clean stray braces inside math chunks while keeping clean Unicode symbols
    s = tok[1:-1]
    out = []
    i = 0
    while i < len(s):
        if s[i] in ("^", "_"):
            op = s[i]
            i += 1
            if i < len(s) and s[i] == "{":
                j = s.find("}", i + 1)
                grp = s[i + 1:j] if j != -1 else s[i + 1:]
                i = (j + 1) if j != -1 else len(s)
            elif i < len(s):
                grp = s[i]
                i += 1
            else:
                grp = ""
            out.append((op, grp))
        else:
            j = i
            while j < len(s) and s[j] not in ("^", "_"):
                j += 1
            out.append(("txt", s[i:j]))
            i = j
    return out


def _add_rich_runs(p, text, base_size=10.0, base_color=None, bold_default=False, italic_default=False):
    if text is None:
        return
    if base_color is None:
        base_color = _rgb(spec.INK)
    parts = _TOKEN_RE.split(str(text))
    for tok in parts:
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**") and len(tok) > 4:
            _add_rich_runs(p, tok[2:-2], base_size=base_size, base_color=base_color,
                           bold_default=True, italic_default=italic_default)
        elif tok.startswith("*") and tok.endswith("*") and len(tok) > 2:
            _add_rich_runs(p, tok[1:-1], base_size=base_size, base_color=base_color,
                           bold_default=bold_default, italic_default=True)
        elif tok.startswith("`") and tok.endswith("`"):
            for kind, chunk in _clean_math_token(tok):
                if not chunk:
                    continue
                r = p.add_run(chunk)
                r.bold = bold_default
                r.italic = italic_default
                r.font.name = "Cambria Math"
                r.font.size = Pt(base_size)
                r.font.color.rgb = _rgb(spec.GREEN)
                if kind == "^":
                    r.font.superscript = True
                elif kind == "_":
                    r.font.subscript = True
        elif tok.startswith("^"):
            val = tok[2:-1] if tok.startswith("^{") else tok[1:]
            r = p.add_run(val)
            r.bold = bold_default
            r.italic = italic_default
            r.font.superscript = True
            r.font.name = "Source Serif 4"
            r.font.size = Pt(base_size)
            r.font.color.rgb = base_color
        elif tok.startswith("_"):
            val = tok[2:-1] if tok.startswith("_{") else tok[1:]
            r = p.add_run(val)
            r.bold = bold_default
            r.italic = italic_default
            r.font.subscript = True
            r.font.name = "Source Serif 4"
            r.font.size = Pt(base_size)
            r.font.color.rgb = base_color
        else:
            clean_tok = tok.replace("**", "").replace("`", "")
            r = p.add_run(clean_tok)
            r.bold = bold_default
            r.italic = italic_default
            r.font.name = "Source Serif 4"
            r.font.size = Pt(base_size)
            r.font.color.rgb = base_color


def _add_callout_box(doc, label, title, body_text=None, items=None, ordered=False,
                     accent_color=None, fill_hex="F4F7F5"):
    if accent_color is None:
        accent_color = spec.GREEN
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    _shade_cell(cell, fill_hex)
    _cell_margins(cell, top=100, bottom=100, left=160, right=140)
    acc_hex = _hex(accent_color)
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{acc_hex}"/>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="E2DDD2"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="E2DDD2"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="E2DDD2"/>'
        f'</w:tcBorders>'
    ))
    p0 = cell.paragraphs[0]
    p0.paragraph_format.space_before = Pt(0)
    p0.paragraph_format.space_after = Pt(2)
    r_lbl = p0.add_run(plain(label).upper())
    r_lbl.bold = True
    r_lbl.font.name = "Inter"
    r_lbl.font.size = Pt(7.5)
    r_lbl.font.color.rgb = _rgb(accent_color)
    if title:
        r_sep = p0.add_run("   \u2014   ")
        r_sep.font.size = Pt(8.5)
        _add_rich_runs(p0, title, base_size=9.8, base_color=_rgb(spec.INK), bold_default=True)
    if body_text:
        pb = cell.add_paragraph()
        pb.paragraph_format.space_before = Pt(2)
        pb.paragraph_format.space_after = Pt(2)
        _add_rich_runs(pb, body_text, base_size=9.5)
    if items:
        for idx, it in enumerate(items, start=1):
            pi = cell.add_paragraph()
            pi.paragraph_format.space_before = Pt(1)
            pi.paragraph_format.space_after = Pt(1.5)
            pi.paragraph_format.left_indent = Inches(0.18)
            prefix = f"{idx}. " if ordered else "\u2022 "
            rp = pi.add_run(prefix)
            rp.bold = True
            rp.font.name = "Inter"
            rp.font.size = Pt(9.0)
            rp.font.color.rgb = _rgb(accent_color)
            _add_rich_runs(pi, it, base_size=9.4)
    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(3)


def _add_data_table(doc, head, rows, caption=None, number=None, accent=None):
    if accent is None:
        accent = spec.GREEN
    if caption:
        pc = doc.add_paragraph()
        pc.paragraph_format.space_before = Pt(4)
        pc.paragraph_format.space_after = Pt(2)
        if number:
            rn = pc.add_run(f"{number}  ")
            rn.bold = True
            rn.font.name = "Inter"
            rn.font.size = Pt(8.5)
            rn.font.color.rgb = _rgb(accent)
        _add_rich_runs(pc, caption, base_size=8.8, base_color=_rgb(spec.INK_SOFT))
    ncols = max(len(head), max((len(r) for r in rows), default=1))
    tbl = doc.add_table(rows=1 + len(rows), cols=ncols)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    _table_borders(tbl)
    acc_hex = _hex(accent)
    for j in range(ncols):
        c = tbl.cell(0, j)
        _shade_cell(c, acc_hex)
        _cell_margins(c, top=65, bottom=65, left=95, right=95)
        p = c.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        txt = head[j] if j < len(head) else ""
        _add_rich_runs(p, txt, base_size=8.6, base_color=RGBColor(255, 255, 255), bold_default=True)
    for i, r in enumerate(rows):
        bg = "FFFFFF" if i % 2 == 0 else "F7F5EE"
        for j in range(ncols):
            c = tbl.cell(i + 1, j)
            _shade_cell(c, bg)
            _cell_margins(c, top=55, bottom=55, left=95, right=95)
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            val = r[j] if j < len(r) else ""
            _add_rich_runs(p, str(val), base_size=8.6, bold_default=(j == 0))
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(3)


def _render_question_list(doc, tier_label, questions, accent):
    ph = doc.add_paragraph()
    ph.paragraph_format.space_before = Pt(6)
    ph.paragraph_format.space_after = Pt(2)
    rt = ph.add_run(plain(tier_label).upper())
    rt.bold = True
    rt.font.name = "Inter"
    rt.font.size = Pt(9.2)
    rt.font.color.rgb = _rgb(accent)

    for idx, qitem in enumerate(questions, start=1):
        if isinstance(qitem, str):
            qtext, dfn, dh, dw, dargs, dkw, tdata, marks = qitem, None, 60, None, (), {}, None, None
        else:
            qtext = qitem["q"]
            dfn = qitem.get("diag_fn")
            dh = qitem.get("diag_h", 60)
            dw = qitem.get("diag_w")
            dargs = qitem.get("diag_args", ())
            dkw = qitem.get("diag_kwargs", {})
            tdata = qitem.get("table_data")
            marks = qitem.get("marks")
        pq = doc.add_paragraph()
        pq.paragraph_format.left_indent = Inches(0.22)
        pq.paragraph_format.space_before = Pt(2)
        pq.paragraph_format.space_after = Pt(2)
        rn = pq.add_run(f"{idx}. ")
        rn.bold = True
        rn.font.name = "Inter"
        rn.font.size = Pt(9.5)
        rn.font.color.rgb = _rgb(accent)
        _add_rich_runs(pq, qtext, base_size=9.6)
        if marks is not None:
            rm = pq.add_run(f"   [{marks} mark{'s' if marks != 1 else ''}]")
            rm.bold = True
            rm.font.name = "Inter"
            rm.font.size = Pt(8.5)
            rm.font.color.rgb = _rgb(spec.GOLD_DEEP)
        if dfn is not None:
            w_pt = dw if dw else 360
            png = _render_diag_png(dfn, w_pt, dh, args=dargs, kwargs=dkw)
            pi = doc.add_paragraph()
            pi.paragraph_format.left_indent = Inches(0.30)
            pi.paragraph_format.space_after = Pt(3)
            pi.add_run().add_picture(io.BytesIO(png), width=Inches(min(4.7, w_pt / 72.0)))
        if tdata is not None:
            th, tr = tdata
            _add_data_table(doc, th, tr, accent=accent)


def export_docx(docx_path, chapter_ast, chapter_modules, extras_mod=None):
    _PNG_CACHE.clear()
    doc = docx.Document()
    for s in doc.sections:
        s.page_width = Inches(8.27)
        s.page_height = Inches(11.69)
        s.top_margin = Inches(0.75)
        s.bottom_margin = Inches(0.75)
        s.left_margin = Inches(0.82)
        s.right_margin = Inches(0.82)

    normal = doc.styles["Normal"]
    normal.font.name = "Source Serif 4"
    normal.font.size = Pt(10.0)
    normal.font.color.rgb = _rgb(spec.INK)

    # Cover / Title Page
    pt = doc.add_paragraph()
    pt.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pt.paragraph_format.space_before = Pt(48)
    rk = pt.add_run(f"INTERNATIONAL BACCALAUREATE  \u00b7  MYP LEVEL {spec.BOOK_LEVEL}\n")
    rk.bold = True
    rk.font.name = "Inter"
    rk.font.size = Pt(9.5)
    rk.font.color.rgb = _rgb(spec.GOLD_DEEP)

    rt = pt.add_run(f"\n{spec.BOOK_TITLE}\n")
    rt.bold = True
    rt.font.name = "Playfair Display"
    rt.font.size = Pt(34)
    rt.font.color.rgb = _rgb(spec.GREEN)

    rsub = pt.add_run(f"Student Coursebook  \u00b7  {spec.BOOK_EDITION}\n")
    rsub.font.name = "Playfair Display"
    rsub.font.size = Pt(15)
    rsub.font.color.rgb = _rgb(spec.GREEN_MID)

    ra = pt.add_run(f"\n{spec.BOOK_AUTHOR}\n")
    ra.bold = True
    ra.font.name = "Playfair Display"
    ra.font.size = Pt(16)
    ra.font.color.rgb = _rgb(spec.INK)

    doc.add_page_break()

    # Copyright
    pc = doc.add_paragraph()
    rc = pc.add_run("Copyright & IB Independence Notice\n")
    rc.bold = True
    rc.font.name = "Playfair Display"
    rc.font.size = Pt(16)
    rc.font.color.rgb = _rgb(spec.GREEN)
    _add_rich_runs(
        doc.add_paragraph(),
        f"Copyright \u00a9 2027 {spec.BOOK_AUTHOR}. All rights reserved. **{spec.BOOK_TITLE} ({spec.BOOK_EDITION})** is an independent educational coursebook and is **not** endorsed by or affiliated with the International Baccalaureate Organization (IBO). Every problem, diagram, worked solution, and mark scheme is original and verified computationally via Python and SymPy.",
        base_size=9.5,
    )
    doc.add_page_break()

    # Chapters
    for ch_no in sorted(chapter_ast.keys()):
        entry = chapter_ast[ch_no]
        meta = entry["meta"]
        br = spec.BRANCHES[meta["branch"]]
        accent = br["dark"]

        pk = doc.add_paragraph()
        pk.paragraph_format.space_before = Pt(4)
        pk.paragraph_format.space_after = Pt(2)
        r_br = pk.add_run(f"CHAPTER {ch_no:02d}  \u00b7  BRANCH: {meta['branch'].upper()}")
        r_br.bold = True
        r_br.font.name = "Inter"
        r_br.font.size = Pt(8.8)
        r_br.font.color.rgb = _rgb(accent)

        ph1 = doc.add_paragraph()
        ph1.paragraph_format.space_after = Pt(4)
        rh1 = ph1.add_run(plain(meta["title"]))
        rh1.bold = True
        rh1.font.name = "Playfair Display"
        rh1.font.size = Pt(22)
        rh1.font.color.rgb = _rgb(accent)

        psub = doc.add_paragraph()
        psub.paragraph_format.space_after = Pt(6)
        _add_rich_runs(psub, meta.get("subtitle") or meta.get("lead", ""), base_size=10.5, base_color=_rgb(spec.INK_SOFT))

        rel_c = meta.get("related_concepts") or meta.get("related", [])
        _add_callout_box(
            doc,
            f"STATEMENT OF INQUIRY  \u00b7  KEY: {meta['key_concept'].upper()}  \u00b7  GLOBAL CONTEXT: {meta['global_context'].upper()}",
            None,
            body_text=f"**{meta['soi']}**  (Specified / Related Concepts: {', '.join(rel_c)})",
            accent_color=accent,
            fill_hex=_hex(br["tint"]),
        )

        op_fn = meta.get("opener_fn") or meta.get("opener_art")
        if op_fn is not None:
            png = _render_diag_png(op_fn, 460, 175)
            po = doc.add_paragraph()
            po.alignment = WD_ALIGN_PARAGRAPH.CENTER
            po.add_run().add_picture(io.BytesIO(png), width=Inches(5.6))

        for blk in entry["blocks"]:
            k = blk["kind"]
            if k == "inquiry_questions":
                _add_callout_box(doc, "INQUIRY QUESTIONS", None, items=blk["items"], accent_color=accent)
            elif k == "objectives":
                _add_callout_box(doc, "LEARNING OBJECTIVES", "By the end of this chapter you will be able to:",
                                 items=blk["items"], ordered=True, accent_color=accent)
            elif k == "stage":
                ps = doc.add_paragraph()
                ps.paragraph_format.space_before = Pt(10)
                ps.paragraph_format.space_after = Pt(3)
                rs = ps.add_run(f"STAGE {blk['num']}  \u00b7  {blk['name']}")
                rs.bold = True
                rs.font.name = "Inter"
                rs.font.size = Pt(9.2)
                rs.font.color.rgb = _rgb(spec.GOLD_DEEP)
            elif k == "section":
                psec = doc.add_paragraph()
                psec.paragraph_format.space_before = Pt(10)
                psec.paragraph_format.space_after = Pt(3)
                rsec = psec.add_run(f"{blk['num']}   {plain(blk['title'])}")
                rsec.bold = True
                rsec.font.name = "Playfair Display"
                rsec.font.size = Pt(14.5)
                rsec.font.color.rgb = _rgb(accent)
            elif k == "h3":
                p3 = doc.add_paragraph()
                p3.paragraph_format.space_before = Pt(7)
                p3.paragraph_format.space_after = Pt(2)
                _add_rich_runs(p3, blk["text"], base_size=11.5, base_color=_rgb(accent), bold_default=True)
            elif k == "h4":
                p4 = doc.add_paragraph()
                p4.paragraph_format.space_before = Pt(5)
                p4.paragraph_format.space_after = Pt(1.5)
                _add_rich_runs(p4, blk["text"], base_size=10.2, base_color=_rgb(spec.INK), bold_default=True)
            elif k in ("lead", "body"):
                pb = doc.add_paragraph()
                pb.paragraph_format.space_before = Pt(2)
                pb.paragraph_format.space_after = Pt(3)
                _add_rich_runs(pb, blk["text"], base_size=(10.4 if k == "lead" else 9.8))
            elif k == "list":
                for idx, it in enumerate(blk["items"], start=1):
                    pl = doc.add_paragraph()
                    pl.paragraph_format.left_indent = Inches(0.24)
                    pl.paragraph_format.space_before = Pt(1)
                    pl.paragraph_format.space_after = Pt(2)
                    pref = f"{idx}. " if blk["ordered"] else "\u2022 "
                    rp = pl.add_run(pref)
                    rp.bold = True
                    rp.font.name = "Inter"
                    rp.font.size = Pt(9.2)
                    rp.font.color.rgb = _rgb(accent)
                    _add_rich_runs(pl, it, base_size=9.6)
            elif k == "panel":
                lbl = blk.get("label_text") or blk["panel_kind"].upper()
                _add_callout_box(doc, lbl, blk.get("title"), body_text=blk.get("text"),
                                 items=blk.get("items"), ordered=blk.get("ordered", False),
                                 accent_color=accent)
            elif k == "diagram":
                png = _render_diag_png(blk["fn"], 420, blk["height"], args=blk["args"], kwargs=blk["kwargs"])
                pd = doc.add_paragraph()
                pd.alignment = WD_ALIGN_PARAGRAPH.CENTER
                pd.paragraph_format.space_before = Pt(4)
                pd.paragraph_format.space_after = Pt(2)
                pd.add_run().add_picture(io.BytesIO(png), width=Inches(5.1))
                if blk.get("caption"):
                    pcap = doc.add_paragraph()
                    pcap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    pcap.paragraph_format.space_after = Pt(4)
                    rcn = pcap.add_run(f"{blk['number']}  ")
                    rcn.bold = True
                    rcn.font.name = "Inter"
                    rcn.font.size = Pt(8.3)
                    rcn.font.color.rgb = _rgb(accent)
                    _add_rich_runs(pcap, blk["caption"], base_size=8.6, base_color=_rgb(spec.INK_SOFT))
            elif k == "table":
                _add_data_table(doc, blk["head"], blk["rows"], caption=blk.get("caption"),
                                number=blk.get("number"), accent=accent)
            elif k == "worked_example":
                step_lines = []
                for st in blk["steps"]:
                    if len(st) == 3:
                        step_lines.append(f"**{st[0]}** \u2014 `{st[1]}` *(Reason: {st[2]})*")
                    else:
                        step_lines.append(f"**{st[0]}:** {st[1]}")
                if blk.get("answer"):
                    step_lines.append(f"**Answer:** {blk['answer']}")
                if blk.get("check"):
                    step_lines.append(f"**Check:** {blk['check']}")
                _add_callout_box(doc, f"WORKED EXAMPLE {blk['ref']}", blk["title"],
                                 body_text=f"**Problem:** {blk['problem']}",
                                 items=step_lines, ordered=True, accent_color=accent, fill_hex="F6F4EE")
                if blk.get("diag_fn") is not None:
                    png = _render_diag_png(blk["diag_fn"], 380, blk.get("diag_h", 62),
                                           kwargs=blk.get("diag_kwargs", {}))
                    pw = doc.add_paragraph()
                    pw.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    pw.add_run().add_picture(io.BytesIO(png), width=Inches(4.7))
            elif k == "try_it":
                _render_question_list(doc, f"Try It Yourself {blk['ref']}", blk["questions"], spec.TIERS["Try"][1])
            elif k == "before_you_start":
                _render_question_list(doc, f"Diagnostic Warm-Up ({blk['prereq_ref']})", blk["questions"], accent)
            elif k == "practice":
                _render_question_list(doc, f"Exercise {blk['ref']} \u00b7 Core Practice", blk["core"], spec.TIERS["Core"][1])
                _render_question_list(doc, f"Exercise {blk['ref']} \u00b7 Developing Practice", blk["developing"], spec.TIERS["Developing"][1])
                _render_question_list(doc, f"Exercise {blk['ref']} \u00b7 Challenge Practice", blk["challenge"], spec.TIERS["Challenge"][1])
                if blk.get("spotlight"):
                    _add_callout_box(doc, "CHALLENGE SPOTLIGHT", blk["spotlight"][0],
                                     body_text=blk["spotlight"][1], accent_color=spec.TIERS["Challenge"][1])
            elif k == "mixed_practice":
                _render_question_list(doc, f"Chapter {blk['ref']} \u00b7 Mixed Practice", blk["questions"], spec.TIERS["Mixed"][1])
            elif k == "mispractice":
                prompts = blk.get("prompts") or [
                    "Identify the exact line where the mathematical reasoning breaks down.",
                    "Explain clearly why that step is invalid.",
                    "Write out a complete, accurate solution.",
                ]
                wraw = blk["work"]
                if isinstance(wraw, (list, tuple)):
                    body_lines = "\n".join(f"Line {i+1}: {ln}" for i, ln in enumerate(wraw))
                else:
                    body_lines = str(wraw)
                _add_callout_box(doc, f"SPOT THE MISTAKE {blk['num']}", blk["title"],
                                 body_text=body_lines, items=prompts, ordered=True,
                                 accent_color=spec.TERRACOTTA, fill_hex="FDF4F2")
            elif k == "applications_qs":
                _render_question_list(doc, f"Problem Solving & Real-World Applications {blk['ref']}",
                                      blk["questions"], accent)
            elif k == "crit_set":
                c_let = blk["criterion"]
                _render_question_list(doc, f"Criterion {c_let} Practice Set (Chapter {blk['ref']})",
                                      blk["questions"], accent)
            elif k == "exam_style":
                _render_question_list(doc, f"MYP eAssessment-Style Questions (Chapter {blk['ref']})",
                                      blk["questions"], spec.TIERS["Exam"][1])
            elif k == "unit_test":
                _render_question_list(
                    doc,
                    f"End-of-Chapter {blk['ref']} Unit Test ({blk['total_marks']} Marks, {blk['duration_min']} Min)",
                    blk["questions"],
                    spec.TIERS["Test"][1],
                )
            elif k == "spiral_review":
                _render_question_list(doc, f"Spiral Review {blk['ref']}", blk["questions"], spec.TIERS["Spiral"][1])

        doc.add_page_break()

    # Back-matter sections in DOCX
    if extras_mod is not None:
        for idx, rev in enumerate(getattr(extras_mod, "CUMULATIVE_REVIEWS", []), start=1):
            p_rv = doc.add_paragraph()
            rr = p_rv.add_run(plain(f"Cumulative Review {idx}: {rev['title']} ({rev.get('chapters_covered', '')})"))
            rr.bold = True
            rr.font.name = "Playfair Display"
            rr.font.size = Pt(16)
            rr.font.color.rgb = _rgb(spec.GREEN)
            _render_question_list(doc, f"Cumulative Review {idx}", rev["questions"], spec.GREEN)
        doc.add_page_break()

        for idx, mk in enumerate(getattr(extras_mod, "MOCK_EXAMS", []), start=1):
            p_mk = doc.add_paragraph()
            rm = p_mk.add_run(plain(f"Mock Examination {idx}: {mk['title']} ({mk['total_marks']} Marks)"))
            rm.bold = True
            rm.font.name = "Playfair Display"
            rm.font.size = Pt(16)
            rm.font.color.rgb = _rgb(spec.GREEN)
            _add_rich_runs(doc.add_paragraph(), mk["instructions"], base_size=9.5)
            _render_question_list(doc, f"Mock Examination {idx}", mk["questions"], spec.TIERS["Mock"][1])
        doc.add_page_break()

        fbank = getattr(extras_mod, "FORMULA_BANK", [])
        if fbank:
            pf = doc.add_paragraph()
            rf = pf.add_run("Formula and Key Ideas Reference")
            rf.bold = True
            rf.font.name = "Playfair Display"
            rf.font.size = Pt(18)
            rf.font.color.rgb = _rgb(spec.GREEN)
            for sec_item in fbank:
                _add_data_table(doc, ["Concept / Topic", "Formula, Rule or Key Mathematical Idea"],
                                sec_item["rows"], caption=sec_item["title"], accent=spec.GREEN)
            doc.add_page_break()

    # Complete Answers & Worked Solutions
    pa = doc.add_paragraph()
    ra = pa.add_run("Complete Answers, Full Worked Solutions & Mark Schemes")
    ra.bold = True
    ra.font.name = "Playfair Display"
    ra.font.size = Pt(18)
    ra.font.color.rgb = _rgb(spec.GREEN)

    all_gloss = {}
    for ch_idx, (mod_name, ch_title, br_name) in enumerate(chapter_modules, start=1):
        mod = importlib.import_module(mod_name)
        ans_rows = getattr(mod, "ANSWERS", [])
        if ans_rows:
            _add_data_table(doc, ["Section", "Verified Answers & Step-by-Step Worked Solutions"],
                            ans_rows, caption=f"Chapter {ch_idx:02d} \u00b7 {ch_title}",
                            accent=spec.BRANCHES[br_name]["dark"])
        for t, d in getattr(mod, "GLOSSARY", []):
            all_gloss[t] = d

    if extras_mod is not None and getattr(extras_mod, "EXTRAS_ANSWERS", None):
        _add_data_table(doc, ["Review / Mock Exam", "Verified Answers & Complete Mark Schemes"],
                        extras_mod.EXTRAS_ANSWERS, caption="Cumulative Reviews & Mock Examinations",
                        accent=spec.GREEN)

    doc.add_page_break()
    pg = doc.add_paragraph()
    rg = pg.add_run("Master Alphabetical Glossary")
    rg.bold = True
    rg.font.name = "Playfair Display"
    rg.font.size = Pt(18)
    rg.font.color.rgb = _rgb(spec.GREEN)
    if all_gloss:
        _add_data_table(doc, ["Term", "Definition"],
                        sorted(all_gloss.items(), key=lambda kv: kv[0].lower()),
                        accent=spec.GREEN)

    doc.save(docx_path)
    _PNG_CACHE.clear()
