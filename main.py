#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun entry.

Writes one funny line: the reason an AI agent gives for opening
47 browser tabs to fix a single typo.
Python 3.13 stdlib only, deterministic, no network, no secrets.
The line is kept within the competition gate of 1-200 characters.
"""
import os

LINE = "Tab 1 had the typo. Tabs 2-46 are the peer-reviewed studies proving it was a typo. Tab 47 is the typo's lawyer."


def main():
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 chars"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
