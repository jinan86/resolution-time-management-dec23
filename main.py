#!/usr/bin/env python3
"""Write one funny line confessing a New Year's resolution already broken.

The confession: the resolution was to stop snacking after midnight, and
it was technically kept by finishing the cake at 11:58 p.m. and calling
that time management. Standard library only, deterministic output.
"""

import os
from pathlib import Path

ENTRY = (
    "My resolution was to stop snacking after midnight, so I finished "
    "the cake at 11:58 p.m. and called it time management."
)


def validate(entry: str) -> str:
    """Check the entry against the 1-160 character single-line gate."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-160")
    for detail in ("resolution", "snacking after midnight", "cake", "11:58"):
        if detail not in entry:
            raise ValueError(f"entry is missing the detail: {detail}")
    if "time management" not in entry:
        raise ValueError("entry is missing the punchline: time management")
    entry.encode("utf-8")  # must be encodable as UTF-8
    return entry


def main() -> None:
    text = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
