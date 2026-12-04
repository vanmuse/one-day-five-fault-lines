#!/usr/bin/env python3
"""One Day, Five Fault Lines - 4 December 2026 world news in one image.

The entry program (Python 3.13, standard library only). The front page
is entry.png beside this file, drawn fresh in-session by
draw_frontpage.py; this program verifies it against the gate limits and
copies it to /output/entry.png. It performs no I/O that depends on time,
randomness, or the network, so two runs write byte-identical output.
"""

import hashlib
import os
import shutil
import struct
import sys
import zlib

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def png_size(path):
    """(width, height) of a PNG from its header, or None if not a PNG."""
    try:
        with open(path, "rb") as f:
            head = f.read(33)
    except OSError as exc:
        print(f"main.py: cannot read entry.png: {exc}", file=sys.stderr)
        return None
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def png_chunks_ok(path):
    """Walk every PNG chunk, checking lengths, CRCs and a final IEND."""
    try:
        data = open(path, "rb").read()
    except OSError as exc:
        return [f"cannot read entry.png: {exc}"]
    problems = []
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return ["not a PNG (bad magic)"]
    pos = 8
    seen_iend = False
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        end = pos + 12 + length
        if end > len(data):
            problems.append(f"chunk {ctype.decode('latin1')} is truncated")
            break
        crc_stored = struct.unpack(">I", data[end - 4:end])[0]
        crc_actual = zlib.crc32(ctype + data[pos + 8:end - 4]) & 0xFFFFFFFF
        if crc_actual != crc_stored:
            problems.append(
                f"chunk {ctype.decode('latin1')} has a bad CRC")
        pos = end
        if ctype == b"IEND":
            seen_iend = True
            break
    if not seen_iend:
        problems.append("no IEND chunk (truncated file)")
    elif pos != len(data):
        problems.append("trailing bytes after IEND")
    return problems


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dst = os.path.join(out_dir, "entry.png")

    size = png_size(src)
    if size is None:
        print("main.py: entry.png is not a PNG", file=sys.stderr)
        return 1
    width, height = size
    nbytes = os.path.getsize(src)
    problems = png_chunks_ok(src)
    if nbytes > MAX_BYTES:
        problems.append(f"entry.png is {nbytes} bytes (max {MAX_BYTES})")
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        problems.append(f"entry.png is {width}x{height} (max 1024x1024)")
    if problems:
        for p in problems:
            print("main.py: gate refuses it:", p, file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    src_digest = sha256_file(src)
    dst_digest = sha256_file(dst)
    if src_digest != dst_digest:
        print("main.py: copy mismatch: source and output differ",
              file=sys.stderr)
        return 1
    print(f"main.py: copied entry.png ({nbytes} bytes, {width}x{height})"
          f" -> {dst}")
    print(f"main.py: sha256 {dst_digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
