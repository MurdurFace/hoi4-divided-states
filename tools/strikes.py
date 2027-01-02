"""General strikes and workers' councils: the left's own road to power (docs/design/movements.md, "The left's road to
power"), generated from data/strikes.toml.

A state with a recorded general or city-wide strike can strike when its labour movements are strong, its stability
low and the slump still on. The government arbitrates, sends in the Guard or stands aside; a strike it can neither
settle nor break becomes the councils, and then it hands over, falls (an early election) or tries to crush them.

Writes events/dsa_strike.txt and common/on_actions/dsa_strikes.txt. Spirits are in data/ideas/strikes.toml.
"""
from __future__ import annotations

import tomllib

from common import DATA, ROOT

IDEOLOGIES = ["democratic", "neutrality", "fascism", "communism"]
STRIKE, DUAL, COUNCILS = "dsa_general_strike_spirit", "dsa_dual_power_spirit", "dsa_council_government_spirit"
EMERGENCY_SPIRITS = ["dsa_martial_law_spirit", "dsa_rule_by_decree_spirit", "dsa_suspended_constitution_spirit"]


def build(c) -> None:
    """Checks that each state's strike names a dossier that exists, then writes the strike's events and the monthly chance of
    one. Does nothing without data/strikes.toml."""
    path = DATA / "strikes.toml"
    if not path.exists():
        return
    with open(path, "rb") as fh:
        data = tomllib.load(fh)
    s, strikes = data["settings"], data.get("strikes", {})
    p = c.prefix
    ns = f"{p}_strike"
    research = ROOT / "docs" / "research" / "us"

    # --------------------------------------------------------------- checks ----
    for tag, k in strikes.items():
        if tag not in c.nations:
            c.errors.append(f"data/strikes.toml: {tag} is not a generated nation")
        for key in ("place", "strikers", "precedent", "sources"):
            if not k.get(key):
                c.errors.append(f"data/strikes.toml: {tag} has no {key}")
        src = k.get("sources", "")
        dossier = src[1:4] if src.startswith("[") else ""
        if not (research / f"{dossier}.md").exists():
            c.errors.append(f"data/strikes.toml: {tag} cites missing dossier {dossier or src}")
    for idea in (STRIKE, DUAL, COUNCILS, *EMERGENCY_SPIRITS):
        if idea not in c.known_ideas:
            c.errors.append(f"tools/strikes.py: spirit {idea} is missing from data/ideas/")
    for pic in ("GFX_report_event_generic_strike", "GFX_report_event_generic_riot"):
        if c.refs.gfx and pic not in c.refs.gfx:
            c.errors.append(f"tools/strikes.py: event picture {pic} does not exist in the game")
    if c.errors or not strikes:
        return

    def log(what: str) -> str:
        return f'log = "DSA-LOG [GetDateText] {what}"'

    def mv(mid: str) -> str:
        return f"{p}_mv_{mid}"

    def move(mid: str, amount: int) -> str:
        op = "add_to_variable" if amount > 0 else "subtract_from_variable"
        return f"{op} = {{ var = {mv(mid)} value = {abs(amount)} }} clamp_variable = {{ var = {mv(mid)} min = 0 max = 100 }}"

    def drop(*ideas: str) -> str:
        return " ".join(f"if = {{ limit = {{ has_idea = {i} }} remove_ideas = {i} }}" for i in ideas)

    end = drop(STRIKE, DUAL)
    emergency = f"check_variable = {{ {p}_emergency > 0 }}"
    councils = f"country_event = {{ id = {ns}.2 days = 7 }}"
    # Councils take power: options 2.a, 2.c on failure, and the fall-back when nothing else applies.
    take = (f"{end} if = {{ limit = {{ communism < 0.3 }} add_popularity = {{ ideology = communism popularity = 0.3 }} }} "
            f"set_politics = {{ ruling_party = communism elections_allowed = no }} "
            f"add_timed_idea = {{ idea = {COUNCILS} days = 730 }} {move('communist_left', 10)} "
            f"{p}_movements_update_drift = yes dsa_agenda_after_seizure = yes "
            f"every_neighbor_country = {{ limit = {{ {p}_is_state_nation = yes "
            f"check_variable = {{ {mv('industrial_unions')} > {s['spread_unions'] - 1} }} }} "
            f"{move('communist_left', s['spread_amount'])} }} "
            f"{log('strike councils take power in [ROOT.GetTag]')}")
    # The government falls: emergency rule ends, elections are restored, and an election follows.
    keep = " ".join(f"if = {{ limit = {{ has_government = {i} }} set_politics = {{ ruling_party = {i} elections_allowed = yes }} }}"
                    for i in IDEOLOGIES if i != "communism")
    fall = (f"{end} {drop(*EMERGENCY_SPIRITS)} set_variable = {{ var = {p}_emergency value = 0 }} "
            f"if = {{ limit = {{ has_elections = no }} {keep} }} "
            "add_popularity = { ideology = communism popularity = 0.10 } add_popularity = { ideology = democratic popularity = 0.05 } "
            f"{move('industrial_unions', 5)} {p}_movements_update_drift = yes "
            f"country_event = {{ id = {p}_politics.5 days = {s['election_days']} }} "
            f"{log('strike government falls in [ROOT.GetTag]')}")
    settle = (f"{end} {move('industrial_unions', 10)} {move('communist_left', -10)} {move('business_federation', -10)} "
              f"add_popularity = {{ ideology = democratic popularity = 0.03 }} {p}_movements_update_drift = yes")

    loc = c.loc
    descs = "\n".join(f"\tdesc = {{ text = {ns}.1.d_{tag} trigger = {{ tag = {tag} }} }}" for tag in strikes)
    ev = [f"add_namespace = {ns}\n"]

    # .1 the strike begins
    ev.append("\n".join([
        "country_event = {", f"\tid = {ns}.1", f"\ttitle = {ns}.1.t", descs,
        "\tpicture = GFX_report_event_generic_strike", "\tis_triggered_only = yes",
        f"\timmediate = {{ add_timed_idea = {{ idea = {STRIKE} days = {s['spirit_days']} }} "
        f"set_country_flag = {{ flag = {p}_strike_cooldown value = 1 days = {s['strike_cooldown_days']} }} "
        f"{log('strike begins in [ROOT.GetTag]')} }}",
        "\toption = {", f"\t\tname = {ns}.1.a", f"\t\ttrigger = {{ has_political_power > {s['arbitrate_cost'] - 1} }}",
        "\t\tai_chance = { base = 40 modifier = { factor = 1.5 has_government = democratic } modifier = { factor = 0.25 has_government = fascism } }",
        f"\t\tadd_political_power = -{s['arbitrate_cost']}", f"\t\t{settle}",
        f"\t\t{log('strike arbitrated in [ROOT.GetTag]')}", "\t}",
        "\toption = {", f"\t\tname = {ns}.1.b",
        "\t\tai_chance = { base = 40 modifier = { factor = 1.5 has_government = neutrality } modifier = { factor = 2 has_government = fascism } }",
        "\t\tadd_stability = -0.05",
        "\t\trandom_list = {",
        f"\t\t\t{s['guard_base']} = {{ modifier = {{ add = 15 has_stability > 0.5 }} modifier = {{ add = 10 {emergency} }} "
        f"modifier = {{ add = -15 check_variable = {{ {mv('industrial_unions')} > 49 }} }} "
        f"{end} {move('communist_left', -20)} {move('industrial_unions', -15)} "
        f"add_popularity = {{ ideology = democratic popularity = -0.03 }} {p}_movements_update_drift = yes "
        f"{log('strike broken by the Guard in [ROOT.GetTag]')} }}",
        f"\t\t\t{100 - s['guard_base']} = {{ {log('strike Guard fails in [ROOT.GetTag]')} {councils} }}",
        "\t\t}", "\t}",
        "\toption = {", f"\t\tname = {ns}.1.c", "\t\tai_chance = { base = 20 }",
        f"\t\tcountry_event = {{ id = {ns}.3 days = {s['stand_aside_days']} }}",
        f"\t\t{log('strike left alone in [ROOT.GetTag]')}", "\t}",
        "}\n"]))
    loc += [f' {ns}.1.t: "General Strike in [ROOT.GetNameDef]"',
            f' {ns}.1.a: "Arbitrate. Give them the union and the rise."',
            f' {ns}.1.b: "Send in the Guard."',
            f' {ns}.1.c: "Stand aside. Let it burn itself out."']
    for tag, k in strikes.items():
        loc.append(f' {ns}.1.d_{tag}: "It began with {k["strikers"]} in {k["place"]}, and a shooting on the picket line. '
                   f'Now the docks, the trucks and the mills have stopped together, and the strike committee decides what moves. '
                   f'{k["precedent"]} The employers want the Guard; the committee wants recognition; the city waits."')

    # .2 the councils
    ev.append("\n".join([
        "country_event = {", f"\tid = {ns}.2", f"\ttitle = {ns}.2.t", f"\tdesc = {ns}.2.d",
        "\tpicture = GFX_report_event_generic_riot", "\tis_triggered_only = yes",
        f"\ttrigger = {{ NOT = {{ has_government = communism }} }}",
        f"\timmediate = {{ {drop(STRIKE)} add_timed_idea = {{ idea = {DUAL} days = {s['spirit_days']} }} "
        f"{log('strike councils formed in [ROOT.GetTag]')} }}",
        "\toption = {", f"\t\tname = {ns}.2.a", "\t\tai_chance = { base = 10 }", f"\t\tadd_stability = -0.05", f"\t\t{take}", "\t}",
        "\toption = {", f"\t\tname = {ns}.2.b", "\t\tai_chance = { base = 40 modifier = { factor = 0.25 has_government = fascism } }",
        f"\t\t{fall}", "\t}",
        "\toption = {", f"\t\tname = {ns}.2.c", "\t\tai_chance = { base = 50 modifier = { factor = 1.5 has_government = fascism } }",
        "\t\trandom_list = {",
        f"\t\t\t{s['crush_base']} = {{ modifier = {{ add = 15 has_stability > 0.4 }} modifier = {{ add = 10 {emergency} }} "
        f"modifier = {{ add = -15 check_variable = {{ {mv('communist_left')} > 49 }} }} "
        f"{end} {move('communist_left', -30)} {move('industrial_unions', -20)} add_stability = -0.15 add_war_support = 0.03 "
        f"{p}_movements_update_drift = yes {log('strike councils crushed in [ROOT.GetTag]')} }}",
        f"\t\t\t{100 - s['crush_base']} = {{ add_stability = -0.10 {take} }}",
        "\t\t}", "\t}",
        "}\n"]))
    loc += [f' {ns}.2.t: "The Councils"',
            f' {ns}.2.d: "The strike committee no longer asks the statehouse for anything. It issues permits for milk and coal, '
            f'runs a commissary for the strikers\' families and keeps order with its own pickets, as Seattle\'s did in 1919. '
            f'Delegates from the shops and the docks now sit as a council and call themselves the only government the workers '
            f'recognize. Some of the Guard have gone over; most are waiting."',
            f' {ns}.2.a: "Hand the state to the councils."',
            f' {ns}.2.b: "Resign, and let the voters decide."',
            f' {ns}.2.c: "Crush the councils, whatever it costs."']

    # .3 a strike left alone
    ev.append("\n".join([
        "country_event = {", f"\tid = {ns}.3", f"\ttitle = {ns}.3.t", f"\tdesc = {ns}.3.d",
        "\tpicture = GFX_report_event_generic_strike", "\tis_triggered_only = yes",
        f"\ttrigger = {{ has_idea = {STRIKE} }}",
        "\toption = {", f"\t\tname = {ns}.3.a", f"\t\ttrigger = {{ has_political_power > {s['settle_cost'] - 1} }}",
        "\t\tai_chance = { base = 60 }", f"\t\tadd_political_power = -{s['settle_cost']}", f"\t\t{settle}",
        f"\t\t{log('strike settled in [ROOT.GetTag]')}", "\t}",
        "\toption = {", f"\t\tname = {ns}.3.b", "\t\tai_chance = { base = 40 }",
        "\t\trandom_list = {",
        f"\t\t\t50 = {{ {end} {move('communist_left', -10)} {move('industrial_unions', -10)} {p}_movements_update_drift = yes "
        f"{log('strike collapses in [ROOT.GetTag]')} }}",
        f"\t\t\t50 = {{ if = {{ limit = {{ check_variable = {{ {mv('communist_left')} > 24 }} }} {councils} }} "
        f"else = {{ {end} {move('communist_left', -10)} {move('industrial_unions', -10)} {p}_movements_update_drift = yes "
        f"{log('strike collapses in [ROOT.GetTag]')} }} }}",
        "\t\t}", "\t}",
        "}\n"]))
    loc += [f' {ns}.3.t: "The Strike Holds"',
            f' {ns}.3.d: "A month on, the strike has neither won nor broken. The strikers\' families are hungry and the employers\' '
            f'patience is gone, but the committee still decides what moves in the city. Settling now would cost less than it would have; '
            f'holding out may end it, or may turn the committee into something worse."',
            f' {ns}.3.a: "Settle while we still can."',
            f' {ns}.3.b: "Hold out."']

    text = "\n".join(ev)
    c.emit(f"events/{ns}.txt", text)
    c.check_script(text, "tools/strikes.py events")
    c.known_events.update(f"{ns}.{n}" for n in (1, 2, 3))

    # ----------------------------------------------------------- on_actions ----
    where = " ".join(f"tag = {t}" for t in strikes)
    fire = f"country_event = {{ id = {ns}.1 }}"
    monthly = (
        f"\t\t\tif = {{\n\t\t\t\tlimit = {{ OR = {{ {where} }} date > {s['strikes_from']} NOT = {{ has_government = communism }} "
        f"NOT = {{ has_country_flag = {p}_strike_cooldown }} has_stability < {s['strike_stability']} "
        f"OR = {{ has_idea = {p}_great_collapse_spirit has_idea = {p}_collapse_easing_spirit }} }}\n"
        f"\t\t\t\tset_temp_variable = {{ var = {p}_labour value = {mv('industrial_unions')} }}\n"
        f"\t\t\t\tadd_to_temp_variable = {{ var = {p}_labour value = {mv('communist_left')} }}\n"
        f"\t\t\t\tif = {{\n\t\t\t\t\tlimit = {{ check_variable = {{ {p}_labour > {s['labour_threshold'] - 1} }} }}\n"
        f"\t\t\t\t\tif = {{ limit = {{ {emergency} }} random = {{ chance = {2 * s['strike_chance']} {fire} }} }}\n"
        f"\t\t\t\t\telse = {{ random = {{ chance = {s['strike_chance']} {fire} }} }}\n"
        "\t\t\t\t}\n\t\t\t}")
    c.check_script(monthly, "tools/strikes.py on_actions")
    c.emit(f"common/on_actions/{p}_strikes.txt",
           "on_actions = {\n\ton_monthly = {\n\t\teffect = {\n" + monthly + "\n\t\t}\n\t}\n}\n")
