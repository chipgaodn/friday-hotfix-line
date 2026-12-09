#!/usr/bin/env python3
"""Write the Friday 5 PM hotfix commit line to /output/entry.txt."""

import os

LINE = "hotfix: revert the deploy that killed checkout at 5 PM"


def main() -> None:
    # The gate refuses entries that are blank, multi-line, or over 100
    # characters, so fail loudly here instead of writing an invalid file.
    if not LINE.strip() or "\n" in LINE.strip() or len(LINE) > 100:
        raise SystemExit("entry line fails the gate: must be 1-100 chars, one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
