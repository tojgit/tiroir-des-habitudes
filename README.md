# tiroir-des-habitudes

## L'appli « C'était quand ? » (`cetait-quand/`)

Elle vit dans ce dépôt, à l'adresse https://tiroirdeshabitudes.com/cetait-quand/. Pas de compte : tout est dans le `localStorage` du navigateur (clé `cetaitQuand.v1`).

- `dessins.js` : les vignettes ; `appli.js` : tout le reste ; `style.css` : les styles.
- À chaque nouvelle version, changer `VERSION` dans `appli.js` et le numéro de `CACHE` dans `sw.js`, sinon les téléphones gardent l'ancienne.
- L'adresse est partagée avec le site et les autres applis en dossier : garder un préfixe propre pour les clés et les caches, et n'effacer que les siens.

## Le Carnet : articles des applis à venir

Un article sans `date` dans `outils/carnet/articles.py`, ou dont l'appli n'a pas encore d'`url` dans `outils/carnet/applis.py`, reste caché. À la sortie d'une appli : renseigner son `url`, relire le `cta` de ses articles, puis leur donner une date.

Dans l'appli, un seul feuillet « Le Carnet » par écran, au moment utile, et que l'on peut masquer. L'appli lit `https://tiroirdeshabitudes.com/carnet/articles.json` et n'affiche le feuillet que si l'article (`slug`) y figure : pas de date à recopier, pas de lien mort.
