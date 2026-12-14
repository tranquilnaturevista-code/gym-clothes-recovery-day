#!/usr/bin/env python3
"""The Funniest Excuse You Overslept With — entry program.

Writes one hand-written one-line excuse for oversleeping to
``/output/entry.txt`` (or ``$OUTPUT_DIR/entry.txt``). The competition
gate allows 1-120 UTF-8 characters, not only whitespace; the line is
fixed, so every run produces exactly the same text.

The joke: sleeping in gym clothes to save ten minutes in the morning
is a real efficiency hack people try. The twist is that the body
takes the outfit at face value, logs the night as a workout, and
schedules the recovery day that workouts supposedly require — so the
oversleeping is not laziness, it is following the training plan — the oversleep is the workout working as intended.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

ENTRY = (
    "I slept in my gym clothes to save ten minutes; my body logged "
    "it as a workout and scheduled a recovery day."
)

MAX_CHARS = 120


def main() -> int:
    if not ENTRY.strip():
        print("gate: entry is empty", file=sys.stderr)
        return 1
    if len(ENTRY) > MAX_CHARS:
        print(
            "gate: entry is %d characters; limit is %d"
            % (len(ENTRY), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("gate: entry must be a single line", file=sys.stderr)
        return 1

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")

    saved = target.read_text(encoding="utf-8")
    if saved != ENTRY:
        print("gate: entry.txt on disk differs from ENTRY", file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes"
        % (target, len(saved), len(saved.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
