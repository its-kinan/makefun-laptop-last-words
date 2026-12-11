#!/usr/bin/env python3
"""Write the funniest last words of a dying laptop to entry.txt.

Deterministic: the line is a fixed constant, no network, no clock,
no randomness. The output directory honours the env chain
MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then /output.
"""

import os

LINE = "I stayed at 1% for an hour. I lied. I always lie. Goodbye."


def output_dir() -> str:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main() -> None:
    # Gate-check the line before writing: 1-120 chars, not blank.
    if not 1 <= len(LINE) <= 120 or not LINE.strip():
        raise SystemExit("line fails the 1-120 character gate")
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
