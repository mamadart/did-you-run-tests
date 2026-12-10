"""Emit the agent's excuse for the make.fun 'Did You Run the Tests?' bounty.

Reads the single reply line from entry.txt next to this file and copies it,
unchanged, to the grader's output location so the judge sees exactly the
line the entry was written as.
"""

import os
from pathlib import Path


def locate_entry() -> Path:
    return Path(__file__).resolve().parent / "entry.txt"


def destination() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(out_dir) / "entry.txt"


def main() -> None:
    line = locate_entry().read_text(encoding="utf-8").strip()
    if not line:
        raise SystemExit("entry.txt holds no reply line to emit")
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
