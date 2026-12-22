# The layout of the focus trees

Status: **built for all 26 trees on 22 December 2026.** Texas, California, New York, New Jersey and North Carolina came
first and were approved; the other 21 have not been seen in the game. Placed by `tools/focus_layout.py`.

A state tree shows about 137 focuses, as many as a large base game tree (136). Until 0.10 it was one strip 129 columns
wide and 7 rows deep, where the base game's is 57 by 13 (medians, version 1.20.2).

A tree with `layout = "stacked"` in the `[tree]` table of its data file is placed by the generator:

- Focuses joined by prerequisites form a branch. Each focus stands over the middle of what hangs from it, and the lines
  under one focus stay clear of the lines under the next.
- Shared focuses the state can never see take no room. The five agendas share one place, as only one shows at a time.
- The branches are packed into the narrowest tree at most 15 rows deep, politics at the top left. The continuous focuses
  move below it.

In the data, `x` then only says which focus stands left of which, `y` how far it stands below the root of its branch,
and `dx` of an `[[include]]` where the shared branch stands among the state's own.

The generator warns when a line passes through a focus, or when the lines of two focuses run together. A focus that needs
one from another branch should ask for it in `available` (`has_completed_focus`), or the line crosses the tree.
Fourteen focuses in the 21 trees did so and now ask in `available`; when each unlocks has not changed.

| | Before | Stacked |
| --- | --- | --- |
| Texas | 112 by 7 | 40 by 14 |
| California | 151 by 7 | 54 by 12 |
| New York | 125 by 7 | 49 by 15 |
| New Jersey | 114 by 7 | 46 by 12 |
| North Carolina | new | 50 by 15 |
| Alabama | 134 by 7 | 38 by 15 |
| Washington (federal) | 78 by 7 | 35 by 14 |
| Georgia | 121 by 6 | 48 by 14 |
| Indiana | 126 by 7 | 49 by 13 |
| Illinois | 126 by 7 | 50 by 13 |
| Kentucky | 105 by 7 | 45 by 13 |
| Louisiana | 119 by 7 | 48 by 13 |
| Massachusetts | 109 by 8 | 55 by 10 |
| Michigan | 132 by 7 | 53 by 13 |
| Minnesota | 126 by 7 | 54 by 12 |
| Missouri | 128 by 8 | 57 by 11 |
| Montana | 125 by 7 | 43 by 15 |
| Ohio | 120 by 7 | 43 by 14 |
| Oklahoma | 128 by 7 | 56 by 10 |
| Pennsylvania | 131 by 8 | 49 by 13 |
| Tennessee | 126 by 8 | 45 by 13 |
| Utah | 124 by 8 | 47 by 13 |
| Virginia | 119 by 7 | 51 by 11 |
| Wisconsin | 126 by 7 | 52 by 13 |
| Washington State | 119 by 6 | 44 by 14 |
| West Virginia | 105 by 7 | 48 by 13 |
