"""Make the Workshop's images of the decision panels: a real shot from the game, framed in black steel and brass, on the thumbnail's desk.

Usage:  python tools/make_promo.py NAME SHOT.png OUT.jpg [--samples N]

NAME is an entry of data/promo.toml. The shot is taken in the game and laid in as it is. Needs what tools/make_thumbnail.py needs, and its
work folder, so run that once first. The text and frame are rendered in tools/promo/scene.py."""
from __future__ import annotations

import argparse
import json
import sys
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, ROOT  # noqa: E402
from make_thumbnail import WORK, blender  # noqa: E402

import subprocess  # noqa: E402

from PIL import Image, ImageDraw, ImageFilter  # noqa: E402

WIDTH = 1920


def solve(rows: list[list[float]]) -> list[float]:
    """Gauss, for the eight numbers of a perspective."""
    n = len(rows)
    for i in range(n):
        best = max(range(i, n), key=lambda r: abs(rows[r][i]))
        rows[i], rows[best] = rows[best], rows[i]
        rows[i] = [v / rows[i][i] for v in rows[i]]
        for r in range(n):
            if r != i:
                rows[r] = [a - rows[r][i] * b for a, b in zip(rows[r], rows[i])]
    return [r[-1] for r in rows]


def lay_in(picture: Image.Image, shot: Image.Image, corners: list) -> None:
    w, h = shot.size
    rows = []
    for (x, y), (u, v) in zip(corners, ((0, 0), (w, 0), (w, h), (0, h))):
        rows += [[x, y, 1, 0, 0, 0, -u * x, -u * y, u], [0, 0, 0, x, y, 1, -v * x, -v * y, v]]
    laid = shot.transform(picture.size, Image.PERSPECTIVE, solve(rows), Image.BICUBIC)
    big = Image.new("L", (picture.width * 4, picture.height * 4))
    ImageDraw.Draw(big).polygon([(x * 4, y * 4) for x, y in corners], fill=255)
    picture.paste(laid, (0, 0), big.resize(picture.size, Image.LANCZOS))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("name")
    ap.add_argument("shot", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--samples", type=int, default=64)
    args = ap.parse_args()
    with open(DATA / "promo.toml", "rb") as fh:
        job = tomllib.load(fh)[args.name]
    shot = Image.open(args.shot).convert("RGB")
    job["shape"] = shot.height / shot.width
    render, plan = WORK / f"promo_{args.name}.png", WORK / f"promo_{args.name}_job.json"
    plan.write_text(json.dumps(job))
    run = subprocess.run([*blender(None), "-b", "--factory-startup", "--python-exit-code", "1", "--python", str(ROOT / "tools/promo/scene.py"), "--",
                          str(WORK), str(render), str(WIDTH), str(args.samples), str(plan)], capture_output=True, text=True)
    if run.returncode:
        raise SystemExit((run.stdout + run.stderr)[-3000:])
    picture = Image.open(render).convert("RGB")
    corners = [(x * picture.width, y * picture.height) for x, y in json.loads(render.with_suffix(".json").read_text())]
    # enlarged with care first, so that the small letters stay crisp
    shot = shot.resize((shot.width * 3, shot.height * 3), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.5, 70, 0)).resize((shot.width * 2, shot.height * 2), Image.LANCZOS)
    lay_in(picture, shot, corners)
    picture.save(args.out, quality=92, subsampling=0)
    print(args.out, args.out.stat().st_size)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
