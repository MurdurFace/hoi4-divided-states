"""Shared Guard divisions (docs/design/dynamics.md section 3.5), generated from data/shared_divisions.toml.

Each division several states shared in 1936 becomes a prize with three settlements, all decisions for its members:
claim it (the headquarters state only: it takes the staff and the name, and every other member gets a grievance),
a joint command (only while every living member is in one bloc; it lapses monthly if one leaves), or split it (each
keeps its own units and the question is closed). Every settlement tells the other members by event.
"""
from __future__ import annotations

import tomllib

from common import DATA, ROOT

HQ, JOINT, GRIEVANCE = "dsa_division_hq_spirit", "dsa_joint_command_spirit", "dsa_division_grievance_spirit"


def build(c) -> None:
    """Writes the decisions for the three settlements, the events that tell the other members, and the monthly check on joint
    commands."""
    path = DATA / "shared_divisions.toml"
    if not path.exists():
        return
    with open(path, "rb") as fh:
        divisions = tomllib.load(fh)["divisions"]
    p = c.prefix
    ns = f"{p}_division"
    research = ROOT / "docs" / "research" / "us"

    seen: dict[str, str] = {}
    for did, d in divisions.items():
        where = f"data/shared_divisions.toml: {did}"
        if len(d["members"]) < 2:
            c.errors.append(f"{where}: a shared division needs two members or more")
        for t in d["members"]:
            if t not in c.nations:
                c.errors.append(f"{where}: member {t} is not a generated nation")
            if t in seen:
                # The monthly joint-command check and the spirits assume one division per state.
                c.errors.append(f"{where}: {t} is already a member of {seen[t]}")
            seen[t] = did
        for src in d.get("sources", []):
            if not (research / f"{src}.md").exists():
                c.errors.append(f"{where}: source dossier docs/research/us/{src}.md does not exist")
        if not d.get("sources"):
            c.errors.append(f"{where}: no sources")
    for idea in (HQ, JOINT, GRIEVANCE):
        if idea not in c.known_ideas:
            c.errors.append(f"tools/divisions.py: spirit {idea} is missing from data/ideas/divisions.toml")
    if c.errors:
        return

    def flag(did: str, what: str) -> str:
        return f"{p}_div_{did}_{what}"

    def log(what: str) -> str:
        return f'log = "DSA-LOG [GetDateText] {what}"'

    def others(d: dict, us: str) -> list[str]:
        return [t for t in d["members"] if t != us]

    def tell(d: dict, us: str, event: int) -> str:
        return " ".join(f"if = {{ limit = {{ country_exists = {t} }} {t} = {{ country_event = {{ id = {ns}.{event} }} }} }}"
                        for t in others(d, us))

    def all_in_bloc(d: dict, us: str) -> str:
        # Every other living member is in a faction with us (a dead member does not block a joint command).
        return " ".join(f"OR = {{ NOT = {{ country_exists = {t} }} {t} = {{ is_in_faction_with = ROOT }} }}" for t in others(d, us))

    cat = f"{p}_divisions_category"
    members = sorted({t for d in divisions.values() for t in d["members"]})
    c.emit(f"common/decisions/categories/{p}_divisions.txt",
           f"{cat} = {{\n\ticon = GFX_decision_category_army_reform\n"
           f"\tallowed = {{ OR = {{ {' '.join(f'tag = {t}' for t in members)} }} }}\n}}\n")
    c.loc += [f' {cat}: "Shared Divisions"',
              f' {cat}_desc: "The Guard divisions of 1936 were drawn from several states at once. Each state kept its own '
              f'regiments when the Union fell, but not the division: its staff, its number and its name. Claim it, share '
              f'it under a joint command, or split it for good."']

    dec = [f"{cat} = {{"]
    monthly = []
    for did, d in divisions.items():
        n, hq = d["name"], d["members"][0]
        open_ = (f"NOT = {{ has_global_flag = {flag(did, 'claimed')} }} NOT = {{ has_global_flag = {flag(did, 'split')} }} "
                 f"NOT = {{ has_global_flag = {flag(did, 'joint')} }}")
        # Claim: the headquarters state only.
        name = f"{p}_div_{did}_claim"
        dec += [f"\t{name} = {{", "\t\ticon = generic_military", f"\t\tallowed = {{ tag = {hq} }}",
                f"\t\tvisible = {{ {open_} }}", "\t\tavailable = { has_war = no }",
                "\t\tcost = 50", "\t\tfire_only_once = yes",
                "\t\tcomplete_effect = {", f"\t\t\t{log(f'{did} claimed by {hq}')}",
                f"\t\t\tset_global_flag = {flag(did, 'claimed')}",
                f"\t\t\tadd_ideas = {HQ}", "\t\t\tarmy_experience = 10", "\t\t\tadd_command_power = 20",
                f"\t\t\t{tell(d, hq, 1)}", "\t\t}",
                # The headquarters state claims when it does not share a bloc with the others; inside a bloc it shares.
                "\t\tai_will_do = { base = 4 "
                + " ".join(f"modifier = {{ factor = 0.3 is_in_faction_with = {t} }}" for t in others(d, hq)) + " }", "\t}"]
        c.loc += [f' {name}: "Claim the {n}"',
                  f' {name}_desc: "{d["desc"]} Its headquarters is ours, so the division is ours: its staff, its colors and '
                  f'its name. The other states will not forgive it."']
        for us in d["members"]:
            name = f"{p}_div_{did}_joint_{us}"
            dec += [f"\t{name} = {{", "\t\ticon = generic_civil_support", f"\t\tallowed = {{ tag = {us} }}",
                    f"\t\tvisible = {{ {open_} is_in_faction = yes }}", f"\t\tavailable = {{ {all_in_bloc(d, us)} }}",
                    "\t\tcost = 50", "\t\tfire_only_once = no",
                    "\t\tcomplete_effect = {", f"\t\t\t{log(f'{did} joint command by [ROOT.GetTag]')}",
                    f"\t\t\tset_global_flag = {flag(did, 'joint')}",
                    " ".join(f"if = {{ limit = {{ country_exists = {t} }} {t} = {{ add_ideas = {JOINT} }} }}" for t in d["members"]),
                    f"\t\t\t{tell(d, us, 2)}", "\t\t}",
                    "\t\tai_will_do = { base = 10 }", "\t}"]
            c.loc += [f' {name}: "Joint Command of the {n}"',
                      f' {name}_desc: "{d["desc"]} Every state that fills it is in our league now. Put it under a joint '
                      f'command, and it will fight as one division again. If any member leaves the league, the command lapses."']
            name = f"{p}_div_{did}_split_{us}"
            dec += [f"\t{name} = {{", "\t\ticon = generic_break_treaty", f"\t\tallowed = {{ tag = {us} }}",
                    f"\t\tvisible = {{ {open_} }}", "\t\tcost = 25", "\t\tfire_only_once = no",
                    "\t\tcomplete_effect = {", f"\t\t\t{log(f'{did} split by [ROOT.GetTag]')}",
                    f"\t\t\tset_global_flag = {flag(did, 'split')}",
                    " ".join(f"if = {{ limit = {{ country_exists = {t} }} {t} = {{ add_stability = 0.02 }} }}" for t in d["members"]),
                    f"\t\t\t{tell(d, us, 3)}", "\t\t}",
                    "\t\tai_will_do = { base = 1 " + (f"modifier = {{ factor = 0 tag = {hq} }}" if us == hq else "") + " }", "\t}"]
            c.loc += [f' {name}: "Split the {n}"',
                      f' {name}_desc: "{d["desc"]} Better that every state keeps its own regiments and the old division is '
                      f'retired than that we quarrel over it. Once split, it cannot be claimed or shared."']
        # A joint command lapses when a member leaves the bloc; the division is open again.
        lapse = " ".join(f"if = {{ limit = {{ country_exists = {t} }} {t} = {{ remove_ideas = {JOINT} }} }}" for t in d["members"])
        broken = " ".join(f"AND = {{ country_exists = {t} NOT = {{ is_in_faction_with = ROOT }} }}" for t in d["members"][1:])
        monthly.append(f"\t\t\tif = {{ limit = {{ tag = {hq} has_global_flag = {flag(did, 'joint')} "
                       f"OR = {{ is_in_faction = no {broken} }} }} {log(f'{did} joint command lapsed')} "
                       f"clr_global_flag = {flag(did, 'joint')} {lapse} }}")
    dec.append("}")
    text = "\n".join(dec)
    c.emit(f"common/decisions/{p}_divisions.txt", text + "\n")
    c.check_script(text, "tools/divisions.py decisions")
    on = "on_actions = {\n\ton_monthly = {\n\t\teffect = {\n" + "\n".join(monthly) + "\n\t\t}\n\t}\n}\n"
    c.emit(f"common/on_actions/{p}_divisions.txt", on)

    # Events to the other members: .1 claimed (a grievance), .2 joint command, .3 split.
    ev = [f"add_namespace = {ns}\n",
          "\n".join(["country_event = {", f"\tid = {ns}.1", f"\ttitle = {ns}.1.t", f"\tdesc = {ns}.1.d",
                     "\tpicture = GFX_report_event_generic_army", "\tis_triggered_only = yes",
                     "\toption = {", f"\t\tname = {ns}.1.a", "\t\tai_chance = { base = 70 }",
                     f"\t\tadd_timed_idea = {{ idea = {GRIEVANCE} days = 730 }}", "\t}",
                     "\toption = {", f"\t\tname = {ns}.1.b", "\t\tai_chance = { base = 30 }", "\t\tadd_stability = -0.02", "\t}",
                     "}\n"]),
          "\n".join(["country_event = {", f"\tid = {ns}.2", f"\ttitle = {ns}.2.t", f"\tdesc = {ns}.2.d",
                     "\tpicture = GFX_report_event_generic_sign_treaty1", "\tis_triggered_only = yes",
                     "\toption = {", f"\t\tname = {ns}.2.a", "\t}", "}\n"]),
          "\n".join(["country_event = {", f"\tid = {ns}.3", f"\ttitle = {ns}.3.t", f"\tdesc = {ns}.3.d",
                     "\tpicture = GFX_report_event_generic_sign_treaty1", "\tis_triggered_only = yes",
                     "\toption = {", f"\t\tname = {ns}.3.a", "\t}", "}\n"])]
    c.loc += [f' {ns}.1.t: "[From.GetNameDefCap] Claims Our Division"',
              f' {ns}.1.d: "[From.GetNameDefCap] has taken the old division for itself: the staff, the colors and the name. '
              f'Our regiments are still ours, but the division they served in now answers to another state."',
              f' {ns}.1.a: "We will remember this."',
              f' {ns}.1.b: "Let it go."',
              f' {ns}.2.t: "A Joint Command"',
              f' {ns}.2.d: "[From.GetNameDefCap] has put our old division under a joint command of the league. Our regiments '
              f'will train and fight beside theirs again, for as long as the league holds."',
              f' {ns}.2.a: "Good."',
              f' {ns}.3.t: "The Division Is Split"',
              f' {ns}.3.d: "[From.GetNameDefCap] has proposed, and the other states agreed, that our old division be retired '
              f'and every state keep its own regiments. One quarrel fewer."',
              f' {ns}.3.a: "So be it."']
    c.known_events.update(f"{ns}.{k}" for k in (1, 2, 3))
    text = "\n".join(ev)
    c.emit(f"events/{ns}.txt", text)
    c.check_script(text, "tools/divisions.py events")
