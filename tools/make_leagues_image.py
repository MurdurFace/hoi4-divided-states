"""Make the Workshop's picture of the regional leagues: the wooden map, each state painted in the colour of its league.

Usage:  python tools/make_leagues_image.py [--samples N] [--width N] [--out FILE.jpg]

Needs what tools/make_thumbnail.py needs, and its work folder, so run that once first (again when a border changes). The names and
members come from data/blocs.toml. Writes assets/workshop/map_blocs.jpg (1920x1080). The scene is tools/thumbnail/leagues.py.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, ROOT  # noqa: E402
from make_thumbnail import STEPS, WORK, blender  # noqa: E402

from PIL import Image, ImageChops, ImageFilter  # noqa: E402

NO_LEAGUE = "5C574C"
WINDOW = 690, 1890, 150, 900                    # the part of the map whose shading tools/thumbnail/outlines.py keeps
TITLE = "SIXTEEN REGIONAL LEAGUES"
PAINT = {"NEW_ENGLAND": "9E2F22", "PORT": "2A6496", "DELAWARE_VALLEY": "4A7D24", "CHESAPEAKE": "C98F12", "OHIO_VALLEY": "5B3580",
         "GREAT_LAKES": "1F7F72", "COOPERATIVE": "C2601A", "MISSOURI_VALLEY": "7D1D45", "SOUTHEAST": "7568B0", "SHARE_OUR_WEALTH": "47551F",
         "OIL": "BFA544", "SOUTHWEST": "7A4722", "ROCKY_MOUNTAIN": "5A9DB5", "DESERET": "BC5F7C", "PACIFIC": "1B3868", "COLUMBIA": "7FA566"}


def paint(leagues: list[dict]) -> None:
    """A sheet for each piece: its league's colour with the terrain's shading, the size of its flag's print."""
    home = {tag: league["colour"] for league in leagues for tag in league["states"]}
    (WORK / "painted").mkdir(exist_ok=True)
    x0, x1, y0, y1 = WINDOW
    relief = Image.frombytes("L", (x1 - x0, y1 - y0), (WORK / "relief_main.raw").read_bytes())
    for tag, (x, y, width, _) in json.loads((WORK / "prints.json").read_text()).items():
        size = Image.open(WORK / "prints" / f"{tag}.png").size
        scale = size[0] / width
        shade = relief.transform(size, Image.AFFINE, (1 / scale, 0, x - x0, 0, 1 / scale, y - y0), Image.BICUBIC)
        shade = shade.point(lambda v: int(255 + (v - 128) * .6) if v < 128 else 255)
        sheet = Image.new("RGB", size, "#" + home.get(tag, NO_LEAGUE))
        ImageChops.multiply(sheet, Image.merge("RGB", (shade,) * 3)).save(WORK / "painted" / f"{tag}.png")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--samples", type=int, default=128)
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--out", type=Path, default=ROOT / "assets" / "workshop" / "map_blocs.jpg")
    args = ap.parse_args()
    with open(DATA / "blocs.toml", "rb") as fh:
        blocs = tomllib.load(fh)
    if set(PAINT) != set(blocs["blocs"]):
        raise SystemExit(f"PAINT and data/blocs.toml differ: {sorted(set(PAINT) ^ set(blocs['blocs']))}")
    leagues = [{"name": b["name"], "colour": PAINT[k], "states": [t for t, n in blocs["nations"].items() if n.get("home") == k]}
               for k, b in blocs["blocs"].items()]
    paint(leagues)
    render, plan = WORK / "leagues.png", WORK / "leagues_job.json"
    plan.write_text(json.dumps({"title": TITLE, "leagues": leagues}))
    run = subprocess.run([*blender(None), "-b", "--factory-startup", "--python-exit-code", "1", "--python", str(STEPS / "leagues.py"), "--",
                          str(WORK), str(render), str(args.width), str(args.samples), str(plan)], capture_output=True, text=True)
    if run.returncode:
        raise SystemExit((run.stdout + run.stderr)[-3000:])
    picture = Image.open(render).convert("RGB").filter(ImageFilter.UnsharpMask(.6, 45, 0))
    picture.save(args.out, quality=92, subsampling=0)
    print(args.out, picture.size, args.out.stat().st_size)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
