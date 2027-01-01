"""Finds what the base game's own content cannot do any more, because the mod leaves its `USA` without land.

Fourteen observer games agree on what the game answers for that country: `country_exists = USA` is false, yet `USA = { ... }` still reads it,
as a democratic country at peace, outside every faction, with no land, no factories and no focuses. This script works out each condition of the base
game's focuses, decisions and event options with those facts. An answer is no, yes or "it depends". Only a certain no closes anything.

    python tools/audit_world.py                 the closed focuses and what stands behind each
    python tools/audit_world.py --all           every focus that mentions USA or a region the mod changed
    python tools/audit_world.py --decisions     the same for decisions, by file
    python tools/audit_world.py --events        the same for events and their options, by file
    python tools/audit_world.py --effects       effects aimed at USA, by kind
    python tools/audit_world.py --hollow        focuses that can be taken, but do nothing except to USA
    python tools/audit_world.py --early         content that asks about base game countries which only the mod has on the first day
    python tools/audit_world.py --show NAME...  the conditions of these focuses or decisions

It reads files only and never starts the game.
"""
from __future__ import annotations

import argparse
import collections
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import MOD, game_dir, read_vanilla_tags  # noqa: E402

SKIP = {"usa", "canada", "mexico"}
TOKEN = re.compile(r'\s+|#[^\n]*|"(?:[^"\\]|\\.)*"|[{}]|[<>!]=|[=<>]|[^\s{}=<>#"!]+')
OPS = {"=", "<", ">", "<=", ">=", "!="}


def parse(text):
    """Script as a list of (key, operator, value, line); value is a string or another such list. A bare word has no key."""
    toks, line = [], 1
    for m in TOKEN.finditer(text):
        t = m[0]
        if not t.isspace() and t[0] != "#":
            toks.append((t.strip('"') if t[0] == '"' else t, line))
        line += t.count("\n")
    pos = 0

    def block():
        nonlocal pos
        out = []
        while pos < len(toks) and toks[pos][0] != "}":
            word, at = toks[pos]
            pos += 1
            if word == "{":
                out.append((None, "=", block(), at))
                pos += 1
            elif pos < len(toks) and toks[pos][0] in OPS:
                op = toks[pos][0]
                pos += 1
                if pos < len(toks) and toks[pos][0] == "{":
                    pos += 1
                    out.append((word, op, block(), at))
                    pos += 1
                elif pos < len(toks):
                    out.append((word, op, toks[pos][0], at))
                    pos += 1
            else:
                out.append((None, "=", word, at))
        return out

    out = []
    while pos < len(toks):
        out += block()
        pos += 1
    return out


def load(path):
    return parse(path.read_text(encoding="utf-8-sig", errors="ignore"))


def get(body, key):
    return [v for k, _, v, _ in body if k == key]


def one(body, key, default=None):
    found = get(body, key)
    return found[0] if found else default


def states(folder):
    return {int(m[1]) for f in (folder / "history/states").glob("*.txt") if (m := re.match(r"(\d+)", f.name))}


# --- what is known about the country without land -------------------------------------------------------------------------------------

# Read inside `USA = { ... }`. A function takes the operator and the value and says yes, no or None for "it depends".
def flag(is_true):
    return lambda op, v: (v == "yes") == is_true if v in ("yes", "no") else is_true


def number(op, v):
    """A count that is nought: more than nothing is false, less than something true."""
    try:
        v = float(v)
    except (TypeError, ValueError):
        return None
    return {">": 0 > v, "<": 0 < v, "=": v == 0, ">=": 0 >= v, "<=": 0 <= v}.get(op)


INSIDE = {
    **{k: flag(False) for k in ("exists", "has_war", "has_offensive_war", "has_defensive_war", "is_in_faction", "is_faction_leader",
                                "is_subject", "is_puppet", "has_capitulated", "has_civil_war", "is_exiled", "is_government_in_exile")},
    **{k: (lambda op, v: False) for k in ("has_war_with", "is_in_faction_with", "is_subject_of", "is_puppet_of", "owns_state", "controls_state",
                                          "has_full_control_of_state", "has_completed_focus", "is_guaranteed_by", "has_guaranteed",
                                          "is_neighbor_of", "has_defensive_war_with", "has_offensive_war_with", "has_war_together_with",
                                          "is_owner_of", "has_subject", "is_giving_guarantee_to", "has_volunteers_amount_from")},
    **{k: number for k in ("num_of_factories", "num_of_civilian_factories", "num_of_military_factories", "num_of_naval_factories",
                           "num_of_controlled_states", "num_divisions", "num_of_available_civilian_factories")},
    "has_government": lambda op, v: v == "democratic",
    "tag": lambda op, v: v == "USA",
    "original_tag": lambda op, v: v == "USA",
    "always": flag(True),
}
# Read anywhere else, with USA as the value (or as `target`, `country` in a block).
TOWARDS = {k: False for k in ("country_exists", "has_war_with", "is_in_faction_with", "is_subject_of", "is_puppet_of", "is_guaranteed_by",
                              "has_guaranteed", "is_neighbor_of", "has_defensive_war_with", "has_offensive_war_with", "has_war_together_with",
                              "is_owned_by", "is_controlled_by", "is_fully_controlled_by", "is_giving_guarantee_to", "gives_military_access_to",
                              "has_military_access_to", "has_subject", "tag", "original_tag", "is_ally_with", "is_owned_and_controlled_by",
                              "is_in_array_of_faction", "has_non_aggression_pact_with", "is_lend_leasing")}
GRANTS = {"has_country_flag", "has_global_flag", "has_idea", "has_dynamic_modifier"}
ALL = {"AND", "ROOT", "THIS", "PREV", "FROM", "hidden_trigger", "custom_trigger_tooltip", "if", "CONTROLLER", "OWNER"}
EACH = re.compile(r"^(any|all)_")


class World:
    def __init__(self, base):
        self.base = base
        self.changed = states(MOD) & states(base)
        self.triggers = {}
        self.never = set()      # flags and spirits that only USA could give, by an answer it never sends
        self.dead = set()       # focuses found closed: nobody has ever completed them
        for f in sorted((base / "common/scripted_triggers").glob("*.txt")):
            for k, _, v, _ in load(f):
                if k and isinstance(v, list):
                    self.triggers[k] = v
        self.hiding = {k for k in self.triggers if self.names_usa(self.triggers[k], set())}
        self.hiding_state = {k for k in self.triggers if self.names_state(self.triggers[k], set())}

    def names_usa(self, body, seen):
        for k, _, v, _ in body:
            if k == "USA" or v == "USA":
                return True
            if isinstance(v, list) and self.names_usa(v, seen):
                return True
            if k in self.triggers and k not in seen and self.names_usa(self.triggers[k], seen | {k}):
                return True
        return False

    def names_dead(self, body):
        return any((k == "has_completed_focus" and v in self.dead) or
                   (k in GRANTS and (v if isinstance(v, str) else one(v, "flag", one(v, "modifier"))) in self.never) or (isinstance(v, list) and self.names_dead(v)) for k, _, v, _ in body)

    def names_state(self, body, seen):
        for k, _, v, _ in body:
            if k and k.isdigit() and int(k) in self.changed and isinstance(v, list):
                return True
            if k and "state" in k and isinstance(v, str) and v.isdigit() and int(v) in self.changed:
                return True
            if isinstance(v, list) and self.names_state(v, seen):
                return True
            if k in self.triggers and k not in seen and self.names_state(self.triggers[k], seen | {k}):
                return True
        return False

    def every(self, body, usa, seen):
        answers = [self.ask(e, usa, seen) for e in body]
        return False if False in answers else None if None in answers else True

    def ask(self, entry, usa=False, seen=()):
        """Is this line true? `usa` says whether the scope is USA itself."""
        key, op, val, _ = entry
        if key is None:
            return None
        if key == "USA" and isinstance(val, list):
            return self.every(val, True, seen)
        if key == "always":
            return val == "yes"
        if key == "OR":
            a = [self.ask(e, usa, seen) for e in val]
            return True if True in a else None if None in a else False
        if key == "NOT":            # the game reads several lines here as "none of these"
            a = [self.ask(e, usa, seen) for e in val]
            return False if True in a else None if None in a else True
        if key == "has_completed_focus" and val in self.dead:
            return False
        if key in GRANTS and (val if isinstance(val, str) else one(val, "flag", one(val, "modifier"))) in self.never:
            return False
        if key == "count_triggers":
            return None
        if usa and key == "has_country_leader" and one(val, "name") == "Douglas MacArthur":
            return False            # he only comes to power there by a focus of its own
        if key == "if" and isinstance(val, list):
            lim = one(val, "limit", [])
            rest = [e for e in val if e[0] not in ("limit", "else", "else_if")]
            c, r = self.every(lim, usa, seen), self.every(rest, usa, seen)
            return r if c is True else True if c is False and not get(val, "else") + get(val, "else_if") else True if r is True else None
        if key in ("else", "else_if"):
            return None
        if key in ALL and isinstance(val, list):
            inner = usa and key not in ("ROOT", "PREV", "FROM")
            return self.every([e for e in val if e[0] != "tooltip"], inner, seen)
        if key in self.triggers and val in ("yes", "no") and key not in seen:
            a = self.every(self.triggers[key], usa, (*seen, key))
            return a if val == "yes" or a is None else not a
        if key == "any_country_with_original_tag" and one(val, "original_tag_to_check") == "USA":
            # Nobody else has that origin: Washington, and a restored Union, are FED.
            return self.every([e for e in val if e[0] != "original_tag_to_check"], True, seen)
        if EACH.match(key) and isinstance(val, list):
            inner = [e for e in val if e[0] != "tooltip"]
            if key == "any_other_country" and any(k == "has_completed_focus" and v in self.dead for k, _, v, _ in inner):
                return False
            if usa and re.search(r"_(owned|controlled|core)?_?state$", key):
                return key.startswith("all")
            return False if key.startswith("any") and self.every(inner, False, seen) is False else None
        if usa:
            return INSIDE[key](op, val) if key in INSIDE and not isinstance(val, list) else None
        if isinstance(val, list):
            if re.fullmatch(r"[A-Z][A-Z0-9]{2}|\d+|event_target:\w+|capital_scope|overlord|faction_leader|var:\S+", key):
                return False if self.every(val, False, seen) is False else None
            return None
        if val == "USA" and key in TOWARDS:
            return TOWARDS[key] if op != "!=" else not TOWARDS[key]
        return None


def focuses(world):
    out = {}
    for f in sorted((world.base / "common/national_focus").glob("*.txt")):
        def take(body):
            for k, _, v, line in body:
                if k in ("focus", "shared_focus", "joint_focus") and isinstance(v, list) and (name := one(v, "id")):
                    out[name] = {"file": f.stem, "line": line, "body": v}
                elif k == "focus_tree":
                    take(v)
        take(load(f))
    return out


def needs(entry):
    """The prerequisites: one of each group."""
    return [set(get(p, "focus")) for p in get(entry["body"], "prerequisite") if isinstance(p, list)]


def open_set(all_f, closed):
    """The focuses that can still be taken when these cannot."""
    done, grew = set(), True
    while grew:
        grew = False
        for n, e in all_f.items():
            if n not in done and n not in closed and all(g & done for g in e["needs"]):
                done.add(n)
                grew = True
    return done


GIVES = {"set_country_flag": "flag", "set_global_flag": "flag", "add_ideas": None, "add_timed_idea": "idea", "add_dynamic_modifier": "modifier",
         "add_idea": None, "activate_mission": None}


def learn(world):
    """Which flags and spirits nobody can get any more. USA leaves its events unanswered (old saves show them still waiting in 1945), so an
    event sent only to USA never happens, nor one sent only from its answers, nor what only those give."""
    if not hasattr(world, "sources"):
        world.sources = collections.defaultdict(set)        # what is sent or given -> who does it: ("event", id), ("focus", id), ("any",), ("usa",)

        def walk(body, who, usa):
            for k, _, v, _ in body:
                if k is None or k in ("effect_tooltip", "limit", "trigger", "available", "visible", "allowed", "ai_chance", "ai_will_do"):
                    continue
                if k == "USA" and isinstance(v, list):
                    walk(v, who, True)
                elif k.endswith("_event"):
                    if name := one(v, "id") if isinstance(v, list) else v:
                        world.sources["event", name].add(("usa",) if usa else who)
                elif k in GIVES and not usa:
                    names = [v] if isinstance(v, str) else [one(v, GIVES[k])] if GIVES[k] else [x for _, _, x, _ in v if isinstance(x, str)]
                    for n in names:
                        world.sources["given", n].add(who)
                elif isinstance(v, list):
                    walk(v, who, usa and k not in ("ROOT", "PREV", "FROM"))

        for folder in ("events", "common/national_focus", "common/decisions", "common/on_actions", "common/scripted_effects", "history/countries",
                       "common/ideas", "common/operations", "common/bop", "common/scripted_guis"):
            for root in (world.base, MOD):
                for f in sorted((root / folder).glob("**/*.txt")):
                    if folder == "common/ideas" and root is MOD or f.name.startswith("dsa_"):
                        # Ours is alive whatever it says; the pattern is enough and much faster.
                        for m in re.finditer(r"(?:set_country_flag|set_global_flag|add_ideas|add_idea|idea|modifier) = \{? ?(?:flag = )?(\w+)", f.read_text(encoding="utf-8-sig")):
                            world.sources["given", m[1]].add(("any",))
                        continue
                    for k, _, v, _ in load(f):
                        if not isinstance(v, list):
                            continue
                        if folder == "events" and k.endswith("_event"):
                            name = one(v, "id")
                            if one(v, "is_triggered_only") != "yes":
                                world.sources["event", name].add(("any",))
                            walk(v, ("event", name), False)
                        elif folder == "common/national_focus" and k in ("focus_tree", "shared_focus", "joint_focus"):
                            for x in ([(k, "=", v, 0)] if k != "focus_tree" else v):
                                if isinstance(x[2], list):
                                    walk(x[2], ("usa",) if f.stem == "usa" else ("focus", one(x[2], "id")), False)
                        else:
                            walk(v, ("usa",) if f.name.startswith("USA") else ("any",), False)
    src, never = world.sources, {("usa",)}
    grew = True
    while grew:
        grew = False
        for what, who in src.items():
            if what[0] == "event" and what not in never and all(w in never or w[0] == "focus" and w[1] in world.dead for w in who):
                never.add(what)
                grew = True
    world.silent = {w[1] for w in never if w[0] == "event"}
    world.never = {what[1] for what, who in src.items() if what[0] == "given"
                   and all(w in never or w[0] == "focus" and w[1] in world.dead for w in who)}


def judge_focuses(world):
    """Again and again, since a closed focus can close others that ask whether it was done."""
    while True:
        learn(world)
        found = judge_once(world)
        gone = {n for n, e in found[0].items() if e["lost"] or n in found[2]}
        if gone <= world.dead:
            return found
        world.dead |= gone


def judge_once(world):
    all_f = focuses(world)
    for n, e in all_f.items():
        e["needs"] = needs(e)
        b = e["body"]
        e["why"], e["names"] = [], []
        for part in ("available", "bypass", "allow_branch", "cancel"):
            for c in get(b, part):
                if not isinstance(c, list) or not c:            # an empty block says nothing
                    continue
                if world.names_usa(c, set()):
                    e["names"].append(part + ":USA")
                if world.names_state(c, set()):
                    e["names"].append(part + ":region")
                e["why"].append((part, world.every(c, False, ())))
        w = e["why"]
        if any(world.names_dead(c) for p in ("available", "allow_branch") for c in get(b, p) if isinstance(c, list)):
            e["names"].append("needs what only USA gave")
        e["closed"] = any(p in ("available", "allow_branch") and a is False for p, a in w)
        e["bypass"] = next((a for p, a in w if p == "bypass"), False)
    # Closed without naming USA means `always = no`: the base game finishes those by an event, so they count as open here.
    base = open_set(all_f, set())
    closed = {n for n, e in all_f.items() if e["closed"] and e["names"]}
    # A bypass that may still come true opens the way for what follows, so only the others count as walls.
    walls = {n for n in closed if all_f[n]["bypass"] is False}
    left = open_set(all_f, walls)
    for n in all_f:
        all_f[n]["behind"] = len(base - open_set(all_f, {n})) - 1 if n in walls else 0
        all_f[n]["lost"] = n in base and n not in left
    return all_f, closed, walls


SHOW = re.compile(r"tooltip|^log$|^show_|^add_ai_strategy$")


def aimed(body, inside=False):
    """How many effects go to USA and how many elsewhere; texts do not count."""
    usa = rest = 0
    for k, _, v, _ in body:
        if k in (None, "limit", "available", "trigger", "modifier") or SHOW.search(k):
            continue
        if isinstance(v, list) and (k == "USA" or k in ("if", "IF", "else", "ELSE", "else_if", "ELSE_IF", "hidden_effect", "random_list", "completion_reward") or k.isdigit()):
            a, b = aimed(v, inside or k == "USA")
            usa, rest = usa + a, rest + b
        elif inside or v == "USA" or (isinstance(v, list) and any(x == "USA" for _, _, x, _ in v)):
            usa += 1
        else:
            rest += 1
    return usa, rest


def hollow(entry):
    """True if everything the focus does is aimed at USA."""
    r = [aimed(b) for k, _, b, _ in entry["body"] if k and k.startswith("completion_reward") and isinstance(b, list)]
    return bool(r) and sum(a for a, _ in r) > 0 and sum(b for _, b in r) == 0


def text(body, depth=0):
    out = []
    for k, op, v, _ in body:
        head = f"{k} {op} " if k else ""
        out.append(head + ("{ " + text(v, depth + 1) + " }" if isinstance(v, list) else str(v)))
    return " ".join(out)


def rows_of(world, kind):
    """(file, name, part, answer) for each condition of a decision or event that names USA or a changed region."""
    folder, out = {"decisions": "common/decisions", "events": "events"}[kind], []
    for f in sorted((world.base / folder).glob("*.txt")):
        if kind == "decisions":
            items = [(n, b) for _, _, cat, _ in load(f) if isinstance(cat, list) for n, _, b, _ in cat if n and isinstance(b, list)]
            parts = ("allowed", "visible", "available", "target_trigger", "target_root_trigger", "activation", "targets")
        else:
            items = [(one(b, "id", "?"), b) for k, _, b, _ in load(f) if k and k.endswith("_event") and isinstance(b, list)]
            parts = ("trigger",)
        for n, b in items:
            found = [(p, c) for p in parts for c in get(b, p) if isinstance(c, list)]
            if kind == "events":
                found += [(f"option {one(o, 'name', i)}", c) for i, o in enumerate(get(b, "option")) if isinstance(o, list)
                          for c in get(o, "trigger") if isinstance(c, list)]
            for p, c in found:
                if p == "targets":
                    if any(v == "USA" for _, _, v, _ in c):
                        out.append((f.stem, n, p, False if len(c) == 1 else None, "USA", c))
                    continue
                u, s = world.names_usa(c, set()), world.names_state(c, set())
                if u or s:
                    out.append((f.stem, n, p, world.every(c, False, ()), "USA" if u else "region", c))
    return out


NOISE = {"limit", "if", "else", "else_if", "OR", "AND", "NOT", "trigger", "available", "visible", "allowed", "bypass", "ai_will_do", "ai_chance",
         "modifier", "allow_branch", "cancel_trigger", "target_trigger", "mean_time_to_happen", "search_filters", "cancel"}


def early(world):
    """Base game tags that own land on the first day only in the mod, and the focuses and decisions that ask about them."""
    def owners(folder):
        return {m[1] for f in (folder / "history/states").glob("*.txt") if (m := re.search(r"\bowner\s*=\s*(\w+)", f.read_text(errors="ignore")))}

    new = (owners(MOD) & read_vanilla_tags(world.base)) - owners(world.base)

    def names(body):
        return any(k in new or isinstance(v, str) and v in new or isinstance(v, list) and names(v) for k, _, v, _ in body)

    out = []
    for n, e in focuses(world).items():
        if e["file"] not in SKIP:
            out += [(e["file"], n, p, text([x for x in c if names([x])])) for p in ("available", "bypass", "allow_branch") for c in get(e["body"], p)
                    if isinstance(c, list) and names(c)]
    for f in sorted((world.base / "common/decisions").glob("*.txt")):
        for _, _, cat, _ in load(f) if f.stem not in ("USA", "CAN", "MEX") else []:
            for n, _, b, _ in cat if isinstance(cat, list) else []:
                if n and isinstance(b, list):
                    out += [(f.stem, n, p, text([x for x in c if names([x])])) for p in ("visible", "available", "target_trigger") for c in get(b, p)
                            if isinstance(c, list) and names(c)]
    return new, out


def effects(world):
    """(kind, file, owner, line) for each effect inside `USA = { }` or with USA as its target, conditions left out."""
    out = []

    def walk(body, where, owner, inside):
        for k, _, v, line in body:
            if k in NOISE and k not in ("if", "else", "else_if") or k is None:
                continue
            if isinstance(v, list):
                o = one(v, "id", owner) if k in ("focus", "shared_focus", "country_event", "news_event") and isinstance(one(v, "id"), str) and not inside else owner
                if k == "USA":
                    walk(v, where, o, True)
                    continue
                if inside and k not in ("if", "else", "else_if", "hidden_effect", "random_list") and not k.isdigit():
                    out.append((k, where, o, line))
                    continue
                if any(x == "USA" for _, _, x, _ in v):
                    out.append((k + " -> USA", where, o, line))
                walk(v, where, o if o or not re.match(r"[a-zA-Z]", k) else k, inside)
            elif inside:
                out.append((k, where, owner, line))
            elif v == "USA":
                out.append((k + " = USA", where, owner, line))

    for folder in ("common/national_focus", "common/decisions", "events", "common/on_actions", "common/scripted_effects"):
        for f in sorted((world.base / folder).glob("*.txt")):
            if not (folder == "common/national_focus" and f.stem in SKIP):
                body = load(f)
                for k, op, v, line in body:
                    if isinstance(v, list):
                        for sub in ([(k, op, v, line)] if folder != "common/decisions" else v):
                            if isinstance(sub[2], list):
                                walk([sub], folder.split("/")[-1] + "/" + f.stem, None if sub[0] in ("focus_tree", "country_event", "news_event", "focus", "shared_focus") else sub[0], False)
    return out


ANSWER = {True: "yes", False: "NO", None: "depends"}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for a in ("all", "decisions", "events", "effects", "early", "hollow"):
        ap.add_argument("--" + a, action="store_true")
    ap.add_argument("--show", nargs="+", default=[])
    a = ap.parse_args()
    world = World(game_dir())
    all_f, closed, walls = judge_focuses(world)
    if a.decisions or a.events:
        rows = [r for r in rows_of(world, "decisions" if a.decisions else "events") if r[0].lower() not in {"usa", "can", "mex", "mtg_usa", "tfv_canada", "mexico"}]
        by = collections.defaultdict(list)
        for r in rows:
            by[r[0]].append(r)
        for f, rs in sorted(by.items(), key=lambda x: -sum(r[3] is False for r in x[1])):
            no = [r for r in rs if r[3] is False]
            print(f"\n{f}: {len({r[1] for r in rs})} named, {len({r[1] for r in no})} closed")
            for r in (rs if a.all else no):
                print(f"  {ANSWER[r[3]]:8}{r[1]} [{r[2]}] {r[4]}")
        return
    if a.effects:
        kinds = collections.defaultdict(list)
        for k, f, o, line in effects(world):
            kinds[k].append(f"{f}:{line} {o}")
        for k, v in sorted(kinds.items(), key=lambda x: -len(x[1])):
            print(f"{len(v):4} {k}: " + "; ".join(v[:40] if a.all else v[:3]))
        return
    if a.early:
        new, rows = early(world)
        print("On the map from the first day only in the mod: " + " ".join(sorted(new)))
        for f, n, p, t in rows:
            print(f"  {f}: {n} [{p}] {t[:260]}")
        return
    if a.hollow:
        for n, e in all_f.items():
            if hollow(e) and e["file"] not in SKIP and n not in walls and not e["lost"]:
                print(f"{e['file']:24}{n:48} next {sum(any(n in g for g in x['needs']) for x in all_f.values())}")
        return
    if a.show:
        dec = {}
        for f in (world.base / "common/decisions").glob("*.txt"):
            for _, _, cat, _ in load(f):
                for n, _, b, _ in cat if isinstance(cat, list) else []:
                    if n in a.show:
                        dec[n] = {"file": f.stem, "line": 0, "body": b}
        for n in a.show:
            e = all_f.get(n) or dec.get(n)
            if not e:
                print(n, "not found")
                continue
            print(f"\n{n} ({e['file']}:{e['line']})")
            for k, _, v, _ in e["body"]:
                if k not in ("icon", "x", "y", "id", "ai_will_do", "search_filters", "relative_position_id", "cost", "offset", "text_icon"):
                    print(f"  {k}: {text(v) if isinstance(v, list) else v}")
        return
    named = {n: e for n, e in all_f.items() if e["names"] and e["file"] not in SKIP}
    print(f"{len(world.changed)} base regions changed; {len(named)} focuses name USA or one of them, {len([n for n in named if n in closed])} closed, "
          f"{sum(e['lost'] for e in all_f.values() if e['file'] not in SKIP)} lost with them")
    for n, e in sorted(named.items(), key=lambda x: (x[0] not in closed, -x[1]["behind"], x[1]["file"])):
        if a.all or n in closed:
            state = "CLOSED" if n in closed else "open"
            print(f"{state:7}{e['file']:24}{n:48} behind {e['behind']:3}  {' '.join(e['names'])}  bypass {ANSWER[e['bypass']]}")


if __name__ == "__main__":
    main()
