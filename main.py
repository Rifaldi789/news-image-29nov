#!/usr/bin/env python3
"""THE WORLD IN ONE DAY — news-image-20261129.

Standard library only: nothing is installed before this runs, so the
program only copies the repository's finished entry.png to the output
directory. The image itself was drawn beforehand and is held in the repo.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
