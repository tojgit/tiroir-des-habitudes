// C'était quand ? : tout se passe sur l'appareil, dans localStorage (clé « cetaitQuand.v1 »).
// À chaque nouvelle version : changer VERSION ici et CACHE dans sw.js.
const VERSION='1.1';
const $=s=>document.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt()+';');
const calme=matchMedia('(prefers-reduced-motion:reduce)').matches;
const H=document.documentElement,nuit=()=>H.dataset.nuit==='1';
const TAU=Math.PI*2;

/* [nom, dessin, rythme supposé en jours (0 : on ne sait pas), saisons] */
const IDEES=[['Draps','draps',14],['Brosse à dents','brosse',91],['Filtre de la hotte','hotte',30],['Détartrage','bouilloire',30],['Coiffeur','coiffeur',30],['Arroser les plantes','plantes',7],['Frigo','frigo',30],['Pression des pneus','pneus',30],['Dentiste','dentiste',365],['Serviettes','serviettes',7],['Aspirateur','aspirateur',7],['Vitres','vitres',91],['Four','four',91],['Vermifuge du chat','chat',0],['Appeler mamie','telephone',7],['Détecteur de fumée','fumee',0],['Retourner le matelas','matelas',182],['Tondre la pelouse','tondeuse',14,[0,1]],['Barbecue','barbecue',30,[1]],['Ramonage','cheminee',365,[2]]];
const RYTHMES=[['Je ne sais pas',0],['3 jours',3],['1 semaine',7],['2 semaines',14],['1 mois',30],['3 mois',91],['6 mois',182],['1 an',365]];
const SYN={draps:'lit linge literie couette housse',brosse:'dent brosse',hotte:'cuisine graisse filtre',bouilloire:'calcaire detartrer cafetiere cafe bouilloire',coiffeur:'cheveux coupe',plantes:'arrose eau fleurs',pneus:'voiture gonfler',dentiste:'dents detartrage controle',serviettes:'lave linge bain',aspirateur:'aspire sol poussiere',vitres:'fenetre carreaux',tondeuse:'tondu gazon herbe jardin',barbecue:'grille',cheminee:'ramone conduit feu',telephone:'appel telephone',fumee:'alarme pile',frigo:'refrigerateur'};

/* ---------- Le Carnet : un article par chose, montré seulement s'il est en ligne ---------- */
const CARNET={draps:'frequence-laver-draps',brosse:'quand-changer-brosse-a-dents',hotte:'nettoyer-filtre-hotte'};
let articles=[];
const lireCarnet=()=>fetch('../carnet/articles.json').then(r=>r.json()).then(l=>{if(Array.isArray(l))articles=l;if(ficheId)fiche(ficheId)}).catch(()=>{});
const articleDe=c=>S.carnet!==false&&articles.find(a=>a.slug===CARNET[c.d]);

/* ---------- Dates ---------- */
const jour0=(d=new Date())=>new Date(d.getFullYear(),d.getMonth(),d.getDate());
const cle=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const lire=s=>{const[a,m,j]=s.split('-').map(Number);return new Date(a,m-1,j)};
const moins=n=>{const d=jour0();d.setDate(d.getDate()-n);return cle(d)};
const ecart=(a,b)=>Math.round((lire(b)-lire(a))/864e5);
const age=s=>ecart(s,moins(0));
const fr=(s,o)=>lire(s).toLocaleDateString('fr-FR',o);
const long=s=>fr(s,{weekday:'long',day:'numeric',month:'long',...(lire(s).getFullYear()!==new Date().getFullYear()&&{year:'numeric'})});
const loin=s=>fr(s,{day:'numeric',month:'long'});
const court=s=>fr(s,{day:'numeric',month:'short',...(age(s)>300&&{year:'numeric'})});
const duree=n=>{if(n<60)return n+' jour'+(n>1?'s':'');const m=Math.round(n/30.44);if(m<24)return m+' mois';return Math.floor(n/365.25)+' ans'};
const dit=n=>n<=0?"Aujourd'hui":n===1?'Hier':duree(n);
const phrase=n=>n<=0?"c'était aujourd'hui":n===1?"c'était hier":'il y a '+duree(n);

/* ---------- Saisons ---------- */
const SAIS=['Printemps','Été','Automne','Hiver'],saisonDe=m=>m>=2&&m<=4?0:m>=5&&m<=7?1:m>=8&&m<=10?2:3;
const enSaison=c=>!c.sais?.length||c.sais.includes(saisonDe(new Date().getMonth()));
const debut=c=>{const d=jour0();d.setDate(1);for(let i=0;i<11;i++){const e=new Date(d);e.setMonth(e.getMonth()-1);if(!c.sais.includes(saisonDe(e.getMonth())))break;d.setMonth(d.getMonth()-1)}return cle(d)};
const reveil=c=>{const d=jour0();d.setDate(1);do d.setMonth(d.getMonth()+1);while(!c.sais.includes(saisonDe(d.getMonth())));return d.toLocaleDateString('fr-FR',{month:'long'})};

/* ---------- Données ---------- */
/* S : c = choses {id, nom, d dessin, env rythme supposé, sais saisons, f dates}, b = bulles du bocal, et = bocaux rangés, but = récompense */
const CLE='cetaitQuand.v1',PLEIN=20;
const JOUR=/^\d{4}-\d\d-\d\d$/;
const UUID=/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/;
/* c : les choses (g = groupe ou '', f = dates, q = qui l'a fait, m = qui a dit merci). b : les bulles, 20 par bocal.
   u, nom, g : le compte (compte.js). rap, min, nr : rappels de cet appareil, leur heure en minutes, les choses exclues. */
const neuf=()=>({v:2,vu:0,son:true,teinte:'',carnet:true,but:'',u:'',nom:'',g:[],b:[],c:[],rap:false,min:1110,nr:[]});
const texte=(t,n)=>typeof t==='string'?t.slice(0,n):'',objet=o=>o&&typeof o==='object'&&!Array.isArray(o)?o:{},liste=l=>Array.isArray(l)?l:[];
/* Une sauvegarde relue ou un ancien enregistrement (1.0) : on ne garde que ce qui a la bonne forme */
function propre(o){
  if(!o||!Array.isArray(o.c))return null;const ids=new Set,u=UUID.test(o.u)?o.u:'';
  const g=u?liste(o.g).filter(x=>x&&UUID.test(x.id)).map(x=>({id:x.id,nom:texte(x.nom,28),but:texte(x.but,28),code:texte(x.code,8),m:liste(x.m).filter(m=>m&&UUID.test(m.id)).map(m=>({id:m.id,nom:texte(m.nom,24)}))})):[],dans=i=>g.some(x=>x.id===i);
  const c=o.c.filter(x=>x&&typeof x.nom==='string'&&x.nom.trim()&&(!x.g||dans(x.g))).map(x=>{const id=UUID.test(x.id)&&!ids.has(x.id)?x.id:crypto.randomUUID(),gr=x.g||'',q={},m={};ids.add(id);
    const f=[...new Set(liste(x.f).filter(s=>JOUR.test(s)&&cle(lire(s))===s))].sort();
    if(gr)f.forEach(j=>{if(typeof objet(x.q)[j]==='string')q[j]=x.q[j];const l=liste(objet(x.m)[j]).filter(i=>UUID.test(i));if(l.length)m[j]=l});
    return{id,g:gr,nom:x.nom.trim().slice(0,32),d:D[x.d]?x.d:'etoile',env:+x.env>0?Math.min(3650,Math.round(+x.env)):0,sais:[...new Set(liste(x.sais).filter(n=>[0,1,2,3].includes(n)))],f,q,m}});
  // En 1.0, b ne contenait que le bocal en cours et et le nombre de bocaux pleins
  const vieux=liste(o.b).filter(n=>typeof n==='number'),kOk=k=>Number.isInteger(k)&&k>=0&&k<6;
  const b=o.v===2?liste(o.b).filter(x=>x&&typeof x.i==='string'&&x.i&&kOk(x.k)&&(!x.g||dans(x.g))).map(x=>({i:x.i.slice(0,60),g:x.g||'',k:x.k,q:texte(x.q,40)}))
    :[...Array.from({length:Math.min(100,Math.max(0,Math.floor(+o.et)||0))*PLEIN},(_,i)=>i%6),...vieux.filter(kOk).slice(0,PLEIN-1)].map(k=>({i:'v1:'+crypto.randomUUID(),g:'',k,q:''}));
  return{v:2,vu:o.vu?1:0,son:o.son!==false,teinte:['light','dark'].includes(o.teinte)?o.teinte:'',but:texte(o.but,28),carnet:o.carnet!==false,u,nom:texte(o.nom,24),g,b,c,
    rap:o.rap===true,min:Number.isInteger(o.min)&&o.min>=0&&o.min<1440?o.min:1110,nr:liste(o.nr).filter(i=>ids.has(i))}}
const charger=()=>{try{return propre(JSON.parse(localStorage.getItem(CLE)))}catch{return null}};
let S=charger()||neuf(),alerte=false;
/* envoi = false : ce qui vient d'être enregistré arrive du compte, inutile de l'y renvoyer */
const garder=(envoi=true)=>{try{localStorage.setItem(CLE,JSON.stringify(S))}catch{if(!alerte){alerte=true;setTimeout(()=>message("Ce navigateur refuse d'enregistrer : tes dates seront perdues à la fermeture"),1500)}}if(envoi)synchroBientot();rappelsBientot()};
const der=c=>c.f[c.f.length-1];
/* Le rythme : médiane des 5 derniers écarts dès 3 dates ; avant, celui que la personne a indiqué */
const appris=c=>c.f.length>=3;
const rythme=c=>{if(!appris(c))return c.env||0;const e=c.f.slice(-6).map((x,i,a)=>i?ecart(a[i-1],x):0).slice(1).sort((a,b)=>a-b),m=e.length>>1;return Math.max(1,Math.round(e.length%2?e[m]:(e[m-1]+e[m])/2))};
const part=c=>{if(!enSaison(c))return 0;if(!c.f.length)return .75;const r=rythme(c),a=age(der(c)),p=r?a/r:Math.min(.6,a/300);return c.sais?.length&&der(c)<debut(c)?Math.max(p,1.05):p};
const trouve=id=>S.c.find(c=>c.id===id);

/* ---------- La poussière et l'éponge ---------- */
const rnd=g=>{let s=g*7919+11;return()=>(s=(s*16807)%2147483647)/2147483647};
const EP='<rect x="2" y="4" width="58" height="36" rx="11" fill="#ee8ca4"/><path d="M2 26H60V29A11 11 0 0 1 49 40H13A11 11 0 0 1 2 29Z" fill="#c95f7b"/><g fill="#d9758f"><circle cx="16" cy="14" r="3"/><circle cx="30" cy="19" r="2"/><circle cx="42" cy="12" r="3.500"/><circle cx="52" cy="20" r="2"/></g>';
const STYLE={geste:"Essuie une vignette du doigt quand c'est fait.",coup:"coup@ d'éponge",bravo:['Ça brille.','Et une de moins.','Nickel.'],
 outil:EP,logo:'<rect width="48" height="48" rx="13" fill="#c9c2b4"/><path d="M0 31C14 35 30 27 48 9V35a13 13 0 0 1-13 13H13A13 13 0 0 1 0 35Z" fill="#2c4fb3"/><g transform="rotate(-38 32 19)"><rect x="19" y="11" width="25" height="16" rx="5" fill="#ee8ca4"/><path d="M19 21h25v1a5 5 0 0 1-5 5H24a5 5 0 0 1-5-5Z" fill="#c95f7b"/></g>',
 grain:i=>`<svg viewBox="0 0 20 20"><path d="M10 0l2.500 7.500L20 10l-7.500 2.500L10 20l-2.500-7.500L0 10l7.500-2.500Z" fill="${['#fff','#ee8ca4','#f0c35a'][i%3]}"/></svg>`,
 plein:['#cbc4b6','#4a4847'],
 /* Un voile léger partout, plus épais en haut et en bas, puis un tas cotonneux qui monte */
 voile(x,w,h,force,p,al){const n=nuit(),c=n?'112,108,106':'205,198,186',f=n?'146,142,138':'240,235,226',g=x.createLinearGradient(0,0,0,h);
  g.addColorStop(0,`rgba(${c},${force*.95})`);g.addColorStop(.38,`rgba(${c},${force*.55})`);g.addColorStop(.7,`rgba(${c},${force*.62})`);g.addColorStop(1,`rgba(${c},${Math.min(1,force*1.2)})`);x.fillStyle=g;x.fillRect(0,0,w,h);
  const k=Math.sqrt(w*h)/130,m=h*force*.26;for(let e=0;e<3;e++){x.fillStyle=`rgba(${e===1?f:c},${.55+e*.16})`;for(let a=-10;a<w+12;a+=9*k){const r=(7+al()*8)*k;x.beginPath();x.arc(a+al()*6,h-m*(1-e*.33)*(.55+al()*.6)+r*.75,r,0,TAU);x.fill()}}
  for(let i=0;i<w*h/60*force;i++){x.fillStyle=`rgba(${al()>.4?f:'92,86,78'},${.15+al()*.4})`;const r=.6+al()*1.1;x.fillRect(al()*w,al()*h,r,r)}
  for(let i=0;i<force*w/14;i++){const a=al()*w,b=al()*h,l=5+al()*9;x.strokeStyle=`rgba(${f},.8)`;x.lineWidth=1;x.beginPath();x.moveTo(a,b);x.quadraticCurveTo(a+l*al(),b-l*al(),a+l*(al()-.3),b+l*(al()-.4));x.stroke()}
  if(p>=1.3){const t=Math.min(w,h)*.52;x.strokeStyle=nuit()?'rgba(225,222,216,.75)':'rgba(255,255,255,.95)';x.lineWidth=1.2;const an=[0,.4,.8,1.18,Math.PI/2],pt=(q,r)=>[w-Math.cos(q)*r,Math.sin(q)*r];an.forEach(q=>{x.beginPath();x.moveTo(w,0);x.lineTo(...pt(q,t));x.stroke()});[.34,.6,.86].forEach(r=>{x.beginPath();x.moveTo(...pt(0,t*r));an.slice(1).forEach((q,i)=>x.quadraticCurveTo(...pt((q+an[i])/2,t*r*.8),...pt(q,t*r)));x.stroke()})}},
 bille(x,r,c){x.fillStyle=c;x.globalAlpha=.42;x.beginPath();x.arc(0,0,r,0,TAU);x.fill();x.globalAlpha=1;x.strokeStyle=c;x.lineWidth=r*.2;x.beginPath();x.arc(0,0,r*.89,0,TAU);x.stroke();
  x.lineCap='round';x.strokeStyle='rgba(255,255,255,.9)';x.lineWidth=r*.15;x.beginPath();x.arc(0,0,r*.62,3.500,4.500);x.stroke();x.fillStyle='rgba(255,255,255,.9)';x.beginPath();x.arc(r*.34,r*.4,r*.1,0,TAU);x.fill()}};
/* Le mouton de poussière : il s'installe quand une chose date, et file quand on l'essuie */
const MOUTON=(cl='mouton',plus='')=>`<svg class="${cl}" viewBox="0 0 92 74" aria-hidden="true"><path d="M30 60v11M42 63v9M56 63v9M66 60v11" stroke="#4b4a50" stroke-width="5" stroke-linecap="round"/><g fill="#a9a29a"><circle cx="26" cy="44" r="17"/><circle cx="44" cy="50" r="17"/><circle cx="62" cy="47" r="17"/><circle cx="70" cy="34" r="15"/></g><g fill="#cbc5bb"><circle cx="24" cy="34" r="16"/><circle cx="38" cy="22" r="16"/><circle cx="56" cy="21" r="16"/><circle cx="68" cy="33" r="14"/><circle cx="46" cy="38" r="20"/></g><path d="M50 14q6-8 11-3M24 22q-9-2-8-9M76 26q8-3 10 3" stroke="#e9e4da" stroke-width="2.500" fill="none" stroke-linecap="round"/><path d="M20 34q-9-2-10 6 6 3 12-1ZM54 34q9-2 10 6-6 3-12-1Z" fill="#4b4a50"/><rect x="21" y="27" width="32" height="30" rx="15" fill="#5c5a61"/><g class="yeux"><circle cx="31" cy="40" r="5.500" fill="#fff"/><circle cx="43" cy="40" r="5.500" fill="#fff"/><circle cx="32" cy="41" r="2.600" fill="#14161c"/><circle cx="42" cy="41" r="2.600" fill="#14161c"/></g><path d="M34 50q3 2.500 6 0" stroke="#ee8ca4" stroke-width="2.500" fill="none" stroke-linecap="round"/>${plus}</svg>`;
const troupeau=p=>p>=1?MOUTON()+(p>=1.3?MOUTON():''):'';
const LOGO=()=>`<svg class="logo" viewBox="0 0 48 48" aria-hidden="true">${STYLE.logo}</svg>`;
const TRACE='<svg viewBox="0 0 100 40" preserveAspectRatio="none" aria-hidden="true"><path d="M3 7Q0 3 5 3L50 1 88 2Q93 2 92 6T96 10Q100 11 98 14T91 18Q90 21 95 22T97 28Q92 30 93 33T88 38L40 39 6 38Q1 38 2 33Z"/><path d="M5 8L70 5.500" stroke="#fff" stroke-width="1.600" stroke-linecap="round" opacity=".35"/></svg>';
const force=p=>Math.max(0,Math.min(.8,(p-.2)*.8));
const coups=n=>n+' '+STYLE.coup.replace(/@/g,n>1?'s':'');

function voiler(cv,p,g=1){
  const w=cv.clientWidth,h=cv.clientHeight;if(!w)return;const k=Math.min(2,devicePixelRatio||1);cv.width=w*k;cv.height=h*k;
  const x=cv.getContext('2d');x.scale(k,k);x.lineCap='round';const f=force(p);if(f>.02)STYLE.voile(x,w,h,f,p,rnd(g));x.globalCompositeOperation='source-over'}
const graine=s=>[...s].reduce((a,c)=>a*3%9973+c.charCodeAt(),1);
function frotter(cv,a,b,l){const x=cv.getContext('2d');x.globalCompositeOperation='destination-out';x.lineCap='round';x.lineWidth=l;x.strokeStyle='#000';x.beginPath();x.moveTo(...a);x.lineTo(b[0]+.1,b[1]);x.stroke()}
function nettoyer(cv){const z=()=>{const x=cv.getContext('2d');x.globalCompositeOperation='source-over';x.clearRect(0,0,cv.width,cv.height)};if(calme)return z();cv.animate([{opacity:1},{opacity:0}],240).onfinish=z}

/* ---------- Sons doux, une note plus haute à chaque chose faite ---------- */
let AC;const audio=()=>{if(!S.son)return null;try{AC??=new (window.AudioContext||window.webkitAudioContext)();if(AC.state==='suspended')AC.resume()}catch{}return AC};
addEventListener('pointerup',()=>{if(AC?.state==='suspended')AC.resume()});
const GAMME=[0,2,4,7,9,12,14,16,19,21,24];
function note(t,demi,v=.16,l=.5){const a=AC,o=a.createOscillator(),g=a.createGain(),f=a.createBiquadFilter(),q=392*2**(demi/12);o.type='sine';o.frequency.setValueAtTime(q*1.25,t);o.frequency.exponentialRampToValueAtTime(q,t+.06);f.type='lowpass';f.frequency.value=1900;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.012);g.gain.exponentialRampToValueAtTime(.0008,t+l);o.connect(f).connect(g).connect(a.destination);o.start(t);o.stop(t+l+.05)}
function frou(t){const a=AC,n=a.createBufferSource(),b=a.createBuffer(1,a.sampleRate*.16,a.sampleRate),d=b.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=(Math.random()*2-1)*(1-i/d.length);const f=a.createBiquadFilter(),g=a.createGain();f.type='bandpass';f.frequency.value=1100;g.gain.value=.12;n.buffer=b;n.connect(f).connect(g).connect(a.destination);n.start(t)}
function sonFait(){const a=audio();if(!a)return;const n=Math.max(0,Math.min(8,S.c.filter(c=>c.f.includes(moins(0))).length-1)),t=a.currentTime+.02;frou(t);note(t+.05,GAMME[Math.max(0,n)]);note(t+.15,GAMME[Math.max(0,n)+2],.13,.7)}
function sonFete(){const a=audio();if(!a)return;[0,2,4,5,7,10].forEach((n,i)=>note(a.currentTime+.05+i*.11,GAMME[n],.14,.9))}
const vibre=n=>{try{navigator.vibrate?.(n)}catch{}};

/* ---------- Particules et bille qui file au bocal ---------- */
function eclats(el,n=16){if(calme)return;const t=$('#tel').getBoundingClientRect(),r=el.getBoundingClientRect(),cx=r.left-t.left+r.width/2,cy=r.top-t.top+r.height/2;
  for(let i=0;i<n;i++){const e=document.createElement('div'),s=11+Math.random()*15,q=i/n*TAU+Math.random()*.4,d=r.width*(.32+Math.random()*.4);e.className='grain';e.style.cssText=`left:${cx-s/2}px;top:${cy-s/2}px;width:${s}px;height:${s}px`;e.innerHTML=STYLE.grain(i);$('#tel').append(e);
   const X=Math.cos(q)*d,Y=Math.sin(q)*d*.8,R=(Math.random()-.5)*540;e.animate([{transform:'scale(.2)',opacity:1},{transform:`translate(${X}px,${Y-24}px) rotate(${R*.6}deg) scale(1.1)`,opacity:1,offset:.45,easing:'ease-in'},{transform:`translate(${X*1.15}px,${Y+100}px) rotate(${R}deg) scale(.7)`,opacity:0}],{duration:900+Math.random()*400,easing:'cubic-bezier(.1,.8,.3,1)'}).onfinish=()=>e.remove()}}
function vole(el,k){const nav=$('#nav-bocal'),pop=()=>{nav.classList.remove('boum');void nav.offsetWidth;nav.classList.add('boum')};if(calme)return;
  const t=$('#tel').getBoundingClientRect(),r=el.getBoundingClientRect(),b=nav.getBoundingClientRect(),c=document.createElement('canvas');c.width=c.height=88;c.className='grain';c.style.cssText=`width:44px;height:44px;left:${r.left-t.left+r.width/2-22}px;top:${r.top-t.top+r.height/2-22}px`;
  const x=c.getContext('2d');x.translate(44,44);STYLE.bille(x,32,coul(k));$('#tel').append(c);const X=b.left-r.left+b.width/2-r.width/2,Y=b.top-r.top+b.height/2-r.height/2;
  c.animate([{transform:'scale(.2)'},{transform:'translateY(-34px) scale(1.25)',offset:.35},{transform:`translate(${X}px,${Y}px) scale(.45)`}],{duration:850,easing:'cubic-bezier(.5,0,.4,1)'}).onfinish=()=>{c.remove();pop()}}
const coul=k=>getComputedStyle(H).getPropertyValue('--p'+k).trim();

/* ---------- Essuyer : le doigt glisse sur le côté, la page défile toujours ---------- */
let glisse=0;
function essuyable(el,id,fini){
  const cv=el.querySelector('canvas'),pl=el.querySelector('.plaque');let d=null,ep=null,vus,av;
  const fin=()=>{if(ep){const e=ep;e.style.opacity=0;setTimeout(()=>e.remove(),200);ep=null}d=null;el.classList.remove('peur')};
  el.addEventListener('pointerdown',e=>{if(e.button)return;d={x:e.clientX,y:e.clientY,on:false}});
  el.addEventListener('pointermove',e=>{if(!d)return;const dx=e.clientX-d.x,dy=e.clientY-d.y;
    if(!d.on){if(Math.abs(dx)<9||Math.abs(dx)<Math.abs(dy))return;d.on=true;vus=new Set;av=null;try{el.setPointerCapture(e.pointerId)}catch{}ep=document.createElement('div');ep.className='outil';ep.innerHTML=`<svg viewBox="0 0 62 44" width="62" height="44">${STYLE.outil}</svg>`;el.append(ep);el.classList.add('peur')}
    glisse=Date.now();const r=pl.getBoundingClientRect(),o=el.getBoundingClientRect(),x=e.clientX-r.left,y=Math.max(12,Math.min(r.height-12,e.clientY-r.top));
    ep.style.left=x+r.left-o.left-el.clientLeft+'px';ep.style.top=y+r.top-o.top-el.clientTop+'px';ep.style.transform=`rotate(${Math.sin(x/16)*9}deg)`;frotter(cv,av||[x,y],[x,y],r.height*.52);av=[x,y];mousse(el,x+r.left-o.left,y+r.top-o.top);
    const z=Math.floor(x/r.width*8);if(z>=0&&z<8&&!vus.has(z)){vus.add(z);vibre(4)}
    if(vus.size>=5){fin();nettoyer(cv);chasser(pl);fini(pl)}});
  const stop=()=>{const a=d?.on;fin();const c=trouve(id);if(a&&c)voiler(cv,part(c),graine(c.id))};
  el.addEventListener('pointerup',stop);el.addEventListener('pointercancel',stop)}

/* Quelques bulles de savon montent derrière l'éponge */
let derniere=0;
function mousse(el,x,y){const t=Date.now();if(calme||t-derniere<28)return;derniere=t;const e=document.createElement('i'),s=7+Math.random()*15;e.className='bulle';e.style.cssText=`left:${x-s/2+(Math.random()-.5)*34}px;top:${y+(Math.random()-.5)*44}px;width:${s}px;height:${s}px`;el.append(e);
  e.animate([{transform:'scale(.2)',opacity:.9},{transform:'scale(1)',opacity:1,offset:.25},{transform:`translate(${(Math.random()-.5)*30}px,-${30+Math.random()*40}px) scale(1.25)`,opacity:0}],{duration:700+Math.random()*600,easing:'ease-out'}).onfinish=()=>e.remove()}
const chasser=pl=>$$('.mouton',pl).forEach(m=>{m.classList.add('fuit');setTimeout(()=>m.remove(),calme?0:760)});

/* ---------- Noter ---------- */
let minuteur,ficheId=null,ordre=[],onglet='accueil';
function noter(id,date,pl){
  const c=trouve(id);if(c.f.includes(date)){message(`${c.nom} : déjà noté ${dit(age(date)).toLowerCase()}`);const v=vign(id);if(v)voiler(v.querySelector('canvas'),part(c),graine(id));return}
  const avant=JSON.stringify(S),pleinAvant=pleins(S.b,c.g),dataient=retards().length,vieux=part(c)>=1.3;
  c.f=[...c.f,date].sort();if(c.g)c.q[date]=S.u;S.vu=1;
  const k=(D[c.d]||D.etoile)[0],bulle=id+':'+date;if(!S.b.some(b=>b.i===bulle))S.b.push({i:bulle,g:c.g,k,q:S.u});const plein=pleins(S.b,c.g)>pleinAvant;garder();garderAuChaud();
  sonFait();vibre([12,40,22]);const cible=pl||(ficheId===id?$('.grande .plaque'):vign(id)?.querySelector('.plaque'));
  rafraichir(id,true);if(cible?.isConnected){eclats(cible);vole(cible,k);chasser(cible)}
  const undo=annulable(avant);
  const net=!plein&&dataient&&!retards().length;
  message(vieux?`${c.nom} : moutons chassés !`:`${c.nom} : ${STYLE.bravo[c.f.length%3].toLowerCase()}`,[...(aPlusieurs(c)?[["C'était qui ?",()=>choisirQui(id,date)]]:[]),['Un autre jour ?',()=>{undo();choisirJour(id)}],['Annuler',undo]]);
  if(plein)setTimeout(()=>bocalPlein(c.g),1250);else if(net)setTimeout(toutFrais,900)}
function message(t,b=[]){const z=$('#toast');z.innerHTML=`<span>${esc(t)}</span>`+b.map(x=>`<button>${x[0]}</button>`).join('');$$('button',z).forEach((e,i)=>e.onclick=()=>{z.classList.remove('la');b[i][1]()});z.style.setProperty('--tb',ficheId?'142px':'90px');z.classList.add('la');clearTimeout(minuteur);minuteur=setTimeout(()=>z.classList.remove('la'),b.length?6500:2800)}
function feuille(h){entrer($('#voile'));$('#feuille').innerHTML=h;$('#voile').classList.add('la')}
const fermer=()=>$('#voile').classList.remove('la');
$('#voile').onclick=e=>{if(e.target.id==='voile')fermer()};
const JOURS=[["Aujourd'hui",0],['Hier',1],['Avant-hier',2],['Il y a une semaine',7],['Il y a un mois',30]];
function choisirJour(id){feuille(`<h2>C'était quand ?</h2><div class="puces">${JOURS.map(j=>`<button data-j="${j[1]}">${j[0]}</button>`).join('')}</div><label for="quel">Ou un jour précis</label><input class="ch" type="date" id="quel" max="${moins(0)}"><button class="gros" id="okjour" style="margin-top:14px" disabled>Noter ce jour</button>`);
  $$('#feuille [data-j]').forEach(b=>b.onclick=()=>{fermer();noter(id,moins(+b.dataset.j))});const q=$('#quel');q.oninput=()=>$('#okjour').disabled=!q.value||q.value>moins(0);$('#okjour').onclick=()=>{fermer();noter(id,q.value)}}

/* Dans un groupe, on peut noter pour un autre membre */
const aPlusieurs=c=>groupe(c.g)?.m.length>1;
function choisirQui(id,date){const c=trouve(id);if(!c||!aPlusieurs(c))return;
  feuille(`<h2>C'était qui ?</h2>${groupe(c.g).m.map(m=>`<button class="ligne" data-q="${esc(m.id)}">${pastille(m.id)}<span style="flex:1">${m.id===S.u?'Toi':esc(m.nom||"Quelqu'un")}</span></button>`).join('')}<button class="clair" id="non">Fermer</button>`);$('#non').onclick=fermer;
  $$('#feuille [data-q]').forEach(b=>b.onclick=()=>{fermer();const q=b.dataset.q,u=S.b.find(b=>b.i===id+':'+date);if(!c.f.includes(date))return;c.q[date]=q;delete c.m[date];if(u?.g)u.q=q;garder();tout();message(`${c.nom} : c'était ${q===S.u?'toi':nomDe(q)}`)})}

/* ---------- Fêtes ---------- */
function fete(titre,texte,bouton,fin,image){const z=$('#fete');z.innerHTML=`<canvas></canvas>${image}<h2>${titre}</h2><p>${texte}</p><button class="gros">${bouton}</button>`;entrer(z);z.classList.add('la');sonFete();vibre([20,60,20,60,60]);$('#toast').classList.remove('la');
  const ok=z.querySelector('button');ok.onclick=()=>{z.classList.remove('la');arret=true;fin?.()};setTimeout(()=>ok.focus({preventScroll:true}),50);let arret=calme;const cv=z.querySelector('canvas'),x=cv.getContext('2d'),w=cv.width=cv.clientWidth,h=cv.height=cv.clientHeight,cs=[0,1,2,3,4,5].map(coul);
  const P=Array.from({length:46},(_,i)=>({x:w/2+(Math.random()-.5)*60,y:h*.9,vx:(Math.random()-.5)*11,vy:-9-Math.random()*13,r:8+Math.random()*10,a:Math.random()*6,k:cs[i%6]}));
  const pas=()=>{if(arret)return;x.clearRect(0,0,w,h);P.forEach(p=>{p.vy+=.24;p.vx*=.99;p.x+=p.vx;p.y+=p.vy;p.a+=p.vx*.02;if(p.y>h+30){p.y=-20;p.x=Math.random()*w;p.vy=1+Math.random()*2;p.vx=(Math.random()-.5)*2}x.save();x.translate(p.x,p.y);x.rotate(p.a);STYLE.bille(x,p.r,p.k);x.restore()});requestAnimationFrame(pas)};pas()}
function bocalPlein(g){const gr=groupe(g);
  fete('Bocal plein !',`${PLEIN} choses faites${gr?` pour ${esc(gr.nom)}`:''}. C'est l'heure de la récompense : <b>${esc((gr||S).but||(gr?'à vous de choisir':'à toi de choisir'))}</b>.`,"Le ranger sur l'étagère",()=>{retourTout();leBocal=gr?g:'';page('bocal')},MINI(8).replace('<svg','<svg class="bj"'))}
function toutFrais(){$$('.vign').forEach((v,i)=>{v.classList.remove('cascade');void v.offsetWidth;v.style.animationDelay=i*70+'ms';v.classList.add('cascade')});setTimeout(()=>fete('Tout est frais !','Les moutons ont fait leurs valises. Plus rien ne date ici.','Profiter',null,MOUTON('bj mout','<path d="M72 30 88 6" stroke="#8a5a34" stroke-width="4" stroke-linecap="round"/><circle cx="84" cy="8" r="9" fill="#ee8ca4"/><path d="M78 2l-5-3M88 1l4-4" stroke="#c95f7b" stroke-width="3" stroke-linecap="round"/>')),650)}

/* ---------- Accueil ---------- */
/* Ce que l'accueil montre : tout, le perso ('') ou un groupe */
let filtre='tout';
const vues=()=>{if(filtre&&!groupe(filtre))filtre='tout';return S.c.filter(c=>filtre==='tout'||c.g===filtre)};
const FILTRES=(l,v)=>S.g.length?`<div class="filtres">${l.map(([k,n])=>`<button data-f="${esc(k)}" aria-pressed="${k===v}">${esc(n)}</button>`).join('')}</div>`:'';
const retards=()=>vues().filter(c=>part(c)>=1);
const fraicheur=()=>{const l=vues().filter(enSaison);return l.length?Math.round(l.reduce((s,c)=>s+1-Math.min(1,Math.max(0,part(c)-.1)/1.1),0)/l.length*100):100};
const vign=id=>$$('.vign').find(v=>v.dataset.id===id);
const trier=()=>ordre=vues().sort((a,b)=>part(b)-part(a)).map(c=>c.id);
const bas=(c,une)=>`<span><b>${c.f.length?dit(age(der(c))):'À noter'}</b><small>${esc(c.nom)}${une&&rythme(c)?`, ${appris(c)?"d'habitude":'environ tous les'} ${duree(rythme(c))}`:''}</small></span>${c.g&&c.f.length?pastille(c.q[der(c)]):''}`;
function entete(monte){const n=retards().length;$('#avant').textContent=n?'En ce moment':'Rien ne traîne';$('#titre').textContent=n?`${n} chose${n>1?'s':''} date${n>1?'nt':''}`:'Tout est frais';
  const f=fraicheur();$('#jauge i').style.width=f+'%';$('#jauge b').textContent=f+' %';if(monte){$('#jauge').classList.remove('monte');void $('#jauge').offsetWidth;$('#jauge').classList.add('monte')}}
const LOUPE='<svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.500"/><path d="M16 16l4.500 4.500"/></svg>',MICRO='<svg viewBox="0 0 24 24"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.500 11.500a6.500 6.500 0 0 0 13 0M12 18v3"/></svg>';
const VIGN=(c,une)=>`<div class="vign${une?' une':''}" data-id="${esc(c.id)}"><span class="plaque">${svg(c.d)}<canvas></canvas>${troupeau(part(c))}</span><button class="bas">${bas(c,une)}</button></div>`;
const idees=()=>IDEES.filter(i=>!S.c.some(c=>c.nom===i[0]));
const TUILES=l=>`<div class="idees">${l.map(i=>`<button data-idee="${esc(i[0])}"><span class="plaque">${svg(i[1])}</span><span>${i[0]}</span></button>`).join('')}</div>`;
const brancher=p=>$$('[data-idee]',p).forEach(b=>b.onclick=()=>forme(null,IDEES.find(i=>i[0]===b.dataset.idee)));
function accueil(){
  const p=$('#p-accueil'),y=p.scrollTop,l=ordre.map(trouve).filter(Boolean),ac=l.filter(enSaison),re=l.filter(c=>!enSaison(c));
  const tete=`<div class="barre">${LOGO()}<h1 class="nom">C'était quand ?</h1><button class="rond" id="moi" aria-label="Réglages"><svg viewBox="0 0 24 24"><path d="M4 7h9M19 7h1M4 17h1M11 17h9"/><circle cx="16" cy="7" r="2.500"/><circle cx="8" cy="17" r="2.500"/></svg></button></div>`;
  $('.menu').hidden=!S.c.length&&!S.g.length;
  if(!S.c.length&&!S.g.length){
    p.innerHTML=`<div class="haut">${tete}</div><div class="vide">${MOUTON()}<h3>Que veux-tu retenir ?</h3><p>Choisis une première chose et dis quand c'était. Elle prendra la poussière avec le temps, et tu l'essuieras du doigt quand ce sera refait.</p></div><button class="gros" id="libre" style="margin:18px 0 20px">Écrire la mienne</button>${TUILES(idees())}<p class="note"><button id="dejac">J'ai un compte ou une invitation</button><br><button id="recup">J'ai déjà une sauvegarde</button></p>`;
    $('#libre').onclick=()=>forme(null,['','etoile',0]);brancher(p);$('#moi').onclick=reglages;$('#recup').onclick=restaurer;$('#dejac').onclick=reglages;p.scrollTop=y;return}
  p.innerHTML=`<div class="haut">${tete}
  <div class="cherche" id="ouvrir" role="button" tabindex="0" aria-label="Chercher">${LOUPE}<span>C'était quand, les draps ?</span>${RECO?`<button class="micro" id="m1" aria-label="Demander à la voix">${MICRO}</button>`:''}</div>
  <p class="avant" id="avant"></p><h2 class="trace">${TRACE}<span id="titre"></span></h2><div class="jauge" id="jauge"><span>Fraîcheur</span><div><i><svg viewBox="0 0 62 44">${STYLE.outil}</svg></i></div><b></b></div></div>
  ${FILTRES([['tout','Tout'],...espaces()],filtre)||'<div style="height:14px"></div>'}${S.vu?'':`<p class="doux" style="margin:0 0 12px">${STYLE.geste}</p>`}${l.length?'':'<p class="doux" style="margin:0 0 12px">Rien ici pour l\'instant. Ajoute une première chose avec le bouton +.</p>'}
  <div class="grille">${ac.map((c,i)=>VIGN(c,i===0&&part(c)>=1)).join('')}</div>
  ${re.length?`<div class="repos"><h3>Au repos jusqu'à la saison</h3>${re.map(c=>`<button class="passe" data-r="${esc(c.id)}"><span class="plaque">${svg(c.d)}</span><span><b>${esc(c.nom)}</b><small>Revient en ${reveil(c)}</small></span></button>`).join('')}</div>`:''}`;
  entete();p.scrollTop=y;$$('.filtres button',p).forEach(b=>b.onclick=()=>{filtre=b.dataset.f;trier();accueil()});
  $$('.vign',p).forEach(e=>{const id=e.dataset.id,c=trouve(id);voiler(e.querySelector('canvas'),part(c),graine(id));essuyable(e,id,pl=>noter(id,moins(0),pl));e.onclick=()=>{if(Date.now()-glisse>350)fiche(id)}});
  $$('[data-r]',p).forEach(b=>b.onclick=()=>fiche(b.dataset.r));$('#moi').onclick=reglages;
  $('#ouvrir').onclick=()=>chercher();$('#ouvrir').onkeydown=e=>{if(e.key==='Enter'&&e.target.id==='ouvrir')chercher()};if($('#m1'))$('#m1').onclick=e=>{e.stopPropagation();chercher(true);ecouter()}}
function rafraichir(id,neuf){const c=trouve(id);entete(neuf);const e=vign(id);if(e){e.querySelector('.bas').innerHTML=bas(c,e.classList.contains('une'));e.classList.remove('neuf');void e.offsetWidth;if(neuf)e.classList.add('neuf');const cv=e.querySelector('canvas');if(part(c)>.2)voiler(cv,part(c),graine(id));else if(ficheId)voiler(cv,0)}if(ficheId===id)fiche(id,neuf);if(onglet==='journal')journal();if(onglet==='bocal')bocal()}
function tout(){trier();accueil();if(ficheId)trouve(ficheId)?fiche(ficheId):retourTout();if(onglet==='journal')journal();if(onglet==='bocal')bocal();if($('#p-compte').classList.contains('la'))reglages()}

/* ---------- Pages qui glissent ---------- */
const CHEVRON='<button class="rond retour" aria-label="Retour"><svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg></button>';
function glisser(sel,titre,corps,pied='',droite=''){const s=$(sel),deja=s.classList.contains('la'),y=deja?s.firstElementChild?.scrollTop:0;if(!deja)entrer(s);s.innerHTML=`<div class="page" style="padding-bottom:calc(${pied?150:34}px + var(--sb))"><div class="barre">${CHEVRON}<h2 class="nom" style="text-transform:none">${titre}</h2>${droite}</div>${corps}</div>${pied?`<div class="pied">${pied}</div>`:''}`;s.firstElementChild.scrollTop=y;s.classList.add('la');s.querySelector('.retour').onclick=()=>retour(sel);return s}
function retour(sel){if(sel==='#p-fiche')ficheId=null;if(sel==='#p-forme')F=null;if(sel==='#p-cherche')taire();$(sel).classList.remove('la')}
const retourTout=()=>['#p-fiche','#p-forme','#p-idees','#p-compte','#p-cherche'].forEach(retour);
/* Le bouton Retour du téléphone ferme ce qui est ouvert, le plus récent d'abord. Une étape d'historique par ouverture ;
   celles qui restent après une fermeture à l'écran sont sautées toutes seules. */
const pile=[],ouverte=e=>e.classList.contains('la');
function entrer(e){if(ouverte(e))return;$('#toast').classList.remove('la');const i=pile.indexOf(e);if(i>=0)pile.splice(i,1);pile.push(e);try{history.pushState({cq:1},'')}catch{}}
function reculer(){let e;while((e=pile.pop())&&!ouverte(e));if(!e)return false;if(e.id==='voile')fermer();else if(e.id==='fete')$('#fete button').click();else retour('#'+e.id);return true}
addEventListener('popstate',()=>{if(!reculer())history.back()});

/* ---------- Fiche ---------- */
function fiche(id,neuf){
  const c=trouve(id);if(!c)return;ficheId=id;const r=rythme(c),d=c.f.length&&der(c),a=d&&age(d),repos=!enSaison(c),k=articleDe(c),sait=appris(c),qui=d&&c.g?c.q[d]:'',autre=qui&&qui!==S.u&&groupe(c.g)?.m.some(m=>m.id===qui),dit1=!!c.m[d]?.includes(S.u);let fil='';
  if(repos)fil=`<div class="bloc"><h3>Au repos</h3><p>Rien à faire pour l'instant. Ça reviendra dans ta liste en ${reveil(c)}.</p></div>`;
  else if(r&&d){const f=c.f.slice(-6),pr=lire(d);pr.setDate(pr.getDate()+r);const pro=cle(pr),deb=f[0],fd=pro>moins(0)?pro:moins(0),L=ecart(deb,fd)||1,x=s=>ecart(deb,s)/L*100,e=f.map((s,i,t)=>i?ecart(t[i-1],s):0).slice(1),mi=Math.min(...e),ma=Math.max(...e),reste=r-a;
    fil=`<div class="bloc"><h3>${sait?`Ton rythme : tous les ${duree(r)}`:`Pour l'instant : environ tous les ${duree(r)}`}</h3><p>${reste>0?`La prochaine fois, ce serait vers le ${loin(pro)}.`:reste===0?"C'est à peu près le moment.":`${sait?"D'habitude, ce serait":'Ce serait'} fait vers le ${loin(pro)}.`}${sait?'':` Encore ${3-c.f.length} fois et je me fierai à tes vraies dates.`}</p><div class="fil" aria-hidden="true"><i style="left:0;right:0"></i><i class="p" style="left:0;width:${x(d)}%"></i>${f.map(s=>`<u style="left:${x(s)}%"></u>`).join('')}<u class="apres" style="left:${x(pro)}%"></u><u class="now" style="left:${x(moins(0))}%"></u></div><div class="sous"><span>${court(deb)}</span><span>${e.length<2||mi===ma?'':`entre ${ma<60?mi:duree(mi)} et ${duree(ma)} d'écart`}</span></div></div>`}
  else fil=`<div class="bloc"><h3>J'apprends ton rythme</h3><p>${c.f.length?`Encore ${3-c.f.length} fois et je saurai tous les combien tu le fais.`:'Note une première fois pour commencer.'}</p></div>`;
    const s=glisser('#p-fiche',esc(c.nom),`<div class="grande${neuf?' neuf':''}"><span class="plaque">${svg(c.d)}<canvas></canvas>${troupeau(part(c))}</span></div>
  <p class="lede">${!d?'La dernière fois':a>1?'Il y a':"C'était"}</p><h2 class="trace">${TRACE}${d?dit(a):'Jamais noté'}</h2>
  ${d?`<p class="doux">${long(d)}${c.g?', '+esc(parQui(qui)):''}</p>`:''}${c.g?`<p class="doux">Partagé avec ${esc(groupe(c.g)?.nom||'')}</p>`:''}
  ${autre?`<button class="gros merci" id="merci" ${dit1?'disabled':''}>${dit1?'Merci envoyé':`Dire merci à ${esc(nomDe(qui))}`}</button>`:''}
  ${fil}
  ${r&&(pushPossible()||IOS)?`<div class="bloc">${interrupteur('rapc','Me le rappeler',S.rap?`Vers ${heure(S.min).replace(':',' h ')}, le jour où ça dépasse le rythme.`:"Une notification, le jour où ça dépasse le rythme.",rappelable(c))}</div>`:''}
  ${k?`<div class="carnet-z"><a class="carnet" href="../carnet/${encodeURIComponent(k.slug)}/" target="_blank" rel="noopener"><small>Le Carnet</small><b>${esc(k.titre)}</b><span>${esc(k.lecture)} de lecture</span></a><button class="carnet-x" id="plusdecarnet" aria-label="Ne plus proposer d'articles">×</button></div>`:''}
  ${c.f.length?`<div class="bloc"><h3>Toutes les fois</h3>${[...c.f].reverse().slice(0,12).map((z,i,t)=>`<button class="ligne" data-s="${z}"><span>${court(z)}</span><small>${c.g?esc(nomDe(c.q[z]))+', ':''}${t[i+1]?`${duree(ecart(t[i+1],z))} après`:'première fois'}</small></button>`).join('')}</div>`:''}`,
  `<button class="gros" id="fait">C'est fait</button><button class="clair" id="autre">C'était un autre jour</button>`,`<button class="rond" id="modif" aria-label="Modifier"><svg viewBox="0 0 24 24"><path d="M4 20l1-4.500L16.500 4l3.500 3.500L8.500 19 4 20Z"/></svg></button>`);
  voiler($('.grande canvas'),part(c),graine(id));essuyable($('.grande'),id,()=>noter(id,moins(0)));
  if($('#merci'))$('#merci').onclick=()=>{(c.m[d]??=[]).push(S.u);garder();const m=$('#merci');eclats(m,12);sonFait();m.textContent='Merci envoyé';m.disabled=true;message(`${nomDe(qui)} verra ton merci`)};
  if($('#rapc'))$('#rapc').onclick=async()=>{const b=$('#rapc'),oui=!rappelable(c);b.disabled=true;if(oui){S.nr=S.nr.filter(i=>i!==id);if(!S.rap&&!await activerRappels()){if(ficheId===id)fiche(id);return}message(`${c.nom} : je te le rappellerai`)}else S.nr.push(id);garder();if(ficheId===id)fiche(id)};
  $('#fait').onclick=()=>noter(id,moins(0));$('#autre').onclick=()=>choisirJour(id);$('#modif').onclick=()=>forme(c);
  if($('#plusdecarnet'))$('#plusdecarnet').onclick=()=>{S.carnet=false;garder();fiche(id);message('Plus d\'articles proposés',[['Annuler',()=>{S.carnet=true;garder();if(ficheId)fiche(ficheId)}]])};
  $$('.ligne',s).forEach(b=>b.onclick=()=>{const z=b.dataset.s;feuille(`<h2>${long(z)}</h2>${aPlusieurs(c)?`<button class="clair" id="quic">C'était ${esc(nomDe(c.q[z]).toLowerCase()==='toi'?'toi':nomDe(c.q[z]))}. Changer</button>`:''}<button class="clair" id="oter">Supprimer cette date</button><button class="gros" id="non">Fermer</button>`);$('#non').onclick=fermer;if($('#quic'))$('#quic').onclick=()=>choisirQui(id,z);
   $('#oter').onclick=()=>{const av=JSON.stringify(S);c.f=c.f.filter(y=>y!==z);delete c.q[z];delete c.m[z];garder();fermer();rafraichir(id);message('Date supprimée',[['Annuler',annulable(av)]])}})}

/* ---------- Recherche et voix ---------- */
const plat=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,' ').trim();
const VIDES=new Set("c etait quand la le les l de du des d un une derniere dernier fois j ai je on a as tu t fait faire viens est il y ce que qu quoi pour mon ma mes ton ta tes chez hier avant aujourd hui jour jours semaine semaines mois en et avons nous".split(' '));
const NB={un:1,une:1,deux:2,trois:3,quatre:4,cinq:5,six:6,sept:7,huit:8,dix:10};
function comprendre(t){const q=plat(t),m=q.split(' ').filter(z=>z.length>2&&!VIDES.has(z)),sc=S.c.map(c=>{const n=plat(c.nom).split(' ').filter(z=>!VIDES.has(z)),y=(SYN[c.d]||'').split(' ');let s=0;m.forEach(z=>{const p=z.slice(0,Math.max(3,Math.min(5,z.length-1)));if(n.some(k=>k.startsWith(p)))s+=3;else if(y.some(k=>k&&k.startsWith(p)))s+=1.500});return{c,s}}).filter(z=>z.s).sort((a,b)=>b.s-a.s);
  let j=null;const n=q.match(/il y a (\d+|[a-z]+) (jour|semaine|mois)/);if(/avant hier/.test(q))j=2;else if(/\bhier\b/.test(q))j=1;else if(n){const v=+n[1]||NB[n[1]];if(v)j=v*(n[2]==='jour'?1:n[2]==='semaine'?7:30)}else{const i=['dimanche','lundi','mardi','mercredi','jeudi','vendredi','samedi'].findIndex(z=>q.includes(z));if(i>=0)j=(new Date().getDay()-i+7)%7||7}
  return{r:sc.filter(z=>z.s>=sc[0].s*.6).map(z=>z.c),fait:/\b(j ai|on a|je viens|est fait|nous avons)\b/.test(q)&&!/quand/.test(q),j:j??0,date:/\b(date|datent|retard|traine|urgent|a faire)\b/.test(q)}}
function chercher(voix){if(!S.c.length)return;const n=S.c[0].nom,ex=[`${n}, c'était quand ?`,`${(S.c[1]||S.c[0]).nom}, c'est fait`,"Qu'est-ce qui date ?"];
  glisser('#p-cherche','Demande-moi',`<div class="cherche">${LOUPE}<input id="q" type="search" autocomplete="off" enterkeyhint="search" aria-label="Ta question" placeholder="Les draps, le coiffeur…">${RECO?`<button class="micro" id="m2" aria-label="Parler">${MICRO}</button>`:''}</div><div id="rep"></div>`);
  const q=$('#q'),vide=()=>{$('#rep').innerHTML=`<p class="lab">Tu peux dire ou écrire</p><div class="puces">${ex.map(e=>`<button>${esc(e)}</button>`).join('')}</div>`;$$('#rep button').forEach(b=>b.onclick=()=>{q.value=b.textContent;repondre(q.value)})};vide();q.oninput=()=>q.value.trim()?repondre(q.value):vide();if($('#m2'))$('#m2').onclick=ecouter;if(!voix)setTimeout(()=>q.focus({preventScroll:true}),360)}
function repondre(t,parle){const o=comprendre(t),z=$('#rep'),ligne=c=>`<button class="passe" data-i="${esc(c.id)}"><span class="plaque">${svg(c.d)}</span><span><b>${esc(c.nom)}</b><small>${c.f.length?(z=>z[0].toUpperCase()+z.slice(1))(phrase(age(der(c)))):'Jamais noté'}</small></span></button>`;let dire='';
  if(!o.r.length&&o.date){const l=S.c.filter(c=>part(c)>=1).sort((a,b)=>part(b)-part(a));z.innerHTML=`<p class="lab">${l.length?'Ce qui date le plus':'Rien ne date, tout est frais.'}</p>`+l.map(ligne).join('');dire=l.length?'Ce qui date : '+l.map(c=>c.nom).join(', '):'Rien ne date.'}
  else if(!o.r.length)z.innerHTML=`<p class="lab">Je n'ai rien à ce nom.</p><button class="gros" id="creer">Ajouter « ${esc(t.slice(0,28))} »</button>`;
  else{const c=o.r[0],d=c.f.length&&der(c);
    z.innerHTML=`<div class="reponse"><span class="plaque">${svg(c.d)}<canvas></canvas></span><div class="t"><span>${esc(c.nom)}</span>${o.fait?`<h2>${o.j>1?'Il y a '+duree(o.j):dit(o.j)} ?</h2><p class="doux" style="margin:0 0 12px">${long(moins(o.j))}</p><button class="gros" id="oui">Oui, note-le</button>`:`<h2>${d?dit(age(d)):'Jamais noté'}</h2><p class="doux" style="margin:0">${d?long(d):''}</p>`}</div></div>${o.r.length>1?`<p class="lab">Ou bien</p>${o.r.slice(1,5).map(ligne).join('')}`:''}`;
    voiler(z.querySelector('canvas'),part(c),graine(c.id));dire=o.fait?`Je note ${c.nom}, ${o.j>1?'il y a '+duree(o.j):dit(o.j)} ?`:`${c.nom}, ${d?phrase(age(d)):'jamais noté'}.`;const rp=z.querySelector('.reponse');if(o.fait)$('#oui').onclick=()=>{const pl=rp.querySelector('.plaque');nettoyer(pl.querySelector('canvas'));noter(c.id,moins(o.j),pl);$('#oui').disabled=true;$('#oui').textContent="C'est noté"};else rp.onclick=()=>fiche(c.id)}
  if($('#creer'))$('#creer').onclick=()=>forme(null,[t[0].toUpperCase()+t.slice(1,32),'etoile',0]);$$('[data-i]',z).forEach(b=>b.onclick=()=>fiche(b.dataset.i));
  if(parle&&dire&&S.son)try{const u=new SpeechSynthesisUtterance(dire);u.lang='fr-FR';speechSynthesis.cancel();speechSynthesis.speak(u)}catch{}}
/* La dictée du navigateur : pas proposée sur iPhone et iPad, où elle marche trop mal */
const IOS=/iP(hone|ad|od)/.test(navigator.userAgent)||navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1;
let oreille=null;
const RECO=!IOS&&(window.SpeechRecognition||window.webkitSpeechRecognition);
const etatMicro=()=>$$('.micro').forEach(m=>m.classList.toggle('ecoute',!!oreille));
function ecouter(){
  if(!RECO)return;if(oreille){oreille.stop();return}
  try{speechSynthesis.cancel()}catch{}
  const o=new RECO;o.lang='fr-FR';o.interimResults=true;o.maxAlternatives=1;
  o.onresult=e=>{const x=e.results[e.results.length-1],q=$('#q');if(!q||oreille!==o)return;q.value=x[0].transcript;if(x.isFinal)repondre(q.value,true)};
  o.onerror=e=>{if(e.error==='aborted')return;message(e.error==='not-allowed'?'Micro refusé, tu peux écrire ta question':e.error==='no-speech'?"Je n'ai rien entendu, touche le micro pour recommencer":e.error==='network'?'La voix a besoin du réseau, tu peux écrire':"Le micro n'a pas démarré, tu peux écrire")};
  o.onend=()=>{if(oreille===o){oreille=null;etatMicro()}};
  try{o.start();oreille=o;etatMicro()}catch{message("Le micro n'a pas démarré, tu peux écrire")}}
const taire=()=>{const o=oreille;oreille=null;o?.abort();etatMicro();try{speechSynthesis.cancel()}catch{}};

/* ---------- Réglages, sauvegarde, installation ---------- */
const interrupteur=(id,b,t,on)=>`<button class="inter" id="${id}" role="switch" aria-checked="${on}"><span><b>${b}</b><small>${t}</small></span><i></i></button>`;
const installee=()=>matchMedia('(display-mode:standalone)').matches||navigator.standalone===true;
let invite=null;
function installer(){
  if(invite){invite.prompt();invite.userChoice.finally(()=>{invite=null;if(ouverte($('#p-compte')))reglages()});return}
  feuille(`<h2>Installer l'appli</h2><p style="margin:0 0 16px">${IOS?"Dans Safari, touche le bouton Partager, puis « Sur l'écran d'accueil ».":"Ouvre le menu du navigateur (⋮), puis « Installer l'application » ou « Ajouter à l'écran d'accueil »."}</p><button class="gros" id="non">D'accord</button>`);$('#non').onclick=fermer}
function reglages(){
  const p=glisser('#p-compte','Réglages',`${COMPTE()}${RAPPELS()}${installee()?'':`<div class="bloc"><h3>Installer l'appli</h3><p>Elle s'ouvre depuis ton écran d'accueil et marche sans réseau.</p><button class="gros" id="inst" style="margin-top:12px">Installer</button></div>`}
  <div class="bloc">${interrupteur('son','Sons doux','Une note plus haute à chaque chose faite.',S.son)}${interrupteur('art','Articles du Carnet',"Un conseil de lecture sur la fiche, quand il y en a un.",S.carnet!==false)}<p class="lab" style="margin:14px 0 8px;color:var(--encre)">Thème</p><div class="puces">${[['','Auto'],['light','Clair'],['dark','Sombre']].map(([k,v])=>`<button data-t="${k}" aria-pressed="${S.teinte===k}">${v}</button>`).join('')}</div></div>
  <div class="bloc"><h3>Tes données</h3><p>${compteSB?'Ta liste est sur cet appareil et dans ton compte. La sauvegarde ne contient que tes choses perso.':'Sans compte, tout reste sur cet appareil. Garde un fichier de sauvegarde si tu changes de téléphone.'}</p><button class="gros" id="sauver" style="margin-top:12px" ${S.c.some(c=>!c.g)?'':'disabled'}>Enregistrer une sauvegarde</button><button class="clair" id="relire">Reprendre une sauvegarde</button></div>
  <div class="bloc" style="padding-block:6px"><a class="lien" href="confidentialite.html">Confidentialité</a><a class="lien" href="https://tiroirdeshabitudes.com/">Les autres applis du Tiroir</a><a class="lien" href="mailto:contact@tiroirdeshabitudes.com">Écrire au Tiroir</a></div>${COMPTE_BAS()}<p class="note">Version ${VERSION}</p>`);
  brancherCompte(p);brancherRappels();if($('#inst'))$('#inst').onclick=installer;
  $('#son').onclick=()=>{S.son=!S.son;garder();$('#son').setAttribute('aria-checked',S.son);if(S.son)sonFait()};
  $('#art').onclick=()=>{S.carnet=S.carnet===false;garder();$('#art').setAttribute('aria-checked',S.carnet)};
  $$('[data-t]',p).forEach(b=>b.onclick=()=>{S.teinte=b.dataset.t;garder();teinte();reglages()});
  $('#sauver').onclick=sauver;$('#relire').onclick=restaurer}
async function sauver(){
  const nom=`cetait-quand-${moins(0)}.json`,f=new File([JSON.stringify({appli:'cetait-quand',le:moins(0),v:2,vu:S.vu,son:S.son,teinte:S.teinte,carnet:S.carnet,but:S.but,b:S.b.filter(b=>!b.g),c:S.c.filter(c=>!c.g)},null,1)],nom,{type:'application/json'});
  if(IOS&&navigator.canShare?.({files:[f]}))try{await navigator.share({files:[f]});return}catch(e){if(e.name==='AbortError')return}
  const a=document.createElement('a');a.href=URL.createObjectURL(f);a.download=nom;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),20000);message(`Sauvegarde téléchargée : ${nom}`)}
function restaurer(){const i=document.createElement('input');i.type='file';i.accept='.json,application/json';i.onchange=async()=>{let n=null;try{const o=JSON.parse(await i.files[0].text());if(o?.appli==='cetait-quand')n=propre(o)}catch{}
  if(!n){message("Ce fichier n'est pas une sauvegarde de C'était quand ?");return}
  const perso=S.c.filter(c=>!c.g),mettre=()=>{const av=JSON.stringify(S),ids=new Map;
    // Ce qui n'est plus dans la liste revient sous un nouveau numéro : l'ancien peut servir ailleurs (un groupe, un autre compte)
    n.c.forEach(c=>{if(!perso.some(p=>p.id===c.id)){const i=crypto.randomUUID();ids.set(c.id,i);c.id=i}});
    n.b.forEach(b=>{const[i,j]=b.i.split(':');if(ids.has(i))b.i=ids.get(i)+':'+j;else if(!S.b.some(x=>x.i===b.i&&!x.g))b.i='v1:'+crypto.randomUUID();b.q=S.u});
    Object.assign(S,{vu:n.vu,son:n.son,teinte:n.teinte,carnet:n.carnet,but:n.but,c:[...S.c.filter(c=>c.g),...n.c],b:[...S.b.filter(b=>b.g),...n.b]});
    garder();teinte();retourTout();filtre='tout';page('accueil');message(`Sauvegarde reprise : ${n.c.length} chose${n.c.length>1?'s':''}`,[['Annuler',annulable(av)]])};
  if(!perso.length)return mettre();
  feuille(`<h2>Remplacer ta liste ?</h2><p style="margin:0 0 16px">La sauvegarde contient ${n.c.length} chose${n.c.length>1?'s':''}. Elle prendra la place de tes choses perso${S.g.length?', sans toucher à celles de tes groupes':''}.</p><button class="gros" id="okr">Remplacer</button><button class="clair" id="non">Garder ma liste</button>`);$('#non').onclick=fermer;$('#okr').onclick=()=>{fermer();mettre()}};i.click()}
/* Demande au navigateur de ne pas effacer les dates pour faire de la place */
let demande=false;const garderAuChaud=()=>{if(demande)return;demande=true;navigator.storage?.persist?.().catch(()=>{})};
function nommer(t,l,ph,b,ok,v=''){feuille(`<h2>${t}</h2><label for="champ" style="margin-top:0">${l}</label><input class="ch" type="text" id="champ" maxlength="28" autocomplete="off" placeholder="${ph}" value="${esc(v)}"><button class="gros" id="okn" style="margin-top:14px">${b}</button>`);const i=$('#champ');setTimeout(()=>i.focus({preventScroll:true}),200);const go=()=>{const n=i.value.trim();if(!n)return i.focus();fermer();ok(n)};$('#okn').onclick=go;i.onkeydown=e=>{if(e.key==='Enter')go()}}

/* ---------- Bocal ---------- */
let boucle=0;
const MINI=n=>{const t=['--p0','--p1','--p2','--p3','--p4','--p5'];return `<svg viewBox="0 0 46 58" aria-hidden="true"><path d="M10 8C4 12 3 17 3 22V48A8 8 0 0 0 11 56H35A8 8 0 0 0 43 48V22C43 17 42 12 36 8Z" fill="rgba(255,255,255,.45)" stroke="currentColor" stroke-width="2.500"/>${Array.from({length:n},(_,i)=>`<circle cx="${11+(i%3)*12}" cy="${49-Math.floor(i/3)*11}" r="5.500" fill="var(${t[i%6]})"/>`).join('')}<rect x="8" y="2" width="30" height="8" rx="3" fill="currentColor"/></svg>`};
let leBocal='';
function bocal(){
  if(leBocal&&!groupe(leBocal))leBocal='';
  const gr=groupe(leBocal),o=gr||S,l=auBocal(leBocal),b=l.map(x=>x.k),et=pleins(S.b,leBocal),reste=PLEIN-b.length,p=$('#p-bocal');
  p.innerHTML=`<div class="haut">${FILTRES(espaces(),leBocal)}<p class="avant" style="margin-top:8px">Bocal plein, ${gr?"on s'offre":"je m'offre"}</p><h2 class="trace">${TRACE}${esc(o.but||'Une surprise')}</h2><p style="margin:10px 0 0;color:var(--hautg)">Encore ${reste} chose${reste>1?'s':''} à faire. <button id="chbut" style="text-decoration:underline;font-weight:700;min-height:44px;color:var(--hautx)">${o.but?'Changer':'Choisir'} la récompense</button></p></div>
  <canvas id="jarre" role="img" aria-label="Bocal : ${b.length} sur ${PLEIN}"></canvas><p style="text-align:center;margin:0;font-weight:700">${b.length} sur ${PLEIN}</p><p class="doux" style="text-align:center;margin:2px 0 0">${b.length?'Secoue-le du doigt.':'Chaque chose faite ajoute une bulle.'}</p>
  ${gr&&gr.m.length>1&&b.length?`<div class="bloc"><h3>Qui l'a rempli</h3>${gr.m.map(m=>[m,l.filter(x=>x.q===m.id).length]).sort((a,b)=>b[1]-a[1]).map(([m,n])=>`<div class="ligne">${pastille(m.id)}<span style="flex:1">${m.id===S.u?'Toi':esc(m.nom||"Quelqu'un")}</span><small>${n} bulle${n>1?'s':''}</small></div>`).join('')}</div>`:''}
  <p class="lab">L'étagère${et>6?` : ${et} bocaux pleins`:''}</p><div class="etag">${et?MINI(9).repeat(Math.min(et,6)):'<span class="doux" style="padding-bottom:14px">Le premier bocal plein viendra ici.</span>'}</div>`;
  $$('.filtres button',p).forEach(b=>b.onclick=()=>{leBocal=b.dataset.f;bocal()});
  $('#chbut').onclick=()=>nommer('La récompense',`Quand le bocal est plein, ${gr?"on s'offre":"je m'offre"}`,'Un resto, une soirée jeux…','Choisir',n=>{(groupe(leBocal)||S).but=n;garder();bocal()},o.but);jarre(b)}
function jarre(b){const cv=$('#jarre'),w=cv.clientWidth,h=cv.clientHeight,k=Math.min(2,devicePixelRatio||1);if(!w)return;cv.width=w*k;cv.height=h*k;const x=cv.getContext('2d');x.scale(k,k);const n=++boucle,L=Math.min(250,w-40),g=(w-L)/2,d=g+L,ht=34,f=h-14,r=L*.092,enc=getComputedStyle(H).getPropertyValue('--encre'),cs=[0,1,2,3,4,5].map(coul);
  const B=b.map((o,i)=>{const X=g+r+((i*61)%97)/97*(L-2*r),Y=calme?f-r-Math.floor(i/5)*r*1.8:-r-i*26;return{x:X,y:Y,px:X,py:Y,a:i,c:cs[o%6]}});let t0=0,doigt=null;
  const trace=()=>{x.beginPath();x.moveTo(g+30,ht);x.bezierCurveTo(g+4,ht+16,g,ht+34,g,ht+58);x.lineTo(g,f-34);x.quadraticCurveTo(g,f,g+34,f);x.lineTo(d-34,f);x.quadraticCurveTo(d,f,d,f-34);x.lineTo(d,ht+58);x.bezierCurveTo(d,ht+34,d-4,ht+16,d-30,ht);x.closePath()};
  const pas=()=>{if(n!==boucle||!cv.isConnected||onglet!=='bocal')return;t0++;let mouv=0;for(const p of B){let vx=(p.x-p.px)*.985,vy=(p.y-p.py)*.985;p.px=p.x;p.py=p.y;p.x+=vx;p.y+=vy+.34;p.a+=vx*.04;mouv+=Math.abs(vx)+Math.abs(vy);if(doigt){const dx=p.x-doigt.x,dy=p.y-doigt.y,q=Math.hypot(dx,dy)||1;if(q<70){p.x+=dx/q*3+doigt.vx*.12;p.y+=dy/q*3-1.200}}}
   for(let s=0;s<6;s++){for(let i=0;i<B.length;i++)for(let j=i+1;j<B.length;j++){const p=B[i],q=B[j],dx=q.x-p.x,dy=q.y-p.y,e=Math.hypot(dx,dy)||.01,m=2*r-e;if(m>0){const X=dx/e*m*.5,Y=dy/e*m*.5;p.x-=X;p.y-=Y;q.x+=X;q.y+=Y}}
    for(const p of B){if(p.x<g+r+3)p.x=g+r+3;if(p.x>d-r-3)p.x=d-r-3;if(p.y>f-r-3){p.y=f-r-3;p.px+=(p.x-p.px)*.12}if(p.y>ht&&p.y<ht+r&&p.py>ht+r)p.y=ht+r;const c=34;if(p.y>f-c){const cx=p.x<g+c?g+c:p.x>d-c?d-c:0;if(cx){const dx=p.x-cx,dy=p.y-(f-c),e=Math.hypot(dx,dy),M=c-r-3+6;if(e>Math.max(6,M)&&M>0){p.x=cx+dx/e*M;p.y=f-c+dy/e*M}}}}}
   x.clearRect(0,0,w,h);trace();x.fillStyle=nuit()?'rgba(255,255,255,.07)':'rgba(255,255,255,.5)';x.fill();for(const p of B){x.save();x.translate(p.x,p.y);x.rotate(p.a*.3);STYLE.bille(x,r,p.c);x.restore()}trace();x.strokeStyle=enc;x.lineWidth=5;x.stroke();x.fillStyle=enc;x.beginPath();x.roundRect(g+24,12,L-48,22,7);x.fill();x.strokeStyle='rgba(255,255,255,.65)';x.lineWidth=6;x.lineCap='round';x.beginPath();x.moveTo(g+15,ht+66);x.lineTo(g+15,ht+126);x.stroke();
   if(calme&&t0>90)return;if(t0<150||mouv>B.length*.5||doigt)requestAnimationFrame(pas);else endormi=true};let endormi=false;const reveille=()=>{if(endormi){endormi=false;t0=100;requestAnimationFrame(pas)}};requestAnimationFrame(pas);
  const bouge=e=>{const c=cv.getBoundingClientRect(),X=e.clientX-c.left,Y=e.clientY-c.top;doigt={x:X,y:Y,vx:doigt?Math.max(-40,Math.min(40,X-doigt.x)):0};reveille()};cv.onpointerdown=e=>{try{cv.setPointerCapture(e.pointerId)}catch{}bouge(e)};cv.onpointermove=e=>{if(doigt)bouge(e)};cv.onpointerup=cv.onpointercancel=()=>doigt=null}

/* ---------- Ajouter / modifier ---------- */
$('#plus').onclick=()=>{$('#toast').classList.remove('la');const l=idees();
  const p=glisser('#p-idees','Que veux-tu retenir ?',`<button class="gros" id="libre" style="margin:16px 0 4px">Écrire la mienne</button>${l.length?`<p class="lab">Ou prends une idée</p>${TUILES(l)}`:''}`);
  $('#p-idees #libre').onclick=()=>forme(null,['','etoile',0]);brancher(p)};
let F=null;
function forme(c,m){
  F=c?{id:c.id,nom:c.nom,d:c.d,env:c.env||0,sais:[...(c.sais||[])],g:c.g}:{nom:m[0],d:m[1],env:m[2]||0,sais:[...(m[3]||[])],q:'0',g:filtre!=='tout'&&groupe(filtre)?filtre:''};
  const laFois=`<p class="lab">La dernière fois</p><div class="puces">${[...JOURS,['Je ne sais plus','']].map(j=>`<button data-q="${j[1]}" aria-pressed="${String(j[1])===F.q}">${j[0]}</button>`).join('')}</div><label for="qd">Ou un jour précis</label><input class="ch" type="date" id="qd" max="${moins(0)}">`,
    choix=RYTHMES.some(x=>x[1]===F.env)?RYTHMES:[...RYTHMES,[duree(F.env),F.env]];
  const p=glisser('#p-forme',F.id?'Modifier':'Nouvelle chose',`<label for="nom">Son nom</label><input class="ch" type="text" id="nom" maxlength="32" autocomplete="off" placeholder="Changer la litière" value="${esc(F.nom)}">
  ${S.g.length?`<p class="lab">Pour qui</p><div class="puces">${espaces().map(([k,n])=>`<button data-g="${esc(k)}" aria-pressed="${k===F.g}">${k?esc(n):'Moi'}</button>`).join('')}</div>${c?.g?'<p class="doux">Si tu changes, les autres membres ne la verront plus.</p>':''}`:''}
  <p class="lab">Son dessin</p><div class="dessins">${cles.map(k=>`<button data-d="${k}" aria-label="Dessin ${k}" aria-pressed="${k===F.d}"><span class="plaque">${svg(k)}</span></button>`).join('')}</div>
  ${F.id?'':laFois}
  <p class="lab">Environ tous les combien ?</p>${c&&appris(c)?`<p class="doux" style="margin:0">J'ai appris ton rythme : tous les ${duree(rythme(c))}.</p>`:`<div class="puces">${choix.map(x=>`<button data-e="${x[1]}" aria-pressed="${x[1]===F.env}">${x[0]}</button>`).join('')}</div><p class="doux">Juste pour commencer : après trois fois, l'appli suit tes vraies dates.</p>`}
  <p class="lab">En quelle saison</p><div class="puces"><button data-s="t" aria-pressed="${!F.sais.length}">Toute l'année</button>${SAIS.map((v,i)=>`<button data-s="${i}" aria-pressed="${F.sais.includes(i)}">${v}</button>`).join('')}</div>
  ${F.id?`<button class="clair" id="suppr" style="margin-top:22px">${c.g?'Supprimer pour tout le groupe':'Supprimer de la liste'}</button>`:''}`,`<button class="gros" id="valider" ${F.nom.trim()?'':'disabled'}>${F.id?'Enregistrer':'Ajouter'}</button>`);
  const un=(s,cl,f)=>$$(s,p).forEach(b=>b.onclick=()=>{$$(s,p).forEach(z=>z.setAttribute('aria-pressed',z===b));f(b.dataset[cl])});
  un('[data-d]','d',v=>F.d=v);un('[data-g]','g',v=>F.g=v);un('[data-e]','e',v=>F.env=+v);un('[data-q]','q',v=>{F.q=v;F.date='';$('#qd').value=''});
  $$('[data-s]',p).forEach(b=>b.onclick=()=>{const v=b.dataset.s;if(v==='t')F.sais=[];else{const i=+v;F.sais=F.sais.includes(i)?F.sais.filter(z=>z!==i):[...F.sais,i];if(F.sais.length===4)F.sais=[]}$$('[data-s]',p).forEach(z=>z.setAttribute('aria-pressed',z.dataset.s==='t'?!F.sais.length:F.sais.includes(+z.dataset.s)))});
  $('#nom').oninput=e=>{F.nom=e.target.value;$('#valider').disabled=!F.nom.trim()};
  if(!F.id)$('#qd').onchange=e=>{F.date=e.target.value;if(F.date)$$('[data-q]',p).forEach(z=>z.setAttribute('aria-pressed',false))};
  else $('#suppr').onclick=()=>{const av=JSON.stringify(S),n=F.nom;S.c=S.c.filter(z=>z.id!==F.id);garder();retourTout();tout();message(`${n} : supprimé`,[['Annuler',annulable(av)]])};
  $('.dessins').scrollLeft=Math.max(0,p.querySelector('[data-d][aria-pressed=true]').offsetLeft-130);
  $('#valider').onclick=()=>{const f=F,nom=f.nom.trim();if(!nom)return;const g=groupe(f.g)?f.g:'';if(f.id){const x=trouve(f.id);if(!x){retourTout();return message(`${nom} n'est plus dans la liste`)}if(!g)x.q={},x.m={};else if(!x.g)x.f.forEach(j=>x.q[j]=S.u);Object.assign(x,{nom,d:f.d,env:f.env,sais:f.sais,g});garder();retour('#p-forme');tout();return}
   const date=f.date&&f.date<=moins(0)?f.date:f.q===''||f.q==null?null:moins(+f.q);S.c.push({id:crypto.randomUUID(),g,nom,d:f.d,env:f.env,sais:f.sais,f:date?[date]:[],q:g&&date?{[date]:S.u}:{},m:{}});if(filtre!=='tout')filtre=g;garder();garderAuChaud();retourTout();page('accueil');message(`${nom} : ajouté`)}}

/* ---------- Journal ---------- */
function journal(){const v=S.c,t=v.flatMap(c=>c.f.map(s=>({c,s}))).sort((a,b)=>a.s<b.s?1:-1).slice(0,40),m=v.flatMap(c=>c.f).filter(s=>age(s)<30).length;let av='';
  $('#p-journal').innerHTML=`<div class="haut"><p class="avant" style="margin-top:8px">Ces 30 derniers jours</p><h2 class="trace" style="font-size:min(var(--t1),5.600vw,23px)">${TRACE}${coups(m)}</h2></div>`+t.map(({c,s})=>{const n=age(s),g=n<2?dit(n):n<7?'Cette semaine':fr(s,{month:'long',year:'numeric'}),h=g!==av?`<h3 class="jour">${g[0].toUpperCase()+g.slice(1)}</h3>`:'';av=g;return h+`<button class="passe" data-id="${esc(c.id)}"><span class="plaque">${svg(c.d)}</span><span><b>${esc(c.nom)}</b><small>${long(s)}${c.g?', '+esc(parQui(c.q[s])):''}</small></span></button>`}).join('')+(t.length?'':'<p class="doux">Tout ce que tu noteras apparaîtra ici.</p>');
  $$('.passe',$('#p-journal')).forEach(b=>b.onclick=()=>fiche(b.dataset.id))}
function page(n){onglet=n;['accueil','bocal','journal'].forEach(k=>$('#p-'+k).hidden=k!==n);$$('.menu nav button').forEach(b=>b.dataset.p===n?b.setAttribute('aria-current','page'):b.removeAttribute('aria-current'));$('#toast').classList.remove('la');if(n==='journal')journal();else if(n==='bocal')bocal();else{trier();accueil()}}
$$('.menu nav button').forEach(b=>b.onclick=()=>page(b.dataset.p));
addEventListener('keydown',e=>{if(e.key==='Escape')reculer()});

/* ---------- Clair et sombre ---------- */
const mq=matchMedia('(prefers-color-scheme:dark)');let pret=false;
const teinte=()=>{const v=(S.teinte||(mq.matches?'dark':'light'))==='dark'?'1':'0';$('#couleur').content=v==='1'?'#13151d':'#f8f6f0';if(H.dataset.nuit===v)return;H.dataset.nuit=v;if(pret)tout()};
mq.addEventListener('change',teinte);

/* ---------- Ouverture : l'écran est essuyé d'un coup d'éponge ---------- */
function intro(){
  $$('.gint').forEach(e=>e.remove());let cv=$('#intro');if(calme){cv?.remove();return}if(cv)cv.remove();cv=document.createElement('canvas');cv.id='intro';$('#tel').append(cv);
  const w=cv.clientWidth,h=cv.clientHeight;voiler(cv,2,5);const x=cv.getContext('2d');x.globalCompositeOperation='destination-over';x.fillStyle=STYLE.plein[nuit()?1:0];x.fillRect(0,0,w,h);
  const ep=document.createElement('div');ep.className='outil gint';ep.style.cssText='z-index:21;width:150px;height:106px;margin:-53px 0 0 -75px';ep.innerHTML=`<svg viewBox="0 0 62 44" width="150" height="106">${STYLE.outil}</svg>`;$('#tel').append(ep);
  const pts=[[-.25,.12],[1.15,.2],[-.15,.48],[1.15,.56],[-.15,.86],[1.3,.94]],T=1100;let t0,pr=null;
  const pas=t=>{if(!cv.isConnected)return;t0??=t;const q=Math.min(1,(t-t0)/T),e=q*(pts.length-1),i=Math.min(pts.length-2,Math.floor(e)),u=e-i,s=u*u*(3-2*u),a=pts[i],b=pts[i+1],p=[(a[0]+(b[0]-a[0])*s)*w,(a[1]+(b[1]-a[1])*s)*h];frotter(cv,pr||p,p,h*.3);pr=p;ep.style.left=p[0]+'px';ep.style.top=p[1]+'px';if(q<1)requestAnimationFrame(pas);else{ep.remove();cv.animate([{opacity:1},{opacity:0}],180).onfinish=()=>cv.remove();montrer()}};requestAnimationFrame(pas)}
function montrer(){const v=$('.vign');if(!v||S.vu)return;const ep=document.createElement('div');ep.className='outil';ep.innerHTML=`<svg viewBox="0 0 62 44" width="62" height="44">${STYLE.outil}</svg>`;const w=v.clientWidth;ep.style.top='60px';v.append(ep);ep.animate([{left:'-34px'},{left:w*.42+'px',offset:.4},{left:w*.3+'px',offset:.55},{left:w*.42+'px',offset:.7},{left:'-34px'}],{duration:1700,easing:'ease-in-out',delay:250,fill:'both'}).onfinish=()=>ep.remove()}

/* ---------- Départ ---------- */
const params=new URLSearchParams(location.search),veutInstaller=params.has('installer');
if(veutInstaller)history.replaceState(null,'',location.pathname);
if(S.c.length||S.b.length)garder(false);// une liste de la 1.0 est réécrite au nouveau format
teinte();page('accueil');pret=true;intro();lireCarnet();
if(trouve(params.get('chose')))fiche(params.get('chose'));// ouverte depuis un rappel
demarrerCompte();
let largeur=innerWidth,jourVu=moins(0);
addEventListener('resize',()=>{if(innerWidth!==largeur){largeur=innerWidth;if(!F)tout()}});
/* Appli restée ouverte : les jours ont passé, la poussière aussi */
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&jourVu!==moins(0)){jourVu=moins(0);if(!F)tout()}});
/* La même appli ouverte dans un autre onglet : on reprend ce qu'il a enregistré */
addEventListener('storage',e=>{if(e.key!==CLE)return;const n=charger();if(n){S=n;teinte();if(!F)tout()}});
addEventListener('beforeinstallprompt',e=>{e.preventDefault();invite=e;if(ouverte($('#p-compte')))reglages();if(veutInstaller&&!ouverte($('#voile')))proposer()});
function proposer(){feuille(`<h2>Installer l'appli</h2><p style="margin:0 0 16px">Elle s'ouvre depuis ton écran d'accueil et marche sans réseau.</p><button class="gros" id="okinst">Installer</button><button class="clair" id="non">Plus tard</button>`);$('#non').onclick=fermer;$('#okinst').onclick=()=>{fermer();installer()}}
if(veutInstaller&&!installee())setTimeout(()=>{if(!invite&&!ouverte($('#voile')))installer()},3500);

/* ---------- Hors réseau et mises à jour ---------- */
if('serviceWorker' in navigator&&/^https?:$/.test(location.protocol))addEventListener('load',async()=>{try{
  const reg=await navigator.serviceWorker.register('sw.js');
  const dire=()=>{if($('.maj'))return;const b=document.createElement('div');b.className='maj';b.setAttribute('role','status');b.innerHTML='<span>Nouvelle version prête</span><button>Mettre à jour</button>';b.querySelector('button').onclick=()=>reg.waiting?reg.waiting.postMessage('SKIP_WAITING'):location.reload();$('#tel').append(b)};
  if(reg.waiting&&navigator.serviceWorker.controller)dire();
  reg.addEventListener('updatefound',()=>{const w=reg.installing;w?.addEventListener('statechange',()=>{if(w.state==='installed'&&navigator.serviceWorker.controller)dire()})});
  navigator.serviceWorker.addEventListener('message',e=>{const id=e.data?.fiche;if(id&&trouve(id)&&!F){page('accueil');fiche(id)}});
  let premiere=!navigator.serviceWorker.controller;
  navigator.serviceWorker.addEventListener('controllerchange',()=>{if(premiere){premiere=false;return}location.reload()});
  document.addEventListener('visibilitychange',()=>{if(!document.hidden)reg.update().catch(()=>{})})}catch{}});
