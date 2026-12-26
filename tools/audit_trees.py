"""Play each focus tree on paper, many times, and compare what the states get out of it.

Usage: python3 tools/audit_trees.py [TAG ...] [--runs 60] [--until 1945]

For every nation it takes the generated tree, follows the AI's weights (a weighted draw, as the game does), and counts
the focuses finished, the factories, research bonuses and claims gained, and the days with nothing to take. Triggers
it cannot know on paper (wars, blocs, another country's flags) are answered twice: all "no", then all "yes". A tree
whose AI runs dry with every answer "no" depends on events that may never happen.

The budgets are docs/standards.md section 3. This is a comparison, not a forecast: only an observer run is that.
Does not need the game. Prints a table; findings are marked with *.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import datetime
import os
import random
import statistics
import sys
import tomllib
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from check_script import parse  # noqa: E402
from breakaways import load as load_breakaways  # noqa: E402
from canada import load as load_canada  # noqa: E402
from common import DATA, IDEOLOGIES, MOD  # noqa: E402
from secessions import load as load_secessions  # noqa: E402

PROVINCES = load_canada()["nations"] | load_breakaways()["nations"]   # the breakaways are played from 1936 here too
# Nations that exist only once a region leaves a state, if they have their own tree. On paper they start in 1938, as tier 5.
BREAKAWAYS = {t: n | {"start": "1938.1.1"} for t, n in load_secessions().items() if (DATA / "focus" / f"{t}.toml").exists()}

FACTORIES = {"industrial_complex", "arms_factory", "dockyard"}
BUDGET = {1: (6, 8), 2: (7, 9), 3: (8, 10), 4: (8, 10), 5: (6, 8)}
RESEARCH = {1: 6, 2: 6, 3: 7, 4: 7, 5: 8}
COMPARE = {"lt~": lambda a, b: a < b, "gt~": lambda a, b: a > b}


def read(folder: str) -> list:
    out = []
    for f in sorted((MOD / folder).glob("*.txt")):
        # parse() drops the operator, so mark the comparison in the value before it is read
        text = f.read_text(encoding="utf-8-sig")
        text = text.replace(" < ", " = lt~").replace(" > ", " = gt~")
        out += parse(text)
    return out


def split(value: str) -> tuple[str, str]:
    return (value[:3], value[3:]) if value[:3] in COMPARE else ("=", value)


def date(text: str) -> datetime.date:
    y, m, d = (text.strip('"').split(".") + ["1", "1"])[:3]
    return datetime.date(int(y), int(m), int(d))


class Game:
    """One nation on paper. Triggers answer True, False or None (unknown)."""

    def __init__(self, tag: str, nation: dict, world: "World"):
        self.tag, self.w = tag, world
        pops = nation.get("popularities", world.defaults["popularities"])
        self.gov = nation.get("ruling_party", "democratic")
        self.pop = {i: pops.get(i, 0) / 100 for i in IDEOLOGIES}
        self.flags, self.done, self.ideas = set(), set(), set()
        self.day = date(nation.get("start", "1936.1.1"))
        self.factories = self.research = self.claims = 0

    def all(self, block: list) -> bool | None:
        got = [self.test(k, v) for k, v in block]
        return False if False in got else None if None in got else True

    def test(self, k: str, v) -> bool | None:
        if k == "OR":
            got = [self.test(a, b) for a, b in v]
            return True if True in got else None if None in got else False
        if k == "NOT":
            got = [self.test(a, b) for a, b in v]   # as in the game, true only if nothing inside it is true
            return False if True in got else None if None in got else True
        if k == "AND":
            return self.all(v)
        if k == "custom_trigger_tooltip":
            return self.all([x for x in v if x[0] != "tooltip"])
        if k == "tooltip":
            return True
        if k == "always":
            return v == "yes"
        if k in ("tag", "original_tag"):
            return v == self.tag
        if k == "has_government":
            return v == self.gov
        if k == "has_completed_focus":
            return v in self.done
        if k == "date":
            op, d = split(v)
            return COMPARE.get(op, lambda a, b: a == b)(self.day, date(d))
        if k in IDEOLOGIES and isinstance(v, str):
            op, n = split(v)
            return COMPARE[op](self.pop[k], float(n)) if op in COMPARE else None
        if k == "has_country_flag" and isinstance(v, str):
            return True if v in self.flags else None if v in self.w.event_flags else False
        if k == "has_idea":
            return True if v in self.ideas else None
        if k in self.w.triggers and v in ("yes", "no"):
            got = self.all(self.w.triggers[k])
            return got if v == "yes" or got is None else not got
        return None

    def run(self, block: list, scale: int = 1, depth: int = 0) -> None:
        taken = False
        for k, v in block:
            if k in ("if", "else_if", "else"):
                if k == "if":
                    taken = False
                if taken:
                    continue
                limit = next((b for a, b in v if a == "limit"), [])
                if self.all(limit) is not False:
                    taken = True
                    self.run([x for x in v if x[0] != "limit"], scale, depth)
            elif k == "add_building_construction" or k == "add_offsite_building":
                b = dict(v)
                if b.get("type") in FACTORIES:
                    self.factories += int(b.get("level", 1))
            elif k in ("add_tech_bonus", "add_doctrine_cost_reduction"):
                self.research += int(dict(v).get("uses", 1))
            elif k in ("add_state_claim", "add_claim_by", "add_state_core"):
                self.claims += 1
            elif k == "add_popularity":
                b = dict(v)
                if b.get("ideology") in self.pop and b["popularity"].replace(".", "").replace("-", "").isdigit():
                    i, x = b["ideology"], float(b["popularity"])
                    new = min(1.0, max(0.0, self.pop[i] + x))
                    rest = 1 - self.pop[i]
                    for j in self.pop:
                        if j != i:
                            self.pop[j] *= (1 - new) / rest if rest else 0
                    self.pop[i] = new
            elif k == "set_politics":
                self.gov = dict(v).get("ruling_party", self.gov)
            elif k == "set_country_flag":
                self.flags.add(v if isinstance(v, str) else dict(v).get("flag"))
            elif k == "clr_country_flag":
                self.flags.discard(v)
            elif k == "add_ideas":
                self.ideas |= {v} if isinstance(v, str) else {a for a, _ in v}
            elif k == "remove_ideas":
                self.ideas -= {v} if isinstance(v, str) else {a for a, _ in v}
            elif k in self.w.effects and v == "yes" and depth < 4:
                self.run(self.w.effects[k], scale, depth + 1)
            elif isinstance(v, list) and k not in ("limit", "effect_tooltip", "random_list", "country_event") \
                    and not (len(k) == 3 and k.isupper() and k != self.tag) and "country" not in k and "neighbor" not in k:
                self.run([x for x in v if x[0] != "limit"], scale, depth)


class World:
    def __init__(self):
        self.triggers = {k: v for k, v in read("common/scripted_triggers") if isinstance(v, list)}
        self.effects = {k: v for k, v in read("common/scripted_effects") if isinstance(v, list)}
        self.trees, self.shared = {}, {}
        for k, v in read("common/national_focus"):
            if k == "focus_tree":
                self.trees[dict(v)["id"]] = v
            elif k == "shared_focus":
                self.shared[dict(v)["id"]] = v
        self.defaults = tomllib.loads((DATA / "nations.toml").read_text(encoding="utf-8"))["defaults"]
        self.event_flags: set[str] = set()   # flags set outside the trees: unknown on paper

        def collect(block):
            for k, v in block:
                if k == "set_country_flag":
                    self.event_flags.add(v if isinstance(v, str) else dict(v).get("flag"))
                elif isinstance(v, list):
                    collect(v)
        for folder in ("events", "common/decisions", "common/on_actions", "common/scripted_effects"):
            collect(read(folder))

    def focuses(self, tag: str) -> dict[str, list]:
        tree = self.trees.get(f"dsa_{tag.lower()}_tree", self.trees["dsa_canada_tree" if tag in PROVINCES else "dsa_shared_tree"])
        out = {dict(v)["id"]: v for k, v in tree if k == "focus"}
        roots = [v for k, v in tree if k == "shared_focus"]
        if roots:   # a shared root brings every focus that hangs from it
            keep = set(roots)
            while True:
                more = {f for f, v in self.shared.items() if f not in keep and
                        any(b in keep for k, p in v if k == "prerequisite" for a, b in p if a == "focus")}
                if not more:
                    break
                keep |= more
            out |= {f: self.shared[f] for f in keep}
        return out


def play(tag: str, nation: dict, w: World, focuses: dict, until: datetime.date, unknown: bool, seed: int) -> dict:
    rng = random.Random(seed)
    g = Game(tag, nation, w)
    hidden = {f for f, v in focuses.items() if any(g.all(b) is False for k, b in v if k == "allow_branch")}
    while True:   # what hangs only from a hidden focus is hidden too
        more = {f for f, v in focuses.items() if f not in hidden and
                any(all(b in hidden for a, b in p if a == "focus") for k, p in v if k == "prerequisite")}
        if not more:
            break
        hidden |= more
    left = {f: v for f, v in focuses.items() if f not in hidden}
    idle, longest, gap, crisis = 0, 0, 0, None
    while g.day < until:
        ready = []
        for f, v in left.items():
            if f in g.done or any(b in g.done for k, p in v if k == "mutually_exclusive" for a, b in p):
                continue
            if not all(any(b in g.done for a, b in p if a == "focus") for k, p in v if k == "prerequisite"):
                continue
            ok = [g.all(b) for k, b in v if k == "available"]
            if any(o is False or (o is None and not unknown) for o in ok):
                continue
            weight = 1.0
            for k, b in v:
                if k == "ai_will_do":
                    d = [x for x in b if x[0] != "modifier"]
                    weight = float(dict(d).get("base", dict(d).get("factor", 1)))
                    for a, m in b:
                        if a == "modifier" and g.all([x for x in m if x[0] not in ("factor", "add")]) is True:
                            mm = dict(m)
                            weight = weight * float(mm.get("factor", 1)) + float(mm.get("add", 0))
            if weight > 0:
                ready.append((f, weight))
        if not ready:
            idle, gap = idle + 7, gap + 7
            longest = max(longest, gap)
            g.day += datetime.timedelta(days=7)
            continue
        gap = 0
        f = rng.choices([r[0] for r in ready], [r[1] for r in ready])[0]
        g.day += datetime.timedelta(days=7 * float(dict(left[f]).get("cost", 10)))
        g.done.add(f)
        for k, b in left[f]:
            if k == "completion_reward":
                g.run(b)
    return {"n": len(g.done), "visible": len(left), "own": sum(f.startswith(f"dsa_{tag.lower()}_") for f in left),
            "factories": g.factories, "research": g.research, "claims": g.claims, "idle": idle, "longest": longest,
            "gov": g.gov, "done": g.done}


def games_of(tag: str, nation: dict, until: datetime.date, runs: int) -> list[list[dict]]:
    focuses = WORLD.focuses(tag)
    return [[play(tag, nation, WORLD, focuses, until, u, zlib.crc32(tag.encode()) + s) for s in range(runs)]
            for u in (False, True)]


def start() -> None:
    global WORLD
    WORLD = World()


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tags", nargs="*")
    ap.add_argument("--runs", type=int, default=60)
    ap.add_argument("--until", type=int, default=1945)
    args = ap.parse_args()
    nations = tomllib.loads((DATA / "nations.toml").read_text(encoding="utf-8"))["nations"]
    tiers = {t: n.get("tier") for t, n in tomllib.loads((DATA / "blocs.toml").read_text(encoding="utf-8"))["nations"].items()}
    nations |= PROVINCES | BREAKAWAYS
    tiers |= {t: n["tier"] for t, n in PROVINCES.items()} | {t: 5 for t in BREAKAWAYS}
    until = datetime.date(args.until, 1, 1)
    with concurrent.futures.ProcessPoolExecutor(min(8, os.cpu_count() or 1), initializer=start) as pool:
        jobs = {t: pool.submit(games_of, t, n, until, args.runs) for t, n in nations.items() if not args.tags or t in args.tags}
        games = {t: j.result() for t, j in jobs.items()}
    print(f"{'':4}{'tier':5}{'own':>4}{'seen':>5}{'done':>5}{'fact':>6}{'max':>4}{'budget':>8}{'res':>5}{'bud':>4}{'claims':>7}"
          f"{'idle no':>9}{'idle yes':>9}  governments at the end")
    for tag, nation in sorted(nations.items(), key=lambda x: (tiers.get(x[0]) or 0, x[0])):
        if args.tags and tag not in args.tags:
            continue
        no, yes = games[tag]
        mean = {k: statistics.mean(r[k] for r in no) for k in ("n", "factories", "research", "claims", "idle")}
        tier = tiers.get(tag)
        lo, hi = BUDGET.get(tier, (0, 99))
        govs = {i: sum(r["gov"] == i for r in no) for i in IDEOLOGIES}
        idle_yes = statistics.mean(r["idle"] for r in yes)
        marks = [m for m, bad in (("factories", not lo - 1 <= mean["factories"] <= hi + 1),
                                  ("research", tier and abs(mean["research"] - RESEARCH[tier]) > 3),
                                  ("runs dry", mean["idle"] > 365)) if bad]
        print(f"{tag:4}{tier or '-':<5}{no[0]['own']:4}{no[0]['visible']:5}{mean['n']:5.0f}{mean['factories']:6.1f}"
              f"{max(r['factories'] for r in no + yes):4}{f'{lo}-{hi}':>8}{mean['research']:5.1f}{RESEARCH.get(tier, 0):4}"
              f"{mean['claims']:7.1f}{mean['idle']:9.0f}{idle_yes:9.0f}  "
              + ", ".join(f"{i[:3]} {n * 100 // args.runs}%" for i, n in govs.items() if n)
              + (f"  * {', '.join(marks)}" if marks else ""))


if __name__ == "__main__":
    main()
