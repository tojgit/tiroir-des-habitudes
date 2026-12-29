// Une partie de Cricket : tableau de marques et points calculés
(function(){const P=Plateau({fond:"bois",nom:"La cible et le tableau de marques"}),N=[20,19,18,17,16,15,"B"];
P.cible(106,170,102);const M=[{},{}],pts=[0,0];let vif=null;
const sym=k=>`<svg width="22" height="18" viewBox="0 0 80 80" style="vertical-align:middle"><g fill="none" stroke="#c8323f" stroke-width="9" stroke-linecap="round">${["",'<path d="M22 58 58 22"/>','<path d="M22 58 58 22M22 22l36 36"/>','<path d="M25 55 55 25M25 25l30 30"/><circle cx="40" cy="40" r="32"/>'][k]}</g></svg>`;
const tab=()=>`<table><tr><td>Vous</td><td></td><td>Inès</td></tr>${N.map(n=>`<tr class="${vif===n?"on":""}"><td>${sym(M[0][n]||0)}</td><td style="text-align:center;font-weight:900">${n==="B"?"Bull":n}</td><td>${sym(M[1][n]||0)}</td></tr>`).join("")}</table>`;
P.add("tab","txt",0,{x:285,y:170,c:"papier"});const maj=()=>{P.m("tab",{t:tab()});P.tete=[["Vous",pts[0]],"Cricket",["Inès",pts[1]]]};maj();
const joue=(p,l)=>{P.tir(l,z=>{const n=z==="B"||z==="25"?"B":+z.slice(1);vif=null;if(N.includes(n)){vif=n;let k=z==="B"?2:({T:3,D:2}[z[0]]||1);const v=n==="B"?25:n;while(k--){if((M[p][n]||0)<3)M[p][n]=(M[p][n]||0)+1;else if((M[1-p][n]||0)<3)pts[p]+=v}}maj()})};
for(const n of[15,16,17,18,19,20])P.zone("z"+n,"N"+n);P.zone("zB","25");P.zone("zT20","T20");P.zone("zT19","T19");
const Z=["z15","z16","z17","z18","z19","z20","zB"];
P.chap="Le but";P.montre(Z);P.etape("Sept cibles, pas une de plus",["Au Cricket, seuls comptent les numéros de <b>15 à 20</b> et le <b>bull</b>. Le reste de la cible ne rapporte rien.","Vous jouez contre Inès. Le tableau à droite garde les marques de chacun."]);
P.cache(Z);P.chap="Fermer";joue(0,["S20","S20","S20"]);P.etape("Trois touches pour fermer",["Première touche : un trait. Deuxième : une croix. Troisième : un cercle, le 20 est <b>fermé</b>.","Un double compte pour deux touches, un triple pour trois."]);
joue(1,["T19","S7","S18"]);P.etape("Inès ferme le 19 d’un coup",["Son triple 19 vaut trois touches. Le 7 ne compte pas. Et elle commence le 18."]);
P.chap="Marquer";joue(0,["T20","S5","S20"]);P.etape("Un numéro fermé rapporte",["Le 20 est fermé chez vous, <b>pas chez Inès</b>. Votre triple rapporte 60 points, et le dernier 20 en ajoute 20."]);
joue(1,["T20","S19","S19"]);P.etape("Inès coupe le robinet",["Elle ferme le 20 à son tour : il est <b>mort</b>, plus personne n’y marque.","Elle en profite pour marquer deux fois 19, puisque vous n’avez pas fermé ce numéro."]);
vif=null;maj();P.retirer();P.montre(["zT20","zT19","z15"]);P.etape("À vous de choisir",["Vous menez 80 à 38, mais Inès peut encore marquer sur un numéro.","<b>Que visez-vous pour l’arrêter ?</b>"],{choix:["zT20","zT19","z15"],bon:"zT19",non:{zT20:"Le 20 est fermé chez vous deux : il ne sert plus à rien.",z15:"Le 15 est à fermer aussi, mais ce n’est pas là qu’Inès marque ses points."}});
P.cache(["zT20","zT19","z15"]);joue(0,["T19","S18","D18"]);P.etape("Le 19 est mort lui aussi",["Votre triple 19 ferme le numéro d’Inès. Puis un simple et un double 18 : trois touches, le 18 est fermé.","Un peu de défense, un peu d’attaque : c’est tout le Cricket."]);
P.chap="Gagner";for(const n of[17,16,15])M[0][n]=3;M[1][18]=3;M[1][17]=3;M[1][16]=2;pts[1]=72;M[0].B=1;vif="B";P.retirer();maj();P.vue(1200);joue(0,["B"]);P.etape("Tout fermer, avec assez de points",["Quelques tours plus tard, il ne vous manquait que le bull. Le centre compte pour deux touches : c’est fermé.","Vous avez <b>tout fermé</b> et <b>au moins autant de points</b> qu’Inès, 80 contre 72 : gagné."]);
P.etape("À trois ou plus : le cut-throat",["Dans cette variante, vos points vont <b>aux adversaires</b> qui n’ont pas fermé le numéro. Le but devient d’en avoir le moins."]);
Jouer("cricket",P)})();
