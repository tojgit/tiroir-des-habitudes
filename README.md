# tiroir-des-habitudes

## L'appli « C'était quand ? » (`cetait-quand/`)

Elle vit dans ce dépôt, à l'adresse https://tiroirdeshabitudes.com/cetait-quand/. Pas de compte : tout est dans le `localStorage` du navigateur (clé `cetaitQuand.v1`).

- `dessins.js` : les vignettes ; `appli.js` : tout le reste ; `style.css` : les styles.
- À chaque nouvelle version, changer `VERSION` dans `appli.js` et le numéro de `CACHE` dans `sw.js`, sinon les téléphones gardent l'ancienne.
- L'adresse est partagée avec le site et les autres applis en dossier : garder un préfixe propre pour les clés et les caches, et n'effacer que les siens.
