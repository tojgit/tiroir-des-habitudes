{
// Ouverte depuis un e-mail. Rien ne change sans toucher un bouton : les messageries ouvrent les liens toutes seules
const page=$('page'),j=new URLSearchParams(location.search).get('j')||'';
const montrer=(titre,corps)=>{page.innerHTML=`<section class="connexion"><h1 tabindex="-1">${titre}</h1>${corps}</section>`;page.querySelector('h1').focus({preventScroll:true});};
const OU={'':'On vous écrit dès qu’elle est posée dans le tiroir.',pose:'Elle est dans le tiroir, avec ses gommettes.','Bientôt':'On prépare l’appli.','On le dessine':'On est en train de la dessiner.','C’est un tiroir':'Elle a son tiroir dans la commode.'};
const perdu=()=>montrer('Ce lien ne sert plus','<p>L’adresse a déjà été effacée, ou le lien est incomplet.</p><p><a href="../">Voir le tiroir</a></p>');
async function faire(quoi){
  page.querySelectorAll('button').forEach(b=>b.disabled=true);
  let d;try{d=await rpc('suivi',{p_jeton:j,p_quoi:quoi});}
  catch(e){montrer('Pas de réponse','<p>Impossible de lire votre idée pour l’instant.</p><button class="plein" id="re">Réessayer</button>');$('re').onclick=()=>faire(quoi);return;}
  if(!d)return perdu();
  if(d.fini)return montrer('C’est effacé','<p>On n’a plus votre adresse et vous ne recevrez plus rien.</p><p><a href="../">Voir le tiroir</a></p>');
  montrer(d.oui?'Vous suivez cette idée':'Suivre cette idée ?',`<blockquote class="cite">${ech(d.t)}</blockquote><p>${d.oui?OU[d.etat]??'':'On vous écrit seulement quand elle avance.'}</p>${d.oui?'<p><a href="../">Voir le tiroir</a></p>':'<button class="plein" id="oui">Oui, tenez-moi au courant</button>'}<button class="mince" id="stop" style="display:block">Ne plus rien recevoir et effacer mon adresse</button>`);
  if($('oui'))$('oui').onclick=()=>faire('oui');$('stop').onclick=()=>faire('stop');
}
/^[0-9a-f-]{36}$/i.test(j)?faire('voir'):perdu();
}
