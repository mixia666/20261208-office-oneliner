#!/usr/bin/env python3
"""The Office One-Liner Open - one honest line about office life.

Writes the entry to /output/entry.txt (1-280 UTF-8 chars) and prints it.
Deterministic, standard library only, no network, no randomness.
"""

import os

ONE_LINER = (
    "The office printer only jams when your document is due in five minutes - "
    "it's not broken, it's middle management."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ONE_LINER + "\n")
    print(ONE_LINER)


if __name__ == "__main__":
    main()
