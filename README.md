# Bluebird Café — refonte du site

Refonte complète du site du [Bluebird Café](https://www.bluebirdcafe.ch/)
(Rue Centrale 29, 1003 Lausanne), construite à partir des contenus et photos
de leur présence en ligne existante.

- **`bluebird/site/`** — le nouveau site statique (HTML/CSS/JS, sans build)
- **`bluebird/DESIGN-SYSTEM.md`** — le design system (palette tirée de la
  salle : murs pétrole, colonne de cuivre, devanture vert bouteille)
- **`bluebird/site/design-system.html`** — styleguide vivant
- **`bluebird/scrape/`** — miroir du site d'origine (référence)
- **`bluebird/screenshots/`** — captures desktop + mobile de chaque page
- **`bluebird/verify_site.py`** — script Playwright : navigation complète
  et captures d'écran

Déployé sur GitHub Pages à chaque push sur `master`
(workflow `.github/workflows/deploy-pages.yml`).

## Lancer en local

```bash
python3 -m http.server 8000 --directory bluebird/site
```
