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


# The screen before it, where one of the two starts is chosen. The game calls them scenarios and prints the date on each card, but
# ours are two lists of countries in the same world on the same day (confusing, seen in the game, 26 December 2026). So the dates
# are moved out of sight, a label is laid over each card, and the title, the heading and the button say what is chosen.
def choice(prefix: str) -> list[tuple[str, str]]:
    label = """		containerWindowType = {{
			name = "{prefix}_start_{n}"
			position = {{ x = {x} y = 202 }}
			size = {{ width = 185 height = 20 }}
			instantTextBoxType = {{
				name = "label"
				position = {{ x = 0 y = 0 }}
				font = "hoi_20b"
				text = "{prefix}_start_{n}"
				maxWidth = 185
				maxHeight = 20
				fixedsize = yes
				format = centre
				alwaystransparent = yes
			}}
		}}
"""
    history = """		instantTextBoxType = {
			name = "history_title"
			position = { x = 110 y = 274 }"""
    return [
        ("""			name = "date"
			position = { x = 22 y = 147 }""", """			name = "date"
			position = { x = 100000 y = 100000 }"""),
        ('\t\t\ttext = "FE_SELECT_SCENARIO"', f'\t\t\ttext = "{prefix}_start_title"'),
        ('\t\t\tbuttonText = "FE_SELECT_SCENARIO"', '\t\t\tbuttonText = "FE_SELECT_COUNTRY"'),
        ('"FE_CHANGE_SCENARIO"', f'"{prefix}_start_change"'),
        ('"BM_HISTORY_TITLE"', f'"{prefix}_start_heading"'),
        (history, "".join(label.format(prefix=prefix, n=n, x=x) for n, x in ((1, 65), (2, 325))) + history),
    ]


def window(gui: str, prefix: str) -> str:
    """The game's frontendgamesetupview.gui with that strip made long enough for every button, and moved so that ours are in
    the middle of the window. A copy of the whole file: the game cannot take one element."""
    with open(DATA / "start_screen.toml", "rb") as f:
        ours = len(tomllib.load(f)["regions"])
    if gui.count(STRIP) != 1:
        raise SystemExit("Start screen: the game's frontendgamesetupview.gui has changed. Look at its \"filters\" strip again, "
                         "and at STRIP in tools/start_screen.py")
    for old, new in choice(prefix):
        if gui.count(old) != 1:
            raise SystemExit(f"Start screen: the game's frontendgamesetupview.gui has changed. Look at choice() in "
                             f"tools/start_screen.py for {old.strip()!r}")
        gui = gui.replace(old, new)
    step = BUTTON + GAP
    middle = 22 + 1181 // 2
    left = middle - (ours * step - GAP) // 2 - HIDDEN * step
    new = STRIP.replace("x = 22 ", f"x = {left} ").replace("x = 1181 ", f"x = {(HIDDEN + ours) * step - GAP} ")
    return gui.replace(STRIP, new)


END = "\n\t\teffect = {\n\t\t\trandomize_weather = 22345\n\t\t}\n\t}\n"


def vanilla(bookmark: str) -> dict[str, list[str]]:
    """The game's own entries by country, every version of each: the text, spirits and focuses then follow the player's
    expansions. Without their `minor` line, as which flags are large is ours to say."""
    bookmark = re.sub(r"#[^\n]*", "", bookmark.replace("\r", ""))
    out: dict[str, list[str]] = {}
    for m in re.finditer(r'^\t\t"?([A-Z]{3})"?\s*=\s*\{', bookmark, re.M):
        end, depth = m.end(), 1
        while depth:
            depth += {"{": 1, "}": -1}.get(bookmark[end], 0)
            end += 1
        body = re.sub(r"^\s*minor\s*=\s*yes[ \t]*\n", "", bookmark[m.end():end - 1], flags=re.M)
        if re.search(r"\b(minor|label)\b", body):
            raise SystemExit(f"Start screen: the game's entry for {m[1]} has changed. Look at vanilla() in tools/start_screen.py")
        out.setdefault(m[1], []).append(re.sub(r"\n\s*\n", "\n", body).strip("\n").rstrip())
    return out


def world_entry(game: dict[str, list[str]], tag: str, labels: list[str], large: bool) -> str:
    if tag not in game:
        raise SystemExit(f"Start screen: the game's the_gathering_storm.txt has no entry for {tag}")
    head = ("" if large else "\t\t\tminor = yes\n") + f"\t\t\tlabel = {{ {' '.join(labels)} }}\n"
    return "".join(f'\t\t"{tag}" = {{\n{head}{body}\n\t\t}}\n' for body in game[tag])


def build(files: dict[str, str], prefix: str, bookmark: str) -> tuple[str, list[str]]:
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
    game, world = vanilla(bookmark), data["world"]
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
        + "".join(world_entry(game, t, [f"{prefix}_region_{data['majors']['region']}"], False) for t in data["majors"]["tags"])
        + "".join(rest)
        + END
    )

    # The second start.
    groups = world["regions"]
    of = {t: [r for r, tags in groups.items() if t in tags] for t in game}
    for t in data["majors"]["tags"]:
        of[t] = [data["majors"]["region"]]
    lost = [t for t in game if not of[t] and t not in world["without"]]
    odd = sorted({t for tags in groups.values() for t in tags} - set(game))
    if lost or odd or len(groups) != len(regions) or set(groups) != set(world["names"]) or len(world["top"]) > TOP:
        raise SystemExit(f"Start screen, the second start: in no region {lost}; not in the game's list {odd}; it needs "
                         f"{len(regions)} regions, each with a name, and at most {TOP} large flags")
    labels = {t: [f"{prefix}_region_{r}" for r in rs] for t, rs in of.items()}
    small = [t for tags in groups.values() for t in tags if t not in world["top"]]
    text += (
        f'\tbookmark = {{\n\t\tname = "{key}_WORLD_NAME"\n\t\tdesc = "{key}_WORLD_DESC"\n'
        '\t\tdate = 1936.1.1.12\n\t\tpicture = "GFX_select_date_1939"\n\t\tdefault = no\n'
        f'\t\tdefault_country = "{world["top"][0]}"\n'
        f"\t\tfilters = {{ label }}\n\t\tlabel_order = {{ {' '.join(f'{prefix}_region_{r}' for r in groups)} }}\n"
        "\t\tsort_unplayed_first = no\n\n"
        + "".join(world_entry(game, t, labels[t], True) for t in world["top"])
        + f'\t\t"---" = {{\n\t\t\thistory = "{key}_WORLD_OTHER_DESC"\n\t\t}}\n\n'
        + "".join(world_entry(game, t, labels[t], False) for t in small)
        + END + "}\n"
    )
    loc += [f' {key}_WORLD_NAME: "{world["name"]}"', f' {key}_WORLD_DESC: "{world["desc"]}"',
            f' {key}_WORLD_OTHER_DESC: "{world["other"]}"']
    start = data["start"]
    loc += [f' {prefix}_start_title: "{start["title"]}"', f' {prefix}_start_heading: "{start["heading"]}"',
            f' {prefix}_start_change: "{start["change"]}"',
            f' {prefix}_start_1: "{start["name"]}"', f' {prefix}_start_2: "{world["name"]}"',
            f' {key}_BOOKMARK_NAME: "{start["name"]}"', f' {key}_BOOKMARK_DESC: "{start["desc"]}"',
            f' {key}_BOOKMARK_OTHER_DESC: "Every other state is playable too, and so is the rest of the world. Pick any country on the map."']
    for r, name in {**regions, **world["names"]}.items():
        loc += [f' {prefix}_region_{r}: "{name}"', f' {prefix}_region_{r}_tt: "'
                + ("Show the major powers of the rest of the world." if r == data["majors"]["region"]
                   else f"Show the countries of this region: {name}.") + '"']
    return text, loc
