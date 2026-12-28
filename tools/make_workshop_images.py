"""Render promotional images for the Steam Workshop page from the mod's own data.

Usage:  python tools/make_workshop_images.py     (needs Pillow: pip install pillow; run tools/generate.py first)

Writes to assets/workshop/:
  governors.jpg      the starting leaders' portraits
1600x900 JPEG, well under Steam's size limits. The maps are made by tools/make_states_image.py and make_leagues_image.py. Upload them on the Workshop page (Add/edit images).
"""
from __future__ import annotations

import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, enabled_nations, load_table  # noqa: E402

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    raise SystemExit("This tool needs Pillow: pip install pillow")

OUT = ROOT / "assets" / "workshop"
W, H = 1600, 900
INK, PAPER, GOLD = (236, 228, 206), (18, 20, 26), (190, 160, 90)
FONTS = [r"C:\Windows\Fonts\BOOKOSB.TTF", r"C:\Windows\Fonts\georgiab.ttf", r"C:\Windows\Fonts\cambriab.ttf",
         "/usr/share/fonts/noto/NotoSerif-Bold.ttf"]
SANS = [r"C:\Windows\Fonts\bahnschrift.ttf", r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\arial.ttf",
        "/usr/share/fonts/noto/NotoSans-Medium.ttf", "/usr/share/fonts/noto/NotoSans-Bold.ttf"]


def font(size: int, serif: bool = True):
    for f in (FONTS if serif else SANS):
        if Path(f).exists():
            return ImageFont.truetype(f, size)
    return ImageFont.load_default(size=size)


def read_tga(path: Path) -> Image.Image:
    raw = path.read_bytes()
    w, h = struct.unpack_from("<HH", raw, 12)
    return Image.frombytes("RGBA", (w, h), raw[18:], "raw", "BGRA").transpose(Image.FLIP_TOP_BOTTOM)


def short_name(full: str) -> str:
    """Fit a leader's name under a portrait: drop middle names and initials if it is long."""
    if len(full) <= 18:
        return full
    parts = full.split()
    keep = [parts[0]] + [p for p in parts[1:-1] if p[0].islower() or p in ("La", "De", "Van")] + [parts[-1]]
    if parts[-1] in ("III", "Jr.", "Sr."):
        keep = [parts[0], parts[-2], parts[-1]]
    return " ".join(keep)


def frame(title: str, subtitle: str, body: Image.Image) -> Image.Image:
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.text((W // 2, 46), title, font=font(42), fill=INK, anchor="mm")
    d.text((W // 2, 92), subtitle, font=font(20), fill=GOLD, anchor="mm")
    d.line([(60, 118), (W - 60, 118)], fill=GOLD, width=2)
    img.paste(body, ((W - body.width) // 2, 130 + max(0, (H - 140 - body.height) // 2)))
    return img


# ------------------------------------------------------------------------ main ----

def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    nations = {t: n for t, n in enabled_nations(load_table()).items() if n.get("content") != "states_only"}

    # The governors
    people = [(t, n) for t, n in nations.items() if (ROOT / "assets" / "portraits" / f"{t}.tga").exists()]
    pw, ph = 118, 159

    def fit_for(n: int) -> float:
        rows_ = -(-len(people) // n)
        return min((W - 80) / (n * (pw + 14)), (H - 150) / (rows_ * (ph + 34)), 1.0)

    # The column count (7 to 15) that makes the portraits largest; a gap in the last row costs a little.
    cols = max(range(7, 16), key=lambda n: fit_for(n) - 0.01 * ((-len(people)) % n))
    rows = (len(people) + cols - 1) // cols
    body = Image.new("RGB", (cols * (pw + 14), rows * (ph + 34)), PAPER)
    d = ImageDraw.Draw(body)
    f = font(12, serif=False)
    for i, (t, n) in enumerate(sorted(people, key=lambda x: x[1]["name"])):
        x, y = (i % cols) * (pw + 14) + 7, (i // cols) * (ph + 34)
        body.paste(read_tga(ROOT / "assets" / "portraits" / f"{t}.tga").convert("RGB").resize((pw, ph)), (x, y))
        d.text((x + pw // 2, y + ph + 9), short_name(n["leader"]),
               font=f, fill=INK, anchor="mm")
        d.text((x + pw // 2, y + ph + 23), n["name"].replace("District of Columbia", "D.C."), font=f, fill=GOLD, anchor="mm")
    fit = min((W - 80) / body.width, (H - 150) / body.height, 1.0)
    if fit < 1:
        body = body.resize((int(body.width * fit), int(body.height * fit)), Image.LANCZOS)
    frame("Real 1936 Governments", "Every state starts under the governor in office on 1 January 1936", body).save(
        OUT / "governors.jpg", quality=88)

    for f_ in sorted(OUT.glob("*.jpg")):
        print(f"{f_.name}: {f_.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
