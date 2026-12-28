"""Render promotional images for the Steam Workshop page from the mod's own data.

Usage:  python tools/make_workshop_images.py     (needs Pillow: pip install pillow; run tools/generate.py first)

Writes to assets/workshop/:
  map_states.jpg     every nation on 1 January 1936, in its map colour
  map_blocs.jpg      the sixteen regional blocs
  governors.jpg      the starting leaders' portraits
All 1600x900 JPEG, well under Steam's size limits. Upload them on the Workshop page (Add/edit images).
"""
from __future__ import annotations

import csv
import re
import struct
import sys
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, MOD, ROOT, enabled_nations, game_dir, load_table  # noqa: E402

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    raise SystemExit("This tool needs Pillow: pip install pillow")

OUT = ROOT / "assets" / "workshop"
W, H = 1600, 900
INK, PAPER, GOLD = (236, 228, 206), (18, 20, 26), (190, 160, 90)
SEA, OTHER_LAND = (42, 62, 86), (92, 92, 88)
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


# ------------------------------------------------------------------------- map ----

def state_owners(game: Path) -> tuple[dict[int, int], dict[int, str]]:
    """province -> state, state -> owner tag, using the mod's state files where they exist."""
    files = {}
    for folder in (game / "history" / "states", MOD / "history" / "states"):
        for f in folder.glob("*.txt"):
            m = re.match(r"\s*(\d+)", f.name)
            if m:
                files[int(m.group(1))] = f
    prov_state, owner = {}, {}
    for sid, f in files.items():
        t = re.sub(r"#[^\n]*", "", f.read_text(encoding="latin-1"))
        o = re.search(r"\bowner\s*=\s*(\w+)", t)
        owner[sid] = o.group(1) if o else None
        p = re.search(r"provinces\s*=\s*\{([^}]*)\}", t)
        for x in (p.group(1).split() if p else []):
            prov_state[int(x)] = sid
    return prov_state, owner


def nation_colours() -> dict[str, tuple[int, int, int]]:
    out = {}
    tags = (MOD / "common" / "country_tags").glob("*.txt")
    for tf in tags:
        for line in tf.read_text(encoding="utf-8").splitlines():
            m = re.match(r'(\w{3})\s*=\s*"countries/([^"]+)"', line)
            if m:
                c = re.search(r"color\s*=\s*rgb\s*\{\s*(\d+)\s+(\d+)\s+(\d+)", (MOD / "common" / "countries" / m.group(2)).read_text())
                if c:
                    out[m.group(1)] = tuple(int(x) for x in c.groups())
    return out


def short_name(full: str) -> str:
    """Fit a leader's name under a portrait: drop middle names and initials if it is long."""
    if len(full) <= 18:
        return full
    parts = full.split()
    keep = [parts[0]] + [p for p in parts[1:-1] if p[0].islower() or p in ("La", "De", "Van")] + [parts[-1]]
    if parts[-1] in ("III", "Jr.", "Sr."):
        keep = [parts[0], parts[-2], parts[-1]]
    return " ".join(keep)


def render_map(game: Path, colour_of, labels: dict[str, str], tags: set[str], reserve: int = 0) -> Image.Image:
    prov_state, owner = state_owners(game)
    col2prov, sea = {}, set()
    for r in csv.reader(open(game / "map" / "definition.csv", encoding="latin-1"), delimiter=";"):
        if len(r) > 4 and r[0].isdigit():
            col2prov[(int(r[1]), int(r[2]), int(r[3]))] = int(r[0])
            if r[4] in ("sea", "lake"):
                sea.add(int(r[0]))
    src = Image.open(game / "map" / "provinces.bmp").convert("RGB")
    px = src.load()
    sw, sh = src.size
    # Bounding box of the mod's nations.
    xs, ys = [], []
    for y in range(150, 900, 2):
        for x in range(700, 2000, 2):
            p = col2prov.get(px[x, y])
            if p in prov_state and owner.get(prov_state[p]) in tags and owner.get(prov_state[p]) not in ("ALK", "HAW"):
                xs.append(x)
                ys.append(y)
    x0, x1, y0, y1 = min(xs) - 30, max(xs) + 30, min(ys) - 20, max(ys) + 40
    cw, ch = x1 - x0, y1 - y0
    small = Image.new("RGB", (cw, ch))
    sp = small.load()
    own = {}
    sums: dict[str, list[int]] = {}
    for y in range(ch):
        for x in range(cw):
            p = col2prov.get(px[x0 + x, y0 + y])
            if p in sea or p is None:
                sp[x, y] = SEA
                own[(x, y)] = None
                continue
            tag = owner.get(prov_state.get(p))
            own[(x, y)] = tag
            if tag in tags:
                sp[x, y] = colour_of(tag)
                s = sums.setdefault(tag, [0, 0, 0])
                s[0] += x
                s[1] += y
                s[2] += 1
            else:
                sp[x, y] = OTHER_LAND
    for y in range(ch - 1):
        for x in range(cw - 1):
            a = own[(x, y)]
            if a != own[(x + 1, y)] or a != own[(x, y + 1)]:
                if a is not None or own[(x + 1, y)] is not None:
                    sp[x, y] = (20, 20, 20)
    scale = min((W - 80) / cw, (H - 170 - reserve) / ch)
    big = small.resize((int(cw * scale), int(ch * scale)), Image.NEAREST)
    d = ImageDraw.Draw(big)
    f = font(14, serif=False)
    for tag, (sx, sy, n) in sums.items():
        if tag not in labels or tag == "FED":     # Washington, D.C. is one province: no room for a label
            continue
        # Small states get their postal abbreviation; a full name would overlap their neighbours.
        text = labels[tag] if n > 900 and tag not in ("MSP",) else POSTAL.get(tag, labels[tag])
        d.text((sx / n * scale, sy / n * scale), text, font=f, fill=(255, 255, 255), anchor="mm",
               stroke_width=2, stroke_fill=(0, 0, 0))
    return big


POSTAL = {"MAS": "MA", "MNE": "ME", "NHA": "NH", "VMT": "VT", "RIS": "RI", "CNT": "CT", "NYK": "NY", "NJE": "NJ",
          "PEN": "PA", "DEL": "DE", "MRY": "MD", "FED": "DC", "VIR": "VA", "WVA": "WV", "NCA": "NC", "SCA": "SC", "MSP": "MS"}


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
    game = game_dir()
    nations = {t: n for t, n in enabled_nations(load_table()).items() if n.get("content") != "states_only"}
    tags = set(nations)
    colours = nation_colours()

    # 1. The states
    short = {t: n["name"].replace("District of Columbia", "D.C.").replace("Federal District", "D.C.") for t, n in nations.items()}
    m = render_map(game, lambda t: colours.get(t, (150, 150, 150)), short, tags)
    frame("Divided States", "1 January 1936: every state a nation of its own", m).save(OUT / "map_states.jpg", quality=88)

    # 2. The blocs
    with open(DATA / "blocs.toml", "rb") as fh:
        blocs = tomllib.load(fh)
    palette = [(214, 80, 70), (70, 140, 220), (110, 190, 90), (240, 200, 70), (150, 90, 200), (60, 190, 170),
               (245, 140, 50), (190, 70, 120), (175, 175, 235), (90, 120, 60), (225, 225, 140), (170, 110, 70),
               (140, 215, 240), (240, 140, 200), (40, 80, 160), (200, 230, 170)]
    bloc_ids = list(blocs["blocs"])
    bloc_col = {b: palette[i % len(palette)] for i, b in enumerate(bloc_ids)}
    home = {t: blocs["nations"].get(t, {}).get("home") for t in tags}
    m = render_map(game, lambda t: bloc_col.get(home.get(t), (70, 70, 70)), {}, tags, reserve=120)
    img = frame("Sixteen Regional Leagues", "Built on real 1935 ties: shared Guard divisions, Army corps areas, interstate compacts", m)
    d = ImageDraw.Draw(img)
    f = font(15, serif=False)
    for i, b in enumerate(bloc_ids):
        x, y = 70 + (i % 4) * 370, H - 82 + (i // 4) * 19
        d.rectangle([x, y, x + 14, y + 14], fill=bloc_col[b])
        d.text((x + 22, y - 1), blocs["blocs"][b]["name"], font=f, fill=INK)
    img.save(OUT / "map_blocs.jpg", quality=88)

    # 3. The governors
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
