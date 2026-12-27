"""Movements that ask for rights, not for the government, generated from data/rights.toml (docs/design/movements.md,
"Rights and self-government").

While its demand is unmet such a movement grows slowly, and once strong enough it puts the demand to the state. A grant
settles it for good and brings a lasting gain; a refusal costs stability and sends people away for a year (the stability is in
the refused spirit; it was lost for good until run 1.1a), and the demand returns; suppression weakens the movement and costs the state more than either (docs/lore.md, portrayal rules).

Writes events/dsa_rights.txt and common/on_actions/dsa_rights.txt.
"""
from __future__ import annotations

import tomllib

from common import DATA

IDEOLOGIES = ["democratic", "neutrality", "fascism", "communism"]


def build(c) -> None:
    with open(DATA / "rights.toml", "rb") as fh:
        data = tomllib.load(fh)
    with open(DATA / "movements.toml", "rb") as fh:
        mv = tomllib.load(fh)
    known, strength = mv["movements"], mv["strength"]
    focuses = set()      # read here, as the trees are built after this runs
    for path in (DATA / "focus").glob("*.toml"):
        with open(path, "rb") as fh:
            focuses |= {f["id"] for f in tomllib.load(fh).get("focus", [])}
    s, p = data["settings"], c.prefix
    ns = f"{p}_rights"
    c.rights = {}        # movement -> when its demand stands and what moves it, for the panel (tools/movement_panel.py)
    ev, monthly, n = [f"add_namespace = {ns}\n"], [], 0
    for mid, m in data["movements"].items():
        where = f"data/rights.toml: {mid}"
        if mid not in known:
            c.errors.append(f"{where}: unknown movement")
            continue
        for idea in [m["refused"], m["suppressed"]] + [i for d in m["demand"] for i in [d["settled"], *d["removes"]]]:
            if idea not in c.known_ideas:
                c.errors.append(f"{where}: unknown spirit {idea}")
        v = f"{p}_mv_{mid}"
        pending = f"{p}_rights_{mid}_answered"      # set while an answer still holds, so the demand is not repeated
        if known[mid].get("kind") != "rights":
            c.errors.append(f"{where}: needs kind = \"rights\" in data/movements.toml")
        c.rights[mid] = {"open": [], "pending": pending, "demand_at": m["demand_at"], "suppress": s["suppress_amount"],
                         **{k: s[k] for k in ("growth", "growth_from", "growth_cap")}}
        # Every state where it is strong enough to grow must have something to ask for.
        covered = {t for d in m["demand"] for t in d["states"]} if all(d["states"] != "others" for d in m["demand"]) else None
        for t, values in strength.items():
            if covered is not None and values.get(mid, 0) >= s["growth_from"] and t not in covered:
                c.errors.append(f"{where}: {t} has a strength of {values[mid]} and no demand")
        named = [t for d in m["demand"] if d["states"] != "others" for t in d["states"]]
        for d in m["demand"]:
            n += 1
            eid = f"{ns}.{n}"
            if not d.get("sources"):
                c.errors.append(f"{where}: demand '{d['title']}' has no sources")
            tags = named if d["states"] == "others" else d["states"]
            for t in tags:
                if t not in c.nations:
                    c.errors.append(f"{where}: {t} is not a generated nation")
            listed = "OR = { " + " ".join(f"tag = {t}" for t in tags) + " }"
            here = (f"NOT = {{ {listed} }}" if d["states"] == "others" else listed) + f" NOT = {{ has_idea = {d['settled']} }}"
            for fid in d.get("settled_by", []):      # a focus that already did what is asked
                if fid not in focuses:
                    c.errors.append(f"{where}: unknown focus {fid}")
                here += f" NOT = {{ has_completed_focus = {fid} }}"
            c.rights[mid]["open"].append(here)
            keep = f"clamp_variable = {{ var = {v} min = 0 max = 100 }} {p}_movements_update_drift = yes"
            monthly += [f"\t\t\t\tif = {{ limit = {{ {here} }}",
                        f"\t\t\t\t\tif = {{ limit = {{ check_variable = {{ {v} > {s['growth_from'] - 1} }} check_variable = {{ {v} < {s['growth_cap']} }} }} "
                        f"add_to_variable = {{ var = {v} value = {s['growth']} }} }}",
                        f"\t\t\t\t\tif = {{ limit = {{ check_variable = {{ {v} > {m['demand_at'] - 1} }} NOT = {{ has_country_flag = {pending} }} }} "
                        f"random = {{ chance = {s['chance']} country_event = {{ id = {eid} }} }} }}", "\t\t\t\t}"]

            def chance(k: int) -> str:
                return "ai_chance = { base = 0 " + " ".join(
                    f"modifier = {{ add = {d['ai'][i][k]} has_government = {i} }}" for i in IDEOLOGIES) + " }"

            def log(what: str) -> str:
                return f'log = "DSA-LOG [GetDateText] rights {mid} {what} in [ROOT.GetTag]"'

            removes = [f"\t\tif = {{ limit = {{ has_idea = {i} }} remove_ideas = {i} }}" for i in d["removes"]]
            ev.append("\n".join([
                "country_event = {", f"\tid = {eid}", f"\ttitle = {eid}.t", f"\tdesc = {eid}.d",
                f"\tpicture = {m['picture']}", "\tis_triggered_only = yes",
                f"\timmediate = {{ set_country_flag = {{ flag = {pending} value = 1 days = {s['refuse_days']} }} }}",
                "\toption = {", f"\t\tname = {eid}.a", f"\t\t{chance(0)}", f"\t\t{log('granted')}",
                "\t\tadd_political_power = -50",
                *(["\t\tadd_popularity = { ideology = democratic popularity = 0.03 }"] if known[mid]["ideology"] == "democratic" else []),
                f"\t\tadd_ideas = {d['settled']}", *removes, "\t}",
                "\toption = {", f"\t\tname = {eid}.b", f"\t\t{chance(1)}", f"\t\t{log('refused')}",
                f"\t\tadd_timed_idea = {{ idea = {m['refused']} days = 365 }}",
                f"\t\tadd_to_variable = {{ var = {v} value = {s['refuse_growth']} }}", f"\t\t{keep}", "\t}",
                "\toption = {", f"\t\tname = {eid}.c", "\t\ttrigger = { NOT = { has_government = communism } }",
                f"\t\t{chance(2)}", f"\t\t{log('suppressed')}",
                "\t\tadd_stability = -0.08", f"\t\tadd_timed_idea = {{ idea = {m['suppressed']} days = {s['suppress_days']} }}",
                f"\t\tset_country_flag = {{ flag = {pending} value = 1 days = {s['suppress_days']} }}",
                f"\t\tsubtract_from_variable = {{ var = {v} value = {s['suppress_amount']} }}", f"\t\t{keep}", "\t}", "}\n"]))
            c.loc += [f' {eid}.t: "{d["title"]}"', f' {eid}.d: "{d["desc"]}"', f' {eid}.a: "{d["grant"]}"',
                      f' {eid}.b: "{d["refuse"]}"', f' {eid}.c: "{d["suppress"]}"']
            c.known_events.add(eid)
    c.emit(f"events/{ns}.txt", "\n".join(ev))
    c.check_script("\n".join(ev), "tools/rights.py events")
    text = "\n".join(monthly)
    c.check_script(text, "tools/rights.py monthly")
    c.emit(f"common/on_actions/{ns}.txt",
           "on_actions = {\n\ton_monthly = {\n\t\teffect = {\n"
           f"\t\t\tif = {{ limit = {{ {p}_is_state_nation = yes }}\n{text}\n\t\t\t}}\n\t\t}}\n\t}}\n}}\n")
