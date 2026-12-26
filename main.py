#!/usr/bin/env python3
"""Wordless Standoff: Robot Vacuum vs. One Stubborn Sock.

Writes the entry picture to /output/entry.png. The picture is an
AI-generated editorial cartoon (see CANDIDATES.md for the candidate
concepts, the two generated variants, and the revision pass): a round
robot vacuum wearing a tiny cowboy hat and a blank sheriff star,
side brush raised and trembling, lunging across a living room rug at
one lone striped sock standing upright in a red bandana mask, leaning
back in contempt with its toe tapping, a lint tumbleweed rolling
between them. No text anywhere in the image.
"""

import os
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
MAX_BYTES = 1_048_576  # the gate: at most 1 MiB, 1024 by 1024


def main() -> None:
    data = SOURCE.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    assert len(data) <= MAX_BYTES, f"entry.png is {len(data)} bytes, over the gate"
    width, height = struct.unpack(">II", data[16:24])  # PNG IHDR
    assert (width, height) == (1024, 1024), f"entry.png is {width}x{height}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    os.chmod(target, 0o644)
    print(f"wrote {target} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
