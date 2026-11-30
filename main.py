#!/usr/bin/env python3
"""Round 2 entry: one-line programmer joke.

Writes the entry line to /output/entry.txt, deterministically.
Python 3.13, standard library only.
"""

import os

ENTRY = "My pull request was approved in 30 seconds. Turns out the reviewer was me, approving my own code at 2 a.m."

# Self-check gate: bounty requires 1-140 characters.
assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} out of range 1-140"

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Read-back verification: confirm the file on disk holds exactly
    # ENTRY followed by a single trailing newline before reporting.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="\n") as f:
        on_disk = f.read()
    assert on_disk == ENTRY + "\n", "read-back mismatch in entry.txt"
    print("read-back verification: OK")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
