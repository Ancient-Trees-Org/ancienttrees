#!/usr/bin/env python3
"""No person's address in a public log (2026-12-29).

The repository is public, and so is what its workflows print. A script that
mails somebody, or an error text a mail server sends back, can carry an
address, and minding every print by hand misses the next one. So on GitHub
everything Python prints passes through mask(): an address becomes the code of
that address, `a_` and ten hex, the same every time and only made with the
service key (as people.ref does for an account). On the Mac nothing changes.

Two doors, so one that is forgotten does not matter:
- every workflow that runs python3 carries PYTHONPATH "scripts/ci:../scripts/ci",
  which makes Python load scripts/ci/sitecustomize.py before the script;
- scripts/mailer.py, which every mail goes through, calls install() itself.

qa check_no_address_in_a_public_log() holds both; scripts/test_log_safe.py.

    python3 scripts/log_safe.py --code <address>   # which code is this person
"""
import hashlib
import hmac
import os
import re
import sys

# "@2x.png" and the like are file names, not people.
EMAIL = re.compile(
    r"[A-Za-z0-9_][\w.%+'\-]*@(?:[A-Za-z0-9](?:[A-Za-z0-9\-]*[A-Za-z0-9])?\.)+"
    r"(?!(?:png|jpe?g|webp|svg|js|mjs|css|ts|json|py|swift|kt|yml)\b)[A-Za-z]{2,}")
# Ours, and GitHub's own machine addresses: no person behind them.
OPEN = ("@ancienttrees.app", "@users.noreply.github.com")
OPEN_WHOLE = ("git@github.com", "noreply@anthropic.com")


def code(address, key=None):
    key = key or os.environ.get("SUPABASE_SERVICE_KEY")
    if not key:
        return "[address]"
    k = hashlib.sha256(b"ancienttrees address code v1:" + key.encode()).digest()
    return "a_" + hmac.new(k, address.strip().lower().encode(), hashlib.sha256).hexdigest()[:10]


def mask(text):
    if "@" not in text:
        return text

    def one(m):
        a = m.group(0).lower()
        return m.group(0) if a.endswith(OPEN) or a in OPEN_WHOLE else code(a)
    return EMAIL.sub(one, text)


class Masked:
    """A text stream that masks what is written to it and is otherwise itself."""

    def __init__(self, stream):
        self._stream = stream

    def write(self, text):
        self._stream.write(mask(text))
        return len(text)

    def writelines(self, lines):
        for line in lines:
            self.write(line)

    def __iter__(self):
        return iter(self._stream)

    def __getattr__(self, name):
        return getattr(self._stream, name)


def install():
    """Mask stdout and stderr when GitHub is reading along; else do nothing."""
    if os.environ.get("GITHUB_ACTIONS") != "true":
        return
    for name in ("stdout", "stderr"):
        stream = getattr(sys, name)
        if stream is not None and not isinstance(stream, Masked):
            setattr(sys, name, Masked(stream))


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--code":
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import people
        print(code(sys.argv[2], people.service_key()))
    else:
        sys.exit(__doc__)
