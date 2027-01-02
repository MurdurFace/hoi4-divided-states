"""Historical or random AI (docs/history/decisions_for_1_0.md, question 5, option 5a).

There is no rule of our own: the base game's "historical AI focuses" setting is read with is_historical_focus_on. With
it on, the default, nothing here changes anything. With it off:
  - loosen_paths: the political paths of each focus tree. A path root normally weighs far more for the government that
    fits it. Now each weighs about the same, and the one that fits twice as much, among those its own conditions allow.
  - build: starting agendas. Three days in, each AI state draws again: half the time it keeps the agenda of its dossier.
    By then the game knows which states have players, and a player's state always keeps its own. Washington never draws.
The rest of the world reads the same setting in its events' ai_chance (data/events/europe.toml, americas.toml).
"""
from __future__ import annotations

import re

LEVEL = 10        # what every path root weighs with the setting off
FITS = 2          # and how much more the one that fits the government
KEEP, OTHER = 50, 12
SMALL_EXPAND = 0.4   # "expand" is of little use to a small state (tiers 4 and 5)

BASE = re.compile(r"base\s*=\s*([\d.]+)")
GOVERNMENT = re.compile(r"(?<!NOT = \{ )has_government\s*=\s*(\w+)")
BY_GOVERNMENT = re.compile(r"has_government|\b(?:democratic|communism|fascism|neutrality)\s*[<>]")
FLAGS = re.compile(r"\b(?:has_country_flag|has_global_flag|check_variable|date|has_completed_focus|country_exists)\b")
RAISES = re.compile(r"add_popularity\s*=\s*\{\s*ideology\s*=\s*(\w+)")


def modifiers(raw: str) -> list[str]:
    """What stands inside each modifier = { } of an AI weight."""
    out = []
    for m in re.finditer(r"modifier\s*=\s*\{", raw):
        depth, i = 1, m.end()
        while depth:
            depth += {"{": 1, "}": -1}.get(raw[i], 0)
            i += 1
        out.append(raw[m.end():i - 1].strip())
    return out


def raising(mod: str) -> bool:
    m = re.match(r"(factor|add)\s*=\s*(-?[\d.]+)", mod)
    return bool(m) and float(m[2]) > (1 if m[1] == "factor" else 0)


def suits(f: dict) -> str | None:
    """The government a focus suits, if it could be a path root: the one its weight favours, or, where four or more focuses
    exclude each other, the ideology it raises or the only government that may take it."""
    found = {g for mod in modifiers(f.get("ai_raw", "")) if raising(mod) and "NOT" not in mod for g in GOVERNMENT.findall(mod)}
    if not found and len(f.get("exclusive", [])) >= 3:
        found = set(RAISES.findall(f.get("reward", ""))) or set(GOVERNMENT.findall(f.get("available", "")))
    return found.pop() if len(found) == 1 else None


def path_roots(focuses: list[dict]) -> list[tuple[dict, str]]:
    """Path roots and the government each suits: siblings, at least three of which suit a different government."""
    groups: dict[tuple, list[tuple[dict, str]]] = {}
    for f in focuses:
        gov = suits(f)
        if gov:
            groups.setdefault(tuple(sorted(f.get("requires", []) + f.get("requires_any", []))), []).append((f, gov))
    return [x for g in groups.values() if len({gov for _, gov in g}) >= 3 for x in g]


def loosen_paths(focuses: list[dict]) -> set[str]:
    """Rewrite the AI weights of a tree's path roots in place, and return their ids.

    With the setting on, every modifier stands as written. With it off, those that go by government or popularity are left out and
    the weight starts from LEVEL, so that a root whose own base is 0 gets its chance too. The rest, such as flags, always count.
    Never clear the weight with factor = 0 and add to it after: the game kept the 0, and in run 1.4b no state took any path.
    """
    roots = path_roots(focuses)
    for f, gov in roots:
        raw = f.get("ai_raw") or f"base = {f.get('ai', 1)}"
        base = float(BASE.search(raw)[1])
        lines, rest = [f"base = {base:g}"], []
        for mod in modifiers(raw):
            if BY_GOVERNMENT.search(mod) and not FLAGS.search(mod):
                lines.append(f"modifier = {{ {mod} is_historical_focus_on = yes }}")
            else:
                rest.append(f"modifier = {{ {mod} }}")
        lines += [f"modifier = {{ add = {LEVEL - base:g} is_historical_focus_on = no }}",
                  f"modifier = {{ factor = {FITS} is_historical_focus_on = no has_government = {gov} }}"]
        f["ai_raw"] = "\n".join(lines + rest) + "\n"
    return {f["id"] for f, _ in roots}


def build(c) -> None:
    """Writes the hidden event that deals each AI state its agenda again when the game's historical AI setting is off."""
    from agendas import START, flag, setter
    p, nations = c.prefix, c.blocs["nations"]
    tags = sorted(t for t in nations if t in c.nations and t != "FED")
    small = " ".join(f"tag = {t}" for t in tags if nations[t]["tier"] >= 4)
    body = []
    for i, own in enumerate(START):
        body += [f"\t\t{'else_if' if i else 'if'} = {{", f"\t\t\tlimit = {{ has_country_flag = {flag(own)} }}", "\t\t\trandom_list = {",
                 f"\t\t\t\t{KEEP} = {{ }}"]
        for a in (x for x in START if x != own):
            less = f"modifier = {{ factor = {SMALL_EXPAND} OR = {{ {small} }} }} " if a == "expand" and small else ""
            body.append(f"\t\t\t\t{OTHER} = {{ {less}{setter(a)} }}")
        body += ["\t\t\t}", "\t\t}"]
    # Says that the setting is off, and what each state was dealt.
    body += [f'\t\tif = {{ limit = {{ has_country_flag = {flag(a)} }} log = "DSA-LOG [GetDateText] random AI: [ROOT.GetTag] wants {a}" }}' for a in START]
    text = "\n".join(body)
    c.check_script(text, "tools/random_ai.py")
    ns = f"{p}_random"
    c.known_events.add(f"{ns}.1")
    head = "# Generated by tools/random_ai.py. Do not edit.\n\n"
    c.emit(f"events/{ns}.txt", head + f"add_namespace = {ns}\n\ncountry_event = {{\n\tid = {ns}.1\n\thidden = yes\n\tis_triggered_only = yes\n"
           f"\ttrigger = {{ is_ai = yes is_historical_focus_on = no NOT = {{ tag = FED }} }}\n\timmediate = {{\n{text}\n\t}}\n}}\n")
    # The game gives every event scheduled from on_startup the same random state in every new game, whatever its seed, and `seed = random` in a
    # random_list goes by the country and the date alone. A plain roll from a daily, weekly or monthly pulse does differ from game to game
    # (measured in docs/testing/testing_1_4.md). So the rolls of the first day wait for Canada's first daily pulse.
    ask = "\n".join(f"\t\t\t\tif = {{ limit = {{ country_exists = {t} }} {t} = {{ country_event = {{ id = {ns}.1 }} }} }}" for t in tags)
    c.emit(f"common/on_actions/{ns}.txt", head + "on_actions = {\n\ton_daily_CAN = {\n\t\teffect = {\n\t\t\tif = {\n"
           f"\t\t\t\tlimit = {{ date > 1936.1.1 NOT = {{ has_global_flag = {p}_dice_rolled }} }}\n\t\t\t\tset_global_flag = {p}_dice_rolled\n"
           f"\t\t\t\t{p}_ca_who_is_wary = yes\n" + ask + "\n\t\t\t}\n\t\t}\n\t}\n}\n")
