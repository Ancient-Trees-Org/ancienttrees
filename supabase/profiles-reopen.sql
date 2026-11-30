-- UNDO OF profiles-lockdown.sql: the two read policies as public-profiles.sql
-- set them (every signed-in account reads profiles and follows). Written
-- 2026-11-30 after the lockdown was pasted before people-lookup.sql and
-- failed halfway; run it to be sure the current apps keep their names.
-- Safe to run twice; the lockdown itself waits for the new app builds.

drop policy if exists "own profile is readable" on public.profiles;
drop policy if exists "profiles are readable" on public.profiles;
create policy "profiles are readable" on public.profiles
  for select to authenticated using (true);

drop policy if exists "follows are readable" on public.follows;
create policy "follows are readable" on public.follows
  for select to authenticated using (true);

notify pgrst, 'reload schema';
