#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open entry.

Writes one forecast line (at most 140 characters) to /output/entry.txt.
The line is fixed and deterministic: the same bytes on every run.
"""

import os

FORECAST = (
    "By June 2027, eggs are $11 a dozen in Ohio, and a mother tells "
    "her kids the empty shelf is just 'a sale that hasn't started yet.'"
)


def main() -> None:
    # Guard the gate: the entry must be 1-140 characters, not only whitespace.
    if not 1 <= len(FORECAST) <= 140 or not FORECAST.strip():
        raise SystemExit("forecast line fails the 1-140 character gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()
