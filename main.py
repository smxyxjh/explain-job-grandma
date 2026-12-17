#!/usr/bin/env python3
"""Explain a cloud-engineering job in grandma-friendly terms.

The one-liner is stored below, validated against its word budget, then
written to ``/output/entry.txt`` and printed.
"""

import sys
from pathlib import Path

EXPLANATION = (
    "I am a cloud engineer, Grandma: I build invisible shelves "
    "for everyone's photos, and fix them when it rains indoors."
)
MAX_WORDS = 25


def validate(sentence: str) -> int:
    if "Grandma" not in sentence:
        raise ValueError("line must address Grandma directly")
    total = len(sentence.split())
    if not 1 <= total <= MAX_WORDS:
        raise ValueError(f"line must stay within 25 words, got {total}")
    return total


def run() -> int:
    validate(EXPLANATION)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXPLANATION + "\n", encoding="utf-8")
    print(EXPLANATION)
    return 0


if __name__ == "__main__":
    sys.exit(run())
