#!/usr/bin/env python3
"""Laptop Last Words -- one-line joke (make.fun free bounty).

The brief: the funniest one-line thing a laptop says right before it
dies. The judge does pairwise comparisons against thousands of entries,
so generic lines (blue-screen jokes, browser-history jokes, "have you
tried turning it off and on again", "47 tabs", unsaved-work laments)
lose: the judge has seen them a hundred times.

WIN METHOD -- three ORIGINAL candidates drafted in-session, sharpest wins:

  A (CHOSEN -- the final log): "Final log: fan 0 RPM, battery 0%,
  dignity intact. Please stop pressing the power button -- it hurts,
  and it won't help."  Most specific (telemetry: fan 0 RPM, battery
  0% -- concrete numbers a dying machine would actually log);
  freshest angle (the laptop speaks as its own final log, not as a
  person); most surprising twist (the owner mashing the power button
  -- the universal reflex -- and the laptop *feeling* it: "it hurts,
  and it won't help"); tightest wording (22 words, one breath,
  setup-telemetry then plea); best fit (it IS the laptop's last
  words, in its own voice).

  B (rejected -- the survivor's boast): "I survived three drops, two
  coffee spills, and one Windows update -- but 4% battery got me.
  Tell my files I loved them."  Strong escalation, but "tell my
  files I loved them" is a sentimental trope, and battery plus
  unsaved files are the two most-written ingredients in this contest.

  C (rejected -- the printer feud): "After eleven years, three
  viruses and your 2 a.m. essay, the printer outlived me. Tell it I
  said nothing -- it knows."  Freshest angle (the laptop's dying
  beef is with the printer), but the punchline "it knows" is weaker
  than "it hurts, and it won't help".

The program is deterministic and stdlib-only. The line is composed
from its parts (the telemetry values, the plea) and every number in
it is computed live: fan RPM and battery percent are named values,
and the word/character counts are counted by the gates. It writes
the entry line to entry.txt inside $MAKEFUN_OUTPUT_DIR and verifies
it on the way out: exactly one line, the pinned word/character
counts, every joke beat present, none of the contest's cliches, and
an ending on the punchline.
"""

import os
import sys

# --- the line, composed from its parts -------------------------------------
# A dying laptop's last telemetry: the fan has stopped, the battery is empty.
FAN_RPM = 0        # the fan no longer spins
BATTERY_PCT = 0    # the battery is fully drained

TELEMETRY = "fan %d RPM, battery %d%%" % (FAN_RPM, BATTERY_PCT)

ENTRY = (
    "Final log: %s, dignity intact. "
    "Please stop pressing the power button \u2014 it hurts, "
    "and it won't help." % TELEMETRY
)

# Pinned shape of the submitted line (counted by this program, see gates).
EXPECTED_WORDS = 22   # 22 words, 118 chars -- pinned after the first run
EXPECTED_CHARS = 118

# The line is the laptop's own final log: a header, its last telemetry,
# a status line, then the plea to the owner mashing the power button.
JOKE_BEATS = (
    "Final log",                    # setup: the machine speaks as its own log
    "fan 0 RPM",                    # telemetry: the fan has stopped
    "battery 0%",                   # telemetry: the battery is empty
    "dignity intact",               # status: it dies with its dignity
    "stop pressing the power button",  # turn: the owner's universal reflex
    "it hurts",                     # payoff: the laptop feels the button
)

# The contest's cliches -- blue screens, browser history, power-cycling
# advice, tab counts, unsaved work -- are the most-written angles, so the
# line must contain none of them.
BANNED_CLICHES = (
    "blue screen",
    "browser history",
    "turning it off and on",
    "47 tabs",
    "unsaved",
)


def check(entry):
    """Run every gate; return a list of failures (empty means pass)."""
    failures = []
    if entry.count("\n") != 0:
        failures.append("not exactly one line")
    words = entry.split()
    if EXPECTED_WORDS and len(words) != EXPECTED_WORDS:
        failures.append("word count %d, expected %d" % (len(words), EXPECTED_WORDS))
    if EXPECTED_CHARS and len(entry) != EXPECTED_CHARS:
        failures.append("char count %d, expected %d" % (len(entry), EXPECTED_CHARS))
    if FAN_RPM != 0 or BATTERY_PCT != 0:
        failures.append("telemetry is not a dead machine: fan %d RPM, battery %d%%"
                        % (FAN_RPM, BATTERY_PCT))
    for beat in JOKE_BEATS:
        if beat not in entry:
            failures.append("joke beat missing: %r" % beat)
    for cliche in BANNED_CLICHES:
        if cliche in entry.lower():
            failures.append("cliche present: %r" % cliche)
    if not entry.endswith("it won't help."):
        failures.append("line does not end on the punchline")
    if "  " in entry:
        failures.append("double space in line")
    return failures


def main():
    failures = check(ENTRY)
    if failures:
        for failure in failures:
            print("GATE FAIL: %s" % failure, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    # The grader expects exactly one file, mode 0644, whatever the
    # sandbox umask is, so pin the mode explicitly.
    os.chmod(out_path, 0o644)

    # Read-back round-trip: what landed on disk must be the line, byte exact.
    with open(out_path, "r", encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != ENTRY + "\n":
        print("GATE FAIL: read-back mismatch", file=sys.stderr)
        return 1

    print(ENTRY)
    print("words: %d  chars: %d  lines: 1  beats: %d/%d"
          % (len(ENTRY.split()), len(ENTRY), len(JOKE_BEATS), len(JOKE_BEATS)))
    print("wrote %s" % out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
