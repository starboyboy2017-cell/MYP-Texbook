# -*- coding: utf-8 -*-
"""Builds the General Methodology Guide (PDF, ~50 pp). Run: python build_method.py"""
import sys, os, json, math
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
from build_student import cover_painter, back_cover_painter, TOCDoc, TOCMarker

PURPLE = "#6A4C93"
PURPLE_LIGHT = "#DCD0EE"
PSEUDO = dict(n=6, key="guide-methodo", classe_en="Guide général", classe_bj="Guide général",
              age="Tous niveaux · All levels", kg=False, words=None)

def B(fr, en=None):
    """Bilingual paragraph pair."""
    out = [P(fr, "body")]
    if en:
        out.append(P(f"<font size=8.5 color='#6E6E60'><i>{en}</i></font>", "body-sm"))
    return out

def H1(fr, en):
    return [TOCMarker(fr), P(f'<font size=17 color="#22303A"><b>{fr}</b></font>'),
            P(f'<font size=9.5 color="{TEAL.hexval() and "#155E75"}"><i>{en}</i></font>', "body-sm"), HRule(PAGE_W-2*M, HexColor(PURPLE), 1.1, 3)]

def H2(fr, en):
    return [P(f'<font size=12 color="#155E75"><b>{fr} · <i>{en}</i></b></font>', "body-sm")]

def callout(fr, en, fill="#EDE6D6"):
    inner = [P(f"<b>{fr}</b>", "body-sm")]
    if en:
        inner.append(P(f"<font size=8 color='#6E6E60'><i>{en}</i></font>", "body-sm"))
    return colored_box(inner, HexColor(fill), HexColor(PURPLE), PAGE_W-2*M, radius=8)

def table(header, rows, widths, header_bg="#EDE6D6", size="cell"):
    data = [[P(f"<b>{h}</b>", "cell-b") for h in header]] + [[P(c, size) for c in r] for r in rows]
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.35,HexColor("#E2D9C6")),
                           ("BACKGROUND",(0,0),(-1,0),HexColor(header_bg)),
                           ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
                           ("TOPPADDING",(0,0),(-1,-1),2.5),("BOTTOMPADDING",(0,0),(-1,-1),2.5)]))
    return t

# ============================================================ front matter
def cover_note(lvl):
    return [Spacer(1,1)]

def mentions(lvl):
    fs = [P('<font size=15 color="#22303A"><b>Mentions · Publishing note</b></font>'),
          HRule(PAGE_W-2*M, INK, 0.7, 4),
          P("<b>Abacus Mental Math — Guide méthodologique général · General methodology guide</b><br/>Édition 2026 — Abacus Mental Math Center of Benin · Auteur : Moukoddim SADIKOU (Mathematics and abacus Teacher)")]
    fs += B("Ouvrage de la collection Abacus Mental Math. Document de méthodologie générale, indépendant : aucune affiliation, approbation ou certification par l'IBO ni par un éditeur tiers. Les références au MYP servent exclusivement à l'alignement curriculaire ; « Oxford » désigne l'équivalent NCERT marqué « équivalent » ; les référentiels Bénin 2004–2021 sont marqués « à réviser » dès la parution des programmes actualisés 2025-2026 et les aspects 6e/5e/4e INIFRCF 2020 « à vérifier ». Aucun texte des référentiels n'est reproduit ; seules les listes de notions servent au rattachement.",
            "An Abacus Mental Math collection publication. General methodology document, independent: no affiliation with, endorsement by, or certification by the IBO or any third-party publisher. MYP references are for curriculum alignment only; 'Oxford' denotes the NCERT equivalent marked 'equivalent'; the Bénin 2004–2021 frameworks are marked 'to be revised' once the 2025-2026 updated programmes are published, and the INIFRCF 2020 6e/5e/4e aspects are marked 'to be verified'. No text from the frameworks is reproduced; only notion lists inform the alignment.")
    fs += B("Compléments : les dix manuels élève et les dix guides enseignant de la collection ; le générateur de sujets de compétition. La collection ne se substitue pas aux programmes nationaux : elle s'y articule.",
            "Companions: the ten student books and the ten teacher guides of the collection; the competition topic generator. The collection does not replace national curricula: it articulates with them.")
    fs += B("Utilisation : ce guide est destiné aux titulaires, directeurs pédagogiques et formateurs du centre ; les parents y trouveront leur place aux annexes. Aucune page ne peut être photocopiée vers un autre établissement sans accord écrit du centre.",
            "Use: this guide is intended for teachers, academic directors and trainers of the centre; parents will find their place in the annexes. No page may be photocopied for another institution without the centre's written agreement.")
    fs.append(Spacer(1, 4))
    fs.append(P("<b>ISBN</b> : à attribuer · to be assigned"))
    return fs

def how_to_read(lvl):
    fs = [P('<font size=15 color="#22303A"><b>Comment lire ce guide · How to read this guide</b></font>'),
          HRule(PAGE_W-2*M, HexColor(PURPLE), 0.8, 3)]
    fs += B("Ce guide répond à quatre questions, dans cet ordre : <b>pourquoi</b> la méthode existe (Partie 1), <b>comment</b> elle se met en œuvre en classe (Partie 2), <b>ce qu'elle contient</b> livre par livre (Partie 3), et <b>comment</b> le centre s'organise autour d'elle (Parties 4 à 5). La Partie 6 rattache la collection aux programmes ; la Partie 7 répond aux questions les plus fréquentes ; les annexes donnent des outils prêts à l'emploi.",
            "This guide answers four questions, in order: <b>why</b> the method exists (Part 1), <b>how</b> it is implemented in class (Part 2), <b>what</b> is in it book by book (Part 3), and <b>how</b> the centre organises around it (Parts 4 to 5). Part 6 aligns the collection with the curricula; Part 7 answers the most common questions; the annexes provide ready-to-use tools.")
    rows = [
        ("Vous êtes… · You are…", "Lisez d'abord · Read first"),
        ("Enseignant(e) titulaire · Classroom teacher", "Parties 1, 2 et annexes A–C · Parts 1, 2 and annexes A–C"),
        ("Directeur(trice) pédagogique · Academic director", "Parties 1, 3, 4, 5 et 6 · Parts 1, 3, 4, 5 and 6"),
        ("Formateur(trice) du centre · Centre trainer", "Parties 1, 2 et 7 · Parts 1, 2 and 7"),
        ("Parent · Parent", "Partie 2.7–2.8 et annexe E · Part 2.7–2.8 and annex E"),
        ("Inspecteur / visiteur · Inspector / visitor", "Parties 3 et 6 · Parts 3 and 6"),
    ]
    fs.append(table([rows[0][0], rows[0][1]], rows[1:], [(PAGE_W-2*M)*0.46, (PAGE_W-2*M)*0.54]))
    fs.append(Spacer(1, 6))
    fs.append(callout("Une seule règle inviolable : la progression est verrouillée. Aucune technique ne s'enseigne avant que la précédente ne soit acquise.",
                      "One inviolable rule: the progression is locked. No technique is taught before the previous one is mastered."))
    return fs

def before_word(lvl):
    fs = [P('<font size=15 color="#22303A"><b>Avant-propos de l’auteur · Author’s foreword</b></font>'),
          HRule(PAGE_W-2*M, HexColor(PURPLE), 0.8, 3)]
    fs += B("J'ai écrit cette collection parce que le calcul mental, dans nos classes, est trop souvent une course à la réponse : le plus rapide gagne, les autres subissent. Or le calcul mental n'est pas une course — c'est une <b>gymnastique de l'esprit</b> : on travaille des gestes, des images, des stratégies, comme le danseur travaille ses positions. L'abacus est l'instrument parfait pour cela : il rend le nombre visible, manipulable, presque sonore.",
            "I wrote this collection because mental arithmetic in our classrooms is too often a race to the answer: the fastest wins, the rest endure. Mental arithmetic is not a race — it is a <b>gymnastics of the mind</b>: one trains gestures, images, strategies, as the dancer trains positions. The abacus is the perfect instrument for this: it makes number visible, manipulable, almost audible.")
    fs += B("Cette méthode n'exige que trois choses : un abacus, dix minutes par jour, et des adultes qui aiment compter à voix haute. Tout le reste est dans les livres. Ce guide est le quatrième mur de la méthode : il explique le pourquoi, le comment, et le comment-organiser.",
            "This method asks for only three things: an abacus, ten minutes a day, and adults who love counting aloud. Everything else is in the books. This guide is the fourth wall of the method: it explains the why, the how, and the how-to-organise.")
    fs += B("Je suis Mathematics and abacus Teacher, formateur et examinateur. J'ai accompagné des centaines d'élèves de KG à Grade 9, et des dizaines de collègues en formation. Ce guide reprend ce que quinze ans de classe m'ont appris — rien de théorique, tout de pratique.",
            "I am a mathematics and abacus teacher, trainer and examiner. I have accompanied hundreds of pupils from KG to Grade 9, and dozens of colleagues in training. This guide gathers what fifteen years in the classroom have taught me — nothing theoretical, everything practical.")
    fs += B("Si ce guide vous est utile, la meilleure récompense est un élève qui pose son abacus, ferme les yeux, sourit — et trouve le bon résultat.",
            "If this guide is useful, the best reward is a pupil who sets down the abacus, closes their eyes, smiles — and finds the right answer.")
    fs.append(Spacer(1, 8))
    fs.append(P("Moukoddim SADIKOU<br/>Mathematics and abacus Teacher<br/>Abacus Mental Math Center of Benin — Édition 2026", "body-sm"))
    return fs

# ============================================================ Part 1
def part1(lvl):
    fs = H1("Partie 1 — La méthode en un coup d’œil", "Part 1 — The method at a glance")
    fs += B("Cette partie pose les fondations : ce que la méthode est, d'où elle vient, comment elle s'organise, et ce qu'elle exige. Elle se lit en une séance — mais elle se relit toute l'année.",
            "This part lays the foundations: what the method is, where it comes from, how it is organised, and what it demands. It reads in one sitting — but it is re-read all year round.")
    fs += H2("1.1  D'où vient la méthode", "Where the method comes from")
    fs += B("L'abacus — du sumérien <i>abak</i>, la poussière — est l'un des plus vieux instruments de calcul de l'humanité. Chaque civilisation marchande l'a adopté et adapté : le suanpan chinois (tiges de 7 billes), le soroban japonais (tiges de 5 billes, dont la fameuse bille ciel valant 5), et, dans les écoles d'Afrique de l'Ouest, l'abacus scolaire à tiges décimales. La collection Abacus Mental Math s'appuie sur le soroban moderne — 1 bille ciel, 4 billes terre par tige — et sur deux principes pédagogiques universels : la mémoire des mains précède celle des yeux, et la mémoire des yeux précède celle de l'esprit.",
            "The abacus — from the Sumerian <i>abak</i>, dust — is one of humanity's oldest calculation instruments. Every mercantile civilisation adopted and adapted it: the Chinese suanpan (7-bead rods), the Japanese soroban (5-bead rods, including the famous heaven bead worth 5), and, in West African schools, the decimal-rod school abacus. The Abacus Mental Math collection is built on the modern soroban — 1 heaven bead, 4 earth beads per rod — and on two universal pedagogical principles: hand memory comes before eye memory, and eye memory comes before mind memory.")
    fs += B("La calculatrice dit la réponse ; l'abacus <b>montre</b> la réponse. C'est cette différence qui fait de l'abacus un instrument de formation de l'intelligence, pas seulement un outil. Le geste juste, répété cent fois, devient une image mentale ; cent images répétées deviennent une stratégie ; mille stratégies répétées deviennent une intelligence du nombre.",
            "A calculator tells the answer; the abacus <b>shows</b> the answer. That is the difference that makes the abacus an instrument for forming intelligence, not merely a tool. The correct gesture, repeated a hundred times, becomes a mental image; a hundred images repeated become a strategy; a thousand strategies repeated become a number sense.")
    fs.append(Spacer(1, 2))
    fs += H2("1.2  Les trois gestes pédagogiques", "The three pedagogical gestures")
    fs += B("Toute séance, sans exception, suit le même triptyque :", "Every session, without exception, follows the same triptych:")
    fs.append(table(
        ["Geste · Gesture", "L'élève fait · The pupil does", "Le maître vérifie · The teacher checks"],
        [("<b>Touche</b> · <b>Touch it</b>", "Il manipule les billes : poser un nombre, ajouter, soustraire, vérifier à l'abacus. · Handles the beads: setting a number, adding, subtracting, checking on the abacus.", "Le geste : pouce pour monter, index pour descendre, une bille à la fois, jamais lancée. · The gesture: thumb up, index down, one bead at a time, never thrown."),
         ("<b>Vois</b> · <b>See it</b>", "Il lit le dessin de l'abacus (un avant, un après) et décrit quelles billes ont bougé. · Reads the abacus drawing (before, after) and describes which beads moved.", "La verbalisation : chaque tige nommée, chaque bille comptée à voix haute. · Verbalisation: each rod named, each bead counted aloud."),
         ("<b>Calcule</b> · <b>Solve it</b>", "Il résout seul, d'abord avec l'abacus, puis en visualisation (anzan pour les niveaux avancés). · Solves alone, first with the abacus, then in visualisation (anzan in advanced levels).", "La justesse avant la vitesse ; l'erreur nommée, jamais punie. · Accuracy before speed; the error named, never punished.")],
        [(PAGE_W-2*M)*0.19, (PAGE_W-2*M)*0.40, (PAGE_W-2*M)*0.41]))
    fs.append(Spacer(1, 4))
    fs += B("L'ordre est immuable. Un élève qui verbalise mal ne peut pas visualiser correctement ; un élève qui ne manipule pas assez ne peut pas verbaliser. Sauter l'étape Touche produit des élèves rapides et fragiles — rapides sur les directs, cassés sur les Petits Amis.",
            "The order is immutable. A pupil who verbalises poorly cannot visualise correctly; a pupil who does not manipulate enough cannot verbalise. Skipping the Touch it stage produces fast, fragile pupils — fast on direct moves, broken on Small Friends.")
    fs.append(Spacer(1, 2))
    fs += H2("1.3  La séquence verrouillée", "The locked progression")
    fs += B("La collection suit une séquence unique, du premier niveau au dixième. Chaque palier suppose le précédent :",
            "The collection follows one single sequence, from the first level to the tenth. Each tier presumes the previous one:")
    seq = [
        ("1", "Directs · Direct moves", "Comptage et gestes sans retenue ni amis : la main apprend la grammaire des billes. · Counting and gestures without carries or friends: the hand learns the grammar of the beads."),
        ("2", "Petits Amis · Small Friends (amis de 5)", "+4 = +5 −1 : la bille ciel entre en scène ; les « amis » 1↔️4, 2↔️3. · +4 = +5 −1: the heaven bead enters; the 'friends' 1↔️4, 2↔️3."),
        ("3", "Grands Amis · Big Friends (amis de 10)", "8+6 = 10+4 : le regroupement décimal ; amis 1↔️9, 2↔️8, 3↔️7, 4↔️6, 5↔️5. · 8+6 = 10+4: decimal regrouping; friends 1↔️9, 2↔️8, 3↔️7, 4↔️6, 5↔️5."),
        ("4", "Amis mixtes · Mixed Friends", "Petits et Grands Amis chaînés sur la même tige ; la lecture stratégique du nombre. · Small and Big Friends chained on the same rod; strategic reading of number."),
        ("5", "Grands nombres · Large numbers", "Centaines, milliers ; retenues multiples ; multiples de 10, 100. · Hundreds, thousands; multiple carries; multiples of 10, 100."),
        ("6", "Multiplication et division · Multiplication and division", "×/÷ par 2 à 12 sur l'abacus ; tables ; division par défaut répété. · ×/÷ by 2 to 12 on the abacus; tables; division as repeated subtraction."),
        ("7", "Décimaux · Decimals", "Dixièmes, centièmes ; placement du point ; décimaux dans les quatre opérations. · Tenths, hundredths; point placement; decimals in the four operations."),
        ("8", "Carrés et cubes · Squares and cubes", "Carrés ≤ 25 ; discrimination visuelle des symétries ; Puissances de 10. · Squares ≤ 25; visual discrimination of symmetries; powers of 10."),
        ("9", "Notation scientifique · Standard form", "Ordres de grandeur ; exposants ; comparaison et écriture normalisée. · Orders of magnitude; indices; comparison and standard form."),
        ("10", "Racines et carrés parfaits · Roots and perfect squares", "Racines carrées parfaites ≤ 400 ; lecture mentale de la tige centrale ; révision générale de la collection. · Perfect square roots ≤ 400; mental reading of the central rod; full collection revision."),
    ]
    fs.append(table(["Étape", "Contenu · Content", "Ce que l'élève acquiert · What the pupil acquires"], seq, [(PAGE_W-2*M)*0.07, (PAGE_W-2*M)*0.33, (PAGE_W-2*M)*0.60]))
    fs.append(Spacer(1, 4))
    fs += B("Le verrouillage est double : <b>dans la leçon</b> (Touche→Vois→Calcule) et <b>entre les leçons</b> (directs avant Petits Amis, Petits avant Grands, etc.). Aucune exception n'est autorisée, même avec les élèves très rapides : la vitesse vient de l'automatisation, pas du contournement.",
            "The lock is double: <b>within the lesson</b> (Touch→See→Solve) and <b>across lessons</b> (directs before Small Friends, Small before Big, etc.). No exception is permitted, even with very fast pupils: speed comes from automatisation, not from bypassing.")
    return fs

def part1c(lvl):
    fs = []
    fs += H2("1.4  Anzan : le calcul mental imaginaire", "Anzan: calculating on the imagined abacus")
    fs += B("À partir du Niveau 6, l'élève commence l'anzan : il calcule <b>sans toucher l'abacus</b>, sur l'image mentale de la tige. L'anzan suit une progression stricte : yeux ouverts avec matériel → yeux ouverts sans matériel → yeux fermés. Les séances durent dix minutes ; elles ne remplacent jamais le geste réel — elles le couronnent.",
            "From Level 6, pupils begin anzan: they calculate <b>without touching the abacus</b>, on the mental image of the rod. Anzan follows a strict progression: eyes open with equipment → eyes open without equipment → eyes closed. Sessions last ten minutes; they never replace real gesture work — they crown it.")
    fs += B("En compétition, l'anzan est la troisième épreuve : <b>Abacus 10 minutes</b> (calcul posé), <b>Anzan 10 minutes</b> (calcul oral imaginaire), <b>Flash 5 minutes</b> (séries rapides relues). Chaque réponse correcte vaut 1 point ; à égalité, le temps le plus court départage. Une catégorie unique par niveau, jamais de mélange inter-niveaux.",
            "In competition, anzan is the third event: <b>Abacus 10 minutes</b> (worked calculation), <b>Anzan 10 minutes</b> (oral imagined calculation), <b>Flash 5 minutes</b> (rapid re-read series). Each correct answer earns 1 point; tied scores are separated by shortest time. One category per level, never mixed across levels.")
    fs += B("Discipline : l'anzan ne se pratique que lorsque la technique est acquise à l'abacus. Un anzan sur une base fragile installe des automatismes faux — et les automatismes faux, en calcul mental, sont les plus difficiles à défaire.",
            "Discipline: anzan is only practised once the technique is secure on the abacus. Anzan on a shaky foundation installs wrong automatic responses — and wrong automatics, in mental arithmetic, are the hardest to undo.")
    fs.append(Spacer(1, 2))
    fs += H2("1.5  Les six principes de la collection", "The six principles of the collection")
    principles = [
        ("1. Le geste d'abord.", "Gesture first.", "On n'apprend pas à compter en regardant quelqu'un compter : on apprend en bougeant les doigts.", "You do not learn to count by watching someone count: you learn by moving your fingers."),
        ("2. La parole seconde.", "Speech second.", "Chaque geste est dit à voix haute — l'enfant apprivoise le nombre en le nommant.", "Every gesture is said aloud — the child tames number by naming it."),
        ("3. Petits pas, grands progrès.", "Small steps, big progress.", "Une seule difficulté nouvelle par leçon ; la consolidation est une compétence, pas un luxe.", "One new difficulty per lesson; consolidation is a skill, not a luxury."),
        ("4. L'erreur est un matériau.", "Error is material.", "La correction collective nomme l'erreur sans honte et la transforme en objet d'étude.", "Correction names the error without shame and turns it into an object of study."),
        ("5. Dix minutes par jour.", "Ten minutes a day.", "La régularité bat l'intensité ; la séance ratée se rattrape le lendemain, jamais en double.", "Regularity beats intensity; a missed session is recovered the next day, never doubled."),
        ("6. Mesure avant vitesse.", "Measure before speed.", "Le chronomètre n'entre en scène qu'après la justesse ; jamais l'inverse.", "The stopwatch enters only after accuracy is secure; never the other way round."),
    ]
    for fr, en, dfr, den in principles:
        fs.append(callout(f"{fr} {dfr}", f"{en} {den}", "#F3CBD6" if fr.startswith(("1","4")) else "#EDE6D6"))
        fs.append(Spacer(1, 3))
    fs.append(Spacer(1, 2))
    fs += H2("1.6  Ce que la méthode n'est pas", "What the method is not")
    fs += B("La collection n'est pas une méthode de « calcul rapide » ; elle ne promet aucun résultat en 30 jours ; elle ne remplace pas les mathématiques scolaires — elle les prépare et les consolide. Elle n'est pas non plus une discipline ésotérique : pas de secret, pas de dons, pas de « talent du chiffre ». Il n'y a que des gestes, des images, des répétitions et des enfants qui réussissent parce qu'on leur a laissé le temps de réussir.",
            "The collection is not a 'speed maths' method; it promises no results in 30 days; it does not replace school mathematics — it prepares and consolidates them. Nor is it an esoteric discipline: no secrets, no gifts, no 'number talent'. There are only gestures, images, repetitions — and children who succeed because they were given the time to succeed.")
    fs += H2("1.7  Une séance racontée", "A session, told")
    fs += B("Mardi, 14 h 10. La classe de Grade 4 est debout : « Silence… abacus devant nous… date… objectif du jour : Grands Amis, retenue +10. » Awa, 9 ans, lit l'objectif. Trois respirations ; Yao propose « 6+8 » au tableau ; la classe répond « 14 ! ». « Calculez-moi ça sur l'abacus ! » : les doigts bougent, les tiges racontent ; trois élèves verbalisent à tour de rôle. 15 h 00 : « Je peux… » — « poser 8, ajouter 6, vérifier par 14−6 ». « Demain : Grands Amis en marche arrière. Bonne soirée, classe. » Dix minutes de pratique le soir même ; le vendredi, le bulletin de suivi : la retenue est acquise.",
            "Tuesday, 2.10 pm. The Grade 4 class stands: 'Silence… abacus in front of us… date… goal of the day: Big Friends, carry +10.' Awa, 9, reads the goal. Three breaths; Yao offers '6+8' at the board; the class answers '14!'. 'Work it out on the abacus!': fingers move, the rods tell the story; three pupils verbalise in turn. 3 pm: 'I can…' — 'set 8, add 6, check with 14−6'. 'Tomorrow: Big Friends in reverse. Have a lovely evening, class.' Ten minutes of practice that same evening; on Friday, the tracking sheet: the carry is secure.")
    return fs

# ============================================================ Part 2
def part2(lvl):
    fs = H1("Partie 2 — Mettre la méthode en œuvre en classe", "Part 2 — Implementing the method in class")
    fs += B("Une méthode ne vaut que ce que vaut sa mise en œuvre. Cette partie traduit les principes en routines : l'ouverture, le groupe, l'erreur, l'évaluation, les parents.",
            "A method is only as good as its implementation. This part translates principles into routines: the opening, the group, error, assessment, parents.")
    fs += H2("2.1  Le rituel d'ouverture quotidien — 3 minutes", "The daily opening ritual — 3 minutes")
    fs += B("Affichée en classe, relue chaque matin. Silence → posture (abacus posé, dos droit, pieds au sol) → date → « objectif du jour » lu par un élève volontaire → trois respirations → un calcul oral de révision tiré de la leçon précédente. Fermeture symétrique : « Je peux… » ×3, rangement, cahier fermé.",
            "Displayed in class, re-read every morning. Silence → posture (abacus set down, back straight, feet flat) → date → 'goal of the day' read by a volunteer → three breaths → one oral revision sum from the previous lesson. Closing symmetric: 'I can…' ×3, tidying up, books closed.")
    fs += H2("2.2  Les trois groupes de besoins", "The three needs groups")
    fs += B("Dans chaque classe, trois groupes — jamais étiquetés comme des catégories d'élèves, mais comme des <b>états de la technique</b>. Un élève change de groupe à chaque bilan d'unité.",
            "In every class, three groups — never labelled as categories of pupil, but as <b>states of the technique</b>. A pupil changes group at every unit review.")
    fs.append(table(["Groupe · Group", "Signal · Sign", "Réponse pédagogique · Teaching response"],
        [("<b>Fragile</b>", "Palier E &lt; 80 % ; gestes hésitants, lecture fragile des tiges. · Tier E &lt; 80%; hesitant gestures, shaky rod reading.",
          "10 minutes de révision dirigée avant la séance ; fiche de rattrapage (3 micro-séquences de 8 min, voir guides) ; verbalisation obligatoire ; série de 5 calculs identiques. · 10 minutes of guided revision before the session; catch-up sheet (3 × 8-minute micro-sequences, see teacher guides); mandatory verbalisation; series of 5 identical sums."),
         ("<b>Standard</b>", "Palier E acquis ; C en cours ; erreurs ponctuelles sur les retenues. · Tier E secure; C in progress; occasional carry errors.",
          "Parcours normal du manuel ; palier C obligatoire ≥ 80 % ; tutorat de 4 en 4 ; Coin anzan ouvert dès N6. · Normal path through the book; tier C mandatory at ≥ 80%; tutoring in fours; anzan corner open from N6."),
         ("<b>Avancé</b>", "E + C acquis ; D réussi ; curiosité pour les défis ; rapidité sans faute. · E + C secure; D achieved; curiosity for challenge; speed without errors.",
          "Palier D ; Coin anzan renforcé ; concours internes ; tutorat réciproque ; projets (calculatrice humaine, olympiades). · Tier D; strengthened anzan corner; internal contests; reciprocal tutoring; projects (human calculator, olympiads).")],
        [(PAGE_W-2*M)*0.14, (PAGE_W-2*M)*0.38, (PAGE_W-2*M)*0.48]))
    fs.append(Spacer(1, 4))
    fs += H2("2.3  Le parrainage — le tuteur comme levier", "Peer tutoring — the tutor as a lever")
    fs += B("Un élève Avancé tutorise un élève Fragile, deux fois 10 minutes par semaine, sous supervision. Le parrain n'explique jamais une technique que l'élève n'a pas encore abordée dans le manuel — il explique le <b>geste</b>, pas la théorie. Bénfice double : le Fragile sécurise son geste ; le parrain consolide sa propre maîtrise en l'enseignant.",
            "An Advanced pupil tutors a Fragile pupil, twice per week for 10 minutes, under supervision. The tutor never explains a technique the pupil has not yet met in the book — he explains the <b>gesture</b>, not the theory. Double benefit: the Fragile pupil secures the gesture; the tutor consolidates his own mastery by teaching it.")
    fs.append(callout("Règle d'or du parrainage : « Montre-moi d'abord ce que tu sais faire. » — on part toujours des réussites, jamais des manques.",
                      "Golden rule of tutoring: 'Show me first what you can do.' — always start from successes, never from gaps."))
    fs += H2("2.4  Gérer l'erreur — le protocole en trois temps", "Managing error — the three-step protocol")
    fs += B("Toute erreur en classe déclenche le même protocole, affiché en classe :", "Every error in class triggers the same protocol, displayed on the wall:")
    fs += B("<b>① Nommer</b> — « Tu as poussé la bille ciel alors qu'elle était déjà là. » L'erreur est décrite, jamais jugée. · <b>Name</b> — 'You pushed the heaven bead when it was already there.' The error is described, never judged.",
            None)
    fs += B("<b>② Montrer</b> — le maître (ou un pair) refait le geste lentement, à voix haute : « Pouce glisse… index pose… la bille ciel est déjà là, donc je ne touche pas. » · <b>Show</b> — the teacher (or a peer) repeats the gesture slowly, aloud: 'Thumb slides… index sets… the heaven bead is already down, so I don't touch it.'",
            None)
    fs += B("<b>③ Série courte</b> — l'élève refait 5 calculs identiques ; réussite attendue 5/5 avant de reprendre le parcours. · <b>Short series</b> — the pupil does 5 identical sums; 5/5 expected before resuming the path.",
            None)
    fs += H2("2.5  L'évaluation dans la collection", "Assessment in the collection")
    fs += B("Chaque leçon est balisée en trois paliers : <b>Échauffement (E, 40 %)</b> pour l'entrée dans la technique, <b>Entraînement (C, 40 %)</b> pour l'automatisation, <b>Défi (D, 20 %)</b> pour la profondeur. Le passage au palier suivant exige ≥ 80 % sur le palier précédent (série complète, tous les items). Le palier D est optionnel mais recommandé : il nourrit les élèves Avancés et prépare les compétitions.",
            "Every lesson is organised in three tiers: <b>Warm-up (E, 40%)</b> for entry into the technique, <b>Core (C, 40%)</b> for automatisation, <b>Challenge (D, 20%)</b> for depth. Moving to the next tier requires ≥ 80% on the previous one (complete series, all items). Tier D is optional but recommended: it feeds Advanced pupils and prepares for competition.")
    fs += B("Quatre instruments complètent les paliers : le <b>test de placement</b> (une fois, à l'entrée), les <b>tests d'unité</b> (à la fin de chaque unité), le <b>test de fin de livre</b> (bilan général), et les <b>épreuves blanches</b> (deux par livre, conditions de compétition). Les corrigés intégraux vivent dans les guides enseignant ; le livre élève n'imprime qu'un corrigé sur trois.",
            "Four instruments complete the tiers: the <b>placement test</b> (once, on entry), <b>unit tests</b> (at the end of each unit), the <b>end-of-book test</b> (general review), and the <b>mock exams</b> (two per book, competition conditions). Complete keys live in the teacher guides; the student book prints only one in three.")
    fs.append(callout("Règle de passage : E à 100 % ? C devient obligatoire à 80 %. C à 100 % ? D s'ouvre. Tout échec déclenche une fiche de rattrapage avant re-test.",
                      "Passing rule: E at 100%? C becomes mandatory at 80%. C at 100%? D opens. Any failure triggers a catch-up sheet before re-testing."))
    return fs

def part2b(lvl):
    fs = []
    fs += H2("2.6  La classe multi-âges", "The mixed-age class")
    fs += B("Beaucoup de centres béninois accueillent plusieurs grades dans la même salle. La collection s'y prête : les manuels sont autonomes, les guides sont détaillés, le parrainage occupe les plus avancés. Organisation type pour trois niveaux (ex. Grade 3, Grade 4, Grade 5) :",
            "Many Bénin centres host several grades in the same room. The collection is built for this: books are autonomous, guides are detailed, tutoring occupies the most advanced. A typical three-level organisation (e.g. Grade 3, 4, 5):")
    rows = [
        ("0–5 min", "Tous ensemble · Whole group", "Rituel d'ouverture collectif ; révision orale commune (tables). · Collective opening ritual; shared oral revision (tables)."),
        ("5–15 min", "Par niveaux · By level", "leçon du jour, paliers du manuel ; l'enseignant circule, 8 minutes par groupe. · Today's lesson; tiers from the book; the teacher circulates, 8 minutes per group."),
        ("15–25 min", "Par groupes de besoin · Needs groups", "Fragile avec l'enseignant ; Standard en autonomie surveillée ; Avancé au Coin anzan. · Fragile with the teacher; Standard on supervised autonomy; Advanced at the anzan corner."),
        ("25–35 min", "Par niveaux · By level", "suite de la leçon + palier C/D ; tuteurs en place. · Lesson continuation + tier C/D; tutors in position."),
        ("35–40 min", "Tous ensemble · Whole group", "bilan : trois « Je peux… » par groupe ; consigne du jour ; rangement. · Wrap-up: three 'I can…' per group; daily instruction; tidying."),
    ]
    fs.append(table(["Temps · Time", "Format · Format", "Contenu · Content"], rows, [(PAGE_W-2*M)*0.12, (PAGE_W-2*M)*0.24, (PAGE_W-2*M)*0.64]))
    fs.append(Spacer(1, 4))
    fs += H2("2.7  L'information des parents — séance de 45 minutes", "Informing parents — a 45-minute session")
    fs += B("Une fois par trimestre, une séance d'information pour les parents : démonstration vivante (Petits Amis puis Grands Amis, un parent invité à tenter 7+5), lecture de la lettre type, ateliers tournants (3 tables × 8 parents, 2 abacus par table), calendrier de l'année, questions libres. Le détail de la séance est dans chaque guide enseignant (modèle identique pour tous les niveaux).",
            "Once a term, a 45-minute parents' session: live demonstration (Small Friends then Big Friends, a parent invited to try 7+5), reading of the template letter, rotating workshops (3 tables × 8 parents, 2 abacuses per table), the year calendar, open questions. The full session plan is in every teacher guide (identical model for all levels).")
    fs += H2("2.8  La communication quotidienne — le cahier de liaison", "Daily communication — the liaison notebook")
    fs += B("Le cahier de liaison (ou le groupe de classe) n'est pas un tableau d'affichage : c'est un <b>canal de progression</b>. Chaque vendredi, l'enseignant y dépose : 3 réussites de la semaine (prénom + technique), 1 technique à retravailler à la maison, 1 rappel (épreuve, réunion, rattrapage). Les parents répondent par une courte note ; l'enseignant lit tout, répond sélectivement.",
            "The liaison notebook (or the class group chat) is not a notice board: it is a <b>progress channel</b>. Every Friday the teacher posts: 3 successes of the week (first name + technique), 1 technique to rework at home, 1 reminder (exam, meeting, catch-up). Parents reply with a short note; the teacher reads everything, answers selectively.")
    fs.append(callout("Jamais d'e-mail personnel des familles dans les supports ; jamais de photo d'élève sans accord écrit ; jamais de promesse de résultat chiffré.",
                      "Never families' personal e-mail addresses in materials; never photos of pupils without written consent; never promises of numerical results."))
    return fs

# ============================================================ Part 3
def part3(lvl):
    fs = H1("Partie 3 — La collection, livre par livre", "Part 3 — The collection, book by book")
    fs += B("Dix niveaux, un seul chemin. Cette partie donne la vue d'ensemble : architecture, règle du corrigé 1 sur 3, contenu par niveau, matériel nécessaire.",
            "Ten levels, one single path. This part gives the bird's-eye view: architecture, the one-in-three key rule, content per level, required equipment.")
    fs += H2("3.1  Architecture de la collection", "Architecture of the collection")
    fs += B("Chaque niveau comprend un <b>manuel élève</b> (≥ 250 pages ; Niveau 1 KG ≥ 180) et un <b>guide enseignant</b> (≥ 100 pages) : fiches de leçon détaillées, corrigés intégraux, suivi de classe, épreuves blanches. Le guide est le prolongement et la vérification du manuel ; le manuel est la promesse que le guide tient.",
            "Each level comprises a <b>student book</b> (≥ 250 pages; Level 1 KG ≥ 180) and a <b>teacher guide</b> (≥ 100 pages): detailed lesson cards, complete keys, class tracking, mock exams. The guide is the continuation and verification of the book; the book is the promise the guide keeps.")
    fs.append(callout("Règle du 1 sur 3 : le manuel élève imprime un corrigé sur trois (id finissant par 3, 6, 9). Les corrigés complets vivent dans le guide enseignant — jamais dans le manuel, jamais affichés en classe.",
                      "One-in-three rule: the student book prints one key in three (IDs ending 3, 6, 9). Complete keys live in the teacher guide — never in the student book, never displayed in class."))
    rows = [
        ("1", "KG (Maternelle)", "≈ 5 ans", "Découverte de l'abacus, comptage 1–5, zéro", "Directs introduits ; aucune retenue"),
        ("2", "Grade 1 / CP", "≈ 6 ans", "Directs jusqu'à 20 ; doubles et moitiés", "Directs consolidés"),
        ("3", "Grade 2 / CE1", "≈ 7–8 ans", "Petits Amis (amis de 5) ; retenues simples", "Première technique à 2 gestes"),
        ("4", "Grade 3 / CE2", "≈ 8–9 ans", "Grands Amis (amis de 10) ; retenues", "La technique centrale de la collection"),
        ("5", "Grade 4 / CM1", "≈ 9–10 ans", "Amis mixtes ; grands nombres ; multiples", "La cinématique complète E/C/D"),
        ("6", "Grade 5 / CM2", "≈ 10–11 ans", "Multiplication, division ; anzan ; compétition", "Le palier de la vitesse"),
        ("7", "Grade 6 / 6e · MYP 1", "≈ 11–12 ans", "Décimaux ; tables ; MYP 1 (Number, Algebra)", "MYP 1 : nombre et algèbre"),
        ("8", "Grade 7 / 6e–5e · MYP 2", "≈ 12–13 ans", "Fractions, pourcentages, carrés ≤ 25 ; MYP 2", "MYP 2 : proportion et géométrie"),
        ("9", "Grade 8 / 5e–4e · MYP 3", "≈ 13–14 ans", "Exposants, notation scientifique ; MYP 3", "MYP 3 : familles de fonctions"),
        ("10", "Grade 9 / 4e · MYP 4", "≈ 14–15 ans", "Racines parfaites ≤ 400 ; révision générale ; MYP 4", "MYP 4 : abstraire et généraliser"),
    ]
    fs.append(table(["N", "Niveau · Level", "Âge · Age", "Contenu clé · Key content", "Place dans la méthode · Role in the method"], rows,
                    [(PAGE_W-2*M)*0.05, (PAGE_W-2*M)*0.20, (PAGE_W-2*M)*0.09, (PAGE_W-2*M)*0.37, (PAGE_W-2*M)*0.29], size="cell"))
    fs.append(Spacer(1, 4))
    fs += H2("3.2  Progression des notions — vue détaillée", "Notion progression — detailed view")
    fs += B("Le tableau ci-dessous donne, pour chaque niveau, la première et la dernière notion enseignée, et le point de bascule. Les notions sont adossées aux programmes (voir Partie 6) ; la progression est identique quel que soit le pays : c'est la force de la collection — et sa contrainte.",
            "The table below gives, for each level, the first and last notions taught, and the tipping point. Notions are aligned with the curricula (see Part 6); the progression is identical whatever the country: that is the collection's strength — and its constraint.")
    rows2 = [
        ("1", "Parties de l'abacus ; zéro ; comptage 1–5", "Montrer 5 sur une tige ; lire un dessin simple", "Le passage bille→valeur (5 = bille ciel)"),
        ("2", "Tiges unités et dizaines ; directs ≤ 20", "Additions/soustractions à 2 tiges, retenues directes", "La lecture droite→gauche (unités d'abord)"),
        ("3", "Petits Amis +d, −d (d = 1..4)", "Subtractions avec Petits Amis ; série mixte ≤ 30", "Le premier geste à deux temps (+5 puis −(5−d))"),
        ("4", "Grands Amis +10/−10", "Retenues multiples sur 3 tiges ; Amis de 10 soustraction", "Le regroupement décimal (+10 d'abord)"),
        ("5", "Amis mixtes (+/−) ; grands nombres ≤ 9 999", "Multiplication par petits multiplieurs (tables ×2..×5) en appui", "La chaîne 5 puis 10 sur la même tige"),
        ("6", "×/÷ par 2 à 12 ; division répétée", "Anzan yeux ouverts→fermés ; compétition (3 épreuves)", "Le saut du matériel vers l'image mentale"),
        ("7", "Dixièmes et centièmes sur tige dédiée", "Décimaux : les 4 opérations ; problèmes à étapes", "La virgule mobile comme tige à part entière"),
        ("8", "Fractions (moitiés, quarts, tiers, cinquièmes)", "Pourcentages ; carrés et cubes ≤ 25 ; proportionnalité", "La double lecture : partage et unité"),
        ("9", "Exposants entiers ; notation scientifique", "Ordre de grandeur ; comparaison ; équations simples d'exposants", "L'ordre de grandeur avant le calcul"),
        ("10", "Racines carrées parfaites ≤ 400", "Révision générale, synthèse de la collection ; épreuve blanche finale", "L'autonomie complète du geste en pensée"),
    ]
    fs.append(table(["N", "Première notion · First notion", "Dernière notion · Last notion", "Point de bascule · Tipping point"], rows2,
                    [(PAGE_W-2*M)*0.05, (PAGE_W-2*M)*0.31, (PAGE_W-2*M)*0.34, (PAGE_W-2*M)*0.30]))
    fs.append(Spacer(1, 4))
    fs += H2("3.3  Le matériel de la collection", "Equipment for the collection")
    eq = [
        ("Abacus scolaire (soroban)", "1 par élève + 2 de rechange · 1 per pupil + 2 spare", "Tiges 17 ou 21 ; bille ciel distincte ; cadre lisse, pas de jouet"),
        ("Ardoises ou cahiers de brouillon", "1 par élève · 1 per pupil", "Lecture et dessin d'abacus à la main"),
        ("Flash cards (amis de 5, amis de 10)", "1 paquet par groupe de 4 · 1 pack per group of 4", "Automatisation visuelle avant la leçon"),
        ("Chronomètre visible", "1 par classe · 1 per class", "Pour les concours internes et l'épreuve blanche"),
        ("Affiches : séquence + règles de la classe", "2 par classe · 2 per class", "La méthode affichée devient la culture du lieu"),
        ("Calendrier de pratique individuelle", "1 par élève · 1 per pupil", "10 minutes/jour tracées, datées, signées"),
        ("Guides enseignant + manuels élève", "1 par titulaire · 1 per teacher", "Le guide reste en salle des professeurs"),
    ]
    fs.append(table(["Matériel · Equipment", "Quantité · Quantity", "Note · Note"], eq, [(PAGE_W-2*M)*0.34, (PAGE_W-2*M)*0.28, (PAGE_W-2*M)*0.38]))
    return fs

# ============================================================ Part 4
def part4(lvl):
    fs = H1("Partie 4 — Organiser un centre (ou un club) de calcul mental", "Part 4 — Running a mental-maths centre (or club)")
    fs += B("Cette partie décrit l'organisation matérielle et pédagogique d'un centre : salle, effectifs, calendrier, compétition interne, archivage. Elle vaut pour un club scolaire comme pour un établissement dédié.",
            "This part describes the material and pedagogical organisation of a centre: the room, group sizes, the calendar, internal competition, archiving. It applies equally to a school club and to a dedicated establishment.")
    fs += H2("4.1  La salle", "The room")
    fs.append(table(["Élément · Element", "Exigence · Requirement"],
        [("Tables individuelles", "24 à 30 places, stables, nettoyables ; pas de doubles sans accoudoir central. · 24–30 stable, wipeable places; no pairs without a central armrest."),
         ("Tableau + paperboard", "Le tableau pour la démonstration ; le paperboard pour les « Je peux… » et les erreurs du jour. · The board for demonstration; the flipchart for 'I can…' and today's errors."),
         ("Lumière et ventilation", "Lumière naturelle latérale, ventilation efficace : la concentration chute avec la chaleur. · Lateral natural light, effective ventilation: concentration falls with heat."),
         ("Affichages", "Séquence de la collection, règles de la classe, calendrier de pratique, réussites du mois. · The collection sequence, class rules, practice calendar, monthly successes."),
         ("Coin matériel", "Armoire fermée : abacus de rechange, ardoises, cartes flash, chrono, sifflet, étiquettes prénoms. · Lockable cupboard: spare abacuses, slates, flash cards, timer, whistle, name tags.")],
        [(PAGE_W-2*M)*0.28, (PAGE_W-2*M)*0.72]))
    fs += H2("4.2  Effectifs et groupes", "Group sizes")
    fs += B("L'effectif idéal d'un groupe est <b>12 à 16 élèves</b> ; au-delà, la verbalisation individuelle meurt et l'erreur se propage. Pour un centre, la règle d'or : <b>deux adultes par groupe de 24</b> — le titulaire + un tuteur formé (stagiaire ou enseignant bénévole). Un groupe de besoins ne dépasse jamais 6 élèves. La compétition interne se fait sur des épreuves blanches en conditions réelles, jamais en entraînement quotidien.",
            "The ideal group size is <b>12 to 16 pupils</b>; beyond that, individual verbalisation dies and error spreads. For a centre, the golden rule: <b>two adults per group of 24</b> — the teacher plus a trained tutor (intern or volunteer teacher). A needs group never exceeds 6 pupils. Internal competition uses mock exams under real conditions, never daily drill.")
    fs += H2("4.3  Le calendrier annuel du centre", "The centre's year calendar")
    fs += B("Repris du guide enseignant, adapté ici au rythme du centre :", "Adapted from the teacher guide to the centre's rhythm:")
    rows = [("Septembre", "Rentrée : test de placement, diagnostic, installation, réunion de parents n°1. · Back to school: placement test, diagnostic, setup, parents meeting #1."),
            ("Octobre–Novembre", "Unités 1–3 selon niveau ; rattrapages ; première épreuve blanche (n≥6) en novembre. · Units 1–3 per level; catch-ups; first mock exam (n≥6) in November."),
            ("Décembre", "Bilan du premier trimestre ; bulletin de progression ; réunion parents n°2. · End of term one; progress report; parents meeting #2."),
            ("Janvier–Mars", "Unités centrales ; anzan intensif (n≥6) ; concours internes ; mock n°2 (février). · Core units; intensive anzan (n≥6); internal contests; mock #2 (February)."),
            ("Avril", "Mock n°3 ; bilan individuel ; lettres aux familles des élèves à risque. · Mock #3; individual review; letters to families of at-risk pupils."),
            ("Mai–Juin", "Révision générale ; test de fin de livre ; épreuve blanche officielle de fin d'année ; cérémonie. · General revision; end-of-book test; official end-of-year mock exam; ceremony."),
            ("Juillet", "Archivage, mise à jour des listes, bilan du centre, préparation de l'année suivante. · Archiving, lists update, centre review, next year's preparation.")]
    fs.append(table(["Période · Period", "Contenu · Content"], rows, [(PAGE_W-2*M)*0.18, (PAGE_W-2*M)*0.82]))
    fs += H2("4.4  Le comité compétition et l'épreuve blanche", "The competition committee and the mock exam")
    fs += B("Chaque centre se dote d'un comité compétition : <b>1 président</b> (garant des règles), <b>2 surveillants formés</b> (salle, chronométrage, barème), <b>1 correcteur rapporteur</b> (double correction de 10 % des copies). Les épreuves : Abacus 10′, Anzan 10′, Flash 5′ ; 1 point par réponse ; égalité départagée au temps le plus court ; une catégorie par niveau. Deux épreuves blanches par livre + une épreuve officielle de fin d'année.",
            "Every centre appoints a competition committee: <b>1 president</b> (guardian of the rules), <b>2 trained invigilators</b> (room, timing, marking scheme), <b>1 marking rapporteur</b> (double-marking of 10% of scripts). The events: Abacus 10′, Anzan 10′, Flash 5′; 1 point per answer; ties on shortest time; one category per level. Two mock exams per book + one official end-of-year mock.")
    fs.append(callout("Le jour J : silence absolu, téléphones éteints, sujets scellés, chronomètre visible, barème identique pour tous, aucun corrigé affiché avant la cérémonie.",
                      "On the day: absolute silence, phones off, sealed papers, visible timer, identical marking scheme for all, no key shown before the ceremony."))
    fs += H2("4.5  Archivage et traçabilité", "Archiving and traceability")
    fs += B("Chaque élève a un <b>dossier de progression</b> : fiche de placement, suivis d'unité, bilans trimestriels, résultats des mocks. Les dossiers restent au centre, consultables par l'élève, ses parents et l'inspection ; jamais photocopiés vers l'extérieur. Conservation : 5 ans. Destruction par déchiquetage, jamais par poubelle simple.",
            "Each pupil has a <b>progress file</b>: placement sheet, unit trackers, term reviews, mock results. Files remain at the centre, viewable by the pupil, parents and inspectors; never photocopied outside. Retention: 5 years. Destruction by shredding, never by ordinary bin.")
    fs += H2("4.6  Hygiène et ambiance", "Hygiene and atmosphere")
    fs += B("L'abacus est un objet de travail : il se range dans l'armoire, jamais sous le coude. Les mains se lavent avant et après les séances ; les tables se désinfectent chaque vendredi ; les abacus malades (cadres cassés, billes coincées) sont remplacés, jamais réparés avec du fil de fer. L'ambiance compte : un mur de réussites (anonymes ou consentis), une plante, un mot du jour — la classe de calcul est un lieu où l'on <b>aime compter</b>.",
            "The abacus is a work object: it is stored in the cupboard, never left under the elbow. Hands washed before and after sessions; tables disinfected every Friday; poorly abacuses (broken frames, stuck beads) are replaced, never repaired with wire. Atmosphere matters: a wall of successes (anonymous or consented), a plant, a word of the day — the mental-maths classroom is a place where one <b>loves to count</b>.")
    return fs

# ============================================================ Part 5
def part5(lvl):
    fs = H1("Partie 5 — Évaluer, certifier, valoriser", "Part 5 — Assessing, certifying, valuing")
    fs += B("La collection évalue pour <b>faire réussir</b>, pas pour sélectionner. Cette partie décrit la règle de passage, la fréquence des bilans, le bulletin, et la place du certificat interne.",
            "The collection assesses to <b>make succeed</b>, not to select. This part describes the passing rule, review frequency, the report, and the place of the internal certificate.")
    fs += H2("5.1  La règle de passage", "The passing rule")
    fs.append(callout("≥ 80 % sur le palier C (Entraînement) d'une leçon → la leçon est acquise. ≥ 80 % des paliers C d'une unité → l'unité est acquise. 100 % des unités acquises → le niveau est acquis.",
                      "≥ 80% on tier C (Core) of a lesson → the lesson is secure. ≥ 80% of the unit's tier C → the unit is secure. 100% of units secure → the level is secure."))
    fs += B("Le palier D n'est jamais exigé pour le passage. Le palier E en dessous de 80 % déclenche la fiche de rattrapage avant re-test à J+3. Un élève peut refaire un palier autant de fois que nécessaire ; aucune note n'est jamais affichée publiquement.",
            "Tier D is never required for passing. Tier E below 80% triggers the catch-up sheet before re-testing at D+3. A pupil may retake a tier as many times as needed; no mark is ever publicly displayed.")
    fs += H2("5.2  Fréquence des bilans", "Review frequency")
    rows = [("Chaque leçon", "Auto-vérification des paliers par l'élève (corrigé 1/3) + vérification aléatoire du maître (1 série sur 3). · Self-check of tiers by the pupil (1-in-3 key) + random spot-check by the teacher (1 series in 3)."),
            ("Fin d'unité", "Test d'unité (corrigé complet dans le guide) ; fiche de suivi remplie ; bilan oral de 5 minutes par élève. · Unit test (complete key in the guide); tracking sheet filled; 5-minute oral review per pupil."),
            ("Fin de trimestre", "Bilan de progression : acquisitions, fragilités, recommandations ; lettre aux parents si besoin. · Progress review: acquisitions, weaknesses, recommendations; letter to parents if needed."),
            ("Fin de niveau", "Test de fin de livre + épreuve blanche officielle ; certificat interne du centre ; orientation vers le niveau suivant. · End-of-book test + official mock exam; centre's internal certificate; onward orientation.")]
    fs.append(table(["Moment · Moment", "Instrument · Instrument"], rows, [(PAGE_W-2*M)*0.17, (PAGE_W-2*M)*0.83]))
    fs += H2("5.3  Le bulletin de progression", "The progress report")
    fs += B("Le bulletin n'est pas un classement : c'est une <b>carte de route</b>. Il liste, par unité : la technique, la date d'acquisition, le palier atteint (E/C/D), la date du re-test éventuel, et une appréciation générale en une phrase (« Lecture des tiges solide ; retenues à consolider »). Signé par le titulaire ; remis en main propre ou par cahier de liaison.",
            "The report is not a ranking: it is a <b>roadmap</b>. It lists, per unit: the technique, the date acquired, the tier reached (E/C/D), the possible re-test date, and a one-sentence general comment ('Rod reading solid; carries to consolidate'). Signed by the teacher; handed over in person or via the liaison notebook.")
    fs += H2("5.4  Le certificat interne du centre", "The centre's internal certificate")
    fs += B("Le centre peut délivrer, en fin de niveau, un <b>certificat interne</b> : « Abacus Mental Math Center of Benin certifie que [Nom] a complété le Niveau N de la collection Abacus Mental Math. » Le certificat porte le logo du centre <b>uniquement si le centre en possède un</b> (l'auteur fournit le logo à la demande du centre) ; il ne porte aucune mention d'approbation, d'accréditation ou de reconnaissance par l'IBO, l'État, ou un éditeur tiers. Le certificat atteste un parcours, pas un niveau national.",
            "The centre may issue, at the end of the level, an <b>internal certificate</b>: 'Abacus Mental Math Center of Benin certifies that [Name] has completed Level N of the Abacus Mental Math collection.' The certificate bears the centre's logo <b>only if the centre owns one</b> (the author supplies the logo on the centre's request); it bears no mention of approval, accreditation or recognition by the IBO, the State, or any third-party publisher. The certificate attests a pathway, not a national grade.")
    fs.append(callout("Interdit : « conforme », « approuvé », « officiel », « accrédité », tout logo tiers, tout sceau d'État détourné. Autorisé : le nom du centre, le niveau complété, l'année, la signature du directeur.",
                      "Forbidden: 'conformant', 'approved', 'official', 'accredited', any third-party logo, any misused state seal. Allowed: the centre's name, the level completed, the year, the director's signature."))
    fs += H2("5.5  La cérémonie de fin d'année", "The end-of-year ceremony")
    fs += B("Une cérémonie sobre et joyeuse : mot du directeur, mot d'un élève par niveau, remise des certificats, photo de groupe, un verre de jus, fin à 18 h. Pas de classement public, pas de « meilleur élève » affiché, pas de compétition de discours. La cérémonie récompense le <b>parcours</b>, jamais la seule vitesse.",
            "A sober, joyful ceremony: word from the director, word from one pupil per level, certificates, group photo, a glass of juice, end at 6 pm. No public ranking, no 'best pupil' displayed, no speech contest. The ceremony rewards the <b>journey</b>, never mere speed.")
    return fs

# ============================================================ Part 6
def part6(lvl):
    fs = H1("Partie 6 — Rattachement aux programmes", "Part 6 — Alignment with the curricula")
    fs += B("La collection s'articule avec les programmes sans s'y soumettre : elle les prépare, les consolide et les illustre — mais sa progression est verrouillée et internationale. Cette partie liste les référentiels, leur statut, et la prudence requise.",
            "The collection articulates with the curricula without submitting to them: it prepares, consolidates and illustrates them — but its progression is locked and international. This part lists the frameworks, their status, and the required caution.")
    fs += H2("6.1  Les référentiels — statuts", "The frameworks — statuses")
    rows = [
        ("Bénin 2004–2021 (primaire &amp; 6e–4e)", "Vérifié / vérifié partiellement selon doc.", "« À réviser » dès la parution des programmes 2025-2026 S-11. 6e/5e/4e INIFRCF 2020 : « à vérifier » S-08/09/10."),
        ("NCERT Class 1–6 (équivalent « Oxford »)", "Vérifié (chapitres recoupés 2 sources min.)", "Mention « équivalent » sur chaque ligne N2–N7 ; le sommaire New Enjoying Mathematics (S-15) est « équivalent » faute de TOC public."),
        ("MYP (Middle Years Programme) — ouvrages de la collection S-13", "Vérifié (sommaires de l'auteur)", "Référence interne pour N7–N10 (MYP 1–4). Aucune approbation/affiliation IBO. Critères A–D cités comme repères, pas comme validation."),
        ("Réforme 2025-2026 (Plan International/GPE-WEZIZA)", "Vérifié (existence, extraits)", "« À réviser » dès publication ; la matrice d'alignement sera relue alors."),
        ("INFRE CI 2021 (S-01)", "Vérifié (9 extraits)", "Repères KG/N2 (équivalents BJ) ; ton pédagogique."),
    ]
    fs.append(table(["Référentiel · Framework", "Statut · Status", "Prudence · Caution"], rows, [(PAGE_W-2*M)*0.34, (PAGE_W-2*M)*0.28, (PAGE_W-2*M)*0.38], size="body-sm"))
    fs.append(Spacer(1, 4))
    fs += H2("6.2  Ce que la collection « doit » aux programmes", "What the collection owes to the curricula")
    fs += B("<b>Les notions</b> : chaque leçon de la collection rattache son contenu à une entrée de programme (columna « Programme » de la fiche de cours). <b>Les compétences</b> : les stratégies Lien maths (estimation, décomposition, vérification) sont adossées aux compétences « résoudre des problèmes » des référentiels — jamais à la magnitude des nombres (D-06). <b>Le lexique</b> : les termes du glossaire reprennent les termes officiels français du Bénin, avec traduction anglaise britannique.",
            "<b>Notions</b>: every lesson links its content to a curriculum entry (the 'Programme' column of the lesson card). <b>Competencies</b>: the Maths-link strategies (estimation, decomposition, verification) rest on the frameworks' problem-solving competencies — never on number magnitude (D-06). <b>Vocabulary</b>: the glossary takes the official French terms used in Bénin, with a British English translation.")
    fs += H2("6.3  Ce que la collection ne fait pas", "What the collection does not do")
    fs += B("Elle ne reproduit aucun extrait de programme ; elle ne se prévaut d'aucune homologation ; elle n'affiche aucun logo d'organisme tiers ; elle ne prépare à aucun examen spécifique — elle donne les automatismes dont <b>tous</b> les examens ont besoin. Elle ne promet pas non plus : l'évidence est dans les feuilles d'exercices, pas dans les slogans.",
            "It reproduces no curriculum extract; it claims no homologation; it displays no third-party logo; it prepares for no specific exam — it gives the automatic responses <b>every</b> exam needs. It also makes no promises: the evidence is in the exercise sheets, not in slogans.")
    fs += H2("6.4  La matrice d'alignement (synthèse)", "The alignment matrix (summary)")
    rows2 = [
        ("N1 KG", "CI (S-01, équivalent INFRE 2021) — « à réviser »", "—", "—"),
        ("N2 CP", "CI/CP 2005 (S-06) — « à réviser »", "NCERT Class 1–2 (S-16) — équivalent", "—"),
        ("N3 CE1", "CE1 2004/2008 (S-03) — « à réviser »", "NCERT Class 2–3 (S-16) — équivalent", "—"),
        ("N4 CE2", "CE2 2004 (S-02 partiel) — « à réviser »", "NCERT Class 3–4 (S-16) — équivalent", "—"),
        ("N5 CM1", "CM1 2004 (S-02) — « à réviser »", "NCERT Class 4–5 (S-16) — équivalent", "—"),
        ("N6 CM2", "CM2 2004 (S-04) — « à réviser »", "NCERT Class 5–6 (S-16) — équivalent", "—"),
        ("N7 6e", "6e INIFRCF 2020 (S-08) — « à vérifier »", "—", "MYP 1 (S-13)"),
        ("N8 5e", "5e INIFRCF 2020 (S-09) — « à vérifier / partiellement vérifié »", "—", "MYP 2 (S-13)"),
        ("N9 4e / 5e–4e", "4e INIFRCF 2020 (S-10) — « à vérifier »", "—", "MYP 3 (S-13)"),
        ("N10 4e", "4e INIFRCF 2020 (S-10) — « à vérifier »", "—", "MYP 4 (S-13)"),
    ]
    fs.append(table(["Niveau", "Bénin 2004–2021", "NCERT (équivalent « Oxford »)", "MYP"], rows2,
                    [(PAGE_W-2*M)*0.12, (PAGE_W-2*M)*0.37, (PAGE_W-2*M)*0.27, (PAGE_W-2*M)*0.24], size="body-sm"))
    fs.append(Spacer(1, 4))
    fs += H2("6.5  Le protocole « à réviser / à vérifier »", "The 'to be revised / to be verified' protocol")
    fs += B("Tout document « à vérifier » sera matériellement consulté (INIFRCF, bibliothèque) avant la réimpression des niveaux concernés ; toute matrice re-vérifiée mettra à jour la mention. Tout document « à réviser » (programmes 2025-2026) fera l'objet d'une note de mise à jour annexée aux réimpressions. Ce protocole est contractuel au sein de la collection : il interdit tout raccourci de communication commerciale.",
            "Every 'to be verified' document will be physically consulted (INIFRCF, library) before reprinting the concerned levels; every re-verified matrix will update the mention. Every 'to be revised' document (2025-2026 programmes) will generate an update note appended to reprints. This protocol is contractual within the collection: it forbids any shortcut in commercial communication.")
    return fs

# ============================================================ Part 7
def part7(lvl):
    fs = H1("Partie 7 — Questions fréquentes", "Part 7 — Frequently asked questions")
    qa = [
        ("Mon enfant est en Grade 7 et n'a jamais touché un abacus. Par où commencer ?",
         "My child is in Grade 7 and has never touched an abacus. Where do we start?",
         "Au Niveau 1. Le test de placement le confirme : des Grade 9 reprenant au Niveau 3, c'est fréquent — et sans honte. Ce qui compte, c'est le geste, pas le dossier.",
         "At Level 1. The placement test confirms it: Grade 9 re-entering at Level 3 is common — and shame-free. What matters is the gesture, not the file."),
        ("Combien de temps avant de voir des résultats ?",
         "How long before we see results?",
         "6 à 8 semaines pour les directs ; 3 mois pour les Petits Amis ; 6 mois pour les Grands Amis. La vitesse suit la sécurité.",
         "6 to 8 weeks for directs; 3 months for Small Friends; 6 months for Big Friends. Speed follows security."),
        ("Peut-on utiliser un abacus chinois ou japonais ?",
         "Can we use a Chinese or Japanese abacus?",
         "Oui, mais les dessins de la collection utilisent le soroban scolaire (1 bille ciel, 4 billes terre). Un suanpan chinois brouille le geste.",
         "Yes, but the collection's drawings use the school soroban (1 heaven bead, 4 earth beads). A Chinese suanpan confuses the gesture."),
        ("La méthode aide-t-elle en algèbre ?",
         "Does the method help with algebra?",
         "Oui : la manipulation des valeurs de tiges construit la numération de position sur laquelle repose toute l'algèbre. Les niveaux MYP 7–10 s'y appuient directement.",
         "Yes: manipulating rod values builds the place-value system that all algebra rests on. Levels MYP 7–10 lean on it directly."),
        ("Mon enfant pleure devant les Petits Amis. Que faire ?",
         "My child cries at Small Friends. What should I do?",
         "Arrêter, respirer, cinq gestes identiques main sur la sienne, puis arrêter. Si les larmes persistent, voir l'enseignant : une fiche de rattrapage existe. Jamais de passage en force.",
         "Stop, breathe, five identical gestures with your hand over theirs, then stop again. If tears persist, see the teacher: a catch-up sheet exists. Never push through tears."),
        ("Peut-on sauter les Petits Amis pour aller aux Grands ?",
         "Can we skip Small Friends and go straight to Big Friends?",
         "Non. La séquence est verrouillée : les Petits Amis automatisent le geste +5/−(5−d) que les Grands Amis réutilisent avec +10/−(10−d).",
         "No. The sequence is locked: Small Friends automate the +5/−(5−d) gesture that Big Friends reuse with +10/−(10−d)."),
        ("L'anzan est-il dangereux pour les yeux ?",
         "Is anzan dangerous for the eyes?",
         "Non : l'anzan entraîne la mémoire de travail, pas la vue. Les séances durent 10 minutes, yeux ouverts d'abord, fermés seulement si c'est confortable.",
         "No: anzan trains working memory, not vision. Sessions last 10 minutes, eyes open first, closed only when comfortable."),
        ("Que vaut un certificat du centre ?",
         "What is a centre certificate worth?",
         "Il atteste un parcours complété au centre — rien de plus, et c'est déjà quelque chose : une maîtrise structurée, rigoureuse et progressive du calcul mental.",
         "It attests a completed pathway at the centre — nothing more, and that is already something: a structured, rigorous, progressive mastery of mental arithmetic."),
        ("Faut-il interdire les calculatrices à la maison ?",
         "Should we ban calculators at home?",
         "Non, mais séquencez : abacus pour apprendre, calculatrice pour vérifier — jamais la calculatrice à la place de l'abacus.",
         "No, but sequence them: abacus for learning, calculator for checking — never the calculator instead of the abacus."),
        ("Que faire si l'école n'utilise pas d'abacus ?",
         "What if the school does not use an abacus?",
         "La collection est autonome : elle fonctionne en soutien scolaire, en club, ou avec l'accord de l'enseignant comme appui en classe. Elle complète, elle ne remplace pas.",
         "The collection is autonomous: it works as after-school support, as a club, or with the teacher's agreement as classroom support. It completes, it does not replace."),
        ("Mon enfant est haut potentiel : est-ce assez stimulant ?",
         "My child is gifted: is this stimulating enough?",
         "Le palier D, le Coin anzan, le tutorat réciproque et les concours internes sont conçus pour cela. L'accélération inter-niveaux est déconseillée ; la profondeur est encouragée.",
         "Tier D, the anzan corner, reciprocal tutoring and internal contests are built exactly for this. Acceleration across levels is discouraged; depth is promoted."),
        ("Mon enfant est en difficulté globale : est-ce trop dur ?",
         "My child struggles broadly: is this too hard?",
         "Commencez plus bas, plus lent, plus court — et célébrez chaque geste sécurisé. La première promesse de la méthode : chaque enfant sait poser 5 sur une tige. Le reste suit.",
         "Start lower, slower, shorter — and celebrate every secure gesture. The method's first promise: every child can set 5 on a rod. The rest follows."),
        ("Les compétitions stressent les enfants ?",
         "Do competitions stress children?",
         "Mal organisées, oui. Notre format : pas de classement public, pas de prix pour le seul vainqueur, des certificats pour le parcours ; les égalités se départagèrent au temps, sans drame.",
         "Badly run ones do. Our format: no public ranking, no prize for the sole winner, certificates for the journey; ties separated on time, without drama."),
        ("Peut-on travailler à la maison sans abacus ?",
         "Can we practise at home without an abacus?",
         "Oui pour réviser (lecture de dessins, jeux verbaux, cartes flash) mais jamais pour une technique nouvelle : les billes doivent être touchées d'abord.",
         "Yes for review (reading drawings, verbal games, flash cards) but never for a new technique: the beads must be touched first."),
        ("Que faire si le groupe avance plus vite que mon enfant ?",
         "What if the group moves faster than my child?",
         "Rien de spécial : les groupes de besoins existent pour cela. Parlez-en au titulaire — changer de groupe est la routine, jamais une sentence.",
         "Nothing special: the needs groups exist for this. Speak to the teacher — moving groups is routine, never a sentence."),
        ("Le centre demande des frais. Que couvrent-ils ?",
         "The centre charges fees. What do they cover?",
         "Les livres, les guides, le matériel, les certificats, l'assurance, la salle — et la méthode. Les livres se réutilisent entre fratries ; la méthode reste pour la vie.",
         "The books, the guides, the equipment, the certificates, the insurance, the room — and the method. Books are reused across siblings; the method lasts a lifetime."),
        ("Combien de temps dure le parcours complet N1 à N10 ?",
         "How long does the full N1 to N10 journey take?",
         "Dix années scolaires à raison d'un niveau par an, ou 6–7 ans intensifs à deux séances par semaine. La profondeur bat la vitesse — toujours.",
         "Ten school years at one level per year, or 6–7 intensive years with twice-weekly sessions. Depth beats speed — always."),
        ("Peut-on utiliser la collection pour un adulte ?",
         "Can adults use the collection?",
         "Absolument : les gestes sont neutres en âge ; les séances pour adultes vont plus vite et s'appuient sur le format compétition. Nombre de parents réapprennent avec leurs enfants — avec joie.",
         "Absolutely: the gestures are age-neutral; adult sessions run faster and lean on the competition format. Many parents relearn with their children — joyfully."),
        ("La méthode est-elle religieuse ou sectaire ?",
         "Is the method religious or sectarian?",
         "Non. C'est une pédagogie du nombre. Elle est utilisée dans l'école publique laïque comme dans l'école confessionnelle, dans plusieurs pays.",
         "No. It is a pedagogy of number. It is used in secular public schools and in faith-based schools alike, in several countries."),
        ("Comment suivre les progrès de mon enfant ?",
         "How do I track my child's progress?",
         "Via le bulletin de progression trois fois par an, la note du cahier de liaison du vendredi, les matinées portes ouvertes (premier samedi du trimestre) et la cérémonie de fin d'année.",
         "Via the progress report three times a year, the Friday liaison note, open-classroom mornings (first Saturday of each term) and the end-of-year ceremony."),
        ("Où trouver le programme complet ?",
         "Where can I find the full syllabus?",
         "Dans les dix manuels élève et leurs guides enseignant — chaque notion, chaque exercice, chaque corrigé. La collection est le programme de la méthode.",
         "In the ten student books and their teacher guides — every notion, every exercise, every key. The collection is the method's syllabus."),
        ("Que se passe-t-il si je déménage ?",
         "What happens if we move house?",
         "La collection voyage : les livres vous appartiennent. Tout centre suivant la méthode reprend exactement où vous en étiez — la progression est universelle.",
         "The collection travels: the books are yours. Any centre following the method resumes exactly where you left off — the progression is universal."),
        ("Une dernière question…",
         "One last question…",
         "Apportez-la au cahier de liaison du vendredi ou à la matinée portes ouvertes. Aucune question sur la méthode n'est jamais « trop petite ».",
         "Bring it to the Friday liaison notebook or the open-classroom morning. No question about the method is ever 'too small'."),
        ("Que coûtent les livres ?",
         "How much do the books cost?",
         "Les prix sont fixés par le centre (édition 2026) ; les livres se réutilisent d'une fratrie à l'autre — l'investissement est unique.",
         "Prices are set by the centre (2026 edition); books are reused across siblings — a one-off investment."),
        ("L'école publique peut-elle utiliser la méthode ?",
         "Can public schools use the method?",
         "Oui, avec l'accord du chef d'établissement : la collection est autonome et complète le programme officiel sans jamais s'y substituer.",
         "Yes, with the head teacher's agreement: the collection is autonomous and completes the official programme without replacing it."),
        ("Que se passe-t-il après le Niveau 10 ?",
         "What happens after Level 10?",
         "Le parcours continue : clubs de compétition, tutorat, et le passage vers le MYP 5 (hors collection, Grade 10) pour les élèves qui le souhaitent. Certains restent au centre comme tuteurs.",
         "The journey continues: competition clubs, tutoring, and the bridge to MYP 5 (outside the collection, Grade 10) for those who wish it. Some remain at the centre as tutors."),
        ("Comment forme-t-on les enseignants ?",
         "How are teachers trained?",
         "Session de 2 jours : démonstration du geste, pratique personnelle sur les 10 niveaux, observation mutuelle de séances, puis certification interne du centre.",
         "A 2-day session: gesture demonstration, personal practice across the 10 levels, mutual observation of sessions, then the centre's internal certification."),
        ("Que faire si un élève casse son abacus ?",
         "What if a pupil breaks their abacus?",
         "Pas de punition : armoire de rechange, signalement au vendredi, remplacement. Un abacus cassé est un accident, jamais une faute.",
         "No punishment: spare cupboard, Friday report, replacement. A broken abacus is an accident, never a fault."),
        ("La méthode convient-elle aux élèves malvoyants ?",
         "Is the method suitable for visually impaired pupils?",
         "Oui, avec des adaptations : tiges élargies ou texturées, verbalisation systématique renforcée, anzan adapté en modalité verbale. Parlez-en au centre : chaque adaptation se construit avec l'enfant.",
         "Yes, with adaptations: widened or textured rods, reinforced systematic verbalisation, anzan adapted to a verbal mode. Speak to the centre: every adaptation is built with the child."),
        ("Où trouver les affiches de la séquence ?",
         "Where can I find the sequence posters?",
         "Dans le pack du centre (fourni avec les livres) ou sur demande au centre : séquence de la collection, règles de la classe, calendrier de pratique.",
         "In the centre pack (supplied with the books) or on request from the centre: collection sequence, class rules, practice calendar."),
        ("L'abacus doit-il être en bois ?",
         "Does the abacus have to be wooden?",
         "Non : le geste compte, pas le matériau. Les modèles en plastique scolaire sont acceptés si les billes sont bien réglées ; le bois reste le plus agréable.",
         "No: the gesture matters, not the material. School plastic models are accepted if the beads are well adjusted; wood remains the most pleasant."),
        ("Que faire face à un parent sceptique ?",
         "What if a parent is sceptical?",
         "Invitez-le à la matinée portes ouvertes : dix minutes de pratique valent dix discours. Le scepticisme se dissout devant un enfant qui pose 46 et sourit.",
         "Invite them to the open-classroom morning: ten minutes of practice beat ten speeches. Scepticism dissolves in front of a child who sets 46 and smiles."),
        ("La méthode est-elle compatible avec Montessori ?",
         "Is the method compatible with Montessori?",
         "Oui, dans l'esprit : matériel sensoriel, progression individuelle, erreur constructive. Les deux pédagogies se complètent admirablement — la collection apporte l'exigence du geste et du rythme.",
         "Yes, in spirit: sensory materials, individual progression, constructive error. The two pedagogies complement each other beautifully — the collection brings the rigour of gesture and rhythm."),
    ]
    for i, (q_fr, q_en, a_fr, a_en) in enumerate(qa, 1):
        fs.append(P(f"<b>{i}. {q_fr}</b>", "body-sm"))
        fs.append(P(f"<font size=8 color='#6E6E60'><i>{q_en}</i></font>", "body-sm"))
        fs.append(P(f"FR — {a_fr}", "body-sm"))
        fs.append(P(f"<font size=8 color='#6E6E60'><i>EN — {a_en}</i></font>", "body-sm"))
        fs.append(Spacer(1, 2))
    return fs

# ============================================================ Part 8 — Annexes
def part8(lvl):
    fs = H1("Annexes", "Annexes")
    fs += H2("A — Le chronomètre d'une leçon modèle (40 minutes)", "A — The stopwatch of a model lesson (40 minutes)")
    script = [
        ("0:00–2:00", "Silence, posture, date, objectif lu par un élève, trois respirations, calcul oral de révision (leçon précédente). · Silence, posture, date, goal read by a pupil, three breaths, oral revision sum (previous lesson)."),
        ("2:00–4:00", "« D'abord Touche » : l'enseignant pose l'abacus, montre LE geste du jour, 3 démonstrations lentes. · 'First Touch it': the teacher sets the abacus, shows TODAY'S gesture, 3 slow demonstrations."),
        ("4:00–10:00", "« Maintenant vous » : chaque élève pose et verbalise ; le titulaire circule, corrige les prises de doigts, jamais les résultats. · 'Now you': every pupil sets and verbalises; the teacher circulates, corrects finger grip, never the answers."),
        ("10:00–16:00", "« Vois » : lecture collective de deux dessins AVANT/APRÈS ; 2 élèves expliquent quelle bille a bougé et pourquoi. · 'See it': whole-class reading of two BEFORE/AFTER drawings; 2 pupils explain which bead moved and why."),
        ("16:00–33:00", "« Calcule » : palier E (5 min), palier C (12 min) ; palier D en atelier pour les rapides ; tuteurs en place. · 'Solve it': tier E (5 min), tier C (12 min); tier D as a workshop for the fast finishers; tutors in position."),
        ("33:00–37:00", "Bilan : correction collective de 3 items au tableau ; « l'erreur du jour » nommée et transformée. · Wrap-up: whole-class correction of 3 items at the board; 'error of the day' named and transformed."),
        ("37:00–40:00", "« Je peux… » ×3 ; consigne du jour (10 min de pratique à la maison) ; rangement ; cahier fermé. · 'I can…' ×3; daily instruction (10 minutes of practice at home); tidying; books closed."),
    ]
    fs.append(table(["Temps · Time", "Contenu · Content"], script, [(PAGE_W-2*M)*0.14, (PAGE_W-2*M)*0.86]))
    fs.append(Spacer(1, 6))
    fs += H2("B — Fiche d'observation d'une séance (grille de visite)", "B — Observation sheet of a session (visit grid)")
    fs += B("Pour le directeur, le formateur ou le pair visiteur. 20 items, cocher Oui/Non, commentaire libre en bas. Aucun item « résultats » — on visite la <b>mise en œuvre</b>, jamais les notes.",
            "For the director, trainer or visiting peer. 20 items, tick Yes/No, free comment at the bottom. No 'results' item — we observe the <b>implementation</b>, never the marks.")
    items = [
        "Les élèves sont installés avant que l'enseignant parle · Pupils are seated before the teacher speaks",
        "Le rituel d'ouverture est complet (silence, date, objectif, respirations) · The opening ritual is complete",
        "Le geste du jour est démontré lentement, 3 fois · Today's gesture is demonstrated slowly, 3 times",
        "Chaque élève verbalise au moins une fois · Every pupil verbalises at least once",
        "Les dessins AVANT/APRÈS sont lus collectivement · The BEFORE/AFTER drawings are read collectively",
        "Le palier E est sécurisé avant le palier C · Tier E is secure before tier C",
        "Le palier D est proposé, jamais imposé · Tier D is offered, never imposed",
        "L'erreur est nommée sans jugement · Error is named without judgement",
        "Les tuteurs sont en place aux groupes Fragile · Tutors are in position in Fragile groups",
        "Le chronomètre n'est utilisé qu'en fin de palier · The timer is only used at the end of a tier",
        "La trace écrite (cahier) est visible et complète · Written work is visible and complete",
        "La séance respecte l'ordre Calculer après Voir · The session keeps See it before Solve it",
        "Les consignes sont données dans les deux langues · Instructions are given in both languages",
        "L'affichage de la séquence est présent et lisible · The sequence display is present and legible",
        "Le matériel est complet (abacus, ardoises, chrono) · Equipment is complete (abacus, slates, timer)",
        "La clôture inclut les « Je peux… » · The close includes the 'I can…'",
        "La consigne de pratique maison est donnée · The home-practice instruction is given",
        "Les élèves rangent leur matériel correctement · Pupils tidy their equipment properly",
        "Le titulaire note les points à retravailler demain · The teacher notes what to rework tomorrow",
        "L'ambiance est calme et joyeuse · The atmosphere is calm and joyful",
    ]
    for i, it in enumerate(items, 1):
        fs.append(P(f"☐ {i:02d} — {it}", "body-sm"))
    fs.append(P("Qualité dominante observée · Dominant observed quality : _________________________<br/>Un point à consolider · One point to consolidate : ____________________<br/>Signature · Signature : ______________________  Date : ____ / ____ / 20____", "body-sm"))
    fs.append(Spacer(1, 6))
    fs += H2("C — Glossaire bilingue de la collection", "C — The collection’s bilingual glossary")
    gloss = [
        ("Abacus", "boulier ; instrument de calcul à tiges et billes · bead-and-rod calculating frame"),
        ("Anzan", "calcul mental sur abacus imaginé · calculation on an imagined abacus"),
        ("Bille ciel", "heaven bead (value 5) · la bille valant 5 · the bead worth 5"),
        ("Bille terre", "earth bead (value 1) · la bille valant 1 · the bead worth 1"),
        ("Palier", "tier (E/C/D) · niveau d'exigence d'une série · series difficulty level"),
        ("Échauffement (E)", "Warm-up (E) · palier d'entrée · entry tier"),
        ("Entraînement (C)", "Core (C) · palier d'automatisation · automatisation tier"),
        ("Défi (D)", "Challenge (D) · palier d'approfondissement · depth tier"),
        ("Petits Amis", "Small Friends · amis de 5 · friends of 5"),
        ("Grands Amis", "Big Friends · amis de 10 · friends of 10"),
        ("Amis mixtes", "Mixed Friends · combinaison amis de 5 et de 10 · friends of 5 and 10 combined"),
        ("Tige", "rod · barre verticale portant les billes · vertical bar carrying the beads"),
        ("Barre (Reckoning bar)", "reckoning bar · barre horizontale séparant billes ciel et terre · horizontal bar dividing heaven and earth beads"),
        ("Direct", "direct move · geste sans regroupement · gesture without regrouping"),
        ("Retenue", "carry · passage à la tige suivante · passage to the next rod"),
        ("Emprunt", "borrow · prise dans la tige de gauche · taking from the left rod"),
        ("Lien maths", "Maths link · stratégie du programme adossée à l'abacus · programme strategy linked to the abacus"),
        ("Touche d'abord", "Touch first · étape manu-elle de la séance · the hands-on stage of the session"),
        ("Vois ensuite", "See it next · étape de verbalisation/lecture · the verbalisation/reading stage"),
        ("Calcule ensuite", "Solve it next · étape de résolution autonome · the autonomous solving stage"),
        ("Fiche de rattrapage", "catch-up sheet · fiche de renforcement ciblé · targeted reinforcement sheet"),
        ("Suivi de classe", "class tracker · tableau d'acquisition par élève et unité · acquisition grid per pupil and unit"),
        ("Test de placement", "placement test · test d'entrée dans la collection · entry test into the collection"),
        ("Épreuve blanche", "mock exam · épreuve d'entraînement en conditions réelles · exam under real conditions"),
        ("Notion", "notion · élément de programme rataché à une leçon · curriculum element linked to a lesson"),
        ("Révision générale", "general revision · parcours complet de fin de niveau · full-level review"),
        ("Révision ciblée", "targeted revision · parcours des points fragiles uniquement · weak points only"),
        ("Séquence", "sequence · ordre verrouillé des leçons · locked order of the lessons"),
        ("Geste", "gesture · mouvement élémentaire des doigts · elementary finger movement"),
        ("Verbalisation", "verbalisation · dire à voix haute ce que la main fait · saying aloud what the hand does"),
        ("Mémoire des mains", "hand memory · mémoire procédurale des gestes · procedural memory of gestures"),
        ("Visualisation", "visualisation · image mentale de la tige · mental image of the rod"),
    ]
    rows = [(a, b) for a, b in gloss]
    fs.append(table(["Terme · Term", "Définition · Definition"], rows, [(PAGE_W-2*M)*0.30, (PAGE_W-2*M)*0.70], size="body-sm"))
    fs.append(Spacer(1, 6))
    fs += H2("D — Sources et licence", "D — Sources and licence")
    src = [
        ("S-01", "INFRE-DEP / Éditions TUNDE — Guide de l'enseignant Mathématiques CI (2021)", "Vérifié"),
        ("S-02", "INFRE / DEP — Manuel de Mathématique CM1 (2004, ISBN 99919-42-39-4)", "Vérifié partiellement"),
        ("S-03", "INFRE — Manuel de math CE1 (2008)", "Référencé"),
        ("S-04", "INFRE — Manuel Mathématiques CM2 (2004)", "Référencé"),
        ("S-05", "INFRE — Cahier d'activités Maths CP (2022/2024)", "Référencé"),
        ("S-06", "INFRE-DEP — Programmes d'études CI–CP (2005, cité 2013)", "Vérifié (existence)"),
        ("S-07", "INFRE / GIZ — Rapport enseignant en didactique des mathématiques (2013)", "Vérifié"),
        ("S-08", "MESTFP / INIFRCF — Guide Mathématiques 6ème (oct. 2020)", "À vérifier"),
        ("S-09", "INIFRCF — Guide Mathématiques 5ème (2020)", "À vérifier / partiellement vérifié"),
        ("S-10", "INIFRCF / MESTFP — Programme 4ème (2020, présumé)", "À vérifier"),
        ("S-11", "Plan International / GPE-WEZIZA — Document programme (oct. 2024)", "Vérifié (existence)"),
        ("S-13", "MYP Mathematics 1–5 — Student Coursebook (ouvrages de l'auteur, 2026)", "Vérifié"),
        ("S-14", "IBO — Middle Years Programme : Mathematics framework (2020)", "Vérifié partiellement"),
        ("S-15", "Oxford University Press — New Enjoying Mathematics Class 1–6 (2023–24)", "Équivalent (sommaire non public)"),
        ("S-16", "NCERT — Mathematics / Math-Magic Class 1–6 (2005–2024)", "Vérifié (recoupé 2 sources)"),
        ("S-17", "INFRE — Outils d'apprentissage (« Donimos »)", "Vérifié (méthode, pas contenu)"),
        ("S-18", "INFRE/INIFRCF — Guide 6e SPCT 2013 (discipline exclue)", "Vérifié (exclu)"),
    ]
    fs.append(table(["#", "Document", "Statut · Status"], src, [(PAGE_W-2*M)*0.07, (PAGE_W-2*M)*0.71, (PAGE_W-2*M)*0.22], size="body-sm"))
    fs.append(Spacer(1, 4))
    fs += B("Licence — aucun texte des référentiels n'est reproduit dans la collection ; seules les listes de notions et les progressions servent au rattachement. Toutes les illustrations, tous les exercices et toutes les formulations sont originaux, écrits pour la collection. Utilisation dans une autre œuvre : interdite sans accord écrit.",
            "Licence — no text from the frameworks is reproduced in the collection; only notion lists and sequencing inform the alignment. All illustrations, exercises and wordings are original, written for the collection. Use in another work: forbidden without written agreement.")
    fs += H2("E — Ressources de la collection", "E — The collection’s resources")
    fs += B("1. Les dix manuels élève (pages, exercices, IDs E/C/D). 2. Les dix guides enseignant (corrigés intégraux, suivi de classe, épreuves blanches). 3. Le présent guide méthodologique. 4. Le générateur de sujets de compétition (CLI : N{n} --count --seed). 5. Les fiches de découpe et le glossaire (en fin de chaque manuel). 6. Les affiches de la séquence (fournies sur demande, fichier inclus dans le pack).",
            "1. The ten student books. 2. The ten teacher guides (complete keys, class tracking, mock exams). 3. This methodology guide. 4. The competition topic generator (CLI: N{n} --count --seed). 5. The cut-out cards and glossary (at the end of each book). 6. The sequence posters (supplied on request, file included in the pack).")
    fs += H2("F — Colophon", "F — Colophon")
    fs += B("Collection <b>Abacus Mental Math</b> — Édition 2026. Auteur : Moukoddim SADIKOU, Mathematics and abacus Teacher. Éditeur : Abacus Mental Math Center of Benin. Composition : ReportLab (Python) ; identité : Charte graphique de la collection ; moteur d'exercices vérifiés par simulation tige par tige (Petits/Grands Amis) ; illustrations : originales (format SVG, échelle vectorielle). Typographies : Sans-Bold (titrages), Serif (texte), Mono (IDs et codes). Relecture : l'auteur ; BAT : impression interne du centre.",
            "Collection <b>Abacus Mental Math</b> — 2026 edition. Author: Moukoddim SADIKOU, Mathematics and abacus Teacher. Publisher: Abacus Mental Math Center of Benin. Typesetting: ReportLab (Python); identity: the collection's graphic charter; exercise engine verified by rod-by-rod simulation (Small/Big Friends); illustrations: original (SVG format, vector scale). Typefaces: Sans-Bold (display), Serif (text), Mono (IDs and codes). Proofreading: the author; press check: the centre's internal print.")
    fs += H2("G — Modèle de certificat interne (texte à personnaliser)", "G — Internal certificate template (text to personalise)")
    cert_fr = "ABACUS MENTAL MATH CENTER OF BENIN — CERTIFICAT · Ce certificat atteste que [Nom Prénom], né(e) le [date], à [lieu], a complété le Niveau [N] de la collection <b>Abacus Mental Math</b> (année [AAAA–AAAA]). Parcours : test de placement, [X] unités validées, test de fin de livre, épreuve blanche officielle. Signature du directeur et cachet du centre. Ce certificat atteste un parcours de calcul mental au centre ; il ne constitue ni un diplôme d'État, ni un diplôme de l'IBO, ni une certification professionnelle."
    cert_en = "ABACUS MENTAL MATH CENTER OF BENIN — CERTIFICATE · This certificate attests that [Full name], born on [date], in [place], has completed Level [N] of the <b>Abacus Mental Math</b> collection (year [YYYY–YYYY]). Pathway: placement test, [X] units validated, end-of-book test, official mock exam. Director's signature and centre stamp. This certificate attests a mental-maths pathway at the centre; it is neither a State diploma, nor an IBO diploma, nor a professional certification."
    fs.append(colored_box([P(cert_fr, "body-sm"), P(f"<font size=8 color='#6E6E60'><i>{cert_en}</i></font>", "body-sm")], HexColor("#FFF9E6"), HexColor("#C9A227"), PAGE_W-2*M, radius=10))
    fs.append(Spacer(1, 4))
    fs += B("Options : bordure dorée ; logo DU CENTRE uniquement (jamais celui de l'auteur ni d'un organisme tiers) ; édition à l'unité pour la cérémonie.",
            "Options: golden border; THE CENTRE'S logo only (never the author's nor a third party's); single-copy printing for the ceremony.")
    fs += H2("H — Lettre de présentation aux inspecteurs", "H — Presentation letter to inspectors")
    fs += B("<b>FR</b> — Inspecteur, Madame, Monsieur : la collection Abacus Mental Math est une œuvre pédagogique originale de Moukoddim SADIKOU (Abacus Mental Math Center of Benin), dédiée au calcul mental sur abacus. Elle comprend dix manuels élève (≥ 250 pages ; Niveau 1 ≥ 180), dix guides enseignant (≥ 100 pages), le présent guide méthodologique et un générateur de sujets de compétition. Les référentiels béninois 2004–2021 y sont cités comme repères d'alignement uniquement ; les mentions « à réviser » (réforme 2025-2026) et « à vérifier » (6e/5e/4e INIFRCF 2020) y sont explicitement appliquées. Aucun texte officiel n'y est reproduit. La collection ne se prévaut d'aucune homologation. IDs d'exercices, corrigés vérifiés par script, British English : l'ensemble est livré clé en main. — Contact : via le centre (aucune adresse électronique dans les documents imprimés).",
            "<b>EN</b> — Inspector, Madam, Sir: the Abacus Mental Math collection is an original pedagogical work by Moukoddim SADIKOU (Abacus Mental Math Center of Benin), dedicated to mental arithmetic on the abacus. It comprises ten student books (≥ 250 pages; Level 1 ≥ 180), ten teacher guides (≥ 100 pages), this methodology guide and a competition topic generator. The Bénin 2004–2021 frameworks are cited as alignment anchors only; the mentions 'to be revised' (2025-2026 reform) and 'to be verified' (INIFRCF 2020 6e/5e/4e) are explicitly applied. No official text is reproduced. The collection claims no homologation. Exercise IDs, script-verified keys, British English: the whole is delivered turnkey. — Contact: via the centre (no e-mail address in printed documents).")
    return fs

# ============================================================ assembly
def build():
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../output/guide-methodologique")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "Abacus-Mental-Math-Methodology-Guide.pdf")
    tmp_out = out + ".tmp"
    doc = TOCDoc(tmp_out, title="Abacus Mental Math — Guide méthodologique général")
    cover_tpl = PageTemplate(id="cover", frames=[Frame(0,0,PAGE_W,PAGE_H,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)], onPage=cover_painter(PSEUDO, kind="method"))
    body_tpl = docgen.make_body_template(doc, "Guide méthodologique général · General Methodology Guide", "", PURPLE, "Abacus Mental Math — Guide méthodologique général")
    back_tpl = PageTemplate(id="backplain", frames=[Frame(0,0,PAGE_W,PAGE_H,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)], onPage=back_cover_painter(PSEUDO, kind="method"))
    doc.addPageTemplates([cover_tpl, body_tpl, back_tpl])
    from reportlab.platypus.tableofcontents import TableOfContents
    toc = TableOfContents()
    toc.levelStyles = [ParagraphStyle("m1", fontName="Sans-Bold", fontSize=10.5, leading=19, textColor=INK, leftIndent=6)]
    story = []
    story.append(NextPageTemplate("cover")); story.append(Spacer(1,1)); story.append(PageBreak())
    story.append(NextPageTemplate("body"))
    story += mentions(PSEUDO); story.append(PageBreak())
    story += before_word(PSEUDO); story.append(PageBreak())
    story += how_to_read(PSEUDO); story.append(PageBreak())
    story += [P('<font size=17 color="#22303A"><b>Sommaire · Contents</b></font>'), Spacer(1, 6), toc, PageBreak()]
    story += part1(PSEUDO);  story += part1d(PSEUDO); story.append(PageBreak())
    story += part1c(PSEUDO); story.append(PageBreak())
    story += part2(PSEUDO);  story += part2b(PSEUDO); story += part2c(PSEUDO); story.append(PageBreak())
    story += part3(PSEUDO);  story += part3c(PSEUDO); story += part3d(PSEUDO); story.append(PageBreak())
    story += part4(PSEUDO);  story += part4c(PSEUDO); story += part4d(PSEUDO); story.append(PageBreak())
    story += part5(PSEUDO);  story += part5c(PSEUDO); story += part5d(PSEUDO); story += part5e(PSEUDO); story.append(PageBreak())
    story += part6(PSEUDO);  story += part6c(PSEUDO); story.append(PageBreak())
    story += part7(PSEUDO);  story.append(PageBreak())
    story += part8(PSEUDO); story += part8_extra(PSEUDO)
    story.append(NextPageTemplate("backplain")); story.append(Spacer(1,1))
    doc.multiBuild(story)
    os.replace(tmp_out, out)
    from pypdf import PdfReader
    pages = len(PdfReader(out).pages)
    with open(os.path.join(out_dir, "manifest.json"), "w") as f:
        json.dump({"fichier": os.path.basename(out), "pages": pages}, f, ensure_ascii=False, indent=1)
    print(f"Guide méthodologique : {pages} pages (cible 40–60)")


# ============================================================ extra sections (appended, wired below)
def part2c(lvl):
    fs = []
    fs += H2("2.9  Cas concret — un élève bloqué aux Grands Amis depuis quatre semaines", "2.9  Case study — a pupil stuck on Big Friends for four weeks")
    fs += B("<b>Situation.</b> Mireille, Grade 4, réussit tous les paliers directs et Petits Amis à 100 % ; aux Grands Amis, elle plafonne à 40 % sur le palier C. Elle « oublie » la retenue une fois sur deux.",
            "<b>Situation.</b> Mireille, Grade 4, passes all direct and Small Friends tiers at 100%; on Big Friends, she caps at 40% on tier C. She 'forgets' the carry once in two.")
    fs += B("<b>Diagnostic (10 minutes).</b> On lui fait poser 8+6 sur l'abacus en verbalisant. Elle dit « +10 », descend 1 bille terre sur la tige des dizaines… puis remonte <b>2</b> billes terre sur la tige des unités au lieu de 4. Le reste est juste. L'erreur n'est pas la retenue : c'est le complément 10−d = 4 → elle calcule 10−6 en comptant « 6,5,4… » — trois secondes de trop, la main repart vers les unités sans avoir fini. Complément mal automatisé.",
            "<b>Diagnosis (10 minutes).</b> She is asked to set 8+6 on the abacus, verbalising. She says '+10', brings one earth bead down on the tens rod… then moves <b>2</b> earth beads up on the ones rod instead of 4. The rest is right. The error is not the carry: it is the complement 10−d = 4 — she computes 10−6 by counting '6, 5, 4…' — three seconds too long, the hand jumps back to the ones before finishing. Complement poorly automatised.")
    fs += B("<b>Intervention (3 séances de 10 minutes).</b> ① Cartes flash « 10−d » (d de 1 à 9) avant chaque séance, 60 secondes chrono. ② Série de 8 calculs (10−6, 10−7, 10−8…) verbalisée geste par geste. ③ Anzan yeux ouverts sur le seul complément ; yeux fermés seulement si 8/8. ④ Re-test du palier C au vendredi suivant : 7/7.",
            "<b>Intervention (3 × 10-minute sessions).</b> ① '10−d' flash cards (d from 1 to 9) before every session, 60-second timer. ② A series of 8 sums (10−6, 10−7, 10−8…) verbalising gesture by gesture. ③ Eyes-open anzan on the complement alone; eyes closed only at 8/8. ④ Re-test of tier C the following Friday: 7/7.")
    fs += B("<b>Leçon pour le titulaire.</b> Devant une erreur qui « ressemble » à une retenue, chercher le complément. La plupart des « erreurs de retenue » sont des erreurs de soustraction déguisées. Le diagnostic compte plus que le remède — et il tient en dix minutes.",
            "<b>Lesson for the teacher.</b> Faced with an error that 'looks like' a carry, look for the complement. Most 'carry errors' are disguised subtraction errors. The diagnosis matters more than the cure — and it fits into ten minutes.")
    fs.append(Spacer(1, 4))
    fs += H2("2.10  Tableau de bord du centre — sans classement", "2.10  The centre's dashboard — without ranking")
    fs += B("Quatre indicateurs mensuels, par niveau, affichés en salle des professeurs. Aucun nom d'élève n'y figure ; aucune compétition entre classes.",
            "Four monthly indicators, per level, displayed in the staff room. No pupil names appear; no competition between classes.")
    rows = [
        ("Taux de palier C ≥ 80 % (par unité)", "Objectif : 100 % des élèves de chaque unité", "Mesure la sécurité des gestes · Measures gesture security"),
        ("% de fiches de rattrapage clôturées en ≤ 14 jours", "Objectif : ≥ 85 %", "Mesure la réactivité de la remédiation · Measures remediation responsiveness"),
        ("% d'élèves présents à la pratique des 10 min/jour", "Objectif : ≥ 90 %", "Mesure la régularité, moteur de la méthode · Measures regularity, the engine of the method"),
        ("Nombre de séances anzan réalisées (n≥6)", "Objectif : ≥ 6 par mois et par groupe", "Mesure la pratique de visualisation · Measures visualisation practice"),
    ]
    fs.append(table(["Indicateur · Indicator", "Objectif · Target", "Ce que ça mesure · What it measures"], rows,
                    [(PAGE_W-2*M)*0.42, (PAGE_W-2*M)*0.26, (PAGE_W-2*M)*0.32]))
    fs += B("Lecture : si le premier indicateur chute, c'est la technique ; si le deuxième chute, c'est l'organisation ; si le troisième chute, c'est la culture. On ne corrige que le troisième avec des discours — les deux autres exigent des heures et des gestes.",
            "Reading: if the first indicator falls, it is the technique; if the second falls, it is organisation; if the third falls, it is culture. Only the third is fixed with speeches — the other two require hours and gestures.")
    fs.append(Spacer(1, 4))
    fs += H2("2.11  Les dix erreurs les plus fréquentes — et leur remède", "2.11  The ten most common errors — and their cure")
    rows2 = [
        ("Pouce et index inversés (pouce descend, index monte)", "Repositionner la main 1 min avant chaque séance ; affiche « pouce monte, index descend »"),
        ("L'élève compte les billes au lieu de lire les valeurs", "Lecture à voix haute de la tige, geste du doigt de droite à gauche"),
        ("Bille ciel poussée deux fois (déjà là)", "« La bille ciel est-elle déjà là ? » — rituel verbal avant chaque +5"),
        ("Complément 5−d ou 10−d mal automatisé", "Cartes flash quotidiennes ; 60 secondes avant la séance"),
        ("La tige des unités lue avant celle des dizaines", "Pointer les unités d'abord ; lire à voix haute « unités… dizaines… »"),
        ("La retenue oubliée après +10", "Écrire d'abord (10−d = …) avant de poser la dizaine"),
        ("L'élève pose le résultat sans vérifier", "Vérification par l'opération inverse systématique (renversement)"),
        ("Le zéro laissé « en l'air » (bille non descendue)", "Baseline check à chaque clôture : « montre-moi zéro »"),
        ("Anzan tenté avant abacus sécurisé", "Retour obligatoire à l'abacus ; yeux fermés seulement à 8/8"),
        ("Vitesse avant justesse (le chronomètre trop tôt)", "Le chrono n'entre qu'après 100 % sur E ; 80 % sur C"),
    ]
    fs.append(table(["Erreur fréquente · Common error", "Remède · Cure"], rows2,
                    [(PAGE_W-2*M)*0.52, (PAGE_W-2*M)*0.48]))
    return fs

def part3c(lvl):
    fs = []
    fs += H2("3.4  Lire un ID d'exercice", "3.4  Reading an exercise ID")
    fs += B("Chaque exercice porte un identifiant unique : <font face='Mono' size=8>N{niveau}-U{unité}-L{leçon}-{palier}{numéro}</font> (ou <font face='Mono' size=8>N{niveau}-EB{n}-{numéro}</font> pour les épreuves blanches, <font face='Mono' size=8>N{niveau}-G{numéro}</font> pour la révision générale). Exemples décortiqués :",
            "Every exercise carries a unique identifier: <font face='Mono' size=8>N{level}-U{unit}-L{lesson}-{tier}{number}</font> (or <font face='Mono' size=8>N{level}-EB{n}-{number}</font> for mock exams, <font face='Mono' size=8>N{level}-G{number}</font> for the general revision). Worked examples:")
    rows = [
        ("N04-U03-L02-E05", "Niveau 4 · Unité 3 · Leçon 2 · Échauffement n°5", "Level 4 · Unit 3 · Lesson 2 · Warm-up #5"),
        ("N04-U03-L02-C07", "Niveau 4 · Unité 3 · Leçon 2 · Entraînement n°7", "Level 4 · Unit 3 · Lesson 2 · Core #7"),
        ("N04-U03-L02-D03", "Niveau 4 · Unité 3 · Leçon 2 · Défi n°3", "Level 4 · Unit 3 · Lesson 2 · Challenge #3"),
        ("N06-U02-AN04", "Niveau 6 · Unité 2 · Anzan n°4", "Level 6 · Unit 2 · Anzan #4"),
        ("N01-EB2-17", "Niveau 1 · Épreuve blanche 2 · item 17", "Level 1 · Mock exam 2 · item 17"),
        ("N08-G101", "Niveau 8 · Révision générale · item 101", "Level 8 · General revision · item 101"),
    ]
    fs.append(table(["ID", "Lecture FR", "Reading EN"], rows, [(PAGE_W-2*M)*0.26, (PAGE_W-2*M)*0.37, (PAGE_W-2*M)*0.37]))
    fs += B("Le palier est repéré par la lettre : E = Échauffement/Warm-up (40 %), C = Entraînement/Core (40 %), D = Défi/Challenge (20 %). Les IDs finissant par 3, 6 ou 9 sont imprimés corrigés dans le manuel élève (règle du 1 sur 3) ; les autres sont corrigés dans le guide enseignant.",
            "The tier is flagged by the letter: E = Warm-up (40%), C = Core (40%), D = Challenge (20%). IDs ending in 3, 6 or 9 are printed with key in the student book (one-in-three rule); the others are keyed in the teacher guide.")
    fs.append(Spacer(1, 4))
    fs += H2("3.5  Les deux langues de la collection", "3.5  The collection’s two languages")
    fs += B("Chaque contenu est bilingue <b>français d'abord, anglais britannique ensuite</b> — jamais l'un à la place de l'autre. Pourquoi les deux ? Parce que la collection préparatoire béninois se lit en français, et que le monde des concours et des certifications se lit en anglais. L'enfant qui sait dire « la bille ciel est descendue » et <i>“the heaven bead is down”</i> possède le vocabulaire dans les deux mondes. L'anglais utilisé est l'anglais britannique : « practice », « programme », « centre », « cheque » — pas l'anglais américain.",
            "Every piece of content is bilingual <b>French first, British English second</b> — never one instead of the other. Why both? Because the Bénin preparatory track is read in French, and the world of contests and certifications is read in English. A child who can say 'la bille ciel est descendue' and <i>'the heaven bead is down'</i> owns the vocabulary in both worlds. The English used is British English: 'practice', 'programme', 'centre', 'cheque' — not American English.")
    return fs

def part4c(lvl):
    fs = []
    fs += H2("4.7  Le club d'après-midi type — 12 séances", "4.7  The model after-school club — 12 sessions")
    fs += B("Un club de 90 minutes par semaine (Grade 5 / CM2), 12 séances sur le trimestre, 12 élèves + 1 adulte. Chaque séance = rituel d'ouverture (5′), ateliers tournants (60′), bilan collectif (15′), goûter et rangement (10′).",
            "A club of 90 minutes per week (Grade 5 / CM2), 12 sessions per term, 12 pupils + 1 adult. Each session = opening ritual (5′), rotating workshops (60′), whole-group wrap-up (15′), snack and tidying (10′).")
    rows = [
        ("1", "Diagnostic ludique : qui fait quoi, qui sait quoi ? Jeux de cartes amis de 5. · Playful diagnostic: who does what, who knows what? Friends-of-5 card games."),
        ("2", "Directs géants (gommettes sur tiges dessinées au sol) · Giant directs (stickers on floor-drawn rods)"),
        ("3", "Petits Amis en duo : le « 5-machine » — un tire une carte, l'autre pose · Small Friends in pairs: the '5-machine' — one draws, the other sets"),
        ("4", "Atelier dessins : dessiner AVANT/APRÈS une retenue, l'expliquer au groupe · Drawing workshop: sketch BEFORE/AFTER a carry, explain to the group"),
        ("5", "Grands Amis, 1re rencontre : la banque des 10 (échange 10 unités ↔ 1 dizaine) · Big Friends, first meeting: Bank of 10 (10 ones ↔ 1 ten)"),
        ("6", "Circuit chronométré : 10 calculs directs au tableau (équipe A contre équipe B) · Timed circuit: 10 direct sums at the board (team A vs team B)"),
        ("7", "Petits Amis + Grands Amis : la chaîne complète sur 2 tiges · Small + Big Friends: the complete chain on 2 rods"),
        ("8", "Atelier ardoise : « 3 calculs, 3 stratégies » — estimation, calcul, vérification · Slate workshop: '3 sums, 3 strategies' — estimate, compute, check"),
        ("9", "Anzan yeux ouverts : 3 nombres, un total, sans toucher l'abacus · Anzan eyes open: 3 numbers, one total, no abacus touched"),
        ("10", "Révision mystère : 10 énigmes de calcul mental (mode « détective ») · Mystery revision: 10 mental-maths riddles ('detective' mode)"),
        ("11", "Pré-épreuve blanche : 10 minutes, conditions réelles, correction collective · Pre-mock: 10 minutes, real conditions, whole-class correction"),
        ("12", "Fête des 12 : diplômes du club, photo, goûter, bilan en cercle · 12's party: club diplomas, photo, snack, circle review"),
    ]
    fs.append(table(["Séance · Session", "Contenu · Content"], rows, [(PAGE_W-2*M)*0.10, (PAGE_W-2*M)*0.90]))
    fs += B("Coût : matériel de la collection + ardoises + cartes flash (≈ 15 000 FCFA) ; aucun autre achat nécessaire. Le club nourrit la classe : les clubs les plus actifs affichent les meilleures réussites de palier C.",
            "Cost: collection equipment + slates + flash cards (≈ 15,000 FCFA); no other purchase needed. The club feeds the class: the most active clubs show the best tier-C results.")
    return fs

def part5c(lvl):
    fs = []
    fs += H2("5.6  L'entretien de progrès trimestriel — script de 5 minutes", "5.6  The termly progress conversation — a 5-minute script")
    fs += B("Un entretien individuel de 5 minutes, une fois par trimestre, avec chaque élève. Script bilingue ; cocher les cases ; noter la date. Jamais de comparaison entre élèves, jamais de note chiffrée.",
            "A 5-minute one-to-one conversation, once per term, with each pupil. Bilingual script; tick the boxes; note the date. Never a comparison between pupils, never a numerical mark.")
    script = [
        ("1′", "« Montre-moi ton dessin préféré du manuel. » — l'élève choisit, explique ; le titulaire valide la compréhension. · 'Show me your favourite drawing from the book.' — the pupil chooses, explains; the teacher validates understanding."),
        ("1′", "« Quelle est la technique qui t'a demandé le plus d'effort ? » — nommer l'effort sans jugement. · 'Which technique took the most effort?' — naming effort without judgement."),
        ("1′", "« Montre-moi 3 calculs réussis. » — l'élève pose, explique, vérifie ; le titulaire coche palier E/C/D. · 'Show me 3 successful sums.' — the pupil sets, explains, checks; the teacher ticks tier E/C/D."),
        ("1′", "« Qu'est-ce qui reste difficile ? » — noter la technique fragile ; proposer la fiche de rattrapage si E &lt; 80 %. · 'What is still hard?' — note the shaky technique; offer the catch-up sheet if E &lt; 80%."),
        ("1′", "« Quel est ton objectif pour le prochain trimestre ? » — l'élève formule ; le titulaire reformule et date. · 'What is your goal for next term?' — the pupil phrases it; the teacher rephrases and dates it."),
    ]
    fs.append(table(["Temps · Time", "Script · Script"], script, [(PAGE_W-2*M)*0.10, (PAGE_W-2*M)*0.90]))
    fs += B("Trace : la fiche de suivi d'unité porte une ligne « entretien du ___ » avec la date et l'objectif daté. L'entretien n'est jamais un jugement — c'est un <b>pacte</b>.",
            "Record: the unit tracking sheet carries a line 'conversation on ___' with the date and the dated goal. The conversation is never a judgment — it is a <b>pact</b>.")
    return fs


def part1d(lvl):
    fs = []
    fs += H2("1.8  L'abacus et la tradition du calcul mental en Afrique de l'Ouest", "1.8  The abacus and the mental-maths tradition in West Africa")
    fs += B("Le calcul mental occupe une place ancienne dans l'apprentissage des nombres en Afrique de l'Ouest : les marchés, les ateliers artisanaux, les classes d'école coranique et les écoles modernes en ont tous fait, à leur manière, une discipline. L'abacus scolaire — qu'on appelle en wolof « masaba » ou simplement « l'abacus » — y est entré par les écoles modernes, porté par les instituteurs formés dans les écoles normales, puis inscrit dans les programmes de mathématiques comme un instrument de numération. La collection s'inscrit dans ce fil : faire de l'école le lieu où l'on <b>compte vite et juste</b>, sans secret, sans élitisme, avec la même exigence pour chaque enfant.",
            "Mental arithmetic has long held a place in West African number learning: markets, craft workshops, Quranic schools and modern schools have each, in their own way, made it a discipline. The school abacus — called 'masaba' in Wolof or simply 'the abacus' — entered through modern schools, carried by teachers trained in the normal schools, then inscribed in mathematics curricula as a numeracy instrument. The collection belongs to this lineage: making school the place where one <b>counts fast and true</b> — no secrets, no elitism, the same rigour for every child.")
    fs += B("Cette tradition n'est pas un folklore : elle est une réponse pédagogique à une contrainte universelle — l'abstraction du nombre sans support. L'abacus est ce support : il rend le geste du comptage visible, audible, corrigeable. Trois générations d'enseignants ouest-africains ont vérifié ce que d'autres traditions vérifiaient ailleurs : l'enfant qui manipule compte mieux.",
            "This tradition is not folklore: it is a pedagogical answer to a universal constraint — the abstraction of number without support. The abacus is that support: it makes the counting gesture visible, audible, correctable. Three generations of West African teachers have verified what other traditions verified elsewhere: the child who manipulates counts better.")
    fs.append(Spacer(1, 2))
    fs += H2("1.9  Les gestes fondamentaux — tige par tige", "1.9  The fundamental gestures — rod by rod")
    fs += B("Référence opérationnelle pour la formation des titulaires. Chaque ligne se démontre lentement, main sur l'abacus, puis se fait faire par chaque stagiaire.",
            "Operational reference for teacher training. Each line is demonstrated slowly, hand on the abacus, then performed by each trainee.")
    rows = [
        ("Poser un nombre (ex. 46)", "Unités : 1 bille terre (6 = 5 + 1 → bille ciel + 1 bille terre) · Dizaines : 4 billes terre. · Units: heaven bead + 1 earth bead (6 = 5+1); tens: 4 earth beads.", "Lecture : « 46 » · Reading: '46'"),
        ("+3 (direct, sans Petit Ami)", "Pouce : 3 billes terre vers la barre sur la tige des unités. · Thumb: 3 earth beads towards the bar on the units rod.", "Lecture : « 49 » · Reading: '49'"),
        ("−2 (direct)", "Index : 2 billes terre loin de la barre. · Index: 2 earth beads away from the bar.", "Lecture : « 47 »"),
        ("+4 à un nombre dont les unités ≥ 1 (ex. 2+4)", "Pouce : bille ciel vers la barre (+5) ; index : 1 bille terre loin de la barre (−1). · Thumb: heaven bead towards the bar (+5); index: 1 earth bead away (−1).", "Lecture : « 6 » · Le geste des Petits Amis · The Small Friends gesture"),
        ("−4 à un nombre dont les unités ≤ 4 (ex. 6−4)", "Index : bille ciel loin de la barre (−5) ; pouce : 1 bille terre vers la barre (+1). · Index: heaven bead away (−5); thumb: 1 earth bead towards the bar (+1).", "Lecture : « 2 » · Petits Amis en retrait · Small Friends in reverse"),
        ("+6 (ex. 8+6)", "Pouce : 1 bille terre sur la tige des dizaines (+10) ; index : 4 billes terre loin de la barre sur la tige des unités (−4). · Thumb: 1 earth bead on the tens rod (+10); index: 4 earth beads away on the units rod (−4).", "Lecture : « 14 » · Le geste des Grands Amis · The Big Friends gesture"),
        ("−6 (ex. 14−6)", "Index : 1 bille terre loin de la barre sur la tige des dizaines (−10) ; pouce : 4 billes terre vers la barre sur la tige des unités (+4). · Index: 1 earth bead away on the tens rod (−10); thumb: 4 earth beads towards the bar on the units rod (+4).", "Lecture : « 8 »"),
        ("Amis mixtes (ex. 7+8)", "Chaîner : d'abord la partie Petit Amis si besoin, puis Grands Amis — le tout verbalisé deux fois. · Chain: Small Friends first if needed, then Big Friends — all verbalising twice.", "Lecture : « 15 »"),
        ("Multiplication (ex. 4×13, Niveau 6)", "Poser 13 ; ajouter 13 quatre fois ; la tige des dizaines porte 5, les unités 2. · Set 13; add 13 four times; the tens rod carries 5, the units 2.", "Lecture : « 52 » · (tables ×2..×12 en phases ultérieures)"),
        ("Anzan (Niveau 6+)", "Fermer les yeux ; poser les tiges en pensée ; chaque opération verbalisée à voix basse. · Close the eyes; set the rods mentally; each operation verbalising quietly.", "Lecture mentale · Mental reading"),
    ]
    fs.append(table(["Geste · Gesture", "Exécution · Execution", "Contrôle · Check"], rows, [(PAGE_W-2*M)*0.30, (PAGE_W-2*M)*0.56, (PAGE_W-2*M)*0.14], size="body-sm"))
    return fs

def part4d(lvl):
    fs = []
    fs += H2("4.8  Budget indicatif du centre (hors salaires et loyer)", "4.8  Indicative centre budget (excluding salaries and rent)")
    fs += B("Ordres de grandeur en FCFA pour un centre de 120 élèves (édition 2026) ; à ajuster au marché local. Les livres restent la propriété du centre et se réutilisent.",
            "Orders of magnitude in FCFA for a 120-pupil centre (2026 edition); adjust to the local market. Books remain the centre's property and are reused.")
    rows = [
        ("Manuels élève (10 niveaux, 120 ex.)", "120 × 12 000 F", "1 440 000"),
        ("Guides enseignant (10 ex.)", "10 × 18 000 F", "180 000"),
        ("Abacus soroban (120 + 12 de rechange)", "132 × 4 500 F", "594 000"),
        ("Cartes flash amis de 5/10 (40 paquets)", "40 × 1 500 F", "60 000"),
        ("Ardoises + marqueurs (120)", "120 × 1 000 F", "120 000"),
        ("Chronomètres (4), sifflets, étiquettes", "divers", "35 000"),
        ("Affiches de la séquence (12)", "12 × 2 000 F", "24 000"),
        ("Archivage (dossiers 5 ans, 120)", "120 × 500 F", "60 000"),
        ("Certificats internes (impression annuelle, 130)", "130 × 800 F", "104 000"),
        ("Total d'investissement initial", "", "≈ 2 617 000"),
    ]
    fs.append(table(["Poste · Line", "Détail · Detail", "Montant · Amount (FCFA)"], rows, [(PAGE_W-2*M)*0.46, (PAGE_W-2*M)*0.28, (PAGE_W-2*M)*0.26]))
    fs.append(Spacer(1, 4))
    fs += H2("4.9  Sécurité, responsabilité et assurance", "4.9  Safety, liability and insurance")
    fs += B("L'abacus est un outil : pas de petites pièces (sauf pour les niveaux KG, surveillance renforcée), cadres poncés, pas d'arêtes. Le centre souscrit une assurance responsabilité civile couvrant les activités périscolaires ; les séances de compétition font l'objet d'une déclaration au chef d'établissement. Aucune activité n'est organisée sans un adulte certifié formé présent. Les incidents (blessure, matériel avalé) sont consignés dans le registre du centre et signalés aux familles le jour même.",
            "The abacus is a tool: no small parts (except for KG levels, reinforced supervision), sanded frames, no sharp edges. The centre takes out public liability insurance covering out-of-school activities; competition sessions are declared to the head teacher. No activity is organised without a trained certified adult present. Incidents (injury, swallowed parts) are recorded in the centre register and reported to families on the day.")
    return fs

def part5d(lvl):
    fs = []
    fs += H2("5.7  La checklist du premier jour", "5.7  The first-day checklist")
    items = [
        "Tables installées, chaises, eau, ventilation · Tables set, chairs, water, ventilation",
        "Abacus distribués, comptés, étiquetés au nom de l'élève · Abacuses distributed, counted, labelled with the pupil's name",
        "Affiches posées (séquence, règles, calendrier) · Posters up (sequence, rules, calendar)",
        "Test de placement imprimé × effectif + corrigé · Placement tests printed × enrolment + key",
        "Cahier de liaison prêt · Liaison notebook ready",
        "Fiche de suivi de classe par unité · Class tracking sheet per unit",
        "Ardoises, craies, chiffons · Slates, chalk, cloths",
        "Chronomètre visible · Timer visible",
        "Lettre des parents relue et signée par le directeur · Parents' letter re-read and signed by the director",
        "Liste des élèves avec contact d'urgence · Pupil list with emergency contacts",
        "Rituel d'ouverture affiché et lu · Opening ritual displayed and read",
        "Objectif de la journée noté au tableau · Today's goal written on the board",
        "Coin anzan aménagé (n≥6) · Anzan corner set up (n≥6)",
        "Armoire de rechange vérifiée · Spare cupboard checked",
        "Registre d'incidents accessible · Incident register accessible",
        "Sifflet et trousse de secours · Whistle and first-aid kit",
        "Mot de bienvenue affiché · Welcome message displayed",
        "Photocopieuse testée · Photocopier tested",
        "Planning de la semaine affiché · Week schedule displayed",
        "Sourire. Le reste suivra. · Smile. The rest will follow.",
    ]
    for i, it in enumerate(items, 1):
        fs.append(P(f"☐ {i:02d} — {it}", "body-sm"))
    return fs

def part6c(lvl):
    fs = []
    fs += H2("6.6  Protocole de re-vérification des matrices (6e/5e/4e)", "6.6  Re-verification protocol for the matrices (6e/5e/4e)")
    steps = [
        ("Étape 1", "Contacter INIFRCF pour consultation des guides 6e (S-08), 5e (S-09) et 4e (S-10) ; alternative : bibliothèque de l'école normale ou emprunt via le chef d'établissement.", "Contact INIFRCF for consultation of the 6e (S-08), 5e (S-09) and 4e (S-10) guides; alternative: normal-school library or loan via the head teacher."),
        ("Étape 2", "Extraire les listes de notions par chapitre ; comparer avec la matrice N7–N10 ; cocher les recouvrements, noter les absences.", "Extract notion lists chapter by chapter; compare with the N7–N10 matrix; tick overlaps, note gaps."),
        ("Étape 3", "Mettre à jour la matrice ; changer « à vérifier » en « vérifié » uniquement après consultation effective ; sinon maintenir la mention.", "Update the matrix; change 'to be verified' to 'verified' only after effective consultation; otherwise keep the mention."),
        ("Étape 4", "Pour la réforme 2025-2026 (S-11) : dès publication des programmes actualisés, relire toute la matrice et annexer la note de mise à jour aux réimpressions.", "For the 2025-2026 reform (S-11): upon publication of the updated programmes, re-read the whole matrix and append the update note to reprints."),
        ("Étape 5", "Conserver la preuve de consultation (scan, référence, date) dans le dossier « Matrices » du centre ; la produire à tout inspecteur qui la demande.", "Keep proof of consultation (scan, reference, date) in the centre's 'Matrices' file; produce it to any inspector who asks."),
    ]
    for tag, fr, en in steps:
        fs.append(callout(f"{tag} — {fr}", en, "#EDE6D6"))
        fs.append(Spacer(1, 3))
    fs.append(Spacer(1, 2))
    fs += H2("6.7  Pourquoi la collection n'attend pas la réforme", "6.7  Why the collection does not wait for the reform")
    fs += B("Les programmes changent tous les dix ans ; les gestes d'un enfant changent en dix minutes. La numération de position, les compléments à 5 et à 10, le comptage terme à terme : ces fondations sont stables depuis des siècles et ne dépendent d'aucune commission. La collection stabilise ce qui est éternel et mentionne ce qui est mouvant — c'est précisément cela, un ouvrage indépendant.",
            "Curricula change every ten years; a child's gestures change in ten minutes. Place value, complements to 5 and 10, one-to-one counting: these foundations have been stable for centuries and depend on no commission. The collection stabilises what is eternal and mentions what is shifting — that is precisely what an independent publication is.")
    return fs

def part8_extra(lvl):
    fs = []
    fs += H2("I — Lettre de rentrée aux parents (modèle)", "I — Start-of-year letter to parents (template)")
    fs += B("<b>FR</b> — Chers parents, la rentrée est là. Votre enfant commencera la collection Abacus Mental Math niveau [N] ; sa progression sera vérifiée chaque unité. Trois consignes suffisent : un abacus à la maison (ou au centre), dix minutes par jour, jamais de calcul à sa place. Notre première réunion aura lieu le [date] ; la seconde au début de décembre. Je vous invite à venir voir une séance le [date — matinée portes ouvertes, 1er samedi du trimestre]. Bien cordialement, [Nom], titulaire du [niveau].",
            "<b>EN</b> — Dear parents, the new year is here. Your child will start the Abacus Mental Math collection at level [N]; their progress will be checked every unit. Three instructions are enough: an abacus at home (or at the centre), ten minutes a day, never do the calculation for them. Our first meeting will be on [date]; the second at the start of December. You are warmly invited to a session on [date — open-classroom morning, first Saturday of the term]. Yours faithfully, [Name], teacher of [level].")
    fs.append(Spacer(1, 4))
    fs += H2("J — Remerciements", "J — Acknowledgements")
    fs += B("Aux titulaires de la collection, qui corrigent chaque soir ce que chaque enfant a rattrapé chaque matin. Aux élèves, qui ont accepté de se tromper devant nous — c'est le plus grand courage. Aux parents, qui ont renoncé à corriger à la place. À l'inspecteur qui lira ce guide avec sérieux. Et à chaque enfant de maternelle qui posera un jour 5 sur une tige et sourira sans savoir pourquoi. — M. S.",
            "To the teachers of the collection, who mark each evening what each child caught up each morning. To the pupils, who accepted to err in front of us — that is the greatest courage. To the parents, who gave up doing the calculation in their place. To the inspector who will read this guide with seriousness. And to every kindergarten child who will one day set 5 on a rod and smile without knowing why. — M. S.")
    return fs


def part3d(lvl):
    fs = []
    fs += H2("3.6  La grille de pratique des 10 minutes (à photocopier)", "3.6  The 10-minute practice grid (to photocopy)")
    fs += B("Une grille par enfant, à épingler dans le cahier de liaison. L'enfant date et signe chaque séance ; le parent ou le tuteur valide d'une initiale. Dix semaines = un trimestre de régularité.",
            "One grid per child, pinned into the liaison notebook. The child dates and signs each session; the parent or tutor countersigns with an initial. Ten weeks = a term of regularity.")
    rows = [["Semaine · Week", "Objectif du trimestre · Term goal", "J1", "J2", "J3", "J4", "J5", "Bilan · Review"]]
    for w in range(1, 11):
        rows.append([f"{w}", "________________________________", "□", "□", "□", "□", "□", "____ / 5"])
    W = PAGE_W - 2*M
    fs.append(table(rows[0], rows[1:], [W*0.08, W*0.44, W*0.064, W*0.064, W*0.064, W*0.064, W*0.064, W*0.16], size="cell"))
    fs.append(Spacer(1, 4))
    fs += B("Règles : 5 séances par semaine maximum ; jamais deux heures avant le coucher ; jamais après une punition (la colère bloque le geste) ; la grille remplie est remise au vendredi du mois.",
            "Rules: 5 sessions per week maximum; never two hours before bed; never after a punishment (anger blocks the gesture); the completed grid is handed in on the last Friday of the month.")
    return fs

def part5e(lvl):
    fs = []
    fs += H2("5.8  Le rattrapage collectif du lundi matin — 15 minutes", "5.8  Monday-morning collective catch-up — 15 minutes")
    fs += B("Chaque lundi, avant la leçon du jour, 15 minutes de rattrapage collectif pour les 6 à 8 élèves les plus fragiles de la classe — <b>jamais un groupe de niveau permanent</b>, une composition renouvelée selon les erreurs de la semaine précédente. Protocole :",
            "Every Monday, before the day's lesson, 15 minutes of collective catch-up for the 6 to 8 most fragile pupils in the class — <b>never a permanent ability group</b>; membership is renewed according to the previous week's errors. Protocol:")
    steps = [
        ("3′", "Retour sur l'erreur de la semaine (affichée au tableau, anonyme) : la nommer, la montrer, la refaire ensemble. · Revisit the week's error (shown on the board, anonymously): name it, show it, redo it together."),
        ("4′", "Série de 8 calculs corrigés geste par geste, à voix basse, dans la même chambre que la leçon du jour. · A series of 8 sums, corrected gesture by gesture, quietly, in the same room as the day's lesson."),
        ("4′", "Deux élèves font « le maître » : montrent le geste aux autres ; erreurs acceptées, jamais moquées. · Two pupils act as 'teachers': show the gesture to the others; errors tolerated, never mocked."),
        ("4′", "Re-test immédiat (5 items) : ≥ 4/5 → retour au groupe ; ≤ 3/5 → fiche de rattrapage + entretien individuel jeudi. · Immediate re-test (5 items): ≥ 4/5 → back to the group; ≤ 3/5 → catch-up sheet + Thursday one-to-one."),
    ]
    for t, c in steps:
        fs.append(P(f"<b>{t}</b> — {c}", "body-sm"))
    fs.append(callout("Le lundi de rattrapage n'est ni une punition ni un déclassement : c'est une respiration hebdomadaire — la classe entière sait qu'elle existe, et personne n'en a honte.",
                      "Monday catch-up is neither a punishment nor a demotion: it is a weekly breather — the whole class knows it exists, and nobody is ashamed of it."))
    return fs

if __name__ == "__main__":
    build()
