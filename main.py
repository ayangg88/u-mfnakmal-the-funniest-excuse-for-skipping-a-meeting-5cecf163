#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Writes one razor-sharp line, at most 200 characters, to /output/entry.txt:
an excuse for skipping a pointless work meeting or Zoom call. The joke
turns the calendar itself into the authority: it reminded me the meeting
could have been an email, so staying away is an act of respect.
"""

import os

EXCUSE = (
    "My calendar just reminded me this meeting could have been an email, "
    "so I'm honouring its wishes and not attending out of respect for "
    "the calendar."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200, f"excuse is {len(EXCUSE)} chars"
    assert EXCUSE.strip(), "excuse must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read().strip() == EXCUSE, "written entry differs"


if __name__ == "__main__":
    main()
