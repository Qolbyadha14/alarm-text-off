#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off.

Writes one alarm-clock text to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, stdlib only:
no network, no random, no clock, no model call.

Built to the published judge criteria, in order:
1. It is plainly a 5 A.M. text from the alarm clock itself,
   timestamped "5:00 a.m." in the opening words.
2. Fresh idea, no snooze-button material: the clock has polled
   the owner's calendar, conscience and fridge, and reports a
   unanimous 3-0 vote against staying horizontal.
3. One short text-message line, ending with a period.
4. Voice: cheerful and faintly smug -- "sunshine" plus a clock
   that has clearly done its homework before waking anyone.
5. Lands on first read; the punch is the final clause, the
   3-0 vote against staying horizontal.
"""

import os
import sys

ENTRY = (
    "5:00 a.m., sunshine: I checked with your calendar, your "
    "conscience, and the fridge, and all three voted 3-0 "
    "against you staying horizontal."
)

MAX_CHARS = 140


def validate(text):
    """Check the gate locally: 1-140 chars, one line, period."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    # Judge criteria 1, 2 and 4: keep the 5 A.M. timestamp, the
    # smug "sunshine", and the calendar/conscience/fridge poll
    # that replaces any familiar snooze-button material.
    for marker in ("5:00 a.m.", "sunshine", "calendar",
                   "conscience", "fridge"):
        if marker not in text:
            raise ValueError(f"entry is missing alarm detail: {marker}")
    # Judge criteria 2 and 5: the final-clause punch is the
    # unanimous vote against staying horizontal.
    if not text.endswith("voted 3-0 against you staying horizontal."):
        raise ValueError("entry must keep its final-clause punch")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
