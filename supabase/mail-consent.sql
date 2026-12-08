-- MAIL CONSENT, on the account (Hidde, 2026-12-08: "Ja, bouw het").
--
-- Two choices per account: the weekly tree mail (his newsletter for later, "onze
-- toekomstige weekly mail die ik ooit ga maken als we vele mensen hebben") and
-- product updates. Both start OFF. An unticked box on the email sign-up step
-- ("Get our weekly tree mail and product updates", AllTrails' place for it) turns
-- both on; the Email group in Settings turns each on or off (komoot's two
-- switches). Design and sources: drafts/design-2026-12-08-mail-consent/.
--
-- PROOF (ACM asks for it up to five years after a mail is sent): every change is
-- a row in mail_consent_log with the moment, where it was given (web-signup,
-- ios-signup, android-signup, web-settings, ios-settings, android-settings) and
-- the exact words the person saw. Hard rule 11: on the account, never on the
-- device. Deleting the account deletes both tables' rows (on delete cascade),
-- with everything else, as /privacy promises.
--
-- TWO ROUTES IN AT SIGN-UP, because the tick is made before there is an account:
-- 1. A NEW account: the sign-in mail request carries data.mail_yes (where) and
--    data.mail_words; Supabase puts that in raw_user_meta_data when it creates
--    the user, which is AT THE REQUEST, before anybody has opened the link. So
--    the trigger below records it only when the address is confirmed (the link
--    used): a stranger typing somebody else's address gives no yes. Works even
--    when the link is opened on another device.
-- 2. An EXISTING account ticking the box: the client calls set_mail_consent()
--    once signed in (it held the tick in memory, or on the web in the pending
--    intent it already keeps for the half hour a link is valid).
--
-- Nothing in this file sends mail. A sender reads mail_consent; nothing does yet.

create table if not exists public.mail_consent (
  user_id    uuid primary key references auth.users(id) on delete cascade,
  weekly     boolean not null default false,
  product    boolean not null default false,
  updated_at timestamptz not null default now()
);

create table if not exists public.mail_consent_log (
  id        bigint generated always as identity primary key,
  user_id   uuid not null references auth.users(id) on delete cascade,
  topic     text not null check (topic in ('weekly', 'product')),
  turned_on boolean not null,
  at        timestamptz not null default now(),
  given_where text not null,
  words     text not null
);
create index if not exists mail_consent_log_user on public.mail_consent_log (user_id, at desc);

alter table public.mail_consent enable row level security;
alter table public.mail_consent_log enable row level security;

-- Read your own choices; every write goes through the functions below, so the
-- log can never be skipped.
drop policy if exists "read own mail consent" on public.mail_consent;
create policy "read own mail consent" on public.mail_consent
  for select to authenticated using (user_id = auth.uid());

-- Supabase no longer grants API access to new tables by itself (2026-10-30).
grant select on public.mail_consent to authenticated;
grant all on public.mail_consent to service_role;
grant all on public.mail_consent_log to service_role;

-- The one way to change a choice. A null leaves that topic as it is; a value
-- that equals the current one writes nothing to the log.
create or replace function public.set_mail_consent(
  p_weekly boolean default null,
  p_product boolean default null,
  p_where text default 'unknown',
  p_words text default ''
) returns public.mail_consent
language plpgsql
security definer
set search_path = public
as $$
declare
  me uuid := auth.uid();
  cur public.mail_consent;
begin
  if me is null then
    raise exception 'not signed in';
  end if;
  insert into public.mail_consent (user_id) values (me) on conflict (user_id) do nothing;
  select * into cur from public.mail_consent where user_id = me for update;
  if p_weekly is not null and p_weekly <> cur.weekly then
    insert into public.mail_consent_log (user_id, topic, turned_on, given_where, words)
    values (me, 'weekly', p_weekly, left(coalesce(p_where, 'unknown'), 40), left(coalesce(p_words, ''), 300));
    cur.weekly := p_weekly;
  end if;
  if p_product is not null and p_product <> cur.product then
    insert into public.mail_consent_log (user_id, topic, turned_on, given_where, words)
    values (me, 'product', p_product, left(coalesce(p_where, 'unknown'), 40), left(coalesce(p_words, ''), 300));
    cur.product := p_product;
  end if;
  update public.mail_consent
     set weekly = cur.weekly, product = cur.product, updated_at = now()
   where user_id = me
  returning * into cur;
  return cur;
end
$$;

revoke all on function public.set_mail_consent(boolean, boolean, text, text) from public, anon;
grant execute on function public.set_mail_consent(boolean, boolean, text, text) to authenticated;

-- Route 1: the tick on a sign-up that created the account, once the address is
-- confirmed.
create or replace function public.mail_consent_at_signup()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
declare
  w text := new.raw_user_meta_data->>'mail_yes';
  words text := coalesce(new.raw_user_meta_data->>'mail_words', '');
begin
  if w is null or w = '' or new.email_confirmed_at is null then
    return new;
  end if;
  if tg_op = 'UPDATE' and old.email_confirmed_at is not null then
    return new;
  end if;
  insert into public.mail_consent (user_id, weekly, product) values (new.id, true, true)
  on conflict (user_id) do update set weekly = true, product = true, updated_at = now();
  insert into public.mail_consent_log (user_id, topic, turned_on, given_where, words)
  values (new.id, 'weekly', true, left(w, 40), left(words, 300)),
         (new.id, 'product', true, left(w, 40), left(words, 300));
  return new;
end
$$;

drop trigger if exists mail_consent_at_signup on auth.users;
create trigger mail_consent_at_signup after insert or update of email_confirmed_at on auth.users
  for each row execute function public.mail_consent_at_signup();
