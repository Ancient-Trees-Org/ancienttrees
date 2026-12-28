-- FOR HIDDE TO PASTE (2026-12-28). Paste the whole file and press Run; safe to run twice:
-- https://supabase.com/dashboard/project/caimvxiyrtifilimlkqw/sql/new
--
-- NEW FROM VISITORS SKIPS WHAT THE FEED SKIPS (Hidde, 2026-12-28: a sign as a
-- tile on Discover; "op de feed is dit al verbeterd maar verbeter dit voor
-- alles wat die sql uitleest"). The two functions behind the apps' row and its
-- See all, exactly as visitor-photos.sql had them, with one line added to each:
-- a sending the Feed hides (only a sign, people posing, or a lesser photograph
-- of the same visit; scripts/feed_publish.py) is left out here too, so somebody's
-- better photograph keeps its place in front. Nothing new is stored.

create or replace function public.visitor_photos(
  n int default 24,
  before_at timestamptz default null,
  before_id uuid default null
)
returns table (
  sighting_id uuid,
  tree_id text,
  published_at timestamptz,
  author_name text,
  author_avatar text,
  author_id uuid
)
language sql
security definer
set search_path = public, extensions, storage
stable
as $$
  select id, tree_id, at, author_name, author_avatar, author_id
  from (
    select s.id, s.tree_id,
           coalesce(o.created_at, s.taken_at, s.updated_at) as at,
           case when p.public then p.display_name end as author_name,
           case when p.public then p.avatar_url end as author_avatar,
           case when p.public and auth.uid() is not null then s.user_id end as author_id
    from public.sightings s
    left join storage.objects o on o.bucket_id = 'sightings' and o.name = s.photo
    left join public.profiles p on p.user_id = s.user_id
    where s.status = 'published' and s.tree_id is not null and s.photo is not null
      and not exists (select 1 from public.feed f where f.key = lower(s.id::text) and f.hidden)
      and encode(digest(s.user_id::text, 'sha1'), 'hex') <> all (array[
        'cc6a542385091392e455911c0d7e351bf0148a4b',
        'ef98f5dbe51e86e6236031d19bdce2364272c6b6',
        'd4e6c578be12fd0916a6277fa7bba4b482405484',
        'a9c1498c827881dd41e3e8cd39edc1a8fbf399f9'
      ])
  ) sent
  where before_at is null or (at, id) < (before_at, before_id)
  order by at desc, id desc
  limit least(greatest(n, 1), 48)
$$;

revoke all on function public.visitor_photos(int, timestamptz, uuid) from public;
grant execute on function public.visitor_photos(int, timestamptz, uuid) to anon, authenticated;

-- AND THE HOME ROW ON THE SAME CLOCK (the same paste; new-from-visitors.sql
-- carries the same text). Hidde asked for "the most recent uploads" on
-- 2026-11-07; taken_at was the nearest clock then, the upload time is the
-- real one. Each person's newest first, everyone once before anyone twice,
-- as before.
create or replace function public.new_from_visitors(n int default 12)
returns table (
  sighting_id uuid,
  tree_id text,
  published_at timestamptz,
  author_name text,
  author_avatar text,
  author_id uuid
)
language sql
security definer
set search_path = public, extensions, storage
stable
as $$
  select id, tree_id, at, author_name, author_avatar, author_id
  from (
    select s.id, s.tree_id, coalesce(o.created_at, s.taken_at, s.updated_at) as at,
           case when p.public then p.display_name end as author_name,
           case when p.public then p.avatar_url end as author_avatar,
           case when p.public and auth.uid() is not null then s.user_id end as author_id,
           row_number() over (partition by s.user_id
                              order by coalesce(o.created_at, s.taken_at, s.updated_at) desc) as turn
    from public.sightings s
    left join storage.objects o on o.bucket_id = 'sightings' and o.name = s.photo
    left join public.profiles p on p.user_id = s.user_id
    where s.status = 'published' and s.tree_id is not null and s.photo is not null
      and not exists (select 1 from public.feed f where f.key = lower(s.id::text) and f.hidden)
      and encode(digest(s.user_id::text, 'sha1'), 'hex') <> all (array[
        'cc6a542385091392e455911c0d7e351bf0148a4b',
        'ef98f5dbe51e86e6236031d19bdce2364272c6b6',
        'd4e6c578be12fd0916a6277fa7bba4b482405484',
        'a9c1498c827881dd41e3e8cd39edc1a8fbf399f9'
      ])
  ) ranked
  order by turn, at desc
  limit least(greatest(n, 1), 24)
$$;

revoke all on function public.new_from_visitors(int) from public;
grant execute on function public.new_from_visitors(int) to anon, authenticated;

-- Tell the API about the new function at once.
notify pgrst, 'reload schema';
