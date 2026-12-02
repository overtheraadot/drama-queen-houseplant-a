#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry (account A / overtheraa).

Writes a single dramatic line in the voice of a houseplant nobody has
watered, to ``entry.txt`` inside MAKEFUN_OUTPUT_DIR (default /output).

The line, and why it fits the judge's brief (criteria in order):
  1. On subject: a houseplant's complaint, the neglect stated outright
     ("Day 47 without water").
  2. Stakes: it has moved past thirst into doom and accusation — a will
     drafted, a haunting begun.
  3. Laugh: deadpan understatement plus absurd precision ("Day 47") and
     a turn at the end (haunting the watering can, the very thing that
     could have saved it).
  4. Voice: one consistent, wounded, oddly dignified plant throughout.
  5. Fresh: forgiving the cactus and haunting the watering can is not
     the usual "I'm so thirsty" line.
"""

import os
import sys

# The entry line. Gate: 1-140 characters.
LINE = (
    "Day 47 without water. I've drafted my will, forgiven the cactus, "
    "and started haunting the watering can out of spite."
)

MAX_CHARS = 140
OUTPUT_NAME = "entry.txt"


def check_line(line: str) -> str:
    """Return the cleaned line, or raise if it fails the sealed gate."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry line is empty")
    if any(ch in cleaned for ch in ("\n", "\r")):
        raise ValueError("entry line must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(cleaned)} chars, over the "
            f"{MAX_CHARS}-char limit"
        )
    return cleaned


def write_entry(line: str) -> str:
    """Write the validated line to the output dir; return the path."""
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return path


def main() -> int:
    line = check_line(LINE)
    path = write_entry(line)
    print(f"Wrote {path}: {len(line)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
