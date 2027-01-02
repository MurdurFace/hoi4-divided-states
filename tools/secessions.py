"""Secession movements (docs/design/movements.md, "Secession movements (0.9)"), from data/movements.toml (the movements,
kind = "secession") and data/secessions.toml (the rules and the nations they create).

A secession movement has a strength (dsa_mv_<id>, 0 to 100) only in its host states. Each month, while the host owns
the movement's region, the strength moves with the host's troubles (the slump, low stability, war, rule by the Guard,
a lost dispute) and the movement's own grievances. From earliest_demand, at demand_threshold or more, it may demand
secession (event dsa_secession.<n*10 + h> for the n-th movement and its h-th host). The host, a human player always
deciding, grants home rule, lets the region go (it becomes the new nation, or joins it if it already exists), or
refuses; refusing at rising_at or more makes the region rise, released at war with the host.

A movement with a `cause` for a host sleeps there until the trigger is first met (flag dsa_sec_<id>_awake). A new nation
with its own data/focus/<TAG>.toml gets that tree, and the spirits that start for it, in its setup effect
(docs/design/breakaways_1_7.md).

Writes, through the content builder:
  common/scripted_effects/dsa_secessions_effects.txt   the monthly update, release, rising and setup effects
  common/on_actions/dsa_secessions.txt                 on_monthly for the host states
  common/decisions/dsa_secessions.txt                  concessions, crackdowns, settlements and reclaiming (in the
                                                       Movements category)
  common/dynamic_modifiers/dsa_secessions.txt          the region's Home Rule modifier
  common/opinion_modifiers/dsa_secessions.txt          the opinion of an old capital that recognises the breakaway
  events/dsa_secession.txt
  the new nations: common/country_tags/dsa_secessions.txt, common/countries/dsa_<Name>.txt, history/countries,
  history/units (militia for a release and a rising), gfx/flags (drawn from the design), common/names
Flags: dsa_sec_<id>_pending, _home_rule (cooldown), _home_rule_granted, _conceded, _lost, _lost_recent, _rising,
_rising_young (country, on the host); dsa_sec_<id>_settled (country, after a settlement decision).
"""
from __future__ import annotations

import re
import struct
import tomllib

from common import DATA, IDEOLOGIES, VANILLA_TAGS, load_table, ordinal, unit_name

ELECTIONS = {"democratic": "yes", "neutrality": "no", "fascism": "no", "communism": "no"}
EMERGENCY = ("dsa_martial_law_spirit", "dsa_rule_by_decree_spirit", "dsa_suspended_constitution_spirit",
             "dsa_government_by_coup_spirit")
LOST = ("dsa_dispute_lost_spirit", "dsa_water_rights_lost_spirit")
FLAG_SIZES = {"": (82, 52), "medium/": (41, 26), "small/": (10, 7)}


COUNCIL = "gfx/leaders/ARG/portrait_south_america_generic_leader_1.dds"
CIVILIAN = "gfx/leaders/USA/Portrait_USA_Generic_2.dds"


def tga(width: int, height: int, pixel) -> bytes:
    """Uncompressed 32-bit TGA, the format the game expects for flags (as tools/generate.py writes them)."""
    header = struct.pack("<BBBHHBHHHHBB", 0, 0, 2, 0, 0, 0, 0, 0, width, height, 32, 8)
    rows = bytearray()
    for y in range(height - 1, -1, -1):
        for x in range(width):
            r, g, b = pixel(x / width, y / height)
            rows += bytes((b, g, r, 255))
    return header + bytes(rows)


def flag_pixel(spec: dict, aspect: float):
    """A flag drawn from its design: a field, optional stripes, optional central disc."""
    field = tuple(spec["field"])
    bands = spec.get("bands", {})
    disc = spec.get("disc")

    def pixel(u: float, v: float):
        colour = field
        if "horizontal" in bands:
            rows = bands["horizontal"]
            colour = tuple(rows[min(int(v * len(rows)), len(rows) - 1)])
        elif "vertical" in bands:
            cols = bands["vertical"]
            colour = tuple(cols[min(int(u * len(cols)), len(cols) - 1)])
        if disc and ((u - 0.5) * aspect) ** 2 + (v - 0.5) ** 2 < 0.2 ** 2:
            colour = tuple(disc)
        return colour
    return pixel


def name_list_body(game, source_tag: str) -> str:
    """The body of a base game country's name list, as in tools/generate.py."""
    text = (game / "common" / "names" / "00_names.txt").read_text(encoding="utf-8-sig", errors="replace")
    m = re.search(rf"^{source_tag}\s*=\s*\{{", text, re.M)
    depth, i = 1, m.end()
    while depth and i < len(text):
        depth += text[i] == "{"
        depth -= text[i] == "}"
        i += 1
    return text[m.end():i - 1]


def load() -> dict[str, dict]:
    """The nations a secession can create, as tools/content.py sees a country: the regions it may have, the ruling party it
    starts with. One of them may have its own focus tree, spirits and characters (docs/design/breakaways_1_7.md)."""
    with open(DATA / "secessions.toml", "rb") as fh:
        nations = tomllib.load(fh)["nations"]
    with open(DATA / "movements.toml", "rb") as fh:
        movements = tomllib.load(fh)["movements"]
    out = {}
    for tag, n in nations.items():
        m = movements[n["movement"]]
        others = [i for i in IDEOLOGIES if i != m["ideology"]]
        out[tag] = {"states": list(m["regions"].values()), "ruling_party": m["ideology"],
                    "popularities": {m["ideology"]: 55, **dict(zip(others, (25, 12, 8)))}}
    return out


TAKES_THE = ("Upper Peninsula", "Inland Empire", "Iron Range")


def in_sentence(region: str) -> str:
    """The region's map name as it reads inside a sentence: "the Upper Peninsula", "the Far North"."""
    if region.startswith("The "):
        return "the " + region[4:]
    return f"the {region}" if region.startswith(TAKES_THE) else region


def build(c) -> None:
    """Checks the nations and hosts, writes the movements' monthly change, the demand and the release, then the new nations
    themselves: definition, history, units, flag, tag and names."""
    path = DATA / "secessions.toml"
    if not path.exists():
        return
    with open(path, "rb") as fh:
        data = tomllib.load(fh)
    with open(DATA / "movements.toml", "rb") as fh:
        all_movements = tomllib.load(fh)["movements"]
    from splits import load_splits
    s, nations = data["settings"], data["nations"]
    movements = {mid: m for mid, m in all_movements.items() if m.get("kind") == "secession"}
    p = c.prefix
    ns = f"{p}_secession"
    table = load_table()
    defaults = table["defaults"]
    vanilla = set(VANILLA_TAGS.read_text(encoding="utf-8").split()) if VANILLA_TAGS.exists() else set()
    parts = {part["id"]: part for sp in load_splits()["split"] for part in sp["part"]}
    owner = {sid: tag for tag, n in c.nations.items() for sid in n["states"]}

    def var(mid: str) -> str:
        return f"{p}_mv_{mid}"

    def flag(mid: str, what: str) -> str:
        return f"{p}_sec_{mid}_{what}"

    def log(text: str) -> str:
        return f'log = "DSA-LOG [GetDateText] secession {text}"'

    def clamp(mid: str) -> str:
        return f"clamp_variable = {{ var = {var(mid)} min = 0 max = 100 }}"

    def region_name(sid: int) -> str:
        return parts.get(sid, {}).get("name", f"state {sid}")

    # --------------------------------------------------------------- checks ----
    by_movement = {}
    for tag, n in nations.items():
        where = f"data/secessions.toml: {tag}"
        if not re.fullmatch(r"[A-Z][A-Z0-9]{2}", tag):
            c.errors.append(f"{where}: tags are three capitals or digits")
        if tag in vanilla:
            c.errors.append(f"{where}: {tag} is a base game tag")
        if tag in c.nations:
            c.errors.append(f"{where}: {tag} is already a nation in data/nations.toml")
        mid = n.get("movement")
        if mid not in movements:
            c.errors.append(f"{where}: movement {mid} is not a secession movement in data/movements.toml")
            continue
        if movements[mid].get("release") != tag:
            c.errors.append(f"{where}: movement {mid} releases {movements[mid].get('release')}, not {tag}")
        by_movement[mid] = tag
        for ideo in IDEOLOGIES:
            if ideo not in n.get("names", {}):
                c.errors.append(f"{where}: names needs {ideo}")
        if not n.get("flag_source"):
            c.errors.append(f"{where}: no flag_source")
        for host, h in n.get("hosts", {}).items():
            if host not in movements[mid].get("regions", {}):
                c.errors.append(f"{where}: host {host} is not one of {mid}'s regions")
            if h.get("capital") != movements[mid].get("regions", {}).get(host):
                c.errors.append(f"{where}: host {host}'s capital must be its region")
            if not h.get("source"):
                c.errors.append(f"{where}: host {host}'s leader has no source (docs/standards.md section 8)")
        for cid in n.get("retire", []):
            if cid not in c.known_characters:
                c.errors.append(f"{where}: retire names {cid}, which is not a character in data/characters")
        for cl in n.get("claim", []):
            if cl["state"] not in owner:
                c.errors.append(f"{where}: claim on state {cl['state']}, which no nation owns at start")
            if not cl.get("source"):
                c.errors.append(f"{where}: claim on {cl['state']} has no source")
    for mid, m in movements.items():
        where = f"data/movements.toml: {mid}"
        if mid not in by_movement:
            c.errors.append(f"{where}: no nation in data/secessions.toml releases it")
            continue
        tag = by_movement[mid]
        for host, sid in m.get("regions", {}).items():
            if owner.get(sid) != host:
                c.errors.append(f"{where}: region {sid} is not {host}'s at start (owner {owner.get(sid)})")
            for r in m.get("also", {}).get(host, []):
                if owner.get(r) != host:
                    c.errors.append(f"{where}: {r} (also) is not {host}'s at start")
            if host not in nations[tag].get("hosts", {}):
                c.errors.append(f"data/secessions.toml: {tag} has no entry for host {host}")
        for g in m.get("grievance", []):
            if g.get("host") and g["host"] not in m["regions"]:
                c.errors.append(f"{where}: grievance for {g['host']}, which is not a host")
            c.check_script(g["trigger"], f"{where} grievance")
        for host, cause in m.get("cause", {}).items():
            if host not in m["regions"]:
                c.errors.append(f"{where}: cause for {host}, which is not a host")
            c.check_script(cause["trigger"], f"{where} cause")
    if c.errors:
        return

    hosts = sorted({h for m in movements.values() for h in m["regions"]})
    order = list(movements)   # event numbers follow this order

    def event_id(mid: str, host: str) -> str:
        n = order.index(mid) + 1
        h = list(movements[mid]["regions"]).index(host) + 1
        return f"{ns}.{n * 10 + h}"

    # ------------------------------------------------------------ effects ----
    eff = ["# Generated by tools/secessions.py from data/movements.toml and data/secessions.toml. Do not edit.\n"]
    slump = f"OR = {{ has_idea = {p}_great_collapse_spirit has_idea = {p}_collapse_easing_spirit }}"
    rule = "OR = { " + " ".join(f"has_idea = {i}" for i in EMERGENCY) + " }"
    lost = "OR = { " + " ".join(f"has_idea = {i}" for i in LOST) + " }"
    earliest = s["earliest_demand"].split(".")
    y, mo, d = (int(x) for x in earliest)
    before = f"{y - 1}.12.31" if (mo, d) == (1, 1) else f"{y}.{mo}.{d - 1}"

    monthly = [f"{p}_secessions_monthly = {{"]
    for mid, m in movements.items():
        tag, v = by_movement[mid], var(mid)
        for host, sid in m["regions"].items():
            body = []
            if m.get("protest"):
                body += [f"if = {{ limit = {{ {slump} }} add_to_variable = {{ var = {v} value = {s['slump_growth']} }} }}",
                         f"else = {{ subtract_from_variable = {{ var = {v} value = {s['recovery_fade']} }} }}"]
            body += [f"if = {{ limit = {{ has_stability < {s['neglect_below']} }} add_to_variable = {{ var = {v} value = {s['neglect']} }} }}",
                     f"if = {{ limit = {{ has_war = yes }} add_to_variable = {{ var = {v} value = {s['war']} }} }}",
                     f"if = {{ limit = {{ {rule} }} add_to_variable = {{ var = {v} value = {s['guard_rule']} }} }}",
                     f"if = {{ limit = {{ {lost} }} add_to_variable = {{ var = {v} value = {s['lost_dispute']} }} }}"]
            for k, g in enumerate(m.get("grievance", [])):
                if g.get("host", host) != host:
                    continue
                op = "add_to_variable" if g["amount"] > 0 else "subtract_from_variable"
                change = f"{op} = {{ var = {v} value = {abs(g['amount'])} }}"
                if g.get("once"):
                    once = flag(mid, f"grievance_{k}")
                    body.append(f"if = {{ limit = {{ {g['trigger']} NOT = {{ has_country_flag = {once} }} }} {change} "
                                f"set_country_flag = {once} }}")
                else:
                    body.append(f"if = {{ limit = {{ {g['trigger']} }} {change} }}")
            body += [clamp(mid),
                     f"if = {{ limit = {{ date > {before} check_variable = {{ {v} > {s['demand_threshold'] - 1} }} "
                     f"NOT = {{ has_country_flag = {flag(mid, 'home_rule')} }} NOT = {{ has_country_flag = {flag(mid, 'pending')} }} }} "
                     f"random = {{ chance = {s['demand_chance']} country_event = {{ id = {event_id(mid, host)} }} }} }}"]
            cause = m.get("cause", {}).get(host)
            if cause:   # nothing on record in the 1930s: the movement sleeps until something in play wakes it
                awake = flag(mid, "awake")
                tell = f"country_event = {{ id = {cause['event']} days = 2 }} " if cause.get("event") else ""
                body = [f"if = {{ limit = {{ NOT = {{ has_country_flag = {awake} }} {' '.join(cause['trigger'].split())} }} set_country_flag = {awake} "
                        f"add_to_variable = {{ var = {v} value = {cause['strength']} }} {tell}{log(f'{mid} wakes in {host}')} }}",
                        f"else_if = {{ limit = {{ has_country_flag = {awake} }}", *[f"\t{line}" for line in body], "}"]
            rising = [
                f"if = {{ limit = {{ has_country_flag = {flag(mid, 'rising')} }}",
                f"\tif = {{ limit = {{ OR = {{ NOT = {{ country_exists = {tag} }} owns_state = {sid} }} }}",
                f"\t\tclr_country_flag = {flag(mid, 'rising')} set_variable = {{ var = {v} value = 10 }} {log(f'{mid} rising ends, {host} holds the region')}",
                "\t}",
                f"\telse_if = {{ limit = {{ has_war_with = {tag} {tag} = {{ has_capitulated = yes }} }}",
                f"\t\tannex_country = {{ target = {tag} transfer_troops = no }}",
                f"\t\tclr_country_flag = {flag(mid, 'rising')} set_variable = {{ var = {v} value = 10 }} {log(f'{mid} rising crushed by {host}')}",
                "\t}",
                f"\telse_if = {{ limit = {{ NOT = {{ has_war_with = {tag} }} }}",
                f"\t\tclr_country_flag = {flag(mid, 'rising')} {log(f'{mid} rising holds against {host} (peace)')}",
                "\t}",
                f"\telse_if = {{ limit = {{ NOT = {{ has_country_flag = {flag(mid, 'rising_young')} }} {sid} = {{ is_controlled_by = {tag} }} }}",
                f"\t\twhite_peace = {{ tag = {tag} }}",
                f"\t\tclr_country_flag = {flag(mid, 'rising')} {log(f'{mid} rising holds against {host} (white peace)')}",
                "\t}",
                "}"]
            monthly += [f"\tif = {{", f"\t\tlimit = {{ tag = {host} }}",
                        f"\t\tif = {{ limit = {{ owns_state = {sid} NOT = {{ has_country_flag = {flag(mid, 'rising')} }} }}"]
            monthly += [f"\t\t\t{line}" for line in body]
            monthly += ["\t\t}"] + [f"\t\t{line}" for line in rising] + ["\t}"]
    monthly.append("}\n")
    eff.append("\n".join(monthly))

    loc = c.loc
    for mid, m in movements.items():
        tag, n = by_movement[mid], nations[by_movement[mid]]
        v = var(mid)
        ideo = m["ideology"]
        # Claims the new nation gains on release or on a region joining it.
        claims = []
        for cl in n.get("claim", []):
            need = " ".join(f"owns_state = {r}" for r in cl.get("requires", []))
            claims.append(f"\tif = {{ limit = {{ {need or 'always = yes'} NOT = {{ owns_state = {cl['state']} }} }} "
                          f"{cl['state']} = {{ add_claim_by = {tag} }} }}")
        eff.append(f"{p}_sec_{mid}_claims = {{\n" + "\n".join(claims) + ("\n" if claims else "") + "}\n")
        others = [i for i in IDEOLOGIES if i != ideo]
        pops = f"{ideo} = 55 " + " ".join(f"{i} = {x}" for i, x in zip(others, (25, 12, 8)))
        retire = " ".join(f"if = {{ limit = {{ has_character = {cid} }} retire_character = {cid} set_country_flag = {cid}_arrived }}" for cid in n.get("retire", []))
        for host, sid in m["regions"].items():
            h = n["hosts"][host]
            setup = [f"{p}_sec_{mid}_setup_{host} = {{",
                     f"\tset_capital = {{ state = {h['capital']} }}",
                     f"\tset_politics = {{ ruling_party = {ideo} elections_allowed = {ELECTIONS[ideo]} }}",
                     f"\tset_popularities = {{ {pops} }}",
                     # The base game's generic American portrait: without a picture the game logs an error for every
                     # new nation (first seen when the Iron Range left Minnesota in the third 0.9 run).
                     # Not Portrait_USA_Generic_1, which wears a hammer and sickle: a man whose face cannot be seen stands for a council.
                     f'\tcreate_country_leader = {{ name = "{h["leader"]}" desc = "" picture = "{h.get("picture") or (COUNCIL if h["leader"].startswith("The ") else CIVILIAN)}" '
                     f'ideology = {h["ideology"]} traits = {{ }} }}',
                     f"\tadd_timed_idea = {{ idea = {p}_newly_independent_spirit days = {s['newly_independent_days']} }}",
                     *[f"\tadd_ideas = {i}" for i in c.start_ideas.get(tag, [])],
                     # The game chooses a tree when a country first appears; said again here so that it cannot keep the generic one.
                     # Regions without a factory could not build one. The flag keeps a nation that comes back from getting a second.
                     *([f"\tif = {{ limit = {{ NOT = {{ has_country_flag = {p}_sec_first_factory }} }} set_country_flag = {p}_sec_first_factory "
                        "add_offsite_building = { type = industrial_complex level = 1 } }"] if n.get("first_factory") else []),
                     *([f"\tload_focus_tree = {p}_{tag.lower()}_tree"] if (DATA / "focus" / f"{tag}.toml").exists() else []),
                     "}\n"]
            eff.append("\n".join(setup))
            # A human host may play on as a new nation that has a tree of its own.
            offer = (f"if = {{ limit = {{ is_ai = no NOT = {{ country_exists = {tag} }} }} country_event = {{ id = {ns}.{900 + order.index(mid) + 1} days = 1 }} }}"
                     if (DATA / "focus" / f"{tag}.toml").exists() else "")
            # Release or join, shared by letting go and by a rising.
            # Regions that go with it (`also`), if the host still has them.
            more = [f"if = {{ limit = {{ owns_state = {r} }} {r} = {{ add_core_of = {tag} }} {tag} = {{ transfer_state = {r} }} }}"
                    for r in m.get("also", {}).get(host, [])]
            core = [f"if = {{ limit = {{ country_exists = {tag} }} {tag} = {{ transfer_state = {sid} }} {sid} = {{ add_core_of = {tag} }} }}",
                    f"else = {{ {sid} = {{ add_core_of = {tag} }} release = {tag} {tag} = {{ {p}_sec_{mid}_setup_{host} = yes }} }}",
                    *more,
                    f"{tag} = {{ {p}_sec_{mid}_claims = yes }}",
                    f"set_variable = {{ var = {v} value = 0 }}",
                    f"set_country_flag = {flag(mid, 'lost')}",
                    f"set_country_flag = {{ flag = {flag(mid, 'lost_recent')} value = 1 days = {s['reclaim_after_days']} }}"]
            eff.append("\n".join([
                f"{p}_sec_{mid}_release_{host} = {{",
                f"\tcustom_effect_tooltip = {p}_sec_tt_release_{mid}_{host}",
                f"\tadd_stability = -{s['let_go_stability']}",
                "\thidden_effect = {",
                f"\t\t{retire}" if retire else "",
                f"\t\tif = {{ limit = {{ NOT = {{ country_exists = {tag} }} }} set_country_flag = {flag(mid, 'released_new')} }}",
                *([f"\t\t{offer}"] if offer else []),
                *[f"\t\t{line}" for line in core],
                f"\t\tif = {{ limit = {{ has_country_flag = {flag(mid, 'released_new')} }} {tag} = {{ load_oob = \"{tag}_{host}\" }} clr_country_flag = {flag(mid, 'released_new')} }}",
                f"\t\t{log(f'{mid} {host} lets {sid} go to {tag}')}",
                "\t}", "}\n"]))
            eff.append("\n".join([
                f"{p}_sec_{mid}_rise_{host} = {{",
                f"\tcustom_effect_tooltip = {p}_sec_tt_rise_{mid}_{host}",
                f"\tadd_stability = -{s['refuse_stability']}",
                "\thidden_effect = {",
                f"\t\t{retire}" if retire else "",
                *([f"\t\t{offer}"] if offer else []),
                *[f"\t\t{line}" for line in core],
                f"\t\t{tag} = {{ load_oob = \"{tag}_{host}_rising\" }}",
                f"\t\tdeclare_war_on = {{ target = {tag} type = annex_everything }}",
                f"\t\tset_country_flag = {flag(mid, 'rising')}",
                f"\t\tset_country_flag = {{ flag = {flag(mid, 'rising_young')} value = 1 days = {s['rising_hold_days']} }}",
                f"\t\t{log(f'{mid} {sid} rises against {host} as {tag}')}",
                "\t}", "}\n"]))
            region = region_name(sid)
            if m.get("also", {}).get(host):
                region = ", ".join([region] + [region_name(r) for r in m["also"][host]])
            the, the_short = f"the {n['names'][ideo]}", n["name"]
            loc += [f' {p}_sec_tt_release_{mid}_{host}: "§Y{region}§! leaves us: it becomes §Y{the}§!, or joins it if '
                    f'{the_short} already exists, with its factories and its people. We keep our claim and may try to take it back."',
                    f' {p}_sec_tt_rise_{mid}_{host}: "§R{region} rises in arms.§! It declares for §Y{the}§! with '
                    f'{s["rising_divisions"]} militia divisions, and we are at war with it. If we crush the rising the region is ours '
                    f'again; if it still holds the region after {s["rising_hold_days"]} days, we make peace and it keeps it."']
    for block in eff[1:]:
        c.check_script(block.split("=", 1)[1], "tools/secessions.py effects")
    c.emit(f"common/scripted_effects/{p}_secessions_effects.txt", "\n".join(eff))

    # ----------------------------------------------------------- on_actions ----
    host_or = "OR = { " + " ".join(f"tag = {h}" for h in hosts) + " }"
    c.emit(f"common/on_actions/{p}_secessions.txt",
           "on_actions = {\n\ton_monthly = {\n\t\teffect = {\n"
           f"\t\t\tif = {{ limit = {{ {host_or} }} {p}_secessions_monthly = yes }}\n"
           "\t\t}\n\t}\n}\n")

    # ------------------------------------------------------ dynamic modifier ----
    hr = f"{p}_home_rule_modifier"
    c.emit(f"common/dynamic_modifiers/{p}_secessions.txt",
           f"{hr} = {{\n\ticon = GFX_idea_generic_political_support\n\tlocal_factories = -0.2\n"
           f"\tlocal_resources_factor = -0.2\n\trecruitable_population_factor = -0.2\n}}\n")
    loc.append(f' {hr}: "Home Rule"')
    recognised = f"{p}_breakaway_recognised"   # given by the old capital that signs (data/events/state_breakaways.toml)
    c.emit(f"common/opinion_modifiers/{p}_secessions.txt",
           f"opinion_modifiers = {{\n\t{recognised} = {{\n\t\tvalue = 30\n\t}}\n}}\n")
    loc.append(f' {recognised}: "Recognized our independence"')

    # ------------------------------------------------------------ decisions ----
    cat = f"{p}_movements_category"
    dec = [f"{cat} = {{"]
    for mid, m in movements.items():
        tag, n, v = by_movement[mid], nations[by_movement[mid]], var(mid)
        regions = m["regions"]
        mine = "OR = { " + " ".join(f"AND = {{ tag = {h} owns_state = {sid} }}" for h, sid in regions.items()) + " }"
        allowed = "OR = { " + " ".join(f"tag = {h}" for h in regions) + " }"
        dec += [f"\t{p}_sec_concede_{mid} = {{",
                "\t\ticon = generic_political_discourse",
                f"\t\tallowed = {{ {allowed} }}",
                f"\t\tvisible = {{ {mine} check_variable = {{ {v} > 14 }} }}",
                f"\t\tcost = {s['concession_cost']}",
                "\t\tfire_only_once = no",
                f"\t\tdays_re_enable = {s['concession_days']}",
                "\t\tcomplete_effect = {",
                f"\t\t\tsubtract_from_variable = {{ var = {v} value = {s['concession_amount']} }} {clamp(mid)}",
                f"\t\t\tset_country_flag = {flag(mid, 'conceded')}",
                f"\t\t\t{log(f'{mid} concessions by [ROOT.GetTag]')}",
                "\t\t}",
                f"\t\tai_will_do = {{ base = 0 modifier = {{ add = 3 check_variable = {{ {v} > {s['ai_concede_at'] - 1} }} }} }}",
                "\t}",
                f"\t{p}_sec_crack_down_{mid} = {{",
                "\t\ticon = generic_police_action",
                f"\t\tallowed = {{ {allowed} }}",
                f"\t\tvisible = {{ {mine} check_variable = {{ {v} > 14 }} }}",
                f"\t\tcost = {s['crackdown_cost']}",
                "\t\tfire_only_once = no",
                f"\t\tdays_re_enable = {s['crackdown_days']}",
                "\t\tcomplete_effect = {",
                f"\t\t\tsubtract_from_variable = {{ var = {v} value = {s['crackdown_amount']} }} {clamp(mid)}",
                f"\t\t\tadd_stability = -{s['crackdown_stability']}",
                f"\t\t\t{log(f'{mid} crackdown by [ROOT.GetTag]')}",
                "\t\t}",
                f"\t\tai_will_do = {{ base = 0 modifier = {{ add = 3 check_variable = {{ {v} > {s['ai_crackdown_at'] - 1} }} "
                f"has_stability > {s['ai_crackdown_stability']} }} }}",
                "\t}"]
        name = m["name"]
        loc += [f' {p}_sec_concede_{mid}: "Concessions to {name} ([?{v}|0])"',
                f' {p}_sec_concede_{mid}_desc: "{m["concede"]} The movement loses {s["concession_amount"]}, at no cost to order."',
                f' {p}_sec_crack_down_{mid}: "Crack Down on {name} ([?{v}|0])"',
                f' {p}_sec_crack_down_{mid}_desc: "{m["crack_down"]} The movement loses {s["crackdown_amount"]}."']
        settle = n.get("settlement")
        if settle:
            sid = regions[settle["host"]]
            c.check_script(settle.get("effect", ""), f"data/secessions.toml: {tag} settlement")
            dec += [f"\t{p}_sec_settle_{mid} = {{",
                    "\t\ticon = generic_political_address",
                    f"\t\tallowed = {{ tag = {settle['host']} }}",
                    f"\t\tvisible = {{ owns_state = {sid} NOT = {{ has_country_flag = {flag(mid, 'settled')} }} }}",
                    f"\t\tcost = {settle['cost']}",
                    "\t\tfire_only_once = yes",
                    "\t\tcomplete_effect = {",
                    f"\t\t\tsubtract_from_variable = {{ var = {v} value = {settle['amount']} }} {clamp(mid)}",
                    f"\t\t\tset_country_flag = {flag(mid, 'settled')}",
                    f"\t\t\t{settle.get('effect', '')}",
                    f"\t\t\t{log(f'{mid} settlement by [ROOT.GetTag]')}",
                    "\t\t}",
                    f"\t\tai_will_do = {{ base = 0 modifier = {{ add = {settle.get('ai', 2)} check_variable = {{ {v} > {settle.get('ai_at', 40) - 1} }} }} }}",
                    "\t}"]
            loc += [f' {p}_sec_settle_{mid}: "{settle["name"]}"', f' {p}_sec_settle_{mid}_desc: "{settle["desc"]}"']
        for host, sid in regions.items():
            dec += [f"\t{p}_sec_reclaim_{mid}_{host} = {{",
                    "\t\ticon = generic_prepare_civil_war",
                    f"\t\tallowed = {{ tag = {host} }}",
                    f"\t\tvisible = {{ has_country_flag = {flag(mid, 'lost')} country_exists = {tag} {tag} = {{ owns_state = {sid} }} }}",
                    f"\t\tavailable = {{ NOT = {{ has_country_flag = {flag(mid, 'lost_recent')} }} NOT = {{ has_war_with = {tag} }} NOT = {{ is_in_faction_with = {tag} }} }}",
                    f"\t\tcost = {s['reclaim_cost']}",
                    "\t\tfire_only_once = no",
                    "\t\tdays_re_enable = 365",
                    "\t\tcomplete_effect = {",
                    # The AI never used the war goal: in the 0.10a run Illinois paid for one on Egypt four times and never
                    # went to war. Now an AI host goes to war at once, and the war ends as a rising does (above).
                    f"\t\t\tif = {{ limit = {{ is_ai = yes }} set_country_flag = {flag(mid, 'rising')} "
                    f"set_country_flag = {{ flag = {flag(mid, 'rising_young')} value = 1 days = {s['rising_hold_days']} }} "
                    f"declare_war_on = {{ target = {tag} type = take_state_focus generator = {{ {sid} }} }} "
                    f"{log(f'{mid} {host} goes to war to reclaim {sid}')} }}",
                    f"\t\t\telse = {{ create_wargoal = {{ type = take_state_focus target = {tag} generator = {{ {sid} }} expire = 365 }} "
                    f"{log(f'{mid} {host} prepares to reclaim {sid}')} }}",
                    "\t\t}",
                    f"\t\tai_will_do = {{ base = 0 modifier = {{ add = 2 strength_ratio = {{ tag = {tag} ratio > 3 }} }} "
                    f"modifier = {{ factor = 0 has_war = yes }} }}",
                    "\t}"]
            loc += [f' {p}_sec_reclaim_{mid}_{host}: "Reclaim {region_name(sid)}"',
                    f' {p}_sec_reclaim_{mid}_{host}_desc: "{region_name(sid)} is still ours by right, whatever flag flies over it. Prepare to take it back from [{tag}.GetNameDef]."']
    dec.append("}")
    c.check_script("\n".join(dec), "tools/secessions.py decisions")
    c.emit(f"common/decisions/{p}_secessions.txt", "\n".join(dec) + "\n")

    # --------------------------------------------------------------- events ----
    ev = [f"add_namespace = {ns}\n"]
    for mid, m in movements.items():
        tag, n, v = by_movement[mid], nations[by_movement[mid]], var(mid)
        name = m["name"]
        for host, sid in m["regions"].items():
            eid = event_id(mid, host)
            region = region_name(sid)
            inside = in_sentence(region)
            granted = flag(mid, "home_rule_granted")
            let_go = (f"base = {s['ai_let_go']} modifier = {{ factor = 4 has_stability < 0.35 }} modifier = {{ factor = 4 has_war = yes }} "
                      f"modifier = {{ factor = 4 has_country_flag = {granted} }}") if n.get("ai_lets_go", True) else "base = 0"
            refuse_rise = max(1, round(s["ai_refuse"] * 0.3))
            ev.append("\n".join([
                "country_event = {", f"\tid = {eid}",
                f"\ttitle = {{ text = {eid}.t trigger = {{ NOT = {{ country_exists = {tag} }} }} }}",
                f"\ttitle = {{ text = {eid}.tj trigger = {{ country_exists = {tag} }} }}",
                f"\tdesc = {{ text = {eid}.d trigger = {{ NOT = {{ country_exists = {tag} }} }} }}",
                f"\tdesc = {{ text = {eid}.dj trigger = {{ country_exists = {tag} }} }}",
                "\tpicture = GFX_report_event_generic_rally", "\tis_triggered_only = yes",
                f"\ttrigger = {{ owns_state = {sid} }}",
                f"\timmediate = {{ set_country_flag = {{ flag = {flag(mid, 'pending')} value = 1 days = 60 }} {log(f'{mid} demand in {host} at [?{v}]')} }}",
                # Home rule first: it is what the game picks for a player who lets the event time out.
                "\toption = {", f"\t\tname = {eid}.a",
                f"\t\tai_chance = {{ base = {s['ai_home_rule']} modifier = {{ factor = 0.3 has_country_flag = {granted} }} "
                f"modifier = {{ factor = 0.5 has_political_power < {s['home_rule_cost']} }} }}",
                f"\t\tadd_political_power = -{s['home_rule_cost']}",
                f"\t\tsubtract_from_variable = {{ var = {v} value = {s['home_rule_amount']} }} {clamp(mid)}",
                f"\t\tset_country_flag = {{ flag = {flag(mid, 'home_rule')} value = 1 days = {s['home_rule_days']} }}",
                f"\t\tset_country_flag = {granted}",
                f"\t\t{sid} = {{ add_dynamic_modifier = {{ modifier = {hr} days = {s['home_rule_modifier_days']} }} }}",
                f"\t\t{log(f'{mid} {host} grants home rule')}",
                "\t}",
                "\toption = {", f"\t\tname = {eid}.b", f"\t\tai_chance = {{ {let_go} }}",
                f"\t\t{p}_sec_{mid}_release_{host} = yes",
                "\t}",
                "\toption = {", f"\t\tname = {eid}.c",
                f"\t\ttrigger = {{ check_variable = {{ {v} < {s['rising_at']} }} }}",
                f"\t\tai_chance = {{ base = {s['ai_refuse']} }}",
                f"\t\tadd_stability = -{s['refuse_stability']}",
                f"\t\tsubtract_from_variable = {{ var = {v} value = {s['refuse_amount']} }} {clamp(mid)}",
                f"\t\t{log(f'{mid} {host} refuses')}",
                "\t}",
                "\toption = {", f"\t\tname = {eid}.e",
                f"\t\ttrigger = {{ check_variable = {{ {v} > {s['rising_at'] - 1} }} }}",
                f"\t\tai_chance = {{ base = {refuse_rise} }}",
                f"\t\t{p}_sec_{mid}_rise_{host} = yes",
                "\t}", "}\n"]))
            loc += [f' {eid}.t: "{name} Demands Independence"',
                    f' {eid}.tj: "{region} Demands to Join the {n["names"][m["ideology"]]}"',
                    f' {eid}.d: "{m["desc"]}\\n\\nThe movement now speaks for {inside} at every meeting and in every county office, and '
                    f'its leaders have sent us their terms: home rule, or a state of their own. If we refuse a movement this strong, '
                    f'the region may rise."',
                    f' {eid}.dj: "{m["desc"]}\\n\\n[{tag}.GetNameDefCap] is already a nation, and the movement in {inside} wants to join it. Its '
                    f'leaders ask for home rule at the least; refusing a movement this strong may make the region rise."',
                    f' {eid}.a: "Grant home rule ({s["home_rule_cost"]} political power)."',
                    f' {eid}.b: "Let {inside} go."',
                    f' {eid}.c: "Refuse."',
                    f' {eid}.e: "Refuse. Let them try."']
        if (DATA / "focus" / f"{tag}.toml").exists():
            eid = f"{ns}.{900 + order.index(mid) + 1}"
            ev.append("\n".join([
                "country_event = {", f"\tid = {eid}", f"\ttitle = {eid}.t", f"\tdesc = {eid}.d",
                "\tpicture = GFX_report_event_generic_read_write", "\tis_triggered_only = yes",
                f"\ttrigger = {{ is_ai = no country_exists = {tag} }}",
                "\toption = {", f"\t\tname = {eid}.a", "\t\tai_chance = { base = 100 }", "\t}",
                "\toption = {", f"\t\tname = {eid}.b", "\t\tai_chance = { base = 0 }",
                f"\t\tcustom_effect_tooltip = {p}_sec_tt_go_with",
                f"\t\thidden_effect = {{ {log(f'{mid} the player goes with {tag}')} {tag} = {{ change_tag_from = ROOT }} }}",
                "\t}", "}\n"]))
            loc += [f' {eid}.t: "Two Governments"',
                    f' {eid}.d: "[{tag}.GetNameDefCap] has declared its independence, and a convention there is forming a government. Several '
                    f'officials who come from the region resigned today to join it. They ask whether you will go with them."',
                    f' {eid}.a: "Stay with [ROOT.GetNameDef]."', f' {eid}.b: "Go with [{tag}.GetNameDef]."']
    loc.append(f' {p}_sec_tt_go_with: "§YYou play the new country from now on.§! The old one is left to the computer."')
    c.check_script("\n".join(ev), "tools/secessions.py events")
    c.emit(f"events/{p}_secession.txt", "\n".join(ev))
    c.known_events.update(event_id(mid, h) for mid, m in movements.items() for h in m["regions"])
    c.known_events.update(f"{ns}.{900 + i + 1}" for i, mid in enumerate(order) if (DATA / "focus" / f"{by_movement[mid]}.toml").exists())

    # ---------------------------------------------------------- the nations ----
    tag_lines = []
    techs = "".join(f"\t{t} = 1\n" for t in defaults["technologies"])
    for tag, n in nations.items():
        mid = n["movement"]
        m = movements[mid]
        ideo = m["ideology"]
        fname = f"{p}_" + re.sub(r"[^A-Za-z0-9]", "", n["name"])
        tag_lines.append(f'{tag} = "countries/{fname}.txt"')
        r, g, b = n["color"]
        c.emit(f"common/countries/{fname}.txt",
               f"graphical_culture = {defaults['graphical_culture']}\ngraphical_culture_2d = {defaults['graphical_culture_2d']}\n\n"
               f"color = rgb {{ {r} {g} {b} }}\n")
        first_host, first_region = next(iter(m["regions"].items()))
        others = [i for i in IDEOLOGIES if i != ideo]
        pops = "".join(f"\t{i} = {x}\n" for i, x in [(ideo, 55)] + list(zip(others, (25, 12, 8))))
        c.emit(f"history/countries/{tag} - {re.sub(r'[^A-Za-z0-9 ]', '', n['name'])}.txt", (
            f"# Generated by tools/secessions.py. {n['name']} exists only once its region secedes "
            f"(docs/design/movements.md).\ncapital = {first_region}\n\n"
            "set_research_slots = 2\nset_stability = 0.5\nset_war_support = 0.3\nset_convoys = 0\n\n"
            f"set_technology = {{\n{techs}}}\n\n"
            f"set_politics = {{\n\truling_party = {ideo}\n\tlast_election = \"1932.11.8\"\n\telection_frequency = 48\n"
            f"\telections_allowed = {ELECTIONS[ideo]}\n}}\n\nset_popularities = {{\n{pops}}}\n"
            + ("\n" + "\n".join(c.character_history[tag]) + "\n" if c.character_history.get(tag) else "")
            + ("\n" + defaults["history_script"].strip() + "\n" if defaults.get("history_script") else "")))
        for ideology in IDEOLOGIES:
            full = n["names"][ideology]
            loc += [f' {tag}_{ideology}: "{full}"', f' {tag}_{ideology}_DEF: "the {full}"', f' {tag}_{ideology}_ADJ: "{n["adjective"]}"']
        loc += [f' {tag}: "{n["name"]}"', f' {tag}_DEF: "{n["name"]}"', f' {tag}_ADJ: "{n["adjective"]}"']
        for sub, (w, hgt) in FLAG_SIZES.items():
            c.emit(f"gfx/flags/{sub}{tag}.tga", tga(w, hgt, flag_pixel(n["flag"], w / hgt)))
        # Militia for a peaceful release and for a rising, at the region's capital province.
        template = f"{unit_name(n)} Militia"
        regiments = "".join(f"\t\tinfantry = {{ x = {x} y = {y} }}\n" for x in range(2) for y in range(2))
        for host, sid in m["regions"].items():
            where = parts[sid]["capital"]
            for suffix, count, equip in (("", s["divisions"], 0.6), ("_rising", s["rising_divisions"], 0.5)):
                tname = template if not suffix else f"{unit_name(n)} Rising"
                units = "".join(f'\tdivision = {{\n\t\tname = "{ordinal(i + 1)} {tname}"\n\t\tlocation = {where}\n'
                                f'\t\tdivision_template = "{tname}"\n\t\tstart_experience_factor = 0.1\n'
                                f'\t\tstart_equipment_factor = {equip}\n\t}}\n' for i in range(count))
                c.emit(f"history/units/{tag}_{host}{suffix}.txt",
                       f'division_template = {{\n\tname = "{tname}"\n\tregiments = {{\n{regiments}\t}}\n}}\n\n'
                       f"units = {{\n{units}}}\n")
    c.emit(f"common/country_tags/{p}_secessions.txt", "\n".join(tag_lines) + "\n")
    body = name_list_body(c.game, "USA")
    c.emit(f"common/names/{p}_secession_names.txt", "".join(f"{t} = {{{body}}}\n\n" for t in nations), bom=True)
