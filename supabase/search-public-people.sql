-- PEOPLE IN THE ONE SEARCH FIELD (Hidde, 2026-11-30: "Ja, bouw het";
-- CONVENTIONS.md "People in the one search field").
--
-- The big search on the website and in both apps shows at most two people
-- under the trees and places, and only PUBLIC profiles (what Hidde was shown
-- and agreed). Find people keeps search_people (people-lookup.sql), which
-- finds private profiles too, the way Instagram's account search does.
--
--   search_public_people(q, n)  three letters or more, where a word of the
--                               name begins, public profiles only, never
--                               yourself, never somebody either of you
--                               blocked, at most n (and never more than 25).
--
-- A name and a picture, nothing else. No new table, no new column, nothing new
-- stored: the privacy page is unchanged. Until this is pasted the website and
-- the apps read the profiles table with public=true instead, which stops
-- working once profiles-lockdown.sql is pasted, so paste this one first (any
-- time; it changes nothing on its own). Supabase, SQL editor, Run. Safe to run
-- twice.

create or replace function public.search_public_people(q text, n int default 2)
returns table (user_id uuid, display_name text, avatar_url text)
language sql
security definer
set search_path = public
stable
as $$
  with t as (
    select lower(replace(replace(replace(btrim(coalesce(q, '')), '\', '\\'), '%', '\%'), '_', '\_')) as w
  )
  select p.user_id, p.display_name, p.avatar_url
  from public.profiles p, t
  where auth.uid() is not null
    and char_length(btrim(coalesce(q, ''))) >= 3
    and p.public is true
    and p.user_id <> auth.uid()
    and (lower(p.display_name) like t.w || '%' or lower(p.display_name) like '% ' || t.w || '%')
    and not exists (select 1 from public.blocks b
                    where (b.blocker = auth.uid() and b.blocked = p.user_id)
                       or (b.blocker = p.user_id and b.blocked = auth.uid()))
  order by (lower(p.display_name) like t.w || '%') desc, p.display_name, p.user_id
  limit least(greatest(coalesce(n, 2), 1), 25)
$$;

revoke all on function public.search_public_people(text, int) from public;
revoke all on function public.search_public_people(text, int) from anon;
grant execute on function public.search_public_people(text, int) to authenticated;

notify pgrst, 'reload schema';
