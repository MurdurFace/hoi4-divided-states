"""Watch the game's autosave during an observer run and record what the scorer needs.

Usage: python3 tools/observe.py <run name> [--game DIR] [--saves DIR] [--out DIR] [--once]

Writes to ~/.cache/divided-states/runs/<run name>/ (or --out):
  summary.csv   one row per autosave: Washington, the Compact, wars, annexed states, regions that changed hands
  states.csv    one row per nation per autosave: government, stability, movements, focuses finished
  blocs.csv     one row per faction per autosave
  powers.csv    one row per great or Pacific power, and per Canadian province, per autosave: government, faction, wars,
                focuses finished, our flags
  events.txt    Divided States events, the first time each is seen fired
  game.log, error.log   copies of the game's own logs, refreshed with each autosave (the game wipes its own at start)
--game is the game's user folder, for a game started with a folder of its own (-userdir).
--once reads the autosave that is there now and stops. Saves must be plain text (not Ironman). It only reads the
game's files and never copies a save. Score the result with tools/score_run.py; docs/testing/testing_1_0.md is the plan.
"""
import argparse
import csv
import re
import time
from pathlib import Path

GAME = Path.home() / ".local/share/Paradox Interactive/Hearts of Iron IV"
LOG_LIMIT = 20_000_000   # bytes kept of each game log
IDEOS = ["democratic", "neutrality", "fascism", "communism"]
MOVES = ["share_our_wealth", "social_justice", "farmer_labor", "production_for_use", "townsend",
         "industrial_unions", "business_federation", "veterans_legions", "far_right", "communist_left",
         "civil_rights", "technocracy", "black_self_determination", "mexican_american_rights", "native_sovereignty",
         "pacific_labor", "nazi_boycott"]
POWERS = ["JAP", "CHI", "PHI", "PRC", "HOL", "INS", "ENG", "FRA", "GER", "ITA", "SOV", "USA",
          "CAN", "ONT", "QUE", "ABA", "SKW", "MNB", "BCL", "NVS", "NBR", "PEI", "NFL",
          "MEX", "BRA", "ARG", "CUB", "PAN"]   # powers.csv

TAG_RE = re.compile(r"\n\t([A-Z][A-Z0-9]{2})=\{")
DSP_RE = re.compile(r"\b(dsa_dsp_\w+?_(?:press|standoff|young|war|truce_wait|settled|attacker|no_surrender))=")
WAR_RE = re.compile(r'war_relation=\{\s*first="(\w+)"\s*second="(\w+)"')
FOCUS_RE = re.compile(r"\n\t\tfocus=\{(.*?)\n\t\t\}", re.S)
NATIONS = Path(__file__).resolve().parent.parent / "data" / "nations.toml"


def faction_name(block: str) -> str:
    """Its own name, or for the base game's alliances, which have none in the save, their template's. Spymasters have names too, further in."""
    own = re.search(r'(?m)^\tname="([^"]*)"', block) or re.search(r'(?m)^\ttemplate="(?:faction_template_)?([^"]*)"', block)
    return own[1] if own else ""


def home_states():
    """state id -> the nation it starts with, from the mod's data."""
    import tomllib
    with NATIONS.open("rb") as fh:
        d = tomllib.load(fh)
    nations = d.get("nations", d)
    return {sid: tag for tag, n in nations.items() if isinstance(n, dict) for sid in n.get("states", [])}


HOME = home_states()


def state_owners(text):
    start = text.find("\nstates={")
    out = {}
    for m in re.finditer(r'\n\t(\d+)=\{\n(?:\t\t[^\n]*\n){0,400}?\t\towner="(\w+)"', text[start:start + 60_000_000]):
        sid = int(m.group(1))
        if sid in HOME:
            out[sid] = m.group(2)
        if len(out) == len(HOME):
            break
    return out


def global_flags(text):
    start = text.find("\nflags={")
    end = text.find("\n}", start)
    return sorted(set(DSP_RE.findall(text[start:end]))) if start >= 0 else []


def countries(text):
    start = text.find("\ncountries={")
    end = text.find("\nfaction={", start)
    if end < 0:
        end = text.find("\nstrategic_air={", start)
    sect = text[start:end]
    marks = list(TAG_RE.finditer(sect))
    for a, b in zip(marks, marks[1:] + [None]):
        yield a.group(1), sect[a.end(): b.start() if b else len(sect)]


def fnum(pattern, block):
    m = re.search(pattern, block)
    return round(float(m.group(1)), 2) if m else ""


def parse(text):
    date = re.search(r'\ndate="([^"]+)"', text).group(1)
    player = re.search(r'\nplayer="([^"]*)"', text)
    fired = sorted(set(re.findall(r"id=(dsa_\w+\.\d+)", text[:text.find("\npending_events=")])))
    states, fed = [], {}
    for tag, b in countries(text):
        if "dsa_mv_" not in b and tag != "FED":
            continue
        pol = re.search(r"\n\t\tpolitics=\{(.*?)\n\t\t\}", b, re.S)
        pol = pol.group(1) if pol else ""
        pops = dict(re.findall(r"(democratic|communism|fascism|neutrality)=\{[^{}]*?popularity=([\d.]+)", pol))
        demand = re.search(r'dsa_movement_demand_pending=\{[^}]*?date="([^"]+)"', b)
        row = {
            "date": date, "tag": tag,
            "ruling_party": (re.search(r"ruling_party=(\w+)", pol) or [None, ""])[1],
            "stability": fnum(r"\n\t\tstability=([\d.]+)", b),
            "political_power": fnum(r"\n\t\t\tpolitical_power=(-?[\d.]+)", b),
            **{f"pop_{i}": round(float(pops[i]), 1) if i in pops else "" for i in IDEOS},
            **{m: fnum(rf"\bdsa_mv_{m}=([-\d.]+)", b) for m in MOVES},
            "focuses": len(re.findall(r'\bcompleted="', focus[1])) if (focus := FOCUS_RE.search(b)) else 0,
            "current_focus": (re.search(r'current="([^"]*)"', focus[1]) or [None, ""])[1] if focus else "",
            "recognises_fed": "yes" if "dsa_recognises_washington" in b else "",
            "demand_flag_date": demand.group(1) if demand else "",
            "cosmetic_tag": (re.search(r'cosmetic_tag="([^"]*)"', b) or [None, ""])[1],
            "dispute_flags": " ".join(sorted({f.replace("dsa_dsp_", "") for f in DSP_RE.findall(b)})),
        }
        states.append(row)
        if tag == "FED":
            fed = row | {"legitimacy": fnum(r"\bdsa_fed_legitimacy=([-\d.]+)", b)}
    compact = ""
    for f in re.finditer(r"\nfaction=\{(.*?)\n\}", text, re.S):
        mem = re.search(r"members=\{([^}]*)\}", f.group(1))
        mem = re.findall(r'"(\w+)"', mem.group(1)) if mem else []
        if "FED" in mem:
            compact = " ".join(mem)
    owners = state_owners(text)
    holders = set(owners.values())
    for s in states:
        s["alive"] = "yes" if s["tag"] in holders else ""
    tags = {s["tag"] for s in states if s["alive"]}
    taken = sorted(f"{HOME[sid]}->{o}" for sid, o in owners.items() if o != HOME[sid])
    dead = sorted({HOME[sid] for sid in HOME} - holders)
    wars = sorted({" v ".join(sorted(w)) for w in WAR_RE.findall(text) if w[0] in tags and w[1] in tags})
    nondem = [s["tag"] + ":" + s["ruling_party"] for s in states if s["ruling_party"] not in ("democratic", "")]
    flat = [(s[m], s["tag"], m) for s in states for m in MOVES if s[m] != ""]
    top = max(flat) if flat else ("", "", "")
    summary = {
        "date": date, "player": player.group(1) if player else "",
        "fed_legitimacy": fed.get("legitimacy", ""), "fed_stability": fed.get("stability", ""),
        "fed_ruling": fed.get("ruling_party", ""), "fed_cosmetic_tag": fed.get("cosmetic_tag", ""),
        "compact_members": compact, "compact_size": len(compact.split()) if compact else 0,
        "states_recognising_fed": sum(1 for s in states if s["recognises_fed"]),
        "demands_pending": " ".join(s["tag"] for s in states if s["demand_flag_date"]),
        "non_democratic_govs": " ".join(nondem),
        "strongest_movement": f"{top[1]} {top[2]} {top[0]}",
        "state_wars": " | ".join(wars),
        "annexed_nations": " ".join(dead),
        "states_changed_hands": " ".join(taken),
        "dispute_globals": " ".join(f.replace("dsa_dsp_", "") for f in global_flags(text)),
        "pressing": " ".join(f"{s['tag']}:{s['dispute_flags']}" for s in states if s["dispute_flags"]),
        "dsa_events_fired": " ".join(fired),
    }
    return summary, states, fired


def blocs(text, states):
    """One row per faction: its members, and how many Washington recognisers sit in each (blocs.csv)."""
    date = re.search(r'\ndate="([^"]+)"', text).group(1)
    rec = {s["tag"] for s in states if s["recognises_fed"] and s.get("alive")}
    rows, inside = [], set()
    for f in re.finditer(r"\nfaction=\{(.*?)\n\}", text, re.S):
        mem = re.search(r"members=\{([^}]*)\}", f.group(1))
        mem = re.findall(r'"(\w+)"', mem.group(1)) if mem else []
        name = faction_name(f.group(1))
        inside.update(mem)
        rows.append({"date": date, "faction": name, "members": " ".join(mem), "size": len(mem),
                     "recognising_fed": " ".join(sorted(t for t in mem if t in rec))})
    rows.append({"date": date, "faction": "(no bloc)", "members": "", "size": 0,
                 "recognising_fed": " ".join(sorted(rec - inside))})
    return rows


def powers(text):
    """One row per country in POWERS: its party, faction, wars and Divided States flags (powers.csv)."""
    date = re.search(r'\ndate="([^"]+)"', text).group(1)
    faction = {}
    for f in re.finditer(r"\nfaction=\{(.*?)\n\}", text, re.S):
        mem = re.search(r"members=\{([^}]*)\}", f.group(1))
        name = faction_name(f.group(1))
        faction |= {t: name for t in re.findall(r'"(\w+)"', mem.group(1) if mem else "")}
    wars = WAR_RE.findall(text)
    start = text.find("\ncountries={")
    marks = list(TAG_RE.finditer(text, start))
    rows = []
    for m, nxt in zip(marks, marks[1:] + [None]):
        if m[1] not in POWERS or any(r["tag"] == m[1] for r in rows):
            continue
        b = text[m.end():nxt.start() if nxt else m.end() + 5_000_000]
        rows.append({"date": date, "tag": m[1],
                     "ruling_party": (re.search(r"ruling_party=(\w+)", b) or [None, ""])[1],
                     "faction": faction.get(m[1], ""),
                     "at_war_with": " ".join(sorted({y if x == m[1] else x for x, y in wars if m[1] in (x, y)})),
                     "focuses": len(re.findall(r'\bcompleted="', focus[1])) if (focus := FOCUS_RE.search(b)) else 0,
                     "flags": " ".join(sorted(set(re.findall(r"\n\t+(dsa_\w+)=\{", b)) - {"dsa_mv"}))[:600]})
    return rows


def append(path, rows):
    new = not path.exists()
    with path.open("a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        if new:
            w.writeheader()
        w.writerows(rows)


def copy_logs(out, game):
    for name in ("game.log", "error.log"):
        src = game / "logs" / name
        if src.exists():
            with src.open("rb") as fh:
                (out / name).write_bytes(fh.read(LOG_LIMIT))


def record(text, out, seen_events, game):
    summary, states, fired = parse(text)
    append(out / "summary.csv", [summary])
    if states:
        append(out / "states.csv", states)
        append(out / "blocs.csv", blocs(text, states))
        if (rows := powers(text)):
            append(out / "powers.csv", rows)
    new = [e for e in fired if e not in seen_events]
    if new:
        with (out / "events.txt").open("a") as fh:
            fh.write(f"{summary['date']}: {' '.join(new)}\n")
        seen_events.update(new)
    copy_logs(out, game)
    print(f"{time.strftime('%H:%M:%S')} {summary['date']} legitimacy={summary['fed_legitimacy']} "
          f"compact={summary['compact_size']} annexed=[{summary['annexed_nations']}] wars=[{summary['state_wars']}] "
          f"disputes=[{summary['dispute_globals']}]", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run")
    ap.add_argument("--game", type=Path, default=GAME)
    ap.add_argument("--saves", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--once", action="store_true")
    args = ap.parse_args()
    save = (args.saves or args.game / "save games") / "autosave.hoi4"
    out = args.out or Path.home() / ".cache/divided-states/runs" / args.run
    if (out / "summary.csv").exists():
        raise SystemExit(f"{out} already holds a run; give this one another name")
    out.mkdir(parents=True, exist_ok=True)
    seen_events, last_sig = set(), None
    if args.once:
        record(save.read_text(encoding="utf-8", errors="replace"), out, seen_events, args.game)
        return
    if save.exists():   # skip the autosave left over from an earlier game
        last_sig = (save.stat().st_mtime, save.stat().st_size)
    print(f"Watching {save}, writing to {out}", flush=True)
    while True:
        try:
            st = save.stat()
            sig = (st.st_mtime, st.st_size)
            if sig != last_sig:
                time.sleep(5)   # the game may still be writing it
                st2 = save.stat()
                if (st2.st_mtime, st2.st_size) != sig:
                    continue
                text = save.read_text(encoding="utf-8", errors="replace")
                last_sig = sig
                if text.startswith("HOI4txt"):
                    record(text, out, seen_events, args.game)
                else:
                    print("Autosave is not plain text (binary or Ironman); skipping", flush=True)
        except FileNotFoundError:
            pass
        except Exception as exc:  # keep watching through one bad read
            print(f"error: {exc!r}", flush=True)
            time.sleep(10)
        time.sleep(5)


if __name__ == "__main__":
    main()
