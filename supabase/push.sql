-- NOTIFICATIONS ON THE PHONE (Hidde, 2026-12-17: "Ja, via Google" for Firebase
-- on Android, then "Ja, bewaar die" for the table that keeps each phone's code;
-- hard list 1 and 5). Design: drafts/push-notifications-proposal-2026-12.md.
--
-- Paste once into the Supabase SQL editor and run it; idempotent.
--
-- * push_tokens: one row per phone that allowed notifications. token is the
--   address Apple or Google gives that phone; platform; lang (the language the
--   app speaks there) and tz (its time zone, so nothing arrives at night).
--   No model, no name. A token belongs to one account at a time.
-- * push_settings: one row per account: the six switches, and what the
--   account was last told (so nothing is sent twice and at most two a day go
--   out). On the account, never on the phone (hard rule 11).
-- * One rough last place per account, about ten kilometres, for "Tree suggestions"
--   (Hidde, 2026-12-18, "ok klinkt goed"). The phone rounds it before it sends
--   it and this file rounds again; always overwritten, never a history; only
--   while that switch is on; wiped when it goes off or location is refused, and
--   gone with the account.
-- * Both go with the account (on delete cascade).
-- * The phone writes only through the functions below. scripts/push_send.py
--   reads with the service key and decides who gets what.

create table if not exists public.push_tokens (
  token      text primary key check (char_length(token) between 20 and 500),
  user_id    uuid not null references auth.users (id) on delete cascade,
  platform   text not null check (platform in ('ios', 'android')),
  lang       text not null default 'en' check (char_length(lang) <= 8),
  tz         text not null default 'UTC' check (char_length(tz) <= 64),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index if not exists push_tokens_user on public.push_tokens (user_id);

create table if not exists public.push_settings (
  user_id      uuid primary key references auth.users (id) on delete cascade,
  tree_live    boolean not null default true,  -- Your tree on the map
  reactions    boolean not null default true,  -- Likes and notes
  followers    boolean not null default true,  -- New followers
  following    boolean not null default true,  -- From people you follow
  saved_photo  boolean not null default true,  -- New photos of saved trees
  nearby       boolean not null default true,  -- Tree suggestions
  asked_at     timestamptz,                    -- our own question was shown
  told_trees   uuid[] not null default '{}',   -- sightings already announced
  reactions_at timestamptz not null default now(),
  followers_at timestamptz not null default now(),
  following_at timestamptz not null default now(),
  saved_at     timestamptz not null default now(),
  nearby_at    timestamptz not null default now(), -- the last tree, or since when
  nearby_next  timestamptz,                    -- when the next one is due
  nearby_n     int not null default 0,         -- how many went, which sets the rhythm
  nearby_told  jsonb not null default '[]',    -- [[kind, tree_id, day]], never the same tree twice
  place_lat    numeric(3, 1),                  -- one rough place, a tenth of a degree
  place_lng    numeric(4, 1),
  sent_at      timestamptz[] not null default '{}',  -- the last sends, for the cap
  nearby_off_at timestamptz                    -- when "Tree suggestions" was last switched off (the brake, push_learn.py)
);
alter table public.push_settings add column if not exists nearby_off_at timestamptz;
-- At which moments our question was shown, each at most once: first (after a first tree
-- page), saved, added (Hidde, 2026-12-28, "ja en eventueel een derde kans"). Who was asked
-- before this column keeps asked_at, so the general question never comes twice.
alter table public.push_settings add column if not exists asked_why text[] not null default '{}';

-- How many of each message went out, never to whom: no account, no phone. Beside
-- the taps the app reports it says which ones are opened (scripts/push_report.py;
-- Hidde, 2026-12-18: "anders gaan we het nooit weten").
create table if not exists public.push_sent (
  id       bigint generated always as identity primary key,
  day      date not null default current_date,
  kind     text not null,
  what     text not null,
  lang     text not null,
  platform text not null,
  tree_id  text,
  form     text not null default '',  -- trees: "ask" ends on a question, "plain" does not (push_learn.py)
  n        int not null
);
alter table public.push_sent add column if not exists form text not null default '';

-- What the weekly learner decided (scripts/push_learn.py): the brake on tree
-- messages, which form goes to how many, and its one line for the digest. Only
-- the service key reads or writes it; only Hidde lifts the brake.
create table if not exists public.push_flags (
  key   text primary key,
  value jsonb not null,
  at    timestamptz not null default now()
);
alter table public.push_flags enable row level security;
grant all on public.push_flags to service_role;

alter table public.push_sent enable row level security;
alter table public.push_tokens enable row level security;
alter table public.push_settings enable row level security;
-- No policy for anon or authenticated: the phone goes through the functions.
-- A new table carries its own grant (Supabase stopped granting on 2026-10-30).
grant all on public.push_tokens to service_role;
grant all on public.push_settings to service_role;
grant select, insert on public.push_sent to service_role;
-- What the sender reads beside them.
grant select on public.follows, public.blocks, public.profiles, public.photo_likes,
  public.tree_notes, public.sightings, public.feed, public.saves to service_role;

-- When a photograph entered the feed. published_at is when it was SENT
-- (feed-sent-time.sql), so a post judged hours later would be missed by
-- "everything since the last notification". About the post, not a person.
alter table public.feed add column if not exists added_at timestamptz not null default now();
-- When a tree of ours joined the server's list (feed_publish.py writes it, and an
-- update leaves this alone): what "just added" counts from.
-- The trees already there are old: with now() every one of them would be told as
-- just added on the day this is pasted.
alter table public.feed_trees add column if not exists added_at timestamptz not null default '2020-01-01';
alter table public.feed_trees alter column added_at set default now();

-- What the app draws: the six columns behind its four switches, and whether to ask at all: every
-- account once (Hidde, 2026-12-17: "doe gewoon iedereen", no control group).
create or replace function public.push_state()
returns json
language sql
security definer
set search_path = public
stable
as $$
  select json_build_object(
    'tree_live', coalesce(s.tree_live, true),
    'reactions', coalesce(s.reactions, true),
    'followers', coalesce(s.followers, true),
    'following', coalesce(s.following, true),
    'saved_photo', coalesce(s.saved_photo, true),
    'nearby', coalesce(s.nearby, true),
    'ask', s.asked_at is null,
    'asked', to_json(coalesce(s.asked_why, '{}'::text[])),
    -- Opened for a few first (Hidde, 2026-12-21): the account's own number, 0 to 99,
    -- always the same; the app compares it with push_share (data/app-switches.json).
    -- -1: ours (the sha1 of data/our-accounts.json), so a share of 0 is us alone.
    'bucket', case when encode(extensions.digest(me.id::text, 'sha1'), 'hex') in (
        'cc6a542385091392e455911c0d7e351bf0148a4b',
        'ef98f5dbe51e86e6236031d19bdce2364272c6b6',
        '15b6cea8f0b43b002181a235650f470069121c71') then -1
      else (('x' || substr(md5('push share ' || me.id::text), 1, 7))::bit(28)::int % 100) end,
    -- The one in ten that hears nothing about trees (push_send.py held_out): no switch for them.
    'held', ('x' || substr(md5('trees nearby ' || me.id::text), 1, 7))::bit(28)::int % 10 = 0)
  from (select auth.uid() as id) me
  left join public.push_settings s on s.user_id = me.id
  where me.id is not null
$$;

-- Our question was on screen: never again for the same reason, on any phone. A build
-- from before 2026-12-28 sends no reason, which is the general question.
drop function if exists public.push_asked();
create or replace function public.push_asked(p_why text default 'first')
returns void
language plpgsql
security definer
set search_path = public
as $$
begin
  if auth.uid() is null then raise exception 'not signed in'; end if;
  if p_why is null or p_why not in ('first', 'saved', 'added') then raise exception 'unknown moment'; end if;
  insert into public.push_settings (user_id, asked_at, asked_why) values (auth.uid(), now(), array[p_why])
  on conflict (user_id) do update set
    asked_at = coalesce(push_settings.asked_at, now()),
    asked_why = case when p_why = any(push_settings.asked_why) then push_settings.asked_why
                     else push_settings.asked_why || p_why end;
end
$$;

-- One switch. Turning a kind back on starts from now, never with old news.
create or replace function public.set_push(
  p_tree_live boolean default null,
  p_reactions boolean default null,
  p_followers boolean default null,
  p_following boolean default null,
  p_saved_photo boolean default null,
  p_nearby boolean default null
) returns void
language plpgsql
security definer
set search_path = public
as $$
begin
  if auth.uid() is null then raise exception 'not signed in'; end if;
  insert into public.push_settings (user_id) values (auth.uid()) on conflict (user_id) do nothing;
  update public.push_settings s set
    told_trees = case when p_tree_live and not s.tree_live
                      then array(select g.id from public.sightings g
                                 where g.user_id = s.user_id and g.added and g.status = 'published')
                      else s.told_trees end,
    reactions_at = case when p_reactions and not s.reactions then now() else s.reactions_at end,
    followers_at = case when p_followers and not s.followers then now() else s.followers_at end,
    following_at = case when p_following and not s.following then now() else s.following_at end,
    saved_at = case when p_saved_photo and not s.saved_photo then now() else s.saved_at end,
    nearby_at = case when p_nearby and not s.nearby then now() else s.nearby_at end,
    nearby_next = case when p_nearby and not s.nearby then null else s.nearby_next end,
    nearby_off_at = case when p_nearby is false and s.nearby then now() else s.nearby_off_at end,
    place_lat = case when p_nearby is false then null else s.place_lat end,
    place_lng = case when p_nearby is false then null else s.place_lng end,
    tree_live = coalesce(p_tree_live, s.tree_live),
    reactions = coalesce(p_reactions, s.reactions),
    followers = coalesce(p_followers, s.followers),
    following = coalesce(p_following, s.following),
    saved_photo = coalesce(p_saved_photo, s.saved_photo),
    nearby = coalesce(p_nearby, s.nearby)
  where s.user_id = auth.uid();
end
$$;

-- Where this account roughly is: a tenth of a degree, about ten kilometres, the
-- last one only. Two nulls wipe it (location refused). Nothing is written while
-- "Tree suggestions" is off.
create or replace function public.set_push_place(p_lat double precision, p_lng double precision)
returns void
language plpgsql
security definer
set search_path = public
as $$
declare
  known boolean := coalesce(p_lat between -90 and 90 and p_lng between -180 and 180, false);
begin
  if auth.uid() is null then raise exception 'not signed in'; end if;
  update public.push_settings set
    place_lat = case when known then round(p_lat::numeric, 1) end,
    place_lng = case when known then round(p_lng::numeric, 1) end
  where user_id = auth.uid() and (nearby or not known);
end
$$;

-- This phone may be told things. The account's first phone starts from now:
-- trees that are on the map already are not news.
create or replace function public.register_push(p_token text, p_platform text, p_lang text, p_tz text)
returns void
language plpgsql
security definer
set search_path = public
as $$
declare
  me uuid := auth.uid();
begin
  if me is null then raise exception 'not signed in'; end if;
  insert into public.push_settings (user_id) values (me) on conflict (user_id) do nothing;
  if not exists (select 1 from public.push_tokens where user_id = me) then
    update public.push_settings set
      told_trees = array(select g.id from public.sightings g
                         where g.user_id = me and g.added and g.status = 'published'),
      reactions_at = now(), followers_at = now(), following_at = now(),
      saved_at = now(), nearby_at = now()
    where user_id = me;
  end if;
  insert into public.push_tokens (token, user_id, platform, lang, tz)
  values (p_token, me, p_platform, left(coalesce(p_lang, 'en'), 8), left(coalesce(p_tz, 'UTC'), 64))
  on conflict (token) do update
    set user_id = me, platform = excluded.platform, lang = excluded.lang,
        tz = excluded.tz, updated_at = now();
end
$$;

-- Signing out. Open to anon because the session may be gone by then; knowing
-- the token is the proof, and all it can do is stop that one phone.
create or replace function public.unregister_push(p_token text)
returns void
language sql
security definer
set search_path = public
as $$
  delete from public.push_tokens where token = p_token
$$;

-- The last phone gone (signed out, or Apple and Google no longer know it): the
-- rough place goes with it.
create or replace function public.forget_push_place()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
begin
  update public.push_settings set place_lat = null, place_lng = null
  where user_id = old.user_id and not exists (select 1 from public.push_tokens t where t.user_id = old.user_id);
  return null;
end
$$;
drop trigger if exists push_tokens_gone on public.push_tokens;
create trigger push_tokens_gone after delete on public.push_tokens
  for each row execute function public.forget_push_place();
revoke all on function public.forget_push_place() from public, anon, authenticated;

revoke all on function public.push_state() from public, anon;
revoke all on function public.push_asked(text) from public, anon;
revoke all on function public.set_push(boolean, boolean, boolean, boolean, boolean, boolean) from public, anon;
revoke all on function public.register_push(text, text, text, text) from public, anon;
revoke all on function public.set_push_place(double precision, double precision) from public, anon;
revoke all on function public.unregister_push(text) from public;
grant execute on function public.push_state() to authenticated;
grant execute on function public.push_asked(text) to authenticated;
grant execute on function public.set_push(boolean, boolean, boolean, boolean, boolean, boolean) to authenticated;
grant execute on function public.register_push(text, text, text, text) to authenticated;
grant execute on function public.set_push_place(double precision, double precision) to authenticated;
grant execute on function public.unregister_push(text) to anon, authenticated;

-- Every fifteen minutes Supabase's clock starts push-send.yml (GitHub drops
-- its own frequent schedules, judge-clock.sql). Same vault token; the call
-- carries only "main".
create or replace function public.knock_push_send()
returns void
language plpgsql
security definer
set search_path = public, extensions
as $$
declare
  tok text;
begin
  -- Nobody to tell: no run.
  if not exists (select 1 from public.push_tokens) then return; end if;
  select decrypted_secret into tok from vault.decrypted_secrets
   where name = 'github_dispatch_token' limit 1;
  if tok is null then return; end if;
  perform net.http_post(
    url := 'https://api.github.com/repos/Ancient-Trees-Org/ancienttrees/actions/workflows/push-send.yml/dispatches',
    body := jsonb_build_object('ref', 'main'),
    headers := jsonb_build_object(
      'Authorization', 'Bearer ' || tok,
      'Accept', 'application/vnd.github+json',
      'X-GitHub-Api-Version', '2022-11-28',
      'User-Agent', 'ancienttrees-push-send',
      'Content-Type', 'application/json'));
end;
$$;
revoke all on function public.knock_push_send() from public, anon, authenticated;
select cron.unschedule(jobid) from cron.job where jobname = 'push-send-clock';
select cron.schedule('push-send-clock', '*/15 * * * *', $$ select public.knock_push_send() $$);

notify pgrst, 'reload schema';
