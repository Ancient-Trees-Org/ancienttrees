-- Where a sighting's coordinate came from.
--
-- Hidde, 2026-12-23, on a photograph of the Brockwell Oak filed 2 km from the
-- tree: "if we're sure this photo is taken by a camera on a phone, we know the
-- GPS location of the photo is exact". We could not be sure: the row held a
-- coordinate and nothing about its origin.
--
-- 'device'  the phone's own precise, current fix at the shutter
-- 'photo'   the location stored in the photograph's file
-- 'placed'  a finger on the map, or the pin of the tree it was sent for
-- Null on rows from before the apps sent it.
--
-- NOTHING NEW ABOUT A PERSON: it says which of three things the coordinate
-- already stored in lat and lng is. An existing table, so no new GRANT, and
-- deletion is unchanged. The apps retry without the key until this is pasted,
-- and scripts/sightings_inbox.py reads it as optional.
--
-- Paste into Supabase, SQL editor, Run. Safe to run twice.

alter table public.sightings
  add column if not exists location_basis text
  check (location_basis is null or location_basis in ('device', 'photo', 'placed'));

notify pgrst, 'reload schema';
