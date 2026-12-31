# The panels in the decisions window

What a rule of this mod looks like to the player. Built for 1.7.1.

The game lists decisions one under another, each with a long name, an icon and an envelope. A rule with a number of its own had that number in a
paragraph above the list. The panels put the number, what it means and the buttons that move it on one line.

## What every panel has

- **One line that says what the panel is,** and the political power icon once, at its end. The prices on the buttons are plain numbers.
- **One row for each thing:** its name, its state in a few words, and up to three buttons (four small ones).
- **A bar** where a number runs from 0 to a known end and something happens at a mark. A bar takes the place of the first button.
- **No counts the game shows elsewhere:** factories, divisions, manpower. Only rules that this mod adds.
- **A tooltip on the row** with the number, what moves it each month, and what comes at which mark.
- **A tooltip on the button** with what it does, how often it can be used, and why it is closed now.
- A row that has nothing to say is not drawn. A panel with no rows is not drawn.

## Which ones there are

| Panel | Who sees it | Built by |
| --- | --- | --- |
| Affairs of State | every state and province | `tools/own_feet.py` |
| Disputes | states with a quarrel | `tools/dispute_panel.py` |
| Across the Border | states, Mexico and provinces with a quarrel over the border | `tools/border_panel.py` |
| Our Federation, A Restless Member | members and leaders of a federation | `tools/federation_panel.py` |
| The Proclamation | a state that has announced a Union | `tools/proclaim_panel.py` |
| Emergency Rule | states that may declare martial law | `tools/emergency_panel.py` |
| Movements, Restoring the Union | everyone it concerns | `tools/movement_panel.py`, `tools/claims.py` |
| The rules of one country or a few | see `data/panels/` | `tools/country_panels.py` |

`data/panels/` holds the nine provinces, Newfoundland, Ottawa, the shared Confederation panel of the provinces, the parts of a province that may
leave it, the breakaways and free cities, Columbia, the Columbus Restoration, the charter of a league, Washington's treasury, Arizona's river
and Hawaii's islands.

**Left as the game's own rows:** Alaska, Guam, Samoa, the installations, foreign trade, divisions, machines, treaties and title, and the
countries overseas, and Washington's embassies. They are lists of single choices with no number behind them, and their longer names and texts are the point.
Conquered Land and Federal Claims are lists as well, because they are chosen on the map.

## How a file in `data/panels/` works

The decisions stay in `data/world/` or `data/columbus.toml`, and the AI goes on using them. People get a button for each one. Its price, conditions,
waiting time and effects are read from the decision, so there is one place to change a number. The panel's file has the layout and the words the
script cannot give. `tools/country_panels.py` lists the keys.

Generation stops when

- a decision of a replaced category has no button,
- an effect has no words (say it with `does`),
- a condition has no words (say it with `locks`),
- a label, a name, a state or the line at the top is too wide for its place, measured in the game's own font.

A person's waiting time is kept in a flag and a day (`<decision>_rest`, `<decision>_rest_until`), a single use in `<decision>_used`.

## Testing them

`tools/press_buttons.py` writes a probe into a copy of the mod: each month every country with a panel presses its open
buttons at random. It reports a button that opened, a closed button that gives no reason, and a panel with more rows than room. The results for
1.7.1 are in [testing_1_7.md](../testing/testing_1_7.md).
