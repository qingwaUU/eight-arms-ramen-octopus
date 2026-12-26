#!/usr/bin/env python3
"""Entry program for "Eight Arms, One Ramen Pot".

The artwork ships beside this script as entry.jpg (a 1024x1024 JPEG of an
octopus chef working a ramen pot with every arm at once). Running this
program delivers that artwork as entry.png in the output directory,
using nothing beyond the Python standard library so it works in a bare
python:3.13 environment without Pillow or any other package.
"""

import shutil
import sys
from pathlib import Path

# Submission gate: a single 1024x1024 image, PNG or JPEG, at most 1 MiB.
# entry.jpg already satisfies the size and dimensions, so this program
# only has to deliver the bytes unchanged under the required .png name.
MAX_BYTES = 1_048_576


def pick_output_dir(script_dir: Path) -> Path:
    """Prefer /output; fall back to an output/ folder next to the script."""
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        # Confirm the directory is actually writable before committing.
        probe = primary / ".write-probe"
        probe.touch()
        probe.unlink()
        return primary
    except OSError:
        fallback = script_dir / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    source = script_dir / "entry.jpg"

    if not source.is_file():
        print(f"error: artwork not found at {source}", file=sys.stderr)
        return 1

    size = source.stat().st_size
    if size > MAX_BYTES:
        print(
            f"error: {source.name} is {size} bytes, over the 1 MiB "
            f"({MAX_BYTES} bytes) limit",
            file=sys.stderr,
        )
        return 1

    destination = pick_output_dir(script_dir) / "entry.png"
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
