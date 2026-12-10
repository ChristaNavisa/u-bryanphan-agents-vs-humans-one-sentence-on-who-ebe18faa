#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence to /output/entry.txt answering who ships better
everyday apps by the end of 2027, AI agents or humans, and why.

The sentence is a fixed, deterministic string: no randomness, no network,
no input files. Two runs produce byte-identical output.
"""

import os

SENTENCE = (
    "By the end of 2027, humans ship the better everyday apps, because "
    "an app is a choice about how a stranger's day should feel, "
    "and agents have never had a day."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
