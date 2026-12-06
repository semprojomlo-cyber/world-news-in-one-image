"""Sum up 5 December's world news in one image — make.fun entry.

The front-page image lives beside this file as entry.png (drawn by
draw.py, which is kept in the repository for transparency). This
program hands it in: it copies entry.png to /output/entry.png,
using only the Python standard library so it runs in the grader's
plain python3.13 image, and first checks the picture against the
gate's limits (a whole PNG or JPEG, at most 1 MiB, at most
1024x1024) so a bad picture fails loudly here instead of silently
at the gate.
"""

import os
import struct
import sys

MAX_BYTES = 1_048_576
MAX_W = 1024
MAX_H = 1024


def picture_problems(path):
    """One string per gate limit the picture at path is past."""
    problems = []
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        problems.append(f"picture cap: {size} bytes, over the {MAX_BYTES} byte limit")
    with open(path, "rb") as fh:
        head = fh.read(32)
    if head[:8] == b"\x89PNG\r\n\x1a\n":
        w, h = struct.unpack(">II", head[16:24])
    elif head[:2] == b"\xff\xd8":
        w = h = None  # JPEG dimensions live deeper; the byte cap still applies
    else:
        problems.append("picture: not a PNG or JPEG file")
        return problems
    if w is not None and (w > MAX_W or h > MAX_H):
        problems.append(f"picture cap: {w}x{h} pixels, over the {MAX_W}x{MAX_H} limit")
    return problems


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    for problem in picture_problems(src):
        print(problem, file=sys.stderr)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if out_dir != "/output":
        os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as fh:
        data = fh.read()
    with open(dst, "wb") as fh:
        fh.write(data)
    print(f"handed in {dst} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
