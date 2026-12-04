#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261204.

Copies the bundled image (image.png, beside this file) to
/output/entry.png. No network access. The output bytes are identical
on every run because the source image never changes.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
DESTINATION = Path("/output/entry.png")


def find_source() -> Path:
    beside = HERE / "image.png"
    if beside.is_file():
        return beside
    return Path.cwd() / "image.png"


def main() -> None:
    """Copy the bundled image to the entry output path."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(find_source(), DESTINATION)


if __name__ == "__main__":
    main()
