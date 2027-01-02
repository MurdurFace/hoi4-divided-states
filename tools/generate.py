"""Build the whole mod: everything in mod/, from data/ and the installed game.

Usage:  python tools/generate.py

This file does the map, the countries' own files (definition, history, starting army, flag, names) and the start
screen. Focus trees, events and every system beyond that are in tools/content.py, which runs one module for each.
docs/architecture.md explains how the parts fit together.

It reads many files of the base game, so run it again after a game patch. The checks run before anything in mod/ is
written, so a failed one leaves mod/ as it was. Each build deletes the files listed in data/generated_files.txt and the
other languages' folders in mod/localisation/, then writes them all again.
"""
from __future__ import annotations

import re
import tomllib
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import borders
import canada
import content  # noqa: E402
import forces  # noqa: E402
import guard  # noqa: E402
import requirements  # noqa: E402
import secessions  # noqa: E402
import hubs  # noqa: E402
import splits  # noqa: E402
import languages  # noqa: E402
import start_screen  # noqa: E402
import unit_names  # noqa: E402
from common import (  # noqa: E402
    ordinal, unit_name,
    DATA, IDEOLOGIES, MANIFEST, MOD, ROOT, VANILLA_TAGS,
    enabled_nations, game_dir, load_table, read_vanilla_tags, state_files,
)

BOM = "﻿"
written: list[Path] = []
pending: dict[Path, bytes] = {}


def emit(rel: str, text: str | bytes, bom: bool = False) -> None:
    """Queue a file. Nothing touches the mod folder until write_all(), after every check has passed."""
    path = MOD / rel
    # The game requires a byte-order mark on localisation files and rejects it in some script folders
    # (common/ideas fails to load with one), so the rule is decided here by file type, not by the caller.
    bom = path.suffix == ".yml"
    data = text if isinstance(text, bytes) else ((BOM if bom else "") + text).encode("utf-8")
    pending[path] = data
    if path not in written:
        written.append(path)
    elif rel.startswith(("common/ideas/", "events/")):     # two tools with one file name: the second would silently win
        raise SystemExit(f"{rel} is written twice")


def write_all() -> None:
    """Delete the files of the last build and write the new ones."""
    clean_previous()
    for path, data in pending.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)


def clean_previous() -> None:
    """Delete the files that data/generated_files.txt lists, and nothing outside mod/."""
    if not MANIFEST.exists():
        return
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        p = ROOT / line.strip()
        if line.strip() and p.is_file() and MOD in p.parents:
            p.unlink()


def merged(defaults: dict, nation: dict) -> dict:
    """A nation's table on top of the defaults. `names` is merged key by key."""
    out = dict(defaults)
    out.update(nation)
    names = dict(defaults.get("names", {}))
    names.update(nation.get("names", {}))
    out["names"] = names
    return out


# ---------------------------------------------------------------- states ----

def parse_state(text: str) -> dict:
    """The victory points (largest first), provinces and manpower in a state's history file."""
    vps = [(int(p), int(v)) for p, v in re.findall(r"victory_points\s*=\s*\{\s*(\d+)\s+(\d+)", text)]
    provs = re.search(r"provinces\s*=\s*\{([^}]*)\}", text)
    manpower = re.search(r"manpower\s*=\s*(\d+)", text)
    return {
        "vps": sorted(vps, key=lambda x: -x[1]),
        "provinces": [int(x) for x in provs.group(1).split()] if provs else [],
        "manpower": int(manpower.group(1)) if manpower else 0,
    }


def patch_state(raw: bytes, former: str, tag: str, keep_cores: bool) -> bytes:
    """A state's history file with `tag` as owner and core instead of `former`; `keep_cores` leaves the former owner's core beside
    it."""
    text = raw.decode("latin-1")  # byte-preserving round trip; base files are not all valid UTF-8
    text = re.sub(r"(?m)^[ \t]*#[ \t]*add_core_of\b[^\n]*\n", "", text)  # Alaska's core is commented out in the base game
    text, n = re.subn(rf"(\bowner\s*=\s*){former}\b", rf"\g<1>{tag}", text)
    if n == 0:
        raise SystemExit(f"State file has no 'owner = {former}' to replace for {tag}")
    if keep_cores:
        text = re.sub(rf"(\badd_core_of\s*=\s*){former}\b", rf"\g<1>{former}\n\t\tadd_core_of = {tag}", text, count=1)
    elif re.search(rf"\badd_core_of\s*=\s*{tag}\b", text):
        text = re.sub(rf"[ \t]*\badd_core_of\s*=\s*{former}\b[ \t]*\r?\n", "", text)
    else:
        text, c = re.subn(rf"(\badd_core_of\s*=\s*){former}\b", rf"\g<1>{tag}", text)
        if c == 0:
            text = re.sub(rf"(\bowner\s*=\s*{tag}\b)", rf"\g<1>\n\t\tadd_core_of = {tag}", text, count=1)
    return text.encode("latin-1")


# ----------------------------------------------------------------- flags ----

def tga(width: int, height: int, pixel) -> bytes:
    """Uncompressed 32-bit TGA, the format the game expects for flags."""
    header = struct.pack("<BBBHHBHHHHBB", 0, 0, 2, 0, 0, 0, 0, 0, width, height, 32, 8)
    rows = bytearray()
    for y in range(height - 1, -1, -1):  # bottom-up
        for x in range(width):
            r, g, b = pixel(x / width, y / height)
            rows += bytes((b, g, r, 255))
    return header + bytes(rows)


def advisor_card(photo: bytes) -> bytes:
    """A leader's photograph (156x210) shrunk to fit an advisor's slot, 65x67 like the game's own, on a clear ground."""
    pw, ph = struct.unpack("<HH", photo[12:16])
    w, h, cw, ch, left, low = 65, 67, 48, 65, 6, 1
    rows = bytearray(w * h * 4)
    for y in range(ch):
        for x in range(cw):
            box = [18 + 4 * (j * pw + i) for j in range(y * ph // ch, (y + 1) * ph // ch)
                   for i in range(x * pw // cw, (x + 1) * pw // cw)]
            at = 4 * ((y + low) * w + x + left)
            rows[at:at + 4] = bytes(sum(photo[k + n] for k in box) // len(box) for n in range(4))
    return struct.pack("<BBBHHBHHHHBB", 0, 0, 2, 0, 0, 0, 0, 0, w, h, 32, 8) + bytes(rows)


def placeholder_flag(color: list[int]):
    """Plain field in the nation's colour with a white band, until a real flag is supplied."""
    def pixel(u: float, v: float):
        return (255, 255, 255) if 0.38 <= v < 0.62 else tuple(color)
    return pixel


FLAG_SIZES = {"": (82, 52), "medium/": (41, 26), "small/": (10, 7)}


def auto_color(tag: str) -> list[int]:
    """A stable colour per tag, so adding or reordering nations never recolours the others."""
    import colorsys
    import zlib
    n = zlib.crc32(tag.encode())
    h = ((n % 1000) * 0.618034) % 1.0
    s = 0.55 + 0.25 * ((n >> 10) % 3) / 2
    v = 0.60 + 0.25 * ((n >> 12) % 3) / 2
    return [round(c * 255) for c in colorsys.hsv_to_rgb(h, s, v)]


def name_list_body(game: Path, source_tag: str) -> str:
    """The body of a base game country's name list (given names and surnames for generated characters)."""
    text = (game / "common" / "names" / "00_names.txt").read_text(encoding="utf-8-sig", errors="replace")
    m = re.search(rf"^{source_tag}\s*=\s*\{{", text, re.M)
    if not m:
        raise SystemExit(f"No name list for {source_tag} in the base game")
    depth, i = 1, m.end()
    while depth and i < len(text):
        depth += text[i] == "{"
        depth -= text[i] == "}"
        i += 1
    return text[m.end():i - 1]


def find_workshop_id(settings: dict) -> str:
    """The Steam Workshop ID must survive regeneration, or the next upload creates a duplicate page.
    Taken from data/nations.toml (workshop_id), or else from the remote_file_id the launcher writes into a
    descriptor after the first upload."""
    if settings.get("workshop_id"):
        return str(settings["workshop_id"])
    candidates = [MOD / "descriptor.mod"]
    try:
        from common import user_dir
        candidates.append(user_dir() / "mod" / f"{settings['file_prefix']}_dev.mod")
    except SystemExit:
        pass
    for c in candidates:
        if c.exists():
            text = c.read_text(encoding="utf-8", errors="replace")
            bad = re.search(r'remote_file_id\s*=\s*"([^"]*)"', text)
            if bad and not bad.group(1).isdigit():
                print(f"warning: {c.name} has remote_file_id=\"{bad.group(1)}\", which is not a Workshop ID (they are "
                      "all digits). It is dropped; the launcher must not be given anything in its Workshop ID field "
                      "on a first upload.")
            m = re.search(r'remote_file_id\s*=\s*"?(\d+)"?', text)
            if m:
                print(f"Workshop ID {m.group(1)} found in {c.name}: add workshop_id = \"{m.group(1)}\" to "
                      "[settings] in data/nations.toml so it is kept for good.")
                return m.group(1)
    return ""


def country_names(tag: str, name: str, n: dict) -> list[str]:
    """Localisation for a country's name, definite name and adjective under each ideology."""
    adj, out = n["adjective"], []
    for ideo in IDEOLOGIES:
        full = n["names"][ideo].format(name=name)
        out += [f' {tag}_{ideo}: "{full}"', f' {tag}_{ideo}_DEF: "the {full}"', f' {tag}_{ideo}_ADJ: "{adj}"']
    return out + [f' {tag}: "{name}"', f' {tag}_DEF: "{name}"', f' {tag}_ADJ: "{adj}"']


def emit_territory_forces(game: Path, tag: str, n: dict, federal) -> None:
    """A territory that keeps its base game country gets that country's history plus the federal forces
    based on its soil, and the technology their templates need."""
    army = federal.army.get(tag)
    raw = next((game / "history" / "countries").glob(f"{tag} - *.txt")).read_bytes().decode("utf-8-sig")
    own = re.sub(r"(?m)^capital = \d+", f"capital = {n['capital']}", raw, count=1)
    if own != raw and not (army or tag in federal.naval or tag in federal.air):   # its capital lies in another country
        emit(f"history/countries/{next((game / 'history' / 'countries').glob(f'{tag} - *.txt')).name}", own)
    if not (army or tag in federal.naval or tag in federal.air):
        return
    src = next((game / "history" / "countries").glob(f"{tag} - *.txt"))
    extra = ["", "# Federal forces based in the territory when the Union dissolved (tools/forces.py)",
             "set_technology = { tech_support = 1 tech_engineers = 1 tech_recon = 1 gw_artillery = 1 marines = 1 }"]
    if n.get("history_script"):
        extra.append(n["history_script"].strip())
    if army:
        extra.append(f'oob = "{tag}_1936"')
        emit(f"history/units/{tag}_1936.txt",
             "".join(f"division_template = {{{body}}}\n\n" for body in army["templates"].values())
             + "units = {\n" + "\n".join(army["divisions"]) + "\n}\n")
    if tag in federal.naval or tag in federal.air:
        extra.append(federal.history_blocks(tag))
    emit(f"history/countries/{src.name}", src.read_bytes().decode("utf-8-sig") + "\n".join(extra) + "\n")


def print_force_summary(federal) -> None:
    """Print what each nation inherited of the federal forces, and what was left out."""
    import re as _re
    rows = []
    for tag in sorted(set(federal.army) | set(federal.naval) | set(federal.air)):
        div = len(federal.army.get(tag, {}).get("divisions", []))
        ships = sum(len(_re.findall(r"\bship\s*=", f)) for f in federal.naval.get(tag, {}).get("mtg", []))
        planes = sum(int(a) for w in federal.air.get(tag, {}).get("bba", []) for a in _re.findall(r"amount\s*=\s*(\d+)", w))
        rows.append(f"  {tag}: {div} divisions, {ships} ships, {planes} aircraft")
    print("Federal forces inherited:\n" + "\n".join(rows))
    if federal.dropped:
        print(f"Federal forces dropped ({len(federal.dropped)}, outside the mod's nations):")
        for d in federal.dropped:
            print("  " + d)


def leader_block(n: dict) -> str:
    """Starting leader from the table. Without a portrait the game falls back to a generic one."""
    if not n.get("leader"):
        return ""
    return (
        f"\ncreate_country_leader = {{\n\tname = \"{n['leader']}\"\n\tdesc = \"\"\n"
        + (f"\tpicture = {n['portrait']}\n" if n.get("portrait") else "")
        + f"\tideology = {n.get('leader_ideology', 'liberalism')}\n\ttraits = {{ }}\n}}\n"
    )


# ------------------------------------------------------------------ main ----

def main() -> None:
    """The whole build, in order (docs/architecture.md): map, forces, content, one pass over the nations, the Canadian
    provinces, and the texts that need everything else. Nothing is written to mod/ until the end."""
    table = load_table()
    settings, defaults = table["settings"], table["defaults"]
    prefix, former = settings["file_prefix"], settings["former_owner"]
    nations = {t: merged(defaults, n) for t, n in enabled_nations(table).items()}
    game = game_dir()
    vanilla_states = state_files(game)

    VANILLA_TAGS.write_text("\n".join(sorted(read_vanilla_tags(game))) + "\n", encoding="utf-8", newline="\n")

    workshop_id = find_workshop_id(settings)
    emit("descriptor.mod", (
        f'version="{settings["mod_version"]}"\n'
        'tags={\n\t"Alternative History"\n\t"National Focuses"\n\t"Map"\n}\n'
        f'name="{settings["mod_name"]}"\n'
        'picture="thumbnail.png"\n'
        f'supported_version="{settings["supported_game_version"]}"\n'
        + ("dependencies={\n" + "".join(f'\t"{m}"\n' for m in settings["load_after"]) + "}\n" if settings.get("load_after") else "")
        + (f'remote_file_id="{workshop_id}"\n' if workshop_id else "")
    ))
    thumb = ROOT / "assets" / "thumbnail.png"
    if thumb.exists():
        emit("thumbnail.png", thumb.read_bytes())

    # Split states first: their files replace or add to the base game's, and ownership is applied on top.
    split_states, buildings_txt, split_loc = splits.apply(game, vanilla_states)
    state_text = {sid: (src.name, src.read_bytes()) for sid, src in vanilla_states.items()}
    state_text.update({sid: (fname, text.encode("latin-1")) for sid, (fname, text) in split_states.items()})
    pending_states = {sid: state_text[sid] for sid in split_states}
    if buildings_txt:
        emit("map/buildings.txt", buildings_txt)
    if borders.load():                          # provinces with another border (tools/borders.py)
        emit("map/provinces.bmp", borders.bitmap(game))
        emit("map/unitstacks.txt", borders.unitstacks(game).encode("latin-1"))
    if split_loc:
        emit(f"localisation/english/replace/{prefix}_states_l_english.yml",
             "l_english:\n" + "\n".join(split_loc) + "\n", bom=True)

    # Supply hubs in the capitals (tools/hubs.py).
    regions = {tag: set(parse_state(state_text[n["capital"]][1].decode("latin-1"))["provinces"])
               for tag, n in {**nations, **canada.load()["nations"]}.items() if n["states"] and n["capital"] in n["states"]}
    nodes_txt, railways_txt = hubs.apply(game, regions)
    emit("map/supply_nodes.txt", nodes_txt)
    emit("map/railways.txt", railways_txt)

    # Who owns each state and province at game start, for sharing out the federal forces (tools/forces.py).
    state_owner: dict[int, str | None] = {}
    for sid, (_, raw) in state_text.items():
        m = re.search(r"\bowner\s*=\s*(\w+)", raw.decode("latin-1"))
        state_owner[sid] = m.group(1) if m else None
    for tag, n in nations.items():
        for sid in n["states"]:
            state_owner[sid] = tag
    province_owner: dict[int, str | None] = {}
    for sid, (_, raw) in state_text.items():
        provs = re.search(r"provinces\s*=\s*\{([^}]*)\}", raw.decode("latin-1"))
        for p in (provs.group(1).split() if provs else []):
            province_owner[int(p)] = state_owner[sid]
    receivers = set(nations) - set(settings.get("forces_exclude", []))
    federal = forces.ForceSplit(game, province_owner, receivers)
    federal.run(state_owner)
    corrections = DATA / "forces.toml"
    if corrections.exists():
        with open(corrections, "rb") as fh:
            problems = federal.apply_corrections(tomllib.load(fh))
        if problems:
            raise SystemExit("data/forces.toml problems:\n  " + "\n  ".join(problems))
    guard_data = guard.load()
    problems = guard.check(guard_data, nations)
    if problems:
        raise SystemExit("data/guard.toml problems:\n  " + "\n  ".join(problems))
    unit_data = unit_names.load()
    canadians = canada.load()["nations"]
    problems = unit_names.check(unit_data, nations, canadians)
    if problems:
        raise SystemExit("data/unit_names.toml problems:\n  " + "\n  ".join(problems))
    names_text, unit_loc = unit_names.build(unit_data, nations, [t for t in nations if t in guard_data["guard"]], canadians)
    emit(f"common/units/names_divisions/{prefix}_names_divisions.txt", names_text)
    emit(f"localisation/english/{prefix}_units_l_english.yml", "l_english:\n" + "\n".join(unit_loc) + "\n", bom=True)
    naval_bases = {int(p) for _, raw in state_text.values()
                   for p in re.findall(r"\b(\d+)\s*=\s*\{[^{}]*\bnaval_base\s*=\s*[1-9]", raw.decode("latin-1"))}
    force_problems = federal.verify()
    for tag, kinds in federal.naval.items():
        for fleet in kinds["mtg"] + kinds["legacy"]:
            base = int(re.search(r"naval_base\s*=\s*(\d+)", fleet).group(1))
            if base not in naval_bases:
                force_problems.append(f"{tag}: a fleet is based at province {base}, which has no naval base")
    if force_problems:
        raise SystemExit("Federal force problems:\n  " + "\n  ".join(force_problems))

    # Leader portraits from assets/portraits/ (tools/import_portraits.py): a sprite per photo, used automatically by
    # any leader without an explicit portrait.
    sprites = []
    for tag, n in nations.items():
        photo = ROOT / "assets" / "portraits" / f"{tag}.tga"
        if photo.exists() and n.get("leader") and not n.get("portrait"):
            emit(f"gfx/leaders/{prefix}/{tag}.tga", photo.read_bytes())
            n["portrait"] = f"GFX_portrait_{prefix}_{tag}"
            sprites.append(f'\tspriteType = {{\n\t\tname = "{n["portrait"]}"\n'
                           f'\t\ttexturefile = "gfx/leaders/{prefix}/{tag}.tga"\n\t}}')
    advisors = {ch["portrait"].removeprefix(f"GFX_portrait_{prefix}_") for _, d in content.load_dir("characters")
                for ch in d.get("character", []) if "advisor" in ch and "portrait" in ch and "portrait_small" not in ch}
    # The other leaders' photographs, TAG_name.tga, which data/characters/TAG.toml names itself.
    for photo in sorted((ROOT / "assets" / "portraits").glob("???_*.tga")):
        emit(f"gfx/leaders/{prefix}/{photo.name}", photo.read_bytes())
        sprites.append(f'\tspriteType = {{\n\t\tname = "GFX_portrait_{prefix}_{photo.stem}"\n'
                       f'\t\ttexturefile = "gfx/leaders/{prefix}/{photo.name}"\n\t}}')
        if photo.stem in advisors:
            emit(f"gfx/leaders/{prefix}/{photo.stem}_small.tga", advisor_card(photo.read_bytes()))
            sprites.append(f'\tspriteType = {{\n\t\tname = "GFX_portrait_{prefix}_{photo.stem}_small"\n'
                           f'\t\ttexturefile = "gfx/leaders/{prefix}/{photo.stem}_small.tga"\n\t}}')
    if sprites:
        emit(f"interface/{prefix}_portraits.gfx", "spriteTypes = {\n" + "\n".join(sprites) + "\n}\n")

    # Focus trees, national spirits, events and the bloc system (tools/content.py). Built before the nations,
    # because each nation's history needs the starting spirits it defines.
    built = content.Content(game, emit, prefix,
                            {t: n for t, n in nations.items() if n.get("content") != "states_only"}, state_text)
    built.build()
    for w in built.warnings:
        print("warning:", w)
    if built.errors:
        raise SystemExit("Content problems:\n  " + "\n  ".join(built.errors))

    tag_lines, loc = [], []
    vanilla_loc: list[str] = []   # names of base game countries, which only a file in replace/ can change

    for tag, n in nations.items():
        name = n["name"]
        fname = re.sub(r"[^A-Za-z0-9 ]", "", name)

        # State ownership
        info = {}
        for sid in n["states"]:
            if sid not in state_text:
                raise SystemExit(f"{tag}: state {sid} not found in the game install or data/splits.toml")
            sname, raw = state_text[sid]
            info[sid] = parse_state(raw.decode("latin-1"))
            pending_states[sid] = (sname, patch_state(raw, former, tag, settings["keep_former_cores"]))

        # Territories reusing a base game country keep its history, names and flag: only the land changes hands,
        # plus any federal forces based there.
        if n.get("content") == "states_only":
            emit_territory_forces(game, tag, n, federal)
            if "adjective" in n:   # a territory with content of its own (data/world/<TAG>.toml) also has names of its own
                vanilla_loc += country_names(tag, name, n)
                for ideo, (short, long) in n.get("parties", {}).items():
                    vanilla_loc += [f' {tag}_{ideo}_party: "{short}"', f' {tag}_{ideo}_party_long: "{long}"']
            for sub in FLAG_SIZES:   # a flag of its own in assets/flags/, over the base game's and that of its democrats
                art = ROOT / "assets" / "flags" / sub / f"{tag}.tga"
                if art.exists():
                    emit(f"gfx/flags/{sub}{tag}.tga", art.read_bytes())
                    emit(f"gfx/flags/{sub}{tag}_democratic.tga", art.read_bytes())
            continue
        adj = n["adjective"]
        n["color"] = n.get("color") or auto_color(tag)

        # Country definition
        if not n.get("vanilla_tag"):
            tag_lines.append(f'{tag} = "countries/{fname}.txt"')
            r, g, b = n["color"]
            emit(f"common/countries/{fname}.txt", (
                f'graphical_culture = {n["graphical_culture"]}\n'
                f'graphical_culture_2d = {n["graphical_culture_2d"]}\n\n'
                f"color = rgb {{ {r} {g} {b} }}\n"
            ))

        # Starting army
        manpower = sum(i["manpower"] for i in info.values())
        count = n.get("divisions") or max(n["min_divisions"], min(n["max_divisions"], manpower // n["manpower_per_division"]))
        spots = [p for sid in n["states"] for p, _ in info[sid]["vps"]] or info[n["capital"]]["provinces"][:1]
        # Federal divisions based here count towards the state's army; state Guard divisions make up the rest.
        received = federal.army.get(tag, {"templates": {}, "divisions": []})
        if tag in guard_data.get("guard", {}):
            # The state's own Guard from data/guard.toml replaces the formula and the base game's Guard divisions.
            kept = [d for d in received["divisions"] if guard.NG_MARK not in d and guard_data["guard"][tag].get("federal", True)]
            used = {t for d in kept for t in re.findall(r'division_template\s*=\s*"([^"]+)"', d)}
            templates, units, _ = guard.army(guard_data, tag, unit_name(n), spots, manpower,
                                             {"militia": unit_names.militia_group(tag), "infantry": unit_names.infantry_group(unit_data, tag)},
                                             unit_names.numbers(unit_data, tag), unit_names.militia_base(unit_data, tag))
            # The Army's own template gets the state's names too: the AI builds its later divisions from it.
            own = unit_names.infantry_group(unit_data, tag)
            templates += "".join(f"division_template = {{" + (f"\n\tdivision_names_group = {own}" if own and "cavalry" not in body else "") + f"{body}}}\n\n"
                                 for name, body in received["templates"].items() if name in used)
            units += "".join(d + "\n" for d in kept)
        else:
            count = max(n["min_divisions"] - len(received["divisions"]), count - len(received["divisions"]), 0)
            template = f"{adj} Guard"
            units = "".join(
                f'\tdivision = {{\n\t\tname = "{ordinal(i + 1)} {unit_name(n)} Guard Division"\n\t\tlocation = {spots[i % len(spots)]}\n'
                f'\t\tdivision_template = "{template}"\n\t\tstart_experience_factor = 0.1\n\t\tstart_equipment_factor = 0.8\n\t}}\n'
                for i in range(count)
            ) + "".join(d + "\n" for d in received["divisions"])
            regiments = "".join(f"\t\tinfantry = {{ x = {x} y = {y} }}\n" for x in range(2) for y in range(3))
            templates = ((f'division_template = {{\n\tname = "{template}"\n\tregiments = {{\n{regiments}\t}}\n}}\n\n' if count else "")
                         + "".join(f"division_template = {{{body}}}\n\n" for body in received["templates"].values()))
        emit(f"history/units/{tag}_1936.txt", templates + f"units = {{\n{units}}}\n")

        # Country history
        pops = "".join(f"\t{k} = {v}\n" for k, v in n["popularities"].items())
        techs = "".join(f"\t{t} = 1\n" for t in n["technologies"])
        emit(f"history/countries/{tag} - {fname}.txt", (
            f"capital = {n['capital']}\n\n"
            f'oob = "{tag}_1936"\n\n'
            + (f"add_ideas = {{ {' '.join(n.get('starting_ideas', []) + built.start_ideas.get(tag, []))} }}\n\n"
               if n.get("starting_ideas") or built.start_ideas.get(tag) else "")
            + f"set_research_slots = {n['research_slots']}\n"
            f"set_stability = {n['stability']}\n"
            f"set_war_support = {n['war_support']}\n"
            f"set_convoys = {n['convoys']}\n\n"
            f"set_technology = {{\n{techs}}}\n\n"
            f"set_politics = {{\n\truling_party = {n['ruling_party']}\n"
            f'\tlast_election = "{n["last_election"]}"\n\telection_frequency = 48\n'
            f"\telections_allowed = {'yes' if n['elections_allowed'] else 'no'}\n}}\n\n"
            f"set_popularities = {{\n{pops}}}\n"
            + ("" if tag in built.character_leader else leader_block(n))
            + ("\n" + "\n".join(built.character_history[tag]) + "\n" if built.character_history.get(tag) else "")
            + ("\n" + n["history_script"].strip() + "\n" if n.get("history_script") else "")
            + ("\n# Inherited federal ship and aircraft designs\n" + federal.history_blocks(tag) + "\n"
               if tag in federal.naval or tag in federal.air else "")
        ))

        # Names
        (vanilla_loc if n.get("vanilla_tag") else loc).extend(country_names(tag, name, n))
        for ideo, (short, long) in n.get("parties", {}).items():
            vanilla_loc += [f' {tag}_{ideo}_party: "{short}"', f' {tag}_{ideo}_party_long: "{long}"']

        # Flags: the 1936 flag from assets/flags/ (tools/import_flags.py); a nation with no flag on record draws its
        # `flag` design (as data/secessions.toml does, tools/secessions.py); otherwise a placeholder.
        for sub, (w, h) in FLAG_SIZES.items():
            art = ROOT / "assets" / "flags" / sub / f"{tag}.tga"
            if n.get("vanilla_tag") and not art.exists():
                continue   # the base game's own flags stand
            pixel = secessions.flag_pixel(n["flag"], w / h) if n.get("flag") else placeholder_flag(n["color"])
            emit(f"gfx/flags/{sub}{tag}.tga", art.read_bytes() if art.exists() else tga(w, h, pixel))

    # Name lists for generated generals and advisors. Every new nation borrows the base game's American list
    # for now; per-state lists from the research dossiers can replace it later.
    if tag_lines:
        body = name_list_body(game, former)
        emit(f"common/names/{prefix}_names.txt",
             "".join(f"{line.split(' ')[0]} = {{{body}}}\n\n" for line in tag_lines), bom=True)

    def flag_art(tag: str, n: dict, draw) -> None:
        for sub, (w, h) in FLAG_SIZES.items():
            art = ROOT / "assets" / "flags" / sub / f"{tag}.tga"
            emit(f"gfx/flags/{sub}{tag}.tga", art.read_bytes() if art.exists() else
                 tga(w, h, draw(n["flag"], w / h) if n.get("flag") else placeholder_flag(n["color"])))

    canada.build(game, emit, prefix, state_text, pending_states, flag_art, name_list_body, built, unit_data)

    with open(ROOT / "data" / "works.toml", "rb") as fh:
        first = {sid: tag for tag, sid in tomllib.load(fh)["start"].items()}
    for sid, (sname, raw) in pending_states.items():
        if sid in first:
            raw = raw.decode("latin-1") if isinstance(raw, bytes) else raw
            if "industrial_complex" in raw or sid not in nations[first[sid]]["states"]:
                raise SystemExit(f"data/works.toml [start]: region {sid} has a factory already, or is not {first[sid]}'s")
            raw = re.sub(r"(\n(\s*)buildings\s*=\s*\{)", r"\1\n\2\tindustrial_complex = 1", raw, count=1)
        emit(f"history/states/{sname}", raw)

    # Naval and air orders of battle for every nation that inherited ships or aircraft.
    for tag, kinds in federal.naval.items():
        for kind, fleets in kinds.items():
            emit(f"history/units/{tag}_1936_naval_{kind}.txt", "units = {\n" + "\n".join(fleets) + "\n}\n")
    for tag, kinds in federal.air.items():
        for kind, wings in kinds.items():
            emit(f"history/units/{tag}_1936_air_{kind}.txt", "air_wings = {\n" + "\n".join(wings) + "\n}\n")
    print_force_summary(federal)

    if tag_lines:
        emit(f"common/country_tags/{prefix}_countries.txt", "\n".join(tag_lines) + "\n")

    # The base game's own start dates list the USA, which no longer exists. Replace their files with empty ones
    # so only this mod's start date is offered.
    for f in (game / "common" / "bookmarks").glob("*.txt"):
        emit(f"common/bookmarks/{f.name}",
             f"# Emptied by {settings['mod_name']}: the base game's start dates list the USA, which no longer exists.\n")

    # The country selection screen (data/start_screen.toml).
    script = {p.relative_to(MOD).as_posix(): d.decode("utf-8-sig") for p, d in pending.items() if p.suffix == ".txt"}
    bookmark, words = start_screen.build(script, prefix,
                                         (game / "common/bookmarks/the_gathering_storm.txt").read_bytes().decode("utf-8-sig"))
    emit(f"common/bookmarks/{prefix}_bookmark.txt", bookmark)
    loc += words
    gui = "interface/frontendgamesetupview.gui"
    emit(gui, start_screen.window((game / gui).read_bytes().decode("utf-8-sig").replace("\r\n", "\n"), prefix))
    if vanilla_loc:
        emit(f"localisation/english/replace/{prefix}_names_l_english.yml", "l_english:\n" + "\n".join(vanilla_loc) + "\n", bom=True)
    emit(f"localisation/english/{prefix}_l_english.yml", "l_english:\n" + "\n".join(loc) + "\n", bom=True)

    # Readable words for the flags and numbers that requirements show (data/requirements.toml).
    text = {p.relative_to(MOD).as_posix(): d.decode("utf-8") for p, d in pending.items()
            if p.suffix == ".txt" and p.relative_to(MOD).parts[0] == "common"}
    changed, words = requirements.build(text)
    for rel, body in changed.items():
        emit(rel, body)
    emit(f"localisation/english/{prefix}_requirements_l_english.yml",
         "l_english:\n" + "".join(f' {k}: "{v}"\n' for k, v in sorted(words.items())))

    write_all()
    languages.write()
    MANIFEST.write_text(
        "\n".join(sorted(p.relative_to(ROOT).as_posix() for p in written)) + "\n", encoding="utf-8", newline="\n"
    )
    print(f"Generated {len(written)} files for {len(nations)} nation(s) from {game}")


if __name__ == "__main__":
    main()
