#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard.

Writes the bundled 1024x1024 picture (an orange tabby caught on the
keyboard, paw on the keys, gibberish glowing on the monitor) to
entry.png in the output directory.
"""
import os
import shutil
from pathlib import Path


def main() -> None:
    # Gate: one whole 1024x1024 picture, at most 1 MiB.
    source = Path(__file__).with_name("picture.jpg")
    size = source.stat().st_size
    assert 0 < size <= 1048576, size
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out / "entry.png")


if __name__ == "__main__":
    main()
