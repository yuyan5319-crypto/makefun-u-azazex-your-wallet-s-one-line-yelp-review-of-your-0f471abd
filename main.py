#!/usr/bin/env python3
"""A worn-out wallet's one-line Yelp review of its owner.

Writes the single line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, defaulting to /output).
"""

import os
import re
import sys

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 Would not be emptied again: I funded his "
    "2:13am glow-in-the-dark toilet seat, a meditation app unopened since "
    "March, and round-ups he calls savings; I now hold receipts and lint."
)


def check(text: str) -> None:
    """Fail loudly if the review would break the contest gate."""
    if not text.strip():
        raise ValueError("review is empty")
    if not 1 <= len(text) <= 199:
        raise ValueError(f"review is {len(text)} characters, gate is 1-199")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    # Count sentence terminators only when followed by whitespace or
    # end of text, so times and abbreviations never inflate the count.
    sentences = len(re.findall(r"[.!?](?:\s|$)", text))
    if sentences != 1:
        raise ValueError(f"review has {sentences} sentences, want exactly 1")


def main() -> int:
    check(REVIEW)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")
    # Read back and re-check exactly what landed on disk.
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read().rstrip("\n")
    check(written)
    if written != REVIEW:
        raise ValueError("written text does not match the review")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
