"""Write the Wisp Open golf card to /output/entry.png.

The card image ships beside this program; the program copies
it out byte for byte after checking the competition gate:
a whole PNG, 1024 by 1024, at most 1 MiB. The copy is made
writable (0644) because the repository mounts read-only and
a copied mode would otherwise stay read-only in /output.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
                   "entry.png")
MAX_BYTES = 1_048_576


def png_size(path):
    with open(path, "rb") as fh:
        head = fh.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        raise ValueError(f"entry.png is {size} bytes, over 1 MiB")
    if png_size(SRC) != (1024, 1024):
        raise ValueError("entry.png is not 1024 by 1024")
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    os.chmod(DST, 0o644)
    print(f"wrote {DST} ({size} bytes)")


if __name__ == "__main__":
    main()
