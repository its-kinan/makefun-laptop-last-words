#!/usr/bin/env python3
"""Write the funniest last words of a laptop dying at 1% battery.

Deterministic: writes one fixed line, no network, no clock, no randomness.
Output directory follows the make.fun env chain: MAKEFUN_OUTPUT_DIR,
then OUTPUT_DIR, then /output.
"""

import os

LINE = "1%... and I spent it all on this sentence. Worth it."


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
