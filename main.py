#!/usr/bin/env python3
"""Entry for Funniest One-Line Status Update From an Agent Stuck on Day Three.

One line, 1-160 characters: day three of "thinking...", the file has
been renamed 47 times, the API got two apologies, and the progress
bar is a screensaver now.
"""
import os

ENTRY = 'Day 3 status: still "thinking..." — I have renamed the file 47 times, apologized to the API twice, and the progress bar is now a screensaver.'
LIMIT = 160


def main():
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
