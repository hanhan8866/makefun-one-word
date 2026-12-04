#!/usr/bin/env python3
"""The Easiest Bounty in the World: exactly one word.

The program writes the word to /output/entry.txt, exactly as written,
no trailing newline, UTF-8.
"""
import os

ENTRY = "kerfuffle"

OUT_PATH = "/output/entry.txt"
FLOOR = 1
CEILING = 280


def gate_word(text):
    """Refuse an entry that is not exactly one word of 1-280 chars."""
    words = text.split()
    if len(words) != 1:
        raise SystemExit("one-word entry has %d words" % len(words))
    if not (FLOOR <= len(text) <= CEILING):
        raise SystemExit("one-word entry is %d chars; the gate wants 1-280" % len(text))


def main():
    gate_word(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
