# -*- coding: utf-8 -*-
"""Builds the 10 teacher guides as Word (.docx) — editable companion of the PDFs.
Same content and same answer keys as build_guide.py (PDF), which reads the
seed-generated keys in build/.tmp/answers-niveau-NN.json.
Run: python build_guide_docx.py [level ...]
"""
import sys, os, json, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import theme
from theme import LEVEL_DOM
import excore
import pedal
from plan_data_bridge import LEVELS
from wordgen import (new_doc, add_footer_page, h1, h2, h3, h4, body, small, mono,
                     bilingual, hrule, band, col_table, shade, set_col_widths)
from wordgen import _rgb, INK, TEAL, STONE, PARCH, GOLD, on_band
from build_student_docx import box, set_table_borders, set_header_footer, page_break
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def load_json(name):
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../build/.tmp", name)
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    return {}

def answers_for(answers, prefix):
    return {k: v for k, v in answers.items() if k.startswith(prefix)}

def answer_table(doc, items, cols=3, size=7.0):
    ids = sorted(items.keys())
    if not ids:
        return
    per_col = math.ceil(len(ids) / cols)
    columns = [ids[i*per_col:(i+1)*per_col] for i in range(cols)]
    maxlen = max(len(c) for c in columns)
    rows = []
    for i in range(maxlen):
        row = []
        for c in columns:
            row.append(f"{c[i]}   {items[c[i]]}" if i < len(c) else "")
        rows.append(row)
    col_table(doc, rows, [17.4/cols]*cols, size=size)

def prefix_block(doc, title, answers, prefix, cols=4):
    sub = answers_for(answers, prefix)
    if not sub:
        return
    h2(doc, f"{title}  ({len(sub)} items)")
    answer_table(doc, sub, cols=cols, size=7.0)

def cover_guide(doc, lvl):
    n = lvl["n"]; dom = LEVEL_DOM[n]
    logo = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "assets", "logo-icon.png")
    plogo = doc.add_paragraph(); plogo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    plogo.paragraph_format.space_before = Pt(10); plogo.paragraph_format.space_after = Pt(2)
    plogo.add_run().add_picture(logo, width=Cm(2.5))
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(2)
    r = p.add_run("G U I D E   D E   L ’ E N S E I G N A N T")
    r.font.name = 'Georgia'; r.font.bold = True; r.font.size = Pt(8); r.font.color.rgb = _rgb(STONE)
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2)
    r = p.add_run("ABACUS\nMENTAL MATH")
    r.font.name = 'Georgia'; r.font.bold = True; r.font.size = Pt(34); r.font.color.rgb = _rgb(INK)
    band(doc, " ", GOLD, GOLD, size=2, before=0, after=6)
    t = doc.add_table(rows=1, cols=1)
    cell = t.cell(0, 0); shade(cell, dom); set_col_widths(t, [17.4])
    p = cell.paragraphs[0]
    r = p.add_run(f"GUIDE NIVEAU {n}\n")
    r.font.name = 'Georgia'; r.font.bold = True; r.font.size = Pt(30)
    r.font.color.rgb = _rgb(on_band(dom))
    p2 = cell.add_paragraph()
    r = p2.add_run(f"{lvl['classe_en']}  ·  {lvl['classe_bj']}   —   {lvl['age']}")
    r.font.size = Pt(13); r.font.bold = True; r.font.color.rgb = _rgb(on_band(dom)); r.font.name = 'Georgia'
    set_table_borders(t, sz=4, color=dom, style="single", inside=False)
    doc.add_paragraph().paragraph_format.space_after = Pt(14)
    bilingual(doc,
              "Le guide de l'enseignant : plan de chaque leçon, erreurs fréquentes et remédiation, différenciation, questions à poser, corrigés intégraux, test de placement et suivi de classe. Bilingue FR/EN — un ouvrage indépendant.",
              "The teacher guide: every lesson planned — common errors and fixes, differentiation, questions to ask, complete answer keys, placement test and class tracking. Bilingual FR/EN — an independent publication.")
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(26)
    r = p.add_run("MOUKODDIM SADIKOU")
    r.font.name = 'Georgia'; r.font.bold = True; r.font.size = Pt(17); r.font.color.rgb = _rgb(INK)
    small(doc, "Mathematics and abacus Teacher — Auteur · Author")
    small(doc, "Édition 2026 — Abacus Mental Math Center of Benin")
    small(doc, "Ouvrage indépendant — aucune affiliation avec l'IBO ; références MYP pour alignement curriculaire uniquement.")
    small(doc, "Independent publication — no affiliation with the IBO; MYP references for curriculum alignment only.")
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

def legal_note(doc, lvl):
    n = lvl["n"]
    h1(doc, "Mentions · Publishing note")
    hrule(doc)
    body(doc, f"Abacus Mental Math — Niveau {n} · Guide de l'enseignant · Teacher guide\nÉdition 2026 — Abacus Mental Math Center of Benin · Auteur : Moukoddim SADIKOU (Mathematics and abacus Teacher)")
    bilingual(doc,
              "Document d'accompagnement du manuel. Ouvrage indépendant : aucune affiliation, approbation ou certification par l'IBO ni par un éditeur tiers. Les références au MYP servent exclusivement à l'alignement curriculaire ; « Oxford » = équivalent NCERT marqué « équivalent » ; référentiels Bénin 2004–2021 avec les aspects 6e/5e/4e « à vérifier » ; réforme 2025-2026 : « à réviser » dès publication. Les corrigés sont complets ; le manuel élève n'imprime qu'un corrigé sur trois.",
              "Companion document to the student book. Independent publication: no affiliation with, endorsement by, or certification by the IBO or any third-party publisher. MYP references are for curriculum alignment only; 'Oxford' = NCERT equivalents marked 'equivalent'; Bénin 2004–2021 frameworks with 6e/5e/4e aspects 'to be verified'; 2025-2026 reform: 'to be revised' once published. Answer keys are complete; the student book prints only one in three.")
    bilingual(doc,
              "Utilisation des corrigés : ne distribuez pas ce guide aux élèves. Le corrigé complet par ID permet la correction rapide et la remédiation ciblée.",
              "Using the keys: do not distribute this guide to pupils. The complete key by exercise ID enables swift marking and targeted remediation.")
    body(doc, "ISBN : à attribuer · to be assigned")
    page_break(doc)

def how_to_use(doc, lvl):
    h1(doc, "Comment utiliser ce guide · How to use this guide")
    bilingual(doc,
              "Chaque fiche de leçon reprend l'ordre Touche → Vois → Calcule du manuel. Le corrigé intégral de la leçon (tous les IDs) est en bas de la fiche. Les consignes sont bilingues : lisez la langue de votre classe, le contenu est identique.",
              "Each lesson card mirrors the student book order Touch it → See it → Solve it. The complete key for the lesson (all IDs) is at the bottom of the card. Instructions are bilingual: read in the language of your class; the content is identical.")
    rows = [
        ("Fiche de cours / Lesson card", "Objectifs, plan de 40 minutes, questions, erreurs fréquentes + remédiation, différenciation, corrigé complet.", "Objectives, 40-minute plan, questions, common errors + fixes, differentiation, complete key."),
        ("Fiche unité / Unit card", "Objectifs globaux, notion maths du programme, 3 semaines indicatives, fiche de suivi de classe.", "Global objectives, the programme Maths link, suggested 3 weeks, class tracking sheet."),
        ("Suivi de classe / Class tracking", "Un tableau par unité : acquisition des leçons par élève (Acquis / À revoir).", "One grid per unit: lesson acquisition per pupil (Secure / To revisit)."),
        ("Épreuves blanches / Mock exams", "2 par livre, corrigés complets ici (IDs N-EB…).", "Two per book, complete keys here (IDs N-EB…)."),
    ]
    for t, fr, en in rows:
        box(doc, [("title", t), ("body", fr), ("small", en)], fill=PARCH)
    body(doc, "Les trois paliers · The three tiers : Échauffement (40 %, id E), Entraînement (40 %, id C), Défi (20 %, id D). La cible : fluidité, pas élitisme — tout le monde passe au niveau suivant avec ≥ 80 % de réussite globale sur E+C. · Warm-up (40%, ID E), Core (40%, ID C), Challenge (20%, ID D). The goal is fluency, not elitism — everyone moves up with ≥ 80% global success on E+C.")
    body(doc, "Le test de placement · The placement test : page suivante. Corrigé et tableau palier → point de reprise inclus. Règle d'or : reprise au premier palier NON acquis — même en Grade 9. · Golden rule: re-entry at the first tier NOT acquired — even in Grade 9.")
    page_break(doc)

def method_pages(doc, lvl):
    h1(doc, "La méthode de la collection · The collection’s method")
    pts = [
        ("1. Touche d'abord.", "La mémoire des mains précède celle des yeux : la bille ciel (5) et la bille terre (1) ont des gestes distincts — pouce pour monter, index pour descendre. Un élève qui sait poser, sait déjà presque lire.",
         "1. Touch first.", "Hand memory comes before eye memory: the heaven bead (5) and the earth bead (1) have distinct gestures — thumb up, index down. A pupil who can set can almost already read."),
        ("2. Vois ensuite.", "L'enfant qui explique son dessin apprend deux fois : il nomme la tige, la valeur, la bille. Exigez la verbalisation : « sur la tige des unités… », « je descends la bille ciel… ».",
         "2. See next.", "The child who explains the drawing learns twice: rod, value, bead. Require verbalisation: 'on the units rod…', 'I push the heaven bead down…'."),
        ("3. Calcule enfin.", "Toujours dans l'ordre Échauffement → Entraînement → Défi. Pas de saut de palier sans 80 % sur le précédent. La vitesse vient de la répétition juste — jamais de la précipitation.",
         "3. Solve at last.", "Always in the order Warm-up → Core → Challenge. No skipping a tier without 80% on the previous one. Speed comes from accurate repetition — never from rushing."),
        ("Les amis de 5 puis de 10 puis les deux ensemble", "Petits Amis, puis Grands Amis, puis Amis mixtes — dans cet ordre, jamais inversé. L'ordre n'est pas négociable : chaque technique s'appuie sur la précédente.",
         "Friends of 5, then of 10, then both together", "Small Friends, then Big Friends, then Mixed Friends — in this order, never reversed. Not negotiable: each technique rests on the previous one."),
        ("Anzan (N6+)", "Calcul sur un abacus imaginé — d'abord yeux ouverts puis fermés. Séances de 10 minutes, jamais au détriment du geste réel.",
         "Anzan (N6+)", "Calculating on an imagined abacus — eyes open first, then closed. 10-minute sessions, never at the cost of real gesture work."),
        ("Compétition (N6+)", "Format national — Abacus 10 min, Anzan 10 min, Flash 5 min, 1 point par réponse, égalité départagée au temps. Deux épreuves blanches par livre ; le calendrier 12 semaines est en fin de guide.",
         "Competition (N6+)", "National format — Abacus 10 min, Anzan 10 min, Flash 5 min, 1 point per answer, ties on time. Two mock exams per book; the 12-week calendar is at the end of this guide."),
        ("L'erreur est un matériau.", "La remédiation commence toujours par nommer l'erreur avec bienveillance (« tu as poussé la bille ciel alors qu'elle était déjà là »), puis le geste correct, puis une série courte.",
         "Error is material.", "Remediation always starts by naming the error kindly ('you pushed the heaven bead when it was already there'), then the correct gesture, then a short series."),
        ("Rythme.", "10 minutes par jour valent mieux que 1 heure le samedi. Affichez le calendrier de pratique ; petits groupes de 4, tuteur = un élève plus avancé.",
         "Rhythm.", "10 minutes a day beats one hour on Saturday. Display the practice calendar; groups of four, with a more advanced pupil as tutor."),
    ]
    for fr_t, fr_b, en_t, en_b in pts:
        body(doc, f"{fr_t}")
        small(doc, fr_b)
        small(doc, f"{en_t} — {en_b}")
    box(doc, [("title", "Repères de succès · Success markers"),
              ("body", "Fin de Niveau 2 : directs fluides jusqu'à 20 · end of Level 2: fluent directs to 20"),
              ("body", "Fin de Niveau 4 : Grands Amis fiables · end of Level 4: reliable Big Friends"),
              ("body", "Fin de Niveau 6 : multiplication + début anzan · end of Level 6: multiplication + introduction to anzan"),
              ("body", "Fin de Niveau 8 : flash anzan + carrés ≤ 25 · end of Level 8: flash anzan + squares ≤ 25")], fill="FFF3BE")
    page_break(doc)

PLACEMENT_CORRIGE = {
    "Palier 1 — Familier de l'abacus · Familiar with the abacus": ["1+1 = 2","2+3 = 5","4+1 = 5","9−1 = 8","3+2 = 5","2+2 = 4"],
    "Palier 2 — Petits Amis · Small Friends": ["4+3 = 7","2+4 = 6","9−3 = 6","5+3 = 8","3+3 = 6","4+2 = 6"],
    "Palier 3 — Grands Amis · Big Friends": ["8+6 = 14","13−6 = 7","9+7 = 16","15−8 = 7","7+9 = 16","12−5 = 7"],
    "Palier 4 — Grands Nombres · Large numbers": ["34+25 = 59","58+17 = 75","76−29 = 47","120+35 = 155","214−48 = 166","305+128 = 433"],
    "Palier 5 — Décimaux · Decimals": ["1.5+2.25 = 3.75","3.4−1.2 = 2.2","0.7+0.8 = 1.5","2.05+1.5 = 3.55","4.6−2.75 = 1.85","1.25+3.5 = 4.75"],
}

def placement_section(doc, lvl):
    n = lvl["n"]
    h1(doc, "Test de placement — corrigé et reprise · Placement test — key and re-entry")
    body(doc, "FR — Le test (≤ 30 min) est dans le manuel. Corrigez ici ; un palier est acquis à ≥ 5/6. Reprenez au premier palier non acquis (même en Grade 9).")
    small(doc, "EN — The test (≤ 30 min) is in the student book. Mark here; a tier is acquired at ≥ 5/6. Re-enter at the first tier not acquired (even in Grade 9).")
    if lvl.get("kg"):
        h3(doc, "KG — grille d'observation · KG — observation grid")
        for item in ["Compter 1 à 5 (objets) / Count 1–5 (objects)", "Reconnaître 0–9 / Recognise 0–9", "Montrer 4 gommettes / Show 4 stickers", "Tenir l'abacus correctement / Hold the abacus correctly", "Nommer la bille ciel / Name the heaven bead"]:
            body(doc, f"☐  {item}")
        small(doc, "Premier item non acquis → commencer à la fiche correspondante du manuel. · First unchecked item → start at the matching card in the book.")
        page_break(doc)
        return
    for tier, sols in PLACEMENT_CORRIGE.items():
        band(doc, tier, PARCH, INK, size=8)
        col_table(doc, [sols[i:i+3] for i in range(0, 6, 3)], [5.8]*3, size=9.5)
    h3(doc, "Palier non acquis → reprise · Tier not acquired → re-entry")
    reprise = [
        ("Palier 1", "N1 (KG) dès L1 ; N2 dès le début ; N3+ : Passerelle, Palier 1", "N1 (KG) from L1; N2 from the start; N3+: Bridge Module, Tier 1"),
        ("Palier 2", "N3 — Unité 2 (Petits Amis) ; en deçà : réviser N2", "N3 — Unit 2 (Small Friends); below that: revise N2"),
        ("Palier 3", "N4 — Unité 3 (Grands Amis) ; en deçà : N3", "N4 — Unit 3 (Big Friends); below that: N3"),
        ("Palier 4", "N6 — Unités 2–4 (multiplication, division) ; en deçà : N5", "N6 — Units 2–4 (multiplication, division); below that: N5"),
        ("Palier 5", "N7 — Unités 3–5 (décimaux) ; en deçà : N6", "N7 — Units 3–5 (decimals); below that: N6"),
    ]
    for tier, fr, en in reprise:
        body(doc, f"{tier} — {fr}\n{en}")
    page_break(doc)

def class_governance(doc, lvl):
    h1(doc, "Les règles de la classe de calcul · Mental-maths class rules")
    body(doc, "Affichez ces 8 règles en classe ; relisez-les le premier lundi de chaque mois. · Display these 8 rules in class; re-read them on the first Monday of each month.")
    rules = [
        ("L'abacus est un outil, pas un jouet.", "The abacus is a tool, not a toy."),
        ("On pose, on lit, on écrit — dans cet ordre.", "Set, read, write — in that order."),
        ("Une bille = un geste ; un geste = une idée.", "One bead = one move; one move = one idea."),
        ("On se trompe pour apprendre : on nomme l'erreur sans se moquer.", "We err to learn: errors are named, never mocked."),
        ("10 minutes par jour — jamais en sautant la séance.", "10 minutes a day — never skipped."),
        ("Les plus rapides aident les plus lents — jamais à leur place.", "Fast pupils help slow pupils — never instead of them."),
        ("On écoute la consigne complète avant de toucher les billes.", "We hear the full instruction before touching the beads."),
        ("Le calme est la condition du calcul.", "Calm is the condition of calculation."),
    ]
    for i, (fr, en) in enumerate(rules, 1):
        body(doc, f"{i}.  {fr}")
        small(doc, en)
    body(doc, "Rituel d'ouverture (2 minutes) · Opening ritual (2 minutes) : silence, posture, date, « objectif du jour » lu par un élève, 3 respirations, 1 calcul oral de révision. · Silence, posture, date, 'goal of the day' read by a pupil, 3 breaths, 1 oral revision sum.")
    body(doc, "Rituel de clôture (1 minute) · Closing ritual (1 minute) : « Je peux… » ×3 par la classe ; rangement des abacus ; cahier fermé. · The class says 'I can…' three times; abacuses tidied; books closed.")
    page_break(doc)

def year_calendar(doc, lvl):
    h1(doc, "Calendrier indicatif · Indicative calendar (année scolaire · school year)")
    months = [
        ("Septembre", "Placement test ; présentation de la collection ; règles de classe ; matériel (1 abacus / élève). · Placement test; collection launch; class rules; equipment."),
        ("Octobre", "Unités 1–2 ; première séance de rattrapage ; distribution des fiches de suivi. · Units 1–2; first catch-up session; tracking sheets issued."),
        ("Novembre", "Unité 3 ; rattrapage ciblé ; 1re réunion parents (facultative). · Unit 3; targeted catch-up; first parents meeting (optional)."),
        ("Décembre", "Bilan du 1er trimestre ; test d'unité ; révision générale courte avant les fêtes. · End of term 1 review; unit tests; short general revision before the holidays."),
        ("Janvier", "Unités du milieu de livre ; interclasse fraction/produit selon niveau ; mock #1 (n≥6). · Mid-book units; fraction/product work per level; mock #1 (n≥6)."),
        ("Février", "Consolidation ; anzan (n≥6) ; remédiation de groupe. · Consolidation; anzan (n≥6); group remediation."),
        ("Mars", "Unités avancées ; préparation aux examens (questions type BAC/CEP/BEPC). · Advanced units; exam-style preparation."),
        ("Avril", "Mock #2 (n≥6) ; bilan individuel ; lettres aux parents pour les élèves à risque. · Mock #2 (n≥6); individual reviews; letters to parents for at-risk pupils."),
        ("Mai", "Révision générale ; test de fin de livre ; calendrier compétition lancé (n≥6). · General revision; end-of-book test; competition calendar launched (n≥6)."),
        ("Juin–Juillet", "Épreuve blanche officielle (au centre) ; certificats ; clôture et rangement ; archivage des suivis de classe. · Official mock exam (at the centre); certificates; close-down and tidying; filing of class trackers."),
    ]
    col_table(doc, [["Mois · Month", "Focus · Focus"]] + months, [4.2, 13.2], header_bg=PARCH, size=8)
    page_break(doc)

def maths_bridge(doc, lvl):
    h1(doc, "Le pont avec les mathématiques · The bridge to maths")
    body(doc, "Conformément à D-06, la stratégie « Lien maths » relie chaque séance aux compétences du programme — par les stratégies (estimation, décomposition, vérification), jamais par la magnitude des nombres. · Per D-06, the 'Maths link' strategy connects each session to programme skills — through strategies (estimation, decomposition, verification), never through number magnitude.")
    bridges = [
        ("Estimation avant calcul", "Estimation before calculation", "Avant chaque palier, annoncer un ordre de grandeur ; comparer après vérification à l'abacus. · Before every tier, announce an order of magnitude; compare after checking on the abacus."),
        ("Décomposition en dizaines et unités", "Decomposition into tens and ones", "46 = 40 + 6 : poser d'abord la tige des dizaines, puis celle des unités ; lire à voix haute. · 46 = 40 + 6: set the tens rod first, then the ones; read aloud."),
        ("Les paires amis de 5 et de 10", "Friends of 5 and of 10", "Automatiser 1↔️4, 2↔️3 (amis de 5) puis 1↔️9…5↔️5 (amis de 10) ; cartes-flash en classe. · Automate 1↔️4, 2↔️3 (friends of 5), then 1↔️9…5↔️5 (friends of 10); class flash cards."),
        ("Vérification par l'opération inverse", "Checking with the inverse operation", "Après 34+25 = 59, faire écrire 59−25 = 34 : la preuve par renversement. · After 34+25 = 59, have pupils write 59−25 = 34: proof by reversal."),
        ("Calcul posé et calcul mental", "Written vs mental calculation", "Comparer les deux procédures : même réponse, mêmes pièges (retenues) ; discussion collective. · Compare both procedures: same answer, same traps (carries); whole-class discussion."),
        ("Table de multiplication et division inverse", "Times tables and inverse division", "Chaque produit mémorisé est aussi un quotient connu : 7 × 8 = 56 ↔️ 56 ÷ 7 = 8. · Each memorised product is also a known quotient: 7 × 8 = 56 ↔ 56 ÷ 7 = 8."),
        ("Fractions et décimaux", "Fractions and decimals", "1/2 = 0.5 ; une tige supplémentaire pour les dixièmes (N7+) : lire 3.4 comme « 3 unités et 4 dixièmes ». · 1/2 = 0.5; an extra rod for tenths (N7+): read 3.4 as '3 units and 4 tenths'."),
        ("Grandeurs et problèmes", "Magnitudes and word problems", "Transformer 2 problèmes du cahier de classe par semaine en calculs d'abacus. · Convert 2 class-workbook word problems per week into abacus calculations."),
    ]
    for fr, en, desc in bridges:
        body(doc, f"{fr} · {en}")
        small(doc, desc)
    page_break(doc)

def parents_letter(doc, lvl):
    h1(doc, "Lettre type aux parents · Template letter to parents")
    small(doc, "À photocopier sur papier à en-tête du centre ou à recopier dans le cahier de liaison. Ne pas ajouter d'e-mail ni de numéro non validé. · Photocopy on centre letterhead or copy into the liaison notebook. Do not add an e-mail address or an unvalidated phone number.")
    h3(doc, "FR")
    body(doc, "Chers parents,\n\nCette année, votre enfant apprend le calcul mental avec l'abacus, dans la continuité du programme de sa classe. Chaque semaine, il travaille 10 minutes par jour en classe, en plus de la séance de 40 minutes. Votre rôle est simple : encourager, écouter, ne pas corriger à sa place.\n\nComment aider à la maison ?\n1. Un endroit calme et un abacus posé devant votre enfant.\n2. 5 minutes suffisent : posez un nombre, lisez-le ensemble, puis additionnez ou soustrayez.\n3. Valorisez l'effort (« tu as bien pris le temps ») plus que la vitesse.\n4. Jamais de punition liée au calcul : le stress bloque la mémoire des gestes.\n5. Si votre enfant bloque trois fois de suite sur la même technique, parlez-en à l'enseignant : une séance de rattrapage existe.\n\nLa méthode suit une séquence verrouillée : d'abord les gestes directs, puis les Petits Amis (amis de 5), puis les Grands Amis (amis de 10), puis les deux ensemble. Ne changez pas l'ordre.\n\nJe reste disponible lors des réunions de parents.\n\nMoukoddim SADIKOU — Mathematics and abacus Teacher\nAbacus Mental Math Center of Benin")
    h3(doc, "EN")
    body(doc, "Dear parents,\n\nThis year your child will learn mental arithmetic with the abacus, in line with their class programme. Each week they work 10 minutes a day in class, in addition to the 40-minute session. Your role is simple: encourage, listen, and never do the calculation in their place.\n\nHow to help at home?\n1. A quiet spot and an abacus in front of your child.\n2. Five minutes is enough: set a number, read it together, then add or subtract.\n3. Praise effort ('you took your time') over speed.\n4. Never punish mistakes linked to calculation: stress blocks gesture memory.\n5. If your child is stuck three times on the same technique, speak to the teacher: a catch-up session exists.\n\nThe method follows a locked sequence: direct moves first, then Small Friends (friends of 5), then Big Friends (friends of 10), then both together. Please do not change the order.\n\nI remain available at parents' meetings.\n\nMoukoddim SADIKOU — Mathematics and abacus Teacher\nAbacus Mental Math Center of Benin")
    page_break(doc)

def parents_evening(doc, lvl):
    h1(doc, "Séance d’information parents — 45 minutes · Parents’ evening — 45 minutes")
    body(doc, "Objectif : faire vivre la méthode aux parents pour qu'ils la soutiennent à la maison. · Goal: let parents experience the method so they can support it at home.")
    seq = [
        ("5′", "Mot de bienvenue ; rappel : l'abacus est un outil de calcul, pas de magie. · Welcome; reminder: the abacus is a calculation tool, not magic."),
        ("10′", "Démonstration vivante : 4+3 par Petits Amis, 8+6 par Grands Amis ; un parent tente 7+5 au tableau. · Live demo: 4+3 via Small Friends, 8+6 via Big Friends; a parent tries 7+5 at the board."),
        ("10′", "Lecture du guide parents (lettre) ; questions sur la pratique quotidienne. · Reading of the parents' letter; questions on daily practice."),
        ("10′", "Ateliers tournants (3 tables de 8 parents) : poser, lire, calculer — 2 abacus par table. · Rotating workshops (3 tables of 8 parents): set, read, calculate — 2 abacuses per table."),
        ("5′", "Calendrier de l'année, dates des réunions et de l'épreuve blanche. · Year calendar, dates of meetings and of the mock exam."),
        ("5′", "Questions libres · Open Q&A."),
    ]
    col_table(doc, [["Temps · Time", "Contenu · Content"]] + seq, [2.2, 15.2], header_bg=PARCH, size=8.5)
    body(doc, "Matériel · Materials : 6 abacus (si possible un par table), ardoises ou papier brouillon, la lettre type photocopiée, le calendrier annuel, 1 exemplaire du manuel (à montrer, pas à distribuer). · 6 abacuses if possible, slates or scrap paper, the template letter photocopied, the year calendar, one copy of the book (to show, not to hand out).")
    body(doc, "Messages clés · Key messages : la méthode est progressive et verrouillée ; la pratique quotidienne prime ; l'erreur est un signe d'apprentissage ; les parents ne corrigent pas à la place ; le centre n'est affilié à aucun organisme extérieur. · The method is progressive and locked; daily practice first; error signals learning; parents never do the maths for the child; the centre is not affiliated with any outside body.")
    page_break(doc)

def references_page(doc, lvl):
    n = lvl["n"]
    h1(doc, "Références officielles de ce niveau · Official references for this level")
    rows = []
    ref = [("Bénin 2004–2021", lvl.get("benin")), ("« Oxford » = équivalent NCERT", lvl.get("oxford")), ("MYP (ouvrages de la collection)", lvl.get("myp")), ("Sources clés · Key sources", lvl.get("sources"))]
    for label, val in ref:
        if not val:
            val = "—" if label.startswith("MYP") or label.startswith("«") else "hors collection · out of scope"
        rows.append([label, str(val)])
    col_table(doc, [["Référence · Reference", "Rattachement · Alignment"]] + rows, [6.0, 11.4], header_bg=PARCH, size=8)
    h3(doc, "Statuts · Statuses")
    body(doc, "Référentiels Bénin 2004–2021 → à réviser dès la parution des programmes actualisés 2025-2026 · révisions INIFRCF 2020 pour la 6e/5e/4e → à vérifier · « Oxford » → équivalent NCERT, à vérifier (sommaires New Enjoying Mathematics non publiés) · MYP → ouvrages de la collection (S-13), aucune affirmation d'approbation IBO. · Bénin 2004–2021 frameworks → to be revised once the 2025-2026 updated programmes are published · INIFRCF 2020 6e/5e/4e → to be verified · 'Oxford' → NCERT equivalent, to be verified · MYP → author's own works; no IBO endorsement claim.")
    body(doc, "Licence · Licence — aucun texte des référentiels n'est reproduit ; seules les listes de notions et la progression servent au rattachement. Toutes les illustrations, exercices et formulations de la collection sont originaux. · No text from the frameworks is reproduced; only notion lists and sequencing inform the alignment. All illustrations, exercises and wordings in the collection are original.")
    body(doc, "Abréviations · Abbreviations : KG = Kindergarten · CP/CE1/CE2/CM1/CM2 = Cours élémentaire/moyen · BAC/CEP/BEPC = examens de fin de cycle · MYP = Middle Years Programme · anzan = calcul mental sur abacus imaginé.")
    page_break(doc)

def collection_overview(doc, lvl):
    h1(doc, "La collection en un coup d’œil · The collection at a glance")
    small(doc, "Les dix niveaux de la collection Abacus Mental Math (classe → âge indicatif). · The ten levels of the collection (class band → indicative age).")
    data = [
        ("1", "KG", "≈ 5 ans · ≈ 5", "Découverte, comptage 1–5, zéro", "Discovery, counting 1–5, zero"),
        ("2", "Grade 1 / CP", "≈ 6 ans · ≈ 6", "Directs jusqu'à 20", "Directs to 20"),
        ("3", "Grade 2 / CE1", "≈ 7–8 ans · ≈ 7–8", "Petits Amis (amis de 5)", "Small Friends (friends of 5)"),
        ("4", "Grade 3 / CE2", "≈ 8–9 ans · ≈ 8–9", "Grands Amis (amis de 10)", "Big Friends (friends of 10)"),
        ("5", "Grade 4 / CM1", "≈ 9–10 ans · ≈ 9–10", "Grands nombres, retenues", "Large numbers, carries"),
        ("6", "Grade 5 / CM2", "≈ 10–11 ans · ≈ 10–11", "× et ÷ ; anzan ; compétition", "× and ÷; anzan; competition"),
        ("7", "Grade 6 / 6e · MYP 1", "≈ 11–12 ans · ≈ 11–12", "Décimaux ; MYP 1 (Number, Algebra)", "Decimals; MYP 1 (Number, Algebra)"),
        ("8", "Grade 7 / 6e–5e · MYP 2", "≈ 12–13 ans · ≈ 12–13", "Fractions, pourcentages ; MYP 2", "Fractions, percentages; MYP 2"),
        ("9", "Grade 8 / 5e–4e · MYP 3", "≈ 13–14 ans · ≈ 13–14", "Exposants, notation scientifique ; MYP 3", "Indices, standard form; MYP 3"),
        ("10", "Grade 9 / 4e · MYP 4", "≈ 14–15 ans · ≈ 14–15", "Racines, carrés, géométrie mentale ; MYP 4", "Roots, squares, mental geometry; MYP 4"),
    ]
    rows = [["N", "Niveau · Level", "Âge · Age", "Contenu clé · Key content"]]
    for r in data:
        rows.append([r[0], r[1], r[2], f"{r[3]}\n{r[4]}"])
    col_table(doc, rows, [1.1, 4.6, 3.0, 8.7], header_bg=PARCH, size=7.5)
    body(doc, "Règle d'entrée · Entry rule : tout élève commence là où ses acquis plaident — pas là où son âge plaide. Le test de placement (manuel) tranche ; un élève de Grade 9 peut reprendre en Niveau 3 sans stigmatisation. · Pupils start where their attainment argues — not where their age argues. The placement test (student book) decides; a Grade 9 pupil may re-enter at Level 3 with no stigma.")
    page_break(doc)

def toc_page(doc, lvl):
    h1(doc, "Sommaire · Contents")
    rows = [["Unité · Unit", "Titre · Title"]]
    for ui, unit in enumerate(lvl["units"], start=1):
        ukey, tfr, ten, intro, lessons = unit
        rows.append([f"U{ui}", f"{tfr} · {ten}"])
    rows.append(["—", "Corrigés généraux · General keys (révision générale, fin de livre, épreuves blanches)"])
    rows.append(["—", "Compétition — calendrier 12 semaines · Competition — 12-week calendar"])
    col_table(doc, rows, [2.2, 15.2], header_bg=PARCH, size=8.5)
    page_break(doc)

def unit_card(doc, lvl, u, unit_entry):
    n = lvl["n"]
    dom = LEVEL_DOM[n]
    light = theme.ACCENT_LIGHT[n]
    ukey, title_fr, title_en, intro, lessons = unit_entry
    box(doc, [("title", f"FICHE UNITÉ {u} · UNIT CARD {u}"),
              ("title", title_fr.upper()),
              ("body", title_en),
              ("small", intro)], fill=light, border=INK, sz=12)
    body(doc, "Notion maths concernée · Programme link : " + ", ".join(sorted({l['notion'] for l in lessons if l['notion'] and l['notion'] != '—'})))
    body(doc, "Organisation indicative · Suggested pacing : 3 semaines à 4 séances de 40 minutes par semaine + 10 minutes de pratique quotidienne en classe. · 3 weeks of 4 sessions of 40 minutes + 10 minutes of daily class practice.")
    h3(doc, "Objectifs globaux · Global objectives")
    for l in lessons[:3]:
        body(doc, f"☐  {l['fr']} — {l['en']}")
    body(doc, "Différenciation de l'unité · Unit differentiation : groupe Fragile → révision dirigée 10 min avant chaque séance (palier E uniquement, verbalisation systématique) ; groupe Standard → parcours du manuel ; groupe Avancé → palier D + Coin anzan + tutorat réciproque. · Fragile group → 10-minute guided revision before each session (tier E only, systematic verbalisation); Standard group → the book path; Advanced group → tier D + anzan corner + reciprocal tutoring.")

def tracking_sheet(doc, lvl, u, unit_entry):
    nles = len(unit_entry[4])
    h2(doc, f"Suivi de classe — Unité {u} · Class tracking — Unit {u}")
    small(doc, "A = Acquis · S = Secure   |   R = À revoir · R = To revisit")
    header = ["Élève · Pupil"] + [f"L{i+1}" for i in range(nles)] + ["Bilan"]
    rows = [header] + [[f"{i+1}. ____________________"] + [""] * nles + [""] for i in range(28)]
    col_table(doc, rows, [7.3] + [(10.1)/nles]*nles + [2.0], header_bg=PARCH, size=7)
    page_break(doc)

def class_link_page(doc, lvl, u, unit_entry):
    n = lvl["n"]
    ukey, title_fr, title_en, intro, lessons = unit_entry
    notions = sorted({l['notion'] for l in lessons if l['notion'] and l['notion'] != '—'})
    h2(doc, f"Travail en classe — Unité {u} · In-class work — Unit {u}")
    body(doc, "Ces activités prolongent la séance et sécurisent l'alignement avec ton cahier du programme. Elles sont bilingues : fais-les dans la langue de ta classe. · These activities extend the session and secure the link with your programme workbook. Bilingual: run them in the language of your class.")
    acts = [
        ("Fiche d'estimation · Estimation card", "Avant chaque calcul mental du matin, les élèves annoncent leur estimation, puis vérifient. (5 min)", "Before each morning mental-maths slot, pupils announce their estimate, then check. (5 min)"),
        ("Décomposition au tableau · Board decomposition", "Écrire un nombre du jour de l'unité sous 3 formes (somme, différence, produit si applicable).", "Write the number of the day of the unit in 3 forms (sum, difference, product if applicable)."),
        ("Le défi des 60 secondes · The 60-second challenge", "3 calculs par élève au tableau ; la classe valide collectivement.", "3 sums per pupil at the board; the whole class validates collectively."),
        ("Cahier de calcul mental · Mental maths journal", "Chaque élève note 3 calculs réussis et 1 erreur corrigée — la trace prime sur la vitesse.", "Each pupil records 3 successful sums and 1 corrected error — trace over speed."),
        ("Liaison contrôle · Link to assessments", "Une question type examen (BAC/CEP/BEPC selon le niveau) résolue par stratégie d'abacus ou par calcul mental vérifié.", "One exam-style question (BAC/CEP/BEPC per level) solved via an abacus strategy or verified mental maths."),
    ]
    for t, fr, en in acts:
        body(doc, t)
        small(doc, fr)
        small(doc, en)
    body(doc, f"Notions du programme touchées · Programme notions involved : {' · '.join(notions)}")
    page_break(doc)

def lesson_fiche(doc, lvl, u, l, entry, answers):
    n = lvl["n"]; kg = bool(lvl.get("kg"))
    fr, en = entry["fr"], entry["en"]
    technique, notion = entry["technique"], entry["notion"]
    cls = excore.tech_class(technique)
    ped = pedal.PEDAL.get(cls, pedal.PEDAL["DEFAULT"])
    h2(doc, f"U{u}-L{l} — {fr}")
    small(doc, en)
    small(doc, f"TECHNIQUE — {technique} · Programme : {notion} · Lien : {entry['lien']}")
    body(doc, f"Objectifs · Objectives\n• L'élève manipule puis verbalise la technique « {technique} » / The pupil handles then verbalises '{technique}'\n• L'élève réussit ≥ 80 % du palier C / The pupil scores ≥ 80% on tier C")
    body(doc, f"L'esprit du geste · The spirit of the gesture\n{ped['esprit_fr']}\n{ped['esprit_en']}")
    body(doc, f"Lien maths — stratégie · Maths link — strategy  (notion : {notion})\n{ped['lien_fr']}\n{ped['lien_en']}")
    d = ped.get("demo")
    if d:
        body(doc, f"Exemple fil rouge · Worked example : {d[0]} {d[1]} {d[2]} = {d[3]} — poser sur l'abacus, lire la tige, écrire, vérifier. · set on the abacus, read the rods, write, check.")
    h3(doc, "Plan de 40 minutes · 40-minute plan")
    plan_rows = [
        ("Temps · Time", "Étape · Step", "Contenu · Content"),
        ("4′", "Accueil · Engage", "Rappel de la séance précédente (2 calculs oraux) · 2 oral warm-ups from last time"),
        ("8′", "Touche · Touch it", f"{ped['touche_fr'][:150]}…"),
        ("6′", "Vois · See it", "Lecture collective du dessin AVANT/APRÈS ; chaque élève explique une bille · whole-class reading of the BEFORE/AFTER drawing"),
        ("17′", "Calcule · Solve it", "Paliers E puis C ; Défi en atelier pour les rapides · tiers E then C; Challenge as a workshop for the fast finishers"),
        ("5′", "Bilan · Wrap-up", "« Je peux… » coché ; 1 point à revoir demain · 'I can…' ticked; 1 point to revisit tomorrow"),
    ]
    col_table(doc, plan_rows, [2.0, 3.6, 11.8], header_bg=PARCH, size=7.5)
    body(doc, f"Questions à poser · Questions to ask\n{ped['quiz_fr']}\n{ped['quiz_en']}")
    err_rows = [["Erreur fréquente · Common error", "Remédiation · Fix"]]
    for ef, ee, ff_, fe in ped["errors"]:
        err_rows.append([f"{ef}\n{ee}", f"{ff_}\n{fe}"])
    col_table(doc, err_rows, [8.7, 8.7], header_bg="FDEBD0", size=7.5)
    body(doc, f"Vigilance · Watch out\n{ped['watch_fr']}\n{ped['watch_en']}")
    body(doc, f"Jeu de la séance · Game of the session\n{ped['game_fr']}\n{ped['game_en']}")
    body(doc, "Différenciation · Differentiation\nFragile — uniquement palier E + verbalisation geste par geste ; série de 5 calculs identiques à voix haute.\nStandard — paliers E + C ; C obligatoirement ≥ 80 %.\nAvancé — palier D + Coin anzan (10 min) + chrono personnel.\nFragile: tier E only, gesture-by-gesture verbalisation; Standard: E + C at 80%; Advanced: tier D + anzan corner + own timer.")
    prefix = f"N{n:02d}-U{u:02d}-L{l:02d}-"
    sub = answers_for(answers, prefix)
    h3(doc, f"Corrigé complet · Complete key  ({len(sub)} items)")
    answer_table(doc, sub, cols=3, size=7.0)
    page_break(doc)

def anzan_corrigés(doc, az):
    h2(doc, "Coin Anzan — séquences et corrigés · Anzan sequences and keys")
    small(doc, "Le maître lit ; l'élève visualise. Chaque total est recalculé par script. · The teacher reads; the pupil pictures the rods. Every total was computed by script.")
    for uid, terms, total in az:
        mono(doc, f"{uid}   " + "  ".join(terms) + f"  →  {total}")

def competition_section(doc, lvl):
    n = lvl["n"]
    h1(doc, "Compétition — calendrier 12 semaines · Competition — 12-week calendar")
    body(doc, "Format officiel : Abacus 10 min (posé) · Anzan 10 min (oral) · Flash 5 min (séries rapides) · 1 point par réponse ; égalité départagée au temps le plus court ; 1 catégorie par niveau. · Official format: Abacus 10 min · Anzan 10 min · Flash 5 min · 1 point per answer; ties on fastest time; one category per level.")
    weeks = [
        ("1", "Diagnostic + rappel des règles · Diagnostic + rules recap", "Séance test blanc #0 (Abacus 10 min) en conditions réelles"),
        ("2", "Directs + Petits Amis en vitesse · Directs + Small Friends at speed", "Flash 5 min quotidien ; correction collective"),
        ("3", "Grands Amis / retenues · Big Friends / carries", "Abacus 10 min + fiche technique des retenues"),
        ("4", "Amis mixtes · Mixed Friends", "Anzan yeux ouverts, 10 min/j"),
        ("5", "Anzan yeux fermés · Anzan eyes closed", "Anzan 10 min + Flash 5 min ; début suivi individuel"),
        ("6", "Multiplication / division en vitesse · Multiplication / division at speed", "Abacus 10 min"),
        ("7", "Décimaux · Decimals", "Anzan 10 min avec décimales (1 chiffre) ; mock #1 + corrigé"),
        ("8", "Séries de 20 nombres · Twenty-number series", "Flash 5 min intensif ; gestion du temps (stratégies)"),
        ("9", "Mock #2 conditions examen · Mock #2, exam conditions", "Correction détaillée + remédiation ciblée"),
        ("10", "Points faibles par élève · Each pupil's weak spots", "Ateliers différenciés par technique"),
        ("11", "Répétition générale · Dress rehearsal", "Mock #3 express + mental rehearsal"),
        ("12", "Semaine officielle · Official week", "Repos, confiance, hydratation, départ calme le jour J · rest, confidence, calm departure on the day"),
    ]
    col_table(doc, [["Semaine · Week", "Objectif · Focus", "Séance · Session"]] + weeks, [1.9, 8.2, 7.3], header_bg=PARCH, size=7.5)
    h3(doc, "Fiche organisateur · Organiser card  (à fournir à l'équipe le jour J)")
    org = [
        "Salle : 24 tables séparées, silence absolu, ventilation, pas de téléphone · Venue: 24 desks apart, absolute silence, ventilation, no phones",
        "Matériel : 2 sujets scellés (Abacus + Anzan), 5 Flash par participant, crayons, brouillon, chronomètre visible · Materials: 2 sealed papers (Abacus + Anzan), 5 Flash per participant, pencils, scrap paper, visible timer",
        "Jury : 1 président + 2 surveillants formés ; barème identique pour tous · Jury: 1 president + 2 trained invigilators; identical marking scheme",
        "Départage : temps le plus court sur la partie écrite à égalité de points · Tie-break: shortest time on the written part when level on points",
        "Après : remise des certificats (modèle officiel du centre), photo de groupe, aucun corrigé affiché avant la cérémonie · After: certificates (centre's official model), group photo, no key shown before the ceremony",
    ]
    for o in org:
        body(doc, f"☐  {o}")
    body(doc, "Certificats · Certificates — le centre fournit les diplômes ; la collection fournit uniquement le modèle de l'épreuve blanche. · The centre supplies the certificates; the collection only supplies the mock-exam model.")
    page_break(doc)

def catchup_page(doc, lvl, u, unit_entry):
    ukey, title_fr, title_en, intro, lessons = unit_entry
    h2(doc, f"Séance de rattrapage — Unité {u} · Catch-up session — Unit {u}")
    body(doc, "Pour les élèves à moins de 80 % sur le palier C de l'unité. Trois micro-séquences de 8 minutes, dans l'ordre. · For pupils below 80% on the unit's tier C. Three 8-minute micro-sequences, in order.")
    body(doc, "Séquence 1 — Le geste manquant · The missing gesture : réviser la technique de la leçon la plus faible du groupe (verbalisation geste par geste, 5 répétitions). · Review the weakest lesson's technique (gesture-by-gesture verbalisation, 5 repetitions).")
    body(doc, "Séquence 2 — Dix calculs identiques · Ten identical sums : 10 calculs du même type que l'erreur dominante ; objectif = justesse, pas vitesse. · 10 sums of the dominant-error type; goal is accuracy, not speed.")
    body(doc, "Séquence 3 — Trois questions formulées par l'élève · Three pupil-made questions : l'élève écrit 3 calculs + ses réponses ; correction collective. · The pupil writes 3 sums + their answers; whole-class correction.")
    body(doc, "Sortie du rattrapage · Exit criteria : ≥ 9/10 sur une fiche de validation identique à celle du manuel. Sinon : série de renfort (Passerelle) + entretien individuel. · ≥ 9/10 on a validation sheet identical to the book's. Otherwise: remedial series (Bridge Module) + one-to-one check-in.")

def closing_notes(doc, lvl):
    n = lvl["n"]
    h1(doc, "Notes de clôture · Closing notes")
    body(doc, f"FR — Ce guide accompagne le manuel bilingue de Niveau {n}. Aucune page de ce document ne peut être photocopiée vers un autre établissement sans accord écrit du centre ; aucune mention d'approbation ou de certification ne peut y être ajoutée.")
    body(doc, f"EN — This guide accompanies the bilingual Level {n} student book. No page of this document may be photocopied for another institution without the centre's written agreement; no approval or certification claim may be added.")
    body(doc, "Corpus — référentiels Bénin 2004–2021 (« à vérifier » pour les aspects 6e/5e/4e INIFRCF 2020 ; « à réviser » dès la réforme 2025-2026 publiée) · équivalents NCERT (Q1) · MYP (ouvrages de l'auteur, S-13).")
    body(doc, "Le glossaire intégral · The full glossary est en fin de manuel élève ; les fiches de découpe également. · The full glossary is at the end of the student book, along with the cut-out cards.")


def back_cover(doc):
    logo = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "assets", "logo-full.png")
    page_break(doc)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before = Pt(70)
    p.add_run().add_picture(logo, width=Cm(4.6))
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

def build_level(n):
    lvl = next(l for l in LEVELS if l["n"] == n)
    answers = load_json(f"answers-niveau-{n:02d}.json")
    anzan = load_json(f"anzan-niveau-{n:02d}.json")
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../output/teacher-guides-docx")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, f"Abacus-Mental-Math-N{n:02d}-Teacher-Guide.docx")
    doc = new_doc()
    set_header_footer(doc, f"Guide enseignant — Niveau {n} · {lvl['classe_en']} / {lvl['classe_bj']}", f"Guide enseignant — Édition 2026 · N{n}")
    cover_guide(doc, lvl)
    legal_note(doc, lvl)
    how_to_use(doc, lvl)
    method_pages(doc, lvl)
    class_governance(doc, lvl)
    year_calendar(doc, lvl)
    maths_bridge(doc, lvl)
    parents_letter(doc, lvl)
    parents_evening(doc, lvl)
    references_page(doc, lvl)
    placement_section(doc, lvl)
    collection_overview(doc, lvl)
    toc_page(doc, lvl)
    for ui, unit in enumerate(lvl["units"], start=1):
        ukey, tfr, ten, intro, lessons = unit
        unit_card(doc, lvl, ui, unit)
        tracking_sheet(doc, lvl, ui, unit)
        class_link_page(doc, lvl, ui, unit)
        for li, entry in enumerate(lessons, start=1):
            lesson_fiche(doc, lvl, ui, li, entry, answers)
        prefix_block(doc, f"Test d'unité U{ui} — corrigé · Unit test U{ui} — key", answers, f"N{n:02d}-U{ui:02d}-T", cols=4)
        prefix_block(doc, f"Révision U{ui} — corrigé · Revision U{ui} — key", answers, f"N{n:02d}-U{ui:02d}-R", cols=4)
        prefix_block(doc, f"Révision ciblée U{ui} — corrigé · Targeted revision U{ui} — key", answers, f"N{n:02d}-U{ui:02d}-TR", cols=4)
        if anzan:
            az = [s for s in anzan if s[0].startswith(f"N{n:02d}-U{ui:02d}-AN")]
            if az:
                anzan_corrigés(doc, az)
        prefix_block(doc, f"Coin Compétition U{ui} — corrigé · Competition corner U{ui} — key", answers, f"N{n:02d}-U{ui:02d}-CC", cols=4)
        catchup_page(doc, lvl, ui, unit)
        page_break(doc)
    prefix_block(doc, "Révision générale — corrigé · General revision — key", answers, f"N{n:02d}-G", cols=4)
    prefix_block(doc, "Test de fin de livre — corrigé · End-of-book test — key", answers, f"N{n:02d}-Z", cols=4)
    prefix_block(doc, "Épreuve blanche 1 — corrigé · Mock exam 1 — key", answers, f"N{n:02d}-EB1", cols=4)
    prefix_block(doc, "Épreuve blanche 2 — corrigé · Mock exam 2 — key", answers, f"N{n:02d}-EB2", cols=4)
    page_break(doc)
    competition_section(doc, lvl)
    closing_notes(doc, lvl)
    back_cover(doc)
    doc.save(out)
    key_items = len(answers)
    manifest = {"niveau": n, "fichier": os.path.basename(out), "format": "docx",
                "corrigés_ids": key_items, "anzan_sequences": len(anzan) if anzan else 0}
    with open(os.path.join(out_dir, f"manifest-{n:02d}.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    return out, key_items

if __name__ == "__main__":
    levels = [int(a) for a in sys.argv[1:]] or list(range(1, 11))
    for n in levels:
        out, key_items = build_level(n)
        print(f"niveau {n}: {os.path.basename(out)} — {key_items} corrigés", flush=True)
