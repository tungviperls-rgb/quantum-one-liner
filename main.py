#!/usr/bin/env python3
"""Quantum One-Liner Sprint — one line a quantum computer would say.

Stdlib only, no network. Writes exactly one line (<=280 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt with no trailing newline.
"""

import os

LINE = (
    "I computed all 2^50 outcomes in parallel and the answer was still "
    "'maybe' \u2014 honestly, Schr\u00f6dinger's cat had it easy: at least "
    "somebody opened the box for him."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
