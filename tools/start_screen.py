"""The country selection screen, from data/start_screen.toml: two rows of flags, region buttons, and for each country its
description, some of its starting spirits and three focuses. build() runs on the finished files, so that a spirit the country
does not start with, or a focus that is not in its tree, stops the generator."""
from __future__ import annotations

import re
import tomllib

from common import DATA

# The strip of filter buttons holds eight of the game's own, unseen, before ours: seven continents and "new content". It is too
# narrow for thirteen, so ours came out squeezed together at its right end (seen in the game, 23 December 2026).
STRIP = """			name = "filters"
			position = { x = 22 y = 321 }
			size = { x = 1181 y = 32 }"""
HIDDEN, BUTTON, GAP = 8, 149, 14

TOP, DESC = 7, 330   # what the screen has room for: large flags beside the "other countries" entry, and characters


def window(gui: str) -> str:
    """The game's frontendgamesetupview.gui with that strip made long enough for every button, and moved so that ours are in
    the middle of the window. A copy of the whole file: the game cannot take one element."""
    with open(DATA / "start_screen.toml", "rb") as f:
        ours = len(tomllib.load(f)["regions"])
    if gui.count(STRIP) != 1:
        raise SystemExit("Start screen: the game's frontendgamesetupview.gui has changed. Look at its \"filters\" strip again, "
                         "and at STRIP in tools/start_screen.py")
    step = BUTTON + GAP
    middle = 22 + 1181 // 2
    left = middle - (ours * step - GAP) // 2 - HIDDEN * step
    new = STRIP.replace("x = 22 ", f"x = {left} ").replace("x = 1181 ", f"x = {(HIDDEN + ours) * step - GAP} ")
    return gui.replace(STRIP, new)


def majors(bookmark: str, tags: list[str], label: str) -> str:
    """The game's own entries for these countries, every version of each, so that the text, spirits and focuses follow the
    player's expansions. Made small flags, as our row of large ones is full."""
    bookmark = re.sub(r"#[^\n]*", "", bookmark.replace("\r", ""))
    out = []
    for tag in tags:
        found = list(re.finditer(rf'^\t\t"?{tag}"?\s*=\s*\{{', bookmark, re.M))
        if not found:
            raise SystemExit(f"Start screen: the game's the_gathering_storm.txt has no entry for {tag}")
        for m in found:
            end, depth = m.end(), 1
            while depth:
                depth += {"{": 1, "}": -1}.get(bookmark[end], 0)
                end += 1
            body = re.sub(r"\n\s*\n", "\n", bookmark[m.end():end - 1]).rstrip()
            if re.search(r"^\t{3}(minor|label)\b", body, re.M):
                raise SystemExit(f"Start screen: the game's entry for {tag} has changed. Look at majors() in tools/start_screen.py")
            out.append(f'\t\t"{tag}" = {{\n\t\t\tminor = yes\n\t\t\tlabel = {{ {label} }}{body}\n\t\t}}\n')
    return "".join(out)


def build(files: dict[str, str], prefix: str, mod_name: str, bookmark: str) -> tuple[str, list[str]]:
    """(the bookmark file, its localisation lines). `files` holds the pending script files by their path in the mod, `bookmark`
    is the game's own list for 1936."""
    with open(DATA / "start_screen.toml", "rb") as f:
        data = tomllib.load(f)
    key, regions, countries = prefix.upper(), data["regions"], data["country"]
    history = {rel.split("/")[-1][:3]: t for rel, t in files.items() if rel.startswith("history/countries/")}
    trees = {rel.split("/")[-1][len(prefix) + 1:-4]: t for rel, t in files.items() if rel.startswith("common/national_focus/")}
    problems, entries, loc = [], [], []

    # The breakaways have trees too, but none exists at the start: they own no state in the history files.
    owners = {m for rel, t in files.items() if rel.startswith("history/states/") for m in re.findall(r"^\s*owner = (\w{3})", t, re.M)}
    tags = [c["tag"] for c in countries]
    problems += [f"{t} is listed twice" for t in sorted({t for t in tags if tags.count(t) > 1})]
    problems += [f"{t} has a focus tree of its own and is not listed" for t in sorted(owners & set(trees) - set(tags))]
    if sum(c.get("top", False) for c in countries) > TOP:
        problems.append(f"the top row has room for {TOP}")

    def entry(c: dict) -> str:
        tag, own = c["tag"], history.get(c["tag"], "")
        if tag not in owners:
            problems.append(f"{tag} does not exist at the start")
            return ""
        spirits = [f"{prefix}_{s}_spirit" for s in c["spirits"]]
        focuses = [f"{prefix}_{x}" for x in c["focuses"]]
        tree = trees.get(tag, trees["shared"])
        problems.extend(f"{tag} does not start with {s}" for s in spirits if not re.search(rf"add_ideas = \{{[^}}]*\b{s}\b", own))
        problems.extend(f"{tag} has no focus {x}" for x in focuses if not re.search(rf"\bid = {x}\b", tree + trees["00_shared_focuses"]
                                                                                  + trees["00_canada_shared_focuses"]))
        problems.extend(f"{tag}: no region '{r}'" for r in c["regions"] if r not in regions)
        if len(spirits) > 3 or len(focuses) != 3:
            problems.append(f"{tag} needs three focuses and at most three spirits")
        if len(c["desc"]) > DESC:
            problems.append(f"{tag}'s description is {len(c['desc'])} characters, over {DESC}")
        loc.append(f' {tag}_{key}_BOOKMARK_DESC: "{c["desc"]}"'.replace("\n", "\\n"))
        labels = " ".join(f"{prefix}_region_{r}" for r in c["regions"])
        return (f'\t\t"{tag}" = {{\n' + ("" if c.get("top") else "\t\t\tminor = yes\n")
                + f'\t\t\thistory = "{tag}_{key}_BOOKMARK_DESC"\n\t\t\tlabel = {{ {labels} }}\n'
                f"\t\t\tideology = {re.search(r'ruling_party = (\w+)', own)[1]}\n"
                f"\t\t\tideas = {{ {' '.join(spirits)} }}\n\t\t\tfocuses = {{ {' '.join(focuses)} }}\n\t\t}}\n")

    top = [entry(c) for c in countries if c.get("top")]
    rest = [entry(c) for c in countries if not c.get("top")]
    if problems:
        raise SystemExit("Start screen problems (data/start_screen.toml):\n  " + "\n  ".join(problems))
    first = next(c["tag"] for c in countries if c.get("top"))
    order = " ".join(f"{prefix}_region_{r}" for r in regions)
    text = (
        "bookmarks = {\n\tbookmark = {\n"
        f'\t\tname = "{key}_BOOKMARK_NAME"\n\t\tdesc = "{key}_BOOKMARK_DESC"\n'
        '\t\tdate = 1936.1.1.12\n\t\tpicture = "GFX_select_date_1936"\n\t\tdefault = yes\n'
        f'\t\tdefault_country = "{first}"\n'
        f"\t\tfilters = {{ label }}\n\t\tlabel_order = {{ {order} }}\n\t\tsort_unplayed_first = no\n\n"
        + "".join(top)
        + f'\t\t"---" = {{\n\t\t\thistory = "{key}_BOOKMARK_OTHER_DESC"\n\t\t}}\n\n'
        + majors(bookmark, data["majors"]["tags"], f"{prefix}_region_{data['majors']['region']}")
        + "".join(rest)
        + "\n\t\teffect = {\n\t\t\trandomize_weather = 22345\n\t\t}\n\t}\n}\n"
    )
    loc += [f' {key}_BOOKMARK_NAME: "{mod_name}"',
            f' {key}_BOOKMARK_DESC: "The Depression broke the Union. In 1936 every state is a nation of its own."',
            f' {key}_BOOKMARK_OTHER_DESC: "Every other state is playable too, and so is the rest of the world. Pick any country on the map."']
    for r, name in regions.items():
        loc += [f' {prefix}_region_{r}: "{name}"', f' {prefix}_region_{r}_tt: "'
                + ("Show the major powers of the rest of the world." if r == data["majors"]["region"]
                   else f"Show the countries of this region: {name}.") + '"']
    return text, loc
