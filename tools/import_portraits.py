"""Find, download and convert public-domain photographs of each nation's starting leader.

Usage:
  python tools/import_portraits.py --search      record the lead image of each leader's English Wikipedia
                                                  article in data/portraits.toml (review it!)
  python tools/import_portraits.py               download the chosen files and convert them
  (needs Pillow: pip install pillow)

[people] in data/portraits.toml holds the photographs of leaders named in data/characters: TAG_name = { name, file }.

Only public-domain files on Wikimedia Commons are accepted. Writes assets/portraits/TAG.tga (156x210, the
game's leader portrait size) and assets/portraits/SOURCES.md. The generator turns these into portrait sprites.
"""
from __future__ import annotations

import io
import json
import re
import sys
import time
import tomllib
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, ROOT, enabled_nations, load_table  # noqa: E402

try:
    from PIL import Image, ImageOps
except ImportError:
    raise SystemExit("This tool needs Pillow: pip install pillow")

API = "https://commons.wikimedia.org/w/api.php"
HEADERS = {"User-Agent": "DividedStatesPortraitImporter/1.0 (Hearts of Iron IV mod tooling)"}
OUT = ROOT / "assets" / "portraits"
TABLE = DATA / "portraits.toml"
SIZE = (156, 210)


def request(params: dict) -> dict:
    data = urllib.parse.urlencode({**params, "format": "json", "formatversion": "2"}).encode()
    for attempt in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(API, data=data, headers=HEADERS), timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
            time.sleep(15 * (attempt + 1))
    raise SystemExit("Wikimedia Commons kept refusing requests (rate limit); try again later")


def wiki(params: dict) -> dict:
    data = urllib.parse.urlencode({**params, "format": "json", "formatversion": "2"}).encode()
    with urllib.request.urlopen(urllib.request.Request("https://en.wikipedia.org/w/api.php", data=data,
                                                       headers=HEADERS), timeout=60) as r:
        return json.load(r)


def download(url: str) -> bytes:
    for attempt in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
            time.sleep(15 * (attempt + 1))
    raise SystemExit(f"Could not download {url}")


def load_portraits() -> dict:
    if TABLE.exists():
        with open(TABLE, "rb") as fh:
            return tomllib.load(fh)
    return {"search": {}, "files": {}}


def is_public_domain(licence: str) -> bool:
    l = licence.lower()
    return "public domain" in l or l.startswith("pd") or l in ("cc0", "no restrictions")


def crop_portrait(img: Image.Image, zoom: float = 1.0, centre_x: float = 0.5, top: float = 0.03) -> Image.Image:
    """Crop to the game's 156:210 shape, biased towards the top of the photo where the face usually is.
    zoom below 1 keeps only that fraction of the photo first (for full-length shots); centre_x moves it sideways and
    top is where it starts from the top."""
    img = ImageOps.exif_transpose(img)
    if img.mode.startswith("I"):             # 16-bit grey scans, which convert() would turn white
        img = img.convert("I").point(lambda v: v / 257).convert("L")
    img = img.convert("RGB")
    w, h = img.size
    if zoom < 1:
        zw, zh = int(w * zoom), int(h * zoom)
        left = min(max(int(w * centre_x - zw / 2), 0), w - zw)
        start = min(int(h * top), h - zh)
        img = img.crop((left, start, left + zw, start + zh))
        w, h = img.size
    target = SIZE[0] / SIZE[1]
    if w / h > target:                       # too wide: crop the sides around the centre
        nw = int(h * target)
        img = img.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:                                    # too tall: keep the upper part
        nh = int(w / target)
        top = int((h - nh) * 0.15)
        img = img.crop((0, top, w, top + nh))
    return img.resize(SIZE, Image.LANCZOS)


def tga(img: Image.Image) -> bytes:
    import struct
    w, h = img.size
    header = struct.pack("<BBBHHBHHHHBB", 0, 0, 2, 0, 0, 0, 0, 0, w, h, 32, 8)
    px = img.convert("RGBA").load()
    rows = bytearray()
    for y in range(h - 1, -1, -1):
        for x in range(w):
            r, g, b, a = px[x, y]
            rows += bytes((b, g, r, a))
    return header + bytes(rows)


def write_table(table: dict) -> None:
    lines = ["# Leader portraits: a public-domain Commons file per nation's starting leader.",
             "# tools/import_portraits.py --search fills in candidates; review each one before importing.",
             "# [search] overrides the name used to search Commons; [files] is the chosen file (\"\" = none found).",
             "", "[search]"]
    lines += [f'{t} = "{v}"' for t, v in sorted(table.get("search", {}).items())]
    lines += ["", "[files]"]
    lines += [f'{t} = "{v}"' for t, v in sorted(table.get("files", {}).items())]
    if table.get("zoom"):
        lines += ["", "# [zoom] tag = [fraction of the photo to keep, horizontal centre, top (optional)] for full-length shots", "[zoom]"]
        lines += [f"{t} = {v}" for t, v in sorted(table["zoom"].items())]
    if table.get("people"):
        lines += ["", "# [people] a leader in data/characters/TAG.toml: portrait = \"GFX_portrait_dsa_<key>\"", "[people]"]
        lines += [f'{k} = {{ name = "{v["name"]}", file = "{v["file"]}" }}' for k, v in table["people"].items()]
    TABLE.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def main() -> None:
    nations = {t: n for t, n in enabled_nations(load_table()).items()
               if n.get("content") != "states_only" and n.get("leader") and not n.get("portrait")}
    table = load_portraits()
    table.setdefault("search", {})
    table.setdefault("files", {})

    if "--search" in sys.argv:
        # The lead image of each leader's English Wikipedia article is nearly always their portrait.
        # [search] holds the article title where the leader's name alone is ambiguous.
        todo = {t: table["search"].get(t, n["leader"]) for t, n in nations.items() if t not in table["files"]}
        titles = list(todo.values())
        lead = {}
        for i in range(0, len(titles), 40):
            r = wiki({"action": "query", "titles": "|".join(titles[i:i + 40]), "prop": "pageimages",
                      "piprop": "name", "redirects": 1})
            redirect = {x["from"]: x["to"] for x in r["query"].get("redirects", []) + r["query"].get("normalized", [])}
            pages = {p["title"]: p for p in r["query"]["pages"]}
            for t in titles[i:i + 40]:
                final = redirect.get(redirect.get(t, t), redirect.get(t, t))
                lead[t] = pages.get(final, {}).get("pageimage", "")
            time.sleep(1)
        for tag, title in todo.items():
            table["files"][tag] = lead.get(title, "").replace("_", " ")
            print(f"{tag}: {title} -> {table['files'][tag] or 'NOTHING FOUND'}")
        write_table(table)
        return

    rows, missing = [], []
    files = {t: f for t, f in table["files"].items() if f and t in nations}
    names = {t: nations[t]["leader"] for t in files}
    for key, person in table.get("people", {}).items():      # leaders named in data/characters
        files[key], names[key] = person["file"], person["name"]
    titles = [f"File:{f}" for f in files.values()]
    info = {}
    for i in range(0, len(titles), 40):
        r = request({"action": "query", "titles": "|".join(titles[i:i + 40]), "prop": "imageinfo",
                     "iiprop": "url|extmetadata", "iiurlwidth": 420})
        norm = {x["from"]: x["to"] for x in r["query"].get("normalized", [])}
        pages = {p["title"]: p for p in r["query"]["pages"]}
        for t in titles[i:i + 40]:
            info[t] = pages.get(norm.get(t, t))
        time.sleep(1)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "source").mkdir(exist_ok=True)
    for tag, fname in files.items():
        page = info.get(f"File:{fname}")
        if not page or page.get("missing"):
            missing.append(f"{tag}: File:{fname} not found")
            continue
        ii = page["imageinfo"][0]
        licence = ii["extmetadata"].get("LicenseShortName", {}).get("value", "unknown")
        if not is_public_domain(licence):
            missing.append(f"{tag}: File:{fname} is {licence}, not public domain")
            continue
        source = OUT / "source" / f"{tag}.jpg"
        if not source.exists() or "--refresh" in sys.argv:
            try:
                source.write_bytes(download(ii["thumburl"]))
            except SystemExit as e:
                missing.append(f"{tag}: {e} (run again later)")
                continue
            time.sleep(2)
        zoom = table.get("zoom", {}).get(tag, [1.0, 0.5])
        (OUT / f"{tag}.tga").write_bytes(tga(crop_portrait(Image.open(io.BytesIO(source.read_bytes())), *zoom)))
        rows.append(f"| {tag} | {names[tag]} | [{fname}]({ii['descriptionurl']}) | {licence} |")
    (OUT / "SOURCES.md").write_text(
        "# Portrait sources\n\nDownloaded from Wikimedia Commons by tools/import_portraits.py. Public domain only.\n\n"
        "| Tag | Leader | File | Licence |\n| --- | --- | --- | --- |\n" + "\n".join(sorted(rows)) + "\n",
        encoding="utf-8", newline="\n")
    print(f"{len(rows)} portraits converted")
    if missing:
        print("\n".join(missing))


if __name__ == "__main__":
    main()
