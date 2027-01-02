"""Characters: real country leaders, advisors and generals for a nation, from data/characters/<TAG>.toml.

Writes common/characters/<prefix>_<TAG>.txt and the names' localisation, and gives the generator two things for
each nation's history file: the recruit_character lines, and whether the file defines a leader for the nation's
starting ruling party (if so, that character replaces nations.toml's create_country_leader).

Each [[character]] has:
  id          unique id, <prefix>_<tag>_<name>
  name        the name shown in game
  portrait    optional sprite name; without one a character gets one of the game's generic pictures (portrait_small optional)
              an advisor may give portrait_small alone, for one of the game's own pictures
  look        whose generic picture an advisor without one gets, when it is not a white man in a suit (or in uniform, for a chief
              of staff or the high command): see LOOKS. From the source, never guessed from a name. A leader without
              a portrait uses it too, and "group" is for a leader that is a council or an organisation
  recruit     false if the character arrives later: it is then recruited at start with no role (the game recruits only
              in history files), and a focus or event runs <id>_arrives = yes to give it its roles, then promotes
              a leader with promote_character (default: recruited at start with its roles)
  source      where the facts come from (not shown in game; required, docs/standards.md section 8)
and one or more roles:
  [character.leader]   ideology (a sub-ideology, e.g. despotism), traits
  [character.advisor]  slot (political_advisor, army_chief, navy_chief, air_chief, high_command, theorist), traits,
                       cost (default 150), available (raw trigger, optional), ai (factor, default 1)
  [character.general]  traits, skill, attack, defense, planning, logistics; kind = "field_marshal" (or
                       field_marshal = true) for a field marshal, otherwise a corps commander
  [character.admiral]  traits, skill, attack, defense, maneuvering, coordination

Two optional tables, read only by tools/audit_shared.py (the shared-tree standard), record what the dossier lacks:
  [no_leader]  party = "why no real leader is given, with the dossier reference": that party gets the game's
               generated leader (docs/standards.md section 8: none is invented)
  [short]      generals, army_chief or advisors = "why": a shortfall below the standard that the dossier explains

A change of government (an election, a coup, a movement's demand for power, a shared-tree political path) runs the
scripted effect <prefix>_promote_real_leader, written here: it promotes the nation's leader for its new ruling party,
the first leader of that party in the file. A nation with no leader for that party keeps the one the game generates.
Nations with their own focus tree (data/focus/<TAG>.toml) promote their leaders by focus and event; for them the effect
only replaces a leader the game invented after an election, a coup or a movement's demand.
"""
from __future__ import annotations

import re
import tomllib

from common import DATA
from content import load_dir, script

# The game's generic advisor pictures, by `look`. It has none of a Native American, so those are the nearest it offers.
IDEA = "GFX_idea_generic_"
EUROPE = [f"{IDEA}political_advisor_europe_{i}" for i in range(1, 7)] + [
    f"{IDEA}{x}" for x in ("communist_revolutionary_commonwealth_2d", "democratic_reformer_commonwealth_2d",
                           "fascist_demagogue_commonwealth_2d", "army_europe_6")]
SOUTH = [f"{IDEA}political_advisor_south_america_{i}" for i in range(1, 4)]
LOOKS = {
    "woman": [f"{IDEA}political_advisor_female_europe"],
    "black": [f"{IDEA}political_advisor_african_{i}" for i in range(1, 4)],
    "black_woman": [f"{IDEA}political_advisor_female_africa"],
    "latin": SOUTH, "latin_woman": [f"{IDEA}political_advisor_female_south_america"],
    "native": SOUTH, "native_woman": [f"{IDEA}political_advisor_female_south_america"],
    "asian": [f"{IDEA}political_advisor_asia_{i}" for i in range(1, 4)],
}


# And its generic civilians, for a leader without a photograph: left alone, the game gives some of them a European officer.
MEN = [f"GFX_portrait_generic_europe_male_{i}" for i in ("01", "02", "03", "04", "05", "06", "08", "09", "10", "12", "14", "15")]
SOUTH_MEN = [f"GFX_portrait_generic_southamerica_male_{i}" for i in ("05", "06")]
LEADERS = {
    "woman": [f"GFX_portrait_generic_europe_female_{i}" for i in ("13", "16")],
    "black": [f"GFX_portrait_generic_africa_male_{i}" for i in ("01", "03", "05")],
    "latin": SOUTH_MEN, "native": SOUTH_MEN,
    "group": ["GFX_portrait_south_america_generic_leader_1"],   # a man in a hat whose face cannot be seen
}
KINDS = {*LOOKS, *LEADERS, "officer", "civilian"}


def least_used(c, tag: str, name: str, fits: list[str]) -> str:
    """The picture this country has used least, and among those one chosen by the name, so that it stays the same from one
    build to the next."""
    used = c.__dict__.setdefault("generic_faces", {}).setdefault(tag, {})
    turn = sum(map(ord, name)) % len(fits)
    face = min(fits[turn:] + fits[:turn], key=lambda x: used.get(x, 0))
    used[face] = used.get(face, 0) + 1
    return face


def leader_portrait(c, ch: dict, tag: str, where: str) -> str:
    """The line for the leader's picture of somebody who has no photograph of ours."""
    face = least_used(c, tag, ch["name"], LEADERS.get(ch.get("look"), MEN))
    if c.refs.gfx and face not in c.refs.gfx:
        c.errors.append(f"{where}: {ch['id']} portrait {face} does not exist")
    return f"\t\t\tcivilian = {{ large = {face} }}"


def advisor_faces(ch: dict, canadian: bool) -> list[str]:
    """The generic pictures that would do for this advisor."""
    look, slot, home = ch.get("look"), ch["advisor"]["slot"], "ENG" if canadian else "USA"
    traits = " ".join(ch["advisor"].get("traits", []))
    officer = look == "officer" or (slot not in ("political_advisor", "theorist") and look != "civilian")
    if officer and (slot == "air_chief" or "air_" in traits):
        return [f"{IDEA}air_{'south_america' if look == 'native' else 'europe'}_{i}" for i in range(1, 4)]
    if look in LOOKS:
        return LOOKS[look]
    if officer:
        return [f"GFX_idea_{home}_generic_{'navy' if slot == 'navy_chief' else 'land'}_{i}" for i in range(1, 4 if slot == "navy_chief" else 6)]
    return [*EUROPE, f"GFX_idea_{home}_generic_1"]


def advisor_portrait(c, ch: dict, tag: str, canadian: bool, where: str) -> list[str]:
    """The portraits block of an advisor who has no photograph of ours."""
    small = ch.get("portrait_small") or least_used(c, tag, ch["name"], advisor_faces(ch, canadian))
    if c.refs.gfx and small not in c.refs.gfx:
        c.errors.append(f"{where}: {ch['id']} portrait {small} does not exist")
    leader = [leader_portrait(c, ch, tag, where)] if "leader" in ch else []
    return ["\t\tportraits = {", *leader, f"\t\t\tarmy = {{ small = {small} }}", "\t\t}"]


SLOTS = {"political_advisor", "army_chief", "navy_chief", "air_chief", "high_command", "theorist"}


def game_traits(game) -> set[str]:
    """Every trait name the base game gives a character, plus those its trait files define."""
    names: set[str] = set()
    for f in (game / "common" / "characters").glob("*.txt"):
        for body in re.findall(r"traits\s*=\s*\{([^}]*)\}", f.read_text(encoding="utf-8-sig", errors="replace")):
            names.update(re.findall(r"[A-Za-z_][A-Za-z0-9_]*", body))
    for sub in ("country_leader", "unit_leader"):
        for f in (game / "common" / sub).glob("*.txt"):
            names.update(re.findall(r"(?m)^\t([A-Za-z_][A-Za-z0-9_]*)\s*=\s*\{", f.read_text(encoding="utf-8-sig", errors="replace")))
    return names


def sub_ideologies(game) -> dict[str, str]:
    """Sub-ideology -> its ideology group (ruling party), read from the base game."""
    text = (game / "common" / "ideologies" / "00_ideologies.txt").read_text(encoding="utf-8-sig", errors="replace")
    out, group, depth, in_types = {}, None, 0, False
    for line in text.splitlines():
        line = line.split("#")[0]
        m = re.match(r"\s*([A-Za-z_]+)\s*=\s*\{", line)
        if m:
            if depth == 1:
                group = m.group(1)
            elif depth == 2 and m.group(1) == "types":
                in_types = True
            elif depth == 3 and in_types:
                out[m.group(1)] = group
        depth += line.count("{") - line.count("}")
        if depth <= 2:
            in_types = False
    return out


def build(c) -> None:
    """Writes each country's characters, the effects that give roles to those who arrive later, and the effect that promotes a
    real leader after a change of government. Fills `c.known_characters`, and `c.character_history` and
    `c.character_leader` for the history files."""
    traits = game_traits(c.game)
    ideologies = sub_ideologies(c.game)
    seen: set[str] = set()
    canadian = {t for f in ("canada", "breakaways")
                for t in tomllib.loads((DATA / f"{f}.toml").read_text(encoding="utf-8"))["nations"]}
    arrivals: list[str] = []
    promote: dict[str, dict[str, tuple[str, bool]]] = {}   # tag -> ruling party -> (leader, arrives later)
    tree_leaders: dict[str, dict[str, list[tuple[str, bool]]]] = {}   # the same for states with their own tree, in order
    for stem, data in load_dir("characters"):
        tag = stem
        where = f"data/characters/{stem}.toml"
        if tag not in c.countries:
            c.errors.append(f"{where}: {tag} is not a generated nation")
            continue
        blocks, recruits = [], []
        faces: set[tuple[str, int]] = set()   # the generic officer portraits this country has used
        for ch in data.get("character", []):
            cid = ch["id"]
            if cid in seen:
                c.errors.append(f"{where}: character {cid} is defined twice")
            seen.add(cid)
            c.known_characters.add(cid)
            if not cid.startswith(f"{c.prefix}_{tag.lower()}_"):
                c.errors.append(f"{where}: {cid} should start with {c.prefix}_{tag.lower()}_")
            if not ch.get("source"):
                c.errors.append(f"{where}: {cid} has no source (docs/standards.md section 8)")
            lines = [f"\t{cid} = {{", f"\t\tname = {cid}"]
            c.loc.append(f' {cid}: "{ch["name"]}"')
            pic = ch.get("portrait")
            if ch.get("look") and ch["look"] not in KINDS:
                c.errors.append(f"{where}: {cid} look '{ch['look']}' is not one of {sorted(KINDS)}")
            if pic:
                if pic not in c.refs.gfx and not pic.startswith(f"GFX_portrait_{c.prefix}_"):
                    c.errors.append(f"{where}: {cid} portrait {pic} does not exist")
                photo = pic.removeprefix(f"GFX_portrait_{c.prefix}_")
                if pic != photo and "_" in photo and not (DATA.parent / "assets" / "portraits" / f"{photo}.tga").exists():
                    c.errors.append(f"{where}: {cid} has no photograph assets/portraits/{photo}.tga")
                # A photograph of ours is far too large for the advisor's slot, so the generator makes a small one.
                small = ch.get("portrait_small", f"{pic}_small" if "advisor" in ch and pic != photo and "_" in photo else pic)
                lines += ["\t\tportraits = {", f"\t\t\tcivilian = {{ large = {pic} small = {small} }}",
                          f"\t\t\tarmy = {{ large = {pic} small = {small} }}",
                          f"\t\t\tnavy = {{ large = {pic} small = {small} }}", "\t\t}"]
            elif "general" in ch or "admiral" in ch:
                # The game fills in a commander's missing face on some screens and leaves others blank, so name one here.
                kind, last = ("navy", 3) if "admiral" in ch and "general" not in ch else ("land", 9)
                # Chosen by the name, so that an officer who serves a province and then its breakaway keeps his face.
                origin = "Britain" if tag in canadian else "USA"
                turn = sum(map(ord, ch["name"])) % last
                while (kind, turn) in faces and len([k for k, _ in faces if k == kind]) < last:
                    turn = (turn + 1) % last
                faces.add((kind, turn))
                pic = f"GFX_Portrait_{origin}_Generic_{kind}_{turn + 1}"
                for sprite in (pic, f"{pic}_small"):
                    if c.refs.gfx and sprite not in c.refs.gfx:
                        c.errors.append(f"{where}: {cid} portrait {sprite} does not exist")
                lines += ["\t\tportraits = {", *([f"\t\t\tcivilian = {{ large = {pic} }}"] if "leader" in ch else []),
                          f"\t\t\tarmy = {{ large = {pic} small = {pic}_small }}",
                          f"\t\t\tnavy = {{ large = {pic} small = {pic}_small }}", "\t\t}"]
            elif "advisor" in ch:
                lines += advisor_portrait(c, ch, tag, tag in canadian, where)
            else:
                lines += ["\t\tportraits = {", leader_portrait(c, ch, tag, where), "\t\t}"]
            later = not ch.get("recruit", True)
            arrive = []   # for a character who arrives later: the effect lines that give it its roles
            roles = [r for r in ("leader", "advisor", "general", "admiral") if r in ch]
            if not roles:
                c.errors.append(f"{where}: {cid} has no role (leader, advisor, general or admiral)")
            for role in roles:
                r = ch[role]
                for t in r.get("traits", []):
                    if t not in traits:
                        c.errors.append(f"{where}: {cid} trait '{t}' is not a game trait")
                tr = " ".join(r.get("traits", []))
                start = len(lines)
                if role == "leader":
                    ideo = r["ideology"]
                    if ideo not in ideologies:
                        c.errors.append(f"{where}: {cid} ideology '{ideo}' is not a sub-ideology")
                    else:
                        if ch.get("recruit", True) and ideologies[ideo] == c.countries[tag].get("ruling_party"):
                            c.character_leader.add(tag)
                        if not (DATA / "focus" / f"{tag}.toml").exists():
                            promote.setdefault(tag, {}).setdefault(ideologies[ideo], (cid, later))
                        elif tag != "FED":   # Washington's succession is its own (tools/washington.py)
                            tree_leaders.setdefault(tag, {}).setdefault(ideologies[ideo], []).append((cid, later))
                    lines += ["\t\tcountry_leader = {", f"\t\t\tideology = {ideo}", f"\t\t\ttraits = {{ {tr} }}",
                              '\t\t\texpire = "1965.1.1.1"', "\t\t\tid = -1", "\t\t}"]
                elif role == "advisor":
                    slot = r["slot"]
                    if slot not in SLOTS:
                        c.errors.append(f"{where}: {cid} advisor slot '{slot}' is not one of {sorted(SLOTS)}")
                    lines += ["\t\tadvisor = {", f"\t\t\tslot = {slot}", f"\t\t\tidea_token = {cid}",
                              f"\t\t\tallowed = {{ original_tag = {tag} }}"]
                    if r.get("available"):
                        c.check_script(r["available"], f"{where}: {cid} available")
                        lines += ["\t\t\tavailable = {", script(r["available"], 4), "\t\t\t}"]
                    lines += [f"\t\t\ttraits = {{ {tr} }}", f"\t\t\tcost = {r.get('cost', 150)}",
                              f"\t\t\tai_will_do = {{ factor = {r.get('ai', 1)} }}", "\t\t}"]
                elif role == "admiral":
                    lines += ["\t\tnavy_leader = {", f"\t\t\ttraits = {{ {tr} }}", f"\t\t\tskill = {r['skill']}",
                              f"\t\t\tattack_skill = {r['attack']}", f"\t\t\tdefense_skill = {r['defense']}",
                              f"\t\t\tmaneuvering_skill = {r['maneuvering']}",
                              f"\t\t\tcoordination_skill = {r['coordination']}", "\t\t\tlegacy_id = -1", "\t\t}"]
                else:
                    key = r.get("kind", "field_marshal" if r.get("field_marshal") else "corps_commander")
                    if key not in ("corps_commander", "field_marshal"):
                        c.errors.append(f"{where}: {cid} general kind '{key}' is not corps_commander or field_marshal")
                    lines += [f"\t\t{key} = {{", f"\t\t\ttraits = {{ {tr} }}", f"\t\t\tskill = {r['skill']}",
                              f"\t\t\tattack_skill = {r['attack']}", f"\t\t\tdefense_skill = {r['defense']}",
                              f"\t\t\tplanning_skill = {r['planning']}", f"\t\t\tlogistics_skill = {r['logistics']}",
                              "\t\t\tlegacy_id = -1", "\t\t}"]
                if later:
                    # The game recruits characters only in history files: a character who arrives later is recruited at
                    # start with no role, and <id>_arrives gives it its roles (as the base game's focuses do).
                    block = [l for l in lines[start:] if l.strip() not in ("id = -1", "legacy_id = -1")]
                    del lines[start:]
                    inner = block
                    if role in ("general", "admiral"):
                        # The role effects take the skills directly, not inside a corps_commander or navy_leader block.
                        inner = block[1:-1]
                    elif role == "advisor":
                        # An advisor role added by script may hold no triggers (allowed, available, ai_will_do): the
                        # second 0.8 run logged an error for each. Its arrival is its condition.
                        inner, skip = [], 0
                        for l in block:
                            if skip:
                                skip += l.count("{") - l.count("}")
                                continue
                            key = l.strip().split(" ")[0]
                            if key in ("allowed", "available", "ai_will_do"):
                                skip = l.count("{") - l.count("}")
                                continue
                            inner.append(l)
                    wrap, extra = {"leader": ("add_country_leader_role", "promote_leader = no"),
                                   "advisor": ("add_advisor_role", "activate = no"),
                                   "admiral": ("add_naval_commander_role", ""),
                                   "general": (f"add_{block[0].strip().split()[0]}_role", "")}[role]
                    arrive += [f"\t{wrap} = {{", f"\t\tcharacter = {cid}"] + inner + ([f"\t\t{extra}"] if extra else []) + ["\t}"]
            lines.append("\t}")
            blocks.append("\n".join(lines))
            recruits.append(f"recruit_character = {cid}")
            if later:
                # Once only: a leader arrives at the first change of government that brings its party to power.
                arrivals.append(f"{cid}_arrives = {{\n\tif = {{ limit = {{ NOT = {{ has_country_flag = {cid}_arrived }} }}\n"
                                f"\tset_country_flag = {cid}_arrived\n" + "\n".join(arrive) + "\n\t}\n}\n")
        c.emit(f"common/characters/{c.prefix}_{tag}.txt", "characters = {\n" + "\n\n".join(blocks) + "\n}\n", bom=True)
        c.character_history.setdefault(tag, []).extend(recruits)
    if arrivals:
        c.emit(f"common/scripted_effects/{c.prefix}_characters.txt",
               "# Generated by tools/characters.py. Do not edit.\n\n" + "\n".join(arrivals))

    # The leader for the new ruling party, run after every change of government (see the docstring).
    branches = []
    for tag, parties in sorted(promote.items()):
        inner = " ".join(f"{'if' if i == 0 else 'else_if'} = {{ limit = {{ has_government = {party} }} "
                         f"{f'{cid}_arrives = yes ' if later else ''}promote_character = {cid} }}"
                         for i, (party, (cid, later)) in enumerate(sorted(parties.items())))
        branches.append(f"\t{'if' if not branches else 'else_if'} = {{ limit = {{ tag = {tag} }} {inner} }}")
    # A state with its own tree promotes its leaders by focus and event, but an election, a coup or a movement can also
    # change its government. If that leaves the game's invented leader in office, the first of the state's own people
    # for the party who is still in the country takes over. A leader its tree has already chosen is left alone.
    for tag, parties in sorted(tree_leaders.items()):
        roles = "".join(f.read_text(encoding="utf-8") for f in (DATA / "focus" / f"{tag}.toml", DATA / "events" / f"{tag}.toml")
                        if f.exists())
        own = {cid for people in parties.values() for cid, _ in people}
        own |= set(re.findall(r"add_country_leader_role\s*=\s*\{\s*character\s*=\s*(\w+)", roles))
        known = " ".join(f"has_country_leader = {{ character = {cid} }}" for cid in sorted(own))
        inner = " ".join(
            f"{'if' if i == 0 else 'else_if'} = {{ limit = {{ has_government = {party} }} "
            + " ".join(f"{'if' if n == 0 else 'else_if'} = {{ limit = {{ has_character = {cid} }} "
                       f"{f'{cid}_arrives = yes ' if later else ''}promote_character = {cid} }}"
                       for n, (cid, later) in enumerate(people)) + " }"
            for i, (party, people) in enumerate(sorted(parties.items())))
        branches.append(f"\t{'if' if not branches else 'else_if'} = {{ limit = {{ tag = {tag} }} "
                        f"if = {{ limit = {{ NOT = {{ OR = {{ {known} }} }} }} {inner} }} }}")
    body = "\n".join(branches) or "\tif = { limit = { always = no } }"
    text = (f"# Generated by tools/characters.py from data/characters. Do not edit.\n\n"
            f"{c.prefix}_promote_real_leader = {{\n{body}\n}}\n")
    c.check_script(text, "tools/characters.py promote_real_leader")
    c.emit(f"common/scripted_effects/{c.prefix}_character_effects.txt", text)
