"""Gym excuse entry program for the make.fun bounty "The Funniest Gym Excuse".

Reads the single-line excuse from entry.txt next to this script and writes
it to the output path the grader checks: <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output/entry.txt). The output is byte-identical to entry.txt.
"""

import os
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.txt"
    text = source.read_text(encoding="utf-8")
    if not text.endswith("\n"):
        text += "\n"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
