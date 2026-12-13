#!/usr/bin/env python3
"""Write one bathroom-mirror note to /output/entry.txt (stdlib only)."""
import os

NOTE = (
    "Squinting at this, love? Your glasses are on your head "
    "\u2014 again. Coffee's downstairs, and so am I. Come find us both."
)


def main() -> None:
    # Gate: UTF-8 text of 1-140 characters, not only white space.
    # The output directory itself is never removed; only entry.txt is written.
    if not (1 <= len(NOTE) <= 140) or not NOTE.strip():
        raise SystemExit("note fails the 1-140 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(NOTE)


if __name__ == "__main__":
    main()
