"""Each state's starting National Guard (docs/design/dynamics.md section 3.6), from data/guard.toml.

tools/generate.py calls army() for every nation listed there, in place of the population formula, and drops the
base game's National Guard divisions from the federal forces it hands out.
"""
from __future__ import annotations

import tomllib

from common import DATA

PATH = DATA / "guard.toml"
NG_MARK = "(National Guard)"   # how the base game names its Guard divisions


def load() -> dict:
    if not PATH.exists():
        return {}
    with open(PATH, "rb") as fh:
        return tomllib.load(fh)


def units(entry: dict) -> list[tuple[str, str]]:
    """(template, name or "") for each unit the entry describes, in order."""
    inf, art, cav = entry.get("infantry", 0), entry.get("artillery", 0), entry.get("cavalry", 0)
    kinds = ["brigade"] * (inf // 2) + ["regiment"] * (inf % 2)
    guns = [0] * len(kinds)
    left = art
    for _ in range(2):                       # one battalion each first, then a second where guns remain
        for i in range(len(kinds)):
            if left:
                guns[i] += 1
                left -= 1
    names = list(entry.get("infantry_names", []))
    out = []
    for i, (kind, g) in enumerate(zip(kinds, guns)):
        base = {"brigade": "Brigade", "regiment": "Regiment"}[kind]
        tmpl = [f"Guard Rifle {base}", f"Guard {base}", f"Guard {base} (Reinforced)"][g]
        out.append((tmpl, names[i] if i < len(names) else ""))
    if not kinds and art:
        an = entry.get("artillery_names", [])
        out += [("Guard Artillery", an[i] if i < len(an) else "") for i in range((art + 1) // 2)]
    cn = entry.get("cavalry_names", [])
    out += [("Guard Cavalry", cn[i] if i < len(cn) else "") for i in range(cav)]
    if not out:
        out.append(("Guard Detachment", names[0] if names else ""))
    return out


def check(data: dict, nations: dict) -> list[str]:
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


def army(data: dict, tag: str, adj: str, spots: list[int]) -> tuple[str, str, int]:
    """(template blocks, division blocks, division count) for one nation's Guard."""
    s, templates = data["settings"], data["templates"]
    made = units(data["guard"][tag])
    used = sorted({t for t, _ in made})
    blocks = "".join(f'division_template = {{\n\tname = "{t}"\n\tregiments = {{ {templates[t]["regiments"]} }}\n}}\n\n'
                     for t in used)
    counts: dict[str, int] = {}
    divs = []
    for i, (tmpl, name) in enumerate(made):
        counts[tmpl] = counts.get(tmpl, 0) + 1
        name = name or f"{counts[tmpl]}. {adj} {tmpl}"
        divs.append(f'\tdivision = {{\n\t\tname = "{name}"\n\t\tlocation = {spots[i % len(spots)]}\n'
                    f'\t\tdivision_template = "{tmpl}"\n\t\tstart_experience_factor = {s["experience"]}\n'
                    f'\t\tstart_equipment_factor = {s["equipment"]}\n\t}}\n')
    return blocks, "".join(divs), len(made)
