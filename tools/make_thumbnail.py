"""Make the Workshop and launcher thumbnail: the game's own map of the divided states, with the mod's title.

Usage:  python tools/make_thumbnail.py                                    (needs Pillow: pip install pillow)
        python tools/make_thumbnail.py --shot SHOT.png --crop X,Y,SIZE    (take the map from a new screenshot)

The map is a square cut from a screenshot of the running game, kept in assets/workshop/thumbnail_map.png. Take the
screenshot with the interface hidden (console: debug_nogui) and the country names off (console: mapnames). The
states belong in the upper part of the square, because the title covers the lower part; the square may run past the
bottom of the screenshot, and the rest stays dark.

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
            if x < 0 or y < 0 or x + side > shot.width or y >= shot.height:
                ap.error(f"the square runs outside the screenshot ({shot.width}x{shot.height})")
            cut = shot.convert("RGB").crop((x, y, x + side, min(y + side, shot.height)))
            if side > 2 * SIZE:
                cut = cut.resize((2 * SIZE, round(cut.height * 2 * SIZE / side)), Image.LANCZOS)
            cut.save(MAP, optimize=True)
        if side < SIZE:
            print(f"Note: the square is {side} pixels wide and is enlarged to {SIZE}. A closer screenshot is sharper.")

    img = Image.open(MAP).convert("RGB")
    img = img.resize((SIZE, round(img.height * SIZE / img.width)), Image.LANCZOS)
    img = ImageEnhance.Contrast(ImageEnhance.Color(img).enhance(1.35)).enhance(1.15)
    img = img.filter(ImageFilter.UnsharpMask(2, 90, 2))

    canvas = Image.new("RGB", (SIZE, SIZE), DARK)
    canvas.paste(img, (0, 0))
    shown, img = img.height, canvas

    words = [word(w) for w in load_table()["settings"]["mod_name"].upper().split()]
    top = TITLE_BOTTOM - sum(w.height for w in words) - LINE_GAP * (len(words) - 1)

    # The map fades to dark behind the title, and fully before the picture ends if it is shorter than the square.
    full = 235 if shown >= SIZE else 255
    start, end = (top - 60, top + 30) if shown >= SIZE else (shown - 40, shown - 2)
    fade = Image.new("L", (1, SIZE))
    for y in range(SIZE):
        fade.putpixel((0, y), max(0, min(full, round(full * (y - start) / (end - start)))))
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
