"""Make the Workshop and launcher thumbnail: a wooden map of North America, each piece printed with its own flag.

Usage:  python tools/make_thumbnail.py [--blender COMMAND] [--samples N] [--large FILE.png] [--blend FILE.blend]

Needs Blender 5 (`blender`, or the Flatpak, is found by itself), Pillow (pip install pillow) and the game. Three steps,
in tools/thumbnail/, hand their work on in a folder outside the repository:

  outlines.py  in Blender: the outlines of the states, provinces and Mexico, from the game's map and mod/history/states
  prints.py    here: the flag fitted to each piece, with the terrain's shading
  scene.py     in Blender: the pieces, title, desk and lamp, and the render

The game's map cuts Alaska off at the top, so its outline is the real one, from the United States Census Bureau's
cartographic boundary file cb_2018_us_state_20m (public domain), in assets/workshop/alaska_outline.json.

Writes assets/thumbnail.png (512x512, under the launcher's 1 MB limit). The generator copies it into the mod.
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, game_dir  # noqa: E402

try:
    from PIL import Image, ImageFilter
except ImportError:
    raise SystemExit("This tool needs Pillow: pip install pillow")

SIZE = 512
RENDER = 1280
LIMIT = 1024 * 1024
STEPS = ROOT / "tools" / "thumbnail"
WORK = Path.home() / ".cache" / "divided-states" / "thumbnail"      # not /tmp: the Flatpak has its own
FLATPAK = "org.blender.Blender"
FONTS = ["/usr/share/fonts/noto/NotoSerif-Black.ttf", "/usr/share/fonts/truetype/noto/NotoSerif-Black.ttf"]


def blender(given: str | None) -> list[str]:
    """The command that starts Blender: the one given, else an installed one, else the Flatpak."""
    if given:
        return given.split()
    if shutil.which("blender"):
        return ["blender"]
    if shutil.which("flatpak") and not subprocess.run(["flatpak", "info", FLATPAK], capture_output=True).returncode:
        return ["flatpak", "run", FLATPAK]
    raise SystemExit("Blender was not found: install it, or name its command with --blender")


def step(command: list[str], script: str, *args) -> None:
    run = subprocess.run([*command, str(STEPS / script), *(["--"] if "--python" in command else []), *map(str, args)],
                         capture_output=True, text=True)
    if run.returncode:
        raise SystemExit(f"{script} failed:\n{(run.stdout + run.stderr)[-3000:]}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--blender", help="the command that starts Blender")
    ap.add_argument("--samples", type=int, default=64)
    ap.add_argument("--large", type=Path, help="also keep the full-size render")
    ap.add_argument("--blend", type=Path, help="also keep the scene, to open in Blender")
    ap.add_argument("--out", type=Path, default=ROOT / "assets" / "thumbnail.png")
    args = ap.parse_args()

    typeface = next((f for f in FONTS if Path(f).exists()), None)
    if not typeface:
        raise SystemExit("The title needs the typeface Noto Serif Black")
    WORK.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(typeface, WORK / "title.ttf")                   # a sandboxed Blender cannot see system typefaces
    in_blender = [*blender(args.blender), "-b", "--factory-startup", "--python-exit-code", "1", "--python"]
    step(in_blender, "outlines.py", ROOT, game_dir(), WORK)
    step([sys.executable], "prints.py", game_dir(), WORK)
    render = WORK / "render.png"
    step(in_blender, "scene.py", WORK, render, RENDER, args.samples, *([args.blend.resolve()] if args.blend else []))

    big = Image.open(render).convert("RGB")
    small = big.resize((SIZE, SIZE), Image.LANCZOS).filter(ImageFilter.UnsharpMask(0.6, 45, 0))
    small.save(args.out, optimize=True)
    if args.large:
        shutil.copyfile(render, args.large)
    size = args.out.stat().st_size
    print(f"{args.out}: {size:,} bytes")
    return 0 if size < LIMIT else 1


if __name__ == "__main__":
    raise SystemExit(main())
