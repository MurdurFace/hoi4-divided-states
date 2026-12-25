"""Download each nation's flag from Wikimedia Commons and convert it to the game's flag images.

Usage:  python tools/import_flags.py [--refresh]   (needs Pillow: pip install pillow)

Only public-domain and CC0 files are accepted. Writes:
  assets/flags/source/TAG.png      the downloaded image
  assets/flags/TAG.tga             82x52, plus medium/ (41x26) and small/ (10x7), in the game's format
  assets/flags/SOURCES.md          file, URL and licence for every flag
The generator copies assets/flags/ into the mod and falls back to a placeholder for any nation without one.
Run this only when data/flags.toml or the nation list changes; the results are committed.
"""
from __future__ import annotations

import io
import json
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
    from PIL import Image
except ImportError:
    raise SystemExit("This tool needs Pillow: pip install pillow")

API = "https://commons.wikimedia.org/w/api.php"
HEADERS = {"User-Agent": "DividedStatesFlagImporter/1.0 (Hearts of Iron IV mod tooling)"}
OUT = ROOT / "assets" / "flags"
SIZES = {"": (82, 52), "medium/": (41, 26), "small/": (10, 7)}


def tga(img: Image.Image) -> bytes:
    """Uncompressed 32-bit TGA, bottom-up, as the base game's flags are stored."""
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


def request(params: dict) -> dict:
    data = urllib.parse.urlencode({**params, "format": "json", "formatversion": "2"}).encode()
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(API, data=data, headers=HEADERS), timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
            time.sleep(10 * (attempt + 1))
    raise SystemExit("Wikimedia Commons kept refusing requests (rate limit); try again later")


def download(url: str) -> bytes:
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
            time.sleep(10 * (attempt + 1))
    raise SystemExit(f"Could not download {url}")


def main() -> None:
    nations = {t: n for t, n in enabled_nations(load_table()).items()
               if n.get("content") != "states_only" and not n.get("vanilla_tag")}
    with open(DATA / "flags.toml", "rb") as fh:
        overrides = tomllib.load(fh).get("files", {})
    # A base game country keeps its own flags unless data/flags.toml names one.
    nations |= {t: n for t, n in enabled_nations(load_table()).items() if t in overrides}
    wanted = {tag: overrides.get(tag, f"Flag of {n['name']}.svg") for tag, n in nations.items()}

    info = {}
    titles = [f"File:{f}" for f in wanted.values()]
    for i in range(0, len(titles), 40):
        r = request({"action": "query", "titles": "|".join(titles[i:i + 40]), "prop": "imageinfo",
                     "iiprop": "url|extmetadata", "iiurlwidth": 328})
        norm = {n["from"]: n["to"] for n in r["query"].get("normalized", [])}
        pages = {p["title"]: p for p in r["query"]["pages"]}
        for t in titles[i:i + 40]:
            info[t] = pages.get(norm.get(t, t))
        time.sleep(1)

    problems, rows = [], []
    for tag, fname in wanted.items():
        page = info.get(f"File:{fname}")
        if not page or page.get("missing"):
            problems.append(f"{tag}: File:{fname} not found on Commons")
            continue
        ii = page["imageinfo"][0]
        licence = ii["extmetadata"].get("LicenseShortName", {}).get("value", "unknown")
        if "public domain" not in licence.lower() and licence != "CC0":
            problems.append(f"{tag}: File:{fname} is {licence}, not public domain")
            continue
        source = OUT / "source" / f"{tag}.png"
        if source.exists() and "--refresh" not in sys.argv:
            png = source.read_bytes()      # already downloaded; pass --refresh to fetch again
        else:
            png = download(ii["thumburl"])
            time.sleep(1)
            source.parent.mkdir(parents=True, exist_ok=True)
            source.write_bytes(png)
        # Game flags are opaque rectangles: flatten shaped flags (Ohio's swallowtail) onto white.
        img = Image.open(io.BytesIO(png)).convert("RGBA")
        flat = Image.new("RGBA", img.size, (255, 255, 255, 255))
        flat.alpha_composite(img)
        img = flat
        for sub, size in SIZES.items():
            (OUT / sub).mkdir(parents=True, exist_ok=True)
            (OUT / sub / f"{tag}.tga").write_bytes(tga(img.resize(size, Image.LANCZOS)))
        rows.append(f"| {tag} | [{fname}]({ii['descriptionurl']}) | {licence} |")
        print(f"{tag}: {fname}")

    (OUT / "SOURCES.md").write_text(
        "# Flag sources\n\nDownloaded from Wikimedia Commons by tools/import_flags.py. Public domain and CC0 only.\n\n"
        "| Tag | File | Licence |\n| --- | --- | --- |\n" + "\n".join(sorted(rows)) + "\n",
        encoding="utf-8", newline="\n")
    if problems:
        print("\n".join(problems))
        sys.exit(1)


if __name__ == "__main__":
    main()
