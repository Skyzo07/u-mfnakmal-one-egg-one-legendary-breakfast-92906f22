"""One Egg, One Legendary Breakfast — entry program.

Copies the shipped breakfast photograph (entry.png, 1024x1024 JPEG bytes)
to the output directory as entry.png. Pure stdlib, no network, deterministic:
the same bytes are written on every run.
"""

import os
import shutil
import sys

ASSET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# The sealed gate: /output/entry.png must be at most 1 MiB. Fail loudly here
# rather than shipping an entry the gate would refuse.
MAX_BYTES = 1_048_576


def main() -> int:
    if not os.path.isfile(ASSET):
        print(f"missing asset: {ASSET}", file=sys.stderr)
        return 1
    size = os.path.getsize(ASSET)
    if size == 0 or size > MAX_BYTES:
        print(f"asset {ASSET} is {size} bytes, outside the 1..{MAX_BYTES} range",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(ASSET, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
