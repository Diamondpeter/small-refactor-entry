#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes the one-line commit message to /output/entry.txt.
The line is baked in as a literal: no input files, no network,
no surprises — just the joke, exactly 82 characters.
"""

import os

LINE = "refactor: tiny rename, 214 files, +1,204 -1,204, no functional changes (I checked)"

# The gate allows 1–140 UTF-8 characters; refuse to emit anything longer.
assert 1 <= len(LINE) <= 140, "line must fit the 140-character gate"
assert LINE == LINE.strip(), "one single line, no surrounding whitespace"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file is exactly the line, nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
