# place-value-3-4-digit: the problems (L6 type 21)

272 problems in 87 lessons (G1 1, G2 123, G3 113, G4 32, G5 3), after the Fable design check fixes (18 Dec: 258 built, 14 claimed in the fixes). Kinds: pic 48, compose 45, part 43, value 30, units 33, flex 22, fromExp 17, digit 13, draw 8, w2n 4, units13 4, has 3, n2w 2. Built 18 Dec by the L6 builder on top of compare-multi-digit (fb954c9aa1). 169 of them are in the 13 place value lessons (g2-hundreds ... g4-numbers-to-10000); the other 89 are Warm-ups, Checks and a few lesson problems in other lessons. Catalog estimate 331: it also counted the items left out below and problems other live types already hold (tens-ones, add-sub-one-place, quick-fact, count-money, powers-of-10). No problem changed type and no other type's steps changed (each grade dumped on its own and diffed against /tmp/golive/all-after.json, all 19,798 problems: the only changes are None to compare-multi-digit 237 and None to place-value-3-4-digit 258). No times-table-array problem is claimed.

## Rules
- Make it (line and full): base ten blocks (hundred flats, ten rods, cubes) for K-G3 numbers under 1,000; place value counters (1, 10, 100, 1,000) for G4-G5 and any number of 1,000 or more, on a Th H T O place value chart. When the card shows thousand cubes, the steps name them.
- See it: a place value chart with the digits, a 0 in an empty column ("The 0 holds the place.", gold), then the expanded form (300 + 40 + 2) or a part-whole model when the card has one.
- Kinds:
  - compose: "3 hundreds, 4 tens and 2 ones =", "Omar has 4 hundreds, 21 tens and 14 ones", circle 125, 152 or 521, mixed order (4 ones, 2 hundreds). Counts over 9 are exchanged from the smallest column up with running counts (14 ones: 1 more ten, then 22 tens: 2 more hundreds).
  - fromExp: "300 + 40 + 2 =", "Write the numeral for 600 + 5.", parts in any order, "Find the whole.", 1,300 as a part.
  - pic: "What number is shown?" read from the card's own picture: base ten blocks (loose or in a chart), place value counters (labeled, or gray in a labeled chart), digit charts, word charts. "The pieces are mixed up." is said only when the card says it.
  - part: "Partition 343.", "Write 762 in expanded form.", "738 = 700 + + 8", part-whole models with the whole given.
  - flex: flexible partitions ("Exchange 1 hundred for 10 tens. 234 = + + 4", "461 = 300 + + 1", 4-digit 2,239 = 1,000 + + 30 + 9), with the exchange shown on the chart (the flat crossed out, 10 rods added in gold).
  - value / digit: "What is the value of the 6 in 4,672?", "What is the 4 worth in 347? 4, 40 or 400?", "What digit is in the tens place of 807?", "How many hundreds in 538?" (top place only).
  - units: "1 hundred = tens", "100 = tens", "How many tens make 100?", "1,000 = hundreds", "10 tens =", "10 hundreds =", "30 hundreds = thousands", "There are hundreds in 7,000.", "How many tens are in 200?". units13: "13 tens = hundred + tens", "16 tens is 1 hundred and tens".
  - n2w / w2n: "Write 317 in words.", "Write the numeral for four hundred twenty-three.", "one hundred twelve:" (G1 count-on-to-120).
  - draw: "Draw counters to show 606.", "Draw base 10 to show ...".
- Quick (Warm-up, Check): See it only, one step ("Write each count in its column. Write 0 for no tens. Read the digits from the left.").
- Never the answer before the last step. Unit facts are worded so the steps never say the number asked for: "Split 1 hundred into tens. Count the tens." (not "1 hundred is 10 tens"), "Count 10 hundreds in 100s. Write the number you reach.", "Ring a group of 10 tens. Count the rings, then the tens left." No step starts with "So" (See it has no So line in this type, like tens-ones).
- The numbers come from the problem text or the card's own picture, never the answer key. Every pic problem's read was checked against its key (46 of 46 match; the 2 with no key, Exit tickets 528 and 258, were checked against the card picture and the card's own steps).

## Fable design check fixes (18 Dec, from /tmp/review-pv/REPORT.md)
- Draw counters for 1,025: "Draw counters in each column: the digit tells how many." (was "Draw 1 counter in each column").
- Flexible partition, exchange into a column: "Add them to the 1 ten." (count-aware), or "Put them in the tens column." when that column was empty.
- Two 0 digits: "The hundreds digit and the ones digit are 0. There is no hundreds part and no ones part."
- Number words step names only the places that are there (6,054: "say the thousands, then the last 2 digits as one number").
- "Put a hyphen between a tens word and a ones word." only when the tens digit is 2 or more and the ones digit is not 0 (not for 317 or 560).
- Number words to numerals (G1 one hundred twelve / twenty / five): a word from ten to nineteen sits over the Tens and Ones together, with a bracket, and its own step says so; "A column with no part gets a 0." when any item has an empty column; "Write the digits for each part in the boxes."
- Digit chart on the card: Make it now builds the number ("Read the chart on the card. Make the number with base ten blocks: each digit tells how many go in its column.").
- Hundred flats only (g2-hundreds youdo-1, youdo-2, pre-2): "Take hundred flats. Make the same as the card." / "Count the flats in 100s."; quick "Count the flats in 100s. Write 0 for no tens and ones."
- Counter names: "7 thousand counters", "30 hundred counters", "ten counters", "a hundred counter"; a compose card that says counters: "Take 3 hundred counters and 6 one counters."
- Pictures: every counter in the unit pictures (13, 16 and 10 tens; 30 and 10 hundreds; rings) is labeled with its value (10, 100); thousands split into hundreds (7,000) get a "1,000" caption on each square and "100" over one strip; new ten rods in an exchange are drawn thinner with a gap between them (pvPic option sep, passed only by this type, so other types' pictures are unchanged).
- Loose labeled counters: "Count each kind of counter. Write the count in its box." (quick: "Count each kind of counter. Write the counts in order ...").
- Long steps split: mixed-up pieces ("Take hundred flats, ten rods and cubes. Make the same as the card." / "The pieces are mixed up. Put each kind in its own column."), mixed-order parts (40 + 7 + 900: "Put each one in its own column, biggest on the left." on its own), the teen word step.
- 14 claimed: g3-partition-numbers-to-1000 exit-1, youdo-5, youdo-9 (the equations are read from the card's SVG text and answer boxes, a row ending in = or + going on in the next row: 250 = 200 + _, 405 = 400 + _; 328 = _ + 20 + 8, 249 = 200 + _ + 9, 804 = _ + 4; _ = 900 + 40, _ = 700 + 5, _ = 60 + 3 + 200; the first is worked, the rest "Do the same for ..."); g2-read-and-write exit-0 and youdo-8 and g3-partition-numbers-to-10000 youdo-3 (new kind has: "325 has _ hundreds, _ tens, _ ones", "2,348 is 2 thousands, _ hundreds, _ tens and _ ones": read the digits in the chart); g3-thousands youdo-5 (three facts: hundreds in 6,000, 8,000 = _ hundreds, _ = 50 hundreds), ido-2 and wedo-2 (counts read from the card's 100 counters in a grid); g2-hundreds youdo-9 (Tiny: 10 hundreds =) and exit-1 (Mo counts 8, 9, 10 hundred), youdo-4 and youdo-6 (15 ten rods on the card: units13 with no count printed); g2-read-and-write wedo-4 (circle the numeral for six hundred fifty: the chips 615, 650, 6050 read one by one).
- Left on purpose (borderline, per the check): g3-partition-numbers-to-10000 exit-1 (Which is equal to 9,108?), g3-thousands ido-1 and youdo-0 (thousand cubes), g3-represent-numbers-to-10000 ido-2 and g2-hundreds-tens-and-ones exit-1 (Tiny cards), g4-numbers-to-10000 youdo-5.
- For Tim (card wording, not template): "832 has _ tens" (g2-hundreds-tens-and-ones youdo-4, youdo-5) keys the digit 3, but 832 has 83 tens; "What digit is in the tens place?" would fix it.

## Left out (declined) and why
- Reasoning cards: Tiny / says (except the plain "Tiny says: I have ten hundreds. 10 hundreds =") / is it right / true or false / explain / circle all that are equal / circle the 2 that make 315 / "Partition 352 in 2 new ways" (open answers).
- Missing pieces or counters ("Some pieces are hidden", "What counters are missing?"), "Sara has 7 place value counters ..." puzzles, digit cards.
- "832 has tens" when the place is not the top place (the keys read the digit, 3, but "how many tens" is 83: ambiguous), "Circle the value of 18 tens" (choice chips run together).
- Pictures the reader can't count safely: "Count the candies" (bags and boxes), dates boxes, thousand jars and cubes ("Each jar holds 1,000"), Gattegno chart, "Which pictures show 4,000?", non-canonical counter pictures with "What is the number?" (flex We Do 3, You Do 4).
- 2-digit place value ("What is the 3 worth in 38?", "47 = + 40": tens-ones territory), money, measures, stories ("100 balloons in each bag"), counting in 100s or 1,000s (count-sequence), 1, 10, 100 more or less (add-sub-one-place), "30 ones = tens" (2-digit result), "12 tens =" (not a whole number of hundreds).
- Problems other live types already hold stay with them.

## Doubtful (for Tim or Fable)
- G3 lessons up to 1,000 use base ten blocks (K-G3 rule) even where the card's own Make it says counters; G3 4-digit numbers use counters, and a card's thousand cubes are named.
- "10 tens = hundred" (answer 1) says "Each ring is a hundred": it names the unit, not the count.
- 15 claimed problems have no answer key on the card (mostly Exit tickets), so the key check could not run on them; their steps were read by hand.
- Browser tests were not run: Chromium is off in this session. jsdom (dump.js) and resvg (render.js) only.

## Checks
dump.js per grade (K-G5, one at a time), diff against all-after.json (no type changes, no other steps changed); a script read every claimed problem (258): no em dashes, no swap/regroup/trade/borrow/carry, no "So" before the last step, no answer number in a step before the last (5 flags, all false positives: the whole of a part-whole model, and Omar's 210 from the card's own text); every pic read checked against the key; every step read by hand. node --check; publish.py --check OK. Mockups: wrm-l6-l5/mockups/place-value-3-4-digit/ (10 PNGs, G2-G4).
Fixes (18 Dec): each grade dumped on its own (jsdom) and diffed against the state at 601f402405 (/tmp/cmdfix/): all 19,798 problems, the only changes are 28 place-value-3-4-digit problems with new steps and 14 new claims (None to place-value-3-4-digit); no other type's steps changed, no problem lost. Rule script on all 272: no em dashes, no swap/regroup/trade/borrow/carry, no "So" start, no he/she, no step over 23 words. Every changed step read. 23 more mockups (fixed and claimed cases) in the same folder.

| lesson | slide | part | mode | kind | problem |
|---|---|---|---|---|---|
| g1-count-on-to-120 | 21 | Extra Practice 1 ★ | line | w2n | ★ Write the number. one hundred twelve: one hundred twenty: one hundre |
| g2-add-1s-across-a-10 | 2 | Warm-up 3 | quick | fromExp | Place value300 + 40 + 2 = |
| g2-add-2-digit-and-3-digit-numbers | 5 | Check 5 | quick | value | What is the value of the 5 in 252? |
| g2-add-and-subtract-100s | 5 | Check 6 | quick | digit | 461 has hundreds |
| g2-add-and-subtract-100s | 5 | Check 7 | quick | compose | 5 hundreds and 2 tens. Write the number. |
| g2-add-and-subtract-1s | 2 | Warm-up 2 | quick | fromExp | Place value400 + 70 + 3 = |
| g2-add-and-subtract-1s | 5 | Check 7 | quick | compose | 5 hundreds, 2 tens and 6 ones. Write the number. |
| g2-add-fractions | 2 | Warm-up 1 | quick | compose | Place value6 hundreds, 3 tens and 2 ones = |
| g2-add-two-numbers-across-a-100 | 5 | Check 6 | quick | units13 | 13 tens = hundred + tens |
| g2-add-two-numbers-no-exchange | 2 | Warm-up 3 | quick | compose | Place valueWrite the number: 2 hundreds, 4 tens, 3 ones. |
| g2-compare-and-order-non-unit-fractions | 2 | Warm-up 3 | quick | value | Place valueWhat is the 4 worth in 347? 4, 40 or 400? |
| g2-compare-and-order-unit-fractions | 2 | Warm-up 3 | quick | compose | Place value3 hundreds, 5 tens, 2 ones = |
| g2-compare-numbers-to-1000 | 5 | Check 6 | quick | compose | 3 hundreds, 0 tens, 5 ones. Write the number. |
| g2-compare-units-inches-feet-yards-and-centimetres | 2 | Warm-up 3 | quick | fromExp | Place value300 + 40 + 6 = |
| g2-complements-to-100 | 2 | Warm-up 3 | quick | compose | Place value3 hundreds, 4 tens and 2 ones = |
| g2-convert-pounds-and-pence-us-dollars-cents | 2 | Warm-up 3 | quick | compose | Place value3 hundreds, 4 tens and 5 ones = |
| g2-count-in-50s | 2 | Warm-up 3 | quick | compose | Place value3 hundreds, 0 tens, 7 ones. Write the number. |
| g2-divide-a-2-digit-number-by-a-1-digit-number-no-exchange | 2 | Warm-up 4 | quick | compose | Place value3 hundreds, 4 tens and 6 ones. Write the number. |
| g2-find-1-10-or-100-more-or-less | 5 | Check 7 | quick | compose | 2 hundreds, 4 tens and 1 one. Circle: 214, 241 or 412? |
| g2-flexible-partitioning-of-numbers-to-1000 | 5 | Check 5 | quick | units | 1 hundred = tens |
| g2-flexible-partitioning-of-numbers-to-1000 | 5 | Check 6 | quick | value | What is the 3 in 234 worth? 3, 30 or 300? |
| g2-flexible-partitioning-of-numbers-to-1000 | 8 | I Do 1 | full | flex | Exchange 1 hundred for 10 tens. Complete. 234 = 200 + 30 + 4 234 = + + |
| g2-flexible-partitioning-of-numbers-to-1000 | 9 | I Do 2 | full | flex | Exchange 1 ten for 10 ones. Complete. 226 = 200 + 10 + |
| g2-flexible-partitioning-of-numbers-to-1000 | 11 | We Do 1 | full | flex | Complete. 461 = 300 + + 1 |
| g2-flexible-partitioning-of-numbers-to-1000 | 12 | We Do 2 | line | flex | Complete the part-whole model. |
| g2-flexible-partitioning-of-numbers-to-1000 | 15 | You Do 1 ★ | line | flex | ★ Complete. 274 = 100 + + 4 |
| g2-flexible-partitioning-of-numbers-to-1000 | 16 | You Do 2 ★ | line | flex | ★ Complete. 538 = 400 + + 8 |
| g2-flexible-partitioning-of-numbers-to-1000 | 17 | You Do 3 ★ | line | flex | ★ Complete. 365 = 200 + + 5 |
| g2-flexible-partitioning-of-numbers-to-1000 | 19 | Exit 1 | pill | flex | Complete. 345 = 100 + + 5 |
| g2-flexible-partitioning-of-numbers-to-1000 | 20 | Extra Practice 1 ★★ | line | flex | ★★ Complete the part-whole model. |
| g2-flexible-partitioning-of-numbers-to-1000 | 22 | Extra Practice 3 ★★ | line | flex | ★★ Complete. 427 = 400 + 10 + |
| g2-hundreds | 5 | Check 7 | quick | pic | Count the hundreds. |
| g2-hundreds | 9 | I Do 2 | full | units | How many tens are in 200? 100 = tens 200 = tens |
| g2-hundreds | 16 | You Do 2 ★ | line | pic | ★ What number is shown? |
| g2-hundreds | 18 | Exit 1 | pill | units | Complete. 100 = tens 600 = tens |
| g2-hundreds | 19 | Extra Practice 1 ★ | line | pic | ★ What number is shown? |
| g2-hundreds | 21 | Extra Practice 3 ★★ | line | units13 | ★★ Count the tens. How many groups of 100 can you make? tens group of  |
| g2-hundreds | 23 | Extra Practice 5 ★★ | line | units13 | ★★ Count the tens. Make groups of 100. Complete. hundred tens left |
| g2-hundreds | 26 | Extra Practice 8 | line | units | Mo counts: 8 hundred, 9 hundred, 10 hundred. What is 10 hundred? 10 hu |
| g2-hundreds | 29 | Extra Practice 11 ★★★ | line | units | ★★★ Tiny says: “I have ten hundreds.” Write the number another way. 10 |
| g2-hundreds-tens-and-ones | 5 | Check 5 | quick | fromExp | 200 + 50 = |
| g2-hundreds-tens-and-ones | 5 | Check 6 | quick | value | What is the 8 in 384 worth? |
| g2-hundreds-tens-and-ones | 5 | Check 7 | quick | digit | How many hundreds are in 500? |
| g2-hundreds-tens-and-ones | 8 | I Do 1 | full | pic | What number is shown? hundreds tens ones + + = |
| g2-hundreds-tens-and-ones | 9 | I Do 2 | full | pic | The counters are not in a chart. What number is shown? + + = |
| g2-hundreds-tens-and-ones | 10 | We Do 1 | full | compose | What number is shown? 2 hundreds 4 tens 9 ones 200 + 40 + 9 = |
| g2-hundreds-tens-and-ones | 11 | We Do 2 | line | draw | Draw counters to show 423. |
| g2-hundreds-tens-and-ones | 12 | We Do 3 | line | pic | What number is shown? |
| g2-hundreds-tens-and-ones | 14 | Extra Practice 8 | line | compose | Huda has 3 tens, 8 ones and 4 hundreds. What is Huda’s number? |
| g2-hundreds-tens-and-ones | 15 | You Do 1 ★ | line | pic | ★ What number is shown? |
| g2-hundreds-tens-and-ones | 16 | You Do 2 ★ | line | pic | ★ What number is shown? |
| g2-hundreds-tens-and-ones | 17 | You Do 3 ★ | line | pic | ★ What number is shown? |
| g2-hundreds-tens-and-ones | 19 | Exit 1 | pill | pic | Complete. hundreds tens ones The number is . |
| g2-hundreds-tens-and-ones | 20 | Extra Practice 1 ★ | line | draw | ★ Draw counters to show 476. |
| g2-hundreds-tens-and-ones | 24 | Extra Practice 5 ★★★ | line | compose | ★★★ Omar has 4 hundreds, 21 tens and 14 ones. What is Omar’s number? |
| g2-inverse-operations | 2 | Warm-up 3 | quick | compose | Place value4 hundreds and 7 ones = |
| g2-make-connections | 5 | Check 6 | quick | units | How many tens make 100? |
| g2-make-connections | 5 | Check 7 | quick | digit | 120 = 100 + |
| g2-multiply-a-2-digit-number-by-a-1-digit-number-with-exchange | 2 | Warm-up 2 | quick | compose | Place valueWrite the number: 4 hundreds, 0 tens, 6 ones. |
| g2-multiply-by-3 | 2 | Warm-up 2 | quick | compose | Place valueWrite the number: 1 hundred, 4 tens, 9 ones. |
| g2-multiply-by-4 | 2 | Warm-up 2 | quick | compose | Place valueWrite the number: 6 hundreds, 1 ten, 2 ones. |
| g2-order-numbers-to-1000 | 5 | Check 7 | quick | digit | How many hundreds in 538? |
| g2-partition-numbers-to-1000 | 5 | Check 7 | quick | compose | 1 hundred, 2 tens, 5 ones. Circle: 125, 152 or 521? |
| g2-partition-numbers-to-1000 | 8 | I Do 1 | full | part | Partition 343. Write the parts. 343 = + + |
| g2-partition-numbers-to-1000 | 9 | I Do 2 | full | part | Complete the part-whole model. |
| g2-partition-numbers-to-1000 | 10 | I Do 3 | full | part | Partition 406. 406 = + |
| g2-partition-numbers-to-1000 | 11 | We Do 1 | full | part | Complete the part-whole model. |
| g2-partition-numbers-to-1000 | 12 | We Do 2 | line | pic | What is the number? Complete the part-whole model. |
| g2-partition-numbers-to-1000 | 13 | We Do 3 | line | value | Circle the value of the 6 in 462. 462 660600 |
| g2-partition-numbers-to-1000 | 14 | We Do 4 | line | part | Complete. 738 = 700 + + 8 |
| g2-partition-numbers-to-1000 | 15 | You Do 1 ★ | line | part | ★ Complete the part-whole model. |
| g2-partition-numbers-to-1000 | 16 | You Do 2 ★ | line | pic | ★ What is the number? Complete the part-whole model. |
| g2-partition-numbers-to-1000 | 17 | You Do 3 ★ | line | part | ★ Partition 234. Complete the part-whole model. |
| g2-partition-numbers-to-1000 | 19 | Exit 1 | pill | part | Partition 518. 518 = + + |
| g2-partition-numbers-to-1000 | 20 | Extra Practice 1 ★★ | line | part | ★★ Complete. 673 = 600 + + 3 |
| g2-partition-numbers-to-1000 | 21 | Extra Practice 2 ★★ | line | part | ★★ Partition 206. |
| g2-partition-numbers-to-1000 | 22 | Extra Practice 3 ★★ | line | value | ★★ Write the value of the 3. 137: 390: |
| g2-partition-numbers-to-1000 | 24 | Extra Practice 5 ★★★ | line | fromExp | ★★★ Find the whole. = 700 + 5 = 60 + 2 + 400 |
| g2-partition-numbers-to-1000 | 25 | Extra Practice 6 | line | value | Circle the value of the 3 in 390. 330300 |
| g2-partition-the-whole | 2 | Warm-up 3 | quick | compose | Place value6 hundreds, 0 tens, 4 ones = |
| g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form | 5 | Check 6 | quick | units | 100 = tens |
| g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form | 5 | Check 7 | quick | compose | 3 hundreds, 4 tens, 2 ones. Write the number. |
| g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form | 8 | I Do 1 | full | pic | 1. Write the numeral. 2. Write it in expanded form. + + |
| g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form | 9 | I Do 2 | full | n2w | Write 317 in words. |
| g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form | 10 | I Do 3 | full | pic | 1. Write the numeral. 2. Write it in expanded form. + |
| g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form | 11 | We Do 1 | full | part | Write 351 in expanded form. 351 = 300 + 50 + |
| g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form | 12 | Extra Practice 1 | line | w2n | Write the numeral for four hundred twenty-three. |
| g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form | 13 | Extra Practice 2 | line | part | Write 762 in expanded form. + + |
| g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form | 14 | Extra Practice 12 | line | fromExp | Write the numeral for 600 + 5. |
| g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form | 15 | Extra Practice 11 | line | w2n | Circle the numeral for six hundred fifty. 6156506050 |
| g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form | 16 | You Do 1 ★ | line | pic | ★ Write the numeral. |
| g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form | 17 | You Do 2 ★ | line | pic | ★ Write the numeral. |
| g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form | 18 | You Do 3 ★ | line | pic | ★ Write the numeral. |
| g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form | 20 | Exit 2 | pill | part | 1. Write 359 in expanded form. 2. Write it in words. + + |
| g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form | 20 | Exit 1 | pill | has | 325 = 300 + 20 + 5. Complete the sentences. 325 has hundreds, tens and |
| g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form | 23 | Extra Practice 3 ★ | line | part | ★ Write 482 in expanded form. + + |
| g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form | 24 | Extra Practice 4 ★ | line | w2n | ★ Write the numeral for two hundred thirty-nine. |
| g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form | 25 | Extra Practice 5 ★★ | line | n2w | ★★ Write 560 in words. |
| g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form | 26 | Extra Practice 6 ★★ | line | fromExp | ★★ Write the numeral for 40 + 7 + 900. |
| g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form | 27 | Extra Practice 7 ★★ | line | part | ★★ Write 805 in expanded form. + |
| g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form | 28 | Extra Practice 8 ★★ | line | has | ★★ 325 = 300 + 20 + 5. Complete. 325 has hundreds tens ones |
| g2-related-calculations | 2 | Warm-up 3 | quick | units | Place value10 tens = |
| g2-represent-numbers-to-1000 | 5 | Check 6 | quick | compose | 4 hundreds. How many? |
| g2-represent-numbers-to-1000 | 5 | Check 7 | quick | units | 10 tens = |
| g2-represent-numbers-to-1000 | 8 | I Do 1 | full | pic | What number is shown? hundreds tens ones The number is . |
| g2-represent-numbers-to-1000 | 9 | I Do 2 | full | pic | The pieces are mixed up. What number is shown? hundreds tens ones The  |
| g2-represent-numbers-to-1000 | 10 | We Do 1 | full | compose | What number is shown? 3 hundreds 6 tens 2 ones The number is . |
| g2-represent-numbers-to-1000 | 14 | Extra Practice 7 | line | fromExp | Complete the part-whole model. |
| g2-represent-numbers-to-1000 | 15 | You Do 1 ★ | line | pic | ★ What number is shown? |
| g2-represent-numbers-to-1000 | 16 | You Do 2 ★ | line | pic | ★ The pieces are mixed up. What number is shown? |
| g2-represent-numbers-to-1000 | 19 | Exit 1 | pill | pic | What number is shown? hundreds tens ones The number is . |
| g2-represent-numbers-to-1000 | 20 | Extra Practice 1 ★★ | line | fromExp | ★★ Complete the part-whole model. |
| g2-represent-numbers-to-1000 | 21 | Extra Practice 2 ★★ | line | draw | ★★ Draw base 10 to show 540. |
| g2-represent-numbers-to-1000 | 24 | Extra Practice 5 ★★★ | line | part | ★★★ Complete the part-whole model. |
| g2-represent-numbers-to-1000 | 25 | Extra Practice 6 | line | draw | Draw base 10 to show 307. tens |
| g2-solve-one-step-word-problems-using-bar-models | 2 | Warm-up 2 | quick | compose | Place value3 hundreds, 6 tens, 9 ones = |
| g2-subtract-1s-across-a-10 | 2 | Warm-up 3 | quick | digit | Place value520 = 500 + |
| g2-subtract-a-2-digit-number-from-a-3-digit-number | 2 | Warm-up 3 | quick | compose | Place value4 hundreds, 0 tens, 7 ones = |
| g2-subtract-fractions | 2 | Warm-up 2 | quick | compose | Place valueWrite the number: 3 hundreds, 2 tens, 0 ones. |
| g2-subtract-two-numbers-across-a-10 | 5 | Check 6 | quick | flex | 562 = 500 + 50 + |
| g2-subtract-two-numbers-across-a-100 | 5 | Check 6 | quick | flex | 537 = 400 + + 7 |
| g2-subtract-two-numbers-no-exchange | 2 | Warm-up 4 | quick | compose | Place valueWrite the number: 3 hundreds, 0 tens, 6 ones. |
| g2-understand-the-denominators-of-unit-fractions | 2 | Warm-up 1 | quick | fromExp | Place value300 + 40 + 6 = |
| g2-use-arrays | 2 | Warm-up 2 | quick | compose | Place valueWrite the number: 2 hundreds, 5 tens, 3 ones. |
| g3-add-and-subtract-1s-10s-100s-and-1000s | 5 | Check 7 | quick | digit | 5,830 = 5,000 + 800 + |
| g3-add-two-4-digit-numbers-more-than-one-exchange | 5 | Check 5 | quick | units | How many tens make 1 hundred? |
| g3-add-two-4-digit-numbers-more-than-one-exchange | 5 | Check 6 | quick | units13 | 16 tens is 1 hundred and tens |
| g3-add-two-4-digit-numbers-one-exchange | 2 | Warm-up 4 | quick | value | Place valueWhat is the value of the 6 in 682? |
| g3-add-two-4-digit-numbers-one-exchange | 5 | Check 7 | quick | units | How many tens make 1 hundred? |
| g3-compare-and-order-non-unit-fractions | 2 | Warm-up 3 | quick | value | Place valueWhat is the 4 worth in 247? 4, 40 or 400? |
| g3-compare-numbers-to-10000 | 2 | Warm-up 2 | quick | compose | Place valueWrite the number: 3 thousands, 0 hundreds, 4 tens, 6 ones. |
| g3-compare-numbers-to-10000 | 5 | Check 5 | quick | digit | How many hundreds are in 509? |
| g3-convert-mixed-numbers-to-improper-fractions | 2 | Warm-up 3 | quick | compose | Place value4 thousands, 0 hundreds, 6 tens, 2 ones = |
| g3-divide-a-2-digit-number-by-a-1-digit-number-1 | 2 | Warm-up 2 | quick | compose | Place valueWrite the number: 3 hundreds, 4 tens, 2 ones. |
| g3-divide-a-3-digit-number-by-a-1-digit-number | 5 | Check 7 | quick | digit | 844 = + + |
| g3-divide-by-10 | 5 | Check 5 | quick | units | 100 = tens |
| g3-divide-by-100 | 5 | Check 5 | quick | units | 1,000 = hundreds |
| g3-efficient-multiplication | 2 | Warm-up 2 | quick | value | Place valueWhat is the 6 worth in 615? 6, 60 or 600? |
| g3-equivalent-fraction-families | 2 | Warm-up 4 | quick | compose | Place value5 hundreds, 2 tens, 4 ones = |
| g3-equivalent-lengths-kilometres-and-metres | 5 | Check 7 | quick | compose | 3 thousands and 4 hundreds = |
| g3-factor-pairs | 2 | Warm-up 4 | quick | compose | Place value3 hundreds, 0 tens, 6 ones = |
| g3-flexible-partitioning-of-numbers-to-10000 | 5 | Check 5 | quick | units | 10 hundreds = |
| g3-flexible-partitioning-of-numbers-to-10000 | 5 | Check 7 | quick | value | What is the 6 in 3,628 worth? 6, 60 or 600? |
| g3-flexible-partitioning-of-numbers-to-10000 | 8 | I Do 1 | full | flex | Exchange 1 hundred for 10 tens. Complete. 2,239 = 2,000 + 100 + + 9 |
| g3-flexible-partitioning-of-numbers-to-10000 | 9 | I Do 2 | full | flex | Exchange 1 thousand for 10 hundreds. Complete. 2,239 = 1,000 + + 30 +  |
| g3-flexible-partitioning-of-numbers-to-10000 | 11 | We Do 1 | full | flex | Complete the part-whole model. |
| g3-flexible-partitioning-of-numbers-to-10000 | 12 | We Do 2 | line | flex | Complete the part-whole model. |
| g3-flexible-partitioning-of-numbers-to-10000 | 13 | We Do 3 | line | flex | Dalal exchanges 1 hundred for 10 tens. Complete. 2,315 = 2,000 + + + 5 |
| g3-flexible-partitioning-of-numbers-to-10000 | 15 | You Do 1 ★ | line | flex | ★ Complete the part-whole model. |
| g3-flexible-partitioning-of-numbers-to-10000 | 16 | You Do 2 ★ | line | flex | ★ Complete the part-whole model. |
| g3-flexible-partitioning-of-numbers-to-10000 | 17 | You Do 3 ★★ | line | flex | ★★ Exchange 1 thousand for 10 hundreds. Complete. 4,136 = 3,000 + + 30 |
| g3-flexible-partitioning-of-numbers-to-10000 | 20 | Exit 1 | pill | flex | Complete. 2,339 = 2,000 + 300 + + 19 |
| g3-flexible-partitioning-of-numbers-to-10000 | 21 | Extra Practice 1 ★ | line | compose | ★ What number is shown? 1,000 + 1,300 + 40 + 2 = |
| g3-hundredths-as-decimals | 2 | Warm-up 2 | quick | value | Place valueWrite the value of the 7 in 572. |
| g3-multiply-a-3-digit-number-by-a-1-digit-number | 5 | Check 7 | quick | units | 10 tens = hundred |
| g3-multiply-and-divide-by-6 | 2 | Warm-up 2 | quick | fromExp | Place value300 + 40 + 5 = |
| g3-multiply-by-10 | 5 | Check 7 | quick | value | What is the 4 worth in 142? |
| g3-multiply-by-100 | 5 | Check 5 | quick | compose | 4 hundreds = |
| g3-multiply-by-100 | 5 | Check 7 | quick | value | What is the 3 worth in 1,350? |
| g3-partition-numbers-to-1000 | 8 | I Do 1 | full | part | Partition 259. |
| g3-partition-numbers-to-1000 | 9 | I Do 2 | full | part | Partition 182. Complete the part-whole model. |
| g3-partition-numbers-to-1000 | 10 | I Do 3 | full | part | Partition 609. |
| g3-partition-numbers-to-1000 | 11 | We Do 1 | full | part | Partition 538. 5 hundreds, 3 tens, 8 ones |
| g3-partition-numbers-to-1000 | 12 | We Do 2 | line | part | Put the counters in order. Partition 425. |
| g3-partition-numbers-to-1000 | 13 | We Do 3 | line | part | Complete the part-whole model. |
| g3-partition-numbers-to-1000 | 14 | Extra Practice 1 | line | pic | Write the number shown. Partition it. |
| g3-partition-numbers-to-1000 | 15 | Extra Practice 2 | line | part | Partition 283. |
| g3-partition-numbers-to-1000 | 16 | You Do 1 ★ | line | part | ★ Partition 364. |
| g3-partition-numbers-to-1000 | 17 | You Do 2 ★ | line | part | ★ Partition 452. |
| g3-partition-numbers-to-1000 | 18 | You Do 3 ★ | line | part | ★ Partition 173. |
| g3-partition-numbers-to-1000 | 20 | Exit 1 | pill | part | Partition 486. |
| g3-partition-numbers-to-1000 | 20 | Exit 2 | pill | part | Complete. (equations read from the card picture) |
| g3-partition-numbers-to-1000 | 23 | Extra Practice 3 ★ | line | part | ★ Complete the part-whole model. |
| g3-partition-numbers-to-1000 | 24 | Extra Practice 4 ★ | line | pic | ★ Write the number shown. Partition it. |
| g3-partition-numbers-to-1000 | 25 | Extra Practice 5 ★★ | line | part | ★★ Complete. (equations read from the card picture) |
| g3-partition-numbers-to-1000 | 26 | Extra Practice 6 ★★ | line | pic | ★★ Write the number shown. Partition it. |
| g3-partition-numbers-to-1000 | 29 | Extra Practice 9 ★★★ | line | fromExp | ★★★ Find the missing numbers. (equations read from the card picture) |
| g3-partition-numbers-to-10000 | 5 | Check 5 | quick | digit | 342 = 300 + + 2 |
| g3-partition-numbers-to-10000 | 5 | Check 6 | quick | value | What is the 2 in 2,401 worth? 2, 200 or 2,000? |
| g3-partition-numbers-to-10000 | 5 | Check 7 | quick | compose | 4 thousands, 3 hundreds, 1 ten and 5 ones. What is the number? |
| g3-partition-numbers-to-10000 | 8 | I Do 1 | full | part | Complete. 2,144 = + + + |
| g3-partition-numbers-to-10000 | 9 | I Do 2 | full | part | The parts can be in any order. Complete the part-whole model. |
| g3-partition-numbers-to-10000 | 10 | I Do 3 | full | part | 6,038 has 0 hundreds. Complete the part-whole model. |
| g3-partition-numbers-to-10000 | 11 | We Do 1 | full | part | Complete the part-whole model. |
| g3-partition-numbers-to-10000 | 12 | We Do 2 | line | part | There are 0 hundreds and 0 ones. Complete the part-whole model. |
| g3-partition-numbers-to-10000 | 13 | We Do 3 | line | part | Write 3,472 in expanded form. Then write it in words. 3,472 = + + + |
| g3-partition-numbers-to-10000 | 14 | We Do 4 | line | fromExp | Write the number in standard form. 8,000 + 200 + 60 + 3 = |
| g3-partition-numbers-to-10000 | 15 | You Do 1 ★ | line | part | ★ Complete. 2,156 = 2,000 + + + |
| g3-partition-numbers-to-10000 | 16 | You Do 2 ★★ | line | has | ★★ Complete. 2,348 is equal to 2 thousands, hundreds, tens and ones. |
| g3-partition-numbers-to-10000 | 17 | You Do 3 ★★★ | line | part | ★★★ Write 6,054 in expanded form. Then write it in words. 6,054 = + + |
| g3-partition-numbers-to-10000 | 19 | Exit 1 | pill | part | Write 8,294 in expanded form. 8,294 = + + + |
| g3-partition-numbers-to-10000 | 20 | Extra Practice 1 ★ | line | part | ★ Complete the part-whole model. |
| g3-partition-numbers-to-10000 | 21 | Extra Practice 2 ★ | line | part | ★ Complete the part-whole model. |
| g3-partition-numbers-to-10000 | 22 | Extra Practice 3 ★★ | line | pic | ★★ The counters are gray. Complete. The number is . It is + + . |
| g3-pounds-tens-ones-and-pence-us-dollars-cents | 5 | Check 7 | quick | value | What is the 7 worth in 376? |
| g3-related-facts-multiplication-and-division | 5 | Check 6 | quick | digit | How many hundreds are in 300? |
| g3-represent-numbers-to-1000 | 5 | Check 6 | quick | compose | 4 hundreds = |
| g3-represent-numbers-to-1000 | 9 | I Do 2 | full | pic | Write the number shown. The number is |
| g3-represent-numbers-to-1000 | 10 | I Do 3 | full | pic | There are no tens. Write the number shown. The number is |
| g3-represent-numbers-to-1000 | 11 | We Do 1 | full | compose | Count the candies. 4 hundreds, 2 tens, 5 ones. The number is |
| g3-represent-numbers-to-1000 | 12 | We Do 2 | line | pic | The pieces are mixed up. Write the number shown. The number is |
| g3-represent-numbers-to-1000 | 14 | We Do 4 | line | pic | Write the number shown. The number is |
| g3-represent-numbers-to-1000 | 15 | We Do 5 | line | draw | Draw base 10 to show 340. |
| g3-represent-numbers-to-1000 | 20 | Exit 1 | pill | compose | 3 hundred-counters, 0 ten-counters, 6 one-counters. Write the number.  |
| g3-represent-numbers-to-1000 | 21 | Extra Practice 1 ★ | line | pic | ★ Write the number shown. The number is |
| g3-represent-numbers-to-1000 | 22 | Extra Practice 2 ★ | line | pic | ★ Write the number shown. The number is |
| g3-represent-numbers-to-1000 | 23 | Extra Practice 3 ★★ | line | pic | ★★ Write the number shown. The number is |
| g3-represent-numbers-to-1000 | 24 | Extra Practice 4 ★★ | line | pic | ★★ The counters are mixed up. Write the number shown. The number is |
| g3-represent-numbers-to-1000 | 25 | Extra Practice 5 ★★ | line | draw | ★★ Draw counters to show 606. |
| g3-represent-numbers-to-10000 | 5 | Check 5 | quick | units | How many hundreds make 1,000? |
| g3-represent-numbers-to-10000 | 5 | Check 6 | quick | pic | What number is shown in the place value chart? |
| g3-represent-numbers-to-10000 | 5 | Check 7 | quick | digit | What digit is in the tens place of 807? |
| g3-represent-numbers-to-10000 | 8 | I Do 1 | full | pic | What number is shown? The number is |
| g3-represent-numbers-to-10000 | 9 | I Do 2 | full | pic | What number is shown? The number is |
| g3-represent-numbers-to-10000 | 11 | We Do 1 | full | draw | Draw counters to show 1,025. one thousand and twenty-five |
| g3-represent-numbers-to-10000 | 12 | We Do 2 | line | pic | The counters are all gray. What number is shown? The number is |
| g3-represent-numbers-to-10000 | 13 | We Do 3 | line | pic | What number is shown? The number is |
| g3-represent-numbers-to-10000 | 14 | We Do 4 | line | compose | Write the number. 4 thousands, 2 hundreds, 7 tens, 1 one = 6 thousands |
| g3-represent-numbers-to-10000 | 15 | You Do 1 ★ | line | pic | ★ What number is shown? The number is |
| g3-represent-numbers-to-10000 | 16 | You Do 2 ★★ | line | pic | ★★ What number is shown? The number is |
| g3-represent-numbers-to-10000 | 19 | Exit 1 | pill | compose | Write the number: 3 thousands, 0 hundreds, 4 tens, 2 ones. The number  |
| g3-represent-numbers-to-10000 | 19 | Exit 2 | pill | value | What is the value of the 6 in 4,672? The 6 is worth |
| g3-represent-numbers-to-10000 | 20 | Extra Practice 1 ★ | line | pic | ★ What number is shown? The number is |
| g3-represent-numbers-to-10000 | 21 | Extra Practice 2 ★ | line | draw | ★ Draw counters to show 3,142. |
| g3-represent-numbers-to-10000 | 23 | Extra Practice 4 ★★ | line | compose | ★★ Write the numbers. 6 thousands, 0 hundreds, 3 tens, 7 ones = 9 thou |
| g3-subtract-two-4-digit-numbers-more-than-one-exchange | 2 | Warm-up 2 | quick | value | Place valueWhat is the value of the 4 in 347? |
| g3-subtract-two-4-digit-numbers-more-than-one-exchange | 5 | Check 6 | quick | units | 1 hundred = tens |
| g3-subtract-two-4-digit-numbers-one-exchange | 5 | Check 7 | quick | units | How many tens make 1 hundred? |
| g3-subtract-two-4-digit-numbers-one-exchange | 21 | Exit 2 | pill | units | Complete. 1 hundred = tens |
| g3-thousands | 5 | Check 5 | quick | units | How many tens make 100? |
| g3-thousands | 5 | Check 7 | quick | digit | How many hundreds in 400? |
| g3-thousands | 10 | I Do 3 | full | units | Count the 100-counters. Complete. There are hundreds. 10 hundreds = th |
| g3-thousands | 13 | Extra Practice 6 | line | units | Count the hundreds. Complete. hundreds = thousands |
| g3-thousands | 19 | Exit 2 | pill | units | Complete. There are hundreds in 7,000. |
| g3-thousands | 22 | Extra Practice 3 ★★ | line | units | ★★ How many thousands? 30 hundreds = thousands The number is |
| g3-thousands | 26 | Extra Practice 7 ★★ | line | units | ★★ Complete. There are hundreds in 6,000. 8,000 = hundreds = 50 hundre |
| g3-understand-the-numerators-of-non-unit-fractions | 2 | Warm-up 3 | quick | value | Place valueWhat is the 3 worth in 836? 3, 30 or 300? |
| g4-divide-a-4-digit-number-by-a-1-digit-number | 5 | Check 7 | quick | units | 1 thousand = hundreds |
| g4-divide-by-10-100-and-1000 | 5 | Check 6 | quick | units | 1 hundred = tens |
| g4-divide-by-10-100-and-1000 | 5 | Check 7 | quick | value | Write the value of the 5 in 2,050. |
| g4-multi-step-word-problems-divide-and-interpret-the-remainder | 2 | Warm-up 3 | quick | compose | Place valueWrite the number: 3 thousands, 4 hundreds, 0 tens, 5 ones. |
| g4-multiplicative-comparison-times-as-many | 2 | Warm-up 4 | quick | value | Place valueWrite the value of the 3 in 6,305. |
| g4-multiply-by-10-100-and-1000 | 5 | Check 7 | quick | value | Write the value of the 4 in 3,470. |
| g4-multiply-up-to-a-4-digit-number-by-a-1-digit-number | 5 | Check 6 | quick | units | 10 tens = hundred |
| g4-numbers-to-10000 | 5 | Check 5 | quick | pic | What number is shown? |
| g4-numbers-to-10000 | 5 | Check 6 | quick | value | The value of the 4 in 348 is . |
| g4-numbers-to-10000 | 5 | Check 7 | quick | fromExp | 100 + 60 + 5 = |
| g4-numbers-to-10000 | 8 | I Do 1 | full | pic | What number is shown? |
| g4-numbers-to-10000 | 10 | We Do 1 | full | compose | What number is shown? 3 thousands, 2 hundreds, 1 ten, 5 ones is . |
| g4-numbers-to-10000 | 11 | We Do 2 | line | value | What is the value of the 7 in each number? 7,692: 1,074: 1,711: |
| g4-numbers-to-10000 | 12 | We Do 3 | line | part | Complete. 2,607 = 2,000 + + 7 |
| g4-numbers-to-10000 | 15 | You Do 1 ★ | line | pic | ★ What number is shown? |
| g4-numbers-to-10000 | 16 | You Do 2 ★ | line | pic | ★ What number is shown? |
| g4-numbers-to-10000 | 17 | You Do 3 ★ | line | pic | ★ What number is shown? |
| g4-numbers-to-10000 | 19 | Exit 1 | pill | value | What is the value of the 7 in 7,004? |
| g4-numbers-to-10000 | 21 | Extra Practice 2 ★ | line | value | ★ What is the value of the 6 in 6,215? a) 6b) 60c) 600d) 6,000 |
| g4-numbers-to-10000 | 23 | Extra Practice 4 ★★ | line | part | ★★ Complete. 5,094 = + 90 + 4 |
| g4-numbers-to-100000 | 5 | Check 5 | quick | pic | What number is shown? |
| g4-numbers-to-100000 | 5 | Check 6 | quick | value | The value of the 5 in 5,402 is . |
| g4-partition-numbers-to-1000000 | 5 | Check 6 | quick | fromExp | 700 + 80 + 9 = |
| g4-partition-numbers-to-1000000 | 5 | Check 7 | quick | units | 10 hundreds = |
| g4-partition-numbers-to-1000000 | 10 | I Do 3 | full | flex | Exchange 1 thousand for 10 hundreds. Complete. 4,326 = 3,000 + + 20 +  |
| g4-place-value-10-times-and-one-tenth-of-a-digit-s-value | 5 | Check 5 | quick | value | Write the value of the 4 in 3,482. |
| g4-place-value-10-times-and-one-tenth-of-a-digit-s-value | 5 | Check 6 | quick | units | How many tens make 1 hundred? |
| g4-read-and-write-numbers-to-1000000 | 5 | Check 7 | quick | fromExp | 4,000 + 10 = |
| g4-roman-numerals-to-1000 | 5 | Check 6 | quick | digit | 346 = + + |
| g4-short-division | 2 | Warm-up 2 | quick | value | Place valueWrite the value of the 6 in 4,682. |
| g4-short-division | 5 | Check 6 | quick | units | 1 hundred = tens |
| g4-subtract-whole-numbers-with-more-than-four-digits | 5 | Check 6 | quick | units | 1 thousand = hundreds |
| g5-compare-digit-values-a-digit-is-worth-10-times-the-place-to-its-right-and-1-10-of-the-place-to-its-left | 5 | Check 5 | quick | value | What is the value of the 4 in 3,456? |
| g5-factors | 2 | Warm-up 1 | quick | fromExp | Place value4,000 + 300 + 6 = |
| g5-short-division | 5 | Check 7 | quick | units | 1 thousand = hundreds |
