# The Kansas focus tree

Status: **first version built for 1.6, untested in game.** The tree is in data/focus/KNS.toml, its spirits in
data/ideas/KNS.toml, its events in data/events/KNS.toml. Source: the Kansas dossier
[docs/research/us/KNS.md](../research/us/KNS.md), cited as [KNS n] for its numbered sources and "KNS section n" for its
sections. Rules: [standards.md](../standards.md), [lore.md](../lore.md). Where Kansas stands among the states of 1.6:
[regional_branches.md](regional_branches.md).

## 0. The idea of the tree

Kansas is solvent and nobody else is. It has the Army's staff college, the cavalry school, the aircraft works at
Wichita and an oilfield, and its western third is blowing away. The tree asks what the surplus is for, whether the bad
land goes back to grass or gets one more crop, whether Leavenworth teaches everybody or only Kansans, whether Wichita
builds trainers or bombers, and whether a state in the middle of everything leans on wheat or on oil.

Kansas is the fourth own tree of 1.6. Its dossier called it the shared-tree state with enough material for a tree of
its own, and it has a real leader for all four ideologies. The dossier's Solvency meter is left out: the choice of what
to do with the surplus carries it.

## 1. What Kansas keeps and what it replaces

| Shared area | For Kansas | Why |
| --- | --- | --- |
| Politics | **Replaced** by Topeka: four paths, the democratic one ending in a choice of governor | KNS section 2 |
| Economy | **Kept**; Ad Astra hangs off it | |
| Military | **Kept**; the Leavenworth Doctrine hangs off it | |
| Foreign policy | **Kept**, less Old Claims | The dossier's claims are gameplay options that no one made in the 1930s |
| Agendas | **Kept** | Kansas's agenda is `build_bloc` |
| The Plains branch | **Gone** for Kansas | Its four Kansas focuses moved here and were rewritten |

Size: 52 focuses of its own, 106 seen, about 55 done by 1945 in the audit's estimate, with about 8 factories.

## 2. The branches

### 2.1 Topeka (26)

| Focus | Effect in short | Basis |
| --- | --- | --- |
| The Legislature Counts the Money (root) | 50 PP, stability, stronger government | invented |
| **Landon Stays Home** (democratic, the AI's default) | Relief, the vault audit, The Free State of Kansas, not before November 1936 | the foreclosure moratorium and the balanced books [KNS 2][KNS 3]; there is no presidency to run for |
| Choice: A Balanced Man, or The Other Party's Turn | The Landon Books (political power, stability), or Huxman with Huxman's Works (building), not before 11 January 1937. Both end Cash-Basis State | Huxman won in 1936 [KNS 6][KNS 28] |
| **Capper's Weekly** (non-aligned) | Capper governs; the farm bloc keeps out of wars; a hearing for Brinkley's voters costs stability | Capper [KNS 17]; Brinkley [KNS 9]. The government is invented |
| **The Defender** (fascist) | Winrod, not before August 1938. The Emptied Towns stays for good; the neighbours are hostile | Winrod and the Defenders [KNS 7][KNS 27]. The regime is invented |
| **The Little Blue Books** (communist) | Haldeman-Julius, Howat's miners, the Guard at Baxter Springs, a harvest strike; not before 1938 | [KNS 29][KNS 30][KNS 41]. The republic is invented |

### 2.2 The Dust and the Schoolhouse (7)

| Focus | Effect in short | Basis |
| --- | --- | --- |
| Choice: Put the Grass Back, or One More Crop | The first ends The Dust for 50 PP and brings people back. The second pays 50 PP and a factory now; The Dust stays until Water from Underneath (84 days, 50 PP), which leaves The Deep Wells | the drought and the storms [KNS 20][KNS 40]. Both policies are invented; pump irrigation is early |
| A Schoolhouse in Topeka | Fair Employment spirit, 1,000 men, a little stability lost | the statute of 1879 [KNS 36] |
| What Haskell Was | Stability; native sovereignty | at least 103 children died there [KNS 44]. The opening of the records is invented |
| Bone Dry | Order, stability | dry since 1881 [KNS 31] |

### 2.3 Ad Astra (7)

| Focus | Effect in short | Basis |
| --- | --- | --- |
| The Idle Hangars, and a choice: Trainers by the Hundred, or The Big Shed | A civilian factory and air training, or a military factory and bomber research | Wichita, the Stearman and the later Boeing works [KNS 14][KNS 33] |
| Mrs. Beech's Ledger; Mr. Wallace's Twin | A factory; fighter research | Beech [KNS 34], Cessna [KNS 35] |
| Helium at Hugoton; The Santa Fe Shops | Research and standing; a factory and railways | [KNS 32]; [KNS 39] |

### 2.4 The Leavenworth Doctrine (7)

| Focus | Effect in short | Basis |
| --- | --- | --- |
| The Schools of War, and a choice: Lessons for Strangers, or Lessons for Kansans | Opens the shared installation; then standing and cheaper doctrine, or planning and training | the staff school [KNS 12] |
| The Major from Abilene | Land doctrine, reserves | Eisenhower [KNS 26], who serves Kansas from the start as a field marshal |
| Choice: The Horse Stays at Riley, or Armored Cars at Riley | Cavalry strength, or two rounds of armor research | [KNS 11][KNS 42] |
| The Ninth Cavalry | 2,000 men, civil rights, training | the regiment kept as service troops [KNS 11] |

### 2.5 The Middle of Everything (5)

| Focus | Effect in short | Basis |
| --- | --- | --- |
| Choice: A Pact of the Wheat States, or An Oilman's Pact | A trade spirit and northern friends, or 6 oil and southern friends | KNS sections 8 and 10; the two blocs Kansas can belong to |
| The Arkansas Compact; State Line Road | Colorado and Missouri decide by event; each settles its dispute for three years | data/disputes.toml |

## 3. Events

1 to 6 are the dated events that were in data/history/KNS.toml, which is gone. New: 7 The Doctor Is on the Air
(summer 1936), 8 The Defender Files for Office (June 1938), 9 Trouble in the Tri-State (spring 1937), 10 to 12 the
gauge on the Arkansas, 13 to 15 the State Line Commission.

## 4. Starting spirits and their ways out

| Spirit | Removed by |
| --- | --- |
| Cash-Basis State | State Scrip, or the government that decides what the surplus is for |
| The Dust | Put the Grass Back, or Water from Underneath. The shared relief focuses no longer end it |
| Schools of War | nothing; it is a strength |

## 5. Open questions

- Missouri can offer its own Kansas City compact (dsa_mso.9). Whichever is signed first settles the dispute, and the
  other focus is then bypassed for three years.
- Seven Plains focuses about drought and wheat are lost to Kansas with the regional branch. The Dust and the wheat pact
  cover the same ground.
