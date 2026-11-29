# -*- coding: utf-8 -*-
"""Build plan-directeur.md + alignement.csv from plan_data.LEVELS."""
import csv, io, sys
sys.path.insert(0, "build")
from plan_data import LEVELS

def esc(s):
    return s.replace("|", "\\|")

md = []
md.append("# Plan directeur — Collection Abacus Mental Math (10 niveaux)")
md.append("*Abacus Mental Math Center of Benin — auteur : Moukoddim SADIKOU (Mathematics and abacus Teacher). Phase 2 (Fondations), 29/11/2026. Bilingue FR/EN : titres et consignes FR puis EN.*")
md.append("")
md.append("> Gel d'alignement : référentiels 2004–2021, mention « à réviser » (réforme Bénin 2025-2026, D-04). 6e/5e/4e : INIFRCF 2020 « à vérifier » (D-05). « Oxford » := équivalent NCERT marqué « équivalent » (D-03). MYP := ouvrages de l'auteur, S-13 (D-02). KG : préscolaire non formalisé, « à vérifier ».")
md.append("")

tot_lessons = sum(len(u[4]) for l in LEVELS for u in l["units"])
tot_ex = sum(l["ex_target"] for l in LEVELS)
kg_lessons = sum(len(u[4]) for l in LEVELS if l["kg"] for u in l["units"])

md.append("## 0. Volumes par niveau")
md.append("")
md.append("| # | Classe (EN/BJ) | Âge | Pages | Unités | Leçons | Cible exercices | Par leçon | Passerelle |")
md.append("|---|----------------|-----|-------|--------|--------|-----------------|-----------|------------|")
for l in LEVELS:
    nl = sum(len(u[4]) for u in l["units"])
    pg, un = l["pages"], len(l["units"])
    pas = "oui (≥ 300 ex.)" if l["passerelle"] else "non (zéro base)"
    md.append(f"| {l['n']} | {l['classe_en']} / {l['classe_bj']} | {l['age']} | {pg} | {un} | {nl} | ≥ {l['ex_target']:,} | ≈ {l['per_lesson']} | {pas} |")
md.append(f"| **Σ** | 10 livres + 10 guides | | | | **{tot_lessons}** | **≥ {tot_ex:,}** | | 8 Passerelles |")
md.append("")
md.append(f"- KG : {kg_lessons} leçons très visuelles, cible ≥ 900 exercices (très courts).")
md.append("- Tous les autres niveaux : cible ≥ 1 600 exercices/livre (≥ 30 par leçon en moyenne, paliers Échauffement 40 % / Entraînement 40 % / Défi 20 %).")
md.append("- Chaque leçon cite au moins 20 % d'exercices de révision (règle de fabrication) ; un script vérifie ce ratio en Phase 3+.")
md.append("- Identifiant d'exercice : `N{l}-U{u}-L{ll}-{palier}{nn}` ; palier E (échauffement), C (entraînement/core), D (défi). Exemple : `N03-U02-L03-C07`.")
md.append("")

md.append("## 1. Progression verrouillée (toutes éditions)")
md.append("")
md.append("Directs → Petits Amis → Grands Amis → Amis mixtes → × et ÷ → anzan (N6) → décimaux (N6–N7) → flash anzan & carrés (N8) → puissances & racines (N9) → algèbre mentale & notation scientifique (N10).")
md.append("Aucune technique n'est enseignée avant celle dont elle dépend. Chaque livre ouvre par une révision courte du niveau précédent ; N3 à N10 ouvrent par la Passerelle / Bridge Module (validation ≥ 9/10 par palier, série de renfort sinon ; règle d'or du test de placement : reprise au premier palier non acquis, même en Grade 9).")
md.append("")

for l in LEVELS:
    nl = sum(len(u[4]) for u in l["units"])
    md.append(f"## Niveau {l['n']} — {l['title_fr']}")
    md.append(f"**Classe** : {l['classe_en']} / {l['classe_bj']} · **Âge** : {l['age']} · **Pages visées** : {l['pages']} · **Leçons** : {nl} · **Cible exercices** : ≥ {l['ex_target']:,} · **Couleur dominante** : `{l['dom_color']}`")
    md.append("")
    md.append(f"- Classe : {l['classe_en']} / {l['classe_bj']} · Âge : {l['age']} · Couleur dominante : `{l['dom_color']}`")
    md.append(f"- Placement : {'observation et consignes orales (KG)' if l['kg'] else 'test de placement bilingue, 5 paliers × 6 exercices, 30 min ; reproduit dans le guide enseignant'}")
    if l["passerelle"]:
        md.append(f"- Passerelle / Bridge Module : {l.get('passerelle_spec','')}")
    md.append(f"- Alignement : Bénin → {l['benin']} · Oxford → {l['oxford'] or '— (hors N2–N7)'} · MYP → {l['myp'] or '— (N7–N10 seulement)'} · Sources : {l['sources']}")
    md.append("")
    md.append("| Unité | Titre (FR / EN) | Objectif de l'unité | Leçons |")
    md.append("|-------|-----------------|---------------------|--------|")
    for uid, tfr, ten, goal, lessons in l["units"]:
        md.append(f"| {uid} | {esc(tfr)} / {esc(ten)} | {esc(goal)} | {len(lessons)} |")
    md.append("")
    for uid, tfr, ten, goal, lessons in l["units"]:
        md.append(f"### {uid} — {tfr} / {ten}")
        md.append(f"*{goal}*")
        md.append("")
        md.append("| # | Leçon (FR / EN) | Geste / technique | Notion maths | Lien |")
        md.append("|---|-----------------|-------------------|--------------|------|")
        for i, le in enumerate(lessons, 1):
            md.append(f"| L{i} | {esc(le['fr'])} / {esc(le['en'])} | {esc(le['technique'])} | {esc(le['notion'])} | {le['lien']} |")
        md.append("")

md.append("## 2. Points d'attention connus (pour les guides et la relecture)")
md.append("")
md.append("1. **Magnitude vs magnitude de l'abacus** (D-06) : les « Lien maths » s'ancrent sur estimation / décomposition / vérification ; jamais sur la taille des nombres. CM1 béninois couvre déjà 0–999 999 ; l'abacus sert la stratégie.")
md.append("2. **N5 (Grade 4)** : amorce de la multiplication confirmée par l'auteur (Grade 4) — multiplication sur abacus = produits simples uniquement, jamais avant les Amis mixtes.")
md.append("3. **N6 (Grade 5)** : début d'anzan confirmé ; les séries N6+ restent ≤ 10 nombres, résultats intermédiaires ≥ 0, sans dépassement de tiges (vérifié par script).")
md.append("4. **N8 (Grade 7)** : prérequis « carrés jusqu'à 25 » vérifié avant flash anzan avec carrés (confirmé auteur) ; la Passerelle N8 passe par ce prérequis.")
md.append("5. **6e/5e/4e (Niveaux 8/9/10)** : alignement Bénin gelé sur INIFRCF 2020 **marqué « à vérifier »** ; les guides doivent rester neutres sur tout code/programme non consulté.")
md.append("6. **Réforme Bénin 2025-2026** : toute la matrice porte la mention « à réviser » ; à reprendre à la parution des programmes actualisés.")
md.append("7. **Originalité** : unités et leçons de ce plan directeur sont des constructions propres à la collection ; aucun manuel/œuvre existant reproduit (D-12).")
md.append("8. **KG** : texte réduit au minimum ; activités manuelles et visuelles (relier, colorier, coller, montrer) ; le placement est oral.")
md.append("")

with open("decisions/plan-directeur.md", "w", encoding="utf-8") as f:
    f.write("\n".join(md))

rows = [["id_lecon","niveau","unite","lecon","titre_fr","titre_en","technique_abacus","notion_maths","programme_benin","programme_oxford_ncert","programme_myp","type_lien","statut","source_ids"]]
for l in LEVELS:
    classe = f"{l['classe_en']}/{l['classe_bj']}"
    for uid, tfr, ten, goal, lessons in l["units"]:
        for i, le in enumerate(lessons, 1):
            un = uid[1:]
            lid = f"N{l['n']:02d}-{uid}-L{i:02d}"
            benin = l["benin"]
            oxford = l["oxford"] or "—"
            myp = l["myp"] or "—"
            if l["kg"]:
                statut = "à vérifier (préscolaire)"
            elif l["n"] >= 8:
                statut = "à vérifier (INIFRCF 2020)"
            else:
                statut = "vérifié (réf. 2004–2021 — à réviser)"
            if l["oxford"]:
                statut += " ; oxford = équivalent NCERT — NEM à vérifier"
            if l["myp"]:
                statut += " ; myp = vérifié (S-13)"
            rows.append([lid, f"N{l['n']:02d}", un, f"L{i}", le["fr"], le["en"], le["technique"], le["notion"], benin, oxford, myp, le["lien"], statut, l["sources"]])
with open("decisions/alignement.csv", "w", encoding="utf-8", newline="") as f:
    csv.writer(f).writerows(rows)

print(f"plan-directeur.md : {len(md)} lignes ; alignement.csv : {len(rows)-1} leçons")
