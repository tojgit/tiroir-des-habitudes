-- « Vos idées », suite de supabase.sql : laisser son e-mail (facultatif) pour savoir ce que devient une idée.
-- Rien ne part sans confirmation depuis l'e-mail. Envoi par Brevo : la clé est dans le coffre (Vault) sous le nom « brevo », jamais ici.

create table public.idees_suivis (
  jeton uuid primary key default gen_random_uuid(), -- dans le lien des e-mails : confirmer ou se désinscrire
  papier uuid not null references public.idees_papiers (id) on delete cascade,
  email text not null check (email = lower(email) and length(email) <= 254),
  origine text,
  dernier text not null default '', -- la dernière nouvelle envoyée
  cree_le timestamptz not null default now(),
  confirme_le timestamptz,
  unique (papier, email)
);
create index idees_suivis_email on public.idees_suivis (email);
create index idees_suivis_origine on public.idees_suivis (origine, cree_le);
alter table public.idees_suivis enable row level security;
revoke all on public.idees_suivis from anon, authenticated;

create function public.idees_html(t text) returns text language sql immutable set search_path = '' as $$
  select replace(replace(replace(t, '&', '&amp;'), '<', '&lt;'), '>', '&gt;') $$;
-- Vrai si l'e-mail est confié à Brevo, faux si la clé manque
create function public.idees_envoyer(p_a text, p_sujet text, p_corps text, p_bouton text, p_lien text, p_arret text default null) returns boolean language plpgsql volatile security definer set search_path = '' as $$
declare cle text;
begin
  select decrypted_secret into cle from vault.decrypted_secrets where name = 'brevo';
  if cle is null then return false; end if;
  perform net.http_post(url := 'https://api.brevo.com/v3/smtp/email',
    headers := jsonb_build_object('Content-Type', 'application/json', 'api-key', cle),
    body := jsonb_build_object('sender', jsonb_build_object('name', 'Tiroir des Habitudes', 'email', 'contact@tiroirdeshabitudes.com'),
      'to', jsonb_build_array(jsonb_build_object('email', p_a)), 'subject', p_sujet,
      'htmlContent', '<div style="background:#f6f1e7;padding:32px 16px"><div style="max-width:460px;margin:0 auto;background:#fffdf8;border-radius:14px;padding:28px;font:16px/1.55 Arial,sans-serif;color:#1f2a44"><p style="margin:0 0 18px;font-weight:bold">Tiroir des Habitudes</p>'
        || p_corps || '<p style="margin:24px 0 0"><a href="' || p_lien || '" style="display:inline-block;background:#1f2a44;color:#fffdf8;text-decoration:none;font-weight:bold;padding:14px 22px;border-radius:12px">' || p_bouton || '</a></p></div>'
        || case when p_arret is null then '' else '<p style="max-width:460px;margin:16px auto 0;font:13px/1.5 Arial,sans-serif;color:#5e6372">Vous recevez cet e-mail parce que vous suivez une idée. <a href="' || p_arret || '" style="color:#5e6372">Ne plus rien recevoir</a></p>' end || '</div>'));
  return true;
end $$;

create function public.idees_abonnes(p_papier uuid) returns integer language sql stable security definer set search_path = '' as $$
  select count(distinct s.email)::integer from public.idees_suivis s join public.idees_papiers p on p.id = s.papier where s.confirme_le is not null and (p.id = p_papier or p.tas = p_papier) $$;
-- Où en est un papier : '' (pas visible), 'pose', ou son tampon. Un papier rangé dans un tas suit celui du dessus.
create function public.idees_nouvelle(p_papier uuid) returns text language sql stable security definer set search_path = '' as $$
  select case when h.etat <> 'pose' then '' when h.marque = '' then 'pose' else h.marque end
  from public.idees_papiers p join public.idees_papiers h on h.id = coalesce(p.tas, p.id) where p.id = p_papier $$;

-- p_papier vide : le papier que cet appareil vient de glisser. Sinon, un papier où il a collé sa gommette.
-- Réponse : 'ok', 'limite', 'adresse' ou 'panne'
create function public.idees_suivre(p_email text, p_papier uuid, p_appareil uuid) returns text language plpgsql volatile security definer set search_path = '' as $$
declare m text := lower(trim(p_email)); o text := public.idees_origine(); cible uuid; j uuid; lien text;
begin
  if m is null or length(m) > 254 or m !~ '^[a-z0-9._%+-]+@([a-z0-9-]+\.)+[a-z]{2,}$' then return 'adresse'; end if;
  if p_papier is null then
    select id into cible from public.idees_papiers where appareil = p_appareil and cree_le > now() - interval '1 hour' order by cree_le desc limit 1;
  else
    select papier into cible from public.idees_gommettes where papier = p_papier and appareil = p_appareil;
  end if;
  if cible is null then raise exception 'papier inconnu'; end if;
  if exists (select 1 from public.idees_suivis where papier = cible and email = m) then return 'ok'; end if;
  if (select count(*) from public.idees_suivis where origine = o and cree_le > now() - interval '1 day') >= 8
    or (select count(*) from public.idees_suivis where email = m and confirme_le is null) >= 3
    or (select count(*) from public.idees_suivis where cree_le > now() - interval '1 day') >= 150 then return 'limite'; end if;
  insert into public.idees_suivis (papier, email, origine) values (cible, m, o) returning jeton into j;
  lien := 'https://tiroirdeshabitudes.com/idees/suivi/?j=' || j;
  -- Jamais le texte du papier ici : cette adresse n'a encore rien demandé
  if not public.idees_envoyer(m, 'Suivre votre idée : un clic pour confirmer', '<p style="margin:0">Vous avez laissé cette adresse sur la page « Vos idées ». Confirmez-la et on vous écrira quand votre idée avance, pas autrement.</p><p style="margin:14px 0 0">Ce n’est pas vous ? Ignorez cet e-mail, l’adresse s’efface toute seule dans 7 jours.</p>', 'Oui, tenez-moi au courant', lien) then
    delete from public.idees_suivis where jeton = j; return 'panne';
  end if;
  return 'ok';
end $$;
-- p_quoi : voir, oui (confirmer), stop (effacer cette adresse partout). Lien inconnu ou effacé : null
create function public.idees_suivi(p_jeton uuid, p_quoi text default 'voir') returns jsonb language plpgsql volatile security definer set search_path = '' as $$
declare s public.idees_suivis;
begin
  select * into s from public.idees_suivis where jeton = p_jeton;
  if s.jeton is null then return null; end if;
  if p_quoi = 'stop' then delete from public.idees_suivis where email = s.email; return jsonb_build_object('fini', true); end if;
  if p_quoi = 'oui' and s.confirme_le is null then
    update public.idees_suivis set confirme_le = now(), dernier = public.idees_nouvelle(s.papier) where jeton = p_jeton;
  end if;
  return (select jsonb_build_object('t', p.texte, 'a', p.appli, 'etat', public.idees_nouvelle(p.id), 'oui', s.confirme_le is not null or p_quoi = 'oui') from public.idees_papiers p where p.id = s.papier);
end $$;

-- Chaque matin : prévenir ceux dont l'idée a avancé depuis la veille (une erreur de clic corrigée dans la journée ne part donc pas)
create function public.idees_nouvelles() returns integer language plpgsql volatile security definer set search_path = '' as $$
declare l record; n integer := 0; lien text; phrase text;
begin
  for l in select s.*, p.texte, v.etat from public.idees_suivis s join public.idees_papiers p on p.id = s.papier cross join lateral (select public.idees_nouvelle(p.id) as etat) v
    where s.confirme_le is not null and v.etat <> '' and v.etat <> s.dernier and (v.etat <> 'pose' or s.dernier = '') order by s.cree_le limit 200 loop
    lien := 'https://tiroirdeshabitudes.com/idees/suivi/?j=' || l.jeton;
    phrase := case l.etat when 'pose' then 'Votre idée est dans le tiroir' when 'Bientôt' then 'Votre idée devient une appli, on la prépare' when 'On le dessine' then 'On dessine votre idée' else 'Votre idée est un tiroir' end;
    if public.idees_envoyer(l.email, phrase, '<p style="margin:0">' || phrase || '&nbsp;:</p><p style="margin:14px 0 0;padding:16px;background:#f7e08e">' || public.idees_html(l.texte) || '</p>'
      || case l.etat when 'pose' then '<p style="margin:14px 0 0">Tout le monde peut maintenant y coller une gommette. Plus elle en a, plus elle passe devant : montrez-la autour de vous.</p>' else '' end, 'Voir le tiroir', 'https://tiroirdeshabitudes.com/idees/', lien) then
      update public.idees_suivis set dernier = l.etat where jeton = l.jeton; n := n + 1;
    end if;
  end loop;
  return n;
end $$;
-- Le lundi matin : un seul e-mail à la personne qui trie, s'il y a des papiers à lire
create function public.idees_rappel() returns void language plpgsql volatile security definer set search_path = '' as $$
declare n integer; phrase text;
begin
  select count(*) into n from public.idees_papiers where etat = 'attente' and tas is null;
  if n = 0 then return; end if;
  phrase := n || case when n > 1 then ' tas à lire' else ' papier à lire' end;
  perform public.idees_envoyer(email, phrase, '<p style="margin:0">' || phrase || ' dans le tiroir « Vos idées ».</p>', 'Ouvrir la page', 'https://tiroirdeshabitudes.com/idees/tri/') from public.idees_responsables;
end $$;

create or replace function public.idees_tri() returns jsonb language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.idees_responsable() then return null; end if;
  return jsonb_build_object(
    'recus', (select count(*) from public.idees_papiers where appareil is not null and cree_le > now() - interval '30 days'),
    'lire', coalesce((select jsonb_agg(jsonb_build_object('id', p.id, 't', p.texte, 'a', p.appli, 'n', p.prenom, 'le', p.cree_le, 'sim', s.l, 'suivi', public.idees_abonnes(p.id),
        'pres', (select jsonb_build_object('id', v.id, 't', v.texte) from public.idees_papiers v where v.id = public.idees_voisin(p.texte, p.appli, 'pose'))) order by jsonb_array_length(s.l) desc, p.cree_le)
      from (select * from public.idees_papiers where etat = 'attente' and tas is null) p
      cross join lateral (select coalesce(jsonb_agg(e.texte order by e.cree_le), '[]') as l from public.idees_papiers e where e.tas = p.id) s), '[]'),
    'ecartes', coalesce((select jsonb_agg(jsonb_build_object('id', id, 't', texte, 'a', appli, 'n', prenom, 'r', raison) order by cree_le desc)
      from (select * from public.idees_papiers where etat = 'ecarte' order by cree_le desc limit 100) x), '[]'),
    'poses', coalesce((select jsonb_agg(jsonb_build_object('id', id, 't', texte, 'a', appli, 'n', prenom, 's', marque, 'g', g, 'suivi', public.idees_abonnes(id)) order by g desc, tranche_le desc)
      from (select p.*, (select count(*) from public.idees_gommettes where papier = p.id) as g from public.idees_papiers p where etat = 'pose' and tas is null) x), '[]'));
end $$;
create or replace function public.idees_menage() returns void language sql volatile security definer set search_path = '' as $$
  delete from public.idees_papiers where etat in ('ecarte', 'jete') and coalesce(tranche_le, cree_le) < now() - interval '30 days';
  delete from public.idees_suivis where confirme_le is null and cree_le < now() - interval '7 days';
  update public.idees_papiers set origine = null where origine is not null and cree_le < now() - interval '30 days';
  update public.idees_gommettes set origine = null where origine is not null and cree_le < now() - interval '30 days';
  update public.idees_suivis set origine = null where origine is not null and cree_le < now() - interval '30 days' $$;

revoke all on function public.idees_html(text), public.idees_envoyer(text, text, text, text, text, text), public.idees_abonnes(uuid), public.idees_nouvelle(uuid), public.idees_suivre(text, uuid, uuid),
  public.idees_suivi(uuid, text), public.idees_nouvelles(), public.idees_rappel() from public, anon, authenticated;
grant execute on function public.idees_suivre(text, uuid, uuid), public.idees_suivi(uuid, text) to anon, authenticated;
select cron.schedule('nouvelles-idees', '30 7 * * *', 'select public.idees_nouvelles()');
select cron.schedule('rappel-idees', '0 7 * * 1', 'select public.idees_rappel()');
