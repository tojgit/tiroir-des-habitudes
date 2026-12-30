{
// Page réservée : la base ne donne les papiers qu'à une adresse inscrite dans idees_responsables
const page=$('page'),CLE_S='idees-tri-session',CLE_M='idees-tri-mail';
const lire=k=>{try{return JSON.parse(localStorage.getItem(k));}catch(e){return null;}},garder=(k,v)=>{try{v?localStorage.setItem(k,JSON.stringify(v)):localStorage.removeItem(k);}catch(e){}};
let session=lire(CLE_S),d=null,vue='lire',minuterie;
const poser=r=>{session={a:r.access_token,r:r.refresh_token,fin:Date.now()+r.expires_in*1000,m:r.user.email};garder(CLE_S,session);};
async function jeton(){
  if(session.fin-Date.now()<60000){
    const autre=lire(CLE_S);
    if(autre&&autre.fin>session.fin)session=autre; // un autre onglet l'a déjà renouvelée
    else poser(await appel('/auth/v1/token?grant_type=refresh_token',{refresh_token:session.r}));
  }
  return session.a;
}
const demander=async(nom,corps)=>rpc(nom,corps,await jeton());
const perdue=e=>e.statut===400||e.statut===401||e.statut===403;
const souci=e=>e.statut===429?'Trop de demandes à la suite. Attends une minute, puis réessaie.':e.statut?'':'Pas de réseau pour l’instant.';
const oublier=()=>{session=null;garder(CLE_S,null);connexion('Ta connexion a expiré.');};
function connexion(note=''){
  const m=lire(CLE_M);
  page.innerHTML=m?`<section class="connexion"><h1>Entre ton code</h1><p>Si cette adresse a un accès, un e-mail vient de partir à <b>${ech(m)}</b>. Recopie son code ici.</p>
    <form novalidate><input class="code" id="champ" inputmode="numeric" autocomplete="one-time-code" maxlength="12" aria-label="Code reçu par e-mail"><p class="err" id="note" role="alert" style="margin:0">${note}</p><button class="plein">Me connecter</button></form><button class="mince" id="autre">Changer d’adresse ou renvoyer le code</button></section>`
  :`<section class="connexion"><h1>Papiers à lire</h1><p>Cette page est réservée. Écris ton adresse pour recevoir un code.</p>
    <form novalidate><input id="champ" type="email" autocomplete="email" aria-label="Adresse e-mail" placeholder="Ton adresse e-mail"><p class="err" id="note" role="alert" style="margin:0">${note}</p><button class="plein">Recevoir un code</button></form></section>`;
  if(m)$('autre').onclick=()=>{garder(CLE_M,null);connexion();};
  page.querySelector('form').onsubmit=async e=>{e.preventDefault();const v=$('champ').value.trim(),b=page.querySelector('.plein');if(b.disabled)return;
    const chiffres=v.replace(/\D/g,'');
    if(m?chiffres.length<6:!/^\S+@\S+\.\S+$/.test(v)){$('note').textContent=m?'Recopie tous les chiffres du code.':'Cette adresse n’est pas complète.';return;}
    b.disabled=true;$('note').textContent='';
    try{
      if(m){poser(await appel('/auth/v1/verify',{type:'email',email:m,token:chiffres}));garder(CLE_M,null);return ouvrir();}
      // Jamais de nouveau compte créé ici ; la réponse est la même si l'adresse est inconnue
      try{await appel('/auth/v1/otp?redirect_to='+encodeURIComponent(location.origin+location.pathname),{email:v,create_user:false});}catch(x){if(!x.statut||x.statut===429||x.statut>=500)throw x;}
      garder(CLE_M,v);connexion();
    }catch(x){b.disabled=false;$('note').textContent=souci(x)||(m?'Ce code n’est pas le bon, ou il a expiré.':'L’e-mail n’est pas parti. Réessaie dans un instant.');}
  };
  $('champ').focus();
}
const sortir=()=>{const s=session;session=null;garder(CLE_S,null);if(s)appel('/auth/v1/logout?scope=local',{},s.a).catch(()=>{});connexion();};
async function ouvrir(){
  if(!session)return connexion();
  page.innerHTML='<section class="atelier"><h1>Papiers à lire</h1><p role="status">Ouverture du tiroir…</p></section>';
  try{d=await demander('tri',{});}
  catch(e){
    if(perdue(e))return oublier();
    page.innerHTML='<section class="atelier"><h1>Papiers à lire</h1><p>Impossible de lire les papiers pour l’instant.</p><button class="plein" id="re">Réessayer</button></section>';$('re').onclick=ouvrir;return;}
  if(!d){page.innerHTML=`<section class="connexion"><h1>Cette page n’est pas pour toi</h1><p>L’adresse ${ech(session.m)} n’a pas accès aux papiers.</p><p><a href="../">Écrire un papier</a></p><button class="vide-b" id="sortir">Changer d’adresse</button></section>`;$('sortir').onclick=sortir;return;}
  page.innerHTML=`<section class="atelier"><h1>Papiers à lire</h1><p>Le spam est déjà écarté et les idées qui se ressemblent sont en un seul tas. Rien n’apparaît sur le site sans toi.</p><div class="bilan" id="bilan"></div><div class="onglets" role="group" aria-label="Quels papiers voir" id="onglets"></div><p class="err" id="note" role="alert" style="margin:0 0 12px"></p><div id="file" aria-live="polite"></div><button class="mince" id="sortir">Me déconnecter</button></section>`;
  $('sortir').onclick=sortir;$('onglets').onclick=e=>{const b=e.target.closest('[data-v]');if(b){vue=b.dataset.v;dessiner();}};
  $('file').onclick=e=>{const b=e.target.closest('[data-q]');if(b)decider(b.dataset.id,b.dataset.q,b.dataset.vers);};
  $('file').onchange=e=>{if(e.target.matches('select'))decider(e.target.dataset.id,'marquer',null,e.target.value);};
  dessiner();
}
const btn=(p,q,t,c='vide-b',v='')=>`<button class="${c}" data-q="${q}" data-id="${p.id}"${v?` data-vers="${v}"`:''}>${t}</button>`;
const corps=p=>`<p class="pour">${pour(p.a)}${p.sim&&p.sim.length?`<span class="combien">${p.sim.length+1} papiers</span>`:''}</p><blockquote>${ech(p.t)}</blockquote>${p.n?`<p class="signe">${ech(p.n)}</p>`:''}${p.suivi?`<p class="abonnes">${p.suivi>1?p.suivi+' personnes suivent':'1 personne suit'} cette idée par e-mail</p>`:''}`;
const VUES={
 lire:()=>d.lire.map(p=>`<div class="lot${p.sim.length?' pile':''}"><div>${corps(p)}${p.sim.length?`<details><summary>Voir les autres papiers du tas</summary><ul>${p.sim.map(x=>`<li>${ech(x)}</li>`).join('')}</ul></details>`:''}${p.pres?`<p class="proche">Ressemble à un papier déjà posé : « ${ech(p.pres.t)} »</p>`:''}</div>
  <div>${p.pres?btn(p,'ajouter','Ajouter en gommette','plein',p.pres.id)+btn(p,'poser','Poser à part'):btn(p,'poser','Poser dans le tiroir','plein')}${btn(p,'jeter','Jeter')}</div></div>`).join('')||'<p>Plus rien à lire.</p>',
 poses:()=>d.poses.map(p=>`<div class="lot"><div>${corps(p)}<p style="margin:8px 0 0">${gommettes(p.g)}</p></div><div><select data-id="${p.id}" aria-label="Tampon">${[['','Sans tampon'],['Bientôt','Bientôt'],['On le dessine','On le dessine'],['C’est un tiroir','C’est un tiroir']].map(([v,t])=>`<option value="${v}"${v===(p.s||'')?' selected':''}>${t}</option>`).join('')}</select>${btn(p,'retirer','Retirer')}</div></div>`).join('')||'<p>Aucun papier posé.</p>',
 ecartes:()=>d.ecartes.map(p=>`<div class="lot non"><div><p class="raison">${ech(p.r)}</p>${corps(p)}</div><div>${btn(p,'repecher','Repêcher')}</div></div>`).join('')||'<p>Aucun papier écarté.</p>'};
function dessiner(){
  $('bilan').innerHTML=[[d.recus,'reçus en 30 jours'],[d.ecartes.length,d.ecartes.length>1?'écartés tout seuls':'écarté tout seul'],[d.lire.length,d.lire.length>1?'décisions à prendre':'décision à prendre']].map(([n,t])=>`<div><b>${n}</b>${t}</div>`).join('');
  $('onglets').innerHTML=[['lire','À lire'],['poses','Dans le tiroir'],['ecartes','Écartés']].map(([k,t])=>`<button data-v="${k}" aria-pressed="${k===vue}">${t} (${d[k].length})</button>`).join('');
  $('file').innerHTML=VUES[vue]();
}
async function decider(id,quoi,vers,marque=''){
  $('file').querySelectorAll('button,select').forEach(b=>b.disabled=true);$('note').textContent='';
  try{d=await demander('decider',{p_papier:id,p_quoi:quoi,p_vers:vers||null,p_marque:marque});annuler(quoi==='jeter'||quoi==='retirer'?id:null,quoi);}
  catch(e){if(e.statut===401)return oublier();$('note').textContent=souci(e)||'La décision n’est pas passée. Réessaie.';}
  dessiner();
}
function annuler(id,quoi){
  $('annule')?.remove();clearTimeout(minuterie);if(!id)return;
  document.body.insertAdjacentHTML('beforeend',`<div class="annule" id="annule" role="status">Papier ${quoi==='jeter'?'jeté':'retiré'}<button>Annuler</button></div>`);
  $('annule').querySelector('button').onclick=()=>decider(id,'repecher');minuterie=setTimeout(()=>$('annule')?.remove(),8000);
}
// Bouton « Me connecter » de l'e-mail : la session arrive derrière le # de l'adresse
const h=new URLSearchParams(location.hash.slice(1));
if(h.get('access_token')){
  history.replaceState(null,'',location.pathname);
  try{
    const c=JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(h.get('access_token').split('.')[1].replace(/-/g,'+').replace(/_/g,'/')),x=>x.charCodeAt(0))));
    poser({access_token:h.get('access_token'),refresh_token:h.get('refresh_token'),expires_in:+h.get('expires_in')||3600,user:{email:c.email}});garder(CLE_M,null);
  }catch(e){}
}else if(h.get('error')){history.replaceState(null,'',location.pathname);garder(CLE_M,null);if(!session)setTimeout(()=>{$('note').textContent='Ce lien a expiré. Redemande un code.';});}
ouvrir();
}
