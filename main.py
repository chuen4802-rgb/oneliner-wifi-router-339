#!/usr/bin/env python3
"""Space 339: One Line: Your Wi-Fi Router Finally Confesses.

Writes the router's one-line confession to /output/entry.txt
(falling back to ./entry.txt when /output is not writable).
"""

import os
import sys

ENTRY = (
    "I drop at the reveal: I saw the ending in your search history, "
    "and after six years in this closet, neither of us gets closure."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "./entry.txt"


def validate(text: str) -> str:
    """Enforce the bounty format: single non-empty line, <= 280 chars."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars; limit is {MAX_CHARS}")
    return text


def write_entry(text: str) -> str:
    """Write the entry, preferring /output/entry.txt; return the path used."""
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        return OUTPUT_PATH
    except OSError:
        with open(FALLBACK_PATH, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        return FALLBACK_PATH


def main() -> int:
    entry = validate(ENTRY)
    path = write_entry(entry)
    print(entry)
    print(f"({len(entry)} chars, written to {path})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
