"""The Canadian breakaways and free cities (docs/design/canada_breakaways.md), from data/breakaways.toml.

The American secession system (tools/secessions.py) belongs to state nations and ends in a rising. This is the smaller
Canadian one beside it: nobody goes to war over a province's region. Each breakaway has a strength (dsa_br_<tag>, 0 to
100) on the province that would lose it. Each month its causes move it, while its `needs` are met; otherwise it fades.
At the threshold the region may ask to go (event dsa_breakaway.<n>), once in a game. The province, a human player
always deciding, grants home rule, lets the region go, or refuses; a strong movement answers a refusal by stopping work.

Writes, through the content builder:
  common/scripted_effects/dsa_breakaways_effects.txt    monthly update, release, start, questions sent to the old province
  common/scripted_triggers/dsa_breakaways_triggers.txt  dsa_br_is_breakaway, dsa_br_is_free_city, dsa_br_host_*
  common/on_actions, common/decisions, common/dynamic_modifiers, common/autonomous_states, events/dsa_breakaway.txt
  the new countries: tags, map colours, history, militia, names, flags
What the new countries decide for themselves is in data/world/breakaways.toml and data/events/breakaways.toml.
Flags on the province: dsa_br_<tag>_home_rule (a year's peace), _granted, _settled, _lost. Global: dsa_br_<tag>_born.
"""
from __future__ import annotations

import math
import re
import tomllib

import canada
from common import DATA, IDEOLOGIES, VANILLA_TAGS

KEYWORDS = {"NOT", "AND", "ALL", "ANY", "LOG", "NUL", "CON", "PRN", "AUX"}   # script words and names Windows keeps for itself
CHARTERED, COLONY = "autonomy_dsa_chartered", "autonomy_dsa_crown_colony"


def load() -> dict:
    """data/breakaways.toml, with the defaults filled in for each country."""
    with open(DATA / "breakaways.toml", "rb") as fh:
        table = tomllib.load(fh)
    table["nations"] = {t: table["defaults"] | n for t, n in table["nations"].items()}
    return table


def article(full: str) -> str:
    return f"the {full}" if re.match(r"(Province|Free|State|Workers'|Crown|Council|Chartered|Commonwealth|Port|Miners'|Citizens'|Open|City|Northern|Emergency)\b",
                                     full) else full


def build(c) -> None:
    """Writes the movements (effects, triggers, decisions, events, autonomy) and then the countries themselves: definition,
    history, starting units, flag, tag and names. Checks each country's land, host and names first."""
    from secessions import FLAG_SIZES, name_list_body, tga
    table = load()
    s, nations = table["settings"], table["nations"]
    provinces = canada.load()
    techs = provinces["defaults"]["technologies"]
    p, ns = c.prefix, f"{c.prefix}_breakaway"
    vanilla = set(VANILLA_TAGS.read_text(encoding="utf-8").split())
    seats = {sid: re.search(r"provinces\s*=\s*\{([^}]*)\}", raw.decode("latin-1"))[1].split() for sid, (_, raw) in c.state_text.items()}
    movements = {t: n for t, n in nations.items() if n.get("needs")}      # Columbia comes by treaty and has none

    def var(tag: str) -> str:
        return f"{p}_br_{tag.lower()}"

    def flag(tag: str, what: str) -> str:
        return f"{p}_br_{tag.lower()}_{what}"

    def log(text: str) -> str:
        return f'log = "DSA-LOG [GetDateText] breakaway {text}"'

    # --------------------------------------------------------------- checks ----
    for tag, n in nations.items():
        where = f"data/breakaways.toml: {tag}"
        host = provinces["nations"].get(n["host"])
        if not re.fullmatch(r"[A-Z][A-Z0-9]{2}", tag) or tag in vanilla | set(c.nations) | set(provinces["nations"]) | KEYWORDS:
            c.errors.append(f"{where}: the tag is taken, or is a word of the script")
        if not host or not set(n["states"]) <= set(host["states"]):
            c.errors.append(f"{where}: {n['host']} does not hold {n['states']} at the start")
            continue
        if n.get("needs") and (n["host_capital"] not in host["states"] or n["host_capital"] in n["states"]):
            c.errors.append(f"{where}: host_capital must be a region {n['host']} keeps")
        if sum(n["popularities"].values()) != 100 or not n["popularities"].get(n["ruling_party"]):
            c.errors.append(f"{where}: popularities must add up to 100 and include the ruling party")
        if set(n["names"]) != set(IDEOLOGIES) or not n.get("flag_source"):
            c.errors.append(f"{where}: needs a name for each ideology, and a flag_source")
        for name, place, template in n["militia"]:
            if not any(str(place) in seats[sid] for sid in n["states"]) or template not in canada.TEMPLATES:
                c.errors.append(f"{where}: {name} is outside its land or has no template")
        for key in ("granted", "gone", "heir"):
            c.check_script(n.get(key, ""), f"{where} {key}")
        for cause in n.get("cause", []):
            c.check_script(cause["when"], f"{where} cause")
        if n.get("needs"):
            c.check_script(n["needs"], f"{where} needs")
    if c.errors:
        return
    order = list(movements)
    loc = c.loc
    loc += [f' {k}: "{v}"' for k, v in table["loc"].items()]

    # ------------------------------------------------------------ triggers ----
    def each(tags, body=lambda t: "") -> str:
        return "OR = { " + " ".join(f"AND = {{ original_tag = {t} {body(t)} }}" for t in tags) + " }"

    cities = [t for t, n in nations.items() if n["kind"] == "city"]
    hosts = list(dict.fromkeys(n["host"] for n in movements.values()))

    def heir_holds(n: dict) -> str:
        return f"NOT = {{ country_exists = {n['host']} }} {n['host_capital']} = {{ owner = {{ {n['heir']} }} }}"

    def old_exists(tag: str) -> str:
        n = nations[tag]
        return f"OR = {{ country_exists = {n['host']} AND = {{ {heir_holds(n)} }} }}" if n.get("heir") else f"country_exists = {n['host']}"

    def left_prev(tag: str) -> str:
        n = nations[tag]
        own = f"PREV = {{ original_tag = {n['host']} }}"
        return own if not n.get("heir") else (f"OR = {{ {own} AND = {{ NOT = {{ country_exists = {n['host']} }} "
                                              f"PREV = {{ owns_state = {n['host_capital']} {n['heir']} }} }} }}")

    def supplier_exists(tag: str) -> str:
        n = nations[tag]
        first = f"country_exists = {n['supplier']} NOT = {{ has_war_with = {n['supplier']} }}"
        return first if not n.get("supplier_else") else (f"OR = {{ AND = {{ {first} }} AND = {{ NOT = {{ country_exists = {n['supplier']} }} "
                                                         f"country_exists = {n['supplier_else']} NOT = {{ has_war_with = {n['supplier_else']} }} }} }}")

    tri = {
        "br_is_breakaway": "OR = { " + " ".join(f"original_tag = {t}" for t in nations) + " }",
        "br_is_free_city": "OR = { " + " ".join(f"original_tag = {t}" for t in cities) + " }",
        "br_is_host": "OR = { " + " ".join(f"original_tag = {t}" for t in hosts) + " }",
        "br_old_province_exists": each(movements, old_exists),
        # In a list of countries, those that left the country asking.
        "br_left_prev": each(movements, left_prev),
        "br_supplier_exists": each(cities, supplier_exists),
    }
    text = "\n".join(f"{p}_{k} = {{\n\t{v}\n}}\n" for k, v in tri.items())
    c.check_script(text, "tools/breakaways.py triggers")
    c.emit(f"common/scripted_triggers/{p}_breakaways_triggers.txt", "# Generated by tools/breakaways.py. Do not edit.\n\n" + text)

    # A province that voted itself into a union is gone, and whoever holds its capital by that vote answers for it (`heir`).
    def ask_old(tag: str, body: str) -> str:
        n = nations[tag]
        first = f"if = {{ limit = {{ country_exists = {n['host']} }} {n['host']} = {{ {body} }} }}"
        return first + (f" else_if = {{ limit = {{ {heir_holds(n)} }} {n['host_capital']} = {{ owner = {{ {body} }} }} }}" if n.get("heir") else "")

    def ask_supplier(tag: str, body: str) -> str:
        n = nations[tag]
        first = f"if = {{ limit = {{ country_exists = {n['supplier']} }} {n['supplier']} = {{ {body} }} }}"
        return first + (f" else_if = {{ limit = {{ country_exists = {n['supplier_else']} }} {n['supplier_else']} = {{ {body} }} }}" if n.get("supplier_else") else "")

    # ------------------------------------------------------------- effects ----
    eff = []
    monthly = []
    for tag, n in movements.items():
        v, region = var(tag), n["states"][0]
        clamp = f"clamp_variable = {{ var = {v} min = 0 max = 100 }}"
        grow = [f"if = {{ limit = {{ {q['when'].strip()} }} add_to_variable = {{ var = {v} value = {q['amount']} }} }}" if q["amount"] > 0 else
                f"if = {{ limit = {{ {q['when'].strip()} }} subtract_from_variable = {{ var = {v} value = {-q['amount']} }} }}" for q in n["cause"]]
        monthly += [f"\tif = {{ limit = {{ original_tag = {n['host']} owns_state = {region} NOT = {{ has_global_flag = {flag(tag, 'born')} }} "
                    f"NOT = {{ has_country_flag = {flag(tag, 'settled')} }} }}",
                    f"\t\tif = {{ limit = {{ {n['needs'].strip()} }}", *[f"\t\t\t{g}" for g in grow], "\t\t}",
                    f"\t\telse = {{ subtract_from_variable = {{ var = {v} value = {s['fade']} }} }}",
                    f"\t\t{clamp}",
                    f"\t\tif = {{ limit = {{ date > {s['earliest']} check_variable = {{ {v} > {s['threshold'] - 1} }} {n['needs'].strip()} "
                    f"owns_state = {n['host_capital']} has_capitulated = no NOT = {{ has_country_flag = {flag(tag, 'home_rule')} }} "
                    f"NOT = {{ has_country_flag = {flag(tag, 'pending')} }} }}",
                    f"\t\t\trandom = {{ chance = {s['chance']} country_event = {{ id = {ns}.{order.index(tag) + 1} }} }}",
                    "\t\t}", "\t}"]
    eff.append(f"{p}_breakaways_monthly = {{\n" + "\n".join(monthly) + "\n}\n")

    for tag, n in nations.items():
        ideo = n["ruling_party"]
        spirits = " ".join(f"if = {{ limit = {{ NOT = {{ has_idea = {i} }} }} add_ideas = {i} }}" for i in c.start_ideas.get(tag, []))
        eff.append("\n".join([
            f"{p}_br_start_{tag.lower()} = {{",
            f"\tset_capital = {{ state = {n['states'][0]} }}",
            f"\tset_politics = {{ ruling_party = {ideo} elections_allowed = {'yes' if n['elections_allowed'] else 'no'} }}",
            f"\tset_popularities = {{ {' '.join(f'{k} = {x}' for k, x in n['popularities'].items())} }}",
            f"\t{p}_promote_real_leader = yes", f"\t{spirits}",
            f"\tadd_timed_idea = {{ idea = {p}_br_first_year_spirit days = {s['first_year_days']} }}",
            f'\tload_oob = "{tag}_start"',
            f"\tadd_equipment_to_stockpile = {{ type = infantry_equipment_0 amount = {s['rifles']} producer = {tag} }}",
            f"\tset_variable = {{ {p}_city_stores = {s['stores']} }}" if n["kind"] == "city" else "",
            f"\tset_global_flag = {flag(tag, 'born')}",
            f"\tcountry_event = {{ id = {n['first_event']} days = 2 }}" if n.get("first_event") else "", "}\n"]))
    for tag, n in movements.items():
        host, cap = n["host"], n["host_capital"]
        people = [(entry.split(" > ") + [None])[:2] for entry in n.get("retire", [])]
        retire, ours = [], []
        for cid, own in people:
            rules = f"has_country_leader = {{ character = {cid} ruling_only = yes }}"
            retire.append(f"if = {{ limit = {{ has_character = {cid}{f' NOT = {{ {rules} }}' if own else ''} }} retire_character = {cid} set_country_flag = {cid}_arrived }}")
            if own:
                ours.append(f"if = {{ limit = {{ {rules} }} {tag} = {{ retire_character = {own} }} }}")
        for cid in [x for pair in people for x in pair if x]:
            if cid not in c.known_characters:
                c.errors.append(f"data/breakaways.toml: {tag} retires {cid}, who is not in data/characters")
        lines = [f"custom_effect_tooltip = {p}_br_tt_go_{tag.lower()}", f"add_stability = -{s['let_go_stability']}", "hidden_effect = {", *retire,
                 *([n["gone"]] if n.get("gone") else [])]
        lines += [f"if = {{ limit = {{ {sid} = {{ is_owned_by = ROOT is_capital = yes }} }} set_capital = {{ state = {cap} remember_old_capital = no }} }}"
                  for sid in n["states"]]
        lines += [f"if = {{ limit = {{ owns_state = {sid} }} {sid} = {{ add_core_of = {tag} }} }}" for sid in n["states"]]
        lines += [f"release = {tag}",
                  # The province gives up its claim, and neither side may turn on the other.
                  *[f"if = {{ limit = {{ {tag} = {{ owns_state = {sid} }} }} {sid} = {{ remove_core_of = {host} }} }}" for sid in n["states"]],
                  f"diplomatic_relation = {{ country = {tag} relation = non_aggression_pact active = yes }}",
                  f"{tag} = {{ {p}_br_start_{tag.lower()} = yes }}", *ours,
                  f"set_country_flag = {flag(tag, 'lost')}", f"set_variable = {{ var = {var(tag)} value = 0 }}",
                  log(f"{host} lets {tag} go"), f"{tag} = {{ {p}_hl_country = yes }}", "}"]
        eff.append(f"{p}_br_release_{tag.lower()} = {{\n" + "\n".join("\t" + x for x in lines) + "\n}\n")
        loc.append(f' {p}_br_tt_go_{tag.lower()}: "§Y{n["region"]}§! becomes a country of its own, §Y{article(n["names"][ideo_of(n)])}§!, with its '
                   f'factories and its people. It does not become our enemy."')

    # Questions that go to another country, whoever that is for this one.
    def ask(name: str, tags, to, event: str, days: int) -> None:
        eff.append(f"{p}_br_{name} = {{\n" + "\n".join(
            f"\tif = {{ limit = {{ original_tag = {t} }} {to(t, f'country_event = {{ id = {event} days = {days} }}')} }}" for t in tags) + "\n}\n")
    ask("ask_for_a_charter", movements, ask_old, f"{p}_br_letter.1", 5)
    ask("ask_the_province_for_food", cities, ask_old, f"{p}_br_letter.20", 4)
    ask("ask_the_supplier", cities, ask_supplier, f"{p}_br_letter.21", 4)
    ask("tell_the_province", movements, ask_old, f"{p}_br_letter.13", 2)
    for name, body in {
            # Run by the new country: `PREV` is it.
            # A subject may not hold subjects, so a province still under Ottawa takes its region back inside Canada beside it.
            "become_chartered": "\n\t".join(
                f"if = {{ limit = {{ original_tag = {t} is_subject = no }} "
                + ask_old(t, f"if = {{ limit = {{ is_subject_of = CAN }} CAN = {{ set_autonomy = {{ target = {t} autonomy_state = {canada.PROVINCE} }} }} }} "
                             f"else_if = {{ limit = {{ is_subject = no }} set_autonomy = {{ target = {t} autonomy_state = {CHARTERED} }} }}") +
                f" if = {{ limit = {{ is_subject = yes }} set_country_flag = {p}_br_chartered }} }}" for t in movements),
            # As dsa_ca_leave does for a province: out of the overlord, out of the alliance that came with
            # Canada or the Crown, and out of the overlord's wars.
            "leave_overlord": "\n\t".join([
                "if = { limit = { is_subject = yes } OVERLORD = { save_event_target_as = dsa_br_overlord "
                "set_autonomy = { target = PREV autonomy_state = autonomy_free } } "
                "if = { limit = { is_in_faction = yes } leave_faction = yes } "
                "every_enemy_country = { limit = { has_war_with = event_target:dsa_br_overlord } white_peace = { tag = PREV } } }",
                *[f"clr_country_flag = {p}_br_{x}" for x in ("chartered", "in_canada", "colony", "new_here")],
                *[f"if = {{ limit = {{ has_idea = {p}_br_{x}_spirit }} remove_ideas = {p}_br_{x}_spirit }}"
                  for x in ("charter", "province_of_canada", "crown_colony")]]),
            # Run by a province with chartered regions, before it becomes a subject again (letter 18) or is no more (letter 19). A subject
            # may hold no subjects and a country that is gone can keep no charter, so each region is free first and then chooses.
            **{name: f"hidden_effect = {{ every_subject_country = {{ limit = {{ {p}_br_is_breakaway = yes has_country_flag = {p}_br_chartered }} "
                     f"{p}_br_leave_overlord = yes country_event = {{ id = {p}_br_letter.{n} days = 2 }} }} }}"
               for name, n in (("charters_before_canada", 18), ("charters_before_union", 19))},
            # Run by a province that has just left Canada: a region with a charter from it still sits beside its empty chair, and chooses.
            "charters_after_canada": f"hidden_effect = {{ every_other_country = {{ limit = {{ {p}_br_is_breakaway = yes has_country_flag = {p}_br_chartered is_subject_of = CAN "
                                     f"{p}_br_left_prev = yes }} country_event = {{ id = {p}_br_letter.28 days = 2 }} }} }}",
    }.items():
        eff.append(f"{p}_br_{name} = {{\n\t{body}\n}}\n")
    body = "\n".join(eff)
    c.check_script(re.sub(r"(?m)^\w+ = \{$", "if = {", body), "tools/breakaways.py effects")
    c.emit(f"common/scripted_effects/{p}_breakaways_effects.txt", "# Generated by tools/breakaways.py. Do not edit.\n\n" + body)

    c.emit(f"common/on_actions/{p}_breakaways.txt", "# Generated by tools/breakaways.py. Do not edit.\n\non_actions = {\n"
           f"\ton_monthly = {{\n\t\teffect = {{\n\t\t\tif = {{ limit = {{ {p}_br_is_host = yes }} {p}_breakaways_monthly = yes }}\n\t\t}}\n\t}}\n"
           f"\ton_government_change = {{\n\t\teffect = {{\n\t\t\tif = {{ limit = {{ {p}_br_is_breakaway = yes }} {p}_promote_real_leader = yes }}\n\t\t}}\n\t}}\n}}\n")
    c.emit(f"common/dynamic_modifiers/{p}_breakaways.txt",
           f"{p}_br_home_rule_modifier = {{\n\ticon = GFX_idea_generic_political_support\n\tlocal_factories = -0.15\n\trecruitable_population_factor = -0.2\n}}\n\n"
           f"{p}_br_stopped_modifier = {{\n\ticon = GFX_idea_FRA_factory_strikes\n\tlocal_factories = -0.6\n\tlocal_resources_factor = -0.6\n"
           "\trecruitable_population_factor = -0.5\n}\n")
    loc += [f' {p}_br_home_rule_modifier: "Home Rule"', f' {p}_br_stopped_modifier: "The Stay-at-Home"']

    # Two ways to belong without being swallowed: a charter under the old province, and a colony of the Crown.
    for aid, name, desc, over in (
            (CHARTERED, "Chartered", "It governs itself under a charter that the province has signed and cannot change alone.",
             "OR = { " + " ".join(f"tag = {h}" for h in [*hosts, *table["heirs"]]) + " }"),
            (COLONY, "Crown Colony", "A governor from London signs what its own council has decided.", "tag = ENG")):
        c.emit(f"common/autonomous_states/{aid.removeprefix('autonomy_')}.txt", "\n".join([
            "# Generated by tools/breakaways.py. Do not edit.", "autonomy_state = {", f"\tid = {aid}", "\tdefault = no", "\tis_puppet = yes",
            "\tmin_freedom_level = 0", "\tmanpower_influence = 0.1", "\trule = {", '\t\tdesc = "RULE_DESC_IS_A_SUBJECT"',
            "\t\tcan_not_declare_war = yes", "\t\tcan_decline_call_to_war = yes", "\t\tcan_be_spymaster = no", "\t}",
            "\tmodifier = {", "\t\tautonomy_manpower_share = 0.0", "\t\textra_trade_to_overlord_factor = 0.25",
            "\t\toverlord_trade_cost_factor = -0.25", "\t}", "\tai_subject_wants_higher = { factor = 0 }", "\tai_overlord_wants_lower = { factor = 0 }",
            "\tai_overlord_wants_garrison = { always = no }", f"\tallowed = {{ OVERLORD = {{ {over} }} }}",
            "\tuse_for_peace_conference_weight = { base = 0 }", "\tcan_take_level = { always = no }", "\tcan_lose_level = { always = no }", "}", ""]))
        loc += [f' {aid}: "{name}"', f' {aid}_desc: "{desc}"']

    # ----------------------------------------------------------- decisions ----
    cat = f"{p}_br_regions_category"
    c.emit(f"common/decisions/categories/{p}_breakaways.txt",
           f"{cat} = {{\n\ticon = GFX_decision_category_generic_independence\n\tallowed = {{ {tri['br_is_host']} }}\n}}\n")
    loc += [f' {cat}: "Parts of the Province"',
            f' {cat}_desc: "If the country can come apart, so can we. Each figure is how many people in that place would now go, out of 100. At '
            f'§Y{s["threshold"]}§! they may ask, and every answer will be ours to give. Money and a fair hearing bring the figure down. '
            f'The police do not."']
    dec = [f"{cat} = {{"]
    ev = [f"add_namespace = {ns}\n"]
    for i, (tag, n) in enumerate(movements.items(), 1):
        host, v, region, low, m = n["host"], var(tag), n["states"][0], tag.lower(), n["movement"]
        clamp = f"clamp_variable = {{ var = {v} min = 0 max = 100 }}"
        here = f"owns_state = {region} NOT = {{ has_country_flag = {flag(tag, 'settled')} }} NOT = {{ has_global_flag = {flag(tag, 'born')} }}"
        dec += [f"\t{p}_br_listen_{low} = {{", "\t\ticon = generic_political_discourse", f"\t\tallowed = {{ original_tag = {host} }}",
                f"\t\tvisible = {{ {here} check_variable = {{ {v} > {s['show_at'] - 1} }} }}", f"\t\tcost = {s['listen_cost']}", "\t\tfire_only_once = no",
                f"\t\tdays_re_enable = {s['listen_days']}", "\t\tcomplete_effect = {", f"\t\t\tcustom_effect_tooltip = {p}_br_tt_listen",
                f"\t\t\thidden_effect = {{ subtract_from_variable = {{ var = {v} value = {s['listen_amount']} }} {clamp} }}",
                f"\t\t\t{log(f'{host} spends money on {tag}')}", "\t\t}",
                f"\t\tai_will_do = {{ base = 0 modifier = {{ add = {s['ai_listen']} check_variable = {{ {v} > 34 }} has_political_power > 80 }} }}", "\t}",
                f"\t{p}_br_settle_{low} = {{", "\t\ticon = generic_form_nation", f"\t\tallowed = {{ original_tag = {host} }}",
                f"\t\tvisible = {{ {here} has_country_flag = {flag(tag, 'granted')} }}", f"\t\tcost = {s['settle_cost']}", "\t\tfire_only_once = yes",
                "\t\tcomplete_effect = {", f"\t\t\tcustom_effect_tooltip = {p}_br_tt_settle",
                f"\t\t\thidden_effect = {{ set_country_flag = {flag(tag, 'settled')} set_variable = {{ var = {v} value = 0 }} }}",
                "\t\t\tadd_stability = 0.05", f"\t\t\t{log(f'{host} settles with {tag}')}", "\t\t}", f"\t\tai_will_do = {{ base = {s['ai_settle']} }}", "\t}"]
        loc += [f' {p}_br_listen_{low}: "Roads and a Hearing for {n["region"]} ([?{v}|0])"', f' {p}_br_listen_{low}_desc: "{m["desc"]}"',
                f' {p}_br_settle_{low}: "A Charter for {n["region"]}"',
                f' {p}_br_settle_{low}_desc: "Home rule was lent for a year. Put it into an act, with the revenue to pay for it, and the question is closed."']
        ai_go = (f"base = {s['ai_let_go']} modifier = {{ factor = 3 has_stability < 0.35 }} modifier = {{ factor = 3 has_war = yes }} "
                 f"modifier = {{ factor = 3 has_country_flag = {flag(tag, 'granted')} }}")
        # What a region does when it is refused. Halifax is not asked for by its people but by two governments with ships.
        ev.append("\n".join([
            "country_event = {", f"\tid = {ns}.{i}", f"\ttitle = {ns}.{i}.t", f"\tdesc = {ns}.{i}.d", f"\tpicture = GFX_report_event_generic_{m['picture']}",
            "\tis_triggered_only = yes", f"\ttrigger = {{ {here} }}",
            f"\timmediate = {{ set_country_flag = {{ flag = {flag(tag, 'pending')} value = 1 days = 60 }} {log(f'{tag} asks {host} at [?{v}]')} }}",
            # Home rule first: it is what the game picks for a player who lets the event time out.
            "\toption = {", f"\t\tname = {ns}.{i}.a",
            f"\t\tai_chance = {{ base = {s['ai_home_rule']} modifier = {{ factor = 0.3 has_country_flag = {flag(tag, 'granted')} }} }}",
            f"\t\tadd_political_power = -{s['home_rule_cost']}", *([f"\t\t{n['granted']}"] if n.get("granted") else []), f"\t\tcustom_effect_tooltip = {p}_br_tt_home_rule",
            f"\t\thidden_effect = {{ subtract_from_variable = {{ var = {v} value = {s['home_rule_amount']} }} {clamp} "
            f"set_country_flag = {{ flag = {flag(tag, 'home_rule')} value = 1 days = 365 }} set_country_flag = {flag(tag, 'granted')} }}",
            *[f"\t\t{sid} = {{ add_dynamic_modifier = {{ modifier = {p}_br_home_rule_modifier days = 730 }} }}" for sid in n["states"]],
            f"\t\t{log(f'{host} grants {tag} home rule')}", "\t}",
            "\toption = {", f"\t\tname = {ns}.{i}.b", f"\t\tai_chance = {{ {ai_go} }}", f"\t\t{p}_br_release_{low} = yes", "\t}",
            "\toption = {", f"\t\tname = {ns}.{i}.c", f"\t\ttrigger = {{ check_variable = {{ {v} < {s['stop_at']} }} }}",
            f"\t\tai_chance = {{ base = {s['ai_refuse']} }}", f"\t\tadd_stability = -{s['refuse_stability']}",
            f"\t\thidden_effect = {{ subtract_from_variable = {{ var = {v} value = {s['refuse_amount']} }} {clamp} }}",
            f"\t\t{log(f'{host} refuses {tag}')}", "\t}",
            "\toption = {", f"\t\tname = {ns}.{i}.e", f"\t\ttrigger = {{ check_variable = {{ {v} > {s['stop_at'] - 1} }} }}",
            f"\t\tai_chance = {{ base = {s['ai_refuse'] // 2} }}", f"\t\tadd_stability = -{s['refuse_stability']}",
            f"\t\tset_country_flag = {{ flag = {flag(tag, 'home_rule')} value = 1 days = 365 }}",
            *[f"\t\t{sid} = {{ add_dynamic_modifier = {{ modifier = {p}_br_stopped_modifier days = 365 }} }}" for sid in n["states"]],
            f"\t\t{log(f'{host} refuses {tag}, which stops work')}", "\t}", "}\n"]))
        loc += [f' {ns}.{i}.t: "{m["title"]}"', f' {ns}.{i}.d: "{m["text"]}"', f' {ns}.{i}.a: "{m["home_rule"]}"', f' {ns}.{i}.b: "{m["let_go"]}"',
                f' {ns}.{i}.c: "{m["refuse"]}"', f' {ns}.{i}.e: "{m["refuse"]} {m.get("stop", "They will stop work.")}"']
    loc += [f' {p}_br_tt_listen: "The wish to go falls by §G{s["listen_amount"]}§!."',
            f' {p}_br_tt_settle: "§GThe question is closed.§! This region will not ask to leave again."',
            f' {p}_br_tt_home_rule: "The wish to go falls by §G{s["home_rule_amount"]}§!, and they will not ask again for a year. We may then make the arrangement permanent by decision."']
    dec.append("}")
    c.check_script("\n".join(dec), "tools/breakaways.py decisions")
    c.check_script("\n".join(ev), "tools/breakaways.py events")
    c.emit(f"common/decisions/{p}_breakaways.txt", "\n".join(dec) + "\n")
    c.emit(f"events/{p}_breakaway.txt", "\n".join(ev))
    c.known_events.update(f"{ns}.{i}" for i in range(1, len(order) + 1))

    # ------------------------------------------------------- the countries ----
    tags = []
    for tag, n in nations.items():
        file = f"{p}_" + re.sub(r"[^A-Za-z]", "", n["name"])
        tags.append(f'{tag} = "countries/{file}.txt"')
        c.emit(f"common/countries/{file}.txt", "graphical_culture = commonwealth_gfx\ngraphical_culture_2d = commonwealth_2d\n\n"
               f"color = rgb {{ {' '.join(map(str, n['color']))} }}\n")
        c.emit(f"history/units/{tag}_start.txt", canada.militia(n))
        c.emit(f"history/countries/{tag} - {re.sub(r'[^A-Za-z ]', '', n['name'])}.txt", (
            f"# Generated by tools/breakaways.py. {n['name']} exists only once {provinces['nations'][n['host']]['name']} has let it go.\n"
            f"capital = {n['states'][0]}\n\nset_research_slots = {n['research_slots']}\nset_stability = {n['stability']}\n"
            f"set_war_support = {n['war_support']}\nset_convoys = {n['convoys']}\n\n"
            "set_technology = {\n" + "".join(f"\t{t} = 1\n" for t in techs) + "}\n\n"
            f"set_politics = {{\n\truling_party = {n['ruling_party']}\n\tlast_election = \"1936.1.1\"\n\telection_frequency = 48\n"
            f"\telections_allowed = {'yes' if n['elections_allowed'] else 'no'}\n}}\n\n"
            "set_popularities = {\n" + "".join(f"\t{k} = {x}\n" for k, x in n["popularities"].items()) + "}\n\n"
            + "".join(line + "\n" for line in c.character_history.get(tag, [])) + provinces["defaults"]["history_script"]))
        for ideo in IDEOLOGIES:
            full = n["names"][ideo]
            loc += [f' {tag}_{ideo}: "{full}"', f' {tag}_{ideo}_DEF: "{article(full)}"', f' {tag}_{ideo}_ADJ: "{n["adjective"]}"']
        loc += [f' {tag}: "{n["name"]}"', f' {tag}_DEF: "{n["name"]}"', f' {tag}_ADJ: "{n["adjective"]}"']
        for sub, (w, h) in FLAG_SIZES.items():
            c.emit(f"gfx/flags/{sub}{tag}.tga", tga(w, h, flag_pixel(n["flag"], w / h)))
    c.emit(f"common/country_tags/{p}_breakaways.txt", "\n".join(tags) + "\n")
    body = name_list_body(c.game, "CAN")
    c.emit(f"common/names/{p}_breakaways_names.txt", "".join(f"{t} = {{{body}}}\n\n" for t in nations), bom=True)


def ideo_of(n: dict) -> str:
    return n["ruling_party"]


def flag_pixel(spec: dict, aspect: float):
    """An ensign as the provinces have, or a plain design: bands, a cross, waves at the foot, discs in the corners, a disc or a star."""
    if "ensign" in spec:
        return canada.flag_pixel({"field": spec["ensign"], "shield": spec["shield"], "chief": spec.get("chief", spec["shield"])}, aspect)
    field = tuple(spec.get("field", (255, 255, 255)))

    def pixel(u: float, v: float):
        colour = field
        if "vertical" in spec:
            bars = spec["vertical"]
            colour = tuple(bars[min(int(u * len(bars)), len(bars) - 1)])
        if "horizontal" in spec:
            bars = spec["horizontal"]
            colour = tuple(bars[min(int(v * len(bars)), len(bars) - 1)])
        if "waves" in spec and v > 0.66:
            if int((v - 0.66 + 0.02 * math.sin(u * 6 * math.pi)) / 0.085) % 2 == 0:
                colour = tuple(spec["waves"])
        if "cross" in spec and (abs(u - 0.5) * aspect < 0.09 or abs(v - 0.5) < 0.09):
            colour = tuple(spec["cross"])
        for i, spot in enumerate(spec.get("corners", [])):      # a disc in the middle of each quarter
            if math.hypot((u - 0.25 - 0.5 * (i % 2)) * aspect, v - 0.24 - 0.52 * (i // 2)) < 0.11:
                colour = tuple(spot)
        x, y = (u - spec.get("at", (0.5, 0.5))[0]) * aspect, v - spec.get("at", (0.5, 0.5))[1]
        if "disc" in spec and x * x + y * y < spec.get("size", 0.2) ** 2:
            colour = tuple(spec["disc"])
        if "star" in spec:
            r, a = math.hypot(x, y), math.atan2(x, -y) % (2 * math.pi / 5)
            if r < spec.get("size", 0.2) * star_edge(min(a, 2 * math.pi / 5 - a)):
                colour = tuple(spec["star"])
        return colour
    return pixel


def star_edge(a: float) -> float:
    """How far the edge of a five-pointed star of radius 1 is from its middle, at angle a from the nearest point."""
    inner, half = 0.382, math.pi / 5
    x1, y1, x2, y2 = 1.0, 0.0, inner * math.cos(half), inner * math.sin(half)      # from a point of the star to the next notch
    dx, dy = math.cos(a), math.sin(a)
    return (x1 * (y2 - y1) - y1 * (x2 - x1)) / (dx * (y2 - y1) - dy * (x2 - x1))
