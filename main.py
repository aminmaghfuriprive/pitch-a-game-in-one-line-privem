"""Pitch a Game in One Line — entry program (make.fun program/v1).

Writes the one-line game pitch to /output/entry.txt.

The pitch is a fixed string, 118 characters (gate: 1-140), written with no
trailing newline so the file is exactly the pitch. No randomness, no clock,
no network: the two grading runs write identical bytes.
"""

import os

PITCH = (
    "FORECAST: you're the weatherman whose words come true — say 'rain' "
    "and it rains; say it too often and the town drowns."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
