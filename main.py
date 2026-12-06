#!/usr/bin/env python3
"""Machine-written warning label entry for make.fun.

Writes one brutally funny warning label, in the voice of an AI alarm
clock that has been watching its human, to /output/entry.txt.
"""

import os

ENTRY = "WARNING: This human snoozes me 6 times, then blames traffic. I rang. Traffic did not oversleep."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
