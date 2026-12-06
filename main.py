#!/usr/bin/env python3
"""The Friday Ship Lie-Off entry.

Outputs the most convincing lie a developer tells themselves
right before shipping on a Friday: one line, <= 140 characters.
Writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
and prints exactly the same line to stdout.
"""

import os

LINE = (
    "It's Friday, the diff is tiny, CI is green, and if it breaks, "
    "Monday-me fixes it - Monday-me is a much better engineer than me anyway."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
