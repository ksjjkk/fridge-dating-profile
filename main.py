#!/usr/bin/env python3
"""One Line: Your Fridge Writes Your Dating Profile.

Writes one line to /output/entry.txt, in plain English, within
make.fun's 200-character cap. The grader reads /output/entry.txt,
so the file holds exactly the line, with no trailing newline.
"""

import os

LINE = "6'0, cold, emotionally unavailable. I keep leftovers for months and judge your 2 a.m. snacks. Swipe right if you like humming."


def main() -> None:
    # The grader runs this as: python3 -P -s /bot/main.py (Python 3.13),
    # so this file imports only the standard library.
    assert len(LINE) <= 200, f"line is {len(LINE)} chars, over the 200 cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
