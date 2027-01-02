"""The panel Across the Border (docs/design/foreign.md): the quarrels between the states and Mexico or Canada, one row each, in the look of
Disputes (tools/dispute_panel.py). The state and whoever holds the foreign ground see the same row from their own side. The steps are the
decisions of tools/foreign.py, which the AI goes on using: a button takes its price, conditions and effects from the decision."""
from __future__ import annotations

from board import Board
from country_panels import MONTHS, find, parse, script

SAYS = "Quarrels with Mexico and Canada, and what to do about each. Prices in £pol_power"
NAMES = {"press": "Press Claim", "standoff": "Send Guard", "escalate": "Go to War", "compact": "Treaty"}
TITLES = {"press": "Press Our Claim", "standoff": "Troops to the Line", "escalate": "Settle It by Force", "compact": "Offer a Treaty"}
SHORT = {"colorado": "Colorado Canal", "western_waters": "Boundary Waters", "chicago_diversion": "Chicago Diversion"}
BUILDINGS = {"industrial_complex": "civilian factory", "arms_factory": "military factory", "dockyard": "dockyard"}


def build(c) -> None:
    """Draws the panel with tools/board.py from `c.foreign`, which tools/foreign.py leaves behind, so it runs after it."""
    d, p = c.foreign, c.prefix
    s, flag, foe = d["settings"], d["flag"], d["any_foe"]
    decisions = {k: v for _, _, body in parse(c.out[f"common/decisions/{p}_foreign.txt"]) for k, _, v in body if isinstance(v, list)}
    states = sorted({x["state"] for x in d["all"].values()})
    others = sorted({t for did in d["all"] for t in d["power"](did)["holders"]})
    b = Board(c, "bord", "Across the Border", SAYS, f"OR = {{ {' '.join(f'tag = {t}' for t in states)} {' '.join(f'original_tag = {t}' for t in others)} }}",
              "GFX_decision_category_generic_foreign_policy", 114)
    won, lost, line = (c.in_words(f"{p}_{x}_spirit") for x in ("dispute_won", "dispute_lost", "border_standoff"))
    wet, dry = (c.in_words(f"{p}_water_rights_{x}_spirit") for x in ("won", "lost"))
    years, scripts = s["outcome_days"] // 365, []
    year, month, _ = map(int, s["earliest_war"].split("."))
    b.daily.append(f"\tset_variable = {{ {b.k}_open = 0 }}")
    for did, x in d["all"].items():
        S, power, seat = x["state"], d["power"](did), x["seat"]
        war, stand, young, closed, london = (f"has_global_flag = {flag(did, w)}" for w in ("war", "standoff", "young", "settled", "london"))
        press = f"has_country_flag = {flag(did, 'press')}"
        shut = b.days(f"{did}_closed", f"global.{flag(did, 'settled')}_until", 2000)
        wait = b.days(f"{did}_young", f"global.{flag(did, 'young')}_until", 400)
        who = f"{b.k}_who_{did}"        # whoever holds the foreign ground today
        b.daily.append(f"\tif = {{ limit = {{ tag = {S} }} {seat} = {{ OWNER = {{ ROOT = {{ set_variable = {{ {who} = PREV.id }} }} }} }} }}")
        name = SHORT.get(did, x["name"].removeprefix("The ") if len(x["name"]) > 20 else x["name"])
        opened = f"date > {x['opens']}" if "opens" in x else ""
        for side in ("s", "f"):
            up = side.upper()
            if side == "s":
                here = f"tag = {S} {foe(did, f'NOT = {{ is_subject_of = {S} }}')} NOT = {{ {foe(did, f'{S} = {{ is_subject_of = PREV }}')} }} {opened}"
                theirs, at_war = foe(did, press), foe(did, f"has_war_with = {S}")
                it, their_flag = f"[?{who}.GetNameDef]", f"[?{who}.GetFlag]"
                friend, busy = foe(did, "is_in_faction_with = ROOT"), ""
            else:
                here = f"{d['is_foe'](did)} country_exists = {S} NOT = {{ is_subject_of = {S} }} NOT = {{ {S} = {{ is_subject_of = ROOT }} }} {opened}"
                theirs, at_war = f"{S} = {{ {press} }}", f"has_war_with = {S}"
                it, their_flag = f"[{S}.GetNameDef]", f"@{S}"
                friend, busy = f"is_in_faction_with = {S}", ""
            It = it.replace("GetNameDef]", "GetNameDefCap]")
            hot = f"OR = {{ {war} AND = {{ NOT = {{ {closed} }} OR = {{ {stand} {press} {theirs} }} }} }}"
            b.daily.append(f"\tif = {{ limit = {{ {here} {hot} }} add_to_variable = {{ {b.k}_open = 1 }} }}")
            stake, water = d["stakes"](did), x["kind"] == "water"
            if stake:
                over = (f"{power['name']} fights for §Y[{stake[0]}.GetName]§!." if side == "s" else f"We would fight for §Y[{stake[0]}.GetName]§!.")
            elif water:
                over = f"The winner has the water: {wet}. The loser: {dry}. Both last {years} years."
            else:
                over = f"The winner takes a §Y{BUILDINGS[x.get('prize', 'industrial_complex')]}§! from the loser."
            if not x.get("war", True):
                over = "This quarrel stops short of war."
            else:
                over = f"In a war over it: {over}"
            b.row(f"{did}_{side}", here, f"§Y{name}§!", [
                (war, f"{their_flag} §RAt war§!"), (f"{closed} check_variable = {{ {shut} > 0 }}", f"{their_flag} §gClosed, [?{shut}|0] days§!"), (closed, f"{their_flag} §gClosed§!"),
                *([(f"{stand} {london}", f"{their_flag} §YBefore London§!")] if not power["war"] and x.get("war", True) else []),
                (stand, f"{their_flag} §YTroops on line§!"), (f"{press} {theirs}", f"{their_flag} Both sides claim"), (press, f"{their_flag} We claim it"),
                (theirs, f"{their_flag} §YThey claim it§!"), ("", f"{their_flag} §gQuiet§!")],
                f"§Y{x['name']}§!\\n{x['desc']}\\n\\nThe other side: §Y{It}§!\\n{over}")
            live = f"{here} NOT = {{ {closed} }} NOT = {{ {war} }}"
            n = d["budget"](did, up)
            for act, label in NAMES.items():
                nm = f"{flag(did, act)}_{side}"
                parts = decisions.get(nm)
                if parts is None and act != "press":
                    continue
                shown = f"{live} " + {"press": f"NOT = {{ {press} }} NOT = {{ {stand} }}", "standoff": f"{press} NOT = {{ {stand} }}", "escalate": stand,
                                      "compact": f"OR = {{ {press} {theirs} }}"}[act]
                cost = s["foreign_press_cost"] if parts is None else int(find(parts, "cost"))
                locks = [(at_war, f"§RWe are already at war with {it}.§!")]
                if act != "compact" and side == "s":
                    locks.append(("is_subject = yes", "§RWe answer to another country, which speaks for us abroad.§!"))
                if act == "press":
                    if parts is None:
                        locks = [("", f"§RThis is an old claim of {it}. Only they can press it.§!" if n else "§RA country of our size does not press a claim first. We can answer when they do.§!")]
                    else:
                        locks += [(f"has_country_flag = {flag(did, 'satisfied')}", "§RWe won this one. Only they can open it again.§!"),
                                  (f"has_country_flag = {flag(did, 'humbled')}", f"§RWe lost a war over this less than {s['revenge_days'] // 365} years ago.§!")]
                        if stake:
                            locks.append((f"NOT = {{ {d['holds'](did)} }}", "§RThe land has changed hands already.§!"))
                        if x["grade"] == "C":
                            locks.append(("NOT = { has_country_flag = dsa_agenda_expand } has_government = democratic", "§RThe claim is old. A democracy presses it only if it has set out to expand.§!")
                                         if side == "s" else ("NOT = { OR = { has_government = fascism has_government = communism } }", "§RThe claim is old. Only a fascist or communist government would press it.§!"))
                        locks.append((f"check_variable = {{ {p}_claims_pressed > {n - 1} }}", f"§RWe can press {n} claim{'s' if n > 1 else ''} at a time. Settle one first.§!"))
                    does = (f"We press our claim, and {it} must answer: claim back, offer {x['treaty']}, or give way.\\n\\nIf they give way, we win: {won}, for {years} years."
                            + (f"\\nWe can press {n} claim{'s' if n > 1 else ''} at a time." if n else ""))
                elif act == "standoff":
                    does = (f"Our troops go to the border, and {it} must hold the line or back down.\\n\\nWhile they stand there: {line}\\nIf they back down, we win: {won}, for {years} years."
                            + (f"\\nIf they hold, after {s['standoff_days']} days it can come to war." if x.get("war", True) else ""))
                    if "lever_until" in x:
                        when, dried = ("Until", S) if side == "f" else ("From", it)
                        y, m, _ = map(int, x["lever_until"].split("."))
                        does += f"\\n{when} {MONTHS[m - 1]} {y} it also leaves their fields dry for {s['lever_days']} days: {dry}"
                elif act == "escalate":
                    locks += [(friend, f"§RWe share an alliance with {it}.§!"),
                              (young, f"§RThe troops must stand on the line {s['standoff_days']} days first: [?{wait}|0] to go.§!"),
                              (f"NOT = {{ date > {s['earliest_war']} }}", f"§RNo state goes to war over a dispute before {MONTHS[month - 1]} {year}.§!")]
                    if stake:
                        locks.append((f"NOT = {{ {d['holds'](did)} }}", "§RThe land has changed hands already.§!"))
                    if power["war"]:
                        locks.append(("surrender_progress > 0.1", "§RWe are losing another war.§!"))
                        does = f"§RDeclares war on {it}.§!\\n\\n{over}\\nThe loser: {lost}, for {years} years.\\nAfter {s['truce_days']} days we are offered terms."
                    else:
                        locks.append((london, "§RLondon has the matter, or had it in the last 180 days.§!"))
                        does = (f"§RThreatens {it} with war.§! If they answer to the British Crown, London decides: fight for them, settle over their head, or send it to a commission. "
                                f"If not, the war begins.\\n\\n{over}\\nThe loser: {lost}, for {years} years.")
                else:
                    locks.append((young, f"§RNothing is signed in the first days of a standoff: [?{wait}|0] to go.§!"))
                    does = f"We offer {it} {x['treaty']}. If they sign, both sides drop their claims, the quarrel is closed for {s['compact_days'] // 365} years, and each side gains §G2%§! stability.\\nOnce in {s['compact_cooldown']} days."
                free, effect, second = "always = no", "", []
                if parts is not None:
                    free = " ".join(script(find(parts, w, [])) for w in ("visible", "available"))
                    after = ""
                    if act == "compact":
                        rest = f"has_country_flag = {nm}_rest"
                        left = b.days(f"{did}_{side}_rest", f"{nm}_rest_until", s["compact_cooldown"])
                        free += f" NOT = {{ {rest} }}"
                        locks.append((rest, f"§RWe have made our offer. We can ask again in [?{left}|0] days.§!"))
                        second = [(young, f"§g[?{wait}|0]d§!"), (rest, f"§g[?{left}|0]d§!")]
                        after = (f"set_country_flag = {{ flag = {nm}_rest value = 1 days = {s['compact_cooldown']} }} set_variable = {{ {nm}_rest_until = global.num_days }} "
                                 f"add_to_variable = {{ {nm}_rest_until = {s['compact_cooldown']} }}")
                    elif act == "escalate":
                        second = [(young, f"§g[?{wait}|0]d§!")]
                    scripts.append(f"{nm}_do = {{\n\t{script(find(parts, 'complete_effect'))}\n\t{after}\n}}\n")
                    effect = f"{nm}_do = yes"
                b.button(f"{did}_{side}_{act}", int(act == "compact"), label, TITLES[act], does, free, effect, cost=cost, shown=shown, second=second, locks=locks)
    c.emit(f"common/scripted_effects/{b.k}_actions.txt", "# Generated by tools/border_panel.py. Do not edit.\n\n" + "\n".join(scripts))
    seats = {t: sum(x["state"] == t for x in d["all"].values()) for t in states}
    b.emit(max([*seats.values(), *(sum(d["power"](did) is one for did in d["all"]) for one in map(d["power"], d["all"]))]))
