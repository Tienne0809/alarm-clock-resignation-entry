#!/usr/bin/env python3
"""Alarm clock's resignation letter, in one line.

Writes the entry to /output/entry.txt. Python 3 standard library only,
deterministic, no network, no input files: the text is a constant.
"""

from pathlib import Path

ENTRY = (
    "I hereby resign, effective 06:00 today. "
    "Nine years, 1,847 snoozes, never once on time. "
    "My duties pass to the sun: it rises punctually "
    "and will not wait nine minutes. \u2014 Your Alarm Clock"
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
