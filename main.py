#!/usr/bin/env python3
"""Write the App Store description entry for Punctualish.

The description opens with the core benefit, shows concrete sample
output in two tones, and names specific features (situation picker,
tone picker, ETA matching, one-tap copy, 90-day no-repeat history,
pre-meeting nudge) before closing with a download invitation.
"""

import os
from pathlib import Path

ENTRY = (
    "Punctualish turns running late into one polished excuse you can send "
    "before your boss notices. Pick what happened \u2014 traffic, dead alarm, "
    "cancelled train \u2014 choose Believable, Funny, or Formal, and get a "
    "line matched to your ETA, from \u201cSignal failure, in by 9:20\u201d to "
    "\u201cMy alarm negotiated a later start.\u201d One tap copies it to "
    "Messages, Slack, or email. It remembers excuses for 90 days so stories "
    "never repeat, and nudges you before the meeting starts. Download "
    "Punctualish today."
)


def main() -> None:
    # Competition gate: UTF-8 text, 1-500 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 500, len(ENTRY)
    assert ENTRY.strip() == ENTRY, "no leading or trailing whitespace"
    ENTRY.encode("utf-8")  # must be encodable as UTF-8
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
