#!/usr/bin/env python3
"""Write one funny excuse for arriving late to /output/entry.txt."""

import os

EXCUSE = "I got stuck in an elevator with a man rehearsing his wedding vows, and now I'm emotionally invested."

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 140


def get_excuse():
    """Return the one-line excuse text."""
    return EXCUSE


def validate(text):
    """Check the entry is one line, one sentence, 1-140 chars."""
    if not isinstance(text, str) or not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError("entry must be 1-%d characters" % MAX_LENGTH)
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main():
    entry = validate(get_excuse())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
