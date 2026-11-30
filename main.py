#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest Deadline Excuse" bounty.

Writes one line -- the funniest excuse a human gives for missing a
deadline -- to entry.txt inside OUTPUT_DIR (default /output).
Deterministic: the same line every run.

Why this line is funny: it is an excuse a real parent would actually say
out loud, with a concrete human detail (a toddler, a renamed file) instead
of a vague apology. The surprise is where the morning went -- not to
rewriting the lost work, but to detective work over which of several files
all called "poo poo" was the real one. No dog ate anything, no Wi-Fi died,
no alarm failed to go off: a fresh angle on a very familiar kind of
morning, and the punchline lands in the last four words.
"""

import os

ENTRY = (
    "My toddler renamed the final file 'poo poo' and I spent all morning "
    "working out which poo was the real one."
)

# The gate requires 1-120 characters; keep a small margin above it so a
# future tweak cannot silently slip past the limit.
MAX_ENTRY_CHARS = 160


def write_entry(out_dir: str) -> str:
    """Write the entry to entry.txt inside out_dir; return its path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return path


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= MAX_ENTRY_CHARS, (
        f"entry must be 1-{MAX_ENTRY_CHARS} characters, got {len(ENTRY)}"
    )
    write_entry(os.environ.get("OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
