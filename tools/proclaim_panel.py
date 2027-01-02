"""The panel The Proclamation: the leagues a state could announce as its own nation, with the regions it owns of those it needs, and after that
a row for each taken region whose people have no seats yet. The AI has the same steps as decisions (tools/proclaim.py), which people do not
see. A person's work is timed here, day by day, and ends in the same effects."""
from __future__ import annotations

from board import Board

SEATS = 8               # taken regions shown at once: work under way first, then those that are ready


def build(c) -> None:
    """Draws the panel with tools/board.py from what tools/proclaim.py leaves behind, so it runs after it."""
    p, s, w = c.prefix, c.proclaim_settings, c.in_words
    b = Board(c, "prp", "The Proclamation", "Decisions to make conquered states one nation. Prices in £pol_power",
              "OR = { " + " ".join(f"tag = {t}" for t in c.proclaim_tags) + " }", "GFX_decision_category_generic_political_actions", 113)
    k = b.k
    peace = "has_war = no is_subject = no has_capitulated = no"

    # -------------------------------------------------- the leagues to announce ----
    for x in c.proclaims:
        bid, name, need, all_ = x["bid"], x["name"], x["need"], len(x["regions"])
        busy, until, held = f"has_country_flag = {k}_{bid}", f"{k}_{bid}_until", f"{k}_{bid}_held"
        shown = f"OR = {{ {' '.join(f'tag = {t}' for t in x['tags'])} }} {x['visible']}"
        b.daily += [f"\tif = {{ limit = {{ {busy} }}",
                    f"\t\tif = {{ limit = {{ OR = {{ has_capitulated = yes NOT = {{ {x['holds']} = yes }} NOT = {{ {x['free']} }} }} }} clr_country_flag = {k}_{bid} }}",
                    f"\t\telse_if = {{ limit = {{ NOT = {{ check_variable = {{ {until} > global.num_days }} }} }} clr_country_flag = {k}_{bid} {x['done']} = yes }}", "\t}",
                    f"\tset_variable = {{ {held} = 0 }}", f"\tif = {{ limit = {{ {shown} }}",
                    *(f"\t\tif = {{ limit = {{ owns_state = {r} }} add_to_variable = {{ {held} = 1 }} }}" for r in x["regions"]), "\t}"]
        left = b.days(bid, until, s["days"])
        places = ", ".join(b.choose(f"{bid}_{r}", [(f"owns_state = {r}", f"§G[{r}.GetName]§!"), ("", f"§g[{r}.GetName]§!")]) for r in x["regions"])
        brief = name.removeprefix("Commonwealth of ").removesuffix(" Confederation").removesuffix(" Commonwealth").removesuffix(" Federation")    # it has to fit
        b.row(bid, shown, f"§Y{brief}§!", [(busy, "Being proclaimed"), (f"{x['holds']} = yes", f"§G[?{held}|0] regions, enough§!"), ("", f"[?{held}|0] of {need} regions")],
              f"§Y{name}§!\\nThe nation of a league we belong to. We can announce it once we own §Y{need}§! of its {all_} regions:\\n{places}")
        b.button(f"announce_{bid}", 0, "Proclaim", f"Proclaim the {name}",
                 f"In §Y{s['days']}§! days we become the {name}.\\nStability: §R-{s['stability']:.0%}§!\\nFor {s['unrest_days'] // 365} years: {w(f'{p}_proclaimed_not_ratified_spirit')}\\n\\n"
                 f"The taken regions do not become cores by this. We give them seats one by one. A league that votes to become one nation has cores at once and no unrest.",
                 f"NOT = {{ {busy} }} {x['holds']} = yes {peace}",
                 f"set_country_flag = {k}_{bid} set_variable = {{ {until} = global.num_days }} add_to_variable = {{ {until} = {s['days']} }}",
                 cost=s["cost"], lit=busy, second=[(busy, f"§Y[?{left}|0]d§!")],
                 locks=[(busy, f"§YReady in [?{left}|0] days.§! It fails if we lose the regions."), (f"NOT = {{ {x['holds']} = yes }}", f"§RWe need {need} of its regions. We own [?{held}|0].§!"),
                        ("has_war = yes", "§RNot while we are at war.§!"), (f"NOT = {{ AND = {{ {peace} }} }}", "§RWe are not free to decide.§!")])

    # -------------------------------------------------- seats for taken regions ----
    seats, lefts, comps, more = f"{k}_seats", f"{k}_lefts", f"{k}_comps", f"{k}_waiting"
    flag, until, ours = f"{p}_seating", f"{p}_seat_until", f"NOT = {{ is_core_of = PREV }} is_fully_controlled_by = PREV {p}_is_our_league_land = yes"
    keep = (f"set_temp_variable = {{ left = {until} }} subtract_from_temp_variable = {{ left = global.num_days }} set_temp_variable = {{ comp = compliance }} PREV = {{ add_to_variable = {{ {more} = 1 }} "
            f"if = {{ limit = {{ check_variable = {{ {seats}^num < {SEATS} }} }} add_to_array = {{ {seats} = PREV.id }} add_to_array = {{ {lefts} = left }} add_to_array = {{ {comps} = comp }} }} }}")
    ready = f"compliance > {s['seat_compliance']}"
    b.daily += [*(f"\tclear_array = {a}" for a in (seats, lefts, comps)), f"\tset_variable = {{ {more} = 0 }}", f"\tif = {{ limit = {{ has_country_flag = {p}_federated }}",
                f"\t\tevery_controlled_state = {{ limit = {{ has_state_flag = {flag} {ours} NOT = {{ check_variable = {{ {until} > global.num_days }} }} }} clr_state_flag = {flag} {p}_seat_the_delegates_here = yes }}",
                f"\t\tevery_controlled_state = {{ limit = {{ {ours} has_state_flag = {flag} }} {keep} }}",
                f"\t\tevery_controlled_state = {{ limit = {{ {ours} NOT = {{ has_state_flag = {flag} }} {ready} }} {keep} }}",
                f"\t\tevery_controlled_state = {{ limit = {{ {ours} NOT = {{ has_state_flag = {flag} }} NOT = {{ {ready} }} }} {keep} }}", "\t}"]
    b.row("delegates", f"check_variable = {{ {more} > 0 }}", "§YThe Delegates§!", [(f"check_variable = {{ {more} = 1 }}", "One without seats"), ("", f"[?{more}|0] without seats")],
          f"§YThe Delegates§!\\nTaken regions of our nation that are not cores yet. Once a region's compliance is above §Y{s['seat_compliance']}%§!, we can give its people seats in the legislature, and after "
          f"{s['seat_days']} days it becomes a core.\\n\\nAt most {SEATS} are listed, the ready ones first.")
    for i in range(SEATS):
        there, here = f"check_variable = {{ {seats}^num > {i} }}", f"{seats}^{i}"
        busy, enough = f"var:{here} = {{ has_state_flag = {flag} }}", f"var:{here} = {{ {ready} }}"
        b.row(f"seat_{i}", there, f"[?{here}.GetName]", [(busy, "Choosing delegates"), (enough, f"§GCompliance [?{comps}^{i}|0]%§!"), ("", f"§gCompliance [?{comps}^{i}|0]%§!")],
              f"§Y[?{here}.GetName]§!\\nCompliance: §Y[?{comps}^{i}|0]%§!. It needs more than §Y{s['seat_compliance']}%§! to get seats.")
        b.button(f"give_{i}", 0, "Give Seats", f"Seat the Delegates of [?{here}.GetName]",
                 f"In §Y{s['seat_days']}§! days the region becomes a §Ycore§! of ours, with seats in the legislature and its own judges back.\\nStability: §R-{s['seat_stability']:.0%}§!",
                 f"{there} NOT = {{ {busy} }} {enough} has_war = no",
                 f"var:{here} = {{ {p}_begin_the_seats = yes }}",
                 cost=s["seat_cost"], lit=busy, second=[(busy, f"§Y[?{lefts}^{i}|0]d§!")],
                 locks=[(busy, f"§YReady in [?{lefts}^{i}|0] days.§!"), (f"NOT = {{ {enough} }}", f"§RCompliance has to be above {s['seat_compliance']}%.§!"), ("has_war = yes", "§RNot while we are at war.§!")])
    b.emit(SEATS + 1)
