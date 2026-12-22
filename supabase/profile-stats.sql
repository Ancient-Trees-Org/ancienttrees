-- WHAT SOMEBODY ADDED, AS NUMBERS: the row on a profile and the page behind it.
--
-- Hidde, 2026-12-21 and 22, on the design with real profiles: "die ziet er een
-- stuk beter uit", then "zullen we anders badges voor later bewaren maar al wel
-- de stats live gaan zetten met een leaderboard waar op staat coming soon under
-- plus". Free on every profile (CONVENTIONS.md "What somebody added, as counts
-- on a profile"; contributing is never paid).
--
-- WHAT CHANGES
-- 1. sightings.photos_live: how many photographs of this sending stand on the
--    tree's page. Written by scripts/sightings_link.py on every knock from the
--    city files, as `added` is; one sending can carry four and not all go up.
--    Until it is written a published photograph counts as one.
-- 2. profile_stats(uid): the counts, and the ids of the trees they
--    visited or put on the map, from which each surface reads places, species
--    and the oldest tree. Nothing public_profile() did not already show for the
--    trees; new to a visitor are the counts of photographs, notes
--    and hearts. HEARTS came the same day (Hidde: "ik zou dat misschien eerder
--    likes op"), in place of notes on the page: what other people gave their
--    photographs, never their own, matched to the photograph as
--    my_photo_activity() does (heart-per-photo.sql), so the page and Activity
--    count the same. Notes stay in the answer for builds that still read them.
--
-- WHO MAY ASK: anybody for a public profile, and you for your own, public or
-- not. Private and unknown both answer null. No dates.
--
-- Paste into Supabase, SQL editor, Run. Safe to run twice.

alter table public.sightings add column if not exists photos_live smallint;

create or replace function public.profile_stats(uid uuid)
returns json
language sql
security definer
set search_path = public
stable
as $$
  select json_build_object(
    'found', (select count(distinct sg.tree_id) from public.sightings sg
              where sg.user_id = p.user_id and sg.added
                and sg.status = 'published' and sg.tree_id is not null),
    'photos', (select coalesce(sum(coalesce(sg.photos_live, case when sg.photo is null then 0 else 1 end)), 0)
               from public.sightings sg
               where sg.user_id = p.user_id and sg.status = 'published' and sg.tree_id is not null),
    'notes', (select count(*) from public.tree_notes n where n.user_id = p.user_id and not n.hidden),
    'hearts', (select count(*) from public.photo_likes l
               where l.user_id <> p.user_id
                 and regexp_replace(l.photo_id, '-(extra-[0-9]+|f-[0-9a-f]{8})$', '') in (
                   select sg.id::text from public.sightings sg
                   where sg.user_id = p.user_id and sg.status = 'published' and sg.photo is not null
                   union
                   select f.key from public.feed f
                   where f.user_id = p.user_id and not f.hidden
                     and f.key !~* '^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$')),
    'collected', (select count(*) from public.visited v where v.user_id = p.user_id),
    'trees', coalesce((select json_agg(t.tree_id order by t.tree_id) from (
        select v.tree_id from public.visited v where v.user_id = p.user_id
        union
        select sg.tree_id from public.sightings sg
        where sg.user_id = p.user_id and sg.added and sg.status = 'published' and sg.tree_id is not null
      ) t), '[]'::json)
  )
  from public.profiles p
  where p.user_id = uid and (p.public or p.user_id = auth.uid())
$$;

revoke all on function public.profile_stats(uuid) from public;
grant execute on function public.profile_stats(uuid) to anon, authenticated;

notify pgrst, 'reload schema';
