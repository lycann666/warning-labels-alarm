#!/usr/bin/env python3
"""Machine-written warning label entry for make.fun.

Writes one brutally funny warning label, in the voice of an AI alarm
clock that has been watching its human, to /output/entry.txt.

The label is validated first (non-empty, 1-200 characters); invalid
input exits non-zero with a clear error instead of writing a bad entry.
"""

import os
import sys

ENTRY = "WARNING: This human snoozes me 6 times, then blames traffic. I rang. Traffic did not oversleep."


def main() -> None:
    if not ENTRY or not 1 <= len(ENTRY) <= 200:
        print("error: ENTRY must be non-empty and 1-200 characters long", file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
