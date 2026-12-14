"""Does an address have an account? Prints the people code only, never the id."""
import json
import sys
import urllib.request

sys.path.insert(0, "scripts")
import people  # noqa: E402

want = sys.argv[1].lower()
key = people.service_key()
page = 1
while True:
    req = urllib.request.Request(f"{people.BASE}/auth/v1/admin/users?page={page}&per_page=1000",
                                 headers={"apikey": key, "Authorization": f"Bearer {key}"})
    with urllib.request.urlopen(req, timeout=30) as r:
        users = json.load(r).get("users") or []
    for u in users:
        if (u.get("email") or "").lower() == want:
            print("account:", people.ref(u["id"], key))
            sys.exit(0)
    if len(users) < 1000:
        break
    page += 1
print("no account for that address")
