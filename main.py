#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late -- make.fun entry.

Writes a single funny excuse line to the output directory.
"""
import os

LINE = "I'm late because my calendar AI double-booked me into Feb 30; now it's chairing the meeting and tapping a tiny gavel on my inbox."


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 chars.
    assert 1 <= len(LINE) <= 140, "entry line out of gate range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
