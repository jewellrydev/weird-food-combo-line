#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes the one-line defense to /output/entry.txt (the gate requires
1-199 UTF-8 characters) and prints it to stdout.
"""

import os

ENTRY = (
    "Putting a pickle on my peanut butter sandwich is not a cry for help, "
    "it is a peace treaty: creamy, crunchy, salty, sour — every bite "
    "negotiates and everybody wins."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
