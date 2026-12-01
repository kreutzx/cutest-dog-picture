"""Entry for the Cutest Dog Picture Showdown bounty.

The entry image is pre-rendered and committed as entry.png:
a golden retriever puppy in a flower crown in a wildflower
meadow. This program copies it byte-exact to the output dir.
"""

import os
import shutil

ENTRY_IMAGE = "entry.png"


def write_entry() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), ENTRY_IMAGE)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    return dst


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
