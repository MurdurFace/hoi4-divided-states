"""Stacked layout for the state focus trees (docs/design/focus_layout.md).

Every tree was laid out as one strip: politics, economy, army, foreign policy and the state's own branches side by side
on the top rows, 129 columns wide and 7 deep on average, where a base game tree of the same size is 57 by 13. A tree with
`layout = "stacked"` in its [tree] table is placed here instead. The x values in its data only say which focus stands to
the left of which; the y values say how far a focus stands below the root of its branch.

1. A branch is every focus joined by prerequisites. It is drawn as a tree: each focus over the middle of what hangs from it,
   siblings together, and the lines of one parent clear of the lines of the next.
2. Branches of which a state can only see one at a time (the five agendas) share one place.
3. The branches are packed into the narrowest tree that is at most MAX_ROWS deep, politics at the top left.
"""
from __future__ import annotations

import math

GAP = 2          # columns between two focuses on a row, or the game draws their titles over each other
BRANCH_GAP = 2   # empty columns between two branches
MAX_ROWS = 15
SPACING_X, SPACING_Y = 96, 130   # pixels: focus_spacing in the game's interface/nationalfocusview.gui


def parents(f: dict) -> list[str]:
    return f.get("requires", []) + f.get("requires_any", [])


def branches(focuses: dict[str, dict]) -> list[list[str]]:
    group = {fid: fid for fid in focuses}

    def find(a):
        while group[a] != a:
            group[a] = group[group[a]]
            a = group[a]
        return a
    for fid, f in focuses.items():
        for p in parents(f):
            if p in focuses:
                group[find(fid)] = find(p)
    out: dict[str, list[str]] = {}
    for fid in focuses:
        out.setdefault(find(fid), []).append(fid)
    return list(out.values())


def draw(ids: list[str], focuses: dict[str, dict]) -> dict[str, tuple[int, int]]:
    """One branch. Where two paths of different length meet and the line of the short one would pass through the long one, the
    end of the short path moves down beside the end of the long one."""
    sunk: dict[str, int] = {}
    own = {i: focuses[i] for i in ids}
    while True:
        place = draw_once(ids, focuses, sunk)
        new = {}
        for p, _, _ in passes(own, place):
            floor = min(place[i][1] for i in ids if p in parents(focuses[i])) - 1
            if floor > place[p][1]:
                new[p] = floor
        if not new:
            return place
        sunk |= new


def draw_once(ids: list[str], focuses: dict[str, dict], sunk: dict[str, int]) -> dict[str, tuple[int, int]]:
    """One branch: focus -> (column, row), from (0, 0). Siblings a later focus needs together (either of two choices leads
    on, or both do) form one group; every other focus hangs from the group of its lowest parent. Groups are placed as a
    tree: each over the middle of what hangs from it, and no part of one stands over or under a line of another."""
    top = min(focuses[i]["y"] for i in ids)
    row = {i: max(focuses[i]["y"] - top, sunk.get(i, 0)) for i in ids}
    need = {i: [p for p in parents(focuses[i]) if p in row] for i in ids}
    for _ in ids:   # a focus stands below everything it needs
        for i in ids:
            row[i] = max([row[i]] + [row[p] + 1 for p in need[i]])
    # Which focuses form a group.
    head = {i: i for i in ids}

    def group(a):
        while head[a] != a:
            a = head[a]
        return a
    for i in sorted(ids, key=row.get):
        low = [p for p in need[i] if row[p] == max(row[q] for q in need[i])]
        above = {p: {group(q) for q in need[p]} for p in low}
        for p in low[1:]:
            if above[p] == above[low[0]] and group(p) != group(low[0]):
                head[group(p)] = group(low[0])
    members: dict[str, list[str]] = {}
    for i in ids:
        members.setdefault(group(i), []).append(i)

    def left(i):
        return (focuses[i]["x"], i)
    for m in members.values():
        m.sort(key=left)
    children: dict[str | None, list[str]] = {}
    for g, m in members.items():
        low = max((p for i in m for p in need[i]), key=lambda p: (row[p], left(p)), default=None)
        children.setdefault(group(low) if low else None, []).append(g)

    def spread(g):   # where a group's children point: the members they need, then their own order
        return lambda c: (min((left(p)[0] for i in members[c] for p in need[i] if p in members[g]), default=0), left(members[c][0]))

    def place(g) -> tuple[dict[str, float], dict[int, tuple[float, float]]]:
        """A group and all below it: columns, with the group's middle at 0, and what it covers on each row."""
        m = members[g]
        at = {i: float(GAP) * k - GAP * (len(m) - 1) / 2 for k, i in enumerate(m)}
        r = row[m[0]]
        cover = {r: (at[m[0]], at[m[-1]])}
        kids = sorted(children.get(g, []), key=spread(g))
        parts = [place(k) for k in kids]
        for (_, c), k in zip(parts, kids):   # a line passing rows on the way down
            for y in range(r + 1, row[members[k][0]]):
                c[y] = (0.0, 0.0)
        below, spots = beside(parts)
        if spots:
            mid = (spots[0] + spots[-1]) / 2
            for (xs, _), dx in zip(parts, spots):
                at |= {i: x + dx - mid for i, x in xs.items()}
            for y, (a, b) in below.items():
                a, b = a - mid, b - mid
                old = cover.get(y)
                cover[y] = (min(a, old[0]), max(b, old[1])) if old else (a, b)
            if r + 1 in cover:   # the line across, from the group to its children
                cover[r + 1] = (min(cover[r + 1][0], cover[r][0]), max(cover[r + 1][1], cover[r][1]))
        return at, cover

    def beside(parts):
        """Puts parts side by side, each as near the ones before it as its rows allow."""
        cover: dict[int, tuple[float, float]] = {}
        spots: list[float] = []
        for _, c in parts:
            dx = max((cover[y][1] + GAP - a for y, (a, _) in c.items() if y in cover), default=spots[-1] + GAP if spots else 0.0)
            if spots:
                dx = max(dx, spots[-1] + GAP)
            spots.append(dx)
            for y, (a, b) in c.items():
                cover[y] = (min(cover[y][0], a + dx) if y in cover else a + dx, b + dx if y not in cover else max(cover[y][1], b + dx))
        return cover, spots

    tops = sorted(children[None], key=lambda g: left(members[g][0]))
    parts = [place(g) for g in tops]
    _, spots = beside(parts)
    at = {i: x + dx for (xs, _), dx in zip(parts, spots) for i, x in xs.items()}
    # Whole columns: halves go left, and a row that closes up by it moves on.
    out: dict[str, int] = {}
    rows: dict[int, int] = {}
    for i in sorted(ids, key=lambda i: (at[i], row[i])):
        out[i] = max(math.floor(at[i] + 1e-6), rows.get(row[i], -10 ** 6) + GAP)
        rows[row[i]] = out[i]
    least = min(out.values())
    return {i: (out[i] - least, row[i]) for i in ids}


def size(b: dict[str, tuple[int, int]]) -> tuple[int, int]:
    return max(x for x, _ in b.values()) + 1, max(y for _, y in b.values()) + 1


def pack(sizes: list[tuple[int, int]], width: int, rows: int) -> list[tuple[int, int]] | None:
    """Each box at the highest, then leftmost, free place; None if one does not fit."""
    taken: list[tuple[int, int, int, int]] = []
    out = []
    for w, h in sizes:
        spot = None
        for y in range(0, rows - h + 1):
            x = 0
            while x + w <= width:
                hit = next((t for t in taken if x < t[2] + BRANCH_GAP and t[0] < x + w + BRANCH_GAP and
                            y < t[3] + 1 and t[1] < y + h + 1), None)
                if hit is None:
                    spot = (x, y)
                    break
                x = hit[2] + BRANCH_GAP
            if spot:
                break
        if spot is None:
            return None
        taken.append((spot[0], spot[1], spot[0] + w, spot[1] + h))
        out.append(spot)
    return out


def stack(focuses: dict[str, dict], first: str, alternatives: list[set[str]]) -> dict[str, tuple[int, int]]:
    """Places a whole tree. `first` is a focus of the branch that stands at the top left; each set in `alternatives` is a
    group of which only one is ever on screen, and these sets share one place."""
    drawn = [draw(ids, focuses) for ids in branches(focuses)]
    blocks: list[list[dict]] = []
    shared: list[dict] = []
    for b in drawn:
        if any(set(b) <= a for a in alternatives):
            shared.append(b)
        else:
            blocks.append([b])
    if shared:
        blocks.append(shared)

    def left(block):
        return min(focuses[i]["x"] for b in block for i in b)
    dims = {id(k): (max(size(b)[0] for b in k), max(size(b)[1] for b in k)) for k in blocks}
    blocks.sort(key=lambda k: (first not in k[0], -(dims[id(k)][0] * dims[id(k)][1] >= 60), left(k)))
    sizes = [dims[id(k)] for k in blocks]
    best = None
    for width in range(max(w for w, _ in sizes), sum(w + BRANCH_GAP for w, _ in sizes) + 1):
        best = pack(sizes, width, MAX_ROWS)
        if best:
            break
    out = {}
    for k, (x, y) in zip(blocks, best):
        for b in k:
            for i, (a, c) in b.items():
                out[i] = (x + a, y + c)
    return out


def passes(focuses: dict[str, dict], place: dict[str, tuple[int, int]]) -> list[tuple[str, str, str]]:
    """(from, to, the focus their line passes through)"""
    at = {p: i for i, p in reversed(place.items())}
    return [(p, i, at[(place[i][0], y)]) for i, f in focuses.items() for p in parents(f) if p in place and i in place
            for y in range(place[p][1] + 1, place[i][1]) if (place[i][0], y) in at]


def crossings(focuses: dict[str, dict], place: dict[str, tuple[int, int]]) -> list[str]:
    """Lines that pass through a focus on the way to another, for a person to look at."""
    out = [f"the line from {p} to {i} passes {q}" for p, i, q in passes(focuses, place)]
    out += [f"{i} does not stand below {p}" for i, f in focuses.items() for p in parents(f)
            if p in place and place[i][1] <= place[p][1]]
    # The red either/or line between two focuses on a row runs through the title of whatever stands between them. In a row
    # where each excludes all the others nothing else is possible, and the line says what is true of the one in the middle.
    apart = {frozenset((a, b)) for a, f in focuses.items() for b in f.get("exclusive", [])}
    for a, f in focuses.items():
        for b in f.get("exclusive", []):
            if a in place and b in place and place[a][1] == place[b][1] and place[a][0] < place[b][0]:
                out += [f"the either/or line from {a} to {b} runs through {q}" for q, (x, y) in place.items()
                        if y == place[a][1] and place[a][0] < x < place[b][0] and not {frozenset((a, q)), frozenset((q, b))} <= apart]
    # Under each row, the lines across: two parents that share no child must not share a stretch.
    span: dict[int, list[tuple[int, int, str, set[str]]]] = {}
    for p, (x, y) in place.items():
        kids = {i for i, f in focuses.items() if p in parents(f) and i in place}
        if kids:
            xs = [x] + [place[i][0] for i in kids]
            span.setdefault(y, []).append((min(xs), max(xs), p, kids))
    for row in span.values():
        row.sort()
        for k, (a, b, p, kids) in enumerate(row):
            out += [f"the lines under {p} and {q} run together" for c, _, q, others in row[k + 1:] if c < b and not kids & others]
    return out
