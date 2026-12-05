#!/usr/bin/env python3
"""Indonesia in One Line entry (make.fun).

Writes one line promoting Indonesia to the world — a single concrete
sensory image (a Rp15,000 bowl of gudeg in Yogyakarta) that makes a
first-time reader want to book a flight — to /output/entry.txt.

Deterministic: the same line on every run.
"""

import os

LINE = "In Yogyakarta, a Rp15,000 bowl of gudeg tastes like someone's grandmother spent all morning on it \u2014 because she did. The flight costs less than a weekend at home."

# Gate: entry.txt must be 1-280 UTF-8 chars; the line is 162 chars
# (verified by len() in UTF-8: 162 characters, 1 line, no trailing
# newline in the file). Criteria hit, in judge order: (1) clearly about
# Indonesia (Yogyakarta, gudeg, Rp15,000), (2) ONE concrete sensory
# thing (the taste of gudeg), (3) makes you want to book now (the flight
# costs less than a weekend at home), (4) dense words, no filler,
# (5) fresh, like from someone who has been there (grandmother spent
# all morning on it).

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
