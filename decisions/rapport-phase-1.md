# Rapport de Phase 1 — Cadrage (29/11/2026)
**Signataire** : Moukoddim SADIKOU (Mathematics and abacus Teacher) — rapport préparé par l'agent de production.

## Ce qui est fait
1. **Relecture intégrale du prompt final** (29 nov. 2026) et archivage des décisions en `decisions/DECISIONS.md` (D-01 à D-14, points en attente auteur Q1–Q6).
2. **Recherche des sources officielles** (Bénin primaire/secondaire, « Oxford » NEM, IB MYP) : consignée dans `decisions/sources.md` (S-01 à S-18, avec statuts Vérifié / Équivalent / À vérifier). Résultats exploitables :
   - Bénin primaire : Guide CI 2021 (INFRE) consulté ; manuels CE1 2008 / CM1 2004 / CM2 2004 / CP 2024 référencés (CM1 vérifié partiellement : « Notions étudiées au CE2 », nombres 0 à 999 999).
   - Bénin secondaire : guides INIFRCF/MESTFP 2020 (6e, 5e) identifiés ; **contenu non récupérable proprement cette session → cellules « à vérifier »** ; 4e introuvable.
   - « Oxford » NEM : sommaire introuvable publiquement → **équivalent NCERT** retenu (mention « équivalent » partout).
   - MYP : sommaires extraits du dépôt (MYP Mathematics 1–5, 2026, ouvrages de l'auteur) — mapping N7↔MYP1, N8↔MYP2, N9↔MYP3, N10↔MYP4 (D-02).
   - Réforme Bénin 2025-2026 signalée : matrice à réviser à la parution des programmes actualisés (D-04, S-11).
3. **Contrôle de la progression abacus** vs progression classique : aucune inversion de dépendance (directs → Petits Amis → Grands Amis → Amis mixtes → ×/÷ → anzan → décimaux → flash). Deux points à confirmer : N5 multiplication sur abacus (amorce Grade 4) et N6 début anzan (Grade 5) + N8 carrés anzan (D-08, recherche-programmes.md §5).
4. **Outillage testé** (D-07) : venv Python avec pypdf, python-docx, reportlab, svglib, fpdf2 ; weasyprint impossible (libpango absente, pas de root) → pipeline PDF = ReportLab/svglib ; polices DejaVu ; `.gitignore` mis à jour ; arborescence `content/exercices/assets/build/output` créée.
5. **Placement test** : structure validée telle quelle, y compris règle d'or et palier KG oral (D-09).

## Ce qui reste (Phase 2 — Fondations, sur validation)
Charte graphique unique + 2–4 personnages originaux ; `decisions/glossaire.csv` ; `decisions/alignement.csv` (avec statuts vérifié/équivalent/à vérifier) ; plan directeur des 10 niveaux (unités × leçons × volumes) ; modèles de pages ; extraction CP/CE1/CM2/guides INIFRCF si fournis par l'auteur.

## Décisions prises sans attendre (cf. DECISIONS.md)
- D-02 MYP = cours de l'auteur ; D-03 NCERT comme équivalent NEM ; D-04 réforme 2025-2026 ; D-05 secondaire « à vérifier » ; D-06 magnitude vs abacus à traiter dans les « Lien maths » ; D-07 toolchain PDF/Word ; D-10 identifiants d'exercices `N{l}-U{u}-L{l}-{palier}{n}` (ex. N03-U02-L03-C07), matrice et glossaire en CSV ; D-13 brouillon d'e-mail (non envoyé).

## Points à valider par l'auteur (avant Phase 2)
Q1 sommaires NEM ; Q2 PDF INIFRCF 2020 ; Q3 gel sur référentiels 2004–2021 ; Q4 logo du centre pour couvertures ; Q5 devenir des 66 Mo de PDF MYP dans le dépôt ; Q6 envoi des rapports de phase par e-mail. **Aucun élément copié d'une œuvre existante ; aucune mention d'approbation/certification nulle part.**
