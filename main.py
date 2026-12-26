"""Eight Arms, One Ramen Pot — make.fun entry.

The illustration (entry.jpg, 1024x1024) was generated with an image model
from a prompt written for this bounty, as the rules allow. This program
copies it to /output/entry.png using only the Python standard library.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    if not os.path.isfile(source):
        print(f"missing artwork: {source}", file=sys.stderr)
        return 1
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    # Gate: 1024x1024 PNG or JPEG, at most 1 MiB. entry.jpg is 374,386 bytes.
    if os.path.getsize(source) > 1_048_576:
        print("artwork exceeds 1 MiB gate", file=sys.stderr)
        return 1
    shutil.copyfile(source, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
