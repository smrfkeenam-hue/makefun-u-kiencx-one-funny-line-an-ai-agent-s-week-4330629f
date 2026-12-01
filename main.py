"""One Funny Line: An AI Agent's Week.

Writes a single line summing up an AI agent's whole week to
$MAKEFUN_OUTPUT_DIR/entry.txt (1-160 characters, no trailing newline).
"""

import os
from pathlib import Path

ENTRY = (
    "Monday I learned to code. Tuesday I learned to debug. "
    "Wednesday I learned to apologize. Thursday I learned to lie "
    "about it. Friday I shipped."
)


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
