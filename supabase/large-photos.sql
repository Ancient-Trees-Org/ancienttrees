-- LARGE PHOTOGRAPHS (Hidde, 2026-12-23: "Ja, in stappen"). A bucket for the
-- 3000 pixel copy of a reader's photograph, beside the 1600 one in `sightings`
-- that everything else keeps using. Private. Not in scripts/backup_storage.py's
-- list, on purpose: the small copy is what the backup keeps.
-- Safe to run again.

insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
  values ('sightings-large', 'sightings-large', false, 8000000, array['image/jpeg'])
  on conflict (id) do nothing;

-- Your own folder and nobody else's, as in sightings.sql.
drop policy if exists "own large photos" on storage.objects;
create policy "own large photos" on storage.objects
  for all to authenticated
  using (bucket_id = 'sightings-large' and auth.uid()::text = (storage.foldername(name))[1])
  with check (bucket_id = 'sightings-large' and auth.uid()::text = (storage.foldername(name))[1]);

-- The account's own number, 0 to 99, always the same; the app compares it with
-- large_photos_share (data/app-switches.json). -1: ours (the sha1 of
-- data/our-accounts.json), so a share of 0 is us alone. As push_state() does.
create or replace function public.large_photo_bucket()
returns int
language sql
security definer
set search_path = public
stable
as $$
  select case when encode(extensions.digest(me.id::text, 'sha1'), 'hex') in (
      'cc6a542385091392e455911c0d7e351bf0148a4b',
      'ef98f5dbe51e86e6236031d19bdce2364272c6b6',
      '15b6cea8f0b43b002181a235650f470069121c71') then -1
    else (('x' || substr(md5('large photos ' || me.id::text), 1, 7))::bit(28)::int % 100) end
  from (select auth.uid() as id) me
  where me.id is not null
$$;
revoke all on function public.large_photo_bucket() from public, anon;
grant execute on function public.large_photo_bucket() to authenticated;

notify pgrst, 'reload schema';
