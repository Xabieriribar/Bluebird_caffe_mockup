# Bluebird Café — Design System

Identité visuelle du site **bluebirdcafe.ch** (Rue Centrale 29, 1003 Lausanne), version 1 — juin 2026.

## Principe

Tout vient de la salle. Les photos du lieu (bar en cuivre, murs bleu pétrole,
devanture vert bouteille, enseigne crème, ardoises à la craie, lumière laiton)
fournissent la palette, la hiérarchie et l'élément signature. Aucune couleur,
aucune photo de stock.

## 1. Couleurs

| Token | Hex | Origine | Usage |
|---|---|---|---|
| `--petrol-950` | `#0D1D24` | murs, le soir | fonds sombres, héros |
| `--petrol-900` | `#132933` | murs | pied de page |
| `--petrol-700` | `#2C5260` | le mur lui-même | surfaces pétrole |
| `--petrol-300` | `#8FB0BA` | reflets | texte secondaire sur sombre |
| `--green-900` | `#223227` | devanture | bandeau d'enseigne (header) |
| `--green-950` | `#18241C` | boiseries | ardoises (chalkboards) |
| `--copper-600` | `#B0663C` | colonne, bar | **accent principal, CTA** |
| `--copper-700` | `#94512E` | cuivre ombré | liens, survols |
| `--brass` | `#E2A85B` | ampoules laiton | focus ring, accents sur sombre |
| `--cream-50` | `#F6F1E5` | enseigne, marbre | fond de page, cartes |
| `--ink-900` | `#1B272B` | — | texte sur clair |

Contraste : copper-600 sur cream-50 et brass sur petrol-950 passent AA pour
le texte large et les éléments d'interface ; le corps de texte utilise ink-900
sur crème et cream-50 sur pétrole.

## 2. Typographie

| Rôle | Fonte | Pourquoi |
|---|---|---|
| Titres | **Fraunces** (400–600, italique) | écho au lettrage serif de l'enseigne de façade |
| Texte | **Karla** (400/500/700) | grotesque humaniste, voix de service claire |
| Notes craie | **Caveat** (600) | les ardoises de la vitrine — avec parcimonie (1–2 par page) |

Échelle : 12 / 14 / 17 / 20 / 26 / 34 / 48 px, héros fluide
`clamp(2.75rem, 6.5vw, 4.75rem)`. Letterspacing d'enseigne `0.22em`
réservé au nom de la marque ; eyebrows en `0.18em`.

## 3. Élément signature : la colonne de cuivre

La colonne cuivrée au centre de la salle devient un dispositif structurel :

- bande verticale en dégradé cuivre (`--copper-column`) séparant le héros ;
- entrée de chaque bloc d'information (`.copper-rule`) ;
- liseré supérieur des cartes de menu (`border-image`).

C'est le seul endroit où le dégradé est permis ; partout ailleurs, aplats.

## 4. Composants

- **Header « enseigne »** : bandeau vert bouteille, marque en capitales
  espacées, sous-titre « Lunch · Dinner · Brunch » (repris de la façade).
- **Boutons** : `btn--copper` (action principale, toujours « Réserver une
  table »), `btn--ghost` / `btn--ghost-dark` (secondaire).
- **Carte (`.carte`)** : carte crème, liseré cuivre, lignes plat–prix avec
  pointillés ; prix en Fraunces cuivre.
- **Ardoise (`.chalkboard`)** : fond vert très sombre, cadre cuivre, titre
  Caveat légèrement incliné ; horaires en tableau, dimanche/brunch en laiton.
- **Cartes d'offre (`.offer-card`)** : photo 4:3 + horaire en eyebrow +
  lien d'action.

## 5. Imagerie

Photos du lieu uniquement (13 récupérées du site d'origine, voir
`site/assets/img/`). Ambiance → fonds sombres avec voile pétrole
(dégradé 92 % → 35 %). Assiettes → sections claires. Jamais de photo
sous le texte courant sans voile.

## 6. Accessibilité & mouvement

- Focus visible (`outline` laiton 2px) sur tout élément interactif.
- Skip-link, `aria-current` sur la navigation, landmarks.
- Révélations au défilement uniquement si
  `prefers-reduced-motion: no-preference` ; transitions ≤ 650 ms.
- Navigation mobile : bouton `aria-expanded`, menu refermé au clic.

## Fichiers

- `site/assets/css/tokens.css` — tous les tokens (source de vérité)
- `site/assets/css/main.css` — composants et mises en page
- `site/design-system.html` — styleguide vivant
