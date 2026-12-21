"""Make the Workshop and launcher thumbnail: a grid of the 1936 state flags with the mod's title.

Usage:  python tools/make_thumbnail.py     (needs Pillow: pip install pillow)

Writes assets/thumbnail.png (512x512, well under the launcher's 1 MB limit). The generator copies it into the
mod. Re-run after the flags change.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, enabled_nations, load_table  # noqa: E402

try:
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
except ImportError:
    raise SystemExit("This tool needs Pillow: pip install pillow")

SIZE = 512
FONTS = [r"C:\Windows\Fonts\BOOKOSB.TTF", r"C:\Windows\Fonts\georgiab.ttf", r"C:\Windows\Fonts\cambriab.ttf",
         "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"]


def font(size: int):
    for f in FONTS:
        if Path(f).exists():
            return ImageFont.truetype(f, size)
    return ImageFont.load_default(size=size)


def main() -> None:
    settings = load_table()["settings"]
    # The Workshop thumbnail is the face of the Steam page: under the portrayal rules (docs/lore.md) it leaves out
    # Mississippi's 1894 flag with its Confederate canton, which still flies in game.
    leave_out = {"FED", "MSP"}
    tags = [t for t, n in enabled_nations(load_table()).items() if n.get("content") != "states_only" and t not in leave_out]
    flags = [Image.open(ROOT / "assets" / "flags" / "source" / f"{t}.png").convert("RGBA")
             for t in tags if (ROOT / "assets" / "flags" / "source" / f"{t}.png").exists()]
    cols = 7
    rows = (len(flags) + cols - 1) // cols
    cw, ch = SIZE // cols, SIZE // rows
    img = Image.new("RGBA", (SIZE, SIZE), (20, 20, 24, 255))
    for i, f in enumerate(flags):
        white = Image.new("RGBA", f.size, (255, 255, 255, 255))
        white.alpha_composite(f)
        img.paste(white.resize((cw - 2, ch - 2), Image.LANCZOS), ((i % cols) * cw + 1, (i // cols) * ch + 1))
    # Dim and soften the grid, then a dark band for the title.
    img = Image.blend(img, Image.new("RGBA", img.size, (12, 12, 16, 255)), 0.45).filter(ImageFilter.GaussianBlur(0.6))
    d = ImageDraw.Draw(img)
    band_top, band_bottom = 176, 336
    d.rectangle([0, band_top, SIZE, band_bottom], fill=(10, 10, 14, 225))
    d.line([0, band_top, SIZE, band_top], fill=(190, 160, 90, 255), width=3)
    d.line([0, band_bottom, SIZE, band_bottom], fill=(190, 160, 90, 255), width=3)
    title = settings["mod_name"].upper()
    size = 60
    while d.textlength(title, font=font(size)) > SIZE - 48:
        size -= 2
    d.text((SIZE // 2, 238), title, font=font(size), fill=(240, 232, 210, 255), anchor="mm")
    d.text((SIZE // 2, 298), "1936  -  THE UNION IS GONE", font=font(24), fill=(190, 160, 90, 255), anchor="mm")
    out = ROOT / "assets" / "thumbnail.png"
    img.convert("RGB").save(out, optimize=True)
    print(f"Wrote {out} ({out.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
