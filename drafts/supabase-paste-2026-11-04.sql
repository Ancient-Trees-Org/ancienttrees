-- Recent searches: the last places, trees and species a signed-in person
-- PICKED from a search field, shown under the empty field on every surface
-- (Hidde approved the design and this table on 2026-11-04: "i like all your
-- proposals please build"; hard list 1, a new account table needs his yes).
--
-- Paste this once into the Supabase SQL editor (dashboard > SQL) and run it.
-- Everything in it is idempotent; running it twice is safe. Until it is
-- pasted, the web and the app get 404 from the REST endpoint and simply draw
-- no Recent section.
--
-- Design notes:
-- * primary key (user_id, kind, key): picking the same thing again only moves
--   it to the top. Clients upsert against exactly this conflict target with
--   searched_at = now().
-- * kind is city | country | species | tree | place; key is the slug, the
--   name, or for a real place "lat,lng"; label and sub are what the row draws.
--   Only results the person picked are stored, never half-typed text.
-- * Clients read the newest five within 90 days; older rows are never shown
--   and are deleted by the client's read (below) or by anyone running the
--   cleanup statement at the bottom.
-- * references auth.users on delete cascade: deleting the account removes
--   every row (account deletion stays end to end).
-- * RLS: a person reads, writes and deletes only their own rows. The anon
--   key can do nothing here, so the grant leaves anon out.

create table if not exists public.recent_searches (
  user_id     uuid not null default auth.uid() references auth.users (id) on delete cascade,
  kind        text not null check (kind in ('city', 'country', 'species', 'tree', 'place')),
  key         text not null,
  label       text not null default '',
  sub         text not null default '',
  searched_at timestamptz not null default now(),
  primary key (user_id, kind, key)
);

create index if not exists recent_searches_newest
  on public.recent_searches (user_id, searched_at desc);

alter table public.recent_searches enable row level security;

drop policy if exists "own recent searches select" on public.recent_searches;
create policy "own recent searches select" on public.recent_searches
  for select using (auth.uid() = user_id);

drop policy if exists "own recent searches insert" on public.recent_searches;
create policy "own recent searches insert" on public.recent_searches
  for insert with check (auth.uid() = user_id);

drop policy if exists "own recent searches update" on public.recent_searches;
create policy "own recent searches update" on public.recent_searches
  for update using (auth.uid() = user_id) with check (auth.uid() = user_id);

drop policy if exists "own recent searches delete" on public.recent_searches;
create policy "own recent searches delete" on public.recent_searches
  for delete using (auth.uid() = user_id);

-- Supabase no longer grants API access to new tables automatically
-- (2026-10-30): the roles that need it, and only those.
grant select, insert, update, delete on public.recent_searches to authenticated;
grant select, insert, update, delete on public.recent_searches to service_role;

-- Entries older than 90 days are never shown; this removes them for everyone.
delete from public.recent_searches where searched_at < now() - interval '90 days';
-- Who photographed trees in the places you saved or collected: the second half
-- of "Suggested" under the empty Find people field.
--
-- Hidde, 2026-11-04, on the design page (drafts/design-2026-11-04, section 3):
-- "i like all your proposals please build". The convention is in
-- CONVENTIONS.md, "The empty Find people screen" (2026-11-03): Strava, AllTrails
-- and Instagram fill the space under an empty people search with suggested
-- people. Contacts and Facebook are new personal data (hard list 1), so ours
-- suggests only from what is already public: ambassadors (from the feed) and,
-- through this function, public profiles whose photographs are on the trees
-- of a place.
--
-- WHAT IT RETURNS, and nothing else: per place, the user id, display name,
-- avatar url and how many of that place's trees the person photographed.
-- Never a date, never which trees, never a private sighting: only sightings
-- the site published (status 'published', which is a photograph on the
-- tree's page), only profiles their owner made public, never the caller,
-- never somebody either of the two has blocked. Signed-in only, like names
-- and the follow graph (public-profiles.sql).
--
-- No new table and no new column. The sightings stay behind their own-rows
-- RLS (sightings.sql); this security-definer function is the one door, as
-- public_profile() is.
--
-- `places` is {"utrecht": ["utr_001", ...], "baarn": [...]}: the client knows
-- which trees are in which place from the feed, the server does not.
--
-- Paste into Supabase, SQL editor, Run. Safe to run twice. Until it is run
-- both surfaces show only the ambassadors.

create or replace function public.suggested_photographers(places jsonb)
returns table (place text, user_id uuid, display_name text, avatar_url text, trees int)
language sql
security definer
set search_path = public
stable
as $$
  with wanted as (
    select k.key as place, t.tree_id
    from jsonb_each(coalesce(places, '{}'::jsonb)) k
    cross join lateral jsonb_array_elements_text(
      case when jsonb_typeof(k.value) = 'array' then k.value else '[]'::jsonb end) t(tree_id)
    limit 2000
  )
  select w.place, p.user_id, p.display_name, p.avatar_url,
         count(distinct s.tree_id)::int as trees
  from wanted w
  join public.sightings s on s.tree_id = w.tree_id and s.status = 'published'
  join public.profiles p on p.user_id = s.user_id
  where auth.uid() is not null
    and p.public
    and coalesce(p.display_name, '') <> ''
    and p.user_id <> auth.uid()
    and not exists (select 1 from public.blocks b
                    where (b.blocker = auth.uid() and b.blocked = p.user_id)
                       or (b.blocker = p.user_id and b.blocked = auth.uid()))
  group by w.place, p.user_id, p.display_name, p.avatar_url
  order by trees desc, p.display_name
  limit 30
$$;

revoke all on function public.suggested_photographers(jsonb) from public;
revoke all on function public.suggested_photographers(jsonb) from anon;
grant execute on function public.suggested_photographers(jsonb) to authenticated;
