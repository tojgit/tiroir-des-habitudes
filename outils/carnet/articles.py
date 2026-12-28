# Contenu des articles du Carnet (HTML simple, vouvoiement comme le hub)
# « format » = article mis en scène : son texte, ses styles et son script sont dans formats/<fichier>, à la place de « corps ».
# « <!--dessin:nom--> » = illustration placée dans le texte ; dessin d'en-tête et repères : voir dessins.py
# « date » = jour de publication : un article daté dans le futur reste caché jusqu'à ce jour-là.
ARTICLES=[
{"slug":"respiration-pilates","appli":"seances","app_nom":"Séances poids du corps","app_url":"https://seances.tiroirdeshabitudes.com/","couleur":"#3d5a45",
 "titre":"Respirer en Pilates : les bases","date":"2026-12-14","lecture":"4 min",
 "resume":"La respiration latérale, quand inspirer, quand expirer, et les erreurs à éviter pour bien démarrer le Pilates.",
 "corps":"""
<p>En Pilates, la respiration n’est pas un détail : c’est elle qui donne le rythme du mouvement et qui aide à garder le centre du corps actif. Bien respirer rend les exercices plus fluides, plus précis, et souvent moins fatigants.</p>
<h2>La respiration latérale</h2>
<p>C’est la respiration propre au Pilates. On inspire par le nez en ouvrant les côtes sur les côtés et dans le dos, sans gonfler le ventre. On expire par la bouche en refermant les côtes et en rentrant doucement le nombril vers la colonne.</p>
<ol>
<li>Asseyez-vous en tailleur, ou allongez-vous genoux pliés.</li>
<li>Posez les mains sur les côtes, sur les côtés.</li>
<li>Inspirez par le nez : sentez les côtes pousser vos mains vers l’extérieur.</li>
<li>Expirez lentement par la bouche, comme pour faire de la buée : les côtes se resserrent, le ventre se creuse un peu.</li>
</ol>
<p>Gardez les épaules basses. Faites une expiration un peu plus longue que l’inspiration.</p>
<h2>Inspirer pour préparer, expirer pendant l’effort</h2>
<p>La règle la plus enseignée aujourd’hui : on inspire pour se préparer et s’allonger, puis on expire pendant la partie difficile du mouvement. L’expiration aide à engager les abdominaux profonds et à stabiliser le dos.</p>
<p>Le créateur de la méthode, Joseph Pilates, proposait parfois l’inverse sur certains exercices. Ce qui compte surtout, c’est de garder un rythme régulier et de ne jamais bloquer son souffle.</p>
<h2>Trois exemples</h2>
<ul>
<li><b>Le Cent</b> : bras qui pompent, on inspire sur cinq battements et on expire sur cinq battements.</li>
<li><b>L’enroulement du bassin</b> : on inspire pour préparer, on expire en décollant le dos vertèbre par vertèbre, on inspire en haut, on expire en redescendant.</li>
<li><b>Le cygne</b> : allongé sur le ventre, on inspire en s’allongeant et en montant la poitrine, on expire pour redescendre.</li>
</ul>
<!--dessin:respiration-->
<h2>Les erreurs courantes</h2>
<ul>
<li>Bloquer sa respiration quand l’exercice devient difficile.</li>
<li>Gonfler le ventre à l’inspiration, ce qui relâche le centre.</li>
<li>Monter les épaules vers les oreilles en inspirant.</li>
<li>Aller trop vite : en Pilates, le mouvement suit le souffle, pas l’inverse.</li>
</ul>
<h2>À essayer : deux minutes de respiration</h2>
<p>Avant votre prochaine séance, faites dix respirations latérales, mains sur les côtes. Puis enchaînez cinq bascules du bassin : expirez pour plaquer le bas du dos au sol, inspirez pour revenir. Vous êtes prêt.</p>
<p class="petit">Ces conseils sont généraux et ne remplacent pas l’avis d’un professionnel de santé, notamment en cas de douleur.</p>
<p class="petit">Sources : Office fédéral du sport suisse (mobilesport.ch), « Pilates, principes » ; Contrology, « Classical Pilates and Breathing ».</p>
""",
 "cta":"L’appli Séances propose une séance de Pilates guidée à la voix, avec le rythme du souffle annoncé pour chaque exercice."},
{"slug":"regles-tarot","appli":"scores","app_nom":"Score de jeux","app_url":"https://scores.tiroirdeshabitudes.com/","couleur":"#e63946",
 "titre":"Les règles du Tarot expliquées simplement","date":"2026-12-14","lecture":"6 min",
 "resume":"Distribution, contrats, déroulé des plis et calcul des points : tout pour jouer et compter une partie de Tarot à 3, 4 ou 5.",
 "corps":"""
<p>Le Tarot se joue le plus souvent à quatre, mais aussi à trois ou à cinq. À chaque donne, un joueur, le preneur, joue seul contre les autres. Il doit ramasser assez de points dans ses plis pour gagner.</p>
<h2>Le matériel</h2>
<p>Un jeu de 78 cartes : quatre couleurs de 14 cartes (du 1 au 10, puis valet, cavalier, dame et roi), 21 atouts numérotés et l’Excuse. Trois cartes sont précieuses, les <b>bouts</b> : le 1 d’atout (le Petit), le 21 d’atout et l’Excuse.</p>
<h2>La distribution et le chien</h2>
<p>On distribue les cartes trois par trois, et on met quelques cartes de côté face cachée : le <b>chien</b>. Il compte 6 cartes à trois ou quatre joueurs, 3 cartes à cinq joueurs.</p>
<h2>Les contrats</h2>
<p>Chacun à son tour peut prendre, en annonçant un contrat plus fort que le précédent, ou passer.</p>
<ul>
<li><b>Petite</b> : le preneur prend le chien, l’intègre à son jeu et écarte autant de cartes. Points × 1.</li>
<li><b>Garde</b> : même chose, points × 2.</li>
<li><b>Garde sans</b> : le chien reste caché mais compte pour le preneur. Points × 4.</li>
<li><b>Garde contre</b> : le chien va à la défense. Points × 6.</li>
</ul>
<h2>Le jeu des plis</h2>
<ul>
<li>On doit fournir la couleur demandée.</li>
<li>Sans cette couleur, on doit couper avec un atout, et monter plus haut que l’atout déjà posé si on le peut.</li>
<li>Sans atout, on joue la carte de son choix.</li>
<li>L’Excuse peut être jouée à tout moment : elle ne gagne pas le pli mais reste à son propriétaire, qui donne une petite carte en échange.</li>
</ul>
<h2>Combien faut-il de points ?</h2>
<p>En fin de donne, le preneur compte les cartes de ses plis : bouts et rois 4,5 points, dames 3,5, cavaliers 2,5, valets 1,5, les autres cartes 0,5. Le jeu entier vaut 91 points. Le nombre de points à atteindre dépend des bouts ramassés :</p>
<table><thead><tr><th>Bouts</th><th>Points à faire</th></tr></thead><tbody><tr><td>0</td><td>56</td></tr><tr><td>1</td><td>51</td></tr><tr><td>2</td><td>41</td></tr><tr><td>3</td><td>36</td></tr></tbody></table>
<h2>Le score de la donne</h2>
<p>On calcule <b>25 + l’écart</b> entre les points faits et les points à faire, puis on multiplie par le contrat. S’y ajoutent les primes :</p>
<ul>
<li><b>Petit au bout</b> : le Petit joué dans le dernier pli rapporte 10 points, multipliés par le contrat, au camp qui remporte ce pli.</li>
<li><b>Poignée</b> : montrer 10 atouts (à quatre joueurs) rapporte 20 points, 13 atouts 30 points, 15 atouts 40 points, au camp qui gagne la donne.</li>
<li><b>Chelem</b> : faire tous les plis rapporte 400 points s’il est annoncé, 200 sinon ; un chelem annoncé et raté coûte 200 points.</li>
</ul>
<p>Le preneur gagne ce score contre chaque défenseur, ou le perd. La somme de la donne fait donc toujours 0.</p>
<h2>Un exemple</h2>
<p>À quatre joueurs, le preneur annonce une garde, termine avec 2 bouts et 49 points. Il lui en fallait 41 : l’écart est de 8. Score : (25 + 8) × 2 = 66. Chaque défenseur perd 66 points, et le preneur en gagne 3 × 66 = 198.</p>
<h2>À cinq joueurs</h2>
<p>Le preneur appelle un roi : le joueur qui l’a devient son partenaire secret. En fin de donne, le preneur compte double et son partenaire compte simple, contre chacun des trois défenseurs.</p>
<p class="petit">Les règles ci-dessus suivent l’usage le plus courant. Beaucoup de tables ont leurs variantes : mettez-vous d’accord avant de commencer.</p>
""",
 "cta":"L’appli Score de jeux tient les comptes du Tarot donne après donne, vérifie que la somme fait 0 et annonce le gagnant."},
{"slug":"regles-501-flechettes","appli":"flechettes","app_nom":"Fléchettes","app_url":"https://flechettes.tiroirdeshabitudes.com/","couleur":"#5b7083",
 "titre":"Règles du 501 aux fléchettes : points, bust et finishs","date":"2026-12-14","lecture":"4 min",
 "resume":"Comment se joue le 501, pourquoi il faut finir sur un double, ce qu’est un bust, et les finishs à connaître.",
 "corps":"""
<p>Le 501 est le jeu de fléchettes le plus joué en compétition. Le principe tient en une phrase : chaque joueur part de 501 et doit arriver à 0 avant les autres.</p>
<h2>Compter les points</h2>
<p>À chaque tour, on lance trois fléchettes et on retire leur total de son score. Sur la cible :</p>
<ul>
<li>le secteur rapporte son numéro, de 1 à 20 ;</li>
<li>l’anneau extérieur double la valeur, l’anneau du milieu la triple ;</li>
<li>le cercle vert autour du centre vaut 25, le centre (le bull) vaut 50.</li>
</ul>
<p>Le meilleur tour possible est 180, avec trois triples 20.</p>
<h2>Finir sur un double</h2>
<p>Pour gagner, la dernière fléchette doit tomber dans un double, ou dans le bull, qui compte comme un double de 25. Il reste 40 ? On vise le double 20. Il reste 32 ? Le double 16.</p>
<h2>Le bust</h2>
<p>Si un tour fait descendre sous 0, laisse exactement 1, ou arrive à 0 sans finir sur un double, c’est un <b>bust</b> : le tour ne compte pas et on revient au score du début du tour.</p>
<h2>Manches et sets</h2>
<p>Une partie de 501 s’appelle une manche (ou leg). On joue souvent au meilleur des 3 ou 5 manches, et en compétition par sets de plusieurs manches.</p>
<h2>Les finishs à connaître</h2>
<table><thead><tr><th>Il reste</th><th>Une façon de finir</th></tr></thead><tbody>
<tr><td>170</td><td>Triple 20, triple 20, bull</td></tr>
<tr><td>100</td><td>Triple 20, double 20</td></tr>
<tr><td>60</td><td>Simple 20, double 20</td></tr>
<tr><td>50</td><td>Bull</td></tr>
<tr><td>40</td><td>Double 20</td></tr>
<tr><td>32</td><td>Double 16</td></tr>
</tbody></table>
<p>Un conseil : essayez de garder un nombre pair qui se divise souvent par deux, comme 32 (double 16). Si vous ratez d’un cran, il reste 16 (double 8), puis 8 (double 4).</p>
<h2>Installer sa cible</h2>
<p>Le centre de la cible se place à 1,73 m du sol, et la ligne de lancer à 2,37 m de la face de la cible.</p>
""",
 "cta":"L’appli Fléchettes compte le 501 pour vous, signale les busts et propose le finish à viser."},
{"slug":"bien-faire-une-pompe","appli":"seances","app_nom":"Séances poids du corps","app_url":"https://seances.tiroirdeshabitudes.com/","couleur":"#3d5a45",
 "titre":"Bien faire une pompe (et ses variantes plus faciles)","date":"2027-02-01","lecture":"5 min",
 "resume":"La bonne position, les erreurs qui font mal aux poignets ou au dos, et cinq variantes pour progresser du mur jusqu’aux pompes pieds surélevés.",
 "corps":"""
<p>La pompe est l’exercice au poids du corps le plus connu, et pourtant l’un des plus mal faits. Bien exécutée, elle travaille les pectoraux, les triceps, l’avant des épaules et tout le gainage. Mal exécutée, elle fatigue surtout les poignets et le bas du dos.</p>
<h2>La position de départ</h2>
<ol>
<li>Mains au sol, un peu plus écartées que les épaules, doigts vers l’avant.</li>
<li>Bras tendus, épaules au-dessus des poignets.</li>
<li>Pieds joints ou légèrement écartés : le corps forme une ligne droite de la tête aux talons.</li>
<li>Serrez les fessiers et rentrez légèrement le ventre, comme pour une planche.</li>
</ol>
<h2>Le mouvement</h2>
<p>Inspirez en descendant la poitrine vers le sol, coudes orientés vers l’arrière à environ 45° du corps (ni collés, ni ouverts en croix). Arrêtez-vous quand la poitrine frôle le sol. Expirez en poussant le sol pour remonter, sans perdre l’alignement.</p>
<h2>Les erreurs courantes</h2>
<ul>
<li><b>Les fesses qui tombent</b> : le bas du dos se creuse. Serrez les fessiers ou passez à une variante plus facile.</li>
<li><b>Les fesses en l’air</b> : le corps fait un V et les bras travaillent moins.</li>
<li><b>Les coudes ouverts à 90°</b> : c’est la position qui sollicite le plus les épaules.</li>
<li><b>La tête qui plonge</b> : gardez le regard un peu devant les mains, la nuque dans le prolongement du dos.</li>
<li><b>Les demi-pompes</b> : mieux vaut moins de répétitions, mais sur toute l’amplitude.</li>
</ul>
<h2>Cinq variantes, de la plus facile à la plus dure</h2>
<ol>
<li><b>Contre un mur</b> : debout, mains sur le mur. Idéal pour une reprise.</li>
<li><b>Mains sur une chaise</b> ou un banc stable : plus les mains sont hautes, plus c’est facile.</li>
<li><b>Sur les genoux</b> : gardez la ligne droite des genoux à la tête, sans casser au niveau des hanches.</li>
<li><b>Pompes classiques</b>, puis <b>pompes serrées</b> (mains sous les épaules, coudes le long du corps) pour insister sur les triceps.</li>
<li><b>Pieds surélevés</b> : pieds sur une chaise, le haut des pectoraux et les épaules travaillent davantage.</li>
</ol>
<!--dessin:pompes-->
<p>Le bon niveau ? Celui où vous faites 8 à 12 pompes propres. Au-delà de 15 faciles, passez à la variante suivante.</p>
<h2>Si les poignets font mal</h2>
<p>Posez les mains sur des haltères ou des poignées, ou faites les pompes poings fermés sur un tapis : le poignet reste droit. Un échauffement des poignets (cercles, appui progressif) aide aussi.</p>
<p class="petit">Ces conseils sont généraux et ne remplacent pas l’avis d’un professionnel de santé, notamment en cas de douleur.</p>
""",
 "cta":"L’appli Séances choisit la variante de pompe selon votre niveau et votre matériel (chaise, banc), et la montre en figurine pendant l’exercice."},
{"slug":"echauffement-5-minutes","appli":"seances","app_nom":"Séances poids du corps","app_url":"https://seances.tiroirdeshabitudes.com/","couleur":"#3d5a45",
 "titre":"S’échauffer en 5 minutes avant une séance","date":"2027-02-22","lecture":"4 min",
 "resume":"Pourquoi s’échauffer, même pour une séance courte, et un enchaînement de cinq minutes sans matériel à faire avant chaque séance.",
 "corps":"""
<p>Quand on a trente minutes, on a envie d’attaquer tout de suite. Pourtant, cinq minutes d’échauffement rendent la séance plus agréable et plus efficace : le cœur accélère progressivement, les muscles et les articulations se préparent, et les premiers exercices semblent moins durs.</p>
<h2>Les trois objectifs</h2>
<ul>
<li><b>Monter doucement en température</b> : faire passer le souffle de « repos » à « un peu essoufflé ».</li>
<li><b>Mobiliser les articulations</b> : épaules, hanches, chevilles, colonne.</li>
<li><b>Répéter les mouvements de la séance</b>, en version légère : quelques squats avant des squats, quelques pompes contre le mur avant des pompes.</li>
</ul>
<h2>L’enchaînement de 5 minutes</h2>
<!--dessin:echauffement-->
<h2>Et les étirements ?</h2>
<p>Avant l’effort, on privilégie les mouvements dynamiques ci-dessus. Les étirements longs et tenus, plutôt pour le retour au calme ou une séance dédiée.</p>
<h2>Adapter selon la séance</h2>
<p>Séance haut du corps : insistez sur les épaules et les poignets. Bas du corps : hanches, genoux et chevilles. Le matin au réveil, prenez une minute de plus : le corps est plus raide.</p>
<p class="petit">Ces conseils sont généraux et ne remplacent pas l’avis d’un professionnel de santé, notamment en cas de douleur.</p>
""",
 "cta":"Chaque séance de l’appli Séances commence par un échauffement guidé à la voix, adapté au thème choisi."},
{"slug":"gainage-sans-mal-de-dos","appli":"seances","app_nom":"Séances poids du corps","app_url":"https://seances.tiroirdeshabitudes.com/","couleur":"#3d5a45",
 "titre":"Le gainage sans mal de dos","date":"2027-03-22","lecture":"5 min",
 "resume":"Planche, gainage latéral, dead bug : la bonne position du bassin, les signes d’un gainage mal fait, et une progression douce.",
 "corps":"""
<p>Le gainage renforce les muscles profonds qui tiennent la colonne : abdominaux, obliques, muscles du dos et fessiers. Bien fait, il protège le dos. Mal fait, il peut au contraire le tirer. La différence tient souvent à la position du bassin.</p>
<h2>La planche, pas à pas</h2>
<ol>
<li>Avant-bras au sol, coudes sous les épaules.</li>
<li>Jambes tendues, appui sur la pointe des pieds.</li>
<li>Basculez légèrement le bassin vers l’arrière, comme pour rentrer la queue : le bas du dos ne doit pas se creuser.</li>
<li>Serrez les fessiers, rentrez doucement le nombril, poussez le sol avec les avant-bras.</li>
<li>Respirez normalement, sans bloquer.</li>
</ol>
<h2>Les signes que ça ne va pas</h2>
<ul>
<li>Vous sentez le bas du dos plutôt que le ventre : le bassin s’est affaissé.</li>
<li>Les épaules remontent vers les oreilles.</li>
<li>Vous retenez votre souffle.</li>
<li>Vous tremblez de partout dès les premières secondes : la variante est trop difficile.</li>
</ul>
<p>Dans ces cas, arrêtez la série. Mieux vaut trois fois 20 secondes propres qu’une minute de mauvaise posture.</p>
<h2>Une progression douce</h2>
<ol>
<li><b>Dead bug</b> : sur le dos, bras vers le plafond, genoux pliés à 90°. Allongez un bras et la jambe opposée en gardant le bas du dos collé au sol. C’est le meilleur point de départ.</li>
<li><b>Planche sur les genoux</b>, 20 à 30 secondes.</li>
<li><b>Gainage latéral sur les genoux</b>, puis jambes tendues.</li>
<li><b>Planche complète</b>, en visant 30 puis 45 secondes.</li>
<li><b>Planche haute</b> (mains au sol, bras tendus), puis variantes en mouvement : toucher d’épaules, jambe levée.</li>
</ol>
<!--dessin:gainage-->
<h2>Combien de temps tenir ?</h2>
<p>Inutile de chercher les records de plusieurs minutes. Plusieurs séries de 20 à 45 secondes, bien tenues, sont plus utiles qu’un long effort où la posture se dégrade.</p>
<p class="petit">Ces conseils sont généraux et ne remplacent pas l’avis d’un professionnel de santé, notamment en cas de douleur.</p>
<p class="petit">En cas de douleur au dos qui persiste, ou qui descend dans la jambe, consultez avant de continuer.</p>
""",
 "cta":"Le thème « Abdos & gainage » de l’appli Séances varie planches, gainage latéral et exercices au sol, avec une version plus douce au niveau Doux."},
{"slug":"combien-de-seances-par-semaine","appli":"seances","app_nom":"Séances poids du corps","app_url":"https://seances.tiroirdeshabitudes.com/","couleur":"#3d5a45",
 "titre":"Combien de séances par semaine quand on débute ?","date":"2027-01-04","lecture":"4 min",
 "resume":"Ce que recommandent les autorités de santé, comment répartir deux ou trois séances dans la semaine, et comment tenir sur la durée.",
 "corps":"""
<p>C’est la question de tous les débuts : faut-il s’entraîner tous les jours ? La réponse courte : deux à trois séances de renforcement par semaine suffisent pour progresser nettement, à condition de les tenir dans la durée.</p>
<h2>Ce que disent les recommandations</h2>
<p>L’Organisation mondiale de la santé recommande aux adultes :</p>
<ul>
<li>au moins <b>150 à 300 minutes</b> d’activité d’intensité modérée par semaine (marche rapide, vélo…), ou 75 à 150 minutes d’activité soutenue ;</li>
<li>des exercices de <b>renforcement musculaire au moins deux jours par semaine</b>, en travaillant les grands groupes de muscles.</li>
</ul>
<p>Une séance au poids du corps de 20 à 30 minutes coche la case du renforcement, et compte aussi en partie pour l’activité d’endurance quand le rythme est soutenu.</p>
<h2>Comment répartir</h2>
<!--dessin:semaines-->
<p>Laissez au moins un jour entre deux séances qui travaillent les mêmes muscles : c’est pendant la récupération que le corps se renforce.</p>
<h2>Les courbatures</h2>
<p>Elles sont fréquentes les premières semaines et disparaissent en deux ou trois jours. Ce n’est pas un signe d’efficacité : elles diminuent quand le corps s’habitue, même si vous progressez. Une séance douce ou une marche aide à les faire passer.</p>
<h2>Tenir dans la durée</h2>
<ul>
<li>Choisissez des jours et une heure fixes, comme un rendez-vous.</li>
<li>Commencez plus doucement que ce que vous pensez pouvoir faire.</li>
<li>Une séance courte vaut mieux qu’une séance annulée : 15 minutes comptent.</li>
<li>Notez vos séances : voir la série s’allonger motive.</li>
</ul>
<p class="petit">Ces conseils sont généraux et ne remplacent pas l’avis d’un professionnel de santé, notamment en cas de douleur.</p>
<p class="petit">Source : Organisation mondiale de la santé, « Lignes directrices sur l’activité physique et la sédentarité » (2020).</p>
""",
 "cta":"L’appli Séances garde l’historique de vos séances et affiche vos semaines avec un objectif réglable, pour voir si le rythme tient."},
{"slug":"compter-points-belote","appli":"scores","app_nom":"Score de jeux","app_url":"https://scores.tiroirdeshabitudes.com/","couleur":"#e63946",
 "titre":"Comment compter les points à la Belote","date":"2027-01-11","lecture":"5 min",
 "resume":"La valeur des cartes à l’atout et hors atout, le dix de der, la belote-rebelote, le dedans et le capot, avec un exemple de donne.",
 "corps":"""
<p>À la Belote, on joue en deux équipes de deux, avec 32 cartes. Le jeu de la carte est assez simple. Ce qui fait hésiter, c’est le compte en fin de donne. Voici tout ce qu’il faut savoir.</p>
<h2>La valeur des cartes</h2>
<p>Les cartes ne valent pas la même chose selon qu’elles sont à l’atout ou non.</p>
<table><thead><tr><th>Carte</th><th>À l’atout</th><th>Hors atout</th></tr></thead><tbody>
<tr><td>Valet</td><td>20</td><td>2</td></tr>
<tr><td>9</td><td>14</td><td>0</td></tr>
<tr><td>As</td><td>11</td><td>11</td></tr>
<tr><td>10</td><td>10</td><td>10</td></tr>
<tr><td>Roi</td><td>4</td><td>4</td></tr>
<tr><td>Dame</td><td>3</td><td>3</td></tr>
<tr><td>8 et 7</td><td>0</td><td>0</td></tr>
</tbody></table>
<p>Le jeu complet vaut <b>152 points</b>. L’équipe qui remporte le dernier pli gagne <b>10 points de plus</b>, le « dix de der ». Une donne vaut donc <b>162 points</b>.</p>
<h2>La belote-rebelote</h2>
<p>Le joueur qui a le roi et la dame d’atout dit « belote » en posant le premier, « rebelote » en posant le second. Son équipe gagne <b>20 points</b>, quoi qu’il arrive.</p>
<h2>Le contrat : faire plus de la moitié</h2>
<p>L’équipe qui a choisi l’atout doit faire <b>au moins 82 points</b> (plus de la moitié de 162). Si elle réussit, chaque équipe marque ses points. Sinon, elle est <b>dedans</b> : elle marque 0, et la défense marque les 162 points (plus la belote si elle l’avait).</p>
<p>En cas d’égalité à 81 partout, c’est le <b>litige</b> : la défense marque ses 81 points, et ceux du preneur sont mis de côté pour l’équipe qui gagnera la donne suivante.</p>
<h2>Le capot</h2>
<p>Une équipe qui fait tous les plis réalise un <b>capot</b> : elle marque 252 points au lieu de 162.</p>
<h2>Un exemple</h2>
<p>Nord-Sud prennent à cœur. En comptant leurs plis, ils ont 90 points, plus le dix de der : 100. Est-Ouest ont donc 62 points, plus 20 de belote-rebelote : 82. Nord-Sud ont fait plus de 82 : chacun marque ses points, 100 contre 82.</p>
<p>Si Nord-Sud n’avaient fait que 70, ils seraient dedans : 0 pour eux, 162 + 20 = 182 pour Est-Ouest.</p>
<h2>Jusqu’à combien ?</h2>
<p>La partie se joue le plus souvent en <b>1000 points</b>, parfois en 501 pour une partie courte. Beaucoup de tables arrondissent les scores à la dizaine : mettez-vous d’accord avant.</p>
<p class="petit">Ces règles suivent l’usage le plus courant de la Belote classique. La Coinche (ou Belote contrée) a ses propres contrats et son compte.</p>

""",
 "cta":"L’appli Score de jeux compte la Belote et la Coinche donne après donne, avec la belote-rebelote, le dedans et la partie en 1000."},
{"slug":"regles-molkky","appli":"scores","app_nom":"Score de jeux","app_url":"https://scores.tiroirdeshabitudes.com/","couleur":"#e63946",
 "titre":"Les règles du Mölkky","date":"2027-04-05","lecture":"4 min",
 "resume":"Le placement des quilles, comment marquer, l’objectif de 50 points pile et l’élimination après trois lancers ratés.",
 "corps":"""
<p>Le Mölkky est un jeu de quilles finlandais qui se joue dehors, sur l’herbe, le sable ou la terre. Les règles s’apprennent en deux minutes, ce qui en fait un jeu parfait pour les pique-niques et les vacances.</p>
<h2>Le matériel</h2>
<p>Douze quilles en bois numérotées de 1 à 12, et un bâton de lancer, le « mölkky ».</p>
<h2>La mise en place</h2>
<p>Les quilles sont placées debout, serrées, en triangle :</p>
<table><thead><tr><th>Rangée</th><th>Quilles</th></tr></thead><tbody>
<tr><td>1re (devant)</td><td>1 · 2</td></tr>
<tr><td>2e</td><td>3 · 10 · 4</td></tr>
<tr><td>3e</td><td>5 · 11 · 12 · 6</td></tr>
<tr><td>4e</td><td>7 · 9 · 8</td></tr>
</tbody></table>
<p>On lance depuis une ligne située à 3 ou 4 mètres de la première rangée, à la cuillère (par en dessous).</p>
<h2>Marquer des points</h2>
<ul>
<li>Une seule quille tombe : on marque <b>le numéro</b> de la quille.</li>
<li>Plusieurs quilles tombent : on marque <b>le nombre de quilles</b> tombées.</li>
</ul>
<p>Une quille qui repose sur une autre ou sur le mölkky ne compte pas comme tombée. Après chaque lancer, on relève les quilles <b>à l’endroit où elles sont tombées</b> : le jeu s’étale au fil de la partie.</p>
<h2>Atteindre 50 pile</h2>
<p>Le premier joueur (ou la première équipe) à atteindre <b>exactement 50 points</b> gagne. Celui qui dépasse 50 redescend à <b>25 points</b>. La fin de partie demande donc de viser une quille précise.</p>
<h2>Trois lancers ratés</h2>
<p>Un joueur qui ne fait tomber aucune quille trois fois de suite est <b>éliminé</b>. Beaucoup de joueurs jouent aussi cette règle en version douce : retour à 0 au lieu de l’élimination.</p>
<h2>Petits conseils</h2>
<ul>
<li>Au début, visez le tas pour faire tomber plusieurs quilles.</li>
<li>Vers 40 points, comptez ce qu’il vous manque et visez la quille isolée qui porte le bon numéro.</li>
<li>Pensez aussi à gêner les adversaires proches de 50 en dispersant les quilles dont ils ont besoin.</li>
</ul>

""",
 "cta":"L’appli Score de jeux compte le Mölkky de 2 à 8 joueurs, gère le retour à 25 et les trois lancers manqués."},
{"slug":"regles-cricket-flechettes","appli":"flechettes","app_nom":"Fléchettes","app_url":"https://flechettes.tiroirdeshabitudes.com/","couleur":"#5b7083",
 "titre":"Les règles du Cricket aux fléchettes","date":"2027-01-25","lecture":"4 min",
 "resume":"Fermer les numéros 15 à 20 et le bull, marquer des points sur les secteurs ouverts, et la variante cut-throat pour jouer à trois ou plus.",
 "corps":"""
<p>Après le 501, le Cricket est le jeu de fléchettes le plus joué dans les bars. Il ajoute de la stratégie : il faut à la fois fermer des numéros et marquer des points là où l’adversaire n’a pas encore fermé.</p>
<h2>Les numéros en jeu</h2>
<p>Seuls comptent les numéros <b>15, 16, 17, 18, 19, 20</b> et le <b>bull</b>. Toutes les autres zones de la cible ne rapportent rien.</p>
<h2>Fermer un numéro</h2>
<p>Pour fermer un numéro, il faut le toucher trois fois. Un simple compte pour une marque, un double pour deux, un triple pour trois. On note les marques sur un tableau : un trait, une croix, puis un cercle quand le numéro est fermé.</p>
<!--dessin:marques-->
<p>Pour le bull, le cercle extérieur (25) compte une marque, le centre (50) deux marques.</p>
<h2>Marquer des points</h2>
<p>Une fois un numéro fermé chez vous, chaque nouvelle touche sur ce numéro rapporte sa valeur en points, <b>tant que l’adversaire ne l’a pas fermé</b>. Dès que les deux joueurs l’ont fermé, il est mort : plus personne n’y marque.</p>
<p>Exemple : vous avez fermé le 20, pas votre adversaire. Un triple 20 vous rapporte 60 points.</p>
<h2>Gagner</h2>
<p>Le premier joueur qui a fermé <b>tous les numéros et le bull</b>, et qui a <b>autant de points ou plus</b> que son adversaire, gagne. Si vous avez tout fermé mais moins de points, continuez à marquer sur les numéros encore ouverts chez l’adversaire.</p>
<h2>La variante cut-throat</h2>
<p>À trois joueurs ou plus, on joue souvent en cut-throat : les points marqués <b>vont aux adversaires</b> qui n’ont pas fermé le numéro. Le but devient d’avoir le moins de points. Cela pousse chacun à fermer vite.</p>
<h2>Un peu de stratégie</h2>
<ul>
<li>Commencez par le 20 : c’est le plus rentable.</li>
<li>Si l’adversaire marque beaucoup sur un numéro, fermez-le pour l’arrêter.</li>
<li>Ne négligez pas le bull : il est souvent le dernier à fermer et fait perdre des parties.</li>
</ul>

""",
 "cta":"L’appli Fléchettes tient le tableau du Cricket pour vous, marques et points, avec la variante cut-throat."},
{"slug":"s-entrainer-seul-flechettes","appli":"flechettes","app_nom":"Fléchettes","app_url":"https://flechettes.tiroirdeshabitudes.com/","couleur":"#5b7083",
 "titre":"S’entraîner seul aux fléchettes : 5 exercices","date":"2027-03-08","lecture":"5 min",
 "resume":"Tour du cadran, count-up, finishs, Bob’s 27 : cinq exercices pour progresser seul, avec un score à battre à chaque fois.",
 "corps":"""
<p>Pas besoin d’adversaire pour progresser. Les joueurs de bon niveau passent la plupart de leur temps à s’entraîner seuls, avec des exercices courts qui donnent un score à battre. En voici cinq, du plus simple au plus exigeant.</p>
<h2>1. Le tour du cadran</h2>
<p>Touchez chaque numéro dans l’ordre, de 1 à 20, puis le bull. On passe au numéro suivant seulement quand le précédent est touché. Notez le nombre de fléchettes utilisées : c’est votre score à faire baisser. Pour corser : doubles seulement.</p>
<h2>2. Le count-up</h2>
<p>Huit tours de trois fléchettes, on additionne tout. Visez le 20 (ou le 19 si le 20 vous résiste). Ce jeu travaille la régularité : un bon score vient de tours réguliers, pas d’un 180 isolé.</p>
<h2>3. Les finishs</h2>
<p>Choisissez un score entre 40 et 100 et essayez de le fermer en trois fléchettes, en terminant sur un double. Réussi ou non, passez au score suivant. Comptez vos réussites sur dix essais.</p>
<h2>4. Le Bob’s 27</h2>
<p>On part avec 27 points. On vise le double 1, avec trois fléchettes : chaque double touché ajoute sa valeur (2 pour le double 1), et si aucune fléchette ne le touche, on retire cette valeur. Puis double 2, double 3… jusqu’au bull. Si le score tombe à 0 ou moins, la partie s’arrête. C’est l’exercice de référence pour les doubles.</p>
<h2>5. Les 100 fléchettes</h2>
<p>Lancez 100 fléchettes sur un seul numéro, le triple 20 par exemple, et comptez combien atteignent la cible. Refaites-le chaque semaine : vous verrez votre pourcentage évoluer.</p>
<h2>Bien organiser ses séances</h2>
<ul>
<li>Quinze à trente minutes suffisent. Au-delà, la précision baisse.</li>
<li>Commencez toujours par quelques lancers libres pour vous chauffer le bras.</li>
<li>Notez vos scores : la progression ne se voit que sur plusieurs semaines.</li>
<li>Variez les exercices pour ne pas travailler que le 20.</li>
</ul>

""",
 "cta":"L’appli Fléchettes propose le tour du cadran, le count-up et un entraînement aux finishs, avec vos records et vos statistiques."},
{"slug":"regles-jeux-flechettes","appli":"flechettes","app_nom":"Fléchettes","app_url":"https://flechettes.tiroirdeshabitudes.com/","couleur":"#5b7083",
 "titre":"Les règles des jeux de fléchettes : 7 façons de jouer","date":"2026-12-28","lecture":"6 min",
 "resume":"Le 501, le Cricket, le Killer, le Shanghai, le Baseball et deux jeux d’entraînement : les règles de chacun, et lequel choisir selon le nombre de joueurs.",
 "corps":"""
<p>Une cible, trois fléchettes par tour, et beaucoup de jeux possibles. Voici les plus connus, avec l’essentiel de leurs règles.</p>
<h2>Lire la cible</h2>
<ul>
<li>Chaque secteur rapporte son numéro, de 1 à 20.</li>
<li>L’anneau extérieur, fin, <b>double</b> la valeur. L’anneau du milieu la <b>triple</b>.</li>
<li>Le petit cercle autour du centre vaut 25, le centre (le bull) vaut 50.</li>
</ul>
<h2>Quel jeu choisir ?</h2>
<table><thead><tr><th>Jeu</th><th>Joueurs</th><th>Pour qui ?</th></tr></thead><tbody>
<tr><td>501 ou 301</td><td>2 et plus</td><td>Le grand classique</td></tr>
<tr><td>Cricket</td><td>2 et plus</td><td>Ceux qui aiment la stratégie</td></tr>
<tr><td>Killer</td><td>3 et plus</td><td>Une soirée entre amis</td></tr>
<tr><td>Shanghai</td><td>2 et plus</td><td>Une partie courte</td></tr>
<tr><td>Baseball</td><td>2 et plus</td><td>Débutants et familles</td></tr>
<tr><td>Tour du cadran</td><td>1 et plus</td><td>S’entraîner à viser</td></tr>
<tr><td>Count-up</td><td>1 et plus</td><td>Tout premiers lancers</td></tr>
</tbody></table>
<h2>Le 501 (et le 301)</h2>
<p>Chacun part de 501 et retire ses points à chaque tour. Il faut arriver à <b>0 pile</b>, avec une dernière fléchette dans un double ou dans le bull. Un tour qui descend trop bas ne compte pas. Le 301 se joue de la même façon, en plus court. Le détail et les finishs sont dans <a href="../regles-501-flechettes/">les règles du 501</a>.</p>
<h2>Le Cricket</h2>
<p>Seuls comptent les numéros de 15 à 20 et le bull. Il faut toucher chacun <b>trois fois</b> pour le fermer : un double compte pour deux, un triple pour trois. Une fois un numéro fermé, il vous rapporte des points tant que l’adversaire ne l’a pas fermé aussi. Le premier qui a tout fermé, avec au moins autant de points que l’autre, gagne.</p>
<h2>Le Killer</h2>
<p>Chaque joueur reçoit un numéro, souvent en lançant une fléchette de sa mauvaise main, et trois vies. Pour devenir <b>killer</b>, il faut toucher le double de son propre numéro. Un killer vise ensuite le double des autres : chaque touche leur enlève une vie. S’il touche son propre double, il en perd une lui-même. Le dernier joueur en vie gagne.</p>
<h2>Le Shanghai</h2>
<p>Au premier tour, tout le monde vise le 1, au deuxième le 2, et ainsi de suite, souvent jusqu’à 7 ou jusqu’à 20. Seul le numéro du tour rapporte des points. Celui qui touche le simple, le double et le triple de ce numéro dans la même volée fait un <b>Shanghai</b> et gagne tout de suite. Sinon, le meilleur total l’emporte.</p>
<h2>Le Baseball</h2>
<p>Neuf manches, comme au baseball. À la première on vise le 1, à la deuxième le 2, jusqu’au 9. Un simple rapporte un point, un double deux, un triple trois. En cas d’égalité, on joue une manche de plus.</p>
<h2>Le tour du cadran</h2>
<p>Il faut toucher tous les numéros dans l’ordre, de 1 à 20, puis finir par le bull. Le premier arrivé gagne. Seul, on compte le nombre de fléchettes utilisées et on essaie de faire mieux la fois suivante.</p>
<h2>Le count-up</h2>
<p>Le plus simple de tous : on additionne ses points sur un nombre de tours fixé, souvent huit. Le total le plus haut gagne.</p>
<h2>À quelle distance se placer ?</h2>
<p>Le centre de la cible se place à 1,73 m du sol, et on lance à 2,37 m de la face de la cible. Avec des enfants, rien n’empêche de se rapprocher.</p>
<p class="petit">Le Killer, le Shanghai et le Baseball ont beaucoup de variantes : nombre de vies, de tours, zones qui comptent. Mettez-vous d’accord avant de commencer.</p>
""",
 "cta":"L’appli Fléchettes compte tous ces jeux : vous touchez la case atteinte, elle applique les règles et tient le score."},
{"slug":"regles-skyjo","appli":"scores","app_nom":"Score de jeux","app_url":"https://scores.tiroirdeshabitudes.com/","couleur":"#e63946",
 "titre":"Les règles du Skyjo et le comptage des points","date":"2027-01-18","lecture":"4 min",
 "resume":"La mise en place, le tour de jeu, les colonnes de trois cartes identiques, et le doublement des points de celui qui termine la manche.",
 "corps":"""
<p>Le Skyjo se joue de 2 à 8 joueurs. Le but est d’avoir <b>le moins de points possible</b>. Les règles s’apprennent en une manche.</p>
<h2>Les cartes</h2>
<p>Le jeu compte 150 cartes, de −2 à 12.</p>
<table><thead><tr><th>Valeur</th><th>Nombre de cartes</th></tr></thead><tbody>
<tr><td>−2</td><td>5</td></tr>
<tr><td>−1</td><td>10</td></tr>
<tr><td>0</td><td>15</td></tr>
<tr><td>De 1 à 12</td><td>10 de chaque</td></tr>
</tbody></table>
<h2>La mise en place</h2>
<p>Chacun reçoit <b>12 cartes face cachée</b>, posées devant lui en 4 colonnes de 3. Le reste forme la pioche, et on retourne une carte pour commencer la défausse. Chaque joueur retourne ensuite deux de ses cartes. Celui qui a le plus grand total visible commence.</p>
<h2>À son tour</h2>
<p>On a deux possibilités :</p>
<ul>
<li><b>Prendre la carte de la défausse</b> : il faut alors l’échanger avec une de ses 12 cartes, visible ou cachée.</li>
<li><b>Piocher</b> : on garde la carte en l’échangeant avec une des siennes, ou on la défausse et on retourne une de ses cartes cachées.</li>
</ul>
<p>La carte remplacée va toujours sur la défausse, face visible.</p>
<h2>Trois cartes identiques en colonne</h2>
<p>Si les trois cartes d’une colonne sont visibles et de même valeur, toute la colonne est défaussée. Elle ne compte plus : c’est le meilleur moyen de se débarrasser de grosses cartes.</p>
<h2>La fin de la manche</h2>
<p>Quand un joueur a retourné toutes ses cartes, chacun des autres joue <b>un dernier tour</b>. On retourne alors toutes les cartes restantes et chacun additionne les siennes.</p>
<p>Attention si vous terminez la manche : si votre total n’est pas <b>strictement le plus petit</b>, vos points sont <b>doublés</b>. À égalité avec un autre joueur, ils sont donc doublés aussi. Un total négatif ou nul, lui, ne double pas.</p>
<h2>Un exemple</h2>
<p>Alice termine la manche avec 9 points. Bruno en a 14 et Chloé 7. Chloé a fait mieux qu’Alice : Alice marque donc 18 points, Bruno 14 et Chloé 7.</p>
<h2>La fin de la partie</h2>
<p>On additionne les manches. Dès qu’un joueur atteint <b>100 points</b>, la partie s’arrête, et c’est le plus petit total qui gagne.</p>
<h2>Petits conseils</h2>
<ul>
<li>Remplacez d’abord vos grosses cartes visibles, 9 et plus.</li>
<li>Gardez deux cartes identiques dans une colonne si la troisième peut encore sortir.</li>
<li>Avant de terminer, regardez les jeux des autres : le doublement coûte cher.</li>
</ul>
""",
 "cta":"L’appli Score de jeux additionne les manches du Skyjo de 2 à 8 joueurs et s’arrête dès que quelqu’un atteint 100."},
{"slug":"regles-yams","appli":"scores","app_nom":"Score de jeux","app_url":"https://scores.tiroirdeshabitudes.com/","couleur":"#e63946",
 "titre":"Les règles du Yams et la grille de score","date":"2027-02-08","lecture":"5 min",
 "resume":"Les trois lancers, toutes les cases de la grille avec leurs points, le bonus de 35 et quelques conseils pour bien remplir sa feuille.",
 "corps":"""
<p>Le Yams, aussi appelé Yahtzee, se joue avec cinq dés et une feuille de score. On peut y jouer seul ou à plusieurs. Le but : remplir toute sa grille avec le plus de points possible.</p>
<h2>Le tour de jeu</h2>
<p>À son tour, on lance les cinq dés. On peut ensuite en garder certains et relancer les autres, <b>deux fois au maximum</b>, soit trois lancers en tout. Un dé gardé peut être relancé au lancer suivant.</p>
<p>On inscrit ensuite son résultat dans une case libre. Si rien ne convient, il faut quand même remplir une case, avec un <b>zéro</b>.</p>
<h2>Le haut de la grille</h2>
<p>Six cases, de l’As au Six. Dans chacune, on additionne seulement les dés de cette valeur : trois 5 dans la case des Cinq donnent 15 points.</p>
<p>Si le total du haut atteint <b>63 points</b>, on gagne un <b>bonus de 35</b>. Cela correspond à trois dés de chaque valeur.</p>
<h2>Le bas de la grille</h2>
<table><thead><tr><th>Case</th><th>Ce qu’il faut</th><th>Points</th></tr></thead><tbody>
<tr><td>Brelan</td><td>3 dés identiques</td><td>Somme des dés</td></tr>
<tr><td>Carré</td><td>4 dés identiques</td><td>Somme des dés</td></tr>
<tr><td>Full</td><td>3 dés identiques et une paire</td><td>25</td></tr>
<tr><td>Petite suite</td><td>4 dés qui se suivent</td><td>30</td></tr>
<tr><td>Grande suite</td><td>5 dés qui se suivent</td><td>40</td></tr>
<tr><td>Yams</td><td>5 dés identiques</td><td>50</td></tr>
<tr><td>Chance</td><td>N’importe quoi</td><td>Somme des dés</td></tr>
</tbody></table>
<h2>Un exemple</h2>
<p>Premier lancer : 4, 4, 2, 6, 1. On garde les deux 4 et on relance trois dés : 4, 3, 5. On garde les trois 4 et on relance deux dés : 4 et 2. On a donc quatre 4 et un 2. On peut marquer 18 dans la case Carré, ou 16 dans la case des Quatre.</p>
<h2>La fin de la partie</h2>
<p>La partie s’arrête quand toutes les grilles sont pleines, après 13 tours. Le plus grand total gagne.</p>
<h2>Petits conseils</h2>
<ul>
<li>Visez le bonus : il vaut plus qu’un full.</li>
<li>S’il faut barrer une case, sacrifiez plutôt celle des As : elle rapporte peu.</li>
<li>Gardez la case Chance pour un tour raté.</li>
</ul>
<h2>Les variantes</h2>
<p>Selon les feuilles, le brelan et le carré comptent la somme des cinq dés ou seulement celle des dés identiques. Certaines tables donnent aussi 100 points pour un deuxième Yams. Choisissez avant de commencer.</p>
""",
 "cta":"L’appli Score de jeux affiche la grille du Yams de chaque joueur, calcule les totaux et ajoute le bonus toute seule."},
{"slug":"regles-coinche","appli":"scores","app_nom":"Score de jeux","app_url":"https://scores.tiroirdeshabitudes.com/","couleur":"#e63946",
 "titre":"Les règles de la Coinche : enchères et points","date":"2027-02-15","lecture":"6 min",
 "resume":"Les annonces de 80 au capot, le rôle du coinché et du surcoinché, et le calcul des points quand le contrat est réussi ou chuté.",
 "corps":"""
<p>La Coinche, ou Belote contrée, se joue comme la Belote : à quatre, en deux équipes de deux, avec 32 cartes. La grande différence tient aux enchères. On ne prend pas une carte retournée, on annonce <b>combien de points on pense faire</b>.</p>
<h2>La distribution</h2>
<p>Toutes les cartes sont distribuées d’un coup : chacun en a huit avant de parler.</p>
<h2>Les enchères</h2>
<p>Chacun à son tour passe ou annonce un contrat : un nombre de points et une couleur d’atout, par exemple « 90 cœur ».</p>
<ul>
<li>On commence à <b>80</b> et on monte de 10 en 10, jusqu’à 160.</li>
<li>Chaque annonce doit dépasser la précédente.</li>
<li>Au-dessus, il y a le <b>capot</b> : faire tous les plis.</li>
<li>Les enchères s’arrêtent après trois « passe » de suite. Si tout le monde passe, on redistribue.</li>
</ul>
<h2>Coincher et surcoincher</h2>
<p>Si vous pensez que l’équipe adverse ne fera pas son contrat, dites « <b>coinché</b> » : l’enjeu est doublé et les enchères s’arrêtent. L’équipe visée peut répondre « <b>surcoinché</b> » : il est alors multiplié par quatre.</p>
<h2>La valeur des cartes</h2>
<table><thead><tr><th>Carte</th><th>À l’atout</th><th>Hors atout</th></tr></thead><tbody>
<tr><td>Valet</td><td>20</td><td>2</td></tr>
<tr><td>9</td><td>14</td><td>0</td></tr>
<tr><td>As</td><td>11</td><td>11</td></tr>
<tr><td>10</td><td>10</td><td>10</td></tr>
<tr><td>Roi</td><td>4</td><td>4</td></tr>
<tr><td>Dame</td><td>3</td><td>3</td></tr>
<tr><td>8 et 7</td><td>0</td><td>0</td></tr>
</tbody></table>
<p>Avec les 10 points du dernier pli, une donne vaut <b>162 points</b>. Le roi et la dame d’atout dans la même main, la belote-rebelote, ajoutent 20 points.</p>
<h2>Compter la donne</h2>
<p>La façon la plus simple de compter :</p>
<ul>
<li><b>Contrat réussi</b> : l’équipe qui a annoncé marque ses points faits plus la valeur du contrat. L’autre équipe marque les points de ses plis.</li>
<li><b>Contrat chuté</b> : elle marque 0, sauf sa belote. L’autre équipe marque 160 plus la valeur du contrat.</li>
</ul>
<h2>Un exemple</h2>
<p>Nord-Sud annoncent 100 à pique et font 112 points. Ils marquent 112 + 100 = <b>212</b>, et Est-Ouest marquent 50.</p>
<p>S’ils n’avaient fait que 95, le contrat serait chuté : 0 pour eux, et 160 + 100 = <b>260</b> pour Est-Ouest.</p>
<h2>La fin de la partie</h2>
<p>Avec ce comptage, on joue souvent en <b>2000 points</b>. Certaines tables préfèrent 1000 ou 1500.</p>
<h2>À décider avant de jouer</h2>
<ul>
<li>L’équipe qui réussit marque-t-elle ses points et son contrat, ou le contrat seul ?</li>
<li>Le coinché double-t-il tout, ou seulement le contrat ?</li>
<li>Arrondit-on les scores à la dizaine ?</li>
<li>Joue-t-on les annonces « sans atout » et « tout atout », qui changent la valeur des cartes ?</li>
</ul>
<p class="petit">Il n’existe pas une seule façon officielle de compter la Coinche : les usages changent d’une région et d’un club à l’autre.</p>
""",
 "cta":"L’appli Score de jeux calcule chaque donne de Coinche : contrat, coinché, surcoinché, belote et capot, avec la partie en 2000."},
{"slug":"regles-uno","appli":"scores","app_nom":"Score de jeux","app_url":"https://scores.tiroirdeshabitudes.com/","couleur":"#e63946",
 "titre":"Les règles du Uno et le comptage des points","date":"2027-03-01","lecture":"4 min",
 "resume":"Ce qu’on a le droit de poser, l’effet de chaque carte spéciale, la règle du +4 et la valeur des cartes en fin de manche.",
 "corps":"""
<p>Tout le monde connaît le Uno, mais chaque famille a ses habitudes. Voici les règles de la notice, avec le comptage des points que l’on oublie souvent.</p>
<h2>La mise en place</h2>
<p>Chacun reçoit <b>7 cartes</b>. Le reste forme la pioche, et on retourne la première carte pour commencer.</p>
<h2>À son tour</h2>
<p>On pose une carte de la <b>même couleur</b>, du <b>même numéro</b> ou du <b>même symbole</b> que celle du dessus. Si on ne peut pas, on pioche une carte. Si elle convient, on peut la poser tout de suite. Sinon, on passe son tour.</p>
<h2>Les cartes spéciales</h2>
<table><thead><tr><th>Carte</th><th>Effet</th></tr></thead><tbody>
<tr><td>+2</td><td>Le suivant pioche 2 cartes et passe son tour</td></tr>
<tr><td>Inversion</td><td>On change de sens</td></tr>
<tr><td>Passe ton tour</td><td>Le suivant ne joue pas</td></tr>
<tr><td>Joker</td><td>On choisit la couleur</td></tr>
<tr><td>Joker +4</td><td>On choisit la couleur, le suivant pioche 4 cartes et passe son tour</td></tr>
</tbody></table>
<h2>Le +4 ne se pose pas n’importe quand</h2>
<p>On ne peut le jouer que si l’on n’a <b>aucune carte de la couleur demandée</b>. Le joueur suivant peut le contester : celui qui l’a posé lui montre alors sa main. S’il a triché, c’est lui qui pioche les 4 cartes. Sinon, celui qui a contesté en pioche 6.</p>
<h2>Dire « Uno »</h2>
<p>En posant son avant-dernière carte, il faut dire « Uno ». Si quelqu’un remarque l’oubli avant que le joueur suivant ne joue, on pioche 2 cartes.</p>
<h2>Compter les points</h2>
<p>Le premier qui n’a plus de cartes gagne la manche. Il marque la valeur de <b>toutes les cartes restées dans la main des autres</b> :</p>
<table><thead><tr><th>Cartes</th><th>Points</th></tr></thead><tbody>
<tr><td>0 à 9</td><td>Leur valeur</td></tr>
<tr><td>+2, Inversion, Passe ton tour</td><td>20</td></tr>
<tr><td>Joker et Joker +4</td><td>50</td></tr>
</tbody></table>
<p>Le premier à <b>500 points</b> gagne la partie.</p>
<h2>Un exemple</h2>
<p>Léo termine. Il reste à Mia un 7 et un +2, soit 27 points, et à Sam un joker, soit 50 points. Léo marque 77 points.</p>
<h2>Peut-on empiler les +2 ?</h2>
<p>Pas selon la règle classique : le joueur visé pioche et passe son tour. C’est une variante très répandue, à décider ensemble avant de commencer.</p>
<p class="petit">Une autre façon de compter : chacun note les points de ses propres cartes restantes, et le plus petit total gagne quand un joueur atteint 500.</p>
""",
 "cta":"L’appli Score de jeux additionne les manches du Uno jusqu’à 500 points, ou jusqu’à l’objectif que vous choisissez."},
{"slug":"regles-rami","appli":"scores","app_nom":"Score de jeux","app_url":"https://scores.tiroirdeshabitudes.com/","couleur":"#e63946",
 "titre":"Les règles du Rami : poser à 51 et compter","date":"2027-03-15","lecture":"5 min",
 "resume":"Les combinaisons, la première pose à 51 points, l’échange du joker et les pénalités des cartes restées en main.",
 "corps":"""
<p>Le Rami se joue de 2 à 5 joueurs avec deux jeux de 52 cartes et des jokers. Le but est de poser toutes ses cartes en formant des combinaisons.</p>
<h2>La mise en place</h2>
<p>On distribue <b>13 cartes</b> à chacun. Le reste forme la pioche, et on retourne une carte pour commencer la défausse.</p>
<h2>Les combinaisons</h2>
<ul>
<li><b>La suite</b> : au moins trois cartes qui se suivent, de la même couleur. Par exemple 5, 6 et 7 de cœur.</li>
<li><b>Le brelan ou le carré</b> : trois ou quatre cartes de même valeur, de couleurs différentes.</li>
</ul>
<p>L’as se place avant le 2 ou après le roi, mais jamais au milieu : roi, as, 2 n’est pas une suite. Le <b>joker</b> remplace n’importe quelle carte.</p>
<h2>À son tour</h2>
<ol>
<li>On prend une carte, dans la pioche ou sur la défausse.</li>
<li>On pose des combinaisons si on le peut et si on le veut.</li>
<li>On termine en défaussant une carte.</li>
</ol>
<h2>La première pose</h2>
<p>La première fois, il faut poser au moins <b>51 points</b> en un seul tour, avec souvent une suite sans joker. Les cartes comptent ainsi :</p>
<table><thead><tr><th>Carte</th><th>Points</th></tr></thead><tbody>
<tr><td>2 à 10</td><td>Leur valeur</td></tr>
<tr><td>Valet, dame, roi</td><td>10</td></tr>
<tr><td>As</td><td>11, ou 1 devant un 2</td></tr>
<tr><td>Joker posé</td><td>La carte qu’il remplace</td></tr>
</tbody></table>
<p>Exemple : 9, 10 et valet de pique font 29 points, et trois 8 font 24 points. Total : 53, on peut poser.</p>
<h2>Après la première pose</h2>
<p>On peut compléter les combinaisons déjà sur la table, y compris celles des autres. On peut aussi reprendre un joker en le remplaçant par la carte qu’il représente, à condition de le rejouer aussitôt.</p>
<h2>La fin de la manche</h2>
<p>La manche s’arrête quand un joueur n’a plus de cartes, après sa dernière défausse. Il marque 0. Les autres comptent les cartes qu’il leur reste, au même barème, avec <b>20 points par joker</b> et 11 par as.</p>
<p>Poser toute sa main en un seul tour s’appelle un <b>rami sec</b>. Beaucoup de tables doublent alors les pénalités des autres.</p>
<h2>La fin de la partie</h2>
<p>On fixe une limite avant de commencer, par exemple 100 points pour une partie courte ou 500 pour une longue. Quand un joueur l’atteint, le plus petit total gagne.</p>
<p class="petit">Le Rami a de nombreuses variantes : pose à 30 ou 40 points, 14 cartes pour le premier joueur, joker à 25 points. Mettez-vous d’accord avant de distribuer.</p>
""",
 "cta":"L’appli Score de jeux additionne les pénalités du Rami manche après manche, avec la limite de points que vous choisissez."},
{"slug":"regles-6-qui-prend","appli":"scores","app_nom":"Score de jeux","app_url":"https://scores.tiroirdeshabitudes.com/","couleur":"#e63946",
 "titre":"Les règles du 6 qui prend ! et les têtes de bœuf","date":"2027-03-29","lecture":"4 min",
 "resume":"Où placer sa carte, ce qui se passe à la sixième, combien valent les têtes de bœuf et quand la partie s’arrête.",
 "corps":"""
<p>Le 6 qui prend ! se joue de 2 à 10 joueurs avec 104 cartes, numérotées de 1 à 104. Chaque carte porte des têtes de bœuf : ce sont des points de pénalité, et il faut en ramasser <b>le moins possible</b>.</p>
<h2>La mise en place</h2>
<p>Chacun reçoit <b>10 cartes</b>. On en pose quatre autres au milieu de la table, les unes sous les autres : elles commencent les <b>quatre rangées</b>.</p>
<h2>Le tour de jeu</h2>
<p>Tout le monde choisit une carte et la pose face cachée. On les retourne en même temps, puis on les place, <b>de la plus petite à la plus grande</b>.</p>
<p>Chaque carte va au bout de la rangée dont la dernière carte est plus petite qu’elle, et la plus proche possible.</p>
<h2>Un exemple</h2>
<p>Les rangées se terminent par 12, 37, 58 et 90. Un 41 va après le 37. Un 60 va après le 58. Un 95 va après le 90.</p>
<h2>La sixième carte</h2>
<p>Une rangée est complète à cinq cartes. Celui qui doit y poser la <b>sixième ramasse les cinq premières</b>, et sa carte commence une nouvelle rangée. Les cartes ramassées ne vont pas dans sa main : elles restent de côté jusqu’au comptage.</p>
<h2>Une carte trop petite</h2>
<p>Si votre carte est plus petite que la fin de toutes les rangées, vous ramassez la <b>rangée de votre choix</b>, en général celle qui a le moins de têtes de bœuf. Votre carte la remplace.</p>
<h2>Combien de têtes de bœuf ?</h2>
<table><thead><tr><th>Cartes</th><th>Têtes de bœuf</th></tr></thead><tbody>
<tr><td>55</td><td>7</td></tr>
<tr><td>11, 22, 33… (les doublets)</td><td>5</td></tr>
<tr><td>10, 20, 30… (les dizaines)</td><td>3</td></tr>
<tr><td>5, 15, 25… (finissent par 5)</td><td>2</td></tr>
<tr><td>Toutes les autres</td><td>1</td></tr>
</tbody></table>
<h2>La fin de la partie</h2>
<p>La manche s’arrête quand les 10 cartes sont jouées. Chacun compte ses têtes de bœuf, on les note, et on redistribue. Quand un joueur <b>atteint 66</b>, la partie s’arrête : celui qui a le moins de têtes de bœuf gagne.</p>
<h2>Petits conseils</h2>
<ul>
<li>Une carte juste au-dessus de la fin d’une rangée courte est presque sans risque.</li>
<li>Méfiez-vous des rangées de quatre ou cinq cartes : un autre joueur peut passer avant vous.</li>
<li>Ramasser une rangée qui ne vaut qu’une ou deux têtes est parfois une bonne affaire.</li>
</ul>
""",
 "cta":"L’appli Score de jeux additionne les têtes de bœuf de 2 à 10 joueurs et arrête la partie à 66."},
{"slug":"sport-pendant-les-fetes","appli":"seances","app_nom":"Séances poids du corps","app_url":"https://seances.tiroirdeshabitudes.com/","couleur":"#3d5a45",
 "titre":"Sport à Noël : 3 séances courtes pour bouger pendant les fêtes","date":"2026-12-24","lecture":"4 min",
 "resume":"Dix minutes entre deux repas, une promenade en famille, cinq minutes d’étirements : de quoi garder le rythme à Noël, sans matériel et sans culpabiliser.",
 "format":"sport-pendant-les-fetes.html","polices":"Gloock&family=EB+Garamond:ital,wght@0,400;0,600;1,400&family=Courier+Prime:wght@400;700",
 "cta":"L’appli Séances compose une séance sans matériel et vous guide à la voix. Pour les fêtes, choisissez le niveau Doux : la durée s’affiche avant de commencer."},
{"slug":"tournoi-flechettes-noel","appli":"flechettes","app_nom":"Fléchettes","app_url":"https://flechettes.tiroirdeshabitudes.com/","couleur":"#5b7083",
 "titre":"Organiser un tournoi de fléchettes à Noël, en famille","date":"2026-12-24","lecture":"4 min",
 "resume":"Le bon jeu selon les invités, le nombre de matchs à prévoir, des équipes équilibrées et deux petits jeux de Noël à essayer avec une cible.",
 "format":"tournoi-flechettes-noel.html","polices":"Cabin+Sketch:wght@700",
 "cta":"L’appli Fléchettes compte le Count-up, le Killer, le 301 et le 501. Au 301 et au 501, jouez en équipes, ou donnez à chacun son score de départ avec le handicap."},
{"slug":"jeux-noel-en-famille","appli":"scores","app_nom":"Score de jeux","app_url":"https://scores.tiroirdeshabitudes.com/","couleur":"#e63946",
 "titre":"À quoi jouer à Noël en famille ? 13 jeux selon le nombre de joueurs","date":"2026-12-24","lecture":"4 min",
 "resume":"Skyjo, Uno, Tarot, Time’s Up, Yams : quel jeu sortir le soir de Noël selon le nombre de joueurs, l’âge des enfants et le temps qu’il reste avant la bûche.",
 "format":"jeux-noel-en-famille.html","polices":"Shrikhand&family=Patrick+Hand",
 "cta":"Score de jeux compte les points de tous les jeux de cet article : choisissez le jeu, ajoutez les joueurs, l’appli fait les totaux et annonce le gagnant."},
]

# ---------- Articles des applis à venir ----------
# Ils n'ont pas de « date » : ils restent cachés. À la sortie d'une appli, donnez une date à ses articles.
# Même datés, ils attendent que l'appli ait son adresse (« url ») dans applis.py : pas d'article avant l'appli.
# Avant de dater : relire le « cta », écrit d'après la maquette, et vérifier que l'appli fait bien ce qu'il annonce.
# Clé = id de l'appli dans applis.py ; valeur = nom affiché, couleur des articles.
NOUVELLES={"respiration":("Respiration guidée","#34697a"),"cetait-quand":("C’était quand ?","#2c4fb3"),"rangement":("Où je l’ai mis ?","#17505e"),"habitudes":("Suivi d’habitudes","#a3315f"),"gratitude":("Journal de gratitude","#a81f3f")}
ARTICLES+=[dict(a,app_nom=NOUVELLES[a["appli"]][0],couleur=NOUVELLES[a["appli"]][1]) for a in [
{"slug":"coherence-cardiaque-5-minutes","appli":"respiration","lecture":"4 min",
 "titre":"La cohérence cardiaque en 5 minutes",
 "resume":"Cinq secondes pour inspirer, cinq secondes pour expirer : comment s’y prendre, à quel moment, et ce que l’on sait vraiment de ses effets.",
 "corps":"""
<p>Derrière ce nom savant, il y a un geste très simple : ralentir sa respiration jusqu’à six souffles par minute, pendant cinq minutes. Le cœur accélère un peu quand on inspire et ralentit quand on expire. En respirant lentement et régulièrement, on accorde les deux rythmes.</p>
<h2>Comment faire</h2>
<ol>
<li>Asseyez-vous, le dos droit, les pieds au sol. Desserrez la mâchoire et les épaules.</li>
<li>Inspirez pendant 5 secondes, en laissant le ventre se gonfler.</li>
<li>Expirez pendant 5 secondes, sans pousser, comme si l’air s’en allait seul.</li>
<li>Recommencez pendant 5 minutes, soit une trentaine de souffles.</li>
</ol>
<p>Si vous perdez le fil, reprenez au souffle suivant. Il n’y a rien à rattraper.</p>
<h2>Yeux ouverts ou yeux fermés ?</h2>
<p>Les deux marchent. Les yeux ouverts, suivre un mouvement lent aide à tenir le rythme. Les yeux fermés, un son qui monte et qui descend évite de compter. Essayez les deux et gardez ce qui vous demande le moins d’effort.</p>
<h2>À quel moment ?</h2>
<p>On conseille souvent trois fois par jour : au lever, avant un repas et en fin d’après-midi. C’est un repère, pas une obligation. Une seule fois, au moment où vous en avez besoin, est déjà une bonne façon de commencer : avant un rendez-vous, en rentrant du travail, ou dans une voiture garée.</p>
<h2>Ce que l’on sait, et ce que l’on ne sait pas</h2>
<p>Des études suggèrent un effet favorable sur le stress et l’anxiété. Mais beaucoup portent sur peu de personnes ou n’ont pas de groupe de comparaison, et l’effet ressemble à celui d’autres exercices de respiration lente. Autrement dit : cela peut faire du bien et ne coûte que cinq minutes, mais ce n’est pas un traitement.</p>
<h2>Les erreurs courantes</h2>
<ul>
<li><b>Prendre de trop grandes inspirations</b> : la tête tourne. Respirez lentement, pas énormément.</li>
<li><b>Forcer sur les 5 secondes</b> : commencez à 4 si c’est long, le confort passe d’abord.</li>
<li><b>Attendre un effet immédiat</b> : certains jours, il ne se passe rien de spécial.</li>
</ul>
<p class="petit">Arrêtez-vous en cas de vertige ou de gêne, et ne faites pas l’exercice en conduisant. Ces conseils sont généraux et ne remplacent pas l’avis d’un professionnel de santé, notamment en cas de maladie du cœur ou des poumons.</p>
<p class="petit">Sources : <a href="https://www.larevuedupraticien.fr/exercice/coherence-cardiaque-quels-benefices-prouves">La Revue du Praticien</a>, « Cohérence cardiaque : quels bénéfices prouvés ? » ; <a href="https://www.ulaval.ca/mon-equilibre-ul/mes-habitudes-de-vie/coherence-cardiaque">Université Laval</a>, « Cohérence cardiaque ».</p>
""",
 "cta":"Choisissez la mer, la prairie ou le feu de bois : le lieu respire au rythme de 5 secondes, et vous le suivez les yeux ouverts ou fermés."},
{"slug":"frequence-laver-draps","appli":"cetait-quand","date":"2026-12-28","lecture":"3 min",
 "titre":"Tous les combien laver ses draps, ses serviettes et sa couette ?",
 "resume":"Les repères d’un hygiéniste pour le linge de lit et de toilette, la bonne température, et comment trouver un rythme que l’on tient.",
 "corps":"""
<p>Pour les draps, la réponse courte est : toutes les semaines, et deux semaines au maximum. C’est le conseil du Dr Stéphane Gayet, hygiéniste au CHU de Strasbourg.</p>
<h2>Les repères, pièce par pièce</h2>
<table><thead><tr><th>Quoi</th><th>Tous les combien</th></tr></thead><tbody>
<tr><td>Draps</td><td>1 à 2 semaines</td></tr>
<tr><td>Pyjama</td><td>1 semaine</td></tr>
<tr><td>Serviettes de toilette</td><td>3 à 4 utilisations</td></tr>
<tr><td>Couette et oreillers</td><td>2 fois par an</td></tr>
<tr><td>Matelas</td><td>à retourner 2 fois par an</td></tr>
</tbody></table>
<h2>Pourquoi si souvent ?</h2>
<p>La nuit, le corps perd de l’eau, du sébum et des peaux mortes. Les bactéries s’en nourrissent, d’où les odeurs. Les acariens aussi, et ils peuvent aggraver un asthme, une rhinite ou un eczéma.</p>
<p>Rapprochez les lavages s’il fait chaud, si vous dormez avec un animal ou si vous êtes allergique. Si vous dormez seul et prenez votre douche le soir, deux semaines suffisent plus facilement.</p>
<h2>Bien laver</h2>
<ul>
<li>60 °C avec un cycle long pour les draps et les serviettes, si l’étiquette le permet.</li>
<li>Pas trop de lessive : l’excès de mousse lave moins bien.</li>
<li>Entre deux lavages, ouvrez la fenêtre un quart d’heure par jour et laissez le lit ouvert.</li>
</ul>
<h2>Petits conseils pour tenir le rythme</h2>
<ul>
<li>Choisissez un jour fixe, par exemple le samedi matin.</li>
<li>Gardez deux parures : l’une au lit, l’autre propre et pliée. On change sans attendre le séchage.</li>
<li>Notez la date du dernier lavage. On croit souvent que c’était « la semaine dernière ».</li>
</ul>
<p class="petit">Source : <a href="https://www.allodocteurs.fr/se-soigner-hygiene-a-quelle-frequence-faut-il-changer-ses-draps-31288.html">Allo Docteurs</a>, « À quelle fréquence faut-il changer ses draps ? ».</p>
""",
 "cta":"Notez d’un geste le jour où vous changez les draps : l’appli retient la date, apprend votre rythme et vous la redonne quand vous vous posez la question."},
{"slug":"quand-changer-brosse-a-dents","appli":"cetait-quand","date":"2026-12-28","lecture":"2 min",
 "titre":"Quand changer de brosse à dents ?",
 "resume":"Tous les trois mois, ou plus tôt si les poils s’écartent : les signes à regarder et la bonne façon de ranger sa brosse.",
 "corps":"""
<p>Une brosse à dents se change tous les trois mois, soit quatre fois par an. En France, on en change en moyenne deux fois par an : une brosse sert donc souvent deux fois trop longtemps.</p>
<h2>Les signes qu’il faut la changer plus tôt</h2>
<ul>
<li>Les poils sont pliés ou écartés, même avant trois mois.</li>
<li>Vous sortez d’une grippe, d’un Covid ou d’une gastro : les microbes restent sur les poils.</li>
</ul>
<!--dessin:brosses-->
<h2>Pourquoi c’est utile</h2>
<p>Des poils ébouriffés peuvent blesser la gencive et user l’émail. Si votre brosse s’abîme en quelques semaines, vous appuyez peut-être trop fort : parlez-en à votre dentiste.</p>
<h2>Bien la ranger</h2>
<ul>
<li>Rincez-la à l’eau après chaque brossage.</li>
<li>Laissez-la sécher debout, tête en haut, jamais à plat.</li>
<li>Évitez que les brosses de la famille se touchent dans le même verre.</li>
</ul>
<h2>Une astuce pour s’en souvenir</h2>
<p>Changez-la au début de chaque saison : tout le monde à la maison en même temps, et une seule date à retenir.</p>
<p class="petit">Source : <a href="https://www.allodocteurs.fr/a-quelle-frequence-faut-il-changer-sa-brosse-a-dents-36738.html">Allo Docteurs</a>, avec le Dr Christophe Lequart, porte-parole de l’Union française pour la santé bucco-dentaire.</p>
""",
 "cta":"Notez le jour de la brosse neuve : la vignette prend la poussière avec le temps, et la fiche vous dit depuis combien de temps vous l’avez."},
{"slug":"nettoyer-filtre-hotte","appli":"cetait-quand","date":"2026-12-28","lecture":"3 min",
 "titre":"Tous les combien nettoyer le filtre de sa hotte ?",
 "resume":"Une fois par mois pour un filtre en métal, un remplacement pour le charbon : comment reconnaître le vôtre et le nettoyer sans y passer la matinée.",
 "corps":"""
<p>Si vous cuisinez régulièrement, un filtre en métal se nettoie environ une fois par mois : c’est le rythme conseillé par le fabricant Bosch. Un filtre encrassé aspire moins bien, et la graisse finit sur les meubles.</p>
<h2>Quel filtre avez-vous ?</h2>
<table><thead><tr><th>Filtre</th><th>Que faire</th></tr></thead><tbody>
<tr><td>Métal (graisses)</td><td>Le nettoyer tous les mois</td></tr>
<tr><td>Charbon (odeurs)</td><td>Le remplacer, tous les 6 mois environ</td></tr>
</tbody></table>
<p>Le filtre à charbon n’existe que sur les hottes à recyclage, celles qui rejettent l’air dans la cuisine. Un modèle classique ne se lave pas. Certains durent plus longtemps : la notice de votre hotte a le dernier mot.</p>
<h2>Nettoyer un filtre en métal</h2>
<ol>
<li>Éteignez la hotte et la plaque, attendez que tout soit froid, puis décrochez le filtre.</li>
<li>Laissez agir un dégraissant 15 à 20 minutes.</li>
<li>Passez-le au lave-vaisselle, sans la vaisselle, si la notice l’autorise. Sinon, brossez-le à l’eau chaude avec du liquide vaisselle.</li>
<li>Rincez, laissez sécher complètement, puis remettez-le.</li>
</ol>
<h2>Le test de la feuille</h2>
<p>Hotte en marche, approchez une feuille d’essuie-tout du filtre, plaque éteinte. Si elle reste collée, l’air passe bien. Si elle tombe, il est temps de nettoyer.</p>
<p class="petit">Source : <a href="https://www.bosch-home.fr/nos-astuces/nos-conseils/hottes/entretien-filtres">Bosch</a>, « Entretien des filtres ». Les durées varient selon les marques et les modèles.</p>
""",
 "cta":"Le filtre de la hotte est typiquement la chose dont on ne sait plus quand on l’a faite. Notez-la une fois, l’appli s’en souvient."},
{"slug":"papiers-importants-combien-de-temps","appli":"rangement","date":"2026-12-28","lecture":"4 min",
 "titre":"Papiers importants : combien de temps les garder, et où les ranger",
 "resume":"Factures, assurance, impôts, bulletins de salaire : les durées officielles dans un tableau, et un rangement en trois pochettes pour tout retrouver.",
 "corps":"""
<p>On garde souvent trop de papiers, et pas toujours les bons. Trois durées couvrent l’essentiel : 2 ans, 5 ans et toujours.</p>
<h2>Les durées à connaître</h2>
<table><thead><tr><th>Papier</th><th>À garder</th></tr></thead><tbody>
<tr><td>Contrat d’assurance habitation ou auto</td><td>2 ans après la fin du contrat</td></tr>
<tr><td>Remboursements de santé</td><td>2 ans</td></tr>
<tr><td>Factures d’énergie, d’eau, de téléphone</td><td>5 ans</td></tr>
<tr><td>Relevés de compte</td><td>5 ans</td></tr>
<tr><td>Bail et quittances de loyer</td><td>La location + 3 ans</td></tr>
<tr><td>Gros travaux</td><td>10 ans</td></tr>
<tr><td>Bulletins de salaire</td><td>Jusqu’à la retraite</td></tr>
<tr><td>Livret de famille, actes d’état civil, carnet de santé</td><td>Toujours</td></tr>
</tbody></table>
<p>Pour l’impôt sur le revenu, gardez l’avis jusqu’au 31 décembre de la deuxième année qui suit sa mise en recouvrement. Ces durées sont des minimums : en cas de litige, gardez tout.</p>
<h2>Trois pochettes suffisent</h2>
<ol>
<li><b>Toujours</b> : état civil, diplômes, carnets de santé, bulletins de salaire. À l’abri de l’eau, donc pas à la cave.</li>
<li><b>En cours</b> : contrats, bail, factures de l’année. À portée de main.</li>
<li><b>À jeter un jour</b> : le reste, rangé par année. Écrivez l’année de tri sur la pochette.</li>
</ol>
<h2>Le tri d’une fois par an</h2>
<p>En janvier, ouvrez la troisième pochette, sortez ce qui a dépassé sa date et détruisez-le : un papier avec votre nom, votre adresse et un numéro de compte ne va pas entier à la poubelle.</p>
<h2>Et les passeports ?</h2>
<p>Le plus dur n’est pas de les garder, c’est de savoir où ils sont la veille du départ. Choisissez une seule place, dites-la à voix haute en les rangeant, et prévenez quelqu’un de la maison.</p>
<p class="petit">Source : <a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F19134">Service-Public.gouv.fr</a>, « Durée de conservation des papiers », consulté le 27 décembre 2026. La liste complète et les cas particuliers y sont détaillés.</p>
""",
 "cta":"Rangez une fois, notez la pièce et l’endroit : le jour où vous cherchez le livret de famille ou les passeports, la bonne pièce s’allume."},
{"slug":"retrouver-objet-perdu-maison","appli":"rangement","date":"2026-12-28","lecture":"4 min",
 "titre":"Retrouver un objet perdu à la maison : la méthode en 5 étapes",
 "resume":"Pourquoi on oublie où l’on pose ses affaires, comment chercher sans retourner toute la maison, et le petit geste qui évite de recommencer.",
 "corps":"""
<p>On ouvre trois fois le même tiroir, puis on accuse le reste de la famille. Chercher au hasard fatigue et fait passer à côté. Une méthode simple marche mieux.</p>
<h2>Pourquoi on oublie</h2>
<p>Le plus souvent, la mémoire n’a rien perdu : elle n’a rien enregistré. On pose ses clés en pensant à autre chose, et l’endroit n’est jamais noté. Le psychologue Daniel Schacter, de Harvard, parle d’une défaillance entre la mémoire et l’attention.</p>
<h2>La méthode</h2>
<ol>
<li><b>Refaites le film.</b> Quand l’avez-vous eu en main pour la dernière fois ? Que faisiez-vous juste après ?</li>
<li><b>Commencez par ses places habituelles</b>, puis par les endroits où vous l’avez déjà perdu.</li>
<li><b>Cherchez une couleur ou une matière</b>, pas « les clés » : un éclat de métal, un cordon rouge. L’œil trie plus vite.</li>
<li><b>Découpez la pièce en cases</b> et finissez une case avant de passer à la suivante. Un papier collé marque ce qui est vu.</li>
<li><b>Changez de point de vue</b> : accroupi, puis en regardant en hauteur. Terminez par les endroits absurdes, comme le frigo ou la poche d’un manteau.</li>
</ol>
<h2>Ne plus le perdre</h2>
<ul>
<li><b>Ce qui sert tous les jours</b> : une seule place, toujours la même. Un bol dans l’entrée suffit.</li>
<li><b>Ce qui sert une fois par an</b> : dites à voix haute où vous le rangez, et pourquoi là. « Les passeports dans le bureau, avec les papiers du voyage. »</li>
<li><b>Ce que toute la maison utilise</b> : notez-le quelque part où les autres peuvent le lire.</li>
</ul>
<p class="petit">Si vous égarez nettement plus d’objets qu’avant, et que d’autres oublis gênent le quotidien, parlez-en à votre médecin.</p>
<p class="petit">Sources : <a href="https://www.npr.org/2024/10/31/nx-s1-5050813/expert-techniques-to-find-missing-objects">NPR</a>, techniques de recherche expliquées par des spécialistes (en anglais) ; <a href="https://fr.euronews.com/2026/01/31/ou-ai-je-mis-mes-cles-astuces-pour-se-souvenir-ou-lon-pose-ses-affaires">Euronews</a>, « Où ai-je mis mes clés ? ».</p>
""",
 "cta":"Notez la place d’un objet au moment où vous le rangez, avec une photo si vous voulez. Le jour venu, tapez son nom : la bonne pièce s’allume."},
{"slug":"numeroter-cartons-demenagement","appli":"rangement","date":"2026-12-28","lecture":"3 min",
 "titre":"Numéroter ses cartons de déménagement pour tout retrouver",
 "resume":"Un numéro sur le carton, une liste à côté, une pièce d’arrivée : la méthode qui évite d’ouvrir douze cartons pour trouver la cafetière.",
 "corps":"""
<p>« Cuisine » écrit sur neuf cartons n’aide personne. Un numéro, si : il est court, unique, et il renvoie à une liste aussi détaillée que vous voulez.</p>
<h2>La méthode</h2>
<ol>
<li>Écrivez un grand numéro sur <b>deux côtés</b> du carton et sur le dessus. Empilé, il en reste toujours un visible.</li>
<li>À côté, écrivez la <b>pièce d’arrivée</b>, pas la pièce de départ.</li>
<li>Dans la liste, notez le numéro et <b>trois à cinq objets</b> qui comptent. Pas besoin de tout écrire.</li>
<li>Faites-le au moment de fermer le carton. Le lendemain, on ne sait déjà plus.</li>
</ol>
<h2>Un exemple</h2>
<table><thead><tr><th>Carton</th><th>Pièce d’arrivée</th><th>Dedans</th></tr></thead><tbody>
<tr><td>1</td><td>Cuisine</td><td>Cafetière, tasses, ouvre-boîte</td></tr>
<tr><td>2</td><td>Chambre</td><td>Draps, couette, réveil</td></tr>
<tr><td>3</td><td>Bureau</td><td>Box internet, chargeurs, multiprise</td></tr>
</tbody></table>
<h2>Le carton du premier soir</h2>
<p>Gardez-le avec vous, pas dans le camion : draps, serviettes, papier toilette, savon, chargeurs, un tournevis, des ampoules, de quoi manger et le petit-déjeuner du lendemain.</p>
<h2>Petits conseils</h2>
<ul>
<li>Les livres dans les petits cartons, le léger dans les grands.</li>
<li>Papiers, bijoux et clés voyagent avec vous.</li>
<li>Photographiez les branchements avant de débrancher.</li>
<li>À l’arrivée, comptez les cartons : s’il manque le 14, vous le savez avant le départ du camion.</li>
</ul>
<p>Et pour ceux que l’on n’ouvre pas tout de suite, gardez la liste : dans un an, elle dira encore où sont les décorations de Noël.</p>
""",
 "cta":"Le mode déménagement garde la liste de chaque carton et sa pièce d’arrivée. Cherchez « cafetière », l’appli vous dit lequel ouvrir."},
{"slug":"habitude-21-jours","appli":"habitudes","lecture":"4 min",
 "titre":"21 jours pour prendre une habitude : mythe ou réalité ?",
 "resume":"D’où vient ce chiffre, ce qu’une étude a mesuré (66 jours en moyenne, de 18 à 254), et pourquoi manquer un jour n’est pas grave.",
 "corps":"""
<p>C’est un mythe, mais une bonne nouvelle se cache derrière : il n’y a pas de date limite, et un jour manqué ne remet pas le compteur à zéro.</p>
<h2>D’où viennent les 21 jours ?</h2>
<p>D’un livre de 1960. Son auteur, le chirurgien esthétique Maxwell Maltz, avait remarqué que ses patients mettaient environ 21 jours à se faire à leur nouveau visage. C’était une observation, pas une expérience, et elle ne parlait pas de sport ni de lecture. Le chiffre est resté parce qu’il est court et encourageant.</p>
<h2>Ce qu’une étude a mesuré</h2>
<p>À Londres, l’équipe de Phillippa Lally a suivi 96 étudiants. Chacun avait choisi un geste quotidien : un fruit au déjeuner, un quart d’heure de course avant le dîner. Il a fallu en moyenne <b>66 jours</b> pour que le geste devienne presque automatique, avec d’énormes écarts : de 18 jours à une estimation de 254.</p>
<!--dessin:jours-->
<p>Les gestes simples s’installent plus vite : dans cette étude, le sport demandait environ une fois et demie plus de temps que boire ou manger quelque chose.</p>
<h2>Et si on manque un jour ?</h2>
<p>Presque rien ne change. Dans l’étude, un oubli isolé n’avait pas d’effet notable. Ce qui compte, c’est de reprendre : ce sont les oublis nombreux qui empêchent l’habitude de s’installer.</p>
<h2>Petits conseils pour que ça tienne</h2>
<ul>
<li><b>Accrochez le geste à un moment précis</b> : « après le café du matin » marche mieux que « plus souvent ».</li>
<li><b>Commencez très petit</b> : deux pages, cinq minutes, un verre d’eau.</li>
<li><b>Une habitude à la fois</b>, jusqu’à ce qu’elle ne demande plus d’effort.</li>
<li><b>Après une pause</b>, reprenez en plus petit au lieu de vouloir rattraper.</li>
</ul>
<p class="petit">Sources, en anglais : <a href="https://www.scientificamerican.com/article/how-long-does-it-really-take-to-form-a-habit/">Scientific American</a> ; <a href="https://bps.org.uk/research-digest/how-form-habit">British Psychological Society</a> et <a href="https://www.surrey.ac.uk/news/does-it-really-take-66-days-form-habit-we-asked-expert-dr-pippa-lally">Université du Surrey</a>, sur l’étude de Phillippa Lally et de ses collègues.</p>
""",
 "cta":"Un geste pour noter la journée, sans reproche les jours où l’on oublie : l’appli montre le chemin parcouru, pas les trous."},
{"slug":"noter-trois-choses-positives","appli":"gratitude","lecture":"4 min",
 "titre":"Pourquoi noter trois choses positives, et à quel rythme",
 "resume":"Ce que l’on sait des journaux de gratitude, pourquoi une ou deux fois par semaine peut suffire, et des idées pour les jours où rien ne vient.",
 "corps":"""
<p>L’idée tient sur un ticket de caisse : écrire deux ou trois choses qui ont été bonnes, même minuscules. Le café bu au soleil. Le message d’une amie. Le bus qui attendait.</p>
<h2>Est-ce que ça marche ?</h2>
<p>Un peu, et c’est déjà bien. Dans une étude connue de Robert Emmons et Michael McCullough, les personnes qui notaient chaque semaine leurs raisons d’être reconnaissantes se disaient plus satisfaites de leur vie que celles qui notaient leurs tracas.</p>
<p>D’autres chercheurs ont ensuite rassemblé 27 études et 3 675 personnes : l’effet sur les symptômes d’anxiété et de dépression existe, mais il est modeste. Un carnet peut éclairer une journée. Il ne remplace pas une aide quand on va mal.</p>
<h2>Tous les jours ? Pas forcément</h2>
<p>La chercheuse Sonja Lyubomirsky a comparé deux rythmes pendant six semaines. Les personnes qui écrivaient <b>une fois par semaine</b> se sentaient plus heureuses à la fin. Celles qui écrivaient trois fois par semaine, non. À trop répéter, on finit peut-être par remplir une case.</p>
<p>Alors écrivez quand vous en avez envie, une ou deux fois par semaine, et ne comptez pas les jours manqués.</p>
<h2>Mieux noter</h2>
<ul>
<li><b>Soyez précis</b> : « le fou rire avec Léo dans la voiture » plutôt que « ma famille ».</li>
<li><b>Pensez aux personnes</b> avant les choses.</li>
<li><b>Gardez les surprises</b> : ce que l’on n’attendait pas marque davantage.</li>
<li><b>Une seule chose bien racontée</b> vaut mieux que trois vite faites.</li>
</ul>
<h2>Un exemple pour les jours sans idée</h2>
<ul>
<li>Qu’est-ce qui a été plus facile que prévu ?</li>
<li>Qui vous a rendu service, même un peu ?</li>
<li>Qu’avez-vous mangé, entendu ou vu de bon ?</li>
<li>Qu’est-ce qui vous manquerait si cela disparaissait demain ?</li>
</ul>
<h2>Le plaisir de relire</h2>
<p>Un mois plus tard, on a oublié presque tous ces petits moments. Les retrouver est souvent la meilleure partie.</p>
<p class="petit">Si vous vous sentez triste ou anxieux depuis plusieurs semaines, parlez-en à un professionnel de santé.</p>
<p class="petit">Sources, en anglais : <a href="https://emmons.faculty.ucdavis.edu/gratitude">Robert Emmons, université de Californie à Davis</a> ; <a href="https://greatergood.berkeley.edu/article/item/tips_for_keeping_a_gratitude_journal">Greater Good, université de Californie à Berkeley</a> ; <a href="https://link.springer.com/article/10.1007/s10902-020-00236-6">Journal of Happiness Studies</a>, synthèse de 27 études.</p>
""",
 "cta":"Écrivez une à trois petites choses sur une carte postale, glissez-la dans la boîte : elle vous revient un mois plus tard."},
]]
