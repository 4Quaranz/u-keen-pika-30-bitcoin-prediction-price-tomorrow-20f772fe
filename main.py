#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — make.fun
u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.

Writes one short Bitcoin price forecast for the close of December 6,
2026 (the day after entries close) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Stdlib only, no network, no clock, no randomness: running it twice
writes identical bytes. The line is written with no trailing newline,
so the file holds exactly the line and nothing else.
"""

import os
import sys

# Dec 6 close call: $54,100. Grounded in the Dec 3 flush — Bitcoin fell
# about 13% in a day to $50,855 — with buyers defending the $50,000
# round number into Friday's US payrolls, and the bounce capped under
# the broken $57,300 support. Invalidation named in the line itself:
# a break of $50,000 opens $48,000. A prediction and a joke at once:
# the number is a forecast, not a fact.
LINE = (
    "Bitcoin closes December 6 at $54,100 \u2014 the market\u2019s idea of a "
    "joke after a 13% flush to $50,855: buyers hold $50,000 through "
    "Friday\u2019s payrolls, but the bounce stalls under broken $57,300 "
    "support. Wrong if $50,000 breaks; then $48,000, and no punchline."
)


def main() -> int:
    if not 1 <= len(LINE) <= 280:
        print(f"error: line is {len(LINE)} characters, must be 1-280",
              file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE:
        print("error: line must be a single non-blank line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(dest, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("error: output does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
