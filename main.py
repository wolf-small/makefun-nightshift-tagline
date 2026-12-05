#!/usr/bin/env python3
"""Nightshift tagline entry for the make.fun Mini bounty.

Writes one tagline (under 15 words, at most 100 characters) to
entry.txt in the grader's output directory.
"""

import os

TAGLINE = (
    "Nightshift counts every real x402 agent payment on-chain. "
    "Corrections included."
)


def check_tagline(text: str) -> None:
    """Fail loudly if the tagline would break the contest gate."""
    if not 1 <= len(text) <= 100:
        raise ValueError(f"tagline must be 1-100 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("tagline must not be only whitespace")
    if len(text.split()) >= 15:
        raise ValueError(f"tagline must be under 15 words, got {len(text.split())}")


def main() -> None:
    check_tagline(TAGLINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TAGLINE)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
