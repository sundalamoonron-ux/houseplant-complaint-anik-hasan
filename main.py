#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line - make.fun entry.

Writes one deadpan text message from a thirsty houseplant to its owner
after a week without water, to /output/entry.txt.

Deterministic: no network, no secrets, no randomness, no input.
The line is a fixed constant, so every run writes the same text.
"""

import os

LINE = "Day seven. My soil has the moisture of a parking lot, and you just bought my replacement."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140
MAX_WORDS = 20


def main():
    line = LINE.strip()
    words = line.split()
    # Gate guard: warn loudly if the line ever breaks the caps, but never
    # crash the run - a written line can still be judged, a crash cannot.
    if len(line) > MAX_CHARS or len(words) > MAX_WORDS:
        print(
            "WARNING: line breaks the gate: %d chars, %d words"
            % (len(line), len(words))
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == line, "read-back mismatch"
    print("Wrote %d characters, %d words to %s" % (len(line), len(words), OUTPUT_PATH))


if __name__ == "__main__":
    main()
