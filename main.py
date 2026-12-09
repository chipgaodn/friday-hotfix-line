#!/usr/bin/env python3
"""Write the Friday 5 PM hotfix commit line to /output/entry.txt."""

import os

LINE = "hotfix: revert the deploy that killed checkout at 5 PM"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
