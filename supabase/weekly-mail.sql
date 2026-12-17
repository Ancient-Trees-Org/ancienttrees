-- FOR HIDDE TO PASTE in the Supabase SQL editor (2026-12-17). Safe to run twice.
--
-- UNSUBSCRIBING FROM THE WEEKLY TREE MAIL WITHOUT SIGNING IN. The link at the
-- foot of every weekly mail (scripts/weekly_mail.py) opens
-- /account/unsubscribe with a code that is this person's alone; one tap turns
-- `weekly` off in mail_consent and writes the same proof line in
-- mail_consent_log as the switch in Settings does. No new table, no new column,
-- nothing new about anybody.
--
-- The code is the account id plus a seal made with a secret that this file
-- makes itself, inside Supabase's vault. Nobody sees it, and nobody can make a
-- code for somebody else. A code can do one thing: turn this one mail off, or
-- on again right after.
--
-- Revert: drop function public.weekly_mail_by_link(text, boolean, text);
--         drop function public.weekly_mail_tokens();

do $$
begin
  if not exists (select 1 from vault.secrets where name = 'weekly_mail_link') then
    perform vault.create_secret(encode(extensions.gen_random_bytes(32), 'hex'), 'weekly_mail_link');
  end if;
end $$;

create or replace function public.weekly_mail_seal(p_user uuid)
returns text language sql stable security definer set search_path = public, extensions as $$
  select p_user::text || '.' || left(encode(extensions.hmac(p_user::text, s.decrypted_secret, 'sha256'), 'hex'), 32)
  from vault.decrypted_secrets s where s.name = 'weekly_mail_link' limit 1;
$$;
revoke all on function public.weekly_mail_seal(uuid) from public, anon, authenticated;

-- For the sender alone: everybody who has the weekly mail on, with their code.
create or replace function public.weekly_mail_tokens()
returns table (user_id uuid, token text)
language sql stable security definer set search_path = public as $$
  select c.user_id, public.weekly_mail_seal(c.user_id) from public.mail_consent c where c.weekly;
$$;
revoke all on function public.weekly_mail_tokens() from public, anon, authenticated;
grant execute on function public.weekly_mail_tokens() to service_role;

-- The link. True when the code is real, also when the mail was off already.
create or replace function public.weekly_mail_by_link(p_token text, p_on boolean default false, p_words text default '')
returns boolean
language plpgsql security definer set search_path = public as $$
declare
  who uuid;
  cur boolean;
begin
  if p_token !~ '^[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}\.[0-9a-f]{32}$' then return false; end if;
  who := split_part(p_token, '.', 1)::uuid;
  if p_token is distinct from public.weekly_mail_seal(who) then return false; end if;
  select weekly into cur from public.mail_consent where user_id = who for update;
  if cur is null then return false; end if;
  if cur is distinct from p_on then
    update public.mail_consent set weekly = p_on, updated_at = now() where user_id = who;
    insert into public.mail_consent_log (user_id, topic, turned_on, given_where, words)
    values (who, 'weekly', p_on, 'weekly-mail-link', left(coalesce(p_words, ''), 300));
  end if;
  return true;
end $$;
revoke all on function public.weekly_mail_by_link(text, boolean, text) from public;
grant execute on function public.weekly_mail_by_link(text, boolean, text) to anon, authenticated, service_role;
