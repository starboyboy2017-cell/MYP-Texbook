# -*- coding: utf-8 -*-
"""Builds the 10 student books (PDF). Run: python build_student.py [level ...]"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import theme
from theme import INK, TEAL, SUN, TERRA, CREAM, PARCH, FOREST, STONE, LEVEL_DOM
from reportlab.lib.pagesizes import A4
PAGE_W, PAGE_H = A4
import docgen
from docgen import *
import excore
import pedal
import stories as stories_mod
from plan_data_bridge import LEVELS
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.platypus import *
from reportlab.platypus.flowables import Flowable, HRFlowable
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib.colors import HexColor, white
from reportlab.pdfgen import canvas as pdfcanvas
from reportlab.graphics import renderPDF
from svglib.svglib import svg2rlg

rng_collection = random.Random()

def spaced_caps(s, gap=" "):
    return gap.join(list(s))

def character_drawing(name, height_pt):
    base = os.path.dirname(os.path.abspath(__file__)) + "/../../assets/characters/" + name + ".svg"
    d = svg2rlg(base)
    scale = height_pt / d.height
    d.scale(scale, scale)
    return d

# ---------------- cover ----------------
def _band_text(dom):
    """Pick the readable text colour for the dominant band: INK on light bands,
    CREAM on dark bands (WCAG-style contrast, pick the better ratio)."""
    import math
    def lum(hexcol):
        h = hexcol.lstrip("#")
        vals = []
        for i in (0, 2, 4):
            v = int(h[i:i+2], 16) / 255.0
            vals.append(v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4)
        return 0.2126 * vals[0] + 0.7152 * vals[1] + 0.0722 * vals[2]
    def ratio(l1, l2):
        hi, lo = (max(l1, l2), min(l1, l2))
        return (hi + 0.05) / (lo + 0.05)
    ink_l = lum("#22303A"); cream_l = lum("#FBF7EF"); band_l = lum(dom)
    return "#22303A" if ratio(band_l, ink_l) >= ratio(band_l, cream_l) else "#FBF7EF"

def cover_painter(lvl, kind="student"):
    if kind == "method":
        lvl = dict(lvl); lvl["n"] = 6
    dom = LEVEL_DOM[lvl["n"]]
    band_text = _band_text(dom)
    light = theme.ACCENT_LIGHT[lvl["n"]]
    if kind == "method":
        level_label = "GUIDE"
        cls_line = "Méthodologique général · General methodology"
        age_line = "Enseignants, directeurs, parents · Teachers, leaders, parents"
    else:
        level_label = f"NIVEAU {lvl['n']}"
        cls_line = f"{lvl['classe_en']} · {lvl['classe_bj']}"
        age_line = lvl["age"]
    def on_page(canv, doc):
        W, H = A4
        canv.saveState()
        # background
        canv.setFillColor(HexColor(CREAM.hexval() if hasattr(CREAM,'hexval') else "#FBF7EF")); canv.setFillColor(HexColor("#FBF7EF")); canv.rect(0,0,W,H,fill=1,stroke=0)
        # dominant band
        canv.setFillColor(HexColor(dom)); canv.rect(0, H*0.30, W, H*0.20, fill=1, stroke=0)
        canv.setFillColor(HexColor(light)); canv.rect(0, H*0.30, W, 10, fill=1, stroke=0)
        # kind eyebrow
        canv.setFillColor(HexColor(band_text))
        canv.setFont("Sans-Bold", 10.5)
        eyebrow = {"guide": "GUIDE DE L'ENSEIGNANT · TEACHER GUIDE", "method": "GUIDE MÉTHODOLOGIQUE · METHODOLOGY GUIDE"}.get(kind, "MANUEL SCOLAIRE · STUDENT BOOK")
        canv.drawCentredString(W/2, H*0.4885, spaced_caps(eyebrow))
        # centre logo (provided by the centre, 2026-11)
        import os as _os
        _root = _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
        _logo = _os.path.join(_root, "assets", "logo-icon.png")
        try:
            canv.drawImage(_logo, 28, H-134, width=106, height=106, mask="auto", preserveAspectRatio=True, anchor="c")
        except Exception:
            pass
        # collection title
        canv.setFillColor(INK)
        canv.setFont("Sans-Bold", 52); canv.drawString(150, H-120, "ABACUS")
        canv.setFont("Sans-Bold", 52); canv.drawString(150, H-178, "MENTAL MATH")
        canv.setFillColor(HexColor(dom)); canv.rect(152, H-192, 240, 7, fill=1, stroke=0)
        # level + class inside band
        canv.setFillColor(HexColor(band_text))
        canv.setFont("Sans-Bold", 34); canv.drawCentredString(W/2, H*0.435, level_label)
        canv.setFont("Serif-Italic", 17); canv.drawCentredString(W/2, H*0.385, cls_line)
        canv.setFont("Serif", 9.5); canv.drawCentredString(W/2, H*0.345, age_line)
        # abacus art
        import abacus as ab
        svg = ab.abacus_svg(2026, rods=17)
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False, prefix="amm_cov_") as f:
            f.write(svg); tmp = f.name
        d = svg2rlg(tmp)
        tw = 400.0
        sc = tw / d.width
        d.scale(sc, sc)
        renderPDF.draw(d, canv, (W-tw)/2, H*0.075)
        # characters along the bottom
        n = lvl["n"]
        cast = ["senami","dossou","maya","zan"] if n >= 2 else ["senami","dossou","maya","zan"]
        gap = 30
        ch_h = 74 if n >= 7 else (96 if n <= 2 else 84)
        # compute total width roughly
        from reportlab.pdfbase.pdfmetrics import stringWidth
        xs = [W*0.16, W*0.38, W*0.60, W*0.82]
        for x, name in zip(xs, cast):
            d = character_drawing(name, ch_h)
            renderPDF.draw(d, canv, x - d.width/2, 26)
        # author line
        canv.setFillColor(INK); canv.setFont("Sans-Bold", 13.5)
        canv.drawCentredString(W/2, 240, spaced_caps("MOUKODDIM SADIKOU"))
        canv.setFont("Serif-Italic", 8.5)
        canv.drawCentredString(W/2, 226, "Mathematics and abacus Teacher")
        canv.setFont("Mono", 8)
        canv.drawString(34, 24, "FR | EN — Bilingue")
        canv.drawRightString(W-34, 24, "2026")
        canv.restoreState()
    return on_page

def back_cover_painter(lvl, kind="student"):
    if kind == "method":
        lvl = dict(lvl); lvl["n"] = 6
    dom = LEVEL_DOM[lvl["n"]]
    if kind == "guide":
        blurb_fr = "Le guide de l'enseignant : plan de chaque leçon, erreurs fréquentes et remédiation, différenciation, questions à poser, corrigés intégraux, test de placement et suivi de classe. Bilingue FR/EN — un ouvrage indépendant."
        blurb_en = "The teacher guide: every lesson planned — common errors and fixes, differentiation, questions to ask, complete answer keys, placement test and class tracking. Bilingual FR/EN — an independent publication."
    elif kind == "method":
        blurb_fr = "Le Guide méthodologique général : la philosophie, la séquence Touche → Vois → Calcule, la progression verrouillée, l'évaluation, l'anzan, la compétition, l'alignement des programmes et l'organisation d'un centre. Bilingue FR/EN."
        blurb_en = "The General Methodology Guide: the philosophy, the Touch it → See it → Solve it sequence, the locked progression, assessment, anzan, competition, curriculum alignment and how to run a centre. Bilingual FR/EN."
    else:
        blurb_fr = "Apprends le calcul mental avec l'abacus : technique après technique, du premier geste jusqu'à la vitesse. Bilingue FR/EN, aligné sur les programmes du Bénin (équivalents NCERT) et le MYP — un ouvrage indépendant."
        blurb_en = "Learn mental arithmetic with the abacus: technique by technique, from the first gesture to full speed. Bilingual FR/EN, aligned to the Bénin curriculum (NCERT equivalents) and the MYP — an independent publication."
    def on_page(canv, doc):
        W, H = A4
        canv.saveState()
        canv.setFillColor(HexColor("#FBF7EF")); canv.rect(0,0,W,H,fill=1,stroke=0)
        import os as _os
        _root = _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
        _logo = _os.path.join(_root, "assets", "logo-full.png")
        lw = 150.0
        try:
            canv.drawImage(_logo, (W-lw)/2, H-58-lw, width=lw, height=lw, mask="auto", preserveAspectRatio=True, anchor="c")
        except Exception:
            pass
        # blurb two columns
        canv.setFillColor(INK); canv.setFont("Serif", 10.5)
        def wrap_text(text, x, y, maxw, font, size, leading):
            words = text.split()
            lines, cur = [], ""
            from reportlab.pdfbase.pdfmetrics import stringWidth
            for w in words:
                trial = (cur + " " + w).strip()
                if stringWidth(trial, font, size) <= maxw:
                    cur = trial
                else:
                    lines.append(cur); cur = w
            lines.append(cur)
            yy = y
            for line in lines:
                canv.drawString(x, yy, line); yy -= leading
            return yy
        y = H-58-lw-24
        wrap_text(blurb_fr, 40, y, 240, "Serif", 10.5, 15)
        wrap_text(blurb_en, 316, y, 240, "Serif", 10.5, 15)
        canv.setFont("Serif-Italic", 8.5); canv.setFillColor(STONE)
        canv.drawString(40, y-140, "Édition 2026 — Abacus Mental Math Center of Benin")
        canv.drawString(40, y-155, "Ouvrage indépendant — aucune affiliation avec l'IBO ; références MYP pour alignement curriculaire uniquement.")
        canv.drawString(40, y-170, "Independent publication — no affiliation with the IBO; MYP references for curriculum alignment only.")
        # reserved barcode
        canv.setStrokeColor(INK); canv.setLineWidth(1.1); canv.setDash(4,3)
        canv.roundRect(W-240, 60, 200, 84, 6, fill=0, stroke=1)
        canv.setDash()
        canv.setFillColor(STONE); canv.setFont("Sans-Bold", 7)
        canv.drawCentredString(W-140, 116, "EMPLACEMENT CODE-BARRES")
        canv.setFont("Sans", 5.8)
        canv.drawCentredString(W-140, 102, "barcode space — ISBN pending")
        canv.setFillColor(INK); canv.setFont("Mono", 8)
        canv.drawCentredString(W-140, 78, "ISBN 978-XX-XXXX-XXX-X")
        canv.restoreState()
    return on_page

# ============================================================ front matter
def legal_page(lvl):
    dom = LEVEL_DOM[lvl["n"]]
    n = lvl["n"]
    fs = []
    fs.append(P(f"<font size=15 color='#22303A'><b>Mentions légales · Publishing note</b></font>"))
    fs.append(HRFlowable(width="100%", thickness=0.7, color=INK, spaceAfter=10))
    fs.append(P("<b>Abacus Mental Math — Niveau %d · %s / %s</b><br/>Édition 2026 — Abacus Mental Math Center of Benin<br/>Auteur : Moukoddim SADIKOU — Mathematics and abacus Teacher" % (n, lvl["classe_en"], lvl["classe_bj"])))
    fs.append(P("<b>FR</b> — Ouvrage indépendant. Aucune affiliation, approbation ou certification par l'IBO ni par un éditeur tiers. Les références à l'IB MYP servent exclusivement d'alignement curriculaire ; les équivalents NCERT sont marqués « équivalent ». Le logo du centre figure en couverture et en quatrième de couverture, avec l'accord écrit du centre."))
    fs.append(P("<b>EN</b> — An independent publication. No affiliation with, endorsement by, or certification by the IBO or any third-party publisher is implied or claimed. References to the IB MYP are for curriculum alignment only; NCERT equivalents are marked 'equivalent'. The centre logo appears on the front and back covers, with the centre's written agreement."))
    fs.append(P("<b>FR</b> — Impression : noir et blanc recommandée ; les photographies de billes ciel (rouge brique) et billes terre (bleu pétrole) restent distinguables en photocopie grâce à leur motif central (ciel : point ; terre : ligne)."))
    fs.append(P("<b>EN</b> — Printing: black-and-white recommended; heaven (brick red) and earth (petrol blue) beads remain distinguishable in photocopier output thanks to their centre motif (heaven: dot; earth: dash)."))
    fs.append(P("<b>FR</b> — Alignement : référentiels Bénin 2004–2021 (aspects des 6e/5e/4e « à vérifier »), réforme 2025-2026 non encore publiée (« à réviser »). Niveaux KG–N10 pour ≈ 5 à 14 ans."))
    fs.append(P("<b>EN</b> — Alignment: Bénin 2004–2021 frameworks (aspects of 6e/5e/4e 'to be verified'); 2025-2026 reform not yet published ('to be revised'). Levels KG–N10 for ages ≈ 5 to 14."))
    fs.append(Spacer(1, 12))
    fs.append(P("<b>ISBN</b> : à attribuer · to be assigned — 2026"))
    return fs

def welcome_pages(lvl):
    dom = LEVEL_DOM[lvl["n"]]; n = lvl["n"]
    fs = []
    fs.append(P('<font size=17 color="#22303A"><b>Bienvenue ! · Welcome!</b></font>'))
    fs.append(Spacer(1, 4))
    if n == 1:
        fr = "Bonjour, toi ! Ici, on apprend à calculer avec un abacus — un grand cadre de bois et de jolies billes. Tu vas toucher, regarder, calculer : dans cet ordre. Tes doigts vont devenir très rapides. Sènami, Dossou et Zan t'accompagnent."
        en = "Hello, you! Here we learn to calculate with an abacus — a big wooden frame with lovely beads. You will touch, look, solve: in that order. Your fingers will become very quick. Sènami, Dossou and Zan are with you."
    elif n <= 6:
        fr = "Bienvenue dans le monde des billes. Chaque séance suit le même chemin : tu touches d'abord, tu vois ensuite, tu calcules enfin. Plus tu pratiques, plus tes mains comprennent — et plus ton cerveau retient."
        en = "Welcome to the world of the beads. Every session follows the same path: you touch first, you see next, you solve at last. The more you practise, the more your hands understand — and the more your brain keeps."
    else:
        fr = "Bienvenue. Dans ce niveau, le geste devient invisible : tu visualiseras la tige, tu prévoiras la retenue avant de bouger, tu reliras le résultat sans vérifier — parce que tu sauras que tu ne t'es pas trompé. Le chemin reste le même : technique, régularité, vérification."
        en = "Welcome. At this level the gesture becomes invisible: you will picture the rod, anticipate the carry before you move, and read the result without checking — because you will know you did not slip. The path stays the same: technique, regularity, verification."
    fs.append(P("<b>FR —</b> " + fr))
    fs.append(P("<b>EN —</b> " + en, "body-sm"))
    fs.append(Spacer(1, 6))
    # how to use
    fs.append(P('<font size=13 color="#155E75"><b>Comment utiliser ce livre · How to use this book</b></font>'))
    steps = [
        ("TOUCHE", "TOUCH IT", TERRA, "Manipule l'abacus avant de l'écrire. Le geste précède le calcul.", "Handle the abacus before writing. The gesture comes before the calculation."),
        ("VOIS", "SEE IT", TEAL, "Regarde le dessin AVANT / APRÈS : tes yeux apprennent avec tes mains.", "Study the BEFORE / AFTER drawing: your eyes learn with your hands."),
        ("CALCULE", "SOLVE IT", SUN, "Entraîne-toi sur trois paliers : Échauffement, Entraînement, Défi.", "Practise through three tiers: Warm-up, Core, Challenge."),
        ("LIEN MATHS", "MATH LINK", SUN, "Le pont avec ta classe : estime, décompose, vérifie.", "The bridge to your class: estimate, split, check."),
        ("FLASH", "FLASH", INK, "10 calculs minute : la rapidité vient de la justesse répétée.", "Ten timed sums: speed comes from repeated accuracy."),
        ("AUTO-ÉVAL", "SELF-CHECK", FOREST, "« Je peux… » : coche honnêtement — sinon, revois la leçon.", "'I can…': tick honestly — otherwise, revisit the lesson."),
    ]
    for tag, tag_en, color, fr2, en2 in steps:
        t = Table([[Tag(tag, color), P(f"<b>{tag_en}</b><br/><font size=9>{fr2}</font><br/><font size=8 color='#8A8A7A'><i>{en2}</i></font>", "body-sm")]], colWidths=[86, None])
        t.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"MIDDLE"),("LEFTPADDING",(0,0),(-1,-1),0),("RIGHTPADDING",(0,0),(-1,-1),0),("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4)]))
        fs.append(t)
    fs.append(PageBreak())
    # abacus page
    fs.append(P('<font size=13 color="#155E75"><b>Ton abacus · Your abacus</b></font>'))
    fs.append(P("L'abacus de la collection a <b>17 tiges</b>. Sur chaque tige : <b>une bille ciel</b> (valeur <b>5</b>) et <b>quatre billes terre</b> (valeur <b>1</b> chacune). La bille compte quand elle est contre la barre. · The abacus of this collection has <b>17 rods</b>. On each rod: <b>one heaven bead</b> (worth <b>5</b>) and <b>four earth beads</b> (worth <b>1</b> each). A bead counts when it is against the bar."))
    fs.append(AbacusFig(46, 470))
    fs.append(P("<b>1 — Tige des unités pointée · Units rod dotted</b> — le point sous la tige marque la position des unités (les décimales vont à droite du point dès le Niveau 6). · The dot under the rod marks the units place (decimals go to the right of the dot from Level 6).", "body-sm"))
    fs.append(P("<b>2 — Les doigts · Fingers</b> — pouce : faire monter les billes · thumb: move beads up ; index : faire descendre les billes · index finger: move beads down ; jamais les deux mains en même temps au début. · never both hands at once at the beginning.", "body-sm"))
    fs.append(P("<b>3 — La posture · Posture</b> — assis droit, pieds au sol, épaules relâchées, abacus bien à plat. · Sit upright, feet flat, shoulders relaxed, abacus flat on the table.", "body-sm"))
    fs.append(PageBreak())
    # characters page
    fs.append(P('<font size=13 color="#155E75"><b>Les guides · The guides</b></font>'))
    chars = [("senami","Sènami","Touche · Touch it","Garde les mains sur l'abacus ; calme, précise.","Keeps her hands on the abacus; calm, precise."),
             ("dossou","Dossou","Vois · See it","« Et si ? » — il pointe les dessins et pose les questions.","'What if?' — he points at the drawings and asks questions."),
             ("maya","Maya","Calcule · Solve it","Le crayon toujours prêt ; elle vérifie tout ce qui est écrit.","Pencil always ready; she checks everything that is written."),
             ("zan","Zan","Anzan & compétition","Un petit abacus bavard qui « voit » les nombres.","A chatty little abacus who 'sees' the numbers.")]
    for fname, nm, role, fr3, en3 in chars:
        d = character_drawing(fname, 62)
        t = Table([[DrawingFlow(d), P(f"<b>{nm}</b> — {role}<br/><font size=9>{fr3}</font><br/><font size=8 color='#8A8A7A'><i>{en3}</i></font>","body-sm")]], colWidths=[70, None])
        t.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"MIDDLE"),("LEFTPADDING",(0,0),(-1,-1),0)]))
        fs.append(t)
        fs.append(Spacer(1, 4))
    fs.append(PageBreak())
    return fs

class DrawingFlow(Flowable):
    def __init__(self, drawing):
        super().__init__(); self.d = drawing
        self.width = drawing.width; self.height = drawing.height
    def draw(self):
        renderPDF.draw(self.d, self.canv, 0, 0)

# ============================================================ TOC & placement
def toc_flowables(lvl):
    from reportlab.platypus.tableofcontents import TableOfContents
    toc = TableOfContents()
    toc.levelStyles = [ParagraphStyle("toc1", fontName="Sans-Bold", fontSize=10.5, leading=19, textColor=INK, leftIndent=6),
                       ParagraphStyle("toc2", fontName="Serif", fontSize=8.5, leading=12.5, textColor=STONE, leftIndent=22)]
    toc.dotsMinLevel = 0
    fs = [P('<font size=17 color="#22303A"><b>Sommaire · Contents</b></font>'), Spacer(1, 8), toc]
    return fs

def placement_test(lvl):
    n = lvl["n"]; kg = bool(lvl.get("kg"))
    fs = []
    fs.append(P('<font size=17 color="#22303A"><b>Test de placement · Placement test</b></font>'))
    fs.append(P('<font size=10 color="#155E75">≤ 30 minutes · 30 minutes maximum · <b>Corrigé : voir le guide enseignant</b> · Answer key: in the teacher guide</font>'))
    fs.append(Spacer(1, 4))
    fs.append(P("Commence par la partie la plus facile. Ton enseignant écoute et observe — ce test n'a pas de note, il indique seulement où commencer. · Start with the easiest part. Your teacher listens and watches — this test has no grade; it only tells us where to begin."))
    if kg:
        fs.append(P("<b>FR — Observation (KG)</b> : compter 1 à 5 (objets réels) · reconnaître les chiffres 0–9 · montrer le 4 avec des gommettes · tenir l'abacus · nommer « bille ciel ». <b>EN</b>: count 1–5 (real objects) · recognise digits 0–9 · show 4 with stickers · hold the abacus · name 'heaven bead'."))
        fs.append(P("Résultat : le maître coche le premier palier NON acquis ; l'élève commence à ce palier. · The teacher ticks the first tier NOT acquired; the pupil starts at that tier."))
        return fs
    rng = random.Random(20261129 + n)
    tiers = [
        ("Palier 1 — Familier de l'abacus · Familiar with the abacus", ["1+1","2+3","4+1","9−1","3+2","2+2"]),
        ("Palier 2 — Petits Amis · Small Friends", ["4+3","2+4","9−3","5+3","3+3","4+2"]),
        ("Palier 3 — Grands Amis · Big Friends", ["8+6","13−6","9+7","15−8","7+9","12−5"]),
        ("Palier 4 — Grands Nombres · Large numbers", ["34+25","58+17","76−29","120+35","214−48","305+128"]),
        ("Palier 5 — Décimaux · Decimals", ["1.5+2.25","3.4−1.2","0.7+0.8","2.05+1.5","4.6−2.75","1.25+3.5"]),
    ]
    for t, items in tiers:
        fs.append(Spacer(1, 6))
        fs.append(palier_bar(t, PARCH.hexval().replace("0x","#") if hasattr(PARCH,'hexval') else "#EDE6D6", PAGE_W-2*M))
        for i in range(0, 6, 3):
            row = items[i:i+3]
            cells = []
            for ex in row:
                cells.append(P(f"<b>{ex}</b> = ______", "cell"))
            tab = Table([cells], colWidths=[(PAGE_W-2*M)/3]*3)
            tab.setStyle(TableStyle([("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6),("LEFTPADDING",(0,0),(-1,-1),2)]))
            fs.append(tab)
        fs.append(P("<font size=7 color='#8A8A7A'>6 exercices · ≥ 5/6 pour passer au palier suivant · 6 exercises · 5/6 or more to move on</font>", "body-sm"))
    fs.append(Spacer(1, 10))
    t = colored_box([P("<b>Règle de reprise · Resumption rule</b><br/>Si un palier échoue, on reprend la Passerelle à ce palier-là — même en Grade 9. · If a tier is not acquired, the Bridge Module is re-entered at that tier — even in Grade 9.", "body-sm")], HexColor("#FFF3BE"), HexColor(SUN.hexval().replace("0x","#") if hasattr(SUN,'hexval') else "#F2A104"), PAGE_W-2*M)
    fs.append(t)
    return fs

# ============================================================ Passerelle
def passerelle(lvl):
    n = lvl["n"]
    fs = []
    fs.append(P('<font size=17 color="#22303A"><b>Passerelle · Bridge Module</b></font>'))
    fs.append(P('<font size=10 color="#155E75">Module de reprise à zéro · Zero-base catch-up module · 30–60 pages · ≥ 300 exercices</font>'))
    fs.append(Spacer(1, 4))
    if n <= 7:
        tone = "Retrouve ici, étape par étape, toutes les techniques dont tu vas te servir. Va à ton rythme : tu valides un palier à 9/10 avant de passer au suivant ; sinon, fais la série de renfort — sans honte, avec courage."
        tone_en = "Find here, step by step, every technique you will use. Your pace: clear a tier at 9/10 before moving on; otherwise, do the remedial series — no shame, with courage."
    else:
        tone = "Module express pour reprendre les bases sans détour. Chaque palier se valide à 9/10 ; en dessous, la série de renfort te remet en selle. Ton niveau scolaire ne t'exempte pas de la méthode : il t'en donne juste moins besoin — pas zéro."
        tone_en = "Express module to rebuild the foundations with no detours. Each tier clears at 9/10; below that, the remedial series gets you back in the saddle. Your school level does not exempt you from the method — it just means you need it less, not never."
    fs.append(P(f"<b>FR —</b> {tone}"))
    fs.append(P(f"<b>EN —</b> {tone_en}", "body-sm"))
    fs.append(Spacer(1, 4))
    fs.append(P("<b>Plan des 5 paliers · The 5 tiers</b>"))
    tiers = [("1","Directs & Petits Amis — +/− jusqu'à 20 · Directs & Small Friends up to 20","DIRECT"),
             ("2","Grands Amis — retenues & emprunts · Big Friends — carries and borrows","BIG"),
             ("3","Amis mixtes & nombres jusqu'à 1000 · Mixed Friends & numbers to 1000","MIXED"),
             ("4","Multiplication & division · Multiplication and division","MUL"),
             ("5","Décimaux & révision finale · Decimals and final review","DEC")]
    for i,(idx, label, cls) in enumerate(tiers):
        fs.append(P(f"<b>Palier {idx}</b> — {label}", "body-sm"))
    return fs

def passerelle_drill_pages(lvl):
    """Generate the drill pages (dense) + checkpoints; returns flowables."""
    n = lvl["n"]
    fs = []
    tier_specs = [
        ("Palier 1 — Directs & Petits Amis · Directs & Small Friends", "DIRECT", 2),
        ("Palier 2 — Grands Amis · Big Friends", "BIG", 3),
        ("Palier 3 — Amis mixtes · Mixed Friends", "MIXED", 4),
        ("Palier 4 — Multiplication & division · Multiplication and division", "MUL", 5),
        ("Palier 5 — Décimaux · Decimals", "DEC", 6),
    ]
    all_items = []
    for tier_idx, (label, cls, seedoff) in enumerate(tier_specs):
        fs.append(PageBreak())
        fs.append(P(f'<font size=14 color="#155E75"><b>{label}</b></font>'))
        ped = pedal.PEDAL.get(cls)
        fs.append(P(ped["touche_fr"]))
        fs.append(P(ped["touche_en"], "body-sm"))
        fs.append(Spacer(1, 2))
        rng = random.Random(910_000 + n * 977 + seedoff)
        items = []
        attempts = 0
        while len(items) < 75 and attempts < 40000:
            attempts += 1
            p = excore.gen_problem(rng, cls if cls != "MUL" else ("MUL" if rng.random() < 0.6 else "DIV"), max(2, n - 1), "E" if len(items) < 30 else ("C" if len(items) < 60 else "D"))
            if p is None: continue
            stim, ans, dec, _ = p
            if any(it["stimulus"] == stim for it in items): continue
            items.append({"stimulus": stim, "answer": ans, "palier": "E" if len(items) < 30 else ("C" if len(items) < 60 else "D"), "cls": cls, "review": False})
        for k, it in enumerate(items):
            it["id"] = f"N{n:02d}-P{tier_idx+1}-{k+1:02d}"
        all_items += items
        # dense grid 2 cols
        fs += exercise_grid(items, n, kg=(n <= 2), roomy=(n >= 3))
        # checkpoint
        fs.append(Spacer(1, 6))
        cp_items = items[:10]
        fs.append(palier_bar("Fiche de validation · Checkpoint — 10 questions, ≥ 9/10 pour continuer · 10 questions, 9/10 or more to continue", "#FFF3BE", PAGE_W-2*M))
        for k, it in enumerate(cp_items):
            fs.append(P(f"<b>{k+1}.</b>  {it['stimulus']} = ________", "cell"))
        fs.append(P("<font size=8 color='#8A8A7A'><i>Si moins de 9/10 : série de renfort ci-contre · fiche réponse dans le guide enseignant · If below 9/10: remedial series in the guide · Answer key in the teacher guide.</i></font>"))
    # remedial series
    fs.append(PageBreak())
    fs.append(P('<font size=14 color="#155E75"><b>Séries de renfort · Remedial series</b></font>'))
    fs.append(P("Si une fiche de validation est ratée, reprends la section concernée puis fais cette série avant de refaire la fiche. · If a checkpoint was missed, redo the matching section, then this series, before re-testing."))
    rng = random.Random(910_500 + n)
    rem = []
    attempts = 0
    review_classes = ["DIRECT","SMALL","BIG","MIXED","DEC"]
    while len(rem) < 130 and attempts < 70000:
        attempts += 1
        cls = rng.choice(review_classes)
        p = excore.gen_problem(rng, cls, max(1, n - 2), "E" if len(rem) < 60 else "C")
        if p is None: continue
        stim, ans, dec, _ = p
        if any(it["stimulus"] == stim for it in rem): continue
        rem.append({"stimulus": stim, "answer": ans, "palier": "E" if len(rem) < 60 else "C", "cls": cls, "review": True})
    for k, it in enumerate(rem):
        it["id"] = f"N{n:02d}-PR{k+1:03d}"
    all_items += rem
    fs += exercise_grid(rem, n, kg=False, dense=True, roomy=False)
    return fs, all_items

# ============================================================ exercise rendering
def exercise_grid(items, lvl_num, kg=False, dense=False, roomy=False):
    kg = kg or lvl_num <= 2
    stim_size = (16 if lvl_num <= 2 else 14.5) if kg else (15 if roomy else (15 if lvl_num <= 5 else (14 if dense else 13.5)))

    fs = []
    cell_w = (PAGE_W - 2*M) / (1 if kg else 2)
    order = ["E", "C", "D"]
    labels = {"E": "E — Échauffement · Warm-up", "C": "C — Entraînement · Core", "D": "D — Défi · Challenge"}
    fills = {"E": "#EDE6D6", "C": "#F3E9D2", "D": "#FFF3BE"}
    row_pad = ((11, 19) if lvl_num <= 2 else ((9, 19) if lvl_num >= 8 else (8, 17))) if kg else ((12, 23) if roomy else ((10, 19) if lvl_num <= 5 else ((7, 15) if dense else 11)))
    for tier in order:
        grp = [it for it in items if it["palier"] == tier]
        if not grp:
            continue
        fs.append(palier_bar(labels[tier], fills[tier], PAGE_W - 2*M))
        cells = []
        for it in grp:
            if kg and lvl_num >= 6:
                cell = Paragraph(f"<font face='Mono' size=6.3 color='#8A8A7A'>{it['id']}</font>　<font size=13 face='Serif-Bold'>{it['stimulus']}</font> = <font size=12>____________</font>", ST["cell"])
            elif kg:
                cell = Paragraph(f"<font face='Mono' size=7.2 color='#8A8A7A'>{it['id']}</font><br/><font size={stim_size} face='Serif-Bold'>{it['stimulus']}</font><br/><font size=13> = ____________</font>", ST["cell"])
            elif dense:
                cell = Paragraph(f"<font face='Mono' size=6.2 color='#8A8A7A'>{it['id']}</font><br/><font size={stim_size} face='Serif-Bold'>{it['stimulus']}</font> = <font size=11>________</font>", ST["cell"])
            else:
                cell = Paragraph(f"<font face='Mono' size=6.5 color='#8A8A7A'>{it['id']}</font><br/><font size={stim_size} face='Serif-Bold'>{it['stimulus']}</font> = <font size=12>__________</font>", ST["cell"])
            cells.append(cell)
        if kg:
            rows = [[c] for c in cells]
            colw = [cell_w]
        else:
            rows = []
            for i in range(0, len(cells), 2):
                pair = cells[i:i+2]
                if len(pair) == 1:
                    pair = pair + [Paragraph("", ST["cell"])]
                rows.append(pair)
            colw = [cell_w, cell_w]
        t = Table(rows, colWidths=colw)
        style = [("VALIGN",(0,0),(-1,-1),"MIDDLE"),
                 ("LEFTPADDING",(0,0),(-1,-1),4 if not kg else 2),("RIGHTPADDING",(0,0),(-1,-1),6),
                 ("TOPPADDING",(0,0),(-1,-1),row_pad[0]),("BOTTOMPADDING",(0,0),(-1,-1),row_pad[1])]
        t.setStyle(TableStyle(style))
        fs.append(t)
        fs.append(Spacer(1, 6))
    return fs

# ============================================================ unit sections
def unit_test_flowables(lvl, unit_no, dom):
    n = lvl["n"]
    rng = random.Random(770_000 + n * 131 + unit_no)
    items = []
    attempts = 0
    cls_seq = (["DIRECT"] if n <= 2 else (["DIRECT","SMALL"] if n == 3 else (["DIRECT","SMALL","BIG"] if n == 4 else (["DIRECT","SMALL","BIG","MIXED"] if n == 5 else ["DIRECT","SMALL","BIG","MIXED","MUL","DIV","DEC"]))))
    level_boost = min(n, 10)
    while len(items) < 20 and attempts < 8000:
        attempts += 1
        cls = rng.choice(cls_seq)
        p = excore.gen_problem(rng, cls, level_boost, "C" if len(items) < 14 else "D")
        if p is None: continue
        stim, ans, dec, _ = p
        if any(it["stimulus"] == stim for it in items): continue
        items.append({"stimulus": stim, "answer": ans, "palier": "C", "review": False, "cls": cls})
    for k, it in enumerate(items):
        it["id"] = f"N{n:02d}-U{unit_no:02d}-T{k+1:02d}"
    fs = []
    fs.append(P('<font size=14 color="#155E75"><b>Test d’unité · Unit test</b> <font size=9 color="#8A8A7A">— 20 questions · sur 20 · 20 questions · out of 20</font></font>'))
    for i in range(0, 20, 2):
        pair = items[i:i+2]
        row = []
        for j, it in enumerate(pair):
            row.append(P(f"<font face='Mono' size=6.3 color='#8A8A7A'>{it['id']}</font><br/><b>{i+j+1}.</b> {it['stimulus']} = ________", "cell"))
        t = Table([row], colWidths=[(PAGE_W-2*M)/2]*2)
        t.setStyle(TableStyle([("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),13),("LEFTPADDING",(0,0),(-1,-1),4)]))
        fs.append(t)
    return fs, items

def revision_spread(lvl, unit_no, unit_title_fr, items_block_seed, seed_tag=0, targeted=False):
    n = lvl["n"]
    rng = random.Random(880_000 + n * 977 + unit_no + seed_tag * 5519)
    fs = []
    label = "Révision ciblée · Targeted revision" if targeted else "Révision · Revision"
    fs.append(P(f'<font size=14 color="#2E8B57"><b>{label}</b></font>'))
    fs.append(P(f"Réactive les techniques de l'unité « {unit_title_fr} » et les précédentes — au moins 20 % d'exercices de révision. · Reactivate this unit's techniques and earlier ones — at least 20% review items.", "body-sm"))
    items = []
    attempts = 0
    pool = ["DIRECT"] if n <= 2 else (["DIRECT","SMALL"] if n == 3 else (["DIRECT","SMALL","BIG"] if n == 4 else (["DIRECT","SMALL","BIG","MIXED"] if n == 5 else ["DIRECT","SMALL","BIG","MIXED","MUL","DIV","DEC"])))
    while len(items) < 40 and attempts < 16000:
        attempts += 1
        cls = rng.choice(pool)
        p = excore.gen_problem(rng, cls, n, "E" if len(items) < 16 else ("C" if len(items) < 32 else "D"))
        if p is None: continue
        stim, ans, dec, _ = p
        if any(it["stimulus"] == stim for it in items): continue
        items.append({"stimulus": stim, "answer": ans, "palier": "E" if len(items) < 16 else ("C" if len(items) < 32 else "D"), "review": len(items) % 5 == 4, "cls": cls})
    for k, it in enumerate(items):
        it["id"] = f"N{n:02d}-U{unit_no:02d}-R{k+1:02d}"
    one_col = (n <= 2) or (targeted and n <= 10)
    fs += exercise_grid(items, n, kg=one_col, dense=(n > 2 and not one_col))
    return fs, items

def anzan_corner(lvl, unit_no):
    n = lvl["n"]
    fs = []
    fs.append(P('<font size=14 color="#6A4C93"><b>Coin Anzan · Anzan corner</b> <font size=8 color="#8A8A7A">— 10 séquences · 10 sequences</font></font>'))
    fs.append(P("Le maître lit les opérations à haute voix ; l'élève pose et calcule <b>sans abacus</b>, en visualisant la tige. · The teacher reads the operations aloud; the pupil works <b>without the abacus</b>, picturing the rod.", "body-sm"))
    rng = random.Random(881_000 + n * 131 + unit_no)
    seqs = []
    for seq in range(10):
        terms = []
        total = Decimal(0)
        a = rng.randint(11, 40)
        terms.append(str(a)); total += a
        for _ in range(4 + min(n - 6, 4)):
            op = "+" if rng.random() < 0.66 else "−"
            b = rng.randint(6, 30)
            terms.append(f"{op} {b}")
            total = total + b if op == "+" else total - b
        seqs.append((f"N{n:02d}-U{unit_no:02d}-AN{seq+1:02d}", terms, str(total)))
        fs.append(P(f"<font face='Mono' size=7 color='#8A8A7A'>S{seq+1:02d}</font>  " + "    ".join(terms) + f"  = ________", "cell"))
    return fs, seqs

def competition_corner(lvl, unit_no):
    n = lvl["n"]
    fs = []
    fs.append(P('<font size=14 color="#22303A"><b>Coin Compétition · Competition corner</b></font>'))
    fs.append(P("Prépare le format officiel : <b>Abacus 10 min</b> (calculs posés) · <b>Anzan 10 min</b> (calculs oraux, sans abacus) · <b>Flash 5 min</b> (séries rapides) · 1 point par réponse, égalité départagée au temps le plus court. · Train for the official format: <b>Abacus 10 min</b> · <b>Anzan 10 min</b> · <b>Flash 5 min</b> · 1 point per answer, ties split on the fastest time.", "body-sm"))
    rng = random.Random(882_000 + n * 131 + unit_no)
    items = []
    seen = set()
    attempts = 0
    while len(items) < 20 and attempts < 6000:
        attempts += 1
        cls = rng.choice(["SMALL","BIG","MIXED","MUL","DEC"])
        p = excore.gen_problem(rng, cls, n, "D")
        if p is None: continue
        stim, ans, dec, _ = p
        if stim in seen: continue
        seen.add(stim)
        items.append((stim, ans))
    for k, (stim, ans) in enumerate(items):
        fs.append(P(f"<font face='Mono' size=7 color='#8A8A7A'>C{k+1:02d}</font>  <b>{stim}</b> = ________", "cell"))
    return fs, items

# ============================================================ lessons & units
TECH_EN = {"SMALL":"Small Friends","BIG":"Big Friends","MIXED":"Mixed Friends","MUL":"multiplication","DIV":"division","DEC":"decimals","DIRECT":"direct technique","SQUARE":"squares","POW":"powers","ROOT":"square roots","PROP":"proportion and percentage","NUMT":"divisibility","EQ":"equations","STD":"standard form","DEFAULT":"foundations"}

def math_link_items(lvl_num, u, l, technique, seed):
    rng = random.Random(330_000 + lvl_num * 97_331 + u * 977 + l * 31 + seed)
    items = []
    # complements to 10
    a = rng.randint(1, 9)
    items.append((f"? + {a} = 10", str(10 - a)))
    # split to make a round number
    base = rng.choice([10, 20, 50, 100])
    off = rng.randint(2, base // 2)
    b = base - off
    items.append((f"{off} + ? = {base}", str(b)))
    # decomposition of a sum
    x, y = rng.randint(11, 49), rng.randint(11, 49)
    c1 = rng.randint(3, min(9, y - 1))
    items.append((f"{x} + {y} = {x + c1} + ?", str(y - c1)))
    # estimation to nearest ten
    p = rng.randint(11, 88); q = rng.randint(11, 88)
    est = int(Decimal(p + q).quantize(Decimal("1"), rounding="ROUND_HALF_UP"))
    est10 = int((Decimal(p + q) / 10).quantize(Decimal("1"), rounding="ROUND_HALF_UP")) * 10
    items.append((f"Estime · Estimate : {p} + {q} ≈ ? (à la dizaine · to the nearest ten)", f"≈ {est10}"))
    # double / half
    d = rng.randint(3, 60)
    items.append((f"Double de {d} · Double of {d} = ?", str(2 * d)))
    items.append((f"La moitié de {2*d} · Half of {2*d} = ?", str(d)))
    for k, (stim, ans) in enumerate(items):
        items[k] = {"stimulus": stim, "answer": ans, "id": f"N{lvl_num:02d}-U{u:02d}-L{l:02d}-X{k+1}"}
    return items

def flash_items(lvl_num, u, l, cls, seed):
    rng = random.Random(340_000 + lvl_num * 13_777 + u * 331 + l * 17 + seed)
    out = []
    attempts = 0
    while len(out) < 10 and attempts < 4000:
        attempts += 1
        p = excore.gen_problem(rng, cls if cls in ("DIRECT","SMALL","BIG","MIXED","DEC") else "DIRECT", lvl_num, "E")
        if p is None: continue
        stim, ans, dec, _ = p
        if any(o["stimulus"] == stim for o in out): continue
        out.append({"stimulus": stim, "answer": ans})
    for k, o in enumerate(out):
        o["id"] = f"N{lvl_num:02d}-U{u:02d}-L{l:02d}-F{k+1:02d}"
    return out

def lesson_flowables(lvl, u, l, entry, dom):
    n = lvl["n"]; kg = bool(lvl.get("kg"))
    fr, en, technique, notion, type_lien = entry["fr"], entry["en"], entry["technique"], entry["notion"], entry["lien"]
    cls = excore.tech_class(technique)
    ped = pedal.PEDAL.get(cls, pedal.PEDAL["DEFAULT"])
    seed = n * 100_003 + u * 1_009 + l
    fs = []
    fs.append(CondPageBreak(150))
    head = Table([[Tag(f"L{l}", dom, textcol=INK if n <= 5 else white),
                   [P(f'<font face="Sans-Bold" size=15 color="#22303A">{fr}</font>'),
                    P(en, "en")]]], colWidths=[46, None])
    head.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"MIDDLE"),("LEFTPADDING",(0,0),(-1,-1),0),("BOTTOMPADDING",(0,0),(-1,-1),2)]))
    fs.append(head)
    fs.append(P(f'<font face="Sans-Bold" size=8.5 color="#155E75">TECHNIQUE — {technique}</font><br/><font face="Serif-Italic" size=8 color="#8A8A7A">Technique (EN) — {TECH_EN.get(cls, "technique")}</font>', "body-sm"))
    fs.append(HRule(PAGE_W-2*M, HexColor("#E2D9C6"), 0.6, 3))
    # ---- TOUCHE
    fs.append(Tag("TOUCHE / TOUCH IT", TERRA))
    fs.append(P(ped["touche_fr"]))
    fs.append(P(ped["touche_en"], "body-sm"))
    fs.append(P(f'<i>{ped["esprit_fr"]} · <font color="#8A8A7A">{ped["esprit_en"]}</font></i>', "body-sm"))
    # demo figures
    demo = ped.get("demo")
    figs = None
    try:
        setup = Decimal(str(demo[0])); result = Decimal(str(demo[3]))
        before = AbacusFig(setup, 240 if not kg else 265)
        after = AbacusFig(result, 240 if not kg else 265)
        figs = Table([[before, after],
                      [P('<font size=7 color="#8A8A7A">AVANT · BEFORE</font>', "body-sm"),
                       P('<font size=7 color="#8A8A7A">APRÈS · AFTER</font>', "body-sm")]], colWidths=[(PAGE_W-2*M)/2]*2,
                     rowHeights=None)
        figs.setStyle(TableStyle([("ALIGN",(0,0),(-1,-1),"CENTER"),("VALIGN",(0,0),(-1,-1),"MIDDLE"),
                                  ("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2)]))
    except Exception:
        figs = None
    if figs is not None:
        fs.append(figs)
    # ---- VOIS
    fs.append(Tag("VOIS / SEE IT", TEAL))
    fs.append(P(ped["vhis_fr"]))
    fs.append(P(ped["vhis_en"], "body-sm"))
    # ---- CALCULE
    count = lvl.get("per_lesson", 30) if not kg else 15
    items = excore.make_lesson_exercises(n, u, l, technique, notion, count, seed, n)
    fs.append(Tag("CALCULE / SOLVE IT", SUN, textcol=INK))
    fs += exercise_grid(items, n, kg=(n <= 2), roomy=(n >= 3))
    # ---- LIEN MATHS
    lien_items = math_link_items(n, u, l, technique, seed)
    lien_body = [P('<font face="Sans-Bold" size=10 color="#22303A">Lien maths · Math Link</font>'),
                 P(f'{ped["lien_fr"]}<br/><font size=8 color="#8A8A7A"><i>{ped["lien_en"]}</i></font>', "body-sm")]
    for it in lien_items:
        lien_body.append(P(f"<font face='Mono' size=6.2 color='#8A8A7A'>{it['id']}</font>　{it['stimulus']}", "cell"))
    fs.append(Spacer(1, 2))
    fs.append(colored_box(lien_body, HexColor("#F7E7B8"), HexColor("#F2A104"), PAGE_W-2*M))
    # ---- FLASH
    fl = flash_items(n, u, l, cls, seed)
    target = {1:"90 s",2:"80 s",3:"75 s",4:"70 s",5:"65 s"}.get(n, "60 s") if n < 7 else "45 s"
    flash_body = [P(f'<font face="Sans-Bold" size=9.5 color="#22303A">Flash mental · Mental Flash — vise {target} · aim for {target}</font>')]
    line = "   ".join(f"<font face='Mono' size=8>{o['stimulus']}</font>" for o in fl)
    flash_body.append(P(line, "body-sm"))
    fs.append(Spacer(1, 2))
    fs.append(colored_box(flash_body, HexColor("#EFEFE6"), HexColor("#8A8A7A"), PAGE_W-2*M))
    # ---- PROBLÈMES (histoires)
    story_items = stories_mod.gen_problems(n, seed, count=2)
    for k, it in enumerate(story_items):
        it["id"] = f"N{n:02d}-U{u:02d}-L{l:02d}-P{k+1}"
    story_body = [P('<font face="Sans-Bold" size=9.5 color="#22303A">Problèmes · Word problems</font>')]
    for it in story_items:
        story_body.append(P(f"<font face='Mono' size=6.2 color='#8A8A7A'>{it['id']}</font><br/>{it['stimulus']}<br/><font size=11>Réponse · Answer : ________________</font>", "cell"))
    fs.append(Spacer(1, 2))
    fs.append(colored_box(story_body, HexColor("#FFFDF6"), HexColor("#C9C0AC"), PAGE_W-2*M))
    story_answers = {it["id"]: it["answer"] for it in story_items}
    # ---- JEU
    fs.append(Spacer(1, 2))
    fs.append(Tag("JEU / GAME", FOREST))
    fs.append(P(ped["game_fr"]))
    fs.append(P(ped["game_en"], "body-sm"))
    # ---- ATTENTION
    watch = [P('<font face="Sans-Bold" size=9.5 color="#C8442C">Attention · Watch out</font>'),
             P(f"{ped['watch_fr']}<br/><font size=8 color='#8A8A7A'><i>{ped['watch_en']}</i></font>", "body-sm")]
    fs.append(colored_box(watch, HexColor("#FDEBD0"), HexColor("#C8442C"), PAGE_W-2*M))
    # ---- AUTO-ÉVAL
    fs.append(Spacer(1, 2))
    selfcheck = Table([[P(f"<b>Je peux… · I can…</b> — {fr.lower() if fr[0].isupper() else fr}", "cell"),
                        P("☐", "cell")]], colWidths=[PAGE_W-2*M-30, 30])
    selfcheck.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"MIDDLE"),("BOX",(0,0),(-1,-1),0.9,FOREST),
                                   ("BACKGROUND",(0,0),(-1,-1),HexColor("#EFF7EF")),
                                   ("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6)]))
    fs.append(selfcheck)
    fs.append(P("<i>Si tu n'es pas sûr, reviens à l'étape Touche · If unsure, go back to Touch it</i>", "body-sm"))
    fs.append(Spacer(1, 8))
    answer_map = {it["id"]: it["answer"] for it in items}
    answer_map.update({it["id"]: it["answer"] for it in lien_items})
    answer_map.update({o["id"]: o["answer"] for o in fl})
    answer_map.update(story_answers)
    return fs, answer_map, len(items)

def workshop_page(lvl, u, unit_title_fr):
    n = lvl["n"]
    fs = []
    fs.append(P('<font size=14 color="#9B5DE5"><b>Atelier · Workshop</b> <font size=9 color="#8A8A7A">— page d’activité ouverte · open activity</font></font>'))
    fs.append(P(f"Pour l'unité « {unit_title_fr} » — prends le temps de créer, pas de répondre. · For the unit '{unit_title_fr}' — take time to create, not to answer.", "body-sm"))
    acts = [
        "Écris une courte histoire avec 3 nombres de cette unité (8 à 10 lignes). · Write a short story using 3 numbers from this unit (8–10 lines).",
        "Dessine un abacus qui montre 3 nombres différents que tu aimes. · Draw one abacus showing 3 different numbers you like.",
        "Crée 2 exercices pour un camarade (et corrigé caché au verso). · Create 2 exercises for a classmate (answer hidden on the back).",
        "Explique la technique de cette unité avec tes propres mots — comme si tu l'apprenais à un plus jeune. · Explain this unit's technique in your own words — as if teaching a younger pupil.",
    ]
    for i, a in enumerate(acts):
        fs.append(Spacer(1, 4))
        fs.append(P(f"<b>{i+1}.</b>  {a}", "body-sm"))
        fs.append(WritingLines(PAGE_W-2*M, n=3 if n <= 3 else 4, gap=20))
    return fs

# ============================================================ units
def unit_opening(lvl, u, unit_entry):
    n = lvl["n"]; dom = LEVEL_DOM[n]; light = theme.ACCENT_LIGHT[n]
    ukey, title_fr, title_en, intro, lessons = unit_entry
    fs = []
    # big dominant panel
    panel_rows = [[P(f'<font face="Sans-Bold" size=11 color="#22303A">UNITÉ {u} · UNIT {u}</font>')]]
    for rows_i in [0]:
        pass
    inner = [
        P(f'<font face="Sans-Bold" size=10 color="#22303A">UNITÉ {u} · UNIT {u}</font>'),
        P(f'<font face="Sans-Bold" size=23 color="#22303A">{title_fr.upper()}</font>'),
        P(f'<font face="Serif-Italic" size=13 color="#3A3A30">{title_en}</font>'),
        P(f'<font size=9 color="#3A3A30">{intro}</font>'),
    ]
    panel = colored_box(inner, HexColor(dom), HexColor(INK.hexval() if hasattr(INK,'hexval') else "#22303A") if False else HexColor("#22303A"), PAGE_W-2*M, radius=14)
    fs.append(Spacer(1, 6))
    fs.append(panel)
    fs.append(Spacer(1, 10))
    # Je peux
    fs.append(P('<font size=13 color="#22303A"><b>Je peux… · I can…</b></font>'))
    for i, lesson in enumerate(lessons[:4]):
        fs.append(P(f"☐　<b>{lesson['fr']}</b><br/><font size=8 color='#8A8A7A'><i>{lesson['en']}</i></font>", "body-sm"))
    fs.append(Spacer(1, 8))
    # Dans ta classe
    notions = [lesson["notion"] for lesson in lessons if lesson["notion"] and lesson["notion"] != "—"]
    notions_txt = " · ".join(dict.fromkeys(notions))
    classe_box = [
        P('<font face="Sans-Bold" size=10.5 color="#22303A">Dans ta classe · In your class</font>'),
        P(f"Ici, tu t'entraînes à : <b>{notions_txt}</b>.<br/>Here you practise: <b>{notions_txt}</b>.<br/><font size=8 color='#8A8A7A'><i>Le lien maths de chaque leçon rattache la technique à ta classe : estimer, décomposer, vérifier — jamais des nombres plus grands pour le principe. · Each lesson's Math Link ties the technique to your class: estimate, split, check — never bigger numbers for the sake of it.</i></font>", "body-sm"),
    ]
    fs.append(colored_box(classe_box, HexColor(PARCH.hexval() if hasattr(PARCH,'hexval') else "#EDE6D6") if False else HexColor("#EDE6D6"), HexColor("#22303A"), PAGE_W-2*M))
    fs.append(Spacer(1, 10))
    # unit path
    chips = []
    for i, lesson in enumerate(lessons):
        chips.append(P(f"<font face='Sans-Bold' size=9>L{i+1}</font><br/><font size=6.7>{lesson['fr']}</font>", "body-sm"))
    # render as 5-col table
    per_row = 5
    for i in range(0, len(chips), per_row):
        row = chips[i:i+per_row]
        while len(row) < per_row:
            row.append(P("", "cell"))
        t = Table([row], colWidths=[(PAGE_W-2*M)/per_row]*per_row)
        t.setStyle(TableStyle([("BOX",(0,0),(-1,-1),0.7,HexColor("#C9C0AC")),("INNERGRID",(0,0),(-1,-1),0.4,HexColor("#E2D9C6")),
                               ("ALIGN",(0,0),(-1,-1),"CENTER"),("VALIGN",(0,0),(-1,-1),"MIDDLE"),
                               ("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4)]))
        fs.append(t)
    fs.append(P('<font size=8 color="#8A8A7A">Temps estimé · Estimated time : 2 à 4 semaines selon le rythme de la classe · 2 to 4 weeks depending on class pace</font>', "body-sm"))
    fs.append(PageBreak())
    return fs

# ============================================================ end matter
def general_revision(lvl, extra=0):
    n = lvl["n"]
    fs = []
    fs.append(P('<font size=17 color="#22303A"><b>Révision générale · General revision</b></font>'))
    fs.append(P("Un balayage de tout le niveau : chaque technique y revient. Ne regarde le corrigé qu'après avoir fini. · A sweep through the whole level: every technique returns. Only look at the answer key once you finish.", "body-sm"))
    rng = random.Random(550_000 + n)
    items = []
    attempts = 0
    pool = (["DIRECT"] if n <= 2 else (["DIRECT","SMALL"] if n == 3 else (["DIRECT","SMALL","BIG"] if n == 4 else (["DIRECT","SMALL","BIG","MIXED"] if n == 5 else ["DIRECT","SMALL","BIG","MIXED","MUL","DIV","DEC"])))) + (["SQUARE","PROP"] if n >= 8 else [])
    while len(items) < 150 + 25*extra and attempts < 100_000:
        attempts += 1
        cls = rng.choice(pool)
        p = excore.gen_problem(rng, cls, n, "E" if len(items)%10 < 4 else ("C" if len(items)%10 < 8 else "D"))
        if p is None: continue
        stim, ans, dec, _ = p
        if any(it["stimulus"] == stim for it in items): continue
        items.append({"stimulus": stim, "answer": ans, "palier": "E" if len(items)%10 < 4 else ("C" if len(items)%10 < 8 else "D"), "review": True, "cls": cls})
    for k, it in enumerate(items):
        it["id"] = f"N{n:02d}-G{k+1:03d}"
    fs += exercise_grid(items, n, kg=((n <= 2) or (n >= 8)), roomy=(n >= 3 and n < 8))
    return fs, items

def end_of_book_test(lvl):
    n = lvl["n"]
    fs = []
    fs.append(P('<font size=17 color="#22303A"><b>Test de fin de livre · End-of-book test</b></font>'))
    fs.append(P('<font size=10 color="#155E75">40 questions · 40 minutes · Corrigé : guide enseignant · 40 questions · 40 minutes · Answer key: teacher guide</font>'))
    rng = random.Random(560_000 + n)
    items = []
    attempts = 0
    pool = ["DIRECT"] if n <= 2 else (["DIRECT","SMALL"] if n == 3 else (["DIRECT","SMALL","BIG"] if n == 4 else (["DIRECT","SMALL","BIG","MIXED"] if n == 5 else ["DIRECT","SMALL","BIG","MIXED","MUL","DIV","DEC"])))
    while len(items) < 40 and attempts < 20000:
        attempts += 1
        cls = rng.choice(pool)
        p = excore.gen_problem(rng, cls, n, "E" if len(items) < 16 else ("C" if len(items) < 32 else "D"))
        if p is None: continue
        stim, ans, dec, _ = p
        if any(it["stimulus"] == stim for it in items): continue
        items.append({"stimulus": stim, "answer": ans, "palier": "E" if len(items) < 16 else ("C" if len(items) < 32 else "D"), "review": False, "cls": cls})
    for k, it in enumerate(items):
        it["id"] = f"N{n:02d}-Z{k+1:02d}"
    for i in range(0, 40, 2):
        pair = items[i:i+2]
        row = [P(f"<font face='Mono' size=6.3 color='#8A8A7A'>{it['id']}</font><br/><b>{i+j+1}.</b> {it['stimulus']} = ________", "cell") for j, it in enumerate(pair)]
        t = Table([row], colWidths=[(PAGE_W-2*M)/2]*2)
        t.setStyle(TableStyle([("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),15),("LEFTPADDING",(0,0),(-1,-1),4)]))
        fs.append(t)
    return fs, items

def certificate_page(lvl):
    n = lvl["n"]; dom = LEVEL_DOM[n]
    fs = []
    fs.append(Spacer(1, 30))
    inner = [
        P('<font face="Sans-Bold" size=13 color="#22303A">CERTIFICAT DE PROGRESSION · PROGRESS CERTIFICATE</font>'),
        Spacer(1, 8),
        P(f'<font face="Serif-Italic" size=11 color="#3A3A30">Le Abacus Mental Math Center of Benin atteste que<br/>The Abacus Mental Math Center of Benin certifies that</font>'),
        Spacer(1, 10),
        P('<font face="Serif-Bold" size=15 color="#22303A">____________________________________________</font>'),
        Spacer(1, 10),
        P(f'<font size=11 color="#22303A">a terminé le <b>Niveau {n} — {lvl["classe_en"]} / {lvl["classe_bj"]}</b> de la collection <b>Abacus Mental Math</b>.<br/>has completed <b>Level {n} — {lvl["classe_en"]} / {lvl["classe_bj"]}</b> of the <b>Abacus Mental Math</b> collection.</font>'),
        Spacer(1, 10),
        P('<font face="Serif-Italic" size=9 color="#8A8A7A">Date · Date : ____________________        Signature · Signature : ____________________</font>'),
    ]
    box = colored_box(inner, HexColor("#FFFDF6"), HexColor(dom), PAGE_W-2*M-40, radius=16)
    t = Table([[box]], colWidths=[PAGE_W-2*M])
    t.setStyle(TableStyle([("ALIGN",(0,0),(-1,-1),"CENTER")]))
    fs.append(t)
    return fs

def corrigés_pages(answer_map, lvl):
    n = lvl["n"]
    ids = sorted(answer_map.keys())
    picked = [i for idx, i in enumerate(ids) if idx % 3 == 0]
    fs = [P('<font size=17 color="#22303A"><b>Corrigés sélectionnés · Selected answers</b></font>'),
          P("Une réponse sur trois, choisie pour t'aider à te corriger. Le corrigé complet est dans le guide enseignant. · One answer in three, chosen to help you self-correct. The full key is in the teacher guide.", "body-sm"),
          Spacer(1, 6)]
    cols = [[] for _ in range(3)]
    for i, k in enumerate(picked):
        cols[i % 3].append(f"<font face='Mono' size=6.8>{k}</font>  <b>{answer_map[k]}</b>")
    rows = []
    maxlen = max(len(c) for c in cols)
    for i in range(maxlen):
        row = [P(cols[c][i], "body-sm") if i < len(cols[c]) else P("", "body-sm") for c in range(3)]
        rows.append(row)
    t = Table(rows, colWidths=[(PAGE_W-2*M)/3]*3)
    t.setStyle(TableStyle([("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2),("LEFTPADDING",(0,0),(-1,-1),3)]))
    fs.append(t)
    return fs

def glossary_pages(lvl):
    import csv
    fs = [P('<font size=17 color="#22303A"><b>Glossaire · Glossary</b></font>'),
          P("Vocabulaire bilingue de la collection — FR | EN · Bilingual vocabulary of the collection — FR | EN", "body-sm"),
          Spacer(1, 6)]
    rows = []
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../decisions/glossaire.csv"), newline='', encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.append([P(f"<b>{r['terme_fr']}</b>", "cell"), P(r["terme_en"], "cell")])
    t = Table([[P("<b>FR</b>","cell-b"), P("<b>EN</b>","cell-b")]] + rows, colWidths=[(PAGE_W-2*M)/2]*2, repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),HexColor("#EDE6D6")),
                           ("GRID",(0,0),(-1,-1),0.35,HexColor("#E2D9C6")),
                           ("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2)]))
    fs.append(t)
    return fs

def cutout_cards(lvl):
    n = lvl["n"]
    cards = [
        ("Bille ciel = 5","Heaven bead = 5","#C8442C"),
        ("Bille terre = 1","Earth bead = 1","#155E75"),
        ("Petits Amis : 1+4 · 2+3 · 3+2 · 4+1","Small Friends: 1+4 · 2+3 · 3+2 · 4+1","#155E75"),
        ("Grands Amis : 10 = 9+1 · 8+2 · 7+3 · 6+4 · 5+5","Big Friends: 10 = 9+1 · 8+2 · 7+3 · 6+4 · 5+5","#C8442C"),
        ("Amis mixtes : 5 puis 10","Mixed Friends: 5 then 10","#9B5DE5"),
        ("Anzan : regarde, visualise, réponds","Anzan: look, picture, answer","#22303A"),
    ]
    fs = [P('<font size=17 color="#22303A"><b>Fiches à découper · Cut-out cards</b></font>'),
          P("Découpe le long des pointillés · Cut along the dashed lines", "body-sm"),
          Spacer(1, 6)]
    grid = []
    for i in range(0, len(cards), 2):
        row = []
        for j in range(2):
            if i + j < len(cards):
                fr, en, color = cards[i+j]
                cell = [P(f'<font face="Sans-Bold" size=13 color="{color}">{fr}</font>'),
                        P(f'<font face="Serif-Italic" size=9 color="#8A8A7A">{en}</font>')]
                row.append(cell)
            else:
                row.append([])
        grid.append(row)
    t = Table(grid, colWidths=[(PAGE_W-2*M)/2]*2, rowHeights=[120]*3)
    t.setStyle(TableStyle([("BOX",(0,0),(-1,-1),0.9,HexColor("#8A8A7A")),
                           ("INNERGRID",(0,0),(-1,-1),0.9,HexColor("#8A8A7A")),
                           ("VALIGN",(0,0),(-1,-1),"MIDDLE"),("ALIGN",(0,0),(-1,-1),"CENTER"),
                           ("TOPPADDING",(0,0),(-1,-1),8),("BOTTOMPADDING",(0,0),(-1,-1),8)]))
    fs.append(t)
    return fs

def checklist_pages(lvl):
    n = lvl["n"]
    fs = [P('<font size=17 color="#22303A"><b>Tableau de compétences · Skills checklist</b></font>'),
          P("Coche honnêtement chaque leçon — FR | EN · Tick honestly each lesson — FR | EN", "body-sm"),
          Spacer(1, 6)]
    rows = [[P("<b>Leçon · Lesson</b>", "cell-b"), P("<b>Je peux… · I can…</b>", "cell-b"), P("<b>✓</b>", "cell-b")]]
    for ui, unit in enumerate(lvl["units"], start=1):
        ukey, tfr, ten, intro, lessons = unit
        for li, lesson in enumerate(lessons, start=1):
            lfr, len_ = lesson["fr"], lesson["en"]
            rows.append([P(f"<font face='Mono' size=7 color='#8A8A7A'>U{ui}-L{li}</font> <b>{lfr}</b>", "cell"),
                         P(len_, "cell"), P("☐", "cell")])
    t = Table(rows, colWidths=[(PAGE_W-2*M)*0.42, (PAGE_W-2*M)*0.48, (PAGE_W-2*M)*0.10], repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),HexColor("#EDE6D6")),
                           ("GRID",(0,0),(-1,-1),0.35,HexColor("#E2D9C6")),
                           ("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2),
                           ("VALIGN",(0,0),(-1,-1),"MIDDLE")]))
    fs.append(t)
    return fs

# ============================================================ épreuves blanches
def mock_exam(lvl, k):
    n = lvl["n"]
    dom = LEVEL_DOM[n]
    fs = []
    fs.append(P(f'<font size=17 color="#22303A"><b>Épreuve blanche n°{k} · Mock exam {k}</b></font>'))
    fs.append(P('<font size=9 color="#155E75">60 minutes · 50 questions · 1 point par réponse · égalité départagée au plus court · 60 minutes · 50 questions · 1 point per answer · ties on fastest time</font>'))
    fs.append(P('<font size=8 color="#8A8A7A">Conditions réelles · Exam conditions : assis, silence, chronomètre visible · seated, silence, visible timer</font>', "body-sm"))
    fs.append(Spacer(1, 6))
    rng = random.Random(600_000 + n * 787 + k * 13)
    sections = [("A — Abacus (posé) · Written abacus", ["DIRECT"] if n <= 2 else (["DIRECT","SMALL"] if n == 3 else (["DIRECT","SMALL","BIG"] if n == 4 else ["DIRECT","SMALL","BIG","MIXED"])), 20),
                ("B — Anzan (oral, sans abacus) · Oral, no abacus", ["DIRECT"] if n <= 2 else (["DIRECT","SMALL"] if n == 3 else (["DIRECT","SMALL","BIG"] if n == 4 else ["DIRECT","SMALL","BIG","MIXED"])), 15),
                ("C — Flash (30 secondes · 30 seconds)", ["DIRECT","SMALL"], 15)]
    answers = {}
    idx = 0
    for slabel, pool, count in sections:
        fs.append(palier_bar(slabel, "#EDE6D6", PAGE_W-2*M))
        items = []
        attempts = 0
        while len(items) < count and attempts < 8000:
            attempts += 1
            cls = rng.choice(pool)
            p = excore.gen_problem(rng, cls, n, "C" if len(items) % 4 else "D")
            if p is None: continue
            stim, ans, dec, _ = p
            if any(it["stimulus"] == stim for it in items): continue
            items.append({"stimulus": stim, "answer": ans})
        for j, it in enumerate(items):
            idx += 1
            iid = f"N{n:02d}-EB{k}-{idx:02d}"
            answers[iid] = it["answer"]
            if slabel.startswith("B") or slabel.startswith("C"):
                fs.append(P(f"<font face='Mono' size=6.5 color='#8A8A7A'>{iid}</font><br/><b>{idx}.</b> {it['stimulus']} = ________", "cell"))
            else:
                fs.append(P(f"<font face='Mono' size=6.5 color='#8A8A7A'>{iid}</font><br/><b>{idx}.</b> {it['stimulus']} = ________", "cell"))
        fs.append(Spacer(1, 4))
    return fs, answers

# ============================================================ assembly
class TOCDoc(AMMDoc):
    def afterFlowable(self, flowable):
        if hasattr(flowable, "_toc_text"):
            self.notify("TOCEntry", (0, flowable._toc_text, self.page))

class TOCMarker(Flowable):
    def __init__(self, text):
        super().__init__(); self.width = 0; self.height = 0; self._toc_text = text
    def draw(self):
        pass

def build_level(n, extra_spreads=0):
    lvl = next(l for l in LEVELS if l["n"] == n)
    lvl_num = n
    dom = LEVEL_DOM[n]
    kg = bool(lvl.get("kg"))
    title_fr = f"Abacus Mental Math — Niveau {n} ({lvl['classe_en']} / {lvl['classe_bj']})"
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../output/livres-eleve")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, f"Abacus-Mental-Math-N{n:02d}-Student-Book.pdf")
    tmp_out = out + ".tmp"
    doc = TOCDoc(tmp_out, title=title_fr)
    cover_tpl = PageTemplate(id="cover", frames=[Frame(0,0,PAGE_W,PAGE_H,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)], onPage=cover_painter(lvl))
    body_tpl = make_body_template(doc, f"Abacus Mental Math — Niveau {n} · {lvl['classe_en']} / {lvl['classe_bj']}", "", dom, title_fr)
    back_tpl = PageTemplate(id="backplain", frames=[Frame(0,0,PAGE_W,PAGE_H,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)], onPage=back_cover_painter(lvl))
    doc.addPageTemplates([cover_tpl, body_tpl, back_tpl])
    answers = {}
    anzan_all = []
    counts = {"lesson": 0, "unit_test": 0, "revision": 0, "general": 0, "passerelle": 0, "end": 0, "mock": 0, "mathlink": 0, "flash": 0}
    story = []
    story.append(Spacer(1,1)); story.append(PageBreak(nextTemplate="body"))
    story += legal_page(lvl); story.append(PageBreak())
    story += welcome_pages(lvl)
    story += toc_flowables(lvl); story.append(PageBreak())
    story += placement_test(lvl); story.append(PageBreak())
    if n >= 3:
        story += passerelle(lvl); story.append(PageBreak())
        ps_fs, ps_items = passerelle_drill_pages(lvl)
        story += ps_fs
        for it in ps_items:
            answers[it["id"]] = it["answer"]; counts["passerelle"] += 1
        story.append(PageBreak())
    # units
    for ui, unit in enumerate(lvl["units"], start=1):
        ukey, title_fr_u, title_en_u, intro, lessons = unit
        story.append(TOCMarker(f"Unité {ui} — {title_fr_u}"))
        story += unit_opening(lvl, ui, unit)
        for li, entry in enumerate(lessons, start=1):
            fs_l, ans_map, ex_count = lesson_flowables(lvl, ui, li, entry, dom)
            story += fs_l
            for k, v in ans_map.items():
                answers[k] = v
                if "-X" in k:
                    counts["mathlink"] += 1
                elif "-F" in k:
                    counts["flash"] += 1
                else:
                    counts["lesson"] += 1
        rev_fs, rev_items = revision_spread(lvl, ui, title_fr_u, None)
        rev2_fs, rev2_items = revision_spread(lvl, ui, title_fr_u, None, seed_tag=1, targeted=True)
        for it in rev2_items:
            it["id"] = f"N{n:02d}-U{ui:02d}-TR{it['id'].split('-R')[-1]}"
        story += rev_fs
        for it in rev_items:
            answers[it["id"]] = it["answer"]; counts["revision"] += 1
        story += rev2_fs
        for it in rev2_items:
            answers[it["id"]] = it["answer"]; counts["revision"] += 1
        story.append(PageBreak())
        ut_fs, ut_items = unit_test_flowables(lvl, ui, dom)
        story += ut_fs
        for it in ut_items:
            answers[it["id"]] = it["answer"]; counts["unit_test"] += 1
        if n <= 6:
            story.append(PageBreak())
            story += workshop_page(lvl, ui, title_fr_u)
        if n >= 6:
            story.append(PageBreak())
            anzan_fs, anzan_seqs = anzan_corner(lvl, ui)
            story += anzan_fs
            anzan_all.extend(anzan_seqs)
            comp_fs, comp_items = competition_corner(lvl, ui)
            story.append(Spacer(1, 8))
            story += comp_fs
            for i, (stim, ans) in enumerate(comp_items):
                answers[f"N{n:02d}-U{ui:02d}-CC{i+1:02d}"] = ans
        story.append(PageBreak())
    # general revision
    gr_fs, gr_items = general_revision(lvl, extra=extra_spreads)
    story += gr_fs
    for it in gr_items:
        answers[it["id"]] = it["answer"]; counts["general"] += 1
    story.append(PageBreak())
    end_fs, end_items = end_of_book_test(lvl)
    story += end_fs
    for it in end_items:
        answers[it["id"]] = it["answer"]; counts["end"] += 1
    story.append(PageBreak())
    story += certificate_page(lvl); story.append(PageBreak())
    story += corrigés_pages(answers, lvl); story.append(PageBreak())
    story += glossary_pages(lvl); story.append(PageBreak())
    story += cutout_cards(lvl); story.append(PageBreak())
    story += checklist_pages(lvl); story.append(PageBreak())
    for k in (1, 2):
        eb_fs, eb_answers = mock_exam(lvl, k)
        story += eb_fs
        if k < 2:
            story.append(PageBreak())
        answers.update(eb_answers); counts["mock"] += len(eb_answers)
    story.append(PageBreak(nextTemplate="backplain")); story.append(Spacer(1,1))
    doc.multiBuild(story)
    os.replace(tmp_out, out)
    from pypdf import PdfReader
    pages = len(PdfReader(out).pages)
    if anzan_all:
        import json as _json
        adir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../build/.tmp")
        os.makedirs(adir, exist_ok=True)
        with open(os.path.join(adir, f"anzan-niveau-{n:02d}.json"), "w") as f:
            _json.dump(anzan_all, f, ensure_ascii=False)
    return out, pages, counts, answers

def floor_for(n):
    return 180 if n == 1 else 250

if __name__ == "__main__":
    levels = [int(a) for a in sys.argv[1:]] or list(range(1, 11))
    for n in levels:
        floor = floor_for(n)
        extra = 0
        while True:
            out, pages, counts, answers = build_level(n, extra_spreads=extra)
            print(f"niveau {n}: {pages} pages (plancher {floor}), exercices={sum(counts.values())} (extra={extra})", flush=True)
            if pages >= floor + 2 or extra >= 14:
                break
            extra += 2
        import json
        adir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../build/.tmp")
        os.makedirs(adir, exist_ok=True)
        with open(os.path.join(adir, f"answers-niveau-{n:02d}.json"), "w") as f:
            json.dump(answers, f, ensure_ascii=False)

        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"../../output/livres-eleve/manifest-niveau-{n:02d}.json"), "w") as f:
            json.dump({"niveau": n, "fichier": os.path.basename(out), "pages": pages, "exercices_par_categorie": counts, "exercices_total": sum(counts.values())}, f, ensure_ascii=False, indent=1)
