#!/usr/bin/env python3
"""LateMate - one-line entry writer.

Writes a single validated line to entry.txt inside $ENTRY_OUT
(default: /output). Standard library only, deterministic.
"""

import os
import sys
from pathlib import Path

ENTRY_LINE = (
    "LateMate writes boss-ready late excuses in 10 seconds: "
    "pick a tone, copy, send. "
    "'My lift stopped at all 14 floors to collect Monday.' "
    "Download free."
)

MAX_CHARS = 160


def validate(line: str) -> str:
    """Return the line unchanged if it satisfies the entry rules."""
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    return line


def output_dir() -> Path:
    raw = os.environ.get("ENTRY_OUT", "/output")
    return Path(raw)


def main() -> int:
    line = validate(ENTRY_LINE)
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    # Write exactly the line, with no trailing newline, then flush
    # to disk so the grader never reads a partially written file.
    with target.open("w", encoding="utf-8", newline="") as handle:
        handle.write(line)
        handle.flush()
        os.fsync(handle.fileno())
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
