#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — make.fun entry.

Writes the AI-generated kitten picture shipped with this repository
(kitten.png: a tiny cream-and-light-orange kitten with big dark eyes in
a small cardboard box decorated with gold stars, paws on the box edge,
soft warm light) to /output/entry.png.

No network, no files outside the repository: the picture is read from
the same directory as this script and copied byte-for-byte.
"""

import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "kitten.png"
    output_dir = Path("/output")
    output_path = output_dir / "entry.png"

    if not source.is_file():
        print(f"kitten.png not found next to main.py: {source}", file=sys.stderr)
        return 1

    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_path)

    size = output_path.stat().st_size
    print(f"Wrote {output_path} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
