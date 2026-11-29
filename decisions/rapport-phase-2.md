# Rapport de Phase 2 — Fondations (29/11/2026)
**Signataire** : Moukoddim SADIKOU (Mathematics and abacus Teacher) — rapport préparé par l'agent de production.

## Fait
1. **Moteur de l'abacus réparé et vérifié** : `assets/abacus.py` — générateur SVG (17 tiges, bille ciel 5, billes terre 1, tige des unités dotée d'un point permanent, distinguo bille ciel/bille terre en couleur et en motif central, lisible en noir et blanc). Test interne (`--selftest`) : valeurs aller-retour exactes (0 à 99 999 et décimaux). Toute illustration d'abacus de la collection sera produite par ce générateur — jamais dessinée main.
2. **Personnages guides (4, originaux)** : `assets/characters/{senami,dossou,maya,zan}.svg` — flat design, contours ink, aucune origine externe. Rôles : Sènami (Touche/Touch it), Dossou (Vois/See it), Maya (Calcule/Solve it — dès N2), Zan (anzan, flash, compétition). **En attente de validation auteur.**
3. **`decisions/glossaire.csv`** : ~115 entrées bilingues FR/EN avec catégories et notes (technique, vocabulaire, posture, curriculum) : bille ciel/heaven bead, billes terre/earth beads, Petits Amis/Small Friends, Grands Amis/Big Friends, Amis mixtes/Mixed Friends, anzan, directs, paliers, notation, etc.
4. **`build/plan_data.py` + `build/make_plan.py`** (sources reproductibles, ne pas éditer les CSV à la main) : plan complet **10 niveaux, 435 leçons**, volumes et cibles d'exercices par niveau (~16 430 exercices au total ; KG ≥ 920 ; autres niveaux ≥ 1 700). Corrections de cette session : coquille « Valur positionnelle » corrigée ; N9 « VÉRIFIED PARTIELLEMENT » renormalisée ; Niveau 10 passé de 7 à **8 unités** (nouvelle Unité U6 « Divisibilité et nombres premiers », cf. D-15).
5. **`decisions/plan-directeur.md`** (1 180 lignes, généré) : tableau des volumes ; progression verrouillée Directs → Petits Amis → Grands Amis → Amis mixtes → ×/÷ → anzan → décimaux → flash ; pour chaque niveau : tableau unités × leçons (titres FR/EN, technique abacus, notion maths, type de lien) ; page par unité.
6. **`decisions/alignement.csv`** : **435 lignes** (une par leçon) — id_lecon, technique, notion maths, programme Bénin, programme « Oxford » (marqué **équivalent NCERT**), programme MYP (extrait des ouvrages de l'auteur, S-13), type de lien (direct 351 / partiel 21 / enrichissement 58), statut (KG : « à vérifier (préscolaire) » ; N8–N10 : « à vérifier (INIFRCF 2020) » ; MYP : « vérifié » (S-13) ; le reste : « 2004–2021 — à réviser »).
7. **`decisions/charte-graphique.md`** : charte unique — palette de collection + **une couleur dominante par niveau** (60/30/10) ; billes ciel `#C8442C` / billes terre `#155E75`, lisibles en noir et blanc par motif central (ciel = point clair, terre = ligne) sans aplats > 15 % ; typographie (DejaVu Serif corps / DejaVu Sans Bold titres, parité FR/EN, British English, KG ≥ 18 pt) ; grille A4, onglets latéraux (Touche/Vois/Calcule/Révision), Gabarit d'ouverture d'unité, gabarit de leçon (Touche → Vois → Calcule → Lien maths → Flash → Jeu → Auto-éval), gabarit de test de placement, gabarits ouverture/verso de couverture avec **emplacement logo réservé (Q4)** ; règle B&W photocopie ; logo : aucun dessin tant que le fichier auteur n'est pas fourni.
8. **Modèles de pages** générés et relus (pypdf, texte OK) : `decisions/modele-ouverture-unite.pdf` (N4), `decisions/modele-lecon.pdf` (N4-U4-L1), `decisions/modele-placement.pdf` (5 paliers × 6 exercices, règle de reprise). Placeholder logo en pointillés ; aucune décoration de tiers.

## Reste (proposition, après validation Phase 2)
- **Phase 3 — Pilote** : Niveau 3 (Grade 2), 1 unité complète livre + guide (incl. extrait Passerelle) + 4 pages très visuelles Niveau 1 (KG). Rendu via ReportLab/svglib (weasyprint indisponible).
- Affinage MYP : extraction détaillée des objectifs MYP1–4 depuis les PDF de l'auteur (pypdf) au moment de la matrice fine (Phase 3–4), sans modification des PDF (Q5).
- Référentiels « à réviser » dès publication de la réforme Bénin 2025-2026 (D-04/S-11).

## Décisions prises cette session
- **D-15** : Unité ajoutée au Niveau 10 (« Divisibilité et nombres premiers », cohérence axe N10 prépa concours) ; 8 unités, 40 leçons. **Soumise à validation auteur** (peut être remplacée par l'Unité de votre choix sans impacter le plan).
- Rendu PDF définitif = **ReportLab + svglib** (D-07) : weasyprint reste hors service (libpango absente). Les modèles de pages sont donc de vrais PDF, pas du HTML inerte.
- Fichiers générés (`plan-directeur.md`, `alignement.csv`) ne sont **jamais** édités à la main : toute correction passe par `build/plan_data.py` puis regénération — garantit la parité Plan ↔ Matrice.

## Points à valider par l'auteur (Phase 2 → feu vert Phase 3)
1. **Plan directeur** : niveaux, unités, leçons, volumes (notamment l'ajout N10-U6, D-15).
2. **4 personnages** (`assets/characters/`) et leurs rôles.
3. **Charte graphique** (couleurs, typographies, couvertures, placeholder logo).
4. **Glossaire** FR/EN (`decisions/glossaire.csv`) — vocabulaire imposé partout, corrections bienvenues.
5. **Matrice** (`decisions/alignement.csv`) : statuts « vérifié / équivalent / à vérifier » — notamment KG (préscolaire, « à vérifier ») et 6e/5e/4e (INIFRCF 2020, « à vérifier », Q2).
6. **Modèles de pages** (3 PDF joints dans `decisions/`).
**Rappels** : aucune mention d'approbation/certification ; « Oxford » = équivalent NCERT (Q1) ; gel 2004–2021 + « à réviser » (Q3) ; pas d'e-mail sauf demande explicite (Q6) ; aucun élément copié ; PDF MYP intacts (Q5).
