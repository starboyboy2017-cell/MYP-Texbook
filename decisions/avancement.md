# Avancement — collection Abacus Mental Math
Branch: arena/7c87e701-myp-texbook · updated 29/11/2026 (production continue, autorisée sans feu vert)

## Règles communes
Charte (`decisions/charte-graphique.md`), glossaire (`decisions/glossaire.csv`), moteur d'exercices script-vérifiés (`build/collection/excore.py` — simulation tige par tige Petits/Grands Amis), IDs `N{nn}-U{uu}-L{ll}-{E|C|D}{ii}`, 40/40/20 paliers, FR à gauche / EN sous chaque FR, British English, aucun logo tant que l'auteur ne l'a pas fourni (Q4).

## Fait
- [x] Infrastructure: theme.py, docgen.py (templates couverture/corps/verso, TOC multiBuild, fleur de abacus), excore.py (simulateur + fabrique), pedal.py (contenus pédagogiques FR/EN, 15 familles), stories.py (problèmes bilingues), build_student.py
- [x] **Les 10 livres élève (PDF)** — floors OK : N1 244 ≥180 · N2 360 · N3 273 · N4 276 · N5 273 · N6 270 · N7 252 · N8 254 · N9 253 · N10 262 → **≈ 2 717 pages**, Σ exercices comptés par les manifests ≈ 37 025 (+ 820 « Coin Compétition » hors manifests) — ≥ cible plan 16 430.
   - Manifests : `output/livres-eleve/manifest-niveau-*.json`
   - Corrigés complets : `build/.tmp/answers-niveau-*.json` (+ anzan-niveau-06..10.json)
- [x] Niveau 10 : 8 unités (nouvelle U6 « Divisibilité et nombres premiers », D-15 validée par l'auteur)
- [x] Référentiels : statuts tels que la matrice (à vérifier / équivalent / 2004–2021 + « à réviser » réforme 2025-2026)
- [x] **Les 10 guides enseignant (PDF, ≥ 100 pp)** — commit 392380b : N01 131 · N02 145 · N03 149 · N04 151 · N05 149 · N06 147 · N07 134 · N08 134 · N09 132 · N10 131 → **1 404 pages**. Fiches de cours (plan 40 min, erreurs fréquentes + remédiation, différenciation, questions, esprit du geste, Lien maths, exemple, vigilance, jeu), corrigés COMPLETS (tous les IDs) + anzan, test de placement corrigé, suivi de classe, séance de rattrapage, calendrier compétition 12 semaines + fiche organisateur, front matter (gouvernance, calendrier annuel, lettre parents, réunion parents, références officielles S-01…S-18)
- [x] **Guide méthodologique général (PDF, 40 pages)** — commit c659247 : `output/guide-methodologique/Abacus-Mental-Math-Methodology-Guide.pdf` (Parties 1–8 + annexes A–H, FAQ, protocole rattrapage lundi matin, grille 10 semaines) + cover fixe (art H*0.075, ligne auteur y 240/226)
- [x] **Générateur de sujets de compétition** — `build/collection/competition.py` (CLI N{n} --count 50 --seed --cert --check ; verify_items Decimal : DIRECT/SMALL/BIG/MIXED/MUL/DIV/DEC/SQUARE/POW/ROOT/PROP + anzan). Sujets N06–N10 générés (`output/competition/`) : papier + corrigé jury + certificat + manifest JSON ; tous verified=OK ; seeds déterministes (20260530 pour N06 ; 1007..1010). Épreuves blanches : 2 par livre (dans les livres ; corrigés dans les guides).
- [x] **Versions Word (.docx) des 20 documents** — `build/collection/wordgen.py` + `build_student_docx.py` + `build_guide_docx.py`. Même contenu, mêmes seeds, mêmes exercices que les PDF (corrigés strictement identiques, vérifié par le total : N06 4083, N07 3955, N08 3905, N09 3905, N10 4235, N05 3951). Livres : `output/student-docx/` · Guides : `output/teacher-guides-docx/` (+ manifests JSON). Limites documentées : pas de rendu/vérif visuelle possible (ni pandoc ni LibreOffice dans le sandbox) ; python-docx valide la structure ; figures vectorielles AbacusFig non portées.
- [x] **Planchers par leçon — corrigé 29/11** : excore SQUARE (n 2–25), POW (bases 2–10, exposants par palier), ROOT (carrés 2²–25²) élargis + révision pour familles à petit pool portée à 35 % ; `plan_data.py` per_lesson N5/N6 28→**30** (plancher ≥30 ; KG = 15). **Les 435 leçons atteignent désormais ≥ plancher** (0 leçon courte). Livres/guides/docx N5–N10 reconstruits, manifests régénérés.
- [x] **QA final global — ALL PASS** (`build/qa_final.py`) : pages PDF = manifests (10 livres, 10 guides) · IDs corrigés uniques & comptes = manifests+CC (2331/3530/3951/3999/3951/4083/3955/3905/3905/4235) · recompute à 0 mismatch (tests d'unité, fin de livre, révision générale, épreuves blanches, niveaux échantillonnés) · ≥30 ex/leçon (KG ≥15) partout — **435/435 leçons** · paliers É/C/D ≈ 39/40/21 (±5 de la cible 40/40/20) · aucun e-mail réel dans les PDF (seules les mentions « ne pas ajouter d'e-mail » des lettres types) · re-count Σ ≈ 37 025 ex. livres (+820 Coin Compétition).

## En cours / à faire
- [ ] Rapport final dans la conversation (collecte unique) + demande du logo (Q4) — logo seulement à la fin
- [ ] Aucune mention d'approbation/certification (vérifié) ; pas d'e-mail (vérifié) ; pas de logo (Q4) ; publications papier = décision auteur

## État détaillé des pages (livres élève, 29/11 2026 — après rebuild N5–N10)
N1 244 · N2 360 · N3 273 · N4 276 · N5 273 · N6 270 · N7 252 · N8 254 · N9 253 · N10 262

## État détaillé des pages (guides, inchangé)
N1 131 · N2 145 · N3 149 · N4 151 · N5 149 · N6 147 · N7 134 · N8 134 · N9 132 · N10 131
