// Moteur des parties expliquées : un scénario (belote.js…) donne une suite d'étapes, chaque étape une ou plusieurs images de la table.
// État d'une image : mains[4], pli[], tas[2], pioche[], retourne, points[2], dit, actif, atout, valeurs, compte…
// Places : 0 vous (en bas), 1 à droite, 2 en face, 3 à gauche. On joue dans le sens inverse des aiguilles d'une montre.
(function(){
const MOTIF={S:"M10 1C16 7 20 9 18 13 16 16 13 15 11 13L13 19H7L9 13C7 15 4 16 2 13 0 9 4 7 10 1Z",H:"M10 18C2 12 0 8 2 4.5 4 1.5 8 2 10 6 12 2 16 1.5 18 4.5 20 8 18 12 10 18Z",D:"M10 0 18 10 10 20 2 10Z",C:"M10 1a4.5 4.5 0 0 1 4 6.500 4.500 4.500 0 1 1-3 6.500L13 19H7l2-5a4.500 4.500 0 1 1-3-6.500A4.500 4.500 0 0 1 10 1Z"};
const NOM={S:"pique",H:"cœur",D:"carreau",C:"trèfle"},VAL={7:"7",8:"8",9:"9",X:"10",V:"valet",D:"dame",R:"roi",A:"as"};
const motif=(s,k="")=>`<svg viewBox="0 0 20 20" ${k}><path d="${MOTIF[s]}" fill="currentColor"/></svg>`;
// Figures : un buste, et la coiffe qui distingue le valet, la dame et le roi
const COIFFE={R:'<path d="M8 13 6 2l6 5 4.500-6L21 7l6-5-2 11z" fill="#e0a52e"/>',D:'<path d="M8 25C5 12 10 6 16.500 6S28 12 25 25z" fill="#7a4a24"/><path d="M10 9l1-6 5.500 4L22 3l1 6z" fill="#e0a52e"/>',V:'<path d="M7 13C8 5 25 5 26 13z" fill="currentColor"/><path d="M24 9c5-1 6-6 5-9-5 1-7 5-5 9z" fill="#e0a52e"/>'};
const figure=v=>`<svg viewBox="0 0 33 44">${v==="D"?COIFFE.D:""}<path d="M1 44c0-12 7-16 15.500-16S32 32 32 44z" fill="currentColor"/><path d="M12 28l4.500 8 4.500-8z" fill="#e0a52e"/><circle cx="16.500" cy="19" r="8.500" fill="#f6d9b8"/><path d="M13 18v2M20 18v2" stroke="#1f2a44" stroke-width="1.800" stroke-linecap="round"/>${v==="R"?'<path d="M8.500 21c1 11 15 11 16 0-4 3-12 3-16 0z" fill="#8a8f9c"/>':'<path d="M14 23.500q2.500 2 5 0" stroke="#1f2a44" stroke-width="1.500" fill="none" stroke-linecap="round"/>'}${v==="D"?"":COIFFE[v]}</svg>`;
const nomCarte=c=>`${VAL[c[0]]} de ${NOM[c[1]]}`;
const calme=matchMedia("(prefers-reduced-motion:reduce)");
function Partie(el,S){
  let n=0,f=0,ouvert=false,attente=null,avis=null;
  const chaps=[...new Set(S.etapes.map(e=>e.chap))];
  el.innerHTML=`<div class="pa-score"><div>Nous <b>0</b></div><span class="pa-atout"></span><div>Eux <b>0</b></div></div>
<div class="pa-table" role="group" aria-label="La table de jeu"><div class="pa-camp">Eux</div><div class="pa-camp">Nous</div>${S.joueurs.map(j=>`<div class="pa-nom">${j}<small></small></div>`).join("")}<div class="pa-dit"></div>
<button class="pa-oeil" type="button" aria-pressed="false" aria-label="Voir toutes les mains" title="Voir toutes les mains"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg></button></div>
<div class="pa-bas"><div class="pa-chap">${chaps.map(c=>`<button type="button">${c}</button>`).join("")}</div><div class="pa-txt" aria-live="polite"></div>
<div class="pa-cmd"><button type="button" class="pa-prec" aria-label="Étape précédente">‹</button><button type="button" class="pa-suiv"></button><span class="pa-num"></span></div></div>`;
  const q=s=>el.querySelector(s),qa=s=>[...el.querySelectorAll(s)];
  const table=q(".pa-table"),txt=q(".pa-txt"),noms=qa(".pa-nom"),dit=q(".pa-dit"),suiv=q(".pa-suiv"),oeil=q(".pa-oeil"),scores=qa(".pa-score b"),camps=qa(".pa-camp"),bchap=qa(".pa-chap button");
  const E={};
  for(const c of S.cartes){const d=E[c]=document.createElement("div");d.className="pa-carte";
    d.innerHTML=`<div><div class="pa-face${"HD".includes(c[1])?" rouge":""}"><span>${c[0]==="X"?"10":c[0]}${motif(c[1])}</span>${"VDR".includes(c[0])?figure(c[0]):motif(c[1])}</div><div class="pa-dos"></div></div><div class="pa-pts"></div>`;
    d.onclick=()=>choisir(c);d.onkeydown=e=>{if(e.key==="Enter"||e.key===" "){e.preventDefault();choisir(c)}};table.append(d)}
  const etape=()=>S.etapes[n],fini=()=>f===etape().images.length-1,question=()=>fini()&&etape().question;
  function dessiner(){
    const s=etape().images[f],W=table.clientWidth,H=table.clientHeight,L=60,T=87,gr=W<600;
    const k0=gr?Math.min(1,W/370):1.2,k1=gr?.62:.74,kp=gr?.9:1.05,cx=W/2,cy=H*(gr?.46:.47);
    const pos={};let z=1;const met=(c,x,y,k,vue,o={})=>{pos[c]={x:x-L*k/2,y,k,vue,z:z++,...o}};
    s.pioche.forEach((c,i)=>met(c,s.retourne?cx-L*.62:cx-i*.25,cy-T/2*kp-i*.3,kp,false));
    if(s.retourne)met(s.retourne,cx+L*.62,cy-T/2*kp,kp,true);
    const rang=T*k1+(gr?14:22),haut=[(gr?36:46)+2*rang+(gr?26:34),gr?36:46];
    if(s.compte){[1,0].forEach(e=>{const l=S.trier(s.tas[e],s.atout),par=Math.min(10,Math.ceil(l.length/2)),pas=Math.min((W-24-L*k1)/(par-1),L*k1+8),y0=haut[e];
        l.forEach((c,i)=>{const r=Math.floor(i/par),nb=Math.min(par,l.length-r*par);met(c,cx+(i%par-(nb-1)/2)*pas,y0+r*rang,k1,true,{pts:true})})})}
    else s.tas.forEach((l,e)=>l.forEach((c,i)=>met(c,(e?26:W*(gr?.24:.2))+i*.4,(e?12:H-T*k0-(gr?54:66))-i*.3,.42,false)));
    s.mains.forEach((m,p)=>{const l=S.trier(m,s.atout),nb=l.length;l.forEach((c,i)=>{const v=ouvert||!p;
      if(!p){const pas=Math.min(L*k0+4,(W-20-L*k0)/Math.max(1,nb-1));met(c,cx+(i-(nb-1)/2)*pas,H-T*k0-(s.valeurs?18:10),k0,true,{pts:s.valeurs,choix:!!question()})}
      else if(p===2){const pas=gr?15:32;met(c,cx+(i-(nb-1)/2)*pas,36,k1,v)}
      else{const pas=gr?14.5:23;met(c,p===1?W-8-L*k1/2:8+L*k1/2,H*(gr?.27:.22)+i*pas,k1,v,{cote:true})}})});
    const DEC=[[0,.36],[.98,0],[0,-.36],[-.98,0]];
    s.pli.forEach(([p,c])=>met(c,cx+DEC[p][0]*L*kp,cy-T/2*kp+DEC[p][1]*T*kp,kp,true,{gagne:s.gagnant===p}));
    for(const c in E){const d=E[c],o=pos[c];if(!o)continue;d.style.transform=`translate(${o.x}px,${o.y}px) scale(${o.k})`;d.style.transformOrigin="0 0";d.style.zIndex=o.z+(o.gagne?40:0);
      d.classList.toggle("vue",!!o.vue);d.classList.toggle("choix",!!o.choix);d.classList.toggle("gagne",!!o.gagne);d.classList.toggle("pts",!!o.pts);d.classList.toggle("cote",!!o.cote);
      if(o.pts){const v=S.valeur(c,s.atout);d.lastChild.textContent=v;d.classList.toggle("nul",!v)}
      if(o.choix){d.tabIndex=0;d.setAttribute("role","button");d.setAttribute("aria-label","Jouer le "+nomCarte(c).replace(/^le /,""))}else{d.removeAttribute("tabindex");d.removeAttribute("role");d.removeAttribute("aria-label")}
      if(o.vue)d.removeAttribute("aria-hidden");else d.setAttribute("aria-hidden","true")}
    noms.forEach((e,p)=>{e.style.display=s.compte?"none":"";e.classList.toggle("actif",s.actif===p);e.lastChild.textContent=p===s.preneur?"a pris":p===S.donneur?"donneur":"";
      const w=e.offsetWidth,h=e.offsetHeight,x=[cx-w/2,W-8-w,cx-w/2,8][p],y=[H-T*k0-(s.valeurs?18:10)-h-7,H*(gr?.27:.22)-h-6,7,H*(gr?.27:.22)-h-6][p];e.style.left=x+"px";e.style.top=y+"px"});
    dit.classList.toggle("vu",!!s.dit);if(s.dit){const[p,t]=s.dit;dit.textContent=t;const w=dit.offsetWidth;dit.style.left=[cx-w/2,W-w-L*k1-16,cx-w/2,L*k1+16][p]+"px";dit.style.top=[H-T*k0-86,H*.36,36+T*k1+6,H*.36][p]+"px"}
    camps.forEach((e,i)=>{e.classList.toggle("vu",!!s.compte);e.style.top=haut[1-i]-25+"px"});
    scores.forEach((e,i)=>e.textContent=s.points[i]);
    const a=q(".pa-atout");a.classList.toggle("vu",!!s.atout);if(s.atout)a.innerHTML=`Atout <i>${{H:"♥",D:"♦",S:"♠",C:"♣"}[s.atout]}</i>`;
    oeil.style.display=s.compte?"none":"";
  }
  const contenu=e=>`<h3>${e.titre}</h3>${e.texte}`;
  function ecrire(){const e=etape();txt.innerHTML=contenu(e)+(avis?`<p class="avis">${avis}</p>`:"");
    suiv.textContent=n===S.etapes.length-1?"Revoir la donne":n===0?"Commencer":e.question?"Jouer pour moi":"Suivant";
    q(".pa-prec").disabled=!n;q(".pa-num").textContent=`${n+1} / ${S.etapes.length}`;
    bchap.forEach((b,i)=>{const l=S.etapes.map((x,j)=>x.chap===chaps[i]?j:-1).filter(j=>j>=0);b.style.setProperty("--p",Math.max(0,Math.min(1,(n-l[0]+1)/l.length))*100+"%");e.chap===chaps[i]?b.setAttribute("aria-current","step"):b.removeAttribute("aria-current")})}
  function lire(){clearTimeout(attente);dessiner();if(!fini())attente=setTimeout(()=>{f++;lire()},etape().images[f].pause||720)}
  function aller(i,anime){clearTimeout(attente);n=i;avis=null;f=anime&&!calme.matches?0:etape().images.length-1;ecrire();lire()}
  function avancer(){if(!fini()){f=etape().images.length-1;return lire()}n===S.etapes.length-1?aller(0):aller(n+1,true)}
  function choisir(c){const k=question();if(!k||!etape().images[f].mains[0].includes(c))return;if(c===k.carte)return aller(n+1,true);
    avis=k.non(c);ecrire();E[c].classList.remove("non");void E[c].offsetWidth;E[c].classList.add("non")}
  suiv.onclick=avancer;q(".pa-prec").onclick=()=>n&&aller(n-1);
  oeil.onclick=()=>{ouvert=!ouvert;oeil.setAttribute("aria-pressed",ouvert);dessiner()};
  bchap.forEach((b,i)=>b.onclick=()=>aller(S.etapes.findIndex(e=>e.chap===chaps[i]),true));
  el.addEventListener("keydown",e=>{if(e.key==="ArrowRight"){e.preventDefault();avancer()}if(e.key==="ArrowLeft"&&n){e.preventDefault();aller(n-1)}});
  // La zone de texte garde la hauteur de la plus longue étape : les boutons ne bougent pas
  let largeur=0;const mesurer=()=>{if(table.clientWidth===largeur)return;largeur=table.clientWidth;const g=txt.innerHTML;txt.style.minHeight="";let m=0;for(const e of S.etapes){txt.innerHTML=contenu(e)+(e.question?`<p class="avis">${e.question.long}</p>`:"");m=Math.max(m,txt.offsetHeight)}txt.innerHTML=g;txt.style.minHeight=m+"px";dessiner()};
  aller(0);mesurer();new ResizeObserver(mesurer).observe(table);document.fonts&&document.fonts.ready.then(()=>{largeur=0;mesurer()});
  return{aller,avancer};
}
window.Partie=Partie;window.PartieCartes={NOM,VAL,nomCarte};
})();
