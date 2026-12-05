#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one line - the pettiest thing a piece of software has ever done to
a person, told as a first-person machine confession - to /output/entry.txt.

Stdlib only, no network, deterministic: the same bytes on every run.
"""

import os

LINE = "I made you click all 9 traffic lights to prove you're human, then expired you in 30 seconds \u2014 the bot passed in 4."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
