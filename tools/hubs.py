"""Give the capitals a supply hub, as listed in data/hubs.toml.

Produces map/supply_nodes.txt and map/railways.txt: the base game's, with the new hubs and the lines that join them to
the network. The positions of the hubs on the map are already in map/buildings.txt, which has one for every land province.
"""
from __future__ import annotations

import collections
import re
import tomllib
from pathlib import Path

import borders
from common import DATA
from splits import ProvinceMap, unit_positions


def neighbors(pmap: ProvinceMap, at: tuple[float, float, float], province: int, reach: int = 80) -> set[int]:
    """The provinces that share a border with this one, read from the bitmap around its center."""
    x0, z0 = int(at[0]), int(at[2])
    found: collections.Counter = collections.Counter()
    for x in range(x0 - reach, x0 + reach):
        for z in range(z0 - reach, z0 + reach):
            a = pmap.at(x, z)
            for b in (pmap.at(x + 1, z), pmap.at(x, z + 1)):
                if a != b and province in (a, b):
                    found[b if a == province else a] += 1
    return {p for p, n in found.items() if p and n >= 2}


def apply(game: Path, regions: dict[str, set[int]]) -> tuple[str, str]:
    """`regions`: the provinces of each country's capital region at the start. Returns supply_nodes.txt and railways.txt."""
    with open(DATA / "hubs.toml", "rb") as fh:
        config = tomllib.load(fh)
    nodes_txt = (game / "map" / "supply_nodes.txt").read_text(encoding="latin-1").rstrip()
    nodes = {int(m) for m in re.findall(r"(?m)^\d+\s+(\d+)", nodes_txt)}
    lines = [line.rstrip() for line in borders.railways((game / "map" / "railways.txt").read_text(encoding="latin-1")).splitlines()]
    kept = [[int(n) for n in line.split()] for line in lines if re.match(r"\d+\s+\d+", line)]
    railed = {p for line in kept for p in line[2:]}
    pmap, spots = ProvinceMap(game), unit_positions(game)

    hubs = config["hubs"]
    for tag, provinces in regions.items():
        if tag not in hubs and tag not in config["without"] and not provinces & nodes:
            raise SystemExit(f"data/hubs.toml: the capital region of {tag} has no supply hub. Add one, or list {tag} in `without`")
    laid = []
    for tag, hub in hubs.items():
        if hub["province"] not in regions.get(tag, set()):
            raise SystemExit(f"data/hubs.toml: province {hub['province']} is not in the capital region of {tag}")
        for path in hub.get("rail", []):
            for a, b in zip(path, path[1:]):
                if b not in neighbors(pmap, spots[a], a):
                    raise SystemExit(f"data/hubs.toml: {tag}'s line runs from {a} to {b}, which do not touch")
            laid.append(path)
    # Join the lines up from the base game's network outwards, so that no hub is left on a line of its own.
    waiting = list(laid)
    while waiting:
        joined = [path for path in waiting if railed & set(path)]
        if not joined:
            raise SystemExit(f"data/hubs.toml: these lines touch no other railway: {waiting}")
        railed |= {p for path in joined for p in path}
        waiting = [path for path in waiting if path not in joined]
    for tag, hub in hubs.items():
        if hub["province"] not in railed:
            raise SystemExit(f"data/hubs.toml: the hub of {tag} is on no railway. Give it a `rail`")

    # A capital supplies its country through the lines that leave it: where all of them are of the lowest level, as at
    # Raleigh, they are raised to the level of the rest.
    level = config["level"]
    capitals = {hub["province"] for hub in hubs.values()}
    best = {p: max((line[0] for line in kept if p in line[2:]), default=level) for p in capitals}
    poor = {p for p, n in best.items() if n < level}
    for line in kept:
        if poor & set(line[2:]):
            line[0] = level
    kept += [[level, len(path), *path] for path in laid]
    new = [hub["province"] for hub in hubs.values() if hub["province"] not in nodes]
    return ("\n".join([nodes_txt, *(f"1 {p}" for p in new)]) + "\n",
            "\n".join(" ".join(map(str, line)) for line in kept) + "\n")
