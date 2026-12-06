#!/usr/bin/env python3
"""Android: LocationListener is never a SAM lambda.

Below Android 11 onProviderDisabled, onProviderEnabled and onStatusChanged are
abstract, so `LocationListener { ... }` crashes with AbstractMethodError when
the system calls one (Android 9, build 5, 2026-12-05 and 12-06). The listener
must be an `object : LocationListener` that implements all four callbacks.
Fails on the lambda form, passes on the object form.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "android"
LAMBDA = re.compile(r"(?<![:\w]\s)(?<!:)\bLocationListener\s*\{")
OBJECT = re.compile(r"object\s*:\s*LocationListener")
NEEDED = ("onLocationChanged", "onProviderDisabled", "onProviderEnabled", "onStatusChanged")


def problems(files):
    out = []
    for f in files:
        text = f.read_text(errors="ignore")
        if LAMBDA.search(text):
            out.append(f"{f}: LocationListener as a lambda")
        if OBJECT.search(text):
            for name in NEEDED:
                if f"fun {name}" not in text:
                    out.append(f"{f}: LocationListener object lacks {name}")
    return out


def main():
    files = list(ROOT.rglob("*.kt"))
    bad = problems(files)
    for b in bad:
        print(b)
    if bad:
        sys.exit(1)
    print("android location listeners: ok")


if __name__ == "__main__":
    main()
