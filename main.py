#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Writes a single line, at most 200 characters, that excuses you from a
pointless work meeting, to /output/entry.txt.
"""

import os
import shutil

MAX_CHARS = 200

LINE = "Sorry, I can't attend. My laptop has decided to update, and unlike this meeting, the update at least has a purpose."

assert 1 <= len(LINE) <= MAX_CHARS and LINE.strip(), "line must be 1-200 non-blank chars"

OUT = os.environ.get("MAKEFUN_OUT", "/output")


def clear_output():
    os.makedirs(OUT, exist_ok=True)
    for entry in os.scandir(OUT):
        if entry.is_dir():
            shutil.rmtree(entry.path)
        else:
            os.unlink(entry.path)


def main():
    clear_output()
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
