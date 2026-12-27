"""Draw the strength bars and the small arrows of the Movements panel (tools/movement_panel.py).

Usage:  python tools/make_bars.py        (needs Pillow)

Plain interface parts: a dark trough filled from the left, 51 readings side by side, one strip per ideology in the game's own
ideology colours. Writes assets/gui/bar_<ideology>.tga, bar_mark.tga, trend_up.tga and trend_down.tga."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

OUT = ROOT / "assets" / "gui"
SIZE, FRAMES, S = (102, 12), 51, 4                   # movement_panel.py knows the size; drawn S times larger
COLOURS = {"democratic": (62, 104, 186), "neutrality": (128, 128, 124), "fascism": (152, 90, 42), "communism": (178, 44, 38)}


def shade(colour: tuple, by: float) -> tuple:
    return tuple(max(0, min(255, round(v * by))) for v in colour) + (255,)


def bar(colour: tuple, share: float) -> Image.Image:
    w, h = SIZE[0] * S, SIZE[1] * S
    img = Image.new("RGBA", (w, h), (92, 84, 66, 255))                       # a thin dull frame
    d = ImageDraw.Draw(img)
    d.rectangle([S, S, w - S - 1, h - S - 1], fill=(12, 12, 11, 255))
    full = round((w - 2 * S) * share)
    if full:
        for y in range(S, h - S):                                            # lit from above, like the game's own bars
            t = (y - S) / (h - 2 * S)
            d.line([S, y, S + full - 1, y], fill=shade(colour, 1.35 - .7 * t))
    return img.resize(SIZE, Image.LANCZOS)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for ideology, colour in COLOURS.items():
        strip = Image.new("RGBA", (SIZE[0] * FRAMES, SIZE[1]))
        for i in range(FRAMES):
            strip.paste(bar(colour, i / (FRAMES - 1)), (i * SIZE[0], 0))
        strip.save(OUT / f"bar_{ideology}.tga")
    mark = Image.new("RGBA", (4, 18), (30, 24, 12, 255))
    ImageDraw.Draw(mark).rectangle([1, 1, 2, 16], fill=(236, 204, 120, 255))
    mark.save(OUT / "bar_mark.tga")
    for name, colour, points in (("up", (236, 196, 92), [(0, 9), (10, 9), (5, 1)]), ("down", (150, 150, 146), [(0, 1), (10, 1), (5, 9)])):
        arrow = Image.new("RGBA", (10 * S, 10 * S), (*colour, 0))
        ImageDraw.Draw(arrow).polygon([(x * S, y * S) for x, y in points], fill=(*colour, 255))
        arrow.resize((10, 10), Image.LANCZOS).save(OUT / f"trend_{name}.tga")


if __name__ == "__main__":
    main()
