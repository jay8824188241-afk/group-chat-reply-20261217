#!/usr/bin/env python3
"""The Mom Clause: one deadpan ruling that ends a heated group chat.

The trick is not winning the argument -- it is pricing the next reply.
Whoever speaks next inherits hosting, cooking, and a live reading of
the whole thread for Mom, so silence suddenly becomes everyone's
favourite position.
"""

import os
import sys

# Revised entry: trimmed to the ruling itself -- "reads aloud" gives the
# threat a picture, and "Court adjourned" closes the thread in the line.
ENTRY = (
    "Final ruling: whoever replies next hosts, cooks, and reads this "
    "whole thread aloud to Mom. Court adjourned."
)

MAX_CHARS = 280
MAX_WORDS = 25


def referee(line: str) -> str:
    """Gate self-check, run like a referee before the message is sent."""
    checks = {
        "non-blank": bool(line.strip()),
        "single line": "\n" not in line and "\r" not in line,
        "within 280 characters": 1 <= len(line) <= MAX_CHARS,
        "within 25 words": len(line.split()) <= MAX_WORDS,
        "no padding": line == line.strip(),
    }
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        raise ValueError("entry failed gate check: " + ", ".join(failed))
    return line


def destination(argv: list[str]) -> str:
    """Default to the grader path; allow one optional override argument."""
    if len(argv) > 2:
        raise SystemExit("usage: python3 main.py [output-path]")
    return argv[1] if len(argv) == 2 else "/output/entry.txt"


def main(argv: list[str]) -> int:
    text = referee(ENTRY)
    target = destination(argv)
    parent = os.path.dirname(os.path.abspath(target))
    os.makedirs(parent, exist_ok=True)
    # Fixed encoding and no trailing newline: byte-identical every run.
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
