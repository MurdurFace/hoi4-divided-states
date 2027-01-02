"""Put the Canadian provinces and Newfoundland on the map (docs/design/canada.md, section 5).

Nine provinces start as subjects of Ottawa, which is itself a dominion of Britain; Newfoundland starts under Britain, as
it was. The base game sets Britain's subjects in Britain's own history file, and making a country a subject can release
its subjects, so that file is rewritten here: the provinces are bound just after Canada has joined the Allies. Nobody
has yet seen a subject of a subject at the start of a game, so an on_startup check logs how each one stands and repairs
the ones that are not bound.

Reads data/canada.toml. Writes the provinces' countries, history, militia, names and flags, new history files for
Canada and Britain, Canada's orders of battle without the provinces' militia, and the start check.
"""
from __future__ import annotations

import re
import tomllib

import unit_names
from common import DATA, IDEOLOGIES

PROVINCE = "autonomy_dsa_province"
NAMED = ("Province", "Dominion", "Commonwealth", "State", "Corporate", "Crown", "Credit", "Workers'", "Fishermen's")

# From the base game's Canadian order of battle, without its division name groups, which only Canada can use.
TEMPLATES = {
    "District Militia": [("infantry", x, y) for x in range(3) for y in range(3)],
    "Cavalry Militia": [("cavalry", 0, y) for y in range(3)],
    "Militia Detachment": [("infantry", 0, y) for y in range(3)],
}


def load() -> dict:
    """data/canada.toml, with the defaults filled in for each province."""
    with open(DATA / "canada.toml", "rb") as fh:
        table = tomllib.load(fh)
    table["nations"] = {t: table["defaults"] | n for t, n in table["nations"].items()}
    return table


def article(full: str) -> str:
    return f"the {full}" if full.startswith(NAMED) else full


def own_state(raw: bytes, former: str, tag: str) -> bytes:
    """Hand a state file to a province. Canada keeps its core on a province's land, since the federation claims the whole
    country; Newfoundland was not Canada's, so it loses the Canadian core the base game gives it."""
    text = raw.decode("latin-1")
    text, n = re.subn(rf"\bowner\s*=\s*{former}\b", f"owner = {tag}", text)
    if n != 1:
        raise SystemExit(f"data/canada.toml: {tag} takes a state that {former} does not own")
    drop = rf"{tag}|CAN" if former == "ENG" else tag
    text = re.sub(rf"[ \t]*\badd_core_of\s*=\s*(?:{drop})\b[ \t]*\r?\n", "", text)
    return re.sub(rf"(\bowner = {tag}\b)", rf"\1\n\t\tadd_core_of = {tag}", text).encode("latin-1")


def replace_once(text: str, pattern: str, new: str, where: str) -> str:
    text, n = re.subn(pattern, lambda _: new, text, flags=re.M)
    if n != 1:
        raise SystemExit(f"tools/canada.py: expected one match for {pattern!r} in {where}, found {n}")
    return text


def union_flag(u: float, v: float) -> tuple[int, int, int]:
    """The Union Flag, simply drawn, for the corner of an ensign. u and v run from 0 to 1."""
    if abs(u - 0.5) < 0.06 or abs(v - 0.5) < 0.10:
        return 200, 16, 46
    if abs(u - 0.5) < 0.10 or abs(v - 0.5) < 0.17:
        return 255, 255, 255
    off = min(abs(u - v), abs(u - (1 - v)))
    return (200, 16, 46) if off < 0.04 else (255, 255, 255) if off < 0.11 else (1, 33, 105)


def flag_pixel(spec: dict, aspect: float):
    """A province's flag, drawn here: an ensign with a shield in its fly, or a saltire (data/canada.toml, `flag`)."""
    field, shield = tuple(spec["field"]), spec.get("shield")
    chief, saltire = tuple(spec.get("chief", field)), spec.get("saltire")

    def pixel(u: float, v: float):
        at = 0.5 if saltire else 0.75
        if shield:
            x, y = (u - at) * aspect, v - 0.5          # a heater shield, with a white edge
            for size, inside in ((0.20, True), (0.24, False)):
                if -size < y < size * 1.35 and abs(x) < size * (1 if y < 0.02 else max(0, 1 - (y / (size * 1.35)) ** 2) ** 0.6):
                    return (chief if y < -size * 0.35 else tuple(shield)) if inside else (255, 255, 255)
        if saltire:
            return tuple(saltire) if min(abs(u - v), abs(u - (1 - v))) < 0.10 else field
        return union_flag(u * 2, v * 2) if u < 0.5 and v < 0.5 else field
    return pixel


def militia(n: dict, names_group: str = "") -> str:
    """A province's order of battle. Its infantry templates name later divisions from `names_group` (data/unit_names.toml)."""
    out = []
    for name in dict.fromkeys(t for _, _, t in n["militia"]):
        body = "".join(f"\t\t{kind} = {{ x = {x} y = {y} }}\n" for kind, x, y in TEMPLATES[name])
        group = f"\tdivision_names_group = {names_group}\n" if names_group and TEMPLATES[name][0][0] == "infantry" else ""
        out.append(f'division_template = {{\n\tname = "{name}"\n{group}\tregiments = {{\n{body}\t}}\n}}\n\n')
    out.append("units = {\n")
    for name, place, template in n["militia"]:
        out.append(f'\tdivision = {{\n\t\tname = "{name}"\n\t\tlocation = {place}\n\t\tdivision_template = "{template}"\n'
                   f"\t\tstart_experience_factor = 0.2\n\t\tstart_equipment_factor = 0.3\n\t}}\n")
    return "".join(out) + "}\n"


def federal_militia(text: str, keep: int, home: int, where: str) -> str:
    """Canada's order of battle with only the division based at `keep`, moved to `home`."""
    out, i, kept = [], 0, 0
    for m in re.finditer(r"^[ \t]*division\s*=\s*\{", text, re.M):
        depth, k = 1, m.end()
        while depth:
            depth += (text[k] == "{") - (text[k] == "}")
            k += 1
        block = text[m.start():k]
        out.append(text[i:m.start()])
        if re.search(rf"\blocation\s*=\s*{keep}\b", block):
            out.append(re.sub(rf"\blocation\s*=\s*{keep}\b[^\n]*", f"location = {home} # Ottawa", block))
            kept += 1
        i = k
    if kept != 1:
        raise SystemExit(f"tools/canada.py: {where} has {kept} divisions at {keep}, expected 1")
    return "".join(out) + text[i:]


def build(game, emit, prefix: str, state_text: dict, pending_states: dict, flag_art, name_list_body, content,
          unit_data: dict) -> None:
    """Writes the provinces' countries, history and militia, and the new history files of Canada and Britain. Called by
    tools/generate.py and not by content.py, as it needs its helpers: `pending_states` takes the regions with their new owners,
    `flag_art(tag, nation, draw)` and `name_list_body(game, tag)` come from there, and `content` is the finished Content."""
    table = load()
    nations, ottawa = table["nations"], table["ottawa"]
    vanilla = set((DATA / "vanilla_tags.txt").read_text(encoding="utf-8").split())
    tags, names, loc, loc_words = [], [], [], []
    ours = lambda overlord: [t for t, n in nations.items() if n["overlord"] == overlord]  # noqa: E731

    for tag, n in nations.items():
        provinces = set()
        for sid in n["states"]:
            fname, raw = state_text[sid]
            pending_states[sid] = (fname, own_state(raw, n["former"], tag))
            provinces |= set(map(int, re.search(r"provinces\s*=\s*\{([^}]*)\}", raw.decode("latin-1")).group(1).split()))
        for name, place, template in n["militia"]:
            if place not in provinces or template not in TEMPLATES:
                raise SystemExit(f"data/canada.toml: {tag}'s {name} is outside the province or has no template")

        if (tag in vanilla) != n.get("vanilla_tag", False):
            raise SystemExit(f"data/canada.toml: {tag}: vanilla_tag does not match the base game's list")
        file = next((game / "history" / "countries").glob(f"{tag} - *.txt")).stem.split(" - ")[1] if tag in vanilla else n["name"]
        if tag not in vanilla:
            tags.append(f'{tag} = "countries/{file}.txt"')
            names.append(f"{tag} = {{{name_list_body(game, 'CAN')}}}\n\n")
            r, g, b = n["color"]
            emit(f"common/countries/{file}.txt", f'graphical_culture = {n["graphical_culture"]}\n'
                 f'graphical_culture_2d = {n["graphical_culture_2d"]}\n\ncolor = rgb {{ {r} {g} {b} }}\n')
        emit(f"history/units/{tag}_1936.txt", militia(n, unit_names.infantry_group(unit_data, tag)))
        emit(f"history/countries/{tag} - {file}.txt", (
            f"capital = {n['capital']}\n\n" + (f'oob = "{tag}_1936"\n\n' if n["militia"] else "")
            + (f"add_ideas = {{ {' '.join(content.start_ideas[tag])} }}\n\n" if content.start_ideas.get(tag) else "")
            + f"set_research_slots = {n['research_slots']}\nset_stability = {n['stability']}\n"
            f"set_war_support = {n['war_support']}\nset_convoys = {n['convoys']}\n\n"
            "set_technology = {\n" + "".join(f"\t{t} = 1\n" for t in n["technologies"]) + "}\n\n"
            f"set_politics = {{\n\truling_party = {n['ruling_party']}\n\tlast_election = \"{n['last_election']}\"\n"
            f"\telection_frequency = {n['election_frequency']}\n\telections_allowed = {'yes' if n['elections_allowed'] else 'no'}\n}}\n\n"
            "set_popularities = {\n" + "".join(f"\t{k} = {v}\n" for k, v in n["popularities"].items()) + "}\n\n"
            + ("" if tag in content.character_leader else
               f'create_country_leader = {{\n\tname = "{n["leader"]}"\n\tdesc = ""\n\tideology = {n["leader_ideology"]}\n\ttraits = {{ }}\n}}\n')
            + "".join(line + "\n" for line in content.character_history.get(tag, []))
            + n["history_script"]))
        for ideo in IDEOLOGIES:
            full = n["names"][ideo]
            loc += [f' {tag}_{ideo}: "{full}"', f' {tag}_{ideo}_DEF: "{article(full)}"', f' {tag}_{ideo}_ADJ: "{n["adjective"]}"']
        loc += [f' {tag}: "{n["name"]}"', f' {tag}_DEF: "{n["name"]}"', f' {tag}_ADJ: "{n["adjective"]}"']
        if tag not in vanilla:      # Quebec keeps the base game's flags
            flag_art(tag, n, flag_pixel)
    for alias, tag in content.cosmetic_flags.items():      # [[name]] in data/world: the province's shield on a green field
        flag_art(alias, nations[tag] | {"flag": nations[tag]["flag"] | {"field": [0, 84, 54]}}, flag_pixel)

    emit(f"common/country_tags/{prefix}_canada.txt", "\n".join(tags) + "\n")
    emit(f"common/names/{prefix}_canada_names.txt", "".join(names), bom=True)

    # ------------------------------------------------------------ the autonomy state ----
    # Modelled on the dominion, but it needs no expansion, and it never changes by itself: leaving is for the story.
    emit(f"common/autonomous_states/{prefix}_province.txt", "\n".join([
        "# Generated by tools/canada.py. A province of Canada under Ottawa.",
        "autonomy_state = {", f"\tid = {PROVINCE}", "\tdefault = no", "\tis_puppet = yes", "\tmin_freedom_level = 0",
        "\tmanpower_influence = 0.2",
        "\trule = {", '\t\tdesc = "RULE_DESC_IS_A_SUBJECT"', "\t\tcan_not_declare_war = yes", "\t\tcan_decline_call_to_war = yes",
        "\t\tcan_be_spymaster = no", "\t}",
        "\tmodifier = {", "\t\tautonomy_manpower_share = 0.0", "\t\textra_trade_to_overlord_factor = 0.25",
        "\t\toverlord_trade_cost_factor = -0.25", "\t}",
        "\tai_subject_wants_higher = { factor = 0 }", "\tai_overlord_wants_lower = { factor = 0 }",
        "\tai_overlord_wants_garrison = { always = no }", "\tallowed = { OVERLORD = { tag = CAN } }",
        "\tuse_for_peace_conference_weight = { base = 0 }", "\tcan_take_level = { always = no }",
        "\tcan_lose_level = { always = no }", "}", ""]))
    loc += [f' {PROVINCE}: "Province"',
            f' {PROVINCE}_desc: "A province of Canada. It governs itself at home, while Ottawa decides war and peace."']
    emit(f"localisation/english/replace/{prefix}_canada_l_english.yml", "l_english:\n" + "\n".join(loc) + "\n", bom=True)

    # Words for text that American states, provinces and foreign countries share (data/ideas/disputes.toml).
    words = {"GetDsaTroops": ("Guard", "Militia", "Troops"), "GetDsaTheTroops": ("the Guard", "the militia", "the army"),
             "GetDsaTheHead": ("the governor", "the premier", "the government")}   # a breakaway speaks as a province does
    out = []
    for name, (state, province, other) in words.items():
        stem = f"{prefix}_word_{name[6:].lower()}"
        out.append(f"defined_text = {{\n\tname = {name}\n"
                   f"\ttext = {{\n\t\ttrigger = {{ OR = {{ {prefix}_is_province = yes {prefix}_br_is_breakaway = yes }} }}\n\t\tlocalization_key = {stem}_province\n\t}}\n"
                   f"\ttext = {{\n\t\ttrigger = {{ {prefix}_is_state_nation = yes }}\n\t\tlocalization_key = {stem}_state\n\t}}\n"
                   f"\ttext = {{\n\t\tlocalization_key = {stem}_other\n\t}}\n}}\n")
        content_words = {"state": state, "province": province, "other": other}
        loc_words += [f' {stem}_{k}: "{v}"' for k, v in content_words.items()]
    emit(f"common/scripted_localisation/{prefix}_words.txt", "\n".join(out))
    emit(f"localisation/english/{prefix}_words_l_english.yml", "l_english:\n" + "\n".join(loc_words) + "\n", bom=True)

    # ------------------------------------------------------------ Canada and Britain ----
    src = next((game / "history" / "countries").glob("CAN - *.txt"))
    emit(f"history/countries/{src.name}", replace_once(src.read_bytes().decode("utf-8-sig"), r"^capital = 276\b",
                                                       f"capital = {ottawa['state']}", src.name))
    for f in ("CAN_1936", "CAN_1936_nsb"):
        text = (game / "history" / "units" / f"{f}.txt").read_bytes().decode("utf-8-sig")
        emit(f"history/units/{f}.txt", federal_militia(text, ottawa["military_district"], ottawa["province"], f))
    for f in ("CAN_1936_air_bba", "CAN_1936_air_legacy"):
        text = (game / "history" / "units" / f"{f}.txt").read_bytes().decode("utf-8-sig")
        emit(f"history/units/{f}.txt", replace_once(text, r"\b276(?=\s*=\s*\{)", str(ottawa["state"]), f))

    bind = {t: f"CAN = {{ set_autonomy = {{ target = {t} autonomy_state = {PROVINCE} }} }}" for t in ours("CAN")}
    colony = 'if = { limit = { has_dlc = "Together for Victory" } set_autonomy = { target = %s autonomy_state = autonomy_colony ' \
             'freedom_level = 0.3 } else = { puppet = %s } }'
    src = next((game / "history" / "countries").glob("ENG - *.txt"))
    block = ["add_to_faction = SAF", "", "# Divided States: the provinces under Ottawa, and Newfoundland (tools/canada.py)"]
    block += list(bind.values()) + [colony % (t, t) for t in ours("ENG")] + [f"add_to_faction = {t}" for t in nations]
    emit(f"history/countries/{src.name}", replace_once(src.read_bytes().decode("utf-8-sig"), r"^add_to_faction = SAF\b",
                                                       "\n".join(block), src.name))

    # ------------------------------------------------------------ the start check ----
    def report(when: str) -> list[str]:
        rows = [f'CAN = {{ if = {{ limit = {{ is_subject_of = ENG }} log = "DSA-LOG [GetDateText] canada {when}: CAN is a subject of ENG" }} '
                f'else = {{ log = "DSA-LOG [GetDateText] canada {when}: CAN is NOT a subject of ENG" }} }}']
        for t, n in nations.items():
            o = n["overlord"]
            rows.append(f'{t} = {{ if = {{ limit = {{ is_subject_of = {o} }} log = "DSA-LOG [GetDateText] canada {when}: {t} is a subject of {o}" }} '
                        f'else = {{ log = "DSA-LOG [GetDateText] canada {when}: {t} is NOT a subject of {o}" }} }}')
        return rows

    fix = [f"if = {{ limit = {{ NOT = {{ {t} = {{ is_subject_of = CAN }} }} }} {b} }}" for t, b in bind.items()]
    fix.append("if = { limit = { NOT = { CAN = { is_subject_of = ENG } } } ENG = { set_autonomy = { target = CAN "
               "autonomy_state = autonomy_dominion keep_subjects = yes end_wars = no end_civil_wars = no } } }")
    # The base game gives every American country its Monroe Doctrine spirit, the protection of a United States that is
    # gone. data/events/setup.toml takes it from the states a day later; the same event takes it from Canada.
    monroe = [f"every_country = {{ limit = {{ OR = {{ tag = CAN {' '.join(f'tag = {t}' for t in nations)} }} }} "
              f"country_event = {{ id = {prefix}_setup.1 days = 1 }} }}"]
    body = "\n".join("\t\t\t" + x for x in report("start") + fix + report("after repair") + monroe)
    emit(f"common/on_actions/{prefix}_canada.txt", "# Generated by tools/canada.py. Do not edit.\n\n"
         f"on_actions = {{\n\ton_startup = {{\n\t\teffect = {{\n{body}\n\t\t}}\n\t}}\n}}\n")
