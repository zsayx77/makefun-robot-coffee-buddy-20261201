"""Tiny Robot Coffee Buddy Art Jam entry.

Copies the pre-rendered artwork (entry.png, shipped in this repo) to
/output/entry.png and validates it first: the artwork must be a square
PNG of at most 1024x1024 pixels and at most 1 MiB.

Standard library only: the grader runs `python3 -P -s /bot/main.py`
from cwd `/` with no Pillow installed, so the image is rendered locally
beforehand and shipped as a file. The PNG header is parsed with the
stdlib `struct` module instead of Pillow.
"""
import os
import shutil
import struct

_HERE = os.path.dirname(os.path.abspath(__file__))
_MAX_SIDE = 1024
_MAX_BYTES = 1024 * 1024
_OUTPUT = "/output/entry.png"


def read_png_dimensions(path):
    """Return (width, height) from a PNG file's IHDR chunk.

    Raises ValueError if the file is not a PNG or has no IHDR chunk.
    """
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file: %s" % path)
    # IHDR: 4-byte length, 4-byte type, then width/height as big-endian u32.
    length, chunk_type = struct.unpack(">I4s", header[8:16])
    if chunk_type != b"IHDR" or length != 13:
        raise ValueError("missing IHDR chunk: %s" % path)
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def validate_artwork(path):
    """Check the artwork is a square PNG within the size limits."""
    size = os.path.getsize(path)
    if size > _MAX_BYTES:
        raise ValueError("entry.png is %d bytes, over the 1 MiB limit" % size)
    width, height = read_png_dimensions(path)
    if width != height:
        raise ValueError("entry.png is %dx%d, must be square" % (width, height))
    if width > _MAX_SIDE or width == 0:
        raise ValueError("entry.png side %d, must be 1..%d" % (width, _MAX_SIDE))
    return width, size


def copy_entry(source, destination):
    """Copy the validated artwork to the grader output path."""
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    shutil.copyfile(source, destination)
    return destination


def main():
    source = os.path.join(_HERE, "entry.png")
    width, size = validate_artwork(source)
    copy_entry(source, _OUTPUT)
    print("wrote %s (%dx%d PNG, %d bytes)" % (_OUTPUT, width, width, size))


if __name__ == "__main__":
    main()
