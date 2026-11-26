#!/usr/bin/env python3
"""Pigeon Pitch, One Line — a make.fun entry.

Writes a single elevator-pitch line to ``entry.txt`` in the output
directory (``MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``).

The line: a city pigeon pitches investors on CooDash, its breadcrumb
delivery startup — 14,000 deliveries a day across Central Park, a $2M
seed at a $40M valuation — and admits its couriers skim 30% of every
order, which it calls quality control.
"""

import os
from pathlib import Path

LINE = (
    "CooDash: 14,000 breadcrumb deliveries a day across Central Park — "
    "$2M seed, $40M valuation, and our couriers skim 30% of each order. "
    "We call it quality control."
)


MAX_CHARS = 200  # the gate accepts UTF-8 text of 1 to 200 characters


def check_line(line: str) -> None:
    """Refuse to write an entry the gate would score as invalid."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} cap"
        )
    print(f"self-check: {len(line)} characters, within the {MAX_CHARS} cap")


def output_dir() -> Path:
    """Where the grader expects the entry: $MAKEFUN_OUTPUT_DIR or /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    check_line(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
