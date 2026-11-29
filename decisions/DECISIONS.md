# DECISIONS.md — Collection Abacus Mental Math
*Journal des décisions d'auteur déléguées, d'après le prompt final (29 nov. 2026), signé « @SADIKOU MOUKODDIM ». Mis à jour à la fin de chaque phase. L'auteur relit ce fichier à chaque validation de phase.*

Phase actuelle : **Phase 2 — Fondations** (démarrée le 29/11/2026, Phase 1 validée par l'auteur le même jour).

## 1bis. Réponses auteur à la Phase 1 (29/11/2026)
- **Q1** : pas de sommaires NEM → équivalent NCERT maintenu, marqué « équivalent » partout.
- **Q2** : pas de PDF INIFRCF 2020 → 6e/5e/4e restent « à vérifier » ; production continue.
- **Q3** : alignement gelé sur référentiels 2004–2021, mention « à réviser » (réforme 2025-2026).
- **Q4** : logo du centre fourni plus tard → emplacement réservé sur les couvertures ; **aucun faux logo** ne sera dessiné.
- **Q5** : les PDF MYP du dépôt **n'appartiennent pas à ce projet** : ne pas modifier, supprimer ni copier. Séparation dans un dépôt dédié : non possible proprement dans cette session (Arena suit la branche `arena/7c87e701-myp-texbook` ; un nouveau dépôt sortirait le travail du suivi de session). Statut quo : le dépôt reste tel quel, les PDF MYP restent intouchés et ne seront référencés par les livrables Abacus que comme « documents de l'auteur présents dans le dépôt ». Toute séparation ultérieure relève d'une opération Git dédiée avec l'auteur.
- **Q6** : pas d'e-mail. Rapports = conversation + `decisions/rapport-phase-N.md`. Le brouillon Gmail (r-4796011295647818547) reste non envoyé ; à supprimer sur simple demande de l'auteur.
- **Abacus** : amorce de la multiplication au Niveau 5 confirmée ; prérequis carrés ≤ 25 avant le Niveau 8 confirmé.
- **D-06** : encadrés « Lien maths » adossés aux stratégies (estimation, décomposition, vérification), pas à la taille des nombres.

---

## 1. Cadre de production (rappel du prompt, points actés)

- 10 niveaux (KG → Grade 9 / Maternelle → 4e BJ), un livre élève + un guide enseignant par niveau, bilingues FR/EN (page partagée, FR à gauche / EN à droite).
- Livre : 250–350 pages A4 (KG : 180–240) ; 8–10 unités (KG : 8) ; ≥ 1 600 exercices (KG : ≥ 900) ; progression Touche → Vois → Calcule ; 3 paliers d'exercices 40/40/20 ; ≥ 1 leçon sur les techniques exigées avant chaque palier de test.
- Passerelle / Bridge Module (N3–N10) : 30–60 pages, ≥ 300 exercices, fiche de validation par technique (≥ 9/10 pour passer ; série de renfort sinon).
- Test de placement bilingue, 30 min max, 5 paliers × 6 exercices ; palier acquis à ≥ 5/6 ; **règle d'or : reprendre au premier palier non acquis, même en Grade 9** ; reproduit dans chaque guide enseignant ; niveau 1 (KG) = observation + consignes orales.
- Abacus de référence : 17 tiges, 1 bille ciel (5) + 4 billes terre (1) par tige. Vocabulaire fixe : Petits Amis / Small Friends ; Grands Amis / Big Friends ; Amis mixtes / Mixed Friends ; bille ciel / heaven bead ; bille terre / earth bead ; anzan.
- Competition Abacus Mental Math : 10 niveaux de catégorie, 1 point par bonne réponse, départage au temps ; 3 épreuves (Abacus 10 min, Anzan 10 min, Flash anzan 5 min) ; la collection + les guides préparent la compétition ; sujets produits par un **générateur Python** livré avec la collection.
- Charte graphique unique, couleur dominante par niveau ; 2–4 personnages guides 100 % originaux ; dessins d'abacus **toujours produits par une fonction Python** (17 tiges, réglable), jamais à la main ; PDF + Word ; imprimable en noir et blanc.
- Contenu 100 % original ; aucune expression « approuvé / certifié / officiel / validé par… » nulle part.
- Nom de l'auteur sur les rapports de contrôle : **Moukoddim SADIKOU (Mathematics and abacus Teacher)**.

## 2. Décisions de Phase 1 (déléguées par le prompt, section 10 — « note ton choix et ta raison »)

### D-01 — Périmètre de cette session
Le prompt impose une validation auteur **entre chaque phase**. Cette session livre la Phase 1 (recherche, sources, décisions, rapport). La Phase 2 (charte, glossaire, matrice complète, plan directeur, modèles de pages) reste **en attente de la validation de la Phase 1 par l'auteur**. Raison : le prompt l'exige ("fais valider chaque phase par l'auteur avant de passer à la suivante").

### D-02 — Référence MYP = les propres cours MYP de l'auteur (S-13)
Les 5 MYP Mathematics Student Coursebooks (2026) présents dans ce dépôt sont utilisés comme référence **interne** de progression et de rattachement pour Niveaux 7–10. Aucune dépendance à un document externe supplémentaire pour MYP. Niveaux ↔ MYP : N7 ↔ MYP 1 (Grade 6), N8 ↔ MYP 2 (Grade 7), N9 ↔ MYP 3 (Grade 8), N10 ↔ MYP 4 (Grade 9). MYP 5 (Grade 10) exclu (confirmation du prompt).
Raison : l'auteur est la source la plus fiable sur son propre cours ; cela évite de « deviner » un programme MYP.

### D-03 — « Oxford » = New Enjoying Mathematics : sommaire introuvable publiquement → équivalent NCERT
Conformément à la section 6 du prompt, l'équivalent officiel indien (NCERT Math-Magic/Mathematics Classes 1–6, programme NCF) est retenu **temporairement** pour les rangées « Oxford » de la matrice Niveaux 2–7 ; chaque cellule portera la mention « équivalent NCERT — NEM à vérifier ». Demande à l'auteur : soit fournir les tables des matières de New Enjoying Mathematics (Classes 1–6), soit confirmer le maintien de l'équivalent NCERT. **Aucune ligne de la matrice ne sera marquée « direct » sans source.**

### D-04 — Bénin : sources 2004–2021 ; réforme 2025-2026 à anticiper
Les programmes béninois utilisés sont ceux de la version courante (INFRE 2004–2021, MESTFP/INIFRCF 2020). Une actualisation est déployée dès la rentrée 2025-2026 (GPE/WEZIZA, oct. 2024) ; la collection étant imprimée en 2026, la matrice devra être **relue à la parution des programmes actualisés**. Marquage prévu : « réf. 2004–2021, à réviser ». Plainte possible de l'auteur à l'impression : reportée en fin de chaque rapport de phase.

### D-05 — Secondaire béninois (6e/5e/4e) : « à vérifier » jusqu'à consultation physique
Les guides INIFRCF 2020 (6e, 5e, 4e) existent mais leurs PDF ne sont pas récupérables proprement cette session (scribd/pdfcoffee inaccessibles ; copies trouvées = documents d'autres disciplines ou d'autres pays, écartés — voir S-12, S-18). Donc : aucune notion 6e/5e/4e n'est écrite de mémoire dans la matrice ; ces cellules porteront « à vérifier ». Demande à l'auteur : fournir les PDF INIFRCF 2020 ou confirmer les références de la bibliothèque INIFRCF.
Le CE1 2008 (S-03), CP 2024 (S-05), CM2 2004 (S-04) seront exploités en Phase 2 pour le primaire.

### D-06 — Observation importante : magnitude des nombres
Le manuel béninois CM1 (S-02) ouvre par « Notions étudiées au CE2 : nombres de 0 à 999 999 ». Nos niveaux 5–6 (Grade 4–5) situent l'abacus sur des nombres ≤ 10 000 / ≤ 100 000. **Risque éditorial** : le lecteur béninois peut s'étonner que l'abacus « plafonne ». Réponse retenue (à valider) : l'abacus+mental développe **fluidité et rapidité de calcul**, pas la magnitude des nombres écrits ; les « Liens maths » ancreront l'abacus sur la *stratégie* (décomposition, complément, retenue), jamais sur « le plus grand nombre ». Signalé à l'auteur dans le rapport de phase.

### D-07 — Outillage (testé sur le sandbox, 29/11/2026)
- Python **3.11.2**, pip 23.0.1, node/npm, git/gh disponibles.
- **Absents** : weasyprint (import impossible : `libpango-1.0-0` introuvable ; **pas de root** pour l'installer ; l'archive Debian n'est pas joignable depuis ce sandbox), pandoc, wkhtmltopdf, LaTeX, playwright/Chromium non testable (téléchargement hors hôtes autorisés). Extraction PDF via `pypdf` (venv).
- **Choix PDF final (fallback autorisé par le prompt)** : **ReportLab 5.1.2 + svglib** (pur Python, PyPI) pour l'assemblage et l'embedding SVG de l'abacus ; **fpdf2** disponible en alternative légère ; polices **DejaVu** (licence Bitstream Vera, libre, embarquable) présentes dans `/usr/share/fonts`. Les maquettes HTML/CSS servent de spécification visuelle ; le rendu final passe par le pipeline Python. HTML prévisualisé localement possible, mais aucun HTML → PDF n'est promis dans les livrables tant que pango manque.
- **Word (.docx)** : `python-docx` 1.x (testé, OK).
- **Abacus dessiné** : générateur Python maison (SVG), zéro dépendance image externe ; relecture automatique du nombre à partir des positions de billes (contrôle section 11 du prompt).
- Environnement de build isolé dans `.venv/` (ignoré par git) : pypdf, weasyprint (non fonctionnel, conservé), python-docx, reportlab, svglib, fpdf2.
- Aucune licence restreinte n'entre dans les livrables ; polices libres uniquement ; licences notées dans `sources.md` au choix définitif.

### D-08 — Progression abacus : contrôle par rapport à la progression classique
Résultat (détail dans `recherche-programmes.md §5`) : **aucune inversion de dépendance** ; les ateliers restent ordonnés directs → Petits Amis → Grands Amis → Amis mixtes → multiplication/division → anzan → décimaux → flash anzan/carré (N1→N10). Points d'attention transmis à l'auteur :
1. **N5 (Grade 4)** : « Amis mixtes » ET « multiplication sur abacus » dans le même niveau : charge cognitive élevée ; multiplication = *début* seulement (produits simples, tables), OK, à confirmer.
2. **N6 (Grade 5)** : début de l'anzan au Grade 5 — choix de l'auteur assumé ; classique ≈ Grade 3–4 ; à faible coût pédagogique car précédé de 5 années Touche→Vois→Calcule, mais à surveiller en remédiation.
3. **N8 (Grade 7)** : « carrés » en anzan (flash anzan) ≈ technique de compétition confirmée ; prévoir prérequis « carré des nombres ≤ 25 » en Passerelle N8.
4. **N2 (Grade 1)** : « nombres jusqu'à 100 sur deux tiges » : OK ; vérifier que le dessin montre bien 2 tiges puis 3 tiges avant N3.
5. **N6→N7** : décimaux d'abord + et − (N6) puis × et ÷ (N7) : progression décimale correcte sur l'abacus à 17 tiges (tige unités pointée).
6. Côté maths, N4 enseigne « début des tables de multiplication » (Grade 3) : cohérent avec Bénin/NCERT/MYP1 — pas de sur-couverture.
Conclusion : **pas d'écart bloquant** ; l'auteur peut valider l'ossature abacus telle quelle. Toute modification demandée sera répercutée sur la matrice et le plan directeur avant rédaction.

### D-09 — Placement test : 5 paliers validés tels quels
La structure (5 paliers × 6 ex. ; acquis à 5/6 ; reprise au 1er palier non acquis ; corrigé + tableau « palier non acquis → module » dans le guide) est conforme aux pratiques classiques de placement anzan ; conservée sans modification. Au KG (N1) : évaluation orale/observation (compter, reconnaître les chiffres, montrer les billes) — confirmée.

### D-10 — Fichiers et conventions
- Arborescence conforme section 10 du prompt : `decisions/`, `content/niveau-01..10/`, `exercices/`, `assets/`, `build/`, `output/`.
- `.gitignore` : `.venv/`, `build/.tmp/`, `output/*.tmp`. Les PDF MYP de 17 Mo et le dossier `MYP_MATHEMATICS_IMPROVED_FIRST_EDITION/` **restent dans l'historique tel quel** (décision : ne pas réécrire l'historique ; les retirer du dépôt relève de la mise au propre du dépôt faite séparément, avec l'accord explicite de l'auteur — voir D-11).
- Identifiants d'exercices : `N{niveau}-U{unité}-L{leçon}-{palier}{n°}` (ex. `N03-U02-L03-C07`) — fixé ici, appliqué dès la Phase 2/3.
- Glossaire : `decisions/glossaire.csv` (FR,EN,terme de référence) — Phase 2 ; les scripts QA liront ce fichier (parité FR/EN).
- Matrice : `decisions/alignement.csv` — Phase 2 ; colonnes : `id_lecon, niveau, titre_lecon, technique_abacus, notion_maths, programme_benin (ref+page/classe), programme_oxford (notion/équivalent NCERT), programme_MYP (branche+critères), type_lien (direct/partiel/enrichissement), statut (vérifié/équivalent/à vérifier), source_ids`.

### D-11 — Dette du dépôt (à traiter avec l'auteur)
- Le dépôt contient les sources LaTeX/PDF du projet MYP Mathematics (66 Mo de PDF). Si la future collection Abacus doit vivre dans ce dépôt, prévoir un `git lfs` ou un dépôt séparé ; décision reportée à l'auteur (hors Phase 1).
- Branche de travail : `arena/7c87e701-myp-texbook` (nom verrouillé) ; commits atomiques par phase ; push sur `origin arena/7c87e701-myp-texbook` uniquement.

### D-12 — Originalité et licences
- Aucun texte/illustration/logo existant n'est reproduit ; personnages et couvertures créés ex nihilo pour la collection ; abacus 100 % generator.
- Polices : uniquement des polices libres (SIL OFL ou équivalent) ; licences notées dans `sources.md` lors du choix final (Phase 2).
- Aucune image sous « licence » trouvée sur le web ne sera utilisée sans note de source + licence dans `sources.md` ; règle par défaut : **création SVG originale uniquement**.

### D-13 — Rapports de phase & e-mail
Le prompt demande « un bref rapport » en fin de phase. Un **brouillon de courriel** (non envoyé) est préparé dans la Boîte d'envoi Gmail de l'auteur avec le rapport de Phase 1 ; l'auteur décide de l'envoyer ou non. Aucun envoi automatique sans feu vert explicite. Signature : « Moukoddim SADIKOU — Abacus Mental Math, Phase 1 ».

### D-15 — Unité ajoutée au Niveau 10 (29/11/2026, Phase 2)
- Le plan initial de Niveau 10 comptait **7 unités**, sous le minimum commissionné de 8 unités/livre. Unité **N10-U6 « Divisibilité et nombres premiers » / "Divisibility and prime numbers"** ajoutée : primalité mentale ≤ 100, critères de divisibilité (2, 3, 5, 9, 11), PGCD/PPCM mentaux, décomposition en facteurs premiers, problèmes type concours.
- Placement : avant « Compétition » et « Révision générale » — cohérent avec l'axe N10 fixé (algèbre mentale, notation scientifique, prépa concours) ; aucun axe inversé, aucune technique avancée avant ses prérequis.
- Volumes N10 après ajout : 8 unités, 40 leçons, cible exercices ≈ 44/leçon, livre-cible 260–350 pp.
- **Proposition soumise à validation auteur en Phase 2** (au même titre que les autres choix) ; si l'auteur préfère une autre Unité U6, elle se substitue sans impact sur le reste du plan.
- Tes pages estimées : ex_target N10 porté de 1750 à ≥ 1760 (40 leçons × 44).

### D-14 — Ordre de build (pour la suite, sur validation)
1. Phase 2 : charte (SVG, couleurs, 2–4 personnages), glossaire.csv, alignement.csv, plan directeur (unités×leçons×exercices par niveau), modèles de pages HTML/CSS.
2. Phase 3 : **pilote = Niveau 3 (Grade 2)** : 1 unité complète livre+guide incl. extrait Passerelle + 4 pages KG très visuelles ; validation auteur obligatoire avant production.
3. Phase 4 : N1 → N10, livraison par niveau. 4. Phase 5 : finitions (épreuves blanches, générateur de sujets, certificats, couvertures).

---

## 3. Points en attente de décision auteur (non bloquants pour Phase 1)

| # | Question | Options proposées | Défaut retenu si pas de réponse |
|---|----------|-------------------|-------------------------------|
| Q1 | Sommaires New Enjoying Mathematics | (a) l'auteur fournit les TOC Classes 1–6 ; (b) maintien équivalent NCERT | (b) |
| Q2 | PDF INIFRCF 2020 (6e/5e/4e) pour la matrice | (a) l'auteur fournit les PDF ; (b) cases « à vérifier » conservées | (b) |
| Q3 | Réforme Bénin 2025-2026 : attendre les programmes actualisés ? | (a) figer sur 2004–2021 + mention ; (b) attendre la publication | (a) avec mention « à réviser » |
| Q4 | Couleur dominante / logo du centre fourni par l'auteur | l'auteur fournit le logo du *Abacus Mental Math Center of Benin* (couvertures) | placeholder « AMMC » dessiné en Phase 5, remplacé à réception |
| Q5 | 66 Mo de PDF MYP dans le dépôt : Git LFS ou dépôt séparé ? | (a) LFS ; (b) secondaire dépôt ; (c) statut quo | (c) statut quo Phase 1–5 |
| Q6 | Envoi du rapport de fin de phase par e-mail | (a) le brouillon préparé est envoyé ; (b) rapport chat uniquement | (a) brouillon créé, non envoyé |
