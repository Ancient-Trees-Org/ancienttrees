#!/usr/bin/env python3
"""test_emulator_lock.py - the emulator lock never hands a script Hidde's phone.

2026-11-24: with his Samsung on the cable and no emulator running, a ButtonWalk
uninstalled his Play copy of the app. These pin what `adb devices` may yield.

    python3 scripts/test_emulator_lock.py
"""
import os
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import emulator_lock  # noqa: E402

PHONE_ONLY = "List of devices attached\nR5CR61FY7EE            device usb:1048576X product:p3sxeea model:SM_G998B\n\n"
BOTH = ("List of devices attached\nR5CR61FY7EE            device usb:1048576X model:SM_G998B\n"
        "emulator-5554          device product:sdk_gphone64_arm64\n\n")
TWO = ("List of devices attached\nemulator-5554          device product:sdk_gphone64_arm64\n"
       "emulator-5556          device product:sdk_gphone64_arm64\n\n")
OFFLINE = "List of devices attached\nemulator-5554          offline\n\n"


class Listing(unittest.TestCase):
    def test_a_phone_on_the_cable_is_never_an_emulator(self):
        self.assertEqual(emulator_lock.emulators(PHONE_ONLY), [])

    def test_the_emulator_is_found_beside_the_phone(self):
        self.assertEqual(emulator_lock.emulators(BOTH), ["emulator-5554"])

    def test_an_offline_emulator_is_not_used(self):
        self.assertEqual(emulator_lock.emulators(OFFLINE), [])


class Pin(unittest.TestCase):
    def run_with(self, listing, env):
        done = mock.Mock(stdout=listing)
        with mock.patch.object(emulator_lock.subprocess, "run", return_value=done), \
                mock.patch.dict(os.environ, env, clear=True):
            return emulator_lock.pin_to_emulator(), os.environ.get("ANDROID_SERIAL")

    def test_refuses_with_only_the_phone(self):
        with self.assertRaises(SystemExit):
            self.run_with(PHONE_ONLY, {})

    def test_pins_the_emulator_when_both_are_there(self):
        self.assertEqual(self.run_with(BOTH, {}), ("emulator-5554", "emulator-5554"))

    def test_refuses_two_emulators_at_once(self):
        # Two emulators beside a build froze the Mac (2026-11-27).
        with self.assertRaises(SystemExit):
            self.run_with(TWO, {"ANDROID_SERIAL": "emulator-5556"})

    def test_refuses_a_serial_that_names_the_phone(self):
        with self.assertRaises(SystemExit):
            self.run_with(BOTH, {"ANDROID_SERIAL": "R5CR61FY7EE"})


class Network(unittest.TestCase):
    # 2026-12-08: an emulator without network failed the Feed and Discover for the app.
    def test_no_route_is_offline(self):
        self.assertFalse(emulator_lock.has_route("RTNETLINK answers: Network is unreachable\n"))

    def test_a_route_without_names_is_not_online(self):
        assert emulator_lock.finds_names("PING ancienttrees.app (104.21.3.4) 56(84) bytes of data.\n1 packets transmitted, 0 received")
        assert not emulator_lock.finds_names("ping: unknown host ancienttrees.app")
        assert not emulator_lock.finds_names("")

    def test_a_route_out_is_online(self):
        self.assertTrue(emulator_lock.has_route("8.8.8.8 via 10.0.2.2 dev eth0 src 10.0.2.15 uid 2000\n"))

    def test_nothing_said_is_offline(self):
        self.assertFalse(emulator_lock.has_route(""))


class JustStarted(unittest.TestCase):
    def test_a_phone_just_started_gets_time_for_its_network(self):
        answers = [False, False, True]
        assert emulator_lock.comes_online("emulator-5554", 60, lambda _: answers.pop(0), lambda _: None)
        assert not emulator_lock.comes_online("emulator-5554", 0, lambda _: False, lambda _: None)

    def walk(self, answers, restart):
        """emulator() on a phone whose network answers [answers] in turn; True when the walk ran."""
        with tempfile.TemporaryDirectory() as d, \
                mock.patch.object(emulator_lock, "LOCK", pathlib.Path(d) / "lock"), \
                mock.patch.object(emulator_lock, "pin_to_emulator", return_value="emulator-5554"), \
                mock.patch.object(emulator_lock, "comes_online", side_effect=answers):
            with emulator_lock.emulator("test", restart=restart):
                return True

    def test_a_phone_that_booted_without_network_is_started_once_more(self):
        # CI, 2026-12-28 (run 52263144678): no route out after a minute, no walk was run.
        restart = mock.Mock(return_value=True)
        self.assertTrue(self.walk([False, True], restart))
        restart.assert_called_once()

    def test_no_network_after_the_restart_still_ends_the_walk(self):
        restart = mock.Mock(return_value=True)
        with self.assertRaises(SystemExit):
            self.walk([False, False], restart)
        restart.assert_called_once()

    def test_a_phone_with_network_is_never_restarted(self):
        restart = mock.Mock()
        self.assertTrue(self.walk([True], restart))
        restart.assert_not_called()


if __name__ == "__main__":
    unittest.main()
