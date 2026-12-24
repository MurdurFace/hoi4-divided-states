"""Pre-upload checks for a Workshop release.

Usage:  python tools/release.py

Regenerates the mod, runs every check, and confirms the release is ready: the version is new, the change notes
describe it, the thumbnail exists, the working tree is committed, and the Workshop ID (after the first upload)
is recorded. It changes nothing in git and uploads nothing; see docs/workshop/releasing.md for the upload.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import languages  # noqa: E402
from common import MOD, ROOT, load_table  # noqa: E402


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)


def main() -> None:
    problems, notes = [], []
    settings = load_table()["settings"]
    version = settings["mod_version"]

    gen = run([sys.executable, "tools/generate.py"])
    if gen.returncode:
        problems.append("tools/generate.py failed:\n" + gen.stdout[-2000:] + gen.stderr[-2000:])
    chk = run([sys.executable, "tools/check.py"])
    if chk.returncode:
        problems.append("tools/check.py failed:\n" + chk.stdout[-2000:])

    old = languages.stale()
    if old:
        problems.append(f"{len(old)} text files for other languages are missing or out of date: run tools/generate.py")

    script = run([sys.executable, "tools/check_script.py"])
    if script.returncode:
        problems.append("tools/check_script.py failed:\n" + (script.stdout + script.stderr)[-2000:])

    tags = run(["git", "tag", "--list", "v*"]).stdout.split()
    if f"v{version}" in tags:
        problems.append(f"Version {version} was already released (git tag v{version}); raise mod_version in data/nations.toml")

    changelog = (ROOT / "docs" / "workshop" / "changelog.md").read_text(encoding="utf-8")
    top = re.search(r"^## (\S+)", changelog, re.M)
    if not top or top.group(1) != version:
        problems.append(f"docs/workshop/changelog.md has no entry for {version} at the top")
    else:
        # Steam cuts the change notes too: the 0.9.0 entry, at about 11,000 characters, stopped mid-sentence.
        entry = changelog[top.end():].split("\n## ", 1)[0].strip()
        if len(entry) > 7500:
            problems.append(f"The {version} change notes are {len(entry)} characters; Steam cuts them near 8000")

    if not (MOD / "thumbnail.png").exists():
        problems.append("mod/thumbnail.png is missing: run tools/make_thumbnail.py, then tools/generate.py")
    elif (MOD / "thumbnail.png").stat().st_size >= 1024 * 1024:
        problems.append("mod/thumbnail.png is 1 MB or larger; the launcher refuses it")
    # Steam cuts a Workshop description at 8000 characters; the 0.8.0 description reached 8141.
    desc = (ROOT / "docs" / "workshop" / "description.txt").read_text(encoding="utf-8")
    if len(desc) > 8000:
        problems.append(f"docs/workshop/description.txt is {len(desc)} characters; Steam allows 8000")

    status = run(["git", "status", "--porcelain"]).stdout.strip()
    if status:
        problems.append("Uncommitted changes: commit them so the release matches a commit\n" + status[:1500])

    descriptor = (MOD / "descriptor.mod").read_text(encoding="utf-8")
    if "remote_file_id" in descriptor:
        notes.append("Updating the existing Workshop item " + re.search(r'remote_file_id="(\d+)"', descriptor).group(1))
    else:
        notes.append("No Workshop ID yet: this upload will create a new Workshop item. Afterward, record its ID "
                     "as workshop_id in data/nations.toml.")

    if problems:
        print("NOT READY\n\n" + "\n\n".join(problems))
        sys.exit(1)
    print(f"Ready to upload {settings['mod_name']} {version}.")
    for n in notes:
        print(" - " + n)
    print(f" - Change notes: the '## {version}' entry in docs/workshop/changelog.md")
    print(f" - After uploading: git tag v{version} && git push origin v{version}")


if __name__ == "__main__":
    main()
