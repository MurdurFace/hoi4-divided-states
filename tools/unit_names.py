"""Names for the divisions a state trains (docs/design/unit_names.md), from data/unit_names.toml.

Every nation with a Guard gets a militia group, TAG_MIL_01: 1st Connecticut Militia, 2nd Connecticut Militia. A nation
listed in the data also gets TAG_INF_01: its real regiments under their own numbers, each with a line of history, and
then invented ones from `then` upwards. A Canadian province has no Guard, so it gets TAG_INF_01 only. The game hands out
the lowest free number first. A Guard regiment on the map whose number is in the list takes its name from there
(tools/guard.py), so the list never offers it a second time.

A division refitted to another template keeps its number and takes its name from the new template's group. A state with a
list therefore numbers its militia from 501 in both groups: the 1st Maine Militia stays that when it is refitted as a
Guard regiment, and never shares a number with a real regiment.
"""
from __future__ import annotations

import re
import tomllib

from common import DATA, ordinal, unit_name

PATH = DATA / "unit_names.toml"
MILITIA = 30     # how many numbered militia names each nation gets
MILITIA_FROM = 500   # added to their numbers in a state with a list; `then` and its count stay below


def load() -> dict:
    """data/unit_names.toml as it stands."""
    with open(PATH, "rb") as fh:
        return tomllib.load(fh)


def militia_group(tag: str) -> str:
    """The id of a country's list of militia names."""
    return f"{tag}_MIL_01"


def militia_base(data: dict, tag: str) -> int:
    """The number after which a country's militia names start, so that they stay clear of its infantry's."""
    return MILITIA_FROM if tag in data.get("units", {}) else 0


def infantry_group(data: dict, tag: str) -> str:
    """The id of a country's list of infantry names, or an empty string if data/unit_names.toml has none for it."""
    return f"{tag}_INF_01" if tag in data.get("units", {}) else ""


def numbers(data: dict, tag: str) -> dict[str, int]:
    """Name as it stands in data/guard.toml -> its number in the nation's list."""
    return {u["name"].replace("%d", str(u["n"])): u["n"] for u in data.get("units", {}).get(tag, {}).get("infantry", [])}


def check(data: dict, nations: dict, provinces: dict) -> list[str]:
    """What is wrong with data/unit_names.toml: unknown nations, repeated numbers, wrong endings (2th), units without a
    source, Confederate units, and lists that run into each other."""
    problems = []
    for tag, entry in data.get("units", {}).items():
        where = f"data/unit_names.toml: {tag}"
        if tag not in nations and tag not in provinces:
            problems.append(f"{where} is not a generated nation")
        seen = set()
        if entry["then"] + entry.get("count", 40) > MILITIA_FROM:
            problems.append(f"{where}: the invented numbers run into the militia's, which start at {MILITIA_FROM + 1}")
        for u in entry.get("infantry", []):
            if u["n"] in seen:
                problems.append(f"{where} has two units numbered {u['n']}")
            seen.add(u["n"])
            if u["n"] >= entry["then"]:
                problems.append(f"{where}: {u['n']} runs into the invented numbers, which start at {entry['then']}")
            if not u.get("source"):
                problems.append(f"{where}: {u['name']} has no source")
            if "%d" in u["name"] and not re.search(r"%d" + ordinal(u["n"])[-2:] + r"\b", u["name"]):
                problems.append(f"{where}: {u['name']} has the wrong ending for {u['n']}")
            if re.search(r"confederate|c\.s\.a", u["name"] + u["desc"], re.I):
                problems.append(f"{where}: {u['name']}: no Confederate units")
    return problems


def group(gid: str, tag: str, label: str, fallback: str, ordered: list[str]) -> str:
    return (f"{gid} = {{\n\tname = \"{label}\"\n\tfor_countries = {{ {tag} }}\n\tcan_use = {{ always = yes }}\n"
            f"\tdivision_types = {{ \"infantry\" }}\n\tfallback_name = \"{fallback}\"\n\tordered = {{\n"
            + "".join(f"\t\t{line}\n" for line in ordered) + "\t}\n}\n\n")


def template_maker(c, effect: str, name: str, regiments: str, group_of) -> None:
    """A scripted effect that gives a country the template `name` if it lacks it, with the state's own list of names, so that
    a division made from it without a name takes the next free one. `group_of(tag)` is the list, or "" for none."""
    with open(DATA / "guard.toml", "rb") as fh:
        lists = {t: g for t in tomllib.load(fh)["guard"] if t in c.nations and (g := group_of(t))}
    chain = " ".join(f'{"else_if" if i else "if"} = {{ limit = {{ original_tag = {t} }} division_template = {{ name = "{name}" '
                     f"division_names_group = {g} {regiments} }} }}" for i, (t, g) in enumerate(lists.items()))
    text = (f'{effect} = {{\n\tif = {{ limit = {{ NOT = {{ has_template = "{name}" }} }} {chain} '
            f'else = {{ division_template = {{ name = "{name}" {regiments} }} }} }}\n}}\n')
    c.emit(f"common/scripted_effects/{effect}.txt", "# Generated by tools/unit_names.py. Do not edit.\n\n" + text)
    c.check_script(text, f"tools/unit_names.py {effect}")


def build(data: dict, nations: dict, tags: list[str], provinces: dict) -> tuple[str, list[str]]:
    """(the names file, localisation lines) for the nations with a Guard and the Canadian provinces with a list."""
    out, loc = "# Generated by tools/unit_names.py from data/unit_names.toml. Do not edit.\n\n", []
    for tag in tags + [t for t in provinces if t in data.get("units", {})]:
        called, base = unit_name(nations.get(tag) or provinces[tag]), militia_base(data, tag)
        militia = [f'{base + k} = {{ "{ordinal(k)} {called} Militia" }}' if base else
                   f'{k} = {{ "{ordinal(k).replace(str(k), "%d")} {called} Militia" }}' for k in range(1, MILITIA + 1)] if tag in nations else []
        entry = data.get("units", {}).get(tag)
        if entry:
            lines = []
            for u in sorted(entry["infantry"], key=lambda u: u["n"]):
                key = f"dsa_unit_{tag}_{u['n']}"
                lines.append(f'{u["n"]} = {{ "{u["name"]}" "{key}" }}')
                loc.append(f' {key}: "{u["desc"]}"')
            for k in range(entry["then"], entry["then"] + entry.get("count", 40)):
                lines.append(f'{k} = {{ "{ordinal(k).replace(str(k), "%d")} {entry["pattern"]}" }}')
            out += group(infantry_group(data, tag), tag, entry["label"], f"%d. {entry['pattern']}", lines + militia)
        if militia:
            out += group(militia_group(tag), tag, f"{called} Militia", f"%d. {called} Militia", militia)
    return out, loc
