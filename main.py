#!/usr/bin/env python3
"""One-line programmer joke entry for the make.fun $2 bounty.

Writes the joke to /output/entry.txt, deterministically.
Python 3.13, standard library only.
"""

import os

JOKE = "I fixed the bug by deleting the feature, and the tests have never been greener."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
