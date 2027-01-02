"""Inherited federal installations (docs/standards.md section 9; docs/design/installations.md), from
data/installations.toml.

The navy yards, arsenals, posts, depots and air stations the states inherited in 1936. Each starts on care and
maintenance. Whoever controls its state may reopen it (political power once, then its upkeep while it runs, for what it
gives), lay it up again, or strip it of its stores for good. The running state is a state flag, so a running
installation passes with its state to whoever takes it.

Writes:
  common/scripted_effects/dsa_installations.txt     dsa_fi_update (sums every running installation a country
                                                     controls into one dynamic modifier), dsa_fi_open_<id>,
                                                     dsa_fi_close_<id>, dsa_fi_seize (reopens every idle one held)
  common/scripted_triggers/dsa_installations.txt    dsa_fi_holds_any, dsa_fi_running_<id>
  common/dynamic_modifiers/dsa_installations.txt    "Federal Installations"
  common/decisions/categories/dsa_installations.txt and common/decisions/dsa_installations.txt
  common/on_actions/dsa_installations.txt           on_monthly: keeps the modifier in step with who controls what
Flags: state flags dsa_fi_<id> (running) and dsa_fi_<id>_stripped; country flag dsa_fi_<id>_laid_up (a cooldown).
Variables on the country: dsa_fi_running, dsa_fi_m_<modifier>.
"""
from __future__ import annotations

import tomllib

from common import DATA


def load() -> dict | None:
    path = DATA / "installations.toml"
    if not path.exists():
        return None
    with open(path, "rb") as fh:
        return tomllib.load(fh)


def fmt(key: str, value: float, labels: dict) -> str:
    lab = labels.get(key, {"name": key, "style": "pct"})
    good = value > 0
    if key in ("political_power_cost", "consumer_goods_factor", "air_accidents_factor", "supply_consumption_factor"):
        good = value < 0
    colour = "G" if good else "R"
    if lab["style"] == "day":
        num = f"{-value:+.2f} a day"
    else:
        num = f"{value * 100:+.0f}%"
    return f"{lab['name']}: §{colour}{num}§!"


def build(c) -> None:
    """Checks the data against the map, then writes the effects that open, close and add up installations, the dynamic modifier
    that carries their gains, and the decisions."""
    data = load()
    if not data:
        return
    p = c.prefix
    s, labels, kinds = data["settings"], data["labels"], data["kinds"]
    items = data.get("installation", [])
    where = "data/installations.toml"

    # ------------------------------------------------------------- checks ----
    owner_of = {sid: tag for tag, n in c.nations.items() for sid in n["states"]}
    props = set()
    wpath = DATA / "washington.toml"
    if wpath.exists():
        with open(wpath, "rb") as fh:
            props = {pr["id"] for pr in tomllib.load(fh).get("property", [])}
    seen: set[str] = set()
    for it in items:
        iid = it["id"]
        if iid in seen:
            c.errors.append(f"{where}: installation {iid} is defined twice")
        seen.add(iid)
        if it["kind"] not in kinds:
            c.errors.append(f"{where}: {iid} has unknown kind {it['kind']}")
        if it["state"] not in c.state_text:
            c.errors.append(f"{where}: {iid} names state {it['state']}, which does not exist")
        elif owner_of.get(it["state"]) != it.get("owner"):
            c.errors.append(f"{where}: {iid} says {it.get('owner')} holds state {it['state']}, but data/nations.toml gives it to {owner_of.get(it['state'])}")
        elif it["owner"] not in c.blocs["nations"] or "federal_installation" not in c.traits(it["owner"]):
            c.warnings.append(f"{where}: {iid} is held by {it['owner']}, which lacks the federal_installation trait in data/blocs.toml")
        if it.get("property") and it["property"] not in props:
            c.errors.append(f"{where}: {iid} names property {it['property']}, which is not in data/washington.toml")
        if not it.get("source"):
            c.errors.append(f"{where}: {iid} has no source")
    for kid, k in kinds.items():
        for m in list(k.get("upkeep", {})) + list(k.get("gives", {})):
            if c.refs.modifiers and not c.refs.is_modifier(m):
                c.errors.append(f"{where}: kind {kid} modifier '{m}' is not a game modifier")
            if m not in labels:
                c.errors.append(f"{where}: kind {kid} modifier '{m}' has no entry in [labels]")
    if not items:
        return

    def mods(it) -> dict[str, float]:
        k = kinds[it["kind"]]
        out = dict(k.get("upkeep", {}))
        for m, v in it.get("gives", k.get("gives", {})).items():
            out[m] = out.get(m, 0) + v
        return out

    keys = sorted({m for it in items for m in mods(it)})
    for it in items:
        for m in it.get("gives", {}):
            if c.refs.modifiers and not c.refs.is_modifier(m):
                c.errors.append(f"{where}: {it['id']} modifier '{m}' is not a game modifier")
            if m not in labels:
                c.errors.append(f"{where}: {it['id']} modifier '{m}' has no entry in [labels]")

    def run_flag(it) -> str:
        return f"{p}_fi_{it['id']}"

    def strip_flag(it) -> str:
        return f"{p}_fi_{it['id']}_stripped"

    def laid_flag(it) -> str:
        return f"{p}_fi_{it['id']}_laid_up"

    def held(it) -> str:
        return f"{it['state']} = {{ is_controlled_by = ROOT }}"

    def running(it) -> str:
        return f"{it['state']} = {{ is_controlled_by = ROOT has_state_flag = {run_flag(it)} }}"

    # ------------------------------------------------------------- triggers ----
    trig = ["# Generated by tools/installations.py from data/installations.toml. Do not edit.\n",
            f"{p}_fi_holds_any = {{\n\tOR = {{\n" + "".join(f"\t\t{held(it)}\n" for it in items) + "\t}\n}\n",
            f"{p}_fi_runs_any = {{\n\tOR = {{\n" + "".join(f"\t\t{running(it)}\n" for it in items) + "\t}\n}\n"]
    for it in items:
        trig.append(f"{p}_fi_running_{it['id']} = {{ {running(it)} }}\n")
    c.emit(f"common/scripted_triggers/{p}_installations.txt", "\n".join(trig))

    # ------------------------------------------------------------- effects ----
    var = {m: f"{p}_fi_m_{m}" for m in keys}
    upd = [f"{p}_fi_update = {{", f"\tset_variable = {{ var = {p}_fi_running value = 0 }}"]
    upd += [f"\tset_variable = {{ var = {v} value = 0 }}" for v in var.values()]
    for it in items:
        adds = " ".join(f"add_to_variable = {{ var = {var[m]} value = {v} }}" for m, v in mods(it).items())
        upd.append(f"\tif = {{ limit = {{ {running(it)} }} add_to_variable = {{ var = {p}_fi_running value = 1 }} {adds} }}")
    upd += ["\tif = {", f"\t\tlimit = {{ check_variable = {{ {p}_fi_running > 0 }} }}",
            f"\t\tif = {{ limit = {{ NOT = {{ has_dynamic_modifier = {{ modifier = {p}_installations_modifier }} }} }} "
            f"add_dynamic_modifier = {{ modifier = {p}_installations_modifier }} }}",
            "\t\tforce_update_dynamic_modifier = yes",
            "\t}", "\telse_if = {",
            f"\t\tlimit = {{ has_dynamic_modifier = {{ modifier = {p}_installations_modifier }} }}",
            f"\t\tremove_dynamic_modifier = {{ modifier = {p}_installations_modifier }}", "\t}", "}\n"]
    eff = ["# Generated by tools/installations.py from data/installations.toml. Do not edit.\n", "\n".join(upd)]
    for it in items:
        # Opening is refused (silently) for a stripped installation or one ROOT does not control.
        eff.append(f"{p}_fi_open_{it['id']} = {{\n\tif = {{\n\t\tlimit = {{ {held(it)} {it['state']} = {{ NOT = {{ has_state_flag = {strip_flag(it)} }} }} }}\n"
                   f"\t\t{it['state']} = {{ set_state_flag = {run_flag(it)} }}\n"
                   f'\t\tlog = "DSA-LOG [GetDateText] installation reopened: {it["id"]} by [ROOT.GetTag]"\n'
                   f"\t\t{p}_fi_update = yes\n\t}}\n}}\n")
        eff.append(f"{p}_fi_close_{it['id']} = {{\n\tif = {{\n\t\tlimit = {{ {running(it)} }}\n"
                   f"\t\t{it['state']} = {{ clr_state_flag = {run_flag(it)} }}\n"
                   f'\t\tlog = "DSA-LOG [GetDateText] installation laid up: {it["id"]} by [ROOT.GetTag]"\n'
                   f"\t\t{p}_fi_update = yes\n\t}}\n}}\n")
    eff.append(f"{p}_fi_seize = {{\n" + "".join(
        f"\tif = {{ limit = {{ {held(it)} {it['state']} = {{ NOT = {{ has_state_flag = {strip_flag(it)} }} NOT = {{ has_state_flag = {run_flag(it)} }} }} }} "
        f"{p}_fi_open_{it['id']} = yes }}\n" for it in items) + "}\n")
    text = "\n".join(eff)
    c.emit(f"common/scripted_effects/{p}_installations.txt", text)
    c.check_script(text, "tools/installations.py effects")

    # ------------------------------------------------------------- dynamic modifier ----
    c.emit(f"common/dynamic_modifiers/{p}_installations.txt",
           f"{p}_installations_modifier = {{\n\ticon = GFX_idea_generic_improved_industries\n"
           + "".join(f"\t{m} = {var[m]}\n" for m in keys) + "}\n")
    c.loc += [f' {p}_installations_modifier: "Federal Installations"',
              f' {p}_installations_modifier_desc: "[?{p}_fi_running|0] inherited federal installations running: their upkeep and what they give."']

    # ------------------------------------------------------------- on_actions ----
    c.emit(f"common/on_actions/{p}_installations.txt",
           "on_actions = {\n\ton_monthly = {\n\t\teffect = {\n"
           f"\t\t\tif = {{ limit = {{ OR = {{ has_dynamic_modifier = {{ modifier = {p}_installations_modifier }} {p}_fi_runs_any = yes }} }} "
           f"{p}_fi_update = yes }}\n\t\t}}\n\t}}\n}}\n")

    # ------------------------------------------------------------- decisions ----
    cat = f"{p}_installations_category"
    c.emit(f"common/decisions/categories/{p}_installations.txt",
           f"{cat} = {{\n\ticon = GFX_decision_category_generic_industry\n\tvisible = {{ {p}_fi_holds_any = yes }}\n}}\n")
    c.loc += [f' {cat}: "Federal Installations"',
              f' {cat}_desc: "The Union left its yards, arsenals and posts where they stood, with caretaker crews at the gates. '
              f'Reopen them and pay for them, lay them up again, or strip them of their stores for good. A running installation '
              f'passes to whoever takes its state. Running now: [?{p}_fi_running|0]."']
    dec = [f"{cat} = {{"]
    for it in items:
        k = kinds[it["kind"]]
        iid, sid = it["id"], it["state"]
        mid = "the " + it["name"][4:] if it["name"].startswith("The ") else it["name"]   # in the middle of a title
        up = ", ".join(fmt(m, v, labels) for m, v in k.get("upkeep", {}).items())
        gv = ", ".join(fmt(m, v, labels) for m, v in it.get("gives", k.get("gives", {})).items())
        tip_open = f"{p}_tt_fi_open_{iid}"
        tip_close = f"{p}_tt_fi_close_{iid}"
        tip_strip = f"{p}_tt_fi_strip_{iid}"
        c.loc += [f' {tip_open}: "§Y{it["name"]}§! reopens. While it runs, upkeep: {up}. It gives: {gv}."',
                  f' {tip_close}: "§Y{it["name"]}§! goes back to a caretaker crew: no upkeep, and nothing from it. It cannot be reopened by us for {s["lay_up_days"]} days."',
                  f' {tip_strip}: "§Y{it["name"]}§! is stripped for good and can never be reopened. {k["strip_tip"]}"']
        stripped = f"{sid} = {{ has_state_flag = {strip_flag(it)} }}"
        is_run = f"{sid} = {{ has_state_flag = {run_flag(it)} }}"
        dec += [
            f"\t{p}_fi_reopen_{iid} = {{", "\t\ticon = generic_industry",
            f"\t\tvisible = {{ {held(it)} NOT = {{ {is_run} }} NOT = {{ {stripped} }} }}",
            f"\t\tavailable = {{ NOT = {{ has_country_flag = {laid_flag(it)} }} }}",
            f"\t\tcost = {k['reopen']}", "\t\tfire_only_once = no",
            "\t\tcomplete_effect = {", f"\t\t\tcustom_effect_tooltip = {tip_open}",
            f"\t\t\thidden_effect = {{ {p}_fi_open_{iid} = yes }}", "\t\t}",
            "\t\tai_will_do = {", f"\t\t\tbase = {k.get('ai', 8)}",
            "\t\t\tmodifier = { factor = 2 has_war = yes }",
            "\t\t\tmodifier = { factor = 2 threat > 0.3 }",
            "\t\t\tmodifier = { factor = 0.2 has_political_power < 100 }",
            "\t\t\tmodifier = { factor = 0.3 has_stability < 0.4 }", "\t\t}", "\t}",
            f"\t{p}_fi_lay_up_{iid} = {{", "\t\ticon = generic_break_treaty",
            f"\t\tvisible = {{ {held(it)} {is_run} }}",
            "\t\tcost = 0", "\t\tfire_only_once = no",
            "\t\tcomplete_effect = {", f"\t\t\tcustom_effect_tooltip = {tip_close}",
            f"\t\t\thidden_effect = {{ set_country_flag = {{ flag = {laid_flag(it)} value = 1 days = {s['lay_up_days']} }} {p}_fi_close_{iid} = yes }}",
            "\t\t}",
            "\t\tai_will_do = {", "\t\t\tbase = 0",
            "\t\t\tmodifier = { add = 5 has_political_power < 0 }",
            "\t\t\tmodifier = { factor = 0 has_war = yes }", "\t\t}", "\t}",
            f"\t{p}_fi_strip_{iid} = {{", "\t\ticon = generic_prepare_civil_war",
            f"\t\tvisible = {{ {held(it)} NOT = {{ {stripped} }} }}",
            "\t\tcost = 25", "\t\tfire_only_once = no",
            "\t\tcomplete_effect = {", f"\t\t\tcustom_effect_tooltip = {tip_strip}",
            f"\t\t\thidden_effect = {{ {sid} = {{ set_state_flag = {strip_flag(it)} clr_state_flag = {run_flag(it)} }} "
            f'log = "DSA-LOG [GetDateText] installation stripped: {iid} by [ROOT.GetTag]" {p}_fi_update = yes }}',
            k["strip"], "\t\t}",
            # The AI strips what it cannot use when the war comes to it, and what it took from someone else.
            "\t\tai_will_do = {", "\t\t\tbase = 0",
            f"\t\t\tmodifier = {{ add = 3 has_war = yes NOT = {{ {is_run} }} }}",
            f"\t\t\tmodifier = {{ add = 3 {sid} = {{ NOT = {{ is_core_of = ROOT }} }} }}", "\t\t}", "\t}"]
        c.loc += [f' {p}_fi_reopen_{iid}: "Reopen {mid}"',
                  f' {p}_fi_reopen_{iid}_desc: "{it["desc"]} {k["name"]}, on care and maintenance."',
                  f' {p}_fi_lay_up_{iid}: "Lay Up {mid}"',
                  f' {p}_fi_lay_up_{iid}_desc: "{it["desc"]} Send the workforce home and keep a caretaker crew at the gates."',
                  f' {p}_fi_strip_{iid}: "Strip {mid}"',
                  f' {p}_fi_strip_{iid}_desc: "{it["desc"]} Take what can be carried and sell what cannot. There will be no reopening it."']
    dec.append("}")
    text = "\n".join(dec)
    c.emit(f"common/decisions/{p}_installations.txt", text + "\n")
    c.check_script(text, "tools/installations.py decisions")
    c.loc.append(f' {p}_tt_fi_seize: "Every federal installation we hold that is idle and not stripped §Greopens§! at no cost in political power; '
                 f'each then costs its upkeep while it runs (see §YFederal Installations§! in the decisions)."')
