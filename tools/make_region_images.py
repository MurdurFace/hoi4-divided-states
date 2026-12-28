"""Make the guide's close-ups of the regions: the wooden map's states, one region at a time, each with its flag and its name.

Usage:  python tools/make_region_images.py [REGION ...] [--samples N] [--width N] [--folder DIR]

Needs what tools/make_thumbnail.py needs, and its work folder, so run that once first (again when a border or flag changes).
Writes assets/workshop/region_NAME.jpg (1920x1080). The scene is tools/thumbnail/regions.py; the regions are those of
docs/workshop/guide.md.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, game_dir  # noqa: E402
from make_thumbnail import STEPS, WORK, blender  # noqa: E402

from PIL import Image, ImageFilter  # noqa: E402

# plates: where a name goes on its piece, as shares of its width and height from the lower left (.5, .2 if not given).
# beside: or where it lies on the desk (the picture is 12.6 units wide, with its middle at 0, -.42), with a wire to the piece.
# nudge: pieces to move together, in hundreds of map pixels, where one would lie on its neighbour.
# insets: pieces that lie apart: x, y and scale.
REGIONS = {
    "northeast": {
        "window": (690, 1890, 150, 900),
        "nudge": [(["MNE", "NHA", "VMT", "MAS", "CNT", "RIS"], 0, .025)],       # clear of Long Island
        "names": {"CNT": "Connecticut", "DEL": "Delaware", "MNE": "Maine", "MRY": "Maryland", "MAS": "Massachusetts", "NHA": "New Hampshire",
                  "NJE": "New Jersey", "NYK": "New York", "PEN": "Pennsylvania", "RIS": "Rhode Island", "VMT": "Vermont"},
        "plates": {"MNE": (.42, .28), "NYK": (.3, .45), "PEN": (.5, .13)},
        "beside": {"VMT": (-.2, 1.95), "NHA": (.35, 2.55), "MAS": (2.75, .35), "RIS": (2.85, -.3), "CNT": (2.65, -1.0), "NJE": (1.15, -1.3),
                   "DEL": (.85, -1.95), "MRY": (-3.3, -1.95)},
        "pins": {"VMT": (.35, .45), "CNT": (.74, .42), "RIS": (.4, .82), "MRY": (.3, .84), "MAS": (.3, .45)}},
    "south": {
        "names": {"ALA": "Alabama", "ARK": "Arkansas", "FLA": "Florida", "GRG": "Georgia", "KTY": "Kentucky", "LOU": "Louisiana",
                  "MSP": "Mississippi", "NCA": "North Carolina", "OKL": "Oklahoma", "SCA": "South Carolina", "TEN": "Tennessee",
                  "TEX": "Texas", "VIR": "Virginia", "FED": "Washington, D.C.", "WVA": "West Virginia"},
        "plates": {"TEX": (.7, .36), "OKL": (.72, .25), "MSP": (.5, .32), "ALA": (.5, .12), "FLA": (.82, .28), "NCA": (.62, .6),
                   "TEN": (.2, .35), "KTY": (.45, .2)},
        "beside": {"WVA": (1.35, 2.65), "FED": (4.75, 2.6)}},
    "midwest": {
        "names": {"ILL": "Illinois", "IDN": "Indiana", "IOW": "Iowa", "KNS": "Kansas", "MCH": "Michigan", "MIN": "Minnesota",
                  "MSO": "Missouri", "NEB": "Nebraska", "NDK": "North Dakota", "OHI": "Ohio", "SDK": "South Dakota", "WSC": "Wisconsin"},
        "plates": {"MIN": (.35, .16), "SDK": (.5, .12), "ILL": (.55, .2)}},
    "west": {
        "names": {"ALK": "Alaska", "ARZ": "Arizona", "CAL": "California", "CLR": "Colorado", "HAW": "Hawaii", "IDA": "Idaho", "MTA": "Montana",
                  "DIN": "Navajo Nation", "NEV": "Nevada", "NMX": "New Mexico", "ORE": "Oregon", "UTA": "Utah", "WSH": "Washington",
                  "WYO": "Wyoming"},
        "plates": {"ALK": (.52, .35), "NEV": (.55, .33), "CAL": (.45, .3), "DIN": (.5, .02), "IDA": (.5, .09), "WSH": (.32, .15),
                   "ORE": (.5, .1), "UTA": (.5, .1), "MTA": (.4, .25)},
        "beside": {"HAW": (4.15, -1.25)},
        "insets": {"ALK": (-4.45, .9, .36), "HAW": (4.5, -.6, 2.4)}},
    "canada": {
        "title": "CANADA AND MEXICO", "window": (690, 2110, 0, 1010), "lift": .55,
        "names": {"BCL": "British Columbia", "ABA": "Alberta", "SKW": "Saskatchewan", "MNB": "Manitoba", "ONT": "Ontario", "QUE": "Quebec",
                  "NBR": "New Brunswick", "NVS": "Nova Scotia", "PEI": "Prince Edward Island", "NFL": "Newfoundland", "MEX": "Mexico"},
        "plates": {"ONT": (.36, .36), "QUE": (.3, .2), "BCL": (.45, .2)},
        "beside": {"NFL": (5.35, 1.65), "PEI": (5.15, -1.05), "NVS": (4.0, -1.55), "NBR": (3.05, -1.1), "MEX": (-3.35, -1.5)},
        "pins": {"NFL": (.25, .5), "NVS": (.3, .35)},
        "insets": {"MEX": (-2.05, -1.33, .7)}},
}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("region", nargs="*", default=list(REGIONS))
    ap.add_argument("--samples", type=int, default=128)
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--folder", type=Path, default=ROOT / "assets" / "workshop")
    args = ap.parse_args()
    in_blender = [*blender(None), "-b", "--factory-startup", "--python-exit-code", "1", "--python"]

    def step(command: list) -> None:
        run = subprocess.run([str(c) for c in command], capture_output=True, text=True)
        if run.returncode:
            raise SystemExit((run.stdout + run.stderr)[-3000:])

    for region in args.region:
        job = {"title": f"THE {region.upper()}", "plates": {}, "beside": {}, "pins": {}, "insets": {}} | REGIONS[region]
        render, plan = WORK / f"region_{region}.png", WORK / f"region_{region}_job.json"
        plan.write_text(json.dumps(job))
        folder = WORK
        if "window" in job:                     # these pieces run off the thumbnail's map: trace and print them whole
            folder = WORK / region
            folder.mkdir(exist_ok=True)
            shutil.copyfile(WORK / "title.ttf", folder / "title.ttf")
            step([*in_blender, STEPS / "outlines.py", "--", ROOT, game_dir(), folder, *job["window"], ",".join(job["names"])])
            step([sys.executable, STEPS / "prints.py", game_dir(), folder, *job["window"]])
        step([*in_blender, STEPS / "regions.py", "--", folder, render, args.width, args.samples, plan])
        out = args.folder / f"region_{region}.jpg"
        Image.open(render).convert("RGB").filter(ImageFilter.UnsharpMask(.6, 45, 0)).save(out, quality=92, subsampling=0)
        print(out, out.stat().st_size)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
