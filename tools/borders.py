"""Move borders between provinces, as listed in data/borders.toml.

Gives the generator the base game's map files with the new borders: provinces.bmp, unitstacks.txt, and the lines of buildings.txt
and railways.txt that stood on the ground that changed hands. Everything that asks which province a point is in (tools/splits.py)
reads the redrawn bitmap.
"""
from __future__ import annotations

import functools
import struct
import tomllib
from pathlib import Path

from common import DATA

PORT_STACKS = {19, 20}        # of unitstacks.txt: ships in the harbour and off it


@functools.cache
def load() -> dict:
    """data/borders.toml, or an empty table if there is none."""
    path = DATA / "borders.toml"
    if not path.exists():
        return {}
    with open(path, "rb") as fh:
        return tomllib.load(fh)


@functools.cache
def redrawn(game: Path) -> tuple[bytes, dict[int, set[tuple[int, int]]], dict[tuple[int, int], int]]:
    """provinces.bmp with the new borders, the (x, z) pixels of each province redrawn, and whose each pixel was before."""
    raw = bytearray((game / "map" / "provinces.bmp").read_bytes())
    colours = {}
    for line in (game / "map" / "definition.csv").read_text(encoding="latin-1").splitlines():
        p = line.split(";")
        if len(p) > 4 and p[0].isdigit():
            colours[int(p[0])] = bytes((int(p[3]), int(p[2]), int(p[1])))
    offset = struct.unpack_from("<I", raw, 10)[0]
    width, height = struct.unpack_from("<ii", raw, 18)
    row = (width * 3 + 3) & ~3
    now: dict[int, set[tuple[int, int]]] = {}
    before: dict[tuple[int, int], int] = {}
    for r in load().get("redraw", []):
        pair = {colours[r["west"]]: r["west"], colours[r["east"]]: r["east"]}
        x0, z0 = (int(v) for v in r["west_center"])
        for z in range(max(0, z0 - 60), min(height, z0 + 60)):
            for x in range(max(0, x0 - 60), min(width, x0 + 60)):
                i = offset + z * row + x * 3
                was = pair.get(bytes(raw[i:i + 3]))
                if was is None:
                    continue
                start = [at for low, at in r["from"] if z >= low][-1]
                to = r["east"] if x >= start else r["west"]
                before[x, z] = was
                now.setdefault(to, set()).add((x, z))
                raw[i:i + 3] = colours[to]
    return bytes(raw), now, before


def bitmap(game: Path) -> bytes:
    """The game's provinces.bmp with the borders redrawn."""
    return redrawn(game)[0]


def inside(pixels: set[tuple[int, int]], x: float, z: float) -> tuple[float, float]:
    """The point itself if it lies in the province, or the nearest one that does."""
    if (int(x), int(z)) in pixels:
        return x, z
    px, pz = min(pixels, key=lambda p: ((p[0] + .5 - x) ** 2 + (p[1] + .5 - z) ** 2, p))
    return px + .5, pz + .5


def unitstacks(game: Path) -> str:
    """unitstacks.txt: the stacks of both provinces move with the middle of the province, and the harbours change hands."""
    text = (game / "map" / "unitstacks.txt").read_bytes().decode("latin-1")
    end = "\r\n" if "\r\n" in text else "\n"
    lines = text.split(end)
    pixels = redrawn(game)[1]
    for r in load().get("redraw", []):
        middle = {r["west"]: r["west_center"], r["east"]: r["east_center"]}
        coast = {r["west"]: r["west_coast"], r["east"]: r["east_coast"]}
        found = {}
        for i, line in enumerate(lines):
            f = line.split(";")
            if len(f) > 5 and f[0].isdigit() and int(f[0]) in middle:
                found[int(f[0]), int(f[1])] = i, f
        old = {p: [float(found[p, 0][1][k]) for k in (2, 4)] for p in middle}
        ports = [found[p, s] for p in middle for s in PORT_STACKS]
        moved = {}
        for (p, stack), (i, f) in found.items():
            if stack in PORT_STACKS:            # take the base game's ship from the harbour that is now this province's
                source = min((q for _, q in ports if int(q[1]) == stack), key=lambda q: (float(q[2]) - coast[p][0]) ** 2 + (float(q[4]) - coast[p][1]) ** 2)
                moved[i] = ";".join([f[0], f[1], *source[2:6], *f[6:]])
                continue
            x, z = (float(f[k]) - old[p][n] + middle[p][n] for n, k in enumerate((2, 4)))
            x, z = inside(pixels[p], x, z)
            moved[i] = ";".join([f[0], f[1], f"{x:.2f}", f[3], f"{z:.2f}", *f[5:]])
        for i, line in moved.items():
            lines[i] = line
    return end.join(lines)


def buildings(game: Path, lines: list[str], state_level: set[str]) -> list[str]:
    """buildings.txt: one site of each kind for each province, on its own ground."""
    _, pixels, before = redrawn(game)
    out = list(lines)
    for r in load().get("redraw", []):
        pair = (r["west"], r["east"])
        middle = dict(zip(pair, (r["west_center"], r["east_center"])))
        coast = dict(zip(pair, (r["west_coast"], r["east_coast"])))
        kinds: dict[str, list[tuple[int, list[str]]]] = {}
        for i, line in enumerate(lines):
            f = line.split(";")
            if len(f) < 7 or f[1] in state_level:
                continue
            if f[6].strip().isdigit() and int(f[6]) in pair and int(f[6]) > 0:      # a floating harbour names its province
                x, z = float(f[2]), float(f[4])
                f[6] = str(min(pair, key=lambda p: (coast[p][0] - x) ** 2 + (coast[p][1] - z) ** 2))
                out[i] = ";".join(f)
            elif (int(float(f[2])), int(float(f[4]))) in before:
                kinds.setdefault(f[1], []).append((i, f))
        for kind, sites in kinds.items():
            if len(sites) != 2:
                raise SystemExit(f"data/borders.toml: expected two {kind} sites in the provinces {pair}, found {len(sites)}")
            homes = [next(p for p in pair if (int(float(f[2])), int(float(f[4]))) in pixels[p]) for _, f in sites]
            if homes[0] == homes[1]:            # one stays, the other goes to the province that has none
                lacking = next(p for p in pair if p != homes[0])
                i, f = max(sites, key=lambda s: (float(s[1][2]) - middle[homes[0]][0]) ** 2 + (float(s[1][4]) - middle[homes[0]][1]) ** 2)
                f[2], f[4] = (f"{v:.2f}" for v in inside(pixels[lacking], *middle[lacking]))
                out[i] = ";".join(f)
    return out


def railways(text: str) -> str:
    """railways.txt, with the lines that crossed the old border laid over the new one."""
    lines = text.splitlines()
    for rail in load().get("railway", []):
        hits = [i for i, line in enumerate(lines) if [int(n) for n in line.split()[2:] if n.isdigit()] == rail["old"]]
        if len(hits) != 1:
            raise SystemExit(f"data/borders.toml: the railway {rail['old']} is not in the base game's map/railways.txt")
        lines[hits[0]] = " ".join(map(str, [lines[hits[0]].split()[0], len(rail["new"]), *rail["new"]]))
    return "\n".join(lines) + "\n"
