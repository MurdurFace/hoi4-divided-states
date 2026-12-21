# Movements

Status: **first version built, balanced in AI observer games (0.4.0).** Data: [data/movements.toml](../../data/movements.toml).
Code: [tools/movements.py](../../tools/movements.py). Background: [blocs.md](blocs.md) section 3.

Movements are the cross-state political networks of the 1930s: Share Our Wealth, Father Coughlin's Social Justice
movement, Farmer-Labor, the industrial unions, the far right and the others. Each has a **strength from 0 to 100
in every state**, seeded from the dossiers, and the strengths change every month.

## How strength changes (every month, for every state)

| Rule | Effect |
| --- | --- |
| **The Depression** | While a state still has the Great Collapse or the Slump Easing spirit, the protest movements (Share Our Wealth, Social Justice, the Townsend clubs, the far right, the Communist left, the veterans) grow by 0.3. |
| **Recovery** | Once the slump has ended in a state, those movements fade by 0.2 a month. |
| **Spread** | A movement at 40 or more in a state adds 0.5 a month to it in every neighbouring state nation where it is at least 10 weaker. This is how Long's clubs spread out of Louisiana. The gap keeps neighbours from pushing each other up to 100: in the first observer run, without it, most movements in most states reached 100 by 1940. |
| **Limits** | Strength stays between 0 and 100. |

## What strength does

- **Ideological drift.** Every movement pushes popularity towards its ideology, in proportion to its strength:
  0.0003 a day per point, so a movement at 40 adds 0.012. The drift for all movements is shown together in one
  "Movements" modifier on the country.
- **Demands for power.** A movement with a ruling ideology (Share Our Wealth and Social Justice: non-aligned; the
  far right and the veterans' leagues: fascist; the Communist left: communist; Farmer-Labor and production for use:
  democratic) that reaches 75 in a state whose government is of another ideology has a one-in-ten chance each month
  of demanding power. The government concedes (the ruling party changes) or refuses (stability falls by 10% and the
  movement loses 15). A human player always decides. The far right and the Communist left demand at 55, because
  across two 0.6 observer runs neither passed about 58 and no demand ever fired.

## What a government can do

A "Movements" decision category lists every movement's strength in the state. For each movement at 15 or more:
- **Crack down** (50 political power): strength falls by 20, stability by 3%. Usable again after 90 days.
- **Court** (25 political power): strength rises by 15 and its ideology gains 3% popularity. Usable again after 90 days.

The AI cracks down on a movement of another ideology once it reaches 50, and courts a movement of its own
ideology only while it is below 40.

## Links to the shared focus tree

Each ideology path draws on its own movements and works against its enemies (8 points each):

| Focus | Effect |
| --- | --- |
| Reconvene the Legislature | strengthens the democratic movements |
| A State Bill of Rights | weakens the fascist movements |
| Emergency Powers | strengthens the non-aligned movements |
| Silence the Opposition | weakens the democratic and communist movements |
| The Veterans' Legions | strengthens the fascist movements |
| Rallies and Rough Squads | weakens the communist movements |
| The Unemployed Councils | strengthens the communist movements |
| The Councils Take the Capitol | weakens the fascist movements |

## Not built yet

- State-specific focuses and events that add to or draw on one movement (Long's broadcasts, Coughlin's radio hour).
- Movements as a route into a bloc (a state where Share Our Wealth is strong leaning towards Louisiana's league).
- Movement leaders as advisors.
- Balance: all rates are starting values for test games.
