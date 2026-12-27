"""Make the bars of the panels Movements and Restoring the Union (tools/movement_panel.py, tools/claims.py), and the small arrows.

Usage:  python tools/make_bars.py [--blender COMMAND]        (needs Blender 5 and Pillow, like tools/make_gauge.py)

A bar is the brass gauge laid out flat: the same brass, dial paper, ink and lamps (tools/gauge/scene.py), a band of the ideology's colour
and a needle. Blender renders the empty bar, a full one in each colour, the needle and the mark; here they become 51 readings side by side.
Writes assets/gui/bar_<ideology>.tga, bar_mark.tga, trend_up.tga and trend_down.tga."""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT  # noqa: E402
from make_thumbnail import blender  # noqa: E402
from PIL import Image, ImageDraw, ImageFilter  # noqa: E402

WORK = Path.home() / ".cache" / "divided-states" / "bar-render"
OUT = ROOT / "assets" / "gui"
SIZE, FRAMES, S = (112, 20), 51, 8                   # movement_panel.py knows the size; rendered S times larger
ZERO = 6                                             # where the scale begins, in pixels of the panel; it is 100 long
MARK = 6                                             # the width of the mark's picture, with the line in its middle
IDEOLOGIES = ("democratic", "neutrality", "fascism", "communism")


def small(img: Image.Image) -> Image.Image:
    out = img.resize(SIZE, Image.LANCZOS)
    alpha = out.getchannel("A")
    out = out.convert("RGB").filter(ImageFilter.UnsharpMask(.6, 60, 0))
    out.putalpha(alpha)
    return out


def moved(img: Image.Image, dx: int, dy: int = 0) -> Image.Image:
    out = Image.new("RGBA", img.size)
    out.paste(img, (dx, dy))
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--blender", help="the command that starts Blender")
    args = ap.parse_args()
    WORK.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    run = subprocess.run([*blender(args.blender), "-b", "--factory-startup", "--python-exit-code", "1", "--python",
                          str(ROOT / "tools" / "gauge" / "scene.py"), "--", str(WORK), str(40 * S), "64", "bars"], capture_output=True, text=True)
    if run.returncode:
        raise SystemExit(f"scene.py failed:\n{(run.stdout + run.stderr)[-3000:]}")

    def part(name: str) -> Image.Image:
        return Image.open(WORK / f"bar_{name}.png").convert("RGBA")
    empty, needle = part("empty"), part("needle")
    dark = needle.getchannel("A").filter(ImageFilter.GaussianBlur(4)).point(lambda a: a // 2)
    shadow = Image.new("RGBA", needle.size, (20, 12, 5, 0))
    shadow.putalpha(dark)
    pointer = moved(shadow, 7, 5)
    pointer.alpha_composite(needle)
    for ideology in IDEOLOGIES:
        full, strip = part(ideology), Image.new("RGBA", (SIZE[0] * FRAMES, SIZE[1]))
        for i in range(FRAMES):
            value = i * 100 / (FRAMES - 1)
            x = round((ZERO + value) * S)
            reading = empty.copy()
            if i:
                reading.paste(full.crop((0, 0, x, full.height)), (0, 0))
            reading.alpha_composite(moved(pointer, round((value - 50) * S)))
            strip.paste(small(reading), (i * SIZE[0], 0))
        strip.save(OUT / f"bar_{ideology}.tga")
    middle = ZERO + 50
    small(part("mark")).crop((middle - MARK // 2, 0, middle + MARK // 2, SIZE[1])).save(OUT / "bar_mark.tga")
    for name, colour, points in (("up", (236, 196, 92), [(0, 9), (10, 9), (5, 1)]), ("down", (150, 150, 146), [(0, 1), (10, 1), (5, 9)])):
        arrow = Image.new("RGBA", (10 * S, 10 * S), (*colour, 0))
        ImageDraw.Draw(arrow).polygon([(x * S, y * S) for x, y in points], fill=(*colour, 255))
        arrow.resize((10, 10), Image.LANCZOS).save(OUT / f"trend_{name}.tga")


if __name__ == "__main__":
    main()
