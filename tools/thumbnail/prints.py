"""Fit each flag to its piece of the thumbnail's map and print it with the terrain's shading (tools/make_thumbnail.py).

Arguments: the game, the work folder. Writes prints/TAG.png, prints/TAG_edge.png (where the print wears off) and
prints.json (the map pixels each sheet covers: x, y, width, height).
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import canada  # noqa: E402
from common import ROOT  # noqa: E402

GAME, WORK = map(Path, sys.argv[1:3])
OTHER = tuple(map(int, sys.argv[3:7]))             # another part of the map (tools/make_region_images.py)
SEEN = (835, 1785, 205, 735)                    # what the camera sees of the map: x and y, from and to
WINDOWS = {"main": (690, 1890, 150, 900), "HAW": (300, 460, 925, 1100)}
PROVINCES = "BCL ABA SKW MNB ONT QUE NBR NVS PEI NFL".split()
PAPER = (226, 206, 160)
MARGIN = 4

# Flags with an emblem on a plain field: the emblem sits on the widest part of the piece, and the field runs on past
# the flag's edge. The number is the emblem's half-height as a share of the flag's; three numbers also give its centre.
EMBLEMS = {t: v if isinstance(v, tuple) else (0.5, 0.5, v) for t, v in dict(
    MTA=.30, MCH=.42, ORE=.42, MIN=.45, IDA=.38, NDK=.42, SDK=.42, UTA=.42, WSH=.34, KNS=.40, NEB=.40, OKL=.42,
    WSC=.30, NYK=.42, ILL=.40, LOU=.42, PEN=.38, VIR=.38, KTY=.36, MNE=.32, IDN=.44, VMT=.40, NHA=.44, MAS=.34,
    NJE=.42, CNT=.45, DEL=.42, RIS=.45, NMX=.30, WYO=.40, CAL=(.5, .45, .33), ALK=(.52, .47, .40),
    NEV=(.205, .30, .24), SCA=(.55, .48, .42)).items()}
# Every other flag covers its piece. Some are shifted (x, y, as shares of the piece) and enlarged to keep their device
# on it, and those that run off the picture are fitted to the part that shows.
SHIFTS = {"GRG": (.07, 0, 1.02), "TEX": (.06, .05, 1.04), "FLA": (.12, -.05, 1.0)}
SHOWN = {"ONT": (1330, 1580, 215, 385), "MNB": (1218, 1335, 205, 329), "BCL": (838, 972, 205, 325),
         "MEX": (1010, 1262, 625, 770)}
if OTHER:
    SEEN, SHOWN, WINDOWS["main"] = OTHER, {}, OTHER


def bands(small: Image.Image, upright: bool) -> Image.Image:
    """The base game's flags are 82 pixels wide: rule the three bands again, crisp, and keep Mexico's arms."""
    w, h = 984, 624
    out = Image.new("RGB", (w, h))
    draw = ImageDraw.Draw(out)
    for k in range(3):
        box = (k * w // 3, 0, (k + 1) * w // 3, h) if upright else (0, k * h // 3, w, (k + 1) * h // 3)
        draw.rectangle(box, fill=small.getpixel((14 + 27 * k, 4) if upright else (41, 8 + 17 * k)))
    if upright:
        arms = Image.new("L", (w, h))
        ImageDraw.Draw(arms).ellipse((w / 2 - 158, h / 2 - 170, w / 2 + 158, h / 2 + 170), fill=255)
        out.paste(small.resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(8, 160, 0)), (0, 0), arms)
    return out


def flag(tag: str) -> Image.Image:
    source = ROOT / "assets" / "flags" / "source" / f"{tag}.png"
    if source.exists():
        art = Image.open(source).convert("RGBA")
        out = Image.new("RGBA", art.size, "white")
        out.alpha_composite(art)
        out = out.convert("RGB").crop((3, 3, art.width - 3, art.height - 3))
        # Mississippi's flag of 1894 has a Confederate canton: only its three bars are shown
        return out.crop((int(out.width * .46), 0, out.width, out.height)) if tag == "MSP" else out
    if tag in PROVINCES and tag != "QUE":
        w, h = 990, 630
        pixel = canada.flag_pixel(canada.load()["nations"][tag]["flag"], w / h)
        out = Image.new("RGB", (w, h))
        out.putdata([pixel((x + .5) / w, (y + .5) / h) for y in range(h) for x in range(w)])
        return out.resize((w // 2, h // 2), Image.LANCZOS)
    if tag in ("MEX", "QUE"):
        return bands(Image.open(GAME / "gfx/flags" / f"{tag}_neutrality.tga").convert("RGB"), tag == "MEX")
    if tag == "HAW":
        return Image.open(GAME / "gfx/flags/HAW.tga").convert("RGB")
    out = Image.open(ROOT / "mod/gfx/flags" / f"{tag}.tga").convert("RGB")
    return out.crop((1, 1, out.width - 1, out.height - 1))


def place(art: Image.Image, size, at, scale, focus=(.5, .5)) -> Image.Image:
    """The flag on a sheet, with its focus (shares of the flag) at the given point. Its edges run on to the sheet's."""
    w, h = max(1, round(art.width * scale[0])), max(1, round(art.height * scale[1]))
    art = art.resize((w, h), Image.BICUBIC)
    x, y = round(at[0] - focus[0] * w), round(at[1] - focus[1] * h)
    out = Image.new("RGB", size)
    if x > 0:
        out.paste(art.crop((0, 0, 1, h)).resize((x, h)), (0, y))
    if x + w < size[0]:
        out.paste(art.crop((w - 1, 0, w, h)).resize((size[0] - x - w, h)), (x + w, y))
    out.paste(art, (x, y))
    if y > 0:
        out.paste(out.crop((0, y, size[0], y + 1)).resize((size[0], y)), (0, 0))
    if y + h < size[1]:
        out.paste(out.crop((0, y + h - 1, size[0], y + h)).resize((size[0], size[1] - y - h)), (0, y + h))
    return out


def widest(mask: Image.Image) -> tuple[float, float, float]:
    """The point of the piece farthest from its edges, and that distance, found by shrinking it until it is gone."""
    k = max(1, round(max(mask.size) / 160))
    small = mask.resize((mask.width // k, mask.height // k))
    at = Image.new("L", (small.width + 4, small.height + 4))
    at.paste(small, (2, 2))
    steps = 0
    while (less := at.filter(ImageFilter.MinFilter(3))).point(lambda v: 255 * (v > 127)).getbbox():
        at, steps = less, steps + 1
    left = [(x - 2, y - 2) for y in range(at.height) for x in range(at.width) if at.getpixel((x, y)) > 127]
    return sum(p[0] for p in left) / len(left) * k, sum(p[1] for p in left) / len(left) * k, steps * k


def sheet(job) -> tuple[str, tuple]:
    tag, outline = job
    scale = 3 if tag in (*PROVINCES, "MEX", "ALK") else 7 if tag == "HAW" else 5
    xs, ys = [p[0] for r in outline for p in r], [p[1] for r in outline for p in r]
    x0, y0 = min(xs) - MARGIN, min(ys) - MARGIN
    width, height = max(xs) + MARGIN - x0, max(ys) + MARGIN - y0
    size = round(width * scale), round(height * scale)
    traced = [[((x - x0) * scale, (y - y0) * scale) for x, y in r] for r in outline]
    art = flag(tag)

    left, right, top, bottom = min(xs), max(xs), min(ys), max(ys)
    if tag in SHOWN:
        left, right, top, bottom = SHOWN[tag]
    elif tag not in ("ALK", "HAW"):
        cut = max(left, SEEN[0]), min(right, SEEN[1]), max(top, SEEN[2]), min(bottom, SEEN[3])
        if cut[0] < cut[1] and cut[2] < cut[3]:
            left, right, top, bottom = cut
    w, h = (right - left) * scale, (bottom - top) * scale
    middle = (left - x0) * scale + w / 2, (top - y0) * scale + h / 2
    fit = w / art.width, h / art.height

    if tag in EMBLEMS:
        mask = Image.new("L", size)
        for ring in traced:
            ImageDraw.Draw(mask).polygon(ring, fill=255)
        x, y, room = widest(mask)
        u, v, half = EMBLEMS[tag]
        out = place(art, size, (x, y), (room * 1.02 / (half * art.height),) * 2, (u, v))
    elif tag == "MSP":
        out = place(art, size, middle, fit)
    elif tag == "HAW":
        out = place(art, size, middle, (max(fit) * 1.02,) * 2)
    else:                                       # cover the piece, stretched by a third at most
        dx, dy, zoom = SHIFTS.get(tag, (0, 0, 1.02))
        most = max(fit) * zoom
        out = place(art, size, (middle[0] + w * dx, middle[1] + h * dy),
                    [max(min(most, f * zoom), most / 1.35) for f in fit])

    out = Image.blend(out, Image.new("RGB", size, PAPER), .10)
    if tag != "ALK":                            # its outline is not the game's, so neither is its terrain
        name = tag if tag in WINDOWS else "main"
        wx0, wx1, wy0, wy1 = WINDOWS[name]
        shade = Image.frombytes("L", (wx1 - wx0, wy1 - wy0), (WORK / f"relief_{name}.raw").read_bytes())
        shade = shade.transform(size, Image.AFFINE, (1 / scale, 0, x0 - wx0, 0, 1 / scale, y0 - wy0), Image.BICUBIC)
        shade = shade.point(lambda v: int(255 + (v - 128) * .6) if v < 128 else 255)
        out = ImageChops.multiply(out, Image.merge("RGB", (shade,) * 3))
    edge = Image.new("L", size)
    for ring in traced:
        ImageDraw.Draw(edge).line(ring + ring[:2], fill=255, joint="curve",
                                  width=round((1.2 if tag in ("ALK", "HAW") else 1.7) * scale))
    edge.filter(ImageFilter.GaussianBlur(.6 * scale)).save(WORK / "prints" / f"{tag}_edge.png")
    out.save(WORK / "prints" / f"{tag}.png")
    return tag, (x0, y0, width, height)


if __name__ == "__main__":
    (WORK / "prints").mkdir(exist_ok=True)
    pieces = json.loads((WORK / "outlines.json").read_text())
    with ProcessPoolExecutor(8) as pool:
        (WORK / "prints.json").write_text(json.dumps(dict(pool.map(sheet, pieces.items()))))
