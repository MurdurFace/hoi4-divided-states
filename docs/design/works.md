# On Our Own Feet

Status: **the sites are in the game since 1.2.1, the panel and the plant since 1.7.** `data/works.toml`, `tools/works.py` and
`data/ideas/works.toml`. Until 1.7 the panel was called Put the Unemployed to Work.

## The panel

It says what a new country needs first, at the top of the decisions, in five rows of text that follow the country's state:

| Row | Done when | Who sees it |
| --- | --- | --- |
| Work | Five civilian factories | All |
| Arms | One military factory | All |
| The Guard | Four divisions | States |
| Friends | In a league, somebody's subject, or Armed Neutrality taken | States, but not Hawaii or Washington |
| The Old Union | Washington or Columbus recognized, or Washington rejected, or gone | States, but not Washington |

A gold row names the next step, and the focus or panel it is in; a green row is done. Finishing brings no reward. Once every row is done the panel
goes away. A player with the factories may close it sooner (*Put the List Away*). It comes back if the last military factory is lost, or if fewer
than five civilian ones are left. The AI only has it while there is something in it to decide.

## Commandeer a Plant

Eight states start with a military factory, and until 1.7 the others got one by focus, after half a year or more. Now a country without one may take over a
plant, once: 35 political power, 3% stability and 60 days, for one military factory with its building slot and 500 rifles. The AI wants it early,
and much less below 35% stability. Friends who play the mod had asked for a military factory in every state (note 29 in
[multiplayer_notes_1_6_1.md](../multiplayer_notes_1_6_1.md)).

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
