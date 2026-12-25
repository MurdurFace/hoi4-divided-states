"""Make the Workshop and launcher thumbnail: the game's own map of the divided states, with the mod's title.

Usage:  python tools/make_thumbnail.py                                    (needs Pillow: pip install pillow)
        python tools/make_thumbnail.py --shot SHOT.png --crop X,Y,SIZE    (take the map from a new screenshot)

The map is a square cut from a screenshot of the running game, kept in assets/workshop/thumbnail_map.png. Take the
screenshot with the interface hidden (console: debug_nogui) and the country names off (console: mapnames). The
states belong in the upper part of the square, because the title covers the lower part.

Writes assets/thumbnail.png (512x512, under the launcher's 1 MB limit). The generator copies it into the mod.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, load_table  # noqa: E402

try:
    from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont
except ImportError:
    raise SystemExit("This tool needs Pillow: pip install pillow")

SIZE = 512
LIMIT = 1024 * 1024
MAP = ROOT / "assets" / "workshop" / "thumbnail_map.png"
FONTS = ["/usr/share/fonts/noto/NotoSans-Black.ttf", "/usr/share/fonts/truetype/noto/NotoSans-Black.ttf",
         r"C:\Windows\Fonts\ariblk.ttf"]
DARK = (10, 11, 14)
CREAM = (240, 234, 215)
TITLE_WIDTH = 452
TITLE_BOTTOM = 490
LINE_GAP = 13
STRETCH = 1.12          # the letters are drawn a little taller than the typeface, as on a poster


def font(size: int):
    for f in FONTS:
        if Path(f).exists():
            return ImageFont.truetype(f, size)
    raise SystemExit("No heavy typeface found. Install Noto Sans Black, or add a font to FONTS.")


def word(text: str) -> Image.Image:
    """One word of the title as a mask, exactly TITLE_WIDTH wide."""
    f = font(300)
    left, top, right, bottom = f.getbbox(text)
    mask = Image.new("L", (right - left, bottom - top))
    ImageDraw.Draw(mask).text((-left, -top), text, font=f, fill=255)
    height = round(mask.height * TITLE_WIDTH / mask.width * STRETCH)
    return mask.resize((TITLE_WIDTH, height), Image.LANCZOS)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--shot", type=Path, help="a screenshot of the game to cut the map from")
    ap.add_argument("--crop", help="X,Y,SIZE of the square in the screenshot")
    ap.add_argument("--out", type=Path, default=ROOT / "assets" / "thumbnail.png")
    args = ap.parse_args()
    if bool(args.shot) != bool(args.crop):
        ap.error("--shot and --crop go together")
    if args.shot:
        x, y, side = (int(n) for n in args.crop.split(","))
        with Image.open(args.shot) as shot:
            if x < 0 or y < 0 or x + side > shot.width or y + side > shot.height:
                ap.error(f"the square runs outside the screenshot ({shot.width}x{shot.height})")
            shot.convert("RGB").crop((x, y, x + side, y + side)).save(MAP, optimize=True)
        if side < SIZE:
            print(f"Note: the square is {side} pixels wide and is enlarged to {SIZE}. A closer screenshot is sharper.")

    img = Image.open(MAP).convert("RGB").resize((SIZE, SIZE), Image.LANCZOS)
    img = ImageEnhance.Contrast(ImageEnhance.Color(img).enhance(1.35)).enhance(1.15)
    img = img.filter(ImageFilter.UnsharpMask(2, 90, 2))

    words = [word(w) for w in load_table()["settings"]["mod_name"].upper().split()]
    top = TITLE_BOTTOM - sum(w.height for w in words) - LINE_GAP * (len(words) - 1)

    # The map fades to dark behind the title.
    fade = Image.new("L", (1, SIZE))
    for y in range(SIZE):
        fade.putpixel((0, y), max(0, min(235, round(235 * (y - top + 60) / 90))))
    img.paste(DARK, (0, 0), fade.resize((SIZE, SIZE)))

    letters = Image.new("L", (SIZE, SIZE))
    y = top
    for w in words:
        letters.paste(w, ((SIZE - TITLE_WIDTH) // 2, y))
        y += w.height + LINE_GAP
    img.paste(DARK, (0, 0), letters.filter(ImageFilter.MaxFilter(7)))
    img.paste(CREAM, (0, 0), letters)

    img.save(args.out, optimize=True)
    size = args.out.stat().st_size
    if size > LIMIT:
        raise SystemExit(f"{args.out} is {size // 1024} KB; the launcher takes at most 1 MB")
    print(f"Wrote {args.out} ({size // 1024} KB)")


if __name__ == "__main__":
    main()
