# Les applis du Tiroir des Habitudes : une seule liste pour la page d'accueil et les pages d'applis.
# Après une modification, lancez « python3 outils/carnet/gen.py ».
# - Les champs id, name, status, cat, color, short, desc, detail, url alimentent les cartes de l'accueil.
# - Une appli « Disponible » avec un champ "page" a sa propre page : applis/<page>/ (texte, captures, questions).
# - Les captures sont dans applis/captures/ (téléphone, 390 × 780, en 2x).
# - "sous_titre" : ligne sous le nom, en haut de la page de l'appli. "autres_noms" : noms courts ou anciens, pour Google.
# - "logo" : icône de l'appli dans applis/logos/ (<nom>.png, 192 × 192, copie de l'icône du dépôt de l'appli).
#   Sans logo, la carte garde son quart de cercle de couleur.
# - "video" : nom de la vidéo de présentation dans applis/videos/ (<nom>.mp4 + affiche <nom>.jpg, verticale 720 × 1280),
#   affichée dans l'encart de la fiche ouverte sur l'accueil.
APPS=[
{"id":"seances","name":"Pompes et compagnie","status":"Disponible","cat":"Santé & sport","color":"#5a3a70",
 "logo":"seances",
 "video":"seances",
 "short":"Séances de musculation et de poids du corps, Pilates inclus, avec une carte à partager.",
 "desc":"Des séances guidées au poids du corps, avec des thèmes variés et une carte récapitulative à partager.",
 "detail":"Le Pilates et les étirements sont inclus. L'appli fonctionne hors connexion.",
 "url":"https://seances.tiroirdeshabitudes.com/",
 "page":"seances-poids-du-corps","sous_titre":"Séances de sport à la maison","autres_noms":["Pompes & Cie","Séances poids du corps"],"accent":"#5a3a70","categorie_schema":"HealthApplication",
 "titre_page":"Pompes et compagnie : séances de sport à la maison, au poids du corps",
 "meta":"Appli gratuite de séances au poids du corps : full body, abdos, cardio, Pilates, étirements. Minuteur guidé à la voix, 3 niveaux, sans publicité, hors connexion.",
 "intro":"Choisissez un thème et votre niveau du jour : l’appli compose une séance complète, avec échauffement, circuit et retour au calme, puis vous guide à la voix exercice après exercice. Pas besoin de matériel, mais si vous avez une kettlebell ou des haltères, elle s’en sert.",
 "sections":[
  ("Une séance prête en deux gestes","""<p>Sept thèmes au choix : <b>Full body</b>, <b>Haut du corps</b>, <b>Bas du corps</b>, <b>Abdos &amp; gainage</b>, <b>Étirements &amp; gainage doux</b>, <b>Pilates</b> et <b>Cardio</b>. Pour chaque thème, l’appli tire un exercice par type de mouvement, en évitant ceux de vos dernières séances, pour varier sans y penser.</p>
<p>Trois niveaux règlent le rythme : <b>Doux</b> (30 s d’effort, 30 s de récupération, 2 tours) pour une reprise ou un jour de petite forme, <b>Normal</b> (40 s / 20 s, 3 tours) pour la séance classique, <b>Intense</b> (45 s / 15 s, 4 tours) pour les jours de grande motivation.</p>"""),
  ("Des programmes étape par étape","""<p>Vous préférez être guidé sur plusieurs semaines ? Choisissez un programme : <b>La reprise</b>, <b>Ventre solide</b>, <b>Bras et dos</b>, <b>Jambes fortes</b>, <b>Du souffle</b> ou <b>Pilates pas à pas</b>. Chaque séance est une étape, et l’effort s’adapte à votre ressenti. On avance à son rythme : pas de calendrier, donc jamais de retard.</p>"""),
  ("Avec ou sans matériel","""<p>Cochez ce que vous avez sous la main : chaise ou banc, kettlebell, haltères, élastique, barre de traction, corde à sauter. Les exercices s’adaptent, et l’appli propose une charge conseillée quand un exercice se fait avec un poids. Un exercice vous gêne ? Excluez-le, il ne sera plus proposé.</p>"""),
  ("Un minuteur qui parle","""<p>Le minuteur annonce chaque exercice, compte l’effort et la récupération avec des bips et des vibrations, et montre une figurine de la position. La fiche détail explique chaque mouvement. En Pilates, chaque exercice a son rythme de respiration, rappelé pendant la position.</p>"""),
  ("Votre progression, à partager si vous voulez","""<p>Chaque séance terminée rejoint l’historique, avec des statistiques par zone du corps. À la fin, une carte image récapitule la durée, les exercices et l’effort, prête à être envoyée. Les indicateurs personnels (énergie, gêne, remarques) ne sont jamais partagés.</p>"""),
 ],
 "faq":[
  ("L’appli est-elle gratuite ?","Oui, entièrement, et sans publicité."),
  ("Faut-il créer un compte ?","Non. Un compte optionnel, par e-mail et sans mot de passe, sert seulement à retrouver son matériel et son historique sur plusieurs appareils."),
  ("Fonctionne-t-elle sans connexion ?","Oui. Une fois ouverte une première fois, ou installée sur l’écran d’accueil, elle fonctionne hors connexion."),
  ("Combien de temps dure une séance ?","Une demi-heure environ pour une séance Full body au niveau Normal, moins en Doux. La durée estimée s’affiche avant de commencer."),
 ],
 "captures":[("seances-1.jpg","Choix du thème en séance libre, ou d’un programme étape par étape"),("seances-2.jpg","Minuteur guidé, avec le personnage 3D qui montre l’exercice"),("seances-3.jpg","Fiche de l’exercice : le personnage 3D se tourne avec le doigt")]},
{"id":"flechettes","name":"Fléchettes et compagnie","status":"Disponible","cat":"Divertissement","color":"#5b7083",
 "logo":"flechettes",
 "compteur":True,
 "video":"flechettes",
 "short":"Compter les points d'une partie de fléchettes, sans rien noter sur papier.",
 "desc":"Un compteur de fléchettes pour suivre chaque volée et le score de chaque joueur.",
 "detail":"Compte, amis et classement optionnels. Fonctionne hors connexion.",
 "url":"https://flechettes.tiroirdeshabitudes.com/",
 "page":"flechettes","sous_titre":"Le compteur de points","autres_noms":["Fléchettes"],"accent":"#5b7083","categorie_schema":"GameApplication",
 "titre_page":"Fléchettes et compagnie : compteur de points gratuit, 501, Cricket, Killer",
 "meta":"Compteur de fléchettes gratuit : 301, 501, 701, Cricket, Killer, Shanghai, Baseball et entraînements. Finishs proposés, statistiques, sans publicité.",
 "intro":"Posez le téléphone près de la cible et touchez simplement la case touchée : simple, double ou triple. L’appli calcule le reste, propose le finish et garde les statistiques de chaque joueur. Plus de calcul mental ni de tableau griffonné.",
 "sections":[
  ("Tous les jeux de fléchettes classiques","""<ul>
<li><b>X01</b> : 301, 501 ou 701, avec sortie double, entrée double, manches et sets. Handicap et équipes en 2 contre 2.</li>
<li><b>Cricket</b> : fermer du 15 au 20 et le Bull, variante cut-throat incluse.</li>
<li><b>Killer</b> : chacun son numéro, devenez killer puis éliminez les autres.</li>
<li><b>Shanghai</b> : un numéro par tour, et victoire immédiate sur simple, double et triple en une volée.</li>
<li><b>Baseball</b> : 9 manches, une cible par manche.</li>
</ul>"""),
  ("Des modes pour s’entraîner","""<p>Le <b>Tour du cadran</b> (de 1 à 20 puis le Bull), le <b>Count-up</b> (le plus de points sur un nombre de tours fixé) et l’<b>Entraînement finish</b>, où l’appli donne un score à fermer en trois fléchettes sur un double. Idéal pour apprendre les finishs du 501.</p>"""),
  ("Des statistiques qui motivent","""<p>Moyenne par volée, meilleurs scores, marques par tour au Cricket, évolution dans le temps, et des distinctions à débloquer comme le Shanghai ou le Cheval blanc. Les profils des joueurs sont gardés d’une partie à l’autre.</p>"""),
 ],
 "faq":[
  ("L’appli est-elle gratuite ?","Oui, sans publicité et sans achat dans l’appli."),
  ("Faut-il une cible électronique ?","Non. L’appli sert avec n’importe quelle cible : on saisit les fléchettes à la main, en un toucher chacune."),
  ("Peut-on jouer à plusieurs ?","Oui, seul pour s’entraîner ou à plusieurs, et en équipes au X01 et au Cricket. Un compte optionnel permet d’ajouter des amis et un classement."),
  ("Fonctionne-t-elle sans connexion ?","Oui, une fois ouverte une première fois ou installée sur l’écran d’accueil."),
 ],
 "captures":[("flechettes-1.jpg","Choix du jeu : X01, Cricket, jeux de soirée et entraînements, à distance ou en tournoi"),("flechettes-2.jpg","Partie de 501 en cours : saisie des fléchettes et scores des joueurs"),("flechettes-3.jpg","Fin d’un tournoi : le vainqueur, son parcours et ses chiffres")]},
{"id":"scores","name":"Score de jeux","status":"Disponible","cat":"Divertissement","color":"#5b7083",
 "video":"scores",
 "logo":"scores",
 "short":"Les points du Tarot, de la Belote, du Skyjo, du Yams ou du Mölkky, sans papier.",
 "desc":"Choisissez le jeu, ajoutez les joueurs et notez les points : l’appli fait les totaux et annonce le gagnant.",
 "detail":"Historique des parties, compte et amis optionnels. Fonctionne hors connexion.",
 "url":"https://scores.tiroirdeshabitudes.com/",
 "page":"score-de-jeux","accent":"#e63946","categorie_schema":"GameApplication",
 "titre_page":"Score de jeux : feuille de score gratuite pour le Tarot, la Belote, le Skyjo et le Yams",
 "meta":"Feuille de score gratuite pour 35 jeux : Tarot, Belote, Coinche, Skyjo, Yams, Uno, Mölkky, Pétanque… Totaux automatiques, historique, sans publicité.",
 "intro":"Choisissez le jeu, ajoutez les joueurs, puis notez les points de chaque manche : l’appli fait les totaux, applique les règles du jeu et annonce le gagnant. Une feuille de score qui ne se perd pas et ne se trompe pas dans les additions.",
 "sections":[
  ("35 jeux prêts à compter","""<ul>
<li><b>Cartes</b> : Tarot, Belote, Coinche, Skyjo, Uno, Rami, 6 qui prend !, Président, Papayoo, Dutch, Dame de pique, Wizard, Barbu, Mille Bornes, Flip 7, Golf.</li>
<li><b>Dés</b> : Yams, avec la grille complète et le bonus.</li>
<li><b>Plateau</b> : Scrabble, Rummikub, Triominos, Qwirkle, Dominos, Catan, Splendor, Les Aventuriers du Rail, Kingdomino.</li>
<li><b>Ambiance</b> : Time’s Up, Pictionary, Dobble, quiz et blind test.</li>
<li><b>Extérieur</b> : Mölkky (50 pile, retour à 25, trois ratés éliminent), Pétanque, Palet et Cornhole.</li>
<li><b>Score libre</b> : des points par manche pour n’importe quel autre jeu, en équipes si besoin.</li>
</ul>"""),
  ("Les règles de chaque jeu intégrées","""<p>Chaque jeu connaît son objectif : partie en 1000 points à la Belote, fin à 100 au Skyjo où le plus bas gagne, 66 au 6 qui prend !. Un rappel des règles et une aide à la saisie sont toujours à portée de main. Tout reste réglable : objectif, score le plus bas gagnant, équipes.</p>"""),
  ("Historique et joueurs habituels","""<p>Les joueurs sont gardés d’une partie à l’autre, et chaque partie terminée rejoint l’historique. Un compte optionnel permet de retrouver ses parties sur plusieurs appareils et de jouer avec des amis.</p>"""),
 ],
 "faq":[
  ("L’appli est-elle gratuite ?","Oui, sans publicité et sans achat dans l’appli."),
  ("Mon jeu n’est pas dans la liste, que faire ?","Choisissez « Score libre » : des points par manche, un objectif si vous voulez, et le plus haut ou le plus bas score qui gagne."),
  ("Combien de joueurs ?","Cela dépend du jeu : de 1 à 12 joueurs en Score libre, 3 à 5 au Tarot, 2 à 8 au Skyjo."),
  ("Fonctionne-t-elle sans connexion ?","Oui, une fois ouverte une première fois ou installée sur l’écran d’accueil."),
 ],
 "captures":[("scores-1.jpg","L’accueil et ses deux portes : la ludothèque et la salle de jeux"),("scores-2.jpg","La ludothèque : choix du jeu parmi les cartes, les dés, le plateau et l’extérieur"),("scores-3.jpg","Partie de Tarot à quatre : la course des pions et le carnet des manches")]},
{"id":"rangement","name":"Où je l'ai mis ?","status":"Disponible","cat":"Quotidien","color":"#17505e",
 "logo":"ou-je-l-ai-mis",
 "short":"Retrouver ce qu'on range rarement : on cherche, la lampe de la bonne pièce s'allume.",
 "desc":"Notez où vous rangez passeports, clé de secours ou guirlandes. Le jour venu, cherchez : la maison s'éteint et la lampe de la bonne pièce s'allume.",
 "detail":"Compte facultatif : sans lui, tout reste sur votre téléphone. Fonctionne hors connexion.",
 "url":"https://ou-je-l-ai-mis.tiroirdeshabitudes.com/",
 "page":"ou-je-l-ai-mis","accent":"#17505e","categorie_schema":"LifestyleApplication",
 "titre_page":"Où je l’ai mis ? L’appli gratuite pour retrouver les objets rangés chez soi",
 "meta":"Appli gratuite pour noter où sont rangés passeports, clé de secours, guirlandes ou papiers, et les retrouver en deux secondes. Sans publicité, compte facultatif.",
 "intro":"On range bien les choses qu’on utilise peu, puis on oublie où. Notez-le en quelques gestes au moment de ranger. Le jour où vous cherchez, une maison vue en coupe s’éteint et la lampe de la bonne pièce s’allume, avec l’endroit exact.",
 "sections":[
  ("Ranger en quelques gestes","""<p>Choisissez l’objet dans une liste de plus de cinquante idées (passeports, carte grise, rallonge, appareil à raclette, guirlandes de Noël…) ou écrivez son nom. Touchez la pièce, précisez l’endroit si vous voulez, et ajoutez une photo avec un repère là où il se trouve.</p>"""),
  ("Retrouver sans chercher","""<p>Tapez quelques lettres, même avec une faute de frappe : l’appli ouvre la bonne pièce et montre l’objet. Sur les navigateurs qui le permettent, vous pouvez aussi le demander à la voix.</p>"""),
  ("Perdu, et jamais noté ? L’enquête","""<p>Écrivez ce que vous cherchez. Les pièces les plus probables s’allument et l’appli propose un endroit à la fois : « Pas là », ou « Trouvé ! ». L’objet se range alors tout seul à cet endroit. Et si c’est vraiment perdu, elle vous dit quoi faire.</p>
<p>Lancez-la tout de suite, sans rien installer :</p>
<ul>
<li><a href="https://ou-je-l-ai-mis.tiroirdeshabitudes.com/perdu/cles/">J’ai perdu mes clés</a></li>
<li><a href="https://ou-je-l-ai-mis.tiroirdeshabitudes.com/perdu/doudou/">Le doudou est perdu</a></li>
<li><a href="https://ou-je-l-ai-mis.tiroirdeshabitudes.com/perdu/carte-vitale/">J’ai perdu ma carte Vitale</a></li>
<li><a href="https://ou-je-l-ai-mis.tiroirdeshabitudes.com/perdu/carte-identite/">J’ai perdu ma carte d’identité</a></li>
<li><a href="https://ou-je-l-ai-mis.tiroirdeshabitudes.com/perdu/permis-de-conduire/">J’ai perdu mon permis de conduire</a></li>
<li><a href="https://ou-je-l-ai-mis.tiroirdeshabitudes.com/perdu/carte-grise/">J’ai perdu ma carte grise</a></li>
<li><a href="https://ou-je-l-ai-mis.tiroirdeshabitudes.com/perdu/passeport/">J’ai perdu mon passeport</a></li>
<li><a href="https://ou-je-l-ai-mis.tiroirdeshabitudes.com/perdu/">Retrouver un autre objet</a></li>
</ul>"""),
  ("Une maison qui vit avec la journée","""<p>Vous choisissez vos pièces, et même des lieux ailleurs : la voiture, un box, chez les parents. Le ciel, le soleil et les lampes suivent l’heure et la saison, de l’aube à la nuit étoilée.</p>"""),
  ("Prêts, inventaire, déménagement","""<ul>
<li><b>Prêté à…</b> : l’appli garde le nom et la date, et vous le redit quand il est temps de réclamer.</li>
<li><b>Objets discrets</b> : cachés à l’écran derrière un code à quatre chiffres.</li>
<li><b>Inventaire</b> : la valeur et la photo de la facture, avec un tableau à télécharger pour l’assurance.</li>
<li><b>Déménagement</b> : des cartons numérotés, leur contenu et leur pièce d’arrivée.</li>
</ul>"""),
 ],
 "faq":[
  ("L’appli est-elle gratuite ?","Oui, sans publicité et sans achat dans l’appli."),
  ("Mes objets et mes photos sont-ils envoyés quelque part ?","Pas sans votre accord. Sans compte, tout est enregistré dans le navigateur de votre appareil. Si vous vous connectez, vos objets et vos photos sont aussi gardés en ligne, dans votre espace privé, pour les retrouver sur vos autres appareils."),
  ("Et si je change de téléphone ?","Connectez-vous avec votre e-mail sur les deux téléphones : tout se retrouve. Sans compte, Sauvegarde crée un fichier avec vos objets et vos photos. Il suffit de le reprendre sur le nouveau téléphone. C’est aussi une bonne précaution, car effacer les données du navigateur efface vos objets."),
  ("Peut-on partager la maison à plusieurs ?","Il n’y a pas encore de partage entre plusieurs personnes. Un même compte peut être ouvert sur plusieurs téléphones."),
  ("Fonctionne-t-elle sans connexion ?","Oui, une fois ouverte une première fois ou installée sur l’écran d’accueil."),
 ],
 "captures":[("ou-je-l-ai-mis-1.jpg","La maison en coupe : une lampe allumée par pièce où un objet est rangé"),("ou-je-l-ai-mis-2.jpg","Passeports retrouvés : la lampe du bureau s’allume et montre l’endroit exact"),("ou-je-l-ai-mis-3.jpg","La nuit, le décor change avec l’heure")]},
{"id":"cetait-quand","name":"C’était quand ?","status":"Disponible","cat":"Quotidien","color":"#c9962f",
 "logo":"cetait-quand",
 "short":"Draps, filtre de la hotte, coiffeur : la dernière fois que c’était fait, et votre rythme.",
 "desc":"Notez d’un geste ce que vous venez de faire, et retrouvez à tout moment quand c’était la dernière fois.",
 "detail":"L’appli apprend votre rythme au lieu de vous imposer un calendrier. Rappels doux et listes partagées, si vous voulez.",
 "url":"https://cetait-quand.tiroirdeshabitudes.com/",
 "page":"cetait-quand","accent":"#2c4fb3","categorie_schema":"LifestyleApplication",
 "titre_page":"C’était quand ? L’appli gratuite qui retient la dernière fois que c’était fait",
 "meta":"Draps, détartrage, dentiste, plantes : notez d’un geste la dernière fois que c’était fait. L’appli apprend votre rythme. Rappels doux et partage en famille. Gratuite, sans publicité.",
 "intro":"Les draps, c’était quand déjà ? Notez d’un geste ce que vous venez de faire : l’appli garde la date, apprend votre rythme et vous montre ce qui commence à dater.",
 "sections":[
  ("Ce qui date prend la poussière","""<p>Chaque chose est une vignette illustrée. Plus le temps passe, plus elle se couvre de poussière, jusqu’à voir un petit mouton s’y installer. C’est fait ? <b>Essuyez la vignette du doigt</b>, et la date du jour est notée. Vous pouvez aussi choisir un autre jour, ou annuler.</p>"""),
  ("Votre rythme, pas un calendrier","""<p>Au départ, vous indiquez si vous voulez une fréquence approximative. <b>Après trois fois</b>, l’appli se fie à vos vraies dates : elle sait que vous changez les draps tous les quatorze jours, et vous dit quand ce serait la prochaine fois. Pas de liste en retard, pas de reproche.</p>"""),
  ("Vingt idées pour commencer","""<p>À l’ouverture, l’appli propose les plus courantes : draps, serviettes, aspirateur, frigo, plantes… <b>Gardez celles qui vous parlent et réglez leur rythme</b>, puis ajoutez les autres quand vous voulez, ou écrivez les vôtres. La tonte, le barbecue et le ramonage <b>se mettent au repos</b> hors de leur saison.</p>"""),
  ("Posez la question","""<p>Tapez « les draps, c’était quand ? » ou « j’ai arrosé les plantes hier » : l’appli répond, ou propose de le noter. Avec Chrome, vous pouvez aussi le dire à voix haute.</p>"""),
  ("Un bocal qui se remplit","""<p>Chaque chose faite ajoute une bulle dans un bocal. À vingt, c’est l’heure de la récompense que vous avez choisie.</p>"""),
  ("En famille, entre amis, en colocation","""<p>Créez un groupe et envoyez son code : la litière, les plantes ou les filtres deviennent communs. Chacun voit <b>qui l’a fait et quand</b>, peut dire merci, et le groupe remplit son propre bocal. Vous pouvez être dans plusieurs groupes et garder le reste pour vous.</p>"""),
  ("Un rappel, une fois, sans insister","""<p>Si vous le voulez, l’appli envoie une seule notification par jour, à l’heure de votre choix, et seulement quand quelque chose dépasse votre rythme. Chaque chose est rappelée une fois, pas tous les soirs.</p>"""),
 ],
 "faq":[
  ("L’appli est-elle gratuite ?","Oui, entièrement, et sans publicité."),
  ("Faut-il créer un compte ?","Non, l’appli marche sans compte et tout reste alors sur votre appareil. Un compte gratuit, avec une simple adresse e-mail, sert à retrouver sa liste sur plusieurs appareils et à la partager."),
  ("L’appli envoie-t-elle des rappels ?","Oui, si vous les activez dans les réglages : une notification par jour au plus, à l’heure choisie, et jamais deux fois pour la même chose. Sur iPhone, il faut d’abord installer l’appli sur l’écran d’accueil."),
  ("Peut-on partager sa liste en famille ?","Oui. Créez un groupe, envoyez son code, et chacun voit et note les mêmes choses. Vos choses personnelles restent privées."),
  ("Fonctionne-t-elle sans connexion ?","Oui, une fois ouverte une première fois ou installée sur l’écran d’accueil. Ce que vous notez hors connexion rejoint votre compte au retour du réseau. Seules la connexion et la recherche à la voix ont besoin d’internet."),
 ],
 "captures":[("cetait-quand-1.jpg","L’accueil : ce qui date se couvre de poussière"),("cetait-quand-2.jpg","La fiche des draps, avec le rythme appris"),("cetait-quand-3.jpg","Le bocal de bulles et sa récompense")]},
{"id":"respiration","name":"Respiration guidée","status":"Bientôt","cat":"Bien-être","color":"#3d5a45",
 "short":"Cohérence cardiaque et respiration carrée, avec un cercle qui guide le souffle.",
 "desc":"Un cercle qui se dilate et se contracte pour guider votre inspiration et votre expiration.",
 "detail":"Plusieurs rythmes au choix, avec un minuteur simple.","url":None},
{"id":"habitudes","name":"Suivi d'habitudes","status":"Bientôt","cat":"Quotidien","color":"#c9962f",
 "short":"Une case par jour, une série qui se compte, sans compte ni notification.",
 "desc":"Cochez vos habitudes chaque jour et suivez la série en cours.",
 "detail":"Tout reste sur le téléphone par défaut. Un compte optionnel pourra garder vos réglages.","url":None},
{"id":"lecture","name":"Lecture","status":"Bientôt","cat":"Culture","color":"#1f2a44",
 "short":"Noter les pages lues, avec un objectif et une série de jours.",
 "desc":"Notez vos pages lues chaque jour et suivez votre objectif de lecture.",
 "detail":"Un tableau simple pour voir votre progression.","url":None},
{"id":"gratitude","name":"Journal de gratitude","status":"Bientôt","cat":"Bien-être","color":"#3d5a45",
 "short":"Trois petites phrases par jour, relues le mois suivant, sur votre téléphone.",
 "desc":"Notez chaque jour trois petites choses positives, puis relisez-les le mois suivant.",
 "detail":"Le journal reste sur votre téléphone par défaut. Un compte optionnel pourra garder vos réglages.","url":None}
]
