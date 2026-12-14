-- A HEART ON EVERY POST IN THE FEED, AND ITS SENDER HEARS IT (Hidde,
-- 2026-12-14: "in de feed op ios heeft opeens soms random een boomfoto geen
-- hartje eronder", then "Ja, bouw het"). 51 of 1085 checked posts had no
-- heart: trees and photographs sent through the website's form (key
-- "tip-<n>") or by mail (key "tree:<id>") have no sightings row, and the apps
-- and the web only drew a heart on a sightings uuid. photo_likes already
-- takes any key (photo-likes.sql), so the apps now draw a heart on every
-- checked post; this file makes Activity tell the person who sent it.
--
-- Paste once into the Supabase SQL editor and run it; idempotent. Needs
-- photo-hearts-who.sql and feed-live.sql first. my_activity()
-- (follow-activity.sql) reads my_photo_activity, so it follows on its own.
--
-- my_photo_activity(n) as in photo-hearts-who.sql, with one change: "mine"
-- also holds the caller's feed posts whose key is not a sightings uuid,
-- keyed as the feed keys them, with the feed row's tree. NO NEW DATA: the
-- feed table already carries the account behind every checked post.

create or replace function public.my_photo_activity(n int default 40)
returns table (
  photo_id text,
  tree_id text,
  hearts bigint,
  latest_at timestamptz,
  names text[],
  avatars text[],
  is_new boolean
)
language sql
security definer
set search_path = public
stable
as $$
  with mine as (
    select s.id::text as photo_id, s.tree_id
    from public.sightings s
    where s.user_id = auth.uid() and s.status = 'published' and s.photo is not null
    union
    select f.key, f.tree_id
    from public.feed f
    where f.user_id = auth.uid() and not f.hidden
      and f.key !~* '^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$'
  ),
  given as (
    select l.photo_id, l.user_id, l.created_at,
           case when p.public then p.display_name end as name,
           case when p.public then p.avatar_url end as avatar,
           row_number() over (partition by l.photo_id order by l.created_at desc) as k
    from public.photo_likes l
    join mine m on m.photo_id = l.photo_id
    left join public.profiles p on p.user_id = l.user_id
    where l.user_id <> auth.uid()
  ),
  seen as (
    select activity_seen_at as at from public.profiles where user_id = auth.uid()
  )
  select m.photo_id, m.tree_id,
         count(*)::bigint,
         max(g.created_at),
         coalesce(array_agg(g.name order by g.created_at desc) filter (where g.k <= 2 and g.name is not null), '{}'),
         coalesce(array_agg(coalesce(g.avatar, '') order by g.created_at desc) filter (where g.k <= 2 and g.name is not null), '{}'),
         max(g.created_at) > coalesce((select at from seen), '-infinity'::timestamptz)
  from mine m
  join given g on g.photo_id = m.photo_id
  group by m.photo_id, m.tree_id
  order by max(g.created_at) desc
  limit least(greatest(n, 1), 100)
$$;

revoke all on function public.my_photo_activity(int) from public;
grant execute on function public.my_photo_activity(int) to authenticated;

notify pgrst, 'reload schema';
