#!/usr/bin/env python3
"""Write the corgi-astronaut ramen picture to /output/entry.png.

The artwork is one original square PNG shipped beside this program:
a cheerful corgi in a tiny spacesuit, slurping a noodle that has
escaped its cup and looped around its helmet in zero gravity,
beside a big station window overlooking Earth.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
MAX_BYTES = 1_048_576  # the gate's 1 MiB cap


def output_path() -> Path:
    # The harness mounts /output; fall back to a local folder so the
    # program can also be smoke-tested on a plain checkout.
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.png"
    if Path("/output").is_dir():
        return Path("/output/entry.png")
    return HERE / "output" / "entry.png"


def main() -> int:
    data = SOURCE.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(f"entry.png is {len(data)} bytes, over the 1 MiB gate cap", file=sys.stderr)
        return 1
    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    # Copy byte-for-byte: the shipped PNG is already sized under the
    # gate caps (832x832, under 1 MiB), so no re-encode is needed
    # and the judged image is exactly the artwork we verified.
    shutil.copyfile(SOURCE, dest)
    print(f"wrote {dest} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
