# compare-small: the problems (L6 type 11 of the 19 Dec phase, other account)

166 problems (K 151, G1 9, G2 1, G3 4, G4 1; quick 82, line 60, full 17, pill 7). Kinds: pick 71, sym 31, groups 29, order 16, words 8, story 8, gtl 2, tf 1. Fable design check fixes 19 Dec (see the end of this file and STATUS.md): 3 order cards added (k-order-numbers-to-20 ido-0, wedo-1, youdo-6). Built 19 Dec by the L6 builder (other account) from branch head 9a1f12cbd. Catalog estimate 213: it also counted compares that other live types already hold, compares inside sums (8 + 5 ○ 9), money, measures, fractions, place value words (1 ten and 3 ones), reasoning cards and the items left out below. Full dump of all 19,798 problems against /tmp/base: only untyped problems became compare-small; no other problem changed type or steps.

## Rules
- Size rule (design check, 19 Dec): to 10 = towers, rows or one ten frame, dots for See it. Any number over 10 = a ten and ones for Make it (ten rods and loose cubes, or ten frames when the card says ten frame) and a number line for See it. Never one tall stack and never a dot row past 10.
- The card's tool, in this order: ten frames; a floor line or track ("floor number line", "floor line", "on a track": "Put a counter on 13 and on 19 on a number track from 10 to 20." / "Start at 10. Walk along. Which counter comes last?", first for smaller; order: "Read the counters in order."); counters on the pictures ("Put a counter on each" or "Pair a": "Put a counter on each car. Make 2 rows, lined up from the left." / "Match each counter with a counter in the other row. Look for counters left over."); rows; towers (the fallback). Rods also whenever the card builds rods and a number is 10 or more (G1: "Build 10: 1 ten rod. Build 7: 7 cubes." / "Count the ten rods first: 1 and 0. Which has more?"; same tens: "Line up the ten rods. Compare the cubes: 5 and 5.").
- Make it follows the card's own Make it words: cube towers side by side (default; "Build a tower of 4 cubes and a tower of 7 cubes.", then "Stand them side by side. Match the cubes 1 to 1. Look for cubes left over." with a dashed match line and the extra cubes ringed in gold); rows of cubes lined up from the left when the card says row ("Make a row of 5 cubes for Ali. Make a row of 7 for Sara under it, lined up from the left."); ten frames when the card says ten frame (to 10: "Put 8 counters on one ten frame and 6 on another." / "Match the counters row by row. Look for counters left over."; past 10: "Build 15 and 13 on ten frames. A full frame is 1 ten." then "Count the full frames first: 1 and 2. Which has more?" or "The full tens are the same. Compare the ones: 5 and 3.", the frames ringed). Past 10 the towers and rows become ten rods and loose cubes (size rule). 0: "Build a tower of 3 cubes. 0 is no cubes." / "0 has no cubes to match."; ten frames: "The other frame is empty. Look for counters left over."; dots: "0 has no dots to match. Ring the dots with no partner."; 3 numbers: "Build towers of 6 and 5 cubes. 0 is no cubes."
- See it: two rows of dots lined up ("Draw 4 dots in one row. Draw 7 under them, lined up." / "Draw a line from each dot to a partner. Ring any dot with no partner."), or a number line when the card or the problem uses a line or a track (also "a 0 to 20 line", "track 1 to 12") and for any number over 10 ("Draw a number line from 10 to 20. Ring 13 and 19." / "The number further along is greater. Which one is further along?"; the given numbers ringed in their colors). The line is 0 to 10, 10 to 20, or cut to the fives round the numbers (9, 12, 15: 5 to 15; 0, 15, 19: 0 to 20); past 10 ticks only the fives and the ringed numbers are labeled, each ring as big as the room to the next ring allows. A pair the same gets one gold ring: "Draw a number line from 10 to 20. Ring 15." / "Is one number further along, or are they at the same place?" Ten frames on the card's See it past 10 (k-compare-numbers-to-20 wedo-2, 20 and 20): "Draw ten frames for 20 and 20, like the build." / "Compare the full frames first. Then compare the ones." Number words first, one a sentence: "Five is 5. Two is 2." A 1 is "Draw 4 under it".
- 3 or 4 numbers (order, greatest, smallest): towers, rows or ten frames of all the numbers ("They all have 1 full ten. Compare the ones: 6, 8 and 7." / "Count the full frames first. More full frames is greater. Then compare the ones."), then a row of dots for each number or a number line, then "The longest row is the greatest. The shortest row is the smallest." The order is never drawn.
- Name tags over ten frames (1 or 2 frames each, k-order-numbers-to-20 ido-0): each counter goes to the name above it; "Build each number on ten frames, like the card. A full frame is 1 ten." / "Count the full frames first. More full frames is greater. Then compare the ones." (every full frame ringed, both for 20) / "Write the number under each build. Find them on a number line from 5 to 20." (line, no rings) / "The further along the line, the greater the number." Number word cards (nineteen, zero, fifteen) are read from the card's picture.
- Groups on the card's own picture (towers, rows of counters, sets in boxes or on plates, hoops, ten frames under names) are counted from the picture, never from the key, and the counts are never said: "Make a row of cubes for each box: 1 cube for each ball." / "Line up the rows from the left. Match the cubes 1 to 1. Look for cubes left over." / "Draw a dot for each ball: one row for each box, lined up." Rows are labeled with the card's letters or names (A, B; Khalid, Yousef; cars, bears). The thing counted is the card's noun, else "picture" ("1 cube for each picture"), "counter" when the box holds only plain circles. Smallest of 3 towers: "Compare how tall they are. The shortest tower has the fewest." Counts past 10 (names over 2 ten frames): "Write the number under each name. Find both on a number line from 10 to 20." (line, no rings) / "The number further along is greater."
- Quick (Warm-up, Check): See it only, one step ("Draw 3 dots and 8 dots in 2 rows, lined up. Ring any dot with no partner." or "Ring 6 and 9 on a number line from 0 to 10. Which one is further along?"; smaller: "The smaller number comes first."; smaller with dots: "Draw 9 dots and 4 dots in 2 rows, lined up. Which row runs out first?", match lines and no gold ring; same for "the row with fewer"). Towers on the card: "Match the cubes 1 to 1. Ring the cubes with no partner."; 3 towers: "Stand the towers on one floor. The shortest tower has the fewest cubes."
- Last step (the only one starting with So) says the task, never the answer: "So write <, > or =. The open side faces the greater number. The same? Write =." / "So write the sign." / "So circle the words that fit." / "So circle the word." / "So circle the greater number." / "So write the numbers from smallest to greatest." / "So circle the box with more balls." / "So circle the name of the greater number." / "So read the sign. Is it true? Circle True or False." / "So say greater than or less than."
- Claimed only when every number is a whole number from 0 to 20 (digits or number words), 2 to 4 numbers, with nothing else to work out.

## Left out (declined) and why
- Sums or differences to compare (3 + 6 ○ 7 + 1, 20 − 5 ○ 20 − 6), place value words (1 ten and 3 ones, 9 tens or 9 ones), money (dirhams, notes, coins), measures, time, fractions, negatives, angles, shapes (sides, vertices), data (pictograms, tallies, block diagrams, "most popular"): other types, or types 1-10.
- g3-comparison-sum-and-difference wedo-1 and youdo-4 ("Compare Team A and Team C. Circle. 6 ○ 13"): the numbers come from a pictogram (pictogram-tally, types 1-10).
- Reasoning and open cards: says / right? / agree / why, "Write a number that makes it true", "a number between", "could", "Draw towers to show", "Draw fewer counters", "Circle all the boxes with fewer than 5", "How many more / fewer", "Circle the sign for less than".
- k-order-numbers-to-20 wedo-0 (the text carries a hint that gives part of the answer: "7 has no ten. 7 is the smallest."), ido-1 (two orders on one card), youdo-4 (count the tiles: the numbers are part of the answer); k-recognise-numbers-as-words youdo-9; k-fewer-more-same youdo-2 (no numbers or picture groups read).
- Compares past 20 (compare-multi-digit) and problems other live types already hold.

## Card faults found (lesson data, not fixed)
- Card Make it / See it lines often say the answer ("Say: 4 is less than 7.", "B has 3 extra: B has more.", "Ring the smallest number: 2."); the template steps do not.
- k-less-than-greater-than-equal-to wedo-0 text carries the answer as a hint ("4 is taller. 4 is more."), k-compare-numbers wedo-0 ("6 is less than 9.") and exit-1 ("5 is greater than 2. Write the sign."): card wording, kept; the template steps do not repeat it.
- k-less-than-greater-than-equal-to ido-2 card: "Build a tower of 1 cubes", "Draw 1 dots" (plural).
- k-heavier-and-lighter pre-1 key is "red" (a color, the row of 5).

## Doubtful (for Tim or Fable)
- Many K warm-ups in unrelated lessons ("Compare: Circle the bigger number. 3 8") are claimed; their See it follows each card (dots or number line), so two warm-ups that look alike can get different pictures.
- 0 to 20 number lines were tight: fixed 19 Dec (cut to the fives, fives-only labels, rings sized to the room). A full 0 to 20 line still happens when 0 is one of the numbers (k-order-numbers-to-20 wedo-1); its rings are smaller where two given numbers sit close.
- The cut line can differ from the card's own range ("Draw a 0 to 20 line" becomes "from 5 to 20"); the words and the picture always agree.
- Picture labels and the next step: towers, rods, lines and tracks now keep 16 px of empty space at the bottom.
- Groups from pictures: every count was checked against the key (29 problems; keys that give a letter, name or color were checked by eye against the counts).
- 7 Exit tickets have no answer key; their steps were read by hand.
- Browser tests were not run (no Chromium here). jsdom (dump.js) and resvg (render.js) only.

## Checks
dump.js per grade (K-G5) from the worktree, diffed against /tmp/base (19,798 problems: 163 untyped became compare-small, 0 other changes); a script read every claimed problem's numbers and kind against its key (sign, pick, order, groups; 0 mismatches); So only last; no em dashes, no swap/regroup/trade/borrow/carry, no he/she, US spelling, no undefined or NaN; 359 pictures draw. node --check. Mockups: /mnt/project-files/l6-11-20/mockups/compare-small/ (27 PNGs, K-G4, every kind).

| lesson | slide | part | mode | kind | problem |
|---|---|---|---|---|---|
| k-1-more | 2 | Warm-up 3 | quick | pick | CompareCircle the bigger number. 38 |
| k-1-more-1-less | 2 | Warm-up 3 | quick | pick | CompareCircle the greater number. 69 |
| k-1-more-and-1-less | 2 | Warm-up 3 | quick | pick | CompareCircle the bigger number. 1217 |
| k-add-and-subtract-within-5-written-vertically-column-form | 2 | Warm-up 2 | quick | pick | CompareCircle the bigger number. 47 |
| k-add-or-subtract-1-or-2 | 2 | Warm-up 3 | quick | pick | CompareCircle the biggest number. 693 |
| k-add-or-subtract-1-or-2 | 5 | Check 7 | quick | groups | Circle the row with fewer counters. |
| k-addition-add-more | 2 | Warm-up 3 | quick | pick | CompareCircle the greater number. 74 |
| k-addition-add-together | 2 | Warm-up 3 | quick | pick | CompareCircle the bigger number. 1218 |
| k-compare-capacity | 5 | Check 7 | quick | pick | 5 or 3: which is greater? |
| k-compare-lengths-and-heights | 2 | Warm-up 3 | quick | pick | CompareWhich is greater? Circle. 85 |
| k-compare-mass | 5 | Check 6 | quick | pick | Which is bigger? Circle. 58 |
| k-compare-numbers | 5 | Check 6 | quick | groups | Which tower has more cubes? Circle. |
| k-compare-numbers | 8 | I Do 1 | full | sym | Count the cubes. Write <, > or =. 4 7 |
| k-compare-numbers | 9 | I Do 2 | full | sym | Compare five and two. Count the cubes. Write <, > or =. 5 2 |
| k-compare-numbers | 10 | I Do 3 | full | sym | Count the cubes. Write <, > or =. 3 3 |
| k-compare-numbers | 11 | We Do 1 | full | sym | Count the cubes. Write <, > or =. 6 is less than 9. 6 9 |
| k-compare-numbers | 12 | We Do 2 | line | sym | Count. Write <, > or =. 8 6 |
| k-compare-numbers | 14 | We Do 4 | line | sym | Count the cars. Write <, > or =. 3 5 |
| k-compare-numbers | 16 | You Do 1 ★ | line | sym | ★ Count. Write <, > or =. 5 9 |
| k-compare-numbers | 17 | You Do 2 ★ | line | sym | ★ Count. Write <, > or =. 8 3 |
| k-compare-numbers | 18 | You Do 3 ★ | line | sym | ★ Count. Write <, > or =. 2 6 |
| k-compare-numbers | 20 | Exit 1 | pill | sym | Write <, > or =. 3 8 7 7 |
| k-compare-numbers | 22 | Extra Practice 2 ★ | line | words | ★ Circle the words that fit. 4 is greater than less than 5. |
| k-compare-numbers | 23 | Extra Practice 3 ★ | line | sym | ★ Count. Write <, > or =. 7 7 |
| k-compare-numbers | 24 | Extra Practice 4 ★★ | line | sym | ★★ Count. Write <, > or =. 6 0 |
| k-compare-numbers | 25 | Extra Practice 5 ★★ | line | sym | ★★ Write <, > or =. 1 2 9 4 |
| k-compare-numbers | 26 | Extra Practice 6 ★★ | line | words | ★★ Circle the words that fit. 7 is equal to greater than seven. |
| k-compare-numbers-to-20 | 5 | Check 6 | quick | groups | Which tower has more cubes? Circle. |
| k-compare-numbers-to-20 | 5 | Check 7 | quick | pick | Which is bigger? Circle. 69 |
| k-compare-numbers-to-20 | 8 | I Do 1 | full | groups | Who made the greater number? Circle the name. Omar Hamad |
| k-compare-numbers-to-20 | 9 | I Do 2 | full | sym | Circle 13 and 19 on the line. Write <, > or =. 13 19 |
| k-compare-numbers-to-20 | 10 | We Do 1 | full | story | Who made the greater number? Circle the name. Aisha: 15. Khalid: 20. Aisha Khalid |
| k-compare-numbers-to-20 | 11 | We Do 2 | line | words | Circle the words that fit. 18 is greater than less than 10. |
| k-compare-numbers-to-20 | 12 | We Do 3 | line | words | Circle the words that fit. Twenty is equal to greater than 20. |
| k-compare-numbers-to-20 | 13 | We Do 4 | line | sym | Write < or >. 19 20 |
| k-compare-numbers-to-20 | 15 | You Do 1 ★ | line | groups | ★ Who made the greater number? Circle the name. Ali Noor |
| k-compare-numbers-to-20 | 16 | You Do 2 ★ | line | groups | ★ Who made the greater number? Circle the name. Mona Rami |
| k-compare-numbers-to-20 | 17 | You Do 3 ★ | line | groups | ★ Who made the greater number? Circle the name. Salma Yousef |
| k-compare-numbers-to-20 | 19 | Exit 1 | pill | sym | Write < or >. 15 13 |
| k-compare-numbers-to-20 | 19 | Exit 2 | pill | words | Circle the words that fit. 12 is greater than less than 15. |
| k-compare-numbers-to-20 | 20 | Extra Practice 1 ★ | line | pick | ★ Circle the greater number. Use the number line. 1219 |
| k-compare-numbers-to-20 | 21 | Extra Practice 2 ★ | line | pick | ★ Circle the smaller number. 168 |
| k-compare-numbers-to-20 | 23 | Extra Practice 4 ★★ | line | sym | ★★ Write < or >. 9 11 |
| k-compare-numbers-to-20 | 24 | Extra Practice 5 ★★ | line | pick | ★★ Circle the greatest number. fifteen9twenty10 |
| k-compare-numbers-with-the-same-number-of-tens | 5 | Check 6 | quick | pick | Which is greater? Circle. 36 |
| k-compare-volume | 5 | Check 7 | quick | pick | Which is bigger? Circle. 47 |
| k-compose-shapes-from-smaller-shapes | 2 | Warm-up 2 | quick | pick | CompareCircle the smaller number. 1914 |
| k-count-from-20-to-50 | 2 | Warm-up 3 | quick | groups | Compare groupsCircle the row with fewer counters. |
| k-count-from-50-to-100 | 2 | Warm-up 3 | quick | pick | CompareCircle the bigger number. 1419 |
| k-count-in-10s | 2 | Warm-up 4 | quick | groups | CompareWhich group has more apples? Circle. |
| k-count-in-5s | 2 | Warm-up 3 | quick | pick | CompareCircle the greater number. 1713 |
| k-count-in-coins | 2 | Warm-up 4 | quick | pick | Compare numbers4 or 7: which is greater? |
| k-count-on-from-any-number | 2 | Warm-up 3 | quick | pick | CompareCircle the smaller number. 94 |
| k-count-within-20 | 2 | Warm-up 2 | quick | pick | CompareCircle the bigger number. 37 |
| k-doubles | 2 | Warm-up 3 | quick | pick | CompareCircle the smaller number. 96 |
| k-fact-families-addition-facts | 2 | Warm-up 2 | quick | groups | CompareCircle the row with more. |
| k-fact-families-addition-facts | 2 | Warm-up 3 | quick | pick | CompareCircle the bigger number. 1712 |
| k-fewer-more-same | 5 | Check 7 | quick | pick | Which is bigger? Circle. 25 |
| k-fewer-more-same | 8 | I Do 1 | full | story | Ali has 5 cubes. Sara has 7 cubes. Circle the word. Ali has ... fewermore |
| k-fewer-more-same | 9 | I Do 2 | full | story | Omar has 4 cubes. Huda has 4 cubes. Circle the word. fewermoresame |
| k-fewer-more-same | 11 | We Do 1 | full | story | Noor has 6 cubes. Rami has 4 cubes. Circle the word. Noor has more. Rami has ... fewermore |
| k-fewer-more-same | 12 | We Do 2 | line | groups | Circle the box with more balls. |
| k-fewer-more-same | 13 | Extra Practice 1 | line | story | Noor has 3 stars. Rami has 3 stars. Circle the word. fewermoresame |
| k-fewer-more-same | 15 | Extra Practice 10 | line | groups | Who has fewer candies? Circle the name. KhalidYousef |
| k-fewer-more-same | 16 | You Do 1 ★ | line | story | ★ Ali has 6 cubes. Sara has 3 cubes. Circle the word. Sara has ... fewermore |
| k-fewer-more-same | 17 | You Do 2 ★ | line | story | ★ Mona has 4 cubes. Khalid has 7 cubes. Circle the word. Mona has ... fewermore |
| k-fewer-more-same | 19 | Exit 1 | pill | groups | Circle the box with fewer balls. |
| k-fewer-more-same | 22 | Extra Practice 3 ★ | line | groups | ★ Circle the box with more stars. |
| k-fewer-more-same | 23 | Extra Practice 4 ★★ | line | groups | ★★ Circle the box with fewer apples. |
| k-fewer-more-same | 28 | Extra Practice 9 | line | story | Ali has 5 cubes. Sara has 5 cubes. Circle the word. fewermoresame |
| k-find-a-half-of-a-quantity | 2 | Warm-up 3 | quick | pick | CompareCircle the smaller number. 1316 |
| k-find-a-half-of-an-object-or-a-shape | 2 | Warm-up 4 | quick | pick | CompareCircle the bigger number. 69 |
| k-find-a-quarter-of-a-quantity | 2 | Warm-up 2 | quick | pick | CompareCircle the smaller number. 128 |
| k-find-a-quarter-of-an-object-or-a-shape | 2 | Warm-up 3 | quick | pick | CompareCircle the bigger number. 1215 |
| k-find-and-make-number-bonds-to-20 | 2 | Warm-up 3 | quick | pick | CompareCircle the greater number. 1713 |
| k-groups-of-tens-and-ones | 2 | Warm-up 3 | quick | pick | CompareCircle the bigger number. 74 |
| k-heavier-and-lighter | 5 | Check 6 | quick | groups | Which row has more? Circle. |
| k-introduce-parts-and-wholes | 2 | Warm-up 3 | quick | pick | CompareCircle the greater number. 69 |
| k-less-than-greater-than-equal-to | 5 | Check 5 | quick | groups | Which tower has more cubes? Circle. |
| k-less-than-greater-than-equal-to | 5 | Check 7 | quick | pick | Which is smaller? Circle. 47 |
| k-less-than-greater-than-equal-to | 8 | I Do 1 | full | words | Count. Circle the words. 2 is less than greater than 3. |
| k-less-than-greater-than-equal-to | 9 | I Do 2 | full | sym | Count. Write <, > or =. 4 4 |
| k-less-than-greater-than-equal-to | 11 | We Do 1 | full | words | Count. Circle the words. 4 is taller. 4 is more. 4 is less than greater than 2. |
| k-less-than-greater-than-equal-to | 12 | We Do 2 | line | sym | Count. Write <, > or =. 7 9 |
| k-less-than-greater-than-equal-to | 15 | You Do 1 ★ | line | sym | ★ Count. Write <, > or =. 5 3 |
| k-less-than-greater-than-equal-to | 16 | You Do 2 ★ | line | sym | ★ Count. Write <, > or =. 6 6 |
| k-less-than-greater-than-equal-to | 18 | Exit 1 | pill | sym | Write <, > or =. 4 4 3 7 |
| k-less-than-greater-than-equal-to | 19 | Extra Practice 1 ★ | line | sym | ★ Count. Write <, > or =. 2 4 |
| k-less-than-greater-than-equal-to | 20 | Extra Practice 2 ★ | line | words | ★ Circle the words. 1 is less than greater than equal to 4. |
| k-less-than-greater-than-equal-to | 21 | Extra Practice 3 ★★ | line | sym | ★★ Write <, > or =. five 5 8 2 |
| k-less-than-greater-than-equal-to | 22 | Extra Practice 4 ★★ | line | sym | ★★ Write <, > or =. 0 3 9 10 |
| k-less-than-greater-than-equal-to | 23 | Extra Practice 5 ★★ | line | tf | ★★ Asma says: “7 > 4.” Circle True or False. True False |
| k-less-than-greater-than-equal-to | 26 | Extra Practice 8 | line | sym | 5 is greater than 2. Write the sign. 5 2 |
| k-make-arrays | 2 | Warm-up 3 | quick | pick | CompareCircle the bigger number. 1915 |
| k-make-doubles | 2 | Warm-up 3 | quick | pick | CompareCircle the greater number. 1419 |
| k-make-equal-groups-grouping | 2 | Warm-up 3 | quick | pick | CompareCircle the smaller number. 1411 |
| k-make-equal-groups-sharing | 2 | Warm-up 3 | quick | pick | CompareCircle the greater number. 1518 |
| k-number-bonds-to-10 | 2 | Warm-up 2 | quick | pick | CompareCircle the greater number. 1217 |
| k-number-bonds-within-10 | 2 | Warm-up 4 | quick | pick | CompareCircle the greater number. 47 |
| k-order-numbers-to-20 | 5 | Check 5 | quick | pick | Circle the greater number. 1416 |
| k-order-numbers-to-20 | 5 | Check 7 | quick | groups | Which tower has the fewest cubes? Circle. |
| k-order-numbers-to-20 | 8 | I Do 1 | full | order | Write the numbers in order. Start with the smallest. |
| k-order-numbers-to-20 | 11 | We Do 2 | line | order | Write the numbers in order. Start with the smallest. |
| k-order-numbers-to-20 | 15 | You Do 1 ★ | line | order | ★ Write the numbers in order. Start with the smallest. |
| k-order-numbers-to-20 | 16 | You Do 2 ★ | line | order | ★ Write the numbers in order. Start with the smallest. |
| k-order-numbers-to-20 | 17 | You Do 3 ★ | line | order | ★ Write the numbers in order. Start with the smallest. |
| k-order-numbers-to-20 | 19 | Exit 1 | pill | order | Write in order, smallest first: 16, 18, 17. |
| k-order-numbers-to-20 | 20 | Extra Practice 1 ★ | line | pick | ★ Circle the greatest number. 12715 |
| k-order-numbers-to-20 | 22 | Extra Practice 3 ★★ | line | order | ★★ Write the numbers in order. Start with the greatest. |
| k-order-numbers-to-20 | 23 | Extra Practice 4 ★★ | line | order | ★★ Write the numbers in order. Start with the smallest. |
| k-order-numbers-to-20 | 26 | Extra Practice 7 | line | order | Write in order, greatest first: 9, 20, 19. |
| k-order-objects-and-numbers | 2 | Warm-up 2 | quick | pick | CompareWhich is greater? Circle. 47 |
| k-order-objects-and-numbers | 5 | Check 5 | quick | pick | Which is greater? Circle. 46 |
| k-order-objects-and-numbers | 8 | I Do 1 | full | groups | Count each group. Circle the greatest group. |
| k-order-objects-and-numbers | 9 | I Do 2 | full | order | Order the cube trains from greatest to smallest. , , |
| k-order-objects-and-numbers | 10 | We Do 1 | full | groups | Count each group. Circle the greatest group. A has 3. B has 6. |
| k-order-objects-and-numbers | 11 | We Do 2 | line | groups | Count each group. Circle the smallest group. |
| k-order-objects-and-numbers | 12 | We Do 3 | line | order | Order from smallest to greatest. , , |
| k-order-objects-and-numbers | 14 | You Do 1 ★ | line | groups | ★ Count each group. Circle the greatest group. |
| k-order-objects-and-numbers | 15 | You Do 2 ★ | line | groups | ★ Count each group. Circle the greatest group. |
| k-order-objects-and-numbers | 16 | You Do 3 ★ | line | groups | ★ Count each group. Circle the greatest group. |
| k-order-objects-and-numbers | 18 | Exit 1 | pill | order | Order from smallest to greatest. , , |
| k-order-objects-and-numbers | 19 | Extra Practice 1 ★ | line | order | ★ Order the cube trains from smallest to greatest. , , |
| k-order-objects-and-numbers | 20 | Extra Practice 2 ★ | line | pick | ★ Circle the greatest number. 835 |
| k-order-objects-and-numbers | 21 | Extra Practice 3 ★★ | line | order | ★★ Order from smallest to greatest. , , |
| k-order-objects-and-numbers | 22 | Extra Practice 4 ★★ | line | order | ★★ Order from greatest to smallest. , , |
| k-order-objects-and-numbers | 25 | Extra Practice 7 | line | pick | Circle the smallest number. 749 |
| k-recognise-a-quarter-of-a-quantity | 2 | Warm-up 3 | quick | pick | CompareCircle the smaller number. 1914 |
| k-recognise-a-quarter-of-an-object-or-a-shape | 2 | Warm-up 3 | quick | pick | CompareCircle the smaller number. 1612 |
| k-recognise-and-name-2d-shapes | 2 | Warm-up 3 | quick | pick | CompareCircle the bigger number. 68 |
| k-recognise-coins | 5 | Check 7 | quick | pick | Which is more? Circle. 101 |
| k-recognise-equal-groups | 5 | Check 6 | quick | groups | Which plate has more? Circle. |
| k-recognise-notes-us-dollars-cents | 5 | Check 5 | quick | pick | Circle the greater number: 5 or 10. |
| k-recognise-numbers-as-words | 2 | Warm-up 4 | quick | pick | CompareCircle the bigger number. 106 |
| k-related-facts | 2 | Warm-up 3 | quick | pick | CompareCircle the smaller number. 1712 |
| k-sort-3d-shapes | 2 | Warm-up 3 | quick | pick | CompareCircle the bigger number. 79 |
| k-sort-into-categories-count-each-group-and-find-the-total | 2 | Warm-up 2 | quick | pick | CompareCircle the bigger number. 1218 |
| k-sort-into-categories-count-each-group-and-find-the-total | 12 | We Do 3 | line | groups | Count each group. Circle the group with fewer. carsbears |
| k-sort-into-categories-count-each-group-and-find-the-total | 21 | Extra Practice 2 ★★ | line | groups | ★★ Count each group. Circle the group with more. balloonsbananas |
| k-sort-objects | 2 | Warm-up 3 | quick | groups | CompareCircle the group with more apples. |
| k-subtraction-find-a-part | 2 | Warm-up 3 | quick | pick | CompareCircle the smaller number. 1411 |
| k-subtraction-finding-the-difference | 2 | Warm-up 3 | quick | pick | CompareCircle the smaller number. 1712 |
| k-subtraction-finding-the-difference | 5 | Check 6 | quick | groups | Which row has more? Circle. |
| k-subtraction-take-away-cross-out-how-many-left | 2 | Warm-up 3 | quick | pick | CompareCircle the biggest number. 13208 |
| k-subtraction-take-away-how-many-left | 2 | Warm-up 2 | quick | pick | CompareCircle the smaller number. 1613 |
| k-systematic-number-bonds-within-10 | 2 | Warm-up 3 | quick | pick | CompareCircle the smaller number. 85 |
| k-tell-the-time-to-the-half-hour | 2 | Warm-up 3 | quick | pick | CompareCircle the bigger number. 94 |
| k-the-number-line | 28 | Extra Practice 11 ★★ | line | pick | ★★ Which number is the greatest? Circle it. 496 |
| k-the-number-line-to-100 | 2 | Warm-up 2 | quick | pick | CompareCircle the bigger number. 1812 |
| k-understand-10 | 2 | Warm-up 2 | quick | pick | CompareCircle the greater number. 69 |
| k-use-a-number-line-to-20 | 2 | Warm-up 3 | quick | pick | CompareCircle the greater number. 85 |
| g1-compare-mass | 5 | Check 5 | quick | pick | Circle the bigger number: 7 or 4. |
| g1-compare-numbers | 5 | Check 7 | quick | pick | 14 and 20. Circle the greater number. |
| g1-compare-objects | 16 | You Do 1 ★ | line | sym | ★ Write <, > or =. 10 7 |
| g1-compare-objects | 18 | You Do 3 ★ | line | sym | ★ Write <, > or =. 15 15 |
| g1-compare-volume-and-capacity | 5 | Check 7 | quick | gtl | 7 4: greater than or less than? |
| g1-interpret-pictograms-1-1 | 5 | Check 6 | quick | pick | Which is bigger? Circle. 96 |
| g1-numbers-to-20 | 2 | Warm-up 4 | quick | pick | Compare numbersWhich is greater? Circle. 69 |
| g1-order-lengths-and-heights | 5 | Check 7 | quick | pick | Circle the greatest number: 8, 5, 7 |
| g1-tables | 5 | Check 7 | quick | pick | Which is bigger? Circle. 168 |
| g2-compare-angles | 5 | Check 6 | quick | sym | Write <, > or =. 8 5 |
| g3-compare-and-order-mixed-numbers | 5 | Check 6 | quick | sym | Write < or >: 7 ○ 4 |
| g3-compare-areas | 5 | Check 7 | quick | order | Order 15, 9 and 12. Start with the smallest. |
| g3-comparison-sum-and-difference | 5 | Check 7 | quick | gtl | 13 6: greater than, less than or equal to? |
| g3-what-is-area | 5 | Check 6 | quick | sym | 15 12. Write <, > or =. |
| g4-count-through-zero-in-1s | 5 | Check 6 | quick | pick | Circle the smaller number. 62 |

## Design check fixes (Fable report /tmp/review-compare-small/REPORT.md, 19 Dec)
All 16 faults fixed in the compare-small block only: 1 equal pair on a line (one gold ring, a neutral question); 2 "a 0 to 20 line" now read as a line; 3 no dot rows past 10 (line, or the card's ten frames); 4 track tool for floor lines and tracks; 5 ten rods and loose cubes past 10 and whenever the card builds rods; 6 smallest of 3 towers; 7 zero steps; 8 every full frame ringed; 9 plurals ("1 dot", "under it"); 10 number words one a sentence with a capital; 11 line cut to the fives, fewer labels, rings sized to the room; 12 counters on the pictures; 13 16 px room under towers, rods, lines and tracks; 14 smaller with dots: "Which row runs out first?" with no gold ring; 15 "picture" or "counter" in place of "thing"; 16 k-order-numbers-to-20 ido-0, wedo-1, youdo-6 claimed (163 to 166). Dump of all 19,798 against /tmp/m2: 54 compare-small problems changed (51 steps, 3 untyped to compare-small), 0 other changes. Mockups: fix-*.png (30) in /mnt/project-files/l6-11-20/mockups/compare-small/.

