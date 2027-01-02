"""Each state's starting National Guard (docs/design/dynamics.md section 3.6), from data/guard.toml.

tools/generate.py calls army() for every nation listed there, in place of the population formula, and drops the
base game's National Guard divisions from the federal forces it hands out.
"""
from __future__ import annotations

import tomllib

from common import DATA, ordinal

PATH = DATA / "guard.toml"
NG_MARK = "(National Guard)"   # how the base game names its Guard divisions


def load() -> dict:
    """data/guard.toml, or an empty table if there is none."""
    if not PATH.exists():
        return {}
    with open(PATH, "rb") as fh:
        return tomllib.load(fh)


def units(entry: dict) -> list[tuple[str, str]]:
    """(template, name or "") for each unit the entry describes, in order."""
    inf, art, cav = entry.get("infantry", 0), entry.get("artillery", 0), entry.get("cavalry", 0)
    guns = [0] * inf
    left = art
    for _ in range(2):                       # one battalion each first, then a second where guns remain
        for i in range(inf):
            if left:
                guns[i] += 1
                left -= 1
    names = list(entry.get("infantry_names", []))
    out = []
    for i, g in enumerate(guns):
        tmpl = ["Guard Rifle Regiment", "Guard Regiment", "Guard Regiment (Reinforced)"][g]
        out.append((tmpl, names[i] if i < len(names) else ""))
    if not inf and art:
        an = entry.get("artillery_names", [])
        out += [("Guard Artillery", an[i] if i < len(an) else "") for i in range((art + 1) // 2)]
    cn = entry.get("cavalry_names", [])
    out += [("Guard Cavalry", cn[i] if i < len(cn) else "") for i in range(cav)]
    out += [("Guard Detachment", n) for n in entry.get("detachment_names", [])]
    out += [("Garrison Battalion", n) for n in entry.get("battalion_names", [])]
    if not out:
        out.append(("Guard Detachment", names[0] if names else ""))
    return out


def militia(data: dict, guard_units: int, population: int) -> int:
    """How many local militia units a state starts with, beside its Guard."""
    m = data["militia"]
    if population < m["small_population"]:
        return 1
    return max(1, min(2, m["target"] - guard_units))


def check(data: dict, nations: dict) -> list[str]:
    """What is wrong with data/guard.toml: unknown nations, missing sources, templates that are not defined."""
    problems = []
    templates = data.get("templates", {})
    for tag, entry in data.get("guard", {}).items():
        if tag not in nations:
            problems.append(f"data/guard.toml: {tag} is not a generated nation")
        if not entry.get("sources"):
            problems.append(f"data/guard.toml: {tag} has no sources")
        for tmpl, _ in units(entry):
            if tmpl not in templates:
                problems.append(f"data/guard.toml: {tag} needs template '{tmpl}', which is not defined")
    return problems


def army(data: dict, tag: str, called: str, spots: list[int], population: int,
         groups: dict[str, str], listed: dict[str, int], militia_base: int = 0) -> tuple[str, str, int]:
    """(template blocks, division blocks, division count) for one nation's Guard. `groups` gives the names group for
    "militia" and "infantry" templates, `listed` the units that take their name from it (tools/unit_names.py)."""
    s, templates = data["settings"], data["templates"]
    made = units(data["guard"][tag])
    m = data["militia"]
    made += [(m["template"], f"{ordinal(i + 1)} {called} Militia") for i in range(data["guard"][tag].get("militia", militia(data, len(made), population)))]
    used = sorted({t for t, _ in made})
    def names(t: str) -> str:
        g = groups["militia"] if t == m["template"] else "" if "cavalry = {" in templates[t]["regiments"] else groups["infantry"]
        return f"\tdivision_names_group = {g}\n" if g else ""
    blocks = "".join(f'division_template = {{\n\tname = "{t}"\n{names(t)}\tregiments = {{ {templates[t]["regiments"]} }}\n}}\n\n'
                     for t in used)
    counts: dict[str, int] = {}
    divs = []
    for i, (tmpl, name) in enumerate(made):
        counts[tmpl] = counts.get(tmpl, 0) + 1
        name = name or f"{ordinal(counts[tmpl])} {called} {tmpl}"
        own = m if tmpl == m["template"] else s
        if tmpl == m["template"]:    # from the militia group too, so the next one trained is not a second 1st
            listed = {**listed, name: militia_base + counts[tmpl]}
        called_so = (f"division_name = {{ is_name_ordered = yes name_order = {listed[name]} }}" if name in listed and names(tmpl)
                     else f'name = "{name}"')
        divs.append(f'\tdivision = {{\n\t\t{called_so}\n\t\tlocation = {spots[i % len(spots)]}\n'
                    f'\t\tdivision_template = "{tmpl}"\n\t\tstart_experience_factor = {own["experience"]}\n'
                    f'\t\tstart_equipment_factor = {own["equipment"]}\n\t}}\n')
    return blocks, "".join(divs), len(made)
