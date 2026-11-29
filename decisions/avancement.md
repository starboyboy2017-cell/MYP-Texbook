# Avancement — collection Abacus Mental Math
Branch: arena/7c87e701-myp-texbook · updated 29/11/2026 (production continue, autorisée sans feu vert)

## Règles communes
Charte (`decisions/charte-graphique.md`), glossaire (`decisions/glossaire.csv`), moteur d'exercices script-vérifiés (`build/collection/excore.py` — simulation tige par tige Petits/Grands Amis), IDs `N{nn}-U{uu}-L{ll}-{E|C|D}{ii}`, 40/40/20 paliers, FR à gauche / EN sous chaque FR, British English, aucun logo tant que l'auteur ne l'a pas fourni (Q4).

## Fait
- [x] Infrastructure: theme.py, docgen.py (templates couverture/corps/verso, TOC multiBuild, fleur de abacus), excore.py (simulateur + fabrique), pedal.py (contenus pédagogiques FR/EN, 15 familles), stories.py (problèmes bilingues), build_student.py
- [x] **Les 10 livres élève (PDF)** — floors OK : N1 244 ≥180 · N2 360 · N3 273 · N4 276 · N5 272 · N6 269→278* · N7 252 · N8 252 · N9 253 · N10 261 (*N6/N7 recomptés : 278 / 252). Total ≈ 2 712 pages, ≈ 36 767 exercices (dont paliers É/C/D ≈ 14 800+ ; cible plan ≥16,430 avec flash/lien/récit).
   - Manifests : `output/livres-eleve/manifest-niveau-*.json`
   - Corrigés complets : `build/.tmp/answers-niveau-*.json` (+ anzan-niveau-06..10.json)
- [x] Niveau 10 : 8 unités (nouvelle U6 « Divisibilité et nombres premiers », D-15 validée par l'auteur)
- [x] Référentiels : statuts tels que la matrice (à vérifier / équivalent / 2004–2021 + « à réviser » réforme 2025-2026)
- [x] **Les 10 guides enseignant (PDF, ≥ 100 pp)** — commit 392380b : N01 131 · N02 145 · N03 149 · N04 151 · N05 149 · N06 147 · N07 134 · N08 135 · N09 132 · N10 131 → **1 404 pages**. Fiches de cours (plan 40 min, erreurs fréquentes + remédiation, différenciation, questions, esprit du geste, Lien maths, exemple, vigilance, jeu), corrigés COMPLETS (tous les IDs) + anzan, test de placement corrigé, suivi de classe, séance de rattrapage, calendrier compétition 12 semaines + fiche organisateur, front matter (gouvernance, calendrier annuel, lettre parents, réunion parents, références officielles S-01…S-18)
- [x] **Guide méthodologique général (PDF, 40 pages)** — commit c659247 : `output/guide-methodologique/Abacus-Mental-Math-Methodology-Guide.pdf` (Parties 1–8 + annexes A–H, FAQ, protocole rattrapage lundi matin, grille 10 semaines) + cover fixe (art H*0.075, ligne auteur y 240/226)
- [x] **Générateur de sujets de compétition** — `build/collection/competition.py` (CLI N{n} --count 50 --seed --cert --check ; verify_items Decimal : DIRECT/SMALL/BIG/MIXED/MUL/DIV/DEC/SQUARE/POW/ROOT/PROP + anzan). Sujets N06–N10 générés (`output/competition/`) : papier + corrigé jury + certificat + manifest JSON ; tous verified=OK ; seeds déterministes (20260530 pour N06 ; 1007..1010). Épreuves blanches : 2 par livre (dans les livres ; corrigés dans les guides).
- [x] **Versions Word (.docx) des 20 documents** — `build/collection/wordgen.py` (helpers minimaux) + `build_student_docx.py` + `build_guide_docx.py`. Même contenu, mêmes seeds, mêmes exercices que les PDF. Livres élève : `output/student-docx/Abacus-Mental-Math-N{01..10}-Student-Book.docx` (totaux de corrigés identiques aux PDF : N06 3969, N07 3979 (general=350), N08 3876 (general=400), N09 3895 (general=350), N10 4200 — général calqué sur les extras du PDF). Guides : `output/teacher-guides-docx/Abacus-Mental-Math-N{01..10}-Teacher-Guide.docx` (corrigés identiques : 2331/3530/3951/3999/3857/3969/3979/3876/3895/4200). Manifests JSON par niveau inclus. Note : pas de rendu possible ici (ni pandoc ni LibreOffice) → docx non re-vérifié visuellement ; Word/LibreOffice les ouvre (python-docx valide la structure). Aucune figure (AbacusFig) dans les docx : contenu 100 % repris, figures vectorielles non portées.

## En cours / à faire
- [ ] QA final global (recount, IDs uniques, recompute answers, parité FR/EN, B&W, raster overflow) + rapport final dans la conversation
- [ ] Aucune mention d'approbation/certification ; pas d'e-mail (Q6) ; logo à la toute fin seulement (Q4)

## État détaillé des pages (livres élève, 29/11 2026)
N1 244 · N2 360 · N3 273 · N4 276 · N5 272 · N6 278 · N7 252 · N8 252 · N9 253 · N10 261
