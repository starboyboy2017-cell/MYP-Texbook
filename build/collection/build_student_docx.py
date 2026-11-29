# -*- coding: utf-8 -*-
"""Builds the 10 student books as Word (.docx) — editable companion of the PDFs.
Same content, same seeds, same exercises as build_student.py (PDF).
Run: python build_student_docx.py [level ...]
"""
import sys, os, json, random, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from decimal import Decimal
from theme import LEVEL_DOM
import excore
import pedal
import stories as stories_mod
from plan_data_bridge import LEVELS
from wordgen import (new_doc, add_footer_page, h1, h2, h3, h4, body, small, mono,
                     bilingual, hrule, band, col_table, exercise_block, shade, set_col_widths)
from wordgen import _rgb, INK, TEAL, STONE, PARCH, GOLD, CREAM, on_band
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

TECH_EN = {"SMALL":"Small Friends","BIG":"Big Friends","MIXED":"Mixed Friends","MUL":"multiplication","DIV":"division","DEC":"decimals","DIRECT":"direct technique","SQUARE":"squares","POW":"powers","ROOT":"square roots","PROP":"proportion and percentage","NUMT":"divisibility","EQ":"equations","STD":"standard form","DEFAULT":"foundations"}

# ------------------------------------------------------------ docx helpers

def set_table_borders(table, sz=8, color="8A8A7A", style="dashed", inside=True):
    tbl = table._tbl
    tblPr = tbl.tblPr
    borders = tblPr.find(qn('w:tblBorders'))
    if borders is not None:
        tblPr.remove(borders)
    borders = OxmlElement('w:tblBorders')
    edges = ['top', 'left', 'bottom', 'right'] + (['insideH', 'insideV'] if inside else [])
    for edge in edges:
        el = OxmlElement(f'w:{edge}')
        el.set(qn('w:val'), style); el.set(qn('w:sz'), str(sz))
        el.set(qn('w:space'), '4'); el.set(qn('w:color'), color)
        borders.append(el)
    tblPr.append(borders)

def box(doc, text_lines, fill=None, border="C9C0AC", sz=8, style="single"):
    t = doc.add_table(rows=1, cols=1)
    cell = t.cell(0, 0)
    if fill:
        shade(cell, fill)
    set_col_widths(t, [17.4])
    cell.margin = None
    p = cell.paragraphs[0]
    first = True
    for kind, text in text_lines:
        if not first:
            p = cell.add_paragraph()
        first = False
        if kind == 'title':
            r = p.add_run(text); r.font.bold = True; r.font.size = Pt(10.5); r.font.name = 'Georgia'; r.font.color.rgb = _rgb(INK)
        elif kind == 'body':
            r = p.add_run(text); r.font.size = Pt(9); r.font.name = 'Georgia'; r.font.color.rgb = _rgb(INK)
        elif kind == 'small':
            r = p.add_run(text); r.font.italic = True; r.font.size = Pt(7.5); r.font.name = 'Georgia'; r.font.color.rgb = _rgb(STONE)
        elif kind == 'mono':
            r = p.add_run(text); r.font.size = Pt(7.5); r.font.name = 'Consolas'; r.font.color.rgb = _rgb(INK)
    set_table_borders(t, sz=sz, color=border, style=style, inside=False)
    return t

def page_break(doc):
    doc.add_page_break()

def set_header_footer(doc, header_text, footer_text):
    sec = doc.sections[0]
    hp = sec.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = hp.add_run(header_text)
    r.font.size = Pt(6.5); r.font.name = 'Georgia'; r.font.color.rgb = _rgb(STONE)
    add_footer_page(doc, footer_text)

def two_col_items(doc, items, id_key="id", size=8.5, blanks="__________"):
    rows = []
    for i in range(0, len(items), 2):
        row = []
        for it in items[i:i+2]:
            row.append(f"{it[id_key]}   {it['stimulus']}  =  {blanks}")
        while len(row) < 2:
            row.append("")
        rows.append(row)
    col_table(doc, rows, [8.7, 8.7], size=size)

# ------------------------------------------------------------ content builders

def cover(doc, lvl):
    n = lvl["n"]; dom = LEVEL_DOM[n]
    kg = bool(lvl.get("kg"))
    logo = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "assets", "logo-icon.png")
    plogo = doc.add_paragraph(); plogo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    plogo.paragraph_format.space_before = Pt(10); plogo.paragraph_format.space_after = Pt(2)
    plogo.add_run().add_picture(logo, width=Cm(2.5))
    # eyebrow
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(2)
    r = p.add_run("C O L L E C T I O N   M Y P   ·   N C E R T")
    r.font.name = 'Georgia'; r.font.bold = True; r.font.size = Pt(8); r.font.color.rgb = _rgb(STONE)
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2)
    r = p.add_run("ABACUS\nMENTAL MATH")
    r.font.name = 'Georgia'; r.font.bold = True; r.font.size = Pt(34); r.font.color.rgb = _rgb(INK)
    # gold band
    band(doc, " ", GOLD, GOLD, size=2, before=0, after=6)
    # level panel
    t = doc.add_table(rows=1, cols=1)
    cell = t.cell(0, 0); shade(cell, dom); set_col_widths(t, [17.4])
    p = cell.paragraphs[0]
    r = p.add_run(f"NIVEAU {n}\n")
    r.font.name = 'Georgia'; r.font.bold = True; r.font.size = Pt(30)
    r.font.color.rgb = _rgb(on_band(dom))
    p2 = cell.add_paragraph()
    r = p2.add_run(f"{lvl['classe_en']}  ·  {lvl['classe_bj']}   —   {lvl['age']}")
    r.font.size = Pt(13); r.font.bold = True; r.font.color.rgb = _rgb(on_band(dom)); r.font.name = 'Georgia'
    set_table_borders(t, sz=4, color=dom, style="single", inside=False)
    doc.add_paragraph().paragraph_format.space_after = Pt(14)
    bilingual(doc,
              "Apprends le calcul mental avec l'abacus : technique après technique, du premier geste jusqu'à la vitesse. Bilingue FR/EN, aligné sur les programmes du Bénin (équivalents NCERT) et le MYP.",
              "Learn mental arithmetic with the abacus: technique by technique, from the first gesture to full speed. Bilingual FR/EN, aligned to the Bénin curriculum (NCERT equivalents) and the MYP.")
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(26)
    r = p.add_run("MOUKODDIM SADIKOU")
    r.font.name = 'Georgia'; r.font.bold = True; r.font.size = Pt(17); r.font.color.rgb = _rgb(INK)
    small(doc, "Mathematics and abacus Teacher — Auteur · Author")
    small(doc, "Édition 2026 — Abacus Mental Math Center of Benin")
    small(doc, "Ouvrage indépendant — aucune affiliation avec l'IBO ; références MYP pour alignement curriculaire uniquement.")
    small(doc, "Independent publication — no affiliation with the IBO; MYP references for curriculum alignment only.")
    # reserved barcode
    t = doc.add_table(rows=1, cols=1)
    cell = t.cell(0, 0); set_col_widths(t, [6.4])
    p = cell.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("EMPLACEMENT CODE-BARRES\n")
    r.font.bold = True; r.font.size = Pt(7.5); r.font.color.rgb = _rgb(STONE); r.font.name = 'Georgia'
    p2 = cell.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p2.add_run("barcode space — ISBN pending\nISBN 978-XX-XXXX-XXX-X")
    r.font.size = Pt(6.5); r.font.color.rgb = _rgb(STONE); r.font.name = 'Georgia'
    set_table_borders(t, sz=10, color=INK, style="dashed", inside=False)
    page_break(doc)

def legal_page(doc, lvl):
    n = lvl["n"]
    h1(doc, "Mentions légales · Publishing note")
    hrule(doc)
    body(doc, f"Abacus Mental Math — Niveau {n} · {lvl['classe_en']} / {lvl['classe_bj']}\nÉdition 2026 — Abacus Mental Math Center of Benin\nAuteur : Moukoddim SADIKOU — Mathematics and abacus Teacher")
    bilingual(doc,
              "Ouvrage indépendant. Aucune affiliation, approbation ou certification par l'IBO ni par un éditeur tiers. Les références à l'IB MYP servent exclusivement d'alignement curriculaire ; les équivalents NCERT sont marqués « équivalent ». Le logo du centre figure en couverture et en quatrième de couverture, avec l'accord écrit du centre.",
              "An independent publication. No affiliation with, endorsement by, or certification by the IBO or any third-party publisher is implied or claimed. References to the IB MYP are for curriculum alignment only; NCERT equivalents are marked 'equivalent'. The centre logo appears on the front and back covers, with the centre's written agreement.")
    bilingual(doc,
              "Impression : noir et blanc recommandée ; les photographies de billes ciel (rouge brique) et billes terre (bleu pétrole) restent distinguables en photocopie grâce à leur motif central (ciel : point ; terre : ligne).",
              "Printing: black-and-white recommended; heaven (brick red) and earth (petrol blue) beads remain distinguishable in photocopier output thanks to their centre motif (heaven: dot; earth: dash).")
    bilingual(doc,
              "Alignement : référentiels Bénin 2004–2021 (aspects des 6e/5e/4e « à vérifier »), réforme 2025-2026 non encore publiée (« à réviser »). Niveaux KG–N10 pour ≈ 5 à 14 ans.",
              "Alignment: Bénin 2004–2021 frameworks (aspects of 6e/5e/4e 'to be verified'); 2025-2026 reform not yet published ('to be revised'). Levels KG–N10 for ages ≈ 5 to 14.")
    body(doc, "ISBN : à attribuer · to be assigned — 2026")
    page_break(doc)

def welcome_pages(doc, lvl):
    n = lvl["n"]
    h1(doc, "Bienvenue ! · Welcome!")
    if n == 1:
        fr = "Bonjour, toi ! Ici, on apprend à calculer avec un abacus — un grand cadre de bois et de jolies billes. Tu vas toucher, regarder, calculer : dans cet ordre. Tes doigts vont devenir très rapides. Sènami, Dossou et Zan t'accompagnent."
        en = "Hello, you! Here we learn to calculate with an abacus — a big wooden frame with lovely beads. You will touch, look, solve: in that order. Your fingers will become very quick. Sènami, Dossou and Zan are with you."
    elif n <= 6:
        fr = "Bienvenue dans le monde des billes. Chaque séance suit le même chemin : tu touches d'abord, tu vois ensuite, tu calcules enfin. Plus tu pratiques, plus tes mains comprennent — et plus ton cerveau retient."
        en = "Welcome to the world of the beads. Every session follows the same path: you touch first, you see next, you solve at last. The more you practise, the more your hands understand — and the more your brain keeps."
    else:
        fr = "Bienvenue. Dans ce niveau, le geste devient invisible : tu visualiseras la tige, tu prévoiras la retenue avant de bouger, tu reliras le résultat sans vérifier — parce que tu sauras que tu ne t'es pas trompé. Le chemin reste le même : technique, régularité, vérification."
        en = "Welcome. At this level the gesture becomes invisible: you will picture the rod, anticipate the carry before you move, and read the result without checking — because you will know you did not slip. The path stays the same: technique, regularity, verification."
    bilingual(doc, fr, en)
    h2(doc, "Comment utiliser ce livre · How to use this book")
    steps = [
        ("TOUCHE · TOUCH IT", "Manipule l'abacus avant de l'écrire. Le geste précède le calcul.", "Handle the abacus before writing. The gesture comes before the calculation."),
        ("VOIS · SEE IT", "Regarde le dessin AVANT / APRÈS : tes yeux apprennent avec tes mains.", "Study the BEFORE / AFTER drawing: your eyes learn with your hands."),
        ("CALCULE · SOLVE IT", "Entraîne-toi sur trois paliers : Échauffement, Entraînement, Défi.", "Practise through three tiers: Warm-up, Core, Challenge."),
        ("LIEN MATHS · MATH LINK", "Le pont avec ta classe : estime, décompose, vérifie.", "The bridge to your class: estimate, split, check."),
        ("FLASH · FLASH", "10 calculs minute : la rapidité vient de la justesse répétée.", "Ten timed sums: speed comes from repeated accuracy."),
        ("AUTO-ÉVAL · SELF-CHECK", "« Je peux… » : coche honnêtement — sinon, revois la leçon.", "'I can…': tick honestly — otherwise, revisit the lesson."),
    ]
    for tag, fr2, en2 in steps:
        rows = [[tag, f"{fr2}\n{en2}"]]
        col_table(doc, rows, [4.6, 12.8])
    page_break(doc)
    h2(doc, "Ton abacus · Your abacus")
    bilingual(doc,
              "L'abacus de la collection a 17 tiges. Sur chaque tige : une bille ciel (valeur 5) et quatre billes terre (valeur 1 chacune). La bille compte quand elle est contre la barre.",
              "The abacus of this collection has 17 rods. On each rod: one heaven bead (worth 5) and four earth beads (worth 1 each). A bead counts when it is against the bar.")
    body(doc, "1 — Tige des unités pointée · Units rod dotted — le point sous la tige marque la position des unités (les décimales vont à droite du point dès le Niveau 6). · The dot under the rod marks the units place (decimals go to the right of the dot from Level 6).")
    body(doc, "2 — Les doigts · Fingers — pouce : faire monter les billes · thumb: move beads up ; index : faire descendre les billes · index finger: move beads down ; jamais les deux mains en même temps au début. · never both hands at once at the beginning.")
    body(doc, "3 — La posture · Posture — assis droit, pieds au sol, épaules relâchées, abacus bien à plat. · Sit upright, feet flat, shoulders relaxed, abacus flat on the table.")
    page_break(doc)
    h2(doc, "Les guides · The guides")
    chars = [("Sènami","Touche · Touch it","Garde les mains sur l'abacus ; calme, précise.","Keeps her hands on the abacus; calm, precise."),
             ("Dossou","Vois · See it","« Et si ? » — il pointe les dessins et pose les questions.","'What if?' — he points at the drawings and asks questions."),
             ("Maya","Calcule · Solve it","Le crayon toujours prêt ; elle vérifie tout ce qui est écrit.","Pencil always ready; she checks everything that is written."),
             ("Zan","Anzan & compétition","Un petit abacus bavard qui « voit » les nombres.","A chatty little abacus who 'sees' the numbers.")]
    for nm, role, fr3, en3 in chars:
        body(doc, f"{nm} — {role}\n{fr3}\n{en3}")
    page_break(doc)

def toc_page(doc, lvl):
    h1(doc, "Sommaire · Contents")
    rows = [["Unité · Unit", "Titre · Title"]]
    for ui, unit in enumerate(lvl["units"], start=1):
        ukey, tfr, ten, intro, lessons = unit
        rows.append([f"U{ui}", f"{tfr} · {ten}"])
    rows.append(["—", "Révision générale · General revision"])
    rows.append(["—", "Test de fin de livre · End-of-book test"])
    rows.append(["—", "Épreuve blanche n°1 · Mock exam 1"])
    rows.append(["—", "Épreuve blanche n°2 · Mock exam 2"])
    col_table(doc, rows, [2.2, 15.2], header_bg=PARCH, size=8.5)
    page_break(doc)

def placement_test(doc, lvl):
    n = lvl["n"]; kg = bool(lvl.get("kg"))
    h1(doc, "Test de placement · Placement test")
    small(doc, "≤ 30 minutes · 30 minutes maximum · Corrigé : voir le guide enseignant · Answer key: in the teacher guide")
    body(doc, "Commence par la partie la plus facile. Ton enseignant écoute et observe — ce test n'a pas de note, il indique seulement où commencer. · Start with the easiest part. Your teacher listens and watches — this test has no grade; it only tells us where to begin.")
    if kg:
        body(doc, "FR — Observation (KG) : compter 1 à 5 (objets réels) · reconnaître les chiffres 0–9 · montrer le 4 avec des gommettes · tenir l'abacus · nommer « bille ciel ». EN: count 1–5 (real objects) · recognise digits 0–9 · show 4 with stickers · hold the abacus · name 'heaven bead'.")
        body(doc, "Résultat : le maître coche le premier palier NON acquis ; l'élève commence à ce palier. · The teacher ticks the first tier NOT acquired; the pupil starts at that tier.")
        page_break(doc)
        return
    tiers = [
        ("Palier 1 — Familier de l'abacus · Familiar with the abacus", ["1+1","2+3","4+1","9−1","3+2","2+2"]),
        ("Palier 2 — Petits Amis · Small Friends", ["4+3","2+4","9−3","5+3","3+3","4+2"]),
        ("Palier 3 — Grands Amis · Big Friends", ["8+6","13−6","9+7","15−8","7+9","12−5"]),
        ("Palier 4 — Grands Nombres · Large numbers", ["34+25","58+17","76−29","120+35","214−48","305+128"]),
        ("Palier 5 — Décimaux · Decimals", ["1.5+2.25","3.4−1.2","0.7+0.8","2.05+1.5","4.6−2.75","1.25+3.5"]),
    ]
    for t, items in tiers:
        band(doc, t, PARCH, INK, size=9)
        rows = [items[i:i+3] for i in range(0, 6, 3)]
        col_table(doc, [[f"{ex}  =  ______" for ex in row] for row in rows], [5.8]*3, size=10)
        small(doc, "6 exercices · ≥ 5/6 pour passer au palier suivant · 6 exercises · 5/6 or more to move on")
    page_break(doc)

def passerelle(doc, lvl):
    n = lvl["n"]
    h1(doc, "Passerelle · Bridge Module")
    small(doc, "Module de reprise à zéro · Zero-base catch-up module · 30–60 pages · ≥ 300 exercices")
    if n <= 7:
        tone = "Retrouve ici, étape par étape, toutes les techniques dont tu vas te servir. Va à ton rythme : tu valides un palier à 9/10 avant de passer au suivant ; sinon, fais la série de renfort — sans honte, avec courage."
        tone_en = "Find here, step by step, every technique you will use. Your pace: clear a tier at 9/10 before moving on; otherwise, do the remedial series — no shame, with courage."
    else:
        tone = "Module express pour reprendre les bases sans détour. Chaque palier se valide à 9/10 ; en dessous, la série de renfort te remet en selle. Ton niveau scolaire ne t'exempte pas de la méthode : il t'en donne juste moins besoin — pas zéro."
        tone_en = "Express module to rebuild the foundations with no detours. Each tier clears at 9/10; below that, the remedial series gets you back in the saddle. Your school level does not exempt you from the method — it just means you need it less, not never."
    bilingual(doc, tone, tone_en)
    h3(doc, "Plan des 5 paliers · The 5 tiers")
    tiers = [("1","Directs & Petits Amis — +/− jusqu'à 20 · Directs & Small Friends up to 20"),
             ("2","Grands Amis — retenues & emprunts · Big Friends — carries and borrows"),
             ("3","Amis mixtes & nombres jusqu'à 1000 · Mixed Friends & numbers to 1000"),
             ("4","Multiplication & division · Multiplication and division"),
             ("5","Décimaux & révision finale · Decimals and final review")]
    for i,(idx, label) in enumerate(tiers):
        body(doc, f"Palier {idx} — {label}")
    page_break(doc)

def passerelle_drills(doc, lvl):
    n = lvl["n"]
    tier_specs = [
        ("Palier 1 — Directs & Petits Amis · Directs & Small Friends", "DIRECT", 2),
        ("Palier 2 — Grands Amis · Big Friends", "BIG", 3),
        ("Palier 3 — Amis mixtes · Mixed Friends", "MIXED", 4),
        ("Palier 4 — Multiplication & division · Multiplication and division", "MUL", 5),
        ("Palier 5 — Décimaux · Decimals", "DEC", 6),
    ]
    all_items = []
    for tier_idx, (label, cls, seedoff) in enumerate(tier_specs):
        h2(doc, label)
        ped = pedal.PEDAL.get(cls)
        body(doc, ped["touche_fr"])
        small(doc, ped["touche_en"])
        rng = random.Random(910_000 + n * 977 + seedoff)
        items = []
        attempts = 0
        while len(items) < 75 and attempts < 40000:
            attempts += 1
            p = excore.gen_problem(rng, cls if cls != "MUL" else ("MUL" if rng.random() < 0.6 else "DIV"), max(2, n - 1), "E" if len(items) < 30 else ("C" if len(items) < 60 else "D"))
            if p is None: continue
            stim, ans, dec, _ = p
            if any(it["stimulus"] == stim for it in items): continue
            items.append({"stimulus": stim, "answer": ans, "palier": "E" if len(items) < 30 else ("C" if len(items) < 60 else "D"), "cls": cls})
        for k, it in enumerate(items):
            it["id"] = f"N{n:02d}-P{tier_idx+1}-{k+1:02d}"
        all_items += items
        exercise_block(doc, items, kg=False)
        h3(doc, "Fiche de validation · Checkpoint — 10 questions (≥ 9/10 pour continuer · to continue)")
        for k, it in enumerate(items[:10]):
            body(doc, f"{k+1}.  {it['stimulus']} = ________")
        small(doc, "Si moins de 9/10 : série de renfort ci-après · If below 9/10: remedial series below.")
        page_break(doc)
    h2(doc, "Séries de renfort · Remedial series")
    body(doc, "Si une fiche de validation est ratée, reprends la section concernée puis fais cette série avant de refaire la fiche. · If a checkpoint was missed, redo the matching section, then this series, before re-testing.")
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
        rem.append({"stimulus": stim, "answer": ans, "palier": "E" if len(rem) < 60 else "C", "cls": cls})
    for k, it in enumerate(rem):
        it["id"] = f"N{n:02d}-PR{k+1:03d}"
    all_items += rem
    exercise_block(doc, rem, kg=False)
    return all_items

def unit_opening(doc, lvl, ui, unit):
    n = lvl["n"]; dom = LEVEL_DOM[n]
    ukey, tfr, ten, intro, lessons = unit
    band(doc, f"UNITÉ {ui} · UNIT {ui}", dom, on_band(dom), size=12)
    h1(doc, f"{tfr.upper()}")
    small(doc, ten)
    body(doc, intro)
    h3(doc, "Je peux… · I can…")
    for lesson in lessons[:4]:
        body(doc, f"☐  {lesson['fr']}\n    {lesson['en']}")
    notions = [lesson["notion"] for lesson in lessons if lesson["notion"] and lesson["notion"] != "—"]
    notions_txt = " · ".join(dict.fromkeys(notions))
    box(doc, [("title", "Dans ta classe · In your class"),
              ("body", f"Ici, tu t'entraînes à : {notions_txt}."),
              ("small", f"Here you practise: {notions_txt}. — Le lien maths rattache la technique à ta classe : estimer, décomposer, vérifier. · Each lesson's Math Link ties the technique to your class: estimate, split, check.")],
            fill=PARCH)
    h3(doc, f"Parcours de l'unité · Unit path — {len(lessons)} leçons · lessons")
    for i, lesson in enumerate(lessons):
        body(doc, f"L{i+1} — {lesson['fr']} · {lesson['en']}")
    small(doc, "Temps estimé · Estimated time : 2 à 4 semaines selon le rythme de la classe · 2 to 4 weeks depending on class pace")
    page_break(doc)

def lesson(doc, lvl, ui, li, entry):
    n = lvl["n"]; dom = LEVEL_DOM[n]
    kg = bool(lvl.get("kg"))
    fr, en, technique, notion, type_lien = entry["fr"], entry["en"], entry["technique"], entry["notion"], entry["lien"]
    cls = excore.tech_class(technique)
    ped = pedal.PEDAL.get(cls, pedal.PEDAL["DEFAULT"])
    seed = n * 100_003 + ui * 1_009 + li
    h2(doc, f"L{li} — {fr}")
    small(doc, en)
    small(doc, f"TECHNIQUE — {technique}  ·  Technique (EN) — {TECH_EN.get(cls, 'technique')}")
    h3(doc, "TOUCH IT · Touche")
    body(doc, ped["touche_fr"])
    small(doc, ped["touche_en"])
    small(doc, f"{ped['esprit_fr']} · {ped['esprit_en']}")
    h3(doc, "SEE IT · Vois")
    body(doc, ped["vhis_fr"])
    small(doc, ped["vhis_en"])
    # SOLVE IT
    count = lvl.get("per_lesson", 30) if not kg else 15
    items = excore.make_lesson_exercises(n, ui, li, technique, notion, count, seed, n)
    h3(doc, "SOLVE IT · Calcule — trois paliers · three tiers")
    exercise_block(doc, items, kg=(n <= 2))
    # MATH LINK
    rng = random.Random(330_000 + n * 97_331 + ui * 977 + li * 31 + seed)
    lien_items = []
    a = rng.randint(1, 9)
    lien_items.append((f"? + {a} = 10", str(10 - a)))
    base = rng.choice([10, 20, 50, 100])
    off = rng.randint(2, base // 2)
    b = base - off
    lien_items.append((f"{off} + ? = {base}", str(b)))
    x, y = rng.randint(11, 49), rng.randint(11, 49)
    c1 = rng.randint(3, min(9, y - 1))
    lien_items.append((f"{x} + {y} = {x + c1} + ?", str(y - c1)))
    p = rng.randint(11, 88); q = rng.randint(11, 88)
    est10 = int((Decimal(p + q) / 10).quantize(Decimal("1"), rounding="ROUND_HALF_UP")) * 10
    lien_items.append((f"Estime · Estimate : {p} + {q} ≈ ? (à la dizaine · to the nearest ten)", f"≈ {est10}"))
    d = rng.randint(3, 60)
    lien_items.append((f"Double de {d} · Double of {d} = ?", str(2 * d)))
    lien_items.append((f"La moitié de {2*d} · Half of {2*d} = ?", str(d)))
    lien_items = [{"stimulus": s, "answer": ans, "id": f"N{n:02d}-U{ui:02d}-L{li:02d}-X{k+1}"} for k, (s, ans) in enumerate(lien_items)]
    box(doc, [("title", "LIEN MATHS · MATH LINK"), ("body", ped["lien_fr"]), ("small", ped["lien_en"])] +
             [("mono", f"{it['id']}   {it['stimulus']}") for it in lien_items], fill="F7E7B8", border="F2A104")
    # FLASH
    rng = random.Random(340_000 + n * 13_777 + ui * 331 + li * 17 + seed)
    fl = []
    attempts = 0
    while len(fl) < 10 and attempts < 4000:
        attempts += 1
        p = excore.gen_problem(rng, cls if cls in ("DIRECT","SMALL","BIG","MIXED","DEC") else "DIRECT", n, "E")
        if p is None: continue
        stim, ans, dec, _ = p
        if any(o["stimulus"] == stim for o in fl): continue
        fl.append({"stimulus": stim, "answer": ans})
    for k, o in enumerate(fl):
        o["id"] = f"N{n:02d}-U{ui:02d}-L{li:02d}-F{k+1:02d}"
    target = {1:"90 s",2:"80 s",3:"75 s",4:"70 s",5:"65 s"}.get(n, "60 s") if n < 7 else "45 s"
    box(doc, [("title", f"FLASH MENTAL · MENTAL FLASH — vise {target} · aim for {target}")] +
             [("mono", "   ".join(o["stimulus"] for o in fl))], fill="EFEFE6", border="8A8A7A")
    # PROBLÈMES
    story_items = stories_mod.gen_problems(n, seed, count=2)
    for k, it in enumerate(story_items):
        it["id"] = f"N{n:02d}-U{ui:02d}-L{li:02d}-P{k+1}"
    story_body = [("title", "PROBLÈMES · WORD PROBLEMS")]
    for it in story_items:
        story_body.append(("mono", it["id"]))
        story_body.append(("body", f"{it['stimulus']}"))
        story_body.append(("small", "Réponse · Answer : ________________"))
    box(doc, story_body, fill="FFFDF6", border="C9C0AC")
    # JEU
    h3(doc, "GAME · Jeu")
    body(doc, ped["game_fr"])
    small(doc, ped["game_en"])
    # ATTENTION
    box(doc, [("title", "ATTENTION · WATCH OUT"), ("body", ped["watch_fr"]), ("small", ped["watch_en"])], fill="FDEBD0", border="C8442C")
    # AUTO-ÉVAL
    body(doc, f"Je peux… · I can… — {fr.lower() if fr and fr[0].isupper() else fr}     ☐")
    small(doc, "Si tu n'es pas sûr, reviens à l'étape Touche · If unsure, go back to Touch it")
    answer_map = {it["id"]: it["answer"] for it in items}
    answer_map.update({it["id"]: it["answer"] for it in lien_items})
    answer_map.update({o["id"]: o["answer"] for o in fl})
    answer_map.update({it["id"]: it["answer"] for it in story_items})
    return answer_map, len(items)

def revision_spread(doc, lvl, ui, title_fr, targeted=False, seed_tag=0):
    n = lvl["n"]
    rng = random.Random(880_000 + n * 977 + ui + seed_tag * 5519)
    label = "Révision ciblée · Targeted revision" if targeted else "Révision · Revision"
    h2(doc, label)
    small(doc, f"Réactive les techniques de l'unité « {title_fr} » et les précédentes — au moins 20 % d'exercices de révision. · Reactivate this unit's techniques and earlier ones — at least 20% review items.")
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
        if targeted:
            it["id"] = f"N{n:02d}-U{ui:02d}-TR{k+1}"
        else:
            it["id"] = f"N{n:02d}-U{ui:02d}-R{k+1:02d}"
    exercise_block(doc, items, kg=(n <= 2))
    return items

def unit_test(doc, lvl, ui):
    n = lvl["n"]
    rng = random.Random(770_000 + n * 131 + ui)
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
        items.append({"stimulus": stim, "answer": ans, "palier": "C"})
    for k, it in enumerate(items):
        it["id"] = f"N{n:02d}-U{ui:02d}-T{k+1:02d}"
    h2(doc, "Test d’unité · Unit test — 20 questions · sur 20 · out of 20")
    two_col_items(doc, items)
    return items

def workshop(doc, lvl, ui, unit_title_fr):
    n = lvl["n"]
    h2(doc, "Atelier · Workshop — page d’activité ouverte · open activity")
    small(doc, f"Pour l'unité « {unit_title_fr} » — prends le temps de créer, pas de répondre. · For the unit '{unit_title_fr}' — take time to create, not to answer.")
    acts = [
        "Écris une courte histoire avec 3 nombres de cette unité (8 à 10 lignes). · Write a short story using 3 numbers from this unit (8–10 lines).",
        "Dessine un abacus qui montre 3 nombres différents que tu aimes. · Draw one abacus showing 3 different numbers you like.",
        "Crée 2 exercices pour un camarade (et corrigé caché au verso). · Create 2 exercises for a classmate (answer hidden on the back).",
        "Explique la technique de cette unité avec tes propres mots — comme si tu l'apprenais à un plus jeune. · Explain this unit's technique in your own words — as if teaching a younger pupil.",
    ]
    for i, a in enumerate(acts):
        body(doc, f"{i+1}.  {a}")
        body(doc, "\n".join(["_" * 58] * (4 if n > 3 else 3)))

def anzan_corner(doc, lvl, ui):
    n = lvl["n"]
    h2(doc, "Coin Anzan · Anzan corner — 10 séquences · 10 sequences")
    small(doc, "Le maître lit les opérations à haute voix ; l'élève pose et calcule sans abacus, en visualisant la tige. · The teacher reads the operations aloud; the pupil works without the abacus, picturing the rod.")
    rng = random.Random(881_000 + n * 131 + ui)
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
        seqs.append((f"N{n:02d}-U{ui:02d}-AN{seq+1:02d}", terms, str(total)))
        mono(doc, f"S{seq+1:02d}   " + "    ".join(terms) + "  =  ________")
    return seqs

def competition_corner(doc, lvl, ui):
    n = lvl["n"]
    h2(doc, "Coin Compétition · Competition corner")
    small(doc, "Prépare le format officiel : Abacus 10 min (calculs posés) · Anzan 10 min (calculs oraux, sans abacus) · Flash 5 min (séries rapides) · 1 point par réponse, égalité départagée au temps le plus court. · Train for the official format: Abacus 10 min · Anzan 10 min · Flash 5 min · 1 point per answer, ties split on the fastest time.")
    rng = random.Random(882_000 + n * 131 + ui)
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
        mono(doc, f"C{k+1:02d}   {stim}  =  ________")
    return items

def general_revision(doc, lvl, extra=0):
    n = lvl["n"]
    h1(doc, "Révision générale · General revision")
    small(doc, "Un balayage de tout le niveau : chaque technique y revient. Ne regarde le corrigé qu'après avoir fini. · A sweep through the whole level: every technique returns. Only look at the answer key once you finish.")
    rng = random.Random(550_000 + n)
    items = []
    attempts = 0
    pool = (["DIRECT"] if n <= 2 else (["DIRECT","SMALL"] if n == 3 else (["DIRECT","SMALL","BIG"] if n == 4 else (["DIRECT","SMALL","BIG","MIXED"] if n == 5 else ["DIRECT","SMALL","BIG","MIXED","MUL","DIV","DEC"])))) + (["SQUARE","PROP"] if n >= 8 else [])
    total = 150 + 25 * extra
    while len(items) < total and attempts < 100_000:
        attempts += 1
        cls = rng.choice(pool)
        pal = "E" if len(items) % 10 < 4 else ("C" if len(items) % 10 < 8 else "D")
        p = excore.gen_problem(rng, cls, n, pal)
        if p is None: continue
        stim, ans, dec, _ = p
        if any(it["stimulus"] == stim for it in items): continue
        items.append({"stimulus": stim, "answer": ans, "palier": pal, "review": True, "cls": cls})
    for k, it in enumerate(items):
        it["id"] = f"N{n:02d}-G{k+1:03d}"
    exercise_block(doc, items, kg=((n <= 2) or (n >= 8)))
    return items

def end_of_book_test(doc, lvl):
    n = lvl["n"]
    h1(doc, "Test de fin de livre · End-of-book test")
    small(doc, "40 questions · 40 minutes · Corrigé : guide enseignant · 40 questions · 40 minutes · Answer key: teacher guide")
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
    two_col_items(doc, items, size=9)
    return items

def certificate_page(doc, lvl):
    n = lvl["n"]; dom = LEVEL_DOM[n]
    doc.add_paragraph()
    box(doc, [("title", "CERTIFICAT DE PROGRESSION · PROGRESS CERTIFICATE"),
              ("body", "Le Abacus Mental Math Center of Benin atteste que"),
              ("small", "The Abacus Mental Math Center of Benin certifies that"),
              ("body", ""),
              ("body", "____________________________________________"),
              ("body", ""),
              ("body", f"a terminé le Niveau {n} — {lvl['classe_en']} / {lvl['classe_bj']} de la collection Abacus Mental Math."),
              ("small", f"has completed Level {n} — {lvl['classe_en']} / {lvl['classe_bj']} of the Abacus Mental Math collection."),
              ("body", ""),
              ("small", "Date · Date : ____________________        Signature · Signature : ____________________")],
            fill="FFFDF6", border=dom, sz=18)

def corrigés_pages(doc, answer_map, lvl):
    n = lvl["n"]
    ids = sorted(answer_map.keys())
    picked = [i for idx, i in enumerate(ids) if idx % 3 == 0]
    h1(doc, "Corrigés sélectionnés · Selected answers")
    small(doc, "Une réponse sur trois, choisie pour t'aider à te corriger. Le corrigé complet est dans le guide enseignant. · One answer in three, chosen to help you self-correct. The full key is in the teacher guide.")
    cols = [[] for _ in range(3)]
    for i, k in enumerate(picked):
        cols[i % 3].append(f"{k}   {answer_map[k]}")
    maxlen = max(len(c) for c in cols) if cols else 0
    rows = []
    for i in range(maxlen):
        rows.append([cols[c][i] if i < len(cols[c]) else "" for c in range(3)])
    col_table(doc, rows, [5.8]*3, size=7.5)

def glossary_pages(doc, lvl):
    h1(doc, "Glossaire · Glossary")
    small(doc, "Vocabulaire bilingue de la collection — FR | EN · Bilingual vocabulary of the collection — FR | EN")
    rows = [["FR", "EN"]]
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../decisions/glossaire.csv"), newline='', encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.append([r["terme_fr"], r["terme_en"]])
    col_table(doc, rows, [8.7, 8.7], header_bg=PARCH, size=7.5)

def cutout_cards(doc, lvl):
    h1(doc, "Fiches à découper · Cut-out cards")
    small(doc, "Découpe le long des pointillés · Cut along the dashed lines")
    cards = [
        ("Bille ciel = 5","Heaven bead = 5","C8442C"),
        ("Bille terre = 1","Earth bead = 1","155E75"),
        ("Petits Amis : 1+4 · 2+3 · 3+2 · 4+1","Small Friends: 1+4 · 2+3 · 3+2 · 4+1","155E75"),
        ("Grands Amis : 10 = 9+1 · 8+2 · 7+3 · 6+4 · 5+5","Big Friends: 10 = 9+1 · 8+2 · 7+3 · 6+4 · 5+5","C8442C"),
        ("Amis mixtes : 5 puis 10","Mixed Friends: 5 then 10","9B5DE5"),
        ("Anzan : regarde, visualise, réponds","Anzan: look, picture, answer","22303A"),
    ]
    rows = []
    for i in range(0, len(cards), 2):
        row = []
        for j in range(2):
            if i + j < len(cards):
                fr, en, color = cards[i+j]
                row.append(f"{fr}\n{en}")
            else:
                row.append("")
        rows.append(row)
    t = col_table(doc, rows, [8.7, 8.7], size=11)
    set_table_borders(t, sz=10, color="8A8A7A", style="dashed")
    for r_i, row in enumerate(t.rows):
        for cell in row.cells:
            cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

def checklist_pages(doc, lvl):
    h1(doc, "Tableau de compétences · Skills checklist")
    small(doc, "Coche honnêtement chaque leçon — FR | EN · Tick honestly each lesson — FR | EN")
    rows = [["Leçon · Lesson", "Je peux… · I can…", "✓"]]
    for ui, unit in enumerate(lvl["units"], start=1):
        ukey, tfr, ten, intro, lessons = unit
        for li, lesson_ in enumerate(lessons, start=1):
            rows.append([f"U{ui}-L{li}  {lesson_['fr']}", lesson_["en"], "☐"])
    col_table(doc, rows, [7.3, 8.3, 1.8], header_bg=PARCH, size=7.5)

def mock_exam(doc, lvl, k):
    n = lvl["n"]
    h1(doc, f"Épreuve blanche n°{k} · Mock exam {k}")
    small(doc, "60 minutes · 50 questions · 1 point par réponse · égalité départagée au plus court · 60 minutes · 50 questions · 1 point per answer · ties on fastest time")
    small(doc, "Conditions réelles · Exam conditions : assis, silence, chronomètre visible · seated, silence, visible timer")
    rng = random.Random(600_000 + n * 787 + k * 13)
    sections = [("A — Abacus (posé) · Written abacus", ["DIRECT"] if n <= 2 else (["DIRECT","SMALL"] if n == 3 else (["DIRECT","SMALL","BIG"] if n == 4 else ["DIRECT","SMALL","BIG","MIXED"])), 20),
                ("B — Anzan (oral, sans abacus) · Oral, no abacus", ["DIRECT"] if n <= 2 else (["DIRECT","SMALL"] if n == 3 else (["DIRECT","SMALL","BIG"] if n == 4 else ["DIRECT","SMALL","BIG","MIXED"])), 15),
                ("C — Flash (30 secondes · 30 seconds)", ["DIRECT","SMALL"], 15)]
    answers = {}
    idx = 0
    for slabel, pool, count in sections:
        band(doc, slabel, PARCH, INK, size=9)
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
        sec_items = []
        for j, it in enumerate(items):
            idx += 1
            iid = f"N{n:02d}-EB{k}-{idx:02d}"
            answers[iid] = it["answer"]
            sec_items.append({"id": iid, "stimulus": f"{idx}.  {it['stimulus']}"})
        two_col_items(doc, sec_items, size=8)
    return answers


def back_cover(doc):
    logo = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "assets", "logo-full.png")
    page_break(doc)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before = Pt(70)
    p.add_run().add_picture(logo, width=Cm(4.6))
    small(doc, "")
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Édition 2026 — Abacus Mental Math Center of Benin")
    r.font.name = 'Georgia'; r.font.size = Pt(9.5); r.font.color.rgb = _rgb(STONE)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Ouvrage indépendant — aucune affiliation avec l'IBO ; références MYP pour alignement curriculaire uniquement.")
    r.font.size = Pt(7.5); r.font.color.rgb = _rgb(STONE); r.font.name = 'Georgia'
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Independent publication — no affiliation with the IBO; MYP references for curriculum alignment only.")
    r.font.size = Pt(7.5); r.font.color.rgb = _rgb(STONE); r.font.name = 'Georgia'
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("ISBN : à attribuer · to be assigned")
    r.font.size = Pt(8); r.font.color.rgb = _rgb(STONE); r.font.name = 'Georgia'

# ============================================================ assembly
def build_level(n):
    lvl = next(l for l in LEVELS if l["n"] == n)
    kg = bool(lvl.get("kg"))
    title_fr = f"Abacus Mental Math — Niveau {n} ({lvl['classe_en']} / {lvl['classe_bj']})"
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../output/student-docx")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, f"Abacus-Mental-Math-N{n:02d}-Student-Book.docx")
    doc = new_doc()
    set_header_footer(doc, f"Abacus Mental Math — Niveau {n} · {lvl['classe_en']} / {lvl['classe_bj']}", f"Abacus Mental Math — Édition 2026 · N{n}")
    answers = {}
    counts = {"lesson": 0, "unit_test": 0, "revision": 0, "general": 0, "passerelle": 0, "end": 0, "mock": 0, "mathlink": 0, "flash": 0, "competition": 0}
    cover(doc, lvl)
    legal_page(doc, lvl)
    welcome_pages(doc, lvl)
    toc_page(doc, lvl)
    placement_test(doc, lvl)
    if n >= 3:
        passerelle(doc, lvl)
        ps_items = passerelle_drills(doc, lvl)
        for it in ps_items:
            answers[it["id"]] = it["answer"]; counts["passerelle"] += 1
        page_break(doc)
    for ui, unit in enumerate(lvl["units"], start=1):
        ukey, title_fr_u, title_en_u, intro, lessons = unit
        unit_opening(doc, lvl, ui, unit)
        for li, entry in enumerate(lessons, start=1):
            ans_map, ex_count = lesson(doc, lvl, ui, li, entry)
            for k, v in ans_map.items():
                answers[k] = v
                if "-X" in k:
                    counts["mathlink"] += 1
                elif "-F" in k:
                    counts["flash"] += 1
                else:
                    counts["lesson"] += 1
            page_break(doc)
        rev_items = revision_spread(doc, lvl, ui, title_fr_u)
        for it in rev_items:
            answers[it["id"]] = it["answer"]; counts["revision"] += 1
        page_break(doc)
        rev2_items = revision_spread(doc, lvl, ui, title_fr_u, targeted=True, seed_tag=1)
        for it in rev2_items:
            answers[it["id"]] = it["answer"]; counts["revision"] += 1
        page_break(doc)
        ut_items = unit_test(doc, lvl, ui)
        for it in ut_items:
            answers[it["id"]] = it["answer"]; counts["unit_test"] += 1
        if n <= 6:
            page_break(doc)
            workshop(doc, lvl, ui, title_fr_u)
        if n >= 6:
            page_break(doc)
            seqs = anzan_corner(doc, lvl, ui)
            comp_items = competition_corner(doc, lvl, ui)
            for i, (stim, ans) in enumerate(comp_items):
                answers[f"N{n:02d}-U{ui:02d}-CC{i+1:02d}"] = ans
            counts["competition"] += len(comp_items)
        page_break(doc)
    gr_items = general_revision(doc, lvl, extra={7: 6, 8: 4, 9: 6}.get(n, 0))
    for it in gr_items:
        answers[it["id"]] = it["answer"]; counts["general"] += 1
    page_break(doc)
    end_items = end_of_book_test(doc, lvl)
    for it in end_items:
        answers[it["id"]] = it["answer"]; counts["end"] += 1
    page_break(doc)
    certificate_page(doc, lvl)
    page_break(doc)
    corrigés_pages(doc, answers, lvl)
    page_break(doc)
    glossary_pages(doc, lvl)
    page_break(doc)
    cutout_cards(doc, lvl)
    page_break(doc)
    checklist_pages(doc, lvl)
    page_break(doc)
    for k in (1, 2):
        eb_answers = mock_exam(doc, lvl, k)
        answers.update(eb_answers); counts["mock"] += len(eb_answers)
        page_break(doc)
    back_cover(doc)
    doc.save(out)
    total_ex = sum(counts.values())
    manifest = {"niveau": n, "fichier": os.path.basename(out), "format": "docx",
                "elements": counts, "total_items_avec_reponse": total_ex}
    with open(os.path.join(out_dir, f"manifest-{n:02d}.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    return out, total_ex, counts

if __name__ == "__main__":
    levels = [int(a) for a in sys.argv[1:]] or list(range(1, 11))
    for n in levels:
        out, total_ex, counts = build_level(n)
        print(f"niveau {n}: {os.path.basename(out)} — {total_ex} items avec réponse · counts={counts}", flush=True)
