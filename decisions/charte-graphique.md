# Charte graphique — Collection Abacus Mental Math
*Abacus Mental Math Center of Benin · Auteur : Moukoddim SADIKOU (Mathematics and abacus Teacher) · Phase 2 (Fondations), 29/11/2026 · Validée avec le plan directeur et les modèles de pages. Aucun élément copié d'une œuvre existante. Aucune mention d'approbation/certification.*

## 1. Identité et signature
- **Nom** : *Abacus Mental Math* (collection) — sous-titre par niveau : *Niveau N — Classe EN / Classe BJ*.
- **Auteur / publisher** : Moukoddim SADIKOU — Mathematics and abacus Teacher · Abacus Mental Math Center of Benin.
- **Mention d'indépendance** (obligatoire sur chaque page légale) : « Ouvrage indépendant, sans affiliation ni endorsement de l'IBO ni d'un éditeur tiers ; les références MYP servent au rattachement curriculaire uniquement. » / « Independent publication; references to the MYP are for curriculum alignment only. »
- **Logo du centre** : emplacement réservé (voir §8). **Aucun logo n'est dessiné en l'absence du fichier fourni par l'auteur (Q4).**
- Aucune mention « approuvé / certifié / officiel / validé par… » n'apparaît nulle part dans la collection.

## 2. Palette

### 2.1 Palette de collection (base)
| Rôle | Nom | Hex | Usage |
|------|-----|-----|-------|
| Encre primaire | Ink | `#22303A` | texte principal, cadres, contours personnages |
| Primaire | Deep teal | `#155E75` | billes terre, Vois, éléments structurants |
| Primaire foncé | Petrol | `#123F3C` | niveau 10, fonds sombres sobres |
| Accent 1 | Sunflower | `#F2A104` | numéros d'exercice, « Lien maths », énergie |
| Accent 2 | Terracotta | `#C8442C` | billes ciel, alertes pédagogiques douces |
| Accent 3 | Coral | `#FF6B4A` | niveau 3, chaleur |
| Papier | Cream | `#FBF7EF` | fond de page (jamais 100 % blanc) |
| Cadre interne | Parchment | `#EDE6D6` | cadre de l'abacus, zones d'exercice |
| Filet | Stone | `#8A8A7A` | tiges, filets fins |
| Succès | Forest | `#2E8B57` | cases « Je peux… / I can… » cochées |

### 2.2 Couleur dominante par niveau (60/30/10)
Couleur dominante en fond d'ouverture d'unité (aplat ≤ 15 % de la page) ; le ink reste le texte.
| # | Niveau | Dominante | Accent local | Ton |
|---|--------|-----------|--------------|-----|
| 1 | KG | `#FFD23F` (soleil) | `#F2A104` | très vif, très coloré |
| 2 | Grade 1 | `#FF9F1C` (orange) | `#FF6B4A` | vif |
| 3 | Grade 2 | `#FF6B4A` (corail) | `#C8442C` | vif |
| 4 | Grade 3 | `#E84A5F` (framboise) | `#C8442C` | franc |
| 5 | Grade 4 | `#C44569` (vin) | `#F2A104` | affirmé |
| 6 | Grade 5 | `#9B5DE5` (violet) | `#F2A104` | énergique |
| 7 | Grade 6 | `#6A4C93` (violet profond) | `#F2A104` | installé |
| 8 | Grade 7 | `#2A9D8F` (teal green) | `#F2A104` | sobre |
| 9 | Grade 8 | `#1D6F73` (pétrole) | `#F2A104` | mature |
| 10 | Grade 9 | `#123F3C` (petrol profond) | `#F2A104` | épuré, 15–18 ans d'âge d'esprit |

### 2.3 Noir et blanc (photocopie)
- Aucun aplat > 15 % de la page. Les niveaux sombres (8–10) utilisent la dominante en **filets et titres**, jamais en fond plein.
- Billes : la bille ciel porte un **point clair central**, la bille terre une **ligne claire centrale** (déjà dans le générateur, `assets/abacus.py`). En niveaux de gris, ciel ≈ 45 % noir, terre ≈ 70 % noir : toujours distinguables sans couleur.
- Les couleurs d'onglets (Touche/Vois/Calcule) sont doublées d'**icônes** et d'une **étiquette textuelle** : aucun code couleur seul.

### 2.4 Contraste
Texte ink sur cream : ratio > 12:1. Blanc sur `#155E75`, `#123F3C`, `#6A4C93` : > 7:1. Texte ink sur `#FFD23F`/`#FF9F1C`/`#F2A104` : > 8:1. Jamais de texte fin sur `#FF6B4A` (accent seulement en bold ≥ 14 pt).

## 3. Typographie
- **Corps** : *Source Serif 4* (OFL, si fournie par l'auteur) sinon **DejaVu Serif** (licence Bitstream Vera, déjà embarquée dans le build).
- **Titres et étiquettes** : *Inter* (OFL, si fournie) sinon **DejaVu Sans Bold** (build).
- **Chiffres d'exercices / IDs** : **DejaVu Sans Mono**.
- Tailles minimales de corps de texte : **KG 18 pt** ; N2–N3 14 pt ; N4–N6 12 pt ; N7–N10 11 pt. KG : maximum 2 lignes de texte par bloc.
- Bilingue : **FR d'abord, EN ensuite** ; titres/consignes courtes sur deux lignes (FR 1re, EN 2e) ; explications longues en **deux colonnes parallèles** (FR à gauche, EN à droite) ; **même numérotation dans les deux langues** ; KG : étiquettes bilingues uniquement.
- Anglais britannique (colour, metre, programme terms…), to match Oxford/MYP conventions ; français standard (orthographe de référence).

## 4. Grille et mise en page (A4 portrait)
- Marges : 16 mm (KG : 14 mm) ; fond de page `#FBF7EF` plein cadre (pas de marge perdue).
- **En-tête** (filet `#22303A` 1 pt) : à gauche *Abacus Mental Math — Niveau N · Classe EN/BJ* ; à droite pictogramme de l'abacus miniature + nom du centre en capitales espacées.
- **Pied** : à gauche titre du livre en italique ; à droite numéro de page en DejaVu Sans Bold, coin extérieur (photocopie recto-verso).
- **Onglets latéraux** (parallèles à la couture) : Toucher / See it (terracotta), Vois / See it (teal), Calcule / Solve it (sunflower), Révision (forest). KG : pictogrammes seuls.
- **Interlignes** : 1,25 corps ; texte justifié à 0,5 de blanc max ; pas de césure en titres.

### 4.1 Gabarit d'ouverture d'unité
1. Bandeau pleine largeur (≤ 15 % page) couleur dominante du niveau + **grande illustration** (scène abacus, personnages).
2. Titre d'unité FR en grandes capitales Inter bold / Titre EN juste dessous en italique serif.
3. Encadré « **Dans ta classe / In your class** » (fond `#EDE6D6`, filet ink) : annonce du lien maths en langage simple (« Ici, tu vas t'entraîner à… / Here you will practise… »).
4. Objectifs « **Je peux… / I can…** » (3–5 puces, case à cocher).
5. Bas de page : chemin de l'unité (leçons L1…Ln avec pictogrammes) + temps estimé.

### 4.2 Gabarit de leçon (ordre imposé)
1. **Touche / Touch it** (onglet terracotta) : manipulation réelle ; étape par étape, **une illustration d'abacus par geste** (SVG généré, jamais dessiné main) ; gestes numérotés ①②③…
2. **Vois / See it** (onglet teal) : mêmes exemples sur abacus **dessiné** avec position des billes **avant et après** chaque geste (2 dessins côte à côte).
3. **Calcule / Solve it** (onglet sunflower) : exercices guidés (corrigé partiel écrit) puis autonomes, en trois paliers avec en-têtes E/C/D et identifiants (`N03-U02-L03-C07`). Place d'écriture : lignes/cases ≥ 9 mm.
4. **Lien maths / Math Link** (fond `#F2A104` 12 %, filet sunflower) : la notion en langage simple + **5 à 10 exercices de maths** ; jamais une « grosse » notion : seulement le rattachement à la classe (estimation, décomposition, vérification — D-06).
5. **Flash mental / Mental Flash** (pictogramme chronomètre) : 10 calculs rapides, temps cible annoncé (ex. « vise 90 secondes / aim for 90 seconds »).
6. **Jeu / Game** (pictogramme dé) : un jeu par leçon ; règles FR puis EN en ≤ 6 lignes.
7. **Auto-évaluation** : « Je peux… / I can… » + case. KG : smileys.

### 4.3 Gabarits récurrents
- **Encadré orange « Attention / Watch out »** (filet `#C8442C`) : piège classique (ex. « on n'emprunte pas une dizaine si la colonne est déjà nulle »).
- **Encadré « Indice / Hint »** (filet forest) : stratégie avant calcul.
- **Encadré « Competition corner »** (Niveau ≥ 6) : au format des épreuves (10 min Abacus / 10 min Anzan / 5 min Flash).
- **Révision / Revision** (fin d'unité) : double page de réactivation 20 % + test d'unité (barème /20 + corrigé en fin de livre).
- **Coin Anzan / Anzan corner** : 10 séquences par unité à partir du Niveau 6, sur abacus imaginé (consignes FR/EN, ordre oral).

## 5. Personnages guides (originaux, 100 % collection)
Fichiers : `assets/characters/{senami,dossou,maya,zan}.svg`. Style : **flat design**, contours `#22303A` 4,5 px, formes rondes, ombres plates. Aucune ressemblance avec un personnage existant (créations propres).
| Personnage | Rôle | Apparitions | Personnalité (FR / EN) |
|-----------|------|-------------|------------------------|
| **Sènami** | guide « Touche / Touch it » | leçons (étape 1), ouverture KG | garde les mains sur l'abacus ; calme, précise / keeps her hands on the abacus; calm and precise |
| **Dossou** | guide « Vois / See it » | leçons (étape 2), révisions | pointe les dessins d'abacus ; pose les « et si ? » / points at the drawings; asks "what if?" |
| **Maya** | guide « Calcule / Solve it » | leçons (étape 3), Liens maths | le crayon toujours prêt ; vérifie tout / pencil always ready; checks everything |
| **Zan** | mascotte anzan & compétition | Flash mental, Coin Anzan, épreuves blanches, Passerelle (niveaux ≥ 6) | un petit abacus bavard qui « voit » les nombres / a chatty little abacus who "sees" the numbers |
Sur KG, seuls Sènami, Dossou et Zan apparaissent (Maya arrive au Niveau 2). Niveau ≥ 7 : Zan domine les pages de compétition ; ton adulte, jamais d'enfantillages (D-08).
**Interdits** : ne jamais dessiner nos personnages dans un style concurrent ; ne jamais coller des yeux-boutons génériques « kawaii » standards ; ne jamais les faire tenir une marque tierce.

## 6. L'abacus dessiné (règle absolue)
- **Toujours** produit par `assets/abacus.py` (`abacus_svg(value, rods=17)`), jamais dessiné à la main ; le nombre de tiges est un paramètre (17 par défaut, toute la collection).
- Unité des valeurs : tiges étiquetées seulement dans les niveaux ≥ 4 (symboles u / d / c / m en bas de tige, DejaVu Sans Bold 10 pt) ; **point de la tige des unités toujours présent** (décimaux dès N6).
- Couleurs : bille ciel `#C8442C` (5), bille terre `#155E75` (1), barre `#3F4A3C`, cadre `#22303A`, fond `#EDE6D6`, tiges `#8A8A7A`.
- Chaque dessin est **relu par script** : la valeur lue depuis les positions de billes est comparée au nombre attendu (QA section 11, « 100 % »).
- Exemple de référence dans la collection : `assets/abacus.py` + aperçu `output/abacus-specimen.pdf` (Phase 3).

## 7. Iconographie (jeu d'icônes au trait, ink sur papier)
Interdits : icônes « clipart » génériques. Tous les pictogrammes sont des constructions géométriques simples en SVG (créés pour la collection) :
`touche` (main stylisée), `vois` (œil), `calcule` (crayon), `lien` (chaîne), `flash` (chrono), `jeu` (dé), `indice` (ampoule), `attention` (triangle), `check` (case cochée), `anzan` (dot antenne de Zan), `renvoi` (flèche de page), `minuteur` (sable), `fcm` (pièce FCFA stylisée), `corrige` (stylo-plume). Liste complète + SVG dans `assets/icons/` (Phase 3).

## 8. Gabarit de couverture (tous niveaux)
Recto : (1) **emplacement logo centre** — cadre réservé 42 × 42 mm, haut gauche, intérieur tireté avec la mention *« Emplacement réservé au logo du centere — fichier à fournir par l'auteur » / « Reserved space for the centre logo — to be supplied »* ; (2) titre *Abacus Mental Math* en Inter bold 44 pt, ink ; (3) niveau + classe : *Niveau 4 — Grade 3 / CE1* ; (4) grande illustration (personnages + abacus, pleine largeur bas) ; (5) nom de l'auteur en capitales espacées bas ; (6) mention « Bilingue FR/EN » + pictogrammes drapeaux textuels (FR | EN) sans drapeau national.
Verso : barre éditoriale (centre, ISBN placeholder), accroche FR/EN ≤ 40 mots, photo de l'abacus dessiné, **zone code-barres réservée** (cadre), ISBN fourni ultérieurement. Dos : titre + niveau + auteur vertical ; logo centre en bas (fichier à fournir).
KG : couverture plus « sticker » (gommettes à détacher en 4e de couverture). N7–N10 : couverture épurée, aucune gommette.

## 9. Charte appliquée — contrôle qualité (Phases 3–5)
- Chaque page exportée est relue : [ ] FR bloc = EN bloc (script parité) · [ ] IDs conformes · [ ] 17 tiges · [ ] point des unités visible si décimal · [ ] pas de texte coupé · [ ] noir & blanc lisible · [ ] lignes d'écriture présentes · [ ] licences polices embarquées · [ ] aucune mention interdite.
- Le rapport de contrôle de chaque niveau cite cette charte.

## 10. Fichiers de référence
- `assets/abacus.py` — générateur d'abacus (vérifié : round-trip 0…99999 + décimaux).
- `assets/characters/*.svg` — Sènami, Dossou, Maya, Zan (originaux).
- `decisions/glossaire.csv` — vocabulaire FR/EN appliqué partout (scripts QA).
- `decisions/alignement.csv` — 430 leçons × 3 programmes.
- `decisions/plan-directeur.md` — plan détaillé des 10 niveaux.
- `build/make_plan.py`, `build/plan_data.py` — sources reproductibles (ne pas éditer les CSV à la main).
