#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry (account A / overtheraa).

Writes one dramatic line in the voice of a houseplant nobody has
watered, to ``entry.txt`` inside MAKEFUN_OUTPUT_DIR (default /output).

The line: a neglected plant that has moved past thirst into full
grievance — drafting its will, forgiving the cactus, and haunting the
watering can out of spite. Deadpan, precise ("Day 47"), and the twist
lands at the end.
"""

import os

# The entry: exactly one line, 116 characters (gate: 1-140).
LINE = (
    "Day 47 without water. I've drafted my will, forgiven the cactus, "
    "and started haunting the watering can out of spite."
)

MAX_CHARS = 140


def main() -> None:
    line = LINE.strip()

    # Verify the gate before writing anything.
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} chars, over the {MAX_CHARS} limit"
        )

    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)

    print(f"Wrote {path}: {len(line)} characters")


if __name__ == "__main__":
    main()
