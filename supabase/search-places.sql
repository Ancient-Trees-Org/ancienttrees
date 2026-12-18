-- ANY PLACE IN THE SEARCH FIELD (Hidde, 2026-12-17: "kunnen we een zoek optie
-- maken dat we gewoon alles zoekbaar maken postcodes en provincies", then "Ja,
-- bouw het", our own list rather than another company's service).
--
-- The website's search knew our own places and the towns above 15,000 people,
-- by the start of their name. "houston texas", "shropshire", "tintagel", a
-- postcode and "amaterdam" all answered "nothing found" (511 searches since
-- August). This holds every place above 500 people, the states, provinces and
-- counties they lie in, the countries, and the postcodes of the countries our
-- visitors come from, and one function that reads what somebody typed.
--
--   search_places(q, n, near)   at most n rows (never more than 8), best
--                               first. `near` is the visitor's country ("US"),
--                               whose places come first where a name or a
--                               postcode is used in several.
--
-- Data: GeoNames (CC BY 4.0, credited on /sources), filled by
-- scripts/places_load.py. Nothing about a person: no account, and what is
-- typed is read and forgotten. Nobody reads the tables but this function.
-- Paste once in the SQL editor, Run. Safe to run twice; it is empty until the
-- script fills it, and an empty table changes nothing on the site.

create extension if not exists pg_trgm with schema extensions;
create extension if not exists fuzzystrmatch with schema extensions;

-- kind: t town, r state or province, c county, k country, n island, park or
-- known region (Skye, Yosemite, the Cotswolds), z postcode.
-- code: where it lies, as GeoNames writes it (GB, GB.ENG, GB.ENG.N5).
create table if not exists public.places (
  id int primary key,
  kind text not null check (kind in ('t', 'r', 'c', 'k', 'n', 'z')),
  name text not null,
  region text not null default '',
  country text not null,
  code text not null,
  lat real not null,
  lng real not null,
  pop int not null default 0,
  zoom smallint not null default 11
);
-- Every way to write it: its name, its names elsewhere, a state's letters.
create table if not exists public.place_keys (
  key text not null,
  place int not null references public.places (id) on delete cascade,
  kind text not null
);
create index if not exists place_keys_start on public.place_keys (key text_pattern_ops);
create index if not exists place_keys_place on public.place_keys (place);
create index if not exists place_keys_close on public.place_keys
  using gin (key extensions.gin_trgm_ops) where kind <> 'z';

alter table public.places enable row level security;
alter table public.place_keys enable row level security;
revoke all on public.places, public.place_keys from anon, authenticated;
grant select, insert, update, delete, truncate on public.places, public.place_keys to service_role;

-- The form both sides are compared in: no capitals, accents or commas, and St
-- is Saint. scripts/places_load.py writes the same (key()), and its --check
-- fails when the two disagree.
create or replace function public.place_key(s text) returns text
language sql immutable parallel safe
set search_path = public, extensions
as $$
  select regexp_replace(regexp_replace(btrim(regexp_replace(
    translate(replace(replace(replace(
      regexp_replace(normalize(lower(coalesce(s, '')), NFKD), '[̀-ͯ]', '', 'g'),
      'ß', 'ss'), 'æ', 'ae'), 'œ', 'oe'), 'łøđðı', 'loddi'),
    '[][\s.,;:!?"''`()/_‘’ʻʼ-]+', ' ', 'g')),
    '^st ', 'saint '), '^ste ', 'sainte ')
$$;

-- The areas a few words name. Whole names first; only without one, a
-- beginning of three letters or more, so an answer stands while somebody is
-- still typing the state. close: also a slip of a letter or two.
create or replace function public.place_areas(k text, close boolean default false) returns text[]
language plpgsql stable
set search_path = public, extensions
as $$
declare r text[];
begin
  select array_agg(distinct p.code) into r from place_keys x join places p on p.id = x.place
    where x.key = k and p.kind in ('k', 'r', 'c');
  if r is null and length(k) >= 3 then
    select array_agg(distinct p.code) into r from place_keys x join places p on p.id = x.place
      where x.key like replace(replace(k, '%', ''), '_', '') || '%' and p.kind in ('k', 'r', 'c');
  end if;
  if r is null and close and length(k) >= 6 then
    select array_agg(distinct p.code) into r from place_keys x join places p on p.id = x.place
      where x.key % k and x.kind <> 'z' and p.kind in ('k', 'r', 'c') and levenshtein(x.key, k) <= 2;
  end if;
  return r;
end $$;

create or replace function public.place_in(code text, areas text[]) returns boolean
language sql immutable parallel safe
as $$ select exists (select 1 from unnest(areas) a where starts_with(code || '.', a || '.')) $$;

drop function if exists public.search_places(text, int, text);
create function public.search_places(q text, n int default 6, near text default null)
returns table (kind text, name text, region text, country text, lat real, lng real, zoom smallint, how text)
language plpgsql stable security definer
set search_path = public, extensions
as $$
declare
  k text := place_key(left(q, 80));
  w text[];
  m int;
  ids int[];
  why text;
  a text[];
  b text[];
  head text;
  tail text;
  z text;
  most int := least(greatest(coalesce(n, 6), 1), 8);
begin
  k := btrim(replace(replace(k, '%', ''), '\', ''));
  if length(k) < 2 then return; end if;
  w := string_to_array(k, ' ');
  m := array_length(w, 1);

  -- A POSTCODE, written with its spaces or without. The last half of a British
  -- or Canadian one, a Dutch one's letters and the tail of a Portuguese or
  -- Japanese one name a street, so the area in front answers.
  z := replace(k, ' ', '');
  if z ~ '\d' and length(z) <= 10 then
    select array_agg(x.place) into ids from place_keys x join places p on p.id = x.place
    where x.kind = 'z' and (
      x.key = z
      or (p.code = 'GB' and x.key = substring(z from '^([a-z]{1,2}\d[a-z\d]?)\d[a-z]{2}$'))
      or (p.code = 'CA' and x.key = substring(z from '^([a-z]\d[a-z])\d[a-z]\d$'))
      or (p.code = 'IE' and x.key = substring(z from '^([a-z]\d[\dw])[a-z\d]{4}$'))
      or (p.code = 'NL' and x.key = substring(z from '^(\d{4})[a-z]{2}$'))
      or (p.code = 'US' and x.key = substring(z from '^(\d{5})\d{4}$'))
      or (p.code = 'PT' and x.key = substring(z from '^(\d{4})\d{3}$'))
      or (p.code = 'JP' and x.key = substring(z from '^(\d{3})\d{4}$')))
      and x.key in (z, substring(z from '^([a-z]{1,2}\d[a-z\d]?)\d[a-z]{2}$'), left(z, 3), left(z, 4), left(z, 5));
    if ids is not null then why := 'code'; end if;
  end if;

  -- THE NAME ITSELF. Three letters are still a beginning: "san" is no town in
  -- Mali yet.
  if ids is null and length(k) > 3 then
    select array_agg(x.place) into ids from place_keys x where x.key = k and x.kind <> 'z';
    if ids is not null then why := 'exact'; end if;
  end if;

  -- A PLACE WITH ITS COUNTRY, STATE OR COUNTY BEHIND IT, or the other way
  -- round ("australia victoria"). Longest name first.
  if ids is null and m between 2 and 8 then
    for i in reverse m - 1 .. 1 loop
      head := array_to_string(w[1:i], ' ');
      tail := array_to_string(w[i + 1:m], ' ');
      a := place_areas(tail);
      b := null;
      -- "springfield illinois usa": two areas, both hold.
      for j in i + 1 .. m - 1 loop
        exit when a is not null;
        a := place_areas(array_to_string(w[i + 1:j], ' '));
        b := place_areas(array_to_string(w[j + 1:m], ' '));
        if b is null then a := null; end if;
      end loop;
      if a is not null then
        select array_agg(p.id) into ids from place_keys x join places p on p.id = x.place
          where x.key = head and x.kind <> 'z' and place_in(p.code, a) and (b is null or place_in(p.code, b));
      end if;
      if ids is null then
        b := place_areas(head);
        if b is not null then
          select array_agg(p.id) into ids from place_keys x join places p on p.id = x.place
            where x.key = tail and x.kind <> 'z' and place_in(p.code, b);
        end if;
      end if;
      -- "houston t": the state has only just begun.
      if ids is null and i = m - 1 and length(tail) < 3 and length(head) > 3 then
        select array_agg(x.place) into ids from place_keys x where x.key = head and x.kind <> 'z';
      end if;
      if ids is not null then why := 'area'; exit; end if;
    end loop;
  end if;

  -- "the blue mountains": the same without its article (The Hague answered above).
  if ids is null and k ~ '^the .{4}' then
    return query select * from search_places(substr(k, 5), n, near);
    return;
  end if;

  if ids is null then
    select array_agg(s.place) into ids from (
      select x.place from place_keys x join places p on p.id = x.place
      where x.key like k || '%' and x.kind <> 'z'
      -- "san" is San Diego before it is a country's name in Vietnamese.
      order by lower(p.name) like k || '%' desc, p.pop desc limit 40) s;
    if ids is not null then why := 'begins'; end if;
  end if;

  -- "tunbridge wells" is Royal Tunbridge Wells.
  if ids is null and length(k) >= 4 then
    select array_agg(x.place) into ids from place_keys x
      where x.key like '% ' || k and x.kind <> 'z';
    if ids is not null then why := 'exact'; end if;
  end if;

  -- A SLIP OF THE FINGER: one letter in a short name, two in a longer one.
  if ids is null and length(k) >= 5 then
    select array_agg(s.place) into ids from (
      select x.place, levenshtein(x.key, k) as d, p.pop from place_keys x join places p on p.id = x.place
      where x.key % k and x.kind in ('t', 'r', 'k', 'n') and abs(length(x.key) - length(k)) <= 2
        and levenshtein(x.key, k) <= case when length(k) < 7 then 1 else 2 end
        and (p.pop >= 5000 or levenshtein(x.key, k) = 1)
      order by d, p.pop desc limit 12) s;
    if ids is not null then why := 'close'; end if;
  end if;
  if ids is null and m between 2 and 8 then
    for i in reverse m - 1 .. 1 loop
      a := place_areas(array_to_string(w[i + 1:m], ' '), true);
      if a is not null then
        head := array_to_string(w[1:i], ' ');
        select array_agg(p.id) into ids from place_keys x join places p on p.id = x.place
          where x.kind <> 'z' and x.key % head and levenshtein(x.key, head) <= case when length(head) < 6 then 1 else 2 end
            and place_in(p.code, a);
      end if;
      if ids is not null then why := 'close'; exit; end if;
    end loop;
  end if;

  -- A postcode somewhere in the words ("berce 72500").
  if ids is null and m >= 2 then
    select array_agg(x.place) into ids from place_keys x where x.kind = 'z' and x.key = any (w) and length(x.key) >= 4;
    if ids is not null then why := 'code'; end if;
  end if;
  -- A city at the end or the start of other words ("ginkgo amsterdam").
  if ids is null and m between 2 and 8 then
    for i in reverse m - 1 .. 1 loop
      select array_agg(p.id) into ids from place_keys x join places p on p.id = x.place
        where x.key in (array_to_string(w[m - i + 1:m], ' '), array_to_string(w[1:i], ' '))
          and length(x.key) > 3 and p.kind = 't' and p.pop >= 100000;
      if ids is not null then why := 'part'; exit; end if;
    end loop;
  end if;

  if ids is null then return; end if;
  return query
  with hit as (
    select distinct on (p.id) p.*, (select min(levenshtein(left(x.key, 200), k)) from place_keys x where x.place = p.id and why = 'close') as d
    from places p where p.id = any (ids)
  ), one as (
    -- Murcia the town stands for Murcia the region it lies in.
    select h.* from hit h where not (h.kind in ('r', 'c') and exists (
      select 1 from hit t where t.kind = 't' and place_in(t.code, array[h.code])
        and place_key(t.name) = place_key(h.name)))
  )
  select o.kind, o.name, o.region, o.country, o.lat, o.lng, o.zoom, why
  from one o
  order by (why = 'code' and o.code = upper(coalesce(near, ''))) desc,
           (why = 'code' and o.code = 'US') desc, o.d nulls last,
           case when why = 'close' then levenshtein(left(place_key(o.name), 200), k) end,
           -- Its own name before one it only also goes by (Huntsville was once
           -- Twickenham).
           (why in ('exact', 'begins') and ' ' || place_key(o.name) like '% ' || k || '%') desc,
           (why = 'exact' and (place_key(o.name) = k or place_key(o.name) like '% ' || k)) desc,
           -- Hackney in London for a British visitor, not the one in Adelaide.
           (why = 'exact' and place_in(o.code, array[upper(coalesce(near, ''))])) desc, o.pop desc, o.id
  limit most;
end $$;

revoke all on function public.search_places(text, int, text) from public;
grant execute on function public.search_places(text, int, text) to anon, authenticated, service_role;
revoke all on function public.place_areas(text, boolean) from public, anon, authenticated;

notify pgrst, 'reload schema';
