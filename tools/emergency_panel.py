"""The panel Emergency Rule: how far the governor has gone beyond the constitution, the next step and the way back, and the election that
rule by decree can put off. The AI climbs by the decisions in tools/politics.py, which people do not see; both run the same effects."""
from __future__ import annotations

import tomllib

from board import Board
from common import DATA

MONTHS = "January February March April May June July August September October November December".split()


def build(c) -> None:
    """Draws the panel with tools/board.py from `c.emergency`, which tools/politics.py leaves behind, so it runs after it."""
    e, p, w = c.emergency, c.prefix, c.in_words
    s, at = e["settings"], lambda n: f"check_variable = {{ {p}_emergency = {n} }}"
    with open(DATA / "movements.toml", "rb") as fh:
        moves = tomllib.load(fh)["movements"]
    weaker = ", ".join(moves[m]["name"] for m in e["targeted"])
    lawful = "OR = { has_government = democratic has_government = neutrality }"
    b = Board(c, "emg", "Emergency Rule", "Decisions to govern without the courts and the legislature. Prices in £pol_power",
              "OR = { " + " ".join(f"tag = {t}" for t in e["tags"]) + f" }} {lawful}", "GFX_decision_category_generic_crisis", 107)
    wait = {k: b.days(k, f"{p}_{k}_until", most) for k, most in
            (("martial_law_young", s["martial_law_days"]), ("decree_young", s["decree_days"]), ("martial_law_held", s["emergency_cooldown_days"]), ("emergency_ended", s["emergency_cooldown_days"]))}
    law, decree, gone = (f"{p}_{x}_spirit" for x in ("martial_law", "rule_by_decree", "suspended_constitution"))
    flag = lambda f: f"has_country_flag = {p}_{f}"
    does = lambda k: f"{p}_{k}_do = yes"

    # ---------------------------------------------------------------- the steps ----
    b.row("steps", "always = yes", "§YThe Governor§!", [(at(3), "§RRules alone§!"), (at(2), "Rules by decree"), (at(1), "Martial law"), ("", "Bound by the law")],
          "§YThe Governor§!\\n" + b.choose("now", [
              (at(3), f"The constitution is suspended: {w(gone)}\\nThere is no way back by decision, and no more elections."), (at(2), f"The governor rules by decree: {w(decree)}"),
              (at(1), f"Martial law is in force: {w(law)}"), ("", "The courts sit and the legislature votes.")])
          + "\\n\\nThere are three steps, one after the other. Each one gives the governor more power and costs more of the state's freedom.")
    b.button("martial", 0, "Martial Law", "Declare Martial Law",
             f"The Guard takes the streets, and strike leaders are locked up without a trial.\\n{w(law)}\\nSupport for democracy: §R-3%§!\\n5 strength lost by: {weaker}\\n\\n"
             f"It cannot be lifted for {s['emergency_cooldown_days']} days.",
             f"{at(0)} NOT = {{ {flag('emergency_ended')} }}", does("martial_law"), cost=50, lit=at(1),
             second=[(at(1), ""), (f"check_variable = {{ {p}_emergency > 1 }}", ""), (flag("emergency_ended"), "")],       # no room beside this label: the tooltip has the days
             locks=[(at(1), "§YIt is in force.§!"), (f"check_variable = {{ {p}_emergency > 1 }}", "§gThe governor has gone further.§!"),
                    (flag("emergency_ended"), f"§RThe last emergency has only just ended. Again in [?{wait['emergency_ended']}|0] days.§!")])
    b.button("decree", 1, "By Decree", "Rule by Decree",
             f"The governor governs by executive order, and every board answers to that office alone.\\nInstead of martial law: {w(decree)}\\nSupport for democracy: §R-5%§!\\nWe can postpone an election we have lost, for {s['postpone_cost']} political power.",
             f"{at(1)} NOT = {{ {flag('martial_law_young')} }}", does("rule_by_decree"), cost=75, lit=at(2),
             second=[(at(2), ""), (at(3), ""), (f"{at(1)} {flag('martial_law_young')}", f"§g[?{wait['martial_law_young']}|0]d§!")],
             locks=[(at(2), "§YThe governor rules by decree.§!"), (at(3), "§gThe governor has gone further.§!"), (at(0), "§RMartial law comes first.§!"),
                    (flag("martial_law_young"), f"§RMartial law has to be in force for {s['martial_law_days']} days: [?{wait['martial_law_young']}|0] to go.§!")])
    b.button("suspend", 2, "Suspend", "Suspend the Constitution",
             f"The legislature is dissolved and the governor rules alone. There are no more elections.\\nInstead of rule by decree: {w(gone)}\\n"
             f"The government becomes fascist if the Far Right has 40 strength or fascism more than 25% support, and otherwise non-aligned. Neighbors that recognize Washington will hear of it.\\n\\n§RThere is no decision to undo it.§!",
             f"{at(2)} NOT = {{ {flag('decree_young')} }}", does("suspend_constitution"), cost=100, lit=at(3),
             second=[(at(3), ""), (f"{at(2)} {flag('decree_young')}", f"§g[?{wait['decree_young']}|0]d§!")],
             locks=[(at(3), "§YThe constitution is suspended.§!"), (f"check_variable = {{ {p}_emergency < 2 }}", "§RRule by decree comes first.§!"),
                    (flag("decree_young"), f"§RThe governor has to rule by decree for {s['decree_days']} days: [?{wait['decree_young']}|0] to go.§!")])

    # ----------------------------------------------------------------- the way back ----
    held = flag("martial_law_held")
    b.row("back", f"OR = {{ {at(1)} {at(2)} }}", "§YThe Way Back§!", [(f"{at(1)} {held}", f"§gIn [?{wait['martial_law_held']}|0] days§!"), ("", "Open")],
          f"§YThe Way Back§!\\nWe can return to the law from martial law and from rule by decree. Martial law has to stand for {s['emergency_cooldown_days']} days before it can be lifted, and cannot be declared again for {s['emergency_cooldown_days']} days after that.")
    b.button("lift", 0, "Lift It", "Lift Martial Law", "The Guard goes home and the courts sit again.\\nStability: §R-3%§!\\nSupport for democracy: §G+2%§!",
             f"{at(1)} NOT = {{ {held} }}", does("lift_martial_law"), shown=at(1), locks=[(held, f"§RIt was declared too recently. It can be lifted in [?{wait['martial_law_held']}|0] days.§!")])
    b.button("restore", 0, "Restore", "Restore Constitutional Government", "The boards go back to the legislature and the courts to the judges.\\nStability: §R-8%§!\\nSupport for democracy: §G+5%§!",
             at(2), does("restore_rule"), shown=at(2))

    # ------------------------------------------------------------ the next election ----
    def written(day: str) -> str:
        y, m, d = map(int, day.split("."))
        return f"{d} {MONTHS[m - 1]} {y}"
    dates = [(f"tag = {t} date < {d}", written(d)) for t in e["tags"] for d in e["elections"].get(t, [])]
    voting = [t for t in e["tags"] if e["elections"].get(t)]
    b.row("election", "OR = { " + " ".join(f"tag = {t}" for t in voting) + " }", "§YNext Election§!", [("has_elections = no", "§RSuspended§!"), *dates, ("", "§gNot called§!")],
          f"§YNext Election§!\\nThe voters choose the government, and may turn ours out. The better a party's support, the better its chance.\\n\\nUnder rule by decree we can postpone an election we have lost, for "
          f"{s['postpone_cost']} political power, §R-5%§! stability and §R-5%§! support for democracy.")
    b.emit(3)
