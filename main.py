#!/usr/bin/env python3
"""Writes the one-line excuse entry to /output/entry.txt.

Single line, 106 characters, within the 140-character gate.
"""

import os

ENTRY = "Every test passed, which proves the code does exactly what I told it to \u2014 unfortunately, that was the bug."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
