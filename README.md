# tiroir-des-habitudes

## Appli « Où je l'ai mis ? » (`ou-je-l-ai-mis/`)

L'appli a son propre dépôt, `tojgit/ou-je-l-ai-mis`, et son adresse, https://ou-je-l-ai-mis.tiroirdeshabitudes.com/. Ce dossier ne garde que l'ancienne adresse : une redirection, un service worker qui se retire, et `transfert.html`, qui envoie à l'appli les objets restés ici. À supprimer après le 30/06/2027.

## L'ancienne adresse de « C'était quand ? » (`cetait-quand/`)

L'appli a son dépôt, `cetait-quand`, et son sous-domaine. Ce dossier ne garde qu'une page qui y envoie les visiteurs avec la liste de leur appareil, et un `sw.js` qui retire l'ancienne version installée. À conserver.

## Le Carnet : articles des applis à venir

Un article sans `date` dans `outils/carnet/articles.py`, ou dont l'appli n'a pas encore d'`url` dans `outils/carnet/applis.py`, reste caché. À la sortie d'une appli : renseigner son `url`, relire le `cta` de ses articles, puis leur donner une date.

Dans l'appli, un seul feuillet « Le Carnet » par écran, au moment utile, et que l'on peut masquer. L'appli lit `https://tiroirdeshabitudes.com/carnet/articles.json` et n'affiche le feuillet que si l'article (`slug`) y figure : pas de date à recopier, pas de lien mort.

Les neuf articles des nouvelles applis ont chacun leur mise en scène : champs `format` et `polices` dans `articles.py`, page dans `outils/carnet/formats/`, image de partage 1200 × 630 dans `carnet/og/<slug>.jpg`.
