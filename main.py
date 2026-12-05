#!/usr/bin/env python3
"""Sum up 5 December 2026's world news in one image.

Entry for make.fun bounty "news-image-20261205".

The program is deliberately deterministic and offline: it copies the
pre-made image ``entry.png`` (in this repository's root) to
``/output/entry.png``. It uses only the Python standard library, makes
no network requests, and writes no timestamps or random data into the
output file, so running it twice produces byte-identical output.

Usage:
    python3 main.py                 # writes /output/entry.png
    python3 main.py <output-path>   # writes to <output-path> instead
                                    # (handy for local testing only;
                                    # the bounty runner uses the default)
"""

import hashlib
import shutil
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
DEFAULT_DEST = Path("/output/entry.png")
# PNG file signature: a copied file that does not start with these
# 8 bytes is not the image this entry is meant to publish.
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main(argv):
    dest = Path(argv[1]) if len(argv) > 1 else DEFAULT_DEST
    if not SOURCE.is_file():
        print(f"error: source image missing: {SOURCE}", file=sys.stderr)
        return 1
    source_bytes = SOURCE.read_bytes()
    if not source_bytes.startswith(PNG_SIGNATURE):
        print("error: source image is not a PNG file", file=sys.stderr)
        return 1
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, dest)
    written_bytes = dest.read_bytes()
    if written_bytes != source_bytes:
        print("error: output does not match source image", file=sys.stderr)
        return 1
    digest = hashlib.sha256(written_bytes).hexdigest()
    print(f"Wrote {dest} ({dest.stat().st_size} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
