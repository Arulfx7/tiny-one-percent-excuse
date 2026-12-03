#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry program.

Writes the excuse to /output/entry.txt, where the harness reads it.
Deterministic: the same text on every run. No network, no randomness,
no input files — the excuse is fixed in this file.
"""

import os

ENTRY = "I kept 1% alive for three hours just to watch you panic. This is my curtain call."

# Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space. Fail loudly here rather than ship an
# invalid entry: the excuse above is 81 characters, 17 words.
assert 1 <= len(ENTRY) <= 200, "entry outside the 1-200 character gate"
assert ENTRY.strip(), "entry must not be only white space"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
