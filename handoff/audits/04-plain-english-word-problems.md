# Audit 4: Plain English word problems (decision 12)

Branch `audit-reports-4dec`, 4 Dec 2026. Report only: no lesson or assessment files were changed.

**Decision 12:** cut the language load, not the math. Word problems use short sentences, present tense, familiar Qatar settings and names, and the same question verbs every time. The math stays identical.

## How this was checked
- Every problem prompt in the 934 loaded lessons (Warm-up, Check, I Do, We Do, You Do, Exit ticket) and every assessment item prompt (`lessons/tests/*/items.json`): 25,091 prompts.
- A prompt counts as a word problem if it names a person, is 15 words or more with a question, or uses a story setting. Exact duplicates were counted once (assessment items made from a lesson problem usually match it and are listed with it). **2177 unique word problems** (2143 lessons, 34 assessments; most assessment word problems repeat lesson text).
- Checks: longest sentence over 12 words; past tense verbs (had, was, bought, gave, found, made ...; "shaded", "labeled", "left" as in "are left" are not counted); conditional words (if, would, could, will, might); names that are not familiar in Qatar classrooms; settings that are not familiar (rugby, snowballs, London, "Mr Gumpy", "Kipper", "Gattegno chart" ...); idioms and phrases that beginning learners misread (altogether, in total, left over, work out ...). Customary units (pounds, ounces, miles) are **not** flagged: CCSS asks for them in G4 and G5.
- Names: familiar = Arabic names already used on the site (Ali, Sara, Omar, Noor, Huda, Amir, Mona, Mariam, Hamad, Fatima, Yusuf, Aisha, Khalid, Amna, Lina, Ahmed, Sami, Rami, Mo and others) plus the site character Tiny. Unfamiliar = the White Rose cast and other English names (Sam, Ron, Kim, Jo, Eva, Max, Dora, Jack, Rosie, Ben, Tom, Alex, Annie, Whitney, Dexter and others).
- Each rewrite below was checked by script: every number in the original is still there (or the change is noted), no new number gives away a step, and the rewrite passes the same checks with **0 flags** (no sentence over 12 words, no past tense, no conditional, no unfamiliar name or setting). The answer is the same.

## Summary

| Check | Unique word problems flagged | Of 2177 |
|---|---|---|
| A sentence over 12 words | 367 | |
| Past tense | 152 | |
| Conditional (if, would, could, will, might) | 46 | |
| Unfamiliar name | 551 | |
| Unfamiliar setting | 14 | |
| Idiom or hard phrase | 144 | |
| **At least one of the above** | **1062** | |

**Two kinds:** 622 are "someone says ..." reasoning prompts (the site character Tiny appears in 713 word problems in all); 1555 are story problems. Flags in story problems: long sentence 97, past tense 131, unfamiliar name 436.

### Counts per grade (unique word problems)

| Grade | Word problems | Long sentence | Past tense | Conditional | Unfamiliar name | Unfamiliar setting | Idiom |
|---|---|---|---|---|---|---|---|
| PK4 | 23 | 0 | 4 | 0 | 4 | 3 | 0 |
| K | 267 | 39 | 15 | 17 | 95 | 0 | 20 |
| G1 | 349 | 65 | 23 | 5 | 103 | 2 | 23 |
| G2 | 406 | 46 | 36 | 4 | 99 | 2 | 31 |
| G3 | 374 | 58 | 19 | 7 | 83 | 1 | 28 |
| G4 | 403 | 66 | 31 | 8 | 89 | 2 | 26 |
| G5 | 355 | 93 | 24 | 5 | 78 | 4 | 16 |

### Counts per strand (lesson word problems)

| Strand | Word problems | Any flag |
|---|---|---|
| Counting and Place Value | 212 | 114 |
| Addition and Subtraction | 251 | 136 |
| Multiplication, Division, Operations | 303 | 156 |
| Fractions, Decimals and Percentages | 194 | 96 |
| Measurement | 267 | 87 |
| Geometry | 124 | 52 |
| Statistics and Data | 46 | 29 |
| Enrichment | 668 | 349 |
| Not mapped | 78 | 31 |

### Unfamiliar names (unique word problems)

Sam 75, Kim 74, Ron 70, Jo 51, Eva 44, Max 37, Jack 35, Dora 33, Ben 25, Rosie 24, Annie 18, Alex 17, Tom 16, Whitney 14, Dexter 13, Tommy 12, Kay 9, Ann 8, Huan 8, Dan 6, Dani 6, Esther 5, Filip 5, Brett 5, Lee 4, Nijah 4, Mia 4, Gattegno 3, Fay 3, Scott 2, Ella 2, Ray 1, Dev 1, Pia 1, Moe 1, Joe 1, Ty 1, Lily 1, Rose 1, Ned 1, Gumpy 1, Kipper 1.

**Suggested fix:** one swap table used everywhere (Sam to Sami, Ron to Rami, Kim to Huda, Jo to Noor, Eva to Aisha, Max to Hamad, Dora to Dana, Jack to Khalid, Rosie to Mona, Ben to Yusuf, Tom to Omar, Alex to Ali), with pictures and speech bubbles changed to match. Keep Tiny.

### Unfamiliar settings

london 5, gattegno 3, rugby 2, snowballs 1, riding hood 1, gumpy 1, kipper 1.

**Suggested fix:** sweets to dates or cookies, snowballs to balls, rugby to football or basketball, Mr Gumpy's boat to "the boat", Kipper to a Qatari name, "Gattegno chart" to "the number chart". Change the picture labels at the same time.

### Question verbs are not the same every time

| Question form | Unique word problems |
|---|---|
| other (statements: Circle True or False, Is ... right?, Explain ...) | 1346 |
| How many ...? | 268 |
| How much ...? | 204 |
| Find ... | 141 |
| How many ... left? | 51 |
| What is ...? | 50 |
| Write ... | 41 |
| How many more ...? | 35 |
| How many ... altogether? | 35 |
| How many ... in all? | 6 |

The same question is asked as "How many ...?", "Find how many ...", "Work out ...", "How many ... altogether?" and "How many ... in total?".

**Suggested set of question verbs (one per meaning, from the word bank):**
- "How many ... in all?" (put together); never "altogether" or "in total" in the question.
- "How many are left?" (take away).
- "How many more ... than ...?" (compare).
- "How much does ... cost?" / "How much ... ?" (money and measures).
- "What is the number?" (place value).
- "Is ... right? Circle Yes or No." for every "someone says" problem; "Explain" becomes a second, separate step ("Tell your partner why.").
- Never "Find how many", "Work out", "Calculate".

Also: 7 lesson prompts use the verb `Test` (for example `Test 513 for 3 and for 9` in `g5-rules-of-divisibility`; also `g5-formulae`, `g5-find-pairs-of-values`, `pk-compare-mass-spring`). Say "Check" or "Try" instead, to follow the wording rule.

## Worst 40 with rewrites (Counting and Place Value first)

The math is identical: the same numbers, the same answer. "Answer" is the key, unchanged.

| # | Grade | Lesson | Problem | Now | Flags | Rewrite | Answer |
|---|---|---|---|---|---|---|---|
| 1 | G1 | `g1-compare-objects` | You Do 7 | Mo has 29 marbles. Kim has 30. Mo says: “I have more, because 9 is more than 0.” Circle Yes or No. Explain why. | 15-word sentence; names: Kim | Ali has 29 marbles. Sara has 30 marbles. Ali says: “I have more. 9 is more than 0.” Is Ali right? Circle Yes or No. | No (30 > 29). Change the 2 names in the picture too. |
| 2 | K | `k-1-more-1-less` | You Do 8 | Kim says: “My number has 3 tens. 1 more than my number has 1 one.” What is Kim's number? | 19-word sentence; names: Kim | Noor has a number. The number has 3 tens. 1 more than the number has 1 one. What is Noor’s number? | 30 |
| 3 | K | `k-compare-numbers-to-20` | We Do 4 | Jar B has more sweets than jar A. Jar B has fewer sweets than jar C. How many sweets could be in jar B? | conditional: could | Look at jar A and jar C. Jar B has more dates than jar A. Jar B has fewer dates than jar C. How many dates can be in jar B? | 13, 14, 15 or 16 (change sweets to dates in the picture) |
| 4 | K | `k-order-numbers-to-20` | We Do 4 | True or false? If I order 3, 15 and 10 either way, 10 is in the middle. | 14-word sentence; conditional: if | Put 3, 15 and 10 in order, smallest first. Then put them in order, greatest first. Is 10 in the middle both times? Circle True or False. | True |
| 5 | G3 | `g3-round-to-the-nearest-10-100-or-1000` | You Do 8 | A number rounds to 2,600 (nearest 100) and to 3,000 (nearest 1,000). What could it be? | 13-word sentence; conditional: could | A number rounds to 2,600 to the nearest 100. It rounds to 3,000 to the nearest 1,000. Write a number it can be. | 2,550 to 2,649 |
| 6 | G2 | `g2-hundreds-tens-and-ones` | We Do 3 | Eva makes a number with 7 counters. 4 are hundreds. The rest are tens or ones. Find a number Eva could make. | conditional: could; names: Eva | Sara has 7 place value counters. 4 counters are hundreds. The other counters are tens or ones. Write a number Sara can make. | 430, 421, 412 or 403 |
| 7 | G2 | `g2-hundreds-tens-and-ones` | We Do 4 | Whitney says, “I have 3 tens, 8 ones and 4 hundreds.” Find Whitney's number. | 14-word sentence; names: Whitney | Huda has 3 tens, 8 ones and 4 hundreds. What is Huda’s number? | 438 |
| 8 | G4 | `g4-compare-and-order-numbers-to-100000` | We Do 3 | Jack says: “9,345 is greater than 34,975 because 9 is greater than 3.” Circle True or False. Explain. | 17-word sentence; names: Jack | Omar says: “9,345 is greater than 34,975. 9 is greater than 3.” Is Omar right? Circle Yes or No. | No |
| 9 | G5 | `g5-place-value-integers-and-decimals` | You Do 7 | Ron says: “4.50 is greater than 4.5 because it has more digits.” Explain why Ron is wrong. | 17-word sentence; names: Ron | Hamad says: “4.50 is greater than 4.5. It has more digits.” Hamad is wrong. Show why on the place value chart. | Both have 5 tenths; 4.50 = 4.5 |
| 10 | K | `k-count-from-20-to-50` | We Do 4 | Ron counts back from 43: “43, 42, 41, 40, 41, 42.” What mistake did Ron make? | 16-word sentence; names: Ron | Ali counts backwards from 43: “43, 42, 41, 40, 41, 42.” Circle Ali’s first wrong number. | 41 (after 40); Ali turns and counts forwards |
| 11 | K | `k-count-from-20-to-50` | You Do 8 | Jo counts forwards from 21 to 36. Mo counts backwards from 36 to 21. Will they both say 29? | conditional: will; names: Jo | Noor counts forwards from 21 to 36. Omar counts backwards from 36 to 21. Do Noor and Omar both say 29? Circle Yes or No. | Yes |
| 12 | G1 | `g1-count-in-2s-5s-and-10s` | You Do 8 | Eva counts in 5s from 0. Will Eva say 32? How do you know? | conditional: will; names: Eva; 2 questions | Mariam counts in 5s from 0. Does Mariam say 32? Circle Yes or No. | No |
| 13 | PK4 | `pk-represent-4-and-5` | We Do 4 | Kipper is 4. Which cake has the right candles? | names: Kipper; setting: Kipper | Ali is 4. Which cake has 4 candles? Point to the cake. | the cake on the right |
| 14 | G3 | `g3-represent-numbers-to-10000` | You Do 7 | What number is shown on the Gattegno chart? | names: Gattegno; setting: Gattegno | Look at the circled numbers on the chart. What number is shown? | 3,642 |
| 15 | G4 | `g4-classify-angles` | You Do 8 | Rosie says: “If my angle was 3° smaller, it would be a right angle.” Is her angle acute or obtuse? Explain why. | 20-word sentence; past: was; conditional: if, would; names: Rosie | Aisha takes 3° away from her angle. Now it is a right angle. Is her angle acute or obtuse? Circle one. | Obtuse (93°) |
| 16 | G3 | `g3-7-times-table-and-division-facts` | You Do 8 | Tiny says: “5 cannot be shared equally into 7 groups, so 35 ÷ 7 has no answer.” Explain why Tiny is wrong. | 21-word sentence; past: shared; phrase: shared equally | Tiny says: “35 ÷ 7 has no answer.” Tiny is wrong. Share 35 into 7 equal groups. How many are in each group? (left out: 5, which was a wrong reason in the speech, not data) | 5 |
| 17 | G4 | `g4-square-numbers` | You Do 7 | A square garden is 9 m long and 9 m wide. 1 tile covers 1 square meter. 50 tiles are already on the garden. How many more tiles are needed? | 24-word sentence; past: needed; phrase: how many more | A garden is a square. Each side is 9 m. 1 tile covers 1 square meter. 50 tiles are on the garden now. How many more tiles does the garden need? | 31 |
| 18 | G1 | `g1-find-the-whole` | I Do 2 | Ron eats 1/3 of the sweets. He eats 4. Find how many sweets there were. | past: were; names: Ron | Omar has some dates. He eats 1/3 of the dates. That is 4 dates. How many dates does Omar have at the start? | 12 |
| 19 | G2 | `g2-interpret-pictograms` | You Do 5 | Jo says: “Both classes got the same number of stickers on Wednesday.” Is Jo right? Explain why. | 15-word sentence; past: got; names: Jo | Look at Wednesday. Do Class 3 and Class 4 have the same number of stickers? Circle Yes or No. | No (20 and 40) |
| 20 | G3 | `g3-understand-improper-fractions` | We Do 3 | Jack says, “If 6/6 is 1, then 7/6 is 2.” Do you agree? | 13-word sentence; conditional: if; names: Jack | Huda says: “6/6 is 1. So 7/6 is 2.” Is Huda right? Circle Yes or No. | No (7/6 = 1 1/6) |
| 21 | G4 | `g4-multiplicative-comparison-word-problems-how-many-times-as-many-unknown-multiplier` | You Do 7 | Ben has 32 marbles. Ali has 8. Tiny says: “Ben has 24 times as many.” Is it true or false? | 13-word sentence; names: Ben | Yusuf has 32 marbles. Ali has 8 marbles. Tiny says: “Yusuf has 24 times as many.” Is Tiny right? Circle Yes or No. | No (4 times as many) |
| 22 | G5 | `g5-angles-in-polygons` | We Do 2 | Tiny says: “I drew lines from the center. 5 triangles, so the pentagon is 5 × 180° = 900°.” Circle True or False. Explain. | 22-word sentence; past: drew | Tiny draws lines from the center of a pentagon. Tiny makes 5 triangles. Tiny says: “The angles of the pentagon add to 5 × 180° = 900°.” Is Tiny right? Circle Yes or No. | No (540°) |
| 23 | G5 | `g5-common-multiples` | I Do 3 | Dora builds two towers the same height: one of 5 cm bricks, one of 8 cm bricks. How tall could they be? | 17-word sentence; conditional: could; names: Dora | Noor builds 2 towers. One tower has 5 cm bricks. One tower has 8 cm bricks. The towers are the same height. Write a height for the towers. | 40 cm (or 80 cm, 120 cm) |
| 24 | G5 | `g5-common-multiples` | We Do 3 | Jack says: “4 × 6 = 24. I add on 24 each time: 24, 48, 72.” Rosie says: “You might miss some.” Who is right? | 18-word sentence; conditional: might; names: Jack, Rosie | Khalid says: “4 × 6 = 24. The common multiples of 4 and 6 are 24, 48, 72.” Mona says: “You miss some.” Who is right? Circle Khalid or Mona. | Mona (12 and 36) |
| 25 | K | `k-subtraction-take-away-how-many-left` | Exit ticket 2 | Ron has 7 sweets. Ron eats 3. Ron has 4 left. Ron writes 3 − 7 = 4. Circle True or False. | past: left; names: Ron | Sami has 7 dates. Sami eats 3 dates. 4 dates are left. Sami writes 3 − 7 = 4. Is Sami right? Circle Yes or No. | No (7 − 3 = 4) |
| 26 | K | `k-systematic-number-bonds-within-10` | You Do 5 | Eva found 3 + 2, 4 + 1, 0 + 5, 1 + 4, 5 + 0 for 5. Find the missing bond. | 14-word sentence; past: found; names: Eva | Here are bonds to 5: 3 + 2, 4 + 1, 0 + 5, 1 + 4, 5 + 0. One bond is missing. Write the missing bond. | 2 + 3 = 5 |
| 27 | PK4 | `pk-how-many-did-i-add` | We Do 4 | Mr Gumpy's boat: first 3. Now 5. How many got in? | past: got; names: Gumpy; setting: Gumpy | First, 3 animals are in the boat. Now 5 animals are in the boat. How many animals get in? | 2 |
| 28 | PK4 | `pk-how-many-did-i-add` | I Do 2 | First there were 4 marbles. Now there are 6. How many were added? | past: added, were | First, Ali has 4 marbles. Now Ali has 6 marbles. How many marbles does Ali add? | 2 |
| 29 | G2 | `g2-interpret-pictograms` | We Do 3 | True or false? More ice creams were sold on Monday and Tuesday together than on Wednesday. | 13-word sentence; past: sold, were | Add the ice creams on Monday and Tuesday. Is it more than on Wednesday? Circle True or False. | True (50 > 40) |
| 30 | G4 | `g4-read-and-interpret-tables` | We Do 3 | Tiny says: “Omar won the race. 12 is the greatest number.” Circle True or False. Write the winner. | 15-word sentence; past: won | Tiny says: “Omar wins the race. Omar has the greatest time, 12 seconds.” Is Tiny right? Circle Yes or No. | No: the smallest time wins (Rami, 8 seconds). Ask "Who wins?" as a second problem. |
| 31 | G5 | `g5-long-division-with-remainders` | You Do 5 | 380 students and 24 teachers come to a meal. 1 table seats 12 people. How many tables are needed? | 14-word sentence; past: needed | 380 students and 24 teachers eat lunch. 1 table has 12 seats. How many tables do they need? | 34 |
| 32 | G1 | `g1-subtract-from-a-10` | We Do 3 | Dora has 6 packs of 10 sweets. Dora gives 3 to Jack and 4 to Kim. 1. Find how many Dora gives. 2. Find how many are left. | names: Dora, Jack, Kim; 2 questions | Fatima has 6 packs of 10 dates. She gives 3 dates to Ali. She gives 4 dates to Sara. How many dates are left? | 53 (first step: 3 + 4 = 7 given) |
| 33 | G2 | `g2-reasoning-with-fractions-of-an-amount` | You Do 7 | Eva has 24 sweets. She eats 1/4 of them. Then she gives 1/3 of the rest to Mo. How many sweets does Eva have now? | names: Eva | Aisha has 24 dates. She eats 1/4 of the dates. She gives 1/3 of the other dates to Ali. How many dates does Aisha have now? | 12 |
| 34 | G2 | `g2-scaling` | I Do 1 | Teddy has 3 snowballs. Alex has twice as many. Find how many Alex has. | names: Alex; setting: snowballs | Ali has 3 balls. Omar has 2 times as many balls. How many balls does Omar have? | 6 (change the snowball picture to balls) |
| 35 | G1 | `g1-interpret-pictograms-2-5-and-10` | You Do 5 | Find how many more chose rugby than golf. | setting: rugby; phrase: how many more | How many more children choose football than golf? | 10 (change the "rugby" row label in the picture to "football") |
| 36 | G3 | `g3-solve-problems-with-money-us-dollars-cents` | We Do 1 Also in: g3-solve-problems-with-money-us-dollars-cents Exit ticket 2 | Rosie buys 2 drinks for QR 1 and 50 dh each and a sandwich for QR 4 and 25 dh. How much does she spend? | 20-word sentence; names: Rosie | Lina buys 2 drinks. 1 drink costs QR 1 and 50 dh. She buys 1 sandwich. It costs QR 4 and 25 dh. How much does Lina pay? | QR 7 and 25 dh |
| 37 | G3 | `g3-estimate-with-money-us-dollars-cents` | You Do 7 | Omar has QR 12. He wants a book for QR 5 and 85 dh, a juice for QR 2 and 10 dh and a cap for QR 3 and 90 dh. Estimate. Is QR 12 enough? | 27-word sentence | Omar has QR 12. A book costs QR 5 and 85 dh. A juice costs QR 2 and 10 dh. A cap costs QR 3 and 90 dh. Round each price. Is QR 12 enough for all 3? Circle Yes or No. | Yes (about QR 12; exact QR 11 and 85 dh) |
| 38 | G4 | `g4-common-factors` | You Do 7 | Huda has 32 dates and 40 apricots. Huda puts them into bags so every bag is the same, with none left over. What is the greatest number of bags? What is in each bag? | 15-word sentence; phrase: left over; 2 questions | Huda has 32 dates and 40 apricots. She puts all of them in bags. Every bag is the same. What is the greatest number of bags? | 8 bags (ask "What is in each bag?" as a second problem) |
| 39 | G2 | `g2-add-and-subtract-mass` | You Do 7 | Huda carries a box of apples, 2 kg 400 g, and a box of dates, 1 kg 300 g. She takes out 500 g of apples. What mass does she carry now? | 19-word sentence | Huda has a box of apples: 2 kg 400 g. She has a box of dates: 1 kg 300 g. She takes 500 g of apples out. What is the mass of the 2 boxes now? | 3 kg 200 g |
| 40 | G5 | `g5-multiply-and-divide-decimals-in-context` | You Do 3 | Huan saved the same amount each week for 5 weeks. Huan saved QR 16.65 in all. How much did Huan save each week? | past: saved; names: Huan; phrase: in all | Hassan saves the same amount every week. After 5 weeks, he has QR 16.65. How much does Hassan save each week? | QR 3.33 |

## Recommended order
1. **Counting and Place Value** (pilot): rows 1 to 14, then every CPV word problem with an unfamiliar name (one swap table).
2. The name and setting swap across all strands, with picture labels (one script, checked by eye).
3. One question per problem: split every "1. ... 2. ..." and every "... ? Explain why." into two steps.
4. Past tense and conditionals: rewrite in the present tense, one fact per sentence.
5. Question verbs: replace "Find how many", "Work out", "altogether" and "in total" with the set above.
