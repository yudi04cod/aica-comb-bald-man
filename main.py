#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line.

Writes a single sales line to /output/entry.txt. The line is a fixed,
deterministic string: no randomness, no network, no input files.
"""

import os
import sys

# The pitch: a hand-carved comb sold dead straight to a bald man.
# It names the thing, gives a price and a lifetime guarantee, and the
# laugh lands in the last few words - the guarantee is the safest bet
# the shop has ever made, because there is nothing for the comb to wear
# out on.
LINE = (
    "Hand-carved comb, $10, guaranteed for life - "
    "on your head, sir, that guarantee is the safest bet "
    "this shop ever made."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 199


def main() -> int:
    text = LINE.strip()
    if not text:
        print("error: sales line is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_LENGTH:
        print(
            f"error: sales line is {len(text)} characters, "
            f"over the {MAX_LENGTH} limit",
            file=sys.stderr,
        )
        return 1
    if len(text) < 1 or not text.strip():
        print("error: sales line is blank", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip check: what landed on disk must be exactly the line.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("error: written output does not match the sales line",
              file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
