#!/usr/bin/env python3
"""Deadpan forecast for a city that does not exist.

Writes exactly one line (at most 160 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

FORECAST = (
    "In Varn Hollow, expect a high of 63 and light rain of pocket change, "
    "with a 40 percent chance the mayor's umbrella inverts before noon, "
    "as it did last Tuesday."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    line = FORECAST
    assert 1 <= len(line) <= 160, f"line is {len(line)} characters"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
