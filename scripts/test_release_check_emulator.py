"""The release check never leaves two emulators of one phone running.

Night of 2026-12-09: a cold boot gave up after eight minutes and left its emulator
running where adb could not see it; the next boot started a second copy of the same
phone, which came up without network. release_check.qemu_pids() now finds every
emulator process of the phone from `ps`, so start_emulator() stops them before a
boot and after one that gives up.

Run: python3 scripts/test_release_check_emulator.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import release_check  # noqa: E402

AVD = "Medium_Phone_API_37.0"
QEMU = ("/Users/x/Library/Android/sdk/emulator/qemu/darwin-aarch64/qemu-system-aarch64-headless "
        f"-avd {AVD} -no-snapshot-save -no-snapshot-load -no-boot-anim -no-window -port 5556")


def test_finds_both_copies_of_the_phone():
    ps = f"  45844 {QEMU}\n  46146 {QEMU}\n"
    assert release_check.qemu_pids(ps, AVD) == [45844, 46146]


def test_leaves_other_processes_and_other_phones_alone():
    ps = "\n".join([
        "    1 /sbin/launchd",
        "  700 /Users/x/Library/Android/sdk/emulator/emulator -avd " + AVD,  # the launcher, not qemu
        "  800 grep qemu-system -avd " + AVD + "x",
        "  900 /x/qemu-system-aarch64-headless -avd Pixel_Small_API_30 -port 5554",
        "  junk line",
        "",
    ])
    assert release_check.qemu_pids(ps, AVD) == []


def test_the_release_checks_phone_is_the_one_looked_for():
    assert release_check.AVD == AVD


if __name__ == "__main__":
    failed = 0
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"ok   {name}")
            except AssertionError as e:
                failed += 1
                print(f"FAIL {name} {e}")
    sys.exit(1 if failed else 0)
