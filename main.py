#!/usr/bin/env python3
"""Write the one-word description of the internet to /output/entry.txt."""

import os
from pathlib import Path

# One word, no punctuation: all the world's dirty laundry, on public display.
WORD = "Laundromat"

OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "entry.txt").write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()
