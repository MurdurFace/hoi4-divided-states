"""Decisions any state can take for itself, generated from data/capitol.toml: Raise a Regiment (political power and
manpower for a Guard unit), Call for Volunteers (manpower by population, for war support), Address the Legislature
(political power, for stability) and Call in Favors (political power, for the ruling party's popularity). People have them as
buttons in the panel Affairs of State (tools/own_feet.py). They came from the first players: small states had nothing to spend and few units.
"""
from __future__ import annotations

import tomllib

import unit_names
from common import DATA, IDEOLOGIES

STANDOFF = "dsa_border_standoff_spirit"


def build(c) -> None:
    """Writes the decisions, which only the AI sees, and describes the same four in `c.feet` for the panel Affairs of State.
    Checks that the regiment's template is in data/guard.toml."""
    with open(DATA / "capitol.toml", "rb") as fh:
        d = tomllib.load(fh)
    with open(DATA / "guard.toml", "rb") as fh:
        templates = tomllib.load(fh)["templates"]
    p, cat = c.prefix, f"{c.prefix}_capitol_category"
    r, v, g, f = d["raise_regiment"], d["volunteers"], d["legislature"], d["favors"]
    if r["template_name"] not in templates:
        c.errors.append(f"data/capitol.toml: template '{r['template_name']}' is not in data/guard.toml")
        return

    def waits(flag: str, days: int) -> str:
        return f"set_country_flag = {{ flag = {flag} days = {days} value = 1 }}"

    out = [f"{cat} = {{"]

    def block(name: str) -> list[str]:
        """The complete_effect of a decision, for its button in the panel (tools/own_feet.py)."""
        first = out.index("\t\tcomplete_effect = {", out.index(f"\t{name} = {{")) + 1
        return [x.strip() for x in out[first:out.index("\t\t}", first)]]
    # --- Raise a Regiment: one decision per price, of which a state sees one. create_unit needs a state scope and an
    # existing template, as in tools/militia.py. It is given no name, so it takes the next free one from the state's list.
    raised = f"{p}_regiment_raised"
    t = r["template_name"]
    lists = unit_names.load()
    unit_names.template_maker(c, f"{p}_make_regiment_template", t, f'regiments = {{ {templates[t]["regiments"]} }}', lambda tag: unit_names.infantry_group(lists, tag))
    unit = (f'"division_template = \\"{t}\\" start_experience_factor = {r["experience"]} '
            f'start_equipment_factor = {r["equipment"]}"')
    listed = "OR = { " + " ".join(f"original_tag = {tag}" for tag in lists["units"] if tag in c.nations) + " }"
    named = unit.replace('"', f'"name = \\"{t}\\" ', 1)         # the states without a list
    low, tiers = 0, []
    for k, tier in enumerate(r["tiers"], 1):
        size = [f"num_divisions < {tier['below']}"] + ([f"num_divisions > {low - 1}"] if low else [])
        dec = f"{p}_raise_a_regiment_{k}"
        out += [f"\t{dec} = {{", "\t\ticon = generic_military", f"\t\tvisible = {{ {' '.join(size)} }}",
                f"\t\tavailable = {{ has_manpower > {r['manpower'] - 1} NOT = {{ has_country_flag = {raised} }} "
                "capital_scope = { is_controlled_by = PREV } }",
                f"\t\tcost = {tier['cost']}", "\t\tfire_only_once = no", "\t\tcomplete_effect = {",
                f'\t\t\tlog = "DSA-LOG [GetDateText] regiment raised by [ROOT.GetTag]"',
                f"\t\t\t{p}_make_regiment_template = yes",
                f"\t\t\tif = {{ limit = {{ {listed} }} capital_scope = {{ create_unit = {{ division = {unit} owner = PREV }} }} }} "
                f"else = {{ capital_scope = {{ create_unit = {{ division = {named} owner = PREV }} }} }}",
                f"\t\t\tadd_manpower = -{r['manpower']}",
                f"\t\t\thidden_effect = {{ if = {{ limit = {{ is_ai = yes }} {waits(raised, r['ai_cooldown'])} }} "
                f"else = {{ {waits(raised, r['cooldown'])} }} }}", "\t\t}",
                "\t\tai_will_do = {", "\t\t\tbase = 0", "\t\t\tmodifier = { add = 6 has_war = yes }",
                f"\t\t\tmodifier = {{ add = 4 has_idea = {STANDOFF} }}",
                f"\t\t\tmodifier = {{ factor = 0 num_divisions > {r['ai_army_max'] - 1} }}", "\t\t}", "\t}"]
        tiers.append((" ".join(size), tier["cost"], block(dec)))
        c.loc += [f' {dec}: "Raise a Regiment"',
                  f' {dec}_desc: "Enroll a regiment of the state\'s own: officers from the old Guard, men from the relief rolls, '
                  f'and about half the rifles they need. It reports for duty at once.\\n\\nTakes {r["manpower"]:,} men. '
                  f'Available every {r["cooldown"]} days, and dearer as the army grows."']
        low = tier["below"]

    c.feet["regiment"] = {"row": "guard", "slot": 1, "free": f"has_manpower > {r['manpower'] - 1} NOT = {{ has_country_flag = {raised} }} capital_scope = {{ is_controlled_by = PREV }}",
                          "cooling": f"has_country_flag = {raised}", "wait": r["cooldown"], "title": "Raise a Regiment", "tiers": tiers,
                          "desc": "Officers from the old Guard, men from the relief rolls, and about half the rifles they need. It reports for duty at once.",
                          "result": f"Raises one §YGuard Rifle Regiment§! at our capital, and takes §Y{r['manpower']:,}§! men.\\nDearer as the army grows.",
                          "locks": [(f"NOT = {{ has_manpower > {r['manpower'] - 1} }}", f"§RWe need {r['manpower']:,} men.§!"), ("NOT = { capital_scope = { is_controlled_by = PREV } }", "§RWe do not hold our capital.§!")]}
    # --- Call for Volunteers. The population is counted in thousands in a temporary variable.
    called, men = f"{p}_volunteers_called", f"{p}_volunteers"
    dec = f"{p}_call_for_volunteers"
    out += [f"\t{dec} = {{", "\t\ticon = generic_political_rally",
            f"\t\tavailable = {{ has_war_support > {v['war_support_floor']} NOT = {{ has_country_flag = {called} }} }}",
            f"\t\tcost = {v['cost']}", "\t\tfire_only_once = no", "\t\tcomplete_effect = {",
            f"\t\t\tadd_war_support = -{v['war_support']}",
            f"\t\t\tcustom_effect_tooltip = {dec}_tt", "\t\t\thidden_effect = {",
            f"\t\t\t\tset_temp_variable = {{ {men} = 0 }}",
            f"\t\t\t\tevery_owned_state = {{ add_to_temp_variable = {{ {men} = state_population_k }} }}",
            f"\t\t\t\tmultiply_temp_variable = {{ {men} = {v['per_thousand']} }}",
            f"\t\t\t\tclamp_temp_variable = {{ var = {men} min = {v['minimum']} max = {v['maximum']} }}",
            f"\t\t\t\tadd_manpower = {men}",
            f'\t\t\t\tlog = "DSA-LOG [GetDateText] volunteers called by [ROOT.GetTag]: [?{men}]"',
            f"\t\t\t\t{waits(called, v['cooldown'])}", "\t\t\t}", "\t\t}",
            "\t\tai_will_do = {", "\t\t\tbase = 0",
            f"\t\t\tmodifier = {{ add = 6 has_war = yes has_manpower < {r['manpower']} }}", "\t\t}", "\t}"]
    c.loc += [f' {dec}: "Call for Volunteers"',
              f' {dec}_desc: "Recruiting tables on the courthouse steps, a band, and three meals a day for anyone who signs. It '
              f'works, once in a while. Each call leaves fewer people who want to hear the next one."',
              f' {dec}_tt: "Gains §Y{v["per_thousand"]}§! men for every thousand people in the states we own: at least '
              f'§G{v["minimum"]:,}§! and at most §G{v["maximum"]:,}§!.\\nAvailable again in {v["cooldown"]} days."']

    c.feet["volunteers"] = {"row": "guard", "slot": 0, "free": f"has_war_support > {v['war_support_floor']} NOT = {{ has_country_flag = {called} }}",
                            "cooling": f"has_country_flag = {called}", "wait": v["cooldown"], "title": "Call for Volunteers", "tiers": [("", v["cost"], block(dec))],
                            "desc": "Recruiting tables on the courthouse steps, a band, and three meals a day for anyone who signs.",
                            "result": f"Gains §Y{v['per_thousand']}§! men for every thousand people in the states we own: at least §G{v['minimum']:,}§! and at most §G{v['maximum']:,}§!.\\nWar support: §R-{v['war_support'] * 100:g}%§!",
                            "locks": [(f"NOT = {{ has_war_support > {v['war_support_floor']} }}", f"§RWar support is not above {v['war_support_floor']:.0%}.§!")]}
    # --- Address the Legislature.
    spoke = f"{p}_legislature_addressed"
    dec = f"{p}_address_the_legislature"
    out += [f"\t{dec} = {{", "\t\ticon = generic_political_address",
            f"\t\tavailable = {{ has_stability > {g['stability_floor']} NOT = {{ has_country_flag = {spoke} }} }}",
            "\t\tcost = 0", "\t\tfire_only_once = no", "\t\tcomplete_effect = {",
            f"\t\t\tadd_political_power = {g['political_power']}", f"\t\t\tadd_stability = -{g['stability']}",
            f"\t\t\thidden_effect = {{ {waits(spoke, g['cooldown'])} "
            f'log = "DSA-LOG [GetDateText] legislature addressed by [ROOT.GetTag]" }}', "\t\t}",
            "\t\tai_will_do = {", "\t\t\tbase = 0",
            f"\t\t\tmodifier = {{ add = 3 date > {d['ai_from']} NOT = {{ has_political_power > {g['ai_power_below']} }} has_stability > {g['ai_stability']} }}",
            "\t\t}", "\t}"]
    c.loc += [f' {dec}: "Address the Legislature"',
              f' {dec}_desc: "Go down to the chamber, ask for the votes, and promise what it takes. The bills will pass. The '
              f'counties that paid for them will remember.\\n\\nAvailable every {g["cooldown"]} days."',
              f' {cat}: "At the Capitol"',
              f' {cat}_desc: "What the state can still do for itself, with its own men and its own votes."']

    c.feet["legislature"] = {"row": "capitol", "slot": 0, "free": f"has_stability > {g['stability_floor']} NOT = {{ has_country_flag = {spoke} }}", "gain": g["political_power"],
                             "cooling": f"has_country_flag = {spoke}", "wait": g["cooldown"], "title": "Address the Legislature", "tiers": [("", 0, block(dec))],
                             "desc": "Go down to the chamber, ask for the votes, and promise what it takes. The bills will pass. The counties that paid for them will remember.",
                             "result": f"Political power: §G+{g['political_power']}§!\\nStability: §R-{g['stability'] * 100:g}%§!",
                             "locks": [(f"NOT = {{ has_stability > {g['stability_floor']} }}", f"§RStability is not above {g['stability_floor']:.0%}.§!")]}
    # --- Call in Favors. In add_popularity, ROOT stands for the ideology that governs ROOT.
    def ruling(share: float) -> str:
        return "OR = { " + " ".join(f"AND = {{ has_government = {i} {i} > {share} }}" for i in IDEOLOGIES) + " }"

    owed = f"{p}_favors_called"
    dec = f"{p}_call_in_favors"
    out += [f"\t{dec} = {{", "\t\ticon = generic_political_discourse",
            f"\t\tavailable = {{ custom_trigger_tooltip = {{ tooltip = {dec}_tt {ruling(f['popularity_floor'])} }} NOT = {{ has_country_flag = {owed} }} }}",
            "\t\tcost = 0", "\t\tfire_only_once = no", "\t\tcomplete_effect = {",
            f"\t\t\tadd_political_power = {f['political_power']}",
            f"\t\t\tadd_popularity = {{ ideology = ROOT popularity = -{f['popularity']} }}",
            f"\t\t\thidden_effect = {{ {waits(owed, f['cooldown'])} "
            f'log = "DSA-LOG [GetDateText] favors called in by [ROOT.GetTag]" }}', "\t\t}",
            "\t\tai_will_do = {", "\t\t\tbase = 0",
            f"\t\t\tmodifier = {{ add = 3 date > {d['ai_from']} NOT = {{ has_political_power > {f['ai_power_below']} }} {ruling(f['ai_popularity'])} }}",
            "\t\t}", "\t}"]
    c.loc += [f' {dec}: "Call in Favors"',
              f' {dec}_desc: "Every appointment, road contract and pardon was a favor, and the clerks kept a list. Collect on it. '
              f'The bosses will pay up, and the voters will notice who came to dinner.\\n\\nAvailable every {f["cooldown"]} days."',
              f' {dec}_tt: "The ruling party has more than §Y{f["popularity_floor"]:.0%}§! popularity"']
    out.append("}")
    c.feet["favors"] = {"row": "capitol", "slot": 1, "free": f"{ruling(f['popularity_floor'])} NOT = {{ has_country_flag = {owed} }}", "gain": f["political_power"],
                        "cooling": f"has_country_flag = {owed}", "wait": f["cooldown"], "title": "Call in Favors", "tiers": [("", 0, block(dec))],
                        "desc": "Every appointment, road contract and pardon was a favor, and the clerks kept a list. The bosses will pay up, and the voters will notice who came to dinner.",
                        "result": f"Political power: §G+{f['political_power']}§!\\nPopularity of the ruling party: §R-{f['popularity'] * 100:g}%§!",
                        "locks": [(f"NOT = {{ {ruling(f['popularity_floor'])} }}", f"§RThe ruling party does not have more than {f['popularity_floor']:.0%} popularity.§!")]}
    c.emit(f"common/decisions/categories/{p}_capitol.txt",
           f"{cat} = {{\n\ticon = GFX_decision_category_generic_political_actions\n\tallowed = {{ {p}_is_state_nation = yes }}\n\tvisible = {{ is_ai = yes }}\n}}\n")       # people have the panel
    text = "\n".join(out)
    c.emit(f"common/decisions/{p}_capitol.txt", text + "\n")
    c.check_script(text, "tools/capitol.py")
