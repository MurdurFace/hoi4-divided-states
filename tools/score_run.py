"""Score observer runs against the 1.0 targets.

Usage: python3 tools/score_run.py [run name or folder ...]     (default: every run in ~/.cache/divided-states/runs)

Reads what tools/observe.py wrote and marks each target: pass, FAIL, or "-" when the run stopped before it can be
judged. With several runs it also says whether the target holds in as many of them as the documents ask for. The
targets come from docs/standards.md section 3, docs/design/dynamics.md section 10 and docs/design/FED.md section 7.
"""
from __future__ import annotations

import csv
import datetime
import re
import statistics
import sys
import tomllib
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
RUNS = Path.home() / ".cache/divided-states/runs"
OUTSIDE = {"ALK", "HAW", "PAN", "PUE", "SAM", "GUM"}   # not of the lower 48
NOISE = re.compile(r"value after add_cic is negative|supported_version|super_heavy|st_give_state|st_take_state|include_locked|IRQ_kamil_shabib|TUR_nuri_demirag")
D = datetime.date
WINDOW = D(1942, 1, 1), D(1943, 1, 1)   # the dynamics targets run to 1942: judged from the first, counted to the second
LAST = D(1945, 1, 31)                      # the last day any target looks at


def date(text: str) -> datetime.date:
    y, m, d = (int(x) for x in text.split(".")[:3])
    return D(y, m, d)


def load(name: str) -> dict:
    with open(DATA / name, "rb") as fh:
        return tomllib.load(fh)


NATIONS = {t: n for t, n in load("nations.toml")["nations"].items()}
HOME = {t: len(n["states"]) for t, n in NATIONS.items() if t not in OUTSIDE}
TIERS = {t: n.get("tier") for t, n in load("blocs.toml")["nations"].items() if t not in OUTSIDE}
PROVINCES = set(load("canada.toml")["nations"]) if (DATA / "canada.toml").exists() else set()
GRADES = {k: v.get("grade") for k, v in load("disputes.toml")["disputes"].items()}


class Run:
    def __init__(self, folder: Path):
        self.name = folder.name
        self.folder = folder
        self.rows = [r | {"d": date(r["date"])} for r in self.table(folder / "summary.csv")]
        if not self.rows:
            raise SystemExit(f"{folder}: no summary.csv, or an empty one")
        self.states = [r | {"d": date(r["date"])} for r in self.table(folder / "states.csv")]
        self.blocs = [r | {"d": date(r["date"])} for r in self.table(folder / "blocs.csv")]
        self.powers = [r | {"d": date(r["date"])} for r in self.table(folder / "powers.csv")]
        # The targets are for January 1945. A run left going longer is judged on that month, not on where it ended;
        # only error.log is read to the end.
        # Only the targets of 1.8 (late_game()) look at the whole run.
        self.stopped = self.rows[-1]["d"]
        self.all_rows, self.all_states, self.all_blocs = self.rows, self.states, self.blocs
        self.rows, self.states, self.blocs = ([r for r in t if r["d"] <= LAST] for t in (self.rows, self.states, self.blocs))
        self.start, self.end = self.rows[0]["d"], self.rows[-1]["d"]
        self.log, self.has_log = [], (folder / "game.log").exists()
        if self.has_log:
            for line in (folder / "game.log").read_text(encoding="utf-8", errors="replace").splitlines():
                m = re.match(r"\[[\d:]+\]\[([\d.]+)\]: DSA-LOG\s+(?:\d+:\d+, )?\d+ \w+,? \d+ (.*)", line)
                if m:
                    day = date(m[1])
                    if self.log and day < self.log[-1][0] - datetime.timedelta(days=60):
                        self.log = []   # the game was restarted or an earlier save loaded: what came before is another run
                    self.log.append((day, m[2].strip()))
        self.all_log, self.log = self.log, [(d, x) for d, x in self.log if d <= LAST]
        err = folder / "error.log"
        self.errors = None if not err.exists() else [
            x for x in err.read_text(encoding="utf-8", errors="replace").splitlines()
            if re.search(r"dsa_|DSA_|Divided", x) and not NOISE.search(x)]

    @staticmethod
    def table(path: Path) -> list[dict]:
        if not path.exists():
            return []
        with path.open(newline="") as fh:
            return list(csv.DictReader(fh))

    def reached(self, day: datetime.date) -> bool:
        return self.end >= day

    def dead(self) -> dict[str, datetime.date]:
        """Each annexed nation of the lower 48 and the date of the first autosave without it."""
        out: dict[str, datetime.date] = {}
        for r in self.rows:
            for t in r["annexed_nations"].split():
                if t not in OUTSIDE:
                    out.setdefault(t, r["d"])
        return out

    def largest(self, by: datetime.date) -> tuple[str, float]:
        """The largest share of the lower 48's regions any nation held in an autosave up to a date."""
        best = ("", 0.0)
        total = sum(HOME.values())
        for r in self.all_rows:
            if r["d"] > by:
                break
            held = Counter(HOME)
            for change in r["states_changed_hands"].split():
                old, new = change.split("->")
                if old in HOME:
                    held[old] -= 1
                    held[new] += 1
            tag, n = held.most_common(1)[0]
            best = max(best, (tag, n / total), key=lambda x: x[1])
        return best

    def wars(self) -> list[tuple[datetime.date, str]]:
        """Dispute wars, from the autosave where each one's war flag appears or the log line that ends it, declared wars
        outside the disputes, and secession wars."""
        out, before = [], set()
        for r in self.rows:
            # A bloc that joins a dispute's war sets a second flag, <dispute>_compact_war. It is the same war.
            now = {f.removesuffix("_war") for f in r["dispute_globals"].split() if f.endswith("_war") and not f.endswith("_compact_war")}
            out += [(r["d"], w) for w in sorted(now - before)]
            before = now
        # A war can start and end between two autosaves, and then only the log shows it.
        for d, x in self.log:
            m = re.match(r"(\w+) (?:won by war|drawn)", x)
            if m and m[1] in GRADES and not any(w == m[1] and 0 <= (d - start).days <= 240 for start, w in out):
                out.append((d, m[1]))
        seen = set()
        for d, x in self.log:
            m = re.match(r"war outside the disputes declared by (\w+) on (\w+)", x)
            if m and {m[1], m[2]} <= set(NATIONS) and frozenset(m.groups()) not in seen:
                seen.add(frozenset(m.groups()))
                out.append((d, f"{m[1]} on {m[2]}"))
            m = re.match(r"secession (\w+) \d+ rises against (\w+)", x)   # a refusal alone is not a war
            if m:
                out.append((d, f"{m[1]} rising"))
            m = re.match(r"secession (\w+) (\w+) goes to war to reclaim", x)
            if m:
                out.append((d, f"{m[2]} to reclaim {m[1]}"))
        return sorted(out)

    def governments(self) -> list[tuple[datetime.date, str, str, str]]:
        """Changes of ruling party between autosaves, and how: election, force, or a focus or event."""
        last: dict[str, tuple[datetime.date, str]] = {}
        out = []
        for r in self.states:
            tag, party = r["tag"], r["ruling_party"]
            if tag not in HOME and tag != "FED" or not r["alive"] or not party:
                continue
            if tag in last and last[tag][1] != party:
                since = last[tag][0]
                near = [x for d, x in self.log if since <= d <= r["d"] and re.search(rf"\b{tag}\b", x)]
                how = "force" if any(re.match(r"coup by|strike councils", x) for x in near) else \
                    "election" if any(x.startswith("election") for x in near) else "focus or event"
                out.append((r["d"], tag, party, how))
            last[tag] = (r["d"], party)
        return out

    def bloc_losses(self) -> list[str]:
        """Living members gone from a bloc between two autosaves."""
        dead, prev, out = self.dead(), {}, []
        for d in sorted({b["d"] for b in self.blocs}):
            now = {b["faction"]: set(b["members"].split()) for b in self.blocs if b["d"] == d and b["size"] != "0"}
            for name, members in prev.items():
                for t in sorted(members - now.get(name, set())):
                    if t in NATIONS and not (t in dead and dead[t] <= d) and len(members & set(NATIONS)) > 1:
                        out.append(f"{t} {d.year}")
            prev = now
        return out

    def outcomes(self) -> Counter:
        """How the grade A and B disputes were closed, up to the end of the window."""
        found: list[tuple[datetime.date, str, str]] = []
        kinds = ((r"won by war|drawn|war ended outside", "war"), (r"won without war", "conceded"),
                 (r"Washington (?:awarded|split|mediated)|bloc ruling", "arbitration"), (r"bloc compact ordered", "compact"))
        for d, x in self.log:
            did = x.split(" ")[0]
            if GRADES.get(did) in ("A", "B"):
                for pattern, kind in kinds:
                    if re.search(pattern, x):
                        found.append((d, did, kind))
        before: set[str] = set()
        for r in self.rows:
            now = {f.removesuffix("_settled") for f in r["dispute_globals"].split() if f.endswith("_settled")}
            for did in now - before:
                if GRADES.get(did) in ("A", "B") and r is not self.rows[0] and \
                        not any(x == did and 0 <= (r["d"] - d).days <= 120 for d, x, _ in found):
                    found.append((r["d"], did, "compact"))
            before = now
        # An award is logged when made, and again a day later as won without war (accepted) or defied. It is one
        # settlement if accepted, and none if defied.
        for d, x in self.log:
            did = x.split(" ")[0]
            if "Washington awarded to" in x and (d, did, "arbitration") in found:
                after = [(e, y) for e, y in self.log if y.startswith(did + " ") and 0 <= (e - d).days <= 2]
                won = next((e for e, y in after if "won without war " + x.split()[-1] in y), None)
                if any("defied Washington" in y for _, y in after):
                    found.remove((d, did, "arbitration"))
                elif won and (won, did, "conceded") in found:
                    found.remove((won, did, "conceded"))
        return Counter(kind for d, _, kind in found if d < WINDOW[1])


def alive_past_1938(r: Run) -> set[str]:
    # A state that accepted Washington's offer to enter the Union was not lost (Delaware, North Dakota and Montana in 1.5j and 1.5l).
    entered = {x.split()[-1] for _, x in r.log if x.startswith("admitted to the Union")}
    return {t for t, tier in TIERS.items() if tier in (4, 5) and t != "FED"
            and not (t in r.dead() and r.dead()[t] < D(1939, 1, 1) and t not in entered)}


def path_roots() -> dict[str, str]:
    """The root of each political path, and the government it suits."""
    import random_ai
    return {f["id"]: gov for path in sorted(DATA.glob("focus/*.toml")) for f, gov in random_ai.path_roots(tomllib.loads(path.read_text())["focus"])}


def judge(r: Run) -> list[tuple[str, str, bool | None, str]]:
    """(target, how many runs it is asked of, did this run meet it, detail)"""
    out = []

    def add(what: str, need: str, ready: bool, ok: bool, detail: str) -> None:
        out.append((what, need, bool(ok) if ready else None, detail))
    dead, wars, gov = r.dead(), r.wars(), r.governments()
    mid37, from_start = D(1937, 7, 1), r.start < D(1937, 1, 1)
    early = [f"{t} {d}" for t, d in dead.items() if d < mid37]
    add("No state annexed before July 1937", "most", from_start and r.reached(mid37), not early, ", ".join(early) or "none")
    weak = {t for t, n in TIERS.items() if n in (4, 5) and t != "FED"}
    lost = weak - alive_past_1938(r)
    add("Tier 4 and 5 states alive past 1938", "each half", from_start and r.reached(D(1939, 1, 1)), not lost, f"lost: {', '.join(sorted(lost)) or 'none'}")
    tag, share = r.largest(D(1940, 1, 31))
    add("No state holds a quarter of the lower 48 by 1940", "most", from_start and r.reached(D(1940, 1, 1)), share <= 0.25, f"{tag} {share:.0%}")
    early = [w for d, w in wars if d < mid37]
    add("No war between states before July 1937", "most", from_start and r.reached(mid37), not early, ", ".join(early) or "none")
    until = min(r.end, WINDOW[1])
    years = max((until - mid37).days / 365, 0.1)
    n = sum(d < WINDOW[1] for d, _ in wars)
    add("About two to four wars a year from mid-1937 to 1942", "most", from_start and r.reached(WINDOW[0]), 1.0 <= n / years <= 4.5,
        f"{n} wars, {n / years:.1f} a year")
    g = [x for x in gov if x[0] < WINDOW[1]]
    forced = [x for x in g if x[3] == "force"]   # elections are free to change governments as often as they like
    add("One to eight changes of government by force", "most", from_start and r.reached(WINDOW[0]) and r.has_log,
        1 <= len(forced) <= 8, f"{len(forced)}: {', '.join(f'{t} {p[:4]}' for _, t, p, _ in forced) or 'none'}; "
        f"not counted: {', '.join(f'{t} {p[:4]} ({h})' for _, t, p, h in g if h != 'force') or 'none'}")
    losses = r.bloc_losses()
    add("A bloc breaks or loses a member", "most", from_start and r.reached(WINDOW[0]), bool(losses), ", ".join(losses[:8]) or "none")
    o = r.outcomes()
    peaceful, total = o["compact"] + o["arbitration"], sum(o.values())
    add("A quarter of A and B disputes settled by compact or arbitration", "most", from_start and r.reached(WINDOW[0]) and r.has_log and total > 0,
        total and peaceful / total >= 1 / 4, ", ".join(f"{k} {v}" for k, v in o.items()) or "none closed")
    legit = [float(x["fed_legitimacy"]) for x in r.rows if x["fed_legitimacy"]]
    top = max(legit, default=0)
    add("Washington survives 1936", "most", from_start and r.reached(D(1937, 1, 1)), not ("FED" in dead and dead["FED"] < D(1937, 1, 1)),
        f"gone {dead['FED']}" if "FED" in dead else "alive")
    add("Washington reaches 40 legitimacy", "some", (from_start and r.reached(WINDOW[0])) or top >= 40, top >= 40, f"highest {top:.0f}")
    fed = Counter(HOME)
    for change in r.rows[-1]["states_changed_hands"].split():
        old, new = change.split("->")
        if old in HOME:
            fed[old] -= 1
            fed[new] += 1
    share = fed["FED"] / sum(HOME.values())
    add("Washington does not reunify the country", "nearly all", from_start and r.reached(WINDOW[0]), share < 0.9, f"holds {share:.0%} at the end")
    # Consolidation (docs/design/federation.md section 6).
    late = D(1945, 1, 1)
    joined = [m[2] for _, x in r.log for m in [re.match(r"entered the federation of (\w+) (\w+)", x)] if m]
    add("At least two states enter a federation by 1945", "most", from_start and r.reached(late) and r.has_log, len(joined) >= 2,
        f"{len(joined)}: {', '.join(joined) or 'none'}; proposed {sum(x.startswith('federation proposed') for _, x in r.log)} times")
    left = len(set(HOME) - set(dead))
    add("Fifteen to thirty-two states left in 1945", "most", from_start and r.reached(late), 15 <= left <= 32, f"{left}")
    tag, share = r.largest(D(1945, 1, 31))
    limit = 1 / 3 if tag == "FED" else 0.25   # Washington may come back as a rival (docs/testing/testing_1_4.md)
    add("No state holds a quarter of the lower 48 by 1945, or Washington a third", "most", from_start and r.reached(late), share <= limit,
        f"{tag} {share:.0%}")
    risings = [w for _, w in wars if w.endswith("rising")]
    add("Two secession wars at most", "most", from_start and r.reached(WINDOW[0]) and r.has_log, len(risings) <= 2, ", ".join(risings) or "none")
    # A peace conference of the base game can set a beaten state up again under a temporary tag (D11), without an annexation.
    again = {m[1] for x in r.rows for m in re.finditer(r"\b(\w+)->D\d\d\b", x["states_changed_hands"])}
    unexplained = [t for t in dead if t != "FED" and t not in again and not any(re.search(r"annex|admitted to the Union", x) and re.search(rf"\b{t}\b", x) for _, x in r.log)]
    add("Every annexation is explained in the log", "all", from_start and r.has_log and bool(dead), not unexplained, ", ".join(unexplained) or "all explained")
    last = {x["tag"]: int(x.get("focuses") or 0) for x in r.states if x["d"] == r.end and x["alive"] and x["tag"] in HOME}
    middle = statistics.median(last.values()) if last else 0
    slow = sorted(t for t, k in last.items() if k < middle * 0.6)
    add("No state's AI is stuck in its focus tree", "all", bool(last) and r.reached(D(1938, 1, 1)), not slow,
        f"median {middle:.0f} focuses; behind: " + (", ".join(f"{t} {last[t]}" for t in slow) or "none"))
    # The Canadian provinces (docs/testing/testing_1_2.md). A run from before 1.2 has none.
    provinces = [x for x in r.powers if x["tag"] in PROVINCES]
    done = {how: [f"{m[1]} {d}" for d, x in r.log for m in [re.match(rf"confederation (\w+) {how}", x)] if m and d < D(1941, 1, 1)]
            for how in ("wary", "left", "signed", "returned")}
    early = r.folder / "first_week.log"   # a background run starts twice, and the provinces are rolled for in the first
    if early.exists():
        done["wary"] += re.findall(r"confederation (\w+) wary", early.read_text(errors="replace"))
    told = "; ".join(f"{how}: {', '.join(v) or 'none'}" for how, v in done.items())
    ready = bool(provinces) and from_start and r.reached(D(1941, 1, 1)) and r.has_log
    add("One to five provinces leave Confederation by 1941", "most", ready, 1 <= len({x[:3] for x in done["left"]}) <= 5, told)
    add("At least two provinces sign new terms by 1941", "most", ready, len({x[:3] for x in done["signed"]}) >= 2, f"{len(done['signed'])}")
    # Parts of a province that ask to go (docs/design/canada_breakaways.md). A run from before 1.2.1 has none.
    parts = {how: [f"{m[1]} {d}" for d, x in r.log for m in [re.match(rf"breakaway {words}", x)] if m] for how, words in (
        ("asked", r"(\w+) asks"), ("left", r"\w+ lets (\w+) go"), ("home rule", r"\w+ grants (\w+) home rule"), ("refused", r"\w+ refuses (\w+)"))}
    add("At most three parts of a province break away by 1945", "most", bool(provinces) and from_start and r.reached(late) and r.has_log,
        len(parts["left"]) <= 3, "; ".join(f"{how}: {', '.join(v) or 'none'}" for how, v in parts.items()))
    # A province that voted itself into a Prairie Union is gone, though its row stays in powers.csv.
    merged = {m[1] for _, x in r.log for m in [re.match(r"entered the Prairie Union of \w+ (\w+)", x)] if m}
    last = {x["tag"]: int(x["focuses"]) for x in provinces if x["d"] <= r.end and x["tag"] not in merged}
    middle = statistics.median(last.values()) if last else 0
    slow = sorted(t for t, k in last.items() if k < middle * 0.6)
    add("No province's AI is stuck in its focus tree", "all", bool(last) and r.reached(D(1938, 1, 1)), not slow,
        f"median {middle:.0f} focuses; behind: " + (", ".join(f"{t} {last[t]}" for t in slow) or "none"))
    # World News pop-ups (docs/design/headlines.md). A run from before 1.2.1 has none.
    news = [m.groups() for _, x in r.log for m in [re.match(r"headline (\w+) about (\w+)", x)] if m]
    kinds = Counter(kind for kind, _ in news)
    add("Ten to twenty-four headlines by 1945", "most", bool(news) and from_start and r.reached(late), 10 <= len(news) <= 24,
        f"{len(news)}: " + ", ".join(f"{k} {n}" for k, n in kinds.most_common()) if news else "none logged")
    # The common front (docs/design/common_front.md). Any number is right; every second year or more would end the wars between the states.
    front = [x[7:] for _, x in r.log if x.startswith("front: ")]
    calls = [x for x in front if x.startswith("alarm")]
    if calls:
        ends = Counter(x.split(" by ")[0] for x in front if x.startswith(("won", "fell apart", "ended by", "over before")))
        add("At most four alarms over an overseas army", "most", from_start and r.reached(late), len(calls) <= 4,
            f"{len(calls)}: {', '.join(x.split(', ')[1].split()[0] for x in calls)}; joined {sum(x.endswith(' joins') and 'breaks' not in x for x in front)}; "
            + (", ".join(f"{k} {n}" for k, n in ends.items()) or "not over"))
    twice = [f"{k} {t} x{n}" for (k, t), n in Counter(x for x in news if x[0] not in ("takeover", "bloc_war", "claim_war", "congress")).items() if n > 1]
    add("No headline is printed twice", "all", bool(news), not twice, ", ".join(twice) or "none")
    # The four political paths, which a fault in their weights can close without another sign (run 1.4b).
    roots = path_roots()
    took = {}
    for row in r.states:
        if row["current_focus"] in roots:
            took.setdefault(row["tag"], roots[row["current_focus"]])
    add("At least thirty countries take a political path by 1939", "all", from_start and r.reached(D(1939, 1, 1)), len(took) >= 30,
        f"{len(took)}: " + ", ".join(f"{k} {n}" for k, n in Counter(took.values()).most_common()))
    # The world (docs/design/world.md section 6).
    foes = {}
    for x in r.powers:
        for foe in x["at_war_with"].split():
            foes.setdefault((x["tag"], foe), x["d"])
    if r.powers:
        first = min((d for (a, b), d in foes.items() if a == "GER" and b in ("ENG", "FRA")), default=None)
        poland = foes.get(("GER", "POL"))
        answer = next((m[1] for _, x in r.log for m in [re.match(r"Germany in 1937: (.*)", x)] if m), "not logged")
        add("A general war in Europe begins between 1938 and 1941", "most", from_start and r.reached(D(1942, 1, 1)),
            first is not None and D(1938, 1, 1) <= first < D(1942, 1, 1), f"{first}; Poland {poland}; Germany's answer: {answer}")
        add("Japan never declares war on the old USA", "all", True, ("JAP", "USA") not in foes, str(foes.get(("JAP", "USA"), "none")))
    drawn = Counter(m[1] for _, x in r.log for m in [re.match(r"random AI: \w+ wants (\w+)", x)] if m)
    print("Historical AI: " + ("off; agendas " + ", ".join(f"{k} {n}" for k, n in drawn.most_common()) if drawn else "on"))
    late_game(r, add, from_start)
    e = r.errors or []
    add("No Divided States errors in error.log", "all", r.errors is not None, not e, f"{len(e)} lines" + (f", first: {e[0][:140]}" if e else ""))
    return out


def late_game(r: Run, add, from_start: bool) -> None:
    """The targets of 1.8 (docs/design/long_game.md section 10), for a run left going past 1945. A run from before 1.8 has none."""
    lines = [(d, x.removeprefix("long game: ")) for d, x in r.all_log if x.startswith("long game: ")]
    ran = lambda day: bool(lines) and from_start and r.stopped >= day
    claims = [(d, m[1]) for d, x in lines for m in [re.match(r"(\w+) claimed the succession", x)] if m]
    by48 = sorted({t for d, t in claims if d < D(1948, 1, 1)})
    add("Two to six states claim the succession by 1948", "most", ran(D(1948, 1, 1)), 2 <= len(by48) <= 6, ", ".join(by48) or "none")
    wars = [f"{m[1]} on {m[2]} {d}" for d, x in lines for m in [re.match(r"(\w+) went to war with (\w+) over the Union", x)] if m]
    ends = [f"{x} {d}" for d, x in lines if "lost the war over the claim" in x or "Continental Congress" in x]
    add("One to four wars over a claim by 1955", "most", ran(D(1955, 1, 1)), 1 <= len(wars) <= 4, "; ".join(wars + ends) or "none")
    power = [float(x["political_power"]) for x in r.all_states if x["d"] == D(1948, 1, 1) and x["alive"] and x["tag"] in HOME]
    add("Median unspent political power under 400 in January 1948", "most", ran(D(1948, 1, 1)) and bool(power),
        bool(power) and statistics.median(power) < 400, f"{statistics.median(power):.0f}" if power else "no autosave")
    tag, share = r.largest(D(1955, 1, 1))
    add("No state holds a third of the lower 48 by 1955", "most", ran(D(1955, 1, 1)), share <= 1 / 3, f"{tag} {share:.0%}")
    two = sorted({str(d) for (d, f), n in Counter((x["d"], x["faction"]) for x in r.all_blocs if x["faction"].startswith("Union Compact")).items() if n > 1})
    add("One Union Compact at a time", "all", bool(lines), not two, f"two at once on {two[0]}" if two else "never two")


NEED = {"most": 0.5, "some": 0.0, "nearly all": 0.95, "all": 1.0}


def main() -> None:
    if sys.argv[1:2] in (["-h"], ["--help"]):
        print(__doc__)
        return
    folders = [Path(a) if Path(a).is_dir() else RUNS / a for a in sys.argv[1:]] or sorted(p for p in RUNS.glob("*") if p.is_dir())
    if not folders:
        raise SystemExit(f"No runs in {RUNS}. Record one with tools/observe.py.")
    runs = [Run(f) for f in folders]
    results = []
    for r in runs:
        print(f"\n{r.name}: {r.start} to {r.end}, {len(r.rows)} autosaves" + ("" if r.has_log else ", no game.log")
              + (f"; ran on to {r.stopped}, not scored" if r.stopped > r.end else ""))
        res = judge(r)
        results.append(res)
        for what, _, ok, detail in res:
            print(f"  {'-   ' if ok is None else 'pass' if ok else 'FAIL'}  {what}: {detail}")
    if len(runs) < 2:
        print("\n1.0 asks for five runs to 1945; one run cannot settle a target that is asked of most runs.")
        return
    print(f"\nAll {len(runs)} runs" + ("" if sum(r.reached(D(1944, 12, 1)) for r in runs) >= 5 else " (1.0 asks for five to 1945)"))
    for i, (what, need, _, _) in enumerate(results[0]):
        marks = [res[i][2] for res in results if res[i][2] is not None]
        if not marks:
            verdict = "-   "
        elif need == "each half":
            judged = [r for r, res in zip(runs, results) if res[i][2] is not None]
            count = Counter(t for r in judged for t in alive_past_1938(r))
            bad = [t for t, n in TIERS.items() if n in (4, 5) and t != "FED" and count[t] < len(judged) / 2]
            verdict, what = ("FAIL" if bad else "pass"), what + (f" (under half: {', '.join(bad)})" if bad else "")
        else:
            share = sum(marks) / len(marks)
            verdict = "pass" if (share > NEED[need] if need in ("most", "some") else share >= NEED[need]) else "FAIL"
        print(f"  {verdict}  {what}: {sum(marks)} of {len(marks)} runs, asked of {"half, state by state" if need == "each half" else need}")


if __name__ == "__main__":
    main()
