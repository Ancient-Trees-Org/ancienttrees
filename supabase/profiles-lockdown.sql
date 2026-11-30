-- STEP 2 OF PEOPLE ARE LOOKED UP, NEVER LISTED (see people-lookup.sql).
--
-- PASTE ONLY WHEN: people-lookup.sql is in, and the iOS and Android builds
-- that call search_people() and profiles_by_ids() are the ones in the stores.
-- An older build that still reads the table shows followers without names
-- and finds nobody in search; the website follows on its own deploy.
--
-- After this:
--   profiles  each account reads its own row, nobody else's. Names and
--             pictures of others come through the doors in people-lookup.sql
--             and the existing functions (public_profile, suggested_*, feed,
--             photo_likers), which already answer only what a profile shows.
--   follows   a row is readable by the two people in it, and by anybody else
--             only when both of them have a public profile. A private account
--             no longer shows up in a stranger's follower list.
--
-- Undo: run the two "profiles are readable" / "follows are readable"
-- policies from public-profiles.sql again. Safe to run twice.

drop policy if exists "profiles are readable" on public.profiles;
drop policy if exists "own profile is readable" on public.profiles;
create policy "own profile is readable" on public.profiles
  for select to authenticated using (auth.uid() = user_id);

drop policy if exists "follows are readable" on public.follows;
create policy "follows are readable" on public.follows
  for select to authenticated using (
    auth.uid() = follower
    or auth.uid() = followee
    or (public.profile_is_public(follower) and public.profile_is_public(followee))
  );

notify pgrst, 'reload schema';
