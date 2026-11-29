# -*- coding: utf-8 -*-
"""Builds the 10 teacher guides (PDF). Run: python build_guide.py [level ...]"""
import sys, os, json, re, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../assets"))
import theme
from theme import INK, TEAL, SUN, TERRA, CREAM, PARCH, FOREST, STONE, LEVEL_DOM
from reportlab.lib.pagesizes import A4
PAGE_W, PAGE_H = A4
from reportlab.platypus import *
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor, white
import docgen
from docgen import *
import excore
import pedal
from plan_data_bridge import LEVELS
from build_student import cover_painter, back_cover_painter, TOCDoc, TOCMarker

def guide_footer_title(n, lvl):
    return f"Guide enseignant — Niveau {n} ({lvl['classe_en']} / {lvl['classe_bj']}) · Teacher guide"

def load_json(name):
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../build/.tmp", name)
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    return {}

def answers_for(answers, prefix):
    return {k: v for k, v in answers.items() if k.startswith(prefix)}

def answer_table(items, cols=3, width=PAGE_W-2*80):
    """items: list of (id, answer). Renders a compact multi-col table."""
    ids = sorted(items.keys())
    per_col = math.ceil(len(ids) / cols)
    columns = [ids[i::cols] for i in range(cols)]
    # simpler: chunk into consecutive blocks per column
    columns = [ids[i*per_col:(i+1)*per_col] for i in range(cols)]
    maxlen = max((len(c) for c in columns), default=0)
    rows = []
    for i in range(maxlen):
        row = []
        for c in columns:
            if i < len(c):
                k = c[i]
                row.append(Paragraph(f"<font face='Mono' size=6.6>{k}</font>  <b>{items[k]}</b>", ST["body-sm"]))
            else:
                row.append(Paragraph("", ST["body-sm"]))
        rows.append(row)
    if not rows:
        return Spacer(1, 1)
    t = Table(rows, colWidths=[width/cols]*cols)
    t.setStyle(TableStyle([("TOPPADDING",(0,0),(-1,-1),1.6),("BOTTOMPADDING",(0,0),(-1,-1),1.6),("LEFTPADDING",(0,0),(-1,-1),2)]))
    return t

def plan_40(fr_steps, en_steps=None):
    """5-row lesson plan table."""
    rows = [[P("<b>Temps · Time</b>", "cell-b"), P("<b>Étape · Step</b>", "cell-b"), P("<b>Contenu · Content</b>", "cell-b")]]
    t = Table(rows + [[P(a, "cell-b"), P(b, "cell"), P(c, "cell")] for a, b, c in fr_steps],
              colWidths=[52, 92, PAGE_W-2*M-144], repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),HexColor("#EDE6D6")),
                           ("GRID",(0,0),(-1,-1),0.3,HexColor("#E2D9C6")),
                           ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
                           ("TOPPADDING",(0,0),(-1,-1),2.5),("BOTTOMPADDING",(0,0),(-1,-1),2.5)]))
    return t

# ============================================================ front matter pages
def legal_note(lvl):
    n = lvl["n"]
    fs = [P('<font size=15 color="#22303A"><b>Mentions · Publishing note</b></font>'),
          HRule(PAGE_W-2*M, INK, 0.7, 4),
          P(f"<b>Abacus Mental Math — Niveau {n} · Guide de l'enseignant · Teacher guide</b><br/>Édition 2026 — Abacus Mental Math Center of Benin · Auteur : Moukoddim SADIKOU (Mathematics and abacus Teacher)"),
          P("<b>FR</b> — Document d'accompagnement du manuel. Ouvrage indépendant : aucune affiliation, approbation ou certification par l'IBO ni par un éditeur tiers. Les références au MYP servent exclusivement à l'alignement curriculaire ; « Oxford » = équivalent NCERT marqué « équivalent » ; référentiels Bénin 2004–2021 avec les aspects 6e/5e/4e « à vérifier » ; réforme 2025-2026 : « à réviser » dès publication. Les corrigés sont complets ; le manuel élève n'imprime qu'un corrigé sur trois."),
          P("<b>EN</b> — Companion document to the student book. Independent publication: no affiliation with, endorsement by, or certification by the IBO or any third-party publisher. MYP references are for curriculum alignment only; 'Oxford' = NCERT equivalents marked 'equivalent'; Bénin 2004–2021 frameworks with 6e/5e/4e aspects 'to be verified'; 2025-2026 reform: 'to be revised' once published. Answer keys are complete; the student book prints only one in three."),
          P("<b>FR</b> — Utilisation des corrigés : ne distribuez pas ce guide aux élèves. Le corrigé complet par ID permet la correction rapide et la remédiation ciblée."),
          P("<b>EN</b> — Using the keys: do not distribute this guide to pupils. The complete key by exercise ID enables swift marking and targeted remediation."),
          Spacer(1, 6),
          P("<b>ISBN</b> : à attribuer · to be assigned")]
    return fs

def how_to_use(lvl):
    fs = [P('<font size=17 color="#22303A"><b>Comment utiliser ce guide · How to use this guide</b></font>'),
          P("Chaque fiche de leçon reprend l'ordre <b>Touche → Vois → Calcule</b> du manuel. Le corrigé intégral de la leçon (tous les IDs) est en bas de la fiche. Les consignes sont bilingues : lisez la langue de votre classe, le contenu est identique.", "body-sm"),
          P("Each lesson card mirrors the student book order <b>Touch it → See it → Solve it</b>. The complete key for the lesson (all IDs) is at the bottom of the card. Instructions are bilingual: read in the language of your class; the content is identical.", "body-sm"),
          Spacer(1, 4)]
    rows = [
        ("Fiche de cours / Lesson card", "Objectifs, plan de 40 minutes, questions, erreurs fréquentes + remédiation, différenciation, corrigé complet.", "Objectives, 40-minute plan, questions, common errors + fixes, differentiation, complete key."),
        ("Fiche unité / Unit card", "Objectifs globaux, notion maths du programme, 3 semaines indicatives, fiche de suivi de classe.", "Global objectives, the programme Maths link, suggested 3 weeks, class tracking sheet."),
        ("Suivi de classe / Class tracking", "Un tableau par unité : acquisition des leçons par élève (Acquis / À revoir).", "One grid per unit: lesson acquisition per pupil (Secure / To revisit)."),
        ("Épreuves blanches / Mock exams", "2 par livre, corrigés complets ici (IDs N-EB…).", "Two per book, complete keys here (IDs N-EB…)."),
    ]
    for t, fr, en in rows:
        box = [P(f'<font face="Sans-Bold" size=10.5 color="#155E75">{t}</font>'), P(f"{fr}<br/><font size=8 color='#8A8A7A'><i>{en}</i></font>", "body-sm")]
        fs.append(colored_box(box, HexColor("#EDE6D6"), HexColor("#22303A"), PAGE_W-2*M))
        fs.append(Spacer(1, 4))
    fs.append(P("<b>Les trois paliers · The three tiers</b> : Échauffement (40 %, id E), Entraînement (40 %, id C), Défi (20 %, id D). La cible : fluidité, pas élitisme — tout le monde passe au niveau suivant avec ≥ 80 % de réussite globale sur E+C.", "body-sm"))
    fs.append(P("<b>The three tiers</b>: Warm-up (40%, ID E), Core (40%, ID C), Challenge (20%, ID D). The goal is fluency, not elitism — everyone moves up with ≥ 80% global success on E+C.", "body-sm"))
    fs.append(P("<b>Le test de placement · The placement test</b> : page suivante. Corrigé et tableau palier → point de reprise inclus. Règle d'or : reprise au premier palier NON acquis — même en Grade 9. · Golden rule: re-entry at the first tier NOT acquired — even in Grade 9.", "body-sm"))
    return fs

def method_pages(lvl):
    fs = [P('<font size=17 color="#22303A"><b>La méthode de la collection · The collection’s method</b></font>'),
          P("<b>1. Touche d'abord.</b> La mémoire des mains précède celle des yeux : la bille ciel (5) et la bille terre (1) ont des gestes distincts — pouce pour monter, index pour descendre. Un élève qui sait poser, sait déjà presque lire.", "body-sm"),
          P("<b>1. Touch first.</b> Hand memory comes before eye memory: the heaven bead (5) and the earth bead (1) have distinct gestures — thumb up, index down. A pupil who can set can almost already read.", "body-sm"),
          P("<b>2. Vois ensuite.</b> L'enfant qui explique son dessin apprend deux fois : il nomme la tige, la valeur, la bille. Exigez la verbalisation : « sur la tige des unités… », « je descends la bille ciel… ». · The child who explains the drawing learns twice: rod, value, bead. Require verbalisation: 'on the units rod…', 'I push the heaven bead down…'.", "body-sm"),
          P("<b>3. Calcule enfin.</b> Toujours dans l'ordre Échauffement → Entraînement → Défi. Pas de saut de palier sans 80 % sur le précédent. La vitesse vient de la répétition juste — jamais de la précipitation. · Always in the order Warm-up → Core → Challenge. No skipping a tier without 80% on the previous one. Speed comes from accurate repetition — never from rushing.", "body-sm"),
          P("<b>Les amis de 5 (Petits Amis) puis de 10 (Grands Amis) puis les deux ensemble (Amis mixtes)</b> — dans cet ordre, jamais inversé. L'ordre n'est pas négociable : chaque technique s'appuie sur la précédente. · <b>Friends of 5 (Small Friends), then of 10 (Big Friends), then both together (Mixed Friends)</b> — in this order, never reversed. Not negotiable: each technique rests on the previous one.", "body-sm"),
          P("<b>Anzan</b> (N6+) : calcul sur un abacus imaginé — d'abord yeux ouverts puis fermés. Séances de 10 minutes, jamais au détriment du geste réel. · <b>Anzan</b> (N6+): calculating on an imagined abacus — eyes open first, then closed. 10-minute sessions, never at the cost of real gesture work.", "body-sm"),
          P("<b>Compétition</b> (N6+) : format national — Abacus 10 min, Anzan 10 min, Flash 5 min, 1 point par réponse, égalité départagée au temps. Deux épreuves blanches par livre ; le calendrier 8–12 semaines est en fin de guide. · <b>Competition</b> (N6+): national format — Abacus 10 min, Anzan 10 min, Flash 5 min, 1 point per answer, ties on time. Two mock exams per book; the 8–12 week calendar is at the end of this guide.", "body-sm"),
          P("<b>L'erreur est un matériau.</b> La remédiation commence toujours par nommer l'erreur avec bienveillance (« tu as poussé la bille ciel alors qu'elle était déjà là »), puis le geste correct, puis une série courte. · <b>Error is material.</b> Remediation always starts by naming the error kindly ('you pushed the heaven bead when it was already there'), then the correct gesture, then a short series.", "body-sm"),
          P("<b>Rythme.</b> 10 minutes par jour valent mieux que 1 heure le samedi. Affichez le calendrier de pratique ; petits groupes de 4, tuteur = un élève plus avancé. · <b>Rhythm.</b> 10 minutes a day beats one hour on Saturday. Display the practice calendar; groups of four, with a more advanced pupil as tutor.", "body-sm"),
          Spacer(1, 6),
          palier_bar("Repères de succès · Success markers — fin de Niveau 2 : directs fluides jusqu'à 20 · end of Level 2: fluent directs to 20 — fin de Niveau 4 : Grands Amis fiables · end of Level 4: Reliable Big Friends — fin de Niveau 6 : multiplication + début anzan · end of Level 6: multiplication + introduction to anzan — fin de Niveau 8 : flash anzan + carrés ≤ 25 · end of Level 8: flash anzan + squares ≤ 25.", "#FFF3BE", PAGE_W-2*M)]
    return fs

PLACEMENT_CORRIGE = {
    "Palier 1 — Familier de l'abacus · Familiar with the abacus": ["1+1 = 2","2+3 = 5","4+1 = 5","9−1 = 8","3+2 = 5","2+2 = 4"],
    "Palier 2 — Petits Amis · Small Friends": ["4+3 = 7","2+4 = 6","9−3 = 6","5+3 = 8","3+3 = 6","4+2 = 6"],
    "Palier 3 — Grands Amis · Big Friends": ["8+6 = 14","13−6 = 7","9+7 = 16","15−8 = 7","7+9 = 16","12−5 = 7"],
    "Palier 4 — Grands Nombres · Large numbers": ["34+25 = 59","58+17 = 75","76−29 = 47","120+35 = 155","214−48 = 166","305+128 = 433"],
    "Palier 5 — Décimaux · Decimals": ["1.5+2.25 = 3.75","3.4−1.2 = 2.2","0.7+0.8 = 1.5","2.05+1.5 = 3.55","4.6−2.75 = 1.85","1.25+3.5 = 4.75"],
}

def placement_section(lvl):
    n = lvl["n"]
    fs = [P('<font size=17 color="#22303A"><b>Test de placement — corrigé et reprise · Placement test — key and re-entry</b></font>'),
          P("FR — Le test (≤ 30 min) est dans le manuel. Corrigez ici ; un palier est acquis à ≥ 5/6. Reprenez au premier palier non acquis (même en Grade 9).", "body-sm"),
          P("EN — The test (≤ 30 min) is in the student book. Mark here; a tier is acquired at ≥ 5/6. Re-enter at the first tier not acquired (even in Grade 9).", "body-sm")]
    if lvl.get("kg"):
        fs.append(P("<b>KG — grille d'observation · KG — observation grid</b>"))
        for item in ["Compter 1 à 5 (objets) / Count 1–5 (objects)", "Reconnaître 0–9 / Recognise 0–9", "Montrer 4 gommettes / Show 4 stickers", "Tenir l'abacus correctement / Hold the abacus correctly", "Nommer la bille ciel / Name the heaven bead"]:
            fs.append(P(f"☐　{item}", "body-sm"))
        fs.append(P("Premier item non acquis → commencer à la fiche correspondante du manuel. · First unchecked item → start at the matching card in the book.", "body-sm"))
        return fs
    for tier, sols in PLACEMENT_CORRIGE.items():
        fs.append(palier_bar(tier, "#EDE6D6", PAGE_W-2*M))
        for i in range(0, 6, 3):
            row = sols[i:i+3]
            tab = Table([[P(f"<b>{s}</b>", "cell") for s in row]], colWidths=[(PAGE_W-2*M)/3]*3)
            tab.setStyle(TableStyle([("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4)]))
            fs.append(tab)
    fs.append(Spacer(1, 6))
    fs.append(P("<b>Palier non acquis → reprise · Tier not acquired → re-entry</b>"))
    reprise = [
        ("Palier 1", "N1 (KG) dès L1 ; N2 dès le début ; N3+ : Passerelle, Palier 1", "N1 (KG) from L1; N2 from the start; N3+: Bridge Module, Tier 1"),
        ("Palier 2", "N3 — Unité 2 (Petits Amis) ; en deçà : réviser N2", "N3 — Unit 2 (Small Friends); below that: revise N2"),
        ("Palier 3", "N4 — Unité 3 (Grands Amis) ; en deçà : N3", "N4 — Unit 3 (Big Friends); below that: N3"),
        ("Palier 4", "N6 — Unités 2–4 (multiplication, division) ; en deçà : N5", "N6 — Units 2–4 (multiplication, division); below that: N5"),
        ("Palier 5", "N7 — Unités 3–5 (décimaux) ; en deçà : N6", "N7 — Units 3–5 (decimals); below that: N6"),
    ]
    for tier, fr, en in reprise:
        fs.append(P(f"<b>{tier}</b> — {fr}<br/><font size=8 color='#8A8A7A'><i>{en}</i></font>", "body-sm"))
    return fs

# ============================================================ unit pages
def unit_card(lvl, u, unit_entry, dom):
    n = lvl["n"]
    ukey, title_fr, title_en, intro, lessons = unit_entry
    fs = []
    fs.append(TOCMarker(f"Unité {u} — {title_fr}"))
    inner = [P(f'<font face="Sans-Bold" size=10 color="#22303A">FICHE UNITÉ {u} · UNIT CARD {u}</font>'),
             P(f'<font face="Sans-Bold" size=18 color="#22303A">{title_fr}</font>'),
             P(f'<font face="Serif-Italic" size=11 color="#3A3A30">{title_en}</font>'),
             P(f'<font size=8.5 color="#3A3A30">{intro}</font>')]
    fs.append(colored_box(inner, HexColor(theme.ACCENT_LIGHT[n]), HexColor("#22303A"), PAGE_W-2*M, radius=12))
    fs.append(Spacer(1, 6))
    fs.append(P("<b>Notion maths concernée · Programme link</b> : " + ", ".join(sorted({l['notion'] for l in lessons if l['notion'] and l['notion'] != '—'}))))
    fs.append(P("<b>Organisation indicative · Suggested pacing</b> : 3 semaines à 4 séances de 40 minutes par semaine + 10 minutes de pratique quotidienne en classe. · 3 weeks of 4 sessions of 40 minutes + 10 minutes of daily class practice."))
    fs.append(P("<b>Objectifs globaux · Global objectives</b>"))
    for l in lessons[:3]:
        fs.append(P(f"☐ <b>{l['fr']}</b> — <i>{l['en']}</i>", "body-sm"))
    fs.append(Spacer(1, 4))
    fs.append(P("<b>Différenciation de l'unité · Unit differentiation</b> : groupe Fragile → révision dirigée 10 min avant chaque séance (palier E uniquement, verbalisation systématique) ; groupe Standard → parcours du manuel ; groupe Avancé → palier D + Coin anzan + tutorat réciproque. · Fragile group → 10-minute guided revision before each session (tier E only, systematic verbalisation); Standard group → the book path; Advanced group → tier D + anzan corner + reciprocal tutoring.", "body-sm"))
    fs.append(Spacer(1, 2))
    return fs

def tracking_sheet(lvl, u, unit_entry):
    n = lvl["n"]
    ukey, title_fr, title_en, intro, lessons = unit_entry
    nles = len(lessons)
    fs = [P(f'<font size=13 color="#155E75"><b>Suivi de classe — Unité {u} · Class tracking — Unit {u}</b></font>')]
    fs.append(P("A = Acquis · S = Secure &nbsp;&nbsp;|&nbsp;&nbsp; R = À revoir · R = To revisit", "body-sm"))
    header = [P("<b>Élève · Pupil</b>", "cell-b")] + [P(f"<b>L{i+1}</b>", "cell-b") for i in range(nles)] + [P("<b>Bilan</b>", "cell-b")]
    rows = [header] + [[P(f"{i+1}. ____________________", "cell")] + [P("", "cell") for _ in range(nles)] + [P("", "cell")] for i in range(28)]
    colw = [(PAGE_W-2*M)*0.42] + [(PAGE_W-2*M)*0.45/nles]*nles + [(PAGE_W-2*M)*0.13]
    t = Table(rows, colWidths=colw, repeatRows=1)
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,HexColor("#C9C0AC")),
                           ("BACKGROUND",(0,0),(-1,0),HexColor("#EDE6D6")),
                           ("TOPPADDING",(0,0),(-1,-1),3.5),("BOTTOMPADDING",(0,0),(-1,-1),6)]))
    fs.append(t)
    return fs

def class_link_page(lvl, u, unit_entry):
    n = lvl["n"]
    ukey, title_fr, title_en, intro, lessons = unit_entry
    notions = sorted({l['notion'] for l in lessons if l['notion'] and l['notion'] != '—'})
    fs = [P(f'<font size=13 color="#155E75"><b>Travail en classe — Unité {u} · In-class work — Unit {u}</b></font>')]
    fs.append(P("Ces activités prolongent la séance et sécurisent l'alignement avec ton cahier du programme. Elles sont bilingues : fais-les dans la langue de ta classe. · These activities extend the session and secure the link with your programme workbook. Bilingual: run them in the language of your class."))
    acts = [
        ("Fiche d'estimation · Estimation card", "Avant chaque calcul mental du matin, les élèves annoncent leur estimation, puis vérifient. (5 min)", "Before each morning mental-maths slot, pupils announce their estimate, then check. (5 min)"),
        ("Décomposition au tableau · Board decomposition", "Écrire un nombre du jour de l'unité sous 3 formes (somme, différence, produit si applicable).", "Write the number of the day of the unit in 3 forms (sum, difference, product if applicable)."),
        ("Le défi des 60 secondes · The 60-second challenge", "3 calculs par élève au tableau ; la classe valide collectivement.", "3 sums per pupil at the board; the whole class validates collectively."),
        ("Cahier de calcul mental · Mental maths journal", "Chaque élève note 3 calculs réussis et 1 erreur corrigée — la trace prime sur la vitesse.", "Each pupil records 3 successful sums and 1 corrected error — trace over speed."),
        ("Liaison contrôle · Link to assessments", "Une question type examen (BAC/CEP/BEPC selon le niveau) résolue par stratégie d'abacus ou par calcul mental vérifié.", "One exam-style question (BAC/CEP/BEPC per level) solved via an abacus strategy or verified mental maths."),
    ]
    for t, fr, en in acts:
        fs.append(Spacer(1, 2))
        fs.append(P(f"<b>{t}</b><br/><font size=8.7>{fr}</font><br/><font size=8 color='#8A8A7A'><i>{en}</i></font>", "body-sm"))
    fs.append(P(f"<b>Notions du programme touchées · Programme notions involved</b> : {' · '.join(notions)}", "body-sm"))
    return fs

# ============================================================ lesson fiche
def lesson_fiche(lvl, u, l, entry, answers, dom):
    n = lvl["n"]; kg = bool(lvl.get("kg"))
    fr, en = entry["fr"], entry["en"]
    technique, notion = entry["technique"], entry["notion"]
    cls = excore.tech_class(technique)
    ped = pedal.PEDAL.get(cls, pedal.PEDAL["DEFAULT"])
    fs = [CondPageBreak(240)]
    head = Table([[Tag(f"U{u}-L{l}", dom, textcol=INK if n <= 5 else white),
                   [P(f'<font face="Sans-Bold" size=13.5 color="#22303A">{fr}</font>'),
                    P(en, "en")]]], colWidths=[52, None])
    head.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"MIDDLE"),("LEFTPADDING",(0,0),(-1,-1),0)]))
    fs.append(head)
    fs.append(P(f'<font face="Sans-Bold" size=8 color="#155E75">TECHNIQUE — {technique} · Programme : {notion} · Lien : {entry["lien"]}</font>', "body-sm"))
    # objectifs
    fs.append(P(f"<b>Objectifs · Objectives</b><br/>☐ L'élève manipule puis verbalise la technique « {technique} » / The pupil handles then verbalises '{technique}'<br/>☐ L'élève réussit ≥ 80 % du palier C / The pupil scores ≥ 80% on tier C", "body-sm"))
    # esprit + lien maths (D-06 strategy) + worked example
    fs.append(P(f"<b>L'esprit du geste · The spirit of the gesture</b><br/>{ped['esprit_fr']}<br/><font size=8 color='#8A8A7A'><i>{ped['esprit_en']}</i></font>", "body-sm"))
    fs.append(P(f"<b>Lien maths — stratégie · Maths link — strategy</b> <font size=7.5 color='#155E75'>(notion : {notion})</font><br/>{ped['lien_fr']}<br/><font size=8 color='#8A8A7A'><i>{ped['lien_en']}</i></font>", "body-sm"))
    d = ped.get("demo")
    if d:
        fs.append(P(f"<b>Exemple fil rouge · Worked example</b> : {d[0]} {d[1]} {d[2]} = <b>{d[3]}</b> — poser sur l'abacus, lire la tige, écrire, vérifier. · set on the abacus, read the rods, write, check.", "body-sm"))
    # plan 40 min
    fs.append(P("<b>Plan de 40 minutes · 40-minute plan</b>", "body-sm"))
    fs.append(plan_40(
        [("4′", "Accueil · Engage", "Rappel de la séance précédente (2 calculs oraux) · 2 oral warm-ups from last time"),
         ("8′", "Touche · Touch it", f"{ped['touche_fr'][:150]}…"),
         ("6′", "Vois · See it", "Lecture collective du dessin AVANT/APRÈS ; chaque élève explique une bille · whole-class reading of the BEFORE/AFTER drawing"),
         ("17′", "Calcule · Solve it", "Paliers E puis C ; Défi en atelier pour les rapides · tiers E then C; Challenge as a workshop for the fast finishers"),
         ("5′", "Bilan · Wrap-up", "« Je peux… » coché ; 1 point à revoir demain · 'I can…' ticked; 1 point to revisit tomorrow")], None))
    # questions
    fs.append(P(f"<b>Questions à poser · Questions to ask</b><br/>{ped['quiz_fr']}<br/><font size=8 color='#8A8A7A'><i>{ped['quiz_en']}</i></font>", "body-sm"))
    # erreurs
    err_rows = [[P("<b>Erreur fréquente · Common error</b>", "cell-b"), P("<b>Remédiation · Fix</b>", "cell-b")]]
    for ef, ee, ff_, fe in ped["errors"]:
        err_rows.append([P(f"{ef}<br/><font size=7 color='#8A8A7A'><i>{ee}</i></font>", "cell"),
                         P(f"{ff_}<br/><font size=7 color='#8A8A7A'><i>{fe}</i></font>", "cell")])
    t = Table(err_rows, colWidths=[(PAGE_W-2*M)/2]*2, repeatRows=1)
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.3,HexColor("#E2D9C6")),
                           ("BACKGROUND",(0,0),(-1,0),HexColor("#FDEBD0")),
                           ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
                           ("TOPPADDING",(0,0),(-1,-1),2.5),("BOTTOMPADDING",(0,0),(-1,-1),2.5)]))
    fs.append(t)
    # vigilance + jeu
    fs.append(P(f"<b>Vigilance · Watch out</b><br/>{ped['watch_fr']}<br/><font size=8 color='#8A8A7A'><i>{ped['watch_en']}</i></font>", "body-sm"))
    fs.append(P(f"<b>Jeu de la séance · Game of the session</b><br/>{ped['game_fr']}<br/><font size=8 color='#8A8A7A'><i>{ped['game_en']}</i></font>", "body-sm"))
    # différenciation
    fs.append(P(f"<b>Différenciation · Differentiation</b><br/>Fragile — uniquement palier E + verbalisation geste par geste ; série de 5 calculs identiques à voix haute.<br/>Standard — paliers E + C ; C obligatoirement ≥ 80 %.<br/>Avancé — palier D + Coin anzan (10 min) + chrono personnel.<br/><font size=8 color='#8A8A7A'><i>Fragile: tier E only, gesture-by-gesture verbalisation; Standard: E + C at 80%; Advanced: tier D + anzan corner + own timer.</i></font>", "body-sm"))
    # corrigé
    prefix = f"N{n:02d}-U{u:02d}-L{l:02d}-"
    sub = answers_for(answers, prefix)
    fs.append(P(f"<b>Corrigé complet · Complete key</b> ({len(sub)} items)", "body-sm"))
    fs.append(answer_table(sub, cols=3, width=PAGE_W-2*M))
    fs.append(Spacer(1, 6))
    return fs

# ============================================================ corrigés & closing
def prefix_block(title, answers, prefix, cols=3):
    sub = answers_for(answers, prefix)
    if not sub:
        return []
    fs = [P(f'<font size=13 color="#155E75"><b>{title}</b> <font size=8 color="#8A8A7A">({len(sub)} items)</font></font>'),
          answer_table(sub, cols=cols, width=PAGE_W-2*M),
          Spacer(1, 6)]
    return fs

def anzan_corrigés(az):
    fs = [P('<font size=13 color="#6A4C93"><b>Coin Anzan — séquences et corrigés · Anzan sequences and keys</b></font>'),
          P("Le maître lit ; l'élève visualise. Chaque total est recalculé par script. · The teacher reads; the pupil pictures the rods. Every total was computed by script.", "body-sm")]
    for uid, terms, total in az:
        fs.append(P(f"<font face='Mono' size=7.5>{uid}</font>  " + "  ".join(terms) + f"  →  <b>{total}</b>", "cell"))
    return fs

def competition_section(lvl):
    n = lvl["n"]
    fs = [P('<font size=17 color="#22303A"><b>Compétition — calendrier 12 semaines · Competition — 12-week calendar</b></font>'),
          P("Format officiel : <b>Abacus 10 min</b> (posé) · <b>Anzan 10 min</b> (oral) · <b>Flash 5 min</b> (séries rapides) · 1 point par réponse ; égalité départagée au temps le plus court ; 1 catégorie par niveau. · Official format: <b>Abacus 10 min</b> · <b>Anzan 10 min</b> · <b>Flash 5 min</b> · 1 point per answer; ties on fastest time; one category per level.", "body-sm")]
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
        ("12", "⚠️ Semaine officielle · Official week", "Repos, confiance, hydration, départ calme le jour J · rest, confidence, calm departure on the day"),
    ]
    rows = [[P("<b>Semaine · Week</b>", "cell-b"), P("<b>Objectif · Focus</b>", "cell-b"), P("<b>Séance · Session</b>", "cell-b")]]
    for w, fr, en in weeks:
        rows.append([P(f"<b>{w}</b>", "cell-b"), P(f"{fr}<br/><font size=7 color='#8A8A7A'><i>{en}</i></font>" if fr != en else fr, "cell"), P(en, "cell")])
    t = Table(rows, colWidths=[42, (PAGE_W-2*M-42)/2, (PAGE_W-2*M-42)/2], repeatRows=1)
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.35,HexColor("#E2D9C6")),
                           ("BACKGROUND",(0,0),(-1,0),HexColor("#EDE6D6")),
                           ("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3),
                           ("VALIGN",(0,0),(-1,-1),"MIDDLE")]))
    fs.append(t)
    org_block = []
    org_block.append(P("<b>Fiche organisateur · Organiser card</b> (à fournir à l'équipe le jour J)"))
    org = [
        "Salle : 24 tables séparées, silence absolu, ventilation, pas de téléphone · Venue: 24 desks apart, absolute silence, ventilation, no phones",
        "Matériel : 2 sujets scellés (Abacus + Anzan), 5 Flash par participant, crayons, brouillon, chronomètre visible · Materials: 2 sealed papers (Abacus + Anzan), 5 Flash per participant, pencils, scrap paper, visible timer",
        "Jury : 1 président + 2 surveillants formés ; barème identique pour tous · Jury: 1 president + 2 trained invigilators; identical marking scheme",
        "Départage : temps le plus court sur la partie écrite à égalité de points · Tie-break: shortest time on the written part when level on points",
        "Après : remise des certificats (modèle officiel du centre), photo de groupe, aucun corrigé affiché avant la cérémonie · After: certificates (centre's official model), group photo, no key shown before the ceremony",
    ]
    for o in org:
        org_block.append(P(f"☐ {o}", "body-sm"))
    org_block.append(Spacer(1, 6))
    org_block.append(P("<b>Certificats · Certificates</b> — le centre fournit les diplômes ; la collection fournit uniquement le modèle de l'épreuve blanche. · The centre supplies the certificates; the collection only supplies the mock-exam model.", "body-sm"))
    fs.append(Spacer(1, 6))
    fs.append(KeepTogether(org_block))
    return fs

def catchup_page(lvl, u, unit_entry):
    n = lvl["n"]
    ukey, title_fr, title_en, intro, lessons = unit_entry
    fs = [P(f'<font size=13 color="#C8442C"><b>Séance de rattrapage — Unité {u} · Catch-up session — Unit {u}</b></font>')]
    fs.append(P("Pour les élèves à moins de 80 % sur le palier C de l'unité. Trois micro-séquences de 8 minutes, dans l'ordre. · For pupils below 80% on the unit's tier C. Three 8-minute micro-sequences, in order."))
    fs.append(P(f"<b>Séquence 1 — Le geste manquant · The missing gesture</b> : réviser la technique de la leçon la plus faible du groupe (verbalisation geste par geste, 5 répétitions). · Review the weakest lesson's technique (gesture-by-gesture verbalisation, 5 repetitions).", "body-sm"))
    fs.append(P(f"<b>Séquence 2 — Dix calculs identiques · Ten identical sums</b> : 10 calculs du même type que l'erreur dominante ; objectif = justesse, pas vitesse. · 10 sums of the dominant-error type; goal is accuracy, not speed.", "body-sm"))
    fs.append(P(f"<b>Séquence 3 — Trois questions formulées par l'élève · Three pupil-made questions</b> : l'élève écrit 3 calculs + ses réponses ; correction collective. · The pupil writes 3 sums + their answers; whole-class correction.", "body-sm"))
    fs.append(P("<b>Sortie du rattrapage · Exit criteria</b> : ≥ 9/10 sur une fiche de validation identique à celle du manuel. Sinon : série de renfort (Passerelle) + entretien individuel. · ≥ 9/10 on a validation sheet identical to the book's. Otherwise: remedial series (Bridge Module) + one-to-one check-in.", "body-sm"))
    return fs

def closing_notes(lvl):
    n = lvl["n"]
    fs = [P('<font size=15 color="#22303A"><b>Notes de clôture · Closing notes</b></font>'),
          P("<b>FR</b> — Ce guide accompagne le manuel bilingue de Niveau %d. Aucune page de ce document ne peut être photocopiée vers un autre établissement sans accord écrit du centre ; aucune mention d'approbation ou de certification ne peut y être ajoutée." % n),
          P("<b>EN</b> — This guide accompanies the bilingual Level %d student book. No page of this document may be photocopied for another institution without the centre's written agreement; no approval or certification claim may be added." % n),
          P("<b>Corpus</b> — référentiels Bénin 2004–2021 (« à vérifier » pour les aspects 6e/5e/4e INIFRCF 2020 ; « à réviser » dès la réforme 2025-2026 publiée) · équivalents NCERT (Q1) · MYP (ouvrages de l'auteur, S-13).", "body-sm"),
          P("<b>Le glossaire intégral · The full glossary</b> est en fin de manuel élève ; les fiches de découpe également. · The full glossary is at the end of the student book, along with the cut-out cards.", "body-sm")]
    return fs

# ============================================================ assembly
def build_level(n):
    lvl = next(l for l in LEVELS if l["n"] == n)
    dom = LEVEL_DOM[n]
    answers = load_json(f"answers-niveau-{n:02d}.json")
    anzan = load_json(f"anzan-niveau-{n:02d}.json")
    title_fr = f"Guide enseignant — Niveau {n} ({lvl['classe_en']} / {lvl['classe_bj']})"
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../output/guides-enseignant")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, f"Abacus-Mental-Math-N{n:02d}-Teacher-Guide.pdf")
    tmp_out = out + ".tmp"
    doc = TOCDoc(tmp_out, title=title_fr)
    cover_tpl = PageTemplate(id="cover", frames=[Frame(0,0,PAGE_W,PAGE_H,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)], onPage=cover_painter(lvl, kind="guide"))
    body_tpl = docgen.make_body_template(doc, f"Guide enseignant — Niveau {n} · {lvl['classe_en']} / {lvl['classe_bj']}", "", dom, guide_footer_title(n, lvl))
    back_tpl = PageTemplate(id="backplain", frames=[Frame(0,0,PAGE_W,PAGE_H,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)], onPage=back_cover_painter(lvl, kind="guide"))
    doc.addPageTemplates([cover_tpl, body_tpl, back_tpl])
    story = []
    story.append(NextPageTemplate("cover")); story.append(Spacer(1,1)); story.append(PageBreak())
    story.append(NextPageTemplate("body"))
    from reportlab.platypus.tableofcontents import TableOfContents
    toc = TableOfContents()
    toc.levelStyles = [ParagraphStyle("g1", fontName="Sans-Bold", fontSize=10.5, leading=19, textColor=INK, leftIndent=6)]
    story += legal_note(lvl); story.append(PageBreak())
    story += how_to_use(lvl); story.append(PageBreak())
    story += method_pages(lvl); story.append(PageBreak())
    story += class_governance(lvl); story.append(PageBreak())
    story += year_calendar(lvl); story.append(PageBreak())
    story += maths_bridge(lvl); story.append(PageBreak())
    story += parents_letter(lvl); story.append(PageBreak())
    story += parents_evening(lvl); story.append(PageBreak())
    story += references_page(lvl); story.append(PageBreak())
    story += placement_section(lvl); story.append(PageBreak())
    story += collection_overview(lvl); story.append(PageBreak())
    story += [P('<font size=17 color="#22303A"><b>Sommaire · Contents</b></font>'), Spacer(1, 6), toc, PageBreak()]
    for ui, unit in enumerate(lvl["units"], start=1):
        ukey, tfr, ten, intro, lessons = unit
        story += unit_card(lvl, ui, unit, dom)
        story += tracking_sheet(lvl, ui, unit); story.append(PageBreak())
        story += class_link_page(lvl, ui, unit)
        for li, entry in enumerate(lessons, start=1):
            story += lesson_fiche(lvl, ui, li, entry, answers, dom)
            story.append(PageBreak())
        # corrigés de fin d'unité
        story += prefix_block(f"Test d'unité U{ui} — corrigé · Unit test U{ui} — key", answers, f"N{n:02d}-U{ui:02d}-T", cols=4)
        story += prefix_block(f"Révision U{ui} — corrigé · Revision U{ui} — key", answers, f"N{n:02d}-U{ui:02d}-R", cols=3)
        story += prefix_block(f"Révision ciblée U{ui} — corrigé · Targeted revision U{ui} — key", answers, f"N{n:02d}-U{ui:02d}-TR", cols=3)
        if anzan:
            az = [s for s in anzan if s[0].startswith(f"N{n:02d}-U{ui:02d}-AN")]
            if az:
                story += anzan_corrigés(az)
        story += prefix_block(f"Coin Compétition U{ui} — corrigé · Competition corner U{ui} — key", answers, f"N{n:02d}-U{ui:02d}-CC", cols=4)
        story += catchup_page(lvl, ui, unit); story.append(PageBreak())
    # corrections générales
    story += prefix_block("Révision générale — corrigé · General revision — key", answers, f"N{n:02d}-G", cols=4)
    story += prefix_block("Test de fin de livre — corrigé · End-of-book test — key", answers, f"N{n:02d}-Z", cols=4)
    story += prefix_block("Épreuve blanche 1 — corrigé · Mock exam 1 — key", answers, f"N{n:02d}-EB1", cols=4)
    story += prefix_block("Épreuve blanche 2 — corrigé · Mock exam 2 — key", answers, f"N{n:02d}-EB2", cols=4)
    story.append(PageBreak())
    story += competition_section(lvl); story.append(PageBreak())
    story += closing_notes(lvl)
    story.append(NextPageTemplate("backplain")); story.append(Spacer(1,1))
    doc.multiBuild(story)
    os.replace(tmp_out, out)
    from pypdf import PdfReader
    pages = len(PdfReader(out).pages)
    return out, pages

def floor_for_guide(n):
    return 100


# ============================================================ added sections (front / end matter)
def references_page(lvl):
    n = lvl["n"]
    fs = [P('<font size=15 color="#22303A"><b>Références officielles de ce niveau · Official references for this level</b></font>'),
          HRule(PAGE_W-2*M, INK, 0.7, 4)]
    rows = []
    ref = [("Bénin 2004–2021", lvl.get("benin")), ("« Oxford » = équivalent NCERT", lvl.get("oxford")), ("MYP (ouvrages de la collection)", lvl.get("myp")), ("Sources clés · Key sources", lvl.get("sources"))]
    for label, val in ref:
        if not val:
            val = "—" if label.startswith("MYP") or label.startswith("«") else "hors collection · out of scope"
        rows.append([P(f"<b>{label}</b>", "cell"), P(str(val), "cell")])
    t = Table(rows, colWidths=[(PAGE_W-2*M)*0.32, (PAGE_W-2*M)*0.68])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,HexColor("#E2D9C6")),
                           ("BACKGROUND",(0,0),(0,-1),HexColor("#EDE6D6")),
                           ("VALIGN",(0,0),(-1,-1),"TOP"),
                           ("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4)]))
    fs.append(t)
    fs.append(Spacer(1, 4))
    fs.append(P("<b>Statuts · Statuses</b> : référentiels Bénin 2004–2021 → <b>à réviser</b> dès la parution des programmes actualisés 2025-2026 · révisions INIFRCF 2020 pour la 6e/5e/4e → <b>à vérifier</b> · « Oxford » → <b>équivalent NCERT, à vérifier</b> (sommaires New Enjoying Mathematics non publiés) · MYP → ouvrages de la collection (S-13), aucune affirmation d'approbation IBO. · Bénin 2004–2021 frameworks → <b>to be revised</b> once the 2025-2026 updated programmes are published · INIFRCF 2020 6e/5e/4e → <b>to be verified</b> · 'Oxford' → <b>NCERT equivalent, to be verified</b> · MYP → author's own works; no IBO endorsement claim.", "body-sm"))
    fs.append(P("<b>Licence · Licence</b> — aucun texte des référentiels n'est reproduit ; seules les listes de notions et la progression servent au rattachement. Toutes les illustrations, exercices et formulations de la collection sont originaux. · No text from the frameworks is reproduced; only notion lists and sequencing inform the alignment. All illustrations, exercises and wordings in the collection are original.", "body-sm"))
    fs.append(P("<b>Abréviations · Abbreviations</b> : KG = Kindergarten · CP/CE1/CE2/CM1/CM2 = Cours élémentaire/moyen · BAC/CEP/BEPC = examens de fin de cycle · MYP = Middle Years Programme · anzan = calcul mental sur abacus imaginé.", "body-sm"))
    return fs

def parents_letter(lvl):
    n = lvl["n"]
    fs = [P('<font size=15 color="#22303A"><b>Lettre type aux parents · Template letter to parents</b></font>'),
          HRule(PAGE_W-2*M, INK, 0.7, 4),
          P("<i>À photocopier sur papier à en-tête du centre ou à recopier dans le cahier de liaison. Ne pas ajouter d'e-mail ni de numéro non validé.</i><br/><i>Photocopy on centre letterhead or copy into the liaison notebook. Do not add an e-mail address or an unvalidated phone number.</i>", "body-sm"),
          Spacer(1, 4),
          P("<b>FR</b><br/>Chers parents,<br/><br/>Cette année, votre enfant apprend le calcul mental avec l'abacus, dans la continuité du programme de sa classe. Chaque semaine, il travaille 10 minutes par jour en classe, en plus de la séance de 40 minutes. Votre rôle est simple : encourager, écouter, ne pas corriger à sa place.<br/><br/>Comment aider à la maison ?<br/>① Un endroit calme et un abacus posé devant votre enfant.<br/>② 5 minutes suffisent : posez un nombre, lisez-le ensemble, puis additionnez ou soustrayez.<br/>③ Valorisez l'effort (« tu as bien pris le temps ») plus que la vitesse.<br/>④ Jamais de punition liée au calcul : le stress bloque la mémoire des gestes.<br/>⑤ Si votre enfant bloque trois fois de suite sur la même technique, parlez-en à l'enseignant : une séance de rattrapage existe.<br/><br/>La méthode suit une séquence verrouillée : d'abord les gestes directs, puis les Petits Amis (amis de 5), puis les Grands Amis (amis de 10), puis les deux ensemble. Ne changez pas l'ordre.<br/><br/>Je reste disponible lors des réunions de parents.<br/><br/>Moukoddim SADIKOU — Mathematics and abacus Teacher<br/>Abacus Mental Math Center of Benin"),
          Spacer(1, 8),
          P("<b>EN</b><br/>Dear parents,<br/><br/>This year your child will learn mental arithmetic with the abacus, in line with their class programme. Each week they work 10 minutes a day in class, in addition to the 40-minute session. Your role is simple: encourage, listen, and never do the calculation in their place.<br/><br/>How to help at home?<br/>① A quiet spot and an abacus in front of your child.<br/>② Five minutes is enough: set a number, read it together, then add or subtract.<br/>③ Praise effort ('you took your time') over speed.<br/>④ Never punish mistakes linked to calculation: stress blocks gesture memory.<br/>⑤ If your child is stuck three times on the same technique, speak to the teacher: a catch-up session exists.<br/><br/>The method follows a locked sequence: direct moves first, then Small Friends (friends of 5), then Big Friends (friends of 10), then both together. Please do not change the order.<br/><br/>I remain available at parents' meetings.<br/><br/>Moukoddim SADIKOU — Mathematics and abacus Teacher<br/>Abacus Mental Math Center of Benin")]
    return fs

def parents_evening(lvl):
    fs = [P('<font size=15 color="#22303A"><b>Séance d’information parents — 45 minutes · Parents’ evening — 45 minutes</b></font>'),
          P("Objectif : faire vivre la méthode aux parents pour qu'ils la soutiennent à la maison. · Goal: let parents experience the method so they can support it at home."),
          Spacer(1, 4)]
    rows = [[P("<b>Temps · Time</b>", "cell-b"), P("<b>Contenu · Content</b>", "cell-b")]]
    seq = [
        ("5′", "Mot de bienvenue ; rappel : l'abacus est un outil de calcul, pas de magie. · Welcome; reminder: the abacus is a calculation tool, not magic."),
        ("10′", "Démonstration vivante : 4+3 par Petits Amis, 8+6 par Grands Amis ; un parent tente 7+5 au tableau. · Live demo: 4+3 via Small Friends, 8+6 via Big Friends; a parent tries 7+5 at the board."),
        ("10′", "Lecture du guide parents (lettre) ; questions sur la pratique quotidienne. · Reading of the parents' letter; questions on daily practice."),
        ("10′", "Ateliers tournants (3 tables de 8 parents) : poser, lire, calculer — 2 abacus par table. · Rotating workshops (3 tables of 8 parents): set, read, calculate — 2 abacuses per table."),
        ("5′", "Calendrier de l'année, dates des réunions et de l'épreuve blanche. · Year calendar, dates of meetings and of the mock exam."),
        ("5′", "Questions libres · Open Q&A."),
    ]
    for t, c in seq:
        rows.append([P(f"<b>{t}</b>", "cell-b"), P(c, "cell")])
    t = Table(rows, colWidths=[46, PAGE_W-2*M-46])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.35,HexColor("#E2D9C6")),
                           ("BACKGROUND",(0,0),(0,-1),HexColor("#EDE6D6")),
                           ("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3),
                           ("VALIGN",(0,0),(-1,-1),"MIDDLE")]))
    fs.append(t)
    fs.append(Spacer(1, 6))
    fs.append(P("<b>Matériel · Materials</b> : 6 abacus (si possible un par table), ardoises ou papier brouillon, la lettre type photocopiée, le calendrier annuel, 1 exemplaire du manuel (à montrer, pas à distribuer). · 6 abacuses if possible, slates or scrap paper, the template letter photocopied, the year calendar, one copy of the book (to show, not to hand out).", "body-sm"))
    fs.append(P("<b>Messages clés · Key messages</b> : la méthode est progressive et verrouillée ; la pratique quotidienne prime ; l'erreur est un signe d'apprentissage ; les parents ne corrigent pas à la place ; le centre n'est affilié à aucun organisme extérieur. · The method is progressive and locked; daily practice first; error signals learning; parents never do the maths for the child; the centre is not affiliated with any outside body.", "body-sm"))
    return fs

def year_calendar(lvl):
    n = lvl["n"]
    fs = [P('<font size=15 color="#22303A"><b>Calendrier annuel indicatif · Suggested year calendar</b></font>'),
          P("À adapter au calendrier scolaire national. Les dates BAC/CEP/BEPC sont indicatives ; vérifiez chaque année. · Adapt to the national school calendar. Exam dates are indicative; check every year.", "body-sm")]
    months = [
        ("Septembre", "Test de placement ; diagnostic oral ; installation des abacus ; règles de classe. · Placement test; oral diagnostic; abacus setup; class rules."),
        ("Octobre", "Unité(s) 1–2 ; première fiche de suivi remise aux parents. · Units 1–2; first tracking sheet sent to parents."),
        ("Novembre", "Unité 3 ; rattrapage ciblé ; 1re réunion parents (facultative). · Unit 3; targeted catch-up; first parents meeting (optional)."),
        ("Décembre", "Bilan du 1er trimestre ; test d'unité ; révision générale courte avant les fêtes. · End of term 1 review; unit tests; short general revision before the holidays."),
        ("Janvier", "Unités du milieu de livre ; interclasse fraction/produit selon niveau ; mock #1 (n≥6). · Mid-book units; fraction/product work per level; mock #1 (n≥6)."),
        ("Février", "Consolidation ; anzan (n≥6) ; remédiation de groupe. · Consolidation; anzan (n≥6); group remediation."),
        ("Mars", "Unités avancées ; préparation aux examens (questions type BAC/CEP/BEPC). · Advanced units; exam-style preparation."),
        ("Avril", "Mock #2 (n≥6) ; bilan individuel ; lettres aux parents pour les élèves à risque. · Mock #2 (n≥6); individual reviews; letters to parents for at-risk pupils."),
        ("Mai", "Révision générale ; test de fin de livre ; calendrier compétition lancé (n≥6). · General revision; end-of-book test; competition calendar launched (n≥6)."),
        ("Juin–Juillet", "Épreuve blanche officielle (au centre) ; certificats ; clôture et rangement ; archivage des suivis de classe. · Official mock exam (at the centre); certificates; close-down and tidying; filing of class trackers."),
    ]
    rows = [[P("<b>Mois · Month</b>", "cell-b"), P("<b>Focus · Focus</b>", "cell-b")]]
    for m, c in months:
        rows.append([P(f"<b>{m}</b>", "cell-b"), P(c, "cell")])
    t = Table(rows, colWidths=[88, PAGE_W-2*M-88])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.35,HexColor("#E2D9C6")),
                           ("BACKGROUND",(0,0),(0,-1),HexColor("#EDE6D6")),
                           ("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3),
                           ("VALIGN",(0,0),(-1,-1),"TOP")]))
    fs.append(t)
    return fs

def class_governance(lvl):
    fs = [P('<font size=15 color="#22303A"><b>Les règles de la classe de calcul · Mental-maths class rules</b></font>'),
          P("Affichez ces 8 règles en classe ; relisez-les le premier lundi de chaque mois. · Display these 8 rules in class; re-read them on the first Monday of each month."),
          Spacer(1, 4)]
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
        fs.append(P(f"<b>{i}.</b> {fr}<br/><font size=8 color='#8A8A7A'><i>{en}</i></font>", "body-sm"))
    fs.append(Spacer(1, 6))
    fs.append(P("<b>Rituel d'ouverture (2 minutes) · Opening ritual (2 minutes)</b> : silence, posture, date, « objectif du jour » lu par un élève, 3 respirations, 1 calcul oral de révision. · Silence, posture, date, 'goal of the day' read by a pupil, 3 breaths, 1 oral revision sum.", "body-sm"))
    fs.append(P("<b>Rituel de clôture (1 minute) · Closing ritual (1 minute)</b> : « Je peux… » ×3 par la classe ; rangement des abacus ; cahier fermé. · The class says 'I can…' three times; abacuses tidied; books closed.", "body-sm"))
    return fs

def collection_overview(lvl):
    fs = [P('<font size=15 color="#22303A"><b>La collection en un coup d’œil · The collection at a glance</b></font>'),
          P("Les dix niveaux de la collection Abacus Mental Math (villes de la classe → âge indicatif). · The ten levels of the collection (class band → indicative age).", "body-sm")]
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
    rows = [[P("<b>N</b>", "cell-b"), P("<b>Niveau · Level</b>", "cell-b"), P("<b>Âge · Age</b>", "cell-b"), P("<b>Contenu clé · Key content</b>", "cell-b")]]
    for r in data:
        rows.append([P(f"<b>{r[0]}</b>", "cell-b"), P(r[1], "cell"), P(r[2], "cell"), P(f"{r[3]}<br/><font size=7.5 color='#8A8A7A'><i>{r[4]}</i></font>", "cell")])
    t = Table(rows, colWidths=[22, 64, 62, PAGE_W-2*M-148], repeatRows=1)
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.35,HexColor("#E2D9C6")),
                           ("BACKGROUND",(0,0),(-1,0),HexColor("#EDE6D6")),
                           ("TOPPADDING",(0,0),(-1,-1),2.5),("BOTTOMPADDING",(0,0),(-1,-1),2.5),
                           ("VALIGN",(0,0),(-1,-1),"MIDDLE")]))
    fs.append(t)
    fs.append(Spacer(1, 4))
    fs.append(P("<b>Règle d'entrée · Entry rule</b> : tout élève commence là où ses acquis plaident — pas là où son âge plaide. Le test de placement (manuel) tranche ; un élève de Grade 9 peut reprendre en Niveau 3 sans stigmatisation. · Pupils start where their attainment argues — not where their age argues. The placement test (student book) decides; a Grade 9 pupil may re-enter at Level 3 with no stigma.", "body-sm"))
    return fs

def maths_bridge(lvl):
    n = lvl["n"]
    fs = [P('<font size=15 color="#22303A"><b>Le pont avec les mathématiques · The bridge to maths</b></font>'),
          P("Conformément à D-06, la stratégie « Lien maths » relie chaque séance aux compétences du programme — par les <b>stratégies</b> (estimation, décomposition, vérification), jamais par la magnitude des nombres. · Per D-06, the 'Maths link' strategy connects each session to programme skills — through <b>strategies</b> (estimation, decomposition, verification), never through number magnitude.", "body-sm"),
          Spacer(1, 4)]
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
        fs.append(P(f"<b>{fr} · <font color='#155E75'>{en}</font></b><br/>{desc}", "body-sm"))
    return fs

if __name__ == "__main__":
    levels = [int(a) for a in sys.argv[1:]] or list(range(1, 11))
    for n in levels:
        out, pages = build_level(n)
        print(f"niveau {n}: {pages} pages (plancher 100)", flush=True)
        import json as _json
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"../../output/guides-enseignant/manifest-niveau-{n:02d}.json"), "w") as f:
            _json.dump({"niveau": n, "fichier": os.path.basename(out), "pages": pages}, f, ensure_ascii=False, indent=1)
