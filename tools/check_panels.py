"""Every number a panel shows has to be explained where it stands (called by tools/check.py).

A panel is a window of ours in mod/interface. Whoever points at a number, a price, a bar or a gauge must get a tooltip, and:
- the tooltip exists and says more than a title;
- a value that stands alone, without words, is in the tooltip as well, so that the tooltip is about that number and not about its neighbor;
- a price on a button is in the tooltip too.
Written for 1.7.2, when the numbers beside the movements and beside both gauges had none: only the name and the bar did."""
from __future__ import annotations

import re

from common import MOD

SPOKEN = re.compile(r"\[(?:\w+\.)*(\w+)\]")
VALUE = re.compile(r"\[\?([^\]|]+)")
DRAWN = re.compile(r"GFX_dsa_(?:bar_(?!mark)|gauge_)")       # pictures that show a number


def texts() -> dict[str, str]:
    out = {}
    for path in (MOD / "localisation" / "english").glob("*.yml"):
        out.update(re.findall(r'(?m)^ ([\w.]+):\d* "(.*)"\s*$', path.read_text(encoding="utf-8-sig")))
    return out


def scripted() -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for path in (MOD / "common" / "scripted_localisation").glob("*.txt"):
        for block in path.read_text(encoding="utf-8-sig").split("defined_text = {")[1:]:
            out[re.search(r"name = (\w+)", block)[1]] = re.findall(r'localization_key = "?([\w.]+)', block)
    return out


def elements(text: str) -> list[tuple[str, str]]:
    """(kind, body) of each text box, button and icon."""
    out = []
    for m in re.finditer(r"\b(instantTextBoxType|buttonType|iconType) = \{", text, re.I):
        depth, i = 1, m.end()
        while depth:
            depth += {"{": 1, "}": -1}.get(text[i], 0)
            i += 1
        out.append((m[1].lower(), text[m.end():i - 1]))
    return out


def check(err) -> int:
    """Reports through `err` each number on a panel that no tooltip explains. Returns how many it looked at."""
    loc, choices, seen, count = texts(), scripted(), set(), 0

    def said(key: str, depth: int = 0) -> str:
        """All that a text can say, with every choice of a scripted text in it."""
        words = loc.get(key, "")
        return words if depth > 5 else SPOKEN.sub(lambda m: " / ".join(said(k, depth + 1) for k in choices[m[1]]) if m[1] in choices else m[0], words)

    for path in sorted((MOD / "interface").glob("dsa_*.gui")):
        for kind, body in elements(path.read_text(encoding="utf-8-sig")):
            get = lambda what: (re.search(rf'\b{what} = "?([\w.]+)', body) or [None, ""])[1]
            shown = said(get("buttonText") or get("text"))
            plain = re.sub(r"\[[^\]]*\]|£\w+|§.", " ", shown)
            numbers = set(re.findall(r"(?<![\w.])\d+(?:\.\d+)?", plain))
            values = {v.split("^")[0].split(".")[-1] for v in VALUE.findall(shown) if not v.endswith(".GetFlag")}
            drawn = kind == "icontype" and DRAWN.search(body)
            where = f"{path.name}: {get('name')}"
            if where in seen or not (numbers or values or drawn):
                continue
            seen.add(where)
            count += 1
            tip = said(get("pdx_tooltip"))
            if len(re.sub(r"\[[^\]]*\]|§.", " ", tip.partition("\\n")[2] or tip).split()) < 4:
                err(f"{where} shows a number ({shown.strip()[:60] or 'drawn'}) and has no tooltip that explains it")
                continue
            alone = not re.search(r"[A-Za-z]{3}", plain)      # with words beside it ("Closed, 90 days") it says itself what it counts
            for v in sorted(set() if not alone and kind != "buttontype" else values - {x.split("^")[0].split(".")[-1] for x in VALUE.findall(tip)}):
                err(f"{where} shows {v}, and its tooltip does not mention it")
            if alone or kind == "buttontype":
                for n in sorted(numbers - set(re.findall(r"\d+(?:\.\d+)?", tip))):
                    err(f"{where} shows {n}, and its tooltip does not mention it")
    return count
