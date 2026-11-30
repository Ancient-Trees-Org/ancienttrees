"""Every read of a Supabase table, all of it, a page at a time.

Why (2026-11-30, Hidde: "ik wil geen alarm ik wil dat dit niet meer gebeurd"):
PostgREST hands out at most 1,000 rows per request (Supabase's max-rows) and
says nothing when it stops. On 2026-11-29 the shared sightings passed 1,000;
the reader judge read them oldest first, every new share fell off the end and
sixteen readers' trees waited a night and a morning while every check stayed
green, because the checks read through the same cut. submissions was at 929,
events and waitlist past it already.

So no script reads a table with one bare request. Every helper that GETs from
/rest/v1/ starts with:

    if supa_page.wants_paging(path, method):
        return supa_page.read_all(lambda p: <the same helper>(p, ...), path)

The page it asks for carries limit= and offset=, so the inner call is a single
request again. qa.py's check_every_supabase_read_pages() refuses a helper that
reads /rest/v1/ without going through here (tests: scripts/test_read_all.py).

A query with no order= is ordered by its first column the server knows to be
unique only if we add one, which we cannot know here; Postgres returns a plain
select in a steady order between quick requests, and a short read beats a
silent cut by far. Queries that page large tables carry their own order=.
"""
import re

PAGE = 1000


def wants_paging(path, method="GET"):
    """True for a GET of a table (not an rpc, not one already limited)."""
    if (method or "GET").upper() != "GET":
        return False
    path = str(path)
    if "/rest/v1/" not in path and not re.match(r"^[a-z_]+\?", path):
        return False
    if "/rpc/" in path:
        return False
    return not re.search(r"[?&](limit|offset)=", path)


def read_all(fetch, path, page=PAGE):
    """Call fetch(path_with_limit_and_offset) until a page comes back short."""
    out, offset = [], 0
    sep = "&" if "?" in str(path) else "?"
    while True:
        chunk = fetch("%s%slimit=%d&offset=%d" % (path, sep, page, offset))
        if not isinstance(chunk, list):
            return chunk if offset == 0 else out
        out.extend(chunk)
        if len(chunk) < page:
            return out
        offset += page
