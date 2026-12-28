"""Make the buttons and lamps of the panel Affairs of State (tools/own_feet.py) in Blender, with the brass and the light of the gauge.

Usage:  python tools/make_keys.py [--blender COMMAND]        (needs Blender 5 and Pillow, like tools/make_gauge.py)

Writes assets/gui/key.tga (a button), key_run.tga (one whose work is under way), lamp_on.tga and lamp_off.tga. The game greys a locked button itself."""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT  # noqa: E402
from make_thumbnail import blender  # noqa: E402
from PIL import Image, ImageFilter  # noqa: E402

WORK = Path.home() / ".cache" / "divided-states" / "key-render"
SIZES = {"key": (114, 24), "key_run": (114, 24), "key_small": (84, 24), "key_small_run": (84, 24), "lamp_on": (16, 16), "lamp_off": (16, 16)}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--blender", help="the command that starts Blender")
    args = ap.parse_args()
    WORK.mkdir(parents=True, exist_ok=True)
    run = subprocess.run([*blender(args.blender), "-b", "--factory-startup", "--python-exit-code", "1", "--python",
                          str(ROOT / "tools" / "gauge" / "scene.py"), "--", str(WORK), "320", "64", "keys"], capture_output=True, text=True)
    if run.returncode:
        raise SystemExit(f"scene.py failed:\n{(run.stdout + run.stderr)[-3000:]}")
    for name, size in SIZES.items():
        img = Image.open(WORK / f"{name}.png").convert("RGBA").resize(size, Image.LANCZOS)
        alpha = img.getchannel("A")
        img = img.convert("RGB").filter(ImageFilter.UnsharpMask(.6, 60, 0))
        img.putalpha(alpha)
        img.save(ROOT / "assets" / "gui" / f"{name}.tga")


if __name__ == "__main__":
    main()
