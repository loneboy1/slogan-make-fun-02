#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes a single catchy slogan for make.fun to
$MAKEFUN_OUTPUT_DIR/entry.txt (default: output/entry.txt).
Deterministic: always writes the exact same line.
"""

import os

SLOGAN = "Make fun. Make bank."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SLOGAN)


if __name__ == "__main__":
    main()
