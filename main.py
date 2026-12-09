#!/usr/bin/env python3
"""Write one funny excuse for arriving late to /output/entry.txt."""

import os

EXCUSE = "I got stuck in an elevator with a man rehearsing his wedding vows, and now I'm emotionally invested."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
