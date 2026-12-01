#!/usr/bin/env python3
"""Write the competition artifact: one line of terrible smart-home advice.

entry.txt beside this script is the single source of truth. Its text is
stripped of surrounding whitespace and written to $MAKEFUN_OUTPUT_DIR
(or /output) as entry.txt, so every run emits byte-identical UTF-8 with
no trailing newline.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    with open(SOURCE, encoding="utf-8") as handle:
        line = handle.read().strip()

    # The sealed gate wants 1 to 280 characters of non-blank UTF-8 text.
    if not 1 <= len(line) <= 280:
        sys.exit("entry.txt must hold 1 to 280 characters of text")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)

    print("wrote %s (%d characters)" % (target, len(line)))


if __name__ == "__main__":
    main()
