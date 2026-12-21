"""Generate the repetitive mod files from data/nations.toml.

Usage:  python tools/generate.py

Reads the base game's state files from your install, so re-run it after a game patch.
Only files listed in data/generated_files.txt are ever deleted or overwritten;
hand-written content elsewhere in mod/ is left alone.
"""
from __future__ import annotations

import re
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import content  # noqa: E402
import splits  # noqa: E402
from common import (  # noqa: E402
    IDEOLOGIES, MANIFEST, MOD, ROOT, VANILLA_TAGS,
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


def write_all() -> None:
    clean_previous()
    for path, data in pending.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)


def clean_previous() -> None:
    if not MANIFEST.exists():
        return
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        p = ROOT / line.strip()
        if line.strip() and p.is_file() and MOD in p.parents:
            p.unlink()


def merged(defaults: dict, nation: dict) -> dict:
    out = dict(defaults)
    out.update(nation)
    names = dict(defaults.get("names", {}))
    names.update(nation.get("names", {}))
    out["names"] = names
    return out


# ---------------------------------------------------------------- states ----

def parse_state(text: str) -> dict:
    vps = [(int(p), int(v)) for p, v in re.findall(r"victory_points\s*=\s*\{\s*(\d+)\s+(\d+)", text)]
    provs = re.search(r"provinces\s*=\s*\{([^}]*)\}", text)
    manpower = re.search(r"manpower\s*=\s*(\d+)", text)
    return {
        "vps": sorted(vps, key=lambda x: -x[1]),
        "provinces": [int(x) for x in provs.group(1).split()] if provs else [],
        "manpower": int(manpower.group(1)) if manpower else 0,
    }


def patch_state(raw: bytes, former: str, tag: str, keep_cores: bool) -> bytes:
    text = raw.decode("latin-1")  # byte-preserving round trip; base files are not all valid UTF-8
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


def leader_block(n: dict) -> str:
    """Starting leader from the table. No portrait yet: the game falls back to a generic one."""
    if not n.get("leader"):
        return ""
    return (
        f"\ncreate_country_leader = {{\n\tname = \"{n['leader']}\"\n\tdesc = \"\"\n"
        f"\tideology = {n.get('leader_ideology', 'liberalism')}\n\ttraits = {{ }}\n}}\n"
    )


# ------------------------------------------------------------------ main ----

def main() -> None:
    table = load_table()
    settings, defaults = table["settings"], table["defaults"]
    prefix, former = settings["file_prefix"], settings["former_owner"]
    nations = {t: merged(defaults, n) for t, n in enabled_nations(table).items()}
    game = game_dir()
    vanilla_states = state_files(game)

    VANILLA_TAGS.write_text("\n".join(sorted(read_vanilla_tags(game))) + "\n", encoding="utf-8", newline="\n")

    emit("descriptor.mod", (
        f'version="{settings["mod_version"]}"\n'
        'tags={\n\t"Alternative History"\n\t"National Focuses"\n}\n'
        f'name="{settings["mod_name"]}"\n'
        f'supported_version="{settings["supported_game_version"]}"\n'
    ))

    # Split states first: their files replace or add to the base game's, and ownership is applied on top.
    split_states, buildings_txt, split_loc = splits.apply(game, vanilla_states)
    state_text = {sid: (src.name, src.read_bytes()) for sid, src in vanilla_states.items()}
    state_text.update({sid: (fname, text.encode("latin-1")) for sid, (fname, text) in split_states.items()})
    pending_states = {sid: state_text[sid] for sid in split_states}
    if buildings_txt:
        emit("map/buildings.txt", buildings_txt)
    if split_loc:
        emit(f"localisation/english/replace/{prefix}_states_l_english.yml",
             "l_english:\n" + "\n".join(split_loc) + "\n", bom=True)

    tag_lines, loc, bookmark_entries = [], [], []
    any_featured = any(n.get("featured") for n in nations.values())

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

        # Territories reusing a base game country keep its history, names and flag: only the land changes hands.
        if n.get("content") == "states_only":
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
        template = f"{adj} Guard"
        units = "".join(
            f'\tdivision = {{\n\t\tname = "{i + 1}. {adj} Guard Division"\n\t\tlocation = {spots[i % len(spots)]}\n'
            f'\t\tdivision_template = "{template}"\n\t\tstart_experience_factor = 0.1\n\t\tstart_equipment_factor = 0.8\n\t}}\n'
            for i in range(count)
        )
        regiments = "".join(f"\t\tinfantry = {{ x = {x} y = {y} }}\n" for x in range(2) for y in range(3))
        emit(f"history/units/{tag}_1936.txt", (
            f'division_template = {{\n\tname = "{template}"\n\tregiments = {{\n{regiments}\t}}\n}}\n\n'
            f"units = {{\n{units}}}\n"
        ), bom=True)

        # Country history
        pops = "".join(f"\t{k} = {v}\n" for k, v in n["popularities"].items())
        techs = "".join(f"\t{t} = 1\n" for t in n["technologies"])
        emit(f"history/countries/{tag} - {fname}.txt", (
            f"capital = {n['capital']}\n\n"
            f'oob = "{tag}_1936"\n\n'
            + (f"add_ideas = {{ {' '.join(n['starting_ideas'])} }}\n\n" if n.get("starting_ideas") else "")
            + f"set_research_slots = {n['research_slots']}\n"
            f"set_stability = {n['stability']}\n"
            f"set_war_support = {n['war_support']}\n"
            f"set_convoys = {n['convoys']}\n\n"
            f"set_technology = {{\n{techs}}}\n\n"
            f"set_politics = {{\n\truling_party = {n['ruling_party']}\n"
            f'\tlast_election = "{n["last_election"]}"\n\telection_frequency = 48\n'
            f"\telections_allowed = {'yes' if n['elections_allowed'] else 'no'}\n}}\n\n"
            f"set_popularities = {{\n{pops}}}\n"
            + leader_block(n)
        ), bom=True)

        # Names
        for ideo in IDEOLOGIES:
            full = n["names"][ideo].format(name=name)
            loc += [f' {tag}_{ideo}: "{full}"', f' {tag}_{ideo}_DEF: "the {full}"', f' {tag}_{ideo}_ADJ: "{adj}"']
        loc += [f' {tag}: "{name}"', f' {tag}_DEF: "{name}"', f' {tag}_ADJ: "{adj}"',
                f' {tag}_{prefix.upper()}_BOOKMARK_DESC: "{name} stands alone. The Union is gone, and every former state must find its own way."']

        # Flags: placeholders for now. Real flag art is a later step.
        for sub, (w, h) in FLAG_SIZES.items():
            emit(f"gfx/flags/{sub}{tag}.tga", tga(w, h, placeholder_flag(n["color"])))

        if any_featured and not n.get("featured"):
            continue  # still playable by clicking it on the map
        bookmark_entries.append(
            f'\t\t"{tag}" = {{\n\t\t\thistory = "{tag}_{prefix.upper()}_BOOKMARK_DESC"\n'
            f"\t\t\tideology = {n['ruling_party']}\n\t\t\tideas = {{ }}\n\t\t\tfocuses = {{ }}\n\t\t}}\n"
        )

    # Name lists for generated generals and advisors. Every new nation borrows the base game's American list
    # for now; per-state lists from the research dossiers can replace it later.
    if tag_lines:
        body = name_list_body(game, former)
        emit(f"common/names/{prefix}_names.txt",
             "".join(f"{line.split(' ')[0]} = {{{body}}}\n\n" for line in tag_lines), bom=True)

    # Focus trees, national spirits, events and the bloc system (tools/content.py).
    built = content.Content(game, emit, prefix,
                            {t: n for t, n in nations.items() if n.get("content") != "states_only"}, state_text)
    built.build()
    for w in built.warnings:
        print("warning:", w)
    if built.errors:
        raise SystemExit("Content problems:\n  " + "\n  ".join(built.errors))

    for sname, raw in pending_states.values():
        emit(f"history/states/{sname}", raw)

    if tag_lines:
        emit(f"common/country_tags/{prefix}_countries.txt", "\n".join(tag_lines) + "\n")

    first = next(t for t, n in nations.items() if n.get("featured") or not any_featured)
    key = prefix.upper()
    emit(f"common/bookmarks/{prefix}_bookmark.txt", (
        "bookmarks = {\n\tbookmark = {\n"
        f'\t\tname = "{key}_BOOKMARK_NAME"\n\t\tdesc = "{key}_BOOKMARK_DESC"\n'
        '\t\tdate = 1936.1.1.12\n\t\tpicture = "GFX_select_date_1936"\n'
        f'\t\tdefault_country = "{first}"\n\n'
        + "".join(bookmark_entries)
        + f'\t\t"---" = {{\n\t\t\thistory = "{key}_BOOKMARK_OTHER_DESC"\n\t\t}}\n\n'
        "\t\teffect = {\n\t\t\trandomize_weather = 22345\n\t\t}\n\t}\n}\n"
    ))
    loc += [
        f' {key}_BOOKMARK_NAME: "{settings["mod_name"]}"',
        f' {key}_BOOKMARK_DESC: "The Depression broke the Union. In 1936 every state is a nation of its own."',
        f' {key}_BOOKMARK_OTHER_DESC: "Pick any state from the map."',
    ]
    emit(f"localisation/english/{prefix}_l_english.yml", "l_english:\n" + "\n".join(loc) + "\n", bom=True)

    write_all()
    MANIFEST.write_text(
        "\n".join(sorted(p.relative_to(ROOT).as_posix() for p in written)) + "\n", encoding="utf-8", newline="\n"
    )
    print(f"Generated {len(written)} files for {len(nations)} nation(s) from {game}")


if __name__ == "__main__":
    main()
