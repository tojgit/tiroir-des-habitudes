-- « Vos idées » (tiroirdeshabitudes.com/idees/) : papiers, gommettes, tri automatique. Projet Supabase partagé avec les applis.
-- Aucune table n'est lisible directement : RLS sans règle, tout passe par les fonctions idees_*.
-- Celles de la page de tri vérifient d'abord que l'adresse connectée est dans idees_responsables (remplie à la main, jamais dans ce fichier).

create table public.idees_responsables (email text primary key check (email = lower(email)));
create table public.idees_reglages (sel text not null);
insert into public.idees_reglages values (gen_random_uuid()::text || gen_random_uuid()::text);
create table public.idees_papiers (
  id uuid primary key default gen_random_uuid(),
  texte text not null check (length(texte) between 1 and 160),
  appli text not null check (appli in ('nouvelle', 'seances', 'flechettes', 'scores', 'rangement', 'cetait-quand')),
  prenom text not null default '' check (length(prenom) <= 24),
  etat text not null default 'attente' check (etat in ('attente', 'ecarte', 'pose', 'jete')),
  raison text not null default '',
  marque text not null default '' check (marque in ('', 'Bientôt', 'On le dessine', 'C’est un tiroir')),
  tas uuid references public.idees_papiers (id) on delete cascade, -- papier du dessus, quand plusieurs disent la même chose
  appareil uuid,
  origine text, -- empreinte salée de l'adresse IP, effacée après 30 jours
  cree_le timestamptz not null default now(),
  tranche_le timestamptz
);
create index idees_papiers_etat on public.idees_papiers (etat, cree_le);
create index idees_papiers_tas on public.idees_papiers (tas);
create index idees_papiers_origine on public.idees_papiers (origine, cree_le);
create table public.idees_gommettes (
  papier uuid not null references public.idees_papiers (id) on delete cascade,
  appareil uuid not null,
  origine text,
  cree_le timestamptz not null default now(),
  primary key (papier, appareil)
);
create index idees_gommettes_origine on public.idees_gommettes (origine, cree_le);
alter table public.idees_responsables enable row level security;
alter table public.idees_reglages enable row level security;
alter table public.idees_papiers enable row level security;
alter table public.idees_gommettes enable row level security;
revoke all on public.idees_responsables, public.idees_reglages, public.idees_papiers, public.idees_gommettes from anon, authenticated;

create function public.idees_responsable() returns boolean language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.idees_responsables where email = lower(auth.jwt() ->> 'email')) $$;
create function public.idees_origine() returns text language sql stable security definer set search_path = '' as $$
  select encode(sha256(convert_to((select sel from public.idees_reglages) || coalesce(h ->> 'cf-connecting-ip', h ->> 'x-forwarded-for', ''), 'UTF8')), 'hex')
  from (select nullif(current_setting('request.headers', true), '')::json as h) x $$;

-- ---------- Le tri automatique ----------
create function public.idees_plat(t text) returns text language sql immutable set search_path = '' as $$
  select translate(replace(lower(t), 'œ', 'oe'), 'àâäáãåéèêëíìîïóòôöõúùûüçñ’', 'aaaaaaeeeeiiiiooooouuuucn''') $$;
-- Pourquoi écarter ce papier ('' : on le garde)
create function public.idees_raison(t text) returns text language sql immutable set search_path = '' as $$
  select case
    when x ~ 'https?:|www\.|[a-z0-9]\.(com|fr|net|org|ru|io|xyz|info|shop|top|site|online)\M' then 'Contient un lien'
    when x ~ '\S+@\S+\.\S+' then 'Contient une adresse e-mail'
    when x ~ '(\d[ .-]?){9,}' then 'Contient un numéro de téléphone'
    when x ~ '\m(casino|crypto|bitcoins?|forex|viagra|cialis|promo|seo|backlinks?|onlyfans)\M' then 'Ressemble à de la publicité'
    when x ~ '\m(connards?|connasses?|salopes?|salauds?|encules?|batards?|putes?|pd|negres?|bougnoules?|youpins?|nique|ntm|fdp)\M' then 'Contient une insulte'
    when length(l) < 8 then 'Trop court'
    when l ~ '(.)\1{3,}' or l ~ '(.{2,3})\1{2,}' or l !~ '[aeiouy]' or l ~ '[^aeiouy]{7,}' then 'Ne veut rien dire'
    else '' end
  from (select p as x, regexp_replace(p, '[^a-z]', '', 'g') as l from (select public.idees_plat(t) as p) a) b $$;
-- Les débuts des mots qui comptent, pour comparer deux papiers
create function public.idees_mots(t text) returns text[] language sql immutable set search_path = '' as $$
  select coalesce(array_agg(distinct left(m, 5)), '{}') from regexp_split_to_table(public.idees_plat(t), '[^a-z]+') m
  where length(m) > 3 and m <> all (array['avec','dans','pour','quand','toujours','jamais','cette','sont','suis','nous','vous','leur','plus','moins','faire','fait','avoir','sans','tout','tous','toute','toutes','chaque','comme','notre','votre','quelque','chose','personne','savoir','quelle','quel','quoi','appli','application','voudrais','aimerais','pouvoir','serait','bien','etre','mais','encore','aussi','trop','tres']) $$;
create function public.idees_ressemble(a text, b text) returns numeric language sql immutable set search_path = '' as $$
  select case when least(cardinality(x), cardinality(y)) = 0 then 0
    else (select count(*) from unnest(x) m where m = any (y))::numeric / least(cardinality(x), cardinality(y)) end
  from (select public.idees_mots(a) as x, public.idees_mots(b) as y) z $$;
create function public.idees_voisin(p_texte text, p_appli text, p_etat text, p_sauf uuid default null) returns uuid language sql stable security definer set search_path = '' as $$
  select id from (select id, public.idees_ressemble(p_texte, texte) as r, cree_le from public.idees_papiers
    where etat = p_etat and appli = p_appli and tas is null and id is distinct from p_sauf) x
  where r >= .5 order by r desc, cree_le limit 1 $$;

-- ---------- Pour tout le monde ----------
create function public.idees_lire(p_appareil uuid) returns jsonb language sql stable security definer set search_path = '' as $$
  select jsonb_build_object(
    'attente', (select count(*) from public.idees_papiers where etat = 'attente'),
    'papiers', coalesce((select jsonb_agg(jsonb_build_object('id', id, 't', texte, 'a', appli, 'n', prenom, 's', marque, 'g', g, 'moi', moi) order by g desc, tranche_le desc, id)
      from (select p.*, (select count(*) from public.idees_gommettes where papier = p.id) as g,
          exists (select 1 from public.idees_gommettes where papier = p.id and appareil = p_appareil) as moi
        from public.idees_papiers p where etat = 'pose' and tas is null order by g desc, tranche_le desc limit 200) x), '[]')) $$;
-- Un papier déjà posé qui dit la même chose, avant d'envoyer le sien
create function public.idees_proche(p_texte text, p_appli text) returns uuid language sql stable security definer set search_path = '' as $$
  select case when length(p_texte) <= 160 and public.idees_raison(p_texte) = '' then public.idees_voisin(p_texte, p_appli, 'pose') end $$;
-- Réponse : 'ok' ou 'limite'. Un papier écarté répond 'ok' aussi, pour ne pas apprendre aux robots à passer.
create function public.idees_glisser(p_texte text, p_appli text, p_prenom text, p_appareil uuid) returns text language plpgsql volatile security definer set search_path = '' as $$
declare t text := trim(regexp_replace(p_texte, '\s+', ' ', 'g')); n text := left(trim(coalesce(p_prenom, '')), 24); o text := public.idees_origine(); r text; haut uuid;
begin
  if p_appareil is null or coalesce(length(t), 0) not between 4 and 160 then raise exception 'papier invalide'; end if;
  if (select count(*) from public.idees_papiers where appareil = p_appareil and cree_le > now() - interval '1 day') >= 3
    or (select count(*) from public.idees_papiers where origine = o and cree_le > now() - interval '1 day') >= 12
    or (select count(*) from public.idees_papiers where cree_le > now() - interval '1 day') >= 1000 then return 'limite'; end if;
  r := public.idees_raison(t);
  if r = '' and n <> '' and public.idees_raison(n || ' prenom') <> '' then n := ''; end if;
  if r = '' and exists (select 1 from public.idees_papiers where appareil = p_appareil and lower(texte) = lower(t)) then r := 'Déjà envoyé'; end if;
  if r = '' then haut := public.idees_voisin(t, p_appli, 'attente'); end if;
  insert into public.idees_papiers (texte, appli, prenom, etat, raison, tas, appareil, origine)
    values (t, p_appli, n, case when r = '' then 'attente' else 'ecarte' end, r, haut, p_appareil, o);
  return 'ok';
end $$;
create function public.idees_gommette(p_papier uuid, p_appareil uuid, p_mettre boolean) returns integer language plpgsql volatile security definer set search_path = '' as $$
declare o text := public.idees_origine();
begin
  if p_appareil is null or not exists (select 1 from public.idees_papiers where id = p_papier and etat = 'pose' and tas is null) then raise exception 'papier inconnu'; end if;
  if not p_mettre then delete from public.idees_gommettes where papier = p_papier and appareil = p_appareil;
  elsif (select count(*) from public.idees_gommettes where papier = p_papier and origine = o) < 6
    and (select count(*) from public.idees_gommettes where origine = o and cree_le > now() - interval '1 day') < 150 then
    insert into public.idees_gommettes (papier, appareil, origine) values (p_papier, p_appareil, o) on conflict do nothing;
  end if;
  return (select count(*) from public.idees_gommettes where papier = p_papier);
end $$;

-- ---------- Pour la page de tri ----------
create function public.idees_tri() returns jsonb language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.idees_responsable() then return null; end if;
  return jsonb_build_object(
    'recus', (select count(*) from public.idees_papiers where appareil is not null and cree_le > now() - interval '30 days'),
    'lire', coalesce((select jsonb_agg(jsonb_build_object('id', p.id, 't', p.texte, 'a', p.appli, 'n', p.prenom, 'le', p.cree_le, 'sim', s.l,
        'pres', (select jsonb_build_object('id', v.id, 't', v.texte) from public.idees_papiers v where v.id = public.idees_voisin(p.texte, p.appli, 'pose'))) order by jsonb_array_length(s.l) desc, p.cree_le)
      from (select * from public.idees_papiers where etat = 'attente' and tas is null) p
      cross join lateral (select coalesce(jsonb_agg(e.texte order by e.cree_le), '[]') as l from public.idees_papiers e where e.tas = p.id) s), '[]'),
    'ecartes', coalesce((select jsonb_agg(jsonb_build_object('id', id, 't', texte, 'a', appli, 'n', prenom, 'r', raison) order by cree_le desc)
      from (select * from public.idees_papiers where etat = 'ecarte' order by cree_le desc limit 100) x), '[]'),
    'poses', coalesce((select jsonb_agg(jsonb_build_object('id', id, 't', texte, 'a', appli, 'n', prenom, 's', marque, 'g', g) order by g desc, tranche_le desc)
      from (select p.*, (select count(*) from public.idees_gommettes where papier = p.id) as g from public.idees_papiers p where etat = 'pose' and tas is null) x), '[]'));
end $$;
-- p_quoi : poser, jeter, ajouter (en gommettes à p_vers), repecher (un papier écarté ou jeté), retirer (un papier posé), marquer (p_marque)
create function public.idees_decider(p_papier uuid, p_quoi text, p_vers uuid default null, p_marque text default '') returns jsonb language plpgsql volatile security definer set search_path = '' as $$
declare e text;
begin
  if not public.idees_responsable() then raise exception 'page réservée'; end if;
  select etat into e from public.idees_papiers where id = p_papier and tas is null for update;
  if e is null then return public.idees_tri(); end if;
  if p_quoi = 'poser' and e = 'attente' then
    update public.idees_papiers set etat = 'pose', tranche_le = now() where id = p_papier or tas = p_papier;
    insert into public.idees_gommettes (papier, appareil, origine)
      select p_papier, appareil, min(origine) from public.idees_papiers where (id = p_papier or tas = p_papier) and appareil is not null group by appareil on conflict do nothing;
  elsif p_quoi = 'ajouter' and e = 'attente' and exists (select 1 from public.idees_papiers where id = p_vers and etat = 'pose' and tas is null) then
    insert into public.idees_gommettes (papier, appareil, origine)
      select p_vers, appareil, min(origine) from public.idees_papiers where (id = p_papier or tas = p_papier) and appareil is not null group by appareil on conflict do nothing;
    update public.idees_papiers set etat = 'pose', tas = p_vers, tranche_le = now() where id = p_papier or tas = p_papier;
  elsif p_quoi = 'jeter' and e in ('attente', 'ecarte') then
    update public.idees_papiers set etat = 'jete', tranche_le = now() where id = p_papier or tas = p_papier;
  elsif p_quoi = 'repecher' and e in ('ecarte', 'jete') then
    update public.idees_papiers set etat = 'attente', raison = '', tranche_le = null where id = p_papier or tas = p_papier;
  elsif p_quoi = 'retirer' and e = 'pose' then
    update public.idees_papiers set etat = 'jete', tranche_le = now() where id = p_papier or tas = p_papier;
  elsif p_quoi = 'marquer' and e = 'pose' then
    update public.idees_papiers set marque = p_marque where id = p_papier;
  end if;
  return public.idees_tri();
end $$;

-- Chaque nuit : les papiers écartés ou jetés depuis 30 jours s'effacent, et les empreintes d'adresse avec
create function public.idees_menage() returns void language sql volatile security definer set search_path = '' as $$
  delete from public.idees_papiers where etat in ('ecarte', 'jete') and coalesce(tranche_le, cree_le) < now() - interval '30 days';
  update public.idees_papiers set origine = null where origine is not null and cree_le < now() - interval '30 days';
  update public.idees_gommettes set origine = null where origine is not null and cree_le < now() - interval '30 days' $$;
select cron.schedule('menage-idees', '20 3 * * *', 'select public.idees_menage()');

revoke all on function public.idees_responsable(), public.idees_origine(), public.idees_plat(text), public.idees_raison(text), public.idees_mots(text), public.idees_ressemble(text, text),
  public.idees_voisin(text, text, text, uuid), public.idees_lire(uuid), public.idees_proche(text, text), public.idees_glisser(text, text, text, uuid), public.idees_gommette(uuid, uuid, boolean),
  public.idees_tri(), public.idees_decider(uuid, text, uuid, text), public.idees_menage() from public, anon, authenticated;
grant execute on function public.idees_lire(uuid), public.idees_proche(text, text), public.idees_glisser(text, text, text, uuid), public.idees_gommette(uuid, uuid, boolean) to anon, authenticated;
grant execute on function public.idees_tri(), public.idees_decider(uuid, text, uuid, text) to authenticated;

-- Pour que le tiroir ne soit pas vide au départ : nos applis en préparation, sans aucune gommette
insert into public.idees_papiers (texte, appli, prenom, etat, marque, tranche_le) values
  ('Respirer cinq minutes, avec quelque chose de joli à regarder.', 'nouvelle', 'Tiroir des Habitudes', 'pose', 'Bientôt', now()),
  ('Tenir une habitude sans se faire gronder par son téléphone.', 'nouvelle', 'Tiroir des Habitudes', 'pose', 'Bientôt', now()),
  ('Se souvenir des livres qu’on a lus, et de ceux qu’on a abandonnés.', 'nouvelle', 'Tiroir des Habitudes', 'pose', 'Bientôt', now()),
  ('Noter une bonne chose de la journée, et la relire plus tard.', 'nouvelle', 'Tiroir des Habitudes', 'pose', 'Bientôt', now());
