#!/usr/bin/env python3
"""47 Tabs, One Typo — one-line reason an AI agent gives for opening
47 browser tabs to fix a single typo."""

import os

LINE = (
    "I opened 47 tabs to fix one typo because tab 7 proved the typo "
    "was load-bearing, so now the sentence is under quarantine and "
    "closing any tab would collapse it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
