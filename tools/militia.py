"""Calling out the militia (docs/design/dynamics.md section 3.6), generated from data/militia.toml.

Every state nation gets a Militia decision: raise militia divisions for political power and manpower, and a year of
"Militia Under Arms". Each neighbouring state nation is told (event dsa_militia.1) and may answer in kind, which is
how one state's muster becomes an arms race. Answering does not alert further neighbours, so the chain stops there.
create_unit needs the template to exist, so a muster adds it whenever the country lacks it.
"""
from __future__ import annotations

import tomllib

import unit_names
from common import DATA

SPIRIT = "dsa_militia_under_arms_spirit"
COUNT = "dsa_militia_musters"   # musters so far, answers included; capped by len(costs) in data/militia.toml
STANDOFF = "dsa_border_standoff_spirit"


def settings() -> dict | None:
    path = DATA / "militia.toml"
    if not path.exists():
        return None
    with open(path, "rb") as fh:
        return tomllib.load(fh)["settings"]


def build(c) -> None:
    """Writes the decision, the event for the neighbors and the effect that gives a country the template. Puts the button in
    `c.feet` for the panel Affairs of State. Does nothing without data/militia.toml."""
    s = settings()
    if not s:
        return
    p = c.prefix
    ns = f"{p}_militia"
    if SPIRIT not in c.known_ideas:
        c.errors.append(f"tools/militia.py: spirit {SPIRIT} is missing from data/ideas/")

    regiments = " ".join(s["template"].split())
    # Checked by name, not by a flag set once: the AI can delete or rework a template, and create_unit then fails.
    # Priority 0 (to stop the AI training more militia) made the AI scrap the template and retrain the divisions
    # in the eighth observer run: 85 musters and answers left 18 militia divisions. So the AI may train a few
    # extra militia from it; that is the lesser problem.
    # The template is made with the state's own list of militia names (tools/unit_names.py), and the divisions are given
    # no name, so each takes the next free one: 3rd Connecticut Militia. Until 1.7.2 all of them were "State Militia".
    unit_names.template_maker(c, f"{p}_make_militia_template", s["template_name"], regiments, unit_names.militia_group)
    make_template = f"{p}_make_militia_template = yes"

    def raise_units(n: int) -> str:
        unit = (f'division = "division_template = \\"{s["template_name"]}\\" '
                f'start_experience_factor = {s["experience"]} start_equipment_factor = {s["equipment"]}"')
        # create_unit only works from a state scope (the documentation says any scope; the game logs "invalid
        # scope state" otherwise), with the country as PREV, as the base game's own uses do.
        spawn = ("capital_scope = { if = { limit = { is_controlled_by = PREV } "
                 + " ".join([f"create_unit = {{ {unit} owner = PREV }}"] * n) + " } }")
        return " ".join([make_template, spawn]
                        + [f"add_to_variable = {{ var = {COUNT} value = 1 }}",
                           f"add_manpower = -{s['manpower'] * n}",
                           f"add_timed_idea = {{ idea = {SPIRIT} days = {s['spirit_days']} }}"])

    cat = f"{p}_militia_category"
    c.emit(f"common/decisions/categories/{p}_militia.txt",
           f"{cat} = {{\n\ticon = GFX_decision_category_generic_fortification\n\tallowed = {{ {p}_is_state_nation = yes }}\n\tvisible = {{ is_ai = yes }}\n}}\n")       # people have the panel
    c.loc += [f' {cat}: "Militia"',
              f' {cat}_desc: "The Guard alone cannot hold the borders. Every state can call out its militia, and every neighbor will see it."']

    # One decision per muster, so each can cost more than the last (a decision's cost is a fixed number). In the
    # fourth observer run a yearly muster with no cap reached 153 militia divisions by mid-1938, eight in one state.
    costs = s["costs"]
    blocks, tiers = [f"{cat} = {{"], []
    for k, cost in enumerate(costs):
        dec = f"{p}_call_out_the_militia" + (f"_{k + 1}" if k else "")
        blocks += [
            f"\t{dec} = {{", "\t\ticon = generic_military",
            f"\t\tvisible = {{ " + (f"check_variable = {{ {COUNT} = {k} }}" if k else
                                     f"NOT = {{ check_variable = {{ {COUNT} > 0 }} }}") + " }",
            f"\t\tavailable = {{ NOT = {{ has_idea = {SPIRIT} }} has_manpower > {s['manpower'] * s['divisions'] - 1} }}",
            f"\t\tcost = {cost}", "\t\tfire_only_once = no",
            "\t\tcomplete_effect = {",
            f'\t\t\tlog = "DSA-LOG [GetDateText] militia muster {k + 1} by [ROOT.GetTag]"',
            f"\t\t\t{raise_units(s['divisions'])}",
            f"\t\t\tevery_neighbor_country = {{ limit = {{ {p}_is_state_nation = yes }} country_event = {{ id = {ns}.1 days = 1 }} }}",
            "\t\t}",
            # The AI musters only when threatened: in a standoff, at war, or next to a state that has mustered.
            "\t\tai_will_do = {", "\t\t\tbase = 0",
            f"\t\t\tmodifier = {{ add = 8 has_idea = {STANDOFF} }}",
            "\t\t\tmodifier = { add = 5 has_war = yes }",
            f"\t\t\tmodifier = {{ add = 3 any_neighbor_country = {{ has_idea = {SPIRIT} }} }}",
            "\t\t\tmodifier = { factor = 0.5 has_stability < 0.4 }", "\t\t}", "\t}"]
        tiers.append((f"check_variable = {{ {COUNT} = {k} }}" if k else f"NOT = {{ check_variable = {{ {COUNT} > 0 }} }}", cost,
                      [x.strip() for x in blocks[blocks.index("\t\tcomplete_effect = {", blocks.index(f"\t{dec} = {{")) + 1:blocks.index("\t\t}", blocks.index(f"\t{dec} = {{"))]]))
        nth = ["", "Again", "a Third Time"][k] if k < 3 else f"({k + 1})"
        c.loc += [f' {dec}: "Call Out the Militia{(" " + nth) if nth else ""}"',
                  f' {dec}_desc: "Raise {s["divisions"]} militia divisions from the unemployed and the county rifle clubs. '
                  f'Every neighboring state will hear of it and may answer in kind. A state can call out its militia '
                  f'{len(costs)} times in all, counting answers to its neighbors, and each time costs more."']
    blocks.append("}")
    men = s["manpower"] * s["divisions"]
    c.feet["militia"] = {"row": "guard", "slot": 2, "running": f"has_idea = {SPIRIT}", "wait": s["spirit_days"], "title": "Call Out the Militia", "tiers": tiers, "spirit": SPIRIT,
                         "free": f"NOT = {{ has_idea = {SPIRIT} }} has_manpower > {men - 1} NOT = {{ check_variable = {{ {COUNT} > {len(costs) - 1} }} }}",
                         "over": f"check_variable = {{ {COUNT} > {len(costs) - 1} }}",
                         "desc": "The unemployed and the county rifle clubs, handed rifles and marched to the county seats. Every neighboring state will hear of it and may answer in kind.",
                         "result": f"Raises §Y{s['divisions']}§! militia divisions at our capital, and takes §Y{men:,}§! men.\\n{len(costs)} times in all, counting answers to our neighbors. Each costs more.",
                         "locks": [(f"check_variable = {{ {COUNT} > {len(costs) - 1} }}", "§RThe militia has been called out too often to come again.§!"), (f"NOT = {{ has_manpower > {men - 1} }}", f"§RWe need {men:,} men.§!")]}
    text = "\n".join(blocks)
    c.emit(f"common/decisions/{p}_militia.txt", text + "\n")
    c.check_script(text, "tools/militia.py decisions")

    ev = "\n".join([
        f"add_namespace = {ns}\n", "country_event = {", f"\tid = {ns}.1", f"\ttitle = {ns}.1.t", f"\tdesc = {ns}.1.d",
        "\tpicture = GFX_report_event_generic_military_parade", "\tis_triggered_only = yes",
        "\toption = {", f"\t\tname = {ns}.1.a",
        "\t\tai_chance = { base = 25 modifier = { factor = 3 strength_ratio = { tag = FROM ratio < 0.8 } } "
        f"modifier = {{ factor = 3 has_idea = {STANDOFF} }} modifier = {{ factor = 0 has_idea = {SPIRIT} }} "
        f"modifier = {{ factor = 0 has_manpower < {s['manpower'] * s['answer_divisions']} }} }}",
        f"\t\ttrigger = {{ NOT = {{ has_idea = {SPIRIT} }} NOT = {{ check_variable = {{ {COUNT} > {len(costs) - 1} }} }} }}",
        # Checked again here: several neighbours can muster on one day, and the option's trigger is read when the
        # events arrive, before any answer has added the spirit.
        f"\t\tif = {{ limit = {{ NOT = {{ has_idea = {SPIRIT} }} NOT = {{ check_variable = {{ {COUNT} > {len(costs) - 1} }} }} }} "
        f'log = "DSA-LOG [GetDateText] militia answer to [FROM.GetTag] by [ROOT.GetTag]" '
        f"{raise_units(s['answer_divisions'])} }}", "\t}",
        "\toption = {", f"\t\tname = {ns}.1.b", "\t\tai_chance = { base = 35 }", "\t\tadd_war_support = 0.02", "\t}",
        "\toption = {", f"\t\tname = {ns}.1.c", "\t\tai_chance = { base = 40 }", "\t\tadd_stability = 0.01", "\t}",
        "}\n"])
    c.emit(f"events/{ns}.txt", ev)
    c.check_script(ev, "tools/militia.py events")
    c.known_events.add(f"{ns}.1")
    c.loc += [f' {ns}.1.t: "[From.GetNameDefCap] Calls Out Its Militia"',
              f' {ns}.1.d: "[From.GetNameDefCap] has called out its militia. Men with rifles are drilling on the courthouse lawns a day\'s march from our border, and our own people are asking what we mean to do about it."',
              f' {ns}.1.a: "Answer in kind."',
              f' {ns}.1.b: "Protest, loudly."',
              f' {ns}.1.c: "Keep calm. It is their business."']
