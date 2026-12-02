#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text message a thirsty houseplant sends its owner
after a week without water, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

Stdlib only. Deterministic: the same line every run.
"""

import os

LINE = "You watered the succulent on Tuesday. The succulent. I've been in this pot since 2019."


def main() -> None:
    # Self-check against the gate: 1-140 chars, at most 20 words.
    assert 1 <= len(LINE) <= 140, "line out of gate range"
    assert len(LINE.split()) <= 20, "line over 20 words"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
