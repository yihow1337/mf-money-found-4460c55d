#!/usr/bin/env python3
"""Write the competition entry to the output directory.

Reads the single line of UTF-8 text from entry.txt (the source of truth)
and copies it byte-for-byte to <output>/entry.txt. The output dir is
$MAKEFUN_OUTPUT_DIR, falling back to /output. Binary I/O guarantees the
same bytes on every run and every platform (no newline translation).
"""
import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "rb") as f:
        data = f.read()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
