#!/usr/bin/env python3
"""The Dinner Table Argument Line, varian 3.

One sharp, funny sentence arguing an unpopular food opinion, written
to /output/entry.txt per the make.fun program/v1 harness contract.

The line: "just one bite" is the biggest lie told at the dinner
table, and the fries are the witnesses who never get to testify.
A different flashpoint from varian 1 (pasta on a spoon) and varian 2
(ice cubes sold by the glass): the fork hovering over someone
else's plate, stated deadpan as a fact everyone at the table
recognises. Pure stdlib, deterministic, no network.
"""

import os
import sys

# The entry line. Exactly one sentence, plain text, 111 characters,
# 22 words, inside the kit gate of 1 to 180 characters and about
# 25 words. One absurd concrete image, deadpan voice, and the joke
# lands in a single line.
LINE = (
    "Just one bite is the biggest lie told at this table, and your "
    "fries are the witnesses who never get to testify."
)

MAX_CHARS = 180


def line_passes_gate(text):
    """Mirror the sealed gate: UTF-8 text, 1 to 180 chars, one line."""
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    if "\n" in text or "\r" in text:
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def pick_output_dir():
    """Resolve the output directory from the environment.

    OUTPUT_DIR wins, then MAKEFUN_OUTPUT_DIR, then the default
    /output. A blank value counts as unset.
    """
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(name)
        if value and value.strip():
            return value
    return "/output"


def main():
    """Validate the line, write it to entry.txt, print it once."""
    if not line_passes_gate(LINE):
        raise SystemExit("entry line fails the gate")
    out_dir = pick_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
