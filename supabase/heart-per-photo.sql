-- FOR HIDDE TO PASTE in the Supabase SQL editor (2026-12-18). Safe to run twice.
--
-- ONE HEART PER PHOTOGRAPH, AND ITS SENDER STILL HEARS IT (Hidde, 2026-12-18:
-- "volgens mij moet je gewoon een like kunnen geven op een unieke foto").
-- Until now every photograph of one sending shared the sending's id, so one
-- heart filled them all. The second and later pictures now have their own key
-- in photo_likes (photoLikeIds in site/src/lib/images.ts):
--   "<sending>-extra-<n>"  and  "<sending>-f-<eight hex digits>".
-- Hearts already given stay on the first picture, whose key did not change.
--
-- Both functions below are the newest version of themselves with one change:
-- a heart's key is read back to its sending before it is matched.
-- * my_photo_activity (from heart-every-post.sql): one row per picture, with
--   the picture's own key. my_activity() reads it and follows on its own.
-- * trending_trees (from trending-trees.sql): a heart on a second picture
--   counts for its tree too.
-- NO NEW DATA, no new table or column.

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
    select l.photo_id, m.tree_id, l.user_id, l.created_at,
           case when p.public then p.display_name end as name,
           case when p.public then p.avatar_url end as avatar,
           row_number() over (partition by l.photo_id order by l.created_at desc) as k
    from public.photo_likes l
    join mine m on m.photo_id = regexp_replace(l.photo_id, '-(extra-[0-9]+|f-[0-9a-f]{8})$', '')
    left join public.profiles p on p.user_id = l.user_id
    where l.user_id <> auth.uid()
  ),
  seen as (
    select activity_seen_at as at from public.profiles where user_id = auth.uid()
  )
  select g.photo_id, g.tree_id,
         count(*)::bigint,
         max(g.created_at),
         coalesce(array_agg(g.name order by g.created_at desc) filter (where g.k <= 2 and g.name is not null), '{}'),
         coalesce(array_agg(coalesce(g.avatar, '') order by g.created_at desc) filter (where g.k <= 2 and g.name is not null), '{}'),
         max(g.created_at) > coalesce((select at from seen), '-infinity'::timestamptz)
  from given g
  group by g.photo_id, g.tree_id
  order by max(g.created_at) desc
  limit least(greatest(n, 1), 100)
$$;

revoke all on function public.my_photo_activity(int) from public;
grant execute on function public.my_photo_activity(int) to authenticated;

create or replace function public.trending_trees(days int default 30, n int default 9)
returns table (tree_id text, people int, actions int)
language sql
security definer
set search_path = public, extensions
stable
as $$
  with since as (select now() - make_interval(days => least(greatest(days, 1), 90)) as t),
  acts as (
    select s.tree_id, s.user_id from public.sightings s, since
      where s.status = 'published' and s.tree_id is not null and s.photo is not null
        and coalesce(s.taken_at, s.updated_at) >= since.t
    union all
    select s.tree_id, l.user_id from public.photo_likes l
      join public.sightings s on lower(s.id::text) = regexp_replace(l.photo_id, '-(extra-[0-9]+|f-[0-9a-f]{8})$', ''), since
      where s.status = 'published' and s.tree_id is not null and l.created_at >= since.t
    union all
    select v.tree_id, v.user_id from public.tree_votes v, since
      where v.vote = 'up' and v.created_at >= since.t
    union all
    select sv.tree_id, sv.user_id from public.saves sv, since
      where sv.created_at >= since.t
  )
  select tree_id, count(distinct user_id)::int as people, count(*)::int as actions
  from acts
  where encode(digest(user_id::text, 'sha1'), 'hex') <> all (array[
    'cc6a542385091392e455911c0d7e351bf0148a4b',
    'ef98f5dbe51e86e6236031d19bdce2364272c6b6',
    'd4e6c578be12fd0916a6277fa7bba4b482405484',
    'a9c1498c827881dd41e3e8cd39edc1a8fbf399f9'
  ])
  group by tree_id
  order by people desc, actions desc, tree_id
  limit least(greatest(n, 1), 30)
$$;

revoke all on function public.trending_trees(int, int) from public;
grant execute on function public.trending_trees(int, int) to anon, authenticated;

notify pgrst, 'reload schema';
