"""Gym excuse entry program for the make.fun bounty "The Funniest Gym Excuse".

Reads the single-line excuse from entry.txt next to this script and writes
it to the output path the grader checks: <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output/entry.txt). The output is byte-identical to entry.txt.

Output contract, in plain terms:
- The grader runs this program with its working directory set to `/`, so the
  input file is found through this script's own directory, never through a
  relative path that depends on where the program was launched from.
- The destination directory comes from the MAKEFUN_OUTPUT_DIR environment
  variable when set, and falls back to /output; it is created if missing.
- The written file keeps the trailing newline from entry.txt, so the judge
  sees exactly one line of text and nothing else.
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
