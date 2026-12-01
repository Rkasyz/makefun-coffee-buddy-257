#!/usr/bin/env python3
"""Tiny Robot Coffee Buddy Art Jam entrypoint (Python 3, standard library only).

Copies the entry image, entry.png beside this file, to
/output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png).

The copy is written directly with open(..., "wb"): no temporary file is
ever created inside the output directory, so the output folder holds
exactly one file. The bytes are validated before writing (PNG magic,
dimensions exactly 1024x1024, at most 1 MiB, a PNG must also carry a
complete IEND trailer) and verified after writing by SHA-256.
"""

import hashlib
import os
import struct
import sys

MAX_BYTES = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
# A whole PNG ends with the 12-byte IEND chunk: zero length, type IEND,
# CRC 0xAE426082. Anything after it would mean the file is not one image.
PNG_IEND = b"\x00\x00\x00\x00IEND\xaeB`\x82"
EXPECTED_SHA256 = (
    "a8034039f79fe7e4a3adbfc081e3126dccf1790444db73fe521c23891e6a7911"
)


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    try:
        with open(source, "rb") as handle:
            data = handle.read()
    except OSError as exc:
        return fail("cannot read entry.png beside main.py: %s" % exc)

    if len(data) > MAX_BYTES:
        return fail("entry.png is %d bytes, over the 1 MiB limit" % len(data))
    if not data.startswith(PNG_MAGIC):
        return fail("entry.png does not start with the PNG magic bytes")
    if len(data) < 8 + 25 + 12 or not data.endswith(PNG_IEND):
        return fail("entry.png is truncated or lacks a complete IEND trailer")
    if data[12:16] != b"IHDR":
        return fail("entry.png first chunk is not IHDR")
    width, height = struct.unpack(">II", data[16:24])
    if width != MAX_WIDTH or height != MAX_HEIGHT:
        return fail("entry.png is %dx%d, expected 1024x1024" % (width, height))
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        return fail("entry.png sha256 does not match the expected value")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        return fail("cannot create output directory %s: %s" % (out_dir, exc))
    dest = os.path.join(out_dir, "entry.png")
    try:
        with open(dest, "wb") as handle:
            handle.write(data)
    except OSError as exc:
        return fail("cannot write %s: %s" % (dest, exc))

    try:
        with open(dest, "rb") as handle:
            written = handle.read()
    except OSError as exc:
        return fail("cannot read back %s: %s" % (dest, exc))
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        return fail("written entry.png failed its SHA-256 check")

    print("wrote " + dest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
