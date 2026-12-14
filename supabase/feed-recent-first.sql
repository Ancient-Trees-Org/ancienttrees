-- FOR HIDDE TO PASTE (2026-12-14), after Supabase's Disk IO warning. Paste the
-- whole file in the SQL editor and press Run; safe to run twice:
-- https://supabase.com/dashboard/project/caimvxiyrtifilimlkqw/sql/new
--
-- feed() exactly as supabase/feed-one-per-visit.sql (one photograph per tree
-- per visit), with one line added: a shared photograph is looked at only when
-- its row changed in the last 14 days. The Feed already shows unchecked shares
-- of the last 14 days only, and a row changes when its photograph is shared,
-- so the result is the same rows; the database just stops looking at the
-- other ~1,050 shares on every Feed open. Checked on the live data the same
-- day: no row older than its photograph, 0 shares in the window the line
-- would miss. The index below makes the line cheap, and the reader judge's
-- ten-minute poll (scripts/reader_poll.py, "updated_at=gte.") uses it too.
--
-- The apps and the website need no change: they read feed() as before.
-- Revert: paste supabase/feed-one-per-visit.sql again.

create index if not exists sightings_shared_recent
  on public.sightings (updated_at desc)
  where shared and photo is not null;

create or replace function public.feed(
  n int default 24,
  before_at timestamptz default null,
  before_key text default null
)
returns table (
  key text,
  kind text,
  tree_id text,
  tree_name text,
  place text,
  url text,
  latitude double precision,
  longitude double precision,
  photo_url text,
  photo_w int,
  photo_h int,
  published_at timestamptz,
  author_name text,
  author_avatar text,
  author_id uuid,
  checked boolean
)
language sql
security definer
set search_path = public, extensions, storage
stable
as $$
  with posts as (
    select f.key, f.kind, f.tree_id, f.tree_name, f.place, f.url,
           f.latitude, f.longitude, f.photo_url, f.photo_w, f.photo_h,
           f.published_at, f.user_id, true as checked
      from public.feed f
     where not f.hidden
    union all
    select lower(s.id::text), case when s.tree_id is null then 'tree' else 'photo' end,
           s.tree_id, coalesce(ft.tree_name, nullif(s.name, ''), 'A tree'),
           coalesce(nullif(ft.place, ''), (select fp.name from public.feed_places fp
                      where abs(fp.lat - s.lat) < 0.5 and abs(fp.lng - s.lng) < 0.7
                      order by (fp.lat - s.lat) ^ 2 + ((fp.lng - s.lng) * cos(radians(s.lat))) ^ 2
                      limit 1), ''),
           -- A photograph of one of ours opens that tree; a tree they added
           -- opens its share page, /t without a slash (the live site answers
           -- /t/?id= with a 404: the first tile on /visitors, 2026-11-26).
           coalesce(ft.url, '/t?id=' || lower(s.id::text)),
           round(s.lat::numeric, 2)::double precision, round(s.lng::numeric, 2)::double precision,
           'https://caimvxiyrtifilimlkqw.supabase.co/storage/v1/object/public/shared-sightings/' || s.photo,
           null, null,
           coalesce(o.created_at, s.taken_at), s.user_id, false
      from public.sightings s
      left join storage.objects o on o.bucket_id = 'sightings' and o.name = s.photo
      left join public.feed_trees ft on ft.tree_id = s.tree_id
     where s.shared and s.photo is not null
       -- Recent rows only (2026-12-14): implied by the 14-day line below, see
       -- the head of this file; here it lets the index skip the old shares.
       -- An hour of margin for clocks between phone and server.
       and s.updated_at > now() - interval '14 days 1 hour'
       -- Only a share whose public copy exists: a row whose file is missing
       -- showed an empty tile (2026-11-26, a photo sent from a tree page,
       -- which until then made no public copy).
       and exists (select 1 from storage.objects so
                     where so.bucket_id = 'shared-sightings' and so.name = s.photo)
       and s.status in ('mine', 'sent', 'published')
       -- One post per photograph: the same picture sent twice by one reader
       -- (same moment, same fix; 2026-11-26, a Varese cedar sent as ours and
       -- again as a new tree) shows once, the copy tied to one of our trees
       -- first. The judge drops the repeat as a duplicate later.
       and not exists (select 1 from public.sightings s2
                        where s2.user_id = s.user_id and s2.id <> s.id
                          and s2.shared and s2.photo is not null
                          and s2.status in ('mine', 'sent', 'published')
                          and s2.taken_at = s.taken_at
                          and s2.lat = s.lat and s2.lng = s.lng
                          and ((s2.tree_id is not null and s.tree_id is null)
                               or ((s2.tree_id is null) = (s.tree_id is null) and s2.id < s.id)))
       and coalesce(o.created_at, s.taken_at) > now() - interval '14 days'
       and not exists (select 1 from public.feed f2 where f2.key = lower(s.id::text))
       and encode(digest(s.user_id::text, 'sha1'), 'hex') <> all (array[
         'cc6a542385091392e455911c0d7e351bf0148a4b',
         'ef98f5dbe51e86e6236031d19bdce2364272c6b6',
         'd4e6c578be12fd0916a6277fa7bba4b482405484',
         'a9c1498c827881dd41e3e8cd39edc1a8fbf399f9'
       ])
  )
  select p.key, p.kind, p.tree_id, p.tree_name, p.place, p.url,
         p.latitude, p.longitude, p.photo_url, p.photo_w, p.photo_h, p.published_at,
         case when pr.public then pr.display_name end,
         case when pr.public then pr.avatar_url end,
         case when pr.public and auth.uid() is not null then p.user_id end,
         p.checked
    from posts p
    left join public.profiles pr on pr.user_id = p.user_id
   where (before_at is null
      or p.published_at < before_at
      or (p.published_at = before_at and p.key < before_key))
     -- ONE PHOTOGRAPH PER TREE PER VISIT (Hidde, 2026-11-29: "als er twee fotos van
     -- dezelfde boom zijn we gewoon 1tje kiezen - het bordje ... hoeft niet echt in de
     -- feed"; a reader in Glasgow shared the Suffragette Oak twice, once with its sign,
     -- and the Argyle Street Ash twice, each pair within a minute). The newest of one
     -- person's photographs of one tree within 24 hours stands for the visit; a later
     -- visit, a season on, is a post of its own. All photographs stay on the tree's page.
     and not exists (select 1 from posts q
                      where p.tree_id is not null and q.tree_id = p.tree_id
                        and q.user_id = p.user_id and q.key <> p.key
                        and (q.published_at > p.published_at
                             or (q.published_at = p.published_at and q.key > p.key))
                        and q.published_at < p.published_at + interval '24 hours')
   order by p.published_at desc, p.key desc
   limit least(greatest(n, 1), 48)
$$;

revoke all on function public.feed(int, timestamptz, text) from public;
grant execute on function public.feed(int, timestamptz, text) to anon, authenticated;
