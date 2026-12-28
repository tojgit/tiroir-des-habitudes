# tiroir-des-habitudes

## Appli « Où je l'ai mis ? »

Dossier `ou-je-l-ai-mis/`, en ligne sur https://tiroirdeshabitudes.com/ou-je-l-ai-mis/. Un seul fichier `index.html`, sans étape de construction.

- Nouvelle version : changer `VERSION` dans `index.html` et le numéro du cache dans `sw.js`.
- L'adresse est commune au site et aux autres applis de ce dépôt : clés `ouJeLaiMis.v1…` (localStorage), base `ou-je-l-ai-mis` (IndexedDB, photos), caches `ou-je-l-ai-mis-…`. Ne pas les renommer, les objets des utilisateurs y sont.
- Les feuillets du Carnet n'apparaissent que si l'article est dans `carnet/articles.json`.
- Essais : `python3 -m http.server 8140 &` puis `node outils/tests/ou-je-l-ai-mis.js`.

## L'ancienne adresse de « C'était quand ? » (`cetait-quand/`)

L'appli a son dépôt, `cetait-quand`, et son sous-domaine. Ce dossier ne garde qu'une page qui y envoie les visiteurs avec la liste de leur appareil, et un `sw.js` qui retire l'ancienne version installée. À conserver.
