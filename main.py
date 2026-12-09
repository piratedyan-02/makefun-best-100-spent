#!/usr/bin/env python3
"""Write one line about the best $100 ever spent to /output/entry.txt.

Entry for the make.fun bounty "The Best $100 You Ever Spent: One Line"
($2, https://make.fun/bounty/u-destro82d-the-best-100-you-ever-spent-one-line-c646f532),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: one line of plain text naming
the purchase and the single strongest reason it paid off. Concrete buy
with a price, concrete payoff with a number, and the twist — it paid for
itself in six weeks — lands on the last words.
"""

import os
from pathlib import Path

LINE = (
    "The best $100 I ever spent was a $95 second-hand bike \u2014 it "
    "replaced my bus fare, got me to work on time for a year, and paid "
    "for itself in six weeks."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
