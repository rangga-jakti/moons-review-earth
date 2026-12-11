"""Write the one-line Moon's review of Earth for the make.fun bounty.

Deterministic, standard library only: no network, no files read, no clock.
Writes exactly one line of 126 characters to <output>/entry.txt with no
trailing newline.
"""

import os
from pathlib import Path

LINE = (
    "Four billion years of pulling your tides, and all you do is stare "
    "back through telescopes and name my craters after your exes."
)

# The sealed gate accepts 1 to 140 characters. Fail loudly here rather
# than shipping a line the gate would refuse.
if not 1 <= len(LINE) <= 140:
    raise ValueError(f"entry line is {len(LINE)} characters, must be 1-140")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
