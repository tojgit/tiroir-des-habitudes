# tiroir-des-habitudes

## Appli « Où je l'ai mis ? »

Dossier `ou-je-l-ai-mis/`, en ligne sur https://tiroirdeshabitudes.com/ou-je-l-ai-mis/. Un seul fichier `index.html`, sans étape de construction.

- Nouvelle version : changer `VERSION` dans `index.html` et le numéro du cache dans `sw.js`.
- L'adresse est commune au site et aux autres applis de ce dépôt : clés `ouJeLaiMis.v1…` (localStorage), base `ou-je-l-ai-mis` (IndexedDB, photos), caches `ou-je-l-ai-mis-…`. Ne pas les renommer, les objets des utilisateurs y sont.
- Les feuillets du Carnet n'apparaissent que si l'article est dans `carnet/articles.json`.
- Essais : `python3 -m http.server 8140 &` puis `node outils/tests/ou-je-l-ai-mis.js`.

## L'appli « C'était quand ? » (`cetait-quand/`)

Elle vit dans ce dépôt, à l'adresse https://tiroirdeshabitudes.com/cetait-quand/. Sans compte, tout est dans le `localStorage` du navigateur (clé `cetaitQuand.v1`). Avec un compte (le même que les autres applis), la liste est aussi dans Supabase.

- `dessins.js` : les vignettes ; `compte.js` : compte, groupes, synchro et rappels ; `appli.js` : tout le reste ; `style.css` : les styles ; `sw.js` : hors réseau et texte des notifications.
- Côté serveur, dans `outils/cetait-quand/` : `schema.sql` (tables et fonctions `cq_*`), `fonction/index.ts` (fonction Supabase `cetait-quand-rappels`, sans vérification du JWT), `tache.sql` (envoi toutes les 15 minutes). Les tables ne s'ouvrent à personne directement : tout passe par les fonctions `cq_*`, qui vérifient les droits.
- L'adresse `https://tiroirdeshabitudes.com/cetait-quand/` doit figurer dans les « Redirect URLs » de Supabase Auth.
- À chaque nouvelle version, changer `VERSION` dans `appli.js` et le numéro de `CACHE` dans `sw.js`, sinon les téléphones gardent l'ancienne.
- L'adresse est partagée avec le site et les autres applis en dossier : garder un préfixe propre pour les clés et les caches, et n'effacer que les siens.
