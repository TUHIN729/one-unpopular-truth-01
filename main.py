#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes a single brutally honest sentence to /output/entry.txt.
"""

import os

SENTENCE = "We blame our phones for stealing our attention because admitting we hand it over willingly would mean sitting alone with our thoughts."


def main():
    # The gate allows 1-200 characters; refuse to write a bad entry.
    text = SENTENCE + "\n"
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} characters, must be 1-200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
