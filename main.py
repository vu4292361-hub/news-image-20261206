#!/usr/bin/env python3
"""Entry point for the make.fun news-image bounty (6 December 2026).

Copies the pre-rendered front-page image (entry.png, sitting next to
this file) to $OUTPUT_DIR/entry.png (default /output). Stdlib only:
no third-party imports, no network, no fonts, no image work at run
time. The image itself is produced by generate_frontpage.py, which
lives in this repository as the documented generator.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    if not os.path.isfile(SRC):
        print("error: entry.png not found next to main.py", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
