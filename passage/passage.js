// Passage d'une page à l'autre : relie la carte ou le tiroir touché au haut de la page qu'il ouvre (styles : passage.css).
// Chargé dans le <head>, sans defer : « pagereveal » arrive avant le premier affichage.
(()=>{
  if(!('onpagereveal' in window))return;
  const CLE='passage',chemin=u=>new URL(u,location.href).pathname.replace(/index\.html$/,'');
  const q=(e,s)=>e&&e.querySelector(s);
  let touche=null,poses=[];
  // Côté page : le grand bandeau, son image, et ce qui passe devant
  const page=()=>{
    const fond=q(document,'.app-bandeau,.bandeau,.carnet .tiroir>.facade,#facade');
    return fond&&{'p-fond':fond,'p-image':q(fond,'.logo-appli,figure svg'),'p-devant':q(document,'.app-page .captures,.article .bref')};
  };
  // Côté lien : le tiroir de la commode, la carte d'un article ou d'une appli, la fiche dépliée
  const carte=a=>{
    const bloc=a.closest('.tiroir[data-t],.lire,.page,.rangee .fiche,.autres a,.grow.fiche');
    if(!bloc)return null;
    return {'p-fond':q(bloc,':scope>.facade')||bloc,'p-image':q(bloc,'.vue svg,.nom img,.logo-appli')};
  };
  const visible=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.bottom>0&&r.top<innerHeight;};
  const enlever=()=>{poses.forEach(e=>e.style.viewTransitionName='');poses=[];};
  const poser=noms=>{enlever();noms={'p-marque':q(document,'.ent .marque'),...noms};for(const n in noms){const e=noms[n];if(e&&visible(e)){e.style.viewTransitionName=n;poses.push(e);}}};
  const apres=t=>t.finished.catch(()=>{}).then(enlever);

  addEventListener('click',e=>{touche=e.target.closest?.('a[href]')||null;},true);

  addEventListener('pageswap',e=>{
    let note={de:chemin(location.href)};
    if(e.viewTransition){
      const vers=e.activation?.entry?.url,lien=touche&&(!vers||chemin(touche.href)===chemin(vers))?touche:null;
      const c=lien&&carte(lien);
      note.carte=!!c;poser(c||page());note.noms=poses.map(e=>e.style.viewTransitionName);apres(e.viewTransition);
    }
    touche=null;
    try{sessionStorage.setItem(CLE,JSON.stringify(note));}catch{}
  });

  addEventListener('pagereveal',e=>{
    enlever();
    if(!e.viewTransition)return;
    let note={};try{note=JSON.parse(sessionStorage.getItem(CLE))||{};}catch{}
    if(!note.de)return;
    const ici=chemin(location.href),niveau=p=>p.split('/').length;
    document.documentElement.dataset.passage=niveau(ici)<niveau(note.de)?'referme':'ouvre';
    // On ne relie que ce qui existait sur la page quittée ; « p-devant » suit le bandeau
    const relier=noms=>{noms={...noms};for(const n of ['p-marque','p-fond','p-image','p-devant'])if(!(note.noms||[]).includes(n==='p-devant'?'p-fond':n))noms[n]=null;poser(noms);};
    relier(note.carte?page():null);
    if(!note.carte)for(const a of document.querySelectorAll('a[href]')){
      if(a.origin!==location.origin||chemin(a.href)!==note.de)continue;
      const c=carte(a);
      if(c&&visible(c['p-fond'])){relier(c);break;}
    }
    apres(e.viewTransition);
  });
})();
