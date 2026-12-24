# Britain (ENG)

Short research dossier for release 1.4. Real history unless marked **Alt-history** or **Inference**; anything uncertain is
marked **(unverified)**. Numbers in square brackets refer to section 11. Base-game facts were read from the game files
(1.20); no game was run.

## 1. In plain words

Britain in 1936 is rich, tired and in debt. It won the last war partly with American money, stopped paying the debt in
1933, and has not decided what it would do if another war came. Its government has begun to rearm. Many of its people
hope that will not be needed, and remember why.

The plan for a long war had an American half that nobody liked to write down. Britain would hold the sea, and across the
sea there would be factories, food, oil and in the end credit. American law had already made the credit doubtful. The real
Britain bought American aircraft anyway, from 1938, for cash.

Now take America away. The debt disappears with the lender. So do the lender's factories, as one place to go to: they
still exist, but in thirty different countries, some of which are glad to sell and some of which would rather sell to Berlin.

## 2. Snapshot, 1 January 1936

- **Government.** The National Government of Stanley Baldwin, with Neville Chamberlain as Chancellor of the Exchequer.
- **Rearmament** ran from 1934 to 1939 in its usual dating. The first proposal was £71 million over five years [1]. In 1937
  it became £1,500 million over five years, up to £400 million of it borrowed [2].
- **Shadow factories.** A plan of 1935 to bring the motor industry into aircraft work. A directorate was formed in March
  1936, and Austin's works at Cofton Hackett was started that August [3].

## 3. People

| Person | Post | Use |
| --- | --- | --- |
| Stanley Baldwin | Prime Minister until May 1937 | Named only in passing |
| Neville Chamberlain | Chancellor, then Prime Minister | Speaker on the debt and the cost of arms |
| Lord Swinton | Secretary of State for Air when the shadow scheme began [3] | Aircraft |
| Arthur Purvis | Head of the British Purchasing Commission from November 1939 [4] | Later purchases; not used, since the Commission may never exist here |

## 4. Dealings with America, 1929 to 1941

- **The war debt.** $4,368 million of principal, about £866 million. Token payments were made on 15 June and 15 December
  1933, and nothing after 1934 [5][6].
- **The Johnson Act** of 13 April 1934 barred loans to governments in default [7]. Under this mod's lore Hoover wins in 1932, so an act passed
  by the Congress of 1934 is not safe to name. Mod text says only that the lending had stopped.
- **Neutrality laws.** Chamberlain took them to mean that America would not help [8].
- **Aircraft.** In 1938 Britain ordered 200 Lockheed Hudsons, built at Burbank, California, and 200 trainers from North
  American, also of California [9][10]. The first Hudson flew at Burbank on 10 December 1938 [9].
- **The Purchasing Commission** opened in New York in November 1939, and became an Anglo-French board [4].
- **France's orders.** When France fell, Britain took over its outstanding American contracts, among them the Martin
  bombers and the Curtiss fighters [11][12].

## 5. What the collapse changes

**Alt-history.** No debt, no lender, no neutrality law that covers a continent, and no single customer to outbid. Contracts are
made state by state: California for patrol aircraft, New York for credit, and whichever state has the most arms works for
shells and lorries. Germany can bid against Britain, and can also simply ask a state to sell to nobody.

## 6. Interests in the states

British patronage of states that ask for it is already in the game (data/patrons.toml). This release adds the other
direction: Britain asks.

## 7. What it could not replace

American food, oil and tobacco came by sea and could still come. **Inference:** the thing that cannot be replaced is
depth: one government able to extend credit for years. No state can.

## 8. In the base game

- `tizard_mission_focus` and the focuses after it look for `USA`, which has no land here. They stay shut. The decisions
  below do part of their work.
- Britain has no American aircraft or lorry purchase of its own in 1936 to 1939.

## 9. Opening event and decisions

**Opening: "The Debt That Cancelled Itself".** Rearm early, at a cost; buy time and hope; or buy from the states, one contract at
a time. All three start with the spirit *No Arsenal but Our Own*.

1. **Patrol Aircraft from Burbank**: the holder of the Pacific coast.
2. **Trucks and Shells**: the state with the most military factories.
3. **A Loan in New York**: the holder of New York's port.
4. **Outbid Berlin**: a state that promised Germany to sell to nobody is offered better terms.

Event: **The French Orders**, when France falls.

## 10. Sensitive history

- Britain ruled a quarter of the world's people without asking them. Text should not pretend that "standing alone" was
  true for India, Africa or the Caribbean, whose soldiers and money were spent too.
- Appeasement is shown as a choice with reasons and victims, not as stupidity.
- No quotation is given to Chamberlain. A well-known remark about Americans and words was looked for and not found in an
  opened source, so it is not used.

## 11. Sources

1. https://en.wikipedia.org/wiki/British_re-armament
2. https://api.parliament.uk/historic-hansard/commons/1937/mar/04/defence-loans-bill
3. https://en.wikipedia.org/wiki/Shadow_factory
4. https://en.wikipedia.org/wiki/British_Purchasing_Commission
5. https://api.parliament.uk/historic-hansard/written-answers/2002/oct/23/first-world-war-debt
6. https://api.parliament.uk/historic-hansard/commons/1934/jun/05/mr-chamberlains-statement
7. https://en.wikipedia.org/wiki/Johnson_Act
8. https://en.wikipedia.org/wiki/Neville_Chamberlain%27s_European_Policy
9. https://en.wikipedia.org/wiki/Lockheed_Hudson
10. https://paperspast.natlib.govt.nz/newspapers/EP19380820.2.33
11. https://en.wikipedia.org/wiki/Martin_Maryland
12. https://en.wikipedia.org/wiki/Curtiss_P-36_Hawk

## 12. Verification

Opened and read: 1 to 12. General knowledge, not checked against a source: Baldwin's and Chamberlain's offices and
dates **(unverified)**; the phrase "a quarter of the world's people" **(unverified)**.
