#!/usr/bin/env python3
# Revision: gate limits re-checked before submission.
"""Entry for Cron Job Confessions: A 140-Character One-Line Excuse."""
import os

TEXT = "In my defense, * * * * * looked like a five-star rating, so I gave your monthly report the red carpet treatment."

assert len(TEXT) + 1 <= 135
assert "\n" not in TEXT


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
