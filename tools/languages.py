"""English text for players whose game runs in another language.

The game looks up a text only in its own language. A mod with English files alone shows them bare ids, and countries with no name at
all (seen in French, 24 December 2026, with 1.4.0). So the build copies every English file into the game's other languages.

The copies are about ten times the English text and say nothing new, so git ignores them: tools/generate.py writes them, and
tools/release.py will not call a release ready without them.
"""
from __future__ import annotations

import shutil

from common import MOD

OTHERS = ["braz_por", "french", "german", "japanese", "korean", "polish", "russian", "simp_chinese", "spanish"]
ROOM = MOD / "localisation"
HEAD = b"\xef\xbb\xbfl_english:"


def copies():
    """(path, bytes) of every copy, from the English files as they stand."""
    for f in sorted((ROOM / "english").rglob("*_l_english.yml")):
        raw = f.read_bytes()
        if not raw.startswith(HEAD):
            raise SystemExit(f"{f}: must start with a byte-order mark and l_english:")
        for lang in OTHERS:
            rel = f.relative_to(ROOM / "english")
            yield ROOM / lang / rel.with_name(rel.name.replace("_l_english", f"_l_{lang}")), raw.replace(HEAD, HEAD.replace(b"english", lang.encode()), 1)


def write() -> None:
    for lang in OTHERS:
        shutil.rmtree(ROOM / lang, ignore_errors=True)
    for path, raw in copies():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)


def stale() -> list[str]:
    """The copies that are missing or differ from the English."""
    return [str(p.relative_to(MOD)) for p, raw in copies() if not p.exists() or p.read_bytes() != raw]
