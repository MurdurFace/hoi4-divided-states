# Affairs of State

Status: **the sites are in the game since 1.2.1, the panel and the plant since 1.7.** The panel's present form is for 1.7.1. `data/works.toml`, `tools/works.py` and
`data/ideas/works.toml`. Until 1.7 the panel was called Put the Unemployed to Work.

## The panel

Rebuilt for 1.7.1, when it was renamed from On Our Own Feet. The first version was a checklist with the number of factories and divisions, which the game shows elsewhere. The panel now shows what the
mod adds, one row for each mechanic, with a button for every decision that helps a new country start (`tools/own_feet.py`, words in `data/works.toml`):

| Row | Buttons | Who sees it, and until when |
| --- | --- | --- |
| Public Works | Going Wage, Relief Rate, and the unpaid way where there is one | All, below five civilian factories |
| A Plant for Arms | Take Over | All, until the plant is taken or they have a military factory |
| The Guard | Volunteers, Regiment, Militia | States and Washington, always |
| The Capitol | Legislature, Favors | States and Washington, always |
| A League of Our Own | Found One | States without an alliance, but not Hawaii or Washington |

It took in the panels At the Capitol, Militia and Leagues. A button is one line: its name, and its price in political power or, after a click, the days left. The icon stands once, in the first line, because one on each button was clutter. The pictures come from `tools/make_keys.py`. The line at the foot names the mod's other panels; a lamp
is lit when a movement is close to a demand, Washington waits for an answer, the Guard stands on a disputed line, or we hold a federal installation.

The AI has the same things as decisions, which people do not see; both run the same effects, prices and waiting times. A person's site or plant is
finished by a hidden event (`dsa_works.2` and `.3`). The game gives a category one window of a fixed height, so there is a category for each number of rows.

Seen in the game as Nevada, Georgia, Manitoba and Washington on 27 December 2026: every button except the camps and No Choice.

## Take Over a Plant

Eight states start with a military factory, and until 1.7 the others got one by focus, after half a year or more. Now a country without one may take over a
plant, once: 35 political power, 3% stability and 60 days, for one military factory with its building slot and 500 rifles. The AI wants it early,
and much less below 35% stability. Friends who play the mod had asked for a military factory in every state (note 29 in
[multiplayer_notes_1_6_1.md](../history/multiplayer_notes_1_6_1.md)).

The power is taken from section 120 of the National Defense Act of 1916, which let the President take over a plant that refused a war order.
Provinces use the War Measures Act of 1914.

## The first civilian factory

Nevada, New Hampshire, Vermont, Idaho, Montana and Wyoming had none in any region, so they could build nothing. From 1.7 each starts with one
(`[start]` in `data/works.toml`). Alaska and the Navajo Nation still have none: they are meant as hard starts.

## Why the sites

The game keeps at least one civilian factory back for consumer goods. Thirty-one of the 61 countries on the map in January 1936 have one
or none, so they could build nothing until a focus gave them a factory, and very little after that. Manitoba, where this was noticed, waits about
140 days for its second.

## How it works

A country with fewer than five civilian factories may build one at a time, each with its building slot, in one of its own regions.

| Way | Political power | Days | At once | Later |
| --- | --- | --- | --- | --- |
| Pay the going wage | 50 | 180 | Stability +2% | |
| Pay relief rates | 25 | 270 | Stability -2%; the labour movement grows | |
| Unpaid work | 10 | 90 | Nothing | The bill |

Unpaid work has three names. *Send the Prisoners* is for Georgia, North Carolina and Florida; Georgia can end it by focus. *Send the Men From the
Camps* is for the eight provinces the federal relief camps reached, until they close them by focus. *Give Them No Choice* is for any other fascist
government.

**The bill** comes 540 days after the first unpaid site, once, for all of them together. Settling it costs 60, 120 or 200 political power for one, two,
or three and more, and a year of *Paying the Men Back*. Denying it costs 4%, 8% or 12% stability and three years of *Built for Nothing*
(stability, consumer goods, construction speed, manpower), and the movements grow. Three sites cost 150 at the going wage, and 230 this way.

The tooltip says beforehand that a bill is coming. The AI mostly pays: democracies the wage, the poor and unstable relief rates. Fascist
governments prefer not to.

## Sources

- Georgia: convict leasing ended in 1908 and county chain gangs replaced it (`docs/research/us/GRG.md`); New Georgia Encyclopedia, "Hard Times on
  a Southern Chain Gang"; University of Georgia, "State-Run Chain Gangs and Public Works".
- North Carolina: "Chain gangs, roads, and reform in North Carolina, 1900-1935": the counties' gangs passed to the state in the 1930s.
- Florida: prisoners on county roads and state highways in the 1930s (found by search on 23 December 2026, page not read in full).
- Canada: The Canadian Encyclopedia, "Unemployment Relief Camps": 170,248 men, room, board and 20 cents a day, closed in June 1936.
- **Left out for want of a source in hand:** South Carolina, Virginia and Alabama, which very probably belong on the list. The sources for the camps
  do not name Prince Edward Island, and Newfoundland was not in Canada.

## To test

1. The three decisions and their progress bars; that a second site cannot be started beside the first.
2. The factory and its slot, in one of the country's own regions.
3. The bill after 540 days, with one site and with three.
4. In an observer run: how many countries build, in which way (`works` in the log), and whether the AI still has political power for everything else.
