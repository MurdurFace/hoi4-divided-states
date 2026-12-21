"""Build hand-designed content (focus trees, national spirits, events) and the bloc system from data files.

Reads:
  data/blocs.toml          blocs, tiers and hand-assigned traits
  data/focus/*.toml        focus trees
  data/ideas/*.toml        national spirits
  data/events/*.toml       events
Writes game script and localisation through the generator's emit(), and returns a list of problems.

Game script inside the data files (rewards, triggers) is written as raw script; it is checked against the
game's own documentation of effects, triggers and modifiers, so typos are caught before the game sees them.
"""
from __future__ import annotations

import re
import textwrap
import tomllib
from pathlib import Path

from common import DATA

RESOURCES = ["oil", "steel", "aluminium", "rubber", "tungsten", "chromium"]
HAND_TRAITS = ["farm_unrest", "machine", "federal_installation", "jim_crow", "mining", "emergency_rule"]


def load(path: Path) -> dict:
    with open(path, "rb") as fh:
        return tomllib.load(fh)


def load_dir(sub: str) -> list[tuple[str, dict]]:
    folder = DATA / sub
    return [(p.stem, load(p)) for p in sorted(folder.glob("*.toml"))] if folder.is_dir() else []


def script(raw: str, depth: int) -> str:
    """Re-indent a raw script block from a data file to sit at the given tab depth."""
    body = textwrap.dedent(raw).strip("\n")
    return "\n".join(("\t" * depth + line) if line.strip() else "" for line in body.splitlines())


# --------------------------------------------------------------- game references ----

class GameRefs:
    """Names the game recognises, read from its documentation and interface files."""

    def __init__(self, game: Path):
        doc = game / "documentation"
        self.effects = self._doc_names(doc / "effects_documentation.md")
        self.triggers = self._doc_names(doc / "triggers_documentation.md")
        self.modifiers = self._doc_names(doc / "modifiers_documentation.md")
        # Some documented names are templates, such as production_speed_<Building>_factor.
        self.patterns = [re.compile("^" + re.sub(r"<[A-Za-z]+>", "[a-z_]+", re.escape(n).replace(r"\<", "<").replace(r"\>", ">")) + "$")
                         for n in self.effects | self.triggers | self.modifiers if "<" in n]
        gfx = set()
        for f in (game / "interface").glob("*.gfx"):
            gfx.update(re.findall(r'name\s*=\s*"?(GFX_[A-Za-z0-9_]+)"?', f.read_text(encoding="utf-8-sig", errors="replace")))
        self.gfx = gfx

    def is_modifier(self, name: str) -> bool:
        return name in self.modifiers or any(p.match(name) for p in self.patterns)

    def is_known(self, name: str) -> bool:
        return (name in self.effects or name in self.triggers or name in self.modifiers
                or any(p.match(name) for p in self.patterns))

    @staticmethod
    def _doc_names(path: Path) -> set[str]:
        if not path.exists():
            return set()
        return set(re.findall(r"^\* \[([A-Za-z0-9_<>]+)\]\(#", path.read_text(encoding="utf-8", errors="replace"), re.M))


# Keys that may appear inside script blocks without being effects or triggers: parameters of other
# commands, scopes and logic words. Unknown keys are reported as warnings, not errors.
SCRIPT_WORDS = {
    "limit", "if", "else", "else_if", "AND", "OR", "NOT", "ROOT", "FROM", "PREV", "THIS", "capital_scope",
    "type", "level", "instant_build", "province", "all_provinces", "limit_to_border", "limit_to_coastal",
    "name", "priority", "industrial_complex", "dockyard", "log", "has_template", "hidden", "custom_cost_trigger", "custom_cost_text", "producer", "expire", "bonus", "uses", "category", "cost_reduction", "ideology", "popularity", "ruling_party",
    "elections_allowed", "id", "days", "hours", "amount", "building", "size", "value", "var", "remove_idea",
    "add_idea", "target", "modifier", "factor", "base", "add", "tooltip", "text", "free_building_slots",
    "random_owned_controlled_state", "every_owned_state", "random_owned_state", "every_country", "any_country",
    "any_owned_state", "has_government", "count", "is_capital", "always", "date", "has_completed_focus",
    "long_name", "trigger", "resource", "state", "ai_chance", "custom_effect_tooltip", "effect_tooltip",
    "hidden_effect", "has_country_flag", "set_country_flag", "infrastructure",
    "democratic", "neutrality", "fascism", "communism",   # popularity comparisons, e.g. democratic > 0.25
    # event structure, and parameters of strength_ratio, add_timed_idea and declare_war_on
    "add_namespace", "title", "desc", "picture", "is_triggered_only", "ratio", "idea", "generator",
    "regiments", "infantry", "x", "y", "division", "owner",   # division_template and create_unit
    # decision and event structure, and parameters of documented effects
    "chance", "min", "max", "cost", "days_re_enable", "days_remove", "fire_only_once", "icon", "visible", "available",
    "allowed", "complete_effect", "remove_effect", "ai_will_do", "immediate", "option", "flag", "compare",
    "transfer_troops", "targeted_alliance", "enemy", "hostility_reason",   # annex_country and add_to_war
}


def script_keys(raw: str) -> set[str]:
    return set(re.findall(r"(?m)(?:^|[\s{])([A-Za-z_][A-Za-z0-9_]*)\s*(?:=|>|<)", raw))


# --------------------------------------------------------------------- the build ----

class Content:
    def __init__(self, game: Path, emit, prefix: str, nations: dict, state_text: dict[int, tuple[str, bytes]]):
        self.game, self.emit, self.prefix = game, emit, prefix
        self.nations = nations          # tag -> merged nation table (only generated nations)
        self.state_text = state_text    # state id -> (file name, bytes)
        self.refs = GameRefs(game)
        self.blocs = load(DATA / "blocs.toml") if (DATA / "blocs.toml").exists() else {"blocs": {}, "nations": {}}
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.loc: list[str] = []
        self.known_ideas: set[str] = set()
        self.known_events: set[str] = set()
        self.start_ideas: dict[str, list[str]] = {}    # tag -> spirits it starts with (from start_for)
        self.removals: dict[str, list[str]] = {}       # focus id -> spirits that focus removes (from removed_by)
        self.idea_meta: dict[str, dict] = {}
        self.focus_branch: dict[str, str] = {}         # focus id -> its allow_branch script, for reachability checks

    # ---------------------------------------------------------------- traits ----

    def derived_traits(self, tag: str) -> set[str]:
        traits = set()
        for sid in self.nations[tag]["states"]:
            text = self.state_text[sid][1].decode("latin-1")
            text = re.sub(r"#[^\n]*", "", text)
            for r in RESOURCES:
                m = re.search(rf"\b{r}\s*=\s*([\d.]+)", text)
                if m and float(m.group(1)) > 0:
                    traits.add(r)
            if re.search(r"\bnaval_base\s*=\s*[1-9]", text):
                traits.add("coastal")
            if re.search(r"\bdockyard\s*=\s*[1-9]", text):
                traits.add("dockyard")
        return traits

    def traits(self, tag: str) -> set[str]:
        hand = set(self.blocs["nations"].get(tag, {}).get("traits", []))
        unknown = hand - set(HAND_TRAITS)
        if unknown:
            self.errors.append(f"data/blocs.toml: {tag} has unknown traits {sorted(unknown)}")
        return hand | self.derived_traits(tag)

    # --------------------------------------------------- triggers and effects ----

    def build_bloc_system(self) -> None:
        blocs, members = self.blocs["blocs"], self.blocs["nations"]
        tags = [t for t, n in self.nations.items()]
        for tag in tags:
            if tag not in members:
                self.errors.append(f"data/blocs.toml: no entry for nation {tag}")
        for tag, m in members.items():
            if tag not in self.nations:
                self.errors.append(f"data/blocs.toml: {tag} is not a generated nation")
            for key in ("home", "alt"):
                if m.get(key) and m[key] not in blocs:
                    self.errors.append(f"data/blocs.toml: {tag} {key} bloc {m[key]} is not defined")
            if not 1 <= m.get("tier", 0) <= 5:
                self.errors.append(f"data/blocs.toml: {tag} needs a tier from 1 to 5")
        for bid, b in blocs.items():
            if members.get(b["leader"], {}).get("home") != bid:
                self.errors.append(f"data/blocs.toml: bloc {bid}'s leader {b['leader']} must have it as home bloc")

        def tag_or(ts) -> str:
            ts = sorted(ts)
            if not ts:
                return "always = no"
            return "OR = { " + " ".join(f"tag = {t}" for t in ts) + " }"

        out = ["# Generated by tools/content.py from data/nations.toml and data/blocs.toml. Do not edit.\n"]

        def trig(name, body):
            out.append(f"{name} = {{\n\t{body}\n}}\n")

        valid = [t for t in tags if t in members]
        trig(f"{self.prefix}_is_state_nation", tag_or(valid))
        trig(f"{self.prefix}_uses_shared_tree", tag_or(valid))
        for tier in range(1, 6):
            trig(f"{self.prefix}_tier_{tier}", tag_or(t for t in valid if members[t].get("tier") == tier))
        trig(f"{self.prefix}_small_state", tag_or(t for t in valid if members[t].get("tier", 0) >= 4))
        all_traits = sorted(set(HAND_TRAITS) | set(RESOURCES) | {"coastal", "dockyard"})
        trait_sets = {t: self.traits(t) for t in valid}
        for tr in all_traits:
            trig(f"{self.prefix}_trait_{tr}", tag_or(t for t in valid if tr in trait_sets[t]))
        leaders = {b["leader"] for b in blocs.values()}
        trig(f"{self.prefix}_is_bloc_leader", tag_or(leaders))
        trig(f"{self.prefix}_has_home_bloc", tag_or(t for t in valid if members[t].get("home") and t not in leaders))
        trig(f"{self.prefix}_has_alt_bloc", tag_or(t for t in valid if members[t].get("alt")))
        for bid in blocs:
            trig(f"{self.prefix}_home_bloc_{bid.lower()}", tag_or(t for t in valid if members[t].get("home") == bid))

        def per_tag(key, inner) -> str:
            parts = []
            for t in valid:
                bid = members[t].get(key)
                if bid and not (key == "home" and t == blocs[bid]["leader"]):
                    parts.append(f"AND = {{ tag = {t} {blocs[bid]['leader']} = {{ {inner} }} }}")
            return "OR = {\n\t\t" + "\n\t\t".join(parts) + "\n\t}" if parts else "always = no"

        # For bloc events: the receiver's ruling ideology differs from the sender's (FROM).
        ideos = ("democratic", "neutrality", "fascism", "communism")
        trig(f"{self.prefix}_ideology_differs_from_from", "OR = { " + " ".join(
            f"AND = {{ has_government = {i} FROM = {{ NOT = {{ has_government = {i} }} }} }}" for i in ideos) + " }")
        trig(f"{self.prefix}_home_bloc_formed", per_tag("home", "is_faction_leader = yes"))
        trig(f"{self.prefix}_alt_bloc_formed", per_tag("alt", "is_faction_leader = yes"))
        self.emit(f"common/scripted_triggers/{self.prefix}_generated_triggers.txt", "\n".join(out))

        # Scripted effects: convening (leader creates the faction and invites its home members) and requests.
        eff = ["# Generated by tools/content.py from data/blocs.toml. Do not edit.\n"]
        convene = []
        for bid, b in blocs.items():
            invites = "".join(
                f"\t\tif = {{ limit = {{ {t} = {{ exists = yes is_in_faction = no }} }} "
                f"{t} = {{ country_event = {{ id = {self.prefix}_bloc.1 }} }} }}\n"
                for t in valid if members[t].get("home") == bid and t != b["leader"])
            convene.append(f"\tif = {{\n\t\tlimit = {{ tag = {b['leader']} }}\n\t\tcreate_faction = {self.prefix.upper()}_BLOC_{bid}\n{invites}\t}}")
            self.loc.append(f' {self.prefix.upper()}_BLOC_{bid}: "{b["name"]}"')
        eff.append(f"{self.prefix}_convene_home_bloc = {{\n" + "\n".join(convene) + "\n}\n")
        for key, event in (("home", 2), ("alt", 2)):
            lines = [f"\tif = {{ limit = {{ tag = {t} }} {blocs[members[t][key]]['leader']} = {{ country_event = {{ id = {self.prefix}_bloc.{event} }} }} }}"
                     for t in valid if members[t].get(key) and t != blocs[members[t][key]]["leader"]]
            eff.append(f"{self.prefix}_request_{key}_bloc = {{\n" + "\n".join(lines) + "\n}\n")
        lines = [f"\tif = {{ limit = {{ tag = {t} }} {blocs[members[t]['home']]['leader']} = {{ country_event = {{ id = {self.prefix}_bloc.3 }} }} }}"
                 for t in valid if members[t].get("home") and t != blocs[members[t]["home"]]["leader"]]
        eff.append(f"{self.prefix}_request_protection = {{\n" + "\n".join(lines) + "\n}\n")
        self.emit(f"common/scripted_effects/{self.prefix}_generated_effects.txt", "\n".join(eff))

    # ------------------------------------------------------------------- ideas ----

    def build_ideas(self) -> None:
        for stem, data in load_dir("ideas"):
            blocks = []
            for idea in data.get("idea", []):
                iid = idea["id"]
                if iid in self.known_ideas:
                    self.errors.append(f"data/ideas/{stem}.toml: spirit id {iid} is defined twice")
                self.known_ideas.add(iid)
                self.idea_meta[iid] = {"file": stem, **idea}
                for tag in idea.get("start_for", []):
                    if tag not in self.nations:
                        self.errors.append(f"data/ideas/{stem}.toml: {iid} starts for {tag}, which is not a generated nation")
                    self.start_ideas.setdefault(tag, []).append(iid)
                for fid in idea.get("removed_by", []):
                    self.removals.setdefault(fid, []).append(iid)
                if idea.get("kind") not in (None, "positive", "negative", "mixed"):
                    self.errors.append(f"data/ideas/{stem}.toml: {iid} kind must be positive, negative or mixed")
                pic = idea.get("picture")
                if pic and f"GFX_idea_{pic}" not in self.refs.gfx:
                    self.errors.append(f"data/ideas/{stem}.toml: {iid} picture GFX_idea_{pic} does not exist")
                mods = idea.get("modifiers", {})
                for m in mods:
                    if self.refs.modifiers and not self.refs.is_modifier(m):
                        self.errors.append(f"data/ideas/{stem}.toml: {iid} modifier '{m}' is not a game modifier")
                lines = [f"\t\t{iid} = {{"]
                if pic:
                    lines.append(f"\t\t\tpicture = {pic}")
                lines.append(f"\t\t\tallowed = {{ always = no }}")
                lines.append(f"\t\t\tallowed_civil_war = {{ always = yes }}")
                lines.append(f"\t\t\tremoval_cost = {idea.get('removal_cost', -1)}")
                if mods:
                    lines.append("\t\t\tmodifier = {")
                    lines += [f"\t\t\t\t{k} = {v}" for k, v in mods.items()]
                    lines.append("\t\t\t}")
                lines.append("\t\t}")
                blocks.append("\n".join(lines))
                self.loc += [f' {iid}: "{idea["name"]}"', f' {iid}_desc: "{idea["desc"]}"']
            self.emit(f"common/ideas/{self.prefix}_{stem}.txt",
                      "ideas = {\n\tcountry = {\n" + "\n\n".join(blocks) + "\n\t}\n}\n", bom=True)

    # ------------------------------------------------------------------ events ----

    def build_events(self) -> None:
        for stem, data in load_dir("events"):
            ns = data["namespace"]
            out = [f"add_namespace = {ns}\n"]
            for ev in data.get("event", []):
                eid = f"{ns}.{ev['n']}"
                self.known_events.add(eid)
                pic = ev.get("picture", "GFX_report_event_generic_sign_treaty1")
                if not ev.get("hidden") and pic not in self.refs.gfx:
                    self.errors.append(f"data/events/{stem}.toml: {eid} picture {pic} does not exist")
                hidden = ev.get("hidden", False)
                lines = [f"country_event = {{", f"\tid = {eid}"]
                if hidden:
                    lines.append("\thidden = yes")
                else:
                    lines += [f"\ttitle = {eid}.t", f"\tdesc = {eid}.d", f"\tpicture = {pic}"]
                    self.loc += [f' {eid}.t: "{ev["title"]}"', f' {eid}.d: "{ev["desc"]}"']
                lines.append("\tis_triggered_only = yes")
                if ev.get("trigger"):
                    lines += ["\ttrigger = {", script(ev["trigger"], 2), "\t}"]
                for i, opt in enumerate(ev["option"]):
                    key = f"{eid}.{'abcdefgh'[i]}"
                    lines.append("\toption = {")
                    if opt.get("name"):
                        self.loc.append(f' {key}: "{opt["name"]}"')
                        lines.append(f"\t\tname = {key}")
                    if opt.get("trigger"):
                        lines += ["\t\ttrigger = {", script(opt["trigger"], 3), "\t\t}"]
                    if opt.get("ai_chance") is not None:
                        ch = opt["ai_chance"]
                        # A number is a flat weight; a string is the weight's body, with modifiers.
                        lines.append(f"\t\tai_chance = {{ base = {ch} }}" if isinstance(ch, int)
                                     else "\t\tai_chance = {\n" + script(ch, 3) + "\n\t\t}")
                    if opt.get("effect"):
                        lines.append(script(opt["effect"], 2))
                        self.check_script(opt["effect"], f"event {eid}")
                    lines.append("\t}")
                lines.append("}\n")
                out.append("\n".join(lines))
            self.emit(f"events/{self.prefix}_{stem}.txt", "\n".join(out), bom=True)
            # Hooks into the game's on_actions (for example on_startup); merged with the base game's, not replacing them.
            hooks = data.get("on_action", [])
            if hooks:
                blocks = []
                for h in hooks:
                    self.check_script(h["effect"], f"data/events/{stem}.toml on_action {h['hook']}")
                    blocks.append(f"\t{h['hook']} = {{\n\t\teffect = {{\n{script(h['effect'], 3)}\n\t\t}}\n\t}}")
                self.emit(f"common/on_actions/{self.prefix}_{stem}.txt", "on_actions = {\n" + "\n".join(blocks) + "\n}\n")

    # ------------------------------------------------------------- focus trees ----

    def build_focus_trees(self) -> None:
        for stem, data in load_dir("focus"):
            tree = data["tree"]
            focuses = data.get("focus", [])
            ids = [f["id"] for f in focuses]
            byid = {f["id"]: f for f in focuses}
            where = f"data/focus/{stem}.toml"
            for clash in set(ids) & self.known_ideas:
                self.errors.append(f"{where}: focus {clash} has the same id as a national spirit (they share localisation)")
            for d in {i for i in ids if ids.count(i) > 1}:
                self.errors.append(f"{where}: focus id {d} is used twice")
            # Mutual exclusion is written on both sides, as the game expects.
            excl = {i: set(byid[i].get("exclusive", [])) for i in ids}
            for i in ids:
                for j in list(excl[i]):
                    if j not in byid:
                        self.errors.append(f"{where}: {i} is exclusive with unknown focus {j}")
                    else:
                        excl[j].add(i)
            spots = {}
            for f in focuses:
                fid = f["id"]
                for p in f.get("requires", []) + f.get("requires_any", []):
                    if p not in byid:
                        self.errors.append(f"{where}: {fid} requires unknown focus {p}")
                pos = (f["x"], f["y"])
                if pos in spots:
                    self.errors.append(f"{where}: {fid} and {spots[pos]} share position {pos}")
                spots[pos] = fid
                if f["icon"] not in self.refs.gfx:
                    self.errors.append(f"{where}: {fid} icon {f['icon']} does not exist")
                for key in ("reward", "available", "bypass", "allow_branch"):
                    if f.get(key):
                        self.check_script(f[key], f"{where} {fid}.{key}")
                for idea in re.findall(r"(?:add_ideas|remove_ideas|add_idea|remove_idea)\s*=\s*(\w+)", f.get("reward", "")):
                    if idea not in self.known_ideas and idea not in LAW_IDEAS:
                        self.errors.append(f"{where}: {fid} uses idea {idea}, which is not defined in data/ideas")
                for ev in re.findall(r"id\s*=\s*([\w]+\.\d+)", f.get("reward", "")):
                    if ev not in self.known_events:
                        self.errors.append(f"{where}: {fid} fires event {ev}, which is not defined in data/events")
            # Cycle check on prerequisites
            seen, stack = set(), set()

            def visit(n):
                if n in stack:
                    self.errors.append(f"{where}: prerequisite loop through {n}")
                    return
                if n in seen or n not in byid:
                    return
                stack.add(n)
                for p in byid[n].get("requires", []) + byid[n].get("requires_any", []):
                    visit(p)
                stack.discard(n)
                seen.add(n)
            for i in ids:
                visit(i)

            lines = ["focus_tree = {", f"\tid = {tree['id']}", "\tcountry = {", "\t\tfactor = 0",
                     "\t\tmodifier = {", "\t\t\tadd = 10", script(tree["assign"], 3), "\t\t}", "\t}",
                     "\tdefault = no", "\treset_on_civilwar = no",
                     f"\tinitial_show_position = {{ focus = {tree['initial']} }}", ""]
            for f in focuses:
                fid = f["id"]
                lines += ["\tfocus = {", f"\t\tid = {fid}", f"\t\ticon = {f['icon']}",
                          f"\t\tx = {f['x']}", f"\t\ty = {f['y']}", f"\t\tcost = {f.get('cost', 10)}"]
                for p in f.get("requires", []):
                    lines.append(f"\t\tprerequisite = {{ focus = {p} }}")
                if f.get("requires_any"):
                    lines.append("\t\tprerequisite = { " + " ".join(f"focus = {p}" for p in f["requires_any"]) + " }")
                if excl[fid]:
                    lines.append("\t\tmutually_exclusive = { " + " ".join(f"focus = {e}" for e in sorted(excl[fid])) + " }")
                if f.get("allow_branch"):
                    lines += ["\t\tallow_branch = {", script(f["allow_branch"], 3), "\t\t}"]
                if f.get("available"):
                    lines += ["\t\tavailable = {", script(f["available"], 3), "\t\t}"]
                if f.get("bypass"):
                    lines += ["\t\tbypass = {", script(f["bypass"], 3), "\t\t}"]
                filters = " ".join(f"FOCUS_FILTER_{x}" for x in f.get("filters", []))
                if filters:
                    lines.append(f"\t\tsearch_filters = {{ {filters} }}")
                if f.get("ai_raw"):
                    lines += ["\t\tai_will_do = {", script(f["ai_raw"], 3), "\t\t}"]
                else:
                    lines.append(f"\t\tai_will_do = {{ base = {f.get('ai', 1)} }}")
                self.focus_branch[fid] = f.get("allow_branch", "")
                reward = script(f.get("reward", "add_political_power = 25"), 3)
                for iid in self.removals.get(fid, []):
                    reward += f"\n\t\t\tif = {{ limit = {{ has_idea = {iid} }} remove_ideas = {iid} }}"
                lines += ["\t\tcompletion_reward = {", reward, "\t\t}", "\t}", ""]
                self.loc += [f' {fid}: "{f["name"]}"', f' {fid}_desc: "{f["desc"]}"']
            lines.append("}")
            self.emit(f"common/national_focus/{self.prefix}_{stem}.txt", "\n".join(lines) + "\n", bom=True)
            for k, v in data.get("loc", {}).items():
                self.loc.append(f' {k}: "{v}"')

    # ----------------------------------------------------------------- checks ----

    def check_starting_spirits(self) -> None:
        """Every negative starting spirit needs a way out (docs/standards.md section 6): a focus that removes it
        and that each nation starting with it can actually see."""
        trait_sets = {t: self.traits(t) for t in self.nations if t in self.blocs["nations"]}
        members = self.blocs["nations"]
        leaders = {b["leader"] for b in self.blocs["blocs"].values()}
        for iid, meta in self.idea_meta.items():
            where = f"data/ideas/{meta['file']}.toml: {iid}"
            for fid in meta.get("removed_by", []):
                if fid not in self.focus_branch:
                    self.errors.append(f"{where} is removed by unknown focus {fid}")
            if not meta.get("start_for"):
                continue
            if meta.get("kind") in ("negative", "mixed") and not meta.get("removed_by"):
                self.errors.append(f"{where} is {meta['kind']} but has no removed_by focus (every negative spirit needs a way out)")
            for tag in meta.get("start_for", []):
                ok = [fid for fid in meta.get("removed_by", []) if fid in self.focus_branch
                      and self.branch_visible(self.focus_branch[fid], tag, trait_sets.get(tag, set()), members.get(tag, {}), leaders)]
                if meta.get("removed_by") and not ok:
                    self.errors.append(f"{where}: none of its removing focuses are visible to {tag}")
        for tag, ideas in self.start_ideas.items():
            if len(ideas) > 4:
                self.warnings.append(f"{tag} starts with {len(ideas)} state spirits; the standards ask for two to four")

    def branch_visible(self, branch: str, tag: str, traits: set[str], member: dict, leaders: set[str]) -> bool:
        """A simple reading of the shared tree's allow_branch conditions."""
        if not branch.strip():
            return True
        for tr in re.findall(rf"{self.prefix}_trait_(\w+)\s*=\s*yes", branch):
            if tr not in traits:
                return False
        if f"{self.prefix}_is_bloc_leader = yes" in branch and tag not in leaders:
            return False
        if f"{self.prefix}_has_home_bloc = yes" in branch and (not member.get("home") or tag in leaders):
            return False
        if f"{self.prefix}_has_alt_bloc = yes" in branch and not member.get("alt"):
            return False
        if f"{self.prefix}_small_state = yes" in branch and member.get("tier", 0) < 4:
            return False
        if re.search(r"NOT\s*=\s*\{\s*tag\s*=\s*" + tag, branch):
            return False
        return True

    def check_script(self, raw: str, where: str) -> None:
        if raw.count("{") != raw.count("}"):
            self.errors.append(f"{where}: unbalanced braces")
        known = SCRIPT_WORDS | self.known_ideas
        for key in script_keys(raw):
            if key.startswith(f"{self.prefix}_") or re.fullmatch(r"[A-Z][A-Z0-9]{2}", key) or key.isdigit():
                continue
            if key not in known and not self.refs.is_known(key):
                self.warnings.append(f"{where}: '{key}' is not a documented effect, trigger or modifier")

    # ------------------------------------------------------------------ build ----

    def build(self) -> None:
        for tag, n in self.nations.items():
            if n.get("portrait") and n["portrait"] not in self.refs.gfx \
                    and not n["portrait"].startswith(f"GFX_portrait_{self.prefix}_"):
                self.errors.append(f"data/nations.toml: {tag} portrait {n['portrait']} does not exist in the game")
        self.build_bloc_system()
        import federal
        import movements
        movements.build(self)
        self.build_ideas()
        union = sorted({sid for tag, n in self.nations.items() if tag != "ALK" for sid in n["states"]})
        federal.build(self, union)
        import columbus
        columbus.build(self)
        import disputes
        disputes.build(self)
        import militia
        militia.build(self)
        import divisions
        divisions.build(self)
        import politics
        politics.build(self)
        import patrons
        patrons.build(self)
        import agendas
        agendas.build(self)
        self.build_events()
        self.build_focus_trees()
        self.check_starting_spirits()
        if self.loc:
            self.emit(f"localisation/english/{self.prefix}_content_l_english.yml",
                      "l_english:\n" + "\n".join(self.loc) + "\n", bom=True)


# Base game laws that focuses may switch to with add_ideas.
LAW_IDEAS = {"volunteer_only", "limited_conscription", "extensive_conscription", "civilian_economy",
             "low_economic_mobilisation", "partial_economic_mobilisation"}
