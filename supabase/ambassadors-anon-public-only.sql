-- Ambassadors: a stranger without an account sees only the public ones.
--
-- Found 2026-12-09 (Hidde: "zijn we goed beschermd?"): with only the website's
-- publishable key, anybody could list every ambassador row, the account id and
-- place of people who chose "not public" included. No name or address was in
-- it, but "not public" should mean what it says.
--
-- Who reads the table, checked the same day: the website's AmbassadorLine and
-- profile page, the iPhone app (Kit/Profiles.swift) and the Android app
-- (account/Profiles.kt) all read it signed in, with the person's own token;
-- the city pages are built from data/ambassadors.json, which
-- scripts/ambassador.py fills with the service key. So signed-in readers keep
-- every row, as supabase/ambassadors.sql meant ("the app shows the badge to
-- signed-in readers regardless"), and only the anonymous read narrows.
--
-- Paste in the SQL editor:
-- https://supabase.com/dashboard/project/caimvxiyrtifilimlkqw/sql/new
-- Check afterwards, with the publishable key from site/src/lib: a read of
-- /rest/v1/ambassadors?select=public&public=eq.false returns [].

drop policy if exists "ambassadors are readable" on public.ambassadors;

create policy "ambassadors are readable when signed in" on public.ambassadors
  for select to authenticated using (true);

create policy "public ambassadors are readable by anyone" on public.ambassadors
  for select to anon using (public = true);
