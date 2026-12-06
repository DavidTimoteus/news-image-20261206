"""Regenerate the news-image-20261206 entry image.

The front page is a finished 1024x1024 PNG drawn by build_news_image.py
("The world in one day - 6 December 2026", 30 stories). This entrypoint
draws nothing and touches no network. It verifies the finished image
against its known hashes and copies it to the directory the grader
reads, so every run emits identical bytes.

Standard library only.
"""

import hashlib
import os
import sys

ENTRY = "entry.png"

EXPECTED_SHA256 = "01fabaae4baf49ee2051a0ca1d8e11f6261516e96fa9078382dd8dc3a31ca7cb"
EXPECTED_MD5 = "21276d063f944488c48ea25dd7f605f5"
EXPECTED_BYTES = 196983


def digests(path):
    """Return (sha256, md5) hex digests of a file in a single pass."""
    sha = hashlib.sha256()
    md5 = hashlib.md5()
    with open(path, "rb") as handle:
        while True:
            block = handle.read(1 << 20)
            if not block:
                break
            sha.update(block)
            md5.update(block)
    return sha.hexdigest(), md5.hexdigest()


def verified_source():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, ENTRY)
    if not os.path.isfile(source):
        raise RuntimeError(f"missing source image: {source}")
    size = os.path.getsize(source)
    if size != EXPECTED_BYTES:
        raise RuntimeError(
            f"entry.png is {size} bytes, expected {EXPECTED_BYTES}"
        )
    sha256, _ = digests(source)
    if sha256 != EXPECTED_SHA256:
        raise RuntimeError("entry.png sha256 mismatch: refusing to emit")
    return source


def run():
    source = verified_source()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, ENTRY)
    with open(source, "rb") as src:
        data = src.read()
    with open(target, "wb") as dst:
        dst.write(data)
    _, md5 = digests(target)
    if md5 != EXPECTED_MD5:
        raise RuntimeError("output md5 mismatch after write")
    print(f"entry.png ready: {len(data)} bytes at {target}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
