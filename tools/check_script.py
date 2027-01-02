"""Walk the generated script the way the game does and report what the generator's name checks cannot see.

Usage: python3 tools/check_script.py

tools/content.py checks that every word is one the game knows. This checks how the words are used:
- an effect inside a trigger, or a trigger inside an effect;
- an effect or trigger in the wrong scope (a state effect on a country, and so on), from the game's documentation;
- values: technologies and their categories, buildings, states, equipment, traits, opinion modifiers, tooltips;
- flags read but never set, spirits never given, events never fired and characters who never arrive.

Needs the game's files, like the generator. Prints one line per finding; exits 1 if there are any errors.
"""
from __future__ import annotations

import collections
import re
import sys
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import DATA, IDEOLOGIES, MOD, game_dir  # noqa: E402

TOKEN = re.compile(r'"[^"\n]*"|#[^\n]*|[{}]|[<>=!]+|[^\s{}<>=!"#]+')
errors: collections.Counter = collections.Counter()
notes: collections.Counter = collections.Counter()


def parse(text: str) -> list:
    """Game script as nested lists: (key, value) for a pair, where the value is a string or another list."""
    toks = [t for t in TOKEN.findall(text) if not t.startswith("#")]
    pos = 0

    def block() -> list:
        nonlocal pos
        out = []
        while pos < len(toks) and toks[pos] != "}":
            key = toks[pos]
            pos += 1
            if pos < len(toks) and toks[pos] in ("=", "<", ">", "<=", ">=", "=="):
                pos += 1
                if toks[pos] == "{":
                    pos += 1
                    out.append((key, block()))
                    pos += 1
                else:
                    out.append((key, toks[pos]))
                    pos += 1
            elif key == "{":
                out.append(("", block()))
                pos += 1
            else:
                out.append((key, None))
        return out
    return block()


def doc(path: Path) -> dict[str, set[str]]:
    out: dict[str, set[str]] = {}
    for m in re.finditer(r"^## (\S+)\n\n\* Supported Scopes: ([^\n]*)", path.read_text(encoding="utf-8"), re.M):
        out.setdefault(m[1].lower(), set()).update(s.strip() for s in (m[2].strip() or "any").split(","))
    return out


def names(folder: Path, pattern: str) -> set[str]:
    found: set[str] = set()
    for f in folder.rglob("*.txt"):
        found |= set(re.findall(pattern, f.read_text(encoding="utf-8-sig", errors="replace"), re.M))
    return found


FLOW_E = {"if", "else_if", "else", "hidden_effect", "random", "effect_tooltip", "while_loop_effect", "for_each_scope_loop",
          "for_loop_effect", "random_list", "meta_effect", "custom_effect_tooltip", "log", "limit"}
FLOW_T = {"and", "or", "not", "if", "else", "else_if", "limit", "hidden_trigger", "custom_trigger_tooltip", "count_triggers",
          "tooltip", "amount", "count"}
IGNORE = {"always", "date", "tooltip", "factor", "add", "base", "chance", "prioritize", "include_locked"}


class Walker:
    def __init__(self, game: Path):
        d = game / "documentation"
        self.eff, self.tri = doc(d / "effects_documentation.md"), doc(d / "triggers_documentation.md")
        se, st = "common/scripted_effects", "common/scripted_triggers"
        head = r"^([A-Za-z_][\w.]*)\s*=\s*\{"
        self.seff = {n.lower() for n in names(game / se, head) | names(MOD / se, head)}
        self.stri = {n.lower() for n in names(game / st, head) | names(MOD / st, head)}
        tech = "\n".join(f.read_text(encoding="utf-8-sig", errors="replace") for root in (game, MOD) for f in (root / "common/technologies").glob("*.txt"))
        self.techs = set(re.findall(r"^\t(\w+)\s*=\s*\{", tech, re.M))
        self.cats = names(game / "common/technology_tags", r"^\s*(\w+)")
        for m in re.finditer(r"categories\s*=\s*\{([^}]*)\}", tech):
            self.cats |= set(m[1].split())
        self.buildings = names(game / "common/buildings", r"^\t(\w+)\s*=\s*\{")
        self.states = {int(m) for m in names(game / "history/states", r"^\s*id\s*=\s*(\d+)")}
        self.states |= {int(m) for m in names(MOD / "history/states", r"^\s*id\s*=\s*(\d+)")}
        self.equip = names(game / "common/units/equipment", r"^\t(\w+)\s*=\s*\{")
        self.opinion = names(game / "common/opinion_modifiers", r"^\t(\w+)\s*=\s*\{") | \
            names(MOD / "common/opinion_modifiers", r"^\s+(\w+)\s*=\s*\{")
        self.loc = set()
        for root in (game / "localisation/english", MOD / "localisation"):
            for f in root.rglob("*_l_english.yml"):
                self.loc |= set(re.findall(r"^\s*([\w.\-]+):\d*\s*\"", f.read_text(encoding="utf-8-sig", errors="replace"), re.M))
        self.vanilla_chars = names(game / "common/characters", r"^\t(\w+)\s*=\s*\{")
        self.set_flags: dict[str, set[str]] = collections.defaultdict(set)
        self.read_flags: dict[str, dict[str, str]] = collections.defaultdict(dict)
        self.given: set[str] = set()
        self.fired: set[str] = set()
        self.called: set[str] = set()
        self.where = ""

    def err(self, msg: str) -> None:
        errors[f"{self.where}: {msg}"] += 1

    # -- scopes ------------------------------------------------------------------
    def rescope(self, key: str, stack: list) -> str | None:
        """The new scope type if `key` changes scope ('?' when it cannot be told), else None."""
        k = key.lower()
        if re.fullmatch(r"[A-Z][A-Z0-9]{2}", key) and key not in ("AND", "NOT"):
            return "COUNTRY"
        if key.isdigit():
            if int(key) not in self.states:
                self.err(f"state {key} does not exist")
            return "STATE"
        if k in ("root", "this"):
            return stack[0] if k == "root" else stack[-1]
        if k.startswith("prev"):
            n = k.count("prev") + 1
            return stack[-n] if len(stack) >= n else "?"
        if k.startswith("mio:"):       # a military industrial organisation (tools/companies.py)
            return "INDUSTRIAL_ORG"
        if k.startswith("from") or k.startswith(("event_target:", "var:", "global.")):
            return "?"
        if k in ("owner", "controller", "overlord", "faction_leader", "occupied"):
            return "COUNTRY"
        if k in ("capital", "capital_scope"):
            return "STATE"
        m = re.match(r"(every|random|all|any)_(.+)", k)
        if m:
            t = m[2]
            if "state" in t:
                return "STATE"
            if "character" in t or "leader" in t or "operative" in t:
                return "CHARACTER"
            if "country" in t or "ally" in t or "allied" in t or "enemy" in t or "subject" in t:
                return "COUNTRY"
            return "?"
        if k in self.chars or key in self.vanilla_chars:
            return "CHARACTER"
        return None

    chars: set[str] = set()

    def fits(self, table: dict, key: str, scope: str, kind: str) -> None:
        want = table[key.lower()]
        if scope != "?" and "any" not in want and scope not in want:
            self.err(f"{kind} {key} used on a {scope.lower()}, but needs {'/'.join(sorted(want)).lower()}")

    # -- walking -----------------------------------------------------------------
    def triggers(self, body, stack: list) -> None:
        for key, val in body if isinstance(body, list) else []:
            k = key.lower()
            if k in IGNORE:
                if k == "tooltip" and isinstance(val, str):
                    self.tooltip(val)
                continue
            if k in ("any_of_scopes", "all_of_scopes") and isinstance(val, list):    # `array` names the list they go through
                self.triggers([x for x in val if x[0].lower() != "array"], stack)
                continue
            if k in FLOW_T:
                self.triggers(val, stack)
                continue
            new = self.rescope(key, stack)
            if new and isinstance(val, list):
                self.triggers(val, stack + [new])
                continue
            if k in self.stri:
                self.called.add(k)
                continue
            if k in self.tri:
                self.fits(self.tri, key, stack[-1], "trigger")
                self.value(k, val, stack)
            elif k in self.eff or k in self.seff:
                self.err(f"effect {key} inside a trigger")
            elif key in IDEOLOGIES or key in self.buildings:
                want = "COUNTRY" if key in IDEOLOGIES else "STATE"
                if stack[-1] not in ("?", want):
                    self.err(f"{key} is compared on a {stack[-1].lower()}, but needs a {want.lower()}")
            elif not new:
                self.err(f"unknown trigger {key}")

    def effects(self, body, stack: list) -> None:
        for key, val in body if isinstance(body, list) else []:
            k = key.lower()
            if k == "limit":
                self.triggers(val, stack)
            elif k == "random_list":
                for w, sub in val:
                    if isinstance(sub, list):
                        for a, b in sub:
                            if a == "modifier":
                                self.weights([(a, b)], stack)
                            else:
                                self.effects([(a, b)], stack)
            elif k == "custom_effect_tooltip":
                if isinstance(val, str):
                    self.tooltip(val)
            elif k == "for_each_scope_loop" and isinstance(val, list):      # `array` names the list it goes through
                self.effects([x for x in val if x[0].lower() != "array"], stack)
            elif k in FLOW_E and isinstance(val, list):
                self.effects(val, stack)
            elif k in IGNORE or k == "log":
                pass
            elif (new := self.rescope(key, stack)) and isinstance(val, list):
                self.effects(val, stack + [new])
            elif k in self.seff:
                self.called.add(k)
            elif k in self.eff:
                self.fits(self.eff, key, stack[-1], "effect")
                self.value(k, val, stack)
            elif k in self.tri or k in self.stri:
                self.err(f"trigger {key} inside an effect")
            else:
                self.err(f"unknown effect {key}")

    def weights(self, body, stack: list) -> None:
        for key, val in body if isinstance(body, list) else []:
            if key == "modifier":
                self.triggers(val, stack)
            elif key not in ("base", "factor", "add"):
                self.err(f"{key} beside the modifiers of a weight")

    def tooltip(self, key: str) -> None:
        key = key.strip('"')
        if " " not in key and "[" not in key and key not in self.loc:
            self.err(f"tooltip {key} has no text")

    # -- values ------------------------------------------------------------------
    def value(self, k: str, val, stack: list) -> None:
        d = dict(val) if isinstance(val, list) else {}
        text = val if isinstance(val, str) else None
        m = re.fullmatch(r"(set|has|clr|modify)_(country|global|state|character|mio)_flag", k)
        if m:
            name = text or d.get("flag")
            if isinstance(name, str):
                if m[1] == "set":
                    self.set_flags[m[2]].add(name)
                elif m[1] == "has":
                    self.read_flags[m[2]].setdefault(name, self.where)
        elif k in ("add_ideas", "add_timed_idea", "swap_ideas"):
            got = [text] if text else [d.get("idea"), d.get("add_idea")] + ([x for x, y in val if y is None] if isinstance(val, list) else [])
            self.given |= {g for g in got if isinstance(g, str)}
        elif k in ("country_event", "news_event", "state_event"):
            e = text or d.get("id")
            if e:
                self.fired.add(e)
        elif k == "add_tech_bonus":
            for a, b in val:
                if a == "category" and b not in self.cats:
                    self.err(f"technology category {b} does not exist")
                if a == "category" and b.endswith("_doctrine"):
                    self.err(f"add_tech_bonus does nothing for {b}: doctrines are not technologies; use add_doctrine_cost_reduction")
                if a == "technology" and b not in self.techs:
                    self.err(f"technology {b} does not exist")
            if not {"category", "technology"} & {a for a, _ in val}:
                self.err("add_tech_bonus names no category or technology")
            if "bonus" not in d and "ahead_reduction" not in d:
                self.err("add_tech_bonus gives nothing")
        elif k in ("set_technology", "has_tech"):
            for t in [text] if text else [a for a, _ in val if a not in ("popup",)]:
                if t not in self.techs:
                    self.err(f"technology {t} does not exist")
        elif k in ("add_building_construction", "set_building_level", "free_building_slots", "remove_building", "damage_building"):
            b = d.get("type") or d.get("building")
            if b and b not in self.buildings:
                self.err(f"building {b} does not exist")
            if k == "add_building_construction" and b in ("bunker", "coastal_bunker", "naval_base") and "province" not in d:
                self.err(f"{b} needs a province")
        elif k in ("add_equipment_to_stockpile", "has_equipment", "add_equipment_production"):
            e = d.get("type")
            if isinstance(e, str) and e not in self.equip:
                self.err(f"equipment {e} does not exist")
        elif k in ("add_opinion_modifier", "remove_opinion_modifier", "has_opinion_modifier", "reverse_add_opinion_modifier"):
            o = text or d.get("modifier")
            if o not in self.opinion:
                self.err(f"opinion modifier {o} does not exist")
        elif k in ("owns_state", "controls_state", "add_state_core", "add_state_claim", "remove_state_claim", "transfer_state", "has_full_control_of_state"):
            if text and text.isdigit() and int(text) not in self.states:
                self.err(f"state {text} does not exist")


def main() -> None:
    w = Walker(game_dir())
    text = {f: f.read_text(encoding="utf-8-sig") for f in (MOD).rglob("*.txt")}
    char_files = [t for f, t in text.items() if "/common/characters/" in f.as_posix()]
    Walker.chars = {c for t in char_files for c in re.findall(r"^\t(dsa_\w+)\s*=\s*\{", t, re.M)}
    events_defined, ideas_defined, ideas_known = {}, {}, set()
    C = ["COUNTRY"]
    for f, t in sorted(text.items()):
        rel = f.relative_to(MOD).as_posix()
        if rel.startswith("common/national_focus/"):
            for top, body in parse(t):
                items = [(top, body)] if top == "shared_focus" else [x for x in body if x[0] == "focus"] if isinstance(body, list) else []
                for _, fo in items:
                    d = dict(fo)
                    w.where = f"focus {d['id']}"
                    for k, v in fo:
                        if k in ("available", "bypass", "allow_branch", "cancel", "historical_ai"):
                            w.triggers(v, C)
                        elif k in ("completion_reward", "select_effect", "complete_tooltip"):
                            w.effects(v, C)
                        elif k == "ai_will_do":
                            w.weights(v, C)
        elif rel.startswith("events/"):
            for top, body in parse(t):
                if not isinstance(body, list) or not top.endswith("_event"):
                    continue
                d = dict(body)
                w.where = f"event {d['id']}"
                events_defined[d["id"]] = (rel, any(k == "is_triggered_only" for k, _ in body))
                root = ["STATE"] if top == "state_event" else C
                for k, v in body:
                    if k == "trigger":
                        w.triggers(v, root)
                    elif k == "immediate":
                        w.effects(v, root)
                    elif k == "option":
                        for a, b in v:
                            if a == "trigger":
                                w.triggers(b, root)
                            elif a == "ai_chance":
                                w.weights(b, root)
                            elif a != "name":
                                w.effects([(a, b)], root)
        elif rel.startswith("common/on_actions/"):
            for _, body in parse(t):
                for hook, v in body:
                    w.where = f"on_action {hook} ({f.name})"
                    root = ["?"] if "state" in hook or "startup" in hook else C
                    for k, x in v:
                        if k == "effect":
                            w.effects(x, root)
                        elif k == "random_events":
                            w.fired |= {e for _, e in x if e}
        elif rel.startswith("common/decisions/") and "categories" not in rel:
            for cat, body in parse(t):
                for name, dec in body if isinstance(body, list) else []:
                    if not isinstance(dec, list):
                        continue
                    w.where = f"decision {name}"
                    root = ["?"] if any(k == "state_target" for k, _ in dec) else C
                    for k, v in dec:
                        if k in ("available", "visible", "allowed", "activation", "cancel_trigger", "custom_cost_trigger", "target_trigger",
                                 "target_root_trigger", "remove_trigger"):
                            w.triggers(v, C)
                        elif k in ("complete_effect", "remove_effect", "timeout_effect", "cancel_effect"):
                            w.effects(v, C)
                        elif k == "ai_will_do":
                            w.weights(v, C)
        elif rel.startswith("common/scripted_effects/"):
            for name, body in parse(t):
                w.where = f"scripted effect {name}"
                w.effects(body, ["?"])
        elif rel.startswith("common/scripted_triggers/"):
            for name, body in parse(t):
                w.where = f"scripted trigger {name}"
                w.triggers(body, ["?"])
        elif rel.startswith("common/ideas/"):
            slot = ""
            for sub, name in re.findall(r"^\t(\t)?(\w+)\s*=\s*\{", t, re.M):
                if not sub:
                    slot = name
                    continue
                ideas_known.add(name)
                if not slot.endswith(("_manufacturer", "_concern")):     # a company is hired from its slot, and nothing need give it
                    ideas_defined[name] = rel
        elif rel.startswith("history/"):
            w.given |= set(re.findall(r"\b(dsa_\w+)\b", t))
    # Only script counts as a use: the map folders are large and name none of this.
    everything = "\n".join(t for f, t in text.items() if "/map/" not in f.as_posix())
    # The game drops a gift of equipment that the country has not researched, and logs nothing. No state starts with these.
    for f, t in text.items():
        for m in re.finditer(r"add_equipment_to_stockpile\s*=\s*\{[^}]*type\s*=\s*(anti_air_\w+|anti_tank_\w+|\w*tank_equipment\w*|\w*(?:airframe|fighter|bomber|CAS)\w*)", t):
            if "history" not in f.parts and "set_technology" not in t[max(0, m.start() - 120):m.start()]:
                errors[f"{f.name}: a gift of {m[1]} is lost unless set_technology comes just before it"] += 1
        for m in re.finditer(r"add_equipment_to_stockpile\s*=\s*\{[^}]*type\s*=\s*(\w*tank\w*chassis\w*)[^}]*\}", t):
            if "variant_name" not in m[0]:
                errors[f"{f.name}: a gift of {m[1]} with no variant_name is a hull without a gun"] += 1
    words = collections.Counter(re.findall(r"\b\w+(?:\.\d+)?\b", everything))
    arrivals = set(re.findall(r"\b(\w+)_arrives\s*=\s*yes", everything))
    w.set_flags["country"] |= set(re.findall(r"set_country_flag\s*=\s*(?:\{\s*flag\s*=\s*)?([\w.@]+)", everything))
    w.set_flags["global"] |= set(re.findall(r"set_global_flag\s*=\s*(?:\{\s*flag\s*=\s*)?([\w.@]+)", everything))
    if re.search(r"= *\{\{", everything):   # a Python format string that was not one: the game stops reading the file there
        errors["doubled opening braces in the script"] += 1
    # flag@ROOT and flag@FROM are one family: the country behind the @ is read when the script runs.
    families = {x.split("@")[0] for x in w.set_flags["country"] if "@" in x}
    # A dispute that can never come to war shares its script with the others, war flags included.
    with open(DATA / "foreign.toml", "rb") as fh:
        peaceful = [d for d, v in tomllib.load(fh)["disputes"].items() if v.get("war") is False]
    for kind, flags in w.read_flags.items():
        for name, where in sorted(flags.items()):
            if name not in w.set_flags[kind] and not ("@" in name and name.split("@")[0] in families) and name.startswith("dsa_") and not any(f"_{d}_" in name for d in peaceful):
                errors[f"{where}: reads {kind} flag {name}, which nothing sets"] += 1
    for e in sorted(w.fired - set(events_defined)):
        if e.startswith("dsa_"):
            errors[f"event {e} is fired but not defined"] += 1
    for e, (rel, triggered) in sorted(events_defined.items()):
        if triggered and words[e] < 2:
            errors[f"event {e} ({rel}) is never fired"] += 1
    for i, rel in sorted(ideas_defined.items()):
        if i.startswith("dsa_") and i not in w.given and words[i] < 2:
            errors[f"spirit {i} ({rel}) is never given"] += 1
    for i in sorted(w.given - ideas_known):
        if i.startswith("dsa_") and i.endswith("_spirit"):
            errors[f"spirit {i} is given but not defined"] += 1
    ideas_only_read = [i for i in ideas_defined if i.startswith("dsa_") and i not in w.given]
    for i in sorted(ideas_only_read):
        notes[f"spirit {i} is not seen being given by a walked effect"] += 1
    for t in char_files:
        for cid in re.findall(r"^\t(dsa_\w+)\s*=\s*\{", t, re.M):
            if words[f"{cid}_arrives"] and cid not in arrivals:
                errors[f"character {cid} is held back but nothing brings them in"] += 1
            elif words[cid] < 2:
                errors[f"character {cid} is never recruited"] += 1
    for e, n in errors.items():
        print(f"ERROR {e}" + (f" (x{n})" if n > 1 else ""))
    for e in notes:
        print(f"note  {e}")
    print(f"{len(errors)} problems, {len(notes)} notes")
    raise SystemExit(1 if errors else 0)


if __name__ == "__main__":
    main()
