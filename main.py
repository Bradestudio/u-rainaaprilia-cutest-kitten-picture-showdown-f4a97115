"""Cutest Kitten Picture Showdown -- entry program (stdlib only).

Writes one AI-generated kitten picture to /output/entry.png.
The picture (kitten.jpg, shipped in this repo) is a 1024x1024 JPEG,
175,842 bytes -- inside the gate caps (<= 1 MiB, <= 1024x1024).
No network, no secrets, no input files outside this repository.
"""

import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "kitten.jpg")
OUTPUT = "/output/entry.png"
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def jpeg_dimensions(data):
    """Return (width, height) of a JPEG by scanning for a SOF marker."""
    i = 2  # skip SOI (FFD8)
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        size = struct.unpack(">H", data[i + 2:i + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        i += 2 + size
    raise ValueError("no SOF marker found")


def main():
    with open(SOURCE, "rb") as f:
        data = f.read()
    if not (data[:2] == b"\xff\xd8" and data[-2:] == b"\xff\xd9"):
        raise ValueError("kitten.jpg is not a whole JPEG")
    if len(data) > MAX_BYTES:
        raise ValueError("image exceeds 1 MiB: %d bytes" % len(data))
    width, height = jpeg_dimensions(data)
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError("image exceeds 1024x1024: %dx%d" % (width, height))
    out_path = OUTPUT
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        probe = os.path.join(os.path.dirname(out_path), ".write-test")
        with open(probe, "wb") as f:
            f.write(b"")
        os.remove(probe)
    except OSError:
        # Local runs without a writable /output (grading always has one).
        out_path = os.path.join(HERE, "output", "entry.png")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(data)
    print("wrote %s (%dx%d, %d bytes)" % (out_path, width, height, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
