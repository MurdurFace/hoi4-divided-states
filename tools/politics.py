"""Politics that change (docs/design/dynamics.md section 4), generated from data/politics.toml.

Elections: an event on each state's real election date (scheduled from on_startup). The winner is drawn by weight,
about the square of each ideology's popularity in tenths, times incumbency; movements count through the popularity
they drift. Winning an election never ends elections. Under rule by decree the government may postpone it.

Emergency rule: a three-step ladder of decisions for states with the emergency_rule trait (data/blocs.toml):
martial law, rule by decree, suspending the constitution. The AI climbs only with low stability and a strong
non-democratic movement. States with martial law in force at the start begin on the first step.

Coups: a monthly chance for the candidates in data/politics.toml, when stability is low and the right movement is
strong (or, for unpaid soldiers, when stability is lower still). The government answers: give in, buy off the
officers, or fight.
"""
from __future__ import annotations

import datetime
import tomllib

from common import DATA, ROOT

IDEOLOGIES = ["democratic", "neutrality", "fascism", "communism"]
MARTIAL, DECREE, SUSPENDED, JUNTA = ("dsa_martial_law_spirit", "dsa_rule_by_decree_spirit",
                                     "dsa_suspended_constitution_spirit", "dsa_government_by_coup_spirit")
# Movements whose strength makes emergency rule tempting (data/movements.toml): the non-democratic ones.
HARD_MOVEMENTS = ["share_our_wealth", "social_justice", "veterans_legions", "far_right", "communist_left"]
# Movements martial law is used against (the dossiers' record: strikers, organisers, the left).
TARGETED = ["farmer_labor", "industrial_unions", "civil_rights", "communist_left"]
START = datetime.date(1936, 1, 1)


def day(text: str) -> datetime.date:
    return datetime.date(*map(int, text.split(".")))


def build(c) -> None:
    """Writes the elections, the ladder of emergency rule and the coups. Leaves `c.emergency` for the panel
    (tools/emergency_panel.py)."""
    path = DATA / "politics.toml"
    if not path.exists():
        return
    with open(path, "rb") as fh:
        data = tomllib.load(fh)
    s = data["settings"]
    p = c.prefix
    ns = f"{p}_politics"
    EMERG = f"{p}_emergency"
    research = ROOT / "docs" / "research" / "us"
    primaries = set(data.get("primaries", {}).get("states", []))
    elections = data.get("elections", {})
    coups = data.get("coups", {})
    start_ml = data.get("start_martial_law", {})
    ladder = sorted(t for t in c.nations if "emergency_rule" in c.blocs["nations"].get(t, {}).get("traits", []))

    # --------------------------------------------------------------- checks ----
    for tag, dates in elections.items():
        if tag not in c.nations:
            c.errors.append(f"data/politics.toml: elections for {tag}, which is not a generated nation")
        for d in dates:
            if not START < day(d) < datetime.date(1943, 1, 1):
                c.errors.append(f"data/politics.toml: {tag} election {d} is outside 1936 to 1942")
    for tag in primaries - set(elections):
        c.errors.append(f"data/politics.toml: primary state {tag} has no election dates")
    for tag, m in start_ml.items():
        if tag not in ladder:
            c.errors.append(f"data/politics.toml: {tag} starts under martial law but lacks the emergency_rule trait")
        if not m.get("sources"):
            c.errors.append(f"data/politics.toml: start_martial_law.{tag} has no sources")
    for tag, k in coups.items():
        if tag not in c.nations:
            c.errors.append(f"data/politics.toml: coup candidate {tag} is not a generated nation")
        if k["ideology"] not in ("fascism", "neutrality"):
            c.errors.append(f"data/politics.toml: coup in {tag} must install fascism or neutrality")
        for src in k.get("sources", []):
            if not (research / f"{src}.md").exists():
                c.errors.append(f"data/politics.toml: coup in {tag} cites missing dossier {src}")
    for idea in (MARTIAL, DECREE, SUSPENDED, JUNTA):
        if idea not in c.known_ideas:
            c.errors.append(f"tools/politics.py: spirit {idea} is missing from data/ideas/politics.toml")
    for pic in ("GFX_report_event_election_vote", "GFX_report_event_generic_riot", "GFX_report_event_generic_strike",
                "GFX_report_event_generic_military_parade"):
        if c.refs.gfx and pic not in c.refs.gfx:
            c.errors.append(f"tools/politics.py: event picture {pic} does not exist in the game")
    if c.errors:
        return

    def log(what: str) -> str:
        return f'log = "DSA-LOG [GetDateText] {what}"'

    def mv(mid: str) -> str:
        return f"{p}_mv_{mid}"

    def strong(mids: list[str], at: int) -> str:
        return "OR = { " + " ".join(f"check_variable = {{ {mv(m)} > {at - 1} }}" for m in mids) + " }"

    def weaken(mids: list[str], amount: int) -> str:
        return " ".join(f"subtract_from_variable = {{ var = {mv(m)} value = {amount} }} "
                        f"clamp_variable = {{ var = {mv(m)} min = 0 max = 100 }}" for m in mids)

    def govern(ideo: str, elections_allowed: bool, promote: bool = True) -> str:
        # Popularity first: in the tenth observer run North Dakota suspended its constitution, with no error logged,
        # and stayed democratic with elections allowed. Its neutrality party had next to no support, and a party is
        # given some before it is put in power (unconfirmed as the cause). The state's real leader for the new party
        # then takes office (tools/characters.py), unless the governor keeps it (promote = False).
        return (f"if = {{ limit = {{ {ideo} < 0.3 }} add_popularity = {{ ideology = {ideo} popularity = 0.3 }} }} "
                f"set_politics = {{ ruling_party = {ideo} elections_allowed = {'yes' if elections_allowed else 'no'} }} "
                f"{p}_movements_update_drift = yes" + (f" {p}_promote_real_leader = yes" if promote else ""))

    loc = c.loc
    ev = [f"add_namespace = {ns}\n"]

    # ------------------------------------------------------------ elections ----
    # .1 general election, .2 primary. The winner is drawn first by hidden events .5 and .6 and kept in a flag for
    # the options: the game picks an event's valid options before its immediate block runs, so drawing it there left
    # no valid option (28 "No valid option for event" errors and no elections in the tenth observer run).
    def weights() -> str:
        parts = []
        for ideo in IDEOLOGIES:
            steps = " ".join(f"modifier = {{ add = {2 * k - 1} {ideo} > {k / 10:.1f} }}" for k in range(1, 10))
            parts.append(f"\t\t\t1 = {{ {steps} modifier = {{ factor = {s['incumbency']} has_government = {ideo} }} "
                         f"modifier = {{ factor = 0 {ideo} < 0.1 }} set_country_flag = {{ flag = {p}_won_{ideo} value = 1 days = 30 }} }}")
        return "\t\trandom_list = {\n" + "\n".join(parts) + "\n\t\t}"

    changed = "OR = { " + " ".join(f"AND = {{ has_country_flag = {p}_won_{i} NOT = {{ has_government = {i} }} }}" for i in IDEOLOGIES) + " }"
    for eid, kind in ((1, "general"), (2, "primary")):
        opts = []
        for ideo in IDEOLOGIES:
            opts += ["\toption = {", f"\t\tname = {ns}.{eid}.hold", f"\t\ttrigger = {{ has_country_flag = {p}_won_{ideo} has_government = {ideo} }}",
                     f"\t\t{log(f'election {kind} returned [ROOT.GetTag] {ideo}')}", "\t\tadd_stability = 0.03", "\t}",
                     "\toption = {", f"\t\tname = {ns}.{eid}.{ideo}", f"\t\ttrigger = {{ has_country_flag = {p}_won_{ideo} NOT = {{ has_government = {ideo} }} }}",
                     "\t\tai_chance = { base = 30 }",
                     f"\t\t{log(f'election {kind} won by {ideo} in [ROOT.GetTag]')}", f"\t\t{govern(ideo, True)}", "\t\tadd_stability = -0.03", "\t}"]
        opts += ["\toption = {", f"\t\tname = {ns}.{eid}.postpone",
                 f"\t\ttrigger = {{ check_variable = {{ {EMERG} > 1 }} {changed} }}",
                 "\t\tai_chance = { base = 70 }", f"\t\t{log(f'election {kind} postponed by [ROOT.GetTag]')}",
                 f"\t\tadd_political_power = -{s['postpone_cost']}", "\t\tadd_stability = -0.05",
                 "\t\tadd_popularity = { ideology = democratic popularity = -0.05 }", "\t}"]
        descs = "\n".join(f"\tdesc = {{ text = {ns}.{eid}.d_{i} trigger = {{ has_country_flag = {p}_won_{i} }} }}" for i in IDEOLOGIES)
        ev.append("\n".join(["country_event = {", f"\tid = {ns}.{eid}", f"\ttitle = {ns}.{eid}.t", descs,
                             "\tpicture = GFX_report_event_election_vote", "\tis_triggered_only = yes",
                             *opts, "}\n"]))
        # The scheduled event only says that the day has come. An event scheduled from on_startup rolls the same dice in every new game
        # (tools/random_ai.py), so for as long as .3 and .4 drew the winner the same governors won each time. The state's next daily
        # pulse sends .5 or .6, which draws it.
        ev.append("\n".join(["country_event = {", f"\tid = {ns}.{eid + 2}", "\thidden = yes", "\tis_triggered_only = yes",
                             f"\timmediate = {{ set_country_flag = {p}_{kind}_election_due }}",
                             "\toption = {", f"\t\tname = {ns}.{eid + 2}.a", "\t}", "}\n"]))
        ev.append("\n".join(["country_event = {", f"\tid = {ns}.{eid + 4}", "\thidden = yes", "\tis_triggered_only = yes",
                             "\ttrigger = { has_elections = yes }",
                             "\timmediate = {",
                             *[f"\t\tclr_country_flag = {p}_won_{i}" for i in IDEOLOGIES], weights(),
                             f"\t\tcountry_event = {{ id = {ns}.{eid} }}", "\t}",
                             "\toption = {", f"\t\tname = {ns}.{eid + 4}.a", "\t}", "}\n"]))
    loc += [f' {ns}.1.t: "Election Day in [ROOT.GetNameDef]"',
            f' {ns}.1.d_democratic: "The polls have closed and the count is in: the voters have chosen one of the old parties to govern [ROOT.GetNameDef], under the constitution as it stands."',
            f' {ns}.1.d_neutrality: "The polls have closed and the count is in: the voters have turned to a strong governor who promises order, relief and an end to talk. The parties of the old Union have lost the statehouse."',
            f' {ns}.1.d_fascism: "The polls have closed and the count is in: a slate of shirted men and legion posts, who say the ballot is a means and not an end, has won [ROOT.GetNameDef]."',
            f' {ns}.1.d_communism: "The polls have closed and the count is in: a slate of the radical left, carried by the unions and the unemployed councils, has won [ROOT.GetNameDef]."',
            f' {ns}.1.hold: "The government is returned."',
            f' {ns}.1.democratic: "The old parties return to power."',
            f' {ns}.1.neutrality: "Hand over the statehouse."',
            f' {ns}.1.fascism: "Hand over the statehouse."',
            f' {ns}.1.communism: "Hand over the statehouse."',
            f' {ns}.1.postpone: "Postpone the election. The emergency is not over."',
            f' {ns}.2.t: "The Primary in [ROOT.GetNameDef]"',
            f' {ns}.2.d_democratic: "In [ROOT.GetNameDef] the Democratic primary is the real election. The reform wing has carried it, against the courthouse rings and the demagogues."',
            f' {ns}.2.d_neutrality: "In [ROOT.GetNameDef] the Democratic primary is the real election. The machine and its strong man have carried it, and the general election is a formality."',
            f' {ns}.2.d_fascism: "In [ROOT.GetNameDef] the Democratic primary is the real election. A demagogue of the far right has carried it, with the legion posts and the night riders behind him."',
            f' {ns}.2.d_communism: "In [ROOT.GetNameDef] the Democratic primary is the real election, but this time an insurgent slate of the left, carried by sharecroppers and mill hands, has broken it open."',
            f' {ns}.2.hold: "The faction in power holds."',
            f' {ns}.2.democratic: "The reformers take the statehouse."',
            f' {ns}.2.neutrality: "The machine takes the statehouse."',
            f' {ns}.2.fascism: "The demagogue takes the statehouse."',
            f' {ns}.2.communism: "The insurgents take the statehouse."',
            f' {ns}.2.postpone: "Postpone the primary. The emergency is not over."']

    startup, daily = [], []
    for tag, dates in elections.items():
        eid, kind = (4, "primary") if tag in primaries else (3, "general")
        due = f"{p}_{kind}_election_due"
        daily.append(f"\ton_daily_{tag} = {{\n\t\teffect = {{\n\t\t\tif = {{ limit = {{ has_country_flag = {due} }} "
                     f"clr_country_flag = {due} country_event = {{ id = {ns}.{eid + 2} }} }}\n\t\t}}\n\t}}\n")
        sched = " ".join(f"country_event = {{ id = {ns}.{eid} days = {(day(d) - START).days} }}" for d in dates)
        startup.append(f"\t\t\tif = {{ limit = {{ country_exists = {tag} }} {tag} = {{ {sched} }} }}")

    # ------------------------------------------------------- emergency rule ----
    def young(step: str) -> str:
        return f"{p}_{step}_young"

    cat = f"{p}_emergency_category"
    c.emit(f"common/decisions/categories/{p}_emergency.txt",
           f"{cat} = {{\n\ticon = GFX_decision_category_generic_crisis\n"
           f"\tallowed = {{ OR = {{ {' '.join(f'tag = {t}' for t in ladder)} }} }}\n"
           f"\tvisible = {{ is_ai = yes OR = {{ has_government = democratic has_government = neutrality }} }}\n}}\n")      # people have tools/emergency_panel.py
    loc += [f' {cat}: "Emergency Rule"',
            f' {cat}_desc: "Governors of this state have ruled by martial law before: against strikers, against officials '
            f'who would not obey, against the courts. With no Union above us there is no federal court to stop it now."']
    hard = strong(HARD_MOVEMENTS, 40)

    def clock(name: str, days: int) -> str:
        """The flag that holds a step back, and the day it ends, for the panel."""
        return (f"set_country_flag = {{ flag = {p}_{name} value = 1 days = {days} }} set_variable = {{ {p}_{name}_until = global.num_days }} "
                f"add_to_variable = {{ {p}_{name}_until = {days} }}")
    steps = [
        ("martial_law", f"NOT = {{ check_variable = {{ {EMERG} > 0 }} }} NOT = {{ has_country_flag = {p}_emergency_ended }}", 50,
         [f"add_ideas = {MARTIAL}", f"set_variable = {{ var = {EMERG} value = 1 }}",
          clock("martial_law_held", s["emergency_cooldown_days"]),
          clock("martial_law_young", s["martial_law_days"]),
          "add_popularity = { ideology = democratic popularity = -0.03 }", weaken(TARGETED, 5)],
         f"base = 0 modifier = {{ add = 4 has_stability < 0.55 }} modifier = {{ add = 4 {hard} }} "
         f"modifier = {{ add = 2 has_government = neutrality }} modifier = {{ factor = 0 has_stability > 0.7 }}",
         "Declare Martial Law",
         "Put the Guard on the streets and the strike leaders in the stockade. The county courts will not interfere."),
        ("lift_martial_law", f"check_variable = {{ {EMERG} = 1 }} NOT = {{ has_country_flag = {p}_martial_law_held }}", 0,
         [f"remove_ideas = {MARTIAL}", f"set_variable = {{ var = {EMERG} value = 0 }}", "add_stability = -0.03",
          clock("emergency_ended", s["emergency_cooldown_days"]),
          "add_popularity = { ideology = democratic popularity = 0.02 }"],
         f"base = 0 modifier = {{ add = 3 has_stability > 0.65 NOT = {{ {hard} }} }}",
         "Lift Martial Law", "Send the Guard home and let the courts sit again. Some will call it weakness."),
        ("rule_by_decree", f"check_variable = {{ {EMERG} = 1 }} NOT = {{ has_country_flag = {young('martial_law')} }}", 75,
         [f"remove_ideas = {MARTIAL}", f"add_ideas = {DECREE}", f"set_variable = {{ var = {EMERG} value = 2 }}",
          clock("decree_young", s["decree_days"]),
          "add_popularity = { ideology = democratic popularity = -0.05 }"],
         f"base = 0 modifier = {{ add = 4 has_stability < 0.5 }} modifier = {{ add = 4 {strong(HARD_MOVEMENTS, 50)} }} "
         f"modifier = {{ add = 2 has_government = neutrality }} modifier = {{ factor = 0 has_stability > 0.65 }}",
         "Rule by Decree",
         "Govern by executive order and put every board under the governor. Elections can wait until the emergency is over."),
        ("restore_rule", f"check_variable = {{ {EMERG} = 2 }}", 0,
         [f"remove_ideas = {DECREE}", f"set_variable = {{ var = {EMERG} value = 0 }}", "add_stability = -0.08",
          clock("emergency_ended", s["emergency_cooldown_days"]),
          "add_popularity = { ideology = democratic popularity = 0.05 }"],
         f"base = 0 modifier = {{ add = 2 has_stability > 0.7 NOT = {{ {hard} }} }}",
         "Restore Constitutional Government", "Return the boards to the legislature and the courts to the judges."),
        ("suspend_constitution", f"check_variable = {{ {EMERG} = 2 }} NOT = {{ has_country_flag = {young('decree')} }}", 100,
         [f"remove_ideas = {DECREE}", f"add_ideas = {SUSPENDED}", f"set_variable = {{ var = {EMERG} value = 3 }}",
          # The governor stays: his ideology moves first, so the new ruling party's leader is him.
          f"if = {{ limit = {{ OR = {{ check_variable = {{ {mv('far_right')} > 39 }} fascism > 0.25 }} }} "
          f"set_country_leader_ideology = fascism_ideology {govern('fascism', False, promote=False)} }} "
          f"else = {{ set_country_leader_ideology = despotism {govern('neutrality', False, promote=False)} }}",
          "dsa_agenda_after_seizure = yes",
          f"every_neighbor_country = {{ limit = {{ has_country_flag = {p}_recognises_washington }} country_event = {{ id = {ns}.11 days = 1 }} }}"],
         f"base = 0 modifier = {{ add = 4 has_stability < 0.45 }} modifier = {{ add = 4 {strong(HARD_MOVEMENTS, 60)} }} "
         f"modifier = {{ add = 2 has_government = neutrality }} modifier = {{ factor = 0 has_stability > 0.6 }}",
         "Suspend the Constitution",
         "Dissolve the legislature and govern alone. There will be no more elections in this state while the emergency lasts, and it will last."),
    ]
    dec, done = [f"{cat} = {{"], []
    for key, visible, cost, effects, ai, title, desc in steps:
        name = f"{p}_{key}"
        dec += [f"\t{name} = {{", "\t\ticon = generic_police_action", f"\t\tvisible = {{ {visible} }}",
                "\t\tavailable = { OR = { has_government = democratic has_government = neutrality } }",
                f"\t\tcost = {cost}", "\t\tfire_only_once = no",
                f"\t\tcomplete_effect = {{ {name}_do = yes }}", f"\t\tai_will_do = {{ {ai} }}", "\t}"]
        done.append("\n\t".join([f"{name}_do = {{", log(f"emergency {key} by [ROOT.GetTag]"), *effects]) + "\n}\n")
        loc += [f' {name}: "{title}"', f' {name}_desc: "{desc}"']
    c.check_script("\n".join(done), "tools/politics.py steps")
    c.emit(f"common/scripted_effects/{p}_emergency_actions.txt", "\n".join(done))
    c.emergency = {"tags": ladder, "settings": s, "targeted": TARGETED, "elections": elections}
    dec.append("}")
    text = "\n".join(dec)
    c.emit(f"common/decisions/{p}_emergency.txt", text + "\n")
    c.check_script(text, "tools/politics.py decisions")

    # .11 to neighbours that recognise Washington: a state next door has suspended its constitution.
    ev.append("\n".join(["country_event = {", f"\tid = {ns}.11", f"\ttitle = {ns}.11.t", f"\tdesc = {ns}.11.d",
                         "\tpicture = GFX_report_event_generic_riot", "\tis_triggered_only = yes",
                         "\toption = {", f"\t\tname = {ns}.11.a", "\t\tai_chance = { base = 60 }", "\t\tadd_war_support = 0.03", "\t}",
                         "\toption = {", f"\t\tname = {ns}.11.b", "\t\tai_chance = { base = 40 }", "\t\tadd_stability = 0.01", "\t}",
                         "}\n"]))
    loc += [f' {ns}.11.t: "[From.GetNameDefCap] Suspends Its Constitution"',
            f' {ns}.11.d: "The governor of [From.GetNameDef] has dissolved the legislature and rules alone, with the Guard behind him. '
            f'Refugees and newspapers are already crossing our border."',
            f' {ns}.11.a: "Condemn it, and look to our own Guard."',
            f' {ns}.11.b: "It is their affair."']

    # Starting martial law: the first step, and an event on the day it was really lifted.
    for tag, m in start_ml.items():
        startup.append(f"\t\t\tif = {{ limit = {{ country_exists = {tag} }} {tag} = {{ add_ideas = {MARTIAL} "
                       f"set_variable = {{ var = {EMERG} value = 1 }} "
                       f"{clock('martial_law_young', s['martial_law_days'])} "
                       f"country_event = {{ id = {ns}.20 days = {(day(m['event_date']) - START).days} }} }} }}")
    ev.append("\n".join(["country_event = {", f"\tid = {ns}.20", f"\ttitle = {ns}.20.t", f"\tdesc = {ns}.20.d",
                         "\tpicture = GFX_report_event_generic_strike", "\tis_triggered_only = yes",
                         f"\ttrigger = {{ check_variable = {{ {EMERG} = 1 }} }}",
                         "\toption = {", f"\t\tname = {ns}.20.a", "\t\tai_chance = { base = 75 }",
                         f"\t\t{log('emergency start lifted by [ROOT.GetTag]')}",
                         f"\t\tremove_ideas = {MARTIAL}", f"\t\tset_variable = {{ var = {EMERG} value = 0 }}",
                         "\t\tadd_stability = 0.02", "\t\tadd_popularity = { ideology = democratic popularity = 0.02 }", "\t}",
                         "\toption = {", f"\t\tname = {ns}.20.b", "\t\tai_chance = { base = 25 }",
                         f"\t\t{log('emergency start kept by [ROOT.GetTag]')}",
                         f"\t\tclr_country_flag = {young('martial_law')}", "\t}",
                         "}\n"]))
    places = {tag: m["place"] for tag, m in start_ml.items()}
    place = " and ".join(sorted(set(places.values())))
    loc += [f' {ns}.20.t: "Martial Law at {place}"',
            f' {ns}.20.d: "Martial law has held at {place} since the general strike of July 1935. The strike is long over, the '
            f'labor papers want the troops gone, and the courts want their county back. The governor\'s men say the Guard is the '
            f'only thing holding the state together now that the Union is gone."',
            f' {ns}.20.a: "Lift it. Send the Guard home."',
            f' {ns}.20.b: "Keep it. The emergency is not over."']

    # ---------------------------------------------------------------- coups ----
    monthly = []
    for i, (tag, k) in enumerate(coups.items()):
        eid = 30 + i
        ideo = k["ideology"]
        if k["movements"]:
            cond = f"has_stability < {s['coup_stability']} {strong(k['movements'], s['coup_movement'])}"
        else:
            cond = f"has_stability < {round(s['coup_stability'] - 0.1, 2)}"   # unpaid soldiers: lower stability alone
        monthly.append(f"\t\t\tif = {{ limit = {{ tag = {tag} date > {s['coups_from']} NOT = {{ has_government = {ideo} }} "
                       f"NOT = {{ has_country_flag = {p}_coup_cooldown }} {cond} }} "
                       f"random_list = {{ {s['coup_chance']} = {{ country_event = {{ id = {ns}.{eid} }} }} "
                       f"{100 - s['coup_chance']} = {{ }} }} }}")
        cool = f"set_country_flag = {{ flag = {p}_coup_cooldown value = 1 days = {s['coup_cooldown_days']} }}"
        take = (f"{govern(ideo, False)} add_timed_idea = {{ idea = {JUNTA} days = 730 }} dsa_agenda_after_seizure = yes "
                f"{log(f'coup by {ideo} in {tag}')}")
        ev.append("\n".join([
            "country_event = {", f"\tid = {ns}.{eid}", f"\ttitle = {ns}.{eid}.t", f"\tdesc = {ns}.{eid}.d",
            "\tpicture = GFX_report_event_generic_military_parade", "\tis_triggered_only = yes",
            "\toption = {", f"\t\tname = {ns}.{eid}.a", "\t\tai_chance = { base = 15 }", f"\t\t{cool}", f"\t\t{take}", "\t\tadd_stability = -0.05", "\t}",
            "\toption = {", f"\t\tname = {ns}.{eid}.b", "\t\ttrigger = { has_political_power > 99 }", "\t\tai_chance = { base = 45 }",
            f"\t\t{cool}", f"\t\t{log(f'coup bought off in {tag}')}", "\t\tadd_political_power = -100",
            f"\t\t{weaken(k['movements'], 10)}" if k["movements"] else "", "\t\tadd_stability = -0.02", "\t}",
            "\toption = {", f"\t\tname = {ns}.{eid}.c", "\t\tai_chance = { base = 40 }", f"\t\t{cool}",
            "\t\trandom_list = {",
            f"\t\t\t60 = {{ {log(f'coup crushed in {tag}')} {weaken(k['movements'], 20) if k['movements'] else ''} "
            f"add_stability = -0.08 add_war_support = 0.03 }}",
            f"\t\t\t40 = {{ {take} add_stability = -0.10 }}", "\t\t}", "\t}",
            "}\n"]))
        f = k["faction"]
        loc += [f' {ns}.{eid}.t: "{f[0].upper() + f[1:]} Move"',
                f' {ns}.{eid}.d: "Before dawn, {f} occupied the statehouse steps and the radio station, with Guardsmen among them. '
                f'They say the government has failed and must step aside. Some of the Guard will obey us; the colonels cannot say how many."',
                f' {ns}.{eid}.a: "Step aside. Spare the state a war in its streets."',
                f' {ns}.{eid}.b: "Buy off the officers."',
                f' {ns}.{eid}.c: "Call out the loyal Guard."']
        c.known_events.add(f"{ns}.{eid}")

    text = "\n".join(ev)
    c.emit(f"events/{ns}.txt", text)
    c.check_script(text, "tools/politics.py events")
    c.known_events.update(f"{ns}.{k}" for k in (1, 2, 3, 4, 5, 6, 11, 20))
    c.emit(f"common/on_actions/{p}_politics.txt",
           "on_actions = {\n"
           "\ton_startup = {\n\t\teffect = {\n" + "\n".join(startup) + "\n\t\t}\n\t}\n"
           "\ton_monthly = {\n\t\teffect = {\n" + "\n".join(monthly) + "\n\t\t}\n\t}\n"
           + "".join(daily) +
           "}\n")
