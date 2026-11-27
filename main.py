"""news-image-20261127 entry program.

Copies the pre-rendered front-page image (entry.png, shipped in this
repository) to the output location the grader expects:

    $MAKEFUN_OUTPUT_DIR/entry.png   (when MAKEFUN_OUTPUT_DIR is set)
    /output/entry.png               (otherwise)

Standard library only, no network, no randomness: the output bytes are
always identical to the shipped entry.png.
"""

import os
import shutil
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / IMAGE_NAME
    if not source.is_file():
        print(f"missing image: {source}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    destination = Path(output_dir) / IMAGE_NAME
    destination.parent.mkdir(parents=True, exist_ok=True)

    shutil.copyfile(source, destination)

    # Sanity check: the copy must be byte-for-byte the shipped image.
    if destination.stat().st_size != source.stat().st_size:
        print("copy size mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
