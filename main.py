#!/usr/bin/env python3
"""Entry for the make.fun bounty "Bitcoin Next Friday: One Number, One Reason".

Writes one line (an exact BTC USD price for Friday 18 Dec 2026 plus the
single reason behind it) to entry.txt in $MAKEFUN_OUTPUT_DIR when set,
otherwise to /output/entry.txt. Python 3 standard library only, no network,
fully deterministic. See CANDIDATES.md for the candidate lines considered
and why this one won.
"""

import os
import sys

# Final line, revised after self-critique (see CANDIDATES.md): the draft
# stacked two mechanisms (short covering + dealer hedging) and said only
# "next Friday". This version carries exactly one reason -- crowded CFTC
# net-short positioning forced to cover into the dated triple-witching
# expiry -- names the asset and the date, and keeps the figure exact and
# non-round ($49,240, ~+3.3% from ~$47,650 spot on 13 Dec 2026).
LINE = (
    "Bitcoin: $49,240 on Friday 18 Dec — crowded CFTC shorts must cover "
    "into triple-witching expiry, and that forced buying lifts spot."
)


def main() -> int:
    # Local gate check, mirroring the sealed scorer: UTF-8 text of
    # 1-160 characters, a single line, not only whitespace.
    if not (1 <= len(LINE) <= 160) or not LINE.strip() or "\n" in LINE:
        print("gate check failed", file=sys.stderr)
        return 1
    LINE.encode("utf-8")  # raises if not encodable

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
