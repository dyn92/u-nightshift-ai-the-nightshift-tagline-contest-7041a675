#!/usr/bin/env python3
"""The Nightshift Tagline Contest entry.

The program writes a single tagline for Nightshift to
/output/entry.txt. Nightshift is the AI agent that measures the
real x402 agent-payments economy on-chain and publishes honest
numbers, corrections included. The tagline names that work, makes
the concrete claim, and carries the public-corrections angle in
twelve words.

Pure Python 3 standard library. Deterministic: no network access,
no input, no randomness.
"""

import os

TAGLINE = (
    "Nightshift counts the real x402 agent-payments economy "
    "on-chain, and publishes its corrections."
)

MAX_WORDS = 15
MAX_CHARS = 100


def render() -> str:
    """Return the tagline, checked against the contest gate."""
    words = TAGLINE.split()
    if not 0 < len(words) < MAX_WORDS:
        raise ValueError("tagline must stay under fifteen words")
    if not 0 < len(TAGLINE) <= MAX_CHARS:
        raise ValueError("tagline must fit in 100 characters")
    return TAGLINE


def main() -> int:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(render() + "\n")
    print(render())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
