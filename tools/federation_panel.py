"""The panel Our Federation (docs/design/federation_directions.md): the road the federation has taken, the steps of that road only, and the
states that entered by their own vote. The AI has the same steps as decisions (tools/federation_roads.py, tools/federation_split.py),
which people do not see. The complaints of a restless member stay a mission of the game's own, in a category below this one."""
from __future__ import annotations

import tomllib

from board import Board
from common import DATA

NEIGHBORS = 12          # buttons for countries to send an envoy to, three to a row
KINDS = {"customs": "Customs", "rails": "Rivers and rails", "defense": "Defense"}
TERMS = {"guard": ("Guard", "Our Own Guard"), "courts": ("Courts", "Our Own Courts"), "mills": ("Mills", "Work for Our Mills"), "voice": ("A Voice", "A Voice for Each State")}


def build(c) -> None:
    """Draws the panel with tools/board.py from `c.road_acts`, which tools/federation_roads.py leaves behind, so it runs after it."""
    with open(DATA / "federation.toml", "rb") as fh:
        data = tomllib.load(fh)
    s, sp, p, acts, w = data["roads"], data["split"], c.prefix, c.road_acts, c.in_words
    rej, uni, sep = s["rejoin"], s["union"], s["separate"]
    has = lambda f: f"has_country_flag = {p}_{f}"
    no = lambda t: f"NOT = {{ {t} }}"
    b = Board(c, "fdp", "Our Federation", "What our federation is for, and the states that joined it. Prices in £pol_power",
              f"OR = {{ {has('restless')} {has('federated')} {has('rejoined')} }}", "GFX_decision_category_generic_political_actions", 114)
    third, rejoined, founded, restless = has("third_union"), has("rejoined"), has("confederation_founded"), has("restless")
    on = {r: has(f"road_{r}") for r in ("rejoin", "union", "separate")}
    does = lambda a: f"{p}_{a}_do = yes"
    free = lambda a: acts[a]["free"]

    # ------------------------------------------------------------- the road ----
    road = b.days("road", f"{p}_road_until", s["change_days"])
    b.row("road", "always = yes", "§YOur Road§!", [
        (third, "A new Union"), (rejoined, "Inside the Union"), (on["rejoin"], "Rejoin the Union"), (on["union"], "Lead a new Union"),
        (founded, "A confederation"), (on["separate"], "A separate nation"), ("", "§gNot chosen yet§!")],
        "§YOur Road§!\\nWhat our federation is for. The delegates ask within months of the first state entering.\\n\\n"
        "§YRejoin the Union§!: go back together, on terms in writing.\\n§YLead a new Union§!: write a constitution and proclaim a Union of our own.\\n"
        "§YStay a separate nation§!: treaties with our neighbors, and a confederation.\\n\\n" + b.choose("road_now", [
            (third, "We have proclaimed a new Union. The others must answer it."), (rejoined, "We are a Member State, on terms: [ROOT.GetDsaTermsGranted]."),
            (on["rejoin"], "Next: choose two terms, then send them to a Union that has been proclaimed."),
            (on["union"], "Next: a constitution, then more states, then the proclamation."),
            (founded, f"Our confederation lasts while we have {sep['needed']} treaties."), (on["separate"], f"Next: {sep['needed']} treaties, then a confederation."),
            ("", "No road has been chosen.")]))
    b.button("change", 0, "Change", "Choose Another Road", f"The delegates open the question again. What we have signed stays signed. We can do this once.\\n\\nStability: §R-{s['change_stability']:.0%}§!\\n"
             "§RThe states that joined us count it as bad treatment for a year.§!", free("road_change"), does("road_change"), cost=s["change_cost"],
             shown=f"OR = {{ {' '.join(on.values())} }} {no(rejoined)} {no(third)}",
             second=[(has("road_changed"), "§gUsed§!"), (f"check_variable = {{ {road} > 0 }}", f"§g[?{road}|0]d§!")],
             locks=[(has("road_changed"), "§RWe have changed our road once already.§!"), (f"check_variable = {{ {road} > 0 }}", f"§RA road is kept for {s['change_days'] // 365} years first: [?{road}|0] days to go.§!"),
                    (no(f"has_country_flag = {{ flag = {p}_road_chosen days > {s['change_days']} }}"), f"§RA road is kept for {s['change_days'] // 365} years first.§!")])

    # --------------------------------------------------------- rejoin the Union ----
    sent = has("terms_sent")
    again = b.days("letter", f"{p}_terms_until", rej["again_days"])
    b.row("terms", f"OR = {{ {on['rejoin']} {rejoined} }}", "§YOur Terms§!", [
        (rejoined, "Agreed in writing"), (sent, "Sent to the Union"), (f"check_variable = {{ {p}_terms > 1 }}", "Two chosen"), (f"check_variable = {{ {p}_terms > 0 }}", "Choose one more"), ("", "Choose two")],
        "§YOur Terms§!\\nWhat we ask of the Union for coming back. We may ask for two things. It can agree to both, to one, or to neither.\\n\\n"
        f"If the Union breaks the terms, turns to dictatorship, or falls under {rej['broken_below']} legitimacy, we may leave it without a war.")
    gives = {"guard": f"Inside the Union: {w(f'{p}_terms_guard_spirit')}", "courts": f"Inside the Union: {w(f'{p}_terms_courts_spirit')}\\nEmergency rule in the Union breaks the terms.",
             "mills": f"One £civ_factory  civilian factory a year for {rej['mills']} years, at the Union's expense.",
             "voice": f"Inside the Union: {w(f'{p}_terms_voice_spirit')}\\nThe Union gains legitimacy for each of our states."}
    for i, (t, (label, title)) in enumerate(TERMS.items()):
        mine, granted = has(f"term_{t}"), has(f"granted_{t}")
        lit = f"OR = {{ AND = {{ {rejoined} {granted} }} AND = {{ {no(rejoined)} {mine} }} }}"
        b.button(f"ask_{t}", i, label, title, gives[t], f"{on['rejoin']} {no(rejoined)} {no(sent)} OR = {{ {mine} check_variable = {{ {p}_terms < 2 }} }}",
                 f"if = {{ limit = {{ {mine} }} clr_country_flag = {p}_term_{t} subtract_from_variable = {{ var = {p}_terms value = 1 }} }} else = {{ {does(f'ask_{t}')} }}",
                 lit=lit, small=True, closing=b.choose(f"ask_{t}_do", [(mine, "§YWe ask for this.§! §GClick to take it off the list.§!"), ("", "§GClick to ask for it.§!")]),
                 locks=[(f"{rejoined} {granted}", "§GThe Union has agreed to this.§!"), (rejoined, "§gNot part of the terms.§!"), (f"{sent} {mine}", "§YWe have asked for this.§!"),
                        (sent, "§RThe letter has been sent.§!"), (f"{no(mine)} check_variable = {{ {p}_terms > 1 }}", "§RWe ask for no more than two terms.§!")])
    b.row("letter", f"{on['rejoin']} {no(rejoined)}", "§YThe Letter§!", [(f"{sent} check_variable = {{ {again} > 0 }}", f"§gSent, {again and f'[?{again}|0]'} days§!"), (sent, "§gSent§!"), (f"check_variable = {{ {p}_terms < 2 }}", "§gNeeds two terms§!"), ("", "Ready to send")],
          f"§YThe Letter§!\\nOur terms go to one government that has proclaimed the Union. It answers within days, and we decide whether to enter on what it offers. We can write again after {rej['again_days']} days.")
    union = {"fed": ("Washington", "FED", f"{p}_union_proclaimed", f"{p}_fed_legitimacy"), "ohi": ("Columbus", "OHI", f"{p}_columbus_proclaimed", f"{p}_col_legitimacy")}
    mild = "OR = { has_government = democratic has_government = neutrality }"
    for i, (u, (city, tag, done, legit)) in enumerate(union.items()):
        b.button(f"send_{u}", i, city, f"Send the Terms to {city}", f"If it agrees and we accept, we become a §YMember State§! of its Union. We keep our government and our country. {city} decides war and peace, and takes a share of our industry.",
                 free(f"send_terms_{u}"), f"{does(f'send_terms_{u}')} set_variable = {{ {p}_terms_until = global.num_days }} add_to_variable = {{ {p}_terms_until = {rej['again_days']} }}",
                 cost=rej["send_cost"], shown=f"country_exists = {tag}" + (f" OHI = {{ {has('columbus_restoration')} }}" if u == "ohi" else ""),
                 locks=[(sent, f"§ROur letter is out. We can write again in [?{again}|0] days.§!"), (f"check_variable = {{ {p}_terms < 2 }}", "§RWe have to choose two terms first.§!"),
                        (f"{tag} = {{ NOT = {{ has_country_flag = {done} }} }}", f"§R{city} has not proclaimed the Union yet.§!"),
                        (f"{tag} = {{ check_variable = {{ {legit} < {rej['broken_below']} }} }}", f"§R{city} has less than {rej['broken_below']} legitimacy, too little to keep its word.§!"),
                        (f"NOT = {{ AND = {{ {mild} {tag} = {{ {mild} }} }} }}", f"§RWe and {city} must both have an elected or traditional government.§!"),
                        ("has_war = yes", "§RNot while we are at war.§!"), ("is_subject = yes", "§RWe are not free to decide.§!")])

    # ------------------------------------------------------------- a new Union ----
    written = f"OR = {{ {has('constitution_states')} {has('constitution_center')} }}"
    draft = b.days("draft", f"{p}_draft_until", uni["write_days"])
    b.row("constitution", on["union"], "§YConstitution§!", [
        (has("constitution_states"), "Strong states"), (has("constitution_center"), "A strong center"), (has("drafting"), "The convention sits"), ("", "Not written")],
        f"§YConstitution§!\\nA new Union needs one before it can invite states or be proclaimed. There are two kinds, and we write one of them. The convention needs {uni['write_days']} days." + b.choose("constitution_ours", [
            (has(f"constitution_{x}"), f"\\n\\nOurs: {w(f'{p}_constitution_{x}_spirit')}") for x in ("states", "center")] + [("", "")]))
    for i, (kind, label, title, more) in enumerate((
            ("states", "For States", "Write a Constitution of Strong States", "\\nLow stability and lost disputes no longer count as bad treatment of our member states."),
            ("center", "For Center", "Write a Constitution with a Strong Center", ""))):
        done, busy = has(f"constitution_{kind}"), has(f"drafts_{kind}")
        b.button(f"write_{kind}", i, label, title, f"In §Y{uni['write_days']}§! days: {w(f'{p}_constitution_{kind}_spirit')}{more}", f"{on['union']} {no(third)} {no(written)} {no(has('drafting'))}",
                 f"set_country_flag = {{ flag = {p}_drafting value = 1 days = {uni['write_days'] + 5} }} set_country_flag = {p}_drafts_{kind} country_event = {{ id = {p}_road.17 days = {uni['write_days']} }} "
                 f"set_variable = {{ {p}_draft_until = global.num_days }} add_to_variable = {{ {p}_draft_until = {uni['write_days']} }}",
                 cost=uni["write_cost"], shown=no(written), lit=f"OR = {{ {done} {busy} }}", second=[(done, "§GDone§!"), (busy, f"§Y[?{draft}|0]d§!")],
                 locks=[(done, "§GThis is our constitution.§!"), (busy, f"§YReady in [?{draft}|0] days.§!"), (written, "§ROur constitution is written.§!"), (has("drafting"), "§RThe convention is writing the other one.§!")])
    invite = b.days("invite", f"{p}_invite_until", uni["invite_cooldown"])
    b.row("new_union", f"{on['union']} {no(third)}", "§YThe New Union§!", [("", f"States [?{p}_members|0]/{uni['members']}, land [?num_owned_states|0]/{uni['regions']}")],
          f"§YThe New Union§!\\nTo proclaim it we need:\\n- a constitution\\n- §Y{uni['members']}§! states that entered by their own vote. We have [?{p}_members|0].\\n- §Y{uni['regions']}§! regions. We have [?num_owned_states|0].\\n\\nOnly one new Union can be proclaimed.")
    guest = acts["union_invite"]["guest"]
    b.button("invite", 0, "Invite", "Invite States Beyond Our League", f"Up to §Y{uni['invite_at_once']}§! neighbors are asked to enter, whatever league they are in. Each decides for itself. The leaders of their leagues will resent it.\\nOnce in {uni['invite_cooldown']} days.",
             f"{free('union_invite')} check_variable = {{ {invite} < 1 }}", f"{does('union_invite')} set_variable = {{ {p}_invite_until = global.num_days }} add_to_variable = {{ {p}_invite_until = {uni['invite_cooldown']} }}",
             cost=uni["invite_cost"], second=[(f"check_variable = {{ {invite} > 0 }}", f"§g[?{invite}|0]d§!")],
             locks=[(f"check_variable = {{ {invite} > 0 }}", f"§RAgain in [?{invite}|0] days.§!"), (no(written), "§RWe need a constitution first.§!"),
                    (no(f"any_other_country = {{ {guest} }}"), "§RNo neighbor can come over now. It must be free to decide, governed much as we are, and at peace or in the same war.§!"),
                    (no(f"{p}_may_lead_a_federation = yes"), "§RWe are in no position to lead a federation now.§!")])
    b.button("proclaim", 1, "Proclaim", "Proclaim a New Union", "Stability: §G+10%§!\\nWar support: §G+5%§!\\nWe take a new name. Washington and Columbus must merge with us or oppose us, which can mean war. We gain no claims on other states.",
             free("union_proclaim"), does("union_proclaim"), cost=uni["proclaim_cost"],
             locks=[(f"has_global_flag = {p}_third_union_proclaimed", "§RAnother federation has proclaimed a new Union.§!"), (no(written), "§RWe need a constitution first.§!"),
                    (f"check_variable = {{ {p}_members < {uni['members']} }}", f"§RWe need {uni['members']} states that entered by their own vote. We have [?{p}_members|0].§!"),
                    (f"check_variable = {{ num_owned_states < {uni['regions']} }}", f"§RWe need {uni['regions']} regions. We have [?num_owned_states|0].§!"),
                    (no(f"AND = {{ {p}_may_lead_a_federation = yes is_subject = no }}"), "§RWe are in no position to lead a federation now.§!")])

    # ------------------------------------------------------- a separate nation ----
    pacts, near = f"{p}_pacts", f"{p}_pact_near"
    partners = "\\n".join(f"§Y{name}§!: " + b.choose(f"with_{k}_none", [(f"check_variable = {{ {p}_pact_{k}^num < 1 }}", "none"), ("", "".join(
        b.choose(f"with_{k}_{i}", [(f"check_variable = {{ {p}_pact_{k}^num > {i} }}", f"{', ' if i else ''}[?{p}_pact_{k}^{i}.GetFlag][?{p}_pact_{k}^{i}.GetName]")]) for i in range(sep["partners"])))]) for k, name in KINDS.items())
    b.row("treaties", on["separate"], "§YTreaties§!", [(founded, f"[?{pacts}|0], a confederation"), ("", f"[?{pacts}|0] of {sep['needed']} signed")],
          f"§YTreaties§!\\nA treaty helps both sides equally and lasts until one goes to war with the other. We may have up to {sep['partners']}, and {sep['needed']} are enough for a confederation.\\n\\n{partners}")
    b.button("confederation", 0, "Confederate", "Found a Confederation", f"We, and every country that has a treaty with us: {w(f'{p}_confederation_spirit')}\\nPartners fear a giant neighbor less. It lasts while we have {sep['needed']} treaties.",
             f"{on['separate']} {no(founded)} check_variable = {{ {pacts} > {sep['needed'] - 1} }}", does("found_confederation"), cost=sep["found_cost"], lit=founded, second=[(founded, "")],
             locks=[(founded, "§GWe lead a confederation.§!"), (f"check_variable = {{ {pacts} < {sep['needed']} }}", f"§RWe need {sep['needed']} treaties. We have [?{pacts}|0].§!")])
    # The game's name for a country is too long for a button ("The State of North Carolina").
    def plain(t: str) -> str:
        name = c.countries[t].get("name", "")
        for long, brief in (("North ", "N. "), ("South ", "S. "), ("West ", "W. "), ("British ", "B. "), ("Prince Edward Island", "P.E. Island")):
            name = name.replace(long, brief) if len(name) > 12 else name
        return name
    b.choose("brief", [*((f"tag = {t}", plain(t)) for t in c.countries if plain(t)), ("tag = MEX", "Mexico"), ("", "[THIS.GetName]")])
    envoy = b.days("envoy", f"{p}_envoy_until", sep["envoy_days"])
    b.daily.append(f"\tif = {{ limit = {{ {on['separate']} }} {p}_pacts_look_around = yes }}")
    out, full = has("envoy_out"), f"check_variable = {{ {pacts} > {sep['partners'] - 1} }}"
    for i in range(NEIGHBORS):
        n, who = i % 3, f"{near}^{i}"
        exists = f"check_variable = {{ {near}^num > {i} }}"
        if not n:
            name = "§YSend an Envoy§!" if not i else ""
            b.row(f"envoy_{i // 3}", f"{on['separate']} {exists}", name, [("", "")] if i else [
                (f"{out} check_variable = {{ {envoy} > 0 }}", f"§gAgain in [?{envoy}|0] days§!"), (out, "§gAn envoy is out§!"), (full, "§gAll treaties signed§!"), ("", f"To whom? Price {sep['offer_cost']}")],
                "§YSend an Envoy§!\\nThe countries that could sign with us: our neighbors, and the neighbors of our partners. We send one envoy at a time.")
        b.button(f"to_{i}", n, f"[?{who}.GetFlag][?{who}.{b.k}_brief]", f"Offer a Treaty to [?{who}.GetNameDef]", "Our envoy asks what to put in the draft:\\n" + "\\n".join(
            f"§Y{name}§!: {acts['offer_treaty']['gives'][k]}{', a non-aggression pact, and each guarantees the other' if k == 'defense' else ''}" for k, name in KINDS.items()) + "\\nIf they sign, both sides get it.",
            f"{on['separate']} {exists} {no(out)} {no(full)} var:{who} = {{ {acts['offer_treaty']['signable']} }} has_political_power > {sep['offer_cost'] - 0.1:g}",
            f"set_country_flag = {{ flag = {p}_envoy_out value = 1 days = {sep['envoy_days']} }} set_variable = {{ {p}_envoy_until = global.num_days }} add_to_variable = {{ {p}_envoy_until = {sep['envoy_days']} }} "
            f"var:{who} = {{ save_event_target_as = {p}_pact_with }} add_political_power = -{sep['offer_cost']} country_event = {{ id = {p}_road.2 }}",
            shown=exists, wide=True, locks=[(out, f"§RAn envoy of ours is out. The next can leave in [?{envoy}|0] days.§!"), (full, f"§RWe have {sep['partners']} treaties, and no room for more.§!"),
                                            (f"NOT = {{ has_political_power > {sep['offer_cost'] - 0.1:g} }}", f"§RWe need {sep['offer_cost']} political power.§!")],
            closing=f"§GClick to send an envoy§! (£pol_power {sep['offer_cost']}).")

    # ------------------------------------------------------------- the members ----
    left = b.days("restless", f"{p}_restless_until", sp["warning_days"])
    wrongs = "\\n".join("- " + b.choose(f"wrong_{x['id']}", [(f"{p}_wrong_{x['id']} = yes", "§R" + x["text"].replace("§Y", "").replace("§!", "") + ": no§!"), ("", x["text"].replace("§Y", "").replace("§!", "") + ": §Gyes§!")]) for x in sp["wrong"])
    b.row("members", f"OR = {{ {restless} check_variable = {{ {p}_members > 0 }} }}", b.choose("members_who", [(restless, "§R[GetDsaRestlessMember]§!"), ("", "§YMember States§!")]),
          [(f"{restless} check_variable = {{ {left} > 0 }}", f"§RRestless, [?{left}|0] days§!"), (restless, "§RRestless§!"), ("", f"[?{p}_members|0] joined, content")],
          b.choose("members_tip", [(restless, f"§Y[GetDsaRestlessMember]§! entered by its own vote and is badly treated. If the cause does not end in time, it asks to leave."),
                                   ("", f"States that entered by their own vote: §Y[?{p}_members|0]§!. If we treat them badly, one may grow restless and ask to leave.")])
          + f"\\n\\nWhat they expect of us:\\n{wrongs}\\n- A government of the kind they agreed to, and no emergency rule\\n- No enemy on their land")
    b.button("soothe", 0, "Send Envoys", "Send Commissioners to [GetDsaRestlessMember]", f"They get courts and Guard officers of their own, and a delegate who is listened to. They will not raise the matter again for {round(sp['settled_days'] / 365)} years.",
             f"{restless} has_active_mission = {p}_members_restless", does("soothe_member"), cost=sp["soothe_cost"], shown=restless)
    b.emit(3 + 1 + NEIGHBORS // 3)
