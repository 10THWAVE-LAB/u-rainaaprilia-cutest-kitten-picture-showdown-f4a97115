#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — make.fun entry.

Writes the AI-generated kitten picture shipped with this repository
(kitten.png: a tiny cream-and-light-orange kitten with big dark eyes in
a small cardboard box decorated with gold stars, paws on the box edge,
soft warm light) to /output/entry.png.

No network, no files outside the repository: the picture is read from
the same directory as this script and copied byte-for-byte, then the
output is verified (PNG signature, dimensions, size cap, byte-identical
to the shipped picture) before the program reports success.
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

MAX_BYTES = 1_048_576  # the gate's 1 MiB cap
MAX_SIDE = 1024  # the gate's 1024 px cap
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def _png_dimensions(data: bytes) -> tuple[int, int]:
    """Return (width, height) from a PNG's IHDR chunk."""
    if len(data) < 33 or data[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG file")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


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

    shipped = source.read_bytes()
    written = output_path.read_bytes()
    if hashlib.sha256(shipped).hexdigest() != hashlib.sha256(written).hexdigest():
        print("output does not match the shipped picture", file=sys.stderr)
        return 1
    if len(written) > MAX_BYTES:
        print(f"output is {len(written)} bytes, over the 1 MiB cap", file=sys.stderr)
        return 1
    width, height = _png_dimensions(written)
    if width > MAX_SIDE or height > MAX_SIDE:
        print(f"output is {width}x{height}, over the 1024 px cap", file=sys.stderr)
        return 1

    print(f"Wrote {output_path} ({len(written)} bytes, {width}x{height} PNG, verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
