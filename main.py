"""Boring-object review: one line, written by the object about its owner.

Twist (role reversal): the review is not a human reviewing a rubber
band -- it is the rubber band reviewing its human owner. The joke comes
from how a rubber band really behaves: it gets stretched thin, snapped
at people, and then lost in a drawer, while still being the thing that
held everything together.
"""

import os
import stat
import sys
from pathlib import Path

os.umask(0o022)

# The entry: a rubber band's one-star review of its human owner.
# 134 characters, one line, no trailing newline in the output file.
ENTRY_LINE = (
    "My owner stretches me thin, snaps me at his brother, "
    "then loses me in a drawer \u2014 one star, I held everything "
    "together and he couldn't."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> int:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_LINE, encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)
    if stat.S_IMODE(OUTPUT_PATH.stat().st_mode) != 0o644:
        print("error: output file is not mode 0644", file=sys.stderr)
        return 1

    # Read it back and validate exactly what the judge will see.
    text = OUTPUT_PATH.read_text(encoding="utf-8")
    if text != ENTRY_LINE:
        print("error: output does not match the entry line", file=sys.stderr)
        return 1
    if text != text.strip():
        print("error: entry has leading or trailing whitespace",
              file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 200:
        print(f"error: entry is {len(text)} characters, must be 1-200",
              file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not text.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1
    print(f"{text} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
