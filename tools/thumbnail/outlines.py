"""Trace the thumbnail's pieces from the game's province map. Runs in Blender, for its numpy (tools/make_thumbnail.py).

Arguments: the repository, the game, the work folder. Writes outlines.json (rings of map pixels by tag) and the
terrain's shading for each part of the map, relief_*.raw. A window (four numbers) and a list of tags may follow, to trace
those alone over another part of the map (tools/make_region_images.py).
"""
import json
import re
import sys
from pathlib import Path

import numpy as np

ARGS = sys.argv[sys.argv.index("--") + 1:]
ROOT, GAME, WORK = map(Path, ARGS[:3])
ONLY = ARGS[7].split(",") if len(ARGS) > 7 else None
WIDTH, HEIGHT = 5632, 2048
MAIN, HAWAII = (690, 1890, 150, 900), (300, 460, 925, 1100)         # the parts of the map in use: x and y, from and to
if ONLY:
    MAIN = tuple(map(int, ARGS[3:7]))
STATES = """TEX MTA CAL MCH NEV ORE WYO CLR NMX MIN IDA ARZ NDK SDK UTA WSH KNS NEB MSO OKL WSC NYK IOW ILL OHI GRG
ARK PEN FLA NCA ALA MSP LOU TEN VIR KTY MNE IDN SCA WVA DIN VMT NHA MAS NJE MRY CNT DEL FED RIS""".split()
PROVINCES = "BCL ABA SKW MNB ONT QUE NBR NVS PEI NFL".split()
# marching squares: the edges (0 top, 1 right, 2 bottom, 3 left) a line joins, for each pattern of corners inside
JOINS = {1: [(3, 2)], 2: [(2, 1)], 3: [(3, 1)], 4: [(1, 0)], 5: [(3, 0), (1, 2)], 6: [(2, 0)], 7: [(3, 0)],
         8: [(0, 3)], 9: [(0, 2)], 10: [(0, 1), (2, 3)], 11: [(0, 1)], 12: [(1, 3)], 13: [(1, 2)], 14: [(2, 3)]}


def bitmap(name: str, channels: int):
    # a redrawn map in the work folder, or the mod's own, comes before the game's
    raw = next(p for p in (WORK / name, ROOT / "mod" / "map" / name, GAME / "map" / name) if p.exists()).read_bytes()
    start = int.from_bytes(raw[10:14], "little")
    return np.frombuffer(raw, np.uint8, WIDTH * HEIGHT * channels, start).reshape(HEIGHT, WIDTH, channels)[::-1]


def province_ids():
    bgr = bitmap("provinces.bmp", 3).astype(np.int64)
    ids = {}
    for line in (GAME / "map" / "definition.csv").read_text("latin-1").splitlines():
        f = line.split(";")
        if len(f) > 4:
            ids[int(f[1]) << 16 | int(f[2]) << 8 | int(f[3])] = int(f[0])
    colours, where = np.unique(bgr[..., 2] << 16 | bgr[..., 1] << 8 | bgr[..., 0], return_inverse=True)
    return np.array([ids.get(int(c), 0) for c in colours])[where.reshape(HEIGHT, WIDTH)]


def owned() -> dict[str, list[int]]:
    """Each country's provinces at the start: the mod's own states, and Mexico's from the game."""
    out: dict[str, list[int]] = {}
    for folder, only in ((ROOT / "mod", None), (GAME, "MEX")):
        for path in sorted((folder / "history" / "states").glob("*.txt")):
            text = path.read_text("latin-1")
            owner = re.search(r"\bowner\s*=\s*(\w{3})", text)
            provinces = re.search(r"provinces\s*=\s*\{([^}]*)\}", text)
            if owner and provinces and (only is None or owner[1] == only):
                out.setdefault(owner[1], []).extend(map(int, provinces[1].split()))
    return out


def blur(a, sigma: float):
    r = int(3 * sigma) + 1
    x = np.arange(-r, r + 1)
    k = np.exp(-x * x / (2 * sigma * sigma))
    k /= k.sum()
    for axis in (0, 1):
        a = np.apply_along_axis(lambda v: np.convolve(np.pad(v, r, mode="edge"), k, "valid"), axis, a)
    return a


def rings(f, level: float) -> list:
    """The closed lines along which the field f crosses the level."""
    inside = f > level
    corners = inside[:-1, :-1] * 8 + inside[:-1, 1:] * 4 + inside[1:, 1:] * 2 + inside[1:, :-1] * 1

    def point(y, x, edge):
        p, q = {0: ((x, y), (x + 1, y)), 1: ((x + 1, y), (x + 1, y + 1)), 2: ((x, y + 1), (x + 1, y + 1)),
                3: ((x, y), (x, y + 1))}[edge]
        a, b = f[p[1], p[0]], f[q[1], q[0]]
        t = (level - a) / (b - a)
        return round(p[0] + t * (q[0] - p[0]), 5), round(p[1] + t * (q[1] - p[1]), 5)

    after = {}
    for y, x in zip(*np.nonzero((corners > 0) & (corners < 15))):
        for a, b in JOINS[int(corners[y, x])]:
            after[point(y, x, a)] = point(y, x, b)
    out = []
    while after:
        start, at = after.popitem()
        ring = [start]
        while at != start and at in after:
            ring.append(at)
            at = after.pop(at)
        out.append(np.array(ring))
    return out


def area(ring) -> float:
    x, y = ring.T
    return 0.5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y)


def trace(mask, window, least: float) -> list:
    """The smoothed outline of the mask within the window, without lakes, or islands under a share of the largest."""
    x0, x1, y0, y1 = window
    part = mask[y0:y1, x0:x1]
    count, pad = int(part.sum()), 9
    scale, small = 2 if count > 9000 else 4, count < 1200
    part = np.pad(part, pad)
    ys, xs = np.nonzero(part)
    top, left = ys.min() - pad, xs.min() - pad
    part = part[top:ys.max() + pad + 1, left:xs.max() + pad + 1]
    found = rings(blur(np.kron(part, np.ones((scale, scale))), (2.2 if small else 4.0) * scale / 4),
                  0.55 if small else 0.60)
    areas = [area(r) for r in found]
    largest = max(areas, key=abs)
    out = []
    for ring, a in zip(found, areas):
        if a * largest < 0 or abs(a) < max(16 * scale * scale, abs(largest) * least):
            continue
        ring = ring[::3 if scale == 4 else 2] if len(ring) > 60 else ring
        out.append(((ring + 0.5) / scale + [left - pad + x0, top - pad + y0]).round(3).tolist())
    return out


ids, land = province_ids(), owned()
pieces = {tag: trace(np.isin(ids, land[tag]), MAIN, 0.02) for tag in ONLY or [*STATES, *PROVINCES, "MEX"]}
if not ONLY:
    pieces["ALK"] = json.loads((ROOT / "assets" / "workshop" / "alaska_outline.json").read_text())
    pieces["HAW"] = trace(np.isin(ids, land["HAW"]), HAWAII, 0.004)
(WORK / "outlines.json").write_text(json.dumps(pieces))

heights = bitmap("heightmap.bmp", 1)[..., 0].astype(float)
for name, (x0, x1, y0, y1) in (("main", MAIN), ("HAW", HAWAII)):
    down, right = np.gradient(blur(heights[y0:y1, x0:x1], 0.8))
    (np.clip(0.5 - (right + down) * 0.09, 0, 1) * 255).astype(np.uint8).tofile(WORK / f"relief_{name}.raw")
