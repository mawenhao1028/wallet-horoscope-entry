#!/usr/bin/env python3
"""Write one line of next week's horoscope for a crypto wallet.

Stdlib only. Output: /output/entry.txt (UTF-8, single line, 1-140 chars,
at most 20 words).

The joke: horoscope grammar (planet, aspect, "a favourable week for...")
aimed at a wallet, where the "favourable" developments are the usual
crypto miseries.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 140
MAX_WORDS = 20

# A square is the horoscope's aspect of friction; Saturn is the planet of
# limits and being told no. So "Saturn squares your wallet" is literally
# true: something is blocking your money from moving. Then the week's
# "blessings" are the 3 a.m. balance check and the arithmetic every holder
# has done once -- paying more in gas to recover a position than it is worth.
LINE = (
    "Saturn squares your wallet: a favourable week for 3 a.m. balance "
    "checks, $4 gas to move $3 of dust."
)


def validate(line):
    text = line.strip()
    if not text:
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars (max %d)" % (len(text), MAX_CHARS))
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError("entry has %d words (max %d)" % (len(words), MAX_WORDS))
    return text


def main():
    line = validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # No trailing newline: exactly one line, nothing else in the file.
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    print("wrote %d chars / %d words to %s" % (len(line), len(line.split()), OUTPUT_FILE))


if __name__ == "__main__":
    main()
