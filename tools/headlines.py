"""World News for North America (docs/design/headlines.md), from data/headlines.toml.

The base game's World News covers Europe and Asia. These are the same kind of pop-up (news_event, major = yes: every country sees it)
for the biggest moments on this continent. Each is one scripted effect, dsa_hl_<what>, called by the rule that makes the moment happen;
nothing here changes what the rule does. Two have no such rule and are found on their own: an annexation by force (on_annex, which also
catches the game's peace conferences) and a bloc at war (checked weekly, as many wars start without a declaration the game reports).

The countries in a text are saved as event targets before it is fired, and it is fired at once, so a name is still there when the
country has just been annexed. Every one logs "headline <kind> about <TAG>", which tools/score_run.py counts.

Writes events/dsa_headline.txt, common/scripted_effects/dsa_headlines_effects.txt, common/scripted_triggers/dsa_headlines_triggers.txt
and common/on_actions/dsa_headlines.txt.
"""
from __future__ import annotations

import re
import tomllib

from common import DATA

IDEOLOGY = {"right": "fascism", "left": "communism", "decree": "neutrality"}


def by_consent(p: str, annex: str) -> str:
    """An annexation that a state has agreed to is not a conquest, so it is not reported as one."""
    flag = f"{p}_hl_by_consent"
    return f"hidden_effect = {{ set_global_flag = {{ flag = {flag} value = 1 days = 1 }} }} {annex} hidden_effect = {{ clr_global_flag = {flag} }}"


def build(c) -> None:
    """Checks every headline (picture, options, names in its text), and that each focus or event of a large state that ends
    elections reports it. Then writes the news events and the effect that fires each."""
    p, ns = c.prefix, f"{c.prefix}_headline"
    with open(DATA / "headlines.toml", "rb") as fh:
        d = tomllib.load(fh)
    with open(DATA / "secessions.toml", "rb") as fh:
        released = tomllib.load(fh)["nations"]
    s, lines = d["settings"], d["headlines"]
    where = "data/headlines.toml"
    large = s["large_states"]
    for tag in large:
        if tag not in c.nations:
            c.errors.append(f"{where}: large_states names {tag}, which is not a nation")
        # A state's own tree can end its elections too. Each such line must be followed by the headline.
        for folder in ("focus", "events"):
            path = DATA / folder / f"{tag}.toml"
            text = path.read_text(encoding="utf-8") if path.exists() else ""
            if len(re.findall(r"elections_allowed = no \}", text)) != len(re.findall(rf"elections_allowed = no \}}\s+{p}_hl_takeover = yes", text)):
                c.errors.append(f"data/{folder}/{tag}.toml: ends elections without {p}_hl_takeover = yes on the next line")

    american = f"{p}_hl_is_american"

    def who(reader: str, h: dict) -> str:
        """The trigger, in the reader's scope, for each kind of reader."""
        a, b = f"event_target:{h['about']}", f"event_target:{h.get('with', '')}"
        return {
            "about": f"tag = {a}", "with": f"tag = {b}",
            "bloc": f"is_in_faction_with = {a}",
            "side_about": f"OR = {{ tag = {a} is_in_faction_with = {a} }}", "side_with": f"OR = {{ tag = {b} is_in_faction_with = {b} }}",
            "neighbor_about": f"{american} = yes is_neighbor_of = {a}", "neighbor_with": f"{american} = yes is_neighbor_of = {b}",
            "recognizes_washington": f"has_country_flag = {p}_recognises_washington",
            "ottawa": "tag = CAN", "province_of_canada": f"{p}_is_province = yes is_subject_of = CAN", "london": "tag = ENG", "tokyo": "tag = JAP",
            "american": f"{american} = yes", "world": "",
        }[reader]

    # -------------------------------------------------------------- the events ----
    ev, number = [f"add_namespace = {ns}\n"], {}
    for n, (key, h) in enumerate(lines.items(), 1):
        eid = number[key] = f"{ns}.{n}"
        c.known_events.add(eid)
        if f"GFX_news_event_{h['picture']}" not in c.refs.gfx:
            c.errors.append(f"{where}: {key}: picture GFX_news_event_{h['picture']} does not exist in the game")
        if not h["options"] or h["options"][-1][0] != "world":
            c.errors.append(f"{where}: {key}: the last option must be for the world")
        if "with" not in h and any("with" in reader for reader, _ in h["options"]):
            c.errors.append(f"{where}: {key}: an option is for `with`, which it does not have")
        if any("—" in t or "–" in t for t in (h["title"], h["desc"], *(o[1] for o in h["options"]))):
            c.errors.append(f"{where}: {key}: has a long dash")

        def fill(text: str, title: bool) -> str:
            for word in ("about", "with"):
                if word in h and title:             # headlines drop the article: "State of Ohio", not "the State of Ohio"
                    text = text.replace(f"{{{word}}}", f"[{h[word]}.GetName]")
                elif word in h:
                    text = text.replace(f"{{{word}}}", f"[{h[word]}.GetNameDef]").replace(f"{{{word.capitalize()}}}", f"[{h[word]}.GetNameDefCap]")
            return text.replace("{faction}", f"[{h['about']}.GetFactionName]")
        block = ["news_event = {", f"\tid = {eid}"]
        for part, letter in (("title", "t"), ("desc", "d")):
            text = fill(h[part], part == "title")
            if "{place}" in h["title"] + h["desc"]:      # the plain name: a new government has just changed the official one
                for tag in c.provinces if h.get("places") == "provinces" else large:
                    block.append(f"\t{part} = {{ text = {eid}.{letter}_{tag} trigger = {{ event_target:{h['about']} = {{ tag = {tag} }} }} }}")
                    c.loc.append(f' {eid}.{letter}_{tag}: "{text.replace("{place}", c.countries[tag]["name"]).replace("{CITY}", d["datelines"].get(tag, ""))}"')
                    if "{CITY}" in text and tag not in d["datelines"]:
                        c.errors.append(f"{where}: {key}: [datelines] has no city for {tag}")
            else:
                block.append(f"\t{part} = {eid}.{letter}")
                c.loc.append(f' {eid}.{letter}: "{text}"')
            if re.search(r"\{(?!place|CITY)", text):
                c.errors.append(f"{where}: {key}: unknown name in {part}")
        block += [f"\tpicture = GFX_news_event_{h['picture']}", "\tmajor = yes", "\tis_triggered_only = yes"]
        before = []
        for i, (reader, text) in enumerate(h["options"]):
            name, mine = f"{eid}.{'abcefghi'[i]}", who(reader, h)
            trigger = " ".join([mine, *(f"NOT = {{ {t} }}" if t.count("=") == 1 or t.startswith("OR =") else f"NOT = {{ AND = {{ {t} }} }}" for t in before)]).strip()
            block += ["\toption = {", f"\t\tname = {name}", f"\t\ttrigger = {{ {trigger} }}", "\t}"]
            c.loc.append(f' {name}: "{text}"')
            before.append(mine)
        ev.append("\n".join([*block, "}\n"]))

    # ------------------------------------------------------------- firing them ----
    def fire(key: str, about: str = "THIS") -> str:
        """The log line and the pop-up, in the scope of the country that fires it. `about` is a scope the log can name."""
        return f'log = "DSA-LOG [GetDateText] headline {lines[key]["kind"]} about [{about}.GetTag]" news_event = {{ id = {number[key]} }}'

    def save(key: str, part: str = "about") -> str:
        return f"save_event_target_as = {lines[key][part]}"

    def once(flag: str, body: str) -> str:
        return f"if = {{ limit = {{ NOT = {{ has_country_flag = {flag} }} }} set_country_flag = {flag} {body} }}"

    any_large = "OR = { " + " ".join(f"tag = {t}" for t in large) + " }"
    first, consent = f"{p}_hl_first_annexation", f"{p}_hl_by_consent"
    # ROOT annexes FROM, and has not been asked in.
    annexed = "\n".join([
        f"\t\t\tif = {{ limit = {{ FROM = {{ {p}_is_state_nation = yes }} NOT = {{ has_global_flag = {consent} }} }}",
        f"\t\t\t\t{save('annex_first', 'with')} FROM = {{ {save('annex_first')} }}",
        # The game's ROOT led the war, and another winner may have taken the land. Then the news names that one.
        "\t\t\t\tif = { limit = { NOT = { any_owned_state = { is_core_of = FROM } } } random_other_country = { "
        f"limit = {{ NOT = {{ tag = FROM }} any_owned_state = {{ is_core_of = FROM }} }} {save('annex_first', 'with')} "
        "log = \"DSA-LOG [GetDateText] annexation of [FROM.GetTag] taken by [THIS.GetTag]\" } }",
        f"\t\t\t\tif = {{ limit = {{ FROM = {{ tag = FED }} }} {fire('annex_washington', 'FROM')} }}",
        f"\t\t\t\telse_if = {{ limit = {{ FROM = {{ {any_large} }} }} {fire('annex_large', 'FROM')} }}",
        f"\t\t\t\telse_if = {{ limit = {{ NOT = {{ has_global_flag = {first} }} }} {fire('annex_first', 'FROM')} }}",
        f"\t\t\t\tset_global_flag = {first}", "\t\t\t}"])

    founded = f"{p}_hl_federation_told"
    fresh = "" if s["giant_after_federation"] else f"NOT = {{ has_country_flag = {founded} }} "
    rules = {k: f"{p}_hl_{k}_rule" for k in IDEOLOGY}
    takeover = []
    for k, ideology in IDEOLOGY.items():
        # The flag lapses, so that a state that has voted since can lose its elections again.
        others = " ".join(f"clr_country_flag = {f}" for x, f in rules.items() if x != k)
        takeover.append(f"\t\t\t{'else_if' if takeover else 'if'} = {{ limit = {{ has_government = {ideology} }}\n"
                        f"\t\t\t\tif = {{ limit = {{ NOT = {{ has_country_flag = {rules[k]} }} }} "
                        f"set_country_flag = {{ flag = {rules[k]} value = 1 days = {s['war_again_days']} }} {others} "
                        f"{save(f'takeover_{k}')} {fire(f'takeover_{k}')} }}\n\t\t\t}}")
    effects = {
        # Run by the country named here.
        "federation": ("the leader, as the first state enters; ROOT is that state",
                       "\t\t" + once(founded, f"{save('federation')} ROOT = {{ {save('federation', 'with')} }} {fire('federation')}")),
        "union": ("Washington", f"\t\t{save('union')} {fire('union')}"),
        "congress": ("the claimant that a Continental Congress has named the heir", f"\t\t{save('congress')} {fire('congress')}"),
        # The flag keeps the weekly check from reporting the same war again as one between blocs.
        "claim_war": ("the challenger; FROM is the rival it has gone to war with",
                      f"\t\t{save('claim_war')} set_country_flag = {p}_hl_at_war FROM = {{ {save('claim_war', 'with')} set_country_flag = {p}_hl_at_war }} {fire('claim_war')}"),
        "province": ("the province, as it leaves", "\t\t" + once(f"{p}_hl_province_told", f"{save('province')} {fire('province')}")),
        "country": ("the new country; PREV is the province that let it go",
                    f"\t\tPREV = {{ {save('country', 'with')} }} {save('country')} {fire('country')}"),
        "expulsion": ("the country that has sent its own people away", f"\t\t{save('expulsion')} {fire('expulsion')}"),
        "landing": ("the country invaded, as it calls for help (tools/front.py)",
                    f"\t\tif = {{ limit = {{ NOT = {{ has_global_flag = {p}_hl_landing_told }} }} set_global_flag = {p}_hl_landing_told {fire('landing')} }}"),
        "restored": ("the country set up again by a common front (tools/front.py)", f"\t\t{save('restored')} {fire('restored')}"),
        "columbia": ("Columbia", f"\t\t{save('columbia')} {fire('columbia')}"),
        "giant": ("the giant", f"\t\tif = {{ limit = {{ {fresh}NOT = {{ has_country_flag = {p}_hl_giant_told }} }} "
                               f"set_country_flag = {p}_hl_giant_told {save('giant')} {fire('giant')} }}"),
        "takeover": ("any state that has just lost its elections; only a large one is news",
                     f"\t\tif = {{ limit = {{ {any_large} }}\n" + "\n".join(takeover) + "\n\t\t}"),
    }
    # A bloc at war, in its leader's scope. The leader alone speaks for it, once as it goes to war, so members that join later add nothing.
    power = f"is_major = yes NOT = {{ {american} = yes }}"
    overseas = f"{power} any_enemy_country = {{ {power} }}"        # a great power in a war with another
    at_war, abroad, told, world_told = (f"{p}_hl_{x}" for x in ("at_war", "at_war_overseas", "bloc_war_told", "world_war_told"))

    def leads(members: int) -> str:
        return f"is_faction_leader = yes num_faction_members > {members - 1}"

    lead = "is_faction_leader = yes"
    effects["blocs_weekly"] = ("every state, weekly", "\n".join([
        f"\t\tif = {{ limit = {{ has_war = no has_country_flag = {at_war} }} clr_country_flag = {at_war} clr_country_flag = {abroad} }}",
        f"\t\telse_if = {{ limit = {{ has_war = yes }}",
        f"\t\t\tif = {{ limit = {{ NOT = {{ has_country_flag = {abroad} }} any_enemy_country = {{ {overseas} }} }}",
        f"\t\t\t\tset_country_flag = {abroad}",
        f"\t\t\t\tif = {{ limit = {{ {leads(s['world_members'])} NOT = {{ has_country_flag = {world_told} }} }}",
        f"\t\t\t\t\tset_country_flag = {world_told} set_country_flag = {at_war}",
        f"\t\t\t\t\t{save('world_war')} random_enemy_country = {{ limit = {{ {overseas} }} {save('world_war', 'with')} }} {fire('world_war')}",
        "\t\t\t\t}", "\t\t\t}",
        f"\t\t\tif = {{ limit = {{ NOT = {{ has_country_flag = {at_war} }} }}",
        f"\t\t\t\tset_country_flag = {at_war}",
        f"\t\t\t\tif = {{ limit = {{ {leads(s['bloc_members'])} NOT = {{ has_country_flag = {told} }} }}",
        f"\t\t\t\t\tset_country_flag = {{ flag = {told} value = 1 days = {s['war_again_days']} }} {save('bloc_war')}",
        f"\t\t\t\t\tif = {{ limit = {{ any_enemy_country = {{ {lead} }} }} random_enemy_country = {{ limit = {{ {lead} }} {save('bloc_war', 'with')} }} }}",
        f"\t\t\t\t\telse = {{ random_enemy_country = {{ {save('bloc_war', 'with')} }} }}",
        f"\t\t\t\t\t{fire('bloc_war')}", "\t\t\t\t}", "\t\t\t}", "\t\t}"]))
    eff = "\n".join(f"# {scope}\n{p}_hl_{name} = {{\n\thidden_effect = {{\n{body}\n\t}}\n}}\n" for name, (scope, body) in effects.items())
    tri = (f"{american} = {{\n\tOR = {{ {p}_is_state_nation = yes {p}_is_province = yes {p}_br_is_breakaway = yes "
           + " ".join(f"original_tag = {t}" for t in ("CAN", "MEX", *released)) + " }\n}\n")
    act = ("on_actions = {\n\ton_annex = {\n\t\teffect = {\n" + annexed + "\n\t\t}\n\t}\n"
           f"\ton_weekly = {{\n\t\teffect = {{\n\t\t\tif = {{ limit = {{ {p}_is_state_nation = yes }} {p}_hl_blocs_weekly = yes }}\n\t\t}}\n\t}}\n}}\n")
    head = "# Generated by tools/headlines.py from data/headlines.toml. Do not edit.\n\n"
    for rel, text in ((f"events/{ns}.txt", "\n".join(ev)), (f"common/scripted_effects/{p}_headlines_effects.txt", eff),
                      (f"common/scripted_triggers/{p}_headlines_triggers.txt", tri), (f"common/on_actions/{p}_headlines.txt", act)):
        c.emit(rel, head + text)
    for name, (_, body) in effects.items():
        c.check_script(body, f"tools/headlines.py {p}_hl_{name}")
    c.check_script(annexed, "tools/headlines.py on_annex")
