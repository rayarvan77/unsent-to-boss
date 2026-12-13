#!/usr/bin/env python3
"""The message that stayed in drafts.

Scene: an out-of-office auto-reply, answered anyway. The boss replies
"noted" to a robot, then routes around the holiday through a personal
inbox. One moment, no generic complaint about management.
"""

from pathlib import Path

# The unsent line. Kept as two joined fragments so the 200-character
# gate is easy to audit by eye: setup first, then the personal-Gmail
# escalation that makes the moment impossible to mistake for anyone
# else's Tuesday.
SETUP = "My out-of-office said 'no email access until Monday'; "
PUNCH = "you replied 'noted' to the auto-reply, then CC'd my personal Gmail: 'Q3 deck by morning?'"

LINE = SETUP + PUNCH
LIMIT = 200

# Why this survived the cut over four other drafts (a sick-day deck
# request, a 4:55pm Friday "quick sync", training a replacement who
# was introduced as team lead, and a 1.2% raise sold as exposure):
# replying "noted" to an auto-reply is the tell. It proves the boss
# read the boundary, acknowledged it to a machine, and stepped over
# it anyway — which is exactly the message you type, stare at, delete.


def render() -> str:
    """Return the single line, refusing anything the gate would reject."""
    text = LINE.strip()
    if not text:
        raise ValueError("the draft folder is empty")
    if "\n" in text:
        raise ValueError("one line means one line")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} characters is over the {LIMIT} limit")
    return text


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
