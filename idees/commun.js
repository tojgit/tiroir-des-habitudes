// Ce que la page publique et la page de tri ont en commun
const SB='https://hixtbrwowdwakgfgfudy.supabase.co',CLE='sb_publishable_KYvGRMUD-PLFOS8tV37jYw_qSRP4pxc';
const $=i=>document.getElementById(i),ech=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const RACINE=document.currentScript.src.replace(/idees\/commun\.js.*/,'');
const APPLIS={nouvelle:['Une nouvelle appli'],seances:['Pompes et compagnie','seances'],flechettes:['Fléchettes et compagnie','flechettes'],scores:['Score de jeux','scores'],rangement:['Où je l’ai mis ?','ou-je-l-ai-mis'],'cetait-quand':['C’était quand ?','cetait-quand']};
const pour=a=>{const [n,l]=APPLIS[a]||APPLIS.nouvelle;return (l?`<img src="${RACINE}applis/logos/${l}.png" alt="" width="22" height="22">`:'')+n;};
const gommettes=n=>n?`${n} gommette${n>1?'s':''}`:'Pas encore de gommette';
async function appel(chemin,corps,jeton){
  const r=await fetch(SB+chemin,{method:'POST',headers:{apikey:CLE,'Content-Type':'application/json',...(jeton?{Authorization:'Bearer '+jeton}:{})},body:JSON.stringify(corps)});
  const d=await r.json().catch(()=>null);
  if(!r.ok)throw Object.assign(new Error('refus'),{statut:r.status});
  return d;
}
const rpc=(nom,corps,jeton)=>appel('/rest/v1/rpc/idees_'+nom,corps,jeton);
