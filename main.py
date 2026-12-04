#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261204.

Copies the bundled image (image.png, beside this file) to
/output/entry.png. No network access. The output bytes are identical
on every run because the source image never changes.
"""
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "image.png"
    if not source.is_file():
        source = Path.cwd() / "image.png"
    destination = Path("/output/entry.png")
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
