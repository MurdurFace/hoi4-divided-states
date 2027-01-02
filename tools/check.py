"""Sanity checks that catch most crash-on-launch mistakes. Needs no game install.

Usage:  python tools/check.py      (exit code 1 if anything is wrong)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import IDEOLOGIES, MOD, ROOT, VANILLA_TAGS, enabled_nations, load_table  # noqa: E402
import check_panels  # noqa: E402
from spelling import american

errors: list[str] = []


def err(msg: str) -> None:
    """Record a problem. main() prints them all at the end."""
    errors.append(msg)


def strip_script(text: str) -> str:
    """Script without its comments and the contents of its strings, so that brackets in them do not count."""
    text = re.sub(r'"[^"\n]*"', '""', text)
    return re.sub(r"#.*", "", text)


def check_braces() -> None:
    """Every script file closes the brackets it opens."""
    for f in MOD.rglob("*.txt"):
        text = strip_script(f.read_text(encoding="utf-8-sig", errors="replace"))
        depth = 0
        for ch in text:
            depth += ch == "{"
            depth -= ch == "}"
            if depth < 0:
                break
        if depth != 0:
            err(f"{f.relative_to(ROOT)}: unbalanced braces")


def check_byte_order_marks() -> None:
    """Localisation must start with a byte-order mark; script files must not (the game rejects it in
    common/ideas, and no base game file in common/ has one)."""
    for f in MOD.rglob("*.txt"):
        if f.read_bytes().startswith(b"\xef\xbb\xbf"):
            err(f"{f.relative_to(ROOT)}: script files must not start with a byte-order mark")


def check_localisation() -> set[str]:
    """The English texts: byte-order mark, header, one well-formed line for each key, no key twice, American spelling. Returns the
    keys."""
    keys: set[str] = set()
    for f in (MOD / "localisation" / "english").rglob("*.yml"):
        raw = f.read_bytes()
        rel = f.relative_to(ROOT)
        if not raw.startswith(b"\xef\xbb\xbf"):
            err(f"{rel}: must be saved as UTF-8 with BOM")
        lines = raw.decode("utf-8-sig").splitlines()
        if not lines or not re.match(r"l_\w+:\s*$", lines[0]):
            err(f"{rel}: first line must be a language header such as 'l_english:'")
        for i, line in enumerate(lines[1:], start=2):
            if not line.strip() or line.strip().startswith("#"):
                continue
            m = re.match(r'\s+([\w.\-]+):\d*\s+"(.*)"\s*$', line)
            if not m:
                err(f"{rel}:{i}: malformed line")
            elif m.group(1) in keys:
                err(f"{rel}:{i}: duplicate key {m.group(1)}")
            else:
                keys.add(m.group(1))
                if american(m.group(2)) != m.group(2):
                    british = [w for w in re.findall(r"[A-Za-z]+", m.group(2)) if american(w) != w]
                    err(f"{rel}:{i}: {m.group(1)} has British spelling ({', '.join(british)}); see tools/spelling.py")
    return keys


def check_nations(loc_keys: set[str]) -> None:
    table = load_table()
    nations = enabled_nations(table)
    vanilla = set(VANILLA_TAGS.read_text(encoding="utf-8").split()) if VANILLA_TAGS.exists() else set()
    if not vanilla:
        err("data/vanilla_tags.txt is missing - run tools/generate.py")
    claimed: dict[int, str] = {}
    for tag, n in nations.items():
        if not re.fullmatch(r"[A-Z][A-Z0-9]{2}", tag):
            err(f"{tag}: tags must be 3 characters, capitals and digits")
        if tag in vanilla and not n.get("vanilla_tag"):
            err(f"{tag}: already used by the base game - pick another tag or set vanilla_tag = true")
        if n.get("vanilla_tag") and tag not in vanilla:
            err(f"{tag}: vanilla_tag = true but the base game has no such tag")
        states_only = n.get("content") == "states_only"
        if states_only and not n.get("vanilla_tag"):
            err(f"{tag}: content = \"states_only\" needs a base game tag (vanilla_tag = true)")
        for field in ("name", "states", "capital") + (() if states_only else ("adjective",)):
            if field not in n:
                err(f"{tag}: missing '{field}'")
        if n.get("capital") not in n.get("states", []):
            err(f"{tag}: capital must be one of its states")
        for sid in n.get("states", []):
            if sid in claimed:
                err(f"state {sid} is claimed by both {claimed[sid]} and {tag}")
            claimed[sid] = tag
            if not list((MOD / "history" / "states").glob(f"{sid}-*.txt")) and \
               not list((MOD / "history" / "states").glob(f"{sid} *.txt")):
                err(f"{tag}: no generated state file for state {sid} - run tools/generate.py")
        if states_only:
            continue
        for sid in n.get("states", []):
            for f in (MOD / "history" / "states").glob(f"{sid}[- ]*.txt"):
                live = re.sub(r"#.*", "", f.read_text(encoding="latin-1"))   # a commented-out core is no core
                if not re.search(rf"\badd_core_of\s*=\s*{tag}\b", live):
                    err(f"{tag}: state {sid} is not its core in {f.name}")
        for sub in ("", "medium/", "small/"):
            # a base game country may keep the base game's flags
            if not n.get("vanilla_tag") and not (MOD / "gfx" / "flags" / f"{sub}{tag}.tga").exists():
                err(f"{tag}: missing flag gfx/flags/{sub}{tag}.tga")
        for ideo in IDEOLOGIES:
            for suffix in ("", "_DEF", "_ADJ"):
                if f"{tag}_{ideo}{suffix}" not in loc_keys:
                    err(f"{tag}: missing name text {tag}_{ideo}{suffix}")
        if not list((MOD / "history" / "countries").glob(f"{tag} - *.txt")):
            err(f"{tag}: missing history/countries file")


# Leader ideologies by party, from the base game's common/ideologies/00_ideologies.txt (version 1.20).
LEADER_IDEOLOGIES = {
    "democratic": {"conservatism", "liberalism", "socialism", "populism"},
    "neutrality": {"despotism", "oligarchism", "anarchism", "moderatism", "centrism"},
    "fascism": {"nazism", "gen_nazism", "fascism_ideology", "falangism", "rexism"},
    "communism": {"marxism", "leninism", "stalinism", "anti_revisionism", "anarchist_communism"},
}


def check_flags() -> None:
    """Flags must be uncompressed 32-bit TGA at the sizes the game uses."""
    import struct
    sizes = {"": (82, 52), "medium": (41, 26), "small": (10, 7)}
    for sub, (w, h) in sizes.items():
        for f in (MOD / "gfx" / "flags" / sub).glob("*.tga"):
            raw = f.read_bytes()
            kind, fw, fh, bpp = raw[2], *struct.unpack_from("<HH", raw, 12), raw[16]
            if kind != 2 or bpp != 32 or (fw, fh) != (w, h):
                err(f"{f.relative_to(ROOT)}: expected an uncompressed 32-bit {w}x{h} TGA, got type {kind}, {bpp}-bit {fw}x{fh}")


def check_politics() -> None:
    """Each nation's popularities add up to 100, and its ruling party and leader fit together."""
    table = load_table()
    defaults = table["defaults"]
    for tag, n in enabled_nations(table).items():
        if n.get("content") == "states_only":
            continue
        party = n.get("ruling_party", defaults["ruling_party"])
        pops = n.get("popularities", defaults["popularities"])
        if sum(pops.values()) != 100:
            err(f"{tag}: popularities add up to {sum(pops.values())}, not 100")
        if pops.get(party, 0) <= 0:
            err(f"{tag}: the ruling party {party} has no popularity")
        ideo = n.get("leader_ideology")
        if n.get("leader") and ideo not in LEADER_IDEOLOGIES.get(party, set()):
            err(f"{tag}: leader ideology {ideo} does not belong to the ruling party {party}")


def check_provinces() -> None:
    """The Canadian provinces and Newfoundland (data/canada.toml), and that every Canadian region has an owner."""
    import canada
    nations = canada.load()["nations"]
    american = {s for n in enabled_nations(load_table()).values() for s in n["states"]}
    claimed: dict[int, str] = {}
    for tag, n in nations.items():
        if sum(n["popularities"].values()) != 100 or n["popularities"].get(n["ruling_party"], 0) <= 0:
            err(f"{tag}: popularities must add up to 100 and include the ruling party")
        if n["leader_ideology"] not in LEADER_IDEOLOGIES[n["ruling_party"]]:
            err(f"{tag}: leader ideology {n['leader_ideology']} does not belong to {n['ruling_party']}")
        if n["capital"] not in n["states"]:
            err(f"{tag}: capital must be one of its states")
        for sid in n["states"]:
            if sid in claimed or sid in american:
                err(f"state {sid} is claimed by {tag} and {claimed.get(sid, 'an American state')}")
            claimed[sid] = tag
    left = set()
    for f in (MOD / "history" / "states").glob("*.txt"):
        if re.search(r"\bowner\s*=\s*(CAN|ENG)\b", text := f.read_text(encoding="latin-1")):
            sid = int(re.search(r"\bid\s*=\s*(\d+)", text)[1])
            left |= {sid} - {canada.load()["ottawa"]["state"]}
    if left:
        err(f"Canadian regions with no province: {sorted(left)}")


def check_late_promotions() -> None:
    """A character who arrives later (recruit = false) has no leader role until its <id>_arrives effect runs, so a
    promotion without it does nothing. Ohio's tree promoted Bricker, Coxey, Effinger and Williamson that way."""
    import tomllib
    late = set()
    for f in sorted((ROOT / "data" / "characters").glob("*.toml")):
        with open(f, "rb") as fh:
            late |= {ch["id"] for ch in tomllib.load(fh).get("character", []) if ch.get("recruit", True) is False}
    for folder in ("focus", "events", "history"):
        for f in sorted((ROOT / "data" / folder).glob("*.toml")):
            lines = f.read_text(encoding="utf-8").splitlines()
            for i, line in enumerate(lines):
                m = re.search(r"promote_character = (\w+)", line)
                if m and m.group(1) in late and f"{m.group(1)}_arrives" not in "\n".join(lines[max(0, i - 6):i]):
                    err(f"{f.relative_to(ROOT)}:{i + 1}: promotes {m.group(1)}, who arrives later, without "
                        f"{m.group(1)}_arrives = yes before it")


def check_portraits() -> None:
    """Every portrait of ours that a leader names has a sprite, and the sprite has its picture."""
    gfx = (MOD / "interface" / "dsa_portraits.gfx").read_text(encoding="utf-8-sig")
    sprites = dict(re.findall(r'name = "(GFX_portrait_dsa_\w+)"\s+texturefile = "([^"]+)"', gfx))
    for name, texture in sprites.items():
        if not (MOD / texture).exists():
            err(f"portrait {name}: {texture} is missing")
    for folder in ("common/characters", "history/countries"):
        for f in sorted((MOD / folder).glob("*.txt")):
            for name in sorted(set(re.findall(r"GFX_portrait_dsa_\w+", f.read_text(encoding="utf-8-sig")))):
                if name not in sprites:
                    err(f"{f.relative_to(MOD)}: {name} is not in interface/dsa_portraits.gfx")
    # A commander without a portrait of his own has a face on some of the game's screens and none on others.
    for f in sorted((MOD / "common/characters").glob("*.txt")):
        for cid, body in re.findall(r"^\t(\w+) = \{\n(.*?)^\t\}", f.read_text(encoding="utf-8-sig"), re.M | re.S):
            if re.search(r"(corps_commander|field_marshal|navy_leader) = ", body) and "portraits = {" not in body:
                err(f"{f.relative_to(MOD)}: {cid} is a commander with no portrait")
            elif "advisor = {" in body and "small = " not in body:
                err(f"{f.relative_to(MOD)}: {cid} is an advisor with no portrait")
            elif "country_leader = {" in body and "civilian = " not in body:
                err(f"{f.relative_to(MOD)}: {cid} is a country leader with no portrait")
    # Advisors who arrive later get the role from an effect, and the picture from their own entry all the same.
    late = (MOD / "common/scripted_effects/dsa_characters.txt").read_text(encoding="utf-8-sig")
    entries = "".join(f.read_text(encoding="utf-8-sig") for f in sorted((MOD / "common/characters").glob("*.txt")))
    for cid in sorted(set(re.findall(r"add_advisor_role = \{\s+character = (\w+)", late))):
        if "small = " not in re.search(rf"^\t{cid} = \{{\n(.*?)^\t\}}", entries, re.M | re.S)[1]:
            err(f"{cid} arrives as an advisor with no portrait")


def check_shared_standard() -> None:
    """The shared-tree standard's hard requirements (docs/standards.md, section 14), from tools/audit_shared.py: every state on the
    shared tree keeps its dossier, two to four starting spirits, an agenda, three to six dated historical events, and
    a real leader or a recorded reason for each party."""
    from audit_shared import hard_problems
    for problem in hard_problems():
        err(problem)


def check_requirements(loc_keys: set[str]) -> None:
    """No requirement shows the player the bare id of a flag or a number (tools/requirements.py)."""
    from requirements import missing
    for problem in missing(loc_keys):
        err(problem)


def check_dead_ends() -> None:
    """No focus locks for good in the middle of a branch (tools/dead_ends.py)."""
    from dead_ends import problems
    for problem in problems():
        err(problem)


def check_red_badge() -> None:
    """Portrait_USA_Generic_1 wears a hammer and sickle: for a communist leader only."""
    for f in [*(MOD / "common").rglob("*.txt"), *(MOD / "events").glob("*.txt")]:
        for name, ideo in re.findall(r'create_country_leader = \{ name = "([^"]+)"[^{}]*Portrait_USA_Generic_1\.dds"[^{}]*?ideology = (\w+)',
                                     f.read_text(encoding="utf-8-sig")):
            if ideo not in ("marxism", "leninism", "stalinism", "anti_revisionism", "anarchist_communism"):
                err(f"{f.relative_to(ROOT)}: {name} ({ideo}) has the portrait with a hammer and sickle")


def check_remnant() -> None:
    """A weak government still sits in Washington (docs/lore.md): no text may say that it is gone."""
    gone = re.compile(r"\b(?:there (?:is|was) no(?: longer a)? (?:Congress|Senate|Supreme Court|Treasury|War Department|Navy Department|Washington|"
                      r"federal government)\b(?! \w+ing)|(?:Washington|Congress|The Treasury|The Senate) is gone)", re.I)
    for f in (MOD / "localisation" / "english").rglob("*.yml"):
        for line in f.read_text(encoding="utf-8-sig").splitlines():
            if m := gone.search(line):
                err(f"{f.relative_to(ROOT)}: {line.split(':')[0].strip()} says \"{m[0]}\"; Washington is weak, not gone (docs/lore.md)")


def main() -> None:
    if not (MOD / "descriptor.mod").exists():
        err("mod/descriptor.mod is missing - run tools/generate.py")
    elif 'dependencies={\n\t"Map Immersion Overhaul"' not in (MOD / "descriptor.mod").read_text(encoding="utf-8"):
        err("mod/descriptor.mod does not name Map Immersion Overhaul: loaded after us, that mod crashes the game (docs/modding_notes.md)")
    check_braces()
    check_flags()
    check_politics()
    check_provinces()
    check_byte_order_marks()
    check_late_promotions()
    check_portraits()
    check_shared_standard()
    loc_keys = check_localisation()
    for f in (MOD / "common" / "decisions").glob("*.txt"):   # a missing one shows as a bare key
        for key in set(re.findall(r"custom_cost_text = (\w+)", f.read_text(encoding="utf-8-sig"))):
            for k in (key, key + "_blocked", key + "_tooltip"):
                if k not in loc_keys:
                    err(f"{f.relative_to(ROOT)}: no text for {k}")
    check_requirements(loc_keys)
    check_dead_ends()
    check_red_badge()
    check_panels.check(err)
    check_remnant()
    check_nations(loc_keys)
    if errors:
        print("\n".join(errors))
        print(f"\n{len(errors)} problem(s) found")
        sys.exit(1)
    print("All checks passed")


if __name__ == "__main__":
    main()
