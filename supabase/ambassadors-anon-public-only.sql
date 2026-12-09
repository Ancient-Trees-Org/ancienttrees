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
-- Second version, same evening: the first pasted cleanly and changed nothing,
-- because read policies add up and the table carried another one besides
-- "ambassadors are readable". So this drops EVERY read policy on the table,
-- whatever its name, before setting the two below, and ends by listing what
-- stands.
--
-- Paste in the SQL editor:
-- https://supabase.com/dashboard/project/caimvxiyrtifilimlkqw/sql/new
-- Check afterwards, with the publishable key from site/src/lib: a read of
-- /rest/v1/ambassadors?select=public&public=eq.false returns [].

do $$
declare p record;
begin
  for p in
    select policyname from pg_policies
    where schemaname = 'public' and tablename = 'ambassadors' and cmd in ('SELECT', 'ALL')
  loop
    execute format('drop policy %I on public.ambassadors', p.policyname);
  end loop;
end $$;

create policy "ambassadors are readable when signed in" on public.ambassadors
  for select to authenticated using (true);

create policy "public ambassadors are readable by anyone" on public.ambassadors
  for select to anon using (public = true);

-- What stands now: expect the two above and "own consent is writable".
select policyname, cmd, roles, qual from pg_policies
where schemaname = 'public' and tablename = 'ambassadors';
