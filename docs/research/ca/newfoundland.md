# Newfoundland and Labrador (NFL)

Research dossier for 1.2. Everything here is real history as of 1 January 1936 unless marked **Alt-history**. Anything not confirmed in a source opened for this file is marked **(unverified)**. Inference is marked as inference. **(W)** marks Wikipedia. [CAN n] points to a section of [foreign/CAN.md](../foreign/CAN.md).

## In plain words

Newfoundland is a big rocky island off the east coast of Canada. It also owned Labrador, a much larger and nearly empty piece of the mainland. In 1936 neither was part of Canada. Newfoundlanders had voted against joining in 1869 and had run their own country ever since, with their own parliament, prime minister, stamps and railway. They sent their own regiment to the First World War. They counted themselves a dominion of the British Empire, on the same shelf as Canada or Australia [68][59].

Then the money ran out. The country had borrowed heavily to build a railway across the island and to pay for the war. It lived by selling salted cod to Spain, Portugal, Italy, Brazil and the Caribbean. When the Depression cut the price of fish, nearly two-thirds of the government's income went on interest. In April 1932 a crowd of thousands wrecked the parliament building and the prime minister had to be smuggled out. The next government asked Britain for help. Britain sent a commission, which said the country needed a rest from politics. In February 1934 the parliament closed itself down. Since then seven men had run everything: a British governor, three British officials and three local men, all appointed from London. Nobody voted for any of them, and nobody would vote in a general election again for more than a decade [1][5][7][11][13].

So the big argument in 1936 was not left against right. It was whether good government is worth having if you cannot throw it out. The Commission was honest, and it built small hospitals and sent out a new rural police force. It also worked in relative secrecy, and about a quarter of the people were still on relief, called the dole: flour, fat pork, molasses and little else. People fell ill with beriberi, a disease of bad diet, and tuberculosis killed people at several times the Canadian rate. Most fishing families seldom saw cash. The merchant gave them gear and food in spring and took their fish in autumn, at a price he set [12][27][75][78].

There was another Newfoundland as well. Two modern paper mills fed newspapers in Britain and America. A mine under the sea at Bell Island dug iron ore, and its best foreign customer was Nazi Germany. Engineers were choosing a site for one of the great airports of the Atlantic crossing [23][24][35][40].

Outsiders get several things wrong. Newfoundland was not a Canadian province in distress. Canada had been offered Labrador for sale and had said no, and in 1933 few Newfoundlanders wanted union. It was not simply poor because it was backward: war debt, a falling fish price and a bad credit system did most of the damage. It was not one people either. Irish Catholics, English Protestants, French speakers on the west coast, Mi'kmaq, Innu and Inuit all lived there, and churches ran all the schools. Finally, the ending was not settled. When people were at last asked, in 1948, it took two votes, and Canada won by about seven thousand [5][13][51][65][67][68].

## The first correction: it should not start under Ottawa

BRIEF.md and decision K1 in canada.md open the game with ten provinces, Newfoundland among them, as subjects of Ottawa. **For Newfoundland that makes no sense.** Its constitution was suspended in February 1934 by an Act of the British Parliament, its governors answered to the Dominions Secretary in London, and it had never entered Confederation [1][5][13]. A Confederation it never joined cannot be "suspended" for it. The story's divergence does not help: it begins in July 1932, by which time the riot, the debt and the bank loans had already happened. It makes a Canadian takeover less likely, since an Ottawa that cannot rescue Alberta will not adopt a bankrupt neighbour (inference). canada.md section 2 already has this right ("Not Canadian at all"), and [canada_map.md](../../design/canada_map.md) reached the same conclusion from the game files. The brief and K1 should follow them: **nine provinces plus one British dependency.**

**Recommended start:**

1. Tag `NFL` (free in game and mod, per canada_map.md), owning 331 and 332, capital St John's.
2. A **subject of Britain (ENG)**, not of Canada. In fact it was a dominion in name and a Crown colony in practice [1]. The base game's `colony` level describes this better than `dominion`. The exact level needs a test in the game.
3. Leader: the Commission of Government, non-aligned, chaired by the governor.
4. Canadian cores on 331 and 332 removed or turned into claims. Nobody in St John's in 1936 thought the island was already Canadian (inference from [13]). Quebec gets a claim on 332.
5. Ottawa keeps influence, not authority: the currency has been the Canadian dollar since the bank crash of 1894 [6], Canadian banks held the loans of 1931 [7], and Bell Island feeds the Sydney steelworks [30].
6. Newfoundland does not share Canada's subject mechanics. Its scale is its own: solvency and consent (section 10).

The practical cost is that base-game focuses such as `CAN_newfoundland_act` and `CAN_demand_labrador_and_newfoundland` test whether **ENG** owns state 331. They will fail quietly once NFL owns it, so they need overriding [81].

If the owner insists on ten subjects of Ottawa, the only honest version is **Alt-history** with a stated event: Britain, shaken by the American default, hands the trusteeship to Ottawa in 1934 to 1935. I advise against it. Bennett did not want Newfoundland, and it throws away the one thing that makes the place unlike the other nine.

## 1. Snapshot, January 1936

- **Map regions:** 331 Newfoundland (5 provinces, manpower 255,060, "rural", infrastructure 2, one civilian factory, naval base 1 and a victory point of 2 at province 12505) and 332 Labrador (7 provinces, manpower 22,179, "wasteland", infrastructure 1, naval base 1 at 12503). Both are owned by ENG with CAN cores. Neither has any resources, so Bell Island is missing altogether [81].
- **Tag and colour:** NFL. Suggested colour: a pale sea green or the pink of the unofficial tricolour, since British red is taken.
- **Population, August 1935:** interim census 289,516, of which Labrador 4,716; the final figure is 289,588 [25][26]. The base game's Labrador manpower is nearly five times the real population. Suggested manpower: 331 about 284,800; 332 about 4,700.
- **Chief towns, 1935 [25]:**

| Town | People | Note |
| --- | --- | --- |
| St John's (city) | 39,888 | Capital and port |
| Corner Brook | 6,374 | Paper mill; Curling (981) and Humbermouth (1,248) adjoin |
| Bell Island | 6,157 [31] | Iron ore |
| Grand Falls | 4,244 | Paper mill; the Station adds 1,447 |
| Bonavista | 4,022 | Fishing |
| Carbonear | 3,367 | Fishing, Labrador trade |
| Twillingate | 3,203 | Fishing, Grenfell-era hospital |
| Grand Bank | 2,209 | Bank fishery |
| Buchans | 1,104 | Lead and zinc |
| Botwood | 1,090 | Port for Grand Falls and Buchans |

- **Suggested victory points:** St John's 5, Corner Brook 2, Grand Falls 1, Labrador (North West River or Nain) 1.
- **Capital:** St John's. The Colonial Building stands empty of politicians.
- **Head of government:** the Commission of Government, chaired by Governor Sir David Murray Anderson, in his last days of office [2][3]. His successor took over on 16 January 1936 [86].
- **Legislature:** none. The House of Assembly voted for its own suspension on 28 November 1933 [9]. Before that Alderdice's United Newfoundland Party held 24 of 27 seats [5]. **Next election:** none scheduled.
- **Peoples and languages:** 98.5 per cent born in Newfoundland or Labrador. Only 1,420 residents were born in Canada and 1,032 in the United States [25]. That is the best single figure against treating the place as Canadian. English in several strong dialects, French on the Port au Port peninsula and at Stephenville [67], Mi'kmaw, Innu-aimun and Inuttut.
- **Religion, 1935 [25]:** Roman Catholic 32.5 per cent, Church of England 32.0, United Church 26.3, Salvation Army 6.2, Pentecostal 1.3. Three near-equal blocs explain nearly everything about schools, jobs and elections.
- **Reach of the state:** 7,240 radio sets in the country, almost half in the two St John's districts; 39 in Labrador [25].

## 2. People

### Who held office on 1 January 1936

| Post | Holder | Dates in post | From |
| --- | --- | --- | --- |
| Governor and chairman | Admiral Sir David Murray Anderson (1874 to 1936) | Appointed 20 October 1932 (W) [80]; other sources say 1933 [2][3]. Left in January 1936 | Britain |
| Home Affairs and Education; vice-chairman | Frederick C. Alderdice (10 Nov 1871 to 26 Feb 1936) | 16 Feb 1934 to his death | Newfoundland (born Belfast) |
| Justice | William R. Howley KC (1875 to 1941) | 16 Feb 1934 to 1937 | Newfoundland |
| Public Health and Welfare | John C. Puddester (1881 to 1947) | 16 Feb 1934 to 1947 | Newfoundland |
| Natural Resources | Sir John Hope Simpson | 1934 to 1936 | Britain |
| Public Utilities | Thomas Lodge | 1934 to early 1937 | Britain |
| Finance | Everard N. R. Trentham (1888 to 1963) | 1934 to 1937 | Britain |

Sources: [2][3][4][9]. Anderson's end date of 12 January 1936 comes from **(W)** [80]. His successor, Vice-Admiral Sir Humphrey Walwyn, arrived and took office on **16 January 1936** [86] and served to 1946. (A Heritage page says February [87]; the journal article cites the *Gazette* of the day.) He had been formally appointed on 3 December 1935 [86].

**Corrections to CAN.md section 5.** It calls the three local commissioners "Newfoundland-born". Alderdice was born in Belfast and came out in 1886 as a cashier in a relative's rope works [9][80]. It also names Walwyn as governor "from 1936", which is right for most of the year, but **Anderson was still governor on the opening day**. Start with Anderson and change him by event.

**Successors, for events:** James A. Winter for Alderdice (20 April 1936); R. B. Ewbank for Hope Simpson (28 July 1936); Sir Wilfrid Woods for Lodge (January 1937); J. H. Penson for Trentham (May 1937); L. E. Emerson for Howley (September 1937) [2][4].

### Leaders by ideology

**Non-aligned (starts in power).**
- **The Commission of Government.** Use the governor's portrait. Anderson, then **Humphrey Walwyn** (1879 to 1957), who had commanded the Royal Indian Navy until 1934 [80].
- **Sir John Hope Simpson** is the reformer of the group: land settlement, the fishery and the Rangers. **Thomas Lodge** later attacked the experiment in a book called *Dictatorship in Newfoundland* (1939) [3].

**Democratic (three real strands).**
- **Sir Richard Squires** (18 January 1880 to 26 March 1940). Liberal prime minister 1919 to 1923 and 1928 to 1932, chased from office by the riot. In January 1936 he told Governor Anderson that he would win an election easily. In May 1937 he presented himself in London as leader of the opposition [8]. Compromised, brilliant and available. He is the best-documented opposition leader for this very month.
- **F. Gordon Bradley** (born 1886). Liberal lawyer and Orangeman who opposed the Commission's creation, then became a magistrate under it. Led the confederates in the 1940s [49]. The cleaner choice.
- **Major Peter Cashin** (1890 to 1977). Squires's finance minister, whose resignation in February 1932 brought him down. Out of the country in the Commission's early years; back in 1942 as its fiercest critic [48]. Use after a focus or event brings him home.
- **Sir William Coaker** (1871 to 1938). See section 5. He had his first stroke in March 1935 and was partly paralysed by 1936, so he is an adviser or patron rather than a leader [10].

**Communist or far left.** No communist party, branch or member was found for the 1930s. James Overton's study of politics in the Depression, which draws on Bill Gillespie's history of the unions, calls the labour movement of the 1920s and early 1930s reformist, largely free of socialist and communist influence, and strongly anti-communist in tone [88].
There had been a small **Socialist Party of Newfoundland** in 1914 and 1915, with about 50 members in St John's [89]. Nothing shows that it lasted. **Nobody should be labelled a communist.**

What existed was a movement of the unemployed, and it is now well documented. The **Unemployed Committee** of St John's was formed in August 1934 at meetings called by the labour organiser James Kelly. **Pierce Power,** an unemployed labourer of about 24, was made chairman [90]. He had worked on road crews in British Columbia.

- On 10 January 1935 he led a march to Government House, where the police stopped it at the gate. In February about a thousand marched to the Colonial Building [90].
- On **10 May 1935** the Committee marched to the **Colonial Building,** not Government House. London was told of about 400 unemployed men and many onlookers [91]. A later local history says a thousand people [90]. Stones were thrown, police charged with batons, and shop windows were broken that night.
- Power and three others, Joseph Milley, George Wilkinson and Herbert Saunders, were tried for causing a riot from 27 May and found **not guilty** on 31 May [90].
- The Committee never recovered its strength. Power was away for a time, then spoke at meetings again in 1936 [90].
- On Christmas night 1936 he cut a constable with a razor in a street struggle. The defence blamed drink and earlier police beatings. A jury convicted him in January 1937 and he was sentenced to five years. By his family's account he was released early to join the merchant navy and was lost at sea [90].

No source gives him a party or an ideology beyond relief, work and the right to be heard. Proposed leader for the slot: **"The Unemployed Committee"**, a council, with Power as spokesman at most and no claim about his beliefs. He was back in St John's by June 1936. Where he was on 1 January is not known. The mod should not use the razor case for colour. **Joseph Smallwood** should not be used here. He campaigned openly against communism in 1925 and 1926 [45][88], and he ran as a Squires Liberal in 1932 [47].

**Fascist.** No fascist party, shirt movement or leader was found, and a search of Overton's article, the likeliest place, turned up none [88]. What he does show is that **wanting an end to party politics was common and respectable in 1932.** Some sighed for a Mussolini.
The plainest case is **Coaker.** In his union's paper in the autumn of 1932 he wrote that the country needed a Mussolini, and that he would support such a man with all his strength [88]. Heritage Newfoundland agrees [43]. His Dictionary of Canadian Biography entry leaves this out. It calls him a democrat at heart, who asked for an *elected* commission in 1925, welcomed a rest from party politics in 1933,
and was dismayed when the commission was appointed instead [10]. By November 1935 he was asking for local people to have a say [3]. So the words are real, but they were a cry in a crisis, not membership of anything. He must not be the fascist leader. An event may quote the mood of 1932 without mocking him.
Proposed leader for the slot: **"The Permanent Commission"** **(Alt-history)**, a council of officials and Water Street merchants who decide that the rest from politics need never end. It names no real person and says something true: the danger here was comfortable, unelected rule.

**Smallwood in the 1930s.** Born at Gambo on 24 December 1900. Reporter in St John's, New York and elsewhere; union organiser at Corner Brook; walked the railway line in 1925 signing up section men. Insolvent in 1931 to 1932, beaten in Bonavista in June 1932 [44][45][46]. By his own later account he told voters in that campaign to shut the House of Assembly and take a holiday from politics [88].
He moved to Bonavista in 1933 and founded a Fishermen's Co-operative Union, which is said to have enrolled over 8,000 members in two years [45]. In 1937 he edited *The Book of Newfoundland* and began a radio programme, *The Barrelman*, celebrating the country's past (W) [47]. In 1936 he was a poor man with a loud voice and no office. He was **not yet** the prophet of Confederation. Use him as an adviser who grows.

### Party names

| Ideology | Long name | Short |
| --- | --- | --- |
| Non-aligned | Commission of Government | Commission |
| Democratic | Liberal Party of Newfoundland; later Responsible Government League **(real, 1947)** | Liberals |
| Communist | Unemployed Committee **(Alt-history as a government)** | Unemployed |
| Fascist | Permanent Commission **(Alt-history)** | Permanent |

### Advisers

1. **William Coaker**, founder of the Fishermen's Protective Union: fishery reform.
2. **Joseph Smallwood**, journalist and organiser: political power, stability.
3. **Dr H. M. Mosdell**, Secretary for Public Health and Welfare, who received the 1935 census [25]: health.
4. **Lady Helena Squires**, first woman elected to the House (1930) [8]: democratic support.
5. **Leonard Outerbridge** (1888 to 1986), merchant and employers' leader, private secretary to successive governors [3][80]: trade.
6. **Chesley Crosbie** (born 1905), young fish merchant, later leader of the Economic Union Party [50]: American trade.
7. **Dr Charles Curtis**, superintendent of the Grenfell mission [3]: Labrador.
8. **J. H. Scammell**, president of the Fishermen's Protective Union since 1926 [3][10].

Archbishop **Edward Roche** of St John's was a strong opponent of Confederation **(unverified for 1936)**. He suits an event better than a government job.

### Officers

There was no army in 1936, so these are the men who could plausibly raise one.

1. **Lt-Col Walter F. Rendell.** One of the "First Five Hundred" of 1914, wounded at Gallipoli; first commanding officer of the Newfoundland Militia in the next war [82]. The natural general.
2. **Major Fred Anderton.** RCMP sergeant-major lent to train and command the Newfoundland Rangers from 1935 [3][53].
3. **Patrick J. O'Neill.** Constabulary chief, asked to recruit the first volunteers in 1939 [54][55]. His exact post in January 1936 is unverified.
4. **Lt-Col Lamont Paterson** (also spelled Patterson), president of the Great War Veterans' Association in 1932, whose veterans patrolled the city after the riot [11][85]. **Captain F. W. Marshall** commanded the special constables enrolled then [85].
5. **Major Peter Cashin**, wartime officer and politician [48].
6. **Captain C. Fanning-Evans**, British Army, who organised the militia in autumn 1939 [55]. Not in Newfoundland in 1936.

**Navy:** the governor himself. Both Anderson and Walwyn were admirals. **Air:** nobody; there was no air force.

### Names

Drawn from common local usage, not from one source **(unverified as a set)**. *Given:* Albert, Alfred, Ambrose, Archibald, Arthur, Cecil, Cyril, Edgar, Eli, Ernest, Francis, Frederick, George, Gerald, Gordon, Harold, Herbert, Hubert, James, John, Leo, Michael, Nathaniel, Patrick, Peter, Richard, Robert, Stephen, Thomas, William. *Surnames:* Barnes, Bartlett, Bennett, Blackmore, Brown, Butt, Butler, Carter, Collins, Crocker, Dawe, Fudge, Hiscock, House, Hynes, Kean, Keough, Lush, Murphy, Noseworthy, Parsons, Pike, Power, Rowe, Ryan, Sheppard, Squires, Tucker, Walsh, White.

**Photographs.** Heritage pages reproduce portraits of most of these people from Memorial University's archives. Public-domain status was **not checked** for any.

## 3. Economy

### Shape

Three economies shared one island. An old one sold fish on credit. A new one, owned abroad, sold paper and ore for wages. A third, of families, grew potatoes, cut wood and hunted, and never appeared in any trade figure.

- **Cod.** 34,458 men fished for cod in 1935, down from 40,511 in 1921; 5,442 of them went to the Labrador and 977 to the Banks [25]. Fish exports fell from about $16 million in 1929 to $7.3 million in 1936 [28]. Markets were Spain, Portugal, Italy, Greece, Brazil and the Caribbean. Italy and Spain were largely lost in 1936 and 1937, to sanctions, currency controls and civil war [28][29]. A Fisheries Board with real powers began in 1936 [29].
- **The truck system.** The merchant supplied gear and food in spring. In autumn a culler graded the catch, the merchant set the price, and the account was squared in goods. Debt could pass from year to year. Merchants carried risk too, and many failed [27].
- **Newsprint.** Grand Falls (1909, Anglo-Newfoundland Development Company, tied to the Harmsworth papers in Britain) and Corner Brook (1925, owned by International Power and Paper since the late 1920s and by Bowater from 1938) each employed over a thousand workers [35]. Newsprint sales to the United States fell from $9.1 million in 1930 to $4.1 million in 1935 [6].
- **The loggers.** Up to 9,000 men cut wood in winter for about $1.34 to $1.45 a cord. Gordon Bradley investigated in 1934 and found net earnings of about $20 a month. The Commission kept his report from the public [36].
- **Bell Island.** See below.
- **Buchans.** Lead, zinc, copper, gold and silver, opened in 1927 by the American Smelting and Refining Company with the Grand Falls company. About 600 workers; concentrates worth up to $4 to $5 million in a good year [3][37]. The Mi'kmaw prospector Matty Mitchell found the first ore in 1905 and was paid $2.50 [37].
- **St Lawrence.** Fluorspar from 1933, under an American owner, Walter Seibert. Local men did hard and partly unpaid work to get the first pits running [42].
- **Sealing.** About nine steamers, 1,500 men and 150,000 seals a year between the wars, no more than one per cent of exports [57]. Its weight was in memory. In spring 1914 the *Newfoundland*'s men were left on the ice in a blizzard and 77 died there, while the *Southern Cross* sank with 173 [58]. The 1936 hunt was a good one [21].

### Bell Island and Germany

The Wabana mines run out under Conception Bay. The Dominion Steel and Coal Corporation, a Nova Scotia company, owned them and shipped ore to its furnaces at Sydney [30]. The other great customer was Germany.

| Year | Output or shipments (tons) | Source |
| --- | --- | --- |
| 1930 | 1.6 million exported | [30] |
| 1933 | 194,000 exported | [30] |
| 1934 | 319,000 to Germany, 20,000 to England, the rest to Sydney | [33] |
| 1935 | 662,000 mined | [23] |
| 1936 | 893,000 mined | [23] |
| 1937 | 1,610,000 expected, at full capacity; about 250,000 of it for Britain, a record | [23] |

**The rows for 1935 to 1937 are total output, not sales to Germany.** Germany's share in each of those years was not found. A graph behind [32] draws on a 1947 report of the National Convention, which would settle it. From January 1935 to August 1939 Germany took close to three million tons in all [32]. Germany was an old customer, since 1898 by one local account, and the mines' only one in 1932 [92]. In July 1939 the British government told the Commons that Germany had for years been the main foreign market, taking some 1.25 million tons worth about $3.2 million in the year to 30 June [24]. So German rearmament put Newfoundlanders back to work. By September 1937 there were 1,982 men on the payroll, about 600 more than in the two previous years [23]. Nobody on the island chose this as foreign policy. It was a Canadian firm, a German buyer and a government in London that let it run. That is what makes it such a good decision for a player.

### Debt, revenue and relief

- **Debt:** about $97 million in 1932 and $100 million by the end of 1933. The railway and roughly $35 million of war costs were its core. Interest took about 63 to 65 per cent of revenue [5][6].
- **How it was handled:** in 1934 most of it was converted to 3 per cent stock guaranteed by Britain, saving about £400,000 a year [14]. Britain also gave grants to cover the deficit: about £1,055,000 to July 1936 [14], some £1,350,000 by March 1937 [15] and £2,245,084 over the financial years 1932 to 1938, of which £554,990 came before the Commission took over [16]. The British guarantee covers the new stock. It was never called upon, because the grants let Newfoundland pay its own interest [16].
- **Budget:** revenue $9.8 million against spending of $11.9 million in 1935 to 1936 [19].
- **Development:** the Colonial Development Fund had approved £670,500 by February 1936, for harbours, roads, the fishery and land settlement [17][18].
- **Relief:** in the worst years a quarter to a third of the people drew it at some point [12]. Relief in the outports was worth about $2 a head a month in early 1936 and more in St John's [20]. Numbers rose in the winter of 1935 to 1936 after a poor fishery [21]. The monthly ration was mostly flour, with some fat pork, beans, corn meal, split peas, cocoa and molasses, and covered roughly half of a person's needs [12].
- **Disease:** beriberi came from white flour. The Commission's answer, brown flour, was bitterly disliked [12][75]. Tuberculosis killed 172 in 100,000 in 1940, against 64 in Britain and 51 in Canada [78]. In 1930 there were 83 doctors for some 1,300 settlements [75]. The first seven cottage hospitals opened in 1936 [76].

### Transport

The railway ran on narrow gauge from St John's to Port aux Basques, about 1,000 miles with branches. The state bought it from the Reid family's company in 1923, and it lost money almost every year [41]. Trains averaged about 25 miles an hour [3]. Most settlements had no road and were reached by coastal steamer. The mainland link was the ferry to Cape Breton.

**Gander.** Britain, Canada and Newfoundland agreed in 1935 to build an airport. Surveyors chose a plateau near Gander Lake that summer [40]. Sources disagree on whether heavy work began at once [40] or in 1936 [41]; a British Treasury official saw it under way in September 1936, 216 rail miles from St John's, with four runways planned [3]. It opened in 1938 as Newfoundland Airport, and was called Gander later. A seaplane base at Botwood served the flying boats of 1937 [39][40]. **On 1 January 1936 there is a site, not an airport.**

### Suggested game values

- **331:** infrastructure 2, civilian factories 2, naval base 3 (St John's), no military factories, steel 8 to 12 (Bell Island) and a little aluminium-related value only if fluorspar is ever modelled. Lead and zinc have no base-game equivalent.
- **332:** infrastructure 0 or 1, no factories, no resources. The great Labrador iron deposits were not being mined, so do not add them at the start.
- **Dockyard:** one at most. St John's had a dry dock [55].
- **Power tier:** 5, the weakest.

## 4. Military

- **1936 strength: none.** The Royal Newfoundland Regiment was disbanded in 1919 and nothing replaced it. In September 1939 the country's armed forces were about 50 Rangers and 260 constables with old weapons [55].
- **Newfoundland Ranger Force:** first recruit July 1935, about 30 men, headquarters at Whitbourne, 16 detachments of which six were in Labrador. Rangers did everything: law, relief, game wardens, customs, even school attendance [53].
- **Newfoundland Constabulary:** St John's and the larger towns, enlarged after the riot [54].
- **The memory of the Regiment.** On 1 July 1916 at Beaumont-Hamel it attacked after two earlier waves had been cut down, and was almost destroyed. At roll call 68 men answered. 324 were killed or missing and 386 wounded [56]. 1 July has been Memorial Day since 1917 [56]. It is also Canada's national day, which any union event should treat with care.
- **Next war:** militia authorised in 1939, renamed the Newfoundland Regiment on 2 March 1943; two Royal Artillery regiments, the 57th (later 166th Field) and 59th Heavy, served overseas (W) [55][83].
- **Suggested start:** no divisions. One "Newfoundland Rangers" militia battalion can be raised by focus. Manpower is tiny, but seamen are the real export: give a naval experience or convoy bonus instead.

## 5. Politics, 1929 to 1936, and the movements

**How it fell.** Squires returned to power in 1928. A loan failed in May 1931. Four Canadian banks lent, under pressure from Prime Minister Bennett and on hard terms [5][7]. The civil service was cut by about a third and some 300 post offices closed [7]. Labrador was offered to Canada in 1931 for $110 million and refused. Squires kept his distance from the talks [8]. It came up again during the royal commission of 1933, and again nobody would pay the price [6][93]. On 1 February 1932 Cashin resigned as finance minister and accused Squires of falsifying the minutes of council to hide payments to himself [8].

**The riot.** On 5 April 1932 about two thousand marched from the Majestic Theatre to the Colonial Building with a petition. The crowd grew to perhaps ten thousand. Doors were forced, police charged with batons, and the crowd then wrecked the building. Squires escaped in the evening with the help of clergy [11]. On 11 June Alderdice won 24 of 27 seats [5].

**The surrender.** Alderdice planned to cut interest payments. London would not hear of a default inside the Empire, and lent money in return for a royal commission [9]. **Lord Amulree** (Britain), **Charles Magrath** (Canada) and **Sir William Stavert** (named by Newfoundland) sat from March 1933 and reported in November. They blamed politicians' greed and patronage and proposed government by commission until the country could support itself [9][13]. Later historians think the report overstated character and understated the Depression [13]. Alderdice had promised voters a say. He was pressed not to give it [9][13].

**The Commission at work.** Legislation came by decree, with no opposition and few explanations. Good works were real: hospitals, Rangers, a cleaner customs service, land settlements such as Markland. So were the limits. London's Treasury had to approve the money [1][3]. In November 1935 Coaker wrote asking for an advisory council of local people, and was refused [3].

**Movements by name.**

- **Fishermen's Protective Union.** Founded by William Coaker in 1908 among the Protestant fishermen of the north-east coast. It ran co-operative stores, a newspaper and its own town, Port Union. Its Bonavista Platform (1912) asked for regulated fish grading, schools, pensions and a minimum wage. It won eight of nine seats in 1913. The Catholic Church opposed it, so it never took the Avalon [10][43]. By 1936 it was a trading company with a proud name.
- **Longshoremen's Protective Union,** St John's, led by Michael Coady [3]. The strongest union in the capital.
- **Paper mill unions** at Grand Falls and Corner Brook; **railway unions**; the **Newfoundland Lumbermen's Association**, founded by J. J. Thompson in the mid-1930s (founder and date unverified), with a strike in 1937 [8]. A Newfoundland Federation of Labour followed in 1937 [41]. Bell Island had **no** union between 1926 and 1941 [31].
- **Unemployed Committee,** St John's. Formed in August 1934. Its march of 10 May 1935 was broken up by police and raised in the Commons [90][91]. One history calls it the only labour group to oppose the Commission at the time [90].
- **Great War Veterans' Association** and the **Orange Order**, both able to fill a street.
- **Co-operative Commonwealth Federation, Social Credit, Communist Party, fascists:** none found. For communists and fascists this now rests partly on a keyword search of the full text of Overton's article [88], not only on silence.

**Churches and schools.** Every school belonged to a denomination, and public money was shared among them. The grant was cut in half in 1932 to 1933 [9][51]. In 1934 to 1935, 14,320 of 60,122 children aged six to fourteen, nearly a quarter, were not in school; in Labrador it was close to half [25]. The British commissioners tried to weaken church control in 1935 and gave up when the churches resisted [9][51].

## 6. Timeline

| Date | Event |
| --- | --- |
| 18 Nov 1929 | Undersea earthquake and tsunami on the Burin Peninsula; 27 killed [42] (day unverified) |
| May 1931 | Loan fails; Canadian banks step in on strict terms [5] |
| 5 Apr 1932 | Riot at the Colonial Building [11] |
| 11 Jun 1932 | Alderdice elected [5] |
| Mar to Nov 1933 | Amulree Commission sits and reports [13] |
| 16 Feb 1934 | Commission of Government sworn in at the Newfoundland Hotel [9] |
| Aug 1934 | The Unemployed Committee is formed in St John's [90] |
| 10 May 1935 | Police break up a march of the unemployed on the Colonial Building; its leaders are acquitted on 31 May [90][91] |
| Jul 1935 | Ranger Force recruits; airport site surveyed [40][53] |
| Jan 1936 | Anderson leaves; Walwyn takes office on the 16th [86]; Squires says he could win an election [8] |
| 26 Feb 1936 | Alderdice dies [9] |
| 1936 | Fisheries Board formed; Spanish market collapses [28][29] |
| 1937 | Loggers' strike; Smallwood on the radio; Atlantic flying boats at Botwood [8][39][47] |
| 1938 | Bowater buys Corner Brook; airport opens; Coaker dies [10][35][40] |
| 3 Sep 1939 | At war by Britain's declaration; a German ship seized at Botwood loading Buchans ore [39] |
| Jun 1940 | Canadian troops arrive to guard the airport and Botwood [39][40] |
| 1941 | American leased bases at Argentia, St John's and Stephenville [71] |
| Sep and Nov 1942 | U-boats sink four ore ships at Bell Island [34] |
| 1942 | Free and compulsory schooling introduced [51]; relief rolls shrink to 6,907 [12] |
| Sep 1946 | National Convention of 45 elected members meets [69] |
| 3 Jun 1948 | First referendum: self-government 44.6 per cent, Canada 41.1, Commission 14.3 [68] |
| 22 Jul 1948 | Second referendum: Canada 52.3, self-government 47.7 [68] |
| 31 Mar 1949 | Union with Canada [1] |

**The real later choices.** *Responsible government* meant the old parliament back. It was strongest on the Catholic Avalon, though religion was never the whole story: Protestant Harbour Grace voted for it too [70]. *Union with Canada* won on family allowances and pensions, mostly off the Avalon. *Economic union with the United States* was Chesley Crosbie's idea in 1948, a trade deal to follow self-government. It was never on the ballot [50][68]. In 1947 London warned that a self-governing Newfoundland would get no more help [69].

## 7. Identity

- **Flag.** The Union Jack was made the national flag by law in 1931. Merchant ships flew a Red Ensign with the badge of 1904 [73]. Use the ensign with badge for the starting flag, so that NFL can be told apart from Britain.
- **The pink, white and green.** A popular tricolour, probably from the Star of the Sea Association, a Catholic benefit society founded in 1871. It was **never official and never the flag of a republic**; that story is modern [72]. It may serve an independent path if the text says it is being adopted, not restored.
- **Anthem:** "Ode to Newfoundland", official since 1904 [74].
- **Symbols:** the caribou of the Regiment, the codfish, the sealers' ship. Independence needs no invention. The country had been self-governing within living memory, two years before.

## 8. Neighbours

- **Britain.** Paymaster and ruler. Wants no scandal, no default and no more bills.
- **Canada.** Banks, currency, steelworks and ferry. In reality it was wary of taking on the debt. In the mod's story it is weaker still.
- **Nova Scotia.** The closest neighbour in daily life. Sydney needs Bell Island's ore, and many Newfoundlanders worked in Cape Breton (inference from [30]). If Cape Breton breaks away, the ore question goes with it.
- **Quebec.** Never reconciled to the Privy Council's award of 1927, which gave Newfoundland the whole Atlantic watershed of Labrador. In 1925 Newfoundland had offered to *sell* Labrador to Quebec, and the premier refused [59].
- **Massachusetts and Maine.** The real American tie. Newfoundlanders had long gone to work in "the Boston States"; a scholarly article bears that title, though only its record was opened [84]. Gloucester's schooners fished these waters under the 1910 award [CAN 8.10].
- **New York.** Publishers who bought newsprint, and the owners of Buchans and St Lawrence [37][42].
- **France.** St Pierre and Miquelon, just off the Burin Peninsula, not covered here.
- **Germany.** A customer.

## 9. Sensitive history

- **Mi'kmaq.** They lived at Conne River, Bay d'Espoir, St George's Bay and elsewhere. The railway brought hunters who destroyed the caribou they relied on. The priest Stanley St Croix ended the office of chief at Conne River and had children punished for speaking Mi'kmaw. Governments denied that they existed as an Indigenous people, and recognition came only in 1984 [65].
- **Innu.** Hunters of the Labrador interior. The 1927 boundary cut their country nearly in half without a word to them. In the 1930s fur prices and caribou numbers both fell and families starved [60].
- **Inuit and Southern Inuit.** The Moravian Church had run missions on the north coast since 1771, with schools in Inuttut, stores and rules [63]. The influenza of 1918 devastated Okak, and the mission there closed in 1919 [63]. The Moravians leased their stores to the Hudson's Bay Company in 1926, and hard trade followed [61]. The mixed Inuit and European families of the south coast had no recognition at all [62].
- **The Grenfell mission** brought hospitals to northern Newfoundland and Labrador from the 1890s, run from St Anthony [64]. Many Newfoundlanders resented its fund-raising pictures of their misery [3].
- **No vote.** People in Labrador first voted in 1946 [66]. The Terms of Union of 1949 did not mention Indigenous peoples [66].
- **The Beothuk** of the island, destroyed as a people by the early nineteenth century. Not covered in the sources opened here. Do not use them as decoration.

**What must not be implied**

1. That Newfoundlanders were lazy, stupid or uniquely corrupt. That was the Amulree Report's tone, not a finding.
2. That Canada ruled Newfoundland, or that union was inevitable or popular in 1936.
3. That selling ore to Germany showed Nazi sympathy.
4. That Smallwood was a communist, or already campaigning for Canada.
5. That the riot was a revolution. It was a crowd with a petition, and a police charge.
6. That there was a Republic of Newfoundland.
7. That Labrador was empty, or that any government may sell it without the Innu and Inuit being part of the story.
8. That Catholics were disloyal or Protestants servile. Do not write "Newfie", which many find insulting.

## 10. Design proposals (Alt-history)

### Labrador: breakaway or bargaining chip?

**A Labrador state does not hold up.** It had 4,716 people in 1935, 39 radios, no town, no vote and no known movement for separation [25][66]. Its communities were strung along hundreds of miles of coast, and its Innu, Inuit and settler families had no shared political body. An "independent Labrador" in 1936 would be a company or a mission with a flag. An Indigenous government there is a serious modern subject, and inventing one for 1936 without sources from those communities would break the rule in canada.md.

**Labrador as an asset does hold up,** because it was real three times over: offered to Quebec in 1925, offered to Canada in 1931, and its resources offered on lease to a private syndicate under Alderdice, without success [8][9][59]. The 1925 offer rests on one source, which gives no price [59]. It should be the largest card in the player's hand. It can be sold to Quebec, pledged to Ottawa or to an American state, or kept. Selling should clear most of the debt and cost stability, war support and the later iron. The event text must say who was not consulted. If Quebec leaves Confederation, it should be able to press its claim by demand, and Britain should have to decide whether to defend the 1927 award.

### Names by ideology

| Ideology | Name |
| --- | --- |
| Non-aligned | Newfoundland (Commission of Government) |
| Democratic | Dominion of Newfoundland |
| Communist | Fishermen's and Workers' Commonwealth of Newfoundland |
| Fascist | Newfoundland Trust Territory |

### Starting spirits

1. **Commission of Government.** Stability up, political power down, no elections, focuses on reform cheaper. Removed only by self-government or union.
2. **The Dole.** Consumer goods up, recruitable population down, monthly risk of unrest. Weakens as hospitals, schools and work arrive.
3. **The Truck System.** Factory output and research down, exports steady. Three ways to end it: Fisheries Board, co-operatives, or cash wages from foreign bases and mills.
4. **A Guaranteed Debt.** Britain holds the bonds. Drains a little each month. Cannot be repudiated without breaking with London.

### What makes it play differently

Every Canadian province asks whether to go **back** to a federation. Newfoundland asks whether to have a government of its own **at all**. Its central device is two meters taken from the promise of 1933, that self-government would return when the country was self-supporting and its people asked for it [13][19].

- **Solvency** rises with ore, newsprint, fish sales and the airport, and falls with relief and lost markets.
- **Consent** rises with meetings, unions, advisory councils and newspapers, and falls under decree.

High solvency without consent makes the Commission permanent. High consent without solvency makes a rebellion or a sale. Both together give the player a real choice at a national convention, ten years early. It is a very small country with no army that owns the hinge of the North Atlantic. War makes it rich, and everyone else wants to stand on it.

**Bell Island contract (decision, renewed yearly):** Germany pays most and soonest. Sydney gives steady work and Nova Scotian goodwill. Britain pays less and forgives debt. Refusing Germany before war throws men out of work, and the event must show that. In war, ore ships draw submarines.

### Branch A: The Commission's reforms (historical)

1. **Cottage Hospitals.** The dole spirit eases. Based on the 1936 openings [76].
2. **Extend the Rangers.** Compliance and police in every bay [53].
3. **The Fisheries Board.** Grading and orderly selling, 1936 [29].
4. **Land Settlement at Markland.** Real scheme, costly, disappointing [3].
5. **Brown Flour.** Health up, stability down [12].
6. **Challenge the School Boards.** The churches fight back [51].
7. **Newfoundland Airport.** Airbase, factory, foreign interest [40].
8. **Coaker's Advisory Council.** What was refused in 1935, granted [3]. Opens Branch B peacefully.
9. **The Rest Without End.** Locks in the Permanent Commission.

### Branch B: Responsible government

1. **A Meeting at the Majestic.** Echoes 1932. Consent rises.
2. **Hear Sir Richard** or **Anyone but Squires.** Squires brings votes and scandal; Bradley brings neither.
3. **Bring Back Cashin.** The accuser returns.
4. **Reopen the Colonial Building.**
5. **Revive the Bonavista Platform.** Fishermen's Protective Union programme of 1912 [43].
6. **An Elected Commission.** Coaker's 1925 idea: nine members, chosen by voters [10].
7. **Renegotiate the Guarantee.** London's price is good behaviour.
8. **Raise the Regiment Again.** The caribou badge returns.
9. **Dominion Restored.** Leaves British subject status and stays in the Empire.

### Branch C: The unemployed and the unions

1. **March on Government House.** From 10 January 1935 [90].
2. **Double the Dole.**
3. **One Union on Bell Island.** Five years before it happened [31].
4. **Publish the Bradley Report.** Loggers learn what was hidden [36].
5. **Cash for Fish.** Ends truck by law.
6. **Smallwood's Co-operatives.** He may join or denounce the movement.
7. **Take the Company Towns.** Grand Falls, Corner Brook and Buchans; foreign owners react.
8. **Commonwealth of the Coast.** Offers friendship to workers' governments in Nova Scotia or New England.

### Branch D: Whose doorstep?

1. **Union with Canada.** Unpopular in 1936. Needs a solvent Ottawa and a restored Confederation; it can never be the easy ending. Family benefits are the bait, not patriotism.
2. **Maritime Union.** With Nova Scotia, New Brunswick and Prince Edward Island. Thin historical basis for Newfoundland; keep it as an answer to a broken Canada.
3. **Economic Union with the Boston States.** The mod has no United States, so Crosbie's idea becomes a treaty with Massachusetts, Maine or a New England bloc: free entry for fish, ports in exchange.
4. **Lease the Harbours.** Argentia and Stephenville to whichever power can pay. Real in 1941 [71].
5. **Sell Labrador to Quebec.** The 1925 offer renewed [59].
6. **Hold the Height of Land.** Defends the 1927 boundary, sends Rangers inland.
7. **The Crossroads of the Atlantic.** Landing rights for all, neutrality for sale.
8. **Convoy Haven.** For Allied Newfoundland in wartime.

### Events

1. **The Governor Sails** (16 January 1936 [86]). Anderson goes and Walwyn comes. The longshoremen's leader suspected that Anderson was recalled for being good to the poor [3]. Squires has just called: humour him, ignore him or have him watched.
2. **The Death of Mr Alderdice** (26 February 1936). The last prime minister gets a state funeral. Is the next local commissioner a safe man, or someone people know?
3. **German Ships at Wabana** (first shipping season, 1936). Ore for the Ruhr, and wages for well over a thousand men. No ship should be named unless a real one is found.
4. **Spain Stops Buying** (after July 1936). Dried cod piles up on Water Street.
5. **To the Ice** (each March). Send the fleet with wireless and rules, or without. Remembers 1914.
6. **The Convention** (when both meters are high). Commission, self-government, Canada, or the American treaty, which appears only if the player has made one.

**Priority:** the Commission and responsible government paths first, then the ore contract and Labrador, then the airport and leases. The labour path can share events with Cape Breton.

### Regions for splitting the map

| District | Main town | Character | Note |
| --- | --- | --- | --- |
| **Avalon** | St John's | Capital, merchants, Bell Island ore; half Catholic or more in the south | The one split worth making |
| **North-east coast** | Port Union or Twillingate | Protestant fishing coast of Coaker's union | Merge with the centre if short of provinces |
| **Central** | Grand Falls | Paper, Buchans, Gander, railway | |
| **West coast** | Corner Brook | Paper, French and Mi'kmaw communities, Stephenville | Second split if there is room |
| **South coast and Burin** | Grand Bank | Bank fishery, fluorspar, roadless | Merge with Avalon or west |

Labrador is already its own state. The island has only five map provinces, so **two island states (Avalon; the rest) or three at most**. Which province covers which town must be read from the map; only 12505 as St John's was checked.

## 11. Gaps

- The best histories, by Peter Neary, S. J. R. Noel and Sean Cadigan, were not read. James Overton's 1990 article has now been opened, searched by keyword and read in part (pp. 97 to 112) [88]. **"No fascists or communists found" is now a fair negative, not a proof.** Police files on the unemployed movement of 1934 to 1936 exist [90] and would be the place to look next.
- Pierce Power's politics.
- The exact day Anderson sailed. (W) gives 12 January 1936 for the end of his term [80].
- Exact Bell Island shipments by buyer for 1935 and 1936 alone.
- Religion and population of Labrador by community in 1935.
- Public-domain photographs.
- Sources written by Mi'kmaw, Innu and Inuit organisations. The Heritage pages used are by outside scholars and describe themselves as dated.
- How the American collapse of 1932 would change newsprint, Buchans, St Lawrence and remittances. Everything above uses real figures. A harsher start is reasonable **(Alt-history)**.

## 12. Sources

All opened for this dossier. "H" is https://www.heritage.nf.ca/articles, Memorial University's Heritage Newfoundland and Labrador site.

1. H/politics/commission-government.php
2. H/politics/commission-governors.php
3. M. Baker and P. Neary (eds), "So many people in the wrong place": the 1936 visit of Edward Hale, a British Treasury official, *Newfoundland and Labrador Studies*: https://journals.lib.unb.ca/index.php/NFLDS/article/download/31852/1882528018?inline=1
4. (W) https://en.wikipedia.org/wiki/Newfoundland_Commission_of_Government
5. H/politics/collapse-responsible-government.php
6. H/politics/economic-crisis-1929-1934.php
7. H/politics/great-depression-government-response.php
8. Dictionary of Canadian Biography, Squires: https://www.biographi.ca/en/bio/squires_richard_anderson_16E.html
9. Dictionary of Canadian Biography, Alderdice: https://www.biographi.ca/en/bio/alderdice_frederick_charles_munro_16E.html
10. Dictionary of Canadian Biography, Coaker: https://www.biographi.ca/en/bio/coaker_william_ford_16E.html
11. H/politics/riot-april-05-1932.php (newspaper reports of 6 April 1932)
12. H/politics/depression-impacts.php
13. H/politics/amulree-commission.php
14. Hansard, 21 July 1936: https://api.parliament.uk/historic-hansard/written-answers/1936/jul/21/newfoundland-british-bondholders
15. Hansard, 16 March 1937: https://api.parliament.uk/historic-hansard/commons/1937/mar/16/newfoundland
16. Hansard, 2 February 1939: https://api.parliament.uk/historic-hansard/written-answers/1939/feb/02/newfoundland
17. Hansard, 26 February 1936: https://api.parliament.uk/historic-hansard/commons/1936/feb/26/newfoundland-development-grants
18. Hansard, 27 March 1935: https://api.parliament.uk/historic-hansard/commons/1935/mar/27/newfoundland-financial-assistance
19. Hansard, 17 November 1936: https://api.parliament.uk/historic-hansard/commons/1936/nov/17/newfoundland
20. Hansard, 31 March 1936: https://api.parliament.uk/historic-hansard/commons/1936/mar/31/newfoundland-poor-relief
21. Hansard, 21 April 1936: https://api.parliament.uk/historic-hansard/commons/1936/apr/21/newfoundland
22. Hansard, 15 May 1935: https://api.parliament.uk/historic-hansard/commons/1935/may/15/newfoundland
23. Hansard, 30 November 1937: https://api.parliament.uk/historic-hansard/commons/1937/nov/30/newfoundland
24. Hansard, 18 July 1939: https://api.parliament.uk/historic-hansard/written-answers/1939/jul/18/newfoundland-iron-ore-exports
25. *Census of Newfoundland and Labrador, 1935: Interim Report* (St John's, 1936): https://publications.gc.ca/collections/collection_2017/statcan/CS98-1935P-1936-eng.pdf
26. Canada Year Book 1950, p. 175: https://www66.statcan.gc.ca/eng/1950/195002310175_p.%20175.pdf
27. H/economy/truck-system.php
28. H/economy/20th-century-fishery.php
29. H/economy/salt-fish-market-organizations.php
30. H/economy/bell-island-mines.php
31. H/economy/bell-island-work.php
32. Community Stories, "WWII came to Bell Island": https://www.communitystories.ca/v2/wwii-came-to-bell-island_seconde-guerre-mondiale/?p=66
33. Bell Island newspaper extracts, 1934: https://nlgenweb.dreamhosters.com/bellisland_newspaper1934.htm
34. H/politics/bell-island-sinkings.php
35. H/economy/forestry.php
36. H/economy/loggers.php
37. H/economy/buchans-town.php
38. H/economy/buchans-strike.php (background; the strike was in 1941)
39. H/politics/botwood-base.php
40. H/politics/gander-base.php
41. H/economy/newfoundland-government-railway.php
42. H/economy/st-lawrence-mines.php
43. H/politics/fpu-politics.php
44. H/politics/biography-joseph-smallwood.php
45. M. Baker and P. Neary, "Joseph Roberts Smallwood: A Biographical Sketch, 1900 to 1934": https://journals.lib.unb.ca/index.php/NFLDS/article/download/28900/1882521705?inline=1
46. H/economy/labour-movements.php
47. (W) https://en.wikipedia.org/wiki/Joey_Smallwood
48. H/politics/biography-peter-cashin.php
49. H/politics/biography-gordon-bradley.php
50. H/politics/biography-chesley-crosbie.php
51. H/politics/education-commission-government.php
52. H/politics/denominational-compromise.php (background)
53. H/politics/newfoundland-rangers.php
54. H/politics/newfoundland-constabulary.php
55. H/politics/home-defence-wwii.php
56. https://www.heritage.nf.ca/first-world-war/articles/beaumont-hamel-en.php
57. H/economy/20th-century-seal.php
58. H/politics/sealing-disaster-1914.php
59. H/politics/labrador-boundary.php; for 1869, H/politics/confederation-rejected-1864-1869.php
60. H/indigenous/innu-impacts.php
61. H/indigenous/inuit-impacts.php
62. H/indigenous/southern-inuit-impacts.php
63. H/society/moravian-church.php
64. H/society/grenfell-mission.php
65. H/indigenous/mikmaq-impacts.php
66. H/politics/indigenous-confederation.php
67. H/society/west-coast-acadians.php
68. H/politics/referendums-1948.php
69. H/politics/newfoundland-national-convention.php
70. H/politics/denominational-percentages-statistics.php (after J. Fitzgerald's 1992 thesis)
71. H/politics/leased-bases-agreement.php
72. H/society/newfoundland-republic-flag.php
73. H/society/pre-confederation-flags.php
74. H/society/provincial-anthem.php
75. H/society/commission-government-health.php
76. H/society/cottage-hospitals.php
77. H/society/malnutrition.php (background)
78. H/society/tuberculosis-newfoundland.php
79. *The Independent*, "Why May Day matters for Newfoundland and Labrador": https://theindependent.ca/commentary/why-may-day-matters-for-newfoundland-and-labrador/ (commentary; no longer relied on, since it confuses the marches of 1935)
80. (W) https://en.wikipedia.org/wiki/David_Murray_Anderson, https://en.wikipedia.org/wiki/Humphrey_T._Walwyn, https://en.wikipedia.org/wiki/Frederick_C._Alderdice, https://en.wikipedia.org/wiki/Leonard_Outerbridge
81. Base game 1.20 files: `history/states` 331 and 332, `common/national_focus` for Canada and Britain
82. Royal Newfoundland Regiment Museum: https://rnfldrmuseum.ca/?p=3405
83. (W) https://en.wikipedia.org/wiki/Military_history_of_Newfoundland_during_World_War_II
84. W. G. Reeves, "Newfoundlanders in the 'Boston States'" (1990), abstract page only: https://journals.lib.unb.ca/index.php/NFLDS/article/view/894
85. Governor Sir John Middleton's memorandum on the 1932 riot, *Newfoundland and Labrador Studies* 34:1 (2019): https://journals.lib.unb.ca/index.php/NFLDS/article/download/31328/1882527774?inline=1

86. M. Baker and P. Neary (eds), Governor Walwyn's account of the Placentia Bay meetings of August 1941, *Newfoundland and Labrador Studies*: https://journals.lib.unb.ca/index.php/NFLDS/article/download/25779/29900?inline=1
87. H/politics/commission-humphrey-walwyn.php
88. James Overton, "Economic Crisis and the End of Democracy: Politics in Newfoundland during the Great Depression", *Labour/Le Travail* 26 (1990), especially pp. 97 to 112: https://lltjournal.ca/index.php/llt/article/download/4778/5651/0
89. "The Emergence of the Socialist Movement in the Maritimes, 1899-1916", *Labour/Le Travailleur*, Appendix I on Newfoundland: https://lltjournal.ca/index.php/llt/article/download/2414/2818/0
90. *Desperate Measures: The Great Depression in Newfoundland and Labrador* (Writers' Alliance of Newfoundland and Labrador, 1996), with Kathryn Welbourn, "Pierce Power and the Riot of 1935"; written for adult learners, but from police files and newspapers; read in an archived copy: http://en.copian.ca/library/learning/social/book4/book4.pdf
91. Hansard, 14 May 1935: https://api.parliament.uk/historic-hansard/commons/1935/may/14/newfoundland
92. Historic Wabana, timeline (a local history site): https://www.historic-wabana.com/historytimeline-of-wabana-mines.html
93. Hansard, 12 December 1933: https://api.parliament.uk/historic-hansard/commons/1933/dec/12/newfoundland-bill

## Verification

- **Checked against two or more sources:** the commissioners of January 1936, Alderdice's birthplace and death, the riot, the 1932 election, the Commission's dates, the 1935 population total.
- **From one good source:** town, school, fishery and radio figures (the census itself); debt conversion and grants (Hansard); Bell Island output (Hansard); Squires's visit to Anderson (Dictionary of Canadian Biography).
- **Weakest:** Pierce Power's life outside the police files; the 1934 ore figures (a transcribed newspaper); the German total for 1935 to 1939 (a community history page); O'Neill's post in 1936; the name lists.

## Independent check

Made on 22 December 2026 by a second reader, who opened the sources behind the claims that matter most to the game. Claims not listed here were not checked again.

**Confirmed**

- The six commissioners of 1 January 1936 and their posts, and Anderson as governor that day [3][4][80]. All six original commissioners were still in place when Walwyn arrived [86].
- The debt: nearly all converted in 1934 to 3 per cent stock guaranteed by Britain, saving about £400,000 a year, with the guarantee never called [14][16].
- Labrador's 4,716 people, the total of 289,516 (final 289,588), St John's 39,888 and the radio count, in the census itself [25][26].
- The offers of Labrador in 1925 [59] and 1931 [8], and Canada's refusal.
- Bell Island: output for 1935 to 1937, the sales to Germany in the year to June 1939 [23][24], the 1934 figures as transcribed [33].
- Squires's claim to Anderson in January 1936 and his visit to London in 1937 [8]; Coaker's request of November 1935 [3].

**Corrected**

- Walwyn's first day is now known: 16 January 1936.
- The march of May 1935 went to the Colonial Building. The march on Government House was in January. Power's acquittal, once unverified, is confirmed, and his later conviction is added.
- Coaker's words about Mussolini were played down as thin evidence. They are printed in his own union's paper. The advice not to make him a fascist leader stands.
- Smallwood was an active opponent of communism, and in 1932 he too called for the House to be closed.
- The ore table could be read as sales to Germany by year. It is mostly total output.
- Alderdice tried to lease Labrador's resources, not Labrador.
- Part of the British grants came before the Commission.

**Still open**

- Germany's purchases in 1935, 1936 and 1937, each year alone.
- Any communist or fascist individual on the island. None was found.
- The price and terms of the 1925 offer to Quebec.
- Neary, Noel and Cadigan, still unread.
