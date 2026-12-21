"""Share out the base game's 1936 US armed forces by where each unit was based.

Reads the base game's USA order of battle files (army, navy for both naval systems, air for both air systems)
and gives every division, naval task force and air wing to the nation that owns its location in this mod.
Units in places no nation of ours owns (the Philippines, the Canal Zone...) are dropped and listed.

Ship and aircraft designs belong to the country that created them, so every nation that receives ships or
aircraft also gets the USA's design and technology blocks from its history file, re-registered to itself.
"""
from __future__ import annotations

import re
from pathlib import Path

ORDINAL = {1: "st", 2: "nd", 3: "rd"}


def ordinal(n: int) -> str:
    return f"{n}{'th' if 10 <= n % 100 <= 20 else ORDINAL.get(n % 10, 'th')}"


NAME_PATTERNS = {
    "Infantry Division": "{n} Infantry Division",
    "National Guard Division": "{n} Division (National Guard)",
    "Cavalry Division": "{n} Cavalry Division",
    "Garrison Brigade": "{n} Garrison Brigade",
    "Marine Brigade": "{n} Marine Brigade",
}


# ------------------------------------------------------------------ parsing ----

def strip_comments(text: str) -> str:
    out, in_str = [], False
    for line in text.splitlines():
        buf = []
        for ch in line:
            if ch == '"':
                in_str = not in_str
            if ch == "#" and not in_str:
                break
            buf.append(ch)
        out.append("".join(buf))
        in_str = False
    return "\n".join(out)


def blocks(text: str, key: str) -> list[str]:
    """Bodies of every `key = { ... }` directly inside `text` (depth 0 relative to text)."""
    res, depth, i = [], 0, 0
    pat = re.compile(rf"\b{key}\s*=\s*\{{")
    while i < len(text):
        ch = text[i]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
        elif depth == 0:
            m = pat.match(text, i)
            if m and (i == 0 or not (text[i - 1].isalnum() or text[i - 1] == "_")):
                start, d, j = m.end(), 1, m.end()
                while d and j < len(text):
                    d += text[j] == "{"
                    d -= text[j] == "}"
                    j += 1
                res.append(text[start:j - 1])
                i = j
                continue
        i += 1
    return res


def top_level_statements(text: str) -> list[str]:
    """Split a history file into its top-level statements (key = value or key = { ... })."""
    out, depth, start = [], 0, None
    i = 0
    while i < len(text):
        ch = text[i]
        if start is None and not ch.isspace():
            start = i
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0 and start is not None:
                out.append(text[start:i + 1])
                start = None
        elif ch == "\n" and depth == 0 and start is not None:
            stmt = text[start:i].strip()
            if stmt and not stmt.endswith("="):
                out.append(stmt)
                start = None
        i += 1
    return out


def value(body: str, key: str) -> str | None:
    m = re.search(rf"\b{key}\s*=\s*(\"[^\"]*\"|[\w.]+)", body)
    return m.group(1).strip('"') if m else None


# -------------------------------------------------------------------- split ----

class ForceSplit:
    def __init__(self, game: Path, province_owner: dict[int, str], receivers: set[str]):
        self.game = game
        self.units = game / "history" / "units"
        self.owner = province_owner
        self.receivers = receivers
        self.dropped: list[str] = []
        self.army: dict[str, dict] = {}          # tag -> {"templates": {name: body}, "divisions": [text]}
        self.naval: dict[str, dict[str, list[str]]] = {}   # tag -> {"mtg": [fleet text], "legacy": [...]}
        self.air: dict[str, dict[str, list[str]]] = {}     # tag -> {"bba": [wing text], "legacy": [...]}

    def who(self, province: int) -> str | None:
        tag = self.owner.get(province)
        return tag if tag in self.receivers else None

    # army ----------------------------------------------------------------------
    def split_army(self) -> None:
        text = strip_comments((self.units / "USA_1936.txt").read_text(encoding="utf-8-sig", errors="replace"))
        templates = {}
        for body in blocks(text, "division_template"):
            name = value(body, "name")
            templates[name] = re.sub(r"\n\s*division_names_group\s*=\s*\w+", "", body)
        units = blocks(text, "units")[0]
        for body in blocks(units, "division"):
            loc = int(value(body, "location"))
            tmpl = value(body, "division_template")
            name = value(body, "name")
            if not name:
                order = re.search(r"name_order\s*=\s*(\d+)", body)
                name = NAME_PATTERNS.get(tmpl, "{n} " + tmpl).format(n=ordinal(int(order.group(1)))) if order else tmpl
            tag = self.who(loc)
            if not tag:
                self.dropped.append(f"army: {name} at province {loc} ({self.owner.get(loc, 'no owner')})")
                continue
            clean = re.sub(r"division_name\s*=\s*\{[^}]*\}", "", body)
            clean = re.sub(r"\bname\s*=\s*\"[^\"]*\"", "", clean)
            lines = [ln.strip() for ln in clean.splitlines() if ln.strip()]
            entry = self.army.setdefault(tag, {"templates": {}, "divisions": []})
            entry["templates"][tmpl] = templates[tmpl]
            entry["divisions"].append(f'\tdivision = {{\n\t\tname = "{name}"\n\t\t' + "\n\t\t".join(lines) + "\n\t}")

    # navy ----------------------------------------------------------------------
    def split_navy(self) -> None:
        for kind in ("mtg", "legacy"):
            path = self.units / f"USA_1936_naval_{kind}.txt"
            text = strip_comments(path.read_text(encoding="utf-8-sig", errors="replace"))
            units = blocks(text, "units")[0]
            for fleet in blocks(units, "fleet"):
                base = int(value(fleet, "naval_base"))
                for tf in blocks(fleet, "task_force"):
                    loc = int(value(tf, "location"))
                    tf_name = value(tf, "name")
                    tag = self.who(loc)
                    ships = len(re.findall(r"\bship\s*=\s*\{", tf))
                    if not tag:
                        self.dropped.append(f"navy ({kind}): {tf_name}, {ships} ships at province {loc} ({self.owner.get(loc, 'no owner')})")
                        continue
                    home = base if self.owner.get(base) == tag else loc
                    body = re.sub(r'owner\s*=\s*"?USA"?', f"owner = {tag}", tf)
                    self.naval.setdefault(tag, {"mtg": [], "legacy": []})[kind].append(
                        f'\tfleet = {{\n\t\tname = "{tf_name}"\n\t\tnaval_base = {home}\n'
                        f"\t\ttask_force = {{{body}}}\n\t}}")

    # air -----------------------------------------------------------------------
    def split_air(self, state_owner: dict[int, str]) -> None:
        for kind in ("bba", "legacy"):
            text = strip_comments((self.units / f"USA_1936_air_{kind}.txt").read_text(encoding="utf-8-sig", errors="replace"))
            wings = blocks(text, "air_wings")[0]
            for sid_s, body in self.numbered_blocks(wings):
                sid = int(sid_s)
                tag = state_owner.get(sid)
                planes = sum(int(a) for a in re.findall(r"amount\s*=\s*(\d+)", body))
                if tag not in self.receivers:
                    self.dropped.append(f"air ({kind}): {planes} aircraft in state {sid} ({tag or 'no owner'})")
                    continue
                body = re.sub(r'owner\s*=\s*"?USA"?', f'owner = "{tag}"', body)
                self.air.setdefault(tag, {"bba": [], "legacy": []})[kind].append(f"\t{sid} = {{{body}}}")

    @staticmethod
    def numbered_blocks(text: str) -> list[tuple[str, str]]:
        res, depth, i = [], 0, 0
        while i < len(text):
            ch = text[i]
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
            elif depth == 0:
                m = re.compile(r"(\d+)\s*=\s*\{").match(text, i)
                if m and (i == 0 or not text[i - 1].isalnum()):
                    d, j = 1, m.end()
                    while d and j < len(text):
                        d += text[j] == "{"
                        d -= text[j] == "}"
                        j += 1
                    res.append((m.group(1), text[m.end():j - 1]))
                    i = j
                    continue
            i += 1
        return res

    # designs and technology -------------------------------------------------------
    def history_blocks(self, tag: str) -> str:
        """The USA's 1936 naval and air design and technology blocks, re-registered to `tag`."""
        hist = next((self.game / "history" / "countries").glob("USA - *.txt"))
        text = strip_comments(hist.read_text(encoding="utf-8-sig", errors="replace"))
        has_navy, has_air = tag in self.naval, tag in self.air
        out = []
        for stmt in top_level_statements(text):
            if re.match(r"\d{4}\.\d+\.\d+\s*=", stmt):
                continue          # dated entries (1939 start) are not used
            if not stmt.startswith("if"):
                continue
            if "Man the Guns" not in stmt and "By Blood Alone" not in stmt:
                continue
            if re.search(r"\bcreate_faction", stmt):
                continue          # USA factions
            # Keep technology blocks, but drop the spirits they add (the naval treaty, USA-only ideas).
            s = re.sub(r"\n?[ \t]*add_ideas\s*=\s*(\{[^}]*\}|\w+)", "", stmt)
            s = re.sub(r'set_naval_oob\s*=\s*"USA_1936_naval_(\w+)"',
                       (lambda m: f'set_naval_oob = "{tag}_1936_naval_{m.group(1)}"') if has_navy else (lambda m: ""), s)
            s = re.sub(r'set_air_oob\s*=\s*"USA_1936_air_(\w+)"',
                       (lambda m: f'set_air_oob = "{tag}_1936_air_{m.group(1)}"') if has_air else (lambda m: ""), s)
            out.append(s)
        return "\n\n".join(out)

    def verify(self) -> list[str]:
        """Every ship and aircraft must use a design its new owner creates, and every ship's hull must be
        covered by a technology the owner receives; otherwise the game silently skips the unit."""
        problems = []
        hull_tech = {"ship_hull_light": "ship_hull_light", "ship_hull_cruiser": "ship_hull_cruiser",
                     "ship_hull_heavy": "ship_hull_heavy", "ship_hull_submarine": "ship_hull_submarine",
                     "ship_hull_carrier": "ship_hull_carrier"}
        for tag in set(self.naval) | set(self.air):
            hist = self.history_blocks(tag)
            created = set(re.findall(r'name\s*=\s*"([^"]+)"', hist))
            used = []
            for kind, items in list(self.naval.get(tag, {}).items()) + list(self.air.get(tag, {}).items()):
                for item in items:
                    used += re.findall(r'version_name\s*=\s*"([^"]+)"', item)
            for v in sorted(set(used) - created):
                problems.append(f"{tag}: uses design '{v}' that its history does not create")
            mtg = "\n".join(self.naval.get(tag, {}).get("mtg", []))
            for hull in sorted(set(re.findall(r"\b(ship_hull_(?:light|cruiser|heavy|submarine|carrier))", mtg))):
                if not re.search(rf"\b(early|basic)_{hull_tech[hull]}\b", hist):
                    problems.append(f"{tag}: has {hull} ships but no {hull} technology")
        return problems

    def run(self, state_owner: dict[int, str]) -> None:
        self.split_army()
        self.split_navy()
        self.split_air(state_owner)
