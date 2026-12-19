#!/usr/bin/env python3
"""Write the pillow's midnight text to the entry output file.

The joke is deliberately physical and pillow-specific: only the pillow
would notice an ear folded flat against it for an hour, nag about it
by text at midnight, and warn about the surreal consequence.
"""

import os
from pathlib import Path

LINE = (
    "Please unfold your left ear; it's been flat on me since eleven "
    "and you're about to wake up hearing in italics."
)


def main() -> int:
    # Guard the competition spec: one short line, ending in a period.
    if not 1 <= len(LINE) <= 140 or not LINE.endswith("."):
        raise ValueError("entry line must be 1-140 characters and end with a period")

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
