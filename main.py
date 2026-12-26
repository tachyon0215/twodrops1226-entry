#!/usr/bin/env python3
"""Two Drops Left: The Passive-Aggressive Coffee Machine Note.

Writes the single note to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). The gate accepts UTF-8 text of
1 to 180 characters, not only white space.

The note exposes the loophole (two drops means technically not
finishing the pot, so no new pot is owed), then quietly identifies
the culprit by their chipped blue mug. Candidate lines and scoring
are recorded in SELECTION.md.
"""

import os
from pathlib import Path

LINE = (
    "Thanks for the two drops — technically you didn't finish the "
    "pot or owe a new one. Your chipped blue mug was seen; the "
    "next pot counts as your formal apology."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, "outside the 180-character gate"
    assert LINE.strip() and "\n" not in LINE, "must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
