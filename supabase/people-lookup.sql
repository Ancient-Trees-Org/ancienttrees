-- PEOPLE ARE LOOKED UP, NEVER LISTED (Hidde, 2026-11-30: "als je blijft
-- scrollen ... de complete data-lijst aan gebruikers zien. Is dat netjes?",
-- then "Ja, bouw het").
--
-- What was wrong: the profiles table was readable in full by every signed-in
-- account (public-profiles.sql, "profiles are readable" using (true)). The
-- apps asked it politely (a name of two letters, 25 rows), but anybody with a
-- free account and the website's key could fetch every account in one call,
-- private ones included, with country (also when "Don't show" was chosen),
-- the day the account opened and when it last looked at its activity.
-- Instagram, Strava and AllTrails let you find one person by name; none hands
-- out the whole list.
--
-- STEP 1 (this file, paste now, changes nothing visible): two doors that give
-- out a name and a picture and nothing else.
--   search_people(q, n)   a name of at least two letters, at most 25 rows,
--                         never somebody either of you blocked.
--   profiles_by_ids(ids)  names and pictures for ids you already hold (a
--                         follower list, your blocked list), at most 200.
-- The apps and the website call these from the builds that carry this file.
--
-- STEP 2 is supabase/profiles-lockdown.sql: it closes the table itself. Paste
-- it only once the app builds that use these doors are out, or older phones
-- show followers without names.
--
-- No new table, no new column, nothing new stored: the privacy page is
-- unchanged. Paste into Supabase, SQL editor, Run. Safe to run twice.

create or replace function public.search_people(q text, n int default 25)
returns table (user_id uuid, display_name text, avatar_url text)
language sql
security definer
set search_path = public
stable
as $$
  select p.user_id, p.display_name, p.avatar_url
  from public.profiles p
  where auth.uid() is not null
    and char_length(btrim(coalesce(q, ''))) >= 2
    and p.display_name ilike '%' || replace(replace(replace(btrim(q), '\', '\\'), '%', '\%'), '_', '\_') || '%'
    and not exists (select 1 from public.blocks b
                    where (b.blocker = auth.uid() and b.blocked = p.user_id)
                       or (b.blocker = p.user_id and b.blocked = auth.uid()))
  order by (lower(p.display_name) like lower(btrim(q)) || '%') desc, p.display_name, p.user_id
  limit least(greatest(coalesce(n, 25), 1), 25)
$$;

revoke all on function public.search_people(text, int) from public;
revoke all on function public.search_people(text, int) from anon;
grant execute on function public.search_people(text, int) to authenticated;

create or replace function public.profiles_by_ids(ids uuid[])
returns table (user_id uuid, display_name text, avatar_url text)
language sql
security definer
set search_path = public
stable
as $$
  select p.user_id, p.display_name, p.avatar_url
  from public.profiles p
  where auth.uid() is not null
    and coalesce(cardinality(ids), 0) between 1 and 200
    and p.user_id = any(ids)
$$;

revoke all on function public.profiles_by_ids(uuid[]) from public;
revoke all on function public.profiles_by_ids(uuid[]) from anon;
grant execute on function public.profiles_by_ids(uuid[]) to authenticated;

-- Used by profiles-lockdown.sql's follows policy; harmless on its own.
create or replace function public.profile_is_public(uid uuid)
returns boolean
language sql
security definer
set search_path = public
stable
as $$
  select coalesce((select p.public from public.profiles p where p.user_id = uid), false)
$$;

revoke all on function public.profile_is_public(uuid) from public;
revoke all on function public.profile_is_public(uuid) from anon;
grant execute on function public.profile_is_public(uuid) to authenticated;

notify pgrst, 'reload schema';
