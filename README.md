# tiroir-des-habitudes

## Le Carnet : articles des applis à venir

Un article sans `date` dans `outils/carnet/articles.py`, ou dont l'appli n'a pas encore d'`url` dans `outils/carnet/applis.py`, reste caché. À la sortie d'une appli : renseigner son `url`, relire le `cta` de ses articles, puis leur donner une date.

Dans l'appli, un seul feuillet « Le Carnet » par écran, au moment utile, et que l'on peut masquer. L'appli lit `https://tiroirdeshabitudes.com/carnet/articles.json` et n'affiche le feuillet que si l'article (`slug`) y figure : pas de date à recopier, pas de lien mort.
