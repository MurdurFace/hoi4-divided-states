"""Make the Workshop's picture of the states: the thumbnail's wooden map in widescreen, each piece printed with its flag.

Usage:  python tools/make_states_image.py [--samples N] [--width N] [--out FILE.jpg]

Needs what tools/make_thumbnail.py needs, and its work folder, so run that once first (again when a border or flag changes).
Writes assets/workshop/map_states.jpg (1920x1080). The scene is tools/thumbnail/wide.py.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT  # noqa: E402
from make_thumbnail import STEPS, WORK, blender  # noqa: E402

from PIL import Image, ImageFilter  # noqa: E402

TITLE = "EVERY STATE A NATION"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--samples", type=int, default=96)
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--out", type=Path, default=ROOT / "assets" / "workshop" / "map_states.jpg")
    args = ap.parse_args()
    render = WORK / "states_wide.png"
    run = subprocess.run([*blender(None), "-b", "--factory-startup", "--python-exit-code", "1", "--python", str(STEPS / "wide.py"), "--",
                          str(WORK), str(render), str(args.width), str(args.samples), TITLE], capture_output=True, text=True)
    if run.returncode:
        raise SystemExit((run.stdout + run.stderr)[-3000:])
    picture = Image.open(render).convert("RGB").filter(ImageFilter.UnsharpMask(.6, 45, 0))
    picture.save(args.out, quality=92, subsampling=0)
    print(args.out, picture.size, args.out.stat().st_size)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
