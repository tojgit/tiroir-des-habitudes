# Générateur du Carnet : ajoutez un article dans articles.py, puis lancez « python3 outils/carnet/gen.py ».
# Il crée les pages carnet/<slug>/, la liste carnet/, le plan du site (sitemap.xml) et met à jour la page d'accueil.
import os,html,json,sys
sys.path.insert(0,os.path.dirname(__file__))
from articles import ARTICLES
BASE=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
SITE="https://tojgit.github.io/tiroir-des-habitudes/"
LOGO='<span class="logo" aria-hidden="true"><i style="background:#1f2a44"></i><i style="background:#3d5a45"></i><i style="background:#c9962f"></i><i style="background:#b8863a"></i></span>'
APPS={"seances":("Séances poids du corps","#3d5a45"),"scores":("Score de jeux","#e63946"),"flechettes":("Fléchettes","#5b7083")}
def mois(d):
    y,m,j=d.split('-');M=['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre']
    return f"{int(j)} {M[int(m)-1]} {y}"
HEAD=lambda titre,desc,url:f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titre)} · Le Carnet du Tiroir des Habitudes</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:title" content="{html.escape(titre)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:locale" content="fr_FR">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Nunito:wght@700;800;900&family=Inter:wght@400;600&display=swap">
<link rel="stylesheet" href="{'../' if 'carnet/' in url and url.rstrip('/').split('/')[-1]!='carnet' else ''}carnet.css">
</head><body>"""
def entete(prefix):
    return f"""<header class="ent"><a href="{prefix}../" class="marque">{LOGO}<span>Tiroir des Habitudes</span></a><a href="{prefix}" class="lien-carnet">Le Carnet</a></header>"""
def article(a):
    url=SITE+"carnet/"+a["slug"]+"/"
    autres=[b for b in ARTICLES if b["slug"]!=a["slug"]]
    j={"@context":"https://schema.org","@type":"Article","headline":a["titre"],"description":a["resume"],"datePublished":a["date"],"inLanguage":"fr","mainEntityOfPage":url,"publisher":{"@type":"Organization","name":"Tiroir des Habitudes"}}
    h=HEAD(a["titre"],a["resume"],url)+entete("../")+f"""
<main class="art">
<p class="etiquette" style="--c:{a['couleur']}">{html.escape(a['app_nom'])}</p>
<h1>{html.escape(a['titre'])}</h1>
<p class="meta">{mois(a['date'])} · {a['lecture']} de lecture</p>
<p class="chapo">{html.escape(a['resume'])}</p>
{a['corps']}
<aside class="cta" style="--c:{a['couleur']}"><b>Essayez avec l’appli {html.escape(a['app_nom'])}</b><p>{html.escape(a['cta'])}</p>
<div class="cta-btns"><a class="b plein" href="{a['app_url']}">Ouvrir l’appli</a><a class="b" href="{a['app_url']}?installer">Installer</a></div></aside>
{('<nav class="autres"><h2>À lire aussi</h2>'+''.join(f'<a href="../{b["slug"]}/"><span class="etiquette" style="--c:{b["couleur"]}">{html.escape(b["app_nom"])}</span><b>{html.escape(b["titre"])}</b></a>' for b in autres)+'</nav>') if autres else ''}
</main>
<footer class="pied"><a href="../../">Tiroir des Habitudes</a> · Des petites applis simples, sans publicité</footer>
<script type="application/ld+json">{json.dumps(j,ensure_ascii=False)}</script>
</body></html>"""
    os.makedirs(f"{BASE}/carnet/{a['slug']}",exist_ok=True)
    open(f"{BASE}/carnet/{a['slug']}/index.html","w",encoding="utf-8").write(h)
def index():
    url=SITE+"carnet/"
    chips='<button class="chip" data-f="" aria-pressed="true">Tous</button>'+''.join(f'<button class="chip" data-f="{k}" aria-pressed="false" style="--c:{c}">{html.escape(n)}</button>' for k,(n,c) in APPS.items() if any(a["appli"]==k for a in ARTICLES))
    cartes=''.join(f'<a class="carte" data-appli="{a["appli"]}" href="{a["slug"]}/"><span class="etiquette" style="--c:{a["couleur"]}">{html.escape(a["app_nom"])}</span><b>{html.escape(a["titre"])}</b><span>{html.escape(a["resume"])}</span><small>{a["lecture"]} de lecture</small></a>' for a in ARTICLES)
    h=HEAD("Le Carnet","Conseils, règles de jeux et astuces autour des applis du Tiroir des Habitudes : Pilates, Tarot, fléchettes et plus.",url).replace('href="../carnet.css"','href="carnet.css"')+entete("")+f"""
<main class="liste">
<h1>Le Carnet</h1>
<p class="chapo">Des articles courts pour aller plus loin avec les applis : bien respirer, connaître les règles, progresser.</p>
<div class="chips" role="group" aria-label="Filtrer par appli">{chips}</div>
<div class="cartes">{cartes}</div>
</main>
<footer class="pied"><a href="../">Tiroir des Habitudes</a> · Des petites applis simples, sans publicité</footer>
<script>
const p=new URLSearchParams(location.search).get('appli')||'';
function filtrer(f){{document.querySelectorAll('.chip').forEach(c=>c.setAttribute('aria-pressed',String(c.dataset.f===f)));document.querySelectorAll('.carte').forEach(c=>{{c.hidden=!!f&&c.dataset.appli!==f;}});}}
document.querySelectorAll('.chip').forEach(c=>c.onclick=()=>filtrer(c.dataset.f));
if(p&&document.querySelector('.chip[data-f="'+p+'"]'))filtrer(p);
</script>
</body></html>"""
    open(f"{BASE}/carnet/index.html","w",encoding="utf-8").write(h)
CSS="""*{box-sizing:border-box}body{margin:0;background:#f6f1e7;color:#1f2a44;font:400 17px/1.7 Inter,system-ui,sans-serif}
a{color:inherit}
.ent{display:flex;align-items:center;justify-content:space-between;gap:12px;max-width:760px;margin:0 auto;padding:18px 20px}
.marque{display:flex;align-items:center;gap:10px;text-decoration:none;font:900 1.1rem/1 Nunito,sans-serif}
.logo{display:flex}.logo i{width:22px;height:22px;border-radius:0 100% 0 0;display:block}.logo i+i{margin-left:-5px}
.lien-carnet{white-space:nowrap;font-weight:600;text-decoration:none;border:1px solid #e2d9c6;padding:6px 14px;border-radius:999px;background:#fffdf8}
main{max-width:760px;margin:0 auto;padding:10px 20px 40px}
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
.autres a,.carte{display:flex;flex-direction:column;gap:8px;padding:18px;border-radius:22px;background:#fffdf8;border:1px solid #e2d9c6;text-decoration:none}
.autres a b,.carte b{font:900 1.2rem/1.2 Nunito,sans-serif}
.autres .etiquette,.carte .etiquette{align-self:flex-start}
.carte span:not(.etiquette){color:#5e6372;font-size:.95rem;line-height:1.5}.carte small{color:#5e6372}
.cartes{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:14px;margin-top:18px}
.carte[hidden]{display:none}
.chips{display:flex;gap:8px;flex-wrap:wrap;margin-top:18px}
.chip{font:600 .9rem/1 Inter,sans-serif;padding:9px 16px;border-radius:999px;border:1px solid #e2d9c6;background:transparent;color:#1f2a44;cursor:pointer}
.chip[aria-pressed="true"]{background:#fffdf8;border-color:var(--c,#1f2a44);border-width:2px}
.pied{text-align:center;color:#5e6372;font-size:.9rem;padding:30px 20px 40px;border-top:1px solid #e2d9c6;max-width:760px;margin:0 auto}
:focus-visible{outline:3px solid #c9962f;outline-offset:3px}
"""
os.makedirs(f"{BASE}/carnet",exist_ok=True)
open(f"{BASE}/carnet/carnet.css","w",encoding="utf-8").write(CSS)
for a in ARTICLES: article(a)
index()
# Plan du site et robots pour les moteurs de recherche
urls=[SITE,SITE+"carnet/"]+[SITE+"carnet/"+a["slug"]+"/" for a in ARTICLES]
open(f"{BASE}/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f"  <url><loc>{u}</loc></url>\n" for u in urls)+'</urlset>\n')
open(f"{BASE}/robots.txt","w").write("User-agent: *\nAllow: /\nSitemap: "+SITE+"sitemap.xml\n")
# Liste des articles pour le hub (lue par index.html)
open(f"{BASE}/carnet/articles.json","w",encoding="utf-8").write(json.dumps([{k:a[k] for k in ("slug","appli","titre","resume","lecture","couleur","app_nom")} for a in ARTICLES],ensure_ascii=False,indent=1))
# Met à jour la liste des articles affichée sur la page d'accueil du hub
import re
idx=f"{BASE}/index.html";t=open(idx,encoding="utf-8").read()
liste=json.dumps([{k:a[k] for k in ("slug","appli","titre","resume","lecture","couleur","app_nom")} for a in ARTICLES],ensure_ascii=False)
t,n=re.subn(r"const CARNET = .*?;\n","const CARNET = "+liste.replace("\\","\\\\")+";\n",t,count=1,flags=re.S)
assert n==1;open(idx,"w",encoding="utf-8").write(t)
print("ok",len(ARTICLES))
