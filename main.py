#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI (make.fun bounty entry).

Writes a single honest prediction about Bitcoin and AI agents in 2027
to $MAKEFUN_OUTPUT_DIR/entry.txt. Python 3.13, standard library only,
deterministic: the same bytes on every run.
"""

import os
import sys

ENTRY = "3-to-2 Bitcoin ends 2027 over $100,000, as AI agents pay each other in BTC for real work."


def main() -> int:
    # Fail-fast gate: the kit scores /output/entry.txt as UTF-8 text of
    # 1 to 200 characters, not only white space, on exactly one line.
    if not (1 <= len(ENTRY) <= 200) or not ENTRY.strip():
        print("entry fails the 1-200 character gate", file=sys.stderr)
        return 1
    if "\n" in ENTRY.strip():
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
