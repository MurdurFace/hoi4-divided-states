"""Panels for the rules only one country has, or a few (docs/design/panels.md): Newfoundland's solvency, Nova Scotia's threat to leave and so on.

Reads data/panels/*.toml. The decisions stay where they are (data/world, data/columbus.toml): the AI goes on using them, and people get a
button for each, with the same price, conditions, waiting time and effects, read here from the decision itself. A panel's file only says how it
is laid out and what the game cannot say for itself:

  key, who (a trigger), title, says (one line), icon, priority, replaces (the decision categories people no longer see)
  names = { variable = "The threat" }     what a number is called when it keeps a button shut
  [gauge]  var, face, lines, steps = [[trigger, words], ...], tip     the brass gauge above the rows, with lines and the next step beside it
  [[row]]  id, name, tip, status = [[trigger, words], ...]; optional shown (else: always with a meter or no button, or while one of its buttons shows)
     meter = { var, mark, full, color }   a bar in the first button's place
     [[row.button]]  id (the decision), label; optional slot, small, shown, lit, second, locks, does (words for the effects), note, wait = false

What an effect does and why a button is shut are put into words from the script. Where there are no words for something, generation stops, and the
file has to say it with `does` or `locks`."""
from __future__ import annotations

import re
import tomllib

from board import Board
from common import DATA

MONTHS = "January February March April May June July August September October November December".split()
IDEOLOGY = {"democratic": "democratic", "neutrality": "non-aligned", "fascism": "fascist", "communism": "communist"}
SUPPORT = {"democratic": "democracy", "neutrality": "non-aligned parties", "fascism": "fascism", "communism": "communism"}
BUILDINGS = {"industrial_complex": "civilian factory", "arms_factory": "military factory", "infrastructure": "infrastructure", "naval_base": "naval base",
             "anti_air_building": "anti-air gun"}


# ------------------------------------------------------------------------------ script ----
def parse(text: str) -> list[tuple[str, str, object]]:
    """Script as a list of (key, sign, value); a block is a list again."""
    words = re.findall(r'"[^"]*"|[{}]|[<>=]+|[^\s{}<>="]+', re.sub(r"#[^\n]*", "", text))

    def block(i: int) -> tuple[list, int]:
        out = []
        while i < len(words) and words[i] != "}":
            key = words[i]
            if i + 1 < len(words) and words[i + 1] in ("=", "<", ">"):
                sign, i = words[i + 1], i + 2
                if words[i] == "{":
                    value, i = block(i + 1)
                    i += 1
                else:
                    value, i = words[i], i + 1
                out.append((key, sign, value))
            else:
                out.append((key, "", ""))
                i += 1
        return out, i
    return block(0)[0]


def script(parts: list) -> str:
    """A parsed block as script again, on one line."""
    return " ".join(k if not s else f"{k} {s} " + (f"{{ {script(v)} }}" if isinstance(v, list) else v) for k, s, v in parts)


def find(parts: list, key: str, default=None):
    """The value of the first `key` in a parsed block (see `parse`)."""
    return next((v for k, _, v in parts if k == key), default)


class Words:
    """Puts a decision's conditions and effects into words."""

    def __init__(self, c, names: dict[str, str]) -> None:
        self.c, self.names, self.unknown = c, names, []
        self.loc = c.loc_words
        self.effects = c.effect_bodies

    def say(self, key: str) -> str:
        if key not in self.loc:
            self.unknown.append(f"text {key}")
        return self.loc.get(key, key)

    def country(self, who: str, capital: bool = False) -> str:
        return f"[{who.removeprefix('event_target:')}.GetNameDef{'Cap' if capital else ''}]"

    # ---- conditions: (when it fails, words)
    def shut(self, parts: list) -> list[tuple[str, str]]:
        out = []
        for k, s, v in parts:
            it = script([(k, s, v)])
            fails = f"NOT = {{ {it} }}"
            if k == "NOT" and len(v) == 1:
                (k2, s2, v2), inner = v[0], script(v)
                if k2 == "has_war_with":
                    out.append((inner, f"We are at war with {self.country(v2)}."))
                    continue
                if k2 == "has_government":
                    out.append((inner, f"A {IDEOLOGY[v2]} government will not do this."))
                    continue
                if k2 == "has_idea":
                    out.append((inner, f"§Y{self.say(v2)}§! is still in force."))
                    continue
            elif k == "custom_trigger_tooltip":
                rest = script([x for x in v if x[0] != "tooltip"])
                out.append((f"NOT = {{ AND = {{ {rest} }} }}", f"Needed: {self.say(find(v, 'tooltip'))}"))
                continue
            elif k == "check_variable" and find(v, "tooltip"):
                out.append((f"NOT = {{ {script([(k, s, [x for x in v if x[0] != 'tooltip'])])} }}", f"Needed: {self.say(find(v, 'tooltip'))}"))
                continue
            elif k == "check_variable" and len(v) == 1 and v[0][0] in self.names and v[0][1] in "<>" and re.fullmatch(r"[\d.]+", v[0][2]):
                name, sign, n = v[0]
                n = float(n)
                out.append((fails, f"{self.names[name]} must be {n + 1:g} or more." if sign == ">" and n == int(n) else
                            f"{self.names[name]} must be above {n:g}." if sign == ">" else f"{self.names[name]} must be below {n:g}."))
                continue
            elif k == "has_war" and v == "no":
                out.append((fails, "We are at war."))
                continue
            elif k == "date" and s == ">":
                y, m, d = map(int, v.split("."))
                out.append((fails, f"Not before {MONTHS[m - 1]} {d}, {y}."))
                continue
            elif k == "has_stability" and s == ">":
                out.append((fails, f"We need more than {float(v) * 100:g}% stability."))
                continue
            elif k == "has_government":
                out.append((fails, f"Only a {IDEOLOGY[v]} government can do this."))
                continue
            elif k == "OR" and {x[0] for x in v} == {"has_government"}:
                out.append((fails, "Only a " + " or ".join(IDEOLOGY[x[2]] for x in v) + " government can do this."))
                continue
            elif k == "country_exists":
                out.append((fails, f"{self.country(v, True)} is gone."))
                continue
            elif (k, v) in (("is_in_faction", "no"), ("is_subject", "no"), ("has_capitulated", "no"), (f"{self.c.prefix}_ca_quiet_at_home", "yes")):
                out.append((fails, {"is_in_faction": "We are in an alliance.", "is_subject": "We are not independent.", "has_capitulated": "We have lost the war."}
                            .get(k, "We are in a war of our own.")))
                continue
            elif k == "hidden_trigger":
                out.append((f"NOT = {{ AND = {{ {script(v)} }} }}", "There is no government there to ask."))
                continue
            self.unknown.append(f"condition {it}")
        return [(when, f"§R{words}§!") for when, words in out]

    # ---- effects: lines
    def does(self, parts: list, depth: int = 0) -> list[str]:
        out: list[str] = []

        def change(what: str, value: str, percent: bool = True, good: bool = True) -> None:
            n = float(value) * (100 if percent else 1)
            out.append(f"{what}: §{'G' if (n > 0) == good else 'R'}{n:+g}{'%' if percent else ''}§!")
        for k, s, v in parts:
            if k in ("hidden_effect", "log", "set_country_flag", "clr_country_flag", "set_global_flag", "add_to_variable", "subtract_from_variable", "clamp_variable", "set_variable",
                     "set_politics", "promote_character", "retire_character", "limit", "add_opinion_modifier"):
                continue
            if k == "custom_effect_tooltip":
                out.append(self.say(v))
            elif k in ("add_stability", "add_war_support", "add_political_power"):
                change({"add_stability": "Stability", "add_war_support": "War support", "add_political_power": "Political power"}[k], v, k != "add_political_power")
            elif k == "add_popularity":
                change(f"Support for {SUPPORT[find(v, 'ideology')]}", find(v, "popularity"))
            elif k == "add_cic":
                out.append(f"Civilian production: §{'R' if float(v) < 0 else 'G'}{float(v):+g}§!")
            elif k == "add_ideas":
                for idea in ([x[0] for x in v] if isinstance(v, list) else [v]):
                    out.append(f"§Y{self.say(idea)}§!: {self.c.in_words(idea)}")
            elif k == "add_timed_idea":
                out.append(f"§Y{self.say(find(v, 'idea'))}§!, for {find(v, 'days')} days: {self.c.in_words(find(v, 'idea'))}")
            elif k == "remove_ideas":
                out.append(f"Ends §Y{self.say(v)}§!: {self.c.in_words(v)}")
            elif k == "add_equipment_to_stockpile":
                kind = re.sub(r"(_equipment)?(_\d+)?$", "", find(v, "type")).replace("_", " ")
                out.append(f"{kind[0].upper() + kind[1:]}s: §G+{find(v, 'amount')}§!")
            elif k == "add_building_construction":
                out.append(f"A new {BUILDINGS[find(v, 'type')]}")
            elif k == "add_manpower":
                out.append(f"Population: §{'R' if float(v) < 0 else 'G'}{float(v):+g}§!")
            elif k in ("if", "else", "else_if") or k.isdigit():
                out += self.does(v, depth + 1)
            elif isinstance(v, list) and {x[0] for x in v} in ({"country_event"}, {"country_event", "add_opinion_modifier"}) and re.fullmatch(r"[A-Z]{3}|event_target:\w+", k):
                out.append(f"{self.country(k, True)} answers within {find(find(v, 'country_event'), 'days')} days.")
            elif re.fullmatch(r"[A-Z]{3}", k) and {x[0] for x in v} <= {"add_opinion_modifier"}:
                out.append(f"{self.country(k, True)} will {'like us better for it' if self.c.opinions.get(find(v[0][2], 'modifier'), -1) > 0 else 'hold it against us'}.")
            elif v == "yes" and k in self.effects and depth < 4:
                out += self.does(parse(self.effects[k]), depth + 1)
            else:
                self.unknown.append(f"effect {script([(k, s, v)])[:90]}")
        merged: list[str] = []
        for line in out:
            if line not in merged:
                merged.append(line + (f" ({out.count(line)} times)" if not depth and out.count(line) > 1 and "§! by §" in line else ""))
        seen: set[str] = set()
        merged = [x for x in merged if not (re.sub(r" \(\d+ times\)$", "", x) in seen or seen.add(re.sub(r" \(\d+ times\)$", "", x)))]
        return merged


def build(c) -> None:
    """Reads the decisions, effects and opinion modifiers already written in `c.out`, then draws one panel for each file in
    data/panels/. So it runs after the modules whose decisions it turns into buttons."""
    c.loc_words = dict(m.groups() for m in (re.match(r' (\w+):\d? "(.*)"$', line) for line in c.loc) if m)
    for path in sorted(DATA.rglob("*.toml")):       # texts the focus trees bring, which are built later
        with open(path, "rb") as fh:
            more = tomllib.load(fh).get("loc", {})
        if isinstance(more, dict):
            c.loc_words.update({k: v for k, v in more.items() if isinstance(v, str) and k not in c.loc_words})
    decisions: dict[str, tuple[str, list]] = {}
    c.effect_bodies, c.opinions = {}, {}
    for rel, text in c.out.items():
        if rel.startswith("common/decisions/") and "/categories/" not in rel:
            for cat, _, body in parse(text):
                decisions.update({d: (cat, parts) for d, _, parts in body if isinstance(parts, list)})
        elif rel.startswith("common/opinion_modifiers/"):
            for _, _, body in parse(text):
                c.opinions.update({k: float(find(v, "value", "0")) for k, _, v in body if isinstance(v, list)})
        elif rel.startswith("common/scripted_effects/"):
            c.effect_bodies.update({k: script(v) for k, _, v in parse(text) if isinstance(v, list)})
    for path in sorted((DATA / "panels").glob("*.toml")):
        with open(path, "rb") as fh:
            panel(c, tomllib.load(fh), f"data/panels/{path.name}", decisions)


def panel(c, d: dict, where: str, decisions: dict) -> None:
    p, used, scripts = c.prefix, set(), []
    names = dict(d.get("names", {}))

    def filled(words: str) -> str:      # @spirit@: its name and what it does
        return re.sub(r"@(\w+)@", lambda m: f"§Y{c.loc_words[m[1]]}§! ({c.in_words(m[1])})", words)
    b = Board(c, f"p_{d['key']}", d["title"], d["says"], d["who"], d["icon"], d["priority"])
    b.daily += [f"\t{line}" for line in d.get("daily", [])]
    if g := d.get("gauge"):
        b.gauge(g["var"], g["face"], g["lines"], [tuple(x) for x in g["steps"]], g["tip"])
    for row in d["row"]:
        rid, meter = row["id"], row.get("meter")
        shows, buttons = [], []
        for x in row.get("button", []):
            did = x["id"]
            if did not in decisions:
                c.errors.append(f"{where}: there is no decision {did}")
                continue
            used.add(did)
            parts = decisions[did][1]
            sees = script(find(parts, "visible", []))
            once = find(parts, "fire_only_once") == "yes"
            seen = " ".join(filter(None, (sees, f"NOT = {{ has_country_flag = {did}_used }}" if once else "")))
            shown = x.get("shown", seen)
            shows.append(f"AND = {{ {shown or 'always = yes'} }}")
            buttons.append((x, parts, seen, shown, once))
        shown = row.get("shown") or (" OR = { " + " ".join(shows) + " }" if buttons and not meter else "always = yes")
        if len(shows) == 1 and not row.get("shown") and not meter:
            shown = shows[0][8:-2]
        b.row(rid, shown, f"§Y{row['name']}§!", [tuple(x) for x in row.get("status", [["", ""]])], f"§Y{row.get('title', row['name'])}§!\\n{filled(row['tip'])}")
        if meter:
            b.meter(meter["var"], full=meter.get("full", 100), mark=meter.get("mark"), color=meter.get("color", "neutrality"))
        slot = 1 if meter else 0
        for x, parts, seen, shown, once in buttons:
            did, words = x["id"], Words(c, names)
            bid = did.removeprefix(f"{p}_")
            wait = 0 if once else int(find(parts, "days_re_enable", "0"))
            needs = find(parts, "available", [])
            manual = [(when, f"§R{says}§!") for when, says in x.get("locks", [])]
            auto = words.shut(needs)
            if len(manual) >= len(words.unknown):       # one of its own for each that has no words
                words.unknown = []
            effect = find(parts, "complete_effect", [])
            lines = [filled(x["does"])] if x.get("does") else words.does(effect)
            for u in words.unknown:
                c.errors.append(f"{where}: {did}: no words for the {u}")
            if x.get("note"):
                lines.append(x["note"])
            locks, second, free = [*manual, *auto], [tuple(y) for y in x.get("second", [])], " ".join(filter(None, ("" if shown == seen else seen, script(needs))))
            after = ""
            if wait:
                rest = f"has_country_flag = {did}_rest"
                left = b.days(f"{bid}_rest", f"{did}_rest_until", wait)
                free += f" NOT = {{ {rest} }}"
                locks.insert(0, (rest, f"§RWe have done this lately. Again in [?{left}|0] days.§!"))
                if not x.get("quiet"):
                    second.insert(0, (rest, f"§g[?{left}|0]d§!"))
                after = f"set_country_flag = {{ flag = {did}_rest value = 1 days = {wait} }} set_variable = {{ {did}_rest_until = global.num_days }} add_to_variable = {{ {did}_rest_until = {wait} }}"
                lines.append(f"§gOnce in {wait} days.§!")
            elif once:
                after = f"set_country_flag = {did}_used"
                lines.append("§gOnly once.§!")
            if x.get("shown"):
                locks.append((f"NOT = {{ AND = {{ {seen} }} }}", "§RThis is not open to us now.§!"))
            scripts.append(f"{did}_do = {{\n\t{script(effect)}\n\t{after}\n}}\n")
            slot = x.get("slot", slot)
            b.button(bid, slot, x["label"], c.loc_words[did], c.loc_words[f"{did}_desc"] + "\\n\\n" + "\\n".join(lines), free, f"{did}_do = yes",
                     cost=int(find(parts, "cost", "0")), shown=shown, lit=x.get("lit", ""), second=second, locks=locks, small=x.get("small", False), wide=x.get("wide", False))
            slot += 1
    for cat in d["replaces"]:
        for did, (home, parts) in decisions.items():
            if home == cat and did not in used and not find(parts, "days_mission_timeout"):
                c.errors.append(f"{where}: {did} has no button, and people would no longer see it")
        rel = next(r for r, t in c.out.items() if r.startswith("common/decisions/categories/") and re.search(rf"(?m)^{cat} = ", t))
        cats = parse(c.out[rel])
        lines = []
        for k, _, v in cats:
            if k == cat:
                v = [x for x in v if x[0] != "visible"] + [("visible", "=", [("is_ai", "=", "yes")] + find(v, "visible", []))]
            lines.append(f"{k} = {{\n" + "".join(f"\t{script([x])}\n" for x in v) + "}\n")
        c.emit(rel, "# Generated. Do not edit. People have a panel for some of these (tools/country_panels.py).\n\n" + "\n".join(lines))
    text = "\n".join(scripts)
    c.emit(f"common/scripted_effects/{b.k}_actions.txt", "# Generated by tools/country_panels.py. Do not edit.\n\n" + text)
    b.emit(len(d["row"]) if "most" not in d else d["most"])
