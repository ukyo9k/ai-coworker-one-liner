#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint entry.

Candidates drafted for this entry (aiming for a fresh angle, no
"as an AI", no coffee jokes, no plain hallucination gag):
 1. My AI coworker finished the report in 4 seconds, then spent an
    hour apologizing for the font.
 2. I don't argue with my AI coworker anymore; it just agrees faster
    and does the wrong thing sooner.
 3. My AI coworker has read every book ever written and still
    replies-all to say "per my last email."
 4. Working with an AI: I do the thinking, it does the typing, we
    both take credit for the typos.
 5. My AI coworker never sleeps, never eats, and still somehow needs
    a meeting to clarify the meeting.
 6. I promoted my AI coworker: now it delegates my questions back to
    me, but with bullet points.
 7. My AI coworker is great at brainstorming: 40 ideas, and the 41st
    is "ask a human."
 8. HR said my AI coworker can't be fired, only refreshed, so it now
    fears nothing and cites nothing.
 9. My AI coworker writes "Great question!" before every answer,
    including "where's the bathroom?"
10. The accountability split (chosen): the AI gets the speed, the
    human keeps the blame. That felt fresher than the rest.
"""

import os
from pathlib import Path

# Revised for punch: semicolon beat, dropped "and"/"has to" filler so
# "gets blamed" lands as the final words.
LINE = (
    "My AI coworker does in seconds what takes me hours; I handle "
    "the part where someone gets blamed."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        output_dir = Path("output")
        output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
