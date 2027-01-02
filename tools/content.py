"""Build hand-designed content (focus trees, national spirits, events) and the bloc system from data files.

Reads:
  data/blocs.toml          blocs, tiers and hand-assigned traits
  data/focus/*.toml        focus trees
  data/ideas/*.toml        national spirits
  data/events/*.toml       events
  data/history/*.toml      historical events for every state (tools/history.py)
  data/characters/*.toml   leaders, advisors and generals (tools/characters.py)
  data/machines.toml       machine politics (tools/machines.py)
  data/companies.toml      the companies of every country (tools/companies.py)
Writes game script and localisation through the generator's emit(), and returns a list of problems.

Game script inside the data files (rewards, triggers) is written as raw script; it is checked against the
game's own documentation of effects, triggers and modifiers, so typos are caught before the game sees them.
"""
from __future__ import annotations

import functools
import re
import textwrap
import tomllib
from pathlib import Path

import focus_layout
from common import DATA

RESOURCES = ["oil", "steel", "aluminium", "rubber", "tungsten", "chromium"]
HAND_TRAITS = ["farm_unrest", "machine", "federal_installation", "jim_crow", "mining", "emergency_rule"]


def load(path: Path) -> dict:
    """One TOML file."""
    with open(path, "rb") as fh:
        return tomllib.load(fh)


def load_dir(sub: str) -> list[tuple[str, dict]]:
    """(name without .toml, contents) of every TOML file in a folder of data/, by name."""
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
        self.game = game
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
        """Whether the game has a modifier of this name."""
        # A template that opens with its blank, such as <ModifierStat>_factor, fits nearly any name. So a name that fits no
        # other must also be one the base game uses: naval_base_speed_factor passed here and failed in the game.
        fits = [p for p in self.patterns if p.match(name)]
        return (name in self.modifiers or any(not p.pattern.startswith("^[") for p in fits)
                or (bool(fits) and name in self.used_names))

    @functools.cached_property
    def used_names(self) -> set[str]:
        """Every name the base game gives a number, in the folders that hold modifiers."""
        names: set[str] = set()
        for folder in ("ideas", "national_focus", "dynamic_modifiers", "modifiers", "country_leader", "technologies",
                       "autonomous_states", "military_industrial_organization", "buildings", "special_projects",
                       "decisions", "unit_leader", "static_modifiers", "doctrines", "characters"):
            for f in (self.game / "common" / folder).rglob("*.txt"):
                names.update(re.findall(r"\b([a-z][a-z0-9_]*)\s*=\s*-?[\d.]", f.read_text(encoding="utf-8-sig", errors="replace")))
        return names

    def is_known(self, name: str) -> bool:
        """Whether the game documents an effect, trigger or modifier of this name."""
        return (name in self.effects or name in self.triggers or name in self.modifiers
                or any(p.match(name) for p in self.patterns))

    @staticmethod
    def _doc_names(path: Path) -> set[str]:
        """The names that one of the game's documentation files lists in its index."""
        if not path.exists():
            return set()
        return set(re.findall(r"^\* \[([A-Za-z0-9_<>]+)\]\(#", path.read_text(encoding="utf-8", errors="replace"), re.M))


def found_league(prefix: str, name: str) -> str:
    """Create a league. The base game lets a faction's leader join another faction, which dissolves its own and brings the members along:
    in run 1.5m nine states of three leagues entered Britain's alliance that way in one month. An AI leader keeps its league, and
    can still leave or lose it. A player is not held to it."""
    return (f"if = {{ limit = {{ is_ai = yes }} create_faction_from_template = {{ template = faction_template_{prefix}_league name = {name} }} }} "
            f"else = {{ create_faction = {name} }}")


# Keys that may appear inside script blocks without being effects or triggers: parameters of other
# commands, scopes and logic words. Unknown keys are reported as warnings, not errors.
SCRIPT_WORDS = {
    "limit", "if", "else", "else_if", "AND", "OR", "NOT", "ROOT", "FROM", "PREV", "THIS", "OVERLORD", "capital_scope", "controller",
    "array", "template", "winner_scope", "loser_scope",   # start_peace_conference (effects_documentation.md gives them only in its example)
    "type", "level", "instant_build", "province", "all_provinces", "limit_to_border", "limit_to_coastal",
    "name", "priority", "industrial_complex", "dockyard", "log", "has_template", "hidden", "custom_cost_trigger", "custom_cost_text", "producer", "expire", "bonus", "uses", "category", "cost_reduction", "ideology", "popularity", "ruling_party",
    "elections_allowed", "id", "days", "hours", "amount", "building", "size", "value", "var", "remove_idea",
    "add_idea", "target", "modifier", "factor", "base", "add", "tooltip", "text", "free_building_slots",
    "random_owned_controlled_state", "every_owned_state", "random_owned_state", "every_country", "any_country",
    "any_owned_state", "has_government", "count", "is_capital", "always", "date", "has_completed_focus",
    "long_name", "trigger", "resource", "focus", "state", "ai_chance", "custom_effect_tooltip", "effect_tooltip",
    "hidden_effect", "has_country_flag", "set_country_flag", "infrastructure",
    "democratic", "neutrality", "fascism", "communism",   # popularity comparisons, e.g. democratic > 0.25
    # event structure, and parameters of strength_ratio, add_timed_idea and declare_war_on
    "add_namespace", "title", "desc", "picture", "is_triggered_only", "ratio", "idea", "generator",
    "regiments", "infantry", "x", "y", "division", "owner", "division_names_group",   # division_template and create_unit
    # decision and event structure, and parameters of documented effects
    "chance", "min", "max", "cost", "days_re_enable", "days_remove", "cancel_trigger", "on_map_mode", "state_target", "target_array", "target_root_trigger", "target_trigger", "fire_only_once", "icon", "visible", "available",
    "allowed", "complete_effect", "remove_effect", "ai_will_do", "immediate", "option", "flag", "compare",
    "transfer_troops", "targeted_alliance", "enemy", "hostility_reason", "single_target_only",   # annex_country and add_to_war
    "country", "relation", "active", "remember_old_capital", "ruling_only",   # diplomatic_relation, set_capital, has_country_leader
    "states", "keep_all_characters", "country_leader", "traits", "promote_leader", "character",   # start_civil_war, add_country_leader_role
    "MEX_plutarco_calles",   # a base-game character scope (tools/foreign.py)
    "character", "autonomy_state", "freedom_level", "end_wars", "end_civil_wars",   # promote_character, set_autonomy
    "target_trigger",   # targeted decisions
    "slot",   # remove_advisor_role
    "unit", "random_days",   # has_navy_size, country_event
    "basic_light_tank", "interwar_antiair",   # set_technology before a gift of the equipment
    "modules", "variant_name", "main_armament_slot", "turret_type_slot", "suspension_type_slot", "armor_type_slot",   # create_equipment_variant
    "exclude_refitting", "reserve_dynamic_country", "copy_tag", "force_equipment_variants", "division_names_group", "infantry_equipment_0", "attack_skill", "defense_skill",
    "planning_skill", "logistics_skill", "MEX_saturnino_cedillo",   # transfer_ship
    "engine_type_slot", "special_type_slot_1", "special_type_slot_2",
    "targets", "num_owned_states", "controller", "arms_factory",   # targeted decisions, and comparisons (tools/long_game.py)
}
# Search filters the base game defines for focuses (FOCUS_FILTER_<name>).
FOCUS_FILTERS = {"POLITICAL", "RESEARCH", "INDUSTRY", "STABILITY", "WAR_SUPPORT", "MANPOWER", "ANNEXATION",
                 "ARMY_XP", "NAVY_XP", "AIR_XP", "HISTORICAL", "INTERNAL_AFFAIRS", "INTERNATIONAL_TRADE"}


# What makes a state grow: the AI of a state with its own tree leans towards these (Content.growth_focuses).
# At 3, own trees gave 10 factories on average by mid-1944 in the 0.10b run, over the budget (docs/design/shared_tree.md).
GROWTH = ((2, re.compile(r"type = (?:industrial_complex|arms_factory|dockyard)\b")),
          (2, re.compile(r"add_tech_bonus|add_doctrine_cost_reduction|add_research_slot")))

# The way to a league, for a state with its own tree that would lead one. In the 0.10b run four leagues were founded by
# 1940 where the 0.10a run had thirteen, and Washington's Compact took twenty states. On paper both builds found them
# at the same rate (about 44% of leaders by 1940), so it was left to chance. Now a leader outside a faction leans to it.
LEAGUE = ("dsa_a_sovereign_state", "dsa_convene_the_conference")
LEAGUE_FACTOR = 5


def script_keys(raw: str) -> set[str]:
    """Every word that stands before =, < or > in a piece of script."""
    return set(re.findall(r"(?m)(?:^|[\s{])([A-Za-z_][A-Za-z0-9_]*)\s*(?:=|>|<)", raw))


# --------------------------------------------------------------------- the build ----

class Content:
    """Everything the mod adds beyond the map and the countries' own files. tools/generate.py makes one and calls `build`.

    Every system's module gets this object as `c`. It writes with `c.emit`, adds its texts to `c.loc`, and reports with
    `c.errors`, which stop the build, or `c.warnings`. docs/architecture.md lists the rest of what it offers.
    """
    def __init__(self, game: Path, emit, prefix: str, nations: dict, state_text: dict[int, tuple[str, bytes]]):
        self.game, self.emit, self.prefix = game, emit, prefix
        self.nations = nations          # tag -> merged nation table (only generated nations)
        self.state_text = state_text    # state id -> (file name, bytes)
        import breakaways
        import canada
        self.provinces = canada.load()["nations"]   # tag -> its table: the Canadian provinces and Newfoundland
        import secessions
        self.breakaways = secessions.load()         # tag -> its table: nations that exist only once a region leaves a state
        self.countries = nations | self.provinces | breakaways.load()["nations"] | self.breakaways   # every country whose content is written in data/
        self.refs = GameRefs(game)
        self.blocs = load(DATA / "blocs.toml") if (DATA / "blocs.toml").exists() else {"blocs": {}, "nations": {}}
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.loc: list[str] = []
        self.known_ideas: set[str] = set()
        self.known_events: set[str] = set()
        self.known_characters: set[str] = set()   # from data/characters (tools/characters.py)
        self.start_ideas: dict[str, list[str]] = {}    # tag -> spirits it starts with (from start_for)
        self.removals: dict[str, list[str]] = {}       # focus id -> spirits that focus removes (from removed_by)
        self.idea_meta: dict[str, dict] = {}
        self.focus_branch: dict[str, str] = {}         # focus id -> its allow_branch script, for reachability checks
        self.tree_of: dict[str, set[str]] = {}         # tag -> the focuses in the tree it uses (hidden ones left out)
        self.character_history: dict[str, list[str]] = {}   # tag -> recruit_character lines (tools/characters.py)
        self.character_leader: set[str] = set()        # tags whose starting leader comes from their characters file

    # ---------------------------------------------------------------- traits ----

    def derived_traits(self, tag: str) -> set[str]:
        """The traits that the map gives a country: its resources, a naval base, a dockyard."""
        traits = set()
        for sid in self.countries[tag]["states"]:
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
        """A country's traits, from data/blocs.toml and from the map. They decide which focus branches and rules it gets."""
        if tag in self.breakaways:
            return set()   # the generated trait triggers list only the states, so the game hides these branches from it
        hand = set(self.blocs["nations"].get(tag, {}).get("traits", []))
        unknown = hand - set(HAND_TRAITS)
        if unknown:
            self.errors.append(f"data/blocs.toml: {tag} has unknown traits {sorted(unknown)}")
        return hand | self.derived_traits(tag)

    # --------------------------------------------------- triggers and effects ----

    def build_bloc_system(self) -> None:
        """The leagues of data/blocs.toml: triggers for tiers, traits and membership, which most other modules use, and the
        effects that found a league and ask to join one."""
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
        # At war with a country that is neither a state nor a region that left one: such a war follows a state into a league.
        # In the 0.10c run North Carolina carried its war with the Allies into Washington's Compact.
        rebels = sorted(load(DATA / "secessions.toml")["nations"])
        trig(f"{self.prefix}_at_war_abroad", f"any_enemy_country = {{ NOT = {{ {self.prefix}_is_state_nation = yes }} "
             + " ".join(f"NOT = {{ tag = {t} }}" for t in rebels) + " }")
        own_tree = {d["tree"]["tag"] for _, d in self.focus_trees()[1]}
        # The provinces are not state nations: the American leagues, movements and wars over disputes do not reach them.
        trig(f"{self.prefix}_is_province", "OR = { " + " ".join(f"original_tag = {t}" for t in self.provinces) + " }")
        trig(f"{self.prefix}_uses_province_tree", "OR = { " + " ".join(
            f"tag = {t}" for t in self.provinces if t not in own_tree) + " }" if set(self.provinces) - own_tree else "always = no")
        trig(f"{self.prefix}_uses_shared_tree", tag_or(t for t in valid if t not in own_tree))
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

        # The base game's default faction, but its leader cannot take the whole league into another faction (found_league below).
        self.emit(f"common/factions/templates/{self.prefix}_leagues.txt",
                  f"faction_template_{self.prefix}_league = {{\n\tmanifest = faction_manifest_strength_in_unity\n\tcan_leader_join_other_factions = no\n"
                  "\ticon = GFX_faction_logo_generic\n\tvisible = { always = no }\n"
                  "\tgoals = {\n\t\tfaction_goal_a_military_base\n\t\tfaction_goal_the_atomic_race\n\t}\n"
                  "\tdefault_rules = {\n\t\tjoining_rule_neighbors_only\n\t\tjoining_rule_has_no_offensive_war\n"
                  "\t\tdismissal_rule_offensive_war\n\t\tchange_leader_rule_manpower\n\t}\n}\n")
        # Scripted effects: convening (leader creates the faction and invites its home members) and requests.
        eff = ["# Generated by tools/content.py from data/blocs.toml. Do not edit.\n"]
        # Convening creates the faction and opens the charter convention (tools/charters.py); the invitations go
        # out once the founder has chosen its articles, so each invited state answers knowing the terms.
        convene, invite = [], []
        for bid, b in blocs.items():
            invites = "".join(
                f"\t\tif = {{ limit = {{ {t} = {{ exists = yes is_in_faction = no }} }} "
                f"{t} = {{ country_event = {{ id = {self.prefix}_bloc.1 }} }} }}\n"
                for t in valid if members[t].get("home") == bid and t != b["leader"])
            convene.append(f"\tif = {{\n\t\tlimit = {{ tag = {b['leader']} }}\n\t\t{found_league(self.prefix, f"{self.prefix.upper()}_BLOC_{bid}")}\n\t}}")
            invite.append(f"\tif = {{\n\t\tlimit = {{ tag = {b['leader']} }}\n{invites}\t}}")
            self.loc.append(f' {self.prefix.upper()}_BLOC_{bid}: "{b["name"]}"')
        eff.append(f"{self.prefix}_convene_home_bloc = {{\n" + "\n".join(convene)
                   + f"\n\t{self.prefix}_charter_convention = yes\n}}\n")
        eff.append(f"{self.prefix}_invite_home_bloc = {{\n" + "\n".join(invite) + "\n}\n")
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
        """The spirits in data/ideas/. Fills `known_ideas`, which later checks need, and `start_ideas` for the history files."""
        foreign = load(DATA / "foreign_icons.toml")["spirits"]
        for stem, data in load_dir("ideas"):
            canadian = stem.removeprefix("start_") in ("canada", "ABA", "SKW", "MNB", "BCL", "ONT", "QUE", "NBR", "NVS", "PEI", "NFL")
            blocks = []
            for idea in data.get("idea", []):
                iid = idea["id"]
                if iid in self.known_ideas:
                    self.errors.append(f"data/ideas/{stem}.toml: spirit id {iid} is defined twice")
                self.known_ideas.add(iid)
                self.idea_meta[iid] = {"file": stem, **idea}
                for tag in idea.get("start_for", []):
                    if tag not in self.countries:
                        self.errors.append(f"data/ideas/{stem}.toml: {iid} starts for {tag}, which is not a generated nation")
                    self.start_ideas.setdefault(tag, []).append(iid)
                for fid in idea.get("removed_by", []):
                    self.removals.setdefault(fid, []).append(iid)
                if idea.get("kind") not in (None, "positive", "negative", "mixed"):
                    self.errors.append(f"data/ideas/{stem}.toml: {iid} kind must be positive, negative or mixed")
                pic = idea.get("picture")
                if pic and f"GFX_idea_{pic}" not in self.refs.gfx:
                    self.errors.append(f"data/ideas/{stem}.toml: {iid} picture GFX_idea_{pic} does not exist")
                if pic in foreign and not (pic == "RAJ_loyal_government" and canadian):
                    self.errors.append(f"data/ideas/{stem}.toml: {iid} picture {pic} shows another country; {foreign[pic]} usually does "
                                       "instead (data/foreign_icons.toml)")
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
        """The events in data/events/, and the effects those files hook to the game's on_actions. Fills `known_events`."""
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
                    key = f"{eid}.{'abcefghi'[i]}"   # no d or t: those are the description and title keys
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

    def focus_trees(self) -> tuple[list[tuple[str, dict]], list[tuple[str, dict]]]:
        """The shared trees (data/focus/shared.toml for the states, canada.toml for the provinces) and the trees of one
        country (any file whose [tree] names a tag)."""
        shared, states = [], []
        for stem, data in load_dir("focus"):
            if data["tree"].get("tag"):
                states.append((stem, data))
            else:
                shared.append((stem, data))
        return shared, states

    def check_focuses(self, where: str, focuses: list[dict], known: dict[str, dict]) -> dict[str, set[str]]:
        """Checks one file's focuses; `known` holds every focus they may refer to. Returns the mutual exclusions,
        written on both sides as the game expects."""
        foreign = load(DATA / "foreign_icons.toml")["icons"]
        ids = [f["id"] for f in focuses]
        byid = {f["id"]: f for f in focuses}
        for clash in set(ids) & self.known_ideas:
            self.errors.append(f"{where}: focus {clash} has the same id as a national spirit (they share localisation)")
        for d in {i for i in ids if ids.count(i) > 1}:
            self.errors.append(f"{where}: focus id {d} is used twice")
        excl = {i: set(byid[i].get("exclusive", [])) for i in ids}
        for i in ids:
            for j in list(excl[i]):
                if j not in byid:
                    self.errors.append(f"{where}: {i} is exclusive with unknown focus {j}")
                else:
                    excl[j].add(i)
        for f in focuses:
            fid = f["id"]
            for p in f.get("requires", []) + f.get("requires_any", []):
                if p not in known:
                    self.errors.append(f"{where}: {fid} requires unknown focus {p}")
            if f["icon"] in foreign:
                self.errors.append(f"{where}: {fid} icon {f['icon']} shows another country; {foreign[f['icon']]} usually does "
                                   "instead (data/foreign_icons.toml)")
            if f["icon"] not in self.refs.gfx:
                self.errors.append(f"{where}: {fid} icon {f['icon']} does not exist")
            for flt in set(f.get("filters", [])) - FOCUS_FILTERS:
                self.errors.append(f"{where}: {fid} has unknown search filter {flt}")
            for key in ("reward", "available", "bypass", "allow_branch"):
                if f.get(key):
                    self.check_script(f[key], f"{where} {fid}.{key}")
            for idea in re.findall(r"(?:add_ideas|remove_ideas|add_idea|remove_idea|has_idea)\s*=\s*(\w+)", f.get("reward", "")):
                if idea not in self.known_ideas and idea not in LAW_IDEAS:
                    self.errors.append(f"{where}: {fid} uses idea {idea}, which is not defined in data/ideas")
            for ch in re.findall(r"(?:recruit_character|retire_character|promote_character)\s*=\s*(\w+)", f.get("reward", "")):
                if ch not in self.known_characters:
                    self.errors.append(f"{where}: {fid} names unknown character {ch}")
            for ev in re.findall(r"id\s*=\s*([\w]+\.\d+)", f.get("reward", "")):
                if ev not in self.known_events:
                    self.errors.append(f"{where}: {fid} fires event {ev}, which is not defined in data/events")
        seen, stack = set(), set()

        def visit(n):
            if n in stack:
                self.errors.append(f"{where}: prerequisite loop through {n}")
                return
            if n in seen or n not in known:
                return
            stack.add(n)
            for p in known[n].get("requires", []) + known[n].get("requires_any", []):
                visit(p)
            stack.discard(n)
            seen.add(n)
        for i in ids:
            visit(i)
        return excl

    def focus_block(self, f: dict, excl: set[str], keyword: str, depth: int, branch: str, offsets: list[tuple[str, int, int]],
                    growth: tuple[int, str] | None = None) -> list[str]:
        """One focus as script. `keyword`: focus or shared_focus; `branch`: its allow_branch; `offsets`: (tag, dx, dy) for the
        countries that see it elsewhere; `growth`: (factor, trigger) for a further AI weight."""
        t = "\t" * depth
        fid = f["id"]
        lines = [f"{t}{keyword} = {{", f"{t}\tid = {fid}", f"{t}\ticon = {f['icon']}",
                 f"{t}\tx = {f['x']}", f"{t}\ty = {f['y']}"]
        for tag, dx, dy in offsets:
            lines.append(f"{t}\toffset = {{ x = {dx} y = {dy} trigger = {{ tag = {tag} }} }}")
        lines.append(f"{t}\tcost = {f.get('cost', 10)}")
        for p in f.get("requires", []):
            lines.append(f"{t}\tprerequisite = {{ focus = {p} }}")
        if f.get("requires_any"):
            lines.append(f"{t}\tprerequisite = {{ " + " ".join(f"focus = {p}" for p in f["requires_any"]) + " }")
        if excl:
            lines.append(f"{t}\tmutually_exclusive = {{ " + " ".join(f"focus = {e}" for e in sorted(excl)) + " }")
        if branch.strip():
            lines += [f"{t}\tallow_branch = {{", script(branch, depth + 2), f"{t}\t}}"]
        if f.get("available"):
            lines += [f"{t}\tavailable = {{", script(f["available"], depth + 2), f"{t}\t}}"]
        if f.get("bypass"):
            lines += [f"{t}\tbypass = {{", script(f["bypass"], depth + 2), f"{t}\t}}"]
        # In the 0.10a run Indiana capitulated in a dispute war in March 1938. The game cancelled its focus, its AI took a
        # continuous focus, and it never came back to the tree.
        lines.append(f"{t}\tavailable_if_capitulated = yes")
        filters = " ".join(f"FOCUS_FILTER_{x}" for x in f.get("filters", []))
        if filters:
            lines.append(f"{t}\tsearch_filters = {{ {filters} }}")
        ai = f["ai_raw"] if f.get("ai_raw") else f"base = {f.get('ai', 1)}"
        if growth:   # (factor, when)
            ai = ai.rstrip() + f"\nmodifier = {{ factor = {growth[0]} {growth[1]} }}"
        lines += [f"{t}\tai_will_do = {{", script(ai, depth + 2), f"{t}\t}}"] if f.get("ai_raw") or growth else \
            [f"{t}\tai_will_do = {{ {ai} }}"]
        reward = script(f.get("reward", "add_political_power = 25"), depth + 2)
        for iid in self.removals.get(fid, []):
            reward += f"\n{t}\t\tif = {{ limit = {{ has_idea = {iid} }} remove_ideas = {iid} }}"
        lines += [f"{t}\tcompletion_reward = {{", reward, f"{t}\t}}", f"{t}}}", ""]
        self.loc += [f' {fid}: "{f["name"]}"', f' {fid}_desc: "{f["desc"]}"']
        return lines

    @staticmethod
    def growth_focuses(focuses: dict[str, dict], excl: dict[str, set[str]]) -> dict[str, int]:
        """Focuses that give factories, research bonuses or research slots, and the ones that lead to them.

        A state with its own tree sees about 125 focuses where the shared tree shows about 77, and the AI finishes some
        45 of either by 1944. In the 0.9e run the four states with trees had 3.2 factories from focuses and the
        others 7.1, so their AI leans towards these. Which side of a mutually exclusive choice a state takes is for its
        tree to say, so a choice is raised only when every side of it leads to the same thing, and then by the same
        factor. (Until the 0.10a run no choice was raised, and scrip or gold, the way to the state bank and most of the
        factories, came so late that five states with trees had no factory from a focus by the end of 1942.)"""
        factor: dict[str, int] = {}
        for n, pattern in GROWTH:   # the largest first
            todo = [fid for fid, f in focuses.items() if pattern.search(f.get("reward", ""))]
            while todo:
                fid = todo.pop()
                if fid not in focuses or fid in factor:
                    continue
                factor[fid] = n
                todo += focuses[fid].get("requires", []) + focuses[fid].get("requires_any", [])
        return {fid: n for fid, n in factor.items() if all(factor.get(e) == n for e in excl.get(fid, ()))}

    def tree_header(self, tree: dict, assign: str, rows: int = 0) -> list[str]:
        """`rows`: how deep a stacked tree is, so that the continuous focuses, which the game puts under seven rows, move
        below it."""
        return ["focus_tree = {", f"\tid = {tree['id']}", "\tcountry = {", "\t\tfactor = 0",
                "\t\tmodifier = {", "\t\t\tadd = 10", script(assign, 3), "\t\t}", "\t}",
                "\tdefault = no", "\treset_on_civilwar = no",
                f"\tinitial_show_position = {{ focus = {tree['initial']} }}",
                *([f"\tcontinuous_focus_position = {{ x = 50 y = {rows * focus_layout.SPACING_Y + 100} }}"] if rows else []), ""]

    @staticmethod
    def gone(kept, hidden: set[str], sbyid: dict[str, dict]) -> set[str]:
        """A shared focus is gone if it is hidden, or every way to it runs through a hidden one."""
        gone: set[str] = set()
        changed = True
        while changed:
            changed = False
            for fid in kept:
                f = sbyid[fid]
                if fid in gone:
                    continue
                if fid in hidden or any(p in gone for p in f.get("requires", [])) or \
                        (f.get("requires_any") and all(p in gone for p in f["requires_any"])):
                    gone.add(fid)
                    changed = True
        return gone

    def stacked_layout(self, where: str, sdata: dict, sbyid: dict[str, dict], subtree: dict[str, list[str]]) -> dict[str, tuple[int, int]]:
        """Where each focus of a state tree stands, its own and the shared ones it can see (tools/focus_layout.py)."""
        tag = sdata["tree"]["tag"]
        dx = {fid: inc.get("dx", 0) for inc in sdata.get("include", []) for fid in subtree.get(inc["root"], [])}
        leaders = {b["leader"] for b in self.blocs["blocs"].values()}
        never = {fid for fid in dx if not self.branch_visible(sbyid[fid].get("allow_branch", ""), tag, self.traits(tag),
                                                              self.blocs["nations"].get(tag, {}), leaders)}
        gone = self.gone(dx, never | set(sdata["tree"].get("hide", [])), sbyid)
        seen = {fid: {**sbyid[fid], "x": sbyid[fid]["x"] + d} for fid, d in dx.items() if fid not in gone}
        seen |= {f["id"]: f for f in sdata.get("focus", [])}
        agendas: dict[str, set[str]] = {}
        for fid, f in seen.items():
            m = re.search(r"has_country_flag = (\w+_agenda_\w+)", f.get("allow_branch", ""))
            if m:
                agendas.setdefault(m[1], set()).add(fid)
        place = focus_layout.stack(seen, sdata["tree"]["initial"], list(agendas.values()))
        for one in list(agendas.values()) or [set()]:   # as a player sees it: one agenda at a time
            rest = set().union(*agendas.values()) - one if agendas else set()
            self.check_positions(where, [(fid, x, y) for fid, (x, y) in place.items() if fid not in rest])
        self.warnings += [f"{where}: {w}" for w in focus_layout.crossings(seen, {i: p for i, p in place.items()
                          if not any(i in a for a in agendas.values())})]
        return place

    def regional(self, where: str, data: dict) -> None:
        """The regional branches of the shared tree (docs/design/regional_branches.md). A focus with `region` is seen by the
        states [regions] lists for it, and one with `tags` by those states alone. Both become an allow_branch, on every focus
        of the branch. States that never see each other's focuses may have them in the same place."""
        regions = data.get("regions", {})
        for f in data["focus"]:
            if f.get("region") not in (None, *regions):
                self.errors.append(f"{where}: {f['id']} has unknown region {f['region']}")
                continue
            tags = f.get("tags") or regions.get(f.get("region"))
            if not tags:
                continue
            for t in set(tags) - set(regions.get(f.get("region"), tags)):
                self.errors.append(f"{where}: {f['id']} is for {t}, which is not in its region")
            f["only"] = tuple(tags)
            only = "OR = { " + " ".join(f"tag = {t}" for t in tags) + " }"
            f["allow_branch"] = "\n".join(x for x in (only, f.get("allow_branch", "").strip()) if x)

    def check_positions(self, where: str, placed: list[tuple[str, int, int]]) -> None:
        """Focuses on one row must stand at least two columns apart, or the game draws their titles over each other."""
        rows: dict[int, list[tuple[int, str]]] = {}
        for fid, x, y in placed:
            rows.setdefault(y, []).append((x, fid))
        for y, row in rows.items():
            row.sort()
            for (x1, f1), (x2, f2) in zip(row, row[1:]):
                if x2 - x1 < 2:
                    self.errors.append(f"{where}: {f1} ({x1}, {y}) and {f2} ({x2}, {y}) are less than two columns apart")

    def build_focus_trees(self) -> None:
        """The shared tree is written as shared focuses (the game's own way of using one branch in several trees),
        and its focus tree pulls in their roots. A state tree pulls in the shared roots it keeps, moved aside by an
        offset if asked, hides the shared focuses it replaces, and adds its own (docs/design/TEX_tree.md section 5)."""
        shared_files, state_files = self.focus_trees()
        if not shared_files:
            self.errors.append("data/focus: no shared tree")
            return
        import random_ai
        sbyid, sexcl, home, paths = {}, {}, {}, set()   # home: focus id -> the shared file it is in
        for stem, data in shared_files:
            where = f"data/focus/{stem}.toml"
            self.regional(where, data)
            for fid in {f["id"] for f in data["focus"]} & set(sbyid):
                self.errors.append(f"{where}: {fid} is also in another shared tree")
            paths |= random_ai.loosen_paths(data["focus"])   # the political paths, for the game's historical AI setting
            sbyid |= {f["id"]: f for f in data["focus"]}
            sexcl |= self.check_focuses(where, data["focus"], {f["id"]: f for f in data["focus"]})
            home |= {f["id"]: stem for f in data["focus"]}
        roots = [fid for fid, f in sbyid.items() if not f.get("requires") and not f.get("requires_any")]

        memo: dict[str, set[str]] = {}

        def ancestors_roots(fid):
            if fid not in memo:
                f = sbyid[fid]
                ps = f.get("requires", []) + f.get("requires_any", [])
                memo[fid] = {fid} if not ps else set().union(*(ancestors_roots(p) for p in ps if p in sbyid))
            return memo[fid]
        root_of = {}
        for f in sbyid.values():
            where = f"data/focus/{home[f['id']]}.toml"
            rs = ancestors_roots(f["id"])
            if len(rs) != 1:
                self.errors.append(f"{where}: {f['id']} descends from {len(rs)} roots; a shared branch must have one")
            else:
                root_of[f["id"]] = next(iter(rs))
        subtree = {r: [fid for fid, rr in root_of.items() if rr == r] for r in roots}
        for stem, data in shared_files:
            for tag in [None, *sorted({t for ts in data.get("regions", {}).values() for t in ts})]:   # no state sees two regions
                self.check_positions(f"data/focus/{stem}.toml" + (f" as {tag} sees it" if tag else ""), [
                    (f["id"], f["x"], f["y"]) for f in data["focus"] if tag in f.get("only", (tag,))])

        # What each state tree does to the shared focuses.
        hidden_by: dict[str, list[str]] = {}
        offsets: dict[str, list[tuple[str, int, int]]] = {}
        stacked: dict[str, dict[str, tuple[int, int]]] = {}
        state_trees = []
        for sstem, sdata in state_files:
            swhere = f"data/focus/{sstem}.toml"
            tree = sdata["tree"]
            tag = tree["tag"]
            if tag not in self.countries:
                self.errors.append(f"{swhere}: tree for {tag}, which is not a generated nation")
            # The late focuses (1943 to 1949) stand at the right end of every state's tree. Until 1.8f only the shared tree had them, and half the
            # states left in January 1949 had nothing more to choose. All of those have trees of their own.
            # A province of Canada has its own (1944 to 1949).
            late = f"{self.prefix}_ca_lg_plans_for_the_province" if tag in self.provinces else f"{self.prefix}_lg_what_is_the_state_for"
            # Not Newfoundland: these speak of a province, and its tree keeps no Canadian branch (docs/design/NFL_tree.md).
            if late in subtree and tag != "NFL" and (tag in self.provinces or (tag in self.nations and tag not in self.breakaways)):
                right = max((f["x"] for f in sdata.get("focus", [])), default=0)
                sdata.setdefault("include", []).append({"root": late, "dx": max(right, 120) + 20})
            include = sdata.get("include", [])
            for inc in include:
                if inc["root"] not in subtree:
                    self.errors.append(f"{swhere}: {inc['root']} is not a root of the shared tree")
                    continue
                if inc.get("dx") and tree.get("layout") != "stacked":
                    for fid in subtree[inc["root"]]:
                        offsets.setdefault(fid, []).append((tag, inc["dx"], 0))
            for fid in tree.get("hide", []):
                if fid not in sbyid:
                    self.errors.append(f"{swhere}: hides unknown shared focus {fid}")
                else:
                    hidden_by.setdefault(fid, []).append(tag)
            # A focus below a hidden one goes with it only if it has no allow_branch of its own: California saw the navy
            # branch it had replaced, drawn over its agenda.
            below = {fid for inc in include for fid in subtree.get(inc["root"], [])}
            for fid in self.gone(dict.fromkeys(below, 0), set(tree.get("hide", [])), sbyid) - set(tree.get("hide", [])):
                if sbyid[fid].get("allow_branch", "").strip():
                    hidden_by.setdefault(fid, []).append(tag)
            if tree.get("layout") == "stacked":
                place = stacked[tag] = self.stacked_layout(swhere, sdata, sbyid, subtree)
                for fid, (x, y) in place.items():
                    if fid in sbyid and (x, y) != (sbyid[fid]["x"], sbyid[fid]["y"]):
                        offsets.setdefault(fid, []).append((tag, x - sbyid[fid]["x"], y - sbyid[fid]["y"]))
            state_trees.append((sstem, sdata, swhere))

        # The shared focuses, then the shared trees.
        growth = self.growth_focuses(sbyid, sexcl)
        self.tree_of = {}
        for stem, data in shared_files:
            canadian = stem != "shared"
            out = [f"# Generated by tools/content.py from data/focus/{stem}.toml: the shared focuses, used by the shared tree",
                   "# and by single countries' trees. Do not edit.", ""]
            plain = f"{self.prefix}_uses_province_tree" if canadian else f"{self.prefix}_uses_shared_tree"
            for f in data["focus"]:
                branch = f.get("allow_branch", "")
                if f["id"] in hidden_by:
                    branch = (branch.strip() + "\n" if branch.strip() else "") + \
                        "NOT = { " + " ".join(f"tag = {t}" for t in sorted(hidden_by[f["id"]])) + " }"
                self.focus_branch[f["id"]] = f.get("allow_branch", "")
                own_tree = f"NOT = {{ {plain} = yes }}" + ("" if canadian else " NOT = { tag = FED }")
                lean = (growth[f["id"]], own_tree) if f["id"] in growth else \
                    (LEAGUE_FACTOR, f"{self.prefix}_is_bloc_leader = yes is_in_faction = no {own_tree}") if f["id"] in LEAGUE else None
                out += self.focus_block(f, sexcl[f["id"]], "shared_focus", 0, branch, offsets.get(f["id"], []), lean)
            part = f"{stem}_" if canadian else ""
            self.emit(f"common/national_focus/{self.prefix}_00_{part}shared_focuses.txt", "\n".join(out) + "\n")
            tree = data["tree"]
            own_roots = [r for r in roots if home[r] == stem]
            lines = self.tree_header(tree, tree["assign"]) + [f"\tshared_focus = {r}" for r in own_roots] + ["}"]
            self.emit(f"common/national_focus/{self.prefix}_{stem}.txt", "\n".join(lines) + "\n")
            for k, v in data.get("loc", {}).items():
                self.loc.append(f' {k}: "{v}"')
            for t in self.provinces if canadian else self.nations:
                self.tree_of[t] = {f["id"] for f in data["focus"]}

        # The state trees.
        for sstem, sdata, swhere in state_trees:
            tree = sdata["tree"]
            tag = tree["tag"]
            own = sdata.get("focus", [])
            hidden = set(tree.get("hide", []))
            included = [inc for inc in sdata.get("include", []) if inc["root"] in subtree]
            kept = {}
            for inc in included:
                for fid in subtree[inc["root"]]:
                    kept[fid] = inc.get("dx", 0)
            gone = self.gone(kept, hidden, sbyid)
            visible = {fid: dx for fid, dx in kept.items() if fid not in gone}
            known = {**{fid: sbyid[fid] for fid in visible}, **{f["id"]: f for f in own}}
            leaders = {b["leader"] for b in self.blocs["blocs"].values()}
            never = {fid for fid in kept if not self.branch_visible(sbyid[fid].get("allow_branch", ""), tag, self.traits(tag),
                                                                    self.blocs["nations"].get(tag, {}), leaders)}
            unseen = self.gone(kept, never | hidden, sbyid)    # also those whose branch never opens for this country
            # Hawaii draws its own leaning (data/world/HAW.toml), and the roads of a state's breakaway weigh the same under any government.
            free = tag in ("FED", "HAW") or tag in self.breakaways
            if not random_ai.loosen_paths(own) and not (paths and paths <= set(visible)) and not free:
                self.errors.append(f"{swhere}: no path roots found for the random AI (tools/random_ai.py)")
            for f in own:
                every, some = f.get("requires", []), f.get("requires_any", [])
                for p in every + some:
                    if p in sbyid and (p not in visible or p in unseen and (p in every or all(q in unseen for q in some))):
                        self.errors.append(f"{swhere}: {f['id']} requires {p}, which {tag} does not see")
                if f["id"] in sbyid:
                    self.errors.append(f"{swhere}: {f['id']} has the id of a shared focus")
            excl = self.check_focuses(swhere, own, known)
            if tag in stacked:
                own = [{**f, "x": stacked[tag][f["id"]][0], "y": stacked[tag][f["id"]][1]} for f in own]
            else:
                self.check_positions(swhere, [(f["id"], f["x"], f["y"]) for f in own] +
                                     [(fid, sbyid[fid]["x"] + dx, sbyid[fid]["y"]) for fid, dx in visible.items()])
            lines = self.tree_header(tree, f"tag = {tag}", max(y for _, y in stacked[tag].values()) + 1 if tag in stacked else 0)
            lines += [f"\tshared_focus = {inc['root']}" for inc in included] + [""]
            growth = self.growth_focuses(known, excl) if tag != "FED" else {}   # Washington's tree is small enough
            for f in own:
                branch = f.get("allow_branch", "")
                # A focus of this tree hung from a shared focus is drawn in every tree that has the shared focus, so
                # in the second 0.9 run the Navajo tree showed the Texas, Georgia, Louisiana and Ohio branches piled
                # over each other. Now each such focus is a branch only this state sees.
                if any(p in sbyid for p in f.get("requires", []) + f.get("requires_any", [])):
                    branch = f"original_tag = {tag}" + (f"\n{branch}" if branch.strip() else "")
                self.focus_branch[f["id"]] = f.get("allow_branch", "")
                lines += self.focus_block(f, excl[f["id"]], "focus", 1, branch, [], (growth[f["id"]], "always = yes") if f["id"] in growth else None)
            lines.append("}")
            self.emit(f"common/national_focus/{self.prefix}_{sstem}.txt", "\n".join(lines) + "\n")
            for k, v in sdata.get("loc", {}).items():
                self.loc.append(f' {k}: "{v}"')
            opinion = sdata.get("opinion", {})
            if opinion:
                self.emit(f"common/opinion_modifiers/{self.prefix}_{sstem}.txt", "opinion_modifiers = {\n" + "".join(
                    f"\t{k} = {{\n\t\tvalue = {v}\n\t}}\n" for k, v in opinion.items()) + "}\n")
                for k in sorted(set(opinion) - set(sdata.get("loc", {}))):
                    self.loc.append(f' {k}: "{tag}: {k.removeprefix(self.prefix + "_").replace("_", " ")}"')
            used = set(re.findall(r"modifier\s*=\s*(\w+)", "\n".join(f.get("reward", "") for f in own)))
            for m in used - set(opinion):
                self.errors.append(f"{swhere}: opinion modifier {m} is not in its [opinion] table")
            self.tree_of[tag] = set(visible) | {f["id"] for f in own}

    # ----------------------------------------------------------------- checks ----

    def check_starting_spirits(self) -> None:
        """Every negative starting spirit needs a way out (docs/standards.md section 6): a focus that removes it
        and that each nation starting with it can actually see."""
        trait_sets = {t: self.traits(t) for t in self.countries if t in self.blocs["nations"] or t in self.provinces or t in self.breakaways}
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
                ok = [fid for fid in meta.get("removed_by", []) if fid in self.tree_of.get(tag, ())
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
        if any(tag not in only.split() for only in re.findall(r"^OR = \{ ((?:tag = [A-Z]{3} )+)\}", branch, re.M)):
            return False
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
        """Check a piece of script from a data file or a module: unbalanced brackets and people who are not in data/characters
        are errors, and a word the game does not document is a warning. `where` is named in the message."""
        if raw.count("{") != raw.count("}"):
            self.errors.append(f"{where}: unbalanced braces")
        for cid in re.findall(r"(?:recruit_character|promote_character|retire_character)\s*=\s*(\w+)", raw):
            if cid not in self.known_characters and cid != "yes":
                self.errors.append(f"{where}: character {cid} is not defined in data/characters")
        known = SCRIPT_WORDS | self.known_ideas
        for key in script_keys(raw):
            if key.startswith(f"{self.prefix}_") or re.fullmatch(r"[A-Z][A-Z0-9]{2}", key) or key.isdigit():
                continue
            if key not in known and not self.refs.is_known(key):
                self.warnings.append(f"{where}: '{key}' is not a documented effect, trigger or modifier")

    # ------------------------------------------------------------------ build ----

    def build(self) -> None:
        """Run the module of every system in turn, then the focus trees, and write the texts last.

        The order matters: a module may read what an earlier one left on this object (docs/architecture.md, "The order of the
        modules").
        """
        self.out: dict[str, str | bytes] = {}       # every file so far, for the tools that read what another has written
        emit = self.emit

        def keep(rel: str, text: str | bytes, **more) -> None:
            self.out[rel] = text
            emit(rel, text, **more)
        self.emit = keep
        for tag, n in self.nations.items():
            if n.get("portrait") and n["portrait"] not in self.refs.gfx \
                    and not n["portrait"].startswith(f"GFX_portrait_{self.prefix}_"):
                self.errors.append(f"data/nations.toml: {tag} portrait {n['portrait']} does not exist in the game")
        self.build_bloc_system()
        import federal
        import movements
        movements.build(self)
        self.build_ideas()
        import characters
        characters.build(self)
        import secessions
        secessions.build(self)
        import breakaways
        breakaways.build(self)
        union = sorted({sid for tag, n in self.nations.items() if tag not in ("ALK", "HAW") for sid in n["states"]})
        federal.build(self, union)
        import columbus
        columbus.build(self)
        import disputes
        disputes.build(self)
        import foreign
        foreign.build(self)
        import truces
        truces.build(self)
        import spies
        spies.build(self)
        self.feet = {}               # the buttons of the panel Affairs of State, by the modules that own them (tools/own_feet.py)
        import militia
        militia.build(self)
        import divisions
        divisions.build(self)
        import charters
        charters.build(self)
        import federation
        federation.build(self)
        import danger
        danger.build(self)
        import leagues
        leagues.build(self)
        import front
        front.build(self)
        import guests
        guests.build(self)
        import peace
        peace.build(self)
        import spared
        spared.build(self)
        import federation_split
        federation_split.build(self)
        import proclaim
        proclaim.build(self)
        import conquest
        conquest.build(self)
        import columbus_union
        columbus_union.build(self)
        import long_game
        long_game.build(self)
        import politics
        politics.build(self)
        import strikes
        strikes.build(self)
        import rights
        rights.build(self)
        import movement_panel
        movement_panel.build(self)
        import capitol
        capitol.build(self)
        import growth
        growth.build(self)
        import works
        works.build(self)
        import own_feet
        own_feet.build(self)
        import dispute_panel
        dispute_panel.build(self)
        import companies
        companies.build(self)
        import world
        world.build(self)
        import machines
        machines.build(self)
        import patrons
        patrons.build(self)
        import agendas
        agendas.build(self)
        import headlines
        headlines.build(self)
        import random_ai
        random_ai.build(self)
        self.build_events()
        import pacific
        pacific.build(self)          # after the events and spirits it checks against
        import islands
        islands.build(self)
        import patrol_craft
        patrol_craft.build(self)
        import history
        history.build(self)
        import washington
        washington.build(self)
        import federation_roads
        federation_roads.build(self)      # after washington.py, whose Member States it copies for Columbus
        import federation_panel
        federation_panel.build(self)
        import proclaim_panel
        proclaim_panel.build(self)
        import emergency_panel
        emergency_panel.build(self)
        import country_panels
        country_panels.build(self)
        import border_panel
        border_panel.build(self)
        import claims
        claims.build(self)
        import installations
        installations.build(self)
        self.build_focus_trees()
        self.check_starting_spirits()
        if self.loc:
            self.emit(f"localisation/english/{self.prefix}_content_l_english.yml",
                      "l_english:\n" + "\n".join(self.loc) + "\n", bom=True)


# Base game laws that focuses may switch to with add_ideas.
LAW_IDEAS = {"volunteer_only", "disarmed_nation", "limited_conscription", "extensive_conscription", "civilian_economy",
             "low_economic_mobilisation", "partial_economic_mobilisation"}
