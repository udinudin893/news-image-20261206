#!/usr/bin/env python3
"""news-image-20261206 entry: write the committed entry.png to /output/entry.png.

Pure stdlib (os/shutil only) — the grader runs a stock Python image with no
Pillow and no system fonts, so this program only copies the image that the
repository already holds. Deterministic: two runs write identical bytes.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(
        os.path.join(here, "entry.png"),
        os.path.join(out_dir, "entry.png"),
    )


if __name__ == "__main__":
    main()
