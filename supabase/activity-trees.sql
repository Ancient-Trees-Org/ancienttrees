-- FOR HIDDE TO PASTE in the Supabase SQL editor (2026-12-29). Safe to run twice.
-- Needs follow-activity.sql and push.sql first.
--
-- "YOUR TREE IS ON THE MAP" STANDS IN ACTIVITY TOO. A notification about two
-- new trees opened Activity, which only knew likes and followers, so the reader
-- who tapped it could not see which trees. Instagram's and Strava's lists hold
-- what their notifications said; so does ours now, one row per tree.
--
-- A function beside my_activity(), not a new kind inside it: the apps already on
-- people's phones draw every kind they do not know as a like.
--
-- NO NEW DATA: the caller's own posts, from public.feed and public.sightings.
create or replace function public.my_activity_all(n int default 40)
returns table (
  kind text, photo_id text, tree_id text, hearts bigint, latest_at timestamptz,
  names text[], avatars text[], is_new boolean, user_id uuid, following boolean,
  tree_name text, tree_url text, tree_photo text
)
language sql
security definer
set search_path = public
stable
as $$
  with seen as (
    select activity_seen_at as at from public.profiles where profiles.user_id = auth.uid()
  ),
  added as (
    -- One row per tree, at the moment it went live. added_at exists since
    -- 2026-12-22 12:41; every older post carries that moment, so those keep
    -- the day they were sent.
    select distinct on (f.tree_id) f.tree_id, f.tree_name, f.url, f.photo_url,
           case when f.added_at > '2026-12-22 12:45+00' then f.added_at else f.published_at end as at
    from public.feed f
    left join public.sightings g on g.id = f.sighting_id
    where f.user_id = auth.uid() and not f.hidden
      and (f.kind = 'tree' or (g.added and g.status = 'published' and g.user_id = auth.uid()))
    order by f.tree_id, f.added_at, f.key
  )
  select * from (
    select a.kind, a.photo_id, a.tree_id, a.hearts, a.latest_at, a.names, a.avatars,
           a.is_new, a.user_id, a.following, null::text, null::text, null::text
    from public.my_activity(100) a
    union all
    select 'tree', null, t.tree_id, 0, t.at, '{}'::text[], '{}'::text[],
           t.at > coalesce((select at from seen), '-infinity'::timestamptz),
           null, null, t.tree_name, t.url, t.photo_url
    from added t
  ) x (kind, photo_id, tree_id, hearts, latest_at, names, avatars, is_new, user_id, following,
       tree_name, tree_url, tree_photo)
  where auth.uid() is not null
  order by x.latest_at desc
  limit least(greatest(n, 1), 100)
$$;

revoke all on function public.my_activity_all(int) from public, anon;
grant execute on function public.my_activity_all(int) to authenticated;

notify pgrst, 'reload schema';
