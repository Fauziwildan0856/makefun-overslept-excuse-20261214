#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest Excuse You Overslept With" bounty.

Writes the excuse to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
then reads it back and verifies it against the competition gate:
UTF-8 text, one line, 1-120 characters, exact match with the entry.
Standard library only.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I put my phone across the room, so at 7:00 I sleepwalked over, "
    "snoozed it politely, and tucked it back in."
)
MIN_CHARS = 1
MAX_CHARS = 120
# Guard the excuse's setup (phone), comic turn (sleepwalked/snoozed),
# and closing beat (tucked it back in) against accidental edits.
REQUIRED_FRAGMENTS = (
    "phone across the room",
    "7:00",
    "sleepwalked",
    "snoozed it politely",
    "tucked it back in",
)


def fail(message: str) -> int:
    print(f"verification failed: {message}", file=sys.stderr)
    return 1


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")

    if written != ENTRY:
        return fail("entry.txt does not match the intended entry")
    if "\n" in written or "\r" in written:
        return fail("entry must be a single line")
    if written != written.strip():
        return fail("entry has leading or trailing whitespace")
    if not MIN_CHARS <= len(written) <= MAX_CHARS:
        return fail(
            f"entry is {len(written)} characters, "
            f"outside the {MIN_CHARS}-{MAX_CHARS} gate"
        )
    for fragment in REQUIRED_FRAGMENTS:
        if fragment not in written:
            return fail(f"entry is missing required fragment: {fragment!r}")

    print(written)
    print(f"{len(written)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
