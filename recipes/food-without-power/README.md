# food-without-power

Keeping food safe when the refrigerator and freezer have no power, for a household with no connection and possibly no help on the way: before the power goes, the hours while it is off, a cool box, what to keep and what to throw out from the refrigerator and the freezer, food that keeps without a refrigerator, judging food with no thermometer, floods, fires, baby formula and cleaning a refrigerator. Written in its own wording from United States government food safety pages. None of the agencies wrote or endorsed it.

There are no telephone numbers here, or in any Knowledge Pack.

## Rebuilding

```
ai-2 doc index --in food-without-power --embedder nomic-embed-text-v1.5 topics/*.txt
ai-2 knowledge export food-without-power --manifest manifest.yml -o food-without-power.ai2pack
```

## Measured

Revision 4, built on 2027-01-01 with ai-2 0.43.1: 16 documents, 132 parts. An outside question set, written by someone who had seen only the title, one sentence on who it is for and the list of topic titles, searched with `ai-2 doc search` on the built Knowledge Pack. All 20 questions were kept and none was changed: top-1 16/20, top-3 19/20 (revision 3: 12/20 and 17/20; revisions 1 and 2: 13/20 and 17/20).

Not in the top three: "how do i sterilise a dummy with no electricity" (the sources read do not cover sterilizing). Found second: the questions on garden vegetables under floodwater, how long the refrigerator stays cold, and ice in the freezer.

Every one of the 132 parts was also written out as search shows it from ai-2 0.43.1 on, from the start of its first sentence to the end of its last, and read. In the three topics that list foods, no passage names a food without what to do with it. One part begins in the middle of a sentence, the long sentence of About this Knowledge Pack that names the four source pages. Four parts end at a colon, before the words the colon introduces. Twelve more questions on juice, cheese, cakes and thawed food were searched: "can i refreeze a cheesecake that thawed" does not find the line on cheesecake among its first three passages, and no passage says what to do with a cake that has cream cheese frosting, only that cakes without it can be kept.

## House style

The same as First Aid and Water and Sanitation.

- One situation per file, first line the title, then the search terms people would type.
- Every topic says "Written from USDA, FoodSafety.gov and CDC sources. Not reviewed by a food safety specialist." and, on the next line, "Last reviewed:" with the date the topic was last checked against its sources. Each instruction cites its source in square brackets.
- The FoodSafety.gov page (reviewed 2024) wins a conflict with the older USDA page (2013), and the topic notes the difference.
- FoodSafety.gov gives its rules as two tables. The topics write them out food by food, one line each, and every line is one sentence that names the foods and ends with what to do, because search shows a passage without the lines above it. The topics never say "the chart": a reader looks for one, and there is none (reported 2027-01-01). The USDA and CDC bleach solutions differ by about three times in strength; both are given as their source states them. Where two sources give different guidance, as USDA and the CDC formula page do on formula cans after a flood, the topic gives both, each with its source. If no source covers a case, the topic says so and nothing is added.
- Metric figures come first. Where the source gives only US units, the conversion is ours and the topic says so.
- Every topic has a section for when help is delayed or cannot be reached.
- Search shows passages of about 110 words, so a passage can lack a warning from elsewhere in its topic. A number opens the whole topic.

## Sources and how they are cited

| In the topics | Source | Read |
|---|---|---|
| USDA | USDA Food Safety and Inspection Service, Keep Your Food Safe During Emergencies: Power Outages, Floods & Fires, last updated 2013-08-07, https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/emergencies/keep-your-food-safe-during-emergencies | 2026-11-27 |
| FoodSafety.gov | FoodSafety.gov, Food Safety During Power Outage (its tables for refrigerated and for frozen food), reviewed 2024-08-08, https://www.foodsafety.gov/food-safety-charts/food-safety-during-power-outage | 2026-11-27 |
| CDC | Centers for Disease Control and Prevention, Keep Food Safe After a Disaster or Emergency, 2025-11-24, https://www.cdc.gov/food-safety/foods/keep-food-safe-after-emergency.html | 2026-11-27 |
| Formula | Centers for Disease Control and Prevention, Prepare and Store Powdered Infant Formula in an Emergency, 2026-08-10, https://www.cdc.gov/infant-feeding-emergencies-toolkit/php/powdered-infant-formula.html , cited only in the two topics on babies | 2026-11-30 |

Reuse: all four are works of the United States government. The topics are in our own words and cite them, as with Looking After a Laptop.

## Reviewing

Anyone who knows the subject is welcome to check these topics. [REVIEWING.md](../../REVIEWING.md) says what to look for and how to report it.
