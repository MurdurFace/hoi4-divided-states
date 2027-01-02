"""Finds focuses that can lock for good and take the focuses after them along.

A focus that needs a country to exist can never be taken once that country is gone, and one that needs a dispute to be open
can never be taken once it is settled. Either is fine at the end of a branch. In the middle of one it needs a `bypass`, or
an entry in ALLOWED that says why the branch should end there.

Run it alone for the list, or through tools/check.py.
"""
import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ALLOWED = {
    "dsa_bcl_the_road_to_alaska": "The Hazelton Gap is cut from both ends, so it needs Alaska's agreement",
    "dsa_haw_a_seat_for_new_zealand": "the teachers of the pa come only once New Zealand has joined",
    "dsa_wsc_islands_commission": "a bypass would close The Peninsula Question, which excludes it, without the player choosing",
}


def without(text, *words):
    """The script with every `word = { ... }` block cut out."""
    for word in words:
        while m := re.search(rf"\b{word}\s*=\s*\{{", text):
            depth, end = 1, m.end()
            while end < len(text) and depth:
                depth += {"{": 1, "}": -1}.get(text[end], 0)
                end += 1
            text = text[:m.start()] + text[end:]
    return text


def locks(focus):
    """What can make this focus impossible for good, less what its bypass answers."""
    available = re.sub(r"#.*", "", focus.get("available", ""))
    bypass = focus.get("bypass", "")
    found = {t for t in re.findall(r"country_exists\s*=\s*([A-Z]\w\w)", without(available, "NOT", "OR"))
             if not re.search(rf"NOT\s*=\s*\{{\s*country_exists\s*=\s*{t}\b", bypass)}
    found |= {f for f in re.findall(r"NOT\s*=\s*\{\s*has_global_flag\s*=\s*(\w+_settled)\s*\}", without(available, "OR"))
              if f not in bypass}
    return found


def dead_ends(focuses):
    """(focus, reasons, focuses lost with it) for each lock that takes others along."""
    for focus in focuses:
        reasons = locks(focus)
        if not reasons:
            continue
        lost = {focus["id"]}
        while True:
            more = {f["id"] for f in focuses if f["id"] not in lost
                    and (set(f.get("requires", [])) & lost
                         or (f.get("requires_any") and set(f["requires_any"]) <= lost))}
            if not more:
                break
            lost |= more
        if len(lost) > 1:
            yield focus["id"], sorted(reasons), sorted(lost - {focus["id"]})


def problems():
    """Every dead end in data/focus/ that is not in ALLOWED, and every entry of ALLOWED that is no longer needed."""
    found, seen = [], set()
    for path in sorted((ROOT / "data/focus").glob("*.toml")):
        focuses = tomllib.loads(path.read_text(encoding="utf-8")).get("focus", [])
        for name, reasons, lost in dead_ends(focuses):
            seen.add(name)
            if name not in ALLOWED:
                found.append(f"{path.name}: {name} locks for good ({', '.join(reasons)}) and takes {', '.join(lost)} with it: "
                             "give it a bypass, or a reason in tools/dead_ends.py")
    return found + [f"tools/dead_ends.py: {name} is allowed but no longer locks anything" for name in ALLOWED if name not in seen]


if __name__ == "__main__":
    print("\n".join(problems()) or "No dead ends.")
