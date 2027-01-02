"""Split base game states into new ones, as described in data/splits.toml.

Produces, for the generator:
  - the text of every part's state history file (the first part reuses the parent's file name, so it replaces it)
  - a rewritten map/buildings.txt with building positions for the new states
  - localisation for the new state names and victory points

Standard library only. The province bitmap is read directly to tell which province a building sits in.
"""
from __future__ import annotations

import re
import struct
import tomllib
from pathlib import Path

import borders
from common import DATA


def load_splits() -> dict:
    """data/splits.toml, or an empty table if there is none."""
    path = DATA / "splits.toml"
    if not path.exists():
        return {"split": [], "split_names": {}}
    with open(path, "rb") as fh:
        return tomllib.load(fh)


# ---------------------------------------------------------------- map data ----

class ProvinceMap:
    """Answers 'which province is at map position (x, z)' from provinces.bmp and definition.csv."""

    def __init__(self, game: Path):
        colour_to_id = {}
        for line in (game / "map" / "definition.csv").read_text(encoding="latin-1").splitlines():
            parts = line.split(";")
            if len(parts) > 4 and parts[0].isdigit():
                colour_to_id[(int(parts[1]), int(parts[2]), int(parts[3]))] = int(parts[0])
        self.colour_to_id = colour_to_id
        raw = borders.bitmap(game)
        offset = struct.unpack_from("<I", raw, 10)[0]
        self.width, height = struct.unpack_from("<ii", raw, 18)
        bpp = struct.unpack_from("<H", raw, 28)[0]
        if bpp != 24 or height <= 0:
            raise SystemExit("provinces.bmp is not the expected 24-bit bottom-up bitmap")
        self.height = height
        self.row = (self.width * 3 + 3) & ~3
        self.raw, self.offset = raw, offset

    def at(self, x: float, z: float) -> int | None:
        # Bottom-up bitmap: row 0 is the bottom of the map, which matches the game's z axis.
        xi, zi = int(x), int(z)
        if not (0 <= x <= self.width - 1 and 0 <= z <= self.height - 1):
            return None   # off the map: a building placed there crashes the game as it starts (Alaska reaches the edge)
        i = self.offset + zi * self.row + xi * 3
        b, g, r = self.raw[i], self.raw[i + 1], self.raw[i + 2]
        return self.colour_to_id.get((r, g, b))


def nearest_inside(pmap: "ProvinceMap", provinces: set[int], x: float, z: float) -> tuple[float, float]:
    """The point nearest (x, z), on a one-pixel grid, that lies in one of the provinces."""
    for r in range(0, 200):
        ring = [(dx, dz) for dx in range(-r, r + 1) for dz in (-r, r)] + \
               [(dx, dz) for dz in range(-r + 1, r) for dx in (-r, r)]
        hits = [(x + dx, z + dz) for dx, dz in ring if pmap.at(x + dx, z + dz) in provinces]
        if hits:
            return min(hits, key=lambda h: (h[0] - x) ** 2 + (h[1] - z) ** 2)
    raise SystemExit(f"No province of {sorted(provinces)} within 200 pixels of ({x}, {z})")


def unit_positions(game: Path) -> dict[int, tuple[float, float, float]]:
    """A representative point (x, height, z) per province, from map/unitstacks.txt."""
    out = {}
    for line in borders.unitstacks(game).splitlines():
        p = line.split(";")
        if len(p) > 4 and p[1] == "0":
            out[int(p[0])] = (float(p[2]), float(p[3]), float(p[4]))
    return out


# ------------------------------------------------------------ state parsing ----

def block(text: str, key: str) -> str | None:
    """Contents of the first `key = { ... }` block, braces balanced."""
    m = re.search(rf"\b{key}\s*=\s*\{{", text)
    if not m:
        return None
    depth, i = 1, m.end()
    while depth and i < len(text):
        depth += text[i] == "{"
        depth -= text[i] == "}"
        i += 1
    return text[m.end():i - 1]


def strip_comments(text: str) -> str:
    return re.sub(r"#[^\n]*", "", text)


def parse_parent(text: str) -> dict:
    clean = strip_comments(text)
    history = block(clean, "history") or ""
    # Dated entries (the base game's 1939 start) are dropped: the mod has only its 1936 bookmark, and
    # tools/forces.py ignores them for the same reason. Ohio and Michigan carry one each.
    for m in reversed(list(re.finditer(r"\d{4}\.\d+\.\d+\s*=\s*\{", history))):
        depth, k = 1, m.end()
        while depth and k < len(history):
            depth += history[k] == "{"
            depth -= history[k] == "}"
            k += 1
        history = history[:m.start()] + history[k:]
    buildings = block(history, "buildings") or ""
    # Province blocks can nest (Norfolk's naval headquarters carries an `allowed` block), so match braces.
    province_buildings = {}
    for m in re.finditer(r"\b(\d+)\s*=\s*\{", buildings):
        if any(s <= m.start() < e for s, e in province_buildings.values()):
            continue
        depth, k = 1, m.end()
        while depth and k < len(buildings):
            depth += buildings[k] == "{"
            depth -= buildings[k] == "}"
            k += 1
        province_buildings[int(m.group(1))] = (m.start(), k)
    province_buildings = {pid: buildings[buildings.index("{", s) + 1:e - 1].strip()
                          for pid, (s, e) in province_buildings.items()}
    infra = re.search(r"infrastructure\s*=\s*(\d+)", buildings)
    get = lambda pat: (re.search(pat, clean) or [None, None])[1]  # noqa: E731
    return {
        "owner": re.search(r"owner\s*=\s*(\w+)", history).group(1),
        "cores": re.findall(r"add_core_of\s*=\s*(\w+)", history),
        "claims": re.findall(r"add_claim_by\s*=\s*(\w+)", history),
        "vps": {int(p): int(v) for p, v in re.findall(r"victory_points\s*=\s*\{\s*(\d+)\s+(\d+)", history)},
        "infrastructure": int(infra.group(1)) if infra else 1,
        "province_buildings": province_buildings,
        "provinces": [int(x) for x in (block(clean, "provinces") or "").split()],
        "manpower": int(get(r"manpower\s*=\s*(\d+)")),
        "local_supplies": get(r"local_supplies\s*=\s*([\d.]+)"),
        "resources": {k: round(float(v)) for k, v in re.findall(r"(\w+)\s*=\s*([\d.]+)", block(clean, "resources") or "")},
        "max_factor": get(r"buildings_max_level_factor\s*=\s*([\d.]+)"),
    }


def state_text(part: dict, parent: dict, manpower: int) -> str:
    lines = [f"state={{", f"\tid={part['id']}", f'\tname="STATE_{part["id"]}"', f"\tmanpower = {manpower}",
             f"\tstate_category = {part['state_category']}", ""]
    if part.get("resources"):
        lines += ["\tresources={"] + [f"\t\t{k}={v}" for k, v in part["resources"].items()] + ["\t}", ""]
    lines += ["\thistory={", f"\t\towner = {parent['owner']}"]
    for c in dict.fromkeys(parent["cores"]):
        lines.append(f"\t\tadd_core_of = {c}")
    for c in dict.fromkeys(parent["claims"]):
        lines.append(f"\t\tadd_claim_by = {c}")
    lines += ["\t\tbuildings = {", f"\t\t\tinfrastructure = {parent['infrastructure']}"]
    lines += [f"\t\t\t{k} = {v}" for k, v in part.get("buildings", {}).items()]
    for pid in part["provinces"]:
        if pid in parent["province_buildings"]:
            body = " ".join(parent["province_buildings"][pid].split())
            lines.append(f"\t\t\t{pid} = {{ {body} }}")
    lines.append("\t\t}")
    vps = {p: v for p, v in parent["vps"].items() if p in part["provinces"]}
    vps.update({int(p): v for p, v in part.get("victory_points", {}).items()})
    for p, v in sorted(vps.items(), key=lambda kv: -kv[1]):
        lines.append(f"\t\tvictory_points = {{ {p} {v} }}")
    lines += ["\t}", "", "\tprovinces={", "\t\t" + " ".join(map(str, part["provinces"])), "\t}"]
    if parent["max_factor"]:
        lines.append(f"\tbuildings_max_level_factor={parent['max_factor']}")
    if parent["local_supplies"]:
        lines.append(f"\tlocal_supplies={parent['local_supplies']}")
    lines.append("}")
    return "\n".join(lines) + "\n"


# ----------------------------------------------------------------- the split ----

def apply(game: Path, vanilla_states: dict[int, Path]) -> tuple[dict[int, tuple[str, str]], str | None, list[str]]:
    """Returns ({state_id: (file name, text)}, new buildings.txt or None, localisation lines)."""
    config = load_splits()
    splits = config.get("split", [])
    if not splits:
        return {}, None, []

    first_new = max(vanilla_states) + 1
    # Provinces on the sea, from definition.csv's coastal column. Lake shores do not count: in the first 0.7 run the
    # game crashed on day one with a dockyard in Western New York, whose only shore is Lake Erie.
    coastal = set()
    for line in (game / "map" / "definition.csv").read_text(encoding="latin-1").splitlines():
        cols = line.split(";")
        if len(cols) > 5 and cols[0].isdigit() and cols[5].strip().lower() == "true":
            coastal.add(int(cols[0]))
    new_ids: list[tuple[int, str]] = []   # (id, name) of every part after the first, checked once all are read
    states: dict[int, tuple[str, str]] = {}
    loc: list[str] = []
    part_of: dict[int, int] = {}      # province -> part state id
    split_parents: dict[int, dict] = {}
    balance: dict[str, int] = {}      # resources of all parts less those of their parents

    for sp in splits:
        pid = sp["parent"]
        src = vanilla_states.get(pid)
        if src is None:
            raise SystemExit(f"Split parent state {pid} not found in the game install")
        parent = parse_parent(src.read_text(encoding="latin-1"))
        parts = sp["part"]
        if parts[0]["id"] != pid:
            raise SystemExit(f"Split of {pid}: the first part must keep the parent's ID")
        listed = [p for part in parts for p in part["provinces"]]
        if sorted(listed) != sorted(parent["provinces"]):
            missing = set(parent["provinces"]) - set(listed)
            extra = set(listed) - set(parent["provinces"])
            dupes = {p for p in listed if listed.count(p) > 1}
            raise SystemExit(f"Split of {pid}: provinces do not match the parent. "
                             f"Missing {sorted(missing)}, not in parent {sorted(extra)}, listed twice {sorted(dupes)}")
        for k, v in parent["resources"].items():
            balance[k] = balance.get(k, 0) - v
        for part in parts:
            for k, v in part.get("resources", {}).items():
                balance[k] = balance.get(k, 0) + v
        counted = sum(p["population"] for p in parts if p.get("in_parent", True))
        for part in parts:
            if part is not parts[0]:
                new_ids.append((part["id"], part["name"]))
            if part["capital"] not in part["provinces"]:
                raise SystemExit(f"Split of {pid}: capital of '{part['name']}' is not one of its provinces")
            if part.get("buildings", {}).get("dockyard") and not coastal & set(part["provinces"]):
                raise SystemExit(f"Split of {pid}: '{part['name']}' has a dockyard but no province on the sea")
            manpower = (round(parent["manpower"] * part["population"] / counted)
                        if part.get("in_parent", True) else part["population"])
            fname = src.name if part is parts[0] else f"{part['id']}-{part['name']}.txt"
            states[part["id"]] = (fname, state_text(part, parent, manpower))
            loc.append(f' STATE_{part["id"]}: "{part["name"]}"')
            for p in part["provinces"]:
                part_of[p] = part["id"]
        split_parents[pid] = {"parts": parts, "parent": parent}

    # Until 1.6.1 a split whose parts named no resources lost the parent's without a word: Pennsylvania had no coal or steel.
    lost = {k: -v for k, v in balance.items() if v < 0}
    if lost:
        raise SystemExit(f"data/splits.toml: the parts have less than their base game states: {lost}. Name them in `resources`")

    # New state IDs continue the base game's numbering with no gaps. They need not follow file order, so a split
    # can gain a part later (Maryland's Delaware, Missouri's St. Louis) without renumbering the states after it.
    ids = sorted(i for i, _ in new_ids)
    if ids != list(range(first_new, first_new + len(ids))):
        dupes = sorted({i for i in ids if ids.count(i) > 1})
        missing = sorted(set(range(first_new, first_new + len(ids))) - set(ids))
        raise SystemExit(f"data/splits.toml: new state IDs must run from {first_new} with no gaps or repeats "
                         f"(repeated {dupes}, missing {missing})")

    for prov, name in config.get("split_names", {}).items():
        loc.append(f' VICTORY_POINTS_{prov}: "{name}"')

    return states, rewrite_buildings(game, split_parents, part_of), loc


# Building types whose map positions belong to the state as a whole (one set per state, such as factory slots).
# Everything else in map/buildings.txt is placed per province (bunkers, supply nodes, naval bases, harbours).
STATE_LEVEL = {
    "air_base", "anti_air_building", "arms_factory", "dockyard", "fuel_silo", "industrial_complex",
    "nuclear_reactor_spawn", "radar_station", "rocket_site_spawn", "stronghold_network", "synthetic_refinery",
    "mega_gun_emplacement", "dam_spawn", "locks_spawn",
}


def rewrite_buildings(game: Path, split_parents: dict, part_of: dict[int, int]) -> str:
    """Re-home each split parent's building positions. Province-level entries go to the part that owns the
    province they sit in; each part gets its own set of state-level entries, moved to its capital."""
    pmap = ProvinceMap(game)
    upos = unit_positions(game)
    src = borders.buildings(game, (game / "map" / "buildings.txt").read_text(encoding="latin-1").splitlines(), STATE_LEVEL)
    out: list[str] = []
    by_parent: dict[int, list[list[str]]] = {}
    for line in src:
        f = line.split(";")
        if len(f) >= 6 and f[0].isdigit() and int(f[0]) in split_parents:
            by_parent.setdefault(int(f[0]), []).append(f)
        else:
            out.append(line)

    for pid, entries in by_parent.items():
        parts = split_parents[pid]["parts"]
        parent_provs = split_parents[pid]["parent"]["provinces"]
        groups: dict[str, list[list[str]]] = {}
        for f in entries:
            groups.setdefault(f[1], []).append(f)
        # Province-level entries resolve by the land province they name (floating harbours) or sit on.
        # Any left over out at sea go to whichever part owns the nearest entry that resolved on land.
        anchors = []
        for r in (r for t_, rows in groups.items() if t_ not in STATE_LEVEL for r in rows):
            p = pmap.at(float(r[2]), float(r[4]))
            if p in parent_provs:
                anchors.append((float(r[2]), float(r[4]), part_of[p]))
        for btype, rows in groups.items():
            if btype not in STATE_LEVEL:
                for r in rows:
                    x, z = float(r[2]), float(r[4])
                    p = pmap.at(x, z)
                    named = int(r[6]) if len(r) > 6 and r[6].strip().isdigit() else None
                    if named in parent_provs:   # floating harbours name their land province here
                        owner = part_of[named]
                    elif p in parent_provs:
                        owner = part_of[p]
                    elif anchors:
                        owner = min(anchors, key=lambda a: (a[0] - x) ** 2 + (a[1] - z) ** 2)[2]
                    else:
                        owner = part_of[province_of(pmap, upos, parent_provs, x, z)]
                    out.append(";".join([str(owner)] + r[1:]))
            else:
                cx = sum(float(r[2]) for r in rows) / len(rows)
                cz = sum(float(r[4]) for r in rows) / len(rows)
                home = part_of[province_of(pmap, upos, parent_provs, cx, cz)]
                for part in parts:
                    if part["id"] == home:
                        # The part that keeps the parent's positions loses those that now sit in another part.
                        inside = set(part["provinces"])
                        for r in rows:
                            x, z = float(r[2]), float(r[4])
                            if pmap.at(x, z) not in inside:
                                x, z = nearest_inside(pmap, inside, x, z)
                                r = r[:2] + [f"{x:.2f}", r[3], f"{z:.2f}"] + r[5:]
                            out.append(";".join([str(home)] + r[1:]))
                        continue
                    tx, ty, tz = upos.get(part["capital"]) or upos[next(p for p in part["provinces"] if p in upos)]
                    for r in rows:
                        x = float(r[2]) - cx + tx
                        z = float(r[4]) - cz + tz
                        # The game aborts on the first day if an air base or rocket site sits outside its state, and
                        # a part's capital can be near enough a border for the moved block to cross it (Green Bay's
                        # air base landed on a Lake Michigan province of Michigan's). A point that leaves the part
                        # moves to the nearest point inside it.
                        if pmap.at(x, z) not in part["provinces"]:
                            x, z = nearest_inside(pmap, set(part["provinces"]), x, z)
                        out.append(";".join([str(part["id"]), r[1], f"{x:.2f}", f"{ty:.2f}", f"{z:.2f}"] + r[5:]))
    # The game checks these sites against their state when a game starts and aborts if one is outside it.
    checked = {"air_base", "rocket_site_spawn", "mega_gun_emplacement"}
    provinces_of = {part["id"]: set(part["provinces"]) for sp in split_parents.values() for part in sp["parts"]}
    for line in out:
        f = line.split(";")
        if len(f) >= 6 and f[1] in checked and f[0].isdigit() and int(f[0]) in provinces_of:
            if pmap.at(float(f[2]), float(f[4])) not in provinces_of[int(f[0])]:
                raise SystemExit(f"map/buildings.txt: the {f[1]} site of state {f[0]} is outside the state")
    return "\n".join(out) + "\n"


def province_of(pmap: ProvinceMap, upos: dict, candidates: list[int], x: float, z: float) -> int:
    """The candidate province at (x, z), or the nearest one if the point falls just outside them."""
    p = pmap.at(x, z)
    if p in candidates:
        return p
    known = [c for c in candidates if c in upos]
    return min(known, key=lambda c: (upos[c][0] - x) ** 2 + (upos[c][2] - z) ** 2)
