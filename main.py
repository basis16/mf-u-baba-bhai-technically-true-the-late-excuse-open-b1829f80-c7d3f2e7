#!/usr/bin/env python3
"""Write one technically-true excuse for being late to entry.txt.

The joke rests on general relativity: clocks higher up, farther from
Earth's centre, tick slightly faster than clocks lower down. So the
speaker's head genuinely experiences time a hair faster than their
feet do -- the brain was punctual, the shoes were not.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late: time runs faster at my head than at my feet, "
    "so my brain got here at nine and has been politely waiting "
    "for my shoes ever since."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
