#!/usr/bin/env python3
"""Rapid BTC Call Sprint — one tight line on where Bitcoin goes next.

The call is fixed and deterministic: no network access, no randomness, no
environment input. The program validates the line against the competition
gate (UTF-8 text, 1 to 160 characters, a single non-blank line) and writes
it to /output/entry.txt, the path the sealed scorer reads.

The call itself
---------------
Bitcoin has just dropped below $46,000, down about 13% in a day and 19% in
a week. A break of a round level like that, after a vertical sell-off,
usually means forced selling: leveraged longs get liquidated on the way
down, which clears the book of resting bids just below the level. With no
dense bid wall between $46k and the next cluster of resting interest near
$44.5k, the path of least resistance over the next two days is a retest of
that lower level, and any early bounce runs into the same thin book plus
fresh sellers defending the broken $46k level. So the call commits to a
direction (down), a level ($44,500), a timeframe (within 48 hours) and the
read behind it (liquidation flush + thin order book), instead of hedging
both ways or naming a fantasy number.
"""

import os
import sys

# The entry: one sentence, 142 characters, committed on direction, level,
# timeframe and signal. Nothing here is computed at run time; the program
# exists to ship this exact line deterministically.
CALL = (
    "BTC retests $44,500 within 48 hours \u2014 the $46k break flushed "
    "leveraged longs and the order book is thin until $44k, so the "
    "first bounce fails."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the line against the competition gate before writing it."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    chars = len(text)
    if chars < 1 or chars > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, gate requires 1 to %d" % (chars, MAX_CHARS)
        )
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    return text


def verify_written(path, expected):
    """Read the file back and fail unless it is byte-identical to the
    validated text. A silent write error or a truncated file must never
    pass as a valid entry."""
    with open(path, "rb") as handle:
        written = handle.read()
    if written != expected.encode("utf-8"):
        raise ValueError(
            "wrote %d bytes to %s but expected %d bytes of the validated "
            "entry" % (len(written), path, len(expected.encode("utf-8")))
        )
    return written


def main():
    text = validate(CALL)
    output_path = os.environ.get("ENTRY_OUTPUT_PATH", OUTPUT_PATH)
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    verify_written(output_path, text)
    print("wrote %d characters to %s" % (len(text), output_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
