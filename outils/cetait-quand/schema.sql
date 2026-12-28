-- « C'était quand ? » 1.1 : compte, groupes et rappels. Projet Supabase partagé avec les autres applis du Tiroir.
-- Aucune table n'est lisible directement : RLS sans règle, et tout passe par les fonctions cq_* ci-dessous,
-- qui vérifient à chaque fois que la personne connectée a le droit de voir ou de changer la chose.

create table public.cq_comptes (
  user_id uuid primary key references auth.users (id) on delete cascade,
  nom text not null default '' check (length(nom) <= 24),
  but text not null default '' check (length(but) <= 28)
);
create table public.cq_groupes (
  id uuid primary key default gen_random_uuid(),
  nom text not null check (length(nom) between 1 and 28),
  but text not null default '' check (length(but) <= 28),
  code text not null unique,
  cree_le timestamptz not null default now()
);
create table public.cq_membres (
  groupe_id uuid not null references public.cq_groupes (id) on delete cascade,
  user_id uuid not null references auth.users (id) on delete cascade,
  entre_le timestamptz not null default now(),
  primary key (groupe_id, user_id)
);
create index cq_membres_user on public.cq_membres (user_id);
-- Une chose est à une personne (user_id) ou à un groupe (groupe_id), jamais aux deux
create table public.cq_choses (
  id uuid primary key,
  user_id uuid references auth.users (id) on delete cascade,
  groupe_id uuid references public.cq_groupes (id) on delete cascade,
  nom text not null check (length(nom) between 1 and 32),
  d text not null default 'etoile' check (length(d) <= 24),
  env smallint not null default 0 check (env between 0 and 3650),
  sais smallint[] not null default '{}',
  cree_le timestamptz not null default now(),
  check ((user_id is null) <> (groupe_id is null))
);
create index cq_choses_user on public.cq_choses (user_id);
create index cq_choses_groupe on public.cq_choses (groupe_id);
-- Une ligne par fois : au plus une par jour et par chose. par = qui l'a fait, merci = qui a dit merci
create table public.cq_fois (
  chose_id uuid not null references public.cq_choses (id) on delete cascade,
  jour date not null,
  par uuid references auth.users (id) on delete set null,
  merci uuid[] not null default '{}',
  primary key (chose_id, jour)
);
create index cq_fois_par on public.cq_fois (par);
-- Les bulles des bocaux, 20 par bocal
create table public.cq_bulles (
  id text primary key check (length(id) <= 60),
  user_id uuid references auth.users (id) on delete cascade,
  groupe_id uuid references public.cq_groupes (id) on delete cascade,
  k smallint not null default 0 check (k between 0 and 5),
  par uuid references auth.users (id) on delete set null,
  cree_le timestamptz not null default clock_timestamp(),
  check ((user_id is null) <> (groupe_id is null))
);
create index cq_bulles_user on public.cq_bulles (user_id);
create index cq_bulles_groupe on public.cq_bulles (groupe_id);
create index cq_bulles_par on public.cq_bulles (par);
-- Un appareil abonné aux notifications. dus = [{"i": chose, "le": jour où ça dépasse le rythme}], sans aucun nom.
-- faits = rappels déjà partis (« chose:jour »), pour ne jamais prévenir deux fois.
create table public.cq_rappels (
  endpoint text primary key check (length(endpoint) < 1200),
  p256dh text not null check (length(p256dh) < 200),
  auth text not null check (length(auth) < 100),
  minute smallint not null check (minute between 0 and 1439),
  tz text not null default 'Europe/Paris' check (length(tz) < 64),
  dus jsonb not null default '[]',
  faits text[] not null default '{}',
  envoye_le date,
  maj_le timestamptz not null default now()
);
create index cq_rappels_dus on public.cq_rappels using gin (dus jsonb_path_ops);

alter table public.cq_comptes enable row level security;
alter table public.cq_groupes enable row level security;
alter table public.cq_membres enable row level security;
alter table public.cq_choses enable row level security;
alter table public.cq_fois enable row level security;
alter table public.cq_bulles enable row level security;
alter table public.cq_rappels enable row level security;
revoke all on public.cq_comptes, public.cq_groupes, public.cq_membres, public.cq_choses, public.cq_fois, public.cq_bulles, public.cq_rappels from anon, authenticated;
grant select, insert, update, delete on public.cq_rappels to service_role;

-- Le dernier membre parti (ou son compte supprimé), le groupe s'efface
create function public.cq_groupe_vide() returns trigger language plpgsql security definer set search_path = '' as $$
begin
  delete from public.cq_groupes g where g.id = old.groupe_id and not exists (select 1 from public.cq_membres m where m.groupe_id = g.id);
  return null;
end $$;
create trigger cq_groupe_vide after delete on public.cq_membres for each row execute function public.cq_groupe_vide();

create function public.cq_membre(p_groupe uuid, p_user uuid) returns boolean language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.cq_membres where groupe_id = p_groupe and user_id = p_user) $$;
-- Vrai si la personne connectée peut voir et changer cette chose
create function public.cq_peut(p_chose uuid) returns boolean language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.cq_choses c where c.id = p_chose and (c.user_id = auth.uid() or public.cq_membre(c.groupe_id, auth.uid()))) $$;
-- 8 signes sans 0, 1, I, L, O ni U : facile à recopier. 30^8 codes possibles.
create function public.cq_code() returns text language plpgsql volatile security definer set search_path = '' as $$
declare c text; b bytea;
begin
  loop
    b := decode(replace(gen_random_uuid()::text || gen_random_uuid()::text, '-', ''), 'hex');
    -- octets 0 à 5 et 9 à 15 d'un uuid v4 : entièrement au hasard
    select string_agg(substr('23456789ABCDEFGHJKMNPQRSTVWXYZ', get_byte(b, i) % 30 + 1, 1), '') into c from unnest(array[0,1,2,3,4,5,9,10]) i;
    exit when not exists (select 1 from public.cq_groupes where code = c);
  end loop;
  return c;
end $$;

-- Tout ce que la personne connectée peut voir
create function public.cq_lire() returns jsonb language sql stable security definer set search_path = '' as $$
  with g as (select gr.* from public.cq_groupes gr join public.cq_membres m on m.groupe_id = gr.id and m.user_id = auth.uid()),
  c as (select * from public.cq_choses where user_id = auth.uid() or groupe_id in (select id from g))
  select jsonb_build_object(
    'moi', auth.uid(),
    'nom', coalesce((select nom from public.cq_comptes where user_id = auth.uid()), ''),
    'but', coalesce((select but from public.cq_comptes where user_id = auth.uid()), ''),
    'g', coalesce((select jsonb_agg(jsonb_build_object('id', g.id, 'nom', g.nom, 'but', g.but, 'code', g.code, 'm',
        (select jsonb_agg(jsonb_build_object('id', m.user_id, 'nom', coalesce(k.nom, '')) order by m.entre_le, m.user_id)
         from public.cq_membres m left join public.cq_comptes k on k.user_id = m.user_id where m.groupe_id = g.id)) order by g.cree_le, g.id) from g), '[]'),
    'c', coalesce((select jsonb_agg(jsonb_build_object('id', c.id, 'g', coalesce(c.groupe_id::text, ''), 'nom', c.nom, 'd', c.d, 'env', c.env, 'sais', c.sais,
        'f', coalesce((select jsonb_agg(jsonb_build_array(f.jour, f.par, f.merci) order by f.jour) from public.cq_fois f where f.chose_id = c.id), '[]')) order by c.cree_le, c.id) from c), '[]'),
    'b', coalesce((select jsonb_agg(jsonb_build_array(b.id, coalesce(b.groupe_id::text, ''), b.k, b.par) order by b.cree_le, b.id)
        from public.cq_bulles b where b.user_id = auth.uid() or b.groupe_id in (select id from g)), '[]')) $$;

-- Rejoue dans l'ordre les changements faits sur l'appareil, puis renvoie l'état complet.
-- Un changement refusé (chose d'un autre, groupe quitté) est compté et n'arrête pas les autres.
create function public.cq_sync(p_ops jsonb) returns jsonb language plpgsql security definer set search_path = '' as $$
declare o jsonb; moi uuid := auth.uid(); refus int := 0; ch uuid; gr uuid; qui uuid; jr date; du date; n int;
begin
  if moi is null then raise exception 'non connecté'; end if;
  if jsonb_typeof(p_ops) <> 'array' or jsonb_array_length(p_ops) > 2000 then raise exception 'demande invalide'; end if;
  insert into public.cq_comptes (user_id) values (moi) on conflict do nothing;
  for o in select value from jsonb_array_elements(p_ops) loop
    begin
      case o->>'t'
      when 'nom' then update public.cq_comptes set nom = left(trim(o->>'nom'), 24) where user_id = moi;
      when 'but' then
        gr := nullif(o->>'g', '')::uuid;
        if gr is null then update public.cq_comptes set but = left(trim(o->>'but'), 28) where user_id = moi;
        elsif public.cq_membre(gr, moi) then update public.cq_groupes set but = left(trim(o->>'but'), 28) where id = gr;
        else refus := refus + 1; end if;
      when 'chose' then
        ch := (o->>'id')::uuid; gr := nullif(o->>'g', '')::uuid;
        select count(*) into n from public.cq_choses c where case when gr is null then c.user_id = moi else c.groupe_id = gr end;
        if (gr is not null and not public.cq_membre(gr, moi)) or (exists (select 1 from public.cq_choses where id = ch) and not public.cq_peut(ch)) or n > 400 then
          refus := refus + 1;
        else
          insert into public.cq_choses as c (id, user_id, groupe_id, nom, d, env, sais)
          values (ch, case when gr is null then moi end, gr, left(trim(o->>'nom'), 32), left(coalesce(o->>'d', 'etoile'), 24), coalesce((o->>'env')::smallint, 0),
            array(select x::smallint from jsonb_array_elements_text(coalesce(o->'sais', '[]')) x where x in ('0','1','2','3')))
          on conflict (id) do update set user_id = excluded.user_id, groupe_id = excluded.groupe_id, nom = excluded.nom, d = excluded.d, env = excluded.env, sais = excluded.sais;
          -- Une chose sortie d'un groupe devient personnelle : les prénoms des autres ne la suivent pas
          if gr is null then update public.cq_fois set par = moi, merci = '{}' where chose_id = ch and (par is distinct from moi or merci <> '{}'); end if;
        end if;
      when 'suppr' then
        ch := (o->>'id')::uuid;
        if public.cq_peut(ch) then delete from public.cq_choses where id = ch; end if;
      when 'fois', 'ote', 'merci' then
        ch := (o->>'c')::uuid; jr := (o->>'j')::date;
        if not public.cq_peut(ch) or jr < date '1950-01-01' or jr > current_date + 1 then refus := refus + 1; continue; end if;
        if o->>'t' = 'fois' then
          select groupe_id into gr from public.cq_choses where id = ch;
          qui := nullif(o->>'q', '')::uuid;
          if qui is null or gr is null or not public.cq_membre(gr, qui) then qui := moi; end if;
          insert into public.cq_fois as f (chose_id, jour, par) values (ch, jr, qui)
          on conflict (chose_id, jour) do update set par = excluded.par, merci = '{}' where (o->>'n') is null and f.par is distinct from excluded.par;
        elsif o->>'t' = 'ote' then delete from public.cq_fois where chose_id = ch and jour = jr;
        else update public.cq_fois set merci = merci || moi where chose_id = ch and jour = jr and par is distinct from moi and not (moi = any(merci));
        end if;
        -- La date a changé : les rappels des autres membres suivent, sans attendre qu'ils ouvrent l'appli
        if o ? 'du' then
          du := (o->>'du')::date;
          update public.cq_rappels r set dus = (select coalesce(jsonb_agg(case when e->>'i' = ch::text then jsonb_build_object('i', ch, 'le', du) else e end), '[]')
            from jsonb_array_elements(r.dus) e where e->>'i' <> ch::text or du is not null)
          where r.dus @> jsonb_build_array(jsonb_build_object('i', ch));
        end if;
      when 'bulle' then
        gr := nullif(o->>'g', '')::uuid;
        if gr is not null and not public.cq_membre(gr, moi) then refus := refus + 1; continue; end if;
        qui := nullif(o->>'q', '')::uuid;
        if qui is null or gr is null or not public.cq_membre(gr, qui) then qui := moi; end if;
        insert into public.cq_bulles as b (id, user_id, groupe_id, k, par) values (left(o->>'i', 60), case when gr is null then moi end, gr, (o->>'k')::smallint, qui)
        on conflict (id) do update set par = excluded.par where b.groupe_id = excluded.groupe_id;
      when 'otebulle' then
        delete from public.cq_bulles where id = o->>'i' and (user_id = moi or public.cq_membre(groupe_id, moi));
      else refus := refus + 1;
      end case;
    exception when data_exception or integrity_constraint_violation then refus := refus + 1;
    end;
  end loop;
  return public.cq_lire() || jsonb_build_object('refus', refus);
end $$;

create function public.cq_groupe_creer(p_nom text) returns uuid language plpgsql security definer set search_path = '' as $$
declare g uuid;
begin
  if auth.uid() is null then raise exception 'non connecté'; end if;
  if (select count(*) from public.cq_membres where user_id = auth.uid()) >= 20 then raise exception 'trop de groupes'; end if;
  insert into public.cq_groupes (nom, code) values (left(trim(p_nom), 28), public.cq_code()) returning id into g;
  insert into public.cq_membres (groupe_id, user_id) values (g, auth.uid());
  return g;
end $$;
create function public.cq_groupe_nommer(p_groupe uuid, p_nom text) returns void language sql security definer set search_path = '' as $$
  update public.cq_groupes set nom = left(trim(p_nom), 28) where id = p_groupe and public.cq_membre(id, auth.uid()) $$;
create function public.cq_groupe_rejoindre(p_code text) returns uuid language plpgsql security definer set search_path = '' as $$
declare g uuid;
begin
  if auth.uid() is null then raise exception 'non connecté'; end if;
  select id into g from public.cq_groupes where code = upper(regexp_replace(p_code, '[^0-9A-Za-z]', '', 'g')) for update;
  if g is null then raise exception 'code inconnu'; end if;
  if public.cq_membre(g, auth.uid()) then return g; end if;
  if (select count(*) from public.cq_membres where groupe_id = g) >= 20 then raise exception 'groupe complet'; end if;
  if (select count(*) from public.cq_membres where user_id = auth.uid()) >= 20 then raise exception 'trop de groupes'; end if;
  insert into public.cq_membres (groupe_id, user_id) values (g, auth.uid());
  return g;
end $$;
-- Quitter change aussi le code : l'ancien ne permet plus de revenir
create function public.cq_groupe_quitter(p_groupe uuid) returns void language plpgsql security definer set search_path = '' as $$
begin
  if not public.cq_membre(p_groupe, auth.uid()) then return; end if;
  update public.cq_groupes set code = public.cq_code() where id = p_groupe;
  delete from public.cq_membres where groupe_id = p_groupe and user_id = auth.uid();
end $$;

revoke all on function public.cq_groupe_vide(), public.cq_membre(uuid, uuid), public.cq_peut(uuid), public.cq_code(), public.cq_lire(), public.cq_sync(jsonb),
  public.cq_groupe_creer(text), public.cq_groupe_nommer(uuid, text), public.cq_groupe_rejoindre(text), public.cq_groupe_quitter(uuid) from public, anon, authenticated;
grant execute on function public.cq_sync(jsonb), public.cq_groupe_creer(text), public.cq_groupe_nommer(uuid, text), public.cq_groupe_rejoindre(text), public.cq_groupe_quitter(uuid) to authenticated;
