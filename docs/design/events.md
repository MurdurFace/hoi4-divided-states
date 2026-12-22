# Historical events: the shared library

Status: built for 0.9 on `claude/dev-0-9-events-8a836f`, untested in game.

The roadmap (0.9) and [standards.md](../standards.md) section 7 ask for three to six historical events per state,
taken from each dossier's timeline, for every state and not only the ones with a unique tree. Texas, Louisiana and
Washington already have events written into their trees (`data/events/TEX.toml`, `LOU.toml`, `FED.toml`); Georgia
and Ohio get theirs with their trees. This library covers the rest.

## 1. What already exists

`data/events/<stem>.toml` holds hand-written events, one namespace per file, compiled by `Content.build_events` in
`tools/content.py`. Options carry raw script checked against the game's own documentation. Louisiana's dated events
are fired from an `on_startup` hook with a day offset, which is reliable because the mod offers a single start date
(1 January 1936; the base game's bookmarks are emptied by `tools/generate.py`).

The library keeps that format and adds what forty states of dated events need: a date instead of a hand-counted
offset, a required source, and generated scheduling.

## 2. The data

One file per state, `data/history/<TAG>.toml`, so that work on one state never touches another's file. The
generator is `tools/history.py`, called from `Content.build` after the hand-written events.

```toml
# Historical events for Michigan, from docs/research/us/MCH.md section 6.
tag = "MCH"
dossier = "MCH"           # optional: the dossier file, when it is not the tag (NWE for New England, MRY for Delaware)

[[event]]
n = 1                     # the event's number, fixed once written (saves refer to it)
date = "1936-12-30"       # the dossier's date; the event fires on it
spread = 0                # optional: extra random days, for an entry dated only to a month or a season
trigger = """
has_government = democratic
"""                       # optional: checked when it fires; if false, the event does not happen
source = "MCH section 6, 30 Dec 1936: the sit-down strike at Fisher Body No. 1 [41][42]"
adapted = "..."           # optional: how the real event plays out in a state on its own (design note, not game text)
title = "..."
desc = "..."
picture = "GFX_report_event_generic_strike"

[[event.option]]
name = "..."
ai_chance = 60            # a number, or a string with base and modifiers as in data/events
trigger = "..."           # optional
movements = { industrial_unions = 5 }   # optional: changes to movement strength (data/movements.toml)
effect = """
add_stability = -0.03
"""
```

An event with no `date` is a follow-up: it fires only from another event's option, for example the answer a
neighbour receives. It lives in the same file and namespace.

**Ids.** The namespace is `dsa_hist_<tag>` in lower case (`dsa_hist_mch.1`). Files are written to
`events/dsa_history_<TAG>.txt`; one `on_actions` file, `common/on_actions/dsa_history.txt`, schedules every dated
event at game start with `days` counted from 1 January 1936 and `random_days` from `spread`. Localisation goes into
the content localisation file with the rest of the hand-written content.

**Spirits.** An event that grants a timed spirit defines it in `data/ideas/history_<TAG>.toml`, in the same format
as every other spirit, and grants it with `add_timed_idea`. Most events should not need one.

**Movements.** `movements = { name = amount }` on an option adds to (or with a negative number subtracts from) the
movement's strength, clamps it to 0 to 100 and recomputes the drift, the same steps Louisiana's events write by hand.
The generator rejects names not in `data/movements.toml`.

## 3. What the generator checks

- The tag is a generated nation, the dossier file exists, and event numbers are unique.
- Every dated event falls between 2 January 1936 and 31 December 1948, has a `source` naming at least one numbered
  dossier source (`[12]`), and that source does not say "unverified": an event needs a dated, sourced entry in the
  dossier, and gaps are left rather than filled by guesswork.
- No more than six dated events per state (standards section 7). Fewer than three is allowed, because some dossiers
  have too few sourced dates; the gap is listed in section 6.
- A dated event has at least two options (standards section 7: every option a valid choice with a cost).
- Pictures exist in the game; script passes the same checks as `data/events`; game text holds no double quotes.

## 4. Writing the events

- **The split world.** There is no United States and no New Deal in 1936, and Washington may or may not be
  recognised (lore.md; design/FED.md). A real event is written as it would play out in a state that is now on its own:
  the Guard is the state's army, a strike is settled by the governor rather than by a federal board, and a
  federal programme in the dossier becomes the state's own choice or its absence. Where the real event depended on
  the federal government, the `adapted` note says what changed. Events that only make sense inside the Union (a
  unit inducted into federal service, a federal court ruling, a federal agency such as the WPA) are left out, and
  so are the battles of the Second World War abroad.
- **Elections are not events here.** `tools/politics.py` already holds every governor's election on its real date
  and draws the winner from popularity, so the library leaves elections and primaries alone.
- **Triggers keep history from firing after it has moved on.** An event about a strike, the far right or the left
  carries a trigger such as `NOT = { has_government = fascism }`; a state that has fallen to a coup does not get the
  hearing on the hooded order its new rulers belong to.
- **Disasters.** Floods, hurricanes and droughts fire for whoever governs, since the weather does not care. The
  choice is how the state answers: relief that costs money or political capital, or doing without.
- **Choices with costs** (standards section 7). No option is free: relief costs political power or factories' time,
  repression costs stability or feeds a movement, concession costs war support or business confidence.
- **Other nations.** When an option acts on another state, that state gets an event with its own choice, as the
  Texas bridge offer does. A human always decides; `ai_chance` only steers the AI.
- **Size of effects.** Small and local: stability and war support of 0.02 to 0.05, political power of 25 to 75,
  party popularity of 0.02 to 0.05, a movement shift of 3 to 8, a building or two, a timed spirit of a few months.
  Historical events colour a state; they should not decide its game.
- **Text.** Plain period English with British spelling, as in the existing events; no double quotes or em dashes.
  The `source` field cites the dossier section, the date and the dossier's source numbers; the description never
  cites sources. Fascist and communist episodes are written critically (standards section 11).

## 5. Pictures

The generator rejects a picture the game does not have. Generic ones that fit American events include `GFX_report_event_generic_strike`, `GFX_report_event_generic_riot`,
`GFX_report_event_generic_rally`, `GFX_report_event_generic_factory`, `GFX_report_event_generic_construction_site`,
`GFX_report_event_generic_funeral`, `GFX_report_event_generic_parliament`, `GFX_report_event_generic_conference`,
`GFX_report_event_generic_sign_treaty1`, `GFX_report_event_generic_sign_treaty2`,
`GFX_report_event_generic_sign_treaty3`, `GFX_report_event_generic_handshake`, `GFX_report_event_generic_train`,
`GFX_report_event_generic_truck`, `GFX_report_event_generic_army`, `GFX_report_event_generic_military_parade`,
`GFX_report_event_generic_calm_farmers`, `GFX_report_event_generic_research_lab`,
`GFX_report_event_generic_read_write`, `GFX_report_event_generic_stock_traders`, `GFX_report_event_generic_ruins`,
`GFX_report_event_generic_defensive_preparations`, and outside the generic set `GFX_report_event_worker_protests`,
`GFX_report_event_gathering_protest`, `GFX_report_event_aggressive_farmers`, `GFX_report_event_election_vote`,
`GFX_report_event_airplane_factory`, `GFX_report_event_tank_factory`, `GFX_report_event_merchant_ship_01`,
`GFX_report_event_airplane_crash`, `GFX_report_event_usa_election_generic`.

## 6. Coverage

Every state except Texas, Louisiana and Washington (their own trees' events) and Georgia and Ohio (trees being built
on other branches). Delaware draws on the Maryland dossier, which covers it briefly; the six New England states draw
on the New England dossier.

When a state later gets its own tree (New York and Pennsylvania in 0.10, Illinois and Michigan in 0.11, California
and Virginia in 1.0), its library file stays unless the tree's designer writes the same episodes as focus events;
then the duplicate leaves the library, keeping its number unused.

### Coverage in 0.9

245 dated events for 44 states, with two follow-ups (Colorado's border closure sends New Mexico its own choice).

| Tier | Six events | Fewer, with the reason |
| --- | --- | --- |
| 1 | CAL, ILL, MCH, NYK, PEN | none |
| 2 | IDN, MAS, MSO, NJE, VIR, WSC, WSH | none |
| 3 | ALA, KTY, MIN, MRY, NCA, OKL, TEN | CNT 4 and WVA 5: the rest of their timelines are elections, federal items or unverified |
| 4 | ARK, ARZ, CLR, FLA, IOW, KNS, MTA, NEB, ORE, SCA, SDK, UTA | MNE 3 and RIS 2: few dated entries in the New England dossier name them |
| 5 | ALK, IDA, MSP, NEV, NMX | NDK 5, WYO 5, VMT 3, NHA 2; DEL none |

**Gaps to fill with more research:** Delaware has no event, because the Maryland dossier gives it only two dated
entries after 1936 (a change of governor at the election and a unit going into federal service), and neither fits.
Rhode Island and New Hampshire have two each and Maine and Vermont three, from the New England dossier, which
covers six states in one file; a dossier per state would fill them. North Dakota, Wyoming, West Virginia and
Connecticut fall short of six for the same reason.

**Adaptations worth a second look:** Illinois's Progressive Miners trial (event 6) and Missouri's Pendergast
indictment (event 5) were federal cases, moved to state courts as each dossier's design section allows; Oregon's
criminal syndicalism case (event 3) ends in a state repeal and pardon instead of the Supreme Court's ruling.
