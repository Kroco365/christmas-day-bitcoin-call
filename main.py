#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — make.fun program/v1 entry.

Writes one tight English Bitcoin outlook to /output/entry.txt: where BTC
stands now, the few drivers that actually matter into the end of 2026, and
one Christmas Day (25 December 2026) price call with a range and a stated
confidence. Deterministic: the text is fixed, so every run writes the same
bytes. Stdlib only, no network.
"""

import os
import sys

ENTRY = (
    "Bitcoin is $47,200 on 7 December, up 15% from the $40,833 flush low of "
    "5 December, when fear that AI threatens current encryption drove a 20% "
    "waterfall from the $51,027 open. Forced sellers look exhausted: the "
    "rebound reclaimed the 38.2% Fibonacci level ($44,727) and the "
    "4 December close ($45,500). The driver into Christmas is the Fed "
    "decision on 9 December: November jobs printed -6,000 against +90,000 "
    "expected, so a cut is the base case and year-end risk appetite follows "
    "it. Standard Chartered's revised year-end target of $60,000 caps the "
    "upside. Call: Bitcoin closes Christmas Day at $52,000, range "
    "$47,000-$55,000, confidence 55%. Wrong if the Fed holds hawkish on "
    "9 December, spot ETF flows turn to net outflows, or Bitcoin loses "
    "$44,727."
)


def output_dir() -> str:
    """Where entry.txt goes: explicit argv path wins, then the harness env
    var, then the default mount."""
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Self-check the gate before writing: the entry must be 1-800 chars.
    assert 1 <= len(ENTRY) <= 800, f"entry is {len(ENTRY)} chars"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
