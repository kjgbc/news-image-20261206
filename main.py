"""Write the 6 December 2026 world-news front page to /output/entry.png.

The image is bundled with this repository (entry.png). This program only
copies it, byte for byte, after checking the PNG gate: valid PNG magic,
exactly 1024x1024 pixels, and at most 1 MiB. Standard library only, no
network, no randomness, no timestamps: two runs write identical bytes.
"""

import hashlib
import os
import struct
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
WIDTH = 1024
HEIGHT = 1024


def check_png(data):
    """Enforce the competition image gate; raise ValueError on failure."""
    if len(data) > MAX_BYTES:
        raise ValueError("image exceeds 1 MiB: %d bytes" % len(data))
    if data[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file (bad magic bytes)")
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise ValueError("missing PNG IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (WIDTH, HEIGHT):
        raise ValueError("wrong size: %dx%d, expected 1024x1024"
                         % (width, height))


def main():
    with open(SOURCE, "rb") as fh:
        data = fh.read()
    check_png(data)
    os.makedirs(DEST_DIR, exist_ok=True)
    with open(DEST, "wb") as fh:
        fh.write(data)
    # Verify what landed on disk is exactly the bundled image.
    with open(DEST, "rb") as fh:
        written = fh.read()
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(data).hexdigest():
        raise ValueError("written file differs from bundled image")
    print("wrote %s (%d bytes, 1024x1024 PNG)" % (DEST, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
