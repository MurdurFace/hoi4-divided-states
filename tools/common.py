"""Shared helpers for the Divided States tools."""
from __future__ import annotations

import os
import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
MOD = ROOT / "mod"
MANIFEST = DATA / "generated_files.txt"
VANILLA_TAGS = DATA / "vanilla_tags.txt"
LOCAL_CONFIG = ROOT / "local.toml"

STEAM_GUESSES = [
    r"C:\Program Files (x86)\Steam\steamapps\common\Hearts of Iron IV",
    r"C:\Program Files\Steam\steamapps\common\Hearts of Iron IV",
    r"D:\SteamLibrary\steamapps\common\Hearts of Iron IV",
    r"E:\SteamLibrary\steamapps\common\Hearts of Iron IV",
    os.path.expanduser("~/.steam/steam/steamapps/common/Hearts of Iron IV"),
    os.path.expanduser("~/Library/Application Support/Steam/steamapps/common/Hearts of Iron IV"),
]

IDEOLOGIES = ["democratic", "neutrality", "fascism", "communism"]


def ordinal(n: int) -> str:
    """1st, 2nd, 3rd, 11th, 21st: how American units write their numbers."""
    return f"{n}{'th' if n % 100 in (11, 12, 13) else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def unit_name(nation: dict) -> str:
    """What a nation's units are called after: "1st Connecticut Militia", and not "1. Connecticuter Militia"."""
    return nation.get("unit_name", nation["name"])


def load_table() -> dict:
    """data/nations.toml: the settings, the defaults and every nation."""
    with open(DATA / "nations.toml", "rb") as fh:
        return tomllib.load(fh)


def local_config() -> dict:
    """local.toml, this computer's own paths, or an empty table if there is none."""
    if LOCAL_CONFIG.exists():
        with open(LOCAL_CONFIG, "rb") as fh:
            return tomllib.load(fh)
    return {}


def game_dir() -> Path:
    """Locate the game install: HOI4_DIR env var, then local.toml, then common Steam paths."""
    candidates = [os.environ.get("HOI4_DIR"), local_config().get("game_dir"), *STEAM_GUESSES]
    for c in candidates:
        if c and (Path(c) / "history" / "states").is_dir():
            return Path(c)
    raise SystemExit(
        "Could not find Hearts of Iron IV. Set HOI4_DIR or put game_dir = \"...\" in local.toml."
    )


def user_dir() -> Path:
    """Locate the game's user data folder (where the launcher looks for .mod files)."""
    home = Path.home()
    candidates = [
        os.environ.get("HOI4_USER_DIR"),
        local_config().get("user_dir"),
        home / "Documents" / "Paradox Interactive" / "Hearts of Iron IV",
        home / "OneDrive" / "Documents" / "Paradox Interactive" / "Hearts of Iron IV",
        home / ".local" / "share" / "Paradox Interactive" / "Hearts of Iron IV",
    ]
    for c in candidates:
        if c and Path(c).is_dir():
            return Path(c)
    raise SystemExit(
        "Could not find the game's user folder. Set HOI4_USER_DIR or user_dir in local.toml."
    )


def enabled_nations(table: dict) -> dict:
    """The nations of data/nations.toml, without those that say `enabled = false`."""
    return {tag: n for tag, n in table.get("nations", {}).items() if n.get("enabled", True)}


def read_vanilla_tags(game: Path) -> set[str]:
    """The tag of every country in the base game."""
    tags: set[str] = set()
    for f in (game / "common" / "country_tags").glob("*.txt"):
        for line in f.read_text(encoding="utf-8-sig", errors="replace").splitlines():
            m = re.match(r"\s*([A-Z][A-Z0-9]{2})\s*=", line)
            if m:
                tags.add(m.group(1))
    return tags


def state_files(game: Path) -> dict[int, Path]:
    """State id -> its history file in the base game."""
    out: dict[int, Path] = {}
    for f in (game / "history" / "states").glob("*.txt"):
        m = re.match(r"\s*(\d+)", f.name)
        if m:
            out[int(m.group(1))] = f
    return out


def cost_words(key: str, usual: int, other: int, when: str) -> list[str]:
    """The text of a decision's custom_cost_text. The game asks for three: the price, the price of somebody who cannot pay
    it (without that line it shows the bare key), and the tooltip. The price sits beside the decision's name, so it is short."""
    return [f' {key}: "£pol_power §Y{usual}/{other}§!"', f' {key}_blocked: "£pol_power §R{usual}/{other}§!"',
            f' {key}_tooltip: "It costs £pol_power §Y{usual}§!, or §Y{other}§! {when}, to take the decision"']
