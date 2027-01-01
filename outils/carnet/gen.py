# Générateur du Carnet : ajoutez un article dans articles.py, puis lancez « python3 outils/carnet/gen.py ».
# Il crée les pages carnet/<slug>/, la liste carnet/, le plan du site (sitemap.xml) et met à jour la page d'accueil.
import os,html,json,sys
sys.path.insert(0,os.path.dirname(__file__))
from articles import ARTICLES as TOUS_LES_ARTICLES,NOUVELLES
from applis import APPS as APPLIS
# Publication planifiée : un article n'apparaît sur le site qu'à partir de sa date (heure de Paris).
# Une GitHub Action relance ce script chaque matin (.github/workflows/publication-carnet.yml).
import datetime,hashlib,shutil
from zoneinfo import ZoneInfo
AUJOURDHUI=os.environ.get("CARNET_DATE") or datetime.datetime.now(ZoneInfo("Europe/Paris")).date().isoformat()
# Un article sans date, ou dont l'appli n'a pas encore d'adresse dans applis.py, reste caché : il attend la sortie de l'appli.
ADRESSES={x["id"]:x["url"] for x in APPLIS if x.get("url")}
for a in TOUS_LES_ARTICLES:
    if a["appli"] in ADRESSES: a.setdefault("app_url",ADRESSES[a["appli"]])
en_ligne=lambda a:bool(a.get("date")) and a["date"]<=AUJOURDHUI and a["appli"] in ADRESSES
ARTICLES=sorted([a for a in TOUS_LES_ARTICLES if en_ligne(a)],key=lambda a:a["date"],reverse=True)
A_VENIR=[a for a in TOUS_LES_ARTICLES if not en_ligne(a)]
BASE=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
SITE="https://tiroirdeshabitudes.com/"
LOGO='<span class="logo" aria-hidden="true"><i style="background:#1f2a44"></i><i style="background:#3d5a45"></i><i style="background:#c9962f"></i><i style="background:#b8863a"></i></span>'
APPS={"seances":("Pompes et compagnie","#5a3a70"),"scores":("Score de jeux","#e63946"),"flechettes":("Fléchettes et compagnie","#5b7083"),**NOUVELLES}
def mois(d):
    y,m,j=d.split('-');M=['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre']
    return f"{'1er' if j=='01' else int(j)} {M[int(m)-1]} {y}"
# Passage animé d'une page à l'autre : passage/ (écrit à la main), chargé par toutes les pages
def passage(racine,attendre=""):
    v=lambda f:f"{racine}passage/{f}?v="+hashlib.md5(open(os.path.join(BASE,"passage",f),"rb").read()).hexdigest()[:8]
    return f'<link rel="stylesheet" href="{v("passage.css")}"><script src="{v("passage.js")}"></script>'+(f'<link rel="expect" href="#{attendre}" blocking="render">' if attendre else '')
HEAD=lambda titre,desc,url,css=None,og="article",suffixe=" · Le Carnet",image=SITE+"og.png":f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titre)}{suffixe}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{og}"><meta property="og:title" content="{html.escape(titre)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:locale" content="fr_FR">
<meta property="og:image" content="{image}"><meta property="og:site_name" content="Tiroir des Habitudes">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{SITE}favicon.svg" type="image/svg+xml"><link rel="icon" href="{SITE}favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="{SITE}apple-touch-icon.png">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Nunito:wght@700;800;900&family=Inter:wght@400;600&display=swap">
<link rel="stylesheet" href="{css or (('../' if 'carnet/' in url and url.rstrip('/').split('/')[-1]!='carnet' else '')+'carnet.css')}">
{passage('../'*(url[len(SITE):].count('/')))}
</head><body>"""
def entete(prefix):
    return f"""<header class="ent"><a href="{prefix}../" class="marque">{LOGO}<span>Tiroir des Habitudes</span></a><a href="{prefix}" class="lien-carnet">Le Carnet</a></header>"""
def page_lien(appli,prefix):
    x=next((p for p in APPLIS if p['id']==appli and p.get('page')),None)
    return f'<p class="petit"><a href="{prefix}applis/{x["page"]}/">Tout savoir sur l’appli {html.escape(x["name"])} ›</a></p>' if x else ''
# Espaces insécables : jamais de « : » ou de guillemet seul en début ou fin de ligne
def insecables(t):
    for x in (" :"," ;"," ?"," !"," »"): t=t.replace(x,"\u00a0"+x[1])
    return t.replace("« ","«\u00a0")
# Article mis en scène (champ « format ») : la page vient de formats/<fichier>, sans toucher aux styles ni aux scripts
import re
from formats.cartes_noel import CARTES
def mise_en_scene(a):
    t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"formats",a["format"]),encoding="utf-8").read().replace("<!--CARTES-->",CARTES)
    return "".join(m if m.startswith(("<style","<script")) else insecables(m) for m in re.split(r"(<style>.*?</style>|<script>.*?</script>)",t,flags=re.S))
# Article illustré : bandeau à la couleur de l'appli, dessin, trois repères, sommaire, encadrés (dessins.py)
from dessins import HEROS,BLOCS,FIG,VUES
def fonce(c,part=.74):
    return "#"+"".join(f"{round(int(c[i:i+2],16)*part+int('#1f2a44'[i:i+2],16)*(1-part)):02x}" for i in (1,3,5))
# Les figurines des mises en scène viennent de dessins.py
PARTIE=os.path.join(BASE,"carnet","partie")
open(os.path.join(PARTIE,"figurines.js"),"w",encoding="utf-8").write("// Engendré par outils/carnet/gen.py depuis dessins.py : ne pas modifier ici\nwindow.FIGURINES="+json.dumps(FIG,separators=(",",":"))+";\n")
def partie(nom):
    # « ?v= » suit le contenu : un téléphone ne garde jamais un ancien moteur avec un nouveau scénario
    lien=lambda f:f"../partie/{f}?v="+hashlib.md5(open(os.path.join(PARTIE,f),"rb").read()).hexdigest()[:8]
    source=open(os.path.join(PARTIE,nom+".js"),encoding="utf-8").read()
    scripts=(["figurines.js"] if '"fig"' in source else [])+["etapes.js"]+(["partie.js"] if nom=="belote" else [])+[nom+".js"]
    return f'<link rel="stylesheet" href="{lien("partie.css")}"><div class="partie" data-partie="{nom}"></div>'+"".join(f'<script src="{lien(f)}" defer></script>' for f in scripts)
def article_illustre(a):
    corps=insecables(a["corps"]);titres=[]
    def h2(m):
        titres.append(m[1]);return f'<h2 id="s{len(titres)}">{m[1]}</h2>'
    corps=re.sub(r"<h2>(.*?)</h2>",h2,corps)
    # « Un exemple », conseils et erreurs : dans un encadré, jusqu'au titre suivant
    corps=re.sub(r'(<h2 id="s\d+">(?:Un exemple|Petits conseils|Un peu de stratégie|Les erreurs courantes|Les signes que)[^<]*</h2>.*?)(?=<h2|<p class="petit"|<!--dessin|\Z)',r'<section class="encadre">\1</section>\n',corps,flags=re.S)
    corps=re.sub(r"<!--dessin:(\w+)-->",lambda m:insecables(BLOCS[m[1]]),corps)
    # Mise en scène étape par étape « <!--partie:belote--> » : moteur et scénarios dans carnet/partie/ (écrits à la main)
    corps=re.sub(r"<!--partie:([\w-]+)-->",lambda m:partie(m[1]),corps)
    corps=corps.replace("<table>",'<div class="tableau"><table>').replace("</table>","</table></div>")
    svg,legende,bref=HEROS[a["slug"]]
    sommaire='<nav class="sommaire" aria-label="Dans cet article">'+"".join(f'<a href="#s{i}">{x}</a>' for i,x in enumerate(titres,1))+"</nav>" if len(titres)>4 else ""
    return f"""
<main class="art article" style="--c:{a['couleur']};--b:{fonce(a['couleur'])}">
<header class="bandeau"><div>
<p class="etiquette">{html.escape(a['app_nom'])}</p>
<h1>{html.escape(insecables(a['titre']))}</h1>
<p class="chapo">{html.escape(insecables(a['resume']))}</p>
<p class="meta">{mois(a['date'])} · {a['lecture']} de lecture</p></div>
<figure><svg viewBox="0 0 480 320" aria-hidden="true">{svg}</svg><figcaption>{insecables(legende)}</figcaption></figure></header>
<dl class="bref">{''.join(f'<div><dt>{insecables(v)}</dt><dd>{insecables(l)}</dd></div>' for v,l in bref)}</dl>
<div class="texte">
{sommaire}
{corps}"""
def article(a):
    url=SITE+"carnet/"+a["slug"]+"/"
    # Six au plus : d'abord ceux de la même appli, puis les plus récents
    autres=sorted([b for b in ARTICLES if b["slug"]!=a["slug"]],key=lambda b:b["appli"]!=a["appli"])[:6]
    j={"@context":"https://schema.org","@type":"Article","headline":a["titre"],"description":a["resume"],"datePublished":a["date"],"inLanguage":"fr","mainEntityOfPage":url,"publisher":{"@type":"Organization","name":"Tiroir des Habitudes"}}
    h=HEAD(a["titre"],a["resume"],url,image=SITE+"carnet/og/"+a["slug"]+".jpg" if a.get("format") else SITE+"og.png")+entete("../")
    if a.get("format"):
        h=h.replace("</head>",f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={a["polices"]}&display=swap">\n</head>',1)+mise_en_scene(a)+'\n<div class="art suite">'
    else: h+=article_illustre(a)
    h+=f"""
<aside class="cta" style="--c:{a['couleur']}"><b class="nom-appli petit-logo">{logo_appli(next(x for x in APPLIS if x["id"]==a["appli"]),"../../")}Essayez avec l’appli {html.escape(insecables(a['app_nom']))}</b><p>{html.escape(a['cta'])}</p>
<div class="cta-btns"><a class="b plein" href="{a['app_url']}">Ouvrir l’appli</a><a class="b" href="{a['app_url']}?installer">Installer</a></div>{page_lien(a['appli'],'../../')}</aside>
{('<nav class="autres"><h2>À lire aussi</h2>'+''.join(f'<a href="../{b["slug"]}/"><span class="etiquette" style="--c:{b["couleur"]}">{html.escape(b["app_nom"])}</span><b>{html.escape(insecables(b["titre"]))}</b></a>' for b in autres)+'</nav>') if autres else ''}
{'</div>' if a.get('format') else '</div></main>'}
<footer class="pied"><a href="../../">Tiroir des Habitudes</a> · Des petites applis simples, sans publicité</footer>
<script type="application/ld+json">{json.dumps(j,ensure_ascii=False)}</script>
<script>if(matchMedia("(prefers-reduced-motion:reduce)").matches)document.querySelectorAll("svg").forEach(s=>s.pauseAnimations&&s.pauseAnimations())</script>
</body></html>"""
    os.makedirs(f"{BASE}/carnet/{a['slug']}",exist_ok=True)
    open(f"{BASE}/carnet/{a['slug']}/index.html","w",encoding="utf-8").write(h)
# Page « Le Carnet » : styles dans carnet/liste.css (écrits à la main)
FONDS={"seances":"#dccdea","flechettes":"#b4d0e3","scores":"#f6bfae","rangement":"#a6d2d4","cetait-quand":"#c0cbf4","respiration":"#b5d9e0","habitudes":"#f0bfd3","gratitude":"#f7c4b4"}
def index():
    url=SITE+"carnet/"
    nb=lambda k:sum(a["appli"]==k for a in ARTICLES)
    icone=lambda k:logo_appli(next(x for x in APPLIS if x["id"]==k),"../","")
    style=lambda a:f"--c:{a['couleur']};--b:{fonce(a['couleur'])};--fond:{VUES.get(a['slug'],(FONDS[a['appli']],))[0]}"
    vues=[]
    def vue(a):
        # Identifiants propres à chaque copie du dessin ; le quart de rond du fond change de coin d'une carte à l'autre
        n=len(vues);vues.append(a);svg=HEROS[a["slug"]][0].replace('id="pt"',f'id="pt{n}"').replace("url(#pt)",f"url(#pt{n})")
        return f'<span class="vue coin{n%3} {VUES.get(a["slug"],("",""))[1]}"><svg viewBox="0 0 480 320" aria-hidden="true">{svg}</svg></span>'
    # Dans le tiroir : le dernier article de chaque appli, puis les plus récents, quatre en tout. Les autres fiches attendent qu'on choisisse leur appli.
    vus=set();premiers=[a for a in ARTICLES if not(a["appli"] in vus or vus.add(a["appli"]))]
    ordre=premiers+[a for a in ARTICLES if a not in premiers]
    tiroir=ordre[:4]+[a for a in ordre[4:] if a in [b for b in ARTICLES if b["appli"]==a["appli"]][:4]]
    fiches="".join(f'<a class="fiche f{i+1}" data-appli="{a["appli"]}" href="{a["slug"]}/" tabindex="-1" style="{style(a)}"{" hidden" if i>3 else ""}><b>{html.escape(insecables(a["titre"]))}</b>{vue(a)}<span class="cle"><strong>{insecables(HEROS[a["slug"]][2][0][0])}</strong> {insecables(HEROS[a["slug"]][2][0][1])}</span></a>' for i,a in enumerate(tiroir))
    boutons=f'<button data-f="" aria-pressed="true">{LOGO}Tous <small>{len(ARTICLES)}</small></button>'+"".join(f'<button data-f="{k}" aria-pressed="false">{icone(k)}{html.escape(insecables(n))} <small>{nb(k)}</small></button>' for k,(n,c) in APPS.items() if nb(k))
    def carte(a,une):
        bref=f'<dl class="chiffres">{"".join(f"<div><dt>{insecables(v)}</dt><dd>{insecables(l)}</dd></div>" for v,l in HEROS[a["slug"]][2])}</dl>'
        return f'<a class="page{" une" if une else ""}" data-appli="{a["appli"]}" href="{a["slug"]}/" style="{style(a)}">{vue(a)}<div class="dit"><span class="de">{icone(a["appli"])}{html.escape(a["app_nom"])}</span><h2>{html.escape(insecables(a["titre"]))}</h2><p>{html.escape(insecables(a["resume"]))}</p>{bref}<p class="quand">{mois(a["date"])} · {a["lecture"]} de lecture</p></div></a>'
    v=hashlib.md5(open(f"{BASE}/carnet/liste.css","rb").read()).hexdigest()[:8]
    h=HEAD("Le Carnet : règles de jeux, sport et conseils du quotidien","Conseils, règles de jeux et astuces autour des applis du Tiroir des Habitudes : Pilates, Tarot, fléchettes et plus.",url,og="website",suffixe="").replace('href="../carnet.css"','href="carnet.css"').replace("</head>",f'<link rel="stylesheet" href="liste.css?v={v}">\n</head>',1)+entete("")+f"""
<main class="carnet">
<div class="tiroir">
<div class="haut"><div class="mots"><h1>Le Carnet</h1>
<p class="chapo">Des articles courts pour aller plus loin avec les applis : bien respirer, connaître les règles, progresser.</p></div>
<div class="rangee" aria-hidden="true">{fiches}</div></div>
<div class="facade"><div class="etiquettes" role="group" aria-label="Filtrer par appli">{boutons}</div><div class="poignee" aria-hidden="true"><i></i><i></i></div></div>
</div>
<div class="pages">{"".join(carte(a,i==0) for i,a in enumerate(ARTICLES))}</div>
</main>
<footer class="pied"><a href="../">Tiroir des Habitudes</a> · Des petites applis simples, sans publicité</footer>
<script>
const p=new URLSearchParams(location.search).get('appli')||'',tout=s=>document.querySelectorAll(s);
function filtrer(f,anime=true){{
  tout('.etiquettes button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.f===f)));
  // Quatre fiches au plus dépassent du tiroir ; celles de l'appli choisie remontent
  let k=0;
  tout('.fiche').forEach(a=>{{
    a.hidden=true;void a.offsetWidth;
    if(k<4&&(!f||a.dataset.appli===f)){{a.hidden=false;a.className='fiche f'+(++k);}}
  }});
  let n=0;const vues=[...tout('.page')].filter(a=>!f||a.dataset.appli===f);
  // Le premier article s'affiche en grand, et la dernière rangée est toujours pleine (trois colonnes, ou deux sur tablette)
  tout('.page').forEach(a=>a.classList.remove('une','seule3','seule2','double'));
  vues[0].classList.add('une');const reste=vues.slice(1),r=reste.length;
  if(r%3===1)reste[r-1].classList.add('seule3');
  if(r%3===2)reste[r-2].classList.add('double');
  if(r%2)reste[r-1].classList.add('seule2');
  tout('.page').forEach(a=>{{
    a.hidden=!vues.includes(a);a.classList.remove('arrive');
    if(!a.hidden&&anime){{void a.offsetWidth;a.style.animationDelay=Math.min(n++,8)*50+'ms';a.classList.add('arrive');}}
  }});
}}
tout('.etiquettes button').forEach(b=>b.onclick=()=>filtrer(b.dataset.f));
if([...tout('.etiquettes button')].some(b=>p&&b.dataset.f===p))filtrer(p,false);else filtrer('',false);
if(matchMedia("(prefers-reduced-motion:reduce)").matches)tout("svg").forEach(s=>s.pauseAnimations&&s.pauseAnimations());
</script>
</body></html>"""
    open(f"{BASE}/carnet/index.html","w",encoding="utf-8").write(h)
CSS="""*{box-sizing:border-box}body{margin:0;background:#f6f1e7;color:#1f2a44;font:400 17px/1.7 Inter,system-ui,sans-serif}
a{color:inherit}
.ent{display:flex;align-items:center;justify-content:space-between;gap:12px;max-width:760px;margin:0 auto;padding:24px 20px}
.ent:has(+main.article){max-width:1120px}
.marque{display:flex;align-items:center;gap:10px;text-decoration:none;font:900 1.1rem/1.1 Nunito,sans-serif}
.logo{display:flex}.logo i{width:22px;height:22px;border-radius:0 100% 0 0;display:block}.logo i+i{margin-left:-5px}
.lien-carnet{white-space:nowrap;font-weight:600;text-decoration:none;border:1px solid #e2d9c6;padding:10px 18px;border-radius:999px;background:#fffdf8;font-size:.95rem;line-height:1.2}
main:not([class$="-scene"],.pub,.table-jeux),.suite{max-width:760px;margin:0 auto;padding:10px 20px 40px}
main.app-page{padding-top:0}
h1{font:900 clamp(2rem,6vw,2.8rem)/1.1 Nunito,sans-serif;margin:8px 0 10px}
h2{font:900 1.45rem/1.2 Nunito,sans-serif;margin:34px 0 8px}
.meta{color:#5e6372;font-size:.9rem;margin:0}
.chapo{font-size:1.15rem;color:#2f3646;margin:18px 0 8px}
.etiquette{display:inline-block;margin:0;font:800 .8rem/1 Inter,sans-serif;color:var(--c);border:2px solid var(--c);border-radius:999px;padding:5px 12px}
.art ul,.art ol{padding-left:22px}.art li{margin:6px 0}
table{border-collapse:collapse;margin:12px 0;width:100%;max-width:460px;background:#fffdf8;border-radius:14px;overflow:hidden}
th,td{padding:9px 14px;border-bottom:1px solid #e2d9c6;text-align:left}th{font-weight:600;color:#5e6372}
.petit{font-size:.88rem;color:#5e6372}
.cta{margin:38px 0 10px;padding:20px;border-radius:24px;background:#fffdf8;border:2px solid var(--c)}
.cta b{font:900 1.2rem/1.2 Nunito,sans-serif}.cta p{margin:8px 0 14px}
.cta-btns{display:flex;gap:10px;flex-wrap:wrap}
.b{display:inline-block;padding:12px 22px;border-radius:999px;border:2px solid var(--c);color:var(--c);font-weight:800;text-decoration:none;background:#fffdf8}
.b.plein{background:var(--c);color:#fffdf8}
.autres{margin-top:30px;display:grid;gap:12px}
.autres a{display:flex;flex-direction:column;gap:8px;padding:18px;border-radius:22px;background:#fffdf8;border:1px solid #e2d9c6;text-decoration:none}
.autres a b{font:900 1.2rem/1.2 Nunito,sans-serif}
.autres .etiquette{align-self:flex-start}
.pied{text-align:center;color:#5e6372;font-size:.9rem;padding:30px 20px 40px;border-top:1px solid #e2d9c6;max-width:760px;margin:0 auto}
:focus-visible{outline:3px solid #c9962f;outline-offset:3px}
/* Haut des pages d'applis : bandeau à la couleur de l'appli, captures à cheval sur son bord */
.app-bandeau{position:relative;isolation:isolate;overflow:hidden;background:var(--c);color:#fffdf8;padding:44px 0 190px}
.app-bandeau::before,.app-bandeau::after{content:"";position:absolute;z-index:-1;bottom:0;aspect-ratio:1;border-radius:0 100% 0 0;background:#fffdf8;opacity:.07}
.app-bandeau::before{left:0;width:min(34vw,380px)}.app-bandeau::after{right:0;width:min(46vw,520px);transform:scaleX(-1)}
.app-tete{max-width:760px;margin:0 auto;padding:0 20px}
.app-tete .chapo{color:#fffdf8;margin:24px 0 0;line-height:1.65;text-wrap:pretty}
.app-tete .logo-appli{box-shadow:0 0 0 2px #fffdf859}
.app-tete .b{border-color:#fffdf8;background:transparent;color:#fffdf8}.app-tete .b.plein{background:#fffdf8;color:var(--c)}
.app-bandeau :focus-visible{outline-color:#fffdf8}
.gratuit{margin:16px 0 0;font-size:.9rem}
/* Totaux d'une appli (applis/compteur.js) : rien n'apparaît tant que le serveur ne donne pas de chiffres */
.compteur{display:flex;gap:10px 18px;margin:22px 0 0;padding-top:18px;border-top:1px solid #fffdf859}.compteur[hidden]{display:none}
.compteur div{flex:1;display:flex;flex-direction:column-reverse;justify-content:flex-end}.compteur dt{font-size:.85rem;line-height:1.35}
.compteur dd{margin:0;font:900 clamp(1.25rem,6vw,1.8rem)/1.2 Nunito,sans-serif;white-space:nowrap}
.app-page .captures{position:relative;z-index:1;margin-top:-150px}
.nom-appli{display:flex;align-items:center;gap:16px}.nom-appli h1{margin:0}.nom-appli h1 small{display:block;margin-top:6px;font:600 1.05rem/1.3 Inter,sans-serif}
.logo-appli{flex:none;width:72px;height:72px;border-radius:18px}
.nom-appli.petit-logo{gap:12px}.petit-logo .logo-appli{width:44px;height:44px;border-radius:12px}
@media (max-width:640px){.app-tete .logo-appli{width:56px;height:56px;border-radius:15px}}
.app-tete .cta-btns{margin-top:28px}
.captures{display:flex;gap:14px;overflow-x:auto;margin:26px -20px 0;padding:4px 20px 12px;scroll-snap-type:x mandatory;scroll-padding:0 20px}
.captures figure{margin:0;flex:none;width:min(62vw,230px);scroll-snap-align:start}
.captures img{display:block;width:100%;height:auto;border-radius:22px;border:1px solid #e2d9c6;background:#fffdf8}
.captures figcaption{font-size:.85rem;line-height:1.4;color:#5e6372;margin-top:8px}
.faq details{background:#fffdf8;border:1px solid #e2d9c6;border-radius:18px;padding:12px 18px;margin:10px 0}
.faq summary{cursor:pointer;font-weight:600}
.faq details p{margin:8px 0 2px}
.autres a span:not(.etiquette){color:#5e6372;font-size:.95rem;line-height:1.5}
.fil{display:flex;flex-wrap:wrap;gap:4px 10px;font-size:.95rem;margin:0 0 24px}.fil a{text-underline-offset:4px;text-decoration-thickness:1px}
/* Articles illustrés */
main.article{max-width:none;padding:0 0 40px;overflow-x:clip}
.article *{box-sizing:border-box;min-width:0}
.bandeau{position:relative;isolation:isolate;overflow:hidden;background:var(--b);color:#fffdf8;display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:clamp(20px,4vw,52px);align-items:center;padding:clamp(28px,5vw,60px) max(20px,calc(50vw - 540px)) clamp(64px,8vw,92px)}
.bandeau::before,.bandeau::after{content:"";position:absolute;z-index:-1;border-radius:0 100% 0 0;background:#fffdf8;opacity:.07}
.bandeau::before{left:0;bottom:0;width:min(34vw,380px);aspect-ratio:1}.bandeau::after{right:0;bottom:0;width:min(46vw,520px);aspect-ratio:1;transform:scaleX(-1)}
.bandeau h1{font-size:clamp(2.1rem,5vw,3.3rem);line-height:1.05;margin:14px 0;text-wrap:balance}
.bandeau .etiquette{color:#fffdf8;border-color:#fffdf8}.bandeau .chapo{color:#fffdf8;margin:0 0 14px;text-wrap:pretty}.bandeau .meta{color:#fffdf8;opacity:.85}
.bandeau figure{margin:0;background:#fffdf8;color:#1f2a44;border-radius:28px;padding:18px 18px 14px}
.bandeau figure svg{display:block;width:100%;height:auto}
.bandeau figcaption{text-align:center;font-size:.95rem;line-height:1.4;color:#5e6372;margin-top:10px;text-wrap:balance}
.bref{position:relative;z-index:1;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));max-width:760px;margin:-44px auto 0;background:#fffdf8;border:1px solid #e2d9c6;border-radius:22px;box-shadow:0 10px 24px #1f2a441f}
.bref div{padding:18px 12px;text-align:center}.bref div+div{border-left:1px solid #e2d9c6}
.bref dt{font:900 clamp(1.3rem,4.6vw,2rem)/1.05 Nunito,sans-serif;color:var(--b)}.bref dd{margin:6px 0 0;font-size:.9rem;line-height:1.35;color:#5e6372}
.texte{max-width:760px;margin:0 auto;padding:26px 20px 0}
.sommaire{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 22px}
.sommaire a{font-size:.9rem;line-height:1.2;text-decoration:none;padding:9px 14px;border-radius:999px;background:#fffdf8;border:1px solid #e2d9c6}.sommaire a:hover{border-color:var(--c)}
.article h2{display:flex;align-items:flex-start;gap:12px;scroll-margin-top:16px;margin:40px 0 10px;text-wrap:balance}
.article .texte>h2::before,.encadre h2::before{content:"";flex:none;width:22px;height:22px;margin-top:4px;border-radius:0 100% 0 0;background:var(--c)}
.article .texte ul:not([class]){list-style:none;padding:0}
.article .texte ul:not([class])>li{position:relative;padding-left:26px;margin:10px 0}
.article .texte ul:not([class])>li::before{content:"";position:absolute;left:2px;top:.55em;width:11px;height:11px;border-radius:0 100% 0 0;background:var(--c)}
.article .texte ol{list-style:none;padding:0;counter-reset:e}
.article .texte ol>li{counter-increment:e;position:relative;padding:4px 0 4px 50px;margin:12px 0;min-height:36px}
.article .texte ol>li::before{content:counter(e);position:absolute;left:0;top:0;width:36px;height:36px;border-radius:50%;background:var(--b);color:#fffdf8;font:900 1.1rem/36px Nunito,sans-serif;text-align:center}
.encadre{background:#fffdf8;border:2px dashed color-mix(in srgb,var(--c) 45%,#e2d9c6);border-radius:22px;padding:20px 22px;margin:34px 0}
.encadre h2{margin-top:0}.encadre>:last-child{margin-bottom:0}
.tableau{overflow-x:auto;margin:18px 0;border-radius:18px;border:1px solid #e2d9c6}
.tableau table{max-width:none;margin:0;border-radius:0}
.tableau th{background:var(--b);color:#fffdf8;border:0}.tableau td:first-child{font-weight:600}.tableau tr:last-child td{border:0}
.fiches{display:flex;flex-wrap:wrap;justify-content:center;gap:12px;margin:20px 0}
.fiches figure{flex:0 0 calc((100% - 12px*(var(--n) - 1))/var(--n));margin:0;background:#fffdf8;border:1px solid #e2d9c6;border-radius:18px;padding:14px 12px;text-align:center}
.figurine{display:block;width:100%;height:104px;margin-bottom:8px}
.fiches figcaption{font-size:.88rem;line-height:1.4;color:#5e6372}.fiches b{display:block;font:900 1.05rem/1.2 Nunito,sans-serif;color:var(--b);margin-bottom:3px}
.trois .figurine{height:70px}
.semaines{display:grid;gap:14px;margin:20px 0}.semaines div{background:#fffdf8;border:1px solid #e2d9c6;border-radius:18px;padding:14px 16px}
.semaines svg{display:block;width:100%;max-width:440px;height:auto}.semaines p{margin:10px 0 0}
@media (max-width:820px){.bandeau{grid-template-columns:minmax(0,1fr);padding-bottom:72px}.bref{margin:-40px 16px 0}.bandeau figure{max-width:520px;width:100%;margin:0 auto}}
@media (max-width:640px){.ent{padding:20px}.app-bandeau{padding-top:32px}.app-tete .chapo{font-size:1.06rem;margin-top:20px}}
@media (min-width:821px) and (max-width:1120px){.ent:has(+main.article){padding-left:28px;padding-right:28px}.bandeau{padding-left:28px;padding-right:28px}}
@media (max-width:420px){.bref div{padding:14px 7px}.bref dd{font-size:.8rem}.trois figure{padding:12px 6px}}
@media (max-width:620px){.fiches:not(.trois){--n:2!important}}
"""

# ---------- Pages des applis : applis/<page>/ ----------
# Icône de l'appli ; le nom est toujours écrit à côté, donc alt vide
def logo_appli(a,racine,classe="logo-appli"):
    return f'<img class="{classe}" src="{racine}applis/logos/{a["logo"]}.png" alt="" width="192" height="192">' if a.get("logo") else ''
# Teinte claire (rouge, gris-bleu) : on prend la version foncée des articles, pour que le texte blanc reste lisible
def fond_bandeau(c):
    r,v,b=(int(c[i:i+2],16) for i in (1,3,5))
    return fonce(c) if .299*r+.587*v+.114*b>95 else c
# Parties jouées (champ "compteur" de l'appli) : rempli et montré par applis/compteur.js
COMPTEUR='''
<dl class="compteur" id="compteur" hidden><div><dt>parties jouées</dt><dd data-c="parties"></dd></div><div><dt>fléchettes lancées</dt><dd data-c="flechettes"></dd></div><div><dt>jeu le plus joué</dt><dd data-c="jeu"></dd></div></dl>
<script src="../compteur.js" defer></script>'''
def page_appli(a):
    url=SITE+"applis/"+a["page"]+"/";c=a["accent"]
    arts=[b for b in ARTICLES if b["appli"]==a["id"]]
    caps=a.get("captures",[])
    j=[{"@context":"https://schema.org","@type":"WebApplication","name":a["name"],**({"alternateName":a["autres_noms"]} if a.get("autres_noms") else {}),"url":a["url"],"description":a["meta"],
        "applicationCategory":a["categorie_schema"],"operatingSystem":"Android, iOS, Windows, macOS (navigateur web)","inLanguage":"fr","isAccessibleForFree":True,
        "offers":{"@type":"Offer","price":"0","priceCurrency":"EUR"},
        "screenshot":[SITE+"applis/captures/"+f for f,_ in caps],
        "publisher":{"@type":"Organization","name":"Tiroir des Habitudes","url":SITE},
        "mainEntityOfPage":url},
       {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Tiroir des Habitudes","item":SITE},
        {"@type":"ListItem","position":2,"name":a["name"],"item":url}]},
       {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":r}} for q,r in a["faq"]]}]
    figs=''.join(f'<figure><img src="../captures/{f}" alt="{html.escape(alt)}" width="390" height="780" loading="lazy"><figcaption>{html.escape(alt)}</figcaption></figure>' for f,alt in caps)
    secs=''.join(f'<h2>{html.escape(ti)}</h2>\n{corps}\n' for ti,corps in a["sections"])
    faq=''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(r)}</p></details>' for q,r in a["faq"])
    liste_arts=('<nav class="autres"><h2>À lire dans le Carnet</h2>'+''.join(f'<a href="../../carnet/{b["slug"]}/"><span class="etiquette" style="--c:{b["couleur"]}">{html.escape(b["app_nom"])}</span><b>{html.escape(b["titre"])}</b></a>' for b in arts)+'</nav>') if arts else ''
    autres=[x for x in APPLIS if x.get("page") and x["id"]!=a["id"]]
    liste_autres='<nav class="autres"><h2>Les autres applis du Tiroir</h2>'+''.join(f'<a href="../{x["page"]}/"><span class="etiquette" style="--c:{x["accent"]}">{html.escape(x["cat"])}</span><b class="nom-appli petit-logo">{logo_appli(x,"../../")}{html.escape(x["name"])}</b><span>{html.escape(x["short"])}</span></a>' for x in autres)+'</nav>'
    h=HEAD(a["titre_page"],a["meta"],url,css="../../carnet/carnet.css",og="website",suffixe="",image=SITE+"applis/og/"+a["page"]+".png")+f"""<header class="ent"><a href="../../" class="marque">{LOGO}<span>Tiroir des Habitudes</span></a><a href="../../carnet/" class="lien-carnet">Le Carnet</a></header>
<div class="app-bandeau" style="--c:{fond_bandeau(c)}"><div class="app-tete">
<p class="fil"><a href="../../">Les applis</a><span aria-hidden="true">›</span>{html.escape(a['cat'])}</p>
<div class="nom-appli">{logo_appli(a,"../../")}<h1>{html.escape(a['name'])}{f'<small>{html.escape(a["sous_titre"])}</small>' if a.get("sous_titre") else ''}</h1></div>
<p class="chapo">{html.escape(a['intro'])}</p>
<div class="cta-btns"><a class="b plein" href="{a['url']}">Ouvrir l’appli</a><a class="b" href="{a['url']}?installer">Installer</a></div>
<p class="gratuit">Gratuit · Sans publicité</p>{COMPTEUR if a.get("compteur") else ""}
</div></div>
<main class="art app-page">
<div class="captures">{figs}</div>
{secs}
<h2>Questions fréquentes</h2>
<div class="faq">{faq}</div>
<p><a href="../../idees/?appli={a["id"]}">Une idée pour améliorer cette appli ?</a> Écrivez-la sur un papier, sans compte.</p>
<aside class="cta" style="--c:{c}"><b class="nom-appli petit-logo">{logo_appli(a,"../../")}Essayez {html.escape(a['name'])}</b><p>Elle s’ouvre dans le navigateur, sans téléchargement ni inscription, et s’installe sur l’écran d’accueil en un geste.</p>
<div class="cta-btns"><a class="b plein" href="{a['url']}">Ouvrir l’appli</a><a class="b" href="{a['url']}?installer">Installer</a></div></aside>
{liste_arts}
{liste_autres}
</main>
<footer class="pied"><a href="../../">Tiroir des Habitudes</a> · Des petites applis simples, sans publicité</footer>
{''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in j)}
</body></html>"""
    os.makedirs(f"{BASE}/applis/{a['page']}",exist_ok=True)
    open(f"{BASE}/applis/{a['page']}/index.html","w",encoding="utf-8").write(h)
os.makedirs(f"{BASE}/carnet",exist_ok=True)
open(f"{BASE}/carnet/carnet.css","w",encoding="utf-8").write(CSS)
for a in ARTICLES: article(a)
for a in A_VENIR:  # pas encore publié : aucune page en ligne
    shutil.rmtree(os.path.join(BASE,"carnet",a["slug"]),ignore_errors=True)
for a in APPLIS:
    if a.get('page'): page_appli(a)
index()
# Plan du site et robots pour les moteurs de recherche
derniere=max(a["date"] for a in ARTICLES)
urls=[(SITE,None),(SITE+"idees/",None),(SITE+"carnet/",derniere)]+[(SITE+"applis/"+a["page"]+"/",None) for a in APPLIS if a.get("page")]+[(SITE+"carnet/"+a["slug"]+"/",a["date"]) for a in ARTICLES]
open(f"{BASE}/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f"  <url><loc>{u}</loc>"+(f"<lastmod>{d}</lastmod>" if d else "")+"</url>\n" for u,d in urls)+'</urlset>\n')
open(f"{BASE}/robots.txt","w").write("User-agent: *\nAllow: /\nSitemap: "+SITE+"sitemap.xml\n")
# Liste des articles pour le hub (lue par index.html)
open(f"{BASE}/carnet/articles.json","w",encoding="utf-8").write(json.dumps([{k:a[k] for k in ("slug","appli","titre","resume","lecture","couleur","app_nom")} for a in ARTICLES],ensure_ascii=False,indent=1))
# Met à jour la liste des articles affichée sur la page d'accueil du hub
import re
idx=f"{BASE}/index.html";t=open(idx,encoding="utf-8").read()
liste=json.dumps([{k:a[k] for k in ("slug","appli","titre","resume","lecture","couleur","app_nom")} for a in ARTICLES],ensure_ascii=False)
t,n=re.subn(r"const CARNET = .*?;\n","const CARNET = "+liste.replace("\\","\\\\")+";\n",t,count=1,flags=re.S)
assert n==1
# ---------- Page d'accueil lisible sans JavaScript (moteurs de recherche) ----------
# Les cartes sont écrites dans le HTML ; le script de la page les redessine ensuite à l'identique.
e=lambda s:html.escape(str(s))
COULEURS_CAT={'Tous':'#1f2a44','Quotidien':'#c9962f','Bien-être':'#3d5a45','Divertissement':'#5b7083','Santé & sport':'#b8863a','Culture':'#1f2a44'}
def bouton_cat(c):
    col=COULEURS_CAT[c];actif=c=='Tous'
    return f'<button class="pill" data-cat="{e(c)}" aria-pressed="{"true" if actif else "false"}" style="display:flex;align-items:center;gap:8px;padding:10px 18px;border-radius:999px;border:1px solid {col if actif else "#e2d9c6"};background:{"#fffdf8" if actif else "transparent"};color:#1f2a44;font-weight:700;font-size:15px"><span aria-hidden="true" style="width:10px;height:10px;border-radius:999px;background:{col}"></span>{e(c)}</button>'
# Couleurs : une appli disponible a le fond de sa famille (FONDS), les autres attendent en pointillés. Aucun </div> dans ces cartes : remplir() s'arrête au premier.
def carte_appli(a):
    dispo=a['status']=='Disponible'
    return f"""<button class="lift reveal carte {'dispo' if dispo else 'attente'}" data-open="{a['id']}" aria-expanded="false" style="position:relative;overflow:hidden;display:flex;flex-direction:column{';--fond:'+FONDS[a['id']] if dispo and a['id'] in FONDS else ''}">
      {logo_appli(a,"")}
      <span class="etat">{e(a['status'])}</span>
      <span class="cat">{e(a['cat'])}</span>
      <h3 class="titre-carte">{e(a['name'])}</h3>
      <p class="court">{e(a['short'])}</p>
    </button>"""
def carte_carnet(n,c):
    fond,classe=VUES.get(c['slug'],(FONDS[c['appli']],''))
    svg=HEROS[c['slug']][0].replace('id="pt"',f'id="pt{n}"').replace("url(#pt)",f"url(#pt{n})")
    return f"""<a class="lift lire" href="carnet/{c['slug']}/" style="--c:{c['couleur']};--b:{fonce(c['couleur'])};--fond:{fond}"><span class="vue {classe}"><svg viewBox="0 0 480 320" aria-hidden="true">{svg}</svg></span><span class="dit">
    <span class="de">{logo_appli(next(x for x in APPLIS if x['id']==c['appli']),"","")}{e(c['app_nom'])}</span>
    <b>{e(insecables(c['titre']))}</b>
    <span class="res">{e(insecables(c['resume']))}</span></span></a>"""
def remplir(t,ident,contenu):
    t,n=re.subn(r'(id="'+ident+r'"[^>]*>).*?(</(?:div|nav)>)',lambda m:m.group(1)+contenu+m.group(2),t,count=1,flags=re.S);assert n==1,ident;return t
def entre(t,nom,contenu):
    t,n=re.subn(r'(<!-- '+nom+r' [^>]*-->).*?(<!-- /'+nom+r' -->)',lambda m:m.group(1)+contenu+m.group(2),t,count=1,flags=re.S);assert n==1,nom;return t
t=remplir(t,"cats",''.join(bouton_cat(c) for c in COULEURS_CAT))
t=remplir(t,"grille",''.join(carte_appli(a) for a in APPLIS))
t=remplir(t,"carnet-liste",''.join(carte_carnet(i,a) for i,a in enumerate(ARTICLES[:6])))
champs=("id","name","status","cat","color","short","desc","detail","url","page","video","logo")
apps_js=",\n".join("  "+json.dumps({**{k:a.get(k) for k in champs},"fond":FONDS.get(a["id"])},ensure_ascii=False) for a in APPLIS)
t,n=re.subn(r"const APPS = \[.*?\];\n",lambda m:"const APPS = [\n"+apps_js+"\n];\n",t,count=1,flags=re.S);assert n==1
t=entre(t,"liens-applis",''.join(f'<a href="applis/{a["page"]}/" style="border-bottom:1px solid #e2d9c6">{e(a["name"])}</a>' for a in APPLIS if a.get("page"))+'<a href="carnet/" style="border-bottom:1px solid #e2d9c6">Le Carnet</a><a href="idees/" style="border-bottom:1px solid #e2d9c6">Vos idées</a>')
titre_site="Tiroir des Habitudes : applis gratuites de sport, fléchettes et scores de jeux"
desc_site="Un hub d’applis du quotidien : séances de sport, fléchettes, scores de jeux. Simples, utiles, et des conseils dans Le Carnet."
ld=[{"@context":"https://schema.org","@type":"WebSite","name":"Tiroir des Habitudes","url":SITE,"inLanguage":"fr","description":desc_site},
    {"@context":"https://schema.org","@type":"Organization","name":"Tiroir des Habitudes","url":SITE,"logo":SITE+"apple-touch-icon.png"},
    {"@context":"https://schema.org","@type":"ItemList","name":"Les applis du Tiroir des Habitudes","itemListElement":[{"@type":"ListItem","position":i+1,"url":SITE+"applis/"+a["page"]+"/","name":a["name"]} for i,a in enumerate(x for x in APPLIS if x.get("page"))]}]
seo=f"""
<link rel="canonical" href="{SITE}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Tiroir des Habitudes"><meta property="og:title" content="{e(titre_site)}"><meta property="og:description" content="{e(desc_site)}"><meta property="og:url" content="{SITE}"><meta property="og:image" content="{SITE}og.png"><meta property="og:locale" content="fr_FR">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="icon" href="favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="theme-color" content="#bdd6b0">
{''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in ld)}
{passage("","commode")}
"""
t=entre(t,"seo",seo)
t,n=re.subn(r"<title>.*?</title>",lambda m:"<title>"+e(titre_site)+"</title>",t,count=1);assert n==1
open(idx,"w",encoding="utf-8").write(t)
print("ok",len(ARTICLES),"publiés,",len(A_VENIR),"à venir :",", ".join(a.get("date","sans date")+" "+a["slug"] for a in sorted(A_VENIR,key=lambda a:a.get("date","sans date"))))
