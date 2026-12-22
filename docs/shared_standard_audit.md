# Shared-tree standard: audit

The standard is in [roadmap.md](roadmap.md), "The shared-tree standard". This file records where the forty states
then on the shared tree stood on 22 December 2026 and what is left. Fourteen of them (Alabama, Indiana, Kentucky,
Massachusetts, Minnesota, Missouri, Montana, New Jersey, Oklahoma, Tennessee, Utah, Washington, West Virginia and
Wisconsin) got their own trees the same day and have left the tool's list, so 26 remain. The rows below for those
states are kept as a record of the research. The live picture comes from the tool:

```
python3 tools/audit_shared.py          # every state, in full
python3 tools/audit_shared.py --gaps   # only states with a gap, and the recorded reasons
python3 tools/audit_shared.py IOW NHA  # chosen states
```

The states with their own tree are left out: Texas, Louisiana, Georgia, Ohio, New York, Pennsylvania, Illinois and
Michigan, California, Virginia, Washington's Federal District and the fourteen above. A state whose tree is still being
built on another branch can go in the tool's `IN_PROGRESS` list.
Alaska and the Navajo are in, as generated nations on the shared tree.

## What counts

- **Spirits:** two to four in `data/ideas/start_<TAG>.toml`, each negative or mixed one with a `removed_by` focus.
- **Agenda, disputes, movements:** an agenda in `data/blocs.toml`; disputes and `[strength.<TAG>]` in
  `data/movements.toml` are reported, since not every state has a dispute.
- **Leaders:** every shared-tree state can reach all four parties (the shared tree has a path to each, and
  elections and coups can bring any in), so each party needs a real leader in `data/characters/<TAG>.toml` or a
  reason in its `[no_leader]` table, citing the dossier. Collective names after real organisations count as
  leaders, as docs/standards.md section 8 allows.
- **Advisors, chiefs, generals:** about six political advisors, an army chief, three to six generals. A
  shortfall the dossier explains goes in `[short]`.
- **Events:** three to six dated events in `data/history/<TAG>.toml`.

Hard requirements (dossier, spirits, agenda, events, a leader or reason per party) are run by `tools/check.py`, so
they stay met. Advisors, chiefs and generals are reported only.

## Where it stands

**No hard gaps and no unexplained soft gaps.** This pass added:

- West Virginia's fascist leader, George E. Deatherage (a late arrival; dropped at the merge, as West Virginia's own tree gives that path to the State Authority; his St. Albans residence in 1936 rests on a
  search summary, WVA section 2, marked unverified there).
- Kentucky's communist leader, the Communist Party of Kentucky, a collective name after the real state party.
  Dropped at the merge: Kentucky's own tree has the Miners' and Farmers' Council.
- Three Navajo advisors: Sam Ahkeah, Roy Kinsel and Annie Dodge Wauneka (from 1946, a design judgement).
- Events: Delaware 4 and the Navajo 4, from none; New Hampshire and Rhode Island 4 each, from two.
- `[no_leader]` reasons for 31 parties in 25 states, and `[short]` reasons for 12 states.

## Parties left to the game's generated leader

The dossier has no real candidate, and none is invented. The reason, with its reference, is in each character
file's `[no_leader]` table.

| Party | States |
| --- | --- |
| Fascist | ALK, ARZ, CLR, CNT, DEL, DIN, FLA, IDA, IOW, KTY, MNE, NDK, NEB, NEV, NHA, NMX, OKL, RIS, SDK, UTA, VMT, WYO |
| Communist | ALK, DEL, DIN, MSP, NEV, NHA, SCA, TEN |

Several dossiers offer an invented collective label for these slots (Alaska Citizens' Committee, Loyalty League,
Law and Order League and the like). Section 8 asks for collective names after real bodies, so they are not used.

## Shortfalls the dossiers explain

| State | Short of | Why |
| --- | --- | --- |
| ALK | generals, army chief | No resident generals in 1936; the two given are civilians with wartime commissions |
| ARZ | generals (1) | The 158th Infantry's and Fort Huachuca's 1936 commanders not confirmed |
| DEL | generals (1) | Only Stover found; Colonel Schulz unverified for 1936 |
| DIN | generals, army chief | No Navajo army or Guard |
| MNE | generals (1) | Brigade commanders and the Portsmouth yard's commandant not found |
| NEV | generals (2) | Almost no military establishment |
| NHA | generals, army chief, advisors (3) | In neither Guard division; 1936 Adjutant General not found; every documented figure already used |
| RIS | generals, army chief | 1936 Adjutant General and brigade commanders not found |
| VMT | generals (2) | Only Johnson and Wing documented; Payne is Connecticut's |
| WSC | generals (2) | The other Guard colonels are known only from 1934, without dates |
| WSH | generals (2) | 1936 brigade, regiment and Fort Lewis commanders not found; Stone, White and Marshall belong elsewhere |
| WYO | generals (2) | The Fort Warren brigade commander and the 115th Cavalry's colonel not found |

## Research the dossiers lack

Each of these would close a shortfall above. None is needed for the standard, which counts a recorded reason.

- **New Hampshire:** the Adjutant General of 1936; any Guard officer; the 1936 Farmer-Labor candidate for governor.
- **Rhode Island:** the Adjutant General and brigade commanders of 1936 (the Military Department's reports).
- **Washington:** commanders of the 81st Brigade, 66th Field Artillery Brigade and 161st Infantry in 1936.
- **Wisconsin:** dates and 1936 posts for colonels Himes, Hanley and Rickeman.
- **Arizona:** the 158th Infantry's and Fort Huachuca's commanders in 1936; Walter S. Douglas's dates.
- **Delaware:** Stover's dates and whether he was Adjutant General in 1936; Schulz in 1936; DuPont's 1940
  president; any 1936 Delaware event (the earliest usable is April 1937).
- **Wyoming:** the Fort Warren brigade commander and the 115th Cavalry's colonel in January 1936.
- **Maine:** brigade commanders; the Portsmouth Navy Yard's commandant.
- **West Virginia:** Deatherage's residence on 1 January 1936 from a primary source.
- **The Navajo:** dates for Kinsel, Gorman, Kanuho and Chischillige; a dated Navajo event between 1939 and 1946 that
  does not hang on the Union's war; code talker names from a roster; any evidence of movements among the Navajo.
- **Kentucky:** dates and 1936 whereabouts for the National Miners Union's people (Jim Garland, Aunt Molly
  Jackson, the Reeces), which could give the communist slot a real person.

## For the designer

- **Navajo movements:** `data/movements.toml` has no `[strength.DIN]`, so the Navajo take every default (veterans'
  legions 10, far right 6, civil rights 6 and so on). The dossier documents no Navajo branch of any movement;
  setting most of them to zero would follow it, but changes drift and coups, so it is left for a decision.
- **Delaware's 198th called up (event 4):** most history files leave Guard inductions out; this one is adapted to
  a state call-up. Drop it if the convention matters; three events remain.
- **Wauneka's date gate** (advisor from 1946) and **Deatherage as a late, low-probability leader** follow the
  dossiers' suggestions but are design calls.
- **Not checked here:** the standard's last item, no errors in an observer run, needs the game.
