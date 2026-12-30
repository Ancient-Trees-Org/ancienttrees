"""Google Play's pre-launch robots stay out of the app numbers and the Plus answers
(Hidde, 2026-12-07: "Yes, filter them", after 4 of Android build 11's 5 phones and all
9 of its shares turned out to be Play's test phones).

python3 scripts/test_play_robots.py
"""
import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import daily_digest as dd  # noqa: E402
import plus_answers as pa  # noqa: E402


def main():
    bad = []
    os.environ.pop("POSTHOG_READ_KEY", None)
    sql, cfg = dd._ph_ours()
    if cfg and dd.PLAY_ROBOTS not in sql:
        bad.append("_ph_ours() does not cut Play's robots")
    for part in ("37.751", "-97.822", "Android 11"):
        if part not in dd.PLAY_ROBOT_WHERE:
            bad.append(f"the robot rule lost {part}")
    rows = [
        {"created_at": "2026-12-08T09:30:26.037557+00:00", "surface": "app", "choices": ["offline"]},  # robot, 3 s after
        {"created_at": "2026-12-08T09:30:26.5+00:00", "surface": "web", "choices": ["walks"]},        # web, never a robot
        {"created_at": "2026-12-08T09:31:10.1+00:00", "surface": "app", "choices": ["season"]},       # a person, 47 s later
        {"created_at": "2026-12-08T09:30:20.1+00:00", "surface": "app", "choices": ["log"]},          # before the robot's tap
    ]
    kept = pa.counted_answers(rows, robot_times=["2026-12-08T09:30:23"])
    got = [r["choices"][0] for r in kept]
    if "offline" in got:
        bad.append("a robot's Plus answer was counted")
    if got != ["walks", "season", "log"]:
        bad.append(f"people's answers were dropped: kept {got}")
    import ours
    robot = ours.REVIEW_ADDRESS
    if not ours.is_robot_words(robot, "") or ours.is_robot_words("", None) or ours.is_robot_words(robot, "More oaks"):
        bad.append("is_robot_words() does not tell the robot's words from a person's")
    typed = [{"created_at": "2026-12-29T21:53:01+00:00", "surface": "app", "choices": ["walks"], "idea": robot},
             {"created_at": "2026-12-29T22:00:00+00:00", "surface": "app", "choices": ["log"], "idea": "More oaks"}]
    if [r["choices"][0] for r in pa.counted_answers(typed, robot_times=[])] != ["log"]:
        bad.append("a Plus answer holding only the store reviewer's address was counted")
    nc = pa.not_counted()
    if len(nc.get("robots") or []) < 9:
        bad.append("the nine robot rows of 2026-11-18 to 12-07 left data/plus-answers-not-counted.json")
    if bad:
        sys.exit("FAIL: " + "; ".join(bad))
    print("ok: Play's robots are cut from the app numbers and their Plus answers are not counted")


if __name__ == "__main__":
    main()
