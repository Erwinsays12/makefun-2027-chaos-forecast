#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — entry program.

Writes a single forecast line (at most 140 characters) about how chaotic
the 2027 economic crisis will be, to /output/entry.txt.

The forecast is a fixed, deterministic line: one concrete, photographable
scene (a supermarket locking butter behind glass) plus one twist (the
security guard knows your name). No clock, network, randomness or input
is used, so every run writes byte-identical output.
"""

import os

FORECAST = (
    "In 2027, the supermarket locks the butter behind glass, "
    "and the security guard knows your name."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = FORECAST.strip()
    assert 1 <= len(text) <= 140, f"forecast is {len(text)} chars, must be 1-140"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write exactly the forecast line, no trailing newline, so the file
    # holds precisely the judged text (95 characters).
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Determinism self-check: re-read and confirm byte-identical output.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        assert f.read() == text, "output does not match the forecast"


if __name__ == "__main__":
    main()
