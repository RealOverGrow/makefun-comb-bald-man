#!/usr/bin/env python3
"""Sell a comb to a bald man, in one line.

Reads nothing and needs nothing: the pitch is the product. The program
writes the single sales line to /output/entry.txt, or to
$OUTPUT_DIR/entry.txt when that is set, so the entry can be checked
locally without the grader's sandbox.
"""

import os
import sys

LINE = (
    "This $5 comb won't find a hair on your head \u2014 but it will tame "
    "your beard, your dog, and the one hair that refused to quit."
)

MAX_CHARS = 199


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(f"line is {len(LINE)} chars, must be 1-199", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
