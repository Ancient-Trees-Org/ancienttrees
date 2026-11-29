#!/usr/bin/env python3
"""A 'near <place>' name is the app's guess, never a doubt on the pin (Hidde, 2026-11-29)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sightings_inbox import app_named  # noqa: E402


def test():
    assert app_named("Black Poplar near Ulverston")
    assert app_named("A tree near Bergamo")
    assert not app_named("The Pine of Ashbridges Bay")
    assert not app_named("Nearby oak")
    assert not app_named(None)
    print("test_app_named: 5/5")


if __name__ == "__main__":
    test()
