# Germany (GER)

Short research dossier for release 1.4, in the form and with the marks of [ENG.md](ENG.md).

## 1. In plain words

Germany in 1936 is a dictatorship that is preparing for war and is short of everything needed for one. It has little
cotton, copper, oil or fat, and little foreign money to buy them. It has already stripped its Jewish citizens of their
citizenship, and sends its opponents to camps. People abroad know this. Some boycott German goods because of it. Others sell.

America used to be the biggest single source of what Germany lacked. By 1935 the two had almost stopped trading, for want of
credit and because of the persecution. What America still was, for the men planning the next war, was the thing that had lost
them the last one: a power across the sea that could not be reached and could not be outlasted.

Now it is gone. Some in Berlin will say there is no longer any hurry. Others will say there will never be a better moment.
In the real history, Hitler told his commanders in November 1937 that Germany's lead would not last beyond the middle
of the 1940s.

## 2. Snapshot, 1 January 1936

- **Government.** Hitler's dictatorship. The Nuremberg Laws date from September 1935 **(unverified, general knowledge)**.
- **Economy.** The Four Year Plan followed a memorandum of August 1936: army and economy were to be ready for war in
  four years **(unverified wording)**.

## 3. People

Speakers are left unnamed where possible. Hitler and Göring are named in the base game's own events; this mod gives them no lines.

## 4. Dealings with America, 1929 to 1941

- **Imports.** In the first half of 1934 America supplied more than half of Germany's imported fruit, lard and cotton, 43 per cent of
  its copper and 23 per cent of its mineral oils [1].
- **The fall.** America's share of German cotton imports fell from 74.1 per cent in 1933 to 20.6 per cent in 1935, and its share of all imports from
  11.5 to 5.8 per cent (seen in a search extract of [2] **(unverified)**).
- **The barter that failed.** A plan to barter cotton for German goods was rejected in February 1935, after protests. Germany had
  bought about a tenth of the American crop in 1933 [3].
- **Factories.** General Motors bought 80 per cent of Opel in 1929 and the rest in 1931. Its Brandenburg lorry works
  opened in 1935 and supplied the army [4]. Ford had built cars at Cologne since 1931 [5].
- **The conference of 5 November 1937.** Hitler argued for war against Austria and Czechoslovakia before 1943 to 1945 at the
  latest, since by then the arms would be ageing and the others would have caught up. Some of his generals objected [6].

## 5. What the collapse changes

**Alt-history.** Berlin can offer the barter again, this time to a Gulf state with warehouses full of cotton. It can ask the states that
build arms to promise that they will sell to nobody, which costs it little and Britain a great deal. Detroit now
"owns" the army's best lorry works, and Berlin can seize it or use it. And the argument of November 1937 changes: the power that decided the last war is not there.

## 6. Interests in the states

The German American Bund and the boycott are in the state dossiers and in data/rights.toml. A state that granted the boycott
sells nothing.

## 7. What it could not replace

**Inference:** oil. No barter solves it, because the sea belongs to Britain once war begins.

## 8. In the base game

- The historical plan takes the Sudetenland, then `GER_fate_of_czechoslovakia`, then `GER_danzig_or_war`, which the AI does not
  weigh before 1939. In seven runs the war in Poland began on 31 August 1939 six times, and 27 July once.
- Focus costs can be cut for a country with `reduce_focus_completion_cost`, and the base game itself holds back a granted war goal with a strongly
  negative `declare_war` strategy. Both are used here instead of changing any base-game file.

## 9. Opening event and decisions

**Opening: "The Distant Factory Closes".** Ask who will barter; ask who will stay neutral; or do without. All three start with *Lost
Cotton and Copper*.

1. **Cotton for Machinery**: the stronger Gulf state.
2. **A Promise to Sell to Nobody**: the state with the most military factories.
3. **The Opel Shares**: Michigan is told what will happen to its companies' factory.

Event, late 1937: **How Much Time There Is**. Sooner, on the timetable, or later. All three lead to war. Going sooner wears out
the army and the economy.

## 10. Sensitive history

- The regime's crimes are stated, not used as flavour. No option rewards persecution, and no option lets a German government of this kind become harmless by trade.
- "Later" is not a peace option and text must not call it one.
- States that sell pay in standing, and the boycott movement is shown as right.

## 11. Sources

1. https://history.state.gov/historicaldocuments/frus1934v02/d367
2. *Foreign Relations of the United States*, 1936, volume II, chapter on Germany
3. https://www.jta.org/archive/reich-u-s-cotton-pact-is-killed-by-roosevelt
4. https://en.wikipedia.org/wiki/Opel
5. https://en.wikipedia.org/wiki/Ford_Germany
6. https://en.wikipedia.org/wiki/Hossbach_Memorandum

## 12. Verification

Opened and read: 1, 3 to 6. Source 2 was seen only as a search extract. The article in 3 credits the refusal to Roosevelt, who never takes office in
this mod's lore; mod text says only that the deal was refused.
