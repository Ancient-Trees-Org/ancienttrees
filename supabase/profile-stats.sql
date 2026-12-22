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
--    trees; new to a visitor are the counts of photographs and notes, since when
--    they look after a place, and their photograph with the most HEARTS from
--    other people ("most popular contribution", Hidde, 2026-12-22 evening, in
--    place of a count of hearts: "9 hearts vind ik nog steeds vrij lame").
--    Matched as my_photo_activity() does (heart-per-photo.sql). Notes stay in
--    the answer for builds that still read them.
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
    -- The sending of theirs with the most hearts from other people, newest first
    -- when two are level. A second photograph of one sending counts for it.
    'popular', (select json_build_object('tree', f.tree_id, 'photo', f.photo_url, 'hearts', count(*))
                from public.photo_likes l
                join public.feed f on lower(f.key) = lower(regexp_replace(l.photo_id, '-(extra-[0-9]+|f-[0-9a-f]{8})$', ''))
                where f.user_id = p.user_id and l.user_id <> p.user_id
                  and not f.hidden and f.photo_url is not null and f.tree_id is not null
                group by f.key, f.tree_id, f.photo_url, f.published_at
                order by count(*) desc, f.published_at desc
                limit 1),
    'ambassador', coalesce((select json_agg(json_build_object('place', a.place_name, 'since', a.since) order by a.since, a.place_name)
                            from public.ambassadors a where a.user_id = p.user_id), '[]'::json),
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
