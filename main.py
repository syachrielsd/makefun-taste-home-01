#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick.

Writes one home recipe line (named dish + the one trick) to entry.txt
in MAKEFUN_OUTPUT_DIR (default /output). Stdlib only.
"""
import os

LINE = (
    "Mom's Sunday pancakes taste like home when I rest the lumpy batter "
    "10 minutes, fry them in foaming butter till the edges crisp, and "
    "pay the first pale one as the dog's tax."
)

assert 1 <= len(LINE) <= 200, len(LINE)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
