#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Writes one original programmer one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Deterministic, stdlib only, no network.
"""

import os
import sys

JOKE = "My code finally worked on Friday, so I deployed it \u2014 then spent the weekend learning Friday was the bug."


def main() -> int:
    text = JOKE.strip()
    if not text:
        print("error: joke is empty", file=sys.stderr)
        return 1
    if len(text) > 139:
        print(f"error: joke is {len(text)} chars, over the 139-char budget", file=sys.stderr)
        return 1
    if len(text) < 1:
        print("error: joke is too short", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
