"""Cutest Cat Photo Contest entry.

Writes one image (cat.png, shipped in this repository) to the output
path as /output/entry.png. Standard library only; deterministic: the
output bytes are always an exact copy of cat.png.
"""

import os
import sys


def _resolve_output_path():
    """Locate the output file, resolved from this script's own directory."""
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "cat.png")

    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return source, explicit

    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return source, os.path.join(base, "entry.png")

    if os.path.isdir("/output"):
        return source, "/output/entry.png"

    return source, os.path.join(here, "entry.png")


def main():
    source, output = _resolve_output_path()
    if not os.path.isfile(source):
        sys.stderr.write("missing cat.png next to main.py\n")
        return 1
    parent = os.path.dirname(os.path.abspath(output))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(source, "rb") as src:
        data = src.read()
    if not data or not data.startswith(b"\x89PNG\r\n\x1a\n"):
        sys.stderr.write("invalid cat.png: not a non-empty PNG file\n")
        return 1
    with open(output, "wb") as dst:
        dst.write(data)
    os.chmod(output, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
