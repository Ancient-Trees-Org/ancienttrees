-- A HEART ON A VISITOR'S NOTE, AND OUR ANSWER UNDER IT (Hidde, 2026-12-08:
-- "wel likes!", then "Ja, bouw het" on drafts/design-2026-12-08-note-answer;
-- his yes to the new table, hard list 1). Readers do not reply to each other
-- ("can of worms ... concurenten doen het ook niet"); only we answer, as the
-- owner does on Google Maps ("Response from the owner").
-- CONVENTIONS.md "A heart and our answer on a visitor's note".
--
-- Paste once into the Supabase SQL editor and run it; idempotent.
--
-- 1. Every note gets a stable id. The heart is a row in photo_likes with
--    photo_id 'note-<id>', so the heart, its count and "who gave one"
--    (photo_like_counts, photo_likers) are the photograph's, on every surface.
--    Upserting a note against (user_id, tree_id) keeps its id.
-- 2. note_answers: our answer, one per note, written only with the service key
--    (scripts/tree_notes.py --answer). No policy for anon or authenticated:
--    read only through tree_notes_for(). A deleted note takes its answer with it.
-- 3. tree_notes_for() gains note_id, answer and answered_at. The return type
--    changes, so the function is dropped first (as reader-names.sql did).

alter table public.tree_notes add column if not exists id uuid not null default gen_random_uuid();
create unique index if not exists tree_notes_id on public.tree_notes (id);

create table if not exists public.note_answers (
  note_id     uuid primary key references public.tree_notes (id) on delete cascade,
  body        text not null check (char_length(body) between 1 and 600),
  answered_at timestamptz not null default now()
);

alter table public.note_answers enable row level security;
-- A new table carries its own grant (Supabase stopped granting on 2026-10-30).
grant all on public.note_answers to service_role;

drop function if exists public.tree_notes_for(text[]);
create function public.tree_notes_for(ids text[])
returns table (
  tree_id text,
  body text,
  created_at timestamptz,
  author_name text,
  author_avatar text,
  author_id uuid,
  note_id uuid,
  answer text,
  answered_at timestamptz
)
language sql
security definer
set search_path = public
stable
as $$
  select n.tree_id, n.body, n.created_at,
         case when p.public then p.display_name end,
         case when p.public then p.avatar_url end,
         case when p.public and auth.uid() is not null then n.user_id end,
         n.id,
         a.body,
         a.answered_at
  from public.tree_notes n
  left join public.profiles p on p.user_id = n.user_id
  left join public.note_answers a on a.note_id = n.id
  where n.tree_id = any(ids) and not n.hidden
  order by n.created_at desc
  limit 200
$$;

revoke all on function public.tree_notes_for(text[]) from public;
grant execute on function public.tree_notes_for(text[]) to anon, authenticated;

notify pgrst, 'reload schema';
