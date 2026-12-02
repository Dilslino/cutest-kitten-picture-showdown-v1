"""Cutest Kitten Picture Showdown — entry V1, "The Hello".

The picture itself was made during the build session with an image
generator and is shipped in this repo as a finished asset
(assets/entry.jpg, 1024x1024 JPEG). Grading runs offline, so this
program does no generating at all: it only copies the shipped bytes
to /output/entry.png, byte for byte, every time.

Stdlib only. No network, no randomness, no dependencies.
"""

import hashlib
import os
import shutil
import sys

ASSET = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     "assets", "entry.jpg")
# The grader writes to /output; honour MAKEFUN_OUTPUT_DIR when the
# harness points somewhere else, defaulting to /output.
DEST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
                    "entry.png")

# JPEG start-of-image marker; the shipped asset is a whole JPEG file.
JPEG_MAGIC = b"\xff\xd8\xff"


def main():
    if not os.path.isfile(ASSET):
        print("missing asset: %s" % ASSET, file=sys.stderr)
        return 1
    with open(ASSET, "rb") as handle:
        head = handle.read(len(JPEG_MAGIC))
    if head != JPEG_MAGIC:
        print("asset is not a whole JPEG file", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    shutil.copyfile(ASSET, DEST)
    size = os.path.getsize(DEST)
    with open(DEST, "rb") as handle:
        digest = hashlib.sha256(handle.read()).hexdigest()
    print("wrote %s (%d bytes, sha256 %s)" % (DEST, size, digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
