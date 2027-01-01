// Parties jouées, affichées sur la page de l'appli. totaux_parties() ne répond rien avant 100 parties : le bloc reste alors caché.
(async()=>{
  const bloc=document.getElementById('compteur');if(!bloc)return;
  const JEUX={x01:'X01',cricket:'Cricket',killer:'Killer',shanghai:'Shanghai',baseball:'Baseball',moitie:'Halve-It',gotcha:'Gotcha',golf:'Golf',atc:'Cadran',countup:'Count-up',finish:'Finish',secteur:'Secteur',bobs:'Bob’s 27',cent21:'121'};
  try{
    const r=await fetch('https://hixtbrwowdwakgfgfudy.supabase.co/rest/v1/rpc/totaux_parties',{headers:{apikey:'sb_publishable_KYvGRMUD-PLFOS8tV37jYw_qSRP4pxc'},credentials:'omit'});
    const t=r.ok&&await r.json();
    if(!t||!(t.parties>0))return;
    const mettre=(k,v)=>{bloc.querySelector(`[data-c="${k}"]`).textContent=v;};
    mettre('parties',Number(t.parties).toLocaleString('fr-FR'));
    mettre('flechettes',Number(t.flechettes).toLocaleString('fr-FR'));
    mettre('jeu',JEUX[t.jeu]||t.jeu);
    bloc.hidden=false;
  }catch(e){}
})();
