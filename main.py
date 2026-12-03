#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — Make.fun entry.

Writes one line to /output/entry.txt.
Gate: 1-250 UTF-8 characters, at most 2 sentences, no trailing newline.
"""

import os
import re

LINE = 'The so-called scenic planet charges extra for breathable air, and the locals queue for hours just to stare at glowing rectangles. One star — would not abduct again.'

# Competition gates: 1-250 UTF-8 characters, at most 2 sentences.
MAX_CHARS = 250
MAX_SENTENCES = 2


def validate(text):
    """Check the entry against the competition gates."""
    size = len(text.encode("utf-8"))
    if not 1 <= size <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} UTF-8 chars, got {size}"
        )
    sentences = [s for s in re.split(r'[.!?]+', text) if s.strip()]
    if len(sentences) > MAX_SENTENCES:
        raise ValueError(
            f"entry must be at most {MAX_SENTENCES} sentences, got {len(sentences)}"
        )


def main():
    text = LINE
    validate(text)
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file must hold exactly the line, nothing more.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


# Entry for the make.fun bounty — one line, 250 chars and 2 sentences max.
if __name__ == "__main__":
    main()
