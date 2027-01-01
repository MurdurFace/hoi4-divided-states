"""List the focuses that take 70 days and give little, or cut them to 35 days.

    python3 tools/small_focuses.py            # list them
    python3 tools/small_focuses.py --write    # write `cost = 5` into data/focus/*.toml

Players have said twice that a focus of 70 days with a small reward is no fun (docs/history/multiplayer_notes_1_6_1.md, number 10).
A focus is small when everything it gives is in SMALL, it removes no spirit, and it is worth one point or less: one point is
50 political power, 5% stability, 5% war support, 10% popularity or 25 experience. Costs and losses are not counted, and
neither are opinions and movement strength. Anything not in SMALL (a spirit, a factory, an event, a flag) keeps its 70 days."""
import re
import sys
import tomllib
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
SMALL = set("""add_stability add_war_support add_political_power add_popularity ideology popularity army_experience
air_experience navy_experience add_command_power add_opinion_modifier target modifier add_to_variable clamp_variable var
value min max dsa_movements_update_drift custom_effect_tooltip hidden_effect if else limit NOT OR AND every_country
every_neighbor_country tag original_tag exists country_exists dsa_is_state_nation is_in_faction_with is_subject_of
has_war_with has_government""".split())
POINT = {"add_political_power": 50, "add_stability": 0.05, "add_war_support": 0.05, "popularity": 0.1,
         "army_experience": 25, "air_experience": 25, "navy_experience": 25, "add_command_power": 25}


def points(reward: str) -> float | None:
    """What the reward is worth, or None when it gives anything that is not small."""
    reward = re.sub(r"#.*", "", re.sub(r'"[^"]*"', "TEXT", reward))
    for key in re.findall(r"([\w.:@^]+)\s*[=<>]", reward):
        if key not in SMALL and not re.fullmatch(r"[A-Z][A-Z0-9]{2}|dsa_mv_\w+", key):
            return None
    if any("dsa_mv_" not in v for v in re.findall(r"add_to_variable\s*=\s*\{([^}]*)\}", reward)):
        return None
    total = 0.0
    for key, one in POINT.items():
        total += max(0, sum(float(n) for n in re.findall(rf"\b{key}\s*=\s*(-?[\d.]+)", reward))) / one
    return round(total, 3)


def small() -> list[tuple[Path, dict, float]]:
    removing = {fid for p in (DATA / "ideas").glob("*.toml") for block in re.findall(r"^removed_by\s*=\s*\[(.*?)\]",
                p.read_text(), re.M | re.S) for fid in re.findall(r'"(\w+)"', block)}
    found = []
    for path in sorted((DATA / "focus").glob("*.toml")):
        for f in tomllib.loads(path.read_text()).get("focus", []):
            if f.get("cost", 10) != 10 or f["id"] in removing:
                continue
            worth = points(f.get("reward", "add_political_power = 25"))
            if worth is not None and worth <= 1:
                found.append((path, f, worth))
    return found


def cut(path: Path, ids: set[str]) -> None:
    parts = re.split(r"(?m)^(?=\[\[focus\]\])", path.read_text())
    for i, part in enumerate(parts):
        fid = re.search(r'(?m)^id\s*=\s*"(\w+)"', part) if part.startswith("[[focus]]") else None
        if not fid or fid[1] not in ids:
            continue
        new, n = re.subn(r"(?m)^cost\s*=\s*10\b", "cost = 5", part, count=1)
        if not n:
            new, n = re.subn(r"(?m)^(y\s*=\s*-?\d+.*)$", r"\1\ncost = 5", part, count=1)
        if not n:
            sys.exit(f"{path.name}: no place for the cost of {fid[1]}")
        parts[i] = new
    path.write_text("".join(parts))


def main() -> None:
    found = small()
    for path, f, worth in found:
        print(f"{path.stem:8} {worth:4.1f}  {f['name']}")
    print(f"\n{len(found)} small focuses of 70 days:", ", ".join(f"{t} {n}" for t, n in Counter(p.stem for p, _, _ in found).items()))
    if "--write" in sys.argv:
        for path in {p for p, _, _ in found}:
            cut(path, {f["id"] for p, f, _ in found if p == path})
        print("cut to 35 days" if not small() else f"{len(small())} were not cut")


if __name__ == "__main__":
    main()
