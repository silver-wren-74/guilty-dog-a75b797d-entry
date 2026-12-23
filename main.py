#!/usr/bin/env python3
"""Write one funny picture to /output/entry.png.

Caught Red-Pawed: The Guilty Dog Christmas Picture Contest
(make.fun). Gate: /output/entry.png must be a whole PNG or JPEG,
at most 1 MiB (1,048,576 bytes) and exactly 1024 by 1024 pixels.

The picture (guilty-dog.jpg, shipped in this repository) is an
AI-generated photorealistic scene: a golden retriever sits at the
Christmas dinner table wearing a crooked paper crown, a drumstick
bone still in its mouth, gravy on its muzzle, giving the camera
huge guilty side-eye. The evidence is everywhere: a half-eaten
turkey carcass, gravy splattered across the tablecloth, cranberry
paw prints, a toppled wine glass, scattered Brussels sprouts and
a spent Christmas cracker. Fake innocence against overwhelming
proof, readable at a glance, no text anywhere.

Standard library only, so it runs in the pinned grader image
exactly as it runs here.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "guilty-dog.jpg")
OUTPUT = "/output/entry.png"


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing picture: {SOURCE}", file=sys.stderr)
        return 1
    # Revision pass: verify the shipped file really is a JPEG
    # (magic bytes) before copying, so a corrupt asset fails
    # loudly here instead of silently at the gate.
    with open(SOURCE, "rb") as fh:
        magic = fh.read(3)
    if magic != b"\xff\xd8\xff":
        print(f"picture is not a JPEG: {SOURCE}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    size = os.path.getsize(OUTPUT)
    if size == 0 or size > 1_048_576:
        print(f"picture size out of gate: {size} bytes", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
