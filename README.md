# tiroir-des-habitudes

## Appli « Où je l'ai mis ? » (`ou-je-l-ai-mis/`)

L'appli a son propre dépôt, `tojgit/ou-je-l-ai-mis`, et son adresse, https://ou-je-l-ai-mis.tiroirdeshabitudes.com/. Ce dossier ne garde que l'ancienne adresse : une redirection, un service worker qui se retire, et `transfert.html`, qui envoie à l'appli les objets restés ici. À supprimer après le 30/06/2027.

## L'appli « C'était quand ? » (`cetait-quand/`)

Elle vit dans ce dépôt, à l'adresse https://tiroirdeshabitudes.com/cetait-quand/. Pas de compte : tout est dans le `localStorage` du navigateur (clé `cetaitQuand.v1`).

- `dessins.js` : les vignettes ; `appli.js` : tout le reste ; `style.css` : les styles.
- À chaque nouvelle version, changer `VERSION` dans `appli.js` et le numéro de `CACHE` dans `sw.js`, sinon les téléphones gardent l'ancienne.
- L'adresse est partagée avec le site et les autres applis en dossier : garder un préfixe propre pour les clés et les caches, et n'effacer que les siens.
