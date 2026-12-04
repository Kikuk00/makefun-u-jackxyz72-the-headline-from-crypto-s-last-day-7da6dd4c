#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes a single-line newspaper headline to /output/entry.txt.

Headline (obituary style, dark humor): crypto's death notice, in the
terse voice of a newspaper obituary — born with Bitcoin's genesis block
in 2009, dead in 2026, survived by nobody, and mourned by even fewer:
a second beat that turns the obituary formula against itself, since
fewer than no one can mourn it.
"""

import os

HEADLINE = "Crypto, 2009\u20132026: Survived by No One, Mourned by Fewer"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HEADLINE)


if __name__ == "__main__":
    main()
