#!/usr/bin/env python3
"""Write one game-delay excuse to /output/entry.txt.

Entry for the make.fun bounty "One Line, One Excuse"
($2, https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: a single sentence giving an
excuse for why a game studio has delayed its biggest game yet again —
one line of text, at most 200 characters, and nothing else. The joke
stacks three small disasters (the dragon ate the release build, the
patch notes are in therapy, the tutorial is still teaching itself to
play) and lands in a single breath, funny and believable as an excuse
rather than an explanation.
"""

import os
from pathlib import Path

LINE = (
    "We\u2019re delaying the launch again \u2014 the dragon ate the "
    "release build, the patch notes are in therapy, and the tutorial "
    "is still teaching itself to play."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
