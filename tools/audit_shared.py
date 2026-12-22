"""Audit of the shared-tree standard (docs/roadmap.md, "The shared-tree standard").

A state on the shared tree is finished when it has, from its dossier: two to four starting spirits with ways out; its
agenda, disputes and movements; real leaders for each ideology it can reach, advisors and generals; and three to six
historical events. This reads data/ and prints, for every state without a unique tree, what it has against each of
those, then the gaps.

Which ideologies a state can reach: all four. The shared tree's politics branch has a path to each party
(Constitutional Government, the Governor's Emergency, the Veterans' Legions, the Unemployed Councils), every path ends
in set_politics and dsa_promote_real_leader, and elections and coups (data/politics.toml) can bring any party in. A
party with no real leader in data/characters/<TAG>.toml gets the game's generated leader. Where the dossier has no
real candidate, the character file says so in its [no_leader] table (party = "why, with the dossier reference"), and
the audit counts that as met: docs/standards.md section 8 forbids inventing someone.

Hard requirements (checked by tools/check.py through hard_problems(), so they stay met):
  - a dossier in docs/research/us/
  - two to four starting spirits (data/ideas/start_<TAG>.toml), every negative or mixed one with a removed_by focus
  - an agenda in data/blocs.toml
  - three to six dated historical events (data/history/<TAG>.toml)
  - for each of the four parties, a real leader or a [no_leader] reason
Reported but not enforced (the dossiers decide how many exist): political advisors (about six), chiefs, generals
(three to six), disputes and movement strengths.

Usage: python3 tools/audit_shared.py [--gaps] [TAG ...]
"""
from __future__ import annotations

import re
import sys
import tomllib

from common import DATA, IDEOLOGIES, ROOT, enabled_nations, load_table

# States whose own tree is being built on another branch: left out until it lands, as if they had one.
IN_PROGRESS: set[str] = set()

# Leader sub-ideologies by party, as in tools/check.py (base game common/ideologies/00_ideologies.txt).
PARTY_OF = {sub: party for party, subs in {
    "democratic": {"conservatism", "liberalism", "socialism", "populism"},
    "neutrality": {"despotism", "oligarchism", "anarchism", "moderatism", "centrism"},
    "fascism": {"nazism", "gen_nazism", "fascism_ideology", "falangism", "rexism"},
    "communism": {"marxism", "leninism", "stalinism", "anti_revisionism", "anarchist_communism"},
}.items() for sub in subs}

COLLECTIVE = re.compile(r"collective name", re.I)


def _load(path):
    if not path.exists():
        return {}
    with open(path, "rb") as fh:
        return tomllib.load(fh)


def shared_states() -> list[str]:
    """Every generated nation without a unique tree, Washington and the states-only territories left out."""
    unique = {p.stem for p in (DATA / "focus").glob("*.toml") if p.stem != "shared"} | IN_PROGRESS
    return sorted(tag for tag, n in enabled_nations(load_table()).items()
                  if n.get("content") != "states_only" and tag not in unique and tag != "FED")


def dossier_of(tag: str) -> str:
    """The dossier a state's facts come from: the history file's dossier key, the character file's header, or its tag."""
    hist = _load(DATA / "history" / f"{tag}.toml")
    if hist.get("dossier"):
        return hist["dossier"]
    chars = DATA / "characters" / f"{tag}.toml"
    if chars.exists():
        m = re.search(r"docs/research/us/([A-Z]{3})\.md", chars.read_text(encoding="utf-8")[:600])
        if m:
            return m.group(1)
    return tag


def audit(tag: str, ctx: dict) -> dict:
    nation = ctx["nations"][tag]
    r: dict = {"tag": tag, "name": nation["name"], "dossier": dossier_of(tag), "hard": [], "soft": [], "notes": []}
    if not (ROOT / "docs" / "research" / "us" / f"{r['dossier']}.md").exists():
        r["hard"].append(f"no dossier docs/research/us/{r['dossier']}.md")

    # Starting spirits.
    spirits = [i for i in ctx["ideas"] if tag in i.get("start_for", [])]
    r["spirits"] = len(spirits)
    if not 2 <= len(spirits) <= 4:
        r["hard"].append(f"{len(spirits)} starting spirits (two to four)")
    for i in spirits:
        if i.get("kind") in ("negative", "mixed") and not i.get("removed_by"):
            r["hard"].append(f"spirit {i['id']} is {i['kind']} with no way out")

    # Agenda, disputes, movements.
    bloc = ctx["blocs"].get("nations", {}).get(tag, {})
    r["agenda"] = bloc.get("agenda", "")
    if not r["agenda"]:
        r["hard"].append("no agenda in data/blocs.toml")
    r["disputes"] = sorted(d for d, v in ctx["disputes"].items() if tag in v.get("parties", []))
    r["movements"] = tag in ctx["strength"]
    if not r["movements"]:
        r["notes"].append("no [strength] entry in data/movements.toml (movement defaults apply)")

    # Characters.
    chars = _load(DATA / "characters" / f"{tag}.toml")
    no_leader = chars.get("no_leader", {})
    leaders = {p: [] for p in IDEOLOGIES}
    pol, chiefs, generals, admirals = 0, set(), 0, 0
    for ch in chars.get("character", []):
        if "leader" in ch:
            party = PARTY_OF.get(ch["leader"].get("ideology", ""))
            if party:
                label = ch["name"] + (" (collective)" if COLLECTIVE.search(ch.get("source", "")) else "")
                leaders[party].append(label)
        if "advisor" in ch:
            slot = ch["advisor"].get("slot")
            if slot == "political_advisor":
                pol += 1
            elif slot in ("army_chief", "navy_chief", "air_chief"):
                chiefs.add(slot.split("_")[0])
        generals += "general" in ch
        admirals += "admiral" in ch
    if nation.get("leader") and not any(leaders.values()):
        r["notes"].append(f"1936 leader {nation['leader']} only in nations.toml")
    r["leaders"] = leaders
    for party in IDEOLOGIES:
        if leaders[party]:
            continue
        if party == nation.get("ruling_party", ctx["defaults"]["ruling_party"]) and nation.get("leader"):
            leaders[party].append(nation["leader"] + " (nations.toml)")
        elif party in no_leader:
            r["notes"].append(f"{party}: generated leader, {no_leader[party]}")
        else:
            r["hard"].append(f"no {party} leader and no [no_leader] reason")
    for party in no_leader:
        if party not in IDEOLOGIES:
            r["hard"].append(f"[no_leader] names {party}, which is not a party")
        elif leaders[party]:
            r["hard"].append(f"[no_leader] gives a reason for {party}, which has a leader")
    r["advisors"], r["chiefs"], r["generals"], r["admirals"] = pol, sorted(chiefs), generals, admirals
    short = chars.get("short", {})
    if pol < 4 and "advisors" not in short:
        r["soft"].append(f"{pol} political advisors (about six)")
    if "army" not in chiefs and "army_chief" not in short:
        r["soft"].append("no army chief")
    if generals < 3 and "generals" not in short:
        r["soft"].append(f"{generals} generals (three to six)")
    for key, why in short.items():
        r["notes"].append(f"short of {key}: {why}")

    # Historical events.
    hist = _load(DATA / "history" / f"{tag}.toml")
    events = hist.get("event", [])
    dated = [e for e in events if e.get("date")]
    r["events"], r["dated"] = len(events), len(dated)
    if not 3 <= len(dated) <= 6:
        r["hard"].append(f"{len(dated)} dated historical events (three to six)")
    return r


def context() -> dict:
    table = load_table()
    ideas = []
    for p in sorted((DATA / "ideas").glob("*.toml")):
        ideas += _load(p).get("idea", [])
    return {"nations": enabled_nations(table), "defaults": table["defaults"], "ideas": ideas,
            "blocs": _load(DATA / "blocs.toml"), "disputes": _load(DATA / "disputes.toml").get("disputes", {}),
            "strength": _load(DATA / "movements.toml").get("strength", {})}


def hard_problems() -> list[str]:
    """The hard requirements not met, one line each, for tools/check.py."""
    ctx = context()
    return [f"{tag}: {p} (shared-tree standard)" for tag in shared_states() for p in audit(tag, ctx)["hard"]]


def main(argv: list[str]) -> None:
    gaps_only = "--gaps" in argv
    tags = [a for a in argv if not a.startswith("--")] or shared_states()
    ctx = context()
    hard = soft = 0
    for tag in tags:
        r = audit(tag, ctx)
        hard += len(r["hard"])
        soft += len(r["soft"])
        if gaps_only and not (r["hard"] or r["soft"]):
            continue
        print(f"{tag} {r['name']} (dossier {r['dossier']})")
        if not gaps_only:
            print(f"  spirits {r['spirits']}; agenda {r['agenda'] or '-'}; disputes {', '.join(r['disputes']) or 'none'};"
                  f" events {r['dated']} dated ({r['events']} in all)")
            for party in IDEOLOGIES:
                print(f"  {party:10} {', '.join(r['leaders'][party]) or '(generated)'}")
            print(f"  advisors {r['advisors']}; chiefs {', '.join(r['chiefs']) or 'none'}; generals {r['generals']};"
                  f" admirals {r['admirals']}")
        for p in r["hard"]:
            print(f"  HARD  {p}")
        for p in r["soft"]:
            print(f"  short {p}")
        for p in r["notes"]:
            print(f"  note  {p}")
    print(f"\n{len(tags)} shared-tree states; {hard} hard gap(s), {soft} soft gap(s)")


if __name__ == "__main__":
    main(sys.argv[1:])
