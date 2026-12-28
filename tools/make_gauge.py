"""Make the brass gauge of the decision panels (tools/panels.py): the body, and a strip with the needle at 51 readings.

Usage:  python tools/make_gauge.py [--blender COMMAND] [--blend FILE.blend]

Needs Blender 5 and Pillow, like tools/make_thumbnail.py. tools/gauge/scene.py builds and renders it at a larger size; here
the needle gets its shadow and both are brought down to the size of the panel. Writes assets/gui/gauge_body.tga and
assets/gui/gauge_needle.tga, which the generator copies into the mod."""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT  # noqa: E402
from make_thumbnail import FONTS, blender  # noqa: E402
from PIL import Image, ImageFilter  # noqa: E402

WORK = Path.home() / ".cache" / "divided-states" / "gauge-render"
OUT = ROOT / "assets" / "gui"
SIZE = 158, 98                                  # in the panel; panels.py knows the same numbers
FRAMES = 51
BODIES = "body", "body_columbus"                # Washington's face and Columbus's; they share the needle
SCALE, SHADOW = 270, (9, 13)                    # pixels per unit in the render, and where the lamp throws the shadow


def small(img: Image.Image) -> Image.Image:
    # Pillow resizes RGBA with its alpha taken into account, so the edges stay clean.
    out = img.resize(SIZE, Image.LANCZOS)
    alpha = out.getchannel("A")
    out = out.convert("RGB").filter(ImageFilter.UnsharpMask(.6, 60, 0))
    out.putalpha(alpha)
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--blender", help="the command that starts Blender")
    ap.add_argument("--only", choices=list(BODIES), help="render just this face, and leave the other pictures alone")
    ap.add_argument("--blend", type=Path, help="also keep the scene, to open in Blender")
    args = ap.parse_args()
    typeface = next((f for f in FONTS if Path(f).exists()), None)
    if not typeface:
        raise SystemExit("The numerals need the typeface Noto Serif Black")
    WORK.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(typeface, WORK / "gauge.ttf")
    values = [i * 100 / (FRAMES - 1) for i in range(FRAMES)]
    command = [*blender(args.blender), "-b", "--factory-startup", "--python-exit-code", "1", "--python",
               str(ROOT / "tools" / "gauge" / "scene.py"), "--", str(WORK), str(SCALE)]
    bodies = [args.only] if args.only else BODIES
    keep = [str(args.blend.resolve())] if args.blend else []
    for more in [*(["64", body, *(keep if body == bodies[0] else [])] for body in bodies), *([] if args.only else [["24", ",".join(f"{v:g}" for v in values)]])]:
        run = subprocess.run(command + more, capture_output=True, text=True)
        if run.returncode:
            raise SystemExit(f"scene.py failed:\n{(run.stdout + run.stderr)[-3000:]}")

    OUT.mkdir(parents=True, exist_ok=True)
    for body in bodies:
        small(Image.open(WORK / f"{body}.png").convert("RGBA")).save(OUT / f"gauge_{body}.tga")
    if args.only:
        return
    strip = Image.new("RGBA", (SIZE[0] * FRAMES, SIZE[1]))
    for i, v in enumerate(values):
        needle = Image.open(WORK / f"needle_{v:05.1f}.png").convert("RGBA")
        dark = needle.getchannel("A").filter(ImageFilter.GaussianBlur(5)).point(lambda a: a // 2)
        shadow = Image.new("RGBA", needle.size, (20, 12, 5, 0))
        shadow.paste((20, 12, 5, 255), SHADOW, dark.crop((0, 0, needle.width - SHADOW[0], needle.height - SHADOW[1])))
        shadow.alpha_composite(needle)
        strip.paste(small(shadow), (i * SIZE[0], 0))
    strip.save(OUT / "gauge_needle.tga")
    print(", ".join(f"{p.name} {p.stat().st_size:,} bytes" for p in sorted(OUT.glob("gauge_*.tga"))))


if __name__ == "__main__":
    main()
