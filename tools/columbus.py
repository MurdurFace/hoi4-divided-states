"""Ohio's Columbus Restoration (docs/design/dynamics.md section 7), from data/columbus.toml.

A rival road back to the Union. Ohio proclaims the Restoration (by its focus tree's root focus when data/columbus.toml
names begin_focus, otherwise by decision; both run the scripted effect dsa_col_begin), then carries its own legitimacy
(variable dsa_col_legitimacy, 0 to 100), raised each month, by its decisions and by recognitions. States recognise
Columbus by decision (or by accepting Ohio's envoys; both run dsa_col_recognise), and a state that recognises one
restoration cannot recognise the other. At the compact threshold Ohio convenes the Columbus Compact (or invites into
the faction it already leads); at the proclamation threshold, with enough members or states, it proclaims a restored
Union under its own name, without Washington's claim on every state. When either restoration proclaims while the other
stands, the other must submit or refuse, and refusing gives both a war goal on the other.
"""
from __future__ import annotations

import tomllib

from common import DATA, ROOT

OHI, FED = "OHI", "FED"


def build(c) -> None:
    path = DATA / "columbus.toml"
    if not path.exists() or OHI not in c.nations:
        return
    with open(path, "rb") as fh:
        data = tomllib.load(fh)
    s, decisions = data["settings"], data.get("decision", [])
    p = c.prefix
    ns = f"{p}_columbus"
    legit = f"{p}_col_legitimacy"
    begun = f"{p}_columbus_restoration"
    rec = f"{p}_recognises_columbus"
    union = f"{p.upper()}_COLUMBUS_UNION"
    compact = f"{p.upper()}_COLUMBUS_COMPACT"
    fed = FED in c.nations
    concord = f"{p}_restorations_concord"

    def log(what: str) -> str:
        return f'log = "DSA-LOG [GetDateText] {what}"'

    def add(amount: float) -> str:
        return (f"if = {{ limit = {{ country_exists = {OHI} }} {OHI} = {{ add_to_variable = {{ var = {legit} value = {amount} }} "
                f"clamp_variable = {{ var = {legit} min = 0 max = 100 }} }} }}")

    # ------------------------------------------------------------- monthly ----
    monthly = (f"if = {{ limit = {{ tag = {OHI} has_country_flag = {begun} }} "
               f"add_to_variable = {{ var = {legit} value = {s['monthly_gain']} }} "
               f"every_country = {{ limit = {{ has_country_flag = {rec} }} "
               f"{OHI} = {{ add_to_variable = {{ var = {legit} value = {s['recognition_gain']} }} }} }} "
               f"clamp_variable = {{ var = {legit} min = 0 max = 100 }} }}")
    c.emit(f"common/on_actions/{p}_columbus.txt",
           f"on_actions = {{\n\ton_monthly = {{\n\t\teffect = {{\n\t\t\t{monthly}\n\t\t}}\n\t}}\n}}\n")

    # ------------------------------------------------------ Ohio's decisions ----
    cat = f"{p}_columbus_category"
    c.emit(f"common/decisions/categories/{p}_columbus.txt",
           f"{cat} = {{\n\ticon = GFX_decision_category_generic_democracy\n\tallowed = {{ tag = {OHI} }}\n}}\n")
    c.loc += [f' {cat}: "The Columbus Restoration"',
              f' {cat}_desc: "How far the continent accepts Columbus as the keeper of the Union\'s forms: [?{legit}|0] out of 100. '
              f'At {s["compact_threshold"]} we can convene a Columbus Compact; at {s["proclaim_threshold"]}, with '
              f'{s["proclaim_members"]} members or {s["proclaim_states"]} states held, we can proclaim the Union restored in Columbus."']
    dec = [f"{cat} = {{"]
    start = f"{p}_col_begin"
    # Beginning the Restoration, and a state recognising it, are scripted effects, so Ohio's focus tree
    # (data/focus/OHI.toml) and its offer events can run them as the decisions do.
    begin_eff = " ".join([f"set_country_flag = {begun}", f"set_variable = {{ var = {legit} value = {s['start']} }}",
                          f"if = {{ limit = {{ has_country_flag = {p}_recognises_washington }} clr_country_flag = {p}_recognises_washington "
                          f"{p}_fed_rejected = yes }}" if fed else "", log("Columbus Restoration begun by [ROOT.GetTag]")])
    deny = (f"if = {{ limit = {{ country_exists = {FED} }} {FED} = {{ add_to_variable = {{ var = {p}_fed_legitimacy "
            f"value = {s['fed_denied']} }} clamp_variable = {{ var = {p}_fed_legitimacy min = 0 max = 100 }} }} }}") if fed else ""
    recognise_eff = " ".join([f"set_country_flag = {rec}", add(s["recognised"]), deny, log("recognised Columbus [ROOT.GetTag]")])
    effects = f"{start} = {{\n\t{begin_eff}\n}}\n{p}_col_recognise = {{\n\t{recognise_eff}\n}}\n"
    c.emit(f"common/scripted_effects/{p}_columbus_effects.txt", effects)
    c.check_script(effects, "tools/columbus.py scripted effects")
    # With begin_focus set, a focus begins the Restoration and the decision is not generated.
    if not s.get("begin_focus"):
        dec += [f"\t{start}_decision = {{", "\t\ticon = generic_form_nation", f"\t\tallowed = {{ tag = {OHI} }}",
                f"\t\tvisible = {{ NOT = {{ has_country_flag = {begun} }} }}",
                f"\t\tavailable = {{ date > {s['begin_after']} has_country_flag = dsa_agenda_restore }}",
                f"\t\tcost = {s['begin_cost']}", "\t\tfire_only_once = yes",
                "\t\tcomplete_effect = {", f"\t\t\t{start} = yes", "\t\t}",
                "\t\tai_will_do = { base = 10 }", "\t}"]
        c.loc += [f' {start}_decision: "Proclaim the Columbus Restoration"',
                  f' {start}_decision_desc: "Washington is a city in Maryland run by caretakers. Ohio will keep the Union\'s forms alive '
                  f'in Columbus: its laws, its courts and its constitution, written again by the states. Any recognition we gave '
                  f'Washington ends."']
    for d in decisions:
        did = f"{p}_col_{d['id']}"
        dec += [f"\t{did} = {{", f"\t\ticon = {d['icon']}", f"\t\tallowed = {{ tag = {OHI} }}",
                f"\t\tvisible = {{ has_country_flag = {begun} }}", f"\t\tcost = {d['cost']}", "\t\tfire_only_once = no",
                f"\t\tdays_re_enable = {d['cooldown']}", "\t\tcomplete_effect = {",
                f"\t\t\tadd_to_variable = {{ var = {legit} value = {d['gain']} }}",
                f"\t\t\tclamp_variable = {{ var = {legit} min = 0 max = 100 }}", "\t\t}",
                "\t\tai_will_do = { base = 5 }", "\t}"]
        c.loc += [f' {did}: "{d["name"]}"', f' {did}_desc: "{d["desc"]}"']

    invite = (f"every_country = {{ limit = {{ has_country_flag = {rec} is_in_faction = no NOT = {{ tag = {OHI} }} }} "
              f"country_event = {{ id = {ns}.1 }} }}")
    convene = f"{p}_col_convene"
    dec += [f"\t{convene} = {{", "\t\ticon = generic_form_nation", f"\t\tallowed = {{ tag = {OHI} }}",
            f"\t\tvisible = {{ has_country_flag = {begun} }}",
            f"\t\tavailable = {{ check_variable = {{ {legit} > {s['compact_threshold'] - 1} }} "
            f"OR = {{ is_in_faction = no is_faction_leader = yes }} }}",
            "\t\tcost = 50", "\t\tfire_only_once = yes", "\t\tcomplete_effect = {",
            # Ohio may already lead the Ohio Valley League: then the recognisers are invited into it.
            f"\t\t\tif = {{ limit = {{ is_in_faction = no }} create_faction = {compact} }}",
            f"\t\t\t{invite}", f"\t\t\t{log('Columbus Compact convened by [ROOT.GetTag]')}", "\t\t}",
            "\t\tai_will_do = { base = 20 }", "\t}"]
    c.loc += [f' {convene}: "Convene the Columbus Compact"',
              f' {convene}_desc: "Invite every state that recognises Columbus into a compact for common defence under the Union\'s forms."',
              f' {compact}: "Columbus Compact"']

    crisis = f"{ns}.3"
    proclaim = f"{p}_col_proclaim"
    dec += [f"\t{proclaim} = {{", "\t\ticon = generic_form_nation", f"\t\tallowed = {{ tag = {OHI} }}",
            f"\t\tvisible = {{ has_country_flag = {begun} }}", "\t\tavailable = {",
            f"\t\t\tcheck_variable = {{ {legit} > {s['proclaim_threshold'] - 1} }}",
            f"\t\t\tOR = {{ num_faction_members > {s['proclaim_members'] - 1} num_of_controlled_states > {s['proclaim_states'] - 1} }}",
            "\t\t}", "\t\tcost = 100", "\t\tfire_only_once = yes", "\t\tcomplete_effect = {",
            f"\t\t\tset_cosmetic_tag = {union}", "\t\t\tadd_stability = 0.10", "\t\t\tadd_war_support = 0.05",
            f"\t\t\tset_country_flag = {p}_columbus_proclaimed",
            f"\t\t\tevery_country = {{ limit = {{ {p}_is_state_nation = yes NOT = {{ tag = {OHI} }} }} country_event = {{ id = {ns}.2 }} }}",
            *([f"\t\t\tif = {{ limit = {{ country_exists = {FED} NOT = {{ is_in_faction_with = {FED} }} }} "
               f"{FED} = {{ country_event = {{ id = {crisis} days = 2 }} }} }}"] if fed else []),
            f"\t\t\t{log('Union proclaimed in Columbus by [ROOT.GetTag]')}", "\t\t}",
            "\t\tai_will_do = { base = 50 }", "\t}"]
    c.loc += [f' {proclaim}: "Proclaim the Union Restored in Columbus"',
              f' {proclaim}_desc: "With the Compact behind us, Columbus declares the Union restored under its old forms. '
              f'We claim no state that has not consented; Washington will have to decide what it is now."']
    dec.append("}")
    text = "\n".join(dec)
    c.emit(f"common/decisions/{p}_columbus.txt", text + "\n")
    c.check_script(text, "tools/columbus.py decisions")

    # ------------------------------------------------ the states' decision ----
    scat = f"{p}_columbus_states_category"
    c.emit(f"common/decisions/categories/{p}_columbus_states.txt",
           f"{scat} = {{\n\ticon = GFX_decision_category_generic_democracy\n"
           f"\tallowed = {{ {p}_is_state_nation = yes NOT = {{ tag = {OHI} }} }}\n"
           f"\tvisible = {{ country_exists = {OHI} {OHI} = {{ has_country_flag = {begun} }} }}\n}}\n")
    home = c.blocs["nations"].get(OHI, {}).get("home")
    valley = sorted(t for t, n in c.blocs["nations"].items() if home and n.get("home") == home and t != OHI and t in c.nations)
    valley_or = "OR = { " + " ".join(f"tag = {t}" for t in valley) + " }" if valley else "always = no"
    sdec = f"{p}_recognise_columbus_decision"
    sd = [f"{scat} = {{", f"\t{sdec} = {{", "\t\ticon = generic_political_discourse",
          f"\t\tvisible = {{ NOT = {{ has_country_flag = {rec} }} }}",
          f"\t\tavailable = {{ NOT = {{ has_country_flag = {p}_recognises_washington }} }}",
          f"\t\tcost = {s['recognise_cost']}", "\t\tfire_only_once = no", "\t\tcomplete_effect = {",
          f"\t\t\t{p}_col_recognise = yes", "\t\t}",
          # Like the Washington decision: a weight only for a reason (the AI takes anything weighted above zero).
          f"\t\tai_will_do = {{ base = 0 modifier = {{ add = 3 {valley_or} NOT = {{ has_country_flag = dsa_agenda_expand }} }} "
          f"modifier = {{ add = 2 has_country_flag = {p}_pressed_upon is_neighbor_of = {OHI} }} "
          f"modifier = {{ add = 2 has_country_flag = dsa_agenda_restore NOT = {{ tag = {FED} }} NOT = {{ tag = MRY }} }} "
          "modifier = { factor = 0 has_country_flag = dsa_agenda_expand } }", "\t}", "}"]
    text = "\n".join(sd)
    c.emit(f"common/decisions/{p}_columbus_states.txt", text + "\n")
    c.check_script(text, "tools/columbus.py state decisions")
    c.loc += [f' {scat}: "Columbus"',
              f' {scat}_desc: "Ohio claims to keep the Union\'s forms alive in Columbus, against Washington\'s caretakers. '
              f'A state can recognise one restoration or the other, not both."',
              f' {sdec}: "Recognise the Columbus Restoration"',
              f' {sdec}_desc: "Send delegates to Columbus and recognise Ohio\'s restoration as the lawful keeper of the Union\'s forms. '
              f'We cannot then recognise Washington."']

    # -------------------------------------------------------------- events ----
    def event(n: int, pic: str, options: list[list[str]]) -> str:
        lines = ["country_event = {", f"\tid = {ns}.{n}", f"\ttitle = {ns}.{n}.t", f"\tdesc = {ns}.{n}.d",
                 f"\tpicture = {pic}", "\tis_triggered_only = yes"]
        for i, (chance, *eff) in enumerate(options):
            key = f"{ns}.{n}.{'abc'[i]}"
            lines += ["\toption = {", f"\t\tname = {key}", f"\t\tai_chance = {{ {chance} }}", *[f"\t\t{e}" for e in eff if e], "\t}"]
        return "\n".join(lines + ["}\n"])

    submit = ("if = { limit = { is_faction_leader = yes } dismantle_faction = yes } "
              "else_if = { limit = { is_in_faction = yes } leave_faction = yes }")
    ev = [f"add_namespace = {ns}\n",
          event(1, "GFX_report_event_generic_conference", [
              ["base = 60 modifier = { factor = 0.3 has_country_flag = dsa_agenda_build_bloc }",
               f"trigger = {{ is_in_faction = no {OHI} = {{ is_faction_leader = yes }} }}",
               f"{OHI} = {{ add_to_faction = ROOT }}", add(3), log("joined the Columbus Compact [ROOT.GetTag]")],
              ["base = 40"]]),
          event(2, "GFX_report_event_generic_parliament", [["base = 1"]]),
          event(3, "GFX_report_event_generic_parliament", [
              # The Concord of the Restorations (Ohio's tree) inclines both sides to merge; a player still decides.
              [f"base = 20 modifier = {{ factor = 3 strength_ratio = {{ tag = FROM ratio < 0.5 }} }} "
               f"modifier = {{ factor = 10 has_global_flag = {concord} }}", submit,
               "FROM = { add_to_faction = ROOT }", f"if = {{ limit = {{ tag = {OHI} }} clr_country_flag = {begun} }}",
               log("submitted to the other restoration [ROOT.GetTag]")],
              [f"base = 40 modifier = {{ factor = 0.1 has_global_flag = {concord} }}", "create_wargoal = { type = topple_government target = FROM }",
               "FROM = { create_wargoal = { type = topple_government target = ROOT } }",
               log("refused the other restoration [ROOT.GetTag]")]])]
    text = "\n".join(ev)
    c.emit(f"events/{ns}.txt", text)
    c.check_script(text, "tools/columbus.py events")
    c.known_events.update({f"{ns}.1", f"{ns}.2", f"{ns}.3"})
    c.loc += [f' {ns}.1.t: "The Columbus Compact"',
              f' {ns}.1.d: "Columbus has convened a compact of the states that recognise its restoration, and invites us in: '
              f'a common defence under the Union\'s old forms, with Ohio\'s Guard and Ohio\'s steel behind it."',
              f' {ns}.1.a: "Join the Compact."', f' {ns}.1.b: "Not yet."',
              f' {ns}.2.t: "The Union Proclaimed in Columbus"',
              f' {ns}.2.d: "Ohio has declared the Union restored under its old forms, with its capital at Columbus. It claims '
              f'no state that has not consented, but every state must now decide which Union, if any, it belongs to."',
              f' {ns}.2.a: "Two Unions, then."',
              f' {ns}.3.t: "A Rival Union"',
              f' {ns}.3.d: "[From.GetNameDefCap] has proclaimed the Union restored, and there cannot be two. We can bring our '
              f'compact into theirs, Washington as the capital of an Ohio-led Union or Ohio as the first state of Washington\'s, '
              f'or we can refuse, and the continent will see which Union has the stronger claim."',
              f' {ns}.3.a: "Merge into their Union."', f' {ns}.3.b: "There is only one Union, and it is ours."']

    # The Columbus Union's name and flag (Ohio's own).
    for ideo, full in {"democratic": "Restored Union", "neutrality": "Union of the States",
                       "fascism": "American Union", "communism": "Union of American Commonwealths"}.items():
        c.loc += [f' {union}_{ideo}: "{full}"', f' {union}_{ideo}_DEF: "the {full}"', f' {union}_{ideo}_ADJ: "Unionist"']
    c.loc += [f' {union}: "Restored Union"', f' {union}_DEF: "the Restored Union"', f' {union}_ADJ: "Unionist"']
    for sub in ("", "medium/", "small/"):
        flag = ROOT / "assets" / "flags" / sub / f"{OHI}.tga"
        if flag.exists():
            c.emit(f"gfx/flags/{sub}{union}.tga", flag.read_bytes())
