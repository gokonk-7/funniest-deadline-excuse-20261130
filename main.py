#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest Deadline Excuse" bounty.

Writes one line -- the funniest excuse a human gives for missing a
deadline -- to /output/entry.txt. Deterministic: the same line every run.
"""

import os

ENTRY = (
    "My toddler renamed the final file 'poo poo' and I spent all morning "
    "working out which poo was the real one."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
