#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line -- the warning to send back to yourself moments
before that one trade -- to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (or
``/output/entry.txt`` when the variable is unset).

Python 3 standard library only. Deterministic, no network, no randomness.
"""

import argparse
import os
import sys

ENTRY = (
    "Put the phone down \u2014 that 2 a.m. 40x long with no stop-loss "
    "liquidates you before breakfast, and the dip you are chasing is "
    "not a dip."
)

MAX_CHARS = 280


def output_path() -> str:
    """Return the directory the entry file is written to."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(line: str) -> None:
    """Check the entry against the competition gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 280
    characters, not only white space, and exactly one line.
    Raises ValueError on any failure.
    """
    if not line:
        raise ValueError("entry is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if not line.strip():
        raise ValueError("entry is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the one-line entry to entry.txt."
    )
    parser.add_argument(
        "--output-dir",
        default=None,
        help="Directory to write entry.txt into "
        "(default: $MAKEFUN_OUTPUT_DIR or /output).",
    )
    args = parser.parse_args(argv)

    out_dir = args.output_dir or output_path()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"validation failed: {exc}", file=sys.stderr)
        return 1

    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read the file back and verify it holds exactly the intended line.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        print("verification failed: entry.txt does not match the entry",
              file=sys.stderr)
        return 1
    try:
        validate(written)
    except ValueError as exc:
        print(f"verification failed: {exc}", file=sys.stderr)
        return 1

    print(f"Wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
