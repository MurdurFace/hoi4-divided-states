# Local companies

Status: **built, and tested in the game without the expansion.** For a release after 1.2.1. What was built, and where it differs from the plan below, is in [section 9](#9-as-built). The 246 firms, with sources and the best one for each
country, start at [research/companies/us.md](../research/companies/us.md); Canada is in [ca.md](../research/companies/ca.md). Base game facts were read from the files of version 1.20 on
23 December 2026. Anything marked **to test** has not been tried in the game.

## In short

Give every country the names of its own firms, in the company slots the game already has. The base game's companies go to their natural states. Then give each country one **home firm**, usually the
local surprise and not the giant, that can rise once if it is given real work. Growth is measured by what the game already tracks, so there is no
new counter and no new button. It works without any expansion.

## 1. How the base game does it

There are two systems, and a player sees one or the other.

| | Without *Arms Against Tyranny* | With *Arms Against Tyranny* |
| --- | --- | --- |
| What it is | Design companies: ideas in four slots (tank, naval, aircraft, materiel) | Military industrial organisations |
| Files | `common/ideas/` | `common/military_industrial_organization/organizations/` |
| Cost | 150 political power to hire, one per slot | Nothing to put on a production line; 0.1 political power a day on a research slot |
| What it gives | Research speed (15% in the files read), and better equipment from the firm's trait | 5% research speed, and a tree of traits that improve equipment and production |
| Does it grow? | No | Yes. It earns funds from what it builds and from finished research, gains a size, and unlocks a trait |

- **Industrial concerns** (industry, electronics, refining, railways) are a fifth slot. The base game does not mark them as designers, and they stay
  ideas with the expansion too.
- **Which system a player gets** follows the expansion. The game's own notes call the organisations "replacement for design companies", and its
  scripts test for the expansion before touching them. That the old slots then disappear is known behaviour, not something the files read here spell out.
- **Expansion checks inside each system** are few: helicopter firms want *Götterdämmerung* and armoured car firms want *La Résistance*. Some of Canada's
  firms want *Together for Victory*, which now comes with the base game.
- **This machine's copy** has no *Arms Against Tyranny* folder installed. If that is how the mod is played here, the first column is the one that matters.

### What our countries have today

The starting assumption was that no state gets a company. That is half right. **No state gets an American company**, because all of them ask for the
tag USA. But every state and province already gets the game's **generic** ones, since those are open to any country not on a list of exceptions:

- **Without the expansion, eleven:** Armor Company, Naval Company, Light, Medium, Heavy and Naval Air Company, Motorization Company, Small
  Arms Company, Artillery Company, Industrial Company, Electronics Company.
- **With it, six organisations and two concerns:** tank, escort ship, general aircraft, artillery, infantry equipment and motorised
  manufacturers, and the same industrial and electronics concerns.

So the slots, the numbers and the AI's habits are there. **What is missing is the names.** Nevada and New York hire the same Armor Company.

### Where the nineteen American firms belong

Nineteen design companies and four industrial concerns are tied to USA. By place:

| State | Design companies | Concerns |
| --- | --- | --- |
| California | North American, Lockheed, Douglas | Standard Oil of California |
| Michigan | Chrysler, Ford, Detroit Arsenal (not built until 1940 to 1941) | General Motors |
| New York | Grumman, Brooklyn Navy Yard | General Electric |
| Virginia | Newport News, Norfolk Navy Yard | |
| Connecticut | Electric Boat, Sikorsky | |
| Massachusetts | Springfield Armory | |
| Illinois | Rock Island Arsenal | |
| Pennsylvania | Baldwin Locomotive | |
| Indiana | Marmon-Herrington | |
| Washington | Boeing | |
| Nebraska | | Union Pacific (Omaha) |
| Federal District | Army Ordnance Department | |
| None | Tank Destroyer Board: an Army board of 1941, not a firm | |

Twelve countries would gain something and the rest nothing, and California would gain most. **Handing these out alone would widen the gap between big
states and small ones.** Four of them (Brooklyn, Norfolk, Rock Island and Springfield) are also in the mod already, as
[inherited federal installations](installations.md).

### Canada

Canada's nine firms are tied to the tag CAN, which in this mod is only Ottawa and the northern territories. So Ottawa still
commands Halifax Shipyards, de Havilland and John Inglis, whose works stand in Nova Scotia and Ontario. That is worth putting right whatever
else is done: close them to Ottawa and open them to the province that has the works. The base game's Canadian focuses name some of them, so
those need checking first. By place: Kingston Shipbuilding, de Havilland, Canadian Car and Foundry, Inglis, Small Arms Limited and the Polymer
concern go to Ontario; Vickers-Armstrong, Fairchild, Handley Page, Canadian Pacific and the Montreal Laboratory to Quebec; Halifax Shipyard to Nova
Scotia. Handley Page was a British firm with no home here, so Quebec is a judgement. Ottawa gets names of its own.

## 2. The proposal

### Step one: names

Every company slot gets a name that belongs to its country, chosen in this order (decided by the user):

1. **The base game's companies** go to their natural state or province, with the modest buff of section 5.
2. **The real firms found in the research,** for the other slots.
3. **A real firm from later history,** or now and then an earlier one, where 1936 has nothing suitable: Hewlett-Packard, Hornady, McDonnell, Polaris.
4. **An invented name that suits the place** where there is nothing real: *Penobscot Tractor and Log Hauler Works*, *Astilleros de la Bahía de San Juan*.

The whole list is in [research/companies/names.md](../research/companies/names.md): eight fields for 67 countries, 536 slots. 22 come from the base game,
123 from the research, 106 are other real firms (35 of them later and 15 gone by 1936), and **285 are invented**. Small and rural countries lean on
invented names most, above all for tanks, artillery and infantry weapons.

- **With the expansion** this needs only text. The game looks for a country's own name before the plain one. It does this itself for Slovakia, whose
  generic escort ship manufacturer is called *Prístav Bratislava*. One line each: `ARK_generic_motorized_mechanized_organization: "Climber Motor Car Company"`.
- **Without it** each named firm is a small idea with the generic one's numbers. The generic one then hides itself, because the game already withholds
  it from a country that has its own firm of that kind. The generator writes both from one table.
- **An invented firm is never passed off as history.** The data marks where each name comes from. A real firm's description says what it made; an invented
  one's speaks only of the place. A later firm's says that it came early in this world.
- **The four aircraft slots without the expansion** (light, medium, heavy, naval) share one name, told apart by department.
- **Government yards and arsenals are left out.** They are installations, with their own upkeep and rules.
- Each firm's description says in two or three sentences what it really made in 1936. If its history is ugly, it says that too.

### Step two: one home firm that can rise

Each country also has one home firm of its own: a boatyard, a bus body works, a foundry. It is one more company than the game gives now, in the field
where the real firm worked. It starts small and is as good as a generic company.

**It rises once, when it has been given real work:**

| | It rises when |
| --- | --- |
| With the expansion | The game itself says the firm has grown to size 2, from the lines it builds and the research it does |
| Without it | It has been hired for a year, and the country has five military factories, or three dockyards, or is at war |

**Where it stands.** The home firm was chosen from outside the regions that can break away, so a country does not lose it with a city. South Dakota is the
exception: Homestake is in the Black Hills, which can leave with Absaroka. If the firm's region is lost, the event builds in the capital instead.

**What it makes.** 50 of the 63 fit a company or concern the game already has. The other 13 make field gear, food, boots or
streetcars. Those would be an extra industrial concern, or a materiel company with a support equipment trait.

Then one event arrives, named for the firm and the town. This is the user's idea in one moment: the shop that made school buses is now turning
out ambulances, and somebody has to decide what it is.

| Choice | Gives | Costs |
| --- | --- | --- |
| **Build them a proper works** | One military factory or dockyard in the firm's own region, and the better version of the firm | 100 political power, and consumer goods for a year |
| **Let them grow their own way** | The better version of the firm | Nothing, and no factory |
| **Spread the work around the state** | Stability, and a civilian factory's worth of construction progress in another region | The firm stays as it is |

Where a firm's record calls for it, the event says so and the choice changes: whether a mill town keeps its company police, whether a segregated
yard opens its skilled jobs. Real wartime plants met exactly those questions.

**Why this is not a counter.** The player is never shown a number to fill and never clicks to add to one. With the expansion it is the size the game
already draws on the firm. Without it, it is a year and an army industry, both of which the player wants anyway. One event a game per country, and the
AI answers for itself.

### Two examples

- **Arkansas.** *Ward Body Works* of Conway builds bus bodies. As the motorised company it helps with trucks. Kept busy, it becomes the state's
  vehicle works, and Conway gets a factory.
- **Nova Scotia.** *Lunenburg Foundry* makes engines and fittings for the fishing fleet. As a small naval company it helps with escorts. Kept busy, it
  becomes the yard behind the corvettes.

## 3. Small states

- **The slot is the leveller.** Every country gets the same number of companies, whatever its size, and exactly one home firm.
- **A small firm's trait is narrow and useful at home:** cheaper support equipment, trucks that break down less, better coastal craft. The
  famous firms start a little ahead (section 5), and a home firm that has risen matches their research bonus.
- **Poor states rise sooner.** For power tiers 4 and 5 the expansion's growth requirement is cut by a quarter, and without it three military factories are
  enough. This follows [standards.md](../standards.md) section 3: weaker states catch up faster and stop lower.
- **Where there was no factory of any size** the home firm is the nearest true thing: a railway shop, a mine's foundry, a university workshop or a
  co-operative. The research files say where this was needed.
- **The Navajo nation's** nearest honest thing is the tribal sawmill, which the Indian Service ran in 1936. See choice 6.

## 4. The better version of a firm

- **With the expansion:** one extra trait, drawn in gold on the firm's tree, unlocked by the event. The firm copies the game's generic tree and adds
  this trait to it. The base game's American firms are made the same way.
- **Without it:** the hired idea is swapped for its improved twin. The base game does this for Broken Hill Proprietary in Australia's tree. The swap when the
  firm is not hired at that moment is **to test**.

## 5. Balance

- **Step one changes almost nothing.** Local names carry the generic numbers. Only the base game's companies gain a little. It can ship alone.
- **Step two** gives every country one more company and at most one more factory. That factory comes out of the budget for focus rewards in standards section
  3 (6 to 10 a game by tier), so it should be counted there. The 1.2.1 public works decisions already let small countries build one, so the two together
  need watching in an observer run.
- **The base game's companies get a modest buff** (decided by the user). See below.
- **Political power** is the real price without the expansion: 150 a firm, the same as an adviser. Small states will hire one or two, so the home firm
  should be the one worth hiring.
- **Speed of growth.** The first size costs 700 funds, more after that. A production line earns a tenth of its daily output, so five factories at half
  efficiency earn under one a day. One finished technology earns 500 times its research cost. In practice firms will rise through research, in
  the late 1930s, and size 2 is a guess to be tuned.

### The base game's companies

The base game hardly favours them itself. Without the expansion its American design companies mostly give the same 15% research as the generic
ones, and differ only in a specialist trait. With it, they use a more specialised tree, and some have their own first trait. So handing them out
unchanged would barely be noticed. The proposal, with figures **to tune**:

| | Generic or local firm | Base game company | Home firm, once risen |
| --- | --- | --- | --- |
| Without the expansion | 15% research, the generic trait | 20% research, its own specialist trait | 20% research, its better trait |
| With the expansion | 5% research, the generic tree | 7.5% research, its own specialised tree | 7.5% research, the generic tree and its gold trait |

- **Who gets it.** Sixteen American firms in nine states: North American, Lockheed, Douglas and Standard Oil (California); Chrysler, Ford and General
  Motors (Michigan); Grumman and General Electric (New York); Electric Boat and Sikorsky (Connecticut); Newport News (Virginia); Baldwin
  (Pennsylvania); Marmon-Herrington (Indiana); Boeing (Washington); Union Pacific (Nebraska). Canada's nine get the same once they are with their provinces.
- **Smaller bonuses scale.** A firm the base game gives less than 15% (Sikorsky, Union Pacific) gains a third on its own figure, not a flat 5 points.
- **Who does not.** The seven government bodies: Detroit Arsenal, Army Ordnance, the Tank Destroyer Board, and the four yards and arsenals that are already
  installations with benefits of their own.
- **Why it stays modest.** California has three famous aircraft firms, but without the expansion only one can be hired at a time. With it they can all work at
  once, so that is the case to watch in the observer run.
- **Indiana** has it both ways: Marmon-Herrington is a base game company and the home firm. It starts with the buff, and rising adds the gold trait only.

## 6. Size of the work

| Piece | Amount |
| --- | --- |
| `data/companies.toml` | One table entry per firm: country, name, town, region, field, description. About 600: 536 named slots and 63 home firms. Each says whether it is real, later or invented |
| `tools/companies.py` | Writes the ideas, organisations, names, event and checks, like the other generators |
| Names (step one) | Text for the expansion, about 700 small ideas without it, since aircraft needs four each. All generated |
| Home firms (step two) | 63: one trait, one improved twin and three or four sentences of event text each |
| Base game companies | 16 American and nine Canadian: opened to the state that has the works, with the small buff |
| Pictures | None needed. The game's generic company pictures and its own for the famous firms |
| Canada | Move the nine firms from Ottawa to the provinces, and check the focuses that name them |
| Tests | One start with the expansion, one without, one observer run for the AI and the new factories, and the standing multiplayer test |

Step one is the smaller half and carries most of the flavour. Step two needs the event writing and the balance run.

**To test first, before writing 600 entries:** the country's own name for a generic organisation; one idea hiding its generic twin; the swap; and
whether the game's growth signal fires for a firm the AI runs.

## 7. Left out on purpose

- **A contracts screen,** with bids, budgets or a favour meter. More clicks, and an arbitrary counter.
- **Firms that change hands** when a state is conquered or federates. The game fixes at the start which countries may ever hold a firm. It can be
  done, as for Brazil's invited companies, but not simply.
- **Breakaway nations.** The research lists which firms stand in regions that can break away, so they can have lists of their own in a later pass. Until then they
  use the names of the country they left.
- **Firms founded later** (Ingalls at Pascagoula, 1938, for example). Not at the start. A state's own focus can bring them.

## 8. Choices for the user

Choices 3, 5 and 6 were never answered. The build follows the recommendation in each, and they can still be changed.

1. **How far? Decided:** names for every slot, and one home firm for each country that can rise once.
2. **The giants. Decided:** the base game's companies get a modest buff, set out in section 5. The figures are still to tune.
3. **The reward for rising.** A choice between a factory and a cheaper path (**recommended**), or only a better firm and no factory at all.
4. **Ottawa's nine firms. Decided:** they go to the provinces that have the works.
5. **Hard histories.** Use firms with ugly records and say so (**recommended**), or prefer clean ones where there is a choice.
6. **The Navajo nation.** Name the sawmill as its home firm, saying plainly that the Indian Service ran it in 1936 and making the nation's own control
   of it the event (**recommended**), or have no home firm there.
7. **Invented names. Decided:** use them where no real firm was found, 285 of the 536 slots, each marked as invented in the data.

## 9. As built

`data/companies.toml` holds every firm, and `tools/companies.py` writes both systems from it. The generator and both checks pass. What a first run in the game showed is at the end of this section.

| Piece | Built |
| --- | --- |
| Local firms | 536, one for each field and country. Aircraft make four ideas each without the expansion |
| Famous firms | 15 American and 12 Canadian, copied from the game's own files each time the mod is generated. Marmon-Herrington is Indiana's home firm |
| Home firms | 63, each with an improved twin, or a gold trait with the expansion, and an event of its own |

**Where it differs from the plan**

- **Ottawa keeps the base game's ids under new names.** Its focuses and its starting army name those companies, so taking them away would have broken both. The
  provinces get copies under the real names. Ottawa's focus *Fund Fairchild's Development* is now *Fund Aircraft Development*. The focus called *Canadian Pacific Railway* keeps
  its name, though the company it opens is now Ottawa's own.
- **A local firm beside each famous one.** The game goes on offering its plain company next to a specialised one, so that slot has a name too.
- **Spreading the work** gives 3% stability and a year of civilian factories built 10% faster anywhere, not progress in one chosen region.
- **The firm's size is read once a month,** and the game's own growth signal is not used. So it does not matter whether that signal fires for the AI.
- **The swap when the firm is not hired** is avoided: the better version simply takes the first one's place in the list.
- **General Motors** gives 3% factory output where the base game gives 5%, because Michigan can hire it at the start and America had to be on a war footing.
- **America's own focus conditions** are gone from the copied firms, and so are the traits that needed them (Baldwin's tank works).
- **What a risen home firm gains besides research:** its product 5% cheaper, or 3% factory output for the concerns.
- **A dockyard** is only built where the firm's region is on the coast. Elsewhere a shipbuilder's works is a military factory.
- **A famous firm whose works stand in a region that can break away** is also open to the new country. The old one does not lose it.

**Seen in the game, without the expansion**

- One local firm in a field is enough to hide the game's plain one. This was read by script for eleven countries. The lists themselves have not been looked at.
- With 49 home firms hired by script and the year cut to 60 days, all 49 had their event, and all three answers were used. The better version took the first one's place, the works
  was a dockyard on the coast and an arms factory elsewhere, and sharing the work left the firm as it was.
- Countries that had not hired their firm had no event.
- The first run found the two spirits of the event missing, because two tools wrote the same file. That is mended, and both the generator and `check_script.py` now catch it.
- `error.log` names nothing of ours.

**What the AI does with them**, in one hands-off run to March 1938 with nothing hired by script and the full year to wait:

- It hires them, slowly. 26 countries had a firm by January 1937 and 54 by March 1938, with 105 firms between them. 43 of those were home firms, its usual first choice.
- Six home firms had their event: Arizona and North Dakota in September 1937, Puerto Rico in November, New York and Nebraska in December, and the Navajo Nation in March 1938.
  Few others could yet meet the second condition.
- That condition is three military factories, or three dockyards, or a war. In March 1938, 48 of the 67 countries had no military factory at all, and ten had three of either.
  So the event is a thing of the later game for most. **Whether that is too late is an open question** for a longer run.

**Still to look at by hand:** the company lists, and the better version offered when the first had already been let go.

**With the expansion** the names of the generic organisations, the copied trees and the gold trait all need someone who owns it.
