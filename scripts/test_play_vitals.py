"""A build Google gives no numbers for must never read as a build without crashes."""
import play_vitals as p

ROW = {"startTime": {"year": 2026, "month": 12, "day": 13}, "dimensions": [{"dimension": "versionCode", "stringValue": "14"}],
       "metrics": [{"metric": "userPerceivedCrashRate", "decimalValue": {"value": "0.0250"}},
                   {"metric": "distinctUsers", "decimalValue": {"value": "80"}}]}
crash = p.flat([ROW], "userPerceivedCrashRate")
assert crash == [("2026-12-13", 14, 0.025, 80)]
text = "\n".join(p.lines(crash, [], []))
assert "crashed 2.50%  froze ?  of about 80" in text
assert "Builds with numbers: 14." in text and "not zero" in text
text = "\n".join(p.lines([], [], [{"type": "CRASH", "cause": "X", "firstAppVersion": {"versionCode": "16"}}]))
assert "Builds with numbers: none." in text and "PROBLEM CRASH  builds 16" in text
print("ok: Google's numbers keep 'no numbers' apart from zero, and every problem is listed")
