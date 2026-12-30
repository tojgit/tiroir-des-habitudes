# Illustrations des articles du Carnet. ARTICLES_ILLUSTRES[slug] : le dessin d'en-tête, sa légende et trois repères « en bref ».
# BLOCS[nom] : dessins placés dans le texte par « <!--dessin:nom--> » (articles.py).
# Les figurines viennent de l'appli Séances (js/animations.js), copiées dans figurines.json.
import json,math,os
FIG=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"figurines.json"),encoding="utf-8"))
OS=[("S","E2",1),("E2","H2",1),("P","K2",1),("K2","F2",1),("S","P",0),("P","K",0),("K","F",0),("S","E",0),("E","H",0)]
def pose(**k):
    for a in "EHKF": k.setdefault(a+"2",k[a])
    return k
# Poses absentes de l'appli
FIG["pompesMur"]={"p":2.4,"prop":[[126,20,126,103]],"f":[pose(head=[89,24],S=[84,37],E=[104,40],H=[124,42],P=[72,68],K=[64,84],F=[56,100]),pose(head=[107,28],S=[101,40],E=[100,54],H=[124,42],P=[82,70],K=[69,85],F=[56,100])]}
FIG["pompesChaise"]={"p":2.4,"prop":[[96,76,128,76],[100,76,100,103],[124,76,124,103]],"f":[pose(head=[111,37],S=[103,46],E=[106,60],H=[109,75],P=[72,70],K=[52,86],F=[33,100]),pose(head=[118,57],S=[108,64],E=[94,66],H=[109,75],P=[74,80],K=[53,90],F=[33,100])]}
FIG["plancheGenoux"]={"p":3,"prop":[],"f":[pose(head=[121,75],S=[110,81],E=[108,100],H=[124,100],P=[78,87],K=[52,99],F=[34,92]),pose(head=[121,76],S=[110,82],E=[108,100],H=[124,100],P=[78,88],K=[52,99],F=[34,92])]}
FIG["rotationBuste"]={"p":2,"prop":[],"f":[pose(head=[80,18],S=[80,30],E=[64,38],H=[50,44],E2=[72,42],H2=[56,50],P=[80,60],K=[75,80],F=[73,100],K2=[85,80],F2=[87,100]),pose(head=[80,18],S=[80,30],E=[88,42],H=[104,50],E2=[96,38],H2=[110,44],P=[80,60],K=[75,80],F=[73,100],K2=[85,80],F2=[87,100])]}
def cadre(k,marge=9):
    pts=[(c[0],c[1],10 if a=="head" else 4) for f in FIG[k]["f"] for a,c in f.items()]+[(x,y,2) for l in FIG[k]["prop"] for x,y in ((l[0],l[1]),(l[2],l[3]))]
    return min(x-m for x,y,m in pts)-marge,min(y-m for x,y,m in pts)-marge,max(x+m for x,y,m in pts)+marge,108
def figurine(k,x=0,y=0,w=None,h=None,classe=""):
    """Figurine animée, cadrée dans une boîte w × h posée en (x, y) ; sans boîte, un <svg> à part entière."""
    A=FIG[k];f=A["f"];n=len(f);x0,y0,x1,y1=cadre(k)
    def an(attr,vals):
        v=vals+[vals[0]]
        return "" if len(set(v))==1 else f'<animate attributeName="{attr}" dur="{A["p"]}s" repeatCount="indefinite" calcMode="spline" keyTimes="{";".join(f"{i/n:.3g}" for i in range(n+1))}" keySplines="{";".join([".4 0 .6 1"]*n)}" values="{";".join(map(str,v))}"/>'
    s="".join(f'<line x1="{l[0]}" y1="{l[1]}" x2="{l[2]}" y2="{l[3]}" stroke="#b8863a" stroke-width="3.5"/>' for l in A["prop"])
    s+=f'<path d="M{x0+3} 104H{x1-3}" stroke="#c9bfa9" stroke-width="2"/>'
    for a,b,fond in OS:
        co=[("x1",a,0),("y1",a,1),("x2",b,0),("y2",b,1)]
        s+=f'<line {" ".join(f"""{t}="{f[0][j][i]}" """.strip() for t,j,i in co)} stroke="{"#8c93a3" if fond else "#1f2a44"}" stroke-width="6">'+"".join(an(t,[p[j][i] for p in f]) for t,j,i in co)+"</line>"
    s+=f'<circle cx="{f[0]["head"][0]}" cy="{f[0]["head"][1]}" r="8" fill="var(--c)">'+an("cx",[p["head"][0] for p in f])+an("cy",[p["head"][1] for p in f])+"</circle>"
    pos=f'x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMax meet"' if w else 'class="figurine" aria-hidden="true"'
    return f'<svg {pos} viewBox="{x0} {y0} {x1-x0} {y1-y0}"><g fill="none" stroke-linecap="round">{s}</g></svg>'

COEUR="M10 18C2 12 0 8 2 4.5 4 1.5 8 2 10 6 12 2 16 1.5 18 4.5 20 8 18 12 10 18Z"
PIQUE="M10 1C16 7 20 9 18 13 16 16 13 15 11 13L13 19H7L9 13C7 15 4 16 2 13 0 9 4 7 10 1Z"
CARREAU="M10 0 18 10 10 20 2 10Z"
TREFLE="M10 1a4.5 4.5 0 0 1 4 6.5 4.5 4.5 0 1 1-3 6.500L13 19H7l2-5a4.5 4.5 0 1 1-3-6.500A4.5 4.5 0 0 1 10 1Z"
ENCRE,ROUGE,OR,VERT,BLEU="#1f2a44","#c8323f","#e0a52e","#3d8a5f","#2f6ea3"
def txt(x,y,s,t=20,c=ENCRE,a="middle",g=900): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Nunito,sans-serif" font-weight="{g}" font-size="{t}" fill="{c}">{s}</text>'
def carte(x,y,l,val,fond="#fff",c=ENCRE,rot=0,motif=None,bord=ENCRE,taille=None):
    """Carte centrée en (x, y), largeur l."""
    h=l*1.45;t=taille or l*.5
    m=f'<path transform="translate({-l*.2:.1f} {h*.1:.1f}) scale({l*.02:.3f})" d="{motif}" fill="{c}"/>' if motif else ""
    return f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-l/2+3}" y="{-h/2+5}" width="{l}" height="{h}" rx="{l*.12:.1f}" fill="#1f2a4426"/><rect x="{-l/2}" y="{-h/2}" width="{l}" height="{h}" rx="{l*.12:.1f}" fill="{fond}" stroke="{bord}" stroke-width="2.5"/>'+(txt(0,(-h*.08 if motif else t*.35),val,t,c) if val!="" else "")+m+"</g>"
def dos(x,y,l,rot=0):
    h=l*1.45
    return f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-l/2}" y="{-h/2}" width="{l}" height="{h}" rx="{l*.12:.1f}" fill="#fff" stroke="{ENCRE}" stroke-width="2.5"/><rect x="{-l/2+l*.12}" y="{-h/2+l*.12}" width="{l*.76}" height="{h-l*.24}" rx="{l*.06:.1f}" fill="var(--c)" opacity=".8"/></g>'
def de(x,y,v,t=62,rot=0,actif=True):
    P={1:[(0,0)],2:[(-1,-1),(1,1)],3:[(-1,-1),(0,0),(1,1)],4:[(-1,-1),(1,-1),(-1,1),(1,1)],5:[(-1,-1),(1,-1),(0,0),(-1,1),(1,1)],6:[(-1,-1),(1,-1),(-1,0),(1,0),(-1,1),(1,1)]}[v]
    return f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-t/2+3}" y="{-t/2+5}" width="{t}" height="{t}" rx="{t*.2}" fill="#1f2a4426"/><rect x="{-t/2}" y="{-t/2}" width="{t}" height="{t}" rx="{t*.2}" fill="{"var(--c)" if actif else "#fff"}" stroke="{ENCRE}" stroke-width="2.5"/>'+"".join(f'<circle cx="{a*t*.26:.1f}" cy="{b*t*.26:.1f}" r="{t*.09:.1f}" fill="{"#fff" if actif else ENCRE}"/>' for a,b in P)+"</g>"
N=[20,1,18,4,13,6,10,15,2,17,3,19,7,16,8,11,14,9,12,5]
def cible(cx,cy,R,vifs=None,doubles=False):
    """Cible ; vifs = numéros mis en avant (None : tous), doubles = seul l'anneau des doubles ressort."""
    k=R/206
    pt=lambda r,a:f"{r*math.sin(a):.1f} {-r*math.cos(a):.1f}"
    arc=lambda r1,r2,a,b:f"M{pt(r2,a)}A{r2} {r2} 0 0 1 {pt(r2,b)}L{pt(r1,b)}A{r1} {r1} 0 0 0 {pt(r1,a)}Z"
    s=f'<circle cx="4" cy="8" r="206" fill="#1f2a4426"/><circle r="206" fill="{ENCRE}"/>'
    for i,n in enumerate(N):
        a=(i-.5)*math.pi/10;b=a+math.pi/10;p=i%2;on=vifs is None or n in vifs
        simple=("#f3e7cc" if p else "#3a4663") if on and not doubles else ("#d9d5ca" if p else "#c3c3c4")
        anneau=(VERT if p else ROUGE) if on and not doubles else "#aeb0b5"
        for r1,r2,c in ((16,99,simple),(107,162,simple),(99,107,anneau),(162,170,OR if doubles else anneau)):
            s+=f'<path d="{arc(r1,r2,a,b)}" fill="{c}" stroke="#fffdf8" stroke-width=".8"/>'
        x,y=pt(188,i*math.pi/10).split()
        s+=txt(x,float(y)+7,n,20,"#fff" if on else "#8c93a3")
    s+=f'<circle r="16" fill="{OR if doubles else VERT}"/><circle r="7" fill="{ROUGE}"/>'
    return f'<g transform="translate({cx} {cy}) scale({k:.3f})">{s}</g>'
def flechette(x,y,rot=0): return f'<g transform="translate({x} {y}) rotate({rot})"><path d="M4 6 32 42" stroke="#0004" stroke-width="5"/><path d="M0 0 18 22" stroke="#d5d9e2" stroke-width="3"/><path d="M15 19 28 35" stroke="{OR}" stroke-width="7" stroke-linecap="round"/><path d="M26 30 46 40 40 54 24 40Z" fill="var(--c)" stroke="#fff" stroke-width="1.5"/></g>'
def repere(x1,y1,x2,y2,t,sous=""): return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{ENCRE}" stroke-width="2"/><circle cx="{x1}" cy="{y1}" r="4.5" fill="{OR}" stroke="{ENCRE}" stroke-width="2"/>'+txt(x2+8,y2+2,t,20,a="start")+(txt(x2+8,y2+21,sous,15,"#5e6372","start",700) if sous else "")
def bulle(x,y,l,t,c,fond,queue): return f'<path d="M{x+queue} {y+44}l-4 26 26-26z" fill="{fond}" stroke="{ENCRE}" stroke-width="2.5"/><rect x="{x}" y="{y}" width="{l}" height="48" rx="24" fill="{fond}" stroke="{ENCRE}" stroke-width="2.5"/><path d="M{x+queue+1} {y+44}h20v3h-20z" fill="{fond}"/>'+txt(x+l/2,y+33,t,25,c)
def semaine(jours,douces=()):
    s=""
    for i,j in enumerate("LMMJVSD"):
        x=10+i*66;f=i in jours;d=i in douces
        s+=f'<rect x="{x}" y="4" width="58" height="58" rx="14" fill="{"var(--c)" if f else "#fff"}" stroke="{"var(--c)" if f or d else "#cfc6b2"}" stroke-width="2.5"{" stroke-dasharray=\"6 5\"" if d else ""}/>'+txt(x+29,41,j,22,"#fff" if f else "#5e6372")
    return s
def quille(x,y,n): return f'<path d="M{x-19} {y+34}V{y-14}l38-15v63z" fill="#e8c88f" stroke="{ENCRE}" stroke-width="2.5" stroke-linejoin="round"/><path d="M{x+9} {y-24}l10-4v62H{x+9}z" fill="#1f2a4422"/><path d="M{x-19} {y-14}l38-15v7l-38 15z" fill="#c99a55"/>'+txt(x-1,y+21,n,20)
def bandes(l):
    s=""
    for r,(fin,nouv) in enumerate(l):
        y=43+r*77
        s+="".join(f'<rect x="{34+i*62}" y="{y-34}" width="48" height="68" rx="6" fill="#efe7d6"/>' for i in range(2))+carte(182,y,48,fin,c=ENCRE,taille=22)
        s+=(f'<path d="M216 {y}h38m-9-8 9 8-9 8" fill="none" stroke="{ENCRE}" stroke-width="3" stroke-linecap="round"/>'+carte(290,y,48,nouv,"var(--c)","#fff",3,taille=22)) if nouv else ""
        s+=txt(330,y+7,{12:"",37:"41 va après 37",58:"60 va après 58",90:"95 va après 90"}[fin],16,"#5e6372","start",800)
    return s
def skyjo():
    g=[["dos",9,3,"dos"],[5,9,"dos",0],["dos",9,-1,7]];F={9:"#e58a2c",3:"#7fbf6a",5:"#e9cf4a",0:"#8cc6e8",-1:"#5a6fc0",7:"#e9b23a"};s='<rect x="155" y="4" width="80" height="304" rx="14" fill="none" stroke="var(--c)" stroke-width="4" stroke-dasharray="9 7"/>'
    for r,l in enumerate(g):
        for c,v in enumerate(l):
            x=105+c*90;y=54+r*97
            s+=dos(x,y,60) if v=="dos" else carte(x,y,60,str(v).replace("-","−"),F[v],"#fff" if v in(-1,9) else ENCRE)
    return s+f'<rect x="146" y="290" width="98" height="28" rx="14" fill="{ENCRE}"/>'+txt(195,310,"0 point",17,"#fff")
def tarot():
    def t(x,y,r,v,d): return f'<g transform="translate({x} {y}) rotate({r})"><rect x="-55" y="-118" width="116" height="240" rx="12" fill="#1f2a4426"/><rect x="-58" y="-122" width="116" height="240" rx="12" fill="#fff" stroke="{ENCRE}" stroke-width="2.5"/><rect x="-46" y="-84" width="92" height="164" rx="6" fill="{d[0]}"/>{d[1]}{txt(-38,-94,v,24,a="start")}<g transform="rotate(180)">{txt(-38,-90,v,24,a="start")}</g></g>'
    soleil=f'<circle r="26" fill="{OR}"/>'+"".join(f'<path d="M0-34v-14" stroke="{OR}" stroke-width="6" stroke-linecap="round" transform="rotate({i*45})"/>' for i in range(8))
    fleur='<path d="M0 60C-4 20 4 10 0-10" stroke="#fff" stroke-width="5" fill="none"/>'+"".join(f'<ellipse cy="-34" rx="11" ry="20" fill="#fff" transform="rotate({i*72} 0 -14)"/>' for i in range(5))+f'<circle cy="-14" r="9" fill="{OR}"/>'
    fou=f'<path d="M-30 6Q-44-44-14-34L0-56 14-34Q44-44 30 6Z" fill="#fff"/><circle cx="-31" cy="-36" r="7" fill="{OR}"/><circle cy="-60" r="7" fill="{OR}"/><circle cx="31" cy="-36" r="7" fill="{OR}"/><circle cy="26" r="24" fill="#f6d9b8"/><path d="M-10 32q10 10 20 0M-8 20v3M8 20v3" stroke="{ENCRE}" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
    return t(112,170,-9,"1",(VERT,fleur))+t(368,170,9,"21",(BLEU,soleil))+t(240,160,0,"★",("var(--c)",fou))
def uno():
    inv='<path d="M-12 6V-6L6-24M6-24H-8M6-24v14M12-2v12L-6 28M-6 28H8M-6 28V14" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    s=""
    for x,y,r,f,v in((82,184,-18,ROUGE,"7"),(178,156,-6,BLEU,"+2"),(290,156,6,VERT,None),(392,184,18,ENCRE,"+4")):
        q="".join(f'<path d="M0 0V-26A26 26 0 0 1 26 0Z" transform="translate(0 0) rotate({i*90})" fill="{c}"/>' for i,c in enumerate((ROUGE,BLEU,OR,VERT))) if v=="+4" else ""
        s+=f'<g transform="translate({x} {y}) rotate({r})"><rect x="-54" y="-82" width="116" height="172" rx="14" fill="#1f2a4426"/><rect x="-58" y="-86" width="116" height="172" rx="14" fill="#fff" stroke="{ENCRE}" stroke-width="2.5"/><rect x="-47" y="-75" width="94" height="150" rx="9" fill="{f}"/>'+(f'<g transform="translate(0 -20)">{q}</g>'+txt(0,56,v,38,"#fff") if q else inv if v is None else txt(0,20,v,58,"#fff"))+"</g>"
    return s
def pas_de_tir():
    """La cible de profil et le joueur derrière la ligne, à l'échelle : 1 m = 122 unités."""
    sol,face,bull=284,62,73;ligne=face+289
    fl=lambda x1,y1,x2,y2:f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{ENCRE}" stroke-width="2.5" marker-start="url(#pt)" marker-end="url(#pt)"/>'
    s='<defs><marker id="pt" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 10 5 0 10z" fill="#1f2a44"/></marker></defs>'
    s+=f'<rect x="26" y="14" width="22" height="{sol-14}" fill="#d9cfba"/><path d="M26 {sol}H466" stroke="{ENCRE}" stroke-width="4" stroke-linecap="round"/>'
    s+=f'<rect x="48" y="{bull-27}" width="14" height="54" rx="3" fill="{ENCRE}"/><rect x="58" y="{bull-5}" width="6" height="10" rx="2" fill="{ROUGE}"/>'
    s+=f'<path d="M{face+3} {bull}L{ligne} {sol-2}" stroke="var(--c)" stroke-width="3" stroke-dasharray="7 7"/>'
    s+=fl(88,bull+3,88,sol-5)+txt(98,216,"1,73 m",24,a="start")+fl(face,304,ligne,304)
    s+=f'<rect x="162" y="290" width="92" height="28" rx="8" fill="#fffdf8"/>'+txt(208,312,"2,37 m",24)
    s+=txt(226,152,"2,93 m",22,"var(--c)","start")+f'<rect x="{ligne}" y="{sol-7}" width="9" height="7" fill="{OR}"/>'
    s+=f'<g fill="none" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"><path d="M410 188 432 236 440 277" stroke="#8c93a3"/><path d="M402 108 410 188 386 234 378 277H368" stroke="{ENCRE}"/><path d="M402 110 372 126 368 90" stroke="{ENCRE}"/></g><circle cx="398" cy="78" r="19" fill="var(--c)"/>'
    return s+f'<path d="M346 84H372" stroke="{OR}" stroke-width="5" stroke-linecap="round"/><path d="M336 84H347" stroke="{ENCRE}" stroke-width="2.5"/><path d="M370 84l12-7v14z" fill="{ROUGE}"/>'
A=ENCRE
HEROS={
"distance-hauteur-cible-flechettes":(pas_de_tir(),"La distance part de la face de la cible, jamais du mur.",[("1,73 m","du sol au centre de la cible"),("2,37 m","de la cible à la ligne"),("2,44 m","pour une cible électronique")]),
"respiration-pilates":('<g fill="none" stroke="var(--c)" stroke-width="3">'+"".join(f'<circle cx="240" cy="150" r="{r}" opacity="{o}"><animate attributeName="r" values="{r};{r+24};{r}" dur="10s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.45;1" keySplines=".4 0 .6 1;.4 0 .6 1"/></circle>' for r,o in((70,.5),(94,.3),(118,.16)))+"</g>"+figurine("respLaterale",70,50,340,230),
 "Le cercle s’ouvre : inspirez. Il se referme : expirez.",[("Nez","pour inspirer, côtes ouvertes"),("Bouche","pour expirer, ventre rentré"),("2 min","pour essayer avant la séance")]),
"regles-tarot":(tarot(),"Les trois bouts : le Petit, l’Excuse et le 21.",[("3 à 5","joueurs"),("78","cartes, dont 21 atouts"),("91","points dans le jeu")]),
"regles-501-flechettes":(cible(240,160,150)+"".join(flechette(x,y,r) for x,y,r in((236,85,-8),(243,84,8),(240,87,26))),"Trois triples 20 : 180, le meilleur tour possible.",[("501","points au départ"),("0 pile","pour gagner, sur un double"),("180","au maximum par tour")]),
"regles-jeux-flechettes":(cible(158,160,150)+repere(158,41,322,48,"Double","anneau extérieur")+repere(230,150,322,128,"Triple","anneau du milieu")+repere(168,163,322,208,"Centre","25, et 50 au cœur"),"Trois zones à connaître, et tous les jeux deviennent simples.",[("7","jeux expliqués"),("1,73 m","la hauteur du centre"),("2,37 m","la distance de lancer")]),
"regles-cricket-flechettes":(cible(240,160,150,{15,16,17,18,19,20}),"Au Cricket, seuls les secteurs en couleur et le centre comptent.",[("7","cibles à fermer"),("3","touches pour fermer"),("2 et plus","joueurs")]),
"s-entrainer-seul-flechettes":(cible(240,160,150,None,True)+flechette(240,40,6),"L’anneau des doubles : c’est lui qui fait gagner les parties.",[("5","exercices"),("15 à 30","minutes par séance"),("1","score à battre à chaque fois")]),
"bien-faire-une-pompe":(figurine("pompes",30,50,420,230),"Une seule ligne droite, de la tête aux talons.",[("45°","entre les coudes et le corps"),("8 à 12","pompes propres : le bon niveau"),("5","variantes pour progresser")]),
"echauffement-5-minutes":(figurine("talons",10,60,140,220)+figurine("bras",170,60,140,220)+figurine("jacks",330,60,140,220),"Le souffle monte, les articulations se réveillent.",[("5 min","avant chaque séance"),("8","mouvements"),("0","matériel")]),
"gainage-sans-mal-de-dos":(figurine("planche",30,50,420,230),"Bassin légèrement rentré : le bas du dos ne se creuse pas.",[("20 à 45 s","par série"),("5","étapes, de la plus douce"),("0","record à battre")]),
"combien-de-seances-par-semaine":(f'<g transform="translate(4 24)">{semaine({0,3})}</g>'+figurine("squat",28,110,190,186)+figurine("fentes",262,110,190,186),"Lundi et jeudi : deux séances suffisent pour commencer.",[("2 à 3","séances par semaine"),("1 jour","de repos entre deux"),("15 min","comptent déjà")]),
"regles-belote":(carte(150,166,140,"V",c=ROUGE,rot=-6,motif=COEUR)+carte(330,166,140,"9",c=ROUGE,rot=6,motif=COEUR)+"".join(f'<circle cx="{x}" cy="58" r="38" fill="{OR}" stroke="{A}" stroke-width="2.5"/>'+txt(x,69,v,32) for x,v in((226,20),(410,14))),"À l’atout, le valet vaut 20 points et le 9 en vaut 14.",[("162","points par donne"),("82","pour réussir le contrat"),("20","de belote-rebelote")]),
"regles-skyjo":(skyjo(),"Trois cartes identiques dans une colonne : elle s’en va.",[("2 à 8","joueurs"),("12","cartes devant soi"),("100","points : fin de la partie")]),
"regles-yams":(de(84,112,4,84,-8)+de(198,84,4,84,6)+de(312,112,4,84,-4)+de(142,222,4,84,10)+de(270,226,2,84,-10,False)+txt(400,190,"18",64,"var(--c)")+txt(400,216,"points",19),"Quatre 4 et un 2 : un carré à 18 points.",[("3","lancers par tour"),("63","points en haut pour le bonus"),("13","tours en tout")]),
"regles-coinche":("".join(dos(94+i*26,246,58,-18+i*12) for i in range(4))+"".join(dos(302+i*26,246,58,-18+i*12) for i in range(4))+bulle(30,60,150,"100 cœur",A,"#fff",70)+bulle(254,30,196,"Coinché !","#fff","var(--c)",110),"Une équipe annonce, l’autre n’y croit pas : l’enjeu double.",[("4","joueurs, en deux équipes"),("80","la première annonce"),("× 2","quand on coinche")]),
"regles-uno":(uno(),"Même couleur, même chiffre ou même symbole : on peut poser.",[("7","cartes au départ"),("50","points pour un joker"),("500","points pour gagner")]),
"regles-rami":("".join(carte(64+i*74,88,66,v,c=A,motif=PIQUE) for i,v in enumerate(("9","10","V")))+"".join(carte(64+i*74,226,66,"8",c=c,motif=m) for i,(c,m) in enumerate(((ROUGE,COEUR),(A,TREFLE),(ROUGE,CARREAU))))+txt(300,98,"29",36,a="start")+txt(300,236,"+ 24",36,a="start")+f'<path d="M388 60v190" stroke="#cfc6b2" stroke-width="3"/>'+txt(430,168,"53",44,"var(--c)")+txt(430,192,"on pose",17),"Une suite et un brelan : 53 points, la première pose passe.",[("2 à 5","joueurs"),("13","cartes chacun"),("51","points pour la première pose")]),
"regles-6-qui-prend":(bandes([(12,""),(37,41),(58,60),(90,95)]),"Chaque carte va après la plus proche, juste en dessous d’elle.",[("2 à 10","joueurs"),("10","cartes par manche"),("66","têtes de bœuf : c’est fini")]),
"regles-molkky":("".join(quille(240+(i-(len(l)-1)/2)*52,52+r*74,n) for r,l in enumerate(((7,9,8),(5,11,12,6),(3,10,4),(1,2))) for i,n in enumerate(l))+f'<path d="M356 296h84" stroke="{A}" stroke-width="16" stroke-linecap="round"/><path d="M356 296h84" stroke="#c99a55" stroke-width="11" stroke-linecap="round"/>'+txt(398,276,"le mölkky",16,"#5e6372",g=800),"La mise en place, vue par le lanceur : le 1 et le 2 devant.",[("50 pile","pour gagner"),("25","si on dépasse"),("3","lancers ratés : éliminé")]),
}
def rang(l): return f'<div class="fiches" style="--n:{len(l) if len(l)<6 else 4}">'+"".join(f'<figure>{figurine(k)}<figcaption><b>{n}</b>{t}</figcaption></figure>' for k,n,t in l)+"</div>"
def sem(l): return '<div class="semaines">'+"".join(f'<div><svg viewBox="0 0 474 66" aria-hidden="true">{semaine(j,d)}</svg><p><b>{n}</b> {t}</p></div>' for j,d,n,t in l)+"</div>"
def marques():
    T=('<path d="M22 58 58 22"/>','<path d="M22 58 58 22M22 22l36 36"/>','<path d="M25 55 55 25M25 25l30 30"/><circle cx="40" cy="40" r="28"/>')
    return '<div class="fiches trois" style="--n:3">'+"".join(f'<figure><svg class="figurine" viewBox="0 0 80 80" aria-hidden="true"><g fill="none" stroke="var(--c)" stroke-width="7" stroke-linecap="round">{d}</g></svg><figcaption><b>{n}</b>{t}</figcaption></figure>' for d,n,t in zip(T,("1 touche","2 touches","3 touches"),("un trait","une croix","un cercle : fermé")))+"</div>"
BLOCS={
"respiration":rang([("cent","Le Cent","cinq battements par souffle"),("enroulementBassin","L’enroulement","on expire en montant"),("cygnePrep","Le cygne","on inspire en montant")]),
"pompes":rang([("pompesMur","1. Au mur","pour reprendre"),("pompesChaise","2. Sur une chaise","mains en hauteur"),("pompesGenoux","3. Sur les genoux","dos toujours droit"),("pompes","4. Classique","puis mains serrées"),("pompesPieds","5. Pieds surélevés","la plus dure")]),
"gainage":rang([("deadBug","1. Dead bug","dos collé au sol"),("plancheGenoux","2. Sur les genoux","20 à 30 s"),("planteLat","3. Latéral","de profil"),("planche","4. Planche","30 puis 45 s"),("taps","5. En mouvement","toucher d’épaules")]),
"echauffement":rang([("talons","45 s","Marche sur place, genoux hauts, puis petites foulées"),("bras","30 s","Cercles de bras, en avant puis en arrière"),("rotationBuste","30 s","Rotations du buste, bras relâchés"),("hanches","30 s","Cercles de hanches, puis de genoux et de chevilles"),("squatLent","45 s","Squats lents, à mi-hauteur au début"),("fentesArriere","30 s","Fentes arrière alternées"),("chatVache","30 s","Chat-vache à quatre pattes, ou pompes contre un mur"),("jacks","60 s","Jumping jacks ou pas chassés, à un rythme qui fait légèrement souffler")]),
"semaines":sem([({0,3},(),"2 par semaine :","deux séances complètes (full body)."),({0,2,4},(),"3 par semaine :","full body, ou haut, bas et abdos."),({0,2,4},(1,5),"4 et plus :","des séances intenses, et des douces en pointillés (étirements, Pilates).")]),
"marques":marques(),
}

# ---------- Dessins des articles des applis à venir ----------
CREME,PALE="#efe7d6","#cfc6b2"
def boite(x,y,l,h,r=12,f="#fff",e=2.5): return f'<rect x="{x}" y="{y}" width="{l}" height="{h}" rx="{r}" fill="{f}" stroke="{ENCRE}" stroke-width="{e}"/>'
def souffle():
    # Une vague de 10 s : 5 s de montée, 5 s de descente ; le point avance au même rythme
    v="M20 210C70 210 80 80 130 80S190 210 240 210 300 80 350 80 410 210 460 210"
    return f'<path d="{v}V290H20Z" fill="var(--c)" opacity=".14"/><path d="{v}" fill="none" stroke="var(--c)" stroke-width="7" stroke-linecap="round"/><path d="M20 290H460" stroke="{PALE}" stroke-width="3"/>'+"".join(f'<path d="M{x} 282v16" stroke="{ENCRE}" stroke-width="3" stroke-linecap="round"/>' for x in(20,130,240,350,460))+"".join(txt(x,272,"5 s",20) for x in(75,185,295,405))+txt(130,56,"J’inspire",22)+txt(350,56,"J’expire",22)+f'<circle r="14" fill="{OR}" stroke="{ENCRE}" stroke-width="3"><animateMotion dur="20s" repeatCount="indefinite" path="{v}" calcMode="linear"/></circle>'
def lit():
    return f'<path d="M40 292V120a14 14 0 0 1 28 0v172M412 292V190a14 14 0 0 1 28 0v102" fill="#c99a55" stroke="{ENCRE}" stroke-width="2.5"/>'+boite(66,226,350,42,8,CREME)+f'<rect x="84" y="176" width="104" height="52" rx="24" fill="#fff" stroke="{ENCRE}" stroke-width="2.5" transform="rotate(-6 136 202)"/><path d="M176 228c4-34 24-46 56-46h150c24 0 34 16 34 40v34c-20 14-38-4-60 6s-44 4-66-4-50 10-74 2-42 0-42-14z" fill="var(--c)" stroke="{ENCRE}" stroke-width="2.5" stroke-linejoin="round"/><path d="M178 226c6-30 24-44 56-44h28c-26 8-36 24-38 46z" fill="#fff" stroke="{ENCRE}" stroke-width="2.5" stroke-linejoin="round"/>'+boite(278,34,132,112,14)+f'<path d="M278 66V48a14 14 0 0 1 14-14h104a14 14 0 0 1 14 14v18z" fill="{ROUGE}" stroke="{ENCRE}" stroke-width="2.5"/><path d="M310 24v20M378 24v20" stroke="{ENCRE}" stroke-width="6" stroke-linecap="round"/>'+txt(344,108,"7 à 14",31)+txt(344,132,"jours",18,"#5e6372")
def brosse(x,y,k=1,use=False,rot=0):
    import random
    a=random.Random(4);p=""
    for i in range(10):
        d=(i-4.5)*3.4+a.uniform(-7,7) if use else 0;h=30-abs(d)*.45 if use else 34
        p+=f'<path d="M{12+i*7.4:.1f} 0Q{12+i*7.4:.1f} {-h*.6:.1f} {12+i*7.4+d:.1f} {-h:.1f}" stroke="{["var(--c)","#8cc3e0"][i%2] if not use else ["#8c93a3","#b9bec9"][i%2]}" stroke-width="6" stroke-linecap="round" fill="none"/>'
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})">{p}<path d="M10 0H84c14 0 20 5 40 5H290a11 11 0 0 1 0 22H120C100 27 98 18 84 18H10A9 9 0 0 1 10 0Z" fill="{"#e6dfcf" if use else OR}" stroke="{ENCRE}" stroke-width="2.5"/></g>'
def hotte():
    m="".join(f'<path d="M{x} 176l24 44M{x+24} 176l-24 44" stroke="#8c93a3" stroke-width="2.5"/>' for x in range(120,360,24))
    return boite(196,8,88,74,4,"#d5d9e2")+f'<path d="M196 82h88l96 90H100z" fill="#e7eaf0" stroke="{ENCRE}" stroke-width="2.5" stroke-linejoin="round"/>'+boite(92,172,296,52,8,"#fffdf8")+m+f'<rect x="92" y="172" width="296" height="52" rx="8" fill="none" stroke="var(--c)" stroke-width="5"/>'+"".join(f'<path d="M{x} 306c-14-14 14-24 0-40" fill="none" stroke="{PALE}" stroke-width="6" stroke-linecap="round"/>' for x in(170,240,310))+"".join(f'<path d="M{x} {y}c8 11 10 15 10 20a10 10 0 0 1-20 0c0-5 2-9 10-20z" fill="{OR}" stroke="{ENCRE}" stroke-width="2.5"/>' for x,y in((134,226),(348,232)))
def pochettes():
    s=""
    for i,(t,f,c) in enumerate((("Toujours","var(--c)","#fff"),("5 ans",OR,ENCRE),("2 ans","#fff",ENCRE))):
        x,y=50+i*60,34+i*88
        s+=f'<path d="M{x+14} {y+22}l4-20h190l6 20z" fill="#fff" stroke="{ENCRE}" stroke-width="2.5" stroke-linejoin="round"/><path d="M{x+100} {y+4}h90" stroke="{PALE}" stroke-width="3"/><path d="M{x} {y+20}q0-10 10-10h70l14 14h146q12 0 12 12v62q0 10-10 10H{x+10}q-10 0-10-10z" fill="{f}" stroke="{ENCRE}" stroke-width="2.5" stroke-linejoin="round"/>'+txt(x+18,y+62,t,26,c,"start")
    return s
def cherche():
    s=""
    for r in range(3):
        for c in range(4):
            vu=r*4+c<6;x,y=40+c*100,16+r*98
            s+=f'<rect x="{x}" y="{y}" width="92" height="90" rx="12" fill="{CREME if vu else "#fff"}" stroke="{PALE}" stroke-width="2.5"/>'+(f'<path d="M{x+30} {y+46}l12 12 22-26" fill="none" stroke="{PALE}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>' if vu else "")
    cle=f'<g transform="translate(272 150) rotate(28)" fill="none" stroke="{OR}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"><circle r="12"/><path d="M12 0h42M40 0v12M53 0v12"/></g>'
    return s+f'<circle cx="290" cy="160" r="66" fill="#fffdf8" stroke="var(--c)" stroke-width="12"/>{cle}<path d="M338 208l58 58" stroke="{ENCRE}" stroke-width="20" stroke-linecap="round"/>'
def cartons():
    def c(x,y,n,p,l=132,h=92,f="#e8c88f"): return boite(x,y,l,h,5,f)+f'<path d="M{x+l/2-11} {y}h22v26h-22z" fill="#c99a55"/>'+txt(x+16,y+h-18,n,42,a="start")+txt(x+l-12,y+h-20,p,16,"#5b4320","end",800)
    return c(36,200,"1","Cuisine")+c(174,200,"2","Chambre")+c(312,200,"3","Bureau")+c(104,102,"4","Salon")+c(242,102,"5","Cuisine",f=OR)+f'<g transform="translate(300 8) rotate(5)">{boite(0,0,146,84,8)}<path d="M0 26h146" stroke="var(--c)" stroke-width="3"/>{txt(12,20,"Carton 5",16,"var(--c)","start")}{txt(12,48,"Cafetière",16,ENCRE,"start",700)}{txt(12,70,"Tasses",16,ENCRE,"start",700)}</g>'
def soixante_six():
    s=""
    for i in range(66):
        x,y=38+i%11*37,48+i//11*37;d=i<21
        s+=f'<rect x="{x}" y="{y}" width="30" height="30" rx="8" fill="{"var(--c)" if d else "#fff"}" stroke="{"var(--c)" if d else PALE}" stroke-width="2.5"/>'
    return s+f'<circle cx="423" cy="248" r="24" fill="{OR}" stroke="{ENCRE}" stroke-width="2.5"/>'+txt(423,256,"66",22)+txt(38,34,"21 jours, et ce n’est pas fini",20,"var(--c)","start")+txt(38,300,"La moyenne mesurée : 66 jours",20,a="start")
def carte_postale():
    timbre=lambda x,f,d:f'<g transform="translate({x} 62)"><rect width="50" height="60" rx="3" fill="#fff" stroke="{ENCRE}" stroke-width="2.5" stroke-dasharray="5 3"/><rect x="7" y="7" width="36" height="46" fill="{f}"/>{d}</g>'
    return '<g transform="rotate(-4 240 160)">'+f'<rect x="38" y="40" width="410" height="250" rx="10" fill="#1f2a4426"/>'+boite(34,34,410,250,10)+f'<path d="M238 58v202" stroke="{PALE}" stroke-width="2.5"/>'+"".join(f'<circle cx="62" cy="{y-7}" r="6" fill="var(--c)"/>'+txt(78,y,t,17,ENCRE,"start",700) for y,t in((104,"Le café au soleil"),(152,"Le fou rire"),(200,"Le bus à l’heure")))+"".join(f'<path d="M{58} {y}h162" stroke="{PALE}" stroke-width="2"/>' for y in(116,164,212))+timbre(258,"#f0b64a",'<circle cx="25" cy="30" r="11" fill="#fff"/>')+timbre(318,"#8cc3e0",'<path d="M14 26h18v14a6 6 0 0 1-6 6h-6a6 6 0 0 1-6-6zM32 29q8 0 8 6t-8 6" fill="none" stroke="#fff" stroke-width="4"/>')+timbre(378,"var(--c)",f'<path transform="translate(15 20)" d="{COEUR}" fill="#fff"/>')+f'<g fill="none" stroke="{ENCRE}" stroke-width="2.5" opacity=".55"><circle cx="318" cy="176" r="30"/><circle cx="318" cy="176" r="22"/><path d="M352 166q10-8 20 0t20 0 20 0M352 178q10-8 20 0t20 0 20 0M352 190q10-8 20 0t20 0 20 0"/></g>'+txt(258,248,"À moi, dans un mois",16,"var(--c)","start")+"</g>"
HEROS.update({
"coherence-cardiaque-5-minutes":(souffle(),"Le point monte : inspirez. Il redescend : expirez.",[("5 s","pour inspirer, 5 s pour expirer"),("6","souffles par minute"),("5 min","par séance")]),
"frequence-laver-draps":(lit(),"Une semaine, c’est l’idéal ; deux, le maximum.",[("1 à 2","semaines pour les draps"),("3 à 4","usages pour une serviette"),("60 °C","si l’étiquette le permet")]),
"quand-changer-brosse-a-dents":(brosse(70,110,1.15,False,-4)+txt(74,56,"Neuve",22,"var(--c)","start")+brosse(70,250,1.15,True,3)+txt(74,196,"À changer",22,"#5e6372","start"),"Des poils pliés ou écartés : trois mois ou pas, on change.",[("3 mois","au maximum"),("4","brosses par an"),("Debout","pour bien sécher")]),
"nettoyer-filtre-hotte":(hotte(),"Le filtre en métal retient la graisse, tant qu’il n’est pas plein.",[("1 mois","entre deux nettoyages"),("20 min","de dégraissant"),("6 mois","pour changer le charbon")]),
"papiers-importants-combien-de-temps":(pochettes(),"Trois durées couvrent presque tous les papiers.",[("2 ans","l’assurance, après le contrat"),("5 ans","factures et relevés"),("Toujours","l’état civil")]),
"retrouver-objet-perdu-maison":(cherche(),"Une case après l’autre : ce qui est vu n’est plus à revoir.",[("5","étapes"),("1 case","à la fois"),("1 place","par objet, pour la suite")]),
"numeroter-cartons-demenagement":(cartons(),"Le numéro sur le carton, le détail dans la liste.",[("3","numéros par carton"),("3 à 5","objets notés"),("1","carton pour le premier soir")]),
"habitude-21-jours":(soixante_six(),"En couleur, les 21 jours du mythe ; au bout, la moyenne mesurée.",[("66","jours en moyenne"),("18 à 254","selon les personnes"),("1 oubli","ne casse rien")]),
"noter-trois-choses-positives":(carte_postale(),"Trois petites choses, à relire plus tard.",[("1 à 2","fois par semaine"),("3","choses, ou une seule"),("27","études comparées")]),
})
def jours():
    # Échelle de 0 à 260 jours
    X=lambda j:20+j*1.65
    return f'<svg viewBox="0 0 480 130" aria-hidden="true" style="display:block;width:100%;margin:18px 0"><path d="M{X(0)} 70H{X(260)}" stroke="{PALE}" stroke-width="10" stroke-linecap="round"/><path d="M{X(18)} 70H{X(254)}" stroke="var(--c)" stroke-width="10" stroke-linecap="round" opacity=".45"/><path d="M{X(21)} 52v36" stroke="{ENCRE}" stroke-width="3"/><circle cx="{X(66)}" cy="70" r="13" fill="{OR}" stroke="{ENCRE}" stroke-width="3"/>'+txt(X(21),40,"21 : le mythe",16)+txt(X(66)+8,112,"66 : la moyenne",18,"var(--c)")+txt(X(254),112,"254",18)+"</svg>"
BLOCS.update({
"brosses":'<div class="fiches" style="--n:2">'+"".join(f'<figure><svg class="figurine" viewBox="0 0 110 70" aria-hidden="true">{brosse(6,46,1,u)}</svg><figcaption><b>{n}</b>{t}</figcaption></figure>' for u,n,t in((False,"On garde","poils droits, moins de 3 mois"),(True,"On change","poils pliés ou écartés")))+"</div>",
"jours":jours(),
})

# ---------- Articles mis en scène (Noël) : dessin de leur carte dans la liste du Carnet ----------
# VUES[slug] : couleur du fond de la carte et, au besoin, un motif de carnet/liste.css
VUES={"sport-pendant-les-fetes":("#f7e3dc","vichy"),"tournoi-flechettes-noel":("#2f5b45","sombre"),"jeux-noel-en-famille":("#a52a3f","sombre")}
def houx(x,y,k=1): return f'<g transform="translate({x} {y}) scale({k})"><path d="M0 0C-10-16-22-8-28-18-36-8-48-14-54-2-46 2-46 10-34 8-26 18-12 8 0 0ZM0 0C10-16 22-8 28-18 36-8 48-14 54-2 46 2 46 10 34 8 26 18 12 8 0 0Z" fill="{VERT}" stroke="{ENCRE}" stroke-width="2.5" stroke-linejoin="round"/>'+"".join(f'<circle cx="{a}" cy="{b}" r="7.5" fill="{ROUGE}" stroke="{ENCRE}" stroke-width="2.5"/>' for a,b in((-7,3),(8,3),(0,-8)))+"</g>"
def bonnet(x,y,k=1,rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><path d="M-56 0C-50-50-16-84 30-78 58-74 74-50 80-24 62-44 52-44 46-38 54-24 56-12 56 0Z" fill="{ROUGE}" stroke="{ENCRE}" stroke-width="3" stroke-linejoin="round"/><rect x="-66" y="-12" width="132" height="28" rx="14" fill="#fff" stroke="{ENCRE}" stroke-width="3"/><circle cx="80" cy="-18" r="14" fill="#fff" stroke="{ENCRE}" stroke-width="3"/></g>'
def jeton(x,y,c,t): return f'<g transform="translate({x} {y})"><circle cx="3" cy="5" r="34" fill="#1f2a4440"/><circle r="34" fill="{c}" stroke="{ENCRE}" stroke-width="2.5"/><circle r="28" fill="none" stroke="#fff" stroke-width="9" stroke-dasharray="11 11"/><circle r="21" fill="#fff"/>'+txt(0,9,t,25)+"</g>"
HEROS.update({
"sport-pendant-les-fetes":('<rect x="72" y="14" width="342" height="300" rx="8" fill="#1f2a4426"/>'+boite(66,8,342,300,8,"#fffdf8")+f'<rect x="78" y="20" width="318" height="276" rx="4" fill="none" stroke="{VERT}" stroke-width="2.5"/>'+houx(237,58,1.1)+figurine("jacks",122,84,230,200),"Trois séances courtes, servies comme un menu.",[("10 min","entre deux repas"),("3","séances à la carte"),("0","matériel")]),
"tournoi-flechettes-noel":(cible(240,190,122)+bonnet(228,88,.95,-9)+flechette(246,194,4),"La cible a mis son bonnet.",[("2","petits jeux de Noël"),("4 min","de lecture"),("1","cible suffit")]),
"jeux-noel-en-famille":(carte(136,150,112,"V",c=ROUGE,rot=-14,motif=COEUR)+carte(236,132,112,"9",c=ENCRE,rot=-2,motif=PIQUE)+carte(336,150,112,"R",c=ROUGE,rot=11,motif=CARREAU)+jeton(118,268,BLEU,"3")+jeton(196,280,OR,"5")+de(290,262,5,60,-10,False)+de(372,270,3,60,12,False),"À trois, à cinq ou à dix, il y a un jeu pour chaque tablée.",[("13","jeux au choix"),("2 à 9 et +","joueurs"),("4 min","de lecture")]),
})
