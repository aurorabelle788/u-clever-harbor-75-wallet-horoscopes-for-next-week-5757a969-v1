#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — the entrypoint (Python 3.13, standard
library only).

The bounty asks for one line, at most 20 words, forecasting next week for a
crypto wallet in horoscope form. This program writes that line to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt outside the grader's
container). The text is fixed: the same line on every run, byte for byte, so
both grading runs see the identical entry.
"""

import os

# Next week's horoscope for a crypto wallet. 20 words, 101 characters.
# The line inverts the horoscope form itself: a wallet's moon is not in a
# sign, it is in Dust — the state every degen wallet's small tokens end up in.
# The punchline is the literal truth of dust: the tokens are worth less than
# the button that would sell them.
LINE = (
    "Next week your wallet's moon is in Dust: "
    "your tokens will be worth less than the button to sell them."
)


def main() -> None:
    # Self-check the gate before writing: the sealed scorer refuses an entry
    # whose file is not UTF-8 text of 1 to 140 characters, and the bounty
    # caps the line at 20 words. Fail loudly here rather than shipping a
    # line the gate would refuse.
    if not (1 <= len(LINE) <= 140):
        raise SystemExit(f"entry is {len(LINE)} characters (gate: 1-140)")
    if len(LINE.split()) > 20:
        raise SystemExit(f"entry is {len(LINE.split())} words (cap: 20)")
    if "\n" in LINE or not LINE.strip():
        raise SystemExit("entry must be one non-blank line")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"entry.txt written to {path} ({len(LINE)} characters, "
          f"{len(LINE.split())} words)")


if __name__ == "__main__":
    main()
