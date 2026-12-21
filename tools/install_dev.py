"""Point the game launcher at this repo's mod/ folder, so edits show up without copying.

Usage:  python tools/install_dev.py

Writes one small file, <game user folder>/mod/<prefix>_dev.mod. Delete that file to undo.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import MOD, load_table, user_dir  # noqa: E402


def main() -> None:
    settings = load_table()["settings"]
    descriptor = (MOD / "descriptor.mod").read_text(encoding="utf-8")
    target = user_dir() / "mod" / f"{settings['file_prefix']}_dev.mod"
    target.parent.mkdir(exist_ok=True)
    # The launcher strips descriptor.mod's final newline, so add one before appending.
    target.write_text(descriptor.rstrip("\n") + f'\npath="{MOD.as_posix()}"\n', encoding="utf-8")
    print(f"Wrote {target}")


if __name__ == "__main__":
    main()
