// Compte, groupes et rappels. Chargé avant appli.js : ici, seulement des fonctions, appelées une fois l'appli prête.
//
// Synchronisation : l'appli travaille toujours sur sa liste locale (S). BASE est le dernier état reçu du compte.
// Ce qui a changé ici = la différence entre BASE et S ; le serveur (cq_sync) rejoue ces changements et renvoie l'état
// complet, sur lequel on remet ce qui a bougé pendant l'échange. Sans réseau, la différence attend le prochain passage.
const SB_URL='https://hixtbrwowdwakgfgfudy.supabase.co',SB_CLE='sb_publishable_KYvGRMUD-PLFOS8tV37jYw_qSRP4pxc';
const VAPID='BEB_OrcGKrVi-AEkNM_HxeMoSYbtc5SvoMLRtUqj9J_dzwb8mE5Je0iMDYfxA-G3-b_DYKw3Qe42tWLoKYCWWvA';
const CLE_BASE='cetaitQuand.base',CLE_CODE='cetaitQuand.code',CLE_INVITE='cetaitQuand.invitation',CLE_ENVOYE='cetaitQuand.rappels';
const lireJ=k=>{try{return JSON.parse(localStorage.getItem(k))}catch{return null}},ecrireJ=(k,v)=>{try{v==null?localStorage.removeItem(k):localStorage.setItem(k,JSON.stringify(v))}catch{}};
const vide=()=>({nom:'',but:'',g:[],c:[],b:[]});

/* ---------- Différence et application ---------- */
const memeListe=(a,b)=>a.length===b.length&&a.every((x,i)=>x===b[i]);
function difference(A,B,moi=B.u||''){
  const ops=[],ga=new Map(A.g.map(g=>[g.id,g])),gb=new Set(B.g.map(g=>g.id)),ca=new Map(A.c.map(c=>[c.id,c])),cb=new Set(B.c.map(c=>c.id)),ba=new Map(A.b.map(b=>[b.i,b])),bb=new Set(B.b.map(b=>b.i));
  if((A.nom||'')!==(B.nom||''))ops.push({t:'nom',nom:B.nom||''});
  if(A.but!==B.but)ops.push({t:'but',g:'',but:B.but});
  for(const g of B.g)if(ga.has(g.id)&&ga.get(g.id).but!==g.but)ops.push({t:'but',g:g.id,but:g.but});
  for(const c of B.c){const a=ca.get(c.id),du=dateDue(c);
    if(!a||a.g!==c.g||a.nom!==c.nom||a.d!==c.d||a.env!==c.env||!memeListe(a.sais,c.sais))ops.push({t:'chose',id:c.id,g:c.g,nom:c.nom,d:c.d,env:c.env,sais:c.sais});
    for(const j of c.f){const q=c.q[j]||moi;
      if(!a?.f.includes(j))ops.push({t:'fois',c:c.id,j,q,n:1,du});else if(c.g&&(a.q[j]||moi)!==q)ops.push({t:'fois',c:c.id,j,q,du});
      if(moi&&c.m[j]?.includes(moi)&&!a?.m[j]?.includes(moi))ops.push({t:'merci',c:c.id,j})}
    if(a)for(const j of a.f)if(!c.f.includes(j))ops.push({t:'ote',c:c.id,j,du})}
  for(const c of A.c)if(!cb.has(c.id)&&(!c.g||gb.has(c.g)))ops.push({t:'suppr',id:c.id});
  for(const b of B.b)if(!ba.has(b.i)||b.g&&(ba.get(b.i).q||moi)!==(b.q||moi))ops.push({t:'bulle',i:b.i,g:b.g,k:b.k,q:b.q});
  for(const b of A.b)if(!bb.has(b.i)&&(!b.g||gb.has(b.g)))ops.push({t:'otebulle',i:b.i});
  return ops}
function appliquer(E,ops,moi=E.u||''){
  for(const o of ops){const c=o.c&&E.c.find(c=>c.id===o.c);
    if(o.t==='nom')E.nom=o.nom;
    else if(o.t==='but'){if(!o.g)E.but=o.but;else{const g=E.g.find(g=>g.id===o.g);if(g)g.but=o.but}}
    else if(o.t==='chose'){if(o.g&&!E.g.some(g=>g.id===o.g))continue;const x=E.c.find(c=>c.id===o.id),n={id:o.id,g:o.g,nom:o.nom,d:o.d,env:o.env,sais:[...o.sais]};if(x){if(!o.g)x.q={},x.m={};Object.assign(x,n)}else E.c.push({...n,f:[],q:{},m:{}})}
    else if(o.t==='suppr')E.c=E.c.filter(c=>c.id!==o.id);
    else if(o.t==='fois'&&c){if(!c.f.includes(o.j))c.f=[...c.f,o.j].sort();else if(o.n)continue;if(c.g&&o.q)c.q[o.j]=o.q}
    else if(o.t==='ote'&&c){c.f=c.f.filter(j=>j!==o.j);delete c.q[o.j];delete c.m[o.j]}
    else if(o.t==='merci'&&c&&c.f.includes(o.j)){const l=c.m[o.j]??=[];if(!l.includes(moi))l.push(moi)}
    else if(o.t==='bulle'){if((!o.g||E.g.some(g=>g.id===o.g))&&!E.b.some(b=>b.i===o.i))E.b.push({i:o.i,g:o.g,k:o.k,q:o.q||moi});else{const b=E.b.find(b=>b.i===o.i);if(b?.g&&o.q)b.q=o.q}}
    else if(o.t==='otebulle')E.b=E.b.filter(b=>b.i!==o.i)}
  return E}
/* « Annuler » défait seulement ce qui vient d'être fait : ce qu'un autre membre a ajouté entre-temps reste */
const annulable=avant=>{const ops=difference(S,JSON.parse(avant));return()=>{appliquer(S,ops);garder();tout()}};

/* ---------- Connexion ---------- */
let sb=null,compteSB=null,essaiSB=0;
async function client(){
  if(sb)return sb;
  // Le navigateur garde en mémoire un chargement raté : on change d'adresse pour réessayer
  try{const m=await import(new URL('vendor/supabase.js'+(essaiSB?'?essai='+essaiSB:''),document.baseURI).href);sb??=m.createClient(SB_URL,SB_CLE)}catch(e){essaiSB++;throw e}
  sb.auth.onAuthStateChange((e,s)=>{if(e==='SIGNED_OUT'&&!s)compteSB=null});return sb}
const appel=async(f,p)=>{const{data,error}=await(await client()).rpc(f,p);if(error)throw error;return data};
function erreurCompte(e){const c=e?.code||'',m=e?.message||'';
  if(c==='otp_expired')return"Ce code n'est pas le bon, ou il a expiré";
  if(/rate_limit/.test(c)||e?.status===429)return'Trop de demandes : attends une minute, puis réessaie';
  if(c==='email_address_invalid'||c==='validation_failed')return"Cette adresse e-mail n'est pas valide";
  if(/code inconnu/.test(m))return'Aucun groupe avec ce code';
  if(/groupe complet/.test(m))return'Ce groupe est complet';
  if(/trop de groupes/.test(m))return'Tu es déjà dans 20 groupes';
  return navigator.onLine?'Ça n\u2019a pas marché, réessaie dans un instant':"Pas de réseau pour l'instant"}
async function demarrerCompte(){
  const lien=/access_token=|error_description=/.test(location.hash)||params.has('token_hash');
  if(params.has('groupe'))ecrireJ(CLE_INVITE,params.get('groupe').slice(0,20));
  if(!lien&&location.search)history.replaceState(null,'',location.pathname);
  if(S.u||lien){try{const c=await client();if(params.has('token_hash'))await c.auth.verifyOtp({token_hash:params.get('token_hash'),type:params.get('type')||'email'});
      const{data}=await c.auth.getSession();if(lien)history.replaceState(null,'',location.pathname);if(data.session)await entrerCompte(data.session.user)}catch{}
    if(ouverte($('#p-compte'))&&!F)reglages()}
  if(lireJ(CLE_INVITE)&&!veutInstaller)inviter()}
/* Première fois avec ce compte sur cet appareil : la liste locale le rejoint. Une chose du même nom déjà dans le compte n'est pas doublée. */
async function entrerCompte(u){
  compteSB=u;
  if(S.u!==u.id){
    const N=depuis(await appel('cq_sync',{p_ops:[]}),u.id);
    if(S.u){Object.assign(S,vide());ecrireJ(CLE_ENVOYE,null)}
    const ids=new Map;for(const c of S.c){const n=N.c.find(n=>!n.g&&plat(n.nom)===plat(c.nom)&&![...ids.values()].includes(n.id));if(n){ids.set(c.id,n.id);c.id=n.id}}
    S.b.forEach(b=>{const[i,j]=b.i.split(':');if(ids.has(i))b.i=ids.get(i)+':'+j});S.nr=S.nr.map(i=>ids.get(i)||i);
    const local=S.c.filter(c=>!c.g),bulles=S.b.filter(b=>!b.g),but=S.but;S.u=u.id;
    for(const n of N.c)if(!local.some(c=>c.id===n.id))local.push(structuredClone(n));else{const c=local.find(c=>c.id===n.id);Object.assign(c,{nom:n.nom,d:n.d,env:n.env||c.env,sais:n.sais,f:[...new Set([...c.f,...n.f])].sort()})}
    Object.assign(S,{nom:N.nom,g:structuredClone(N.g),c:local,b:[...structuredClone(N.b),...bulles.filter(b=>!N.b.some(n=>n.i===b.i))],but:N.but||but});
    poserBase(N);garder();tout()}
  await synchro()}
const lireBase=()=>{const b=lireJ(CLE_BASE);return b?.u===S.u?b:{...vide(),u:S.u}};
const poserBase=N=>ecrireJ(CLE_BASE,{u:S.u,nom:N.nom,but:N.but,g:N.g,c:N.c,b:N.b});
function depuis(r,moi){return{u:moi,nom:r.nom,but:r.but,refus:r.refus,g:r.g.map(g=>({id:g.id,nom:g.nom,but:g.but,code:g.code,m:g.m||[]})),
  c:r.c.map(c=>{const q={},m={};if(c.g)c.f.forEach(([j,p,l])=>{q[j]=p||'?';if(l.length)m[j]=l});return{id:c.id,g:c.g,nom:c.nom,d:D[c.d]?c.d:'etoile',env:c.env,sais:c.sais,f:c.f.map(f=>f[0]),q,m}}),
  b:r.b.map(([i,g,k,q])=>({i,g,k,q:q||'?'}))}}

/* ---------- Synchro ---------- */
let enCours=null,encore=false,minuterieSynchro,doigtPose=false;
addEventListener('pointerdown',()=>doigtPose=true,true);for(const e of['pointerup','pointercancel'])addEventListener(e,()=>doigtPose=false,true);
const synchroBientot=(d=900)=>{if(!S.u||!compteSB)return;clearTimeout(minuterieSynchro);minuterieSynchro=setTimeout(synchro,d)};
function synchro(){
  if(!compteSB||S.u!==compteSB.id)return Promise.resolve(false);
  if(enCours){encore=true;return enCours}
  clearTimeout(minuterieSynchro);
  return enCours=(async()=>{try{
      const envoi=JSON.parse(JSON.stringify(S)),ops=difference(lireBase(),envoi);let r,refus=0,i=0;
      do{r=await appel('cq_sync',{p_ops:ops.slice(i,i+1500)});refus+=r.refus;i+=1500}while(i<ops.length);
      if(!compteSB||S.u!==envoi.u)return false;
      while(doigtPose)await new Promise(f=>setTimeout(f,120));
      recevoir(depuis(r,S.u),envoi);if(refus)message("Un changement n'a pas pu être enregistré");return true
    }catch{return false}finally{enCours=null;if(encore){encore=false;synchroBientot(300)}}})()}
function recevoir(N,envoi){
  poserBase(N);const E=appliquer(structuredClone(N),difference(envoi,S)),avant=JSON.stringify([S.nom,S.but,S.g,S.c,S.b]);
  const nouveaux=[];for(const c of E.c)for(const[j,l]of Object.entries(c.m)){if(c.q[j]!==S.u)continue;const v=trouve(c.id)?.m[j]||[];l.filter(q=>!v.includes(q)).forEach(q=>nouveaux.push([q,c]))}
  const bocaux=E.g.find(g=>pleins(E.b,g.id)>pleins(S.b,g.id)&&S.g.some(x=>x.id===g.id));
  // Les fiches ouvertes gardent la main sur leur chose : on met à jour l'objet, on ne le remplace pas
  Object.assign(S,{nom:E.nom,but:E.but,g:E.g,b:E.b,c:E.c.map(n=>{const a=trouve(n.id);return a?Object.assign(a,n):n})});
  if(avant===JSON.stringify([S.nom,S.but,S.g,S.c,S.b]))return;
  garder(false);tout();
  if(nouveaux.length)message(`${nomDe(nouveaux[0][0])} te dit merci : ${nouveaux[0][1].nom}${nouveaux.length>1?` et ${nouveaux.length-1} autre${nouveaux.length>2?'s':''}`:''}`);
  else if(bocaux&&!ouverte($('#fete')))message(`Bocal plein pour ${bocaux.nom} : ${bocaux.but||'à vous de choisir la récompense'} !`)}
addEventListener('online',()=>{if(S.u&&!compteSB)demarrerCompte();else synchroBientot(200);envoyerRappels()});
document.addEventListener('visibilitychange',()=>{if(!document.hidden)synchroBientot(200)});
setInterval(()=>{if(!document.hidden&&S.g.length&&navigator.onLine)synchro()},60000);

/* ---------- Les personnes ---------- */
const groupe=id=>S.g.find(g=>g.id===id),espaces=()=>[['','Perso'],...S.g.map(g=>[g.id,g.nom])];
const nomDe=q=>!q||q===S.u?'Toi':S.g.flatMap(g=>g.m).find(m=>m.id===q)?.nom||"Quelqu'un";
const parQui=q=>!q||q===S.u?'par toi':'par '+nomDe(q).replace("Quelqu'un","quelqu'un");
const TEINTES=['#b8456a','#25707f','#7a5bb0','#b0632a','#3f7a4c','#8a4a86'];
const pastille=q=>`<span class="av${!q||q===S.u?' moi':''}" ${!q||q===S.u?'':`style="background:${TEINTES[graine(q)%6]}"`} aria-hidden="true">${esc((!q||q===S.u?S.nom||'Toi':nomDe(q))[0].toUpperCase())}</span>`;
const bulles=g=>S.b.filter(b=>b.g===g),pleins=(l,g)=>Math.floor(l.filter(b=>b.g===g).length/PLEIN),auBocal=g=>bulles(g).slice(pleins(S.b,g)*PLEIN);

/* ---------- Écrans du compte ---------- */
const COMPTE=()=>compteSB?`<div class="bloc"><button class="ligne" id="monnom">${pastille()}<span style="flex:1"><b>${esc(S.nom||'Ton prénom')}</b><br><small>${esc(compteSB.email||'')}</small></span><small>Modifier</small></button></div>
  <p class="lab">Mes groupes</p>${S.g.map(g=>`<button class="bloc grp" data-g="${esc(g.id)}"><span><h3>${esc(g.nom)}</h3><small>Bocal : ${auBocal(g.id).length} sur ${PLEIN}</small></span><span class="avs">${g.m.slice(0,4).map(m=>pastille(m.id)).join('')}</span></button>`).join('')||'<p class="doux" style="margin:0 0 10px">Famille, amis, colocation : crée un groupe, ou entre le code qu\'on t\'a donné.</p>'}
  <div class="deux"><button class="gros" id="creerg">Créer un groupe</button><button class="gros creux" id="rejg">J'ai un code</button></div>`
 :`<div class="bloc"><h3>${S.u?'Tu es déconnecté':'Compte et groupes'}</h3><p>${S.u?"Reconnecte-toi pour retrouver tes groupes. Tes changements partiront à ce moment-là.":"Retrouve ta liste sur tes autres appareils, et partage des choses en famille ou entre amis. Gratuit, sans mot de passe."}</p><button class="gros" id="conn" style="margin-top:12px">Me connecter</button></div>`;
const COMPTE_BAS=()=>compteSB?'<button class="clair" id="deco" style="margin-top:14px">Me déconnecter</button><button class="clair" id="effacer">Supprimer mon compte</button>':'';
function brancherCompte(p){
  if(!compteSB){$('#conn').onclick=()=>connexion();return}
  $('#monnom').onclick=()=>demanderNom();$$('[data-g]',p).forEach(b=>b.onclick=()=>feuilleGroupe(b.dataset.g));
  $('#creerg').onclick=()=>avecNom(()=>nommer('Nouveau groupe','Son nom','Famille, colocation…','Créer',async n=>{try{const id=await appel('cq_groupe_creer',{p_nom:n});await synchro();if(groupe(id))feuilleGroupe(id)}catch(e){message(erreurCompte(e))}}));
  $('#rejg').onclick=()=>avecNom(()=>nommer('Rejoindre un groupe',"Le code qu'on t'a donné",'ABCD-2345','Rejoindre',rejoindre));
  $('#deco').onclick=deconnecter;$('#effacer').onclick=()=>{feuille(`<h2>Supprimer ton compte ?</h2><p style="margin:0 0 16px">C'est le même compte pour toutes les applis du Tiroir : Séances, Fléchettes et Score de jeux perdront aussi ce qu'elles ont enregistré en ligne. Tes choses perso restent sur cet appareil. C'est définitif.</p><button class="gros" id="non">Garder mon compte</button><button class="clair" id="okx">Supprimer définitivement</button>`);$('#non').onclick=fermer;
    $('#okx').onclick=async()=>{$('#okx').disabled=true;try{await appel('delete_my_account');fermer();await oublierCompte(true);message('Compte supprimé')}catch(e){fermer();message(erreurCompte(e))}}}}
const demanderNom=(suite)=>nommer('Ton prénom','Les membres de tes groupes le verront','Camille','Enregistrer',n=>{S.nom=n.slice(0,24);garder();if(ouverte($('#p-compte')))reglages();suite?.()},S.nom);
const avecNom=suite=>S.nom?suite():demanderNom(()=>setTimeout(suite,280));
async function rejoindre(code){
  try{const id=await appel('cq_groupe_rejoindre',{p_code:code});ecrireJ(CLE_INVITE,null);await synchro();const g=groupe(id);if(g){filtre=id;page('accueil');message(`Te voilà dans ${g.nom}`)}}catch(e){if(/code inconnu/.test(e?.message))ecrireJ(CLE_INVITE,null);message(erreurCompte(e))}}
/* Arrivée par un lien d'invitation */
function inviter(){const code=lireJ(CLE_INVITE);if(!code)return;
  feuille(`<h2>On t'invite dans un groupe</h2><p style="margin:0 0 16px">${compteSB?'Tu verras les choses du groupe, et ses membres verront ton prénom.':"Il te faut d'abord un compte : une adresse e-mail suffit, sans mot de passe."}</p><button class="gros" id="okg">${compteSB?'Rejoindre':'Me connecter'}</button><button class="clair" id="non">Non merci</button>`);
  $('#non').onclick=()=>{ecrireJ(CLE_INVITE,null);fermer()};$('#okg').onclick=()=>{fermer();setTimeout(()=>compteSB?avecNom(()=>rejoindre(code)):connexion(),280)}}
async function connexion(){
  feuille('<h2>Me connecter</h2><p class="doux">Un instant…</p>');let session=null;
  try{session=(await(await client()).auth.getSession()).data.session}catch{fermer();message(erreurCompte());return}
  if(!ouverte($('#voile')))return;
  const attendu=lireJ(CLE_CODE);
  // « Où je l'ai mis ? » partage la même adresse : si un compte y est déjà ouvert, un appui suffit
  if(session){feuille(`<h2>Me connecter</h2><button class="gros" id="okc">Continuer avec ${esc(session.user.email)}</button><button class="clair" id="autrec">Utiliser une autre adresse</button>`);$('#okc').onclick=()=>finir(session.user);$('#autrec').onclick=async()=>{await sb.auth.signOut({scope:'local'}).catch(()=>{});demanderMail()};return}
  if(attendu&&Date.now()-attendu.t<36e5)demanderCode(attendu.mail);else demanderMail()}
function demanderMail(){
  feuille(`<h2>Me connecter</h2><label for="mail" style="margin-top:0">Ton adresse e-mail</label><input class="ch" type="email" id="mail" autocomplete="email" inputmode="email" placeholder="camille@exemple.fr"><p class="doux">Tu recevras un code. Si tu as déjà un compte dans Séances, Fléchettes ou Score de jeux, c'est le même.</p><p class="faute" id="faute" role="alert"></p><button class="gros" id="okm">Recevoir le code</button>`);
  const i=$('#mail'),b=$('#okm');setTimeout(()=>i.focus({preventScroll:true}),200);
  const go=async()=>{const mail=i.value.trim();if(!/^\S+@\S+\.\S+$/.test(mail)){$('#faute').textContent='Vérifie cette adresse';return i.focus()}b.disabled=true;$('#faute').textContent='';
    try{const{error}=await sb.auth.signInWithOtp({email:mail,options:{emailRedirectTo:location.origin+location.pathname}});if(error)throw error;ecrireJ(CLE_CODE,{mail,t:Date.now()});demanderCode(mail)}catch(e){b.disabled=false;$('#faute').textContent=erreurCompte(e)}};
  b.onclick=go;i.onkeydown=e=>{if(e.key==='Enter')go()}}
function demanderCode(mail){
  feuille(`<h2>Regarde tes e-mails</h2><p style="margin:0 0 6px">Un code vient d'être envoyé à <b>${esc(mail)}</b>. Pense à regarder dans les indésirables.</p><label for="code">Recopie le code ici</label><input class="ch code" type="text" id="code" inputmode="numeric" autocomplete="one-time-code" maxlength="10"><p class="faute" id="faute" role="alert"></p><button class="gros" id="okv">Valider</button><button class="clair" id="autrem">Changer d'adresse ou renvoyer</button>`);
  const i=$('#code'),b=$('#okv');setTimeout(()=>i.focus({preventScroll:true}),200);$('#autrem').onclick=()=>{ecrireJ(CLE_CODE,null);demanderMail()};
  const go=async()=>{const token=i.value.replace(/\D/g,'');if(token.length<6)return i.focus();b.disabled=true;$('#faute').textContent='';
    try{const{data,error}=await sb.auth.verifyOtp({email:mail,token,type:'email'});if(error)throw error;await finir(data.user||data.session.user)}catch(e){if($('#okv'))b.disabled=false;if($('#faute'))$('#faute').textContent=erreurCompte(e);else message(erreurCompte(e))}};
  b.onclick=go;i.onkeydown=e=>{if(e.key==='Enter')go()}}
async function finir(u){ecrireJ(CLE_CODE,null);await entrerCompte(u);fermer();if(ouverte($('#p-compte')))reglages();message('Te voilà connecté');
  setTimeout(()=>lireJ(CLE_INVITE)?inviter():!S.nom&&demanderNom(),450)}
async function deconnecter(){await synchro();const reste=difference(lireBase(),S).length;
  const go=async()=>{try{await sb.auth.signOut({scope:'local'})}catch{}await oublierCompte(false);message('Te voilà déconnecté')};
  if(!reste)return go();
  feuille(`<h2>Me déconnecter ?</h2><p style="margin:0 0 16px">Tes derniers changements ne sont pas encore partis, faute de réseau. Ceux de tes groupes seraient perdus.</p><button class="gros" id="non">Rester connecté</button><button class="clair" id="okd">Me déconnecter quand même</button>`);$('#non').onclick=fermer;$('#okd').onclick=()=>{fermer();go()}}
/* Les choses des groupes quittent l'appareil, les choses perso y restent */
async function oublierCompte(supprime){
  if(supprime)await sb?.auth.signOut({scope:'local'}).catch(()=>{});
  const base=lireBase(),perso=E=>{E.c=E.c.filter(c=>!c.g);E.b=E.b.filter(b=>!b.g);E.g=[]};
  compteSB=null;perso(S);if(supprime){S.u='';S.nom='';ecrireJ(CLE_BASE,null)}else{perso(base);ecrireJ(CLE_BASE,base)}
  filtre='tout';garder();tout()}
const joli=c=>c.slice(0,4)+'-'+c.slice(4);
function feuilleGroupe(id){const g=groupe(id);if(!g)return;const l=auBocal(id);
  feuille(`<h2>${esc(g.nom)}</h2>${g.m.map(m=>`<div class="ligne">${pastille(m.id)}<span style="flex:1">${m.id===S.u?'Toi':esc(m.nom||"Quelqu'un")}</span><small>${l.filter(b=>b.q===m.id).length} dans le bocal</small></div>`).join('')}
  <div class="bloc"><h3>Inviter quelqu'un</h3><p>Avec ce code, on voit et on change tout ce qui est dans ce groupe. Donne-le seulement à ses membres.</p><p class="codeg">${esc(joli(g.code))}</p><button class="gros" id="partager">Envoyer l'invitation</button></div>
  <div class="deux" style="margin-top:8px"><button class="clair" id="renom">Renommer</button><button class="clair" id="quit">Quitter le groupe</button></div><button class="gros creux" id="non">Fermer</button>`);
  $('#non').onclick=fermer;
  $('#partager').onclick=async()=>{const url=`${location.origin}${location.pathname}?groupe=${g.code}`,text=`Rejoins « ${g.nom} » dans C'était quand ? Code : ${joli(g.code)}`;
    try{if(navigator.share)await navigator.share({text,url});else{await navigator.clipboard.writeText(`${text}\n${url}`);message('Invitation copiée')}}catch(e){if(e.name!=='AbortError')message(`Le code du groupe : ${joli(g.code)}`)}};
  $('#renom').onclick=()=>nommer('Renommer le groupe','Son nom','Famille','Enregistrer',async n=>{try{await appel('cq_groupe_nommer',{p_groupe:id,p_nom:n});await synchro();if(ouverte($('#p-compte')))reglages()}catch(e){message(erreurCompte(e))}},g.nom);
  $('#quit').onclick=()=>{const seul=g.m.length<2,n=S.c.filter(c=>c.g===id).length;feuille(`<h2>Quitter ${esc(g.nom)} ?</h2><p style="margin:0 0 16px">${seul?(n?`Tu es seul dans ce groupe : il disparaîtra, avec ${n>1?`ses ${n} choses`:'sa chose'}.`:'Tu es seul dans ce groupe : il disparaîtra.'):"Ses choses quitteront ta liste et resteront chez les autres membres. Le code du groupe changera."}</p><button class="gros" id="non">Rester</button><button class="clair" id="okq">Quitter</button>`);$('#non').onclick=fermer;
    $('#okq').onclick=async()=>{$('#okq').disabled=true;try{await synchro();await appel('cq_groupe_quitter',{p_groupe:id});fermer();filtre='tout';await synchro();message(`Tu as quitté ${g.nom}`)}catch(e){fermer();message(erreurCompte(e))}}}}

/* ---------- Rappels doux ---------- */
/* Le jour où la chose dépasse son rythme ; hors saison, le premier jour de sa saison */
function dateDue(c){const r=rythme(c);if(!r||!c.f.length)return null;const d=lire(der(c));d.setDate(d.getDate()+r);if(c.sais.length){let n=0;if(d<jour0()&&!enSaison(c))d.setTime(+jour0());while(!c.sais.includes(saisonDe(d.getMonth()))&&n++<12){d.setDate(1);d.setMonth(d.getMonth()+1)}}return cle(d)}
const rappelable=c=>S.rap&&!S.nr.includes(c.id);
const pushPossible=()=>'serviceWorker'in navigator&&'PushManager'in window&&'Notification'in window;
const appelRappels=async corps=>{const r=await fetch(SB_URL+'/functions/v1/cetait-quand-rappels',{method:'POST',headers:{'Content-Type':'application/json',apikey:SB_CLE},body:JSON.stringify(corps)}),j=await r.json().catch(()=>({}));if(!r.ok)throw new Error(j.erreur||r.status);return j};
const octets=s=>Uint8Array.from(atob((s+'='.repeat((4-s.length%4)%4)).replace(/-/g,'+').replace(/_/g,'/')),c=>c.charCodeAt(0));
async function abonnement(creer){const reg=await navigator.serviceWorker.ready;return await reg.pushManager.getSubscription()||(creer?reg.pushManager.subscribe({userVisibleOnly:true,applicationServerKey:octets(VAPID)}):null)}
/* Le serveur reçoit des dates et des numéros, jamais les noms : c'est le téléphone qui écrit le texte du rappel (sw.js) */
async function memoNoms(){try{await(await caches.open('cetait-quand-etat')).put('choses',new Response(JSON.stringify(Object.fromEntries(S.c.map(c=>[c.id,{nom:c.nom,der:c.f.length?der(c):'',r:rythme(c),sait:appris(c)}])))))}catch{}}
let minuterieRappels;
const rappelsBientot=()=>{if(!S.rap)return;clearTimeout(minuterieRappels);minuterieRappels=setTimeout(envoyerRappels,1500)};
async function envoyerRappels(force){
  if(!S.rap||!pushPossible())return;clearTimeout(minuterieRappels);await memoNoms();
  try{const sub=await abonnement(Notification.permission==='granted');if(!sub)return;
    const dus=S.c.filter(rappelable).map(c=>({i:c.id,le:dateDue(c)})).filter(x=>x.le).slice(0,500),corps={action:'enregistrer',sub:sub.toJSON(),minute:S.min,tz:Intl.DateTimeFormat().resolvedOptions().timeZone||'Europe/Paris',dus},v=JSON.stringify(corps);
    if(force!==true&&lireJ(CLE_ENVOYE)===v)return;await appelRappels(corps);ecrireJ(CLE_ENVOYE,v)}catch(e){if(force===true)throw e}}
async function activerRappels(){
  if(IOS&&!installee()){message("Sur iPhone, installe d'abord l'appli sur l'écran d'accueil");return false}
  if(!pushPossible()){message('Ce navigateur ne sait pas envoyer de rappels, essaie avec Chrome');return false}
  if((Notification.permission==='granted'?'granted':await Notification.requestPermission())!=='granted'){message("Les notifications sont bloquées : autorise-les dans les réglages du téléphone");return false}
  S.rap=true;
  try{await abonnement(true);await envoyerRappels(true);garder();return true}
  catch(e){S.rap=false;garder();message(e?.name==='AbortError'||/push service/i.test(e?.message)?'Ce navigateur ne sait pas recevoir de rappels, essaie avec Chrome':"Les rappels n'ont pas pu être activés, réessaie avec du réseau");return false}}
async function couperRappels(){S.rap=false;garder();ecrireJ(CLE_ENVOYE,null);try{const sub=await abonnement(false);if(sub){await sub.unsubscribe();await appelRappels({action:'supprimer',endpoint:sub.endpoint})}}catch{}}
const heure=m=>String(Math.floor(m/60)).padStart(2,'0')+':'+String(m%60).padStart(2,'0');
const RAPPELS=()=>`<div class="bloc">${interrupteur('rap','Rappels doux','Une seule notification par jour, et seulement si quelque chose dépasse ton rythme.',S.rap)}${S.rap?`<label for="heure" style="margin:12px 0 8px">À quelle heure</label><input class="ch" type="time" id="heure" value="${heure(S.min)}"><button class="clair" id="essai">M'envoyer un rappel d'essai</button>`:''}</div>`;
function brancherRappels(){
  $('#rap').onclick=async()=>{const b=$('#rap');b.disabled=true;if(S.rap)await couperRappels();else if(await activerRappels())message(`Rappels activés, vers ${heure(S.min).replace(':',' h ')}`);reglages()};
  if($('#heure'))$('#heure').onchange=e=>{const[h,m]=e.target.value.split(':').map(Number);if(!(h>=0))return;S.min=h*60+m;garder()};
  if($('#essai'))$('#essai').onclick=async()=>{const b=$('#essai');b.disabled=true;try{await envoyerRappels(true);const sub=await abonnement(false),r=await appelRappels({action:'essai',endpoint:sub?.endpoint});message(r.ok?"Rappel d'essai envoyé, il arrive dans quelques secondes":"Le rappel d'essai n'est pas parti, réessaie")}catch{message("Le rappel d'essai n'est pas parti, vérifie ta connexion")}b.disabled=false}}
