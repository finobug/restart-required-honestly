"""Restart Required entry: one honest popup line, written to /output/entry.txt."""

import os
import sys

LINE = (
    "Restart required: we replaced the tool you were using with one you "
    "never asked for, and 'Remind me later' means we ask again "
    "mid-presentation."
)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
