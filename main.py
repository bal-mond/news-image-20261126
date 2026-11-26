#!/usr/bin/env python3
"""Entrypoint: copy the pre-rendered 26 November 2026 news poster.

Standard library only. The poster is drawn ahead of time by
render_poster.py (Pillow, local only) and shipped as entry.png; this
program just copies it into MAKEFUN_OUTPUT_DIR (or /output) and
verifies the copy, so the grader never needs Pillow.
"""
import hashlib
import os
import shutil
import struct
import sys

EXPECTED_SHA256 = "32e554beaceb80ccd8e7320ce0289f0e0b8349c653550ef68e9a0e7a984013f2"
EXPECTED_SIZE = 215469
MAX_BYTES = 1048576


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    # Verify the shipped file before copying, so a damaged repo file
    # fails fast instead of producing a bad output.
    with open(src, "rb") as f:
        shipped = f.read()
    if hashlib.sha256(shipped).hexdigest() != EXPECTED_SHA256:
        print("shipped entry.png sha256 mismatch", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)

    with open(dst, "rb") as f:
        data = f.read()
    if len(data) > MAX_BYTES:
        print("entry.png too large: %d bytes" % len(data), file=sys.stderr)
        return 1
    if len(data) != EXPECTED_SIZE:
        print("entry.png size mismatch: got %d, expected %d"
              % (len(data), EXPECTED_SIZE), file=sys.stderr)
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("entry.png sha256 mismatch", file=sys.stderr)
        return 1
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        print("entry.png dimensions %dx%d, expected 1024x1024"
              % (width, height), file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, sha256 %s)"
          % (dst, len(data), hashlib.sha256(data).hexdigest()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
