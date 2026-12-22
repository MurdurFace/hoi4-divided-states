# Machine politics

Status: **first version built (0.10), untested in game.** A shared mechanic from [standards.md](../standards.md)
section 9 ("a boss behind the governor"), built by tools/machines.py from data/machines.toml. New York's tree
([NYK_tree.md](NYK_tree.md)) is the first to lean on it, for Tammany Hall; every state with the `machine` trait in
data/blocs.toml gains it through the shared tree.

## 1. Why

Twelve states carry the `machine` trait from their dossiers: Massachusetts (Curley), Rhode Island, New York
(Tammany), New Jersey (Hague), Virginia (Byrd), North Carolina, Tennessee (Crump), Louisiana (Long), Missouri
(Pendergast), Illinois (Kelly-Nash), Indiana (McNutt) and
Kentucky (Laffoon and Rhea). Until now the shared tree gave them one focus, Feed the
Organisation, and a flat spirit. The dossiers ask for more: a machine that delivers votes and order, costs the state
in padded contracts and closed books, grows on the relief rolls and can be broken by an inquiry, a merit system and a
prosecutor (MSO section 5, NJE section 5, TEN section 5, NYK section 5).

The lore changes the fuel. In real history federal relief and works jobs fed the machines after 1933; Tennessee's
dossier notes that Crump's grip grew on them (TEN, lore note item 3). With no New Deal, a machine lives on the state's
own relief rolls and contracts, so it grows while the slump lasts and starves slowly after it.

## 2. How it works

**Strength** (`dsa_machine`, 0 to 100) is how far the organisation reaches: the wards, the courts, the contracts.
**Exposure** (`dsa_machine_exposure`, 0 to 100) is what the papers and the prosecutors know.

- **Dormant at the start.** Every machine-trait state starts with its strength set (from data/machines.toml, or 40),
  and its own starting spirit (The Boss in Kansas City, Hudson County Delivers, The Curley Machine) stands for the
  machine until the government decides what to do with it. Reform weakens a dormant machine too.
- **Begun by a focus.** Feed the Organisation (shared tree) or a state tree's own focus runs `dsa_machine_begin`: the
  machine takes the state's patronage, at least 20 strong. The starting spirits that Feed the Organisation removes are
  folded into it.
- **Patronage and its price** come through one dynamic modifier, The Organisation: political power gain up to +20%
  and stability up to +5% at full strength; construction speed down to -10% (padded contracts) and stability lost as
  exposure rises (down to -10% at full exposure). A machine that is the government (`dsa_machine_rule`) pays half as
  much again in patronage.
- **Each month** an active machine gains 0.5 strength while the Great Collapse lasts and loses 0.25 after it;
  exposure fades by 1. A machine at 30 or more asks for something about once in three years (event `dsa_machine.1`).
- **Decisions** (The Organisation, open while the machine is active):

| Decision | Cost | Effect |
| --- | --- | --- |
| Jobs for the Wards | 25 PP, every 180 days | strength +10, exposure +5 |
| Get Out the Vote | 25 PP, every 365 days; elections held, strength 20 | ruling party popularity +1% to +8% by strength; exposure +10 |
| Open the Books | 50 PP, every 180 days | exposure +15, strength -5 |
| The Merit System | 75 PP, once | strength -20, stability -3% |
| Indict the Boss | 100 PP, every 365 days; exposure 50 | strength -25; broken if that leaves it weaker than its exposure, otherwise it fights back |

- **Breaking.** A machine below 10 strength is broken: the modifier and decisions go, and event `dsa_machine.3` says
  so. A boss indicted too early fights back (`dsa_machine.2`): ride it out (-8% stability) or drop the case (strength
  +15, exposure 0, the government no longer a reformer). The path that breaks a machine is the one the dossiers record:
  an inquiry (Seabury in New York, the 1930s probe of Hague), a merit system (Stark's in Missouri) and a prosecutor
  (Dewey, the Pendergast indictment), in that order.
- **The AI** feeds and uses its machine unless its government has turned reformer (`dsa_machine_reform`, set by the
  shared Civil Service Reform and by state trees); a reformer opens the books, brings in the merit system and indicts.

## 3. Effects for focuses and events

| Effect | What it does |
| --- | --- |
| `dsa_machine_begin` | The machine becomes active, at least 20 strong |
| `dsa_machine_feed` | strength +10 |
| `dsa_machine_starve` | strength -10; may break it |
| `dsa_machine_expose` | exposure +10 |
| `dsa_machine_reform` | the government turns reformer: strength -15 |
| `dsa_machine_rule` | the machine is the government: patronage x1.5 |
| `dsa_machine_break` | the machine is broken |

Triggers: `dsa_machine_active`, `dsa_machine_strong` (50 or more), `dsa_machine_exposed` (exposure 50 or more). Each
effect shows its own tooltip and does nothing in a state without a machine, so shared focuses can call them freely.

Shared tree hooks: Feed the Organisation begins and feeds the machine (it gave the flat spirit The Organisation
before, now removed); Honest Elections exposes it; Civil Service Reform turns the government reformer. Two history
events already about machines call the effects: Missouri's The Boss Is Indicted (going through the whole
organisation exposes and starves it; closing the books feeds it) and New Jersey's I Am the Law (Hague in the state's
courts exposes it; leaving Jersey City to him feeds it).

## 4. Named machines (data/machines.toml)

| State | Organisation | Boss | Seat | Start | Source |
| --- | --- | --- | --- | --- | --- |
| New York | Tammany Hall | the sachems of Tammany Hall | Manhattan | 30 | out of City Hall since Seabury and La Guardia's 1933 win [NYK 20][NYK 21] |
| Missouri | the Pendergast Organization | Tom Pendergast | Kansas City | 70 | decided the statewide primaries from 1932 [MSO 5][MSO 6] |
| New Jersey | the Hague organisation | Mayor Frank Hague | Jersey City | 75 | made three governors; Hoffman governs with its votes [NJE 10] |
| Tennessee | the Shelby County organisation | Ed Crump | Memphis | 60 | Shelby decided statewide primaries; McAlister broke with him in 1935 [TEN 10][TEN 11] |
| Virginia | the Byrd Organization | Harry F. Byrd | Richmond | 65 | one nod settled every nomination; 5 to 7 percent of adults could carry a primary [VIR 3][VIR 38] |
| North Carolina | the Shelby Organization | O. Max Gardner | Shelby | 60 | chose the governors from 1929; both runoffs were close [NCA 7][NCA 10] |

Each entry needs the `machine` trait; the boss must be named by the dossier. The New York dossier names no Tammany
leader for January 1936, so the Hall's sachems stand for him. The other machine-trait states use a generic
organisation at strength 40 until their dossiers' bosses are written in (Curley, Kelly and Nash, McNutt).

## 5. Open questions

- **Elections.** Get Out the Vote moves popularity; it does not touch tools/politics.py's election event. If test
  games show machines making no difference at the polls, the election event could weigh the ruling party's chance by
  machine strength.
- **Values** are starting values. The observer runs should check that Missouri and New Jersey, which start strong,
  neither run away on patronage nor lose their machines by accident in the first years.
- **More named machines**: Massachusetts, Illinois, Indiana, Louisiana. Louisiana's tree has its own
  machine spirits (LOU_tree.md section 9 deferred the mechanic); joining it to this one is a later pass.
