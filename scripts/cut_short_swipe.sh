#!/bin/bash
# The swipe iOS cuts short (2026-12-15): runs CutShortSwipeWalk and opens
# Settings while its finger is down, which no test can do from the inside.
#   bash scripts/cut_short_swipe.sh <simulator udid> [derived data folder]
# Exit 0: the card came back and still opens its page.
set -u
UDID=$1; DD=${2:-$(mktemp -d)}; LOG=$(mktemp)
cd "$(dirname "$0")/../ios/AncientTrees" || exit 2
TEST_RUNNER_CUT_SHORT=1 xcodebuild test -scheme AncientTrees \
  -destination "platform=iOS Simulator,id=$UDID" -derivedDataPath "$DD" \
  -parallel-testing-enabled NO -only-testing:AncientTreesUITests/CutShortSwipeWalk > "$LOG" 2>&1 &
RUN=$!
while kill -0 $RUN 2>/dev/null && ! grep -q "CUT-SHORT: finger down" "$LOG"; do sleep 0.5; done
sleep 4
xcrun simctl launch "$UDID" com.apple.Preferences >/dev/null
wait $RUN; CODE=$?
grep -E "error:|Test Case.*(passed|failed)" "$LOG"
exit $CODE
