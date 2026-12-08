#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner — one-liner entry for make.fun.

The entry program writes the entry text to the grader's output file.
Gate: 200 characters of UTF-8 text, written 2026-12-08.
"""

import os

MAX_CHARS = 200

PARTS = (
    "I renamed every variable to data2 because descriptive names were a single point of failure: "
    "now if one name breaks, they all break together, which is consistency, and consistency is clean code."
)


def entry_text() -> str:
    """Join the parts and check the gate."""
    text = "".join(PARTS)
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry text outside the gate")
    if not text.strip():
        raise ValueError("entry text is blank")
    return text


# Entry point: write entry.txt and exit.
def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


if __name__ == "__main__":
    main()
