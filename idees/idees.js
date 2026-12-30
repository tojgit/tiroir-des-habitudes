{
// Un numéro au hasard par navigateur : une gommette par papier, sans compte
let moi;try{moi=localStorage.getItem('idees-appareil');}catch(e){}
if(!/^[0-9a-f-]{36}$/.test(moi||'')){
  const o=crypto.getRandomValues(new Uint8Array(16));o[6]=o[6]&15|64;o[8]=o[8]&63|128;
  moi=[...o].map((x,i)=>([4,6,8,10].includes(i)?'-':'')+x.toString(16).padStart(2,'0')).join('');
  try{localStorage.setItem('idees-appareil',moi);}catch(e){}
}
const COUL=['#c8433a','#2a6f7c','#e9b44c','#3d5a45','#5b7083','#b8863a'],PAP=['#fffdf8','#f7e08e','#cfe3ef','#fffdf8','#d5e6cb','#f9d3c7'];
const calme=matchMedia('(prefers-reduced-motion:reduce)').matches,grain=id=>parseInt(id.slice(0,6),16);
let papiers=[],filtre='tous';
const appli=new URLSearchParams(location.search).get('appli'),puce=appli&&document.querySelector(`[name=a][value="${CSS.escape(appli)}"]`);
if(puce)puce.checked=true;
// Papier commencé sur l'accueil
try{const b=sessionStorage.getItem('idees-brouillon');sessionStorage.removeItem('idees-brouillon');if(b){$('texte').value=b;$('texte').focus({preventScroll:true});}}catch(e){}
const gom=(p,neuve)=>{const n=Math.min(p.g,24),k=grain(p.id);return Array.from({length:n},(_,i)=>`<i class="${(i*7+k)%4===0?'q':''}${neuve&&i===n-1?' neuve':''}" style="--g:${COUL[(i*5+k)%6]}"></i>`).join('');};
function tri(){
  $('tri').hidden=!(papiers.some(p=>p.a==='nouvelle')&&papiers.some(p=>p.a!=='nouvelle'));
  $('tri').innerHTML=[['tous','Tous'],['nouvelle','Nouvelles applis'],['existantes','Applis existantes']].map(([k,n])=>`<button data-f="${k}" aria-pressed="${k===filtre}">${n}</button>`).join('');
}
function tas(){
  $('tas').innerHTML=papiers.filter(p=>filtre==='tous'||(filtre==='nouvelle')===(p.a==='nouvelle')).map((p,i)=>{const k=grain(p.id);
    return `<article class="mot" data-id="${p.id}" style="--p:${PAP[(k+i)%6]};--r:${[-1.8,1.2,-.6,2,-1.3,.8,1.6][k%7]}deg;--x:${[-4,5,0,-6,4][k%5]}px">
  <p class="pour"${p.s?' style="padding-right:118px"':''}>${pour(p.a)}</p>${p.s?`<span class="tampon">${ech(p.s)}</span>`:''}
  <blockquote>${ech(p.t)}</blockquote>${p.n?`<p class="signe">${ech(p.n)}</p>`:''}
  <div class="gommettes" aria-hidden="true">${gom(p)}</div>
  <div class="pied-mot"><span class="nb">${gommettes(p.g)}</span><button class="aussi" aria-pressed="${p.moi}">Moi aussi</button></div></article>`;}).join('');
}
function compte(n){$('recu').textContent=n?`${n} papier${n>1?'s':''} plié${n>1?'s':''}, bientôt lu${n>1?'s':''}`:'';}
async function ouvrir(){
  try{const d=await rpc('lire',{p_appareil:moi});papiers=d.papiers;compte(d.attente);$('etat').hidden=true;tri();tas();}
  catch(e){$('etat').hidden=false;$('etat').innerHTML='Le tiroir est coincé : impossible de lire les papiers pour l’instant. <button class="mince" id="rejouer">Réessayer</button>';$('rejouer').onclick=ouvrir;}
}
async function coller(p,mettre){const avant=p.g;p.moi=mettre;p.g+=mettre?1:-1;
  try{p.g=await rpc('gommette',{p_papier:p.id,p_appareil:moi,p_mettre:mettre});return true;}catch(e){p.moi=!mettre;p.g=avant;return false;}}
$('tri').onclick=e=>{const b=e.target.closest('[data-f]');if(!b)return;filtre=b.dataset.f;tri();tas();};
$('tas').onclick=async e=>{const b=e.target.closest('.aussi');if(!b||b.disabled)return;const m=b.closest('.mot'),p=papiers.find(x=>x.id===m.dataset.id);
  const voir=neuve=>{b.setAttribute('aria-pressed',p.moi);m.querySelector('.gommettes').innerHTML=gom(p,neuve);m.querySelector('.nb').textContent=gommettes(p.g);};
  b.disabled=true;const c=coller(p,!p.moi);voir(p.moi);const ok=await c;b.disabled=false;voir(false);
  if(!ok)m.querySelector('.nb').textContent='Pas de réseau, réessayez';};
function fente(){const z=$('zone').getBoundingClientRect();$('fente').style.left=z.left-8+'px';$('fente').style.width=z.width+16+'px';}
addEventListener('resize',fente);
const erreur=t=>{$('err').textContent=t;$('err').hidden=!t;};
function merci(titre,texte,plier,papier=null){
  const z=$('zone');z.classList.add('vide');$('deja')?.remove();
  const fin=()=>{$('pli')?.remove();z.insertAdjacentHTML('beforeend',`<div class="merci" id="merci"><h2 tabindex="-1">${titre}</h2><p>${texte}</p><form class="suivre" id="suivre" novalidate><label for="mail">Votre e-mail, pour savoir ce que devient cette idée</label><div><input id="mail" type="email" autocomplete="email" maxlength="254" placeholder="Facultatif"><button class="plein">Suivre l’idée</button></div><p class="err" id="mail-err" role="alert" hidden></p><small>On vous écrit seulement quand elle avance. Désinscription en un clic.</small></form><button class="mince" id="encore">Écrire un autre papier</button></div>`);
    $('suivre').onsubmit=e=>{e.preventDefault();suivre(papier);};
    $('merci').querySelector('h2').focus({preventScroll:true});$('encore').onclick=()=>{$('merci').remove();z.classList.remove('vide');$('texte').value='';$('texte').focus();};};
  if(!plier)return fin();
  z.insertAdjacentHTML('beforeend','<div class="pliage" id="pli"><i class="b"></i><i class="a"></i></div>');setTimeout(fin,calme?50:1450);
}
async function suivre(papier){
  const b=$('suivre').querySelector('button'),dire=t=>{$('mail-err').textContent=t;$('mail-err').hidden=!t;},m=$('mail').value.trim();if(b.disabled)return;
  if(!/^\S+@\S+\.\S+$/.test(m)){dire('Cette adresse n’est pas complète.');$('mail').focus();return;}
  b.disabled=true;dire('');let r;
  try{r=await rpc('suivre',{p_email:m,p_papier:papier,p_appareil:moi});}catch(e){r='panne';}
  if(!$('suivre'))return;b.disabled=false;
  if(r==='ok'){$('suivre').innerHTML='<p tabindex="-1" id="parti"><b>Regardez vos e-mails.</b> Un clic sur le bouton du message, et vous suivez cette idée.</p>';$('parti').focus({preventScroll:true});}
  else dire(r==='adresse'?'Cette adresse n’a pas l’air juste.':r==='limite'?'Trop de demandes aujourd’hui. Réessayez demain.':'L’adresse n’est pas partie. Réessayez dans un instant.');
}
const bouton=$('form').querySelector('.plein');
async function envoyer(t,a,n){
  bouton.disabled=true;bouton.textContent='Envoi…';
  try{
    if(await rpc('glisser',{p_texte:t,p_appli:a,p_prenom:n,p_appareil:moi})==='limite'){$('deja')?.remove();erreur('Trois papiers par jour, c’est le maximum. Revenez demain !');}
    else{merci('Votre papier est dans le tiroir.','On le lit avant de le poser avec les autres. Revenez voir s’il a des gommettes.',true);rpc('lire',{p_appareil:moi}).then(d=>compte(d.attente),()=>{});}
  }catch(e){$('deja')?.remove();erreur('Le papier n’est pas parti. Vérifiez votre connexion, puis réessayez.');}
  bouton.disabled=false;bouton.textContent='Plier et glisser';
}
$('form').onsubmit=async e=>{e.preventDefault();if(bouton.disabled)return;
  const t=$('texte').value.trim(),a=document.querySelector('[name=a]:checked').value,n=$('prenom').value.trim();
  $('deja')?.remove();erreur('');
  if(t.length<4){erreur('Écrivez quelques mots avant de plier le papier.');$('texte').focus();return;}
  bouton.disabled=true;let d;
  try{const id=await rpc('proche',{p_texte:t,p_appli:a});d=papiers.find(p=>p.id===id&&!p.moi);}catch(x){}
  bouton.disabled=false;
  if(!d)return envoyer(t,a,n);
  $('form').insertAdjacentHTML('beforeend',`<div class="deja" id="deja" role="group" aria-label="Papier déjà écrit"><h2 tabindex="-1">Quelqu’un l’a déjà écrit</h2><blockquote>${ech(d.t)}</blockquote><p>${gommettes(d.g)}</p><div><button type="button" class="plein" id="colle">Coller ma gommette</button><button type="button" class="vide-b" id="meme">Glisser le mien</button></div></div>`);
  $('deja').querySelector('h2').focus({preventScroll:true});$('deja').scrollIntoView({block:'nearest'});
  $('meme').onclick=()=>{$('meme').disabled=true;envoyer(t,a,n);};
  $('colle').onclick=async()=>{$('colle').disabled=true;const ok=await coller(d,true);tas();
    if(ok)merci('Votre gommette est collée.',d.g>1?`Vous êtes ${d.g} à le dire. Plus un papier en a, plus il passe devant.`:'C’est la première. Plus un papier en a, plus il passe devant.',false,d.id);
    else{$('deja').remove();erreur('La gommette n’a pas collé. Vérifiez votre connexion, puis réessayez.');}};
};
$('texte').oninput=()=>erreur('');
fente();document.fonts?.ready.then(fente);ouvrir();
}
