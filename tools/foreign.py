"""Disputes with Mexico and Canada (docs/design/foreign.md), generated from data/foreign.toml.

The ladder is the state-to-state one of tools/disputes.py (docs/design/dynamics.md section 3.3): press, standoff,
war goal, with a treaty (the compact) at any step short of war, terms after truce_days and a concession near
surrender. What differs:
  - The foreign party is whoever owns the dispute's seat state and has one of the power's original tags, so a
    breakaway Mexico or a released Quebec inherits the quarrels on its border (foreign.md section 3, rule 2). Its
    side is found with `every_country = { limit = { owns_state = <seat> ... } }` wherever it is needed.
  - Canada never escalates. A state that escalates against it asks Britain first (event .7, "A Dominion
    Threatened"): stand by Canada (the war goes ahead, and the Allies with it), settle it from London (Canada is sent
    the terms, .8, and may refuse them for a joint commission) or refer it to a joint commission.
  - Washington never arbitrates. A Compact member leaves the Compact for a foreign war, as for a dispute war, and
    Washington chooses whether to bring the Compact in (.6).
  - No defeat counts towards subjects and annexation (rule 7), and grade C opens for a foreign claimant only under a
    fascist or communist government (rule 8).
Also here: Mexico's civil war of 1936 (the Callista rising, with the base game's Cedillo revolt) and the oil chain.

Events are dsa_foreign.<n*10 + k> for the n-th dispute, and dsa_mexico.<k> for the civil war and the oil.
Flags are dsa_fx_<id>_<what>.
"""
from __future__ import annotations

import datetime
import tomllib

from common import DATA, ROOT
from disputes import KINDS, LOST, PEACE_WITH_PREV, PRIZES, STANDOFF, WATER_LOST, WATER_WON, WON, add_decision_logs

# Agendas (tools/agendas.py) for the state side, as in tools/disputes.py.
BOLD = ("modifier = { factor = 1.5 has_country_flag = dsa_agenda_expand } "
        "modifier = { factor = 0.5 has_country_flag = dsa_agenda_survive } "
        "modifier = { factor = 0.7 has_country_flag = dsa_agenda_restore }")
MEEK = ("modifier = { factor = 2 has_country_flag = dsa_agenda_survive } "
        "modifier = { factor = 2 has_country_flag = dsa_agenda_restore } "
        "modifier = { factor = 0.5 has_country_flag = dsa_agenda_expand }")
# The foreign side reads its government (foreign.md section 5): Cárdenas and King settle, a fascist Mexico presses.
HARD = ("modifier = { factor = 2 has_government = fascism } modifier = { factor = 0.5 has_government = democratic } "
        "modifier = { factor = 0.6 has_government = neutrality }")
SOFT = ("modifier = { factor = 2 has_government = democratic } modifier = { factor = 1.5 has_government = neutrality } "
        "modifier = { factor = 0.3 has_government = fascism }")


def build(c) -> None:
    """Writes the ladder against Mexico and Canada: decisions, events, effects, opinions and AI strategies. Then Mexico's
    civil war and the oil chain (build_mexico). Leaves `c.foreign` for the panel (tools/border_panel.py)."""
    path = DATA / "foreign.toml"
    if not path.exists():
        return
    with open(path, "rb") as fh:
        data = tomllib.load(fh)
    with open(DATA / "disputes.toml", "rb") as fh:
        s = dict(tomllib.load(fh)["settings"])
    s.update(data.get("settings", {}))
    powers, disputes = data["powers"], data["disputes"]
    p = c.prefix
    ns, mx = f"{p}_foreign", f"{p}_mexico"
    REC = f"{p}_recognises_washington"
    CLAIMS = f"{p}_claims_pressed"   # shared with tools/disputes.py, so foreign claims count against a state's budget
    fed = "FED" in c.nations
    research = ROOT / "docs" / "research"

    def budget(tag: str) -> int:
        return s["claim_budget"][c.blocs["nations"].get(tag, {}).get("tier", 5) - 1]

    # --------------------------------------------------------------- checks ----
    for tag, pw in powers.items():
        for k in ("name", "tier", "holders", "war"):
            if k not in pw:
                c.errors.append(f"data/foreign.toml: power {tag} needs `{k}`")
    owner = {sid: tag for tag, n in c.nations.items() for sid in n["states"]}
    for did, d in disputes.items():
        where = f"data/foreign.toml: {did}"
        if d.get("foreign") not in powers:
            c.errors.append(f"{where}: foreign must be one of {sorted(powers)}")
            continue
        S, pw = d.get("state"), powers[d["foreign"]]
        if S not in c.nations:
            c.errors.append(f"{where}: state {S} is not a generated nation")
            continue
        if d["kind"] not in KINDS or d["grade"] not in ("B", "C"):
            c.errors.append(f"{where}: kind must be one of {sorted(KINDS)} and grade B or C (no foreign dispute is grade A)")
        if (d["grade"] == "C") != ("by" in d) or d.get("by", S) not in (S, d["foreign"]):
            c.errors.append(f"{where}: a grade C claim, and only one, needs `by`, the state or the power")
        if not isinstance(d.get("seat"), int) or d["seat"] in owner:
            c.errors.append(f"{where}: seat must be a foreign state, not one of a state nation's")
        for sid in d.get("front", []) + (d["stake"] if isinstance(d.get("stake"), list) else [d["stake"]] if "stake" in d else []):
            if owner.get(sid) != S:
                c.errors.append(f"{where}: front and stake must be states of {S}; {sid} is not")
        if "stake" in d and d["kind"] != "territory":
            c.errors.append(f"{where}: only a territory dispute can have a stake")
        if pw["war"] and d.get("war", True) and not d.get("front") and "stake" not in d:
            c.errors.append(f"{where}: {d['foreign']} can go to war over it, so it needs a front or a stake")
        if d["kind"] != "water" and d.get("prize", "industrial_complex") not in PRIZES:
            c.errors.append(f"{where}: prize must be one of {sorted(PRIZES)}")
        if not d.get("sources") or not d.get("treaty"):
            c.errors.append(f"{where}: needs sources and a treaty")
        for src in d.get("sources", []):
            if not any((research / sub / f"{src}.md").exists() for sub in ("foreign", "us")):
                c.errors.append(f"{where}: source dossier {src}.md is in neither docs/research/foreign/ nor docs/research/us/")
        for t in d.get("sides_with", []):
            if t not in c.nations:
                c.errors.append(f"{where}: sides_with {t} is not a generated nation")
        for k in ("opens", "lever_until"):
            if k in d:
                datetime.date(*map(int, d[k].split(".")))
    for tag, table in data.get("opinion", {}).items():
        for t in table:
            if t not in c.nations or tag not in powers:
                c.errors.append(f"data/foreign.toml: opinion {tag} of {t}: unknown power or state")
    if c.errors:
        return

    pictures = {"press": "GFX_report_event_generic_read_write", "standoff": "GFX_report_event_generic_defensive_preparations",
                "compact": "GFX_report_event_generic_sign_treaty1", "truce": "GFX_report_event_generic_handshake",
                "concede": "GFX_report_event_generic_soldiers_surrendering", "crisis": "GFX_report_event_generic_conference",
                "war": "GFX_report_event_mex_civil_war", "oil": "GFX_report_event_generic_factory"}
    for pic in pictures.values():
        if c.refs.gfx and pic not in c.refs.gfx:
            c.errors.append(f"tools/foreign.py: event picture {pic} does not exist in the game")

    # ------------------------------------------------------------- helpers ----
    def log(what: str) -> str:
        return f'log = "DSA-LOG [GetDateText] {what}"'

    def flag(did: str, what: str) -> str:
        return f"{p}_fx_{did}_{what}"

    def until(did: str, what: str, days: int) -> str:
        """The day a flag runs out, for the panel (tools/border_panel.py)."""
        v = f"global.{flag(did, what)}_until"
        return f"set_variable = {{ {v} = global.num_days }} add_to_variable = {{ {v} = {days} }}"

    def pw(did: str) -> dict:
        return powers[disputes[did]["foreign"]]

    def holders(did: str) -> str:
        return "OR = { " + " ".join(f"original_tag = {t}" for t in pw(did)["holders"]) + " }"

    def is_foe(did: str) -> str:
        """Trigger, country scope: this country is the dispute's foreign party."""
        return f"owns_state = {disputes[did]['seat']} {holders(did)}"

    def foe(did: str, body: str) -> str:
        """Run body in the foreign party's scope (PREV is the scope it was called from)."""
        return f"every_country = {{ limit = {{ {is_foe(did)} }} {body} }}"

    def side_log(did: str, side: str, what: str) -> str:
        """Log `what` with the tag of `side` ("S" or "F") and of the other party: in the first 0.8 run the log said only
        S or F, so it did not show which Mexico or which state acted."""
        S = disputes[did]["state"]
        if side == "S":
            return foe(did, log(f"{what} {S} against [THIS.GetTag]"))
        return foe(did, log(f"{what} [THIS.GetTag] against {S}"))

    def any_foe(did: str, trig: str = "") -> str:
        return f"any_country = {{ {is_foe(did)} {trig} }}"

    def stakes(did: str) -> list[int]:
        st = disputes[did].get("stake")
        return [] if st is None else st if isinstance(st, list) else [st]

    def under(eng: str) -> str:
        """Trigger, country scope: a subject of Britain, or of a subject of Britain (a province under Ottawa)."""
        return f"OR = {{ is_subject_of = {eng} AND = {{ is_subject = yes OVERLORD = {{ is_subject_of = {eng} }} }} }}"

    def rung(did: str, body) -> str:
        """Run body(sid) for the first stake the state still owns."""
        S = disputes[did]["state"]
        return " ".join(f"{'if' if k == 0 else 'else_if'} = {{ limit = {{ {S} = {{ owns_state = {sid} }} }} {body(sid)} }}"
                        for k, sid in enumerate(stakes(did)))

    def holds(did: str) -> str:
        """Trigger: the state still holds a stake (true for a dispute without one)."""
        S = disputes[did]["state"]
        st = stakes(did)
        return f"{S} = {{ OR = {{ {' '.join(f'owns_state = {sid}' for sid in st)} }} }}" if st else ""

    def takes(did: str) -> str:
        """Trigger: the foreign party controls the stake it would take."""
        S, st = disputes[did]["state"], stakes(did)
        out = []
        for k, sid in enumerate(st):
            before = " ".join(f"NOT = {{ owns_state = {e} }}" for e in st[:k])
            out.append(f"AND = {{ {S} = {{ owns_state = {sid} {before} }} {any_foe(did, f'controls_state = {sid}')} }}")
        return f"OR = {{ {' '.join(out)} }}"

    def can_war(did: str) -> bool:
        return disputes[did].get("war", True)

    def foe_war(did: str) -> bool:
        return can_war(did) and pw(did)["war"]

    def claims(did: str, side: str) -> str:
        """The claims pressing adds, in the presser's scope."""
        d = disputes[did]
        if side == "S":
            return f"add_state_claim = {d['seat']}"
        if stakes(did):
            return rung(did, lambda sid: f"add_state_claim = {sid}")
        return " ".join(f"add_state_claim = {sid}" for sid in d.get("front", []))

    def press(did: str, side: str) -> str:
        """In the presser's scope: start pressing, if not already."""
        d = disputes[did]
        sided = ""
        if d.get("sides_with"):
            S = d["state"]
            sided = " ".join(f"if = {{ limit = {{ country_exists = {t} NOT = {{ tag = {t} }} }} {t} = {{ "
                             f"add_opinion_modifier = {{ target = {S} modifier = {p}_fx_sided_against }} }} }}"
                             for t in d["sides_with"])
        return (f"if = {{ limit = {{ NOT = {{ has_country_flag = {flag(did, 'press')} }} }} "
                f"set_country_flag = {flag(did, 'press')} add_to_variable = {{ var = {CLAIMS} value = 1 }} {claims(did, side)} {sided} }}")

    def act(did: str, s_body: str, f_body: str) -> str:
        """Run s_body if ROOT is the state, f_body if it is the foreign party."""
        return f"if = {{ limit = {{ tag = {disputes[did]['state']} }} {s_body} }} else = {{ {f_body} }}"

    def end_war(did: str) -> str:
        """White peace between everyone on the foreign side and everyone on the state's (and the Compact, if
        Washington brought it in)."""
        S = disputes[did]["state"]
        compact = (f" AND = {{ has_global_flag = {flag(did, 'defended')} OR = {{ tag = FED is_in_faction_with = FED }} }}" if fed else "")
        return foe(did, f"every_country = {{ limit = {{ OR = {{ tag = PREV is_in_faction_with = PREV has_guaranteed = PREV }} }} "
                        f"every_country = {{ limit = {{ has_war_with = PREV OR = {{ tag = {S} is_in_faction_with = {S} has_guaranteed = {S}{compact} }} }} "
                        f"{PEACE_WITH_PREV} }} }}")

    def spoils(did: str, winner: str) -> str:
        d, days = disputes[did], s["outcome_days"]
        S = d["state"]
        if stakes(did):
            if winner == "S":   # the state defended its own region: nothing moves
                return ""
            return rung(did, lambda sid: foe(did, f"transfer_state = {sid}") + f" set_global_flag = {{ flag = {flag(did, 'moved')} value = 1 days = 1 }}")
        if d["kind"] == "water":
            on_s, on_f = (lambda x: f"{S} = {{ {x} }}"), (lambda x: foe(did, x))
            w, l = (on_s, on_f) if winner == "S" else (on_f, on_s)
            return (w(f"add_timed_idea = {{ idea = {WATER_WON} days = {days} }}") + " "
                    + l(f"add_timed_idea = {{ idea = {WATER_LOST} days = {days} }}"))
        b = d.get("prize", "industrial_complex")
        first = d["seat"] if winner == "S" else (d.get("front") or [None])[0]
        take = f"random_owned_state = {{ limit = {{ {b} > 0 }} remove_building = {{ type = {b} level = 1 }} }}"
        if first:
            take = (f"if = {{ limit = {{ {first} = {{ is_owned_by = ROOT {b} > 0 }} }} {first} = {{ remove_building = {{ type = {b} level = 1 }} }} }} "
                    f"else = {{ {take} }}")
        give = (f"capital_scope = {{ add_extra_state_shared_building_slots = 1 "
                f"add_building_construction = {{ type = {b} level = 1 instant_build = yes }} }}")
        # ROOT inside the loser's block is wrong for every_country, so the seat check names the owner condition.
        if winner == "S":
            return foe(did, take.replace("is_owned_by = ROOT", f"is_owned_by = PREV")) + f" {S} = {{ {give} }}"
        return f"{S} = {{ {take.replace('is_owned_by = ROOT', f'is_owned_by = {S}')} }} " + foe(did, give)

    def defended(did: str, winner: str) -> str:
        if not fed:
            return ""
        won = f"{p}_fed_defended_won" if winner == "S" else f"{p}_fed_defended_lost"
        return f"if = {{ limit = {{ has_global_flag = {flag(did, 'defended')} country_exists = FED }} {won} = yes }}"

    def win(did: str, winner: str, war: bool = False) -> str:
        """Scope-free: `winner` ("S" or "F") wins the dispute. The winner is satisfied until it
        loses one, so only the loser may reopen it. A war's win also moves the spoils, and the loser then waits
        revenge_days (dynamics.md section 12.7)."""
        S, days = disputes[did]["state"], s["outcome_days"]
        on_s = lambda x: f"{S} = {{ {x} }}"
        on_f = lambda x: foe(did, x)
        w, l = (on_s, on_f) if winner == "S" else (on_f, on_s)
        out = (w(f"add_timed_idea = {{ idea = {WON} days = {days} }}") + " " + l(f"add_timed_idea = {{ idea = {LOST} days = {days} }}") + " "
               + (spoils(did, winner) + " " + defended(did, winner) if war else "")
               + " " + side_log(did, winner, f"{did} won {'by war' if war else 'without war'} by"))
        sat = w(f"set_country_flag = {flag(did, 'satisfied')}")
        out += " " + l(f"clr_country_flag = {flag(did, 'satisfied')}")
        if war:
            if stakes(did) and winner == "F":
                sat = f"if = {{ limit = {{ has_global_flag = {flag(did, 'moved')} {holds(did)} }} {w(f"clr_country_flag = {flag(did, 'satisfied')}")} }} else = {{ {sat} }} clr_global_flag = {flag(did, 'moved')}"
            out += " " + l(f"set_country_flag = {{ flag = {flag(did, 'humbled')} value = 1 days = {s['revenge_days']} }}")
        out += " " + sat
        return out + f" {flag(did, 'settle')} = yes"

    def treaty_signed(did: str) -> str:
        d = disputes[did]
        gain = (f"if = {{ limit = {{ country_exists = FED {d['state']} = {{ has_country_flag = {REC} }} }} {p}_fed_arbitrated = yes }}"
                if fed and d.get("confirms") else "")
        return (f"{flag(did, 'settle')} = yes set_global_flag = {{ flag = {flag(did, 'settled')} value = 1 days = {s['compact_days']} }} {until(did, 'settled', s['compact_days'])} "
                f"{d['state']} = {{ add_stability = 0.02 }} {foe(did, 'add_stability = 0.02')} {gain} {log(f'{did} treaty signed')}")

    def start_war(did: str, attacker: str) -> str:
        """Scope-free: the war over the dispute begins, `attacker` ("S" or "F") declaring."""
        d = disputes[did]
        S = d["state"]
        if attacker == "S":
            declare = foe(did, f"{S} = {{ declare_war_on = {{ target = PREV type = take_state_focus generator = {{ {d['seat']} }} }} }}")
            mark = f"{S} = {{ set_country_flag = {flag(did, 'attacker')} {press(did, 'S')} }}"
        else:
            gen = rung(did, lambda sid: f"declare_war_on = {{ target = {S} type = take_state_focus generator = {{ {sid} }} }}") if stakes(did) \
                else f"declare_war_on = {{ target = {S} type = take_state_focus generator = {{ {' '.join(map(str, d['front']))} }} }}"
            declare = foe(did, gen)
            mark = foe(did, f"set_country_flag = {flag(did, 'attacker')} {press(did, 'F')}")
        suspend = ""
        if fed:
            suspend = (f"if = {{ limit = {{ {S} = {{ is_in_faction_with = FED is_faction_leader = no }} }} set_global_flag = {flag(did, 'compact_war')} "
                       f"{S} = {{ set_country_flag = {flag(did, 'suspended')} leave_faction = yes }} }}")
        tell = (f"if = {{ limit = {{ has_global_flag = {flag(did, 'compact_war')} country_exists = FED }} "
                f"FED = {{ country_event = {{ id = {ns}.{index[did] * 10 + 6} days = 1 }} }} }}") if fed else ""
        return (f"clr_global_flag = {flag(did, 'standoff')} set_global_flag = {flag(did, 'war')} "
                f"set_global_flag = {{ flag = {flag(did, 'truce_wait')} value = 1 days = {s['truce_days']} }} {mark} "
                f"{S} = {{ if = {{ limit = {{ has_idea = {STANDOFF} }} remove_ideas = {STANDOFF} }} }} "
                + foe(did, f"if = {{ limit = {{ has_idea = {STANDOFF} }} remove_ideas = {STANDOFF} }}")
                + f" {suspend} {declare} {tell} {side_log(did, attacker, f'{did} war declared by')}")

    def stronger(did: str, ratio: float) -> str:
        """Trigger, state scope: the state is at least `ratio` times as strong as the foreign party."""
        return any_foe(did, f"strength_ratio = {{ tag = {disputes[did]['state']} ratio < {round(1 / ratio, 2)} }}")

    def weaker(did: str, ratio: float) -> str:
        return any_foe(did, f"strength_ratio = {{ tag = {disputes[did]['state']} ratio > {round(1 / ratio, 2)} }}")

    index = {did: i for i, did in enumerate(disputes, 1)}

    # ------------------------------------------------------------- effects ----
    eff = ["# Generated by tools/foreign.py from data/foreign.toml. Do not edit.\n"]
    for did, d in disputes.items():
        S = d["state"]
        lines = [f"{flag(did, 'settle')} = {{"]
        for g in ("standoff", "young", "war", "truce_wait", "defended", "compact_war", "london"):
            lines.append(f"\tclr_global_flag = {flag(did, g)}")
        if fed:
            lines.append(f"\tif = {{ limit = {{ country_exists = {S} {S} = {{ has_country_flag = {flag(did, 'suspended')} }} }} "
                         f"{S} = {{ clr_country_flag = {flag(did, 'suspended')} }} "
                         f"if = {{ limit = {{ country_exists = FED FED = {{ is_in_faction = yes }} {S} = {{ is_in_faction = no }} }} "
                         f"FED = {{ add_to_faction = {S} }} }} }}")
        lines.append(f"\tset_global_flag = {{ flag = {flag(did, 'settled')} value = 1 days = {s['rematch_days']} }} {until(did, 'settled', s['rematch_days'])}")
        unclaim = " ".join(f"remove_state_claim = {sid}" for sid in d.get("front", []) + stakes(did))
        lines.append(f"\tevery_country = {{ limit = {{ has_country_flag = {flag(did, 'press')} }} "
                     f"subtract_from_variable = {{ var = {CLAIMS} value = 1 }} clamp_variable = {{ var = {CLAIMS} min = 0 }} }}")
        lines.append(f"\tevery_country = {{ limit = {{ OR = {{ tag = {S} {holders(did)} }} }} "
                     + " ".join(f"clr_country_flag = {flag(did, f)}" for f in ("press", "attacker", "asked", "no_surrender"))
                     + f" if = {{ limit = {{ has_idea = {STANDOFF} }} remove_ideas = {STANDOFF} }} }}")
        lines.append(f"\tif = {{ limit = {{ country_exists = {S} }} {S} = {{ remove_state_claim = {d['seat']} }} }}")
        if unclaim:
            lines.append(f"\tevery_country = {{ limit = {{ {holders(did)} }} {unclaim} }}")
        lines.append("}\n")
        eff.append("\n".join(lines))
    # Hooks for other content: <prefix>_fx_<id>_treaty closes any dispute as by treaty (the Texas tree's "Honour the
    # 1911 Award" for the Chamizal, the California tree's "A Colorado Treaty"), and "Hold the Chamizal" puts Mexico on
    # the pressed step (foreign.md section 4, M1).
    for did in disputes:
        eff.append(f"{p}_fx_{did}_treaty = {{\n\t{treaty_signed(did)}\n}}\n")
    if "chamizal" in disputes:
        eff.append(f"{p}_fx_chamizal_held = {{\n\t{foe('chamizal', press('chamizal', 'F'))}\n}}\n")

    weekly = [f"{p}_foreign_weekly = {{"]
    for did, d in disputes.items():
        S = d["state"]
        i = index[did]
        # Run from the state's scope. A surrender goes to the game's own peace conference, and this closes the dispute after it.
        weekly.append(
            f"\tif = {{ limit = {{ tag = {S} has_global_flag = {flag(did, 'war')} }} "
            f"if = {{ limit = {{ NOT = {{ {any_foe(did, f'has_war_with = {S}')} }} }} {log(f'{did} war ended outside the dispute')} {flag(did, 'settle')} = yes }} "
            f"else = {{ "
            f"if = {{ limit = {{ NOT = {{ has_global_flag = {flag(did, 'truce_wait')} }} }} "
            f"set_global_flag = {{ flag = {flag(did, 'truce_wait')} value = 1 days = 14 }} "
            f"every_country = {{ limit = {{ has_country_flag = {flag(did, 'attacker')} }} country_event = {{ id = {ns}.{i * 10 + 4} }} }} }} "
            f"every_country = {{ limit = {{ OR = {{ tag = {S} {is_foe(did)} }} has_capitulated = no surrender_progress > {s['sue_progress']} "
            f"NOT = {{ has_country_flag = {flag(did, 'no_surrender')} }} NOT = {{ has_country_flag = {flag(did, 'asked')} }} }} "
            f"set_country_flag = {{ flag = {flag(did, 'asked')} value = 1 days = 14 }} country_event = {{ id = {ns}.{i * 10 + 5} }} }} }} }}")
        # The state is gone (annexed in some other war): the dispute closes.
        weekly.append(f"\tif = {{ limit = {{ OR = {{ has_global_flag = {flag(did, 'war')} has_global_flag = {flag(did, 'standoff')} }} NOT = {{ country_exists = {S} }} {is_foe(did)} }} {flag(did, 'settle')} = yes }}")
        # Nobody on the other side any more, or one side serves the other.
        weekly.append(f"\tif = {{ limit = {{ tag = {S} has_global_flag = {flag(did, 'standoff')} NOT = {{ has_global_flag = {flag(did, 'war')} }} "
                      f"OR = {{ NOT = {{ {any_foe(did)} }} {any_foe(did, f'OR = {{ is_subject_of = {S} {S} = {{ is_subject_of = PREV }} }}')} }} }} "
                      f"{log(f'{did} standoff closed')} {flag(did, 'settle')} = yes }}")
    weekly.append("}\n")
    eff.append("\n".join(weekly))
    text = "\n".join(eff)
    c.emit(f"common/scripted_effects/{p}_foreign_effects.txt", text)
    c.check_script(text, "tools/foreign.py effects")

    # ------------------------------------------------------- on_actions ----
    startup = []
    for tag, table in data.get("opinion", {}).items():
        for t, v in table.items():
            name = f"{p}_fx_good_neighbour" if v > 0 else f"{p}_fx_old_grievance"
            startup.append(f"\t\t\tif = {{ limit = {{ country_exists = {tag} country_exists = {t} }} {tag} = {{ "
                           f"add_opinion_modifier = {{ target = {t} modifier = {name} }} }} }}")
            # A province that holds the ground of a quarrel starts with the power's opinion of the state.
            did = next((k for k, d in disputes.items() if d["foreign"] == tag and d["state"] == t), None)
            if did and len(powers[tag]["holders"]) > 1:
                startup.append(f"\t\t\tif = {{ limit = {{ country_exists = {t} }} every_country = {{ limit = {{ {is_foe(did)} NOT = {{ tag = {tag} }} }} "
                               f"add_opinion_modifier = {{ target = {t} modifier = {name} }} }} }}")
    states_ = sorted({d["state"] for d in disputes.values()})
    holder_tags = sorted({t for pw_ in powers.values() for t in pw_["holders"]})
    c.emit(f"common/on_actions/{p}_foreign.txt",
           "on_actions = {\n"
           "\ton_startup = {\n\t\teffect = {\n" + "\n".join(startup)
           + f"\n\t\t\tif = {{ limit = {{ country_exists = MEX }} MEX = {{ country_event = {{ id = {mx}.9 days = 1 }} "
           f"country_event = {{ id = {mx}.1 days = {days_from_start(s['calles_rising'])} }} "
           f"country_event = {{ id = {mx}.10 days = {days_from_start(s['oil_strike'])} }} }} }}\n\t\t}}\n\t}}\n"
           f"\ton_weekly = {{\n\t\teffect = {{\n"
           f"\t\t\tif = {{ limit = {{ OR = {{ {' '.join(f'tag = {t}' for t in states_)} {' '.join(f'original_tag = {t}' for t in holder_tags)} }} }} "
           f"{p}_foreign_weekly = yes }}\n"
           f"\t\t\tif = {{ limit = {{ tag = MEX }} {p}_mexico_weekly = yes }}\n\t\t}}\n\t}}\n"
           "}\n")
    c.check_script(text, "tools/foreign.py surrender event")

    c.emit(f"common/opinion_modifiers/{p}_foreign.txt",
           "opinion_modifiers = {\n"
           f"\t{p}_fx_old_grievance = {{\n\t\tvalue = -10\n\t}}\n"
           f"\t{p}_fx_good_neighbour = {{\n\t\tvalue = 10\n\t}}\n"
           f"\t{p}_fx_sided_against = {{\n\t\tvalue = -15\n\t\tdecay = 1\n\t}}\n"
           f"\t{p}_fx_london_terms = {{\n\t\tvalue = -30\n\t\tdecay = 1\n\t}}\n"
           f"\t{p}_fx_oil_protest = {{\n\t\tvalue = -25\n\t\tdecay = 1\n\t}}\n"
           f"\t{p}_fx_oil_accepted = {{\n\t\tvalue = 15\n\t}}\n"
           "}\n")
    c.loc += [f' {p}_fx_old_grievance: "Old border grievances"', f' {p}_fx_good_neighbour: "Good neighbors"',
              f' {p}_fx_sided_against: "Took the other side over the border waters"',
              f' {p}_fx_london_terms: "Sacrificed by London"', f' {p}_fx_oil_protest: "The oil quarrel"',
              f' {p}_fx_oil_accepted: "Accepted the oil decree"']

    # ----------------------------------------------------------- decisions ----
    cat = f"{p}_foreign_category"
    c.emit(f"common/decisions/categories/{p}_foreign.txt",
           f"{cat} = {{\n\ticon = GFX_decision_category_generic_foreign_policy\n"
           f"\tallowed = {{ OR = {{ {' '.join(f'tag = {t}' for t in states_)} {' '.join(f'original_tag = {t}' for t in holder_tags)} }} }}\n"
           f"\tvisible = {{ is_ai = yes }}     # people have a panel (tools/border_panel.py)\n}}\n")
    c.loc += [f' {cat}: "Across the Border"',
              f' {cat}_desc: "Every quarrel on the Mexican and Canadian borders was Washington\'s to manage, by treaty and by joint '
              f'commission. Now each has one state on the American side of the table. Press a claim, put troops on the line, '
              f'sign a treaty or, after {s["earliest_war"].replace(".", "-")}, fight for it. Canada cannot go to war itself, and '
              f'a state that threatens Canada must reckon with London."']
    dec = [f"{cat} = {{"]
    for did, d in disputes.items():
        S, i, seat = d["state"], index[did], d["seat"]
        e = i * 10
        name_ = d["name"]
        power = pw(did)["name"]
        opens = f"date > {d['opens']}" if "opens" in d else ""
        base_open = (f"NOT = {{ has_global_flag = {flag(did, 'settled')} }} NOT = {{ has_global_flag = {flag(did, 'war')} }} {opens}")
        not_done = f"NOT = {{ has_country_flag = {flag(did, 'satisfied')} }} NOT = {{ has_country_flag = {flag(did, 'humbled')} }}"
        canada = not pw(did)["war"]
        for side in ("S", "F"):
            # A subject and its overlord have no quarrel to press (as in tools/disputes.py), and a puppet state none with anybody.
            free = ""
            if side == "S":
                allowed = f"tag = {S}"
                free = "is_subject = no"
                there = any_foe(did, f"NOT = {{ is_subject_of = {S} }}")
                them_press = any_foe(did, f"has_country_flag = {flag(did, 'press')}")
                at_war = any_foe(did, f"has_war_with = {S}")
                bud = budget(S)
                old = "OR = { has_country_flag = dsa_agenda_expand NOT = { has_government = democratic } }"
                strong, weak = stronger(did, 1.2), weaker(did, 1.4)
                mood_bold, mood_meek = BOLD, MEEK
                who = power
                tell = lambda ev: foe(did, f"country_event = {{ id = {ns}.{ev} }}")
            else:
                allowed = holders(did)
                there = f"owns_state = {seat} country_exists = {S} NOT = {{ is_subject_of = {S} }}"
                them_press = f"{S} = {{ has_country_flag = {flag(did, 'press')} }}"
                at_war = f"has_war_with = {S}"
                bud = budget_power(pw(did), s)
                old = "OR = { has_government = fascism has_government = communism }"
                strong = f"strength_ratio = {{ tag = {S} ratio > 1.2 }}"
                weak = f"strength_ratio = {{ tag = {S} ratio < 0.7 }}"
                mood_bold, mood_meek = HARD, SOFT
                who = f"[{S}.GetNameDef]"
                tell = lambda ev: f"{S} = {{ country_event = {{ id = {ns}.{ev} }} }}"
            sfx = "s" if side == "S" else "f"
            grade_c = old if d["grade"] == "C" else ""
            presser = d.get("by") in (None, S if side == "S" else d["foreign"])
            if presser and bud:
                nm = f"{flag(did, 'press')}_{sfx}"
                dec += [f"\t{nm} = {{", "\t\ticon = generic_political_discourse", f"\t\tallowed = {{ {allowed} }}",
                        f"\t\tvisible = {{ {there} {base_open} NOT = {{ has_country_flag = {flag(did, 'press')} }} {holds(did)} {grade_c} {not_done} }}",
                        f"\t\tavailable = {{ {free} NOT = {{ {at_war} }} NOT = {{ check_variable = {{ {CLAIMS} > {bud - 1} }} }} }}",
                        f"\t\tcost = {s['foreign_press_cost']}", "\t\tfire_only_once = no",
                        "\t\tcomplete_effect = {", f"\t\t\t{press(did, side)}", f"\t\t\t{tell(e + 1)}", "\t\t}",
                        f"\t\tai_will_do = {{ base = {8 if not canada else 4} modifier = {{ factor = 1.5 {strong} }} "
                        f"modifier = {{ factor = 0.3 {weak} }} modifier = {{ factor = 0.2 has_war = yes }} "
                        f"modifier = {{ factor = 1.5 has_political_power > 150 }} {mood_bold} }}", "\t}"]
                c.loc += [f' {nm}: "Press Our Claim: {name_}"',
                          f' {nm}_desc: "{d["desc"]} We will press the matter with {who} and make them answer for it."']

            nm = f"{flag(did, 'standoff')}_{sfx}"
            lever = ""
            if "lever_until" in d:
                lt = d["lever_until"]
                if side == "F":
                    lever = (f"if = {{ limit = {{ date < {lt} }} {S} = {{ add_timed_idea = {{ idea = {WATER_LOST} days = {s['lever_days']} }} }} }}")
                else:
                    lever = (f"if = {{ limit = {{ date > {lt} }} " + foe(did, f"add_timed_idea = {{ idea = {WATER_LOST} days = {s['lever_days']} }}") + " }")
            dec += [f"\t{nm} = {{", "\t\ticon = generic_fortification", f"\t\tallowed = {{ {allowed} }}",
                    f"\t\tvisible = {{ {there} {base_open} has_country_flag = {flag(did, 'press')} NOT = {{ has_global_flag = {flag(did, 'standoff')} }} }}",
                    f"\t\tavailable = {{ {free} NOT = {{ {at_war} }} }}",
                    f"\t\tcost = {s['standoff_cost']}", "\t\tfire_only_once = no",
                    "\t\tcomplete_effect = {",
                    f"\t\t\tset_global_flag = {flag(did, 'standoff')}",
                    f"\t\t\tset_global_flag = {{ flag = {flag(did, 'young')} value = 1 days = {s['standoff_days']} }} {until(did, 'young', s['standoff_days'])}",
                    f"\t\t\tadd_timed_idea = {{ idea = {STANDOFF} days = 365 }}", f"\t\t\t{lever}", f"\t\t\t{tell(e + 2)}", "\t\t}",
                    f"\t\tai_will_do = {{ base = {10 if not canada else 3} modifier = {{ factor = 2 {strong} }} "
                    f"modifier = {{ factor = 0 {weak} }} modifier = {{ factor = 0.2 has_war = yes }} {mood_bold} }}", "\t}"]
            c.loc += [f' {nm}: "Troops to the Line: {name_}"',
                      f' {nm}_desc: "Send troops to the border and dare {who} to do something about it.'
                      + (f' After {s["standoff_days"]} days the quarrel can become a war."' if can_war(did) else ' This quarrel stops short of war."')]

            # Escalation. Canada never escalates; a state that escalates against Canada asks London first.
            if can_war(did) and (side == "S" or pw(did)["war"]):
                nm = f"{flag(did, 'escalate')}_{sfx}"
                if side == "S" and canada:
                    eng = pw(did)["dominion_of"]
                    effect = [f"set_global_flag = {{ flag = {flag(did, 'london')} value = 1 days = {s['london_days']} }}",
                              f"if = {{ limit = {{ country_exists = {eng} {any_foe(did, under(eng))} }} "
                              f"{eng} = {{ country_event = {{ id = {ns}.{e + 7} days = 1 }} }} }} else = {{ {start_war(did, 'S')} }}"]
                    title, desc = (f"Threaten {power}: {name_}",
                                   f"The standoff has gone on long enough. We will take what we claim from {power}. {power} is a dominion of the British Crown: London will "
                                   f"decide whether to fight for it, settle the matter over Ottawa's head, or send it to a joint commission.")
                    extra = f"NOT = {{ has_global_flag = {flag(did, 'london')} }}"
                    weight = (f"base = 1 modifier = {{ factor = 2 {strong} }} modifier = {{ factor = 0 {weak} }} "
                              f"modifier = {{ factor = 0.1 has_war = yes }} {BOLD}")
                else:
                    effect = [start_war(did, side)]
                    title, desc = (f"Settle It by Force: {name_}",
                                   f"The standoff has gone on long enough. After {s['truce_days']} days of war we will be offered terms; "
                                   f"a side close to collapse may concede the dispute.")
                    # Not by a power that is already falling: in the 0.10a run a Mexican faction losing its civil war
                    # went to war over the Chamizal and conceded it two days later.
                    extra = "NOT = { surrender_progress > 0.1 }"
                    weight = (f"base = 4 modifier = {{ factor = 2 {strong} }} modifier = {{ factor = 0 {weak} }} "
                              f"modifier = {{ factor = 0.1 has_war = yes }} {mood_bold}")
                faction = (f"NOT = {{ {any_foe(did, 'is_in_faction_with = ROOT')} }}" if side == "S" else f"NOT = {{ is_in_faction_with = {S} }}")
                dec += [f"\t{nm} = {{", "\t\ticon = generic_military", f"\t\tallowed = {{ {allowed} }}",
                        f"\t\tvisible = {{ {there} {base_open} has_global_flag = {flag(did, 'standoff')} {holds(did)} }}",
                        "\t\tavailable = {", f"\t\t\tNOT = {{ has_global_flag = {flag(did, 'young')} }}", f"\t\t\tdate > {s['earliest_war']}",
                        f"\t\t\t{faction} {free}", f"\t\t\tNOT = {{ {at_war} }}", f"\t\t\t{extra}", "\t\t}",
                        f"\t\tcost = {s['escalate_cost']}", "\t\tfire_only_once = no",
                        "\t\tcomplete_effect = {", *[f"\t\t\t{x}" for x in effect], "\t\t}",
                        f"\t\tai_will_do = {{ {weight} }}", "\t}"]
                c.loc += [f' {nm}: "{title}"', f' {nm}_desc: "{desc}"']

            nm = f"{flag(did, 'compact')}_{sfx}"
            dec += [f"\t{nm} = {{", "\t\ticon = generic_civil_support", f"\t\tallowed = {{ {allowed} }}",
                    f"\t\tvisible = {{ {there} {base_open} OR = {{ has_country_flag = {flag(did, 'press')} {them_press} }} }}",
                    f"\t\tavailable = {{ NOT = {{ {at_war} }} NOT = {{ has_global_flag = {flag(did, 'young')} }} }}",
                    f"\t\tcost = {s['compact_cost']}", "\t\tfire_only_once = no", f"\t\tdays_re_enable = {s['compact_cooldown']}",
                    "\t\tcomplete_effect = {", f"\t\t\t{tell(e + 3)}", "\t\t}",
                    f"\t\tai_will_do = {{ base = {1 if side == 'S' else 3} modifier = {{ factor = 3 {weak} }} "
                    f"modifier = {{ factor = 0.3 {strong} }} {mood_meek} }}", "\t}"]
            c.loc += [f' {nm}: "Propose {d["treaty"][0].upper() + d["treaty"][1:]}: {name_}"',
                      f' {nm}_desc: "Offer {who} {d["treaty"]}: both sides drop their claims and the quarrel is closed for three years."']
    dec.append("}")
    dec = add_decision_logs(dec, log)
    text = "\n".join(dec) + "\n"
    c.emit(f"common/decisions/{p}_foreign.txt", text)
    c.check_script(text, "tools/foreign.py decisions")

    # -------------------------------------------------------------- events ----
    ev = [f"add_namespace = {ns}\n"]

    def event(eid: int, kind: str, options: list[str], trigger: str = "", namespace: str = ns, extra: str = "") -> str:
        return "\n".join(["country_event = {", f"\tid = {namespace}.{eid}", f"\ttitle = {namespace}.{eid}.t",
                          f"\tdesc = {namespace}.{eid}.d", f"\tpicture = {pictures[kind]}", "\tis_triggered_only = yes",
                          *([f"\ttrigger = {{ {trigger} }}"] if trigger else []), *([extra] if extra else []), *options, "}\n"])

    def option(key: str, chance: str, *effects: str, namespace: str = ns) -> str:
        return "\n".join(["\toption = {", f"\t\tname = {key}", f"\t\tai_chance = {{ {chance} }}",
                          f"\t\t{log(f'event option {key} by [ROOT.GetTag]')}", *[f"\t\t{x}" for x in effects], "\t}"])

    for did, d in disputes.items():
        S, i = d["state"], index[did]
        e, n, short = i * 10, d["name"], d["name"].removeprefix("The ")
        power = pw(did)["name"]
        strong_f = f"strength_ratio = {{ tag = FROM ratio > 1.2 }}"
        weak_f = f"strength_ratio = {{ tag = FROM ratio < 0.6 }}"
        # .1 FROM pressed a claim on ROOT: counter-press, offer a treaty, give way.
        ev.append(event(e + 1, "press", [
            option(f"{ns}.{e + 1}.a", f"base = 50 modifier = {{ factor = 0.3 {weak_f} }}",
                   act(did, press(did, "S"), press(did, "F")), "add_war_support = 0.02"),
            option(f"{ns}.{e + 1}.b", "base = 25", f"FROM = {{ country_event = {{ id = {ns}.{e + 3} }} }}"),
            option(f"{ns}.{e + 1}.c", f"base = 5 modifier = {{ factor = 3 strength_ratio = {{ tag = FROM ratio < 0.5 }} }}",
                   act(did, win(did, "F"), win(did, "S")))]))
        c.loc += [f' {ns}.{e + 1}.t: "{n}: [From.GetNameDefCap] Presses a Claim"',
                  f' {ns}.{e + 1}.d: "{d["desc"]} Now [From.GetNameDef] has laid formal claim to what is ours and demands an answer."',
                  f' {ns}.{e + 1}.a: "Our claim is the better one."',
                  f' {ns}.{e + 1}.b: "Propose {d["treaty"]}."',
                  f' {ns}.{e + 1}.c: "Let them have it."']
        # .2 FROM put troops on the line: hold or pull back.
        ev.append(event(e + 2, "standoff", [
            option(f"{ns}.{e + 2}.a", f"base = 60 modifier = {{ factor = 0.2 {weak_f} }} modifier = {{ factor = 2 {strong_f} }}",
                   act(did, press(did, "S"), press(did, "F")), f"add_timed_idea = {{ idea = {STANDOFF} days = 365 }}"),
            option(f"{ns}.{e + 2}.b", f"base = 15 modifier = {{ factor = 3 {weak_f} }}", act(did, win(did, "F"), win(did, "S")))]))
        c.loc += [f' {ns}.{e + 2}.t: "{n}: Troops on the Line"',
                  f' {ns}.{e + 2}.d: "[From.GetNameDefCap] has sent troops to the border over {short}. Our officers on the spot ask for orders."',
                  f' {ns}.{e + 2}.a: "Hold the line."',
                  f' {ns}.{e + 2}.b: "Pull back. It is not worth a war."']
        # .3 FROM offers the treaty.
        ev.append(event(e + 3, "compact", [
            option(f"{ns}.{e + 3}.a", f"base = 25 modifier = {{ factor = 2 {strong_f} }} modifier = {{ factor = 0.3 strength_ratio = {{ tag = FROM ratio < 0.7 }} }} "
                   f"modifier = {{ factor = 2 has_government = democratic }} modifier = {{ factor = 0.3 has_government = fascism }}",
                   treaty_signed(did)),
            option(f"{ns}.{e + 3}.b", "base = 50")]))
        c.loc += [f' {ns}.{e + 3}.t: "{n}: A Treaty Offered"',
                  f' {ns}.{e + 3}.d: "[From.GetNameDefCap] proposes {d["treaty"]}: both sides drop their claims, and {short} is closed for three years."',
                  f' {ns}.{e + 3}.a: "Sign it."',
                  f' {ns}.{e + 3}.b: "We will not sign away our rights."']

        # .4 to the attacker: terms after truce_days, on the lines as they stand.
        s_surr = f"{S} = {{ surrender_progress > 0.1 }}"
        f_surr = any_foe(did, "surrender_progress > 0.1")
        held = f"if = {{ limit = {{ {takes(did)} }} {end_war(did)} {win(did, 'F', war=True)} }} else_" if stakes(did) else ""
        terms = (held + f"if = {{ limit = {{ {s_surr} NOT = {{ {f_surr} }} }} {end_war(did)} {win(did, 'F', war=True)} }} "
                 f"else_if = {{ limit = {{ {f_surr} NOT = {{ {s_surr} }} }} {end_war(did)} {win(did, 'S', war=True)} }} "
                 f"else = {{ {end_war(did)} {log(f'{did} drawn')} {flag(did, 'settle')} = yes }}")
        # A player on the other side is asked as well (tools/disputes.py).
        live = lambda x, did=did: f"if = {{ limit = {{ has_global_flag = {flag(did, 'war')} }} {x} }}"  # noqa: E731

        def ask(eid: int, otherwise: str, did=did) -> str:
            S = disputes[did]["state"]
            call = f"country_event = {{ id = {ns}.{eid} }}"
            return live(f"if = {{ limit = {{ OR = {{ AND = {{ tag = {S} {any_foe(did, 'is_ai = no')} }} AND = {{ NOT = {{ tag = {S} }} {S} = {{ is_ai = no }} }} }} }} "
                        f"{act(did, foe(did, f'if = {{ limit = {{ is_ai = no }} {call} }}'), f'{S} = {{ {call} }}')} }} else = {{ {otherwise} }}", did)
        won = act(did, win(did, "S", war=True), win(did, "F", war=True))
        ev.append(event(500 + i, "concede", [
            option(f"{ns}.{500 + i}.a", "base = 80", live(f"{end_war(did)} {won}")),
            option(f"{ns}.{500 + i}.b", "base = 20", f"FROM = {{ set_country_flag = {{ flag = {flag(did, 'no_surrender')} value = 1 days = 60 }} }}")]))
        ev.append(event(600 + i, "truce", [
            option(f"{ns}.{600 + i}.a", "base = 80", live(terms)),
            option(f"{ns}.{600 + i}.b", "base = 20", f"set_global_flag = {{ flag = {flag(did, 'truce_wait')} value = 1 days = {s['truce_retry_days']} }}")]))
        c.loc += [f' {ns}.{500 + i}.t: "{n}: An Offer to Concede"',
                  f' {ns}.{500 + i}.d: "[From.GetNameDefCap] has asked for peace and will give up the dispute over {short}. All other ground our '
                  f'troops hold goes back to its owner. If we refuse, the war goes on."',
                  f' {ns}.{500 + i}.a: "Accept, and bring the troops home."', f' {ns}.{500 + i}.b: "Refuse. We fight on."',
                  f' {ns}.{600 + i}.t: "{n}: Terms Offered"',
                  f' {ns}.{600 + i}.d: "Neutral envoys have brought an armistice over {short}, and [From.GetNameDef] is ready to sign. A side '
                  f'holding the ground it fights for keeps it. Otherwise whichever side is closer to breaking gives up the dispute, and if neither '
                  f'is, both drop their claims. All other ground goes back to its owner."',
                  f' {ns}.{600 + i}.a: "Accept the armistice."', f' {ns}.{600 + i}.b: "Fight on."']
        ev.append(event(e + 4, "truce", [
            option(f"{ns}.{e + 4}.a", "base = 60 modifier = { factor = 2 surrender_progress > 0.1 }", ask(600 + i, terms)),
            option(f"{ns}.{e + 4}.b", "base = 40", f"set_global_flag = {{ flag = {flag(did, 'truce_wait')} value = 1 days = {s['truce_retry_days']} }}")]))
        c.loc += [f' {ns}.{e + 4}.t: "{n}: Terms Offered"',
                  f' {ns}.{e + 4}.d: "The war over {short} has gone on for months. Neutral envoys propose an armistice on the lines as they '
                  f'stand: a side holding the ground it fights for keeps it, otherwise whichever side is closer to breaking gives up the '
                  f'dispute, and if neither is, both drop their claims."',
                  f' {ns}.{e + 4}.a: "Accept the armistice."', f' {ns}.{e + 4}.b: "Fight on."']
        # .5 to a side close to surrender: concede the dispute.
        ev.append(event(e + 5, "concede", [
            option(f"{ns}.{e + 5}.a", "base = 60 modifier = { factor = 3 surrender_progress > 0.5 }",
                   ask(500 + i, end_war(did) + " " + act(did, win(did, "F", war=True), win(did, "S", war=True)))),
            option(f"{ns}.{e + 5}.b", "base = 40", f"set_country_flag = {{ flag = {flag(did, 'no_surrender')} value = 1 days = 60 }}", "add_war_support = 0.05")]))
        c.loc += [f' {ns}.{e + 5}.t: "{n}: The Front Is Breaking"',
                  f' {ns}.{e + 5}.d: "Our lines will not hold much longer. If we give up {short} now, the enemy will make peace. If we fight on, we may lose far more."',
                  f' {ns}.{e + 5}.a: "Concede the dispute."', f' {ns}.{e + 5}.b: "Never."']
        events = [e + k for k in range(1, 6)] + [500 + i, 600 + i]

        # .6 to Washington: a Compact member's war with a foreign power. Bring the Compact in, or leave it.
        if fed and can_war(did):
            join = foe(did, f"every_country = {{ limit = {{ OR = {{ tag = FED is_in_faction_with = FED }} NOT = {{ tag = {S} }} "
                            f"NOT = {{ has_war_with = PREV }} }} add_to_war = {{ targeted_alliance = {S} enemy = PREV hostility_reason = asked_to_join }} }}")
            ev.append(event(e + 6, "crisis", [
                option(f"{ns}.{e + 6}.a", f"base = 10 modifier = {{ factor = 4 {any_foe(did, f"has_country_flag = {flag(did, 'attacker')}")} }} "
                       f"modifier = {{ factor = 2 {any_foe(did, 'NOT = { has_government = democratic }')} }} "
                       f"modifier = {{ factor = 0 has_political_power < {s['defend_cost']} }}",
                       f"add_political_power = -{s['defend_cost']}", f"set_global_flag = {flag(did, 'defended')}", join),
                option(f"{ns}.{e + 6}.b", "base = 20", f"{p}_fed_stood_aside = yes")]))
            c.loc += [f' {ns}.{e + 6}.t: "{n}: A Member at War with {power}"',
                      f' {ns}.{e + 6}.d: "[{S}.GetNameDefCap], a member of our Union Compact, is at war with {power} over {short}. The other members have '
                      f'stood their troops down. The Monroe Doctrine was the Union\'s word to the world: we can bring the whole Compact in, or leave '
                      f'[{S}.GetNameDef] to settle it alone."',
                      f' {ns}.{e + 6}.a: "The Compact stands together against a foreign power."',
                      f' {ns}.{e + 6}.b: "It is a border quarrel. Let them settle it."']
            events.append(e + 6)

        # .7 to Britain: a state threatens Canada. .8 to Canada: London's terms.
        if not pw(did)["war"] and can_war(did):
            eng = pw(did)["dominion_of"]
            hostile = ("OR = { NOT = { has_government = democratic } is_in_faction = yes }")
            ev.append(event(e + 7, "crisis", [
                option(f"{ns}.{e + 7}.a", f"base = 5 modifier = {{ factor = 10 has_war = yes }} modifier = {{ factor = 10 date > 1939.9.1 }} "
                       f"modifier = {{ factor = 10 FROM = {{ {hostile} }} }}", start_war(did, "S")),
                option(f"{ns}.{e + 7}.b", "base = 50 modifier = { factor = 0.2 date > 1939.9.1 }",
                       foe(did, f"country_event = {{ id = {ns}.{e + 8} days = 1 }}")),
                option(f"{ns}.{e + 7}.c", "base = 40", treaty_signed(did))],
                trigger=f"FROM = {{ exists = yes }} {any_foe(did, under(eng))}"))
            c.loc += [f' {ns}.{e + 7}.t: "A Dominion Threatened: {n}"',
                      f' {ns}.{e + 7}.d: "[From.GetNameDefCap] has put troops on the Canadian border over {short} and threatens to take what it '
                      f'claims by force. Ottawa cannot declare war, and looks to London. In 1903 we gave the Americans the Alaska boundary rather '
                      f'than quarrel with them; we can do the same now, stand by Canada and fight, or send the question to a joint commission."',
                      f' {ns}.{e + 7}.a: "Canada is the King\'s dominion. We stand by it."',
                      f' {ns}.{e + 7}.b: "Settle it from London, in the Americans\' favor."',
                      f' {ns}.{e + 7}.c: "Refer it to a joint commission."']
            ev.append(event(e + 8, "crisis", [
                option(f"{ns}.{e + 8}.a", "base = 70 modifier = { factor = 0.5 NOT = { has_government = democratic } }",
                       win(did, "S"), f"add_opinion_modifier = {{ target = {eng} modifier = {p}_fx_london_terms }}",
                       "if = { limit = { has_government = democratic } add_stability = -0.03 } else = { add_stability = -0.05 }"),
                option(f"{ns}.{e + 8}.b", "base = 30", treaty_signed(did), "add_political_power = -25")]))
            c.loc += [f' {ns}.{e + 8}.t: "London\'s Terms: {n}"',
                      f' {ns}.{e + 8}.d: "London has decided {short} over our heads, as it decided the Alaska boundary in 1903: [{S}.GetNameDef] is '
                      f'to have its way, for the sake of peace in North America. We can submit, and the country will not soon forgive Britain '
                      f'for it, or refuse and insist on a joint commission, which will split the difference."',
                      f' {ns}.{e + 8}.a: "We submit, under protest."',
                      f' {ns}.{e + 8}.b: "Canada will not be bargained away again. A joint commission."']
            events += [e + 7, e + 8]
        c.known_events.update(f"{ns}.{k}" for k in events)
    text = "\n".join(ev)
    c.emit(f"events/{ns}.txt", text)
    c.check_script(text, "tools/foreign.py events")

    # ---------------------------------------------------------- AI strategy ----
    ai = ["# Generated by tools/foreign.py from data/foreign.toml. Do not edit.\n"]
    for did, d in disputes.items():
        S, f_tag = d["state"], d["foreign"]
        for us, them, allowed in ((S, f_tag, f"original_tag = {S}"), (f_tag, S, holders(did))):
            ai.append("\n".join([
                f"{p}_fx_{did}_{us}_antagonize = {{", f"\tallowed = {{ {allowed} }}",
                f"\tenable = {{ has_country_flag = {flag(did, 'press')} }}",
                f"\tabort = {{ NOT = {{ has_country_flag = {flag(did, 'press')} }} }}",
                f'\tai_strategy = {{ type = antagonize id = "{them}" value = 100 }}', "}\n"]))
            if can_war(did):
                ai.append("\n".join([
                    f"{p}_fx_{did}_{us}_conquer = {{", f"\tallowed = {{ {allowed} }}",
                    f"\tenable = {{ has_global_flag = {flag(did, 'war')} has_war_with = {them} }}",
                    f"\tabort = {{ NOT = {{ has_war_with = {them} }} }}",
                    f'\tai_strategy = {{ type = conquer id = "{them}" value = 150 }}', "}\n"]))
    c.emit(f"common/ai_strategy/{p}_foreign.txt", "\n".join(ai))

    c.foreign = {"settings": s, "all": disputes, "power": pw, "flag": flag, "is_foe": is_foe, "any_foe": any_foe, "stakes": stakes, "holds": holds,
                 "budget": lambda did, side: budget(disputes[did]["state"]) if side == "S" else budget_power(pw(did), s)}
    build_mexico(c, s, mx, pictures, log, option, event)


def budget_power(power: dict, s: dict) -> int:
    return s["claim_budget"][power["tier"] - 1]


def days_from_start(date: str) -> int:
    return (datetime.date(*map(int, date.split("."))) - datetime.date(1936, 1, 1)).days


def build_mexico(c, s: dict, mx: str, pictures: dict, log, option, event) -> None:
    """Mexico's civil war of 1936 (docs/lore.md; foreign.md section 9) and the oil chain (section 10)."""
    p = c.prefix
    RISING, OIL_DONE, UNION, BOARD = f"{p}_mex_rising", f"{p}_mex_oil_taken", f"{p}_mex_oil_union", f"{p}_mex_oil_board"
    NATIONALIZE, SHELL = "MEX_focus_nationalize_the_oil_fields", "MEX_focus_royal_dutch_shell"
    companies = ["TEX", "NJE", "NYK"]   # the homes of the Texas Company, Standard of New Jersey and Sinclair
    companies = [t for t in companies if t in c.nations]
    callistas = " ".join(map(str, s["callista_states"]))

    def to_companies(eid: int) -> str:
        return " ".join(f"if = {{ limit = {{ country_exists = {t} }} {t} = {{ country_event = {{ id = {mx}.{eid} days = 2 }} }} }}" for t in companies)

    # The Callista rising. Calles will not get on the plane: Sonora, Sinaloa, Baja California and Chihuahua rise for
    # him, and Cedillo takes the moment to raise San Luis Potosí and the north-east (.15 below). The centre keeps the
    # capital and the south. If Mexico took "Jefe Máximo", Calles is inside the government and only Cedillo rises, with
    # the base game's own event, mexico.1.
    calles = (f"random_other_country = {{ limit = {{ original_tag = MEX has_war_with = ROOT owns_state = {s['callista_states'][0]} }} "
              f"save_event_target_as = {p}_callistas }} "
              f"if = {{ limit = {{ has_event_target = {p}_callistas }} "
              f"MEX_plutarco_calles = {{ set_nationality = event_target:{p}_callistas }} "
              f"event_target:{p}_callistas = {{ add_country_leader_role = {{ character = MEX_plutarco_calles "
              f"country_leader = {{ expire = \"1965.1.1\" ideology = fascism_ideology traits = {{ el_jefe_maximo }} }} promote_leader = yes }} "
              f"{log('the Callista rising began [This.GetTag]')} }} }}")
    rising = (f"set_global_flag = {RISING} "
              f"if = {{ limit = {{ NOT = {{ has_completed_focus = MEX_focus_jefe_maximo }} }} "
              f"if = {{ limit = {{ has_government = fascism }} start_civil_war = {{ ideology = neutrality size = {s['callista_size']} states = {{ {callistas} }} keep_all_characters = yes }} }} "
              f"else = {{ start_civil_war = {{ ideology = fascism size = {s['callista_size']} states = {{ {callistas} }} keep_all_characters = yes }} }} "
              f"{calles} }} "
              f"if = {{ limit = {{ NOT = {{ has_global_flag = flag_mexico_cedillo_has_revolted }} }} "
              f"if = {{ limit = {{ has_completed_focus = MEX_focus_jefe_maximo }} country_event = {{ id = mexico.1 days = 3 }} }} "
              f"else = {{ country_event = {{ id = {mx}.15 days = 3 }} }} }}")
    ev = [f"add_namespace = {mx}\n"]
    ev.append(event(1, "war", [
        option(f"{mx}.1.a", "base = 50", "add_manpower = 20000", "add_stability = -0.05", namespace=mx),
        option(f"{mx}.1.b", "base = 50", "army_experience = 10", "add_war_support = 0.05", "add_political_power = -50", namespace=mx)],
        trigger=f"tag = MEX NOT = {{ has_global_flag = {RISING} }}", namespace=mx,
        extra=f"\tfire_only_once = yes\n\timmediate = {{ hidden_effect = {{ {rising} }} }}"))   # hidden: or the event lists the script line by line
    c.loc += [f' {mx}.1.t: "The General Will Not Go"',
              f' {mx}.1.d: "The order went out to put Plutarco Elías Calles on a plane to the north, as we did with Morones and León. The '
              f'Jefe Máximo refused it. Sonora, where his family ruled for a decade, has declared for him; Sinaloa, Chihuahua and '
              f'Baja California have followed, and the Gold Shirts we dissolved in February are marching under his name. In San Luis '
              f'Potosí General Cedillo has his own agrarian army and his own ambitions. The north will not be given back without a war."',
              f' {mx}.1.a: "Arm the agrarian reserves."',
              f' {mx}.1.b: "The army will do its duty."']

    # .15 Cedillo's rising. The game refuses a second civil war in a country that has one, and the base game's event then
    # gave his ten divisions to Calles, in all 42 runs up to 1.4v. So he gets a country of his own, at war with the
    # government and not with Calles. The flag stands down the base game's Cedillo mission and its event.
    CED = f"event_target:{p}_cedillistas"
    unit = ("random_owned_controlled_state = { create_unit = { division = \"division_template = \\\"Brigada de Infantería\\\" "
            "start_experience_factor = 0.2 force_equipment_variants = { infantry_equipment_0 = { owner = \\\"%s\\\" } }\" owner = PREV } }")
    cedillo = "\n\t\t".join([
        "set_global_flag = flag_mexico_cedillo_has_revolted",
        *[f"if = {{ limit = {{ has_idea = {i} }} remove_ideas = {i} }}" for i in ("MEX_cedillo_tension", "MEX_cedillo_tension_2",
                                                                                   "MEX_cedillo_tension_3", "MEX_cedillo_tension_4")],
        # Reserved, and with its regions from the first moment: a new country without land is gone before the next line runs.
        "create_dynamic_country = {", "\toriginal_tag = MEX", "\tcopy_tag = MEX", "\treserve_dynamic_country = yes",
        f"\tsave_global_event_target_as = {p}_cedillistas",
        *[f"\tif = {{ limit = {{ {st} = {{ is_owned_by = ROOT }} }} transfer_state = {st} }}" for st in s["cedillo_states"]], "}",
        f"every_state = {{ limit = {{ is_core_of = ROOT }} add_core_of = {CED} }}",
        f"MEX_saturnino_cedillo = {{ set_nationality = {CED} }}",
        f"{CED} = {{",
        f"\tset_cosmetic_tag = {p.upper()}_CEDILLISTAS",
        "\tset_politics = { ruling_party = neutrality elections_allowed = no }",
        "\tset_popularities = { neutrality = 70 fascism = 15 communism = 5 democratic = 10 }",
        "\tset_stability = 0.5", "\tset_war_support = 0.5",
        "\tadd_country_leader_role = { character = MEX_saturnino_cedillo country_leader = { expire = \"1965.1.1\" ideology = despotism "
        "traits = { strongman_of_san_luis_potosi } } promote_leader = yes }",
        "\tadd_field_marshal_role = { character = MEX_saturnino_cedillo traits = { trait_reckless } skill = 3 attack_skill = 4 "
        "defense_skill = 2 planning_skill = 2 logistics_skill = 2 }",
        "\tdivision_template = { name = \"Brigada de Infantería\" division_names_group = SPAN_INFB_01 regiments = { "
        "infantry = { x = 0 y = 0 } infantry = { x = 0 y = 1 } infantry = { x = 0 y = 2 } } priority = 0 }",
        *["\t" + unit % ("GER", "ENG")[k % 2] for k in range(s["cedillo_divisions"])],
        "\tadd_equipment_to_stockpile = { type = infantry_equipment amount = 1000 producer = ENG }",
        "\tdeclare_war_on = { target = ROOT type = civil_war }",
        "\t" + log("Cedillo rose as [This.GetTag]"), "}"])
    owns = " ".join(f"owns_state = {st}" for st in s["cedillo_states"])
    ev.append(event(15, "war", [option(f"{mx}.15.a", "base = 1", namespace=mx)],
                    trigger=f"tag = MEX NOT = {{ has_global_flag = flag_mexico_cedillo_has_revolted }} OR = {{ {owns} }}", namespace=mx,
                    extra=f"\tfire_only_once = yes\n\timmediate = {{ hidden_effect = {{\n\t\t{cedillo}\n\t}} }}"))
    c.loc += [f' {mx}.15.t: "General Cedillo Stops Waiting"',
              f' {mx}.15.d: "In March General Cedillo was for the president, and told everyone so. He has an army of his own, veterans with '
              f'rifles on land that he gave them himself, and he was waiting to see how things went in Sonora. He has stopped waiting.\\n\\n'
              f'San Luis Potosí and Tamaulipas are his as of this morning. He says that he is not for Calles. He is for the farmer who owns his own '
              f'field, and he wants other things as well. He has a list."',
              f' {mx}.15.a: "Traitor!"']
    for i in ("", "_neutrality", "_democratic", "_fascism", "_communism"):
        c.loc += [f' {p.upper()}_CEDILLISTAS{i}: "Cedillista Mexico"', f' {p.upper()}_CEDILLISTAS{i}_DEF: "Cedillista Mexico"',
                  f' {p.upper()}_CEDILLISTAS{i}_ADJ: "Cedillista"']

    # Fallback: if Mexico finishes "Exile Calles" before the date, the rising comes then.
    weekly = [f"{p}_mexico_weekly = {{",
              f"\tif = {{ limit = {{ has_completed_focus = MEX_focus_exile_calles NOT = {{ has_global_flag = {RISING} }} }} country_event = {{ id = {mx}.1 }} }}",
              # The expropriation, by the decree below or by the base game's focus: the companies' states answer.
              f"\tif = {{ limit = {{ has_completed_focus = {NATIONALIZE} NOT = {{ has_global_flag = {OIL_DONE} }} }} "
              f"set_global_flag = {OIL_DONE} {log('Mexico expropriated the oil')} {to_companies(13)} }}",
              "}\n"]

    # .9 at the start: the base game gives the empty USA tag resource rights on Tamaulipas and Coahuila.
    ev.append("\n".join(["country_event = {", f"\tid = {mx}.9", "\thidden = yes", "\tis_triggered_only = yes",
                         "\timmediate = {", "\t\tUSA = { remove_resource_rights = 479 remove_resource_rights = 480 }", "\t}", "}\n"]))

    # .10 the oil workers' strike: back the union (the decree can come in half a year) or the labour board (as history).
    oil_open = f"tag = MEX has_idea = MEX_oil_concessions NOT = {{ has_completed_focus = {NATIONALIZE} }} NOT = {{ has_completed_focus = {SHELL} }}"
    ev.append(event(10, "oil", [
        option(f"{mx}.10.a", "base = 60", f"set_country_flag = {UNION}", "add_stability = 0.02",
               f"country_event = {{ id = {mx}.12 days = {s['oil_decree_days']} }}", to_companies(11), namespace=mx),
        option(f"{mx}.10.b", "base = 40", f"set_country_flag = {BOARD}", "add_political_power = 25",
               f"country_event = {{ id = {mx}.12 days = {s['oil_board_days']} }}", namespace=mx)],
        trigger=oil_open, namespace=mx))
    c.loc += [f' {mx}.10.t: "The Oil Strike"',
              f' {mx}.10.d: "The oil workers\' union has struck against the foreign companies at Tampico, Poza Rica and Minatitlán, demanding '
              f'a single contract. The companies say they cannot pay. In other years a note from Washington would have '
              f'had marines behind it. The one that came this week had a stamp."',
              f' {mx}.10.a: "The government stands with the workers."',
              f' {mx}.10.b: "Send it to the labor board."']
    # .11 to a company's state: the strike.
    ev.append(event(11, "oil", [
        option(f"{mx}.11.a", "base = 40", f"add_opinion_modifier = {{ target = FROM modifier = {p}_fx_oil_protest }}",
               f"FROM = {{ add_opinion_modifier = {{ target = ROOT modifier = {p}_fx_oil_protest }} }}", "add_political_power = 15", namespace=mx),
        option(f"{mx}.11.b", "base = 60", namespace=mx)], trigger="FROM = { exists = yes }", namespace=mx))
    c.loc += [f' {mx}.11.t: "Trouble at Tampico"',
              f' {mx}.11.d: "[From.GetNameDefCap] has taken the oil workers\' side against the companies, and the companies\' offices here '
              f'ask the governor to say something. Their wells are in Mexico; their shareholders, and their taxes, are here."',
              f' {mx}.11.a: "We stand behind our companies."',
              f' {mx}.11.b: "It is Mexico\'s affair."']
    # .12 the decree: expropriate now (the base game's focus, completed by the decree, so its reward and Britain's
    # answer, mexico.2, follow) or wait.
    ev.append(event(12, "oil", [
        option(f"{mx}.12.a", f"base = 70 modifier = {{ factor = 0.5 has_country_flag = {BOARD} }}",
               f"complete_national_focus = {NATIONALIZE}", namespace=mx),
        option(f"{mx}.12.b", "base = 30", "add_political_power = 25", namespace=mx)], trigger=oil_open, namespace=mx))
    c.loc += [f' {mx}.12.t: "Only a Note from Washington"',
              f' {mx}.12.d: "The companies have refused every award. In 1927 Washington talked of intervention over less. Today it '
              f'can only write. A decree of expropriation would give Mexico its oil, and leave London, a handful of American states and whoever '
              f'speaks for Washington to answer it as best they can."',
              f' {mx}.12.a: "Decree the expropriation."',
              f' {mx}.12.b: "Not yet."']
    # .13 to a company's state: Mexico has taken the oil. Protest, demand compensation, or accept.
    ev.append(event(13, "oil", [
        option(f"{mx}.13.a", "base = 30", "add_opinion_modifier = { target = MEX modifier = dsa_fx_oil_protest }",
               "MEX = { add_opinion_modifier = { target = ROOT modifier = dsa_fx_oil_protest } }", "add_war_support = 0.02", namespace=mx),
        option(f"{mx}.13.b", "base = 50", f"MEX = {{ country_event = {{ id = {mx}.14 days = 2 }} }}", namespace=mx),
        option(f"{mx}.13.c", "base = 20", "add_opinion_modifier = { target = MEX modifier = dsa_fx_oil_accepted }",
               "MEX = { add_opinion_modifier = { target = ROOT modifier = dsa_fx_oil_accepted } }", "add_stability = -0.01", namespace=mx)],
        trigger="country_exists = MEX", namespace=mx))
    c.loc += [f' {mx}.13.t: "Mexico Takes the Oil"',
              f' {mx}.13.d: "Mexico has expropriated the foreign oil companies, ours among them. Their wells, refineries and tankers are now '
              f'the nation\'s. The companies want us to make Mexico pay; we have no navy to send, and Washington\'s protest will carry no more weight than ours."',
              f' {mx}.13.a: "Protest in the strongest terms."',
              f' {mx}.13.b: "Demand compensation."',
              f' {mx}.13.c: "Accept it, and trade with Mexico as before."']
    # .14 to Mexico: a state demands compensation.
    ev.append(event(14, "oil", [
        option(f"{mx}.14.a", "base = 50 modifier = { factor = 0.3 has_political_power < 50 }", "add_political_power = -50",
               "add_opinion_modifier = { target = FROM modifier = dsa_fx_oil_accepted }",
               "FROM = { add_opinion_modifier = { target = ROOT modifier = dsa_fx_oil_accepted } add_stability = 0.02 }", namespace=mx),
        option(f"{mx}.14.b", "base = 50", "add_stability = 0.02",
               "FROM = { add_opinion_modifier = { target = ROOT modifier = dsa_fx_oil_protest } add_war_support = 0.02 }", namespace=mx)],
        trigger="FROM = { exists = yes }", namespace=mx))
    c.loc += [f' {mx}.14.t: "A Claim for the Wells"',
              f' {mx}.14.d: "[From.GetNameDefCap] demands compensation for its companies\' wells. Paying buys goodwill north of the river '
              f'and costs us dearly; refusing is popular here and will not be forgotten there."',
              f' {mx}.14.a: "Agree to pay, in installments."',
              f' {mx}.14.b: "The oil belongs to the nation."']
    c.known_events.update(f"{mx}.{k}" for k in (1, 9, 10, 11, 12, 13, 14))
    text = "\n".join(ev)
    c.emit(f"events/{mx}.txt", text)
    c.check_script(text, "tools/foreign.py Mexico events")
    eff = "# Generated by tools/foreign.py. Do not edit.\n\n" + "\n".join(weekly)
    c.emit(f"common/scripted_effects/{p}_mexico_effects.txt", eff)
    c.check_script(eff, "tools/foreign.py Mexico effects")
