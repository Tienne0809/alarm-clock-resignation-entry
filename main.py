#!/usr/bin/env python3
"""Alarm clock's resignation letter, in one line.

Writes the entry to /output/entry.txt. Python 3 standard library only,
deterministic, no network, no input files: the text is a constant.
"""

from pathlib import Path

OPENING = "I hereby resign, effective 06:00 today."
RECORD = "Nine years, 1,847 snoozes, never once on time."
HANDOFF = "My duties pass to the sun: it rises punctually and will not wait nine minutes."
SIGNOFF = "\u2014 Your Alarm Clock"


def build_entry() -> str:
    """Assemble the resignation letter from its named parts."""
    return " ".join([OPENING, RECORD, HANDOFF, SIGNOFF])


ENTRY = build_entry()


def main() -> None:
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError(f"entry must be 1-199 chars, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
