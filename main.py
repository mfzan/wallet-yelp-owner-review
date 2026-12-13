#!/usr/bin/env python3
"""A tired wallet leaves its owner a one-star Yelp review.

The joke is the gap between the performance and the ride home: in
public the wallet gets opened wide so its owner can look generous,
then, privately, whatever coins survived get counted while rent is
rehearsed as an emergency. The wallet was sat on for all of it.
"""

import os

LINE = (
    "★☆☆☆☆ He only opens me in public to look generous, then counts "
    "my coins in the Uber home and whispers, 'We tell rent it was "
    "an emergency.'"
)


def main() -> None:
    os.umask(0o022)
    try:
        os.makedirs("/output", exist_ok=True)
    except PermissionError:
        pass
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
