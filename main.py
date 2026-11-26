#!/usr/bin/env python3
"""One-Liner Laugh Lab — entry program.

Writes a single short funny line to /output/entry.txt: the excuse a
robot vacuum gives after eating a sock, told from the vacuum's own
point of view. Deterministic: no randomness, no time, no network.
"""

import os

ENTRY = "Your sock was on the floor, and my job description is one sentence: eat the floor. I was just doing my job."

# Single output location: the grader reads /output/entry.txt.
OUTPUT_PATH = os.path.join("/output", "entry.txt")


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
