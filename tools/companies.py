"""The companies of every country (docs/design/state_companies.md), from data/companies.toml.

The base game has two systems and a player sees one of them. Without Arms Against Tyranny a company is an idea in one of five slots.
With it, all but the industrial concerns are military industrial organisations. Everything here is written for both.

  local firms    ideas with the generic company's numbers and trait, so that the generic one hides itself (it does so when a
                 country has its own company with that trait). With the expansion, a name for the generic organisation is enough.
  famous firms   the base game's American and Canadian companies, copied from the game's files, opened to the country that has the
                 works, with a little more research. Ottawa keeps the base game's ids, which its focuses use, under names of its own.
  home firms     one a country, that can rise once: event dsa_companies.<n>, asked for on_monthly_<TAG>.

Country flags: dsa_home_firm_hired (without the expansion), _asked, _risen.

Writes common/ideas/dsa_firms.txt (dsa_companies.txt there comes from data/ideas/companies.toml), common/military_industrial_organization/organizations/dsa_companies.txt,
common/on_actions/dsa_companies.txt, events/dsa_companies.txt and two localisation files: its own, and Ottawa's names in replace/.
"""
from __future__ import annotations

import re
import tomllib

from common import DATA, enabled_nations, load_table

AAT = 'has_dlc = "Arms Against Tyranny"'
FIELDS = ("tank", "ship", "air", "motor", "inf", "art", "elec", "ind")
# field -> the companies it needs: id suffix, slot, picture, what it researches and its trait
KINDS = {
    "tank": [("", "tank_manufacturer", "generic_tank_manufacturer_1", "armor", "tank_manufacturer")],
    "ship": [("", "naval_manufacturer", "generic_naval_manufacturer_1", "naval_equipment", "naval_manufacturer")],
    "air": [("_light", "aircraft_manufacturer", "generic_air_manufacturer_1", "air_equipment", "light_aircraft_manufacturer"),
            ("_medium", "aircraft_manufacturer", "generic_air_manufacturer_3", "air_equipment", "medium_aircraft_manufacturer"),
            ("_heavy", "aircraft_manufacturer", "generic_air_manufacturer_2", "air_equipment", "heavy_aircraft_manufacturer"),
            ("_naval", "aircraft_manufacturer", "generic_naval_manufacturer_2", "air_equipment", "naval_aircraft_manufacturer")],
    "motor": [("", "materiel_manufacturer", "generic_motorized_equipment_manufacturer_3", "motorized_equipment", "motorized_equipment_manufacturer")],
    "inf": [("", "materiel_manufacturer", "generic_infantry_equipment_manufacturer_2", "infantry_weapons", "infantry_equipment_manufacturer")],
    "art": [("", "materiel_manufacturer", "generic_artillery_manufacturer_2", "artillery", "artillery_manufacturer")],
    "elec": [("", "industrial_concern", "generic_electronics_concern_1", "electronics", "electronics_concern")],
    "ind": [("", "industrial_concern", "generic_industrial_concern_1", "industry", "industrial_concern")],
    "support": [("", "materiel_manufacturer", "generic_infantry_equipment_manufacturer_1", "support_tech", "support_equipment_manufacturer")],
}
# field -> the generic organisation, and a free place for the gold trait in the top row of its tree
ORGS = {"tank": ("tank", 3), "ship": ("escort_ship", 3), "air": ("general_aircraft", 0), "motor": ("motorized_mechanized", 9),
        "inf": ("infantry_equipment", 3), "art": ("artillery", 9), "support": ("support_equipment", 3)}
OTTAWA_OPEN = ("motor", "art", "ind")     # the fields where Ottawa has no company of its own in the base game
# What a home firm gains besides research when it rises, without the expansion.
RISEN = {
    "tank": "equipment_bonus = { armor = { build_cost_ic = -0.05 instant = yes } }",
    "ship": "equipment_bonus = { screen_ship = { build_cost_ic = -0.05 instant = yes } }",
    "air": "equipment_bonus = { small_plane_airframe = { build_cost_ic = -0.05 instant = yes } }",
    "motor": "equipment_bonus = { motorized_equipment = { build_cost_ic = -0.05 instant = yes } }",
    "inf": "equipment_bonus = { infantry_equipment = { build_cost_ic = -0.05 instant = yes } }",
    "art": "equipment_bonus = { artillery_equipment = { build_cost_ic = -0.05 instant = yes } }",
    "support": "equipment_bonus = { support_equipment = { build_cost_ic = -0.05 instant = yes } }",
    "elec": "modifier = { industrial_capacity_factory = 0.03 }",
    "ind": "modifier = { industrial_capacity_factory = 0.03 }",
}
# An invented firm speaks only of itself, and never of the past.
INVENTED = {
    "tank": "A new firm, founded since the break-up to build tractors and armored vehicles.",
    "ship": "A new yard, founded since the break-up to build and mend the country's boats.",
    "air": "A new firm, founded since the break-up to build the country's own aircraft.",
    "motor": "A new firm, founded since the break-up to build trucks for the army and the farms.",
    "inf": "A new firm, founded since the break-up to make rifles and small arms.",
    "art": "A new foundry, set up since the break-up to cast guns and shells.",
    "elec": "A new firm, founded since the break-up to make radio sets and instruments.",
    "ind": "A new firm, founded since the break-up to make at home what used to come by rail.",
}
NAME_FITS = 20      # letters of a name that the game's list of companies has room for
OPTIONS = ("Build them a proper works.", "Let them grow their own way.", "Spread the work around.")


def block(text: str, name: str) -> str:
    """A named block of a base game file, comments removed, from its name to its closing brace."""
    m = re.search(rf"(?m)^[ \t]*{re.escape(name)}\s*=\s*\{{", text)
    if not m:
        raise SystemExit(f"tools/companies.py: the base game no longer has {name}")
    depth, i = 1, m.end()
    while depth:
        depth += (text[i] == "{") - (text[i] == "}")
        i += 1
    return text[m.start():i].strip()


def parts(body: str) -> list[tuple[str, str]]:
    """The entries directly inside a block, as (key, text)."""
    inner, out, i = body[body.index("{") + 1:-1], [], 0
    entry = re.compile(r"\s*([\w:]+)\s*=\s*")
    while m := entry.match(inner, i):
        i = m.end()
        if inner[i] == "{":
            depth, j = 1, i + 1
            while depth:
                depth += (inner[j] == "{") - (inner[j] == "}")
                j += 1
        else:
            j = re.compile(r'"[^"]*"|\S+').match(inner, i).end()
        out.append((m[1], re.sub(r"\s+", " ", inner[m.start(1):j])))
        i = j
    return out


def organisation(text: str, name: str) -> list[str]:
    """What makes a base game organisation itself: its tree, first trait and icon. The conditions of other countries and of America's
    own focuses go, and so do the traits that only those open, with whatever hangs from them."""
    keep, gone = [], set()
    for key, raw in parts(block(text, name)):
        if key in ("allowed", "available", "visible", "name", "research_bonus", "ai_will_do"):
            continue
        token = re.search(r"token = (\w+)", raw)
        if key == "add_trait":
            seen = re.search(r"visible = \{ FROM = \{ original_tag = (\w+) \} \}", raw)
            if "has_completed_focus" in raw or (seen and seen[1] != "USA") or re.search(r"\b(?:PHI|ROM|BRA|MEX)_", raw) or any(
                    re.search(rf"\b{g}\b", raw) for g in gone):
                gone.add(token[1])
                continue
            raw = re.sub(r"visible = \{ FROM = \{ original_tag = USA \} \} ?", "", raw)
        keep.append(raw)
    # A heading over a column that has been taken out goes too.
    return [k for k in keep if not (gone and "mio_header_tank_production" in k)]


def load() -> dict:
    """data/companies.toml as it stands."""
    with open(DATA / "companies.toml", "rb") as fh:
        return tomllib.load(fh)


def more(value: float, s: dict) -> str:
    """The famous firms' research: 15% becomes 20%, and a smaller figure grows by a third."""
    return f"{s['research_famous'] if value >= s['research'] else round(value * 4 / 3, 2):g}"


def build(c) -> None:
    """Checks that every country has one firm in each field, and that real firms have a description and invented ones have
    none. Then writes the firms for both of the game's systems, and the home firms' events."""
    import breakaways
    import canada
    d, p, ns = load(), c.prefix, f"{c.prefix}_companies"
    s, firms, homes = d["settings"], d["firms"], d["home"]
    where = "data/companies.toml"

    # ------------------------------------------------------------------ checks ----
    provinces = canada.load()["nations"]
    countries = enabled_nations(load_table()) | provinces      # the territories too, which keep their base game country
    for tag in countries:
        if tag not in firms:
            c.errors.append(f"{where}: no firms for {tag}")
    names: dict[str, str] = {}
    for tag, fields in firms.items():
        if set(fields) != set(FIELDS):
            c.errors.append(f"{where}: {tag} needs one firm for each of {', '.join(FIELDS)}")
        for field, f in fields.items():
            if f["origin"] not in ("real", "earlier", "later", "invented"):
                c.errors.append(f"{where}: {tag} {field}: unknown origin {f['origin']}")
            if (f["origin"] == "invented") == bool(f.get("desc")):
                c.errors.append(f"{where}: {tag} {field}: a real firm needs a desc, and an invented one must have none")
            if f["origin"] == "invented" and len(f["name"]) > NAME_FITS:
                c.errors.append(f"{where}: {tag} {field}: {f['name']} is cut off after {NAME_FITS} letters in the game")
    for tag, name in [(t, f["name"]) for t, fs in firms.items() for f in fs.values()] + [(t, h["name"]) for t, h in homes.items()]:
        if name in names:
            c.errors.append(f"{where}: {name} is used for {names[name]} and {tag}")
        names[name] = tag
    for tag, h in homes.items():
        if h["field"] not in KINDS or h["state"] not in countries.get(tag, {}).get("states", []):
            c.errors.append(f"{where}: the home firm of {tag} needs a known field, and a state {tag} holds at the start")
        if len(h.get("options", OPTIONS)) != 3:
            c.errors.append(f"{where}: the home firm of {tag} needs three options")
    for spirit in ("works", "spread"):
        if f"{p}_home_{spirit}_spirit" not in c.known_ideas:
            c.errors.append(f"tools/companies.py: {p}_home_{spirit}_spirit is missing from data/ideas/companies.toml")
    if c.errors:
        return

    leavers: dict[str, list[str]] = {}
    for tag, host in [*d["leavers"].items(), *((t, n["host"]) for t, n in breakaways.load()["nations"].items())]:
        leavers.setdefault(host, []).append(tag)

    def who(*tags: str) -> str:
        rows = " ".join(f"original_tag = {t}" for t in tags)
        return f"OR = {{ {rows} }}" if len(tags) > 1 else rows

    # A quotation mark inside a localisation line would end it.
    loc: list[str] = []
    replace: list[str] = []

    def words(key: str, name: str, desc: str = "", to: list[str] | None = None) -> None:
        out = loc if to is None else to
        out.append(f' {key}: "{name}"')
        if desc:
            out.append(f' {key}_desc: "' + desc.replace('"', "'") + '"')

    slots: dict[str, list[str]] = {}
    orgs: list[str] = []

    def idea(slot: str, iid: str, *lines: str) -> None:
        slots.setdefault(slot, []).append(f"\t\t{iid} = {{\n" + "".join(f"\t\t\t{x}\n" for x in lines if x) + "\t\t}\n")

    def org(oid: str, *lines: str) -> None:
        orgs.append(f"{oid} = {{\n" + "".join(f"\t{x}\n" for x in lines if x) + "}\n")

    # ------------------------------------------------------------- local firms ----
    for tag, fields in firms.items():
        users = [tag, *leavers.get(tag, [])]
        for field, f in fields.items():
            if tag != "CAN" or field in OTTAWA_OPEN:
                for suffix, slot, picture, research, trait in KINDS[field]:
                    iid = f"{p}_firm_{tag.lower()}_{field}{suffix}"
                    idea(slot, iid, f"picture = {picture}", f"allowed = {{ {who(*users)} }}", "cost = 150", "removal_cost = 10",
                         f"research_bonus = {{ {research} = {s['research']} }}", f"traits = {{ {trait} }}")
                    words(iid, f["name"], f.get("desc") or INVENTED[field])
            if field in ORGS:
                for t in users:
                    words(f"{t}_generic_{ORGS[field][0]}_organization", f["name"])

    # ------------------------------------------------------------ famous firms ----
    def read(*path: str) -> str:
        return re.sub(r"#[^\n]*", "", c.game.joinpath("common", *path).read_text(encoding="utf-8-sig", errors="replace"))

    source = {k: (read("ideas", f"{k}.txt"), read("military_industrial_organization", "organizations", f"{t}_organization.txt"))
              for k, t in (("usa", "USA"), ("canada", "CAN"))}
    base_loc: dict[str, str] = {}
    for f in (c.game / "localisation" / "english").glob("*.yml"):
        for k, v in re.findall(r'(?m)^\s*(\w+):\d*\s*"(.*)"', f.read_text(encoding="utf-8-sig", errors="replace")):
            base_loc.setdefault(k, v)
    ruled = r"Gotterdammerung"
    for f in d["famous"]:
        ideas, organisations = source[f["file"]]
        iid, users = f"{p}_firm_{f['idea'].lower()}", [f["tag"], *f.get("also", [])]
        entry = dict(parts(block(ideas, f["idea"])))
        slot = next(sl for sl in ("tank_manufacturer", "naval_manufacturer", "aircraft_manufacturer", "materiel_manufacturer", "industrial_concern")
                    if any(k == f["idea"] for k, _ in parts(block(ideas, sl))))
        needs = f' has_dlc = "{ruled}"' if ruled in entry["allowed"] else ""
        bonus = re.sub(r"[\d.]+", lambda m: more(float(m[0]), s), entry["research_bonus"])
        extra = entry.get("modifier", "")
        if f.get("output"):
            extra, n = re.subn(r"(industrial_capacity_factory = )[\d.]+", rf"\g<1>{f['output']}", extra)
            if not n:
                c.errors.append(f"{where}: {f['idea']} has no factory output to set")
        # The base game writes Union Pacific's picture with the prefix the game adds by itself.
        idea(slot, iid, entry.get("picture", f"picture = {f['idea']}").replace("= idea_", "= "), f"allowed = {{ {who(*users)}{needs} }}", "cost = 150",
             "removal_cost = 10", bonus, entry["traits"], entry.get("equipment_bonus", ""), extra if re.search(r"\d", extra) else "")
        key = entry.get("name", f["idea"]).split("=")[-1].strip(' "')
        name = base_loc.get(key)
        if not name:
            c.errors.append(f"{where}: the base game has no name for {f['idea']}")
            continue
        words(iid, name, f["desc"])
        if f.get("org"):
            oid = f"{p}_{f['org'].lower()}"
            # The helicopter firm's organisation asks for its expansion in the generic one it copies, so it is asked for again here.
            org(oid, f"allowed = {{ {who(*users)}{needs} }}", f"research_bonus = {s['research_org_famous']}", *organisation(organisations, f["org"]))
            words(oid, name)
    for key, name in d["ottawa"].items():
        if key not in base_loc:
            c.errors.append(f"{where}: [ottawa] {key} is not a name in the base game")
        words(key, name, to=replace)
    words("CAN_de_havilland_organization", d["ottawa"]["havilland_canada"], to=replace)     # it reads another key
    words("CAN_fund_fairchilds_development", "Fund Aircraft Development",
          "Our own aircraft shops should have the money they need to make more bomber parts. They could take on thousands.", replace)

    # -------------------------------------------------------------- home firms ----
    tiers = {t: m.get("tier", 0) for t, m in c.blocs["nations"].items()} | {t: n.get("tier", 0) for t, n in provinces.items()}
    hired, asked, risen = (f"{p}_home_firm_{x}" for x in ("hired", "asked", "risen"))
    monthly, start, events = [], [], [f"add_namespace = {ns}\n"]
    for n, (tag, h) in enumerate(homes.items(), 1):
        iid, oid, field, small = f"{p}_home_{tag.lower()}", f"{p}_home_{tag.lower()}_organization", h["field"], tiers.get(tag, 0) >= 4
        _, slot, picture, research, trait = KINDS[field][0]
        first = s["research"]
        if h.get("famous"):
            entry = dict(parts(block(source["usa"][0], h["famous"])))
            picture, trait, first = h["famous"], entry["traits"].split("{")[1].strip(" }"), s["research_famous"]
        for up in (False, True):
            key = iid + ("_risen" if up else "")
            idea(slot, key, f"picture = {picture}", f"allowed = {{ original_tag = {tag} }}",
                 f"visible = {{ has_country_flag = {risen} }}" if up else f"visible = {{ NOT = {{ has_country_flag = {risen} }} }}",
                 "cost = 150", "removal_cost = 10", f"research_bonus = {{ {research} = {s['research_famous'] if up else first} }}",
                 f"traits = {{ {trait} }}", RISEN[field] if up else "",
                 f"on_add = {{ set_country_flag = {hired} }}" if not up else "", f"on_remove = {{ clr_country_flag = {hired} }}" if not up else "",
                 "ai_will_do = { factor = 2 }")
            words(key, h["name"], h["desc"] + (" It has risen since." if up else ""))

        # Without the expansion, and for the concerns with it.
        need = s["factories_small"] if small else s["factories"]
        ready = (f"has_country_flag = {{ flag = {hired} days > {s['hired_days'] - 1} }} OR = {{ num_of_military_factories > {need - 1} "
                 f"num_of_naval_factories > {s['dockyards'] - 1} has_war = yes }}")
        grow = [f"hidden_effect = {{ set_country_flag = {risen} }}"]
        swap = (f"if = {{ limit = {{ has_idea = {iid} }} swap_ideas = {{ remove_idea = {iid} add_idea = {iid}_risen }} }} "
                f"else = {{ custom_effect_tooltip = {p}_tt_home_firm_better show_ideas_tooltip = {iid}_risen }}")
        if field in ORGS:
            generic, x = ORGS[field]
            if h.get("org"):
                base = organisation(source["usa"][1], h["org"])
                x, bonus = h["gold"], s["research_org_famous"]
            else:
                base = [f"include = generic_{generic}_organization", f"icon = GFX_idea_{picture}"]
                bonus = s["research_org"]
            up = round(s["research_org_famous"] - bonus, 4)
            org(oid, f"allowed = {{ original_tag = {tag} }}", f"research_bonus = {bonus}", *base,
                f"add_trait = {{ token = {p}_mio_trait_home_works name = {p}_mio_trait_home_works icon = GFX_generic_mio_trait_icon_reliability "
                f"special_trait_background = yes position = {{ x={x} y=0 }} available = {{ FROM = {{ has_country_flag = {risen} }} }} "
                "equipment_bonus = { reliability = 0.05 } production_bonus = { production_cost_factor = -0.05 }"
                + (f" organization_modifier = {{ military_industrial_organization_research_bonus = {up} }}" if up else "") + " }")
            words(oid, h["name"])
            ready = f"if = {{ limit = {{ {AAT} }} mio:{oid} = {{ has_mio_size > {s['size'] - 1} }} }} else = {{ {ready} }}"
            grow.append(f"if = {{ limit = {{ {AAT} }} mio:{oid} = {{ complete_mio_trait = {p}_mio_trait_home_works }} }} else = {{ {swap} }}")
            if small:
                start.append(f"{tag} = {{ mio:{oid} = {{ add_mio_size_up_requirement_factor = {s['small_growth']} }} }}")
        else:
            grow.append(swap)
        monthly.append(f"\ton_monthly_{tag} = {{\n\t\teffect = {{\n\t\t\tif = {{\n\t\t\t\tlimit = {{ NOT = {{ has_country_flag = {asked} }} {ready} }}\n"
                       f"\t\t\t\tset_country_flag = {asked}\n\t\t\t\tcountry_event = {ns}.{n}\n\t\t\t}}\n\t\t}}\n\t}}")

        def raise_it(kind: str) -> str:
            return ("add_extra_state_shared_building_slots = 1 "
                    f"add_building_construction = {{ type = {kind} level = 1 instant_build = yes }}")
        site = raise_it("arms_factory")
        if field == "ship":
            site = f"if = {{ limit = {{ is_coastal = yes }} {raise_it('dockyard')} }} else = {{ {site} }}"
        sid = h["state"]
        factory = (f"if = {{ limit = {{ {sid} = {{ is_owned_by = ROOT is_controlled_by = ROOT }} }} {sid} = {{ {site} }} }} "
                   f"else = {{ capital_scope = {{ {raise_it('arms_factory')} }} }}")
        eid = f"{ns}.{n}"
        log = lambda x: f'log = "DSA-LOG [GetDateText] home firm of [ROOT.GetTag]: {x}"'
        options = [("a", f"base = 50 modifier = {{ factor = 0 NOT = {{ has_political_power > {s['works_cost']} }} }} modifier = {{ factor = 0.2 surrender_progress > 0.1 }}",
                    [f"add_political_power = -{s['works_cost']}", factory, *grow,
                     f"add_timed_idea = {{ idea = {p}_home_works_spirit days = {s['works_days']} }}", log("a works")]),
                   ("b", "base = 35", [*grow, log("left to grow")]),
                   ("c", f"base = 15 modifier = {{ factor = 2 NOT = {{ has_stability > 0.4 }} }}",
                    [f"add_stability = {s['spread_stability']}", f"add_timed_idea = {{ idea = {p}_home_spread_spirit days = {s['spread_days']} }}", log("work shared")])]
        events.append("\n".join(["country_event = {", f"\tid = {eid}", f"\ttitle = {eid}.t", f"\tdesc = {eid}.d",
                                 "\tpicture = GFX_report_event_generic_factory", "\tis_triggered_only = yes"]
                                + [f"\toption = {{\n\t\tname = {eid}.{k}\n\t\tai_chance = {{ {ai} }}\n" + "".join(f"\t\t{x}\n" for x in rows) + "\t}"
                                   for k, ai, rows in options] + ["}\n"]))
        c.known_events.add(eid)
        loc += [f' {eid}.t: "{h["title"]}"', f' {eid}.d: "' + h["text"].replace('"', "'") + '"']
        loc += [f' {eid}.{k}: "{t}"' for k, t in zip("abc", h.get("options", OPTIONS))]
    loc += [f' {p}_mio_trait_home_works: "A Works of Their Own"',
              f' {p}_mio_trait_home_works_desc: "The firm has been given real work, and has risen to it."',
              f' {p}_tt_home_firm_better: "From now on we can hire this better version of the firm:"']

    # ------------------------------------------------------------------- write ----
    head = "# Generated by tools/companies.py from data/companies.toml. Do not edit.\n\n"
    ideas = "ideas = {\n" + "\n".join(
        f"\t{slot} = {{\n" + ("" if slot == "industrial_concern" else "\t\tdesigner = yes\n\n") + "\n".join(rows) + "\t}\n"
        for slot, rows in slots.items()) + "}\n"
    on = "on_actions = {\n" + (f"\ton_startup = {{\n\t\teffect = {{\n\t\t\tif = {{\n\t\t\t\tlimit = {{ {AAT} }}\n"
                               + "".join(f"\t\t\t\t{x}\n" for x in start) + "\t\t\t}\n\t\t}\n\t}\n" if start else "") + "\n".join(monthly) + "\n}\n"
    ev = "\n".join(events)
    for rel, text in ((f"common/ideas/{p}_firms.txt", ideas), (f"common/on_actions/{ns}.txt", on), (f"events/{ns}.txt", ev),
                      (f"common/military_industrial_organization/organizations/{ns}.txt", "\n".join(orgs))):
        c.emit(rel, head + text)
        if text.count("{") != text.count("}"):
            c.errors.append(f"tools/companies.py {rel}: unbalanced braces")
    c.check_script(ev, "tools/companies.py events")
    # Names of the base game's that nothing else would miss until the game is run.
    ideas_and_orgs = ideas + "\n".join(orgs)
    organisations = "\n".join(f.read_text(encoding="utf-8-sig", errors="replace")
                              for f in (c.game / "common" / "military_industrial_organization" / "organizations").glob("*.txt"))
    traits = "\n".join(f.read_text(encoding="utf-8-sig", errors="replace") for f in (c.game / "common" / "country_leader").glob("*.txt"))
    for name in sorted({f"GFX_idea_{x}" for x in re.findall(r"picture = (\w+)", ideas)} | set(re.findall(r"icon = (GFX_\w+)", ideas_and_orgs))):
        # The icons of the traits come with the expansion, so a name the base game's own organisations use is good enough.
        if name not in c.refs.gfx and not re.search(rf"\b{name}\b", organisations):
            c.errors.append(f"tools/companies.py: picture {name} does not exist")
    for name in sorted(set(re.findall(r"include = (\w+)", ideas_and_orgs))):
        if not re.search(rf"(?m)^{name}\s*=", organisations):
            c.errors.append(f"tools/companies.py: organization {name} does not exist")
    for name in sorted(set(re.findall(r"traits = \{ (\w+) \}", ideas))):
        if not re.search(rf"(?m)^\s*{name}\s*=\s*\{{", traits):
            c.errors.append(f"tools/companies.py: trait {name} does not exist")
    c.emit(f"localisation/english/{ns}_l_english.yml", "l_english:\n" + "\n".join(loc) + "\n")
    c.emit(f"localisation/english/replace/{ns}_l_english.yml", "l_english:\n" + "\n".join(replace) + "\n")
