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

## En cours / à faire
- [ ] **Les 10 guides enseignant (PDF, ≥ 100 pp)** — fiches de cours (plan 40 min, erreurs fréquentes + remédiation, différenciation, questions), corrigés COMPLETS (tous les IDs), test de placement + corrigé + tableau palier→module, suivi de classe, corrigés des épreuves blanches, calendrier de compétition 8–12 semaines + fiche organisateur
- [ ] **Guide méthodologique général** (40–60 pp)
- [ ] **Générateur de sujets de compétition** (CLI N{n} --count --seed + règles, fiche organisateur, calendrier 8–12 semaines, certificats)
- [ ] **Épreuves blanches** 2 par livre (déjà dans les livres ; corrigés dans les guides)
- [ ] Versions Word (.docx) des 20 documents
- [ ] QA final global (recount, IDs uniques, recompute answers, parité FR/EN, B&W) + rapport final dans la conversation
- [ ] Aucune mention d'approbation/certification ; pas d'e-mail (Q6)

## État détaillé des pages (livres élève, 29/11 2026)
N1 244 · N2 360 · N3 273 · N4 276 · N5 272 · N6 278 · N7 252 · N8 252 · N9 253 · N10 261
