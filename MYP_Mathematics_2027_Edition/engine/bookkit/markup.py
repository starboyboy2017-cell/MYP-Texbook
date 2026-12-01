"""Inline markup with zero-tofu glyph fallback and [EXTENDED] badge support."""
import re
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_JUSTIFY
from . import spec, fonts


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _fallback_wrap(text):
    fonts.register()
    cmap = fonts.TEXT_CMAP
    out = []
    for ch in text:
        code = ord(ch)
        if code >= 128 and code not in cmap and ch not in ("\n", "\r", "\t"):
            out.append(f'<font name="Sym">{ch}</font>')
        else:
            out.append(ch)
    return "".join(out)


_LATEX_FALLBACKS = (
    (r"\\ge\b", "\u2265"),
    (r"\\geq\b", "\u2265"),
    (r"\\le\b", "\u2264"),
    (r"\\leq\b", "\u2264"),
    (r"\\neq\b", "\u2260"),
    (r"\\ne\b", "\u2260"),
    (r"\\times\b", "\u00d7"),
    (r"\\div\b", "\u00f7"),
    (r"\\pm\b", "\u00b1"),
    (r"\\approx\b", "\u2248"),
    (r"\\setminus\b", "\u2216"),
)


def _clean_latex(s):
    for pat, rep in _LATEX_FALLBACKS:
        s = re.sub(pat, rep, s)
    return s



# ---------------------------------------------------------------------------
# Post-resequencing chapter-reference rewriting
# ---------------------------------------------------------------------------
import contextvars as _ctx

CHREF_CTX = _ctx.ContextVar("chref_ctx", default=None)
"""Set to {"auth_to_final": {6: 4}, "content_prefix": "ch"} by the build runner.

When active, every prose reference of the form
    Chapter 6 / Chapters 6 & 8 / MYP 3 Chapters 3, 6 & 9 / Section 6.2
is rewritten to the chapter number the content now occupies in the published
sequence, so the printed text keeps pointing at the right place after units
re-order the book.
"""

_ORD = __import__("re")


def map_chapter_text(text):
    ctx = CHREF_CTX.get()
    if not ctx:
        return text
    level_maps = ctx.get("level_maps") or {}
    own = ctx.get("auth_to_final") or {}
    if not own and not level_maps:
        return text

    def _fix(m):
        head = m.group("head")
        run = m.group("run")
        lvl_m = _ORD.search(r"MYP\s*(?:Mathematics\s*)?([1-5])", head)
        amap = own
        if lvl_m:
            amap = level_maps.get(int(lvl_m.group(1)), {})
        if not amap:
            return m.group(0)
        # walk the run left-to-right, mapping every integer once
        out, changed, last = [], False, 0
        for tok in _ORD.finditer(r"\d{1,2}|[^0-9]+", run):
            s = tok.group(0)
            if s.isdigit():
                f = amap.get(int(s), int(s))
                changed = changed or (f != int(s))
                out.append(str(f))
                last = tok.end()
            else:
                out.append(s)
        return head + "".join(out) if changed else m.group(0)

    # "MYP 3 Chapters 5 & 8", "MYP Mathematics 1 Chapter 13", "Chapter 9", "Chapters 9-10"
    pat = _ORD.compile(
        r"(?P<head>(?:MYP\s*(?:Mathematics\s*)?[1-5]\s+)?Chapters?\s+)"
        r"(?P<run>\d{1,2}(?:\s*(?:[&,\u2013\-]|and)\s*\d{1,2})*)"
    )
    text = pat.sub(_fix, str(text))
    # eAssessment simulator labels: "CH 9.3" -> "CH <final>.3"
    def _fix_ch(m):
        amap = own
        if not amap:
            return m.group(0)
        return f"{m.group(1)}{amap.get(int(m.group(2)), int(m.group(2)))}."
    return _ORD.sub(r"(?P<h>\bCH\s+)(?P<n>\d{1,2})\.", lambda m: _fix_ch(m), text)


def inline(text, math=False):
    t = re.sub(r"``+", "`", _clean_latex(str(map_chapter_text(text))))
    t = t.replace("---", "\u2014").replace("--", "\u2013")
    t = re.sub(r"\.\.\.", "\u2026", t)
    t = esc(t)
    t = _fallback_wrap(t)
    t = t.replace("[EXTENDED]", '<font name="Inter-Bold" size="7.2" color="#8A6421">[EXTENDED]</font>')
    t = re.sub(r"\^\{([^{}]*)\}", lambda m: f"<super rise=3.1 size=6.3>{m.group(1)}</super>", t)
    t = re.sub(r"\^([0-9A-Za-z+\-]+)", lambda m: f"<super rise=3.1 size=6.3>{m.group(1)}</super>", t)
    t = re.sub(r"_\{([^{}]*)\}", lambda m: f"<sub rise=-1.7 size=6.3>{m.group(1)}</sub>", t)
    t = re.sub(r"(?<=[A-Za-z0-9)])_([0-9A-Za-z+\-]+)", lambda m: f"<sub rise=-1.7 size=6.3>{m.group(1)}</sub>", t)
    t = re.sub(r"`([^`]*)`", lambda m: f'<font name="SourceSerifItalic">{m.group(1).replace("*", chr(0xE000))}</font>', t)
    t = re.sub(r"\*\*\*([^*]+)\*\*\*", r"<b><i>\1</i></b>", t)
    t = re.sub(r"\*\*(.+?)\*\*(?!\*)", r"<b>\1</b>", t)
    t = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", t)
    t = t.replace(chr(0xE000), "*")
    return t


_SUP_MAP = str.maketrans("0123456789+-nxyzabkm", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ⁿˣʸᶻᵃᵇᵏᵐ")
_SUB_MAP = str.maketrans("0123456789+-nijk", "₀₁₂₃₄₅₆₇₈₉₊₋ₙᵢⱼₖ")


def plain(text):
    t = _clean_latex(str(map_chapter_text(text)))
    t = t.replace("---", "\u2014").replace("--", "\u2013").replace("...", "\u2026")
    t = re.sub(r"\^\{([^{}]*)\}", lambda m: m.group(1).translate(_SUP_MAP), t)
    t = re.sub(r"\^([0-9+-nxyzabkm]+)", lambda m: m.group(1).translate(_SUP_MAP), t)
    t = re.sub(r"_\{([^{}]*)\}", lambda m: m.group(1).translate(_SUB_MAP), t)
    t = re.sub(r"(?<=[A-Za-z0-9)])_([0-9+-nijk]+)", lambda m: m.group(1).translate(_SUB_MAP), t)
    s = re.sub(r"`([^`]*)`", r"\1", t)
    s = re.sub(r"\*\*\*([^*]+)\*\*\*", r"\1", s)
    s = re.sub(r"\*\*(.+?)\*\*(?!\*)", r"\1", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"\1", s)
    return s


def style(name="body", **kw):
    fonts.register()
    base = dict(fontName="SourceSerif", fontSize=spec.SZ_BODY, leading=spec.LD_BODY,
                textColor=spec.INK, alignment=TA_JUSTIFY, spaceBefore=0, spaceAfter=0,
                hyphenationLang="en_GB", embeddedHyphenation=1, uriWasteReduce=0.3,
                splitLongWords=1)
    presets = {
        "body":    {},
        "body_l":  dict(alignment=TA_LEFT),
        "lead":    dict(fontSize=spec.SZ_LEAD, leading=spec.LD_LEAD, textColor=spec.INK_SOFT,
                        alignment=TA_LEFT),
        "small":   dict(fontSize=spec.SZ_SMALL, leading=spec.LD_SMALL),
        "item":    dict(fontSize=spec.SZ_ITEM, leading=spec.LD_ITEM, alignment=TA_LEFT),
        "panel":   dict(fontSize=spec.SZ_SMALL + 0.45, leading=spec.LD_SMALL + 1.4,
                        alignment=TA_LEFT),
        "caption": dict(fontName="Inter", fontSize=spec.SZ_CAPTION, leading=spec.LD_CAP,
                        textColor=spec.INK_MUTE, alignment=TA_LEFT),
        "label":   dict(fontName="Inter-Semi", fontSize=spec.SZ_LABEL,
                        leading=spec.SZ_LABEL * 1.6, textColor=spec.GOLD_DEEP,
                        alignment=TA_LEFT),
        "table":   dict(fontSize=spec.SZ_TABLE, leading=spec.LD_TABLE, alignment=TA_LEFT),
        "table_h": dict(fontName="Inter-Semi", fontSize=spec.SZ_TABLE - 0.5,
                        leading=spec.LD_TABLE, textColor=spec.GREEN, alignment=TA_LEFT),
    }
    base.update(presets.get(name, {}))
    base.update(kw)
    return ParagraphStyle(name + str(abs(hash(tuple(sorted((k, str(v)) for k, v in kw.items())))))[:8], **base)
