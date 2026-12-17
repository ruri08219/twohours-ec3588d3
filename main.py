#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse — make.fun entry.

Shipped line (candidate B, chosen over a ceiling-leak draft that
stacked two disasters and read constructed): a toddler feeding
car keys to a goldfish, one by one. The text reads as a panicked
message fired off to the boss after waking up two hours late:
a timestamp, a specific domestic scene, a ridiculous detail,
the rescue reported in three words, and the apology last.

Writes the line to /output/entry.txt (UTF-8, 1-180 characters,
under 25 words) and echoes it to stdout.
"""

import os
import sys

ENTRY = (
    "Boss, woke 9:12 — my toddler was feeding my car keys to the goldfish, "
    "one by one. Retrieved them, fish fine, leaving now. Sorry."
)


def check_gate(text):
    """Kit gate: 1-180 UTF-8 characters, not only whitespace, under 25 words."""
    if not 1 <= len(text) <= 180:
        raise ValueError("entry length out of gate")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    words = [w for w in text.replace("—", " ").split() if any(c.isalnum() for c in w)]
    if len(words) >= 25:
        raise ValueError("entry must stay under 25 words")


def output_path():
    directory = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def main():
    check_gate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    sys.stdout.write(ENTRY + "\n")
    return path


if __name__ == "__main__":
    main()
