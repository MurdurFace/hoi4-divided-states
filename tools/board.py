"""A panel of rows and buttons inside the decisions, in the look of Affairs of State (tools/own_feet.py): on the left what a row is and where it
stands, on the right up to three buttons (four small ones), each one line: its name, and its price or the days left.

The game gives a category one window of a fixed height, so there is a category for each number of rows and a country sees the one that fits.
Which rows show is worked out once a day and after each click; what a button says and whether it is open is read live."""
from __future__ import annotations

import re

from movement_panel import BAR_LEFT, BAR_UP, FRAMES
from own_feet import KEY_STEP, KEY_WIDTH, KEY_X, KEY_Y, STEP, TOP
from movement_panel import icon
from panels import FRAMES as READINGS
from panels import GAUGE_WIDTH, GAUGE_X, GAUGE_Y, TEXT_WIDTH, TEXT_X, text_box

SMALL_WIDTH, SMALL_STEP = 84, 88
GAUGE_HEIGHT = 126   # what a gauge takes above the rows, with its number
LABEL_ROOM = 78      # the box of a button's name is 80 wide, and the game cuts a name that fills it
FONT: dict[str, int] = {}


def neither(cond: str) -> str:
    """The inside of a `NOT = { A B }` that is the whole of a reason, where one failing condition should be enough to show it."""
    if not (m := re.fullmatch(r"\s*NOT = \{(.*)\}\s*", cond, re.S)):
        return ""
    depth, count = 0, 0
    for sign in re.findall(r"[{}]|(?:>|<|=)", m[1]):
        count += depth == 0 and sign in "<>="
        depth += {"{": 1, "}": -1}.get(sign, 0)
        if depth < 0:       # the first NOT ended before the last bracket
            return ""
    return m[1].strip() if count > 1 else ""


def width_of(c, words: str) -> int:
    """How wide a line is in the panels' font, in pixels. A number counts as three digits; a name filled in by the game counts as nothing."""
    if not FONT:
        text = (c.game / "gfx" / "fonts" / "hoi_16mbs.fnt").read_text(encoding="utf-8", errors="replace")
        FONT.update({chr(int(i)): int(w) for i, w in re.findall(r"char id=(\d+)\s.*?xadvance=(\d+)", text)})
    words = re.sub(r"£\w+", "MM", re.sub(r"\[(?!\?)[^\]]*\]", "", re.sub(r"\[\?[^\]]*\.Get\w+\]", "", re.sub(r"§.", "", words))))
    words = re.sub(r"\[\?(?:\w+_)?(?:members|num_owned_states)\|0\]", "00", words)       # never more than two digits
    return sum(FONT.get(ch, 9) for ch in re.sub(r"\[\?[^\]]*\]", "000", words))


class Board:
    def __init__(self, c, key: str, title: str, says: str, who: str, picture: str, priority: int) -> None:
        """`who` is the trigger for the countries that have the panel; the AI never sees it."""
        self.c, self.k, self.title, self.says, self.who, self.picture, self.priority = c, f"{c.prefix}_{key}", title, says, who, picture, priority
        self.p, self.rows, self.texts, self.triggers, self.effects, self.daily = c.prefix, [], [], [], [], []
        self.frames: list[str] = []
        self.head: list[str] = []         # what stands above the rows
        self.fits(says, 460, "the line at the top")

    def fits(self, words: str, most: int, what: str) -> None:
        if (w := width_of(self.c, words)) > most:
            self.c.errors.append(f"{self.k}: {what}, '{words}', is {w} pixels wide and has room for {most}")

    def choose(self, name: str, options: list[tuple[str, str]]) -> str:
        """Words that change: the first option whose trigger holds, and nothing if none does."""
        name, body = f"{self.k}_{name}", []
        for n, (cond, words) in enumerate(options if not options[-1][0] else [*options, ("", "")]):
            body.append("\ttext = {\n" + (f"\t\ttrigger = {{ {cond} }}\n" if cond else "") + f"\t\tlocalization_key = {name}_{n}\n\t}}\n")
            self.c.loc.append(f' {name}_{n}: "{words}"')
            self.c.check_script(cond, f"tools/board.py {name}")
            if name.endswith("_why") and (several := neither(cond)):
                self.c.errors.append(f"{name}: 'NOT = {{ {several} }}' holds only if none of these does; write NOT = {{ AND = {{ ... }} }}")
        self.texts.append(f"defined_text = {{\n\tname = {name}\n{''.join(body)}}}\n")
        return f"[{name}]"

    def tipped(self, box: str, tip: str) -> str:
        return box.replace("\t\t}\n", f"\t\t\tpdx_tooltip = \"{tip}\"\n\t\t}}\n")

    def days(self, name: str, until: str, most: int) -> str:
        """The days until the day kept in `until`; returns the variable that holds them."""
        v = f"{self.k}_{name}_days"
        self.daily.append(f"\tset_variable = {{ {v} = {until} }} subtract_from_variable = {{ {v} = global.num_days }} clamp_variable = {{ var = {v} min = 0 max = {most} }}")
        return v

    def row(self, rid: str, shown: str, name: str, status: list[tuple[str, str]], tip: str) -> None:
        key = f"{self.k}_{rid}"
        for words in (name, *(w for _, w in status)):
            self.fits(words, 144, f"row {rid}")
        self.c.loc += [f' {key}_name: "{name}"', f' {key}_status: "{self.choose(f"{rid}_state", status)}"', f' {key}_tooltip: "{tip}"']
        self.rows.append((rid, shown, [self.tipped(text_box(f"{rid}_name", 14, 1, 144, f"{key}_name", height=18), f"{key}_tooltip"),
                                       self.tipped(text_box(f"{rid}_status", 14, 17, 144, f"{key}_status", height=18), f"{key}_tooltip")]))

    def meter(self, var: str, *, full: int = 100, mark: int | None = None, color: str = "neutrality") -> None:
        """A bar in the first button's place of the last row, with a mark at the number that matters."""
        rid, _, parts = self.rows[-1]
        name, tip = f"m_{rid}", f"\t\t\t\tpdx_tooltip = \"{self.k}_{rid}_tooltip\"\n"
        frame = f"{self.k}_{rid}_frame"
        self.daily.append(f"\tset_variable = {{ {frame} = {var} }} divide_variable = {{ {frame} = {full / (FRAMES - 1):g} }} round_variable = {frame} "
                          f"add_to_variable = {{ {frame} = 1 }} clamp_variable = {{ var = {frame} min = 1 max = {FRAMES} }}")
        parts.append(icon(f"{name}_bar", f"GFX_{self.p}_bar_{color}", KEY_X - BAR_LEFT + 5, KEY_Y + 5 - BAR_UP, tip))
        if mark is not None:
            parts.append(icon(f"{name}_mark", f"GFX_{self.p}_bar_mark", KEY_X + 5 + round(mark * 100 / full) - 3, KEY_Y + 5 - BAR_UP, tip))
        self.frames.append(f"\t\t\t{name}_bar = {{ frame = {frame} }}\n")

    def gauge(self, var: str, face: str, lines: list[str], steps: list[tuple[str, str]], tip: str) -> None:
        """The brass gauge above the rows (tools/make_gauge.py), with two lines and the next step beside it, as Washington has in tools/panels.py."""
        key = f"{self.k}_gauge"
        self.daily.append(f"\tset_variable = {{ {key}_frame = {var} }} divide_variable = {{ {key}_frame = {100 / (READINGS - 1):g} }} round_variable = {key}_frame "
                          f"add_to_variable = {{ {key}_frame = 1 }} clamp_variable = {{ var = {key}_frame min = 1 max = {READINGS} }}")
        self.frames.append(f"\t\t\tgauge_needle = {{ frame = {key}_frame }}\n")
        for n, words in enumerate(lines):
            self.fits(words, TEXT_WIDTH, f"line {n + 1} beside the gauge")
        for _, words in steps:
            self.fits(words, 3 * TEXT_WIDTH - 60, "the next step beside the gauge")          # three lines, less what the line breaks waste
        self.c.loc += [f' {key}_value: "§Y[?{var}|0]§! of 100"', *(f' {key}_line_{n}: "{words}"' for n, words in enumerate(lines)),
                       f' {key}_next: "{self.choose("gauge_step", steps)}"', f' {key}_tooltip: "{tip}"']
        pointed = f"\t\t\tpdx_tooltip = \"{key}_tooltip\"\n"
        self.head = [icon("gauge_face", f"GFX_{self.p}_gauge_{face}", GAUGE_X, GAUGE_Y, pointed), icon("gauge_needle", f"GFX_{self.p}_gauge_needle", GAUGE_X, GAUGE_Y, pointed),
                     text_box("gauge_value", GAUGE_X, GAUGE_Y + 98, GAUGE_WIDTH, f"{key}_value", "hoi_18mbs", "center", 24, f"{key}_tooltip"),
                     *(text_box(f"gauge_line_{n}", TEXT_X, 14 + 20 * n, TEXT_WIDTH, f"{key}_line_{n}", tip=f"{key}_tooltip") for n in range(len(lines))),
                     text_box("gauge_next", TEXT_X, 18 + 20 * len(lines), TEXT_WIDTH, f"{key}_next", height=64, tip=f"{key}_tooltip")]

    def button(self, bid: str, slot: int, label: str, title: str, desc: str, free: str, effect: str, *, cost: int = 0, shown: str = "", lit: str = "",
               second: list[tuple[str, str]] = (), locks: list[tuple[str, str]] = (), small: bool = False, wide: bool = False, closing: str = "§GClick to do it.§!") -> None:
        """In the last row. `free`: all it needs besides the price. `lit`: its work is under way or done. `second`: what stands in place of the
        price, `locks`: why it is closed, both the first that holds."""
        key, name, parts = f"{self.k}_{bid}", f"b_{bid}", self.rows[-1][2]
        width = SMALL_WIDTH if small else KEY_WIDTH
        x, sprite = KEY_X + slot * (SMALL_STEP if small else KEY_STEP), f"GFX_{self.p}_key" + ("_small" if small else "")
        run = f"GFX_{self.p}_key" + ("_small" if small else "") + "_run"
        poor = f"NOT = {{ has_political_power > {cost - 0.1:g} }}"
        open_ = f"{free} has_political_power > {cost - 0.1:g}" if cost else free
        if "add_political_power = -" in effect and "has_political_power" not in open_:
            self.c.errors.append(f"{self.k}: button {bid} takes political power without asking whether there is any")
        price = [*second, *([(open_, f"§Y{cost}§!"), (poor, f"§R{cost}§!"), ("", f"§g{cost}§!")] if cost else [])]
        room = width - (10 if wide else 16)
        beside = max((width_of(self.c, words) for _, words in price), default=0)
        most = room - (beside + 3 if beside else 0)
        self.fits(label, most if small or wide else min(LABEL_ROOM, most), f"button {bid}, beside {beside} pixels")
        why = [*locks, *([(poor, f"§RWe need {cost} political power.§!")] if cost else []), (open_, closing)]
        self.c.loc += [f' {key}_label: "{self.choose(f"{bid}_name", [(open_, label), *([(lit, label)] if lit else []), ("", f"§g{label}§!")])}"',
                       f' {key}_second: "{self.choose(f"{bid}_price", price) if price else ""}"',
                       f' {key}_tooltip: "§Y{title}§!' + (f" (£pol_power {cost})" if cost else "") + f'\\n{desc}\\n\\n{self.choose(f"{bid}_why", why)}"']
        tip = f"\t\t\t\tpdx_tooltip = \"{key}_tooltip\"\n"
        parts.append(f"\t\t\tbuttonType = {{\n\t\t\t\tname = \"{name}\"\n\t\t\t\tspriteType = \"{sprite}\"\n\t\t\t\tposition = {{ x = {x} y = {KEY_Y} }}\n{tip}\t\t\t}}\n")
        names = [name, f"{name}_label"]
        if lit:
            # It lies on the button, which must still be able to feel a click.
            parts.append(icon(f"{name}_run", run, x, KEY_Y, "\t\t\t\talwaystransparent = yes\n"))
            self.triggers.append(f"\t\t\t{name}_run_visible = {{ {shown} {lit} }}\n")
        # The words lie on the button and take the pointer from it, so they carry its tooltip. A click goes through them.
        parts.append(self.tipped(text_box(f"{name}_label", x + (5 if wide else 8), KEY_Y + 4, width - (8 if wide else 14) if small or wide else 80, f"{key}_label", height=16), f"{key}_tooltip"))
        if price:
            parts.append(self.tipped(text_box(f"{name}_second", x + width - 58, KEY_Y + 4, 50, f"{key}_second", align="right", height=16), f"{key}_tooltip"))
            names.append(f"{name}_second")
        if shown:
            self.triggers += [f"\t\t\t{n}_visible = {{ {shown} }}\n" for n in names]
        self.triggers.append(f"\t\t\t{name}_click_enabled = {{ {shown} {open_} }}\n")
        pay = f"add_political_power = -{cost} " if cost else ""
        self.effects.append(f"\t\t\t{name}_click = {{\n\t\t\t\tif = {{ limit = {{ {shown} {open_} }} {pay}{effect} {self.k}_update = yes }}\n\t\t\t}}\n")

    def emit(self, most: int) -> None:
        """`most`: the largest number of rows that can show at once."""
        c, k = self.c, self.k
        head = "# Generated by tools/board.py. Do not edit.\n\n"
        update = [f"{k}_update = {{", f"\tclear_array = {k}_shown", *self.daily]
        update += [f"\tif = {{ limit = {{ {shown} }} add_to_array = {{ {k}_shown = {i} }} }}" for i, (_, shown, _) in enumerate(self.rows)]
        update += [f"\tset_variable = {{ {k}_rows = {k}_shown^num }}", "}\n"]
        picks = [f"\ttext = {{\n\t\ttrigger = {{ check_variable = {{ v = {i} }} }}\n\t\tlocalization_key = {k}_{rid}_row\n\t}}\n" for i, (rid, _, _) in enumerate(self.rows)]
        self.texts.append(f"defined_text = {{\n\tname = {k}_which_row\n{''.join(picks)}}}\n")
        c.loc += [f' {k}_{rid}_row: "{k}_{rid}_row"' for rid, _, _ in self.rows]
        windows = [f"\tcontainerWindowType = {{\n\t\tname = \"{k}_{rid}_row\"\n\t\tposition = {{ x = 0 y = 0 }}\n\t\tsize = {{ width = 508 height = {STEP} }}\n\n{''.join(parts)}\t}}\n"
                   for rid, _, parts in self.rows]
        guis, cats, top = [], [], TOP + (GAUGE_HEIGHT if self.head else 0)
        for n in range(1, most + 1):
            gui, cat = f"{k}_ui_{n}", f"{k}_category_{n}"
            windows.append(f"\tcontainerWindowType = {{\n\t\tname = \"{gui}_window\"\n\t\tposition = {{ x = 0 y = 0 }}\n\t\tsize = {{ width = 100% height = {top + n * STEP + 4} }}\n\n{''.join(self.head)}"
                           f"\t\tgridboxType = {{\n\t\t\tname = \"{k}_rows\"\n\t\t\tposition = {{ x = 0 y = {top} }}\n\t\t\tsize = {{ width = 508 height = {n * STEP} }}\n"
                           f"\t\t\tslotsize = {{ width = 508 height = {STEP} }}\n\t\t\tmax_slots_horizontal = 1\n\t\t\tformat = \"UPPER_LEFT\"\n\t\t}}\n\t}}\n")
            guis.append(f"\t{gui} = {{\n\t\tcontext_type = decision_category\n\t\twindow_name = \"{gui}_window\"\n\t\tvisible = {{ is_ai = no }}\n\t\tai_enabled = {{ always = no }}\n"
                        f"\t\tdynamic_lists = {{\n\t\t\t{k}_rows = {{ array = {k}_shown value = v entry_container = \"[{k}_which_row]\" }}\n\t\t}}\n" +
                        (f"\t\tproperties = {{\n{''.join(self.frames)}\t\t}}\n" if self.frames else "") +
                        f"\t\ttriggers = {{\n{''.join(self.triggers)}\t\t}}\n\t\teffects = {{\n{''.join(self.effects)}\t\t}}\n\t}}\n")
            cats.append(f"{cat} = {{\n\tpriority = {self.priority}\n\ticon = {self.picture}\n\tallowed = {{ always = yes }}\n"
                        f"\tvisible = {{ is_ai = no {self.who} check_variable = {{ {k}_rows = {n} }} }}\n\tvisible_when_empty = yes\n\tscripted_gui = {gui}\n}}\n")
            c.loc += [f' {cat}: "{self.title}"', f' {cat}_desc: "{self.says}"']
        c.check_script("\n".join(update), f"tools/board.py {k}")
        c.emit(f"interface/{k}.gui", "guiTypes = {\n" + "\n".join(windows) + "}\n")
        c.emit(f"common/scripted_guis/{k}.txt", head + "scripted_gui = {\n" + "\n".join(guis) + "}\n")
        c.emit(f"common/scripted_localisation/{k}.txt", head + "\n".join(self.texts))
        c.emit(f"common/scripted_effects/{k}_effects.txt", head + "\n".join(update))
        c.emit(f"common/decisions/categories/{k}.txt", head + "\n".join(cats))
        each = f"limit = {{ is_ai = no {self.who} }} {k}_update = yes"
        c.emit(f"common/on_actions/{k}.txt", head + f"on_actions = {{\n\ton_startup = {{\n\t\teffect = {{ every_country = {{ {each} }} }}\n\t}}\n"
               f"\ton_daily = {{\n\t\teffect = {{ if = {{ {each} }} }}\n\t}}\n}}\n")
