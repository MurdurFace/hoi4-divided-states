# The base game's content for other countries, read for the lost `USA`

**Read on 31 December 2026 for step 1 of [testing_world.md](../../testing/testing_world.md), from the base game's files. No game was run.** The list comes from
`tools/audit_world.py`; the verdicts were made by reading the script. Nothing here is built.

## 1. In short

- **192 focuses** outside the American, Canadian and Mexican trees name `USA` or a region the mod changed, or stand behind one that does. The plan's figure
  of 144 was too low: it missed checks inside the base game's scripted triggers.
- **71 of them can never be taken**: 55 closed by their own conditions, and 16 that stand only behind those. Two of the 71 are already opened by our decision
  *Old American Destroyers*.
- **2 more are closed while the Canadian provinces hold land of their own**: Britain's Imperial Conference and the Imperial Federation behind it. The tool does not
  see this case; it was found by reading.
- **10 focuses of the Chinese navy** (five in each version of the tree) open only with Japan's support, now that America's is gone.
- **The other focuses** are open another way, skipped by the base game's own bypass, harmless, or need a game to tell.
- **Events and decisions are mostly harmless.** What does fail is anything that asks `USA` a question: nobody ever answers.

## 2. What the game answers for the landless `USA`

Known from the logs and saves of the observer games, not assumed.

| Question | Answer |
| --- | --- |
| `country_exists = USA`, or `exists` | No |
| Its government | Democratic, 99 per cent |
| At war, in a faction, leading a faction, a subject | No |
| Its spirits | Those it starts with, so `undisturbed_isolation` never goes |
| Focuses done | None, ever |
| An event sent to it | Stays in its queue. The January 1945 saves of four games still hold them |
| Can a peace conference bring it back? | No. No region in the mod has its core |

A restored Union is `FED` and stays `FED`, so none of this content opens when Washington wins.

## 3. Faults worth fixing, worst first

Each fix is a decision of our own beside the base game's content ([world.md](../../design/world.md), rule 3), never a changed base file. `unlock_national_focus` marks a focus
as done without its reward, which opens what stands behind it; our decision then gives the reward from a real country.

| # | Country | What is lost | Proposed fix |
| --- | --- | --- | --- |
| 1 | **China** | Chennault, the Flying Tigers, both cruiser projects, SACO, the Expeditionary Force, the Hump and the Ledo Road: 8 focuses in one version of the tree, 9 in the other. Also 5 naval focuses unless Japan helps. `CHI_mission_to_the_us` can be taken and gives nothing. Under the newest tree, `CHI_reach_out_for_help` | One mission to America, sent to whichever state leads on the Pacific coast (`@PACIFIC`), or to Britain. If it agrees: opens Chennault and the naval focuses, with aircraft from that state. Our *Airmen for Hire* already covers part and could carry it |
| 2 | **Britain** | Tizard and MAUD, and with them the secret weapons focus (nuclear and rocket research). *Tackle Capitalism* and the two behind it; *Unite the Anglosphere* | *A Black Box for Boston*: the Tizard mission goes to the strongest democratic state (`@ATLANTIC` first), or stays at home at a higher price. Either opens Tizard and MAUD. Leave the wars against America closed |
| 3 | **Britain and the provinces** | The Imperial Conference asks that nobody but Britain and its old dominions owns land with a Canadian core. Ontario, Quebec and the others do | A decision *The Imperial Conference*, with the provinces invited, which does the same and opens the Federation. This matters more than its place suggests: the 1937 conference is a thing a British player expects |
| 4 | **Philippines** | 18 focuses: the whole American defence branch, MacArthur and Eisenhower. By far the most of any country | *The Garrison Question* gives much of it by another road. Missing: a way to open the branch itself. Let a treaty with `@PACIFIC`, or with a restored Union, open the root; the focuses then need a check that they pay without `USA`. Costly, so decide first whether the Garrison Question is enough |
| 5 | **Indonesia** | `INSHOL_renville_agreement` asks America to mediate and excludes the other two choices. Nobody answers. The AI's historical plan heads for it, so a historical Indonesian revolution probably stalls there | When it is done, let a real power mediate: the leading democratic faction, or a restored Union. Small to fix |
| 6 | **Brazil** (Trial of Allegiance) | All 6 focuses of the wartime alliance, the Smoking Cobras included | A restored Union, or a democratic state at war with a major power, signs instead. Our airfield decision at Natal could be the start |
| 7 | **Argentina** (Trial of Allegiance) | `ARG_american_allyship` and the 4 behind it, and `ARG_anti_american_propaganda` | The same decision, with *the strongest democratic state* as partner. Opening the allyship frees all four |
| 8 | **Iceland** | 4 focuses: Keflavik, American soldiers, investments, the defence force. The one before them asks America and gets no answer | `@ATLANTIC` or a restored Union answers. If neither, Britain |
| 9 | **War goals on nobody** | See section 6 | First a game (step 4). If the war cannot end, cancel the goal or give one on a real state |
| 10 | **Hollow questions**: Japan's closer ties, Turkey's Chester concession, China's two requests | The focus costs its days and gives nothing or little | A reply from the state that speaks for that coast. Low value each |
| 11 | **Persia** | `PER_negotiate_with_america` and the nuclear programme behind it | Low: late, and it needs America's own bomb. A state with a nuclear programme could stand in |
| 12 | **Netherlands** (3), **Japan** (1), **Romania** (1), **Australia** (1 in the old tree) | Ends of branches | Leave, unless a player asks |

Not faults: ABDACOM's destroyers and the Allied command (opened by us), `FRA_arms_purchases_in_the_us` (our French orders do its work), and focuses meant for America itself.

## 4. Every focus

*Lost behind it* counts the focuses that can be reached only through that one. *Harmless* means the focus works as in the base game for this purpose.

**abdacom_shared_branch**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `ABDA_abdacom` | Open another way: another power is accepted |  |
| `ABDA_maintain_strategic_flexibility` | Closed, harmless: meant for America itself | 0 |
| `ABDA_naval_procurement` | Closed, already opened by our decision *Old American Destroyers* | 1 |
| `ABDA_expand_the_command` | Opened with *Old American Destroyers* |  |

**afghanistan**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `AFG_expel_allied_nationals` | Harmless: asks only that America is no enemy or has no hostile government |  |

**argentina**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `ARG_anti_american_propaganda` | **Closed** | 0 |
| `ARG_seek_american_support` | Open. The part aimed at America does nothing |  |
| `ARG_american_allyship` | **Closed** | 4 |
| `ARG_us_marine_program` | **Lost** behind a closed focus |  |
| `ARG_counter_intelligence_program` | **Lost** behind a closed focus |  |
| `ARG_end_operation_bolivar` | **Lost** behind a closed focus |  |
| `ARG_encourage_the_red_scare` | **Lost** behind a closed focus |  |

**australia**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `AST_central_bureau` | **Closed** | 0 |
| `AST_woo_usa` | Skipped by its own bypass. The way stays open, the reward is lost |  |

**australia_taog**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `AST_the_pacific_resistance` | Open. The part aimed at America does nothing |  |
| `AST_expand_the_fort` | Skipped by its own bypass. The way stays open, the reward is lost |  |

**austria**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `AUS_war_against_guarantors` | Needs a game: open, but also gives a war goal on a country without land |  |
| `AUS_seek_to_purchase_alaska` | Harmless: asks who holds certain regions, by number, and the numbers still exist |  |

**brazil**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `BRA_expand_fordlandia` | Harmless: asks only that America is no enemy or has no hostile government |  |
| `BRA_washington_accords` | **Closed** | 5 |
| `BRA_potenji_river_conference` | **Closed** | 1 |
| `BRA_natal_naval_base` | **Closed** | 1 |
| `BRA_smoking_cobras` | **Closed** | 0 |
| `BRA_no_fascism_in_south_america` | Harmless: asks only that America is no enemy or has no hostile government |  |
| `BRA_senta_a_pua` | **Closed** | 0 |
| `BRA_no_communism_in_south_america` | Harmless: asks only that America is no enemy or has no hostile government |  |
| `BRA_us_brazil_technology_exchange` | **Closed** | 0 |
| `BRA_invite_foreign_companies` | Open another way: another power is accepted |  |

**chile**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `CHL_reclaiming_quebec` | Closed while Quebec exists, which it does from the first day |  |
| `CHL_unified_by_will` | Harmless: any subject from a long list will do. Our states are not on the list |  |
| `CHL_unified_in_spirit` | Harmless: any subject from a long list will do. Our states are not on the list |  |
| `CHL_undo_colonialist_occupations` | Harmless: asks who holds certain regions, by number, and the numbers still exist |  |
| `CHL_propose_closer_cooperation` | Harmless: any subject from a long list will do. Our states are not on the list |  |
| `CHL_an_attempt_to_maintain_our_neutrality` | Closed, but Chile has another focus beside it and its own bypass |  |
| `CHL_embargo_strategies` | Open another way: another power is accepted |  |

**china_communist_sea**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `PRC_invite_the_dixie_mission` | Needs a game: waits for a good opinion from a country without land. Probably closed |  |
| `PRC_deepen_the_dixie_mission` | Needs a game: waits for a good opinion from a country without land. Probably closed |  |
| `PRC_sino_allied_pact_of_non_aggression` | Open another way: another power is accepted |  |

**china_nationalist_sea**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `CHI_leverage_contacts` | Skipped by its own bypass. The way stays open, the reward is lost |  |
| `CHI_reach_out_for_help` | **Closed** | 0 |
| `CHI_shifting_the_balance` | Open if China leads a faction. The American half does nothing |  |
| `CHI_send_the_first_lady_abroad` | Open another way: Britain or France is asked instead |  |

**china_shared**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `CHI_ledo_road` | **Lost** behind a closed focus |  |
| `CHI_fighter_purchases` | Open another way: China can take the British road |  |
| `CHI_camco` | Open another way: China can take the British road |  |
| `CHI_the_hump` | **Lost** behind a closed focus |  |
| `CHI_chinese_expeditionary_force` | **Closed** | 0 |
| `CHI_mission_to_the_us` | Open but hollow: every reward goes to or comes from America. The focuses after it still open |  |
| `CHI_hire_chennault` | **Closed** | 5 |
| `CHI_invite_the_flying_tigers` | **Closed** | 1 |
| `CHI_sino_american_cooperative_organization` | **Closed** | 0 |
| `CHI_light_cruiser_project` | **Closed** | 1 |
| `CHI_heavy_cruiser_project` | **Closed** | 0 |
| `CHI_naval_aviation` | Open only with Japan's support, so shut for a China at war with Japan |  |
| `CHI_carrier_air_wing` | Open only with Japan's support, so shut for a China at war with Japan |  |
| `CHI_investment_into_shipbuilding` | Open only with Japan's support, so shut for a China at war with Japan |  |
| `CHI_order_destroyers` | Open only with Japan's support, so shut for a China at war with Japan |  |
| `CHI_train_marines` | Open only with Japan's support, so shut for a China at war with Japan |  |

**china_shared_TSR**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `CHI_sea_ledo_road` | **Lost** behind a closed focus |  |
| `CHI_sea_fighter_purchases` | Open another way: China can take the British road |  |
| `CHI_sea_camco` | Open another way: China can take the British road |  |
| `CHI_sea_the_hump` | **Lost** behind a closed focus |  |
| `CHI_sea_chinese_expeditionary_force` | **Closed** | 0 |
| `CHI_sea_mission_to_the_us` | **Closed** | 8 |
| `CHI_sea_hire_chennault` | **Closed** | 5 |
| `CHI_sea_invite_the_flying_tigers` | **Closed** | 1 |
| `CHI_sea_sino_american_cooperative_organization` | **Closed** | 0 |
| `CHI_sea_light_cruiser_project` | **Closed** | 1 |
| `CHI_sea_heavy_cruiser_project` | **Closed** | 0 |
| `CHI_sea_naval_aviation` | Open only with Japan's support, so shut for a China at war with Japan |  |
| `CHI_sea_carrier_air_wing` | Open only with Japan's support, so shut for a China at war with Japan |  |
| `CHI_sea_investment_into_shipbuilding` | Open only with Japan's support, so shut for a China at war with Japan |  |
| `CHI_sea_order_destroyers` | Open only with Japan's support, so shut for a China at war with Japan |  |
| `CHI_sea_train_marines` | Open only with Japan's support, so shut for a China at war with Japan |  |

**congo**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `COG_make_contact_with_irving_brown` | Needs a game: waits for a good opinion from a country without land. Probably closed |  |
| `COG_acquire_american_investments` | Needs a game: waits for a good opinion from a country without land. Probably closed |  |

**denmark**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `DEN_sign_a_trade_deal` | Open another way: Britain, Germany or the Soviet Union as guarantor |  |
| `DEN_science_pact` | Open another way: Britain, Germany or the Soviet Union as guarantor |  |
| `DEN_territory_for_protection` | Open another way: Britain, Germany or the Soviet Union as guarantor |  |

**ethiopia**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `ETH_the_american_radio_address` | Harmless: asks only that America is no enemy or has no hostile government |  |

**finland**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `FIN_approach_major_democracies` | Open another way: another power is accepted |  |
| `FIN_join_the_allies` | Open another way: another power is accepted |  |

**france**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `FRA_arms_purchases_in_the_us` | Closed. Our French orders (*Fighters from Buffalo* and others) do its work | 0 |
| `FRA_bring_home_quebec` | Harmless: asks who holds certain regions, by number, and the numbers still exist |  |

**germany**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `GER_crossing_the_atlantic` | Skipped by its own bypass. Germany loses the marine bonuses and the spirit |  |
| `GER_challenge_the_monroe_doctrine` | Open. The part aimed at America does nothing |  |
| `GER_shatter_usas_hegemony` | Skipped by its own bypass. The way stays open, the reward is lost |  |
| `GER_wage_war_on_capitalism` | Needs a game: gives a war goal on a country without land |  |

**hungary**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `HUN_fighter_competition` | Open another way: another power is accepted |  |
| `HUN_bomber_competition` | Open another way: another power is accepted |  |

**hungary_wuw**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `wuw_HUN_extensive_licensing_programs` | Open another way: another power is accepted |  |

**iceland**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `ICE_american_protection` | Open but hollow: asks America for soldiers, and nobody answers |  |
| `ICE_keflavik_airbase` | **Closed** | 3 |
| `ICE_american_investments` | **Closed** | 2 |
| `ICE_american_soldiers` | **Closed** | 1 |
| `ICE_iceland_defense_force` | **Closed** | 0 |

**india_goe**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `RAJ_model_after_usa` | Harmless: asks only that America is no enemy or has no hostile government |  |

**indonesia_joint**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `INSHOL_renville_agreement` | Open but hollow: asks America to mediate, and nobody answers |  |

**iraq**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `IRQ_support_the_allied_war_effort` | Open another way: another power is accepted |  |

**italy**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `ITA_mafia_abroad` | Open another way: another power is accepted |  |

**japan**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `JAP_join_the_london_naval_treaty` | Harmless: asks only that America is no enemy or has no hostile government |  |
| `JAP_the_eternal_kingdom` | Harmless: asks who holds certain regions, by number, and the numbers still exist |  |
| `JAP_form_the_jikyoku_iinkai` | **Closed** | 0 |
| `JAP_go_after_the_capitalists` | Open another way: another power is accepted |  |
| `JAP_a_red_dawn_over_asia` | Harmless: asks who holds certain regions, by number, and the numbers still exist |  |
| `JAP_closer_ties_with_the_usa` | Open but hollow: asks America, and nobody answers. The focuses after it still open |  |
| `JAP_foreign_tank_modernization_cooperation` | Open another way: another power is accepted |  |

**netherlands**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `HOL_obtain_foreign_colonial_investments` | Harmless: asks only that America is no enemy or has no hostile government |  |
| `HOL_expand_curacao_oil_refineries` | Open another way: another power is accepted |  |
| `HOL_open_second_paranam_bauxite_mine` | Open another way: another power is accepted |  |
| `HOL_obtain_foreign_colonial_investments_taog` | Harmless: asks only that America is no enemy or has no hostile government |  |
| `HOL_expand_curacao_oil_refineries_taog` | Open another way: another power is accepted |  |
| `HOL_open_second_paranam_bauxite_mine_taog` | Open another way: another power is accepted |  |
| `HOL_imperial_ambitions` | Needs a game: open, but also gives a war goal on a country without land |  |
| `HOL_pre_empt_western_intervention` | Needs a game: open, but also gives a war goal on a country without land |  |
| `HOL_the_singapore_conferences` | Harmless: asks only that America is no enemy or has no hostile government |  |
| `HOL_american_west_indies_protectorate` | Harmless: asks only that America is no enemy, and pays its reward |  |
| `HOL_combined_chiefs_of_staff_representation` | **Closed** | 1 |
| `HOL_the_fourth_ally` | **Closed** | 0 |
| `HOL_zandery_military_airport` | **Closed** | 0 |

**norway**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `NOR_old_vinland` | Harmless: asks who holds certain regions, by number, and the numbers still exist |  |

**paraguay**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `PAR_reach_out_to_european_contacts` | Harmless: asks only that America is no enemy or has no hostile government |  |
| `PAR_request_weapons` | Harmless: asks only that America is no enemy, and pays its reward |  |
| `PAR_to_cross_a_river` | Harmless: asks only that America is no enemy or has no hostile government |  |
| `PAR_accept_american_loans` | Harmless: asks only that America is no enemy, and pays its reward |  |
| `PAR_agricultural_technical_assistence` | Harmless: asks only that America is no enemy, and pays its reward |  |
| `PAR_brazilian_road_finance` | Harmless: asks only that America is no enemy, and pays its reward |  |
| `PAR_join_the_allies` | Open another way: another power is accepted |  |

**persia**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `PER_negotiate_with_america` | **Closed** | 1 |
| `PER_establish_nuclear_program` | **Lost** behind a closed focus |  |
| `PER_rally_ancient_history` | Harmless: asks only that America is no enemy or has no hostile government |  |
| `PER_request_membership_allies` | Open another way: another power is accepted |  |

**philippines**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `PHI_treaty_of_manila` | Harmless: accepts a free Philippines |  |
| `PHI_bell_trade_act` | Skipped by its own bypass. The way stays open, the reward is lost |  |
| `PHI_united_states_army_forces_in_the_far_east` | **Closed** | 16 |
| `PHI_appoint_macarthur` | **Closed** | 15 |
| `PHI_bring_in_eisenhower` | **Closed** | 4 |
| `PHI_subordinate_philippine_department` | **Closed** | 3 |
| `PHI_usaffe_headquarters` | **Closed** | 2 |
| `PHI_utang_na_loob` | **Closed** | 1 |
| `PHI_police_chief_eisenhower` | **Lost** behind a closed focus |  |
| `PHI_military_requisitions` | **Closed** | 9 |
| `PHI_small_arms_and_artillery_requisition` | **Closed** | 1 |
| `PHI_trucks_and_transport_requisition` | **Closed** | 0 |
| `PHI_far_east_air_force` | **Closed** | 1 |
| `PHI_aircraft_requisition` | **Closed** | 0 |
| `PHI_mariveles_naval_base` | **Lost** behind a closed focus |  |
| `PHI_expand_us_bases` | **Closed** | 3 |
| `PHI_united_states_asiatic_fleet` | **Closed** | 2 |
| `PHI_gunboat_diplomacy` | **Lost** behind a closed focus |  |
| `PHI_war_plan_rainbow_five` | **Closed** | 0 |
| `PHI_traitors_back_home` | Harmless: asks only that America is no enemy or has no hostile government |  |
| `PHI_submarine_supplies` | **Closed** | 0 |
| `PHI_secure_japanese_guarantees` | Harmless: accepts a free Philippines |  |
| `PHI_war_of_independence` | Skipped by its own bypass, rightly: the Philippines are already free |  |
| `PHI_filipino_polynesian_reunification` | Harmless: asks who holds certain regions, by number, and the numbers still exist |  |

**romania**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `ROM_acquire_fighters` | Open another way: another power is accepted |  |

**romania_ttbe**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `ROM_expand_american_cooperation` | **Closed** | 0 |

**siam**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `SIA_join_the_allies` | Open another way: another power is accepted |  |
| `SIA_allies_integration` | Open another way: another power is accepted |  |
| `SIA_preserve_american_procurement_channels` | Harmless: asks only that America is no enemy, and pays its reward |  |
| `SIA_hawk_iii_production_line` | Harmless: asks only that America is no enemy, and pays its reward |  |
| `SIA_ask_for_the_release_of_american_commodities` | Harmless: asks only that America is no enemy, and pays its reward |  |

**soviet**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `SOV_recover_alaska` | Harmless: asks who holds certain regions, by number, and the numbers still exist |  |

**spain**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `SPA_retake_the_americas` | Needs a game: open, but also gives a war goal on a country without land |  |
| `SPA_embrace_pan_hispanism` | Harmless: asks who holds certain regions, by number, and the numbers still exist |  |
| `SPA_join_the_allies` | Open another way: another power is accepted |  |
| `SPA_the_stabilization_plan` | Open another way: another power is accepted |  |
| `SPA_expand_spanish_bases` | Open another way: another power is accepted |  |
| `SPA_capitalist_economic_aid` | Open another way: another power is accepted |  |
| `SPA_improve_living_standards` | Open another way: another power is accepted |  |
| `SPA_domestic_industrial_developments` | Open another way: another power is accepted |  |
| `SPA_the_spanish_miracle` | Open another way: another power is accepted |  |
| `SPR_foreign_industrial_aid` | Open another way: another power is accepted |  |

**sweden**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `SWE_approach_the_allies` | Open another way: another power is accepted |  |
| `SWE_join_allies_for_colonies` | Harmless: asks who holds certain regions, by number, and the numbers still exist |  |

**switzerland**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `SWI_american_industrial_investments` | Skipped by its own bypass. The way stays open, the reward is lost |  |

**turkey**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `TUR_the_chester_concession` | Open but hollow: asks America, and nobody answers. The focuses after it still open |  |
| `TUR_american_motor_factories` | Harmless: asks only that America is no enemy, and pays its reward |  |
| `TUR_bomber_schematics` | Open another way: another power is accepted |  |

**uk**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `crypto_bomb_focus` | Open another way: another power is accepted |  |
| `tizard_mission_focus` | **Closed** | 2 |
| `maud_focus` | **Closed** | 1 |
| `UK_secret_focus` | **Lost** behind a closed focus |  |
| `ENG_withdraw_from_contested_territories` | Harmless: asks who holds certain regions, by number, and the numbers still exist |  |
| `ENG_imperial_conference` | Closed while any Canadian province holds its own land |  |
| `ENG_imperial_federation` | **Lost** behind the Imperial Conference |  |
| `ENG_unite_the_anglosphere` | **Closed** | 0 |
| `ENG_tackle_capitalism` | **Closed** | 2 |
| `ENG_bermuda_invasion_launch_point` | **Lost** behind a closed focus |  |
| `ENG_crush_the_dream` | **Lost** behind a closed focus |  |

**uruguay**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `URG_american_air_bases` | Harmless: asks only that America is no enemy, and pays its reward |  |

**yugoslavia**

| Focus | Verdict | Lost behind it |
| --- | --- | --- |
| `YUG_fighter_license` | Open another way: another power is accepted |  |
| `YUG_bomber_license` | Open another way: another power is accepted |  |

## 5. Decisions and events

**Decisions, worst first**

| Group | Verdict |
| --- | --- |
| Chile: *Buy American* rifles, artillery, support equipment | Closed for good, but offered only without Arms Against Tyranny. With it, the focus gives a subsidy for American equipment instead |
| South American advisers (`JUNO_invite_american_army_advisors`, and the navy's), Paraguay and Uruguay's `GUAY_meet_with_USA` | Closed. The Italian and Japanese advisers still work |
| Buying ships: `purchase_ships_usa`, `purchase_dreadnoughts_usa` | **Open and hollow**: the buyer's time and cost go to a request nobody answers. Worth hiding or answering |
| Turkey's investment talks, Persia's oil, Denmark's destroyers and guarantors, Switzerland's ships, the naval treaty invitation, the Soviet experts, Philippine convoys | The other countries on each list work. Whether `USA` is offered at all needs a game: a targeted decision may skip a country that does not exist (`target_non_existing`) |
| France: orders in America | Closed: the category opens only when America answers. Ours stand in |
| Poland's Ford, Argentina's loan, Brazil's foreign companies | Need `USA` to think well of the buyer. Needs a game |
| Britain: American monarchy and the North American state | Closed, and better so: they would bring `USA` back |
| Chile: `CHL_mapuche_reorganize_the_american_government` | Works by region numbers, leaves out the regions we split off, and **makes `USA` a living subject again**. Rare. Would confuse everything that treats Washington as `FED` |
| Germany: the American Reich Commissariats | Work by region numbers. The regions we split off stay with their owner. Needs a game |
| Resource prospecting (16) | Harmless: whoever owns the region may develop it |
| Formable nations | Harmless. Hawaii, Guam, Samoa and Puerto Rico exist from the first day, so *Polynesia* and *the Antilles* are offered to them earlier than in the base game |
| America's own (statehood, peace with the Philippines, Monroe Doctrine, Flying Tigers) | Harmless: never offered to anybody |

**Events, worst first**

| Group | Verdict |
| --- | --- |
| Questions to America (Iceland, Turkey, Japan, China, Indonesia, Australia, the Netherlands, Austria's rearmament, the Panay incident) | Never answered. Counted in section 3 where a focus asks |
| Hungary, Romania and Yugoslavia asking the great powers | Britain, France and others still answer |
| News events (24 in the main file, 13 in the expansions') | Harmless: news about America, or a button only America would see |
| The other single options, in the expansions' files | Harmless: choices for an American player |

## 6. Effects that could do harm

| Kind | Where | Verdict |
| --- | --- | --- |
| **War on `USA`** | The Soviet-Japanese pact against America: when Japan agrees, the Soviet Union declares war on `USA` and Japan joins. Nothing checks that it exists | **The worst one.** Two great powers may be left in a war with nobody to defeat. Needs a game |
| **War goals on `USA`** | Germany (*Wage War on Capitalism*, *Blitzkrieg across the Pacific*), Spain (*Retake the Americas*, *The War of Vengeance*), the Netherlands (two), Chile (*The True Enemy*), Communist China (*The End of Capitalism*), the Soviet Union (*Restore the Old Eastern Empire*), Australia, Austria | Reachable, all on uncommon paths. Germany's first also tells its AI for good to hate and conquer `USA`. Needs a game |
| Land given to `USA` | Greenland (Denmark's guarantor), Curaçao | Cannot happen: America would have to answer first |
| `USA` made alive again | Chile's decision in section 5 | Possible, rare |
| Ships given to or built by `USA` | Allied destroyers, Philippine submarines | Closed, or replaced by ours |
| `USA` added to a faction | Australia's events | Cannot happen: they wait for its answer |
| Peace terms | The base game's peace files | Harmless: nearly all apply only when America is the one taking |
| American equipment and subsidies (`producer = USA`, `seller_tags = { USA }`) | About 97 gifts and 70 subsidies in 20 trees | Gifts should work. A subsidy can be spent only on a seller that exists, so many are probably worthless. Needs a game |

"X is declaring war on United States of America" in our own logs is not this fault: that is Washington, after restoring the Union.

## 7. What only a game can tell (for step 4)

1. Does a war on the landless `USA` begin, and can it end? (The pact, and one war goal.)
2. Can its opinion of a country rise above 24, 49 and 74? Communist China's Dixie Mission, two focuses of the Congo and several decisions wait for that.
3. Does the game offer targeted decisions aimed at it?
4. Does a subsidy for American equipment buy anything?
5. Do Germany's Reich Commissariats work with the regions we split?
6. Does `unlock_national_focus` on the Philippine root open a branch that pays without errors?
7. Does the Indonesian war stop at Renville, as it reads?

**Not done:** comparing the logs of the 1.8 games with the base game's. That needs the control games of step 3.
