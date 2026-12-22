# Regions: a finer map inside the states

Status: **built in 0.7** (the regions and the dispute stakes); the Native nations (section 8) and the secession
movements are not built and come in 0.8. Sources are the US dossiers, cited by tag and reference number as elsewhere
([TEX][37] is reference 37 of docs/research/us/TEX.md). Anything a dossier marks unverified is marked **(unverified)** here too, and a split
proposed without a dossier behind it is labelled **design**. Check each region against its dossier before it goes
into game data.

## 1. The problem

Every nation in the mod is one base game state (three split ones aside), so its country and its state are the same
block of provinces. That causes four problems:

- **Disputes cannot move land.** Only Toledo, the Upper Peninsula and Kansas City exist as separate states, so
  every other territory dispute, all nine grade C claims among them, is fought over the rival's whole state and
  handed out as a factory ([dynamics.md](dynamics.md) section 3.3).
- **A war has no front.** A one-state nation capitulates the moment its capital falls. The capitulation guards
  in the dispute and state-war code exist because of that.
- **The map looks wrong zoomed in.** The game shows state names and outlines when zoomed in. Here those match the
  countries exactly until something changes hands, so the state layer looks like old country borders that never
  move.
- **Big states are flat.** California, Texas and New York have one capital, one factory pool and one victory
  point group, so nothing inside them can be fought over, won or lost.

## 2. The proposal

Split each state into **one to four regions** (five for Texas and California) inside its traditional borders. A region is a new map state built
from the base game's provinces.

- **The outer borders do not change.** The nations are the 1936 states; their dossiers, legitimacy, elections and
  disputes all hang on those lines.
- **Real sections only.** A region is a section a dossier records: a city and its hinterland, a coal or oil
  field, a panhandle, a river valley, upstate and downstate. Where no dossier supports a split the state stays
  whole, or the split is labelled **design**.
- **Every disputed area gets its own region,** so that a dispute's `stake` can be set for every territory dispute
  and every grade C claim, as for Toledo today.
- **Small states stay whole.** Rhode Island, Delaware and states of three provinces or fewer keep one region.
- **Two to four regions for a large state, five for Texas and California only,** and none smaller than two provinces, so the AI's front
  lines stay sensible.

The 54 base game states that make up the nations cover 843 provinces, a median of 15 per state: California 57,
Texas 49, Pennsylvania 35, New York 34 and Massachusetts 32 at the top, and New Jersey and Maryland at 8.

## 3. How it would be built

- **Data:** each split goes into `data/splits.toml` as Toledo's did: a parent state, its parts, each part's
  province list, capital province, 1930 census population, buildings, resources and victory points.
  `tools/splits.py` already writes the state files, building positions and names, and shares out manpower by
  population. `data/nations.toml` lists each nation's new states.
- **Province lists:** drawn from the province map with `tools/splits.py`'s `ProvinceMap` (adjacency and centroids),
  against county lines and the cities each region names, and checked on the map before commit. Provinces are large,
  so border provinces are approximate, as the New England split already notes.
- **Figures:** region populations from the 1930 census by county, cited. Factories, dockyards and resources are the
  parent's totals shared out by where the dossier puts the industry (Pittsburgh's steel, the Mahoning Valley,
  Detroit's plants, the East Texas field). Nothing is added, so a nation's total stays the base game's.
- **Victory points:** the parent's victory points follow their province automatically. Each region's main city
  becomes a victory point if it is not one already.

## 4. What changes elsewhere

- **Disputes:** every territory dispute without a stake gets one (section 5's tables name it). The prize rule for
  stakeless wars stays for prize and water disputes only.
- **Capitals and capitulation:** a nation keeps its capital in its capital region. Losing an outer region no
  longer ends the war; the dispute truce (60 days) and the year limit on other state wars still close wars.
- **Thresholds counted in states:** Washington's and Columbus's proclamations count controlled states
  (`proclaim_states` 16 and 8). With roughly three times as many states they will count member nations instead, so
  the balance tuned in the 0.6 observer runs carries over.
- **Guard and militia:** the starting Guard is placed over every victory point of the nation's states
  (`tools/generate.py`), so it spreads over the regions with no change. Militia musters spawn in the capital.
- **Focus rewards** that build in `capital_scope` or `random_owned_controlled_state` work unchanged.
- **Saves:** a new map means a new game. Acceptable before 1.0.
- **Observer runs:** expect one or two to retune wars and capitulations.

## 5. Proposed regions

Phase 1 covers every state in a territory dispute and the largest states. Each table covers the whole state.

#### The West and South-West

### Texas (TEX), base state 375

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Gulf Coast and East Texas | Harris, Galveston, Jefferson (Beaumont, Port Arthur), the piney woods, the East Texas field (Rusk, Gregg, Smith) | Houston (292,352) | The port, the refineries and the 1931 to 1935 oil war in one block | [TEX][5][41][38][21][39][65][12][40] |
| The Red River Valley | The eleven counties on the Red River, from Bowie (Texarkana) through Grayson (Denison), Wichita Falls and west to Hardeman | Wichita Falls (43,690) | **Stake** of the Red River (OKL) and of Texarkana (ARK) | [TEX][45] section 12, [OKL][51]; Texarkana [ARK][6] |
| Dallas, Fort Worth and Central Texas | Dallas, Fort Worth, Waco, Austin and the blackland prairie | Dallas (260,475) | The commercial core and the capital | [TEX][5][51] |
| San Antonio and the South | San Antonio, the Hill Country, Corpus Christi, the lower Rio Grande valley | San Antonio (231,542) | The army and air schools, the Hill Country Germans, the Spanish-speaking valley | [TEX][5][28][29][57] |
| West Texas | The Panhandle, the South Plains, the Abilene and San Angelo country, the Permian Basin and the Trans-Pecos | El Paso (102,421) | Wheat, cotton, cattle and gas; Fort Bliss; the Rio Grande and Elephant Butte water | [TEX][5][7][56][78][79] and section 4; claim [NMX][41] |

Texas gets five regions, one of two exceptions to the cap, because the dossier records a three-city rivalry
(Houston, Dallas, San Antonio) [TEX][51] that four regions would merge. The Permian Basin is **(unverified)**.

Research, 1930 census ([TEX] section 12): Gulf Coast and East Texas 1,512,415; The Red River Valley 406,388; Dallas, Fort Worth and Central Texas 1,736,392; San Antonio and the South 1,045,141; West Texas 1,124,379. The stake was shrunk to the river counties after review (decision 7), so West Texas, with the Trans-Pecos, is its own region.

### New Mexico (NMX), base state 376

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Rio Grande Heartland | Santa Fe, Taos, Rio Arriba, Bernalillo, Valencia, McKinley (Gallup), the Pueblo and Navajo country | Albuquerque (26,570) | The capital, the largest city, the Hispano north, the Gallup coalfield | [NMX][6][7][39][56][57][59][43] |
| Raton and the North-East | Colfax (Raton, Dawson), Union, Mora, San Miguel (Las Vegas), Quay | Raton | **Stake** of Raton Pass (CLR); Dawson coking coal | [CLR][3][73]; [NMX][38] |
| Little Texas | The Pecos valley and the Llano Estacado: Chaves, Eddy, Lea, Curry, Roosevelt | Roswell (11,173) | Oil and potash country that looked east; the first **stake** of Texas's 1836 claim | [NMX][8][5][10][11] and section 8; the name **(unverified)** |
| Lower Rio Grande | Sierra (Elephant Butte), Doña Ana (Las Cruces), Grant (Chino), Luna, Hidalgo | Las Cruces | **Stake** of the Rio Grande and Elephant Butte water (TEX) | [NMX][41][42][40][27] |

Open: Texas's claim runs "to Santa Fe" [TEX][55]. Suggested: it takes Little Texas and Raton first and the
heartland last, as a ladder of stakes.

Research, 1930 census ([NMX] section 12): Rio Grande Heartland 185,608; Raton and the North-East 86,427 (Raton 6,090); Little Texas 78,544 (the name is still unverified); Lower Rio Grande 72,738 (Las Cruces 5,811). All confirmed.

### Oklahoma (OKL), base state 374

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Panhandle and Wheat Belt | Cimarron, Texas, Beaver, Woodward, Garfield (Enid) | Enid (26,399) | Dust Bowl country that lost 15 to 18 percent of its people | [OKL][28][7][47] and section 8 |
| Central Oklahoma | Oklahoma County, the Seminole field, Shawnee, Norman | Oklahoma City (185,389) | The capital, the oil under the Capitol, Marland's 1936 martial law | [OKL][10][8][46][15] |
| Tulsa and Sequoyah | The north-east: Tulsa, Osage, Bartlesville, Muskogee, Picher, the Five Tribes country | Tulsa (141,258) | The oil capital and the Tri-State mines; the State of Sequoyah | [OKL][11][27][9][8][34][18] |
| Red River Country | The southern tier from Greer County to Bryan: Lawton, Ardmore, the Healdton field | Lawton | **Stake** of the Red River and Greer County (TEX); Fort Sill | [OKL][51][48][39][8]; Greer County **(unverified)** |

Research, 1930 census ([OKL] section 12): Panhandle and Wheat Belt 309,991 (redrawn: the whole Cherokee Strip); Central Oklahoma 668,441; Tulsa and Sequoyah 766,727 (redrawn: narrowed to the Cherokee and Creek nations, the Osage and the Quapaw corner); Red River Country 650,881 (redrawn east to McCurtain, taking Little Dixie; Ardmore 15,741 is the largest town). The Panhandle lost 28.3 percent from 1930 to 1940, not 15 to 18.

### Colorado (CLR), base state 382

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Denver and the North | Denver, Boulder, Golden, the Weld and Larimer beet counties, the northern coalfield | Denver (287,861) | The capital, manufacturing, beet sugar | [CLR][41][24][25][53][23][15][21] |
| Pueblo and the Arkansas Valley | Pueblo, El Paso County (Colorado Springs, Cripple Creek), the Arkansas valley and south-eastern plains | Pueblo (50,096) | The only steel mill in the West; the Arkansas River quarrel with Kansas | [CLR][42][43][10][46][69][57] |
| Southern Colorado | Las Animas (Trinidad), Huerfano, the San Luis Valley | Trinidad | Colorado's side of Raton Pass; the Ludlow coalfield; the Hispano valley | [CLR][3][73][22][37][66][10] |
| Western Slope | West of the Divide: Grand Junction, Climax and Leadville, the Moffat line | Grand Junction | Molybdenum and the headwaters of the Colorado | [CLR][55][56][26][29] |

Research, 1930 census ([CLR] section 12): Denver and the North 582,672; Pueblo and the Arkansas Valley 233,943 (gains Lake County, Leadville); Southern Colorado 94,097 (Trinidad 11,732); Western Slope 125,079 (keeps Climax through Summit County).

### Utah (UTA), base state 380

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Ogden and the North | Weber, Box Elder, Cache, Davis | Ogden (40,272) | The railway junction and the beet country | [UTA][29][90][53][21] |
| Salt Lake and Utah Valley | Salt Lake, Tooele, Utah (Provo, Ironton), Summit | Salt Lake City (140,267) | The capital and the church, Bingham, the only blast furnace | [UTA][30][28][25][26][4] |
| Carbon County and the Uinta | Carbon, Emery, Duchesne, Uintah, Grand, San Juan | Price | The immigrant coal camps; the Ute reservation | [UTA][40][43][68][69][46] |
| Southern Utah | Iron, Washington, Sevier, Millard and south | Cedar City | Mormon farming south; Short Creek | [UTA][81]; the region is **design** |

Open: Utah is a claimant, not a stake, and could stay at three regions.

Research, 1930 census ([UTA] section 12): Ogden and the North 115,836; Salt Lake and Utah Valley 267,699; Carbon County and the Uinta 47,858; Central and Southern Utah 76,454 (redrawn: adds Juab and Sanpete). Keep four regions: folding the south in would give Salt Lake 68 percent of the state.

### Nevada (NEV), base state 379

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Reno and the Truckee | Washoe, Ormsby (Carson City), Storey, Douglas, Lyon, Churchill | Reno (18,529) | The political and financial centre; the Truckee and Tahoe dispute | [NEV][3][13][40] and section 8 |
| Humboldt and the Mining Centre | Western Elko, Humboldt, Pershing, Lander, Eureka, Nye, Esmeralda, Mineral (Hawthorne) | Elko | The ranch, railway and mining belt and the naval depot | [NEV][3][5][31][23] |
| Eastern Nevada | White Pine (Ely), Lincoln (Pioche, Panaca), eastern Elko | Ely | **Stake** of Deseret (UTA): the 1866 strip from Utah Territory, Mormon towns, Kennecott copper | [NEV][5][35][30]; claim [UTA][37] |
| Clark County | Las Vegas, Boulder City, the dam, the Moapa valley | Las Vegas (5,165) | The dam; no railway north | [NEV][4][5][24][32] |

Research, 1930 census ([NEV] section 12): Reno and the Truckee 40,771; Humboldt and the Mining Centre 26,383 (all of Elko counted here; eastern Elko can still be drawn into Eastern Nevada on the map); Eastern Nevada 15,372; Clark County 8,532. All confirmed.

### Idaho (IDA), base state 387

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Lincoln (the Panhandle) | The ten northern counties: the Coeur d'Alene district, the Clearwater, Nez Perce (Lewiston) | Lewiston (9,403) | **Stake** of the State of Lincoln (WSH); Spokane's hinterland with no railway south | [IDA][65][15][17][42][43][45][31] and section 8 |
| Boise and the South-West | Ada, Canyon, Valley (Stibnite), Twin Falls and the Magic Valley | Boise (21,544) | The capital, Basque and irrigated country | [IDA][12][18][16][46][67][44] |
| Upper Snake and the South-East | Bannock (Pocatello), Bonneville (Idaho Falls), Teton, Bear Lake, Oneida | Pocatello (16,471) | The Latter-day Saint belt; the first step of Utah's Deseret claim | [IDA][13][14][48][38][49][60]; [UTA][37] |

Research, 1930 census ([IDA] section 12): Lincoln 119,940; Boise and the South-West 184,056; Upper Snake and the South-East 141,035 (adds Lemhi and Custer). All confirmed.

### Washington (WSH), base state 386

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Puget Sound | King, Pierce, Kitsap, Snohomish, Whatcom and the coast | Seattle (365,583) | The ports, Boeing, the navy yard, Fort Lewis | [WSH][2][48][49][43][44][36][37][23] |
| Lower Columbia | Clark (Vancouver), Skamania, Cowlitz | Vancouver | **Stake** of Clark County and Vancouver Barracks (ORE) | [WSH][39][40]; [ORE][29][30] |
| Columbia Basin | Yakima, Kittitas, Chelan, Grant (Grand Coulee) | Yakima | Apples, irrigation and the unfinished dam | [WSH][57][52][53][59] |
| Inland Empire | Spokane, the Palouse, the north-east | Spokane | East of the Cascades; the claimant's base for Lincoln | [WSH][2][8][52][32] |

Research, 1930 census ([WSH] section 12): Puget Sound 1,024,924; Lower Columbia 78,975 (Vancouver 15,766); Columbia Basin 185,850; Inland Empire 273,647. All confirmed by the state's own 1915 division of its Inland Empire.

### Oregon (ORE), base state 385

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Portland and the Lower Columbia | Multnomah, Washington, Columbia, Clatsop (Astoria) | Portland (301,815) | A third of the state; the port and the 1934 strike | [ORE][3][65][38][39][42][61][62] |
| Willamette Valley | Marion (Salem), Lane (Eugene), Linn, Benton, Polk, Yamhill | Salem (26,266) | The capital and the farm valley | [ORE][4][3][10][35] |
| Jefferson | Curry, Josephine, Jackson (Medford), Klamath | Klamath Falls | The counties Salem ignored; the State of Jefferson | [ORE][59][34][35] |
| Eastern Oregon | East of the Cascades: Bend, Pendleton, Malheur | Bend | Wheat, cattle and pine | [ORE] section 5, [34][35] |

Research, 1930 census ([ORE] section 12): Portland and the Lower Columbia 421,511; Willamette Valley 301,629 (redrawn: adds Clackamas, Lincoln, Douglas and Coos); Jefferson 80,080 (the four counties of the 1941 movement; Klamath Falls 16,093); Eastern Oregon 150,566 (Bend 8,848).

### Florida (FLA), base state 366

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| West Florida | West of the Apalachicola: Escambia, Santa Rosa, Okaloosa, Jackson, Gulf | Pensacola (31,579) | **Stake** of West Florida (ALA); the naval flight school | [FLA][2][47][18][46][53] and section 8; [ALA][59] |
| North Florida | Duval to Leon: Jacksonville, Tallahassee, the rural north | Jacksonville (129,549) | The railway gateway and the over-represented north | [FLA][3][10][33] |
| Tampa Bay and Central | Hillsborough, Pinellas, Polk, Orange | Tampa (101,161) | Cigar workers, phosphate, citrus | [FLA][3][11][12][37][25][51] |
| South Florida and the Keys | Dade, Palm Beach, Monroe, Okeechobee | Miami (110,637) | Pan American's gateway; the wrecked Keys line | [FLA][3][38][35][41][4] |

Research, 1930 census ([FLA] section 12): West Florida 171,794 (all ten counties west of the Apalachicola); North Florida 476,562; Tampa Bay and Central 540,240; South Florida and the Keys 279,615. The peninsula's three-way split is modern; in the 1930s "South Florida" could include Tampa.

### Alabama (ALA), base state 367

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Birmingham District | Jefferson, Etowah (Gadsden), Calhoun (Anniston), Walker, Tuscaloosa | Birmingham (259,678) | The South's integrated steel district and its coal | [ALA][4][7][41][42][43] |
| Tennessee Valley | Madison (Huntsville), Lauderdale, Colbert (Muscle Shoals), Morgan (Decatur) | Huntsville | Wilson Dam and the nitrate plants: the **prize** of Muscle Shoals (TEN) | [ALA][44][1][9][58][55] |
| Black Belt and Montgomery | Montgomery, Dallas (Selma), Tallapoosa, Macon, the Wiregrass | Montgomery (66,079) | The capital and the planter Black Belt; Maxwell Field | [ALA][6][36][37][24][26] |
| Mobile and the Gulf | Mobile, Baldwin, Escambia (Atmore) | Mobile (68,202) | The only port; the base of the West Florida claim | [ALA][5][46][11][59] |

Research, 1930 census ([ALA] section 12): Birmingham District 1,012,486; Tennessee Valley 347,415 (Decatur, 15,593, was its largest town); Black Belt and Montgomery 1,013,852 (with the Wiregrass, 284,267, the first to split off if ever allowed); Mobile and the Gulf 272,495.

### Arkansas (ARK), base state 372

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Central Arkansas | Pulaski, Saline (Bauxite), Garland (Hot Springs) | Little Rock (81,679) | The capital, nearly all US bauxite, the Hot Springs machine | [ARK][27][30][26][21][22][25] |
| The Delta | Mississippi, Poinsett, Craighead, Phillips, Jefferson (Pine Bluff), the Grand Prairie | Pine Bluff (20,800) | Plantation cotton, the Southern Tenant Farmers' Union; the base of the Bootheel claim | [ARK][29][3][50][60][4][54][67] |
| South Arkansas | Union (El Dorado), Ouachita, Ashley, Miller (Texarkana) | El Dorado (16,421) | Oil and timber tied to north Louisiana | [ARK][31][52][55][6] and section 8 |
| Ozarks and the West | Sebastian (Fort Smith), Washington (Fayetteville), Polk, the uplands | Fort Smith (31,429) | Hill farmers, coal, the radical west | [ARK][28][57][34][15][66] |

Research, 1930 census ([ARK] section 12): Central Arkansas 291,702; The Delta 693,131; South Arkansas 377,688; Ozarks and the West 491,961 (joins the Ozarks, the Arkansas River Valley and the Ouachitas).

### Missouri (MSO), base state 373; Kansas City (1091) is already split off

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| St. Louis | St. Louis city and county, St. Charles, Jefferson | St. Louis (821,960) | The seventh manufacturing city; the split metro facing Illinois | [MSO][2][12] and sections 3 and 8 |
| The Bootheel | Pemiscot, Dunklin, New Madrid, Mississippi, Scott, Stoddard; Cape Girardeau | Cape Girardeau | **Stake** of the Bootheel (ARK); plantation cotton | [MSO][29]; [ARK][71]; claim **design** [ARK] |
| Ozarks and the Lead Belt | St. Francois, Springfield, Joplin, the Lake of the Ozarks | Springfield | Lead, zinc, hill farms, Bagnell Dam | [MSO][32][45][31]; [OKL][9] |
| North and Central Missouri | Jefferson City, St. Joseph, Little Dixie, the Moberly and Macon coal | Jefferson City (capital) | Outstate Missouri and Hirth's farmers | [MSO][20][21][34] |

With Kansas City that makes five parts. Figures other than St. Louis and Kansas City are **(unverified)**.

Research, 1930 census ([MSO] section 12): St. Louis 1,085,470; The Bootheel 228,372; Ozarks and the Lead Belt 775,355 (Springfield 57,527); North and Central Missouri 1,140,424 (St. Joseph, 80,935, is its largest city). Kansas City's province holds the city's 399,746 only.

### Louisiana (LOU), base state 371

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| New Orleans and the River Mouth | Orleans, Jefferson, St. Bernard, Plaquemines | New Orleans (458,762) | The port, Perez's parishes and the sulphur | [LOU][24][44][28][50][2][10][46] |
| Baton Rouge and the Florida Parishes | East Baton Rouge and the parishes east of the river to the Pearl | Baton Rouge (30,729) | The capital and the Standard Oil refinery | [LOU][26][33][2][42][57]; "Florida Parishes" **(unverified)** |
| The Acadian Parishes | Lafayette, St. Martin, Vermilion, Acadia, Calcasieu, Terrebonne, Lafourche | Lafayette | The French-speaking parishes; rice and coastal oil | [LOU][61][33][32] |
| North Louisiana | Caddo (Shreveport), Ouachita (Monroe), Rapides (Alexandria) | Shreveport (76,655) | The Protestant north; gas, Barksdale, Delta Air | [LOU][25][52]; the divide **(unverified)** |

Research, 1930 census ([LOU] section 12): New Orleans and the River Mouth 541,103; Baton Rouge and the Florida Parishes 309,476 (redrawn: adds five river parishes that could go to Acadiana instead); The Acadian Parishes 487,513 (renamed: "Acadiana" dates from 1946 to 1971; Lake Charles is its largest town); North Louisiana 763,501.

### Mississippi (MSP), base state 370

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| The Delta | Bolivar, Washington (Greenville), Leflore, Coahoma, Sunflower | Greenville | Planter country and the 1927 levee camps | [MSP][8][9][50][44][49] |
| River Counties | Warren (Vicksburg), Adams (Natchez), the south-west | Vicksburg | **Stake** of the Share Our Wealth claim, Louisiana's way in "toward Natchez" | [MSP] section 8; [LOU] section 8 **design** |
| Hills and Capital | Jackson, Meridian, the northern and eastern hills, the Choctaw counties | Jackson (capital) | Bilbo's hill-farmer base | [MSP][7][8][5] |
| Piney Woods and Coast | Hattiesburg, Laurel, Gulfport, Biloxi, Pascagoula | Hattiesburg | Lumber, the coast and its factories | [MSP][29][3] and section 8 |

Mississippi city figures are **(unverified)** in the dossier [MSP][7].

Research, 1930 census ([MSP] section 12): The Delta 418,003; River Counties 131,729; Hills and Capital 1,025,588 (51 percent of the state, too large); Piney Woods and Coast 434,501 (widened).

#### The East and the South

### Pennsylvania (PEN), base state 360

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Philadelphia and the South-East | Philadelphia, Delaware, Chester, Bucks, Montgomery and Berks counties; Chester, Marcus Hook, Reading | Philadelphia (1,950,961 in 1930) | The port, the Navy Yard and the shipyards; one economy with Camden and Wilmington | [PEN][2][35][58][39]; Reading hosiery [9], Socialist Reading [28][29] |
| Pittsburgh and the West | Allegheny, the Mon Valley, Beaver (Aliquippa), Westmoreland, the south-western bituminous counties, Erie | Pittsburgh (669,817) | Steel, bituminous coal and the river junction; Erie is the lake port | [PEN][2][9][59][66][68][69] |
| The Anthracite and the Lehigh | Lackawanna, Luzerne, Schuylkill, Lehigh, Northampton; Scranton, Wilkes-Barre, Allentown, Bethlehem | Scranton (143,433) | The anthracite field, bootleg mining, Bethlehem Steel | [PEN][2][9][66]; the field's share of US anthracite **(unverified)** |
| The Keystone Heartland | The central counties and the northern tier: Harrisburg, Altoona, Johnstown, State College, Indiantown Gap | Harrisburg (capital) | The rural middle between east and west; the railway shops and the Guard's camp | [PEN][9][12]; the framing **(unverified)** [PEN] section 5 |

Open: whether Johnstown (Bethlehem's Cambria works) goes west or to the heartland. Base game victory points:
Philadelphia 20, Pittsburgh 15 [PEN][1].

Research, 1930 census ([PEN] section 12): Philadelphia and the South-East 2,952,102; Pittsburgh and the West 3,502,524 (redrawn: takes Cambria and Johnstown, Elk and McKean); The Anthracite and the Lehigh 1,687,407; The Keystone Heartland 1,489,317 (Altoona is larger than Harrisburg; the framing is still unverified).

### New York (NYK), base state 358

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| New York City and Long Island | The five boroughs, Nassau, Suffolk | New York City (6,930,446) | Half the state's people and most of its plants; the Navy Yard and the Long Island aircraft makers | [NYK][5][6][15][42][43][44] |
| Hudson Valley and Capital District | Westchester to Albany; Schenectady, Troy, Watervliet | Albany (capital, 127,412) | The Hudson corridor and the capital; General Electric at Schenectady | [NYK][5][6][54]; Watervliet **(unverified)** |
| Central New York and the Southern Tier | Syracuse, Utica, Ilion, Binghamton, Endicott, the Finger Lakes, the North Country | Syracuse (209,326) | The upstate interior along the canal | [NYK][5][6]; firms **(unverified)**; split from the west is **design** |
| Western New York | Buffalo, Lackawanna, Niagara, Rochester | Buffalo (573,076) | Steel, Curtiss and Bell aircraft, the Great Lakes port | [NYK][5][6][57][40][41] |

Open: the dossier supports only the city against upstate [NYK][4][20]; the three upstate regions are **design**.

Research, 1930 census ([NYK] section 12): New York City and Long Island 7,394,554; Hudson Valley and Capital District 1,740,015; Central New York, the Southern Tier and the North Country 1,620,293 (each a 1940 guide section; the North Country is the first to split off if ever allowed); Western New York 1,833,204. The 1940 guide confirms Rochester as western New York.

### New Jersey (NJE), base state 359

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| The Hudson Waterfront | Hudson County (Jersey City, Hoboken, Bayonne, Kearny) and the Bergen shore | Jersey City (316,715) | **Stake** of New York's Hudson waterfront claim; Hague's machine; Federal Shipbuilding | [NJE][4][10][13][43][44][46][49]; claim [NYK] section 8 |
| Newark and North Jersey | Essex, Union, Passaic, Morris, Sussex and inland Bergen; Newark, Paterson, Elizabeth, Picatinny | Newark (442,337) | The New York-facing industrial north | [NJE][4][40][41][45]; the north-south split [NJE][44] |
| Trenton and the Raritan | Mercer, Middlesex, Monmouth, Ocean, Burlington; Fort Monmouth, Lakehurst, Camp Dix | Trenton (capital, 123,356) | The capital and the military belt between the two spheres | [NJE][4][5][36][42][52][57][58]; a separate central region is **design** |
| South Jersey | Camden, Gloucester, Salem, Cumberland, Atlantic, Cape May | Camden (118,700) | The Philadelphia-facing south; **stake** of Pennsylvania's south Jersey claim | [NJE][4][48][51][3][43]; [PEN][39] |

Open: New York's claim also names Newark and Port Newark [NYK] section 8; they are kept out of the stake because
they would take most of the state's industry.

Research, 1930 census ([NJE] section 12): The Hudson Waterfront 690,730; Newark and North Jersey 1,993,422; Trenton and the Raritan 773,030 (a transition belt: the 1939 guide knows only North and South Jersey); South Jersey 584,152.

### Delaware (DEL), split from Maryland as state 1087; no dossier of its own

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Wilmington and New Castle | New Castle County north of the canal, and the river inside the Twelve-Mile Circle | Wilmington (106,597) | The industrial north; **stake** of both the Lower Delaware (PEN) and the Twelve-Mile Circle (NJE) | [MRY][25][27]; circle [NJE][64]; claim [PEN][39] |
| Kent and Sussex | The rural south below the canal | Dover **(unverified)** | The rural, southern-leaning lower counties | [MRY] section 1 **(unverified)** |

Delaware splits at the canal. Wilmington and New Castle is the stake of both the Twelve-Mile Circle and the Lower
Delaware; Pennsylvania's claim goes on to South Jersey as its second step. Delaware totals 238,380 [MRY][25].

Research, 1930 census ([MRY] section 12): Wilmington and New Castle 161,032; Kent and Sussex 77,348 (Dover 4,800). Dover is the capital, so the capital region is Kent and Sussex, not the region carrying both disputes.

### Maryland (MRY), base state 361

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Baltimore and Annapolis | Baltimore City and County, Anne Arundel, Harford, Howard; Sparrows Point, Middle River, Fort Meade, Aberdeen | Baltimore (804,874); Annapolis (capital) | Steel, ships, Martin aircraft, the proving grounds | [MRY][3][34][37][38][40][41][42][44][51] |
| Southern Maryland | Prince George's, Charles, St. Mary's, Calvert | none of size | **Stake** of the Oyster Wars: the Potomac's north shore | [MRY][56][61]; the region is **design** |
| The Eastern Shore | Cecil to Somerset and Worcester; Salisbury | Salisbury **(unverified)** | The Bay fisheries and the "Two Marylands" | [MRY][55][57] |
| Western Maryland | Frederick, Washington, Allegany, Garrett; Hagerstown, Cumberland | Cumberland (37,747) | Fairchild, Celanese, the B&O line west | [MRY][3][11][45][46][59] |

Open: the Oyster Wars were fought on the Bay as well as the Potomac [MRY][56]; the Eastern Shore is the
alternative stake. No region can be named after Washington, which belongs to the Federal District.

Research, 1930 census ([MRY] section 12): Baltimore and Annapolis 1,068,356; Southern Maryland 150,184 (with Montgomery, a third of the region, which the 1940 guide counts as north-central); The Eastern Shore 193,658 (Salisbury 10,997); Western Maryland 219,328. The 1940 guide's four regions match.

### Virginia (VIR), base state 362

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Hampton Roads and the Eastern Shore | Norfolk, Portsmouth, Newport News, Hampton, Accomack, Northampton | Norfolk (129,710) | The naval base, the shipyards and the coal piers | [VIR][8][18][21][28][31][34][35] |
| Northern Virginia and the Potomac Shore | Arlington, Alexandria, Fort Myer, Fort Belvoir, the Northern Neck | Alexandria **(unverified)** | **Stake** of the Oyster Wars; the south bank opposite Washington | [VIR][29][30][46]; the region is **design** |
| Richmond, the Piedmont and Southside | Richmond, Petersburg, Lynchburg, Danville | Richmond (capital, 182,929) | Tobacco, the Dan River mills, the plantation Southside | [VIR][8][1][55][13][44][65] |
| The Valley and the South-West | The Shenandoah Valley, Roanoke, Covington, the coal counties, Winchester | Roanoke (69,206) | Mountain Republicans, the N&W shops, rayon, coal | [VIR][8][1][55][34][36][11][4] |

The dossier names four sections (Tidewater and Southside, the Piedmont, the Valley, the mountain south-west)
[VIR][1][55]; cutting the Potomac shore out of Tidewater is **design**, for the stake.

Research, 1930 census ([VIR] section 12): Hampton Roads and the Eastern Shore 433,902; Northern Virginia and the Potomac Shore 210,725 (Alexandria 24,149); Richmond, the Piedmont and Southside 1,022,275; The Valley and the South-West 754,949.

### West Virginia (WVA), base state 816

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| The Northern Panhandle | Hancock, Brooke, Ohio, Marshall; Wheeling, Weirton | Wheeling (61,659) | Steel and tinplate facing Pittsburgh | [WVA][9][30][31] |
| The Eastern Panhandle | Berkeley, Jefferson, Morgan and the Potomac highlands; Martinsburg | Martinsburg | **Stake** of Virginia's partition and debt claim | [WVA][6][72]; as a subject **(unverified)** |
| The Monongahela Country | Morgantown, Fairmont, Clarksburg, Parkersburg | Clarksburg (28,866) | Northern coal, Hazel-Atlas glass, the B&O | [WVA][10][11][12][53][6]; the grouping is **design** |
| Kanawha and the Southern Coalfields | Charleston, Huntington, Logan, Mingo, McDowell, Mercer, Raleigh, Fayette | Charleston (capital, 60,408) | The chemical valley, the mine-war counties, the outlet to Hampton Roads | [WVA][7][8][22][23][24][32][33][65] |

Research, 1930 census ([WVA] section 12): The Northern Panhandle 187,416; The Eastern Panhandle 112,053 (eight counties, including Berkeley and Jefferson); The Monongahela Country 470,049 (the name is design; Parkersburg is its largest city); Kanawha and the Southern Coalfields 959,687 (55 percent of the state).

### Kentucky (KTY), base state 369

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Louisville and the Falls | Jefferson, Hardin (Fort Knox), Bullitt, Oldham | Louisville (307,745) | The one large city: the L&N, tobacco, distilling, the mechanised cavalry | [KTY][7][54][56][57][28][29][62] |
| The Bluegrass and Northern Kentucky | Lexington, Frankfort, Covington, Newport | Lexington (45,736); Frankfort (capital) | Horse and burley country; Cincinnati's Kentucky bank | [KTY][8][9][12][39][51] |
| The Eastern Coalfield | The Cumberland Plateau: Harlan, Bell, the Big Sandy, Ashland | Ashland (29,074) | "Bloody Harlan", Armco steel | [KTY][11][32][34][36][51] |
| Western Kentucky | The western coalfield and the Purchase: Henderson, Owensboro, Paducah, the Kentucky Bend | Paducah (33,541) | **Stake** of the Ohio River line near Henderson | [KTY][10][51] |

Research, 1930 census ([KTY] section 12): Louisville and the Falls 432,825 (adds Meade, for Fort Knox); The Bluegrass and Northern Kentucky 651,188 (Covington, 65,252, is its largest city); The Eastern Coalfield 799,184 (adds the Lake Cumberland counties, doubtful); Western Kentucky 731,392 (adds the Pennyroyal to Bowling Green).

### Indiana (IDN), base state 396

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| The Calumet | Lake and Porter counties: Gary, East Chicago, Hammond, Whiting | Gary (100,426) | Gary Works, Inland Steel, the Whiting refinery; part of greater Chicago | [IDN][2][3][38][39][40]; [ILL] section 8 |
| Northern Indiana | South Bend, Fort Wayne, Elkhart, Auburn | South Bend (104,193) | Studebaker, Auburn-Cord | [IDN][2][35][41]; split from the Calumet is **design** |
| Central Indiana | Indianapolis, Anderson, Muncie, Terre Haute, the Wabash coal counties | Indianapolis (capital, 364,161) | The capital, Allison, GM at Anderson; the martial-law coalfield | [IDN][2][4][5][10][26][27][36][37][75] |
| Southern Indiana and the Ohio Shore | Evansville, New Albany, Jeffersonville, Bloomington, Bedford | Evansville (102,249) | River towns facing Kentucky; the Indiana side of the Henderson line | [IDN][2][43][44][49] |

The Ohio line runs both ways (section 6): Indiana's Ohio shore is the stake when Kentucky presses, Western Kentucky
when Indiana does.

Research, 1930 census ([IDN] section 12): The Calumet 284,131; Northern Indiana 811,192 (now sourced; Fort Wayne, 114,946, is larger than South Bend); Central Indiana 1,441,913; Southern Indiana and the Ohio Shore 701,267 (all thirteen Ohio River counties).

### Illinois (ILL), base state 395

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Chicago and Cook | Cook and the collar counties (Lake, DuPage, Will); Chicago, Cicero, Joliet | Chicago (3,376,438; 44 percent of the state) | The metropolis against downstate | [ILL][7][8][3][50][53] |
| The Prairie and Coal Belt | Rockford, Rock Island, Peoria, Springfield, Decatur, Rantoul; Taylorville, Pana, Gillespie | Springfield (capital) | Downstate farm and coal country, the mine war, Caterpillar, the Rock Island Arsenal | [ILL][9][18][19][24][25][51][52] |
| Metro East | Madison and St. Clair counties: East St. Louis, Granite City, Wood River, Belleville | East St. Louis **(unverified size)** | **Stake** of the St. Louis dispute; Western Cartridge, Scott Field | [ILL][49][20]; [MSO] |
| Egypt | The southern tip: Williamson, Franklin, Marion, Cairo | Marion or Cairo **(unverified)** | The culturally Southern "Egypt"; the southern coalfield | [ILL][48][55] |

Research, 1930 census ([ILL] section 12): Chicago and Cook 4,449,646 (adds Kane and McHenry); The Prairie and Coal Belt 2,294,076; Metro East 301,605 (kept as the stake, though Egypt's agreed line includes St. Clair); Egypt 585,327 (27 counties from the Vincennes to East St. Louis line south; Marion is its seat).

### Tennessee (TEN), base state 368

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| West Tennessee | Between the Tennessee and the Mississippi; Memphis, Jackson, Millington | Memphis (253,143) | Cotton and the Crump machine | [TEN][4][5][10][11][57]; the grand divisions [47][48] |
| Middle Tennessee | The Nashville Basin and Highland Rim; Old Hickory, the Maury phosphate | Nashville (capital, 153,866) | The second grand division, the state's Democratic core | [TEN][4][31][5][60][49] |
| East Tennessee | Knoxville, Alcoa, Kingsport, Elizabethton, Ducktown, the Cumberland Plateau coal | Knoxville (105,802) | The Republican mountain east; aluminium and chemicals | [TEN][4][29][30][5][60][27][33][49] |
| Chattanooga and the Line | Hamilton and Marion counties, Hales Bar | Chattanooga (119,798) | **Stake** of the 35th parallel: Georgia's lost bend of the Tennessee | [TEN][4][32]; claim [GRG][5]; separating it from East Tennessee is **design** |

The real disputed strip is about a mile wide [GRG][5]; any region used as its stake is larger. The dossier
proposes victory points of Memphis 10, Nashville 10, Chattanooga 5, Knoxville 5 [TEN] section 3.

Research, 1930 census ([TEN] section 12): West 795,144; Middle 865,326; East 779,040, following the legal grand divisions of the 1932 Code; Chattanooga and the Line 177,046 (still design: Marion County was legally Middle Tennessee in 1936). Perry County is legally West Tennessee and the Fentress and Overton coal is legally Middle.

### Georgia (GRG), base state 365

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Atlanta and the Piedmont | Fulton, DeKalb, Cobb; Macon, Columbus (Fort Benning), Augusta, Athens | Atlanta (270,366) | The rail hub of the South, the mills, the Infantry School | [GRG][4][6][7][35][36][38][39][31][49] |
| North-West Georgia | Dade, Walker, Floyd, Whitfield; Rome, Dalton | Rome **(unverified)** | Mill towns; the Georgia side of the 35th parallel | [GRG][36][5][38]; the region is **design** |
| South Georgia | The coastal plain: Albany, Valdosta, Waycross | Albany **(unverified)** | Cotton, tenancy, the county unit vote's rural base | [GRG][8][9][38]; the split is **design** |
| Savannah and the Coast | Chatham, Bryan, Liberty, McIntosh, Glynn; Savannah, Brunswick | Savannah (85,024) | **Stake** of the Savannah River islands and mouth; the ports | [GRG][5][6][7][41] |

Research, 1930 census ([GRG] section 12): Atlanta and the Piedmont 1,491,750 (51 percent); North-West Georgia 201,221 (Rome 21,843); South Georgia 1,054,334 (Waycross, 15,510, is its largest town); Savannah and the Coast 161,201.

### South Carolina (SCA), base state 364

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| The Upcountry | Greenville, Spartanburg, Anderson, York, Lancaster | Greenville (29,154) | The textile belt and its mill villages | [SCA][6][7][42][43][50] |
| Columbia and the Pee Dee | Richland, Lexington, Aiken, Florence, Hartsville, Sumter | Columbia (capital, 51,581) | The capital, Pacific Mills, tobacco | [SCA][6][42][44][50]; joining the Pee Dee to Columbia is **design** |
| Charleston and the Santee | Charleston, Berkeley, Georgetown, Dorchester | Charleston (62,265) | The port, the Navy Yard, Santee Cooper | [SCA][6][7][29][30][35][45][47][61] |
| Beaufort and the Lower Savannah | Beaufort, Jasper, Hampton, Colleton; Parris Island | Beaufort **(unverified)** | **Stake** of the Savannah River mouth and islands; the Marine depot | [SCA][37]; [GRG][5] |

The dossier records only the Piedmont and the lowcountry; the four-way split is partly **design**.

Muscle Shoals is in Alabama, a few miles south of the Tennessee line [TEN][34][59], so its region belongs to
Alabama's table, not Tennessee's.

Research, 1930 census ([SCA] section 12): The Upcountry 766,088 (everything above the fall line, the 1930s Up Country); Columbia and the Pee Dee 644,991 (renamed: "Midlands" is later); Charleston and the Santee 198,894; Beaufort and the Lower Savannah 128,792 (adds Allendale, Barnwell and Bamberg).

#### The Pacific, the North and New England

### California (CAL), base state 378

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Bay Area | San Francisco, Alameda, Contra Costa, Marin, San Mateo, Santa Clara, Solano (Mare Island, Benicia, Hamilton Field) | San Francisco (634,394) | The union port and the northern naval yards | [CAL][2][15][43][44][46][114] |
| Central Valley and the North | The Sacramento and San Joaquin valleys (Sacramento, Stockton, Fresno, Kern with its oil fields), the north coast, the Jefferson counties | Sacramento (93,750, capital) | City against valley: the farm vote, the cotton strikes, the Central Valley Project, the Jefferson revolt | [CAL][2][11][59][61][67][88] |
| Southern California | Los Angeles, Long Beach, Orange, San Diego, Ventura, Santa Barbara, the Riverside and San Bernardino basin, Imperial | Los Angeles (1,238,048) | The open-shop south: the fleet anchorage, the aircraft makers, the oil fields | [CAL][2][25][40][41][45][55][56][57][58][59][70] |
| Tahoe and the Sierra | Lake Tahoe and the Truckee, the eastern Sierra, Owens Valley and the Pine Creek tungsten | Bishop **design** | The Nevada front: the Truckee and Tahoe water and Nevada's Honey Lake claim | [CAL][101]; [NEV][36][40] |
| The Colorado Desert | The Mojave and the California bank of the Colorado at Parker Dam | Needles **design** | The Arizona front: Parker Dam, which Arizona's Guard has already blocked; the 1936 border posts | [CAL][64][117] |
| The Far North | Del Norte, Siskiyou, Modoc | Yreka | California's half of the Jefferson movement, which named Yreka its provisional capital in 1941; taken out of Central Valley and the North | [CAL][88]; [ORE][59] |

California gets five regions, the other exception to the cap, so each eastern neighbour (Nevada and Arizona) faces
its own region. No regional population figures in the dossier.

Research, 1930 census ([CAL] section 12): Bay Area 1,492,890; Central Valley and the North 1,150,091 (adds the central coast, Napa and Sonoma); Southern California 2,656,968 (Los Angeles, Orange, San Diego, Ventura, Santa Barbara); Tahoe and the Sierra 101,475 (every county on the Nevada line from Lassen to Inyo, with the gold-country foothills; Grass Valley); The Colorado Desert 275,827 (Imperial, Riverside, San Bernardino; San Bernardino city).

### Massachusetts (MAS), state 357 after the New England split (7 provinces)

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Greater Boston | Suffolk, Middlesex, Essex, Norfolk | Boston (781,188) | The port, the Fore River yard, the Boston Navy Yard | [NWE][4][40][50][51] |
| The Old Colony | Bristol, Plymouth, Barnstable (Fall River, New Bedford, Cape Cod) | Fall River (115,274) | Mill and fishing towns | [NWE][4][18] |
| Central and Western Massachusetts | Worcester, Hampden, Hampshire, Franklin, Berkshire | Springfield (149,900) | The Springfield Armory and the valley arms trade; Worcester (195,311) | [NWE][4][43][46]; joining Worcester to the valley is **design** |

The agent proposed Worcester as a fourth region; with seven provinces three is the limit.

Research, 1930 census ([NWE] section 12): Greater Boston 2,611,926; The Old Colony 567,837 (the 1930s name for the south-east; South Coast is later); Central and Western Massachusetts 1,069,851 (Worcester is the larger city).

### Maine (MNE), state 1082 (12 provinces)

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Kittery and York | York County with Seavey's Island | Kittery **design** | **Stake** of the Portsmouth Navy Yard (NHA) | [NWE][66] |
| Casco Bay and the Androscoggin | Cumberland, Sagadahoc, Androscoggin, Kennebec | Portland | Bath Iron Works, the shoe towns, the capital | [NWE][45][52][53] |
| Penobscot and Aroostook | Penobscot, Hancock, Waldo, Washington, Piscataquis, Aroostook | Bangor **(unverified)** | Paper, timber and potatoes **(unverified)** | [NWE] section 3 |

Research, 1930 census ([NWE] section 12): Kittery and York 72,934 (Biddeford is its largest city); Casco Bay and the Androscoggin 409,510; Penobscot and Aroostook 314,979 (Bangor 28,749; paper and potatoes now sourced).

### New Hampshire (NHA), state 1083 (4 provinces)

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Seacoast | Rockingham, Strafford | Portsmouth | The claimant's side of the Piscataqua | [NWE][66] |
| Merrimack and the North | Hillsborough, Merrimack and the north | Manchester | Amoskeag's mill city and Concord | [NWE][44] |

Research, 1930 census ([NWE] section 12): Seacoast 92,330; Merrimack and the North 372,963.

### Connecticut (CNT) (4 provinces)

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Hartford and the Valley | Hartford, Tolland, Litchfield, the Naugatuck | Hartford (164,072) | Pratt & Whitney, Colt, insurance | [NWE][4][32][47][55] |
| The Shore | New Haven, Fairfield, New London, Windham, Middlesex | New Haven (162,655) | Winchester, Remington, Sikorsky, Electric Boat; New York's orbit | [NWE][4][42][47][48][54][67] |

Vermont (4 provinces) and Rhode Island (1) stay whole.

Research, 1930 census ([NWE] section 12): Hartford and the Valley 532,312; The Shore 1,074,591 (takes Waterbury, which is in New Haven County).

### Michigan (MCH), base state 393; the Upper Peninsula (1090) is already split off

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Detroit | Wayne, Oakland, Macomb | Detroit (1,568,662) | The auto metropolis, the Rouge, Great Lakes Steel | [MCH][2][29][47][48][52][66] |
| Flint, Saginaw and the North | Genesee, Saginaw, Bay, Midland, the Thumb, the northern Lower Peninsula | Flint (156,492) | GM's heartland and Dow | [MCH][2][32][46][49] |
| West Michigan | Kent, Ottawa, Muskegon, Kalamazoo | Grand Rapids (168,592) | The Dutch west and Vandenberg's city | [MCH][2][30][55] |
| Lansing and Southern Michigan | Ingham, Jackson, Calhoun, Hillsdale, Lenawee, Monroe | Lansing (78,397, capital) | The capital and the counties facing Toledo | [MCH][2][57] |

The dossier records only Detroit against outstate and the Upper Peninsula; the rest is **design**.

Research, 1930 census ([MCH] section 12): Detroit 2,177,343; Flint, Saginaw and the North 880,582 (the north alone, 228,283, is the first to split off if ever allowed); West Michigan 805,614; Lansing and Southern Michigan 660,110 (renamed: "Southern Tier" is a New York term). The Upper Peninsula holds 318,676.

### Ohio (OHI), base state 261; Toledo (1089) is already split off

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Cleveland and Akron | Cuyahoga, Lake, Lorain, Ashtabula, Summit, Portage, Medina | Cleveland (900,429) | The lake yards, White Motor, Akron rubber | [OHI][7][20][23][47][63] |
| Mahoning Valley and Canton | Mahoning, Trumbull, Columbiana, Stark | Youngstown (170,002) | The Little Steel valley | [OHI][7][14][15] |
| Cincinnati, Dayton and the West | Hamilton, the Miami valley, the north-western farm counties, Lima | Cincinnati (451,160) | Wright Field and Delco; the German Catholic north-west | [OHI][7][30][33][41][48][49] |
| Columbus and the South-East | Franklin and the Hocking coalfield to the river at Portsmouth and Marietta | Columbus (290,564, capital) | Fort Hayes and the coal counties | [OHI][7][32][37][60] |

Research, 1930 census ([OHI] section 12): Cleveland and Akron 2,068,226; Mahoning Valley and Canton 771,837; Cincinnati, Dayton and the West 1,956,467 (the weakest: three sections in one); Columbus and the South-East 1,502,458. Toledo assumed to be Lucas County (347,709); which counties its provinces cover is unchecked.

### Wisconsin (WSC), base state 394

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Milwaukee and the Lakeshore | Milwaukee, Waukesha, Racine, Kenosha, Sheboygan | Milwaukee (578,249) | Allis-Chalmers, Nash, Harley, Kohler | [WSC][5][7][27][39][40][41][42][58] |
| Green Bay and the Door | Brown, Door with the disputed islands, the Fox Valley, Manitowoc | Green Bay (37,415) | The Green Bay islands; paper; the Manitowoc yard | [WSC][5][44][47][55] |
| The North | The cutover, the Gogebic Range, Superior, the Menominee lands | Superior | The ore (969,522 tons in 1936) and the poorest counties | [WSC][45][52][54][55] |
| South and West | Dane, La Crosse, the dairy south-west, the lead-zinc district | Madison (57,899, capital) | Dairy Wisconsin and the milk strikes | [WSC][5][9][53][54] |

The Green Bay dispute's stake is the Upper Peninsula today; with regions it could be the Door instead, or both.

Research, 1930 census ([WSC] section 12): Milwaukee and the Lakeshore 1,077,353; Green Bay and the Door 412,798 (all five disputed islands lie off Door County; Oshkosh is its largest city); The North 347,967 (Superior 36,133); South and West 1,100,888.

### Minnesota (MIN), base state 391

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Twin Cities | Hennepin, Ramsey and the suburbs, Fort Snelling | Minneapolis (464,356); St. Paul (271,606, capital) | The milling, rail and labour metropolis | [MIN][3][38][46][47][48] |
| Iron Range and Arrowhead | St. Louis, Lake, Cook, Itasca, Crow Wing | Duluth (101,463) | The ore, the immigrant left, the grievance against the steel trust | [MIN][3][30][41][42][43][44][45] |
| Southern Farm Belt | Rochester, Austin, Mankato, Winona | Rochester **(unverified)** | Hormel, the Mayo clinic, the Farm Holiday country | [MIN][2][5][25][44] |
| Central and Red River | St. Cloud, Camp Ripley, Red Lake and White Earth, the Red River valley | St. Cloud **(unverified)** | The farm north-west and the Ojibwe lands | [MIN][36][37][60][61] |

The Iron Range is a grievance in [blocs.md](blocs.md), not an entry in `data/disputes.toml`; the region would let it
become one.

Research, 1930 census ([MIN] section 12): Twin Cities 913,318; Iron Range and Arrowhead 317,269 (adds Carlton, Koochiching and Aitkin); Southern Farm Belt 624,049 (Rochester 20,621); Central and Red River 709,317 (St. Cloud 21,000). The Range proper (St. Louis, Itasca, Lake, Crow Wing) held 264,515; there was no historical Range secession.

### Iowa (IOW), base state 392

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Central Iowa | Polk and the centre, Fort Des Moines, Camp Dodge, the southern coal towns | Des Moines (142,559, capital) | The capital, insurance, Maytag | [IOW][3][26][31][45][46] |
| Eastern Iowa | The Mississippi and Cedar valleys: Davenport, Cedar Rapids, Waterloo, Dubuque | Davenport (60,751) | Deere, Rath, Collins, Quaker | [IOW][5][6][7][9][40][42] |
| Western Iowa | The Missouri slope: Sioux City, Council Bluffs, Plymouth County | Sioux City (79,183) | Packing, the Union Pacific, Le Mars 1933 | [IOW][4][8][19][34][41][65] |

Research, 1930 census ([IOW] section 12): Central Iowa 1,004,502; Eastern Iowa 871,332; Western Iowa 595,105. Confirmed; some stretches of the lines are design.

### North Carolina (NCA), base state 363

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| The Mountains | West of the Blue Ridge, the Qualla Boundary | Asheville (50,193) | Republican mountains, the Cherokee, Pelley's headquarters | [NCA][4][6][7][17][62] |
| Charlotte and the Mill Country | Mecklenburg, Gaston, Cabarrus | Charlotte (82,675) | Duke Power, Cannon, the Loray strike | [NCA][4][23][31][33] |
| The Tobacco Piedmont | Forsyth, Guilford, Durham, Wake | Raleigh (37,379, capital); Winston-Salem (75,274) | Tobacco, furniture, Burlington Mills | [NCA][4][16][29][30][32] |
| Coastal Plain | East of the fall line: Wilmington, Rocky Mount, Fayetteville and Fort Bragg | Wilmington | Tobacco farms, the Coast Line, the port | [NCA][28][34][37][47][61] |

Splitting the Piedmont in two is **design**.

Research, 1930 census ([NCA] section 12): The Mountains 363,867; Charlotte and the Mill Country 700,092; The Tobacco Piedmont 926,022; Coastal Plain 1,180,295 (Wilmington 32,270). The 1939 guide has only three divisions; the Piedmont split follows the line between cotton mills and tobacco but stays design, and both names are anachronistic (suggested: "Charlotte and the Mill Country", "The Tobacco Piedmont").

### Kansas (KNS), base state 383

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Kansas City, Kansas | Wyandotte, Johnson, Leavenworth, Atchison | Kansas City, Kansas (121,857) | The Kansas half of the split city, facing Missouri's | [KNS][12][15] |
| Topeka and the East | Shawnee, Douglas, Riley (Fort Riley), Lyon, the south-east coalfield | Topeka (64,120, capital) | The capital, the Santa Fe shops, the Cavalry School | [KNS][11][16][30][39][41] |
| Wichita and the Oil Country | Sedgwick, Butler, Reno, Sumner | Wichita (111,110) | The air capital and the Butler County oil | [KNS][14][33][34][35] |
| Western Kansas | West of about Salina: the upper Arkansas valley, Hugoton | Dodge City **design** | The Dust Bowl and the Kansas bank of the Arkansas River | [KNS][20][24][31][32]; [CLR][69] |

Research, 1930 census ([KNS] section 12): Kansas City, Kansas 235,008; Topeka and the East 850,999 (the "Little Balkans" coalfield, 276,719, is the first to split off if ever allowed); Wichita and the Oil Country 380,826; Western Kansas 414,166 (confirmed as the High Plains; Dodge City 10,059).

### Nebraska (NEB), base state 384

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Omaha, Lincoln and the East | Douglas, Sarpy, Lancaster, Gage, Otoe, Richardson | Omaha (214,006); Lincoln (75,933, capital) | Packing, the Union Pacific, the Seventh Corps Area, the capital | [NEB][12][13][30][42][43][47][63] |
| Platte and Republican Valleys | Central Nebraska and the Sandhills: Grand Island, Hastings, Kearney, North Platte | Grand Island (18,041) | The farm interior; the 1935 flood | [NEB][11][38][44][50] |
| The Panhandle | Scotts Bluff, Morrill and west | Scottsbluff **(unverified)** | **Stake** of the North Platte: irrigation that depends on Wyoming | [NEB][21][24][26] |

Research, 1930 census ([NEB] section 12): Omaha, Lincoln and the East 780,737; Platte and Republican Valleys 494,189; The Panhandle 103,037 (Scottsbluff 8,465).

### Wyoming (WYO), base state 381

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Cheyenne and Laramie | Laramie and Albany counties, Fort Warren | Cheyenne (17,361, capital) | The capital and the Union Pacific's eastern tier | [WYO][15][17][33][42] |
| Casper and the North Platte | Natrona, Converse, Platte, Goshen, Carbon | Casper (16,619) | **Stake** of the North Platte; oil and the only iron | [WYO][16][37][38][40][54] |
| Absaroka | Sheridan, Johnson, Campbell, the Big Horn Basin | Sheridan (8,538) | The 1935 Absaroka breakaway | [WYO][18][20][45] |
| Rock Springs and the West | Sweetwater, Uinta, Lincoln, Teton, Fremont | Rock Springs (8,440) | The coal camps, the Mormon border belt **(unverified)**, Wind River | [WYO][19][39][47] |

Research, 1930 census ([WYO] section 12): Cheyenne and Laramie 38,886; Casper and the North Platte 68,980; Absaroka 69,634 (redrawn to the ten counties on the 1939 movement map, adding Crook, Weston and Teton); Rock Springs and the West 48,065 (adds Sublette).

### Montana (MTA), base state 388

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Butte and the Copper Country | Silver Bow, Deer Lodge, Lewis and Clark, Jefferson | Butte (39,532); Helena (capital) | The Company's mines and smelter | [MTA][7][11][36] |
| The Timber West | Missoula, Ravalli, Flathead, Lincoln, Glacier | Missoula (14,657) | Fort Missoula, the Bonner mill | [MTA][10][32][33][50] |
| Great Falls and the Hi-Line | Cascade, the Great Northern counties, Fort Peck | Great Falls (28,822) | The refinery and hydro; the north-eastern farm radicals | [MTA][8][20][21][22][30][38] |
| Billings and the South-East | Yellowstone, Carbon, Stillwater, Custer, the Crow and Northern Cheyenne lands | Billings (16,386) | Coal and chromium; the counties Absaroka claims | [MTA][9][44][48][52] |

Research, 1930 census ([MTA] section 12): Butte and the Copper Country 136,673; The Timber West 75,245 (Glacier moves to the Hi-Line); Great Falls and the Hi-Line 180,414; Billings and the South-East 145,274. Montana's Absaroka counties are Big Horn, Powder River, Carter and probably Rosebud (23,935), part of the Billings region.

### Arizona (ARZ), base state 377

| Region | Covers | Main city | Why | Evidence |
| --- | --- | --- | --- | --- |
| Salt River Valley | Maricopa, Pinal | Phoenix (48,118, capital) | The Salt River Project and the cotton lands | [ARZ][9][41][44] |
| Tucson and the Copper Border | Pima, Cochise, Santa Cruz, Gila, Greenlee | Tucson **(unverified size)** | The copper camps and the Mexican border | [ARZ][10][11][12][13][23][31][45] |
| Colorado River | Mohave, Yuma, the Colorado River reservation | Yuma | **Stake** of Parker Dam; the Arizona abutment of Hoover Dam | [ARZ][26][29][37][43][49] |
| Northern Plateau | Coconino, Yavapai, Navajo, Apache, the Arizona Strip | Flagstaff **design** | The plateau and reservations, Jerome copper; Utah's Deseret claim on the Strip | [ARZ][23][24][25][36][39]; [UTA] |

Research, 1930 census ([ARZ] section 12): Salt River Valley 173,051; Tucson and the Copper Border 157,633 (Tucson 32,506); Colorado River 23,388; Northern Plateau 81,501 (main city Prescott, not Flagstaff). Most of the Arizona Strip is in Mohave County: draw that line at the Grand Canyon so the Strip stays with the Plateau for Utah's claim.

### North and South Dakota

Proposed in the research pass ([NDK] and [SDK] section 12), from the sources:

| State | Region | 1930 population | Main city |
| --- | --- | --- | --- |
| NDK | Red River Valley | 226,806 | Fargo |
| NDK | The North and the Drift Prairie | 233,037 | Minot |
| NDK | Bismarck and the South-Central | 106,471 | Bismarck (capital) |
| NDK | The Missouri Slope | 114,531 | Mandan |
| SDK | Sioux Falls and the South-East | 288,393 | Sioux Falls |
| SDK | The North-East and the James Valley | 229,367 | Aberdeen |
| SDK | Pierre and the West River | 106,925 | Pierre (capital) |
| SDK | The Black Hills | 68,164 | Rapid City |

"Missouri Slope" is in the 1930s state guide; "Drift Prairie" as a period name is unverified. Pierre's county is East
River and was moved west so the capital heads a region. The Black Hills are claimed by both Absaroka and the Lakota
(section 8). Vermont, Rhode Island, the Federal District and the overseas territories stay as they are.

### Built (21 December 2026, untested in game)

The regions above are states 1115 to 1218 in `data/splits.toml`, 104 new states on top of the 23 stake regions;
each nation's capital stays in the region that keeps the parent state's ID. Provinces were assigned to the region
whose cities lie nearest (a latitude and longitude fit on the base game's cities and the straight state borders),
corrected by hand where a city's province went astray, and checked on a rendered map. Factories, dockyards and air
bases are each state's totals shared out by population, weighted towards the industry a region is named for;
resources go to the region the dossier puts them in, or by province count where it is silent. Each region's main
city is a victory point if the region had none. Where the build differs from the tables:

- **Merged, because one province holds both:** Kansas City, Kansas joins Topeka and the East (the map puts Kansas
  City, Lawrence and the base game's Topeka in one province); Kittery and York joins Casco Bay (York County shares
  Portland's province); the Hudson Waterfront joins Newark and North Jersey (province 6882). Kansas has three
  regions, Maine two and New Jersey three.
- **One-province regions:** The Northern Panhandle (WVA), the Seacoast (NHA), Baltimore and Annapolis and the
  Eastern Shore (MRY): the map has no more there. Hampton Roads is in three pieces across the water.
- **Widened to two provinces:** Greater Boston, Detroit, Milwaukee, the Calumet, Louisville, Reno, Clark County,
  the Salt River Valley, the Black Hills and Hartford each take a neighbouring province.
- **Populations adjusted:** North and Central Missouri loses the 70,708 of Jackson County outside Kansas City;
  Cincinnati, Dayton and the West loses the 167,460 of Toledo's six outer counties; Central Valley and the North
  loses the Far North's 38,257 (Del Norte 4,739, Siskiyou 25,480, Modoc 8,038; the last two from Wikipedia's census
  tables, unverified).
- **Not changed:** Vermont, Rhode Island, Delaware's two parts and the Federal District stay as they are. No dispute
  takes one of the new regions as its stake: the remaining stakeless disputes are prize and water disputes, and
  the Hudson Waterfront stays stakeless.

## 6. Stakes for every territory dispute

| Dispute | Grade | Stake region | Holder |
| --- | --- | --- | --- |
| The Red River | A | Red River Country (OKL) or the Red River Valley (TEX), whichever the presser lacks | OKL / TEX |
| Raton Pass | A | Raton and the North-East (NMX) or Southern Colorado (CLR) | NMX / CLR |
| The Oyster Wars | A | Southern Maryland (MRY) or Northern Virginia and the Potomac Shore (VIR) | MRY / VIR |
| The Twelve-Mile Circle | B | Wilmington and New Castle | DEL |
| The Toledo Strip | B | Toledo (1089, unchanged) | OHI |
| The Green Bay islands | B | The Upper Peninsula (1090, unchanged), or Green Bay and the Door | MCH / WSC |
| The 35th parallel | B | Chattanooga and the Line | TEN |
| West Virginia's debt and partition | B | The Eastern Panhandle | WVA |
| The Savannah River | B | Savannah and the Coast (GRG) or Beaufort and the Lower Savannah (SCA) | GRG / SCA |
| The Ohio River line | B | Western Kentucky or Southern Indiana and the Ohio Shore | KTY / IDN |
| The split cities | B | Kansas City (1091, unchanged); Metro East (ILL) or St. Louis (MSO) | MSO / KNS / ILL |
| The Republic's Borders | C | Little Texas, then Raton and the North-East | NMX |
| Deseret's Old Lines | C | Eastern Nevada | NEV |
| West Florida | C | West Florida | FLA |
| The Lower Delaware | C | Wilmington and New Castle; South Jersey as a second step | DEL / NJE |
| The Hudson Waterfront | C | The Hudson Waterfront | NJE |
| The State of Lincoln | C | Lincoln (the Panhandle) | IDA |
| The Share Our Wealth Sphere | C | River Counties | MSP |
| The Missouri Bootheel | C | The Bootheel | MSO |
| Clark County | C | Lower Columbia | WSH |

Where a dispute runs both ways each side presses for the other's region. `data/disputes.toml`'s `stake` becomes a
pair, one region per party, for those six.

**Built (21 December 2026, untested in game).** The stake regions are states 1092 to 1114 in `data/splits.toml`; the
rest of each parent stays one state until the large-state regions are built. Each was placed from the province map
against 1930 county lines (a latitude and longitude fit on the base game's cities and the straight state borders) and
checked on a rendered map. `data/disputes.toml` takes a pair of stakes, `{ TAG = state, TAG = state }`, for the
Red River, Raton Pass, the Oyster Wars (now a territory dispute, no longer water), the Savannah and the Ohio line;
the loser of a war gives up its own region. Where the build differs from the tables above:

- **One-province stakes.** Wilmington and New Castle (9758), Kent and Sussex (9786), Southern Maryland (11892),
  Metro East (12305) and St. Louis (4569) are one province each, like Kansas City: the map has no more there. Southern
  Maryland touches the rest of Maryland only through the District of Columbia.
- **Eastern Nevada** is two provinces (10591 and 7879), not three: province 7756 holds Elko itself, the Humboldt
  region's main city, so it stays with Nevada.
- **Twelve-Mile Circle:** Wilmington does not touch New Jersey by land; the war is fought across the river.
- **Not built yet:** the Hudson Waterfront has no stake, because Jersey City, Hoboken, Newark and Elizabeth share one
  province (6882), so the stake would hand New York most of New Jersey's industry. Settled (21 December 2026): it
  stays without a stake and keeps its factory prize. Metro East and St. Louis are built, but no dispute uses them: the St. Louis quarrel is not in
  `data/disputes.toml` yet. Green Bay keeps the Upper Peninsula as its stake.
- **Corrections from section 9:** Toledo's population is now the north-west corner's 515,169 and Kansas City's
  Jackson County's 470,454.
- **Tool changes:** `tools/splits.py` accepts new state IDs in any order in the file (so Maryland's and Missouri's
  splits could gain parts) and keeps nested province buildings (it had dropped Norfolk's naval base).

## 7. Decisions

Settled on 2026-12-21.

1. **Texas and California get five regions.** Every other state keeps the cap of four. California later gained a
   sixth, the Far North, for the Jefferson movement ([movements.md](movements.md), "Secession movements (0.9)").
2. **Delaware splits in two at the canal.** Wilmington and New Castle carries both of its disputes.
3. **Disputes that run both ways get a pair of stakes**, one region per party (Red River, Raton, the Oyster Wars,
   the Savannah, the Ohio line, St. Louis).
4. **All six new secession movements come with the map:** Absaroka (WYO and MTA), Jefferson (ORE and CAL), Sequoyah
   (OKL), the Iron Range (MIN), Egypt (ILL) and New York City as a free city. They join the "later" list of
   secession movements in [dynamics.md](dynamics.md) and need their own design before they are built.
5. **The proclamation thresholds count member nations**, not map states, so 16 and 8 stay as tuned.
6. **Design splits are researched first.** Every split marked **design** is confirmed or redrawn by the regions pass
   on the dossiers before it goes into game data. Done: see section 9.
7. **Regions are judged by significance, not size:** a region exists because it matters politically, militarily or
   economically (a political base, a capital, industry, a base or a dispute stake), and its buildings and victory
   points follow that significance, not its population. A large region that is one coherent interest stays whole;
   a stake region should be the thing the dispute is about.

## 8. Native nations

Proposed on 2026-12-21. The Navajo nation was built in 0.9 (below, "Built (0.9)"); the rest is design. Facts from
general knowledge, not yet in a dossier, are marked **(unverified)**.

### The premise

The treaties were made with the United States, not with the states. When the federal government stops on
1 January 1936, the Indian Office's agents, schools, rations and annuities stop with it, and no one holds the treaty
obligations. The state governments that inherit the reservations were usually the hostile party: Arizona barred
reservation residents from voting [ARZ][51], and the five Oklahoma tribal governments had been curtailed in 1906 to
presidentially appointed chiefs [OKL] section 13. So every Native nation faces the same choice in 1936: deal with its state, look to a restored Union to
honour the treaties, seek a foreign patron, or govern itself.

### Which can start as a nation

A nation at start must hold provinces of its own on 1 January 1936 and survive the loss of federal money at once.
Only one case meets that test.

**The Navajo (Diné): a nation at start, proposed.**
- The largest single reservation and a population that was the clear majority in its own country, with a tribal
  council sitting since 1923, chaired by Thomas Dodge in January 1936 [ARZ][24][25][61].
- A working economy without Washington: about two million sheep in 1931, half of Navajo cash income
  [NMX][26], and the oil leases the council was set up to sign [DIN] section 1.
- Remote and barely governed by the states, which makes independence at the collapse believable.
- Its country crosses Arizona, New Mexico and Utah, so it settles "the Navajo question" as one unit [NMX] section 8.
- Weaknesses to model: the grazing crisis (the range carried a quarter of the herds [NMX][26]), a council created
  by the Interior Department and contested at home **(unverified)**, almost no industry, and the Hopi reservation
  inside its borders (the Hopi and Navajo land dispute is real **(unverified)** and must not be written away).
- Map: a new region in north-eastern Arizona (from the Northern Plateau's Navajo and Apache counties) and a small one
  in north-western New Mexico (from the Rio Grande Heartland's McKinley and San Juan counties). The research found
  that county lines fit badly: the Western Navajo and Leupp agencies are in Coconino County, the south of Navajo and
  Apache counties is the Fort Apache reservation, and Gallup is off the reservation and stays with New Mexico
  [DIN] section 12. Draw the region by provinces on the reservation, not by counties. The provinces there
  are coarse, so this may be one to three provinces. The Hopi mesas could be their own small state inside it if the
  map allows **(unverified)**.

**Why the others do not start as nations:**
- **The Five Tribes** (Oklahoma): their governments were dissolved and their land allotted, and by 1930 they were a
  minority in their own former nations **(unverified share)**. Their claim is strong (the 1905 Sequoyah referendum,
  56,279 to 9,073 [OKL][18]) but it is a claim to recover, not a government in place.
- **The Lakota** (South Dakota): large reservations, but cut up by homesteading and dependent on federal rations
  [SDK] section 13; the Black Hills are in settler hands.
- **The Haudenosaunee** (New York): sovereignty never surrendered [NYK][37][38], but the land is small reservations
  far apart.
- **The Pueblos, Red Lake Ojibwe, Seminole and Miccosukee and others**: too small or scattered for a nation.

### Movements and decisions

| Nation | Form | Region | What it does | Evidence |
| --- | --- | --- | --- | --- |
| The Five Tribes | Secession movement, replacing the planned Sequoyah movement | A Sequoyah region redrawn around the Cherokee, Muscogee, Seminole, Chickasaw and Choctaw nations (the research found the old proposal spread over three regions) | Grows with unrest in Oklahoma; can revive the 1905 constitution and release Sequoyah as a nation | [OKL][18] and section 12 |
| The Lakota | Secession movement with a claim | West River reservations in South Dakota; a claim on the Black Hills | The 1868 treaty and the Black Hills claim; collides with Absaroka over the same hills | [SDK][7][58][59]; claim filed 7 May 1923 [SDK] section 13 |
| The Haudenosaunee | Diplomatic movement, no tag at start | The Iroquois reservations inside New York's regions | Seeks recognition from New York, a restored Union or Britain (Deskaheh took the Grand River appeal to Geneva in 1923, though against Canada); the dossier's Six Nations Question event | [NYK][37][38][39] and section 13 |
| The Pueblos, Red Lake, the Seminole and Miccosukee, the O'odham and others | State decisions | Inside their state's regions | Honour the treaty, grant autonomy, or take the land, with the portrayal rules' costs | [NMX][43]; [MIN][54][61]; [FLA][13]; [ARZ] section 1 |

### A treaty question for every state

Every state with reservations gets the same early decision: take over the treaty obligations, grant self-government,
or seize the land and its leases. Seizure follows docs/lore.md's portrayal rules: it costs stability, relations and
manpower and is never the efficient choice. Washington's restoration can promise to honour the treaties, which makes
recognition of Washington a real choice for Native nations and a condition in its arbitration.

### Rules

- Leaders, councils and names come from records, never invented; the South Dakota dossier already sets this rule
  [SDK].
- Native nations are written as governments with interests, not as scenery or as a resource for another nation's
  focus tree.
- Each needs a dossier or a dossier section with sources before it is built, starting with the Navajo.

### Findings from the Native research (21 December 2026)

The Navajo dossier ([DIN]) and section 13 of the OKL, SDK and NYK dossiers were written for this section. Questions
they leave for the design, none decided:

- **Navajo.** Without Collier, do the six agencies merge, and where is the capital? The dossier proposes no merger
  and Fort Defiance, since Window Rock was a Collier choice of 1933 [DIN] section 10. Thomas Dodge chaired the
  council to 30 March 1936; does he still resign? Does Hoover's Congress pass the boundary act of 14 June 1934
  (the 1930 and 1933 additions were signed under Hoover)? Should the Hopi be a small separate state? The Navajo
  are a clear majority on the reservation but not in the five counties around it.
- **The Five Tribes.** On 1 January 1936 the Cherokee had no chief in office and the Seminole one barely held, so the
  Sequoyah nation cannot simply take "the chiefs in office". Candidates on record: Ben Dwight (Choctaw), Roley
  Canard (Creek) and W. W. Hastings (Cherokee, out of Congress since January 1935); Douglas H. Johnston (Chickasaw)
  was 79 and opposed Sequoyah in 1905 [OKL] section 13. The Tulsa and Sequoyah region leaves out Seminole County
  (Wewoka, the Seminole core) and the Chickasaw lands around Ada, both in Central Oklahoma. Natives were 7.2
  percent of the region's people in 1930.
- **The Lakota.** The movement's home region, Pierre and the West River, holds Pierre, the state capital, which
  lies east of the Missouri and outside the 1868 line; the region's people are about five-sixths settlers, and the
  Black Hills had 522 Native residents [SDK] section 13. Either the Lakota movement takes a region drawn on the
  West River reservations without Pierre, or Pierre moves to an East River region. The 1868 treaty's unceded
  territory also covers Absaroka's Wyoming and Montana counties, so the collision with Absaroka is wider than the
  Hills. The Dakota reservations east of the Missouri belong to the state treaty decision, not to this movement.
- **The Haudenosaunee.** In 1936 there was no single government: the elected Seneca Nation, the Tonawanda chiefs and
  three councils at Akwesasne stood beside the Grand Council at Onondaga. A restored Union is the likeliest patron,
  since New York tried to take control of the Six Nations in 1930 and Canada had replaced the Grand River council
  in 1924 [NYK] section 13. The territories are too small for a region.

### Built (0.9, untested in game)

**The Navajo nation (DIN)** is a nation at start, tier 5, with no home bloc and the agenda to survive
([data/nations.toml](../../data/nations.toml), [data/blocs.toml](../../data/blocs.toml)).

- **Map.** Two regions drawn by province on the reservation, not by county ([DIN] section 12), states 1219 and 1220 in
  [data/splits.toml](../../data/splits.toml). *Navajo Country* (Arizona) is provinces 7821 and 10573: the Tuba City
  and Western Navajo country of north-eastern Coconino, and the Chinle, Kayenta and Canyon de Chelly country of the
  north-east corner; its victory point at 10573 is named Fort Defiance, which lies on the province's southern edge.
  *Eastern Navajo* (New Mexico) is province 10645, the San Juan basin around Shiprock with the Eastern Navajo
  checkerboard; one province, as the map has no more there (the other one-province regions are listed in section 5's
  "Built"). The Northern Plateau keeps Flagstaff, Prescott, Winslow, Holbrook and the Fort Apache country (five
  provinces); Rio Grande Heartland keeps Gallup's province, Albuquerque and Santa Fe. Positions were found with a
  latitude and longitude fit on the province centres (it puts Prescott in 1793, Northern Plateau's capital, as it
  should), not checked on a rendered map.
- **Figures.** Navajo Country 21,424 people (the 1935 agency count in Arizona [DIN][9]; the counties would overstate
  it), Eastern Navajo 29,352 (San Juan County and McKinley less Gallup [DIN][46]; a county figure, the agency count
  for New Mexico was 21,830). Oil: 1 and 2 (Hogback and Rattlesnake), taken from the Northern Plateau's 5, so the
  total is unchanged. No factories. The Northern Plateau falls to 60,077, Rio Grande Heartland to 156,256.
- **Left out:** the Utah strip (307 Navajo in 1935 [DIN][9]; province 7818 is south-eastern Utah's Mormon towns), and
  the Hopi, whose mesas lie at the meeting of 7821, 10573 and the Northern Plateau's 6897. The map cannot hold a Hopi
  state; the Hopi question stays open and must not be written away ([DIN] section 5).
- **Government.** Thomas H. Dodge, chairman, stays in office (the lore removes the Collier programme he resigned over
  [DIN] section 2). Democratic without elections (the council was appointed until 1938 [DIN][21]); names by
  government from [DIN] section 10: Navajo Nation, Navajo Council of Headmen, Navajo Provisional Government (no
  Navajo fascist or communist is invented). Characters ([data/characters/DIN.toml](../../data/characters/DIN.toml)):
  Thomas Dodge and Chee Dodge as leaders, J. C. Morgan, Henry Taliman and Marcus Kanuho as advisors. The Navajo
  police are its one unit, a two-battalion detachment (design; their strength is unknown [DIN] section 4).
- **Spirits** ([data/ideas/start_DIN.toml](../../data/ideas/start_DIN.toml)): The Range Is Failing (removed by Public
  Works, Farm Relief or the end of the slump, never by a cull), A Council Made in Washington (removed by any political
  path that settles who governs), The Leases. The shared tree carries it; its own tree, the treaty question and its
  historical events are not built.
- **Flag:** a design (red-brown, buff, turquoise disc), drawn by the generator from `flag` in nations.toml; the
  Navajo flag dates from 1968 [DIN][37].

Not built from this section: the Lakota, Haudenosaunee and Five Tribes as anything but the Sequoyah movement, and the
treaty question for every state. The Sequoyah movement has Oklahoma's self-government answer as a decision
(movements.md).

## 9. Findings from the research pass

Every dossier now has a section 12 with every 1930 county assigned to a region and summed; in every state the sum
matches the census total (Idaho is one person short). Most regions were confirmed, some redrawn, none merged, and
every dispute stake survived. Points that need a decision before building:

1. **Size is not a reason to redraw** (decision 7). Judged on significance, Mississippi's Hills and Capital (one
   political base, Bilbo's hill farmers, around the capital), Georgia's Atlanta and the Piedmont (the rail hub,
   the fall-line cities and Fort Benning, balanced politically by South Georgia's county unit vote) and West
   Virginia's Kanawha (the capital, the chemical valley and the mine-war counties) each hold together and stay.
   Texas's Red River stake was the exception: it had grown to all of West Texas. Settled: the stake is now the
   eleven Red River counties (406,388), and West Texas with the Trans-Pecos is its own region.
2. **Delaware's capital stays at Dover.** Settled: Kent and Sussex is the capital region, so losing Wilmington to a
   dispute costs Delaware its industry but not its existence.
3. **Names later than 1936 are replaced.** Settled: The Acadian Parishes (was Acadiana), Columbia and the Pee Dee (the
   Midlands), The Tobacco Piedmont (Triad and Triangle), Charlotte and the Mill Country (the Mill Crescent), Lansing
   and Southern Michigan (the Southern Tier), The Old Colony (South Coast). Trenton and the Raritan keeps its name.
4. **Map checks done** against the base game's provinces.bmp and rivers.bmp (21 December 2026). Province IDs are
   the base game's; county coverage is read from the map by eye, so it is approximate:
   - **Toledo (1089)** is provinces 689 and 3685, the whole north-west corner, not Lucas County alone: about Lucas,
     Wood, Ottawa, Fulton, Williams, Defiance and Henry, 515,169 in 1930 [OHI] section 12, with Paulding and
     Sandusky on the edge. Toledo's population in `data/splits.toml` should use that set.
   - **Kansas City (1091)** is province 10717, which covers Jackson County and the counties south and east of it,
     not the city alone. Use Jackson County's 470,454 at least, not the city's 399,746.
   - **The Arizona Strip** is province 850 on its own, north of the Colorado: it goes to the Northern Plateau for
     Utah's claim. The Colorado River region is 11814 and 8115 (two provinces).
   - **Eastern Nevada** is 10591 (Ely) and 7879 (Lincoln); eastern Elko is 7756, which joins it (three provinces).
   - **The Red River Valley** is 5001, 9829, 2082, 5085 and 3875, the provinces on the Red River east of the 100th
     meridian (five).
   - **Chattanooga and the Line** is 10909 (Chattanooga) and 1758 (the Sequatchie and plateau counties, Marion
     among them), two provinces; East Tennessee keeps 7791, 10657, 913 and 8014.
   - **Beaufort and the Lower Savannah** is 1547 alone unless it takes 3994, the province along the Savannah from
     Aiken to Allendale. Proposed: it takes 3994, which matches the research's added counties and moves Aiken with
     them (two provinces).
   - **The Bootheel** is 4540, with 4449 (Cape Girardeau) as its second province.
5. **Movements redrawn by the research:** Sequoyah spans three regions (section 8 redraws it around the Five Tribes);
   Absaroka is ten Wyoming counties plus three or four in Montana; the Iron Range had no historical secession, only
   the grievance; Egypt is 27 counties.

## 10. Questions from the 0.6 observer runs

Open for 0.7. They come from the fourth 0.6 observer run (AI only, 1 January 1936 to December 1954, after the 0.6.0
release), with the three earlier 0.6 runs where they agree. Each is a question with the evidence and the possible
answers; none is decided.

1. **The map never consolidates. What should a won dispute change?** In nineteen years no state was annexed and
   only Toledo changed hands (to Michigan, November 1938). The capitulation guard and the one-year limit on state
   wars keep 1936 to 1942 stable, as intended, but disputes are then won by war again and again with no lasting
   effect: Michigan won the Green Bay islands three times and Pennsylvania the Lower Delaware twice. Possible
   answers:
   - a dispute won by war transfers its stake region (straightforward once the regions of section 6 exist);
   - a state that capitulates a second or third time can be annexed;
   - a dispute won by war stays closed for good instead of reopening after two years.
2. **The Union Compact turns every dispute with a member into a continental war. Should it?** In the autumn of 1938
   Washington state escalated the Columbia against Oregon, and Michigan the Toledo Strip against Ohio. Both defenders
   were Compact members, so all 14 members and Washington joined: about 50 pairs of states at war. It still ended
   within months, and Washington state even won the Columbia against the whole Compact. Possible answers:
   - Compact members are not called into dispute wars;
   - Washington arbitrates, or imposes an armistice, instead of fighting;
   - a dispute between a member and an outsider goes to Washington first.
3. **The proclaimed Union has nothing to pursue. What comes after the proclamation?** Washington proclaimed the
   Union in July 1937, held 100 legitimacy almost to 1954, and never used its cores on every state. Possible answers:
   - a reunification path after the proclamation: federation by consent, reintegration events, and a war goal on
     states that reject it;
   - Compact members join the Union by decision.
4. **Demands for power never fire. Should extremist movements grow faster out of power, or are elections and coups
   enough?** In three 0.6 runs no demand fired, even after the threshold for the far right and the Communist left
   was lowered to 55. Extremist movements peak around 42 to 45 where they are out of power (the Communist left in
   Oregon and New York, the veterans in Maryland). In the fourth run both extremist governments came by election
   (Washington state communist in 1936, New Jersey fascist in 1940), and one more by coup (the fascists in New York,
   July 1942).
5. **Washington reaches 80 legitimacy too often. Retune it, or accept it?** It reached 80 in three of the four 0.6
   runs, against the design target of "80 in very few" ([dynamics.md](dynamics.md) section 10). Possible answers:
   retune legitimacy so that a proclamation is rare, or accept that one is likely and give the game after it more to
   do (question 3).
6. **Mexico and Canada never act. Should they have disputes?** The mod gives them no claims or war goals on any
   state, and the base game's AI will not attack without one: Mexico starts non-aligned and Canada is in the Allies.
   Possible answers: foreign disputes, such as Mexico and Texas over the Rio Grande, El Paso's Chamizal tract and the
   revanchism of 1848, and perhaps one for Canada.

## 11. Next steps

1. Settle the findings in section 9.
2. Design the six new secession movements, each tied to its regions. Built in 0.9 ([movements.md](movements.md),
   "Secession movements (0.9)"): Sequoyah keeps the Tulsa and Sequoyah region as drawn (section 8's redraw is not
   needed); California gets a sixth region, the Far North, for Jefferson; Montana gets no Absaroka region.
3. Research the Native nations (section 8): a Navajo dossier first, then the Five Tribes, the Lakota and the
   Haudenosaunee sections of their states' dossiers. Done; the Navajo nation was built in 0.9 (section 8, "Built").
4. Build the dispute stakes first (section 6; built, see there), then the large states (built, see the end of
   section 5), one release, with an observer run after.
5. Open: no dispute uses Metro East or St. Louis yet; the St. Louis quarrel needs an entry in `data/disputes.toml`.
