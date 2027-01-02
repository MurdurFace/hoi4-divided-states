"""Ohio's Columbus Restoration (docs/design/dynamics.md section 7), from data/columbus.toml.

A rival road back to the Union. Ohio proclaims the Restoration (by its focus tree's root focus when data/columbus.toml
names begin_focus, otherwise by decision; both run the scripted effect dsa_col_begin), then carries its own legitimacy
(variable dsa_col_legitimacy, 0 to 100), raised each month, by its decisions and by recognitions. States recognise
Columbus by decision (or by accepting Ohio's envoys; both run dsa_col_recognise), and a state that recognises one
restoration cannot recognise the other. At the compact threshold Ohio convenes the Columbus Compact (or invites into
the faction it already leads); at the proclamation threshold, with enough members or states, it proclaims a restored
Union under its own name, without Washington's claim on every state. When either restoration proclaims while the other
stands, the other must submit or refuse, and refusing gives both a war goal on the other.

Once its Union is proclaimed, by decision or by annexing Washington, Columbus admits states by consent on Washington's
own terms (data/federal.toml, admit_*). When Washington is gone, a state that recognised it counts as recognising the
Union that is left, and may recognise Columbus too.
"""
from __future__ import annotations

import tomllib

from common import DATA, ROOT
from headlines import by_consent

OHI, FED = "OHI", "FED"


def build(c) -> None:
    """Writes the monthly legitimacy, Ohio's decisions, the decision of the states, the events and the flag. Admission to the
    Union uses the terms in data/federal.toml, as Washington's does."""
    path = DATA / "columbus.toml"
    if not path.exists() or OHI not in c.nations:
        return
    with open(path, "rb") as fh:
        data = tomllib.load(fh)
    s, decisions = data["settings"], data.get("decision", [])
    with open(DATA / "federal.toml", "rb") as fh:
        terms = tomllib.load(fh)["settings"]   # admission is on Washington's terms
    p = c.prefix
    ns = f"{p}_columbus"
    legit = f"{p}_col_legitimacy"
    begun = f"{p}_columbus_restoration"
    rec = f"{p}_recognises_columbus"
    union = f"{p.upper()}_COLUMBUS_UNION"
    compact = f"{p.upper()}_COLUMBUS_COMPACT"
    fed = FED in c.nations
    concord = f"{p}_restorations_concord"
    gone = f"NOT = {{ country_exists = {FED} }}"
    stands_with = f"OR = {{ has_country_flag = {rec} AND = {{ has_country_flag = {p}_recognises_washington {gone} }} }}"

    def log(what: str) -> str:
        return f'log = "DSA-LOG [GetDateText] {what}"'

    def add(amount: float) -> str:
        return (f"if = {{ limit = {{ country_exists = {OHI} }} {OHI} = {{ add_to_variable = {{ var = {legit} value = {amount} }} "
                f"clamp_variable = {{ var = {legit} min = 0 max = 100 }} }} }}")

    # ------------------------------------------------------------- monthly ----
    monthly = (f"if = {{ limit = {{ tag = {OHI} has_country_flag = {begun} }} "
               f"{p}_col_count_the_month = yes add_to_variable = {{ var = {legit} value = {p}_col_change }} "
               f"clamp_variable = {{ var = {legit} min = 0 max = 100 }} }}")
    # ------------------------------------------------------ the restorations' war ----
    # A war between the two restorations decides which of them is the Union, so the side that capitulates is annexed
    # by the other (only while no human player is at war with either: a player gets the game's peace conference).
    # In the fourth 0.9 run Washington capitulated to Ohio three months after Ohio refused it, and the white peace
    # every capitulation between states gets left it at 100 legitimacy with the Union still proclaimed.
    # The trigger is in the capitulating country's scope; tools/disputes.py keeps its white peace out of this war.
    lost = (f"{p}_restorations_war_lost = {{\n\tis_ai = yes\n\tOR = {{\n"
            f"\t\tAND = {{ tag = {FED} country_exists = {OHI} {OHI} = {{ is_ai = yes has_country_flag = {begun} has_war_with = {FED} }} }}\n"
            f"\t\tAND = {{ tag = {OHI} has_country_flag = {begun} country_exists = {FED} {FED} = {{ is_ai = yes has_war_with = {OHI} }} }}\n"
            f"\t}}\n}}\n") if fed else f"{p}_restorations_war_lost = {{ always = no }}\n"
    # ROOT is in the restorations' war: one of the two, or fighting either while they fight each other. Such a war is
    # left out of the stalemate rule (tools/disputes.py): in the fifth 0.9 run its front sat still for seven months and
    # the rule ended it in a white peace, so it could never end in the annexation above. The two-year backstop stays.
    lost += (f"\n{p}_in_restorations_war = {{\n\tcountry_exists = {FED}\n\tcountry_exists = {OHI}\n"
             f"\t{OHI} = {{ has_country_flag = {begun} has_war_with = {FED} }}\n"
             f"\tOR = {{ tag = {FED} tag = {OHI} has_war_with = {FED} has_war_with = {OHI} }}\n}}\n") if fed else f"\n{p}_in_restorations_war = {{ always = no }}\n"
    # As for Washington (tools/federal.py): in wartime a state may enter only if the Union is in the same war.
    lost += (f"\n{p}_may_enter_columbus = {{\n\thas_capitulated = no\n\tNOT = {{ has_war_with = {OHI} }}\n\tOR = {{\n\t\thas_war = no\n"
             f"\t\tAND = {{\n\t\t\tNOT = {{ {p}_in_dispute_war = yes }}\n\t\t\tNOT = {{ any_enemy_country = {{ NOT = {{ has_war_with = {OHI} }} "
             f"NOT = {{ any_allied_country = {{ has_war_with = {OHI} }} }} }} }}\n\t\t}}\n\t}}\n}}\n")
    c.emit(f"common/scripted_triggers/{p}_columbus_triggers.txt", "# Generated by tools/columbus.py. Do not edit.\n\n" + lost)

    def take(winner: str, loser: str) -> str:
        """`winner` annexes `loser`, then makes peace with every state still fighting it for the loser."""
        # The loser's core regions become the winner's; the rest of the old Union is only claimed (tools/federal.py).
        return (f"every_state = {{ limit = {{ is_owned_by = {loser} is_core_of = {loser} }} add_core_of = {winner} }} "
                f"{winner} = {{ annex_country = {{ target = {loser} transfer_troops = yes }} "
                f"every_country = {{ limit = {{ {p}_is_state_nation = yes has_war_with = PREV }} "
                f"PREV = {{ white_peace = {{ tag = PREV }} }} "
                f"if = {{ limit = {{ has_war_with = PREV }} PREV = {{ start_peace_conference = {{ tag = PREV score_factor = 0 "
                f"winner_scope = LIMITED loser_scope = LIMITED }} }} }} }} }}")
    # Columbus takes Washington's place: its Union is proclaimed, with a claim to every state of the old Union.
    ohio_wins = " ".join([take(OHI, FED), f"{OHI} = {{ set_cosmetic_tag = {union} set_country_flag = {p}_columbus_proclaimed "
                          f"every_state = {{ limit = {{ {p}_is_union_state = yes NOT = {{ is_core_of = {OHI} }} }} add_claim_by = {OHI} }} add_stability = 0.10 "
                          # The only Union left can call a convention at once.
                          f"if = {{ limit = {{ check_variable = {{ {legit} < {terms['admit_threshold']} }} }} "
                          f"set_variable = {{ var = {legit} value = {terms['admit_threshold']} }} }} }}",
                          log("restorations' war: Columbus annexed Washington")])
    fed_wins = " ".join([take(FED, OHI), log("restorations' war: Washington annexed Columbus")])
    capitulation = (f"\ton_capitulation_immediate = {{\n\t\teffect = {{\n\t\t\tif = {{ limit = {{ {p}_restorations_war_lost = yes }} "
                    f"if = {{ limit = {{ tag = {FED} }} {ohio_wins} }} else = {{ {fed_wins} }} }}\n\t\t}}\n\t}}\n") if fed else ""
    c.emit(f"common/on_actions/{p}_columbus.txt",
           f"on_actions = {{\n\ton_monthly = {{\n\t\teffect = {{\n\t\t\t{monthly}\n\t\t}}\n\t}}\n{capitulation}}}\n")
    if fed:
        c.check_script(f"{ohio_wins} {fed_wins}", "tools/columbus.py restorations' war")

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
    # What a month brings, and how many states recognize Columbus: for the month itself and for the panel (data/panels/columbus.toml).
    effects += (f"{p}_col_count_the_month = {{\n\tset_variable = {{ var = {p}_col_recognisers value = 0 }}\n"
                f"\tevery_country = {{ limit = {{ {stands_with} NOT = {{ tag = {OHI} }} }} {OHI} = {{ add_to_variable = {{ var = {p}_col_recognisers value = 1 }} }} }}\n"
                f"\tset_variable = {{ var = {p}_col_change value = {p}_col_recognisers }}\n\tmultiply_variable = {{ var = {p}_col_change value = {s['recognition_gain']} }}\n"
                f"\tadd_to_variable = {{ var = {p}_col_change value = {s['monthly_gain']} }}\n}}\n")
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
              f' {convene}_desc: "Invite every state that recognizes Columbus into a compact for common defense under the Union\'s forms."',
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
               f"country_event = {{ id = {ns}.4 days = 2 }} }}"] if fed else []),
            f"\t\t\t{log('Union proclaimed in Columbus by [ROOT.GetTag]')}", "\t\t}",
            "\t\tai_will_do = { base = 50 }", "\t}"]
    c.loc += [f' {proclaim}: "Proclaim the Union Restored in Columbus"',
              f' {proclaim}_desc: "With the Compact behind us, Columbus declares the Union restored under its old forms. '
              f'We claim no state that has not consented; Washington will have to decide what it is now."']
    # ------------------------------------------------------ admission by consent ----
    # In run 1.5d Columbus annexed Washington in February 1940 and no state ever entered its Union: it could not ask.
    same = " ".join(f"AND = {{ {OHI} = {{ has_government = {i} }} has_government = {i} }}" for i in ("democratic", "fascism", "communism"))
    long_since = lambda flag, days: f"has_country_flag = {{ flag = {flag} days > {days} }}"
    eligible = (f"{p}_is_state_nation = yes NOT = {{ tag = {OHI} }} NOT = {{ tag = {FED} }} {p}_may_enter_columbus = yes "
                f"OR = {{ is_subject = no is_subject_of = {OHI} }} NOT = {{ has_country_flag = {p}_columbus_declined }} "
                f"OR = {{ AND = {{ is_in_faction_with = {OHI} {long_since(rec, terms['admit_member_days'])} }} "
                f"{long_since(rec, terms['admit_recognised_days'])} "
                f"AND = {{ {gone} {long_since(f'{p}_recognises_washington', terms['admit_recognised_days'])} }} }} "
                f"OR = {{ {same} AND = {{ {OHI} = {{ NOT = {{ has_government = democratic }} }} has_government = neutrality }} }}")
    admit, seated = f"{p}_col_offer_admission", f"{p}_columbus_seated"
    fresh = f"{eligible} NOT = {{ has_country_flag = {seated} }}"
    offer = (f"set_country_flag = {{ flag = {seated} value = 1 days = 5 }} country_event = {{ id = {ns}.5 days = 1 }} "
             + log("admission to the Columbus Union offered to [THIS.GetTag]"))
    order = [f"is_in_faction_with = {OHI}", "has_country_flag = dsa_agenda_restore", ""]
    ask_one = "\n".join(
        f"\t\t\t\t{'if' if n == 0 else 'else_if'} = {{ limit = {{ any_country = {{ {fresh} {who} }} }} "
        f"random_country = {{ limit = {{ {fresh} {who} }} {offer} }} }}" for n, who in enumerate(order))
    dec += [f"\t{admit} = {{", "\t\ticon = generic_form_nation", f"\t\tallowed = {{ tag = {OHI} }}",
            f"\t\tvisible = {{ has_country_flag = {p}_columbus_proclaimed }}",
            f"\t\tavailable = {{ check_variable = {{ {legit} > {terms['admit_threshold'] - 1} }} "
            f"custom_trigger_tooltip = {{ tooltip = {p}_tt_columbus_eligible any_country = {{ {eligible} }} }} }}",
            f"\t\tcost = {terms['admit_power']}", "\t\tfire_only_once = no", f"\t\tdays_re_enable = {terms['admit_cooldown']}",
            "\t\tcomplete_effect = {", f"\t\t\tadd_to_variable = {{ var = {legit} value = -{terms['admit_cost']} }}",
            f"\t\t\tclamp_variable = {{ var = {legit} min = 0 max = 100 }}",
            f"\t\t\tcustom_effect_tooltip = {p}_tt_columbus_convention",
            "\t\t\thidden_effect = {", *[ask_one] * terms["admit_at_once"], "\t\t\t}",
            "\t\t}", "\t\tai_will_do = { base = 20 }", "\t}"]
    c.loc += [f' {admit}: "Seat the States at Columbus"',
              f' {p}_tt_columbus_eligible: "A state that has stood with the Union long enough, and is governed as Ohio is, can be asked"',
              f' {p}_tt_columbus_convention: "Up to §Y{terms["admit_at_once"]}§! states are asked to enter the Union, our allies first. Each decides for itself."',
              f' {admit}_desc: "Set out chairs in the statehouse for up to {terms["admit_at_once"]} states, and ask each to enter the Restored '
              f'Union. We can ask states that have recognized Columbus for {terms["admit_recognised_days"] // 365} years, or for '
              f'{terms["admit_member_days"] // 365} if they are in our compact. If Washington has fallen, the states that recognized it '
              f'count as well. A convention costs {terms["admit_cost"]} legitimacy whoever accepts, and can be called every {terms["admit_cooldown"]} days."']
    dec.append("}")
    text = "\n".join(dec)
    c.emit(f"common/decisions/{p}_columbus.txt", text + "\n")
    c.check_script(text, "tools/columbus.py decisions")

    # ------------------------------------------------ the states' decision ----
    scat = f"{p}_washington_category"   # one heading for both claims to the Union; tools/federal.py writes it
    home = c.blocs["nations"].get(OHI, {}).get("home")
    valley = sorted(t for t, n in c.blocs["nations"].items() if home and n.get("home") == home and t != OHI and t in c.nations)
    valley_or = "OR = { " + " ".join(f"tag = {t}" for t in valley) + " }" if valley else "always = no"
    sdec = f"{p}_recognise_columbus_decision"
    sd = [f"{scat} = {{", f"\t{sdec} = {{", "\t\ticon = generic_political_discourse",
          f"\t\tallowed = {{ NOT = {{ tag = {OHI} }} }}",
          f"\t\tvisible = {{ country_exists = {OHI} {OHI} = {{ has_country_flag = {begun} }} NOT = {{ has_country_flag = {rec} }} }}",
          f"\t\tavailable = {{ if = {{ limit = {{ country_exists = {FED} }} NOT = {{ has_country_flag = {p}_recognises_washington }} }} }}",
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
    c.loc += [f' {sdec}: "Recognize the Columbus Restoration"',
              f' {sdec}_desc: "Send delegates to Columbus and recognize Ohio\'s restoration as the lawful keeper of the Union\'s forms. '
              f'We cannot then recognize Washington."']

    # -------------------------------------------------------------- events ----
    def event(n: int, pic: str, options: list[list[str]], when: str = "") -> str:
        lines = ["country_event = {", f"\tid = {ns}.{n}", f"\ttitle = {ns}.{n}.t", f"\tdesc = {ns}.{n}.d",
                 f"\tpicture = {pic}", "\tis_triggered_only = yes", *([f"\t{when}"] if when else [])]
        for i, (chance, *eff) in enumerate(options):
            key = f"{ns}.{n}.{'abc'[i]}"
            lines += ["\toption = {", f"\t\tname = {key}", f"\t\tai_chance = {{ {chance} }}", *[f"\t\t{e}" for e in eff if e], "\t}"]
        return "\n".join(lines + ["}\n"])

    submit = ("if = { limit = { is_faction_leader = yes } dismantle_faction = yes } "
              "else_if = { limit = { is_in_faction = yes } leave_faction = yes }")
    ev = [f"add_namespace = {ns}\n",
          event(1, "GFX_report_event_generic_conference", [
              ["base = 60 modifier = { factor = 0.3 has_country_flag = dsa_agenda_build_bloc }",
               f"trigger = {{ is_in_faction = no NOT = {{ {p}_at_war_abroad = yes }} {OHI} = {{ is_faction_leader = yes }} }}",
               f"{OHI} = {{ add_to_faction = ROOT }}", add(3), log("joined the Columbus Compact [ROOT.GetTag]")],
              ["base = 40"]]),
          event(2, "GFX_report_event_generic_parliament", [["base = 1"]]),
          event(3, "GFX_report_event_generic_parliament", [
              # The Concord of the Restorations (Ohio's tree) inclines both sides to merge; a player still decides.
              [f"base = 20 modifier = {{ factor = 3 strength_ratio = {{ tag = FROM ratio < 0.5 }} }} "
               f"modifier = {{ factor = 0.3 strength_ratio = {{ tag = FROM ratio > 1.5 }} }} "
               f"modifier = {{ factor = 10 has_global_flag = {concord} }}", submit,
               "FROM = { add_to_faction = ROOT }", f"if = {{ limit = {{ tag = {OHI} }} clr_country_flag = {begun} }}",
               log("submitted to the other restoration [ROOT.GetTag]")],
              [f"base = 40 modifier = {{ factor = 0.1 has_global_flag = {concord} }}", "create_wargoal = { type = topple_government target = FROM }",
               "FROM = { create_wargoal = { type = topple_government target = ROOT } }",
               log("refused the other restoration [ROOT.GetTag]")]]),
          # Admission to the Columbus Union, with the weights Washington's offer has (tools/federal.py).
          event(5, "GFX_report_event_generic_parliament", [
              ["base = 2 modifier = { add = 58 has_country_flag = dsa_agenda_restore } "
               "modifier = { add = 15 OR = { has_country_flag = dsa_agenda_survive has_country_flag = dsa_agenda_join_bloc } } "
               f"modifier = {{ add = 15 date > 1940.1.1 is_in_faction_with = {OHI} }} modifier = {{ add = 20 is_subject_of = {OHI} }} "
               f"modifier = {{ factor = 2 has_country_flag = {p}_threatened NOT = {{ has_country_flag = {p}_fears_{OHI} }} }} "
               f"modifier = {{ factor = 0.6 has_country_flag = {p}_fears_{OHI} }} modifier = {{ factor = 2 has_stability < 0.3 }} modifier = {{ factor = 0.3 has_country_flag = {p}_rejoined }}",
               log("admitted to the Columbus Union [ROOT.GetTag]"),
               f"every_owned_state = {{ limit = {{ is_core_of = ROOT }} add_core_of = {OHI} }}",
               by_consent(p, f"{OHI} = {{ annex_country = {{ target = ROOT transfer_troops = yes }} }}")],
              ["base = 40", log("declined admission to the Columbus Union [ROOT.GetTag]"),
               f"set_country_flag = {{ flag = {p}_columbus_declined value = 1 days = {terms['admit_declined_days']} }}"]],
                f"trigger = {{ country_exists = {OHI} {p}_may_enter_columbus = yes OR = {{ is_subject = no is_subject_of = {OHI} }} }}")]
    # The question waits until neither Union is at war: nobody can join a faction then, and in run 1.1b Washington gave up
    # its Compact for a merger with an Ohio it was fighting, and joined nothing. Hidden, on the one that proclaimed.
    claims = f"{OHI} = {{ has_country_flag = {begun} }}"
    ask = lambda me, other, still: (f"if = {{ limit = {{ tag = {me} country_exists = {other} NOT = {{ is_in_faction_with = {other} }} {still} }} "
                             f"if = {{ limit = {{ has_war = no {other} = {{ has_war = no }} }} {other} = {{ country_event = {{ id = {crisis} }} }} }} "
                             f"else = {{ country_event = {{ id = {ns}.4 days = 30 }} }} }}")
    ev.append("\n".join(["country_event = {", f"\tid = {ns}.4", "\thidden = yes", "\tis_triggered_only = yes", "\timmediate = {",
                         f"\t\t{ask(OHI, FED, '')}", f"\t\t{ask(FED, OHI, claims)}", "\t}", "}\n"]))
    text = "\n".join(ev)
    c.emit(f"events/{ns}.txt", text)
    c.check_script(text, "tools/columbus.py events")
    c.known_events.update({f"{ns}.{n}" for n in range(1, 6)})
    c.loc += [f' {ns}.1.t: "The Columbus Compact"',
              f' {ns}.1.d: "Columbus has convened a compact of the states that recognize its restoration, and invites us in: '
              f'a common defense under the Union\'s old forms, with Ohio\'s Guard and Ohio\'s steel behind it."',
              f' {ns}.1.a: "Join the Compact."', f' {ns}.1.b: "Not yet."',
              f' {ns}.2.t: "The Union Proclaimed in Columbus"',
              f' {ns}.2.d: "Ohio has declared the Union restored under its old forms, with its capital at Columbus. It claims '
              f'no state that has not consented, but every state must now decide which Union, if any, it belongs to."',
              f' {ns}.2.a: "Two Unions, then."',
              f' {ns}.3.t: "A Rival Union"',
              f' {ns}.3.d: "[From.GetNameDefCap] has proclaimed the Union restored, and there cannot be two. We can bring our '
              f'compact into theirs, Washington as the capital of an Ohio-led Union or Ohio as the first state of Washington\'s, '
              f'or we can refuse, and the continent will see which Union has the stronger claim."',
              f' {ns}.3.a: "Merge into their Union."', f' {ns}.3.b: "There is only one Union, and it is ours."',
              f' {ns}.5.t: "A Chair in the Statehouse"',
              f' {ns}.5.d: "Columbus invites us to enter the Restored Union as a state of it. Our Guard, our counties and our '
              f'courts would come under one government again, though not in the old capital: the Senate would meet up the stairs from '
              f'the Ohio legislature, and share its cloakroom.\\n\\nThe letter says that a chair with our name on it has already been set out. '
              f'Our own legislators would like to know who paid for it."',
              f' {ns}.5.a: "Take the chair."', f' {ns}.5.b: "Leave it empty for now."']

    # The Columbus Union's name and flag (Ohio's own).
    for ideo, full in {"democratic": "Restored Union", "neutrality": "Union of the States",
                       "fascism": "American Union", "communism": "Union of American Commonwealths"}.items():
        c.loc += [f' {union}_{ideo}: "{full}"', f' {union}_{ideo}_DEF: "the {full}"', f' {union}_{ideo}_ADJ: "Unionist"']
    c.loc += [f' {union}: "Restored Union"', f' {union}_DEF: "the Restored Union"', f' {union}_ADJ: "Unionist"']
    for sub in ("", "medium/", "small/"):
        flag = ROOT / "assets" / "flags" / sub / f"{OHI}.tga"
        if flag.exists():
            c.emit(f"gfx/flags/{sub}{union}.tga", flag.read_bytes())
