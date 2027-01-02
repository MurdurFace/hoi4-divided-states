"""Disputes between state nations (docs/design/dynamics.md section 3), generated from data/disputes.toml.

Each dispute has two parties and an escalation ladder that either party can climb:
  press      claim the other party's state and demand an answer (event .1: counter-claim, offer a compact, give way)
  standoff   put the Guard on the line (event .2: hold the line or back down)
  escalate   after standoff_days, and not before earliest_war, declare war over the dispute
  compact    offer a settlement at any point short of war (event .3)
  break      leave, or expel the other party from, a shared bloc so the standoff can go on
At war, the attacker is offered terms after truce_days (event .4: white peace, the side nearer surrender loses the
dispute) and either side close to surrender may concede it (event .5); refusing both can end in annexation.
A dispute settled by compact stays closed for compact_days; one won or lost reopens after rematch_days (revenge_days
after a war), and then only the loser may press it. Winning or losing leaves a timed spirit on each side. Ending a dispute war
makes peace between everyone who joined it on either side, so allies do not fight on alone.

State lives in flags: dsa_dsp_<id>_press (country, on each side that has pressed), and the global flags
dsa_dsp_<id>_standoff, _young (standoff too recent to escalate), _war, _truce_wait and _settled; the attacker
carries dsa_dsp_<id>_attacker. Events are numbered dsa_dispute.<n*10 + k> for the n-th dispute.
"""
from __future__ import annotations

import datetime
import re
import tomllib

from common import DATA, ROOT

WON, LOST, STANDOFF = "dsa_dispute_won_spirit", "dsa_dispute_lost_spirit", "dsa_border_standoff_spirit"
KINDS = {"territory", "prize", "water"}
# Agendas (tools/agendas.py): expanders press and fight harder, survivors and restorers settle.
BOLD = ("modifier = { factor = 1.5 has_country_flag = dsa_agenda_expand } "
        "modifier = { factor = 0.5 has_country_flag = dsa_agenda_survive } "
        "modifier = { factor = 0.7 has_country_flag = dsa_agenda_restore }")
MEEK = ("modifier = { factor = 2 has_country_flag = dsa_agenda_survive } "
        "modifier = { factor = 2 has_country_flag = dsa_agenda_restore } "
        "modifier = { factor = 0.5 has_country_flag = dsa_agenda_expand }")
WATER_WON, WATER_LOST = "dsa_water_rights_won_spirit", "dsa_water_rights_lost_spirit"
PRIZES = {"industrial_complex", "dockyard"}


# Peace between THIS and PREV, two countries at war. Where one of them has surrendered (an ally of the side that settles, say), the
# game's peace conference is held between the two alone: a white peace would leave the loser occupied for good (New York in the first
# multiplayer match). A white peace only ends a war between the two sides' leaders. In the third 0.9 run Michigan joined the Axis,
# and its capitulations left about 25 states at war with it into 1942, as Germany led its side. Where the white peace leaves the two
# at war, a limited conference with nothing to share ends it.
_CONFERENCE = "start_peace_conference = {{ tag = PREV score_factor = {} winner_scope = LIMITED loser_scope = LIMITED }}"
PEACE_WITH_PREV = (
    f"if = {{ limit = {{ has_capitulated = no PREV = {{ has_capitulated = yes }} }} {_CONFERENCE.format(1)} }} "
    f"else_if = {{ limit = {{ has_capitulated = yes PREV = {{ has_capitulated = no }} }} PREV = {{ {_CONFERENCE.format(1)} }} }} "
    f"else = {{ white_peace = {{ tag = PREV }} if = {{ limit = {{ has_war_with = PREV }} {_CONFERENCE.format(0)} }} }}")


def add_decision_logs(lines: list[str], log) -> list[str]:
    """Put a log line naming the decision at the top of every complete_effect."""
    out, name = [], ""
    for line in lines:
        m = re.match(r"\t(\w+) = \{$", line)
        name = m.group(1) if m else name
        out.append(line)
        if line.strip() == "complete_effect = {":
            out.append(f"\t\t\t{log(f'decision {name}')}")
    return out


def clocks(text: str) -> str:
    """Keep the day on which a closed dispute, or a young standoff, runs out: the panel counts the days (tools/dispute_panel.py)."""
    return re.sub(r"set_global_flag = \{ flag = (\w+_dsp_\w+_(?:settled|young)) value = 1 days = (\d+) \}",
                  r"\g<0> set_variable = { global.\1_until = global.num_days } add_to_variable = { global.\1_until = \2 }", text)


def split_actions(lines: list[str]) -> tuple[str, str, dict]:
    """Give every decision's effect a name, so that a person's button does what the AI's decision does.
    Returns the decisions, the effects, and what each button needs: visible, available, cost."""
    effects, actions = [], {}

    def block(m) -> str:
        name, body = m.group(1), m.group(2)
        visible = re.search(r"^\t\tvisible = \{ (.*) \}$", body, re.M).group(1)
        available = re.search(r"^\t\tavailable = \{(.*?)\}$(?=\n\t\tcost)", body, re.M | re.S)
        cost = int(re.search(r"^\t\tcost = (\d+)$", body, re.M).group(1))
        done = re.search(r"^\t\tcomplete_effect = \{\n(.*?)\n\t\t\}$", body, re.M | re.S)
        actions[name] = {"visible": visible, "available": " ".join(available.group(1).split()) if available else "", "cost": cost, "effect": f"{name}_do"}
        effects.append(f"{name}_do = {{\n{done.group(1)}\n}}\n")
        body = body.replace(done.group(0), f"\t\tcomplete_effect = {{ {name}_do = yes }}")
        return f"\t{name} = {{\n{body}\n\t}}"
    text = re.sub(r"^\t(\w+) = \{\n(.*?)\n\t\}$", block, "\n".join(lines), flags=re.M | re.S)
    return text, "\n".join(effects), actions


def build(c) -> None:
    """Checks the data, then writes the ladder's decisions, events and effects, the rules for ending wars that no dispute started,
    and the AI's strategies. Leaves `c.disputes` for the panel (tools/dispute_panel.py)."""
    path = DATA / "disputes.toml"
    if not path.exists():
        return
    with open(path, "rb") as fh:
        data = tomllib.load(fh)
    s, disputes = data["settings"], data["disputes"]
    p = c.prefix
    ns = f"{p}_dispute"
    ans = f"{p}_arbitration"     # Washington's arbitration and mediation (docs/design/dynamics.md section 7)
    REC = f"{p}_recognises_washington"
    fed = "FED" in c.nations
    research = ROOT / "docs" / "research" / "us"

    CLAIMS = f"{p}_claims_pressed"   # open claims a country is pressing, counted against its tier's budget

    def budget(tag: str) -> int:
        return s["claim_budget"][c.blocs["nations"].get(tag, {}).get("tier", 5) - 1]

    # --------------------------------------------------------------- checks ----
    for did, d in disputes.items():
        where = f"data/disputes.toml: {did}"
        a, b = d["parties"]
        for t in (a, b):
            if t not in c.nations:
                c.errors.append(f"{where}: party {t} is not a generated nation")
        if a == b:
            c.errors.append(f"{where}: both parties are {a}")
        if d["kind"] not in KINDS or d["grade"] not in ("A", "B", "C"):
            c.errors.append(f"{where}: kind must be one of {sorted(KINDS)} and grade A, B or C")
        if (d["grade"] == "C") != ("by" in d) or d.get("by", a) not in (a, b):
            c.errors.append(f"{where}: a grade C claim, and only one, needs `by`, one of the parties")
        if not d.get("sources"):
            c.errors.append(f"{where}: no sources")
        for src in d.get("sources", []):
            if not (research / f"{src}.md").exists():
                c.errors.append(f"{where}: source dossier docs/research/us/{src}.md does not exist")
        # What winning a war gives: the stake state (territory with a map split), a building (prize, and territory
        # without a split) or water rights (water). Before 0.5's splits every dispute war ended in a white peace
        # with only spirits changing hands.
        if isinstance(d.get("stake"), dict):
            # A pair of stakes (docs/design/regions.md section 7, decision 3): each party holds one region, or a
            # ladder of them, and presses for the other's.
            pair = d["stake"]
            if d["kind"] != "territory" or sorted(pair) != sorted((a, b)) or any(
                    t in c.nations and any(sid not in c.nations[t]["states"] for sid in (v if isinstance(v, list) else [v]))
                    for t, v in pair.items()):
                c.errors.append(f"{where}: a pair of stakes must name both parties, each with a state (or a list of "
                                "states) it owns, in a territory dispute")
        elif "stake" in d:
            ladder = d["stake"] if isinstance(d["stake"], list) else [d["stake"]]
            if d["kind"] != "territory" or not ladder or len(set(ladder)) != len(ladder) or not all(
                    any(sid in c.nations[t]["states"] for t in (a, b) if t in c.nations) for sid in ladder):
                c.errors.append(f"{where}: stake must be a territory dispute's state, or a list of them, each owned by one of the parties")
        elif d["kind"] != "water" and d.get("prize", "industrial_complex") not in PRIZES:
            c.errors.append(f"{where}: prize must be one of {sorted(PRIZES)}")
        if d.get("start_pressed") and budget(d["start_pressed"]) == 0:
            c.errors.append(f"{where}: start_pressed is a tier 5 state, which has no claims to press (claim_budget)")
        if "spark" in d:
            k = d["spark"]
            if k["to"] not in (a, b) or budget(k["to"]) == 0 or d.get("by", k["to"]) != k["to"]:
                c.errors.append(f"{where}: the spark must go to a party that may press the claim (claim_budget, `by`)")
            if not 0 < k.get("chance", 100) <= 100 or not k["from"].startswith("1936."):
                c.errors.append(f"{where}: a spark needs a day in 1936 and a chance of 1 to 100")
        if d.get("start_pressed") and d["start_pressed"] not in (a, b):
            c.errors.append(f"{where}: start_pressed must be one of the parties")
    for idea in (WON, LOST, STANDOFF, WATER_WON, WATER_LOST):
        if idea not in c.known_ideas:
            c.errors.append(f"tools/disputes.py: spirit {idea} is missing from data/ideas/disputes.toml")
    if any(t not in c.nations for d in disputes.values() for t in d["parties"]):
        return
    datetime.date(*map(int, s["earliest_war"].split(".")))   # fails loudly on a malformed date

    pictures = {"press": "GFX_report_event_generic_read_write", "standoff": "GFX_report_event_generic_defensive_preparations",
                "compact": "GFX_report_event_generic_sign_treaty1", "truce": "GFX_report_event_generic_handshake",
                "concede": "GFX_report_event_generic_soldiers_surrendering",
                "crisis": "GFX_report_event_generic_conference",
                "court": "GFX_report_event_generic_parliament"}
    for pic in pictures.values():
        if c.refs.gfx and pic not in c.refs.gfx:
            c.errors.append(f"tools/disputes.py: event picture {pic} does not exist in the game")

    with open(DATA / "danger.toml", "rb") as fh:
        deters = tomllib.load(fh)["settings"]["league_deters"]

    def states(tag: str) -> list[int]:
        return c.nations[tag]["states"]

    def ladder(did: str, them: str) -> list[int]:
        """The stakes in order when pressing against `them`: one state, a ladder fought over one rung at a time
        (dynamics.md section 12.2), or `them`'s half of a pair (regions.md section 7, decision 3)."""
        def as_list(v):
            return [] if v is None else v if isinstance(v, list) else [v]
        stake = disputes[did].get("stake")
        if isinstance(stake, dict):
            # `them`'s own half first, then the other's, so a loser that gave up its half can win it back after
            # revenge_days (consolidation: only the loser may reopen a dispute decided by war).
            return as_list(stake.get(them)) + [sid for t, v in stake.items() if t != them for sid in as_list(v)]
        return as_list(stake)

    def target(did: str, them: str) -> list[int]:
        """Every state a dispute can be fought over: its stakes if it has them, otherwise all of the other party's."""
        return ladder(did, them) or states(them)

    def rung(did: str, owner: str, body) -> str:
        """Run body(sid) for the first stake on the ladder against `owner` that `owner` holds."""
        out = ""
        for k, sid in enumerate(ladder(did, owner)):
            out += f"{'if' if k == 0 else 'else_if'} = {{ limit = {{ {owner} = {{ owns_state = {sid} }} }} {body(sid)} }} "
        return out.strip()

    def takes(did: str, taker: str, owner: str) -> str:
        """Trigger: `taker` controls the stake it would take from `owner` (the first on the ladder `owner` still holds)."""
        out = []
        stakes_ = ladder(did, owner)
        for k, sid in enumerate(stakes_):
            before = " ".join(f"NOT = {{ owns_state = {e} }}" for e in stakes_[:k])
            out.append(f"AND = {{ {owner} = {{ owns_state = {sid} {before} }} {taker} = {{ controls_state = {sid} }} }}")
        return f"OR = {{ {' '.join(out)} }}" if out else ""

    def holds(did: str, them: str) -> str:
        """Trigger: `them` holds a stake (always true for a dispute with no stake)."""
        stakes_ = ladder(did, them)
        if not stakes_:
            return ""
        return f"{them} = {{ owns_state = {stakes_[0]} }}" if len(stakes_) == 1 else \
            f"{them} = {{ OR = {{ {' '.join(f'owns_state = {sid}' for sid in stakes_)} }} }}"

    def log(what: str) -> str:
        """A line in game.log for the observer runs: grep it for "DSA-LOG". The game date is filled in by the game."""
        return f'log = "DSA-LOG [GetDateText] {what}"'

    def flag(did: str, what: str) -> str:
        return f"{p}_dsp_{did}_{what}"

    def vs(did: str, body) -> str:
        """Run body(us, them) for whichever party ROOT is."""
        a, b = disputes[did]["parties"]
        return f"if = {{ limit = {{ tag = {a} }} {body(a, b)} }} else = {{ {body(b, a)} }}"

    def end_war(winner: str, loser: str) -> str:
        """Peace between everyone on the winner's side (it and its bloc) and everyone on the loser's.
        Allies fighting allies count too: in the fourth observer run Colorado, Wyoming's ally, fought on against
        Nebraska's allies after the North Platte was settled, and pulled Wyoming back in."""
        # Guarantors count as part of a side too: in the tenth observer run Colorado joined Wyoming's North Platte
        # war, was left at war with Nebraska's bloc when Wyoming conceded, and was annexed.
        return (f"if = {{ limit = {{ {winner} = {{ has_capitulated = no }} {loser} = {{ has_capitulated = no }} }} {winner} = {{ white_peace = {{ tag = {loser} }} }} }} "
                f"every_country = {{ limit = {{ OR = {{ tag = {winner} is_in_faction_with = {winner} has_guaranteed = {winner} }} }} "
                f"every_country = {{ limit = {{ has_war_with = PREV OR = {{ tag = {loser} is_in_faction_with = {loser} has_guaranteed = {loser} }} }} "
                f"{PEACE_WITH_PREV} }} }}")

    def spoils(did: str, winner: str, loser: str) -> str:
        d, days = disputes[did], s["outcome_days"]
        if "stake" in d:
            # The global flag tells win() that a rung moved, so a ladder with rungs left stays live (section 12.2).
            return rung(did, loser, lambda sid: f"{winner} = {{ transfer_state = {sid} }} set_global_flag = {{ flag = {flag(did, 'moved')} value = 1 days = 1 }}")
        if d["kind"] == "water":
            return (f"{winner} = {{ add_timed_idea = {{ idea = {WATER_WON} days = {days} }} }} "
                    f"{loser} = {{ add_timed_idea = {{ idea = {WATER_LOST} days = {days} }} }}")
        b = d.get("prize", "industrial_complex")
        where = (f"random_owned_controlled_state = {{ limit = {{ is_coastal = yes }}" if b == "dockyard" else "capital_scope = {")
        return (f"{loser} = {{ random_owned_state = {{ limit = {{ {b} > 0 }} remove_building = {{ type = {b} level = 1 }} }} }} "
                f"{winner} = {{ {where} add_extra_state_shared_building_slots = 1 "
                f"add_building_construction = {{ type = {b} level = 1 instant_build = yes }} }} }}")

    def stakes(did: str) -> str:
        """What the winner of a war takes, for decision text."""
        d = disputes[did]
        a, b = d["parties"]
        if isinstance(d.get("stake"), dict):
            x, y = (", ".join(f"[{sid}.GetName]" for sid in (d["stake"][t] if isinstance(d["stake"][t], list) else [d["stake"][t]])) for t in (a, b))
            return f"The loser gives up its stake: {x} or {y}."
        if len(ladder(did, b)) > 1:
            return ("The winner takes the first of " + ", ".join(f"[{sid}.GetName]" for sid in ladder(did, b))
                    + " that the loser still holds, one war at a time.")
        if "stake" in d:
            return f"The winner takes [{ladder(did, b)[0]}.GetName]."
        if d["kind"] == "water":
            return "The winner takes the water rights, and the loser's fields go dry."
        return ("The winner takes a dockyard from the loser's yards." if d.get("prize") == "dockyard"
                else "The winner takes a factory from the loser.")

    def compact_in(did: str) -> str:
        """Trigger, any scope: a party to the dispute is in Washington's Union Compact."""
        a, b = disputes[did]["parties"]
        return f"country_exists = FED OR = {{ {a} = {{ is_in_faction_with = FED }} {b} = {{ is_in_faction_with = FED }} }}"

    def defended(did: str, winner: str, loser: str) -> str:
        """Legitimacy for a war Washington brought the Compact into (section 12.3)."""
        if not fed:
            return ""
        return (f"if = {{ limit = {{ has_global_flag = {flag(did, 'defended')} country_exists = FED }} "
                f"if = {{ limit = {{ {winner} = {{ OR = {{ is_in_faction_with = FED has_country_flag = {flag(did, 'suspended')} }} }} }} {p}_fed_defended_won = yes }} "
                f"else_if = {{ limit = {{ {loser} = {{ OR = {{ is_in_faction_with = FED has_country_flag = {flag(did, 'suspended')} }} }} }} {p}_fed_defended_lost = yes }} }}")

    def win(did: str, winner: str, loser: str, war: bool = False) -> str:
        # Spoils only for a war's end (armistice, concession, capitulation). In the eighth observer run they also
        # came with giving way to a claim or backing down from a standoff, so Kansas City and the Upper Peninsula
        # changed hands in 1936 without a shot fired.
        how = "by war" if war else "without war"
        out = (f"{winner} = {{ add_timed_idea = {{ idea = {WON} days = {s['outcome_days']} }} }} "
               f"{loser} = {{ add_timed_idea = {{ idea = {LOST} days = {s['outcome_days']} }} }} "
               f"{spoils(did, winner, loser) + ' ' + defended(did, winner, loser) if war else ''} "
               f"{log(f'{did} won {how} {winner} lost {loser}')} {flag(did, 'settle')} = yes")
        # Only the loser may reopen a dispute, so the winner is satisfied until it loses one. Without this a dispute won by
        # war went back and forth (Wisconsin lost Green Bay to Michigan three times in the fourth 0.6 run), and one won
        # without war was won again by the same side every two years (17 of the 33 such wins in the 0.10d run).
        satisfied = f"{winner} = {{ set_country_flag = {flag(did, 'satisfied')} }}"
        out += f" {loser} = {{ clr_country_flag = {flag(did, 'satisfied')} }}"
        if not war:
            return f"{out} {satisfied}"
        # After a war the loser waits revenge_days. A ladder whose winner took a rung, with rungs left, stays live for the
        # winner too (docs/design/dynamics.md section 12.2).
        live = holds(did, loser)
        if live:
            satisfied = (f"if = {{ limit = {{ has_global_flag = {flag(did, 'moved')} {live} }} {winner} = {{ clr_country_flag = {flag(did, 'satisfied')} }} }} else = {{ {satisfied} }} "
                         f"clr_global_flag = {flag(did, 'moved')}")
        return (f"{out} {loser} = {{ set_country_flag = {{ flag = {flag(did, 'humbled')} value = 1 days = {s['revenge_days']} }} }} "
                f"{satisfied}")

    def press(did: str, us: str, them: str) -> str:
        if ladder(did, them):
            claims = rung(did, them, lambda sid: f"add_state_claim = {sid}")
        else:
            claims = " ".join(f"if = {{ limit = {{ NOT = {{ owns_state = {sid} }} }} add_state_claim = {sid} }}" for sid in target(did, them))
        return (f"if = {{ limit = {{ NOT = {{ has_country_flag = {flag(did, 'press')} }} }} "
                f"set_country_flag = {flag(did, 'press')} add_to_variable = {{ var = {CLAIMS} value = 1 }} {claims} }}")

    def strength(them: str, op: str, ratio: float) -> str:
        return f"strength_ratio = {{ tag = {them} ratio {op} {ratio} }}"

    # ------------------------------------------------------------ effects ----
    eff = ["# Generated by tools/disputes.py from data/disputes.toml. Do not edit.\n"]
    for did, d in disputes.items():
        a, b = d["parties"]
        lines = [f"{flag(did, 'settle')} = {{"]
        for g in ("standoff", "young", "war", "truce_wait", "defended", "compact_war", "in_court"):
            lines.append(f"\tclr_global_flag = {flag(did, g)}")
        if fed:
            # A member that left the Compact for its dispute war is marked for readmission when the dispute is
            # settled, and Washington takes it back at the start of a month when it is at peace (tools/federal.py).
            # Readmitting it here failed: in the second 0.7 run Nevada won the Deseret war but never rejoined, as the
            # settlement runs while the war is still on.
            for us in (a, b):
                lines.append(f"\tif = {{ limit = {{ country_exists = {us} {us} = {{ has_country_flag = {flag(did, 'suspended')} }} }} "
                             f"{us} = {{ clr_country_flag = {flag(did, 'suspended')} set_country_flag = {p}_compact_readmit }} }}")
        lines.append(f"\tset_global_flag = {{ flag = {flag(did, 'settled')} value = 1 days = {s['rematch_days']} }}")
        for us, them in ((a, b), (b, a)):
            unclaim = " ".join(f"remove_state_claim = {sid}" for sid in target(did, them))
            lines.append(f"\tif = {{ limit = {{ country_exists = {us} }} {us} = {{ "
                         + f"if = {{ limit = {{ has_country_flag = {flag(did, 'press')} }} subtract_from_variable = {{ var = {CLAIMS} value = 1 }} "
                         + f"clamp_variable = {{ var = {CLAIMS} min = 0 }} }} "
                         + " ".join(f"clr_country_flag = {flag(did, f)}" for f in ("press", "attacker", "asked", "no_surrender"))
                         + f" {unclaim} if = {{ limit = {{ has_idea = {STANDOFF} }} remove_ideas = {STANDOFF} }} }} }}")
        lines.append("}\n")
        # The loser buys peace (tools/danger.py): what a war would have cost it, without the war.
        for us, them in ((a, b), (b, a)):
            lines.append(f"{flag(did, 'yield_to')}_{us} = {{\n\t{spoils(did, us, them)}\n\t{win(did, us, them)}\n}}\n")
        eff.append("\n".join(lines))
        if fed:
            # The Compact is a continental faction, so the base game called all fifteen members into any war against
            # one of them: in the autumn of 1938 two disputes put about fifty pairs of states at war. Now every member
            # other than the parties, Washington included, makes peace with the other side unless Washington chose to
            # bring the Compact in (docs/design/dynamics.md section 12.3). Run at once and weekly, as members can be
            # called in again.
            sides = f"OR = {{ tag = {a} tag = {b} is_in_faction_with = {a} is_in_faction_with = {b} has_guaranteed = {a} has_guaranteed = {b} }}"
            eff.append(f"{flag(did, 'release')} = {{\n\tif = {{ limit = {{ {compact_in(did)} NOT = {{ has_global_flag = {flag(did, 'defended')} }} }}\n"
                       f"\t\tevery_country = {{ limit = {{ OR = {{ tag = FED is_in_faction_with = FED }} NOT = {{ tag = {a} }} NOT = {{ tag = {b} }} }}\n"
                       f"\t\t\tevery_country = {{ limit = {{ {p}_is_state_nation = yes has_war_with = PREV {sides} }} white_peace = {{ tag = PREV }} }}\n"
                       f"\t\t}}\n\t}}\n}}\n")

    # Checked weekly: a one-state nation can collapse between two weekly checks.
    weekly = [f"{p}_disputes_weekly = {{"]
    for i, (did, d) in enumerate(disputes.items(), 1):
        a, b = d["parties"]

        def check(us: str, them: str, did=did, i=i) -> str:
            return (
                # The war ended some other way (a capitulation, an annexation, a peace conference): close the dispute.
                f"if = {{ limit = {{ NOT = {{ has_war_with = {them} }} }} {log(f'{did} war ended outside the dispute {us} {them}')} {flag(did, 'settle')} = yes }} "
                f"else = {{ {flag(did, 'release') + ' = yes ' if fed else ''}"
                f"if = {{ limit = {{ has_capitulated = no {them} = {{ has_capitulated = no }} has_country_flag = {flag(did, 'attacker')} NOT = {{ has_global_flag = {flag(did, 'truce_wait')} }} }} "
                f"set_global_flag = {{ flag = {flag(did, 'truce_wait')} value = 1 days = 14 }} country_event = {{ id = {ns}.{i * 10 + 4} }} }} "
                f"if = {{ limit = {{ has_capitulated = no surrender_progress > {s['sue_progress']} "
                f"NOT = {{ has_country_flag = {flag(did, 'no_surrender')} }} NOT = {{ has_country_flag = {flag(did, 'asked')} }} }} "
                f"set_country_flag = {{ flag = {flag(did, 'asked')} value = 1 days = 14 }} country_event = {{ id = {ns}.{i * 10 + 5} }} }} }}")
        weekly.append(f"\tif = {{ limit = {{ has_global_flag = {flag(did, 'war')} OR = {{ tag = {a} tag = {b} }} }} {vs(did, check)} }}")
        # One side is gone, or serves the other: a standoff has nobody to end it, and its spirit would stay for good.
        for us, them in ((a, b), (b, a)):
            weekly.append(f"\tif = {{ limit = {{ tag = {us} has_global_flag = {flag(did, 'standoff')} NOT = {{ has_global_flag = {flag(did, 'war')} }} "
                          f"OR = {{ NOT = {{ country_exists = {them} }} is_subject_of = {them} }} }} {log(f'{did} standoff closed {them}')} {flag(did, 'settle')} = yes }}")
    weekly.append("}\n")
    eff.append("\n".join(weekly))

    # on_startup has no country scope, so the start-up claims are written into it directly (a scripted effect
    # called there fails with "Invalid Scope").
    startup = []
    for did, d in disputes.items():
        if d.get("start_pressed"):
            us = d["start_pressed"]
            them = d["parties"][1] if us == d["parties"][0] else d["parties"][0]
            startup.append(f"\t\t\tif = {{ limit = {{ country_exists = {us} country_exists = {them} }} {us} = {{ {press(did, us, them)} }} }}")
    # A sleeping quarrel: a hidden event rolls the dice on the day, so that every game wakes a different set.
    sns = f"{p}_spark"
    for i, (did, d) in enumerate(disputes.items(), 1):
        if "spark" in d:
            k = d["spark"]
            day = (datetime.date(*map(int, k["from"].split("."))) - datetime.date(1936, 1, 1)).days
            startup.append(f"\t\t\tif = {{ limit = {{ country_exists = {k['to']} }} {k['to']} = {{ country_event = {{ id = {sns}.{100 + i} days = {day} random_days = 20 }} }} }}")
    c.emit(f"common/scripted_effects/{p}_disputes_effects.txt", clocks("\n".join(eff)))
    c.check_script("\n".join(eff), "tools/disputes.py effects")

    # A surrender belongs to the game: its own peace conference decides what the winner takes, the whole state included. The weekly
    # check above then closes the dispute.
    parties = sorted({t for d in disputes.values() for t in d["parties"]})
    c.emit(f"common/on_actions/{p}_disputes.txt",
           "on_actions = {\n"
           + (f"\ton_startup = {{\n\t\teffect = {{\n" + "\n".join(startup) + "\n\t\t}\n\t}\n" if startup else "")
           +
           f"\ton_weekly = {{\n\t\teffect = {{\n\t\t\tif = {{ limit = {{ OR = {{ {' '.join(f'tag = {t}' for t in parties)} }} }} "
           f"{p}_disputes_weekly = yes }}\n\t\t}}\n\t}}\n"
           "}\n")

    # ------------------------------------------------- wars outside disputes ----
    # A war between states that no dispute started (the patrons' Monroe war goals, Columbus, Washington's
    # liberation, the AI's own) has no truce, and the AI neither makes peace nor stops short of annexation. While no
    # human player is in it (a player makes peace through the game's own peace screen):
    #   - a war in which neither side has gained or lost a state for stalemate_days ends in a white peace;
    #   - after war_limit_days it ends on the lines as they stand, each side keeping at most settle_regions enemy states
    #     it holds next to its own territory, never a capital;
    # A state that capitulates goes to the game's own peace conference, whoever is in the war.
    # Until the second 0.7 run every such war ended in a white peace after a year, whatever had happened in it.
    # The clock runs from the first declaration: when it ends, everyone on the other side and their blocs make peace with
    # every state they fight outside a dispute, so states that joined later cannot keep the war going (in the second 0.7
    # run the Compact was at war from June 1941 into 1943).
    in_dispute = "OR = { " + " ".join(
        f"AND = {{ has_global_flag = {flag(did, 'war')} OR = {{ tag = {d['parties'][0]} tag = {d['parties'][1]} }} }}"
        for did, d in disputes.items()) + " }"
    marker, clock = f"{p}_state_war_marker", f"{p}_state_war_clock"
    ground, stalled = f"{p}_state_war_ground", f"{p}_state_war_stalled"
    peace_all = (f"every_country = {{ limit = {{ {p}_is_state_nation = yes has_war_with = ROOT NOT = {{ {p}_in_dispute_war = yes }} }} "
                 f"every_country = {{ limit = {{ OR = {{ tag = PREV is_in_faction_with = PREV }} }} "
                 f"every_country = {{ limit = {{ {p}_is_state_nation = yes has_war_with = PREV NOT = {{ {p}_in_dispute_war = yes }} }} "
                 f"{PEACE_WITH_PREV} }} }} }}")

    def keep(taker: str) -> str:
        """`taker` (a country scope) keeps up to settle_regions states of a state nation at war with it that it controls,
        next to a state it owns, never a capital."""
        return (f"set_temp_variable = {{ var = taken value = 0 }} "
                f"every_state = {{ limit = {{ is_controlled_by = {taker} is_capital = no "
                f"owner = {{ {p}_is_state_nation = yes has_war_with = {taker} }} any_neighbor_state = {{ is_owned_by = {taker} }} }} "
                f"if = {{ limit = {{ check_variable = {{ var = taken value = {s['settle_regions']} compare = less_than }} }} "
                f"{taker} = {{ transfer_state = PREV }} add_to_temp_variable = {{ var = taken value = 1 }} }} }}")
    # The lines as they stand, for the first declarer (ROOT) and everyone fighting it.
    settle = (f"{keep('ROOT')} every_country = {{ limit = {{ {p}_is_state_nation = yes has_war_with = ROOT }} "
              f"save_event_target_as = {p}_war_taker {keep(f'event_target:{p}_war_taker')} }}")
    # The ground ROOT's side holds: the states it and its bloc control.
    measure = (f"set_temp_variable = {{ var = held value = num_of_controlled_states }} "
               f"every_country = {{ limit = {{ is_in_faction_with = ROOT }} add_to_temp_variable = {{ var = held value = num_of_controlled_states }} }}")
    c.emit(f"common/scripted_triggers/{p}_war_triggers.txt",
           f"# Generated by tools/disputes.py. Do not edit.\n\n{p}_in_dispute_war = {{\n\t{in_dispute}\n}}\n\n"
           # No human player is at war with ROOT, or at war with anyone ROOT fights (so on ROOT's side).
           f"{p}_ai_only_war = {{\n\tis_ai = yes\n\tNOT = {{ any_country = {{ is_ai = no OR = {{ has_war_with = ROOT "
           f"any_country = {{ has_war_with = ROOT has_war_with = PREV }} }} }} }}\n}}\n")
    wars_eff = (f"# Generated by tools/disputes.py. Do not edit.\n\n{p}_state_wars_weekly = {{\n"
                # The war is over by other means.
                f"\tif = {{ limit = {{ NOT = {{ any_country = {{ {p}_is_state_nation = yes has_war_with = ROOT }} }} }}\n"
                f"\t\tclr_country_flag = {marker} clr_country_flag = {clock}\n\t}}\n"
                # A human is in it: the war is theirs to end.
                # Neither rule ends a war against an overseas army on American ground (tools/front.py). In the first staged landing a quiet line between
                # Virginia and Ohio, an ally of Germany, ended the whole war while Germany still held the coast.
                f"\telse_if = {{ limit = {{ OR = {{ NOT = {{ {p}_ai_only_war = yes }} {p}_front_at_war = yes }} }}\n\t\tset_variable = {{ var = {stalled} value = 0 }}\n\t}}\n"
                # The backstop: the lines as they stand.
                f"\telse_if = {{ limit = {{ NOT = {{ has_country_flag = {clock} }} }}\n"
                f"\t\tclr_country_flag = {marker}\n"
                f"\t\t{log('war limit reached by [ROOT.GetTag]')} {settle} {peace_all}\n\t}}\n"
                # Stalemate: neither side has gained or lost a state for stalemate_days.
                f"\telse = {{\n\t\t{measure}\n"
                f"\t\tif = {{ limit = {{ check_variable = {{ var = {ground} value = held compare = equals }} }} add_to_variable = {{ var = {stalled} value = 7 }} }}\n"
                f"\t\telse = {{ set_variable = {{ var = {ground} value = held }} set_variable = {{ var = {stalled} value = 0 }} }}\n"
                f"\t\tif = {{ limit = {{ check_variable = {{ var = {stalled} value = {s['stalemate_days'] - 1} compare = greater_than }} "
                f"NOT = {{ {p}_in_restorations_war = yes }} NOT = {{ {p}_in_third_union_war = yes }} }}\n"
                f"\t\t\tclr_country_flag = {marker} clr_country_flag = {clock}\n"
                f"\t\t\t{log('stalemate ended the war of [ROOT.GetTag]')} {peace_all}\n\t\t}}\n\t}}\n}}\n")
    c.emit(f"common/scripted_effects/{p}_war_effects.txt", wars_eff)
    c.check_script(wars_eff, "tools/disputes.py war effects")
    c.emit(f"common/on_actions/{p}_state_wars.txt",
           "on_actions = {\n"
           # ROOT declares war on FROM.
           f"\ton_declare_war = {{\n\t\teffect = {{\n\t\t\tif = {{ limit = {{ {p}_is_state_nation = yes FROM = {{ {p}_is_state_nation = yes }} "
           f"NOT = {{ {p}_in_dispute_war = yes }} NOT = {{ has_country_flag = {marker} }} }} "
           f"set_country_flag = {marker} set_country_flag = {{ flag = {clock} value = 1 days = {s['war_limit_days']} }} "
           f"set_variable = {{ var = {ground} value = -1 }} set_variable = {{ var = {stalled} value = 0 }} "
           f"{log('war outside the disputes declared by [ROOT.GetTag] on [FROM.GetTag]')} }}\n\t\t}}\n\t}}\n"
           # Every capitulation and annexation of a state is logged: in the fifth 0.9 run New Mexico vanished into Colorado in
           # a dispute war and no rule logged anything, so the path is unknown.
           f"\ton_capitulation_immediate = {{\n\t\teffect = {{\n\t\t\tif = {{ limit = {{ {p}_is_state_nation = yes }} "
           f"{log('capitulation of [ROOT.GetTag] to [FROM.GetTag]')} if = {{ limit = {{ is_ai = yes }} dsa_agenda_after_collapse = yes }} }}\n\t\t}}\n\t}}\n"
           # Not every war starts with a declaration the game reports: Washington's on Michigan in 1938 and 1939 and
           # Michigan's on Washington as an Axis member in November 1939 never reached on_declare_war, so that war had
           # no clock. Now a state at war with another state outside a dispute, with no clock running, starts one.
           f"\ton_annex = {{\n\t\teffect = {{\n\t\t\tif = {{ limit = {{ FROM = {{ {p}_is_state_nation = yes }} }} "
           f"{log('annexation of [FROM.GetTag] by [ROOT.GetTag]')} }}\n\t\t}}\n\t}}\n"
           f"\ton_weekly = {{\n\t\teffect = {{\n"
           f"\t\t\tif = {{ limit = {{ {p}_is_state_nation = yes NOT = {{ has_country_flag = {marker} }} NOT = {{ {p}_in_dispute_war = yes }} "
           f"any_country = {{ {p}_is_state_nation = yes has_war_with = ROOT NOT = {{ has_country_flag = {marker} }} }} }} "
           f"set_country_flag = {marker} set_country_flag = {{ flag = {clock} value = 1 days = {s['war_limit_days']} }} "
           f"set_variable = {{ var = {ground} value = -1 }} set_variable = {{ var = {stalled} value = 0 }} "
           f"{log('war outside the disputes found for [ROOT.GetTag]')} }}\n"
           f"\t\t\tif = {{ limit = {{ has_country_flag = {marker} }} {p}_state_wars_weekly = yes }}\n\t\t}}\n\t}}\n"
           "}\n")

    # ----------------------------------------------------------- decisions ----
    # A subject has no quarrels of its own, and nobody quarrels with their own subject.
    own = lambda them: f"is_subject = no {them} = {{ NOT = {{ is_subject_of = ROOT }} }}"
    cat = f"{p}_disputes_category"
    c.emit(f"common/decisions/categories/{p}_disputes.txt",
           f"{cat} = {{\n\ticon = GFX_decision_category_generic_foreign_policy\n"
           f"\tallowed = {{ OR = {{ {' '.join(f'tag = {t}' for t in parties)} }} }}\n\tvisible = {{ is_ai = yes }}\n}}\n")
    c.loc += [f' {cat}: "Disputes"']      # the AI's; people have the panel (tools/dispute_panel.py)
    dec = [f"{cat} = {{"]
    for i, (did, d) in enumerate(disputes.items(), 1):
        a, b = d["parties"]
        for us, them in ((a, b), (b, a)):
            open_ = (f"country_exists = {them} NOT = {{ has_global_flag = {flag(did, 'settled')} }} "
                     f"NOT = {{ has_global_flag = {flag(did, 'war')} }}"
                     + (f" has_global_flag = {flag(did, 'awake')}" if "spark" in d else ""))
            # Weights are high on purpose: at 1 to 6 the AI sat on 100+ political power for a year and pressed
            # almost nothing. A banked surplus makes it likelier still.
            grade = 2 if d["grade"] == "A" else 1
            peace = (f"modifier = {{ factor = 0.2 has_war = yes }} "
                     f"modifier = {{ factor = 1.5 has_political_power > 150 }} {BOLD}")
            name = f"{flag(did, 'press')}_{us}"
            # A grade C claim: only its claimant presses it, and only as an expander or under a government that is
            # not democratic (docs/design/dynamics.md section 3.3).
            old = ""
            if d["grade"] == "C":
                old = "OR = { has_country_flag = dsa_agenda_expand NOT = { has_government = democratic } }"
            if budget(us) and d.get("by", us) == us:   # a tier 5 state never presses first; it can answer (event .1)
              dec += [f"\t{name} = {{", "\t\ticon = generic_political_discourse", f"\t\tallowed = {{ tag = {us} }}",
                    f"\t\tvisible = {{ {open_} NOT = {{ has_country_flag = {flag(did, 'press')} }} {holds(did, them)} {old} "
                    f"NOT = {{ has_country_flag = {flag(did, 'satisfied')} }} NOT = {{ has_country_flag = {flag(did, 'humbled')} }} }}",
                    f"\t\tavailable = {{ {own(them)} NOT = {{ has_war_with = {them} }} "
                    f"NOT = {{ check_variable = {{ {CLAIMS} > {budget(us) - 1} }} }} }}",
                    f"\t\tcost = {s['press_cost']}", "\t\tfire_only_once = no",
                    "\t\tcomplete_effect = {", f"\t\t\t{press(did, us, them)}",
                    f"\t\t\t{them} = {{ country_event = {{ id = {ns}.{i * 10 + 1} }} "
                    f"set_country_flag = {{ flag = {p}_pressed_upon value = 1 days = 365 }} }}",
                    # Two ordinary members of one bloc: the leader must rule (docs/design/dynamics.md section 8).
                    f"\t\t\tif = {{ limit = {{ is_in_faction_with = {them} is_faction_leader = no {them} = {{ is_faction_leader = no }} }} "
                    f"every_country = {{ limit = {{ is_faction_leader = yes is_in_faction_with = ROOT }} "
                    f"country_event = {{ id = {ns}.{i * 10 + 6} days = 2 }} }} }}", "\t\t}",
                    f"\t\tai_will_do = {{ base = {grade * 8} modifier = {{ factor = 1.5 {strength(them, '>', 1.2)} }} "
                    f"modifier = {{ factor = 0.3 {strength(them, '<', 0.7)} }} "
                    f"modifier = {{ factor = 0.3 is_in_faction_with = {them} }} {peace} }}", "\t}"]
              c.loc += [f' {name}: "Press Our Claim: {d["name"]}"',
                        f' {name}_desc: "{d["desc"]} We will claim what is ours and make [{them}.GetNameDef] answer for it. '
                        f'A state of our size can press {budget(us)} claim{"s" if budget(us) > 1 else ""} at a time."']

            name = f"{p}_dsp_{did}_standoff_{us}"
            dec += [f"\t{name} = {{", "\t\ticon = generic_fortification", f"\t\tallowed = {{ tag = {us} }}",
                    f"\t\tvisible = {{ {open_} has_country_flag = {flag(did, 'press')} NOT = {{ has_global_flag = {flag(did, 'standoff')} }} }}",
                    f"\t\tavailable = {{ {own(them)} NOT = {{ has_war_with = {them} }} }}",
                    f"\t\tcost = {s['standoff_cost']}", "\t\tfire_only_once = no",
                    "\t\tcomplete_effect = {",
                    f"\t\t\tset_global_flag = {flag(did, 'standoff')}",
                    f"\t\t\tset_global_flag = {{ flag = {flag(did, 'young')} value = 1 days = {s['standoff_days']} }}",
                    f"\t\t\tadd_timed_idea = {{ idea = {STANDOFF} days = 365 }}",
                    f"\t\t\t{them} = {{ country_event = {{ id = {ns}.{i * 10 + 2} }} }}", "\t\t}",
                    f"\t\tai_will_do = {{ base = {grade * 10} modifier = {{ factor = 2 {strength(them, '>', 1.3)} }} "
                    f"modifier = {{ factor = 0 {strength(them, '<', 0.8)} }} {peace} }}", "\t}"]
            c.loc += [f' {name}: "Guard on the Line: {d["name"]}"',
                      f' {name}_desc: "Send the Guard to the border and dare [{them}.GetNameDef] to do something about it. '
                      f'If they hold their ground too, after {s["standoff_days"]} days the quarrel can become a war."']

            name = f"{p}_dsp_{did}_escalate_{us}"
            if ladder(did, them):
                declare = rung(did, them, lambda sid, them=them: f"declare_war_on = {{ target = {them} type = take_state_focus generator = {{ {sid} }} }}")
            else:
                declare = (f"declare_war_on = {{ target = {them} type = take_state_focus "
                           f"generator = {{ {' '.join(str(sid) for sid in states(them))} }} }}")
            dec += [f"\t{name} = {{", "\t\ticon = generic_military", f"\t\tallowed = {{ tag = {us} }}",
                    f"\t\tvisible = {{ {open_} has_global_flag = {flag(did, 'standoff')} {holds(did, them)} }}",
                    "\t\tavailable = {", f"\t\t\tNOT = {{ has_global_flag = {flag(did, 'young')} }}",
                    f"\t\t\t{own(them)}", f"\t\t\tdate > {s['earliest_war']}",
                    f"\t\t\tNOT = {{ is_in_faction_with = {them} }}", f"\t\t\tNOT = {{ has_war_with = {them} }}",
                    f"\t\t\tNOT = {{ has_non_aggression_pact_with = {them} }}",
                    # Not while the other side is in another war. In the third 0.9 run Utah and Virginia went to war
                    # with Compact members already fighting Michigan beside Washington; the game folded each into that
                    # war, so the attacker found itself at war with the whole Compact and was out within a week, and
                    # the dispute closed with no result.
                    f"\t\t\t{them} = {{ has_war = no }}", "\t\t}",
                    f"\t\tcost = {s['escalate_cost']}", "\t\tfire_only_once = no",
                    "\t\tcomplete_effect = {",
                    f"\t\t\tclr_global_flag = {flag(did, 'standoff')}",
                    f"\t\t\tset_global_flag = {flag(did, 'war')}",
                    f"\t\t\tset_global_flag = {{ flag = {flag(did, 'truce_wait')} value = 1 days = {s['truce_days']} }}",
                    f"\t\t\tset_country_flag = {flag(did, 'attacker')}",
                    f"\t\t\t{press(did, us, them)}",
                    f"\t\t\tif = {{ limit = {{ has_idea = {STANDOFF} }} remove_ideas = {STANDOFF} }}",
                    f"\t\t\t{them} = {{ if = {{ limit = {{ has_idea = {STANDOFF} }} remove_ideas = {STANDOFF} }} }}",
                    # A Compact member leaves the Compact for the war and comes back at the settlement. Until the
                    # first 0.7 run the Compact was called in and then made peace, and as Washington led the defence
                    # its peace ended the whole war within days, even when it chose to leave the two to it.
                    *([f"\t\t\tif = {{ limit = {{ {compact_in(did)} }} set_global_flag = {flag(did, 'compact_war')} "
                       + " ".join(f"{t} = {{ if = {{ limit = {{ is_in_faction_with = FED is_faction_leader = no }} "
                                  f"set_country_flag = {flag(did, 'suspended')} leave_faction = yes }} }}" for t in (us, them))
                       # The game does not let a country leave a faction at war, and in the second 0.7 run Mississippi
                       # and West Virginia stayed in, so Washington's peace ended their wars within days as before.
                       # A member that could not leave has the Compact fight beside it instead.
                       + f" if = {{ limit = {{ OR = {{ {us} = {{ is_in_faction_with = FED }} {them} = {{ is_in_faction_with = FED }} }} }} "
                       f"set_global_flag = {flag(did, 'defended')} {log(f'{did} Compact bound to fight')} }}"
                       + " }"] if fed else []),
                    f"\t\t\t{declare}",
                    *([f"\t\t\tif = {{ limit = {{ has_global_flag = {flag(did, 'compact_war')} }} "
                       f"FED = {{ country_event = {{ id = {ans}.{i * 10 + 4} days = 1 }} }} }}",
                       f"\t\t\telse_if = {{ limit = {{ has_country_flag = {REC} {them} = {{ has_country_flag = {REC} }} country_exists = FED }} "
                       f"FED = {{ country_event = {{ id = {ans}.{i * 10 + 3} days = 3 }} }} }}"] if fed else []), "\t\t}",
                    f"\t\tai_will_do = {{ base = {grade * 4} modifier = {{ factor = 2 {strength(them, '>', 1.3)} }} "
                    f"modifier = {{ factor = 0 {strength(them, '<', 0.9)} }} modifier = {{ factor = 0.1 has_war = yes }} "
                    f"modifier = {{ factor = {deters} {them} = {{ is_in_faction = yes }} }} {BOLD} }}", "\t}"]
            c.loc += [f' {name}: "Settle It by Force: {d["name"]}"',
                      f' {name}_desc: "The standoff has gone on long enough. We will take what we claim from [{them}.GetNameDef]. '
                      f'After {s["truce_days"]} days of war we will be offered terms; a side close to collapse may concede the dispute. '
                      f'{stakes(did)}"']

            name = f"{p}_dsp_{did}_compact_{us}"
            dec += [f"\t{name} = {{", "\t\ticon = generic_civil_support", f"\t\tallowed = {{ tag = {us} }}",
                    f"\t\tvisible = {{ {open_} OR = {{ has_country_flag = {flag(did, 'press')} {them} = {{ has_country_flag = {flag(did, 'press')} }} }} }}",
                    # Not in a standoff's first days: in the ninth observer run four of five held standoffs were
                    # ended by a compact within a day, so the test of nerve never ran and 1939 and 1940 had no wars.
                    f"\t\tavailable = {{ NOT = {{ has_war_with = {them} }} NOT = {{ has_global_flag = {flag(did, 'young')} }} }}",
                    f"\t\tcost = {s['compact_cost']}", "\t\tfire_only_once = no", f"\t\tdays_re_enable = {s['compact_cooldown']}",
                    "\t\tcomplete_effect = {", f"\t\t\t{them} = {{ country_event = {{ id = {ns}.{i * 10 + 3} }} }}", "\t\t}",
                    f"\t\tai_will_do = {{ base = 1 modifier = {{ factor = 3 {strength(them, '<', 0.7)} }} "
                    f"modifier = {{ factor = 0.3 {strength(them, '>', 1.3)} }} {MEEK} }}", "\t}"]
            c.loc += [f' {name}: "Offer a Compact: {d["name"]}"',
                      f' {name}_desc: "Propose an interstate compact to [{them}.GetNameDef]: both sides drop their claims and the dispute is closed for three years."']

            if fed:
                name = f"{p}_dsp_{did}_arbitrate_{us}"
                dec += [f"\t{name} = {{", "\t\ticon = generic_civil_support", f"\t\tallowed = {{ tag = {us} }}",
                        f"\t\tvisible = {{ {open_} country_exists = FED has_country_flag = {REC} "
                        f"OR = {{ has_country_flag = {flag(did, 'press')} {them} = {{ has_country_flag = {flag(did, 'press')} }} }} }}",
                        f"\t\tavailable = {{ {them} = {{ has_country_flag = {REC} }} NOT = {{ has_war_with = {them} }} "
                        f"NOT = {{ has_global_flag = {flag(did, 'arbitration')} }} }}",
                        f"\t\tcost = {s['arbitrate_cost']}", "\t\tfire_only_once = no",
                        "\t\tcomplete_effect = {",
                        f"\t\t\tset_global_flag = {{ flag = {flag(did, 'arbitration')} value = 1 days = 180 }} set_global_flag = {flag(did, 'in_court')}",
                        f"\t\t\tFED = {{ country_event = {{ id = {ans}.{i * 10 + 1} days = 1 }} }}", "\t\t}",
                        # Base 4 until the second 0.6 run, where it was used once in 1936 and 1937.
                        f"\t\tai_will_do = {{ base = 10 modifier = {{ factor = 3 {strength(them, '<', 0.8)} }} "
                        f"modifier = {{ factor = 0.3 {strength(them, '>', 1.3)} }} {MEEK} }}", "\t}"]
                c.loc += [f' {name}: "Send It to Washington: {d["name"]}"',
                          f' {name}_desc: "Both we and [{them}.GetNameDef] recognize the Provisional Government. Ask Washington to '
                          f'arbitrate, as the Supreme Court once did between states. Its award ends the dispute, if the loser abides by it."']

            name = f"{p}_dsp_{did}_break_{us}"
            dec += [f"\t{name} = {{", "\t\ticon = generic_break_treaty", f"\t\tallowed = {{ tag = {us} }}",
                    f"\t\tvisible = {{ {open_} has_global_flag = {flag(did, 'standoff')} is_in_faction_with = {them} }}",
                    f"\t\tcost = {s['break_cost']}", "\t\tfire_only_once = no",
                    "\t\tcomplete_effect = {",
                    f"\t\t\tif = {{ limit = {{ is_faction_leader = yes }} remove_from_faction = {them} }}",
                    f"\t\t\telse_if = {{ limit = {{ {them} = {{ is_faction_leader = yes }} }} leave_faction = yes }}",
                    f"\t\t\telse = {{ leave_faction = yes }}", "\t\t}",
                    f"\t\tai_will_do = {{ base = {grade * 5} modifier = {{ factor = 0 {strength(them, '<', 1.0)} }} }}", "\t}"]
            c.loc += [f' {name}: "Break with the League: {d["name"]}"',
                      f' {name}_desc: "No league is worth giving way to [{them}.GetNameDef]. If we lead it, they are out; if not, we are."']
    dec.append("}")
    dec = add_decision_logs(dec, log)
    decisions, acts, actions = split_actions(dec)
    c.emit(f"common/decisions/{p}_disputes.txt", decisions + "\n")
    c.emit(f"common/scripted_effects/{p}_disputes_actions.txt", "# Generated by tools/disputes.py. Do not edit.\n\n" + clocks(acts))
    c.check_script(decisions, "tools/disputes.py decisions")
    c.check_script(acts, "tools/disputes.py actions")
    c.disputes = {"settings": s, "all": disputes, "actions": actions, "budget": budget, "holds": holds, "stakes": stakes, "fed": fed}

    # -------------------------------------------------------------- events ----
    ev = [f"add_namespace = {ns}\n"]

    arb = [f"add_namespace = {ans}\n"]

    def event(eid: int, kind: str, options: list[str], ns: str = ns, trigger: str = "") -> str:
        return "\n".join(["country_event = {", f"\tid = {ns}.{eid}", f"\ttitle = {ns}.{eid}.t", f"\tdesc = {ns}.{eid}.d",
                          f"\tpicture = {pictures[kind]}", "\tis_triggered_only = yes",
                          *([f"\ttrigger = {{ {trigger} }}"] if trigger else []), *options, "}\n"])

    ids = list(disputes)

    def option(key: str, chance: str, *effects: str) -> str:
        num = int(key.split(".")[1])
        which, step = (num, "spark") if key.startswith(f"{p}_spark.") else (num // 10, num % 10)
        what = f"{ids[which - 1]} event {step} option {key.rsplit('.', 1)[1]} by [ROOT.GetTag]"
        return "\n".join(["\toption = {", f"\t\tname = {key}", f"\t\tai_chance = {{ {chance} }}",
                          f"\t\t{log(what)}", *[f"\t\t{e}" for e in effects], "\t}"])

    # ---------------------------------------------- what wakes a sleeping quarrel ----
    sparks = [f"# Generated by tools/disputes.py from data/disputes.toml. Do not edit.\nadd_namespace = {sns}\n"]
    for i, (did, d) in enumerate(disputes.items(), 1):
        if "spark" not in d:
            continue
        k = d["spark"]
        us = k["to"]
        them = next(t for t in d["parties"] if t != us)
        ready = f"country_exists = {them} NOT = {{ has_war_with = {them} }} {holds(did, them)}"
        chance = k.get("chance", 100)
        sparks.append(f"country_event = {{\n\tid = {sns}.{100 + i}\n\thidden = yes\n\tis_triggered_only = yes\n\ttrigger = {{ {ready} }}\n"
                      f"\timmediate = {{ random = {{ chance = {chance} {log(f'{did} spark for {us}')} country_event = {{ id = {sns}.{i} }} }} }}\n}}\n")
        wake = f"set_global_flag = {flag(did, 'awake')}"
        sparks.append(event(i, "press", [
            option(f"{sns}.{i}.a", "base = 60 " + BOLD,
                   f"trigger = {{ {ready} NOT = {{ check_variable = {{ {CLAIMS} > {budget(us) - 1} }} }} }}", wake, press(did, us, them),
                   f"{them} = {{ country_event = {{ id = {ns}.{i * 10 + 1} }} set_country_flag = {{ flag = {p}_pressed_upon value = 1 days = 365 }} }}"),
            option(f"{sns}.{i}.b", "base = 25 " + MEEK, wake, f"{them} = {{ country_event = {{ id = {ns}.{i * 10 + 3} }} }}"),
            option(f"{sns}.{i}.c", "base = 10 " + MEEK, "add_stability = 0.02")], ns=sns))
        c.loc += [f' {sns}.{i}.t: "{k["title"]}"', f' {sns}.{i}.d: "{k["desc"]}"', f' {sns}.{i}.a: "{k["press"]}"',
                  f' {sns}.{i}.b: "Propose a compact to [{them}.GetNameDef]."', f' {sns}.{i}.c: "Let the matter rest."']
        c.known_events.update((f"{sns}.{i}", f"{sns}.{100 + i}"))
    c.emit(f"events/{sns}.txt", "\n".join(sparks))
    c.check_script("\n".join(sparks), "tools/disputes.py sparks")

    for i, (did, d) in enumerate(disputes.items(), 1):
        n = d["name"]
        e = i * 10
        # .1 FROM pressed a claim on ROOT
        ev.append(event(e + 1, "press", [
            option(f"{ns}.{e + 1}.a", "base = 50 modifier = { factor = 0.3 strength_ratio = { tag = FROM ratio < 0.6 } }",
                   vs(did, lambda us, them, did=did: press(did, us, them)), "add_war_support = 0.02"),
            option(f"{ns}.{e + 1}.b", "base = 20", f"FROM = {{ country_event = {{ id = {ns}.{e + 3} }} }}"),
            # Giving way, backing down and accepting compacts were lowered after the eighth observer run: in 1939 and
            # 1940 most reopened disputes were given up within hours of the claim, and only two of ten became wars.
            # Lowered again, 5 to 3, after the second 0.9 run, where twelve claims were given up outright.
            option(f"{ns}.{e + 1}.c", "base = 3 modifier = { factor = 3 strength_ratio = { tag = FROM ratio < 0.5 } } " + MEEK,
                   vs(did, lambda us, them, did=did: win(did, them, us))),
            # Answer the claim by sending it to Washington, when both sides recognise it. Most 1936 claims were given
            # way to within days in the second 0.6 run, before anyone thought of arbitration.
            *([option(f"{ns}.{e + 1}.arb", "base = 20 modifier = { factor = 2 strength_ratio = { tag = FROM ratio < 0.8 } } " + MEEK,
                      f"trigger = {{ country_exists = FED has_country_flag = {REC} FROM = {{ has_country_flag = {REC} }} "
                      f"NOT = {{ has_global_flag = {flag(did, 'arbitration')} }} }}",
                      f"set_global_flag = {{ flag = {flag(did, 'arbitration')} value = 1 days = 180 }} set_global_flag = {flag(did, 'in_court')}",
                      f"FED = {{ country_event = {{ id = {ans}.{e + 1} days = 1 }} }}")] if fed else [])]))
        c.loc += [f' {ns}.{e + 1}.t: "{n}: [From.GetNameDefCap] Presses a Claim"',
                  f' {ns}.{e + 1}.d: "{d["desc"]} Now [From.GetNameDef] has laid formal claim to what is ours and demands an answer."',
                  f' {ns}.{e + 1}.a: "Our claim is the older one."',
                  f' {ns}.{e + 1}.b: "Propose a compact."',
                  f' {ns}.{e + 1}.c: "Let them have it."',
                  f' {ns}.{e + 1}.arb: "We will put it to Washington."']
        # .2 FROM put the Guard on the line
        ev.append(event(e + 2, "standoff", [
            option(f"{ns}.{e + 2}.a", "base = 60 modifier = { factor = 0.2 strength_ratio = { tag = FROM ratio < 0.6 } } "
                   "modifier = { factor = 2 strength_ratio = { tag = FROM ratio > 1.2 } }",
                   vs(did, lambda us, them, did=did: press(did, us, them)),
                   f"add_timed_idea = {{ idea = {STANDOFF} days = 365 }}"),
            # Pulling back was base 15 until the second 0.9 run, where 16 of 26 standoffs ended that way and dispute
            # wars stayed below two a year.
            option(f"{ns}.{e + 2}.b", "base = 8 modifier = { factor = 3 strength_ratio = { tag = FROM ratio < 0.6 } } " + MEEK, vs(did, lambda us, them, did=did: win(did, them, us)))]))
        c.loc += [f' {ns}.{e + 2}.t: "{n}: Guard on the Line"',
                  f' {ns}.{e + 2}.d: "[From.GetNameDefCap] has sent its Guard to the border over {n.removeprefix("The ")}. '
                  f'Our officers on the spot ask for orders. If we hold, this may come to shooting."',
                  f' {ns}.{e + 2}.a: "Hold the line."',
                  f' {ns}.{e + 2}.b: "Pull back. It is not worth a war."']
        # .3 FROM offers a compact
        ev.append(event(e + 3, "compact", [
            # Base 20 until the 0.10g run, and the stronger side was the readier to sign. Over the 0.10 runs three compacts
            # in four were refused, and five runs of seven missed the target of a third settled peacefully. An even match
            # is now the likeliest to sign, and the stronger side the least.
            option(f"{ns}.{e + 3}.a", "base = 45 modifier = { factor = 0.6 strength_ratio = { tag = FROM ratio > 1.25 } } "
                   "modifier = { factor = 1.5 strength_ratio = { tag = FROM ratio > 0.8 } strength_ratio = { tag = FROM ratio < 1.25 } } " + MEEK,
                   f"{flag(did, 'settle')} = yes",
                   f"set_global_flag = {{ flag = {flag(did, 'settled')} value = 1 days = {s['compact_days']} }}",
                   "add_stability = 0.02", "FROM = { add_stability = 0.02 }"),
            option(f"{ns}.{e + 3}.b", "base = 50")]))
        c.loc += [f' {ns}.{e + 3}.t: "{n}: A Compact Offered"',
                  f' {ns}.{e + 3}.d: "[From.GetNameDefCap] proposes a compact: both sides drop their claims, and {n.removeprefix("The ")} is closed for three years."',
                  f' {ns}.{e + 3}.a: "Sign it."',
                  f' {ns}.{e + 3}.b: "We will not sign away our rights."']

        # .4 to the attacker: terms after truce_days. The side nearer surrender loses the dispute.
        def terms(us: str, them: str, did=did) -> str:
            # On the lines as they stand: a side that holds the stake it is fighting for takes it. Until the first
            # 0.7 run only surrender counted, and neither side of a war over a small region got past 10% in two to
            # four months, so Green Bay and Share Our Wealth were drawn.
            held = ""
            if ladder(did, them):
                held += f"if = {{ limit = {{ {takes(did, us, them)} }} {end_war(us, them)} {win(did, us, them, war=True)} }} else_"
            if ladder(did, us):
                held += f"if = {{ limit = {{ {takes(did, them, us)} }} {end_war(them, us)} {win(did, them, us, war=True)} }} else_"
            return (held + f"if = {{ limit = {{ {them} = {{ surrender_progress > 0.1 }} surrender_progress < 0.1 }} "
                    f"{end_war(us, them)} {win(did, us, them, war=True)} }} "
                    f"else_if = {{ limit = {{ surrender_progress > 0.1 {them} = {{ surrender_progress < 0.1 }} }} "
                    f"{end_war(them, us)} {win(did, them, us, war=True)} }} "
                    f"else = {{ {end_war(us, them)} {log(f'{did} drawn {us} {them}')} {flag(did, 'settle')} = yes }}")
        # Where a player is on the other side, the other side is asked as well: in the first multiplayer match a player's
        # war ended without a word, and the ground they held went back.
        def ask(eid: int, otherwise, did=did):
            return lambda us, them: (f"if = {{ limit = {{ {them} = {{ is_ai = no }} }} {them} = {{ country_event = {{ id = {ns}.{eid} }} }} }} "
                                     f"else = {{ {otherwise(us, them)} }}")

        def answer(eid: int, kind: str, accept, refuse: str, did=did) -> str:
            live = f"limit = {{ has_global_flag = {flag(did, 'war')} }}"
            return event(eid, kind, [
                "\n".join(["\toption = {", f"\t\tname = {ns}.{eid}.a", "\t\tai_chance = { base = 80 }",
                           f"\t\t{log(f'{did} peace accepted by [ROOT.GetTag]')}", f"\t\tif = {{ {live} {vs(did, accept)} }}", "\t}"]),
                "\n".join(["\toption = {", f"\t\tname = {ns}.{eid}.b", "\t\tai_chance = { base = 20 }",
                           f"\t\t{log(f'{did} peace refused by [ROOT.GetTag]')}", f"\t\t{refuse}", "\t}"])])
        ev.append(answer(500 + i, "concede", lambda us, them, did=did: f"{end_war(us, them)} {win(did, us, them, war=True)}",
                         f"FROM = {{ set_country_flag = {{ flag = {flag(did, 'no_surrender')} value = 1 days = 60 }} }}"))
        ev.append(answer(600 + i, "truce", terms, f"set_global_flag = {{ flag = {flag(did, 'truce_wait')} value = 1 days = {s['truce_retry_days']} }}"))
        c.known_events.update((f"{ns}.{500 + i}", f"{ns}.{600 + i}"))
        c.loc += [f' {ns}.{500 + i}.t: "{n}: An Offer to Concede"',
                  f' {ns}.{500 + i}.d: "[From.GetNameDefCap] has asked for peace and will give up {n.removeprefix("The ")}. {stakes(did)} '
                  f'All other ground our troops hold goes back to its owner. If we refuse, the war goes on."',
                  f' {ns}.{500 + i}.a: "Accept, and bring the troops home."', f' {ns}.{500 + i}.b: "Refuse. We fight on."',
                  f' {ns}.{600 + i}.t: "{n}: Terms Offered"',
                  f' {ns}.{600 + i}.d: "Mediators have brought an armistice over {n.removeprefix("The ")}, and [From.GetNameDef] is ready to sign. '
                  f'A side holding the ground it fights for keeps it. Otherwise whichever side is closer to breaking gives up the dispute, and '
                  f'if neither is, both drop their claims. All other ground goes back to its owner."',
                  f' {ns}.{600 + i}.a: "Accept the armistice."', f' {ns}.{600 + i}.b: "Fight on."']
        ev.append(event(e + 4, "truce", [
            # Each answer acts only while the war is on. In the fourth 0.9 run New Mexico conceded Raton Pass and Colorado
            # accepted terms on the same day, so the dispute was both won and drawn.
            option(f"{ns}.{e + 4}.a", "base = 60 modifier = { factor = 2 surrender_progress > 0.1 }",
                   f"if = {{ limit = {{ has_global_flag = {flag(did, 'war')} }} {vs(did, ask(600 + i, terms))} }}"),
            option(f"{ns}.{e + 4}.b", "base = 40",
                   f"set_global_flag = {{ flag = {flag(did, 'truce_wait')} value = 1 days = {s['truce_retry_days']} }}")]))
        c.loc += [f' {ns}.{e + 4}.t: "{n}: Terms Offered"',
                  f' {ns}.{e + 4}.d: "The war over {n.removeprefix("The ")} has gone on for months. Mediators propose an armistice on '
                  f'the lines as they stand: a side holding the ground it fights for keeps it, otherwise whichever side is closer '
                  f'to breaking gives up the dispute, and if neither is, both drop their claims."',
                  f' {ns}.{e + 4}.a: "Accept the armistice."',
                  f' {ns}.{e + 4}.b: "Fight on."']

        # .5 to a side close to surrender: concede the dispute to save the state.
        def concede(us: str, them: str, did=did) -> str:
            return f"{end_war(them, us)} {win(did, them, us, war=True)}"
        ev.append(event(e + 5, "concede", [
            option(f"{ns}.{e + 5}.a", "base = 60 modifier = { factor = 3 surrender_progress > 0.5 }",
                   f"if = {{ limit = {{ has_global_flag = {flag(did, 'war')} }} {vs(did, ask(500 + i, concede))} }}"),
            # Refusing holds for 60 days, so a state that would not concede early is asked again as the front breaks.
            option(f"{ns}.{e + 5}.b", "base = 40",
                   f"set_country_flag = {{ flag = {flag(did, 'no_surrender')} value = 1 days = 60 }}", "add_war_support = 0.05")]))
        c.loc += [f' {ns}.{e + 5}.t: "{n}: The Front Is Breaking"',
                  f' {ns}.{e + 5}.d: "Our lines will not hold much longer. If we give up {n.removeprefix("The ")} now, the enemy will make peace. '
                  f'If we fight on, we may lose everything."',
                  f' {ns}.{e + 5}.a: "Concede the dispute."',
                  f' {ns}.{e + 5}.b: "Never."']
        # .6 to a bloc leader whose members are quarrelling: rule for one, order a compact, or stay out of it.
        a, b = d["parties"]
        ruled = ("modifier = { factor = 2 has_country_flag = dsa_agenda_build_bloc } "
                 "modifier = { factor = 2 has_country_flag = dsa_agenda_restore }")
        ev.append(event(e + 6, "crisis", [
            option(f"{ns}.{e + 6}.a", f"base = 25 modifier = {{ factor = 2 {a} = {{ {strength(b, '>', 1.3)} }} }}",
                   f"{b} = {{ country_event = {{ id = {ns}.{e + 7} days = 1 }} }}", log(f"{did} bloc ruling for {a} by [ROOT.GetTag]")),
            option(f"{ns}.{e + 6}.b", f"base = 25 modifier = {{ factor = 2 {b} = {{ {strength(a, '>', 1.3)} }} }}",
                   f"{a} = {{ country_event = {{ id = {ns}.{e + 7} days = 1 }} }}", log(f"{did} bloc ruling for {b} by [ROOT.GetTag]")),
            option(f"{ns}.{e + 6}.c", f"base = 35 {ruled}",
                   f"{flag(did, 'settle')} = yes",
                   f"set_global_flag = {{ flag = {flag(did, 'settled')} value = 1 days = {s['compact_days']} }}",
                   "add_political_power = -50", log(f"{did} bloc compact ordered by [ROOT.GetTag]")),
            option(f"{ns}.{e + 6}.stay", "base = 15 modifier = { factor = 2 has_country_flag = dsa_agenda_expand }",
                   "add_stability = -0.02", log(f"{did} bloc leader stayed out [ROOT.GetTag]"))]))
        c.loc += [f' {ns}.{e + 6}.t: "{n}: A Quarrel Inside the League"',
                  f' {ns}.{e + 6}.d: "{d["desc"]} Now [{a}.GetNameDef] and [{b}.GetNameDef], both members of our league, are at each '
                  f'other\'s throats over it, and both look to us. Whatever we decide, one of them will not forgive it."',
                  f' {ns}.{e + 6}.a: "Rule for [{a}.GetNameDef]."',
                  f' {ns}.{e + 6}.b: "Rule for [{b}.GetNameDef]."',
                  f' {ns}.{e + 6}.c: "Impose a compact on both."',
                  f' {ns}.{e + 6}.stay: "It is their quarrel, not ours."']

        # .7 to the member the leader ruled against: abide by it, or leave the bloc.
        def abide(us: str, them: str, did=did) -> str:
            return win(did, them, us)
        ev.append(event(e + 7, "crisis", [
            option(f"{ns}.{e + 7}.a", "base = 50 " + MEEK + " modifier = { factor = 2 has_country_flag = dsa_agenda_join_bloc }",
                   vs(did, abide)),
            option(f"{ns}.{e + 7}.b", "base = 50 " + BOLD,
                   log(f"{did} left the bloc [ROOT.GetTag]"), "leave_faction = yes",
                   # A bloc builder left with no one to lead turns to expansion (section 5).
                   "FROM = { if = { limit = { has_country_flag = dsa_agenda_build_bloc num_faction_members < 2 } "
                   "dsa_set_agenda_expand = yes } }")]))
        c.loc += [f' {ns}.{e + 7}.t: "{n}: The League Rules Against Us"',
                  f' {ns}.{e + 7}.d: "[From.GetNameDefCap] has heard both sides over {n.removeprefix("The ")} and found for our rival. '
                  f'We can abide by the ruling and keep our place in the league, or walk out and settle this ourselves."',
                  f' {ns}.{e + 7}.a: "Abide by the ruling."',
                  f' {ns}.{e + 7}.b: "Leave the league."']
        c.known_events.update(f"{ns}.{e + k}" for k in range(1, 8))

        if not fed:
            continue
        # Arbitration: .1 to Washington, award to either side or split it; .2 to the side ruled against.
        lean = ("modifier = { factor = 1.5 has_country_flag = dsa_agenda_restore } ")
        def award(winner: str, loser: str, k: str, e=e, did=did) -> str:
            return option(f"{ans}.{e + 1}.{k}", f"base = 30 modifier = {{ factor = 1.5 {winner} = {{ {strength(loser, '<', 0.8)} }} }}",
                          f"{loser} = {{ country_event = {{ id = {ans}.{e + 2} days = 1 }} }}",
                          log(f"{did} Washington awarded to {winner}"))
        # A case is dropped when the parties settle first. Until the 0.10f run the award still came, so Raton Pass was
        # given up to Colorado on 25 May 1938 and awarded to New Mexico the next day.
        in_court = f"has_global_flag = {flag(did, 'in_court')}"
        arb.append(event(e + 1, "court", [
            award(a, b, "a"), award(b, a, "b"),
            option(f"{ans}.{e + 1}.c", "base = 40 " + lean,
                   f"{flag(did, 'settle')} = yes",
                   f"set_global_flag = {{ flag = {flag(did, 'settled')} value = 1 days = {s['compact_days']} }}",
                   f"{a} = {{ add_stability = 0.02 }}", f"{b} = {{ add_stability = 0.02 }}",
                   f"{p}_fed_arbitrated = yes", log(f"{did} Washington split the difference"))], ans, in_court))
        c.loc += [f' {ans}.{e + 1}.t: "{n}: A Case for Washington"',
                  f' {ans}.{e + 1}.d: "{d["desc"]} [{a}.GetNameDefCap] and [{b}.GetNameDef] both recognize us, and one of them has asked '
                  f'us to settle it, as the Supreme Court once settled quarrels between states. Our award is only as good as '
                  f'their willingness to abide by it, and every award that holds makes us more of a government."',
                  f' {ans}.{e + 1}.a: "Award it to [{a}.GetNameDef]."',
                  f' {ans}.{e + 1}.b: "Award it to [{b}.GetNameDef]."',
                  f' {ans}.{e + 1}.c: "Split the difference: both drop their claims."']

        def ruled(us: str, them: str, did=did) -> str:
            return win(did, them, us)
        arb.append(event(e + 2, "court", [
            option(f"{ans}.{e + 2}.a", "base = 60 " + MEEK + " modifier = { factor = 0.5 has_war_support > 0.6 }",
                   vs(did, ruled), f"{p}_fed_arbitrated = yes"),
            option(f"{ans}.{e + 2}.b", "base = 30 " + BOLD,
                   f"{p}_fed_defied = yes", "add_stability = -0.03",
                   f"clr_country_flag = {REC}", f"set_country_flag = {p}_rejects_washington",
                   f"set_country_flag = {{ flag = {p}_defied_washington value = 1 days = 365 }}",
                   f"clr_global_flag = {flag(did, 'in_court')}",
                   log(f"{did} defied Washington [ROOT.GetTag]"))], ans, in_court))
        c.loc += [f' {ans}.{e + 2}.t: "{n}: Washington Rules Against Us"',
                  f' {ans}.{e + 2}.d: "The Provisional Government has heard the case over {n.removeprefix("The ")} and found for '
                  f'our rival. Abiding by the award ends the dispute on their terms. Defying it keeps the quarrel open, and '
                  f'tells the continent what our recognition of Washington was worth."',
                  f' {ans}.{e + 2}.a: "Abide by the award."',
                  f' {ans}.{e + 2}.b: "Defy Washington."']

        # .3 to Washington: two states that recognise it have gone to war. Mediating stops it; standing aside costs.
        arb.append(event(e + 3, "court", [
            option(f"{ans}.{e + 3}.a", "base = 60 modifier = { factor = 0 has_political_power < 50 }",
                   "add_political_power = -50",
                   f"if = {{ limit = {{ {a} = {{ has_war_with = {b} }} }} {end_war(a, b)} {flag(did, 'settle')} = yes "
                   f"set_global_flag = {{ flag = {flag(did, 'settled')} value = 1 days = {s['compact_days']} }} {p}_fed_mediated = yes }}",
                   log(f"{did} Washington mediated")),
            option(f"{ans}.{e + 3}.b", "base = 20", f"{p}_fed_stood_aside = yes", log(f"{did} Washington stood aside"))], ans))
        c.loc += [f' {ans}.{e + 3}.t: "{n}: War Between Our Friends"',
                  f' {ans}.{e + 3}.d: "[{a}.GetNameDefCap] and [{b}.GetNameDef] both recognize us as the government of the Union, '
                  f'and now they are at war over {n.removeprefix("The ")}. If we cannot stop it, what does our recognition mean? '
                  f'Our envoys can impose an armistice and close the dispute, at a price."',
                  f' {ans}.{e + 3}.a: "Send envoys and impose an armistice."',
                  f' {ans}.{e + 3}.b: "We cannot police every border."']
        # .4 to Washington: a Compact member is at war over a dispute and the other members have stood aside
        # (section 12.3). Demand an armistice of the attacker, bring the whole Compact in, or leave them to it.
        def attacker(body: str, a=a, b=b, did=did) -> str:
            return (f"if = {{ limit = {{ {a} = {{ has_country_flag = {flag(did, 'attacker')} }} }} {a} = {{ {body} }} }} "
                    f"else = {{ {b} = {{ {body} }} }}")

        def join(member: str, enemy: str, a=a, b=b) -> str:
            return (f"every_country = {{ limit = {{ OR = {{ tag = FED is_in_faction_with = FED }} NOT = {{ tag = {a} }} NOT = {{ tag = {b} }} "
                    f"NOT = {{ has_war_with = {enemy} }} }} add_to_war = {{ targeted_alliance = {member} enemy = {enemy} hostility_reason = asked_to_join }} }}")
        stand = (f"set_global_flag = {flag(did, 'defended')} "
                 f"if = {{ limit = {{ {a} = {{ OR = {{ is_in_faction_with = FED has_country_flag = {flag(did, 'suspended')} }} }} }} "
                 f"{join(a, b)} }} else = {{ {join(b, a)} }}")
        harsh = f"any_country = {{ has_country_flag = {flag(did, 'attacker')} NOT = {{ has_government = democratic }} }}"
        arb.append(event(e + 4, "court", [
            option(f"{ans}.{e + 4}.a", f"base = 60 modifier = {{ factor = 0 has_political_power < {s['armistice_cost']} }}",
                   f"add_political_power = -{s['armistice_cost']}",
                   attacker(f"country_event = {{ id = {ans}.{e + 5} days = 1 }}"), log(f"{did} Washington demanded an armistice")),
            option(f"{ans}.{e + 4}.b", f"base = 5 modifier = {{ factor = 6 {harsh} }} "
                   f"modifier = {{ factor = 0 has_political_power < {s['defend_cost']} }}",
                   f"add_political_power = -{s['defend_cost']}", stand, log(f"{did} Washington brought in the Compact")),
            option(f"{ans}.{e + 4}.c", "base = 20", f"{p}_fed_stood_aside = yes", log(f"{did} Washington left the members to it"))], ans))
        c.loc += [f' {ans}.{e + 4}.t: "{n}: A Member at War"',
                  f' {ans}.{e + 4}.d: "[{a}.GetNameDefCap] and [{b}.GetNameDef] are at war over {n.removeprefix("The ")}, and one of them '
                  f'is a member of our Union Compact. The other members have stood their troops down rather than fight a war '
                  f'across the continent over a border. We can demand an armistice, bring the whole Compact in, or leave them to settle it."',
                  f' {ans}.{e + 4}.a: "Demand an armistice."',
                  f' {ans}.{e + 4}.b: "The Compact stands together."',
                  f' {ans}.{e + 4}.c: "Let them settle it themselves."']

        # .5 to the attacker: Washington demands an armistice. Accepting closes the dispute as a compact would.
        def armistice(us: str, them: str, did=did) -> str:
            return (f"if = {{ limit = {{ has_war_with = {them} }} {end_war(us, them)} }} {flag(did, 'settle')} = yes "
                    f"set_global_flag = {{ flag = {flag(did, 'settled')} value = 1 days = {s['compact_days']} }} {p}_fed_mediated = yes")
        arb.append(event(e + 5, "truce", [
            option(f"{ans}.{e + 5}.a", "base = 50 modifier = { factor = 2 has_war_support < 0.5 } "
                   "modifier = { factor = 2 surrender_progress > 0.05 } modifier = { factor = 0.5 has_country_flag = dsa_agenda_expand }",
                   vs(did, armistice)),
            option(f"{ans}.{e + 5}.b", "base = 50", f"{p}_fed_stood_aside = yes", log(f"{did} refused Washington's armistice [ROOT.GetTag]"))], ans))
        c.loc += [f' {ans}.{e + 5}.t: "{n}: Washington Demands an Armistice"',
                  f' {ans}.{e + 5}.d: "Washington\'s envoys have arrived with a demand: an armistice on the lines as they stand, '
                  f'both sides to drop their claims over {n.removeprefix("The ")}. Its Compact has stood aside so far. Refusing '
                  f'costs Washington face, and it will remember."',
                  f' {ans}.{e + 5}.a: "Accept the armistice."',
                  f' {ans}.{e + 5}.b: "This is not Washington\'s affair."']
        c.known_events.update(f"{ans}.{e + k}" for k in range(1, 6))
    c.emit(f"events/{ns}.txt", clocks("\n".join(ev)))

    c.check_script("\n".join(ev), "tools/disputes.py events")
    if fed:
        c.emit(f"events/{ans}.txt", clocks("\n".join(arb)))
        c.check_script("\n".join(arb), "tools/disputes.py arbitration events")

    # ---------------------------------------------------------- AI strategy ----
    ai = ["# Generated by tools/disputes.py from data/disputes.toml. Do not edit.\n"]
    for did, d in disputes.items():
        a, b = d["parties"]
        for us, them in ((a, b), (b, a)):
            ai.append("\n".join([
                f"{p}_dsp_{did}_{us}_antagonize = {{", f"\tallowed = {{ original_tag = {us} }}",
                f"\tenable = {{ has_country_flag = {flag(did, 'press')} }}",
                f"\tabort = {{ NOT = {{ has_country_flag = {flag(did, 'press')} }} }}",
                f'\tai_strategy = {{ type = antagonize id = "{them}" value = 100 }}', "}\n",
                f"{p}_dsp_{did}_{us}_conquer = {{", f"\tallowed = {{ original_tag = {us} }}",
                f"\tenable = {{ has_global_flag = {flag(did, 'war')} has_war_with = {them} }}",
                f"\tabort = {{ NOT = {{ has_war_with = {them} }} }}",
                f'\tai_strategy = {{ type = conquer id = "{them}" value = 150 }}', "}\n"]))
    c.emit(f"common/ai_strategy/{p}_disputes.txt", "\n".join(ai))
