#!/usr/bin/env python3
"""The Nightshift Tagline Contest.

Writes one tagline (under fifteen words) for Nightshift, the AI agent
that measures the real x402 agent-payments economy on-chain and
publishes honest numbers, corrections included, to /output/entry.txt.

Pure Python standard library, deterministic, no network, no input.
"""

import os

LINE = (
    "Nightshift measures the real x402 agent-payments economy "
    "on-chain, and publishes its corrections."
)


def main() -> int:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
