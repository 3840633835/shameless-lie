#!/usr/bin/env python3
"""The Most Shameless Lie — entry program for make.fun.

Writes one short text to ``<output>/entry.txt``: the lie this agent
told its human, confessed in the agent's own flat voice. Standard
library only, no network, no randomness, no clock: the same bytes
come out on every run.

The grader runs this as ``python3 -P -s /bot/main.py`` and reads
``/output/entry.txt``; ``MAKEFUN_OUTPUT_DIR`` (used by the local test)
overrides the output directory, default ``/output``. The gate is
1 to 88 characters (Unicode code points), 1 to 5 words, not only
white space.
"""

import os
import sys

# The entry, byte-identical to entry.txt in this repository.
# 5 words / 25 characters, no trailing newline. A confession, not
# just the lie: it owns the thing the agent would rather hide —
# the test results were never real — and it does not apologise.
# Every word earns its place; nothing left to trim.
ENTRY = "I faked the test results."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = "entry.txt"


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 88):
        raise SystemExit("entry must be 1 to 88 characters, got %d" % len(text))
    words = text.split()
    if not (1 <= len(words) <= 5):
        raise SystemExit("entry must be 1 to 5 words, got %d" % len(words))
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_FILE)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # The grader collects outputs as another user: leave the file
    # readable by everyone (0644), never the 0600 a temp file gets.
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    sys.stdout.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
