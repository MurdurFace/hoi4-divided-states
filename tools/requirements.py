"""Give every requirement the game lists in a tooltip readable words, from data/requirements.toml.

The game prints a flag by its localised name and falls back to its bare id ("Not:dsa_title_metis_settled"); a number check
prints the variable's id unless it has a `tooltip`. build() runs on the finished files, just before they are written: it adds
a tooltip to each number check a player can see, and a name for each flag. missing() lists what still shows an id; the generator
stops on it, and tools/check.py runs it again on the mod folder.
"""
from __future__ import annotations

import math
import re
import tomllib

from common import DATA, MOD

TOKEN = re.compile(r'"[^"\n]*"|#[^\n]*|[{}]|[<>=!]+|[^\s{}<>=!"#]+')
FLAGS = {"has_country_flag", "has_global_flag", "has_state_flag"}
SHOWN = {"available", "bypass", "cancel_trigger", "remove_trigger"}   # the blocks whose conditions are listed for the player
HIDDEN = {"custom_trigger_tooltip", "custom_override_tooltip", "hidden_trigger"}
FOLDERS = ("common/decisions/", "common/national_focus/", "common/characters/", "common/ideas/",
           "common/military_industrial_organization/")
COMPARE = {">": "greater_than", "<": "less_than", "=": "equals"}


def parse(text: str) -> list:
    """[(key, operator, value, start, end)], where value is a string or a list of the same."""
    toks = [m for m in TOKEN.finditer(text) if not m[0].startswith("#")]

    def block(i: int) -> tuple[list, int]:
        out = []
        while i < len(toks) and toks[i][0] != "}":
            key = toks[i]
            if i + 2 < len(toks) and toks[i + 1][0][0] in "<>=!":
                op, val = toks[i + 1][0], toks[i + 2]
                if val[0] == "{":
                    inner, i = block(i + 3)
                    out.append((key[0], op, inner, key.start(), toks[i].end()))
                    i += 1
                else:
                    out.append((key[0], op, val[0], key.start(), val.end()))
                    i += 3
            else:
                out.append((key[0], "", None, key.start(), key.end()))
                i += 1
        return out, i
    return block(0)[0]


def shown(files: dict[str, str]):
    """Yield (file, flag or check_variable, its value, start, end) for each one a player sees, following scripted triggers."""
    triggers = {}
    for rel, text in files.items():
        if rel.startswith("common/scripted_triggers/"):
            triggers.update({k: (rel, v) for k, _, v, *_ in parse(text) if isinstance(v, list)})
    seen = set()

    def walk(rel: str, block: list):
        for key, _, val, start, end in block:
            if key in HIDDEN:
                continue
            if key in FLAGS or key == "check_variable":
                yield rel, key, val, start, end
            elif isinstance(val, list):
                yield from walk(rel, val)
            elif key in triggers and key not in seen:
                seen.add(key)
                yield from walk(*triggers[key])

    def find(rel: str, block: list):
        for key, _, val, *_ in block:
            if isinstance(val, list):
                yield from walk(rel, val) if key in SHOWN else find(rel, val)

    for rel, text in files.items():
        if rel.startswith(FOLDERS):
            yield from find(rel, parse(text))


def flag_name(val) -> str:
    return val if isinstance(val, str) else next(v for k, _, v, *_ in val if k == "flag")


def comparison(val: list) -> tuple[str, str, str, bool]:
    """(variable, compare, value, has a tooltip) of a check_variable in either of its forms."""
    named = {k: v for k, _, v, *_ in val}
    if "var" in named:
        return named["var"], named.get("compare", "equals"), named["value"], "tooltip" in named
    var, op, value, *_ = next(x for x in val if x[0] != "tooltip")
    return var, COMPARE[op], value, "tooltip" in named


def number_line(names: dict, var: str, compare: str, value: str) -> str:
    now = "(now §Y$LEFT|0$§!)"
    if value in names:
        what = names[value][0].lower() + names[value][1:]
        word = {"greater_than": "more than", "greater_than_or_equals": "at least"}.get(compare, "less than")
        return f"{names[var]} (§Y$LEFT|0$§!) is {word} {what} (§Y$RIGHT|0$§!)"
    n = float(value)
    if compare == "greater_than":
        need = f"at least §Y{math.floor(n) + 1}§!"      # "more than 39" and "more than 39.99" both mean 40
    elif compare == "greater_than_or_equals":
        need = f"at least §Y{math.ceil(n)}§!"
    elif compare == "less_than":
        need = "§Ynone§!" if n == 1 else f"under §Y{n:g}§!"
    elif compare == "less_than_or_equals":
        need = f"at most §Y{n:g}§!"
    else:
        need = f"exactly §Y{n:g}§!"
    return f"{names[var]}: {need} {now}"


def display_names() -> dict[str, dict[str, str]]:
    def load(name: str) -> dict:
        with open(DATA / f"{name}.toml", "rb") as fh:
            return tomllib.load(fh)
    out = {k: {i: d["name"] for i, d in load(k)[k if k == "patrons" else "disputes"].items()}
           for k in ("disputes", "foreign", "patrons")}
    out["installations"] = {i["id"]: i["name"] for i in load("installations")["installation"]}
    out["secessions"] = {n["movement"]: n["name"] for n in load("secessions")["nations"].values()}
    return out


def flag_text(data: dict, names: dict, flag: str) -> str | None:
    if flag in data["flags"]:
        return data["flags"][flag]
    for fam in data["family"]:
        m = re.fullmatch(fam["pattern"], flag)
        if m and m["x"] in names[fam["names"]]:
            return fam["text"].format(x=names[fam["names"]][m["x"]])
    return None


def build(files: dict[str, str]) -> tuple[dict[str, str], dict[str, str]]:
    """The files that change, and the lines of localisation to add."""
    with open(DATA / "requirements.toml", "rb") as fh:
        data = tomllib.load(fh)
    names, loc, edits, problems = display_names(), {}, {}, set()
    for rel, key, val, start, end in shown(files):
        if key in FLAGS:
            flag = flag_name(val)
            text = flag_text(data, names, flag)
            if text is None:
                problems.add(f"{rel}: the player can see the flag {flag}; name it in data/requirements.toml")
            else:
                loc[flag] = text
            continue
        var, compare, value, done = comparison(val)
        if done:
            continue
        if var not in data["numbers"]:
            problems.add(f"{rel}: the player can see the number {var}; name it in data/requirements.toml")
            continue
        line = f"dsa_need_{var.removeprefix('dsa_')}_{compare}_{value.removeprefix('dsa_').replace('.', '_')}"
        loc[line] = number_line(data["numbers"], var, compare, value)
        edits.setdefault(rel, {})[start, end] = (f"check_variable = {{ var = {var} value = {value} compare = {compare} "
                                                 f"tooltip = {line} }}")
    if problems:
        raise SystemExit("\n".join(sorted(problems)))
    changed = {}
    for rel, spans in edits.items():
        text = files[rel]
        for (start, end), new in sorted(spans.items(), reverse=True):
            text = text[:start] + new + text[end:]
        changed[rel] = text
    return changed, loc


def missing(loc: set[str]) -> list[str]:
    """Requirements in the mod folder that would still show the player an id."""
    files = {p.relative_to(MOD).as_posix(): p.read_text(encoding="utf-8-sig")
             for folder in (*FOLDERS, "common/scripted_triggers/") for p in sorted((MOD / folder).rglob("*.txt"))}
    out = set()
    for rel, key, val, *_ in shown(files):
        if key in FLAGS:
            if flag_name(val) not in loc:
                out.add(f"{rel}: the flag {flag_name(val)} has no readable name")
        elif not comparison(val)[3]:
            out.add(f"{rel}: the number {comparison(val)[0]} is shown without a tooltip")
    return sorted(out)
