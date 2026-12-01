"""Lightweight, Style-Driven Microsoft Word (.docx) Exporter + Per-Chapter Split."""
import io
import os
import re
import hashlib
import tempfile
import importlib
import fitz
from PIL import Image
from reportlab.pdfgen import canvas as rl_canvas
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

from . import spec, fonts
from .markup import plain, _clean_latex

_PNG_CACHE = {}

_BRANCH_STYLE_KEY = {
    "Number": "MYP_Callout_Number",
    "Algebra": "MYP_Callout_Algebra",
    "Geometry and Trigonometry": "MYP_Callout_Geometry",
    "Statistics and Probability": "MYP_Callout_Stats",
}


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


def _table_borders_and_margins(tbl, border_hex="D8D3C6"):
    # Set cell margins and borders ONCE at the table level instead of repeating per cell
    tblPr = tbl._tbl.tblPr
    tblPr.append(parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
        f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="{border_hex}"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
        f'<w:left w:val="none"/><w:right w:val="none"/><w:insideV w:val="none"/>'
        f'</w:tblBorders>'
    ))
    tblPr.append(parse_xml(
        f'<w:tblCellMar {nsdecls("w")}>'
        f'<w:top w:w="55" w:type="dxa"/>'
        f'<w:bottom w:w="55" w:type="dxa"/>'
        f'<w:left w:w="95" w:type="dxa"/>'
        f'<w:right w:w="95" w:type="dxa"/>'
        f'</w:tblCellMar>'
    ))


def _configure_styles(doc):
    """Register reusable Paragraph and Character styles once in styles.xml."""
    styles = doc.styles

    normal = styles["Normal"]
    normal.font.name = "Source Serif 4"
    normal.font.size = Pt(9.8)
    normal.font.color.rgb = _rgb(spec.INK)
    normal.paragraph_format.space_before = Pt(1.0)
    normal.paragraph_format.space_after = Pt(2.5)

    # Headings (populate Word Navigation Pane automatically)
    h1 = styles["Heading 1"]
    h1.font.name = "Playfair Display"
    h1.font.size = Pt(21)
    h1.font.bold = True
    h1.font.color.rgb = _rgb(spec.GREEN)
    h1.paragraph_format.space_before = Pt(6)
    h1.paragraph_format.space_after = Pt(4)
    h1.paragraph_format.keep_with_next = True

    h2 = styles["Heading 2"]
    h2.font.name = "Playfair Display"
    h2.font.size = Pt(14.0)
    h2.font.bold = True
    h2.font.color.rgb = _rgb(spec.GREEN)
    h2.paragraph_format.space_before = Pt(10)
    h2.paragraph_format.space_after = Pt(3)
    h2.paragraph_format.keep_with_next = True

    h3 = styles["Heading 3"]
    h3.font.name = "Source Serif 4"
    h3.font.size = Pt(11.2)
    h3.font.bold = True
    h3.font.color.rgb = _rgb(spec.GREEN)
    h3.paragraph_format.space_before = Pt(7)
    h3.paragraph_format.space_after = Pt(2)
    h3.paragraph_format.keep_with_next = True

    def _add_pstyle(name, style_id=None, font_name="Source Serif 4", size=9.6, color=None, bold=False,
                    sb=1.5, sa=2.0, left_in=0.0, keep_next=False, align=None,
                    border_hex=None, fill_hex=None):
        if name in styles:
            st = styles[name]
        else:
            st = styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
            st.base_style = normal
            if style_id:
                st._element.set(qn("w:styleId"), style_id)
        st.font.name = font_name
        st.font.size = Pt(size)
        st.font.bold = bold
        if color is not None:
            st.font.color.rgb = color
        pf = st.paragraph_format
        pf.space_before = Pt(sb)
        pf.space_after = Pt(sa)
        if left_in:
            pf.left_indent = Inches(left_in)
        pf.keep_with_next = keep_next
        if align is not None:
            pf.alignment = align
        if border_hex and fill_hex:
            pPr = st._element.get_or_add_pPr()
            pPr.append(parse_xml(
                f'<w:pBdr {nsdecls("w")}>'
                f'<w:left w:val="single" w:sz="24" w:space="8" w:color="{border_hex}"/>'
                f'<w:top w:val="single" w:sz="4" w:space="3" w:color="E2DDD2"/>'
                f'<w:right w:val="single" w:sz="4" w:space="6" w:color="E2DDD2"/>'
                f'<w:bottom w:val="single" w:sz="4" w:space="3" w:color="E2DDD2"/>'
                f'</w:pBdr>'
            ))
            pPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{fill_hex}"/>'))
        return st

    _add_pstyle("MYP_Lead", "ML", size=10.3, color=_rgb(spec.INK_SOFT), sb=2, sa=4)
    _add_pstyle("MYP_Stage", "MS", font_name="Inter", size=9.0, color=_rgb(spec.GOLD_DEEP), bold=True, sb=9, sa=2.5, keep_next=True)
    _add_pstyle("MYP_TierHead", "MT", font_name="Inter", size=9.0, color=_rgb(spec.GREEN), bold=True, sb=6, sa=2.0, keep_next=True)
    _add_pstyle("MYP_Question", "MQ", size=9.6, sb=1.5, sa=2.0, left_in=0.20)
    _add_pstyle("MYP_ListItem", "MLI", size=9.5, sb=1.0, sa=1.5, left_in=0.22)
    _add_pstyle("MYP_Caption", "MC", font_name="Inter", size=8.4, color=_rgb(spec.INK_SOFT), sb=1.0, sa=4.0, align=WD_ALIGN_PARAGRAPH.CENTER)
    _add_pstyle("MYP_Figure", "MF", size=8.0, sb=2.0, sa=2.5, align=WD_ALIGN_PARAGRAPH.CENTER)
    _add_pstyle("MYP_AnswerSec", "MA", size=8.9, sb=1.5, sa=2.0, left_in=0.12)
    _add_pstyle("MYP_TableCell", "MTC", size=8.5, sb=0.0, sa=0.0)

    # Reusable Callout Paragraph Styles (zero <w:tbl> overhead!)
    for idx_b, (bname, sname) in enumerate(_BRANCH_STYLE_KEY.items()):
        br = spec.BRANCHES[bname]
        _add_pstyle(sname, f"MC{idx_b}", size=9.4, sb=2.0, sa=2.5, left_in=0.14,
                    border_hex=_hex(br["dark"]), fill_hex=_hex(br["tint"]))
    _add_pstyle("MYP_Callout_WE", "MCW", size=9.4, sb=2.0, sa=2.5, left_in=0.14,
                border_hex=_hex(spec.GOLD_DEEP), fill_hex="F6F4EE")
    _add_pstyle("MYP_Callout_Mistake", "MCM", size=9.4, sb=2.0, sa=2.5, left_in=0.14,
                border_hex=_hex(spec.TERRACOTTA), fill_hex="FDF4F2")

    # Reusable Table Style (eliminates repeating <w:tblBorders>/<w:tblCellMar> 1,000x!)
    if "MYP_Table" not in styles:
        ts = styles.add_style("MYP_Table", WD_STYLE_TYPE.TABLE)
        ts._element.set(qn("w:styleId"), "MTB")
        tblPr = ts._element.find(qn("w:tblPr"))
        if tblPr is None:
            tblPr = OxmlElement("w:tblPr")
            ts._element.append(tblPr)
        tblPr.append(parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            f'<w:top w:val="single" w:sz="4" w:space="0" w:color="D8D3C6"/>'
            f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="D8D3C6"/>'
            f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="D8D3C6"/>'
            f'<w:left w:val="none"/><w:right w:val="none"/><w:insideV w:val="none"/>'
            f'</w:tblBorders>'
        ))
        tblPr.append(parse_xml(
            f'<w:tblCellMar {nsdecls("w")}>'
            f'<w:top w:w="55" w:type="dxa"/>'
            f'<w:bottom w:w="55" w:type="dxa"/>'
            f'<w:left w:w="95" w:type="dxa"/>'
            f'<w:right w:w="95" w:type="dxa"/>'
            f'</w:tblCellMar>'
        ))

    # Reusable Character Styles
    if "MYP_Math" not in styles:
        cm = styles.add_style("MYP_Math", WD_STYLE_TYPE.CHARACTER)
        cm._element.set(qn("w:styleId"), "M")
        cm.font.name = "Cambria Math"
        cm.font.color.rgb = _rgb(spec.GREEN)
    if "MYP_QNum" not in styles:
        cq = styles.add_style("MYP_QNum", WD_STYLE_TYPE.CHARACTER)
        cq._element.set(qn("w:styleId"), "QN")
        cq.font.name = "Inter"
        cq.font.size = Pt(9.0)
        cq.font.bold = True
        cq.font.color.rgb = _rgb(spec.GREEN)
    if "MYP_Kicker" not in styles:
        ck = styles.add_style("MYP_Kicker", WD_STYLE_TYPE.CHARACTER)
        ck._element.set(qn("w:styleId"), "MK")
        ck.font.name = "Inter"
        ck.font.size = Pt(7.8)
        ck.font.bold = True
        ck.font.color.rgb = _rgb(spec.GOLD_DEEP)


def _render_diag_png(fn, width_pt, height_pt, args=(), kwargs=None, dpi=120):
    """Render vector figure directly at exact display dimensions (120 DPI, 24-colour palette PNG)."""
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
    q_img = img.quantize(colors=24, method=Image.Quantize.FASTOCTREE)
    out = io.BytesIO()
    q_img.save(out, format="PNG", optimize=True)
    doc.close()
    png_bytes = out.getvalue()
    _PNG_CACHE[key] = png_bytes
    return png_bytes


def _add_png_picture(run, png_bytes, width_in, img_path_map, tmp_dir):
    """Deduplicate identical PNGs by SHA1 path so python-docx shares a single media part."""
    digest = hashlib.sha1(png_bytes).hexdigest()[:16]
    fpath = img_path_map.get(digest)
    if fpath is None:
        fpath = os.path.join(tmp_dir, f"fig_{digest}.png")
        with open(fpath, "wb") as fh:
            fh.write(png_bytes)
        img_path_map[digest] = fpath
    run.add_picture(fpath, width=Inches(width_in))


_TOKEN_RE = re.compile(
    r"(`[^`]+`|\*\*\*[^*]+\*\*\*|\*\*(?:.+?)\*\*(?!\*)|(?<!\*)\*[^*]+\*(?!\*)|\^[0-9A-Za-z+\-()]+|\^\{[^}]+\}|_[0-9A-Za-z+\-()]+|_\{[^}]+\})"
)


_SUP_MAP = str.maketrans("0123456789+-=()ni", "\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079\u207a\u207b\u207c\u207d\u207e\u207f\u2071")
_SUB_MAP = str.maketrans("0123456789+-=()aeioruvxnmk", "\u2080\u2081\u2082\u2083\u2084\u2085\u2086\u2087\u2088\u2089\u208a\u208b\u208c\u208d\u208e\u2090\u2091\u1d62\u2092\u1d63\u1d64\u1d65\u2093\u2099\u2098\u2096")
_SUP_CHARS = set("0123456789+-=()ni")
_SUB_CHARS = set("0123456789+-=()aeioruvxnmk")


def _clean_math_token(tok):
    s = tok[1:-1]
    out = []
    buf = []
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
            if op == "^" and grp and all(ch in _SUP_CHARS for ch in grp):
                buf.append(grp.translate(_SUP_MAP))
            elif op == "_" and grp and all(ch in _SUB_CHARS for ch in grp):
                buf.append(grp.translate(_SUB_MAP))
            else:
                if buf:
                    out.append(("txt", "".join(buf)))
                    buf = []
                out.append((op, grp))
        else:
            j = i
            while j < len(s) and s[j] not in ("^", "_"):
                j += 1
            buf.append(s[i:j])
            i = j
    if buf:
        out.append(("txt", "".join(buf)))
    return out


def _add_rich_runs(p, text, bold_default=False, italic_default=False, override_color=None):
    """Emit minimal XML runs inheriting font/size/colour from paragraph styles."""
    if text is None:
        return
    cleaned = re.sub(r"``+", "`", _clean_latex(str(text))).replace("---", "\u2014").replace("--", "\u2013")
    parts = _TOKEN_RE.split(cleaned)
    for tok in parts:
        if not tok:
            continue
        if tok.startswith("***") and tok.endswith("***") and len(tok) > 6:
            _add_rich_runs(p, tok[3:-3], bold_default=True, italic_default=True, override_color=override_color)
        elif tok.startswith("**") and tok.endswith("**") and len(tok) > 4:
            _add_rich_runs(p, tok[2:-2], bold_default=True, italic_default=italic_default, override_color=override_color)
        elif tok.startswith("*") and tok.endswith("*") and len(tok) > 2:
            _add_rich_runs(p, tok[1:-1], bold_default=bold_default, italic_default=True, override_color=override_color)
        elif tok.startswith("`") and tok.endswith("`"):
            for kind, chunk in _clean_math_token(tok):
                if not chunk:
                    continue
                r = p.add_run(chunk)
                r.style = "MYP_Math"
                if bold_default:
                    r.bold = True
                if italic_default:
                    r.italic = True
                if override_color is not None:
                    r.font.color.rgb = override_color
                if kind == "^":
                    r.font.superscript = True
                elif kind == "_":
                    r.font.subscript = True
        elif tok.startswith("^"):
            val = tok[2:-1] if tok.startswith("^{") else tok[1:]
            r = p.add_run(val)
            r.font.superscript = True
            if bold_default:
                r.bold = True
            if italic_default:
                r.italic = True
            if override_color is not None:
                r.font.color.rgb = override_color
        elif tok.startswith("_"):
            val = tok[2:-1] if tok.startswith("_{") else tok[1:]
            r = p.add_run(val)
            r.font.subscript = True
            if bold_default:
                r.bold = True
            if italic_default:
                r.italic = True
            if override_color is not None:
                r.font.color.rgb = override_color
        else:
            clean_tok = tok.replace("**", "").replace("`", "")
            if not clean_tok:
                continue
            r = p.add_run(clean_tok)
            if bold_default:
                r.bold = True
            if italic_default:
                r.italic = True
            if override_color is not None:
                r.font.color.rgb = override_color


def _add_callout_box(doc, label, title, body_text=None, items=None, ordered=False,
                     style_name="MYP_Callout_Number"):
    """Render callout box using reusable bordered/shaded paragraph styles (zero Word tables!)."""
    p0 = doc.add_paragraph(style=style_name)
    r_lbl = p0.add_run(plain(label).upper())
    r_lbl.style = "MYP_Kicker"
    if title:
        p0.add_run("  \u2014  ")
        _add_rich_runs(p0, title, bold_default=True)
    if body_text:
        for ln in str(body_text).split("\n"):
            if not ln.strip():
                continue
            pb = doc.add_paragraph(style=style_name)
            _add_rich_runs(pb, ln)
    if items:
        for idx, it in enumerate(items, start=1):
            pi = doc.add_paragraph(style=style_name)
            prefix = f"{idx}. " if ordered else "\u2022 "
            rp = pi.add_run(prefix)
            rp.bold = True
            _add_rich_runs(pi, it)


def _add_data_table(doc, head, rows, caption=None, number=None, accent=None):
    """Render genuine mathematical/rubric/glossary tables with table-level borders & margins."""
    if accent is None:
        accent = spec.GREEN
    if caption:
        pc = doc.add_paragraph(style="MYP_Caption")
        pc.alignment = WD_ALIGN_PARAGRAPH.LEFT
        if number:
            rn = pc.add_run(f"{number}  ")
            rn.style = "MYP_Kicker"
        _add_rich_runs(pc, caption)
    ncols = max(len(head), max((len(r) for r in rows), default=1))
    tbl = doc.add_table(rows=1 + len(rows), cols=ncols, style="MYP_Table")
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    acc_hex = _hex(accent)
    white = RGBColor(255, 255, 255)
    for j in range(ncols):
        c = tbl.cell(0, j)
        tcPr = c._tc.get_or_add_tcPr()
        for tcw in list(tcPr.findall(qn("w:tcW"))):
            tcPr.remove(tcw)
        _shade_cell(c, acc_hex)
        p = c.paragraphs[0]
        p.style = "MYP_TableCell"
        txt = head[j] if j < len(head) else ""
        _add_rich_runs(p, txt, bold_default=True, override_color=white)
    for i, r in enumerate(rows):
        stripe = (i % 2 == 1)
        for j in range(ncols):
            c = tbl.cell(i + 1, j)
            tcPr = c._tc.get_or_add_tcPr()
            for tcw in list(tcPr.findall(qn("w:tcW"))):
                tcPr.remove(tcw)
            if stripe:
                _shade_cell(c, "F7F5EE")
            p = c.paragraphs[0]
            p.style = "MYP_TableCell"
            val = r[j] if j < len(r) else ""
            _add_rich_runs(p, str(val), bold_default=(j == 0))


def _render_question_list(doc, tier_label, questions, accent, img_path_map, tmp_dir):
    ph = doc.add_paragraph(style="MYP_TierHead")
    rt = ph.add_run(plain(tier_label).upper())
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
        pq = doc.add_paragraph(style="MYP_Question")
        rn = pq.add_run(f"{idx}. ")
        rn.style = "MYP_QNum"
        _add_rich_runs(pq, qtext)
        if marks is not None:
            rm = pq.add_run(f"   [{marks} mark{'s' if marks != 1 else ''}]")
            rm.style = "MYP_Kicker"
        if dfn is not None:
            w_pt = min(dw if dw else 324, 340)
            disp_in = min(4.4, w_pt / 72.0)
            png = _render_diag_png(dfn, w_pt, dh, args=dargs, kwargs=dkw)
            pi = doc.add_paragraph(style="MYP_Figure")
            _add_png_picture(pi.add_run(), png, disp_in, img_path_map, tmp_dir)
        if tdata is not None:
            th, tr = tdata
            _add_data_table(doc, th, tr, accent=accent)


def _compact_answer_text(text):
    """Clean markdown/LaTeX/exponents into crisp single-run Unicode math for Answer Key compactness."""
    s = re.sub(r"``+", "`", _clean_latex(str(text))).replace("---", "\u2014").replace("--", "\u2013")

    def _conv_exp(m):
        op = m.group(1)
        grp = m.group(2) if m.group(2) is not None else m.group(3)
        if op == "^" and grp and all(ch in _SUP_CHARS for ch in grp):
            return grp.translate(_SUP_MAP)
        if op == "_" and grp and all(ch in _SUB_CHARS for ch in grp):
            return grp.translate(_SUB_MAP)
        return f"^({grp})" if op == "^" and len(grp) > 1 else (f"^{grp}" if op == "^" else grp)

    s = re.sub(r"([\^_])(?:\{([^}]*)\}|([0-9A-Za-z+\-]))", _conv_exp, s)
    s = s.replace("`", "")
    s = re.sub(r"\*\*\*(.+?)\*\*\*", r"\1", s)
    s = re.sub(r"\*\*(.+?)\*\*(?!\*)", r"\1", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"\1", s)
    return s


def _render_answers_list(doc, ch_label, ans_rows):
    """Render verified answers & worked solutions as clean styled paragraphs (zero multi-page table lag!)."""
    if ch_label:
        doc.add_paragraph(plain(ch_label), style="Heading 3")
    for sec_lbl, sol_txt in ans_rows:
        pa = doc.add_paragraph(style="MYP_AnswerSec")
        rs = pa.add_run(f"{plain(sec_lbl)}:  ")
        rs.style = "MYP_QNum"
        pa.add_run(_compact_answer_text(sol_txt))


def _setup_new_doc():
    doc = docx.Document()
    for s in doc.sections:
        s.page_width = Inches(8.27)
        s.page_height = Inches(11.69)
        s.top_margin = Inches(0.72)
        s.bottom_margin = Inches(0.72)
        s.left_margin = Inches(0.80)
        s.right_margin = Inches(0.80)
    doc.core_properties.author = spec.BOOK_AUTHOR
    doc.core_properties.title = f"{spec.BOOK_TITLE} ({spec.BOOK_EDITION})"
    doc.core_properties.subject = spec.BOOK_SUBTITLE
    _configure_styles(doc)
    return doc


def _write_chapter_to_doc(doc, ch_no, entry, img_path_map, tmp_dir):
    meta = entry["meta"]
    br_name = meta["branch"]
    br = spec.BRANCHES[br_name]
    accent = br["dark"]
    cstyle = _BRANCH_STYLE_KEY.get(br_name, "MYP_Callout_Number")
    # the AST is keyed by the PRINTED chapter number once units renumber the volume
    ch_no = meta.get("chapter_no", ch_no)

    pk = doc.add_paragraph(style="MYP_Stage")
    pk.add_run(f"CHAPTER {ch_no:02d}  \u00b7  BRANCH: {br_name.upper()}")

    ph1 = doc.add_paragraph(style="Heading 1")
    rh1 = ph1.add_run(f"Chapter {ch_no}: {plain(meta['title'])}")
    rh1.font.color.rgb = _rgb(accent)

    psub = doc.add_paragraph(style="MYP_Lead")
    _add_rich_runs(psub, meta.get("subtitle") or meta.get("lead", ""))

    rel_c = meta.get("related_concepts") or meta.get("related", [])
    gc_raw = meta["global_context"]
    lens_raw = meta.get("lens", "")
    gc_disp = gc_raw if ("(" in gc_raw or not lens_raw or lens_raw.lower() in gc_raw.lower()) else f"{gc_raw} ({lens_raw})"
    _add_callout_box(
        doc,
        f"STATEMENT OF INQUIRY  \u00b7  KEY CONCEPT: {meta['key_concept'].upper()}  \u00b7  GLOBAL CONTEXT: {gc_disp.upper()}",
        None,
        body_text=f"**{meta['soi']}**  *(Key Concept: {meta['key_concept']} \u00b7 Related Concepts: {', '.join(rel_c)} \u00b7 Global Context: {gc_disp})*",
        style_name=cstyle,
    )

    op_fn = meta.get("opener_fn") or meta.get("opener_art")
    if op_fn is not None:
        png = _render_diag_png(op_fn, 396, 152)
        po = doc.add_paragraph(style="MYP_Figure")
        _add_png_picture(po.add_run(), png, 5.2, img_path_map, tmp_dir)

    for blk in entry["blocks"]:
        k = blk["kind"]
        if k == "inquiry_questions":
            _add_callout_box(doc, "INQUIRY QUESTIONS", None, items=blk["items"], style_name=cstyle)
        elif k == "objectives":
            _add_callout_box(doc, "LEARNING OBJECTIVES", "By the end of this chapter you will be able to:",
                             items=blk["items"], ordered=True, style_name=cstyle)
        elif k == "stage":
            ps = doc.add_paragraph(style="MYP_Stage")
            ps.add_run(f"STAGE {blk['num']}  \u00b7  {blk['name']}")
        elif k == "section":
            psec = doc.add_paragraph(style="Heading 2")
            rsec = psec.add_run(f"{blk['num']}   {plain(blk['title'])}")
            rsec.font.color.rgb = _rgb(accent)
        elif k == "h3":
            p3 = doc.add_paragraph(style="Heading 3")
            _add_rich_runs(p3, blk["text"], bold_default=True)
        elif k == "h4":
            p4 = doc.add_paragraph(style="MYP_Stage")
            _add_rich_runs(p4, blk["text"], bold_default=True)
        elif k == "lead":
            pb = doc.add_paragraph(style="MYP_Lead")
            _add_rich_runs(pb, blk["text"])
        elif k == "body":
            pb = doc.add_paragraph(style="Normal")
            _add_rich_runs(pb, blk["text"])
        elif k == "list":
            for idx, it in enumerate(blk["items"], start=1):
                pl = doc.add_paragraph(style="MYP_ListItem")
                pref = f"{idx}. " if blk["ordered"] else "\u2022 "
                rp = pl.add_run(pref)
                rp.style = "MYP_QNum"
                _add_rich_runs(pl, it)
        elif k == "panel":
            lbl = blk.get("label_text") or blk["panel_kind"].upper()
            _add_callout_box(doc, lbl, blk.get("title"), body_text=blk.get("text"),
                             items=blk.get("items"), ordered=blk.get("ordered", False),
                             style_name=cstyle)
        elif k == "diagram":
            png = _render_diag_png(blk["fn"], 360, blk["height"], args=blk["args"], kwargs=blk["kwargs"])
            pd = doc.add_paragraph(style="MYP_Figure")
            _add_png_picture(pd.add_run(), png, 4.7, img_path_map, tmp_dir)
            if blk.get("caption"):
                pcap = doc.add_paragraph(style="MYP_Caption")
                rcn = pcap.add_run(f"{blk['number']}  ")
                rcn.style = "MYP_Kicker"
                _add_rich_runs(pcap, blk["caption"])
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
                             items=step_lines, ordered=True, style_name="MYP_Callout_WE")
            if blk.get("diag_fn") is not None:
                png = _render_diag_png(blk["diag_fn"], 336, blk.get("diag_h", 62),
                                       kwargs=blk.get("diag_kwargs", {}))
                pw = doc.add_paragraph(style="MYP_Figure")
                _add_png_picture(pw.add_run(), png, 4.4, img_path_map, tmp_dir)
        elif k == "try_it":
            _render_question_list(doc, f"Try It Yourself {blk['ref']}", blk["questions"],
                                  spec.TIERS["Try"][1], img_path_map, tmp_dir)
        elif k == "before_you_start":
            _render_question_list(doc, f"Diagnostic Warm-Up ({plain(blk['prereq_ref'])})",
                                  blk["questions"], accent, img_path_map, tmp_dir)
        elif k == "practice":
            _render_question_list(doc, f"Exercise {blk['ref']} \u00b7 Core Practice",
                                  blk["core"], spec.TIERS["Core"][1], img_path_map, tmp_dir)
            _render_question_list(doc, f"Exercise {blk['ref']} \u00b7 Developing Practice",
                                  blk["developing"], spec.TIERS["Developing"][1], img_path_map, tmp_dir)
            _render_question_list(doc, f"Exercise {blk['ref']} \u00b7 Challenge Practice",
                                  blk["challenge"], spec.TIERS["Challenge"][1], img_path_map, tmp_dir)
            if blk.get("spotlight"):
                _add_callout_box(doc, "CHALLENGE SPOTLIGHT", blk["spotlight"][0],
                                 body_text=blk["spotlight"][1], style_name="MYP_Callout_WE")
        elif k == "mixed_practice":
            _render_question_list(doc, f"Chapter {blk['ref']} \u00b7 Mixed Practice",
                                  blk["questions"], spec.TIERS["Mixed"][1], img_path_map, tmp_dir)
        elif k == "mispractice":
            prompts = blk.get("prompts") or [
                "Identify the exact step where the mathematical reasoning breaks down.",
                "Explain clearly why that step is invalid.",
                "Write out a complete, accurate solution.",
            ]
            wraw = blk["work"]
            if isinstance(wraw, (list, tuple)):
                if len(wraw) == 1:
                    body_lines = f"**Student's Working:**  {wraw[0]}"
                else:
                    body_lines = "\n".join(f"**Line {i+1}:**  {ln}" for i, ln in enumerate(wraw))
            else:
                body_lines = f"**Student's Working:**  {wraw}"
            _add_callout_box(doc, f"SPOT THE MISTAKE {blk['num']}", blk["title"],
                             body_text=body_lines, items=prompts, ordered=True,
                             style_name="MYP_Callout_Mistake")
        elif k == "applications_qs":
            _render_question_list(doc, f"Problem Solving & Real-World Applications {blk['ref']}",
                                  blk["questions"], accent, img_path_map, tmp_dir)
        elif k == "crit_set":
            c_let = blk["criterion"]
            _render_question_list(doc, f"Criterion {c_let} Practice Set (Chapter {blk['ref']})",
                                  blk["questions"], accent, img_path_map, tmp_dir)
        elif k == "exam_style":
            _render_question_list(doc, f"MYP eAssessment-Style Questions (Chapter {blk['ref']})",
                                  blk["questions"], spec.TIERS["Exam"][1], img_path_map, tmp_dir)
        elif k == "unit_test":
            _render_question_list(
                doc,
                f"End-of-Chapter {blk['ref']} Unit Test ({blk['total_marks']} Marks, {blk['duration_min']} Min)",
                blk["questions"],
                spec.TIERS["Test"][1],
                img_path_map, tmp_dir,
            )
        elif k == "spiral_review":
            _render_question_list(doc, f"Spiral Review {blk['ref']}",
                                  blk["questions"], spec.TIERS["Spiral"][1], img_path_map, tmp_dir)


def _add_front_block(doc):
    pt = doc.add_paragraph()
    pt.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pt.paragraph_format.space_before = Pt(42)
    rk = pt.add_run(f"INTERNATIONAL BACCALAUREATE  \u00b7  MYP LEVEL {spec.BOOK_LEVEL}\n")
    rk.style = "MYP_Kicker"

    rt = pt.add_run(f"\n{spec.BOOK_TITLE}\n")
    rt.bold = True
    rt.font.name = "Playfair Display"
    rt.font.size = Pt(32)
    rt.font.color.rgb = _rgb(spec.GREEN)

    rsub = pt.add_run(f"Student Coursebook  \u00b7  {spec.BOOK_EDITION}\n")
    rsub.font.name = "Playfair Display"
    rsub.font.size = Pt(14.5)
    rsub.font.color.rgb = _rgb(spec.GREEN_MID)

    ra = pt.add_run(f"\n{spec.BOOK_AUTHOR}\n")
    ra.bold = True
    ra.font.name = "Playfair Display"
    ra.font.size = Pt(16)
    ra.font.color.rgb = _rgb(spec.INK)

    doc.add_page_break()
    doc.add_paragraph("Copyright & IB Independence Notice", style="Heading 1")
    _add_rich_runs(
        doc.add_paragraph(style="Normal"),
        f"Copyright \u00a9 2027 {spec.BOOK_AUTHOR}. All rights reserved. **{spec.BOOK_TITLE} ({spec.BOOK_EDITION})** is an independent educational coursebook for MYP Level {spec.BOOK_LEVEL} and is **not** endorsed by or affiliated with the International Baccalaureate Organization (IBO). Every problem, diagram, worked solution, and mark scheme is original and verified computationally via Python and SymPy.",
    )
    doc.add_page_break()


def _slugify(title):
    s = re.sub(r"[^A-Za-z0-9]+", "_", plain(title)).strip("_")
    return s[:42]


def export_docx(docx_path, chapter_ast, chapter_modules, extras_mod=None, chapters_dir=None):
    """Export lightweight style-driven full-book .docx AND optional per-chapter .docx files."""
    _PNG_CACHE.clear()
    with tempfile.TemporaryDirectory() as tmp_dir:
        img_path_map = {}
        doc = _setup_new_doc()
        _add_front_block(doc)

        # Chapters in full book
        for ch_no in sorted(chapter_ast.keys()):
            _write_chapter_to_doc(doc, ch_no, chapter_ast[ch_no], img_path_map, tmp_dir)
            doc.add_page_break()

        # Back-matter sections in full book
        if extras_mod is not None:
            cum_revs = getattr(extras_mod, "CUMULATIVE_REVIEWS", [])
            if cum_revs:
                doc.add_paragraph("Cumulative Review Sections", style="Heading 1")
                for idx, rev in enumerate(cum_revs, start=1):
                    doc.add_paragraph(
                        plain(f"Cumulative Review {idx}: {rev['title']} ({rev.get('chapters_covered', '')})"),
                        style="Heading 2",
                    )
                    _render_question_list(doc, f"Cumulative Review {idx}", rev["questions"],
                                          spec.GREEN, img_path_map, tmp_dir)
                doc.add_page_break()

            mocks = getattr(extras_mod, "MOCK_EXAMS", [])
            if mocks:
                doc.add_paragraph("Full Mock Examinations", style="Heading 1")
                for idx, mk in enumerate(mocks, start=1):
                    doc.add_paragraph(
                        plain(f"Mock Examination {idx}: {mk['title']} ({mk['total_marks']} Marks)"),
                        style="Heading 2",
                    )
                    _add_rich_runs(doc.add_paragraph(style="Normal"), mk["instructions"])
                    _render_question_list(doc, f"Mock Examination {idx}", mk["questions"],
                                          spec.TIERS["Mock"][1], img_path_map, tmp_dir)
                doc.add_page_break()

            fbank = getattr(extras_mod, "FORMULA_BANK", [])
            if fbank:
                doc.add_paragraph("Formula and Key Ideas Reference", style="Heading 1")
                for sec_item in fbank:
                    _add_data_table(doc, ["Concept / Topic", "Formula, Rule or Key Mathematical Idea"],
                                    sec_item["rows"], caption=sec_item["title"], accent=spec.GREEN)
                doc.add_page_break()

        # Complete Answers & Worked Solutions (lightweight paragraphs instead of multi-page tables!)
        doc.add_paragraph("Complete Answers, Full Worked Solutions & Mark Schemes", style="Heading 1")
        all_gloss = {}
        for ch_idx, (mod_name, ch_title, _br_name) in enumerate(chapter_modules, start=1):
            mod = importlib.import_module(mod_name)
            ans_rows = getattr(mod, "ANSWERS", [])
            if ans_rows:
                _render_answers_list(doc, f"Chapter {ch_idx:02d} \u00b7 {ch_title}", ans_rows)
            for t, d in getattr(mod, "GLOSSARY", []):
                all_gloss[t] = d

        if extras_mod is not None and getattr(extras_mod, "EXTRAS_ANSWERS", None):
            _render_answers_list(doc, "Cumulative Reviews & Mock Examinations", extras_mod.EXTRAS_ANSWERS)

        doc.add_page_break()
        doc.add_paragraph("Master Alphabetical Glossary", style="Heading 1")
        if all_gloss:
            _add_data_table(doc, ["Term", "Definition"],
                            sorted(all_gloss.items(), key=lambda kv: kv[0].lower()),
                            accent=spec.GREEN)

        doc.save(docx_path)

        # Optional per-chapter .docx split for instant single-chapter opening
        chapter_files = []
        if chapters_dir:
            os.makedirs(chapters_dir, exist_ok=True)
            # Clean any stale chapter files first
            for fn in os.listdir(chapters_dir):
                if fn.endswith(".docx"):
                    os.remove(os.path.join(chapters_dir, fn))

            for ch_idx, (mod_name, ch_title, _br_name) in enumerate(chapter_modules, start=1):
                if ch_idx not in chapter_ast:
                    continue
                printed = chapter_ast[ch_idx]["meta"].get("chapter_no", ch_idx)
                ch_title = chapter_ast[ch_idx]["meta"].get("title", ch_title)
                cdoc = _setup_new_doc()
                ch_img_map = {}
                _write_chapter_to_doc(cdoc, printed, chapter_ast[ch_idx], ch_img_map, tmp_dir)
                mod = importlib.import_module(mod_name)
                ans_rows = getattr(mod, "ANSWERS", [])
                if ans_rows:
                    cdoc.add_page_break()
                    cdoc.add_paragraph(f"Chapter {printed:02d} \u2014 Verified Answers & Worked Solutions", style="Heading 2")
                    _render_answers_list(cdoc, None, ans_rows)
                slug = _slugify(ch_title)
                cpath = os.path.join(chapters_dir, f"MYP{spec.BOOK_LEVEL}_Ch{printed:02d}_{slug}.docx")
                cdoc.save(cpath)
                chapter_files.append(cpath)

            if extras_mod is not None:
                bdoc = _setup_new_doc()
                b_img_map = {}
                bdoc.add_paragraph(f"{spec.BOOK_TITLE} \u2014 Cumulative Reviews, Mock Exams & Reference", style="Heading 1")
                for idx, rev in enumerate(getattr(extras_mod, "CUMULATIVE_REVIEWS", []), start=1):
                    bdoc.add_paragraph(plain(f"Cumulative Review {idx}: {rev['title']}"), style="Heading 2")
                    _render_question_list(bdoc, f"Cumulative Review {idx}", rev["questions"],
                                          spec.GREEN, b_img_map, tmp_dir)
                for idx, mk in enumerate(getattr(extras_mod, "MOCK_EXAMS", []), start=1):
                    bdoc.add_paragraph(plain(f"Mock Examination {idx}: {mk['title']}"), style="Heading 2")
                    _add_rich_runs(bdoc.add_paragraph(style="Normal"), mk["instructions"])
                    _render_question_list(bdoc, f"Mock Examination {idx}", mk["questions"],
                                          spec.TIERS["Mock"][1], b_img_map, tmp_dir)
                if getattr(extras_mod, "EXTRAS_ANSWERS", None):
                    bdoc.add_page_break()
                    _render_answers_list(bdoc, "Reviews & Mock Examinations \u2014 Complete Mark Schemes",
                                         extras_mod.EXTRAS_ANSWERS)
                bpath = os.path.join(chapters_dir, f"MYP{spec.BOOK_LEVEL}_BackMatter_Reviews_Mocks_Solutions.docx")
                bdoc.save(bpath)
                chapter_files.append(bpath)

    _PNG_CACHE.clear()
    return chapter_files
