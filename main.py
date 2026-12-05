#!/usr/bin/env python3
"""The excuse you blurt out after wiping production.

Entry: a program that writes one text to /output/entry.txt — a single
line, the excuse a developer blurts out in the first second after
deleting the production database.
"""

import os

EXCUSE = (
    "I swear I ran it on staging \u2014 staging and prod just have "
    "the same password and I picked the wrong tab."
)

def main() -> None:
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
