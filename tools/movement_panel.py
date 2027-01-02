"""The Movements panel: the strongest movements of a state as rows with a bar, sorted, each with its two actions as buttons
(docs/design/movements.md, "The panel").

Every movement has a small window of its own. Once a week an effect writes the numbers of the strongest SHOWN movements into an
array, and the game's list draws their windows in that order. Not after a click: the rows would move under the pointer, and the
next click would hit another movement. Bars and waiting times follow every day and after each click. This happens only for countries that people play. The AI goes on using the decisions in
tools/movements.py, which people no longer see; button and decision run the same effect."""
from __future__ import annotations

import tomllib

from common import DATA, ROOT
from movements import BANS, wants_to_govern
from panels import text_box

SHOWN, TOP, STEP = 6, 6, 27                        # rows, where the first one is, and the distance between them
BAR_X, FRAMES = 196, 51                            # where the scale of a bar begins
BAR_LEFT, BAR_UP = 6, 4                            # how far its picture reaches past that, by tools/make_bars.py's numbers
SMALL = 15                                         # below this a movement is too small to court or to crack down on
IDEOLOGY = {"democratic": "democratic", "neutrality": "non-aligned", "fascism": "fascist", "communism": "communist"}
# What a spirit of data/ideas/courting.toml does, in words, and whether more of it is good.
MODIFIERS = {
    "democratic_drift": ("support for democracy a day", 1),
    "communism_drift": ("support for communism a day", -1), "production_factory_max_efficiency_factor": ("top production efficiency", 1),
    "army_org_factor": ("division organization", 1),
    "production_speed_infrastructure_factor": ("infrastructure construction speed", 1), "convoy_escort_efficiency": ("convoy escort efficiency", 1),
    "resistance_growth_on_our_occupied_states": ("resistance growth in the regions we occupy", -1),
    "command_power_gain_mult": ("command power gain", 1), "experience_gain_army_factor": ("army experience gain", 1), "planning_speed": ("planning speed", 1),
    "defensive_war_stability_factor": ("stability in a defensive war", 1), "offensive_war_stability_factor": ("stability in an offensive war", 1),
    "stability_factor": ("stability", 1), "war_support_factor": ("war support", 1), "consumer_goods_factor": ("consumer goods factories", -1),
    "trade_opinion_factor": ("opinion of us among trading partners", 1), "political_power_factor": ("political power gain", 1),
    "production_speed_industrial_complex_factor": ("civilian factory construction speed", 1),
    "production_speed_buildings_factor": ("construction speed", 1), "industrial_capacity_factory": ("factory output", 1),
    "training_time_factor": ("training time", -1), "conscription_factor": ("recruitable population", 1),
    "monthly_population": ("monthly population", 1), "local_resources_factor": ("resources gained at home", 1),
    "research_speed_factor": ("research speed", 1), "industrial_capacity_dockyard": ("dockyard output", 1),
    "political_power_gain": ("political power a day", 1), "army_core_defence_factor": ("division defense on our own ground", 1),
}


def icon(name: str, sprite: str, x: int, y: int, more: str) -> str:
    """One picture in a window; `more` is further lines of script for it."""
    return (f"\t\t\ticonType = {{\n\t\t\t\tname = \"{name}\"\n\t\t\t\tspriteType = \"{sprite}\"\n"
            f"\t\t\t\tposition = {{ x = {x} y = {y} }}\n{more}\t\t\t}}\n")


def load(name: str) -> dict:
    with open(DATA / name, "rb") as fh:
        return tomllib.load(fh)


def build(c) -> None:
    """Writes the pictures, the weekly order of the rows, one window for each movement, and the buttons' effects. Needs `c.rights`
    (tools/rights.py). Leaves `c.in_words`, which every later panel uses to say what a spirit does, and `c.mv_calls`."""
    data, p = load("movements.toml"), c.prefix
    s = data["settings"]
    movements = {mid: m for mid, m in data["movements"].items() if m.get("kind") != "secession"}
    spirits = {i["id"]: i for path in sorted((DATA / "ideas").glob("*.toml")) for i in load(f"ideas/{path.name}").get("idea", [])}

    def in_words(idea: str) -> str:
        words = []
        for mod, amount in spirits[idea]["modifiers"].items():
            if mod not in MODIFIERS:
                c.errors.append(f"tools/movement_panel.py: no words for the modifier {mod}")
                continue
            label, good = MODIFIERS[mod]
            words.append(f"{'§G' if amount * good > 0 else '§R'}{f'{amount:+g}' if mod == 'political_power_gain' or mod.endswith('_drift') else f'{amount * 100:+g}%'}§! {label}")
        return ", ".join(words)
    leaders = {}
    for ch in data.get("leader", []):
        leaders.setdefault(ch["movement"], []).append(ch)
    gui, days = f"{p}_movements_ui", s["decision_cooldown"]
    slump = f"OR = {{ has_idea = {p}_great_collapse_spirit has_idea = {p}_collapse_easing_spirit }}"

    # -------------------------------------------------------------- the sprites ----
    sprites = []

    def sprite(name: str, file: str, frames: int = 1, extra: str = "") -> None:
        sprites.append(f"\tspriteType = {{\n\t\tname = \"GFX_{p}_{name}\"\n\t\ttexturefile = \"{file}\"\n\t\tlegacy_lazy_load = no\n"
                       f"\t\tnoOfFrames = {frames}\n{extra}\t}}\n")
    for part, frames in [(f"bar_{i}", FRAMES) for i in IDEOLOGY] + [("bar_mark", 1), ("trend_up", 1), ("trend_down", 1)]:
        c.emit(f"gfx/interface/{p}/{part}.tga", (ROOT / "assets" / "gui" / f"{part}.tga").read_bytes())
        sprite(part, f"gfx/interface/{p}/{part}.tga", frames)
    # The base game's decision icons, with its shader that lights a button under the pointer and greys a locked one.
    state = "\t\teffectFile = \"gfx/FX/buttonstate.lua\"\n"
    sprite("court_button", "gfx/interface/decisions/decision_generic_political_rally.dds", 1, state)
    sprite("crack_button", "gfx/interface/decisions/decision_generic_police_action.dds", 1, state)
    c.emit(f"interface/{p}_movements_panel.gfx", "spriteTypes = {\n" + "".join(sprites) + "}\n")

    # ------------------------------------------------- the effect behind the rows ----
    n = len(movements)
    update = [f"{p}_movements_panel_update = {{",
              f"\tif = {{ limit = {{ is_ai = no {p}_is_state_nation = yes }}",
              f"\t\tresize_array = {{ array = {p}_mv_bar value = 1 size = {n} }}",
              f"\t\tresize_array = {{ array = {p}_mv_court_wait value = 0 size = {n} }}", f"\t\tresize_array = {{ array = {p}_mv_crack_wait value = 0 size = {n} }}"]
    sort = [f"{p}_movements_panel_sort = {{", f"\tif = {{ limit = {{ is_ai = no {p}_is_state_nation = yes }}", "\t\tclear_temp_array = strengths"]
    for i, mid in enumerate(movements):
        sort.append(f"\t\tadd_to_temp_array = {{ strengths = {p}_mv_{mid} }}")
        update += [f"\t\tset_temp_variable = {{ frame = {p}_mv_{mid} }}", f"\t\tdivide_temp_variable = {{ frame = {100 / (FRAMES - 1):g} }}",
                   "\t\tround_temp_variable = frame", "\t\tadd_to_temp_variable = { frame = 1 }", f"\t\tclamp_temp_variable = {{ var = frame min = 1 max = {FRAMES} }}",
                   f"\t\tset_variable = {{ {p}_mv_bar^{i} = frame }}"]
        for what in ("court", "crack"):
            longest = c.rights[mid]["suppress_days"] if what == "crack" and mid in c.rights else days
            update += [f"\t\tset_variable = {{ {p}_mv_{what}_wait^{i} = {p}_mv_{what}_until_{mid} }}",
                       f"\t\tsubtract_from_variable = {{ {p}_mv_{what}_wait^{i} = global.num_days }}",
                       f"\t\tclamp_variable = {{ var = {p}_mv_{what}_wait^{i} min = 0 max = {longest} }}"]
    sort.append(f"\t\tclear_array = {p}_mv_shown")
    for _ in range(SHOWN):
        sort += ["\t\tfind_highest_in_array = { array = strengths value = highest index = at }",
                   f"\t\tadd_to_array = {{ {p}_mv_shown = at }}", "\t\tset_temp_variable = { strengths^at = -1 }"]
    update += [f"\t\tif = {{ limit = {{ check_variable = {{ {p}_mv_shown^num < 1 }} }} {p}_movements_panel_sort = yes }}", "\t}", "}\n"]
    sort += ["\t}", "}\n"]
    eff = ["# Generated by tools/movement_panel.py. Do not edit.\n", "\n".join(sort), "\n".join(update)]

    # ------------------------------------------------- the rows, one per movement ----
    rows, triggers, effects, properties, texts = [], [], [], [], []
    c.mv_calls, c.in_words = [], in_words

    def choose(name: str, options: list[tuple[str, str]]) -> str:
        """A scripted localisation: the first option whose trigger holds."""
        body = []
        for k, (when, words) in enumerate(options):
            body.append("\ttext = {\n" + (f"\t\ttrigger = {{ {when} }}\n" if when else "") + f"\t\tlocalization_key = {name}_{k}\n\t}}\n")
            c.loc.append(f' {name}_{k}: "{words}"')
            c.check_script(when, f"tools/movement_panel.py {name}")
        texts.append(f"defined_text = {{\n\tname = {name}\n{''.join(body)}}}\n")
        return f"[{name}]"

    for i, (mid, m) in enumerate(movements.items()):
        v, key, ideo = f"{p}_mv_{mid}", f"{p}_mvp_{mid}", m["ideology"]
        rights = c.rights.get(mid)
        unmet = f"OR = {{ {' '.join(f'AND = {{ {w} }}' for w in rights['open'])} }}" if rights else ""
        at = rights["demand_at"] if rights else m.get("demand_threshold", s["demand_threshold"]) if m.get("demands") else None
        asks = f"{unmet} NOT = {{ has_country_flag = {rights['pending']} }}" if rights else \
            f"NOT = {{ has_government = {ideo} }} NOT = {{ has_country_flag = {p}_movement_demand_pending }}"

        # What it is about to do, in a word or two.
        options = []
        if at:
            c.mv_calls.append(f"AND = {{ check_variable = {{ {v} > {at - 11} }} {asks} }}")          # the lamp in tools/own_feet.py
            options += [(f"check_variable = {{ {v} > {at - 1} }} {asks}", "§RDemand due§!"),
                        (f"check_variable = {{ {v} > {at - 11} }} {asks}", f"§YDemand at {at}§!")]
        if rights:
            options.append((f"NOT = {{ {unmet} }}", "§GSettled§!"))
        if wants_to_govern(m) and ideo in BANS:
            options.append((f"{p}_party_banned_{ideo} = yes", "Party banned"))
        options += [(f"check_variable = {{ {v} > {s['spread_threshold'] - 1} }}", "Spreading"), ("", "")]
        status = choose(f"{key}_status", options)

        # The arrows. A ban outweighs the slump (ban_fade over depression_growth); censorship does not.
        up, down = [], []
        falling = []
        if m.get("protest"):
            up.append(slump)
            falling.append(f"NOT = {{ {slump} }} check_variable = {{ {v} > 0 }}")
        if wants_to_govern(m):
            above = f"check_variable = {{ {v} > {s['suppress_floor']} }}"
            falling.append(f"{p}_press_against_{ideo} = yes {above}" + (f" NOT = {{ {slump} }}" if m.get("protest") else ""))
            if ideo in BANS:
                banned = f"{p}_party_banned_{ideo} = yes {above}"
                falling.append(banned)
                up = [f"{when} NOT = {{ AND = {{ {banned} }} }}" for when in up]
        if falling:
            down.append("OR = { " + " ".join(f"AND = {{ {w} }}" for w in falling) + " }")
        if rights:
            up.append(f"check_variable = {{ {v} > {rights['growth_from'] - 1} }} check_variable = {{ {v} < {rights['growth_cap']} }} {unmet}")

        # The tooltip of the row: who they are, what moves them, what they do.
        rises = ([f"The Depression: §Y+{s['depression_growth']:g}§! a month"] if m.get("protest") else []) \
            + ([f"Its demand unmet: §Y+{rights['growth']:g}§! a month"] if rights else []) \
            + [f"Strong in a neighboring state: §Y+{s['spread_amount']:g}§! a month for each", f"Our government courts it: §Y+{s['court_amount']}§!"]
        falls = ([f"The slump ends: §Y-{s['recovery_fade']:g}§! a month"] if m.get("protest") else []) \
            + ([f"We crack down, now or when it makes its demand: §Y-{rights['suppress']}§!"] if rights else [f"We crack down: §Y-{s['crackdown_amount']}§!"])
        if wants_to_govern(m):
            if ideo in BANS:
                falls.append(f"Its party is banned: §Y-{s['ban_fade']:g}§! a month, down to {s['suppress_floor']}")
            falls.append(f"The press is censored for another side: §Y-{s['censor_fade']:g}§! a month, down to {s['suppress_floor']}")
        does = [f"Always: draws people to the {IDEOLOGY[ideo]} side, a little every day"]
        if at and rights:
            does.append(f"At {at}: puts its demand for rights to the government")
        if leaders.get(mid):         # only its own leader is of use to a state
            does[0] += choose(f"{key}_leader", [(f"tag = {ch['tag']}", f"\\n  At {s['leader_at']}: {ch['name']} can be an advisor") for ch in leaders[mid]] + [("", "")])
        does.append(f"At {s['spread_threshold']}: spreads to neighboring states")
        if at and not rights:
            does.append(f"At {at}: may demand the government, if it is not {IDEOLOGY[ideo]} already")
        listed = "\\n".join(f"§Y{head}§!\\n" + "\\n".join(f"  {x}" for x in lines) for head, lines in (("Rises with", rises), ("Falls with", falls), ("What it does", does)))
        if rights:
            listed += "\\n\\nIt asks for rights, not for power. Party bans and press censorship do not touch it."
        if not m.get("desc"):
            c.errors.append(f"data/movements.toml: {mid} has no desc, which the panel shows")
        c.loc += [f' {key}_name: "{m["name"]}"', f' {key}_value: "§Y[?{v}|0]§!"', f' {key}_status: "{status}"',
                  f' {key}_tooltip: "§Y{m["name"]}§!: [?{v}|1] of 100\\n{m.get("desc", "")}\\n\\n{listed}"']

        tip = f"\t\t\t\tpdx_tooltip = \"{key}_tooltip\"\n"
        row = [icon(f"{mid}_ideology", f"GFX_ideology_{ideo}_group", 12, 0, "\t\t\t\tscale = 0.32\n" + tip),
               text_box(f"{mid}_name", 38, 3, 158, f"{key}_name", height=18).replace("\t\t}\n", f"{tip}\t\t}}\n"),
               icon(f"{mid}_bar", f"GFX_{p}_bar_{ideo}", BAR_X - BAR_LEFT, 6 - BAR_UP, tip)]
        properties.append(f"\t\t\t{mid}_bar = {{ frame = {p}_mv_bar^{i} }}\n")
        if at:
            row.append(icon(f"{mid}_mark", f"GFX_{p}_bar_mark", BAR_X + at - 3, 6 - BAR_UP, tip))
            if rights:
                triggers.append(f"\t\t\t{mid}_mark_visible = {{ {unmet} }}\n")
        row.append(text_box(f"{mid}_value", BAR_X + 107, 3, 26, f"{key}_value", align="right", height=18, tip=f"{key}_tooltip"))
        for way, when in (("up", up), ("down", down)):
            if when:
                row.append(icon(f"{mid}_{way}", f"GFX_{p}_trend_{way}", BAR_X + 137, 7, tip))
                triggers.append(f"\t\t\t{mid}_{way}_visible = {{ {when[0]} }}\n")
        row.append(text_box(f"{mid}_status", BAR_X + 151, 3, 100, f"{key}_status", height=18, tip=f"{key}_tooltip"))

        # The two actions.
        if m.get("court_opinion"):
            brings = ", ".join(f"{'§G' if o > 0 else '§R'}{o:+d}§! opinion of us in [{t}.GetNameDef]" for t, o in m["court_opinion"].items())
        else:
            brings = in_words(f"{p}_court_{mid}_spirit")
        said = f"For {2 * days if m.get('court_opinion') else days} days: {brings}"
        actions = [("court", s["court_cost"], BAR_X + 247, f"Court {m['name']}", m["court"],
                    f"It gains §Y{s['court_amount']}§!, and the {IDEOLOGY[ideo]} side §Y3%§! popularity.\\n{said}")]
        if rights:       # the same effect, and the same price, as suppressing its demand (tools/rights.py)
            actions.append(("crack", 0, BAR_X + 278, f"Crack Down on {m['name']}", m["crack_down"],
                            f"It loses §Y{rights['suppress']}§!, and we lose §R{rights['suppress_stability'] * 100:g}%§! stability.\\n"
                            f"For {rights['suppress_days']} days: {in_words(rights['suppressed'])}"))
        else:
            actions.append(("crack", s["crackdown_cost"], BAR_X + 278, f"Crack Down on {m['name']}", m["crack_down"],
                            f"It loses §G{s['crackdown_amount']}§!, and we lose §R3%§! stability."))
        for what, cost, x, title, desc, result in actions:
            button = f"{mid}_{what}"
            free = f"check_variable = {{ {v} > {SMALL - 1} }} check_variable = {{ {p}_mv_{what}_wait^{i} < 1 }} has_political_power > {cost - 0.1:g}"
            wait, price, locks = days, f" (£pol_power {cost})", []
            if rights and what == "crack":
                wait, price = rights["suppress_days"], ""
                free = (f"check_variable = {{ {v} > {SMALL - 1} }} check_variable = {{ {p}_mv_{what}_wait^{i} < 1 }} "
                        f"NOT = {{ has_government = communism }} NOT = {{ has_idea = {rights['suppressed']} }} {unmet}")
                locks = [(f"has_idea = {rights['suppressed']}", "§RThe last crackdown is still costing us.§!"),
                         (f"NOT = {{ {unmet} }}", "§RIt has no demand open here.§!")]
                triggers.append(f"\t\t\t{button}_visible = {{ NOT = {{ has_government = communism }} }}\n")   # as in the event
            why = choose(f"{key}_{what}_why", [
                (f"check_variable = {{ {p}_mv_{what}_wait^{i} > 0 }}", f"§RAgain in [?{p}_mv_{what}_wait^{i}|0] days.§!"),
                (f"check_variable = {{ {v} < {SMALL} }}", f"§RIt is too small here. This opens at {SMALL}.§!"), *locks,
                *([(f"NOT = {{ has_political_power > {cost - 0.1:g} }}", f"§RWe need {cost} political power.§!")] if cost else []), ("", "§GClick to do it.§!")])
            row.append(f"\t\t\tbuttonType = {{\n\t\t\t\tname = \"{button}\"\n\t\t\t\tspriteType = \"GFX_{p}_{what}_button\"\n\t\t\t\tposition = {{ x = {x} y = 0 }}\n"
                       f"\t\t\t\tscale = 0.8\n\t\t\t\tpdx_tooltip = \"{key}_{what}_tooltip\"\n\t\t\t}}\n")
            triggers.append(f"\t\t\t{button}_click_enabled = {{ {free} }}\n")
            act = f"{p}_court_{mid}" if what == "court" else f"{p}_crack_down_{mid}"
            effects.append(f"\t\t\t{button}_click = {{\n\t\t\t\tif = {{ limit = {{ {free} }}\n" + (f"\t\t\t\t\tadd_political_power = -{cost}\n" if cost else "") + f"\t\t\t\t\t{act}_effect = yes\n"
                           f"\t\t\t\t\tset_variable = {{ {p}_mv_{what}_until_{mid} = global.num_days }}\n\t\t\t\t\tadd_to_variable = {{ {p}_mv_{what}_until_{mid} = {wait} }}\n"
                           f"\t\t\t\t\t{p}_movements_panel_update = yes\n\t\t\t\t}}\n\t\t\t}}\n")
            c.loc.append(f' {key}_{what}_tooltip: "§Y{title}§!{price}\\n{desc}\\n\\n{result}\\nOnce in {wait} days.\\n\\n{why}"')
        rows.append(f"\tcontainerWindowType = {{\n\t\tname = \"{key}_row\"\n\t\tposition = {{ x = 0 y = 0 }}\n\t\tsize = {{ width = 508 height = {STEP} }}\n\n"
                    + "".join(row) + "\t}\n")

    # ------------------------------------------------------------ the window ----
    texts.append("defined_text = {\n\tname = GetDsaMvRow\n" + "".join(
        f"\ttext = {{\n\t\ttrigger = {{ check_variable = {{ v = {i} }} }}\n\t\tlocalization_key = {p}_mvp_{mid}_row\n\t}}\n" for i, mid in enumerate(movements)) + "}\n")
    c.loc += [f' {p}_mvp_{mid}_row: "{p}_mvp_{mid}_row"' for mid in movements]
    foot = TOP + SHOWN * STEP + 2
    every = "\\n".join(f"{m['name']}: §Y[?{p}_mv_{mid}|0]§!" for mid, m in sorted(movements.items(), key=lambda x: x[1]["name"]))
    c.loc += [f' {gui}_all: "Point here for all {n} movements."', f' {gui}_all_tooltip: "{every}"']
    footer = text_box("all_movements", 14, foot, 480, f"{gui}_all", height=18).replace("\t\t}\n", f"\t\t\tpdx_tooltip = \"{gui}_all_tooltip\"\n\t\t}}\n")
    # Movements and party support, in one line; the rules and today's numbers are in its tooltip.
    spared = [m["name"] for m in movements.values() if not wants_to_govern(m) and m.get("kind") != "rights"]
    sides = "\\n".join(f"  {word[0].upper() + word[1:]}: [?{p}_mv_drift_{i}|+=3]" for i, word in IDEOLOGY.items())
    c.loc += [f' {gui}_parties: "Each point of strength adds {s["drift_per_point"]:g} a day to the support of its side. Party bans and press censorship wear movements down."',
              f' {gui}_parties_tooltip: "§YWhat movements do to party support§!\\nEach point of strength adds {s["drift_per_point"]:g} a day to the support of its side. '
              f'All of them together, each day:\\n{sides}\\n\\n§YWhat Political Actions do to movements§!\\nThey weaken the movements that want to govern.\\n'
              f'  Ban a party: those of its side lose §Y{s["ban_fade"]:g}§! a month\\n  Press censorship: those of every other side lose §Y{s["censor_fade"]:g}§! a month\\n'
              f'Neither takes a movement below {s["suppress_floor"]}, and one whose party is banned can still demand power.\\n\\n'
              f'Not touched: {", ".join(spared)}, and every movement that asks for rights."']
    footer += text_box("parties", 14, foot + 20, 480, f"{gui}_parties", height=36).replace("\t\t}\n", f"\t\t\tpdx_tooltip = \"{gui}_parties_tooltip\"\n\t\t}}\n")
    c.emit(f"interface/{gui}.gui", f"guiTypes = {{\n\tcontainerWindowType = {{\n\t\tname = \"{gui}_window\"\n\t\tposition = {{ x = 0 y = 0 }}\n"
           f"\t\tsize = {{ width = 100% height = {foot + 62} }}\n\n\t\tgridboxType = {{\n\t\t\tname = \"{p}_mv_rows\"\n\t\t\tposition = {{ x = 0 y = {TOP} }}\n"
           f"\t\t\tsize = {{ width = 508 height = {SHOWN * STEP} }}\n\t\t\tslotsize = {{ width = 508 height = {STEP} }}\n\t\t\tmax_slots_horizontal = 1\n"
           f"\t\t\tformat = \"UPPER_LEFT\"\n\t\t}}\n" + footer + "\t}\n\n" + "\n".join(rows) + "}\n")
    c.emit(f"common/scripted_guis/{gui}.txt",
           f"scripted_gui = {{\n\t{gui} = {{\n\t\tcontext_type = decision_category\n\t\twindow_name = \"{gui}_window\"\n\t\tvisible = {{ is_ai = no }}\n"
           f"\t\tai_enabled = {{ always = no }}\n\t\tdynamic_lists = {{\n\t\t\t{p}_mv_rows = {{ array = {p}_mv_shown value = v entry_container = \"[GetDsaMvRow]\" }}\n\t\t}}\n\t\tproperties = {{\n{''.join(properties)}\t\t}}\n\t\ttriggers = {{\n{''.join(triggers)}\t\t}}\n"
           f"\t\teffects = {{\n{''.join(effects)}\t\t}}\n\t}}\n}}\n")
    c.emit(f"common/scripted_localisation/{gui}.txt", "\n".join(texts))
    c.emit(f"common/scripted_effects/{gui}_effects.txt", "\n".join(eff))
    c.emit(f"common/on_actions/{gui}.txt",
           f"on_actions = {{\n\ton_startup = {{\n\t\teffect = {{ every_country = {{ limit = {{ is_ai = no }} {p}_movements_panel_update = yes }} }}\n\t}}\n"
           f"\ton_daily = {{\n\t\teffect = {{ if = {{ limit = {{ is_ai = no }} {p}_movements_panel_update = yes }} }}\n\t}}\n"
           f"\ton_weekly = {{\n\t\teffect = {{ if = {{ limit = {{ is_ai = no }} {p}_movements_panel_sort = yes }} }}\n\t}}\n}}\n")
