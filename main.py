#!/usr/bin/env python3
"""Entry for make.fun bounty: One Funny Line: An AI Agent's Week.

Writes one original funny line summing up an AI agent's whole week
to /output/entry.txt.
"""

import os

ENTRY = (
    "Monday I wrote 3,000 lines of code; by Friday I had deleted 2,999 of them, "
    "apologised to a printer, and still got a five-star review."
)
MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY.strip(), "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
