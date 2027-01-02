"""Machine politics: a boss behind the governor (docs/standards.md section 9; design: docs/design/machines.md),
generated from data/machines.toml.

Every state with the `machine` trait has a machine, with a strength (variable dsa_machine, 0 to 100) and an exposure
(dsa_machine_exposure, 0 to 100). It lies dormant at the start, when the state's own starting spirit stands for it,
until a focus begins it (the shared tree's Feed the Organisation, or a state tree's own). An active machine gives
patronage (political power and quiet wards) at a price (padded contracts, and stability lost as its dealings come out),
through one dynamic modifier. The government can feed it, use it to get out the vote, or open its books, bring in the
merit system and indict the boss. Exposure is what makes an indictment stick: a machine left weaker than its exposure
is broken. The boss asks for things now and then, and a machine that survives an indictment fights back.

Writes:
  common/scripted_effects/dsa_machines.txt     the effects below, and dsa_machine_init and dsa_machine_update
  common/scripted_triggers/dsa_machines.txt    dsa_machine_active, dsa_machine_strong, dsa_machine_exposed
  common/dynamic_modifiers/dsa_machines.txt    "The Organization": patronage and its price
  common/decisions/dsa_machines.txt            the machine's decisions (and their category)
  events/dsa_machine.txt                       .1 the boss asks, .2 the organisation fights back, .3 the machine broken
  common/on_actions/dsa_machines.txt           on_startup: strengths; on_monthly: relief, fading exposure, demands

Effects for focuses and events (each shows its own tooltip, and does nothing in a state without a machine):
  dsa_machine_begin   the machine takes the state's patronage: active, at least begin_floor strong
  dsa_machine_feed    strength +feed          dsa_machine_starve   strength -starve (may break it)
  dsa_machine_expose  exposure +expose        dsa_machine_reform   the government turns reformer: strength -reform
  dsa_machine_rule    the machine is the government: patronage x rule_factor
  dsa_machine_break   the machine is broken
"""
from __future__ import annotations

import tomllib

from common import DATA, ROOT

IDEOLOGIES = ["democratic", "neutrality", "fascism", "communism"]


def build(c) -> None:
    """Writes the effects, triggers and modifier that run a machine, the decisions of the government, and the boss's events.
    Checks that each entry in data/machines.toml is for a state with the `machine` trait; such a state without an entry
    gets the defaults."""
    path = DATA / "machines.toml"
    if not path.exists():
        return
    with open(path, "rb") as fh:
        data = tomllib.load(fh)
    s, machines = data["settings"], data.get("machines", {})
    p = c.prefix
    ns = f"{p}_machine"
    research = ROOT / "docs" / "research" / "us"
    members = c.blocs["nations"]
    trait_tags = sorted(t for t in c.nations if t in members and "machine" in members[t].get("traits", []))

    # --------------------------------------------------------------- checks ----
    for tag, m in machines.items():
        where = f"data/machines.toml: {tag}"
        if tag not in c.nations:
            c.errors.append(f"{where} is not a generated nation")
            continue
        if tag not in trait_tags:
            c.errors.append(f"{where} has no machine trait in data/blocs.toml")
        for key in ("name", "boss", "seat", "asks", "sources"):
            if not m.get(key):
                c.errors.append(f"{where} has no {key}")
        if not 0 <= m.get("start", -1) <= 100:
            c.errors.append(f"{where} needs a start strength from 0 to 100")
        src = m.get("sources", "")
        dossier = src[1:4] if src.startswith("[") else ""
        if not (research / f"{dossier}.md").exists():
            c.errors.append(f"{where} cites missing dossier {dossier or src}")
        for key in ("name", "boss", "seat", "asks"):
            if '"' in m.get(key, ""):
                c.errors.append(f"{where} {key} may not contain double quotes")
    for pic in ("GFX_report_event_generic_parliament", "GFX_report_event_generic_read_write",
                "GFX_report_event_election_vote"):
        if c.refs.gfx and pic not in c.refs.gfx:
            c.errors.append(f"tools/machines.py: event picture {pic} does not exist in the game")
    if c.errors or not trait_tags:
        return

    v, ex = f"{p}_machine", f"{p}_machine_exposure"
    on, known, broken = f"{p}_machine_on", f"{p}_machine_known", f"{p}_machine_broken"
    rules, reformers = f"{p}_machine_rules", f"{p}_machine_reformers"
    mod = f"{p}_machine_modifier"
    loc = c.loc

    def log(what: str) -> str:
        return f'log = "DSA-LOG [GetDateText] {what}"'

    def change(var: str, amount: float) -> str:
        op = "add_to_variable" if amount > 0 else "subtract_from_variable"
        return f"{op} = {{ var = {var} value = {abs(amount)} }} clamp_variable = {{ var = {var} min = 0 max = 100 }}"

    def pct(x: float) -> str:
        return f"{round(x * 100)}%"

    # ------------------------------------------------------------ effects ----
    eff = ["# Generated by tools/machines.py from data/machines.toml. Do not edit.\n"]

    init = [f"{p}_machine_init = {{"]
    named = sorted(machines)
    for tag in named:
        init.append(f"\tif = {{ limit = {{ tag = {tag} }} set_variable = {{ var = {v} value = {machines[tag]['start']} }} }}")
    rest = " ".join(f"tag = {t}" for t in named)
    init.append(f"\tif = {{ limit = {{ NOT = {{ OR = {{ {rest} }} }} }} set_variable = {{ var = {v} value = {s['default_start']} }} }}"
                if named else f"\tset_variable = {{ var = {v} value = {s['default_start']} }}")
    init += [f"\tset_variable = {{ var = {ex} value = 0 }}", f"\tset_country_flag = {known}", "}\n"]
    eff.append("\n".join(init))

    eff.append("\n".join([
        f"{p}_machine_update = {{",
        f"\tif = {{",
        f"\t\tlimit = {{ has_country_flag = {on} }}",
        f"\t\tset_variable = {{ var = {p}_machine_pp value = {v} }}",
        f"\t\tmultiply_variable = {{ var = {p}_machine_pp value = {s['pp_per_point']} }}",
        f"\t\tif = {{ limit = {{ has_country_flag = {rules} }} multiply_variable = {{ var = {p}_machine_pp value = {s['rule_factor']} }} }}",
        f"\t\tset_variable = {{ var = {p}_machine_stab value = {v} }}",
        f"\t\tmultiply_variable = {{ var = {p}_machine_stab value = {s['stability_per_point']} }}",
        f"\t\tset_temp_variable = {{ var = {p}_machine_loss value = {ex} }}",
        f"\t\tmultiply_temp_variable = {{ var = {p}_machine_loss value = {s['exposure_stability']} }}",
        f"\t\tsubtract_from_variable = {{ var = {p}_machine_stab value = {p}_machine_loss }}",
        f"\t\tset_variable = {{ var = {p}_machine_build value = {v} }}",
        f"\t\tmultiply_variable = {{ var = {p}_machine_build value = -{s['build_per_point']} }}",
        "\t}",
        "\telse = {",
        *[f"\t\tset_variable = {{ var = {p}_machine_{k} value = 0 }}" for k in ("pp", "stab", "build")],
        "\t}",
        "\tforce_update_dynamic_modifier = yes",
        "}\n"]))

    # Breaking: an active machine below broken_below, or one whose boss is indicted while it is weaker than its exposure.
    eff.append("\n".join([
        f"{p}_machine_break = {{",
        f"\tcustom_effect_tooltip = {p}_tt_machine_break",
        "\thidden_effect = {",
        f"\t\tif = {{ limit = {{ has_country_flag = {on} }} country_event = {{ id = {ns}.3 days = 1 }} }}",
        f"\t\tclr_country_flag = {on}", f"\t\tclr_country_flag = {rules}", f"\t\tset_country_flag = {broken}",
        f"\t\tset_variable = {{ var = {ex} value = 0 }}",
        f"\t\tif = {{ limit = {{ has_dynamic_modifier = {{ modifier = {mod} }} }} remove_dynamic_modifier = {{ modifier = {mod} }} }}",
        f"\t\t{p}_machine_update = yes",
        f"\t\t{log('machine broken in [ROOT.GetTag]')}",
        "\t}",
        "}\n"]))
    loc.append(f' {p}_tt_machine_break: "§YThe machine is broken§!: its patronage, its price and its decisions end."')

    eff.append("\n".join([
        f"{p}_machine_check = {{",
        f"\tif = {{",
        f"\t\tlimit = {{ has_country_flag = {known} NOT = {{ has_country_flag = {broken} }} check_variable = {{ {v} < {s['broken_below']} }} }}",
        f"\t\t{p}_machine_break = yes",
        "\t}",
        "}\n"]))

    eff.append("\n".join([
        f"{p}_machine_begin = {{",
        f"\tcustom_effect_tooltip = {p}_tt_machine_begin",
        "\thidden_effect = {",
        f"\t\tif = {{ limit = {{ NOT = {{ has_country_flag = {known} }} }} {p}_machine_init = yes }}",
        f"\t\tif = {{ limit = {{ check_variable = {{ {v} < {s['begin_floor']} }} }} set_variable = {{ var = {v} value = {s['begin_floor']} }} }}",
        f"\t\tclr_country_flag = {broken}", f"\t\tset_country_flag = {on}",
        f"\t\tif = {{ limit = {{ NOT = {{ has_dynamic_modifier = {{ modifier = {mod} }} }} }} add_dynamic_modifier = {{ modifier = {mod} }} }}",
        f"\t\t{p}_machine_update = yes",
        f"\t\t{log('machine begun in [ROOT.GetTag]')}",
        "\t}",
        "}\n"]))
    loc.append(f' {p}_tt_machine_begin: "§YThe machine§! takes the state\'s patronage: it becomes active, at least §Y{s["begin_floor"]}§! strong, '
               f'and its decisions open. Patronage: up to §G+{pct(s["pp_per_point"] * 100)}§! political power gain and §G+{pct(s["stability_per_point"] * 100)}§! '
               f'stability at full strength. Its price: up to §R-{pct(s["build_per_point"] * 100)}§! construction speed, and stability lost as its dealings come out."')

    def simple(name: str, body: str, tip: str) -> None:
        eff.append(f"{p}_machine_{name} = {{\n\tcustom_effect_tooltip = {p}_tt_machine_{name}\n"
                   f"\thidden_effect = {{\n\t\tif = {{ limit = {{ has_country_flag = {known} }} {body} }}\n\t}}\n}}\n")
        loc.append(f' {p}_tt_machine_{name}: "{tip}"')

    simple("feed", f"{change(v, s['feed'])} {p}_machine_update = yes",
           f"If we have a machine, its strength rises by §Y{s['feed']}§!.")
    simple("starve", f"{change(v, -s['starve'])} {p}_machine_check = yes {p}_machine_update = yes",
           f"If we have a machine, its strength falls by §Y{s['starve']}§!; below §Y{s['broken_below']}§! it is broken.")
    simple("expose", f"{change(ex, s['expose'])} {p}_machine_update = yes",
           f"If we have a machine, its exposure rises by §Y{s['expose']}§!.")
    simple("reform", f"set_country_flag = {reformers} {change(v, -s['reform'])} {p}_machine_check = yes {p}_machine_update = yes",
           f"The government sets itself against the machine: if we have one, its strength falls by §Y{s['reform']}§!, and "
           f"the machine's reform decisions become the government's policy.")
    simple("rule", f"set_country_flag = {rules} clr_country_flag = {reformers} {p}_machine_update = yes",
           f"The machine is the government now: its patronage is worth §Y{s['rule_factor']}§! times as much.")

    text = "\n".join(eff)
    c.emit(f"common/scripted_effects/{p}_machines.txt", text)
    c.check_script(text, "tools/machines.py effects")

    # ------------------------------------------------------------ triggers ----
    trig = ["# Generated by tools/machines.py from data/machines.toml. Do not edit.\n",
            f"{p}_machine_active = {{\n\tcustom_trigger_tooltip = {{\n\t\ttooltip = {p}_tt_machine_active\n"
            f"\t\thas_country_flag = {on}\n\t}}\n}}\n",
            f"{p}_machine_strong = {{\n\tcustom_trigger_tooltip = {{\n\t\ttooltip = {p}_tt_machine_strong\n"
            f"\t\thas_country_flag = {on}\n\t\tcheck_variable = {{ {v} > 49 }}\n\t}}\n}}\n",
            f"{p}_machine_exposed = {{\n\tcustom_trigger_tooltip = {{\n\t\ttooltip = {p}_tt_machine_exposed\n"
            f"\t\thas_country_flag = {on}\n\t\tcheck_variable = {{ {ex} > {s['indict_exposure'] - 1} }}\n\t}}\n}}\n"]
    c.emit(f"common/scripted_triggers/{p}_machines.txt", "\n".join(trig))
    loc += [f' {p}_tt_machine_active: "Our machine is active"',
            f' {p}_tt_machine_strong: "Our machine is active and at least 50 strong"',
            f' {p}_tt_machine_exposed: "Our machine is active and its exposure is at least {s["indict_exposure"]}"']

    # ---------------------------------------------------- dynamic modifier ----
    c.emit(f"common/dynamic_modifiers/{p}_machines.txt",
           f"{mod} = {{\n\ticon = GFX_idea_ARG_political_corruption_modifier\n"
           f"\tpolitical_power_gain = {p}_machine_pp\n\tstability_factor = {p}_machine_stab\n"
           f"\tproduction_speed_buildings_factor = {p}_machine_build\n}}\n")
    loc.append(f' {mod}: "The Organization"')

    # ----------------------------------------------------------- decisions ----
    cat = f"{p}_machine_category"
    c.emit(f"common/decisions/categories/{p}_machines.txt",
           f"{cat} = {{\n\ticon = GFX_decision_category_generic_political_actions\n"
           f"\tallowed = {{ {p}_is_state_nation = yes }}\n\tvisible = {{ has_country_flag = {on} }}\n}}\n")
    loc += [f' {cat}: "The Organization"',
            f' {cat}_desc: "The machine behind the government: strength [?{v}|0] out of 100, exposure [?{ex}|0]. Strength is its '
            f'patronage and its price; exposure is what the papers and the prosecutors know. A boss indicted when his machine is '
            f'weaker than its exposure is finished; one indicted too soon fights back."']

    def ruling_popularity(steps) -> str:
        parts = []
        for i, ideo in enumerate(IDEOLOGIES):
            chain = []
            for n, (at, pop) in enumerate(sorted(steps, key=lambda x: -x[0])):
                cond = f"limit = {{ check_variable = {{ {v} > {at - 1} }} }} " if at > 0 else ""
                kw = "if" if n == 0 else ("else_if" if cond else "else")
                chain.append(f"{kw} = {{ {cond}add_popularity = {{ ideology = {ideo} popularity = {pop} }} }}")
            parts.append(f"{'if' if i == 0 else 'else_if'} = {{ limit = {{ has_government = {ideo} }} {' '.join(chain)} }}")
        return " ".join(parts)

    reform_ai = f"has_country_flag = {reformers}"
    decisions = [
        ("jobs", "generic_welfare", s["jobs_cost"], s["jobs_cooldown"], "",
         f"{change(v, s['jobs_gain'])} {change(ex, s['jobs_exposure'])} {p}_machine_update = yes",
         f"base = 5 modifier = {{ factor = 0 {reform_ai} }} modifier = {{ factor = 2 has_country_flag = {rules} }} "
         f"modifier = {{ factor = 0 check_variable = {{ {ex} > 59 }} }}",
         "Jobs for the Wards",
         f"Clerkships, inspectors' badges and relief cards for the district clubs to hand out. The machine grows stronger "
         f"(strength +{s['jobs_gain']}), and a little more of it shows (exposure +{s['jobs_exposure']})."),
        ("turnout", "generic_political_rally", s["turnout_cost"], s["turnout_cooldown"],
         f"has_elections = yes check_variable = {{ {v} > {s['turnout_from'] - 1} }}",
         f"{ruling_popularity(s['turnout_steps'])} {change(ex, s['turnout_exposure'])} {p}_machine_update = yes",
         f"base = 3 modifier = {{ factor = 0 {reform_ai} }} modifier = {{ factor = 2 has_country_flag = {rules} }}",
         "Get Out the Vote",
         "The precinct captains knock on every door, carry the old and the sick to the polls, and see that the dead vote "
         "too. The governing party gains popularity by the machine's strength ("
         + ", ".join(f"{pct(pop)} at {at}" for at, pop in sorted(s["turnout_steps"]) if at > 0)
         + f"), and the papers notice (exposure +{s['turnout_exposure']})."),
        ("inquiry", "generic_police_action", s["inquiry_cost"], s["inquiry_cooldown"], "",
         f"{change(ex, s['inquiry_exposure'])} {change(v, -s['inquiry_strength'])} {p}_machine_check = yes {p}_machine_update = yes",
         f"base = 0 modifier = {{ add = 5 {reform_ai} }}",
         "Open the Books",
         f"A legislative inquiry with subpoenas, accountants and a counsel who wants to be famous. The machine's dealings come "
         f"out (exposure +{s['inquiry_exposure']}), and some of its friends stop answering its calls (strength -{s['inquiry_strength']})."),
        ("merit", "generic_research", s["merit_cost"], 0, "",
         f"{change(v, -s['merit_strength'])} add_stability = -0.03 {p}_machine_check = yes {p}_machine_update = yes",
         f"base = 0 modifier = {{ add = 3 {reform_ai} }}",
         "The Merit System",
         f"State jobs filled by examination, and the district leaders' men put out of work. The machine loses what it lives on "
         f"(strength -{s['merit_strength']}), and the wards are angry for a while."),
        ("indict", "generic_arrest", s["indict_cost"], s["indict_cooldown"],
         f"check_variable = {{ {ex} > {s['indict_exposure'] - 1} }}",
         f"{change(v, -s['indict_strength'])} "
         f"if = {{ limit = {{ check_variable = {{ {v} < {ex} }} }} {p}_machine_break = yes }} "
         f"else_if = {{ limit = {{ check_variable = {{ {v} < {s['broken_below']} }} }} {p}_machine_break = yes }} "
         f"else = {{ country_event = {{ id = {ns}.2 days = 3 }} }} {p}_machine_update = yes "
         f"{log('machine boss indicted in [ROOT.GetTag]')}",
         f"base = 0 modifier = {{ add = 10 {reform_ai} }}",
         "Indict the Boss",
         f"A special prosecutor and a grand jury for the man behind the organization. Strength -{s['indict_strength']}; if that "
         f"leaves the machine weaker than its exposure, it is broken. If not, it fights back."),
    ]
    dec = [f"{cat} = {{"]
    for key, icon, cost, cooldown, avail, effect, ai, name, desc in decisions:
        did = f"{p}_machine_{key}_decision"
        dec += [f"\t{did} = {{", f"\t\ticon = {icon}", f"\t\tvisible = {{ has_country_flag = {on} }}"]
        if avail:
            dec.append(f"\t\tavailable = {{ {avail} }}")
        dec += [f"\t\tcost = {cost}"]
        dec += ["\t\tfire_only_once = yes"] if not cooldown else ["\t\tfire_only_once = no", f"\t\tdays_re_enable = {cooldown}"]
        dec += ["\t\tcomplete_effect = {", f"\t\t\t{effect}", "\t\t}", f"\t\tai_will_do = {{ {ai} }}", "\t}"]
        loc += [f' {did}: "{name}"', f' {did}_desc: "{desc}"']
    dec.append("}")
    text = "\n".join(dec)
    c.emit(f"common/decisions/{p}_machines.txt", text + "\n")
    c.check_script(text, "tools/machines.py decisions")

    # -------------------------------------------------------------- events ----
    def descs(n: int, generic: str, per_tag) -> str:
        lines = [f"\tdesc = {{ text = {ns}.{n}.d_{tag} trigger = {{ tag = {tag} }} }}" for tag in named]
        lines.append(f"\tdesc = {{ text = {ns}.{n}.d trigger = {{ NOT = {{ OR = {{ {rest} }} }} }} }}" if named
                     else f"\tdesc = {ns}.{n}.d")
        loc.append(f' {ns}.{n}.d: "{generic}"')
        for tag in named:
            loc.append(f' {ns}.{n}.d_{tag}: "{per_tag(machines[tag])}"')
        return "\n".join(lines)

    ev = [f"add_namespace = {ns}\n"]
    # .1 the boss asks
    ev.append("\n".join([
        "country_event = {", f"\tid = {ns}.1", f"\ttitle = {ns}.1.t",
        descs(1, "The organization's county chairmen have sent word through the governor's secretary: they want the "
                 "state's road contracts let to their friends, and their own men in the relief offices. They have delivered "
                 "the votes; now they expect to be paid.",
              lambda m: f"Word has come from {m['seat']}. {m['asks']} {m['name'][0].upper() + m['name'][1:]} delivered the "
                        f"votes; now it expects to be paid."),
        "\tpicture = GFX_report_event_generic_read_write", "\tis_triggered_only = yes",
        f"\ttrigger = {{ has_country_flag = {on} }}",
        f"\timmediate = {{ set_country_flag = {{ flag = {p}_machine_demand_cooldown value = 1 days = {s['demand_cooldown_days']} }} }}",
        "\toption = {", f"\t\tname = {ns}.1.a",
        f"\t\tai_chance = {{ base = 60 modifier = {{ factor = 0.1 {reform_ai} }} modifier = {{ factor = 2 has_country_flag = {rules} }} }}",
        "\t\tadd_political_power = 25", f"\t\t{p}_machine_feed = yes", f"\t\t{change(ex, 5)}", f"\t\t{p}_machine_update = yes",
        f"\t\t{log('machine demand granted in [ROOT.GetTag]')}", "\t}",
        "\toption = {", f"\t\tname = {ns}.1.b",
        f"\t\tai_chance = {{ base = 40 modifier = {{ factor = 3 {reform_ai} }} }}",
        "\t\tadd_stability = -0.03", f"\t\thidden_effect = {{ {change(v, -5)} {p}_machine_check = yes {p}_machine_update = yes }}",
        f"\t\tcustom_effect_tooltip = {p}_tt_machine_refused",
        f"\t\t{log('machine demand refused in [ROOT.GetTag]')}", "\t}",
        "\toption = {", f"\t\tname = {ns}.1.c", f"\t\ttrigger = {{ {reform_ai} }}",
        "\t\tai_chance = { base = 30 }", "\t\tadd_political_power = -25", f"\t\t{p}_machine_expose = yes", f"\t\t{p}_machine_expose = yes",
        f"\t\t{log('machine demand leaked in [ROOT.GetTag]')}", "\t}",
        "}\n"]))
    loc += [f' {ns}.1.t: "The Boss Asks"', f' {ns}.1.a: "Give them what they ask."',
            f' {ns}.1.b: "Not this time."', f' {ns}.1.c: "Refuse, and give the letter to the papers."',
            f' {p}_tt_machine_refused: "Our machine\'s strength falls by §Y5§!; below §Y{s["broken_below"]}§! it is broken."']

    # .2 the organisation fights back
    ev.append("\n".join([
        "country_event = {", f"\tid = {ns}.2", f"\ttitle = {ns}.2.t",
        descs(2, "The indictment has not broken the organization. Its men in the courts delay, its men in the legislature "
                 "threaten the budget, and its precinct captains tell the wards that the government has turned on its own "
                 "voters. The prosecutor says he needs another year.",
              lambda m: f"The indictment has not broken {m['name']}. Its friends in the courts delay, its friends in the "
                        f"legislature threaten the budget, and the district clubs of {m['seat']} tell the voters that the "
                        f"government has turned on its own people. The prosecutor says he needs another year."),
        "\tpicture = GFX_report_event_generic_parliament", "\tis_triggered_only = yes",
        "\toption = {", f"\t\tname = {ns}.2.a", f"\t\tai_chance = {{ base = 50 modifier = {{ factor = 2 {reform_ai} }} }}",
        "\t\tadd_stability = -0.08", f"\t\t{log('machine fight-back ridden out in [ROOT.GetTag]')}", "\t}",
        "\toption = {", f"\t\tname = {ns}.2.b", f"\t\tai_chance = {{ base = 50 modifier = {{ factor = 0.2 {reform_ai} }} }}",
        "\t\tadd_political_power = 50", f"\t\thidden_effect = {{ {change(v, 15)} set_variable = {{ var = {ex} value = 0 }} "
        f"clr_country_flag = {reformers} {p}_machine_update = yes }}",
        f"\t\tcustom_effect_tooltip = {p}_tt_machine_deal",
        f"\t\t{log('machine deal struck in [ROOT.GetTag]')}", "\t}",
        "}\n"]))
    loc += [f' {ns}.2.t: "The Organization Fights Back"', f' {ns}.2.a: "Ride it out. The case goes on."',
            f' {ns}.2.b: "Drop the case, and make a deal."',
            f' {p}_tt_machine_deal: "The machine\'s strength rises by §Y15§!, its exposure falls to §Y0§!, and the government stops '
            f'calling itself a reformer."']

    # .3 the machine broken
    ev.append("\n".join([
        "country_event = {", f"\tid = {ns}.3", f"\ttitle = {ns}.3.t",
        descs(3, "The organization is finished. Its county chairmen are under indictment or out of the state, its district "
                 "clubs are empty in the evenings, and the men who once sold the relief cards are queuing for them.",
              lambda m: f"{m['name'][0].upper() + m['name'][1:]} is finished. Its men are under indictment or gone, the "
                        f"district clubs of {m['seat']} are empty in the evenings, and the men who once handed out the relief "
                        f"cards are queuing for them."),
        "\tpicture = GFX_report_event_election_vote", "\tis_triggered_only = yes",
        "\toption = {", f"\t\tname = {ns}.3.a", "\t\tadd_stability = 0.02", "\t}",
        "}\n"]))
    loc += [f' {ns}.3.t: "The Machine Is Broken"', f' {ns}.3.a: "The wards will have to find new friends."']

    text = "\n".join(ev)
    c.emit(f"events/{ns}.txt", text)
    c.check_script(text, "tools/machines.py events")
    c.known_events.update(f"{ns}.{n}" for n in (1, 2, 3))

    # ----------------------------------------------------------- on_actions ----
    slump = f"OR = {{ has_idea = {p}_great_collapse_spirit has_idea = {p}_collapse_easing_spirit }}"
    monthly = (
        f"\t\t\tif = {{\n\t\t\t\tlimit = {{ has_country_flag = {on} }}\n"
        f"\t\t\t\tif = {{ limit = {{ {slump} }} {change(v, s['monthly_relief'])} }}\n"
        f"\t\t\t\telse = {{ {change(v, -s['monthly_starve'])} }}\n"
        f"\t\t\t\t{change(ex, -s['exposure_fade'])}\n"
        f"\t\t\t\t{p}_machine_check = yes\n"
        f"\t\t\t\tif = {{ limit = {{ has_country_flag = {on} check_variable = {{ {v} > {s['demand_from'] - 1} }} "
        f"NOT = {{ has_country_flag = {p}_machine_demand_cooldown }} }} random = {{ chance = {s['demand_chance']} "
        f"country_event = {{ id = {ns}.1 }} }} }}\n"
        f"\t\t\t\t{p}_machine_update = yes\n\t\t\t}}")
    c.check_script(monthly, "tools/machines.py on_actions")
    c.emit(f"common/on_actions/{p}_machines.txt",
           "on_actions = {\n"
           f"\ton_startup = {{\n\t\teffect = {{\n\t\t\tevery_country = {{\n\t\t\t\tlimit = {{ {p}_trait_machine = yes }}\n"
           f"\t\t\t\t{p}_machine_init = yes\n\t\t\t}}\n\t\t}}\n\t}}\n"
           "\ton_monthly = {\n\t\teffect = {\n" + monthly + "\n\t\t}\n\t}\n}\n")
