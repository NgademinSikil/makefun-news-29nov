#!/usr/bin/env python3
"""Copy entry.png to the make.fun output directory (stdlib only).

Reads entry.png next to this script, validates its PNG structure
(signature, IHDR 1024x1024, IEND present), then writes the exact bytes
to entry.png under MAKEFUN_OUTPUT_DIR (or /output).
"""
import hashlib
import os
import struct
import sys

EXPECTED_SHA256 = "949d054684d1babca5558df1759734491e7fdb92a0c4a65cb87c9f01b56c9bf2"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fail(message):
    sys.stderr.write("error: %s\n" % message)
    sys.exit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    try:
        with open(src, "rb") as f:
            data = f.read()
    except OSError as exc:
        fail("cannot read entry.png: %s" % exc)

    if len(data) < 8 or data[:8] != PNG_SIGNATURE:
        fail("entry.png: bad PNG signature")
    if len(data) < 33:
        fail("entry.png: file too short for IHDR")
    ihdr_len, ihdr_type = struct.unpack(">I4s", data[8:16])
    if ihdr_type != b"IHDR" or ihdr_len != 13:
        fail("entry.png: missing or malformed IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        fail("entry.png: expected 1024x1024, got %dx%d" % (width, height))
    # IEND chunk is 12 bytes: length 0, type 'IEND', CRC.
    if len(data) < 12 or data[-12:-8] != b"\x00\x00\x00\x00" or data[-8:-4] != b"IEND":
        fail("entry.png: missing IEND chunk")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        fail("entry.png: sha256 mismatch with expected source image")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        fail("cannot create output dir %s: %s" % (out_dir, exc))
    out_path = os.path.join(out_dir, "entry.png")
    try:
        with open(out_path, "wb") as f:
            f.write(data)
    except OSError as exc:
        fail("cannot write %s: %s" % (out_path, exc))

    # Output-integrity guard: re-read the written file and compare sha256
    # to the source bytes before exiting successfully.
    try:
        with open(out_path, "rb") as f:
            written = f.read()
    except OSError as exc:
        fail("cannot re-read written output %s: %s" % (out_path, exc))
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        fail("output integrity check failed: written entry.png sha256 mismatch")
    if written != data:
        fail("output integrity check failed: written entry.png bytes differ")

    print("wrote %s (%d bytes, sha256 %s)" % (out_path, len(data), EXPECTED_SHA256))


if __name__ == "__main__":
    main()
