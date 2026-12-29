-- Longer words with a tree somebody added.
--
-- 2026-12-29: an age of 61 characters made the database refuse the whole tree,
-- photograph and all, on every retry, while the app said nothing. People tell the
-- story of a tree's age in that field. Raising the limits lets every app already
-- installed deliver what it still holds, without an update and without losing a word.
--
-- No new column and nothing new about a person: the same four fields, longer.
-- The apps cut the words to the old limits when a row is refused
-- (SightingSync.fitted, Collector.fit), so they work with and without this.
--
-- Paste into Supabase, SQL editor, Run. Safe to run twice.

alter table public.sightings
  drop constraint if exists sightings_name_check,
  drop constraint if exists sightings_species_check,
  drop constraint if exists sightings_age_check,
  drop constraint if exists sightings_note_check,
  add constraint sightings_name_check check (char_length(name) <= 300),
  add constraint sightings_species_check check (char_length(species) <= 300),
  add constraint sightings_age_check check (char_length(age) <= 2000),
  add constraint sightings_note_check check (char_length(note) <= 5000);
