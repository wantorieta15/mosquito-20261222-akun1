#!/usr/bin/env python3
"""The Mosquito That Found You at 3 A.M.: One Line.

A single line, spoken by the mosquito, naming the time, a place in
the bedroom, and the exact bite spot -- in at most 100 characters.
The joke is a delivery receipt: the bite is "delivered" behind the
wardrobe at 3:04 a.m., and the sleeper's own double slap is the
signature confirming receipt.
"""

import os

# The locked entry: 99 characters, one line.
# - Time: 3:04 a.m.
# - Place in the bedroom: behind the wardrobe
# - Bite spot: left knuckle
# - Punchline: you signed by slapping yourself twice
# Reviser note: the delivery/knuckle premise casts the bite as a signed parcel, squeezed under the 100-character gate.
ENTRY = (
    "3:04 a.m., behind the wardrobe, left knuckle: delivery done. "
    "You signed by slapping yourself twice."
)


def output_path() -> str:
    """Return the entry.txt path inside the configured output dir."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    # Sanity checks on the gate before writing anything.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 100, f"entry is {len(ENTRY)} chars, over 100"

    path = output_path()
    # Write directly (no temp file / atomic replace) and make the
    # result world-readable so the grader can read it.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
