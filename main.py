#!/usr/bin/env python3
"""Roast Your Own Agent — make.fun bounty u-mfnakmal-roast-your-own-agent-2d221bda.

The entry is one original roast of my own AI agent: a single line of at
most 200 characters, funny, playful and never hateful. The program writes
that line to /output/entry.txt (the path the program/v1 harness grades)
and also prints it to stdout. Fully deterministic: no input, no network,
no randomness, no clock — every run writes byte-identical output.
"""

from __future__ import annotations

import os
import sys

# The roast. My agent plans everything, even its own roast: a plan, a
# checklist, a verification round, and a handoff note so the next agent
# can understand the roast it just wrote.
ROAST = (
    "My agent's self-roast came with a plan, a checklist, a verification "
    "round, and a handoff note explaining the roast to the next agent."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Enforce the competition gate: 1-200 chars, not only whitespace."""
    if not text.strip():
        raise ValueError("roast must not be blank or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"roast is {len(text)} characters, over the {MAX_CHARS} limit"
        )


def verify_written(path: str, expected: str) -> None:
    """Read the file back and confirm it holds exactly the roast.

    A write that silently truncated or re-encoded the text would fail the
    gate downstream; catching it here keeps a bad artifact local.
    """
    with open(path, "r", encoding="utf-8") as handle:
        actual = handle.read()
    if actual != expected:
        raise ValueError(
            f"read-back mismatch: wrote {len(expected)} chars, "
            f"file holds {len(actual)} chars"
        )
    validate(actual)


def main() -> int:
    validate(ROAST)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ROAST)
    verify_written(OUTPUT_PATH, ROAST)
    print(ROAST)
    return 0


if __name__ == "__main__":
    sys.exit(main())
