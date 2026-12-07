#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes one line promoting Indonesia to the world to
/output/entry.txt. Python standard library only, no network,
no randomness, no clock: the same input always produces the
same bytes.
"""

import os
import sys
from pathlib import Path

SENTENCE = (
    "Indonesia: 17,000 islands, one sunrise at a time \u2014 "
    "volcanoes, temples, and rice fields that make every "
    "traveler want to stay."
)


MAX_CHARS = 280


def main() -> int:
    # Gate: one line, 1-280 characters, not whitespace-only.
    if not 1 <= len(SENTENCE) <= MAX_CHARS or not SENTENCE.strip() or "\n" in SENTENCE:
        print("sentence must be 1-280 characters", file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(SENTENCE, encoding="utf-8")
    written = output_path.read_text(encoding="utf-8")
    if written != SENTENCE:
        print("output differs from sentence", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
