# tiroir-des-habitudes

## Appli « Où je l'ai mis ? » (`ou-je-l-ai-mis/`)

L'appli a son propre dépôt, `tojgit/ou-je-l-ai-mis`, et son adresse, https://ou-je-l-ai-mis.tiroirdeshabitudes.com/. Ce dossier ne garde que l'ancienne adresse : une redirection, un service worker qui se retire, et `transfert.html`, qui envoie à l'appli les objets restés ici. À supprimer après le 30/06/2027.

## L'ancienne adresse de « C'était quand ? » (`cetait-quand/`)

L'appli a son dépôt, `cetait-quand`, et son sous-domaine. Ce dossier ne garde qu'une page qui y envoie les visiteurs avec la liste de leur appareil, et un `sw.js` qui retire l'ancienne version installée. À conserver.

## Recrutement de testeurs (`testeurs/`)

Page écrite à la main, hors du plan du site (`noindex`), pour le test fermé de Fléchettes et compagnie sur le Play Store. À supprimer une fois l'appli publiée.

## Le Carnet : articles des applis à venir

Un article sans `date` dans `outils/carnet/articles.py`, ou dont l'appli n'a pas encore d'`url` dans `outils/carnet/applis.py`, reste caché. À la sortie d'une appli : renseigner son `url`, relire le `cta` de ses articles, puis leur donner une date.

Dans l'appli, un seul feuillet « Le Carnet » par écran, au moment utile, et que l'on peut masquer. L'appli lit `https://tiroirdeshabitudes.com/carnet/articles.json` et n'affiche le feuillet que si l'article (`slug`) y figure : pas de date à recopier, pas de lien mort.

Les neuf articles des nouvelles applis ont chacun leur mise en scène : champs `format` et `polices` dans `articles.py`, page dans `outils/carnet/formats/`, image de partage 1200 × 630 dans `carnet/og/<slug>.jpg`.

## Passage d'une page à l'autre (`passage/`)

`passage.css` et `passage.js` animent les changements de page du site : le tiroir ou la carte touché s'agrandit jusqu'au bandeau de la page, et s'y range au retour. Aucune bibliothèque : ce sont les transitions de page du navigateur (`@view-transition`). Un navigateur qui ne les connaît pas, ou un appareil en animations réduites, change de page comme avant. `gen.py` ajoute les deux fichiers aux pages qu'il produit ; une page écrite à la main doit les charger dans son `<head>`. Si un nouveau type de carte ou de bandeau apparaît, l'ajouter dans `carte()` ou `page()` de `passage.js`.

## Parties jouées (`applis/compteur.js`)

La page de Fléchettes et compagnie lit les totaux anonymes dans Supabase (`totaux_parties()`, SQL dans `fleches-pwa/supabase/compteur.sql`) à chaque visite. Rien ne s'affiche avant 500 parties ; le seuil est dans cette fonction. Le bloc vient du champ `compteur` dans `outils/carnet/applis.py`.
