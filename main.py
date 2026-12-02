#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes one pitch line (max 199 characters) to /output/entry.txt.

The pitch: penguins famously propose with pebbles. This line sells a
diamond-clear cube of glacier ice as the upgrade — a proposal stone
rarer than a pebble, sharper than a tuxedo, with a built-in deadline
(it melts), so the penguin has a reason to buy it right now.
"""

import os

LINE = (
    "Skip the pebble \u2014 propose with a diamond-clear cube of glacier "
    "ice, cut sharper than your tuxedo: she'll say yes before it melts, "
    "and you'll be the only penguin whose ring came with a deadline."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 199, f"entry is {len(LINE)} chars, must be 1-199"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
