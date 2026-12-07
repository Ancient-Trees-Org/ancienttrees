"""android_requirements.py catches build 10's mistake: the CAMERA permission implied a required
rear camera, and Play dropped 366 device models (2026-12-07). Build 11's own badging passes.

python3 scripts/test_android_requirements.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import android_requirements as ar  # noqa: E402

BUILD_11 = """package: name='app.ancienttrees.map' versionCode='11' versionName='0.1.0'
minSdkVersion:'26'
uses-permission: name='android.permission.CAMERA'
feature-group: label=''
  uses-feature-not-required: name='android.hardware.camera'
  uses-feature-not-required: name='android.hardware.camera.any'
  uses-feature-not-required: name='android.hardware.camera.autofocus'
  uses-feature: name='android.hardware.vulkan.version' version='4194307'
  uses-feature: name='android.hardware.faketouch'
  uses-implied-feature: name='android.hardware.faketouch' reason='default feature for all apps'
  uses-feature: name='android.hardware.location'
  uses-implied-feature: name='android.hardware.location' reason='requested location permissions'
supports-screens: 'small' 'normal' 'large' 'xlarge'
native-code: 'arm64-v8a' 'armeabi-v7a' 'x86' 'x86_64'
"""

# Build 10: camera.any not required, but nothing said so of the camera CAMERA implies.
BUILD_10 = BUILD_11.replace(
    "  uses-feature-not-required: name='android.hardware.camera'\n", "").replace(
    "  uses-feature-not-required: name='android.hardware.camera.autofocus'\n",
    "  uses-feature: name='android.hardware.camera'\n"
    "  uses-implied-feature: name='android.hardware.camera' reason='requested android.permission.CAMERA permission'\n"
    "  uses-feature: name='android.hardware.camera.autofocus'\n"
    "  uses-implied-feature: name='android.hardware.camera.autofocus' reason='requested android.permission.CAMERA permission'\n")


def main():
    base = dict(build=9, **ar.requirements(BUILD_11))
    bad = []
    if ar.compare(ar.requirements(BUILD_11), base):
        bad.append("build 11 should pass against its own requirements")
    got = ar.compare(ar.requirements(BUILD_10), base)
    if not any("android.hardware.camera" in g for g in got):
        bad.append(f"build 10's implied camera was not caught: {got}")
    older = ar.requirements(BUILD_11.replace("minSdkVersion:'26'", "minSdkVersion:'28'"))
    if not any("minSdk" in g for g in ar.compare(older, base)):
        bad.append("a raised minSdk was not caught")
    fewer = ar.requirements(BUILD_11.replace(" 'x86' 'x86_64'", ""))
    if not any("x86" in g for g in ar.compare(fewer, base)):
        bad.append("a dropped processor type was not caught")
    if bad:
        sys.exit("FAIL: " + "; ".join(bad))
    print("ok: build 10's required camera, a raised minSdk and a dropped processor type are caught")


if __name__ == "__main__":
    main()
