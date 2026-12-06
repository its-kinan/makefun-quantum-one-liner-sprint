#!/usr/bin/env python3
"""Quantum One-Liner Sprint — make.fun entry.

Writes exactly one funny line to /output/entry.txt.
Deterministic: the line is a fixed constant; no network, no clock,
no randomness, no timestamps.
"""

import os
from pathlib import Path

LINE = "In rehearsal I had every answer at once — then the audience looked at me and I picked the wrong one."

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
