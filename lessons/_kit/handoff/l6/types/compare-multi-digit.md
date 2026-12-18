# compare-multi-digit: the problems (L6 type 20)

241 problems (K 29, G1 46, G2 30, G3 55, G4 62, G5 19; was 237 before the Fable fixes: 3 broken-chip Warm-ups declined, 7 claimed). Kinds: sym 112, pick 70, order 38, filter 8, tf 6, words 3. Built 18 Dec by the L6 builder from main 3b7b0633bb. Catalog estimate 346: it also counted compares that other live types already hold (compare-measures, tens-ones, number-line-position, quick-fact, rounding), compares to 20 (compare-small), money and measures, stories, number line places, fractions and the items left out below. No problem changed type and no other type's steps changed (dump diffed against /tmp/golive/all-after.json, all 19,798 problems).

## Rules
- Make it (line and full): build the numbers, one under the other, columns lined up. K-G3 whole numbers under 1,000: base ten (cubes, ten rods, hundred flats). G4-G5, any decimal, and any number of 1,000 or more: place value counters (1, 10, 100 ... and 0.1, 0.01, 0.001), with the decimal point dot. Then "Start with the biggest column. The tens are the same. Go to the next column." and "Compare the hundreds: 4 and 6. Which has more?" with that column ringed in gold. Columns that are 0 in both: "No ones in both. Go to the tenths." (3+ numbers: "No number has ones."). Each row is as tall as its most blocks or counters; a hundred flat is as tall as a ten rod; counter labels on every column or none; decimal point r 8 at digit mid-height. A number with no digit in the biggest column says so ("66 has no hundreds.").
- See it: the numbers in a place value chart (a tens and ones chart for 2-digit pairs), one under the other, the first number red and the second blue, decimal points lined up; when decimal places differ, "Write 0 in the empty places at the end. Now each number has 2 decimal places." (the zeros gold); the same columns grayed and marked "same"; "The first different column is the hundreds. Circle it. Compare 4 and 6. Which is greater?" Equal numbers: "Compare each column, from the biggest. Is any column different?"
- Ordering 3 to 6 numbers: one chart with all the numbers; "Start with the biggest column. Circle the hundreds. Compare 3, 5, 3 and 1."; then for each tie "345 and 367 have the same hundreds. Compare the tens: 4 and 6." (other rows dimmed, up to 4 ties).
- Circle all the numbers greater or less than T: T on top in red, the rest under it; a number with a bigger column than T is named first ("1,000 has thousands. 718 has none."), then "Look at the hundreds. Circle the column. Fewer hundreds than 718: the number is less.", then "The same hundreds as 718? Compare the next column. Go on until a column is different."
- More pairs on one card: the first pair in full, then "Do the same for A and B." (Make it) and one line per pair in See it.
- Quick (Warm-up, Check): See it only, one step: "Line up A and B in a place value chart. Find the first column that is different. Compare those digits." with the chart (column ringed).
- Last step (the only one starting with So) says the task, never the answer: "So write <, > or =. The open side faces the greater number. No column different? Write =." (the last sentence only where the card offers =) / "So circle the greater number." / "So write the numbers from smallest to greatest." / "So read the sign. Is it true? Circle True or False." / "So read each sign. Circle the one that is true." / "So circle the words that make it true." / "So circle all the numbers less than 718."
- The numbers come from the problem text, the card's choice chips, a) b) c) options, or the card's own picture (number cards, or a place value chart picture read as headings and digits). The answer key is never read.
- Claimed only when there are 2 to 6 numbers, at least one over 20 or a decimal, at most 7 whole digits and 3 decimal places.

## Left out (declined) and why
- Number line positions and number line compares (number-line-position), rounding and estimating (rounding).
- Expressions and calculations to compare (60 + 7 and 5 tens 1 one, 4,000 + 10,000, ×, ÷, −), missing digits ("Write a digit to make it true"), "a number between", digit cards ("Use the cards to make the greatest number"), "Write a number" that makes it true.
- Money, prices (riyals, QR, dh), measures with units (cm, kg, mL, ...; compare-measures), time, stories with names or objects ("Car A costs", flour, heights, masses).
- Reasoning cards: says / thinks / right? / agree / Tiny / explain why with a claim to judge, "Which list is in ascending order?", "Is it in order?", "Circle all the numbers between", "Write < or >. Then circle the order".
- Numbered parts on one card (1. ... 2. ...), letters A-D to order (the answer is letters), "Count each group", pictures of base ten or counters with no readable numbers (the template would have to count the picture).
- Compares within 20 (compare-small), fractions, negative numbers, mixed numbers.
- Problems other live types already hold stay with them.

## Fable design check fixes (18 Dec, L6 fixer)
- Broken comma chips ("3" "405" "3" "450"): declined when two chips have the same value (g3-divide-a-2-digit-number-by-10 Warm-up 3, g3-order-numbers-to-10000 Check 5, g4-round-within-1000000 Warm-up 3; the review calls them warm-2, pre-0, warm-2). The cards themselves are broken on main (lesson data): for Tim.
- Filter: the target's first column with a digit that is not 0 (0.7: the tenths); rule first, then "66 has no hundreds."; rows already ruled out (more columns) grayed when the column is ringed; "No column different? It is equal. Do not circle it." when the target is in the list. Make it builds the target only, so the tool is chosen from the target (G2 718: base ten).
- Pick from 3+: ties followed only in the leading group (most for greatest, fewest for smallest). Order: all ties.
- Ties where the numbers have no digit in a column: "These numbers have no ten thousands. Compare the thousands: ..." / "908 and 972 have no thousands and the same hundreds." Lists of 3+ comma numbers are counted ("3 numbers have no ten thousands").
- No step has 4 sentences: later pairs with zeros or a missing column take two steps; "Which is greater, 4 or 7?"; quick steps shortened.
- New claims: "Circle all the numbers that are greater than", "Circle the smaller number: 50 or 10.", "a) A: 30,500 b) B: 38,890", "Which is true? a) 51 < 24 b) 51 > 24 c) 51 = 24", "Circle all the numbers that make it true. 63 < ...", "Which number is less than 0.7? Circle it.", and lists split by spaces (g3-tenths-as-decimals You Do 7, order 0.7 0.2 0.9 0.4).

## Doubtful (for Tim or Fable)
- Ruled: g2-compare-numbers-to-1000 You Do 4 now base ten (the tool comes from the built number, 718).
- g2-order-numbers-to-1000: the card's own Make it says counters; the template uses base ten (the K-G3 rule).
- Ruled: "No column different? Write =." replaces "Equal numbers get =." (only where the card offers =).
- 7-digit numbers in Make it make tall counter pictures (counter labels are left off when too small; the column heading names them).
- 23 claimed problems have no answer key on the card, so the key check could not run on them; their steps were read by hand.
- Browser tests were not run: Chromium is off in this session. jsdom (dump.js) and resvg (render.js) only.

## Checks
dump.js per grade (K-G5), diff against all-after.json (no type changes, no other steps changed); a script read every claimed problem's numbers, kind and direction against its text and key (237 problems, 1 flag: g4-order-and-compare-any-decimals-with-up-to-3-decimal-places You Do 2, a checker false positive, the steps fit "=. <."), no leaks, So only last, no em dashes, no banned words; node --check; publish.py --check OK. Mockups: wrm-l6-l5/mockups/compare-multi-digit/ (10 PNGs, K-G5).

| lesson | slide | part | mode | kind | problem |
|---|---|---|---|---|---|
| k-compare-any-two-numbers | 5 | Check 5 | quick | pick | Which is greater? Circle. 3436 |
| k-compare-any-two-numbers | 8 | I Do 1 | full | sym | Count. Write <, > or =. 40 70 |
| k-compare-any-two-numbers | 9 | I Do 2 | full | sym | Count. Write <, > or =. 55 44 |
| k-compare-any-two-numbers | 10 | I Do 3 | full | sym | Write <, > or =. 79 80 100 93 |
| k-compare-any-two-numbers | 11 | We Do 1 | full | sym | Count. Write <, > or =. 19 41 |
| k-compare-any-two-numbers | 12 | We Do 2 | line | sym | Write <, > or =. 75 86 75 68 |
| k-compare-any-two-numbers | 15 | You Do 1 ★ | line | sym | ★ Count. Write <, > or =. 30 60 |
| k-compare-any-two-numbers | 16 | You Do 2 ★ | line | sym | ★ Count. Write <, > or =. 37 52 |
| k-compare-any-two-numbers | 17 | You Do 3 ★ | line | pick | ★ Circle the greater number. 2662 |
| k-compare-any-two-numbers | 18 | You Do 4 ★★ | line | sym | ★★ Write <, > or =. 48 84 90 89 |
| k-compare-any-two-numbers | 19 | You Do 5 ★★ | line | sym | ★★ Write <, > or =. 100 99 43 34 |
| k-compare-any-two-numbers | 23 | Extra Practice 2 ★★ | line | filter | ★★ Circle all the numbers greater than 45. 54394740 |
| k-compare-any-two-numbers | 26 | Extra Practice 5 | line | sym | Write <, > or =. 61 59 |
| k-compare-numbers-with-the-same-number-of-tens | 8 | I Do 1 | full | pick | Compare. Write the greater number. is greater than . |
| k-compare-numbers-with-the-same-number-of-tens | 9 | I Do 2 | full | sym | Count. Write <, > or =. 68 66 |
| k-compare-numbers-with-the-same-number-of-tens | 10 | I Do 3 | full | sym | Count. Write <, > or =. 55 55 |
| k-compare-numbers-with-the-same-number-of-tens | 11 | We Do 1 | full | sym | Count. Write <, > or =. 43 47 |
| k-compare-numbers-with-the-same-number-of-tens | 12 | We Do 2 | line | sym | Write <, > or =. 26 29 93 92 |
| k-compare-numbers-with-the-same-number-of-tens | 14 | We Do 4 | line | pick | Circle the number that is less. a) 74b) 79c) 77 |
| k-compare-numbers-with-the-same-number-of-tens | 15 | You Do 1 ★ | line | sym | ★ Count. Write <, > or =. 32 35 |
| k-compare-numbers-with-the-same-number-of-tens | 16 | You Do 2 ★ | line | sym | ★ Count. Write <, > or =. 46 43 |
| k-compare-numbers-with-the-same-number-of-tens | 17 | You Do 3 ★ | line | pick | ★ Circle the greater number. 2724 |
| k-compare-numbers-with-the-same-number-of-tens | 18 | You Do 4 ★★ | line | sym | ★★ Write <, > or =. 54 58 71 71 |
| k-compare-numbers-with-the-same-number-of-tens | 22 | Exit 1 | pill | sym | Write <, > or =. 85 87 99 91 |
| k-count-in-2s | 2 | Warm-up 3 | quick | pick | CompareCircle the smaller number. 3113 |
| k-recognise-coins | 2 | Warm-up 4 | quick | pick | CompareWhich is greater? Circle. 2552 |
| k-recognise-notes-us-dollars-cents | 2 | Warm-up 4 | quick | pick | CompareCircle the greater number. 1923 |
| g1-add-and-subtract-10s | 2 | Warm-up 2 | quick | pick | Place valueCircle the greater number. 4774 |
| g1-add-three-1-digit-numbers | 2 | Warm-up 3 | quick | pick | CompareCircle the greater number. 5665 |
| g1-add-to-the-next-10 | 2 | Warm-up 3 | quick | pick | CompareCircle the greater number. 5885 |
| g1-add-two-2-digit-numbers-not-across-a-10 | 2 | Warm-up 3 | quick | pick | CompareCircle the greater number. 4774 |
| g1-compare-amounts-of-money | 5 | Check 6 | quick | pick | Circle the greater number: 56 or 65. |
| g1-compare-lengths-and-heights | 2 | Warm-up 3 | quick | sym | Compare numbers41 19 |
| g1-compare-mass | 2 | Warm-up 4 | quick | sym | Compare numbers45 54 |
| g1-compare-number-sentences | 5 | Check 5 | quick | pick | Circle the greater number: 26 or 28. |
| g1-compare-numbers | 8 | I Do 1 | full | sym | Write <, > or =. 65 25 |
| g1-compare-numbers | 10 | We Do 1 | full | sym | Write <, > or =. Tens: 7 and 3. 7 tens is more. 73 37 |
| g1-compare-numbers | 12 | Extra Practice 8 | line | sym | Write <, > or =. 47 91 47 39 47 45 |
| g1-compare-numbers | 13 | Extra Practice 7 | line | sym | Write <, > or =. 54 52 |
| g1-compare-numbers | 15 | You Do 1 ★ | line | sym | ★ Write <, > or =. 42 24 |
| g1-compare-numbers | 16 | You Do 2 ★ | line | sym | ★ Write <, > or =. 36 39 |
| g1-compare-numbers | 17 | You Do 3 ★ | line | sym | ★ Write <, > or =. 56 65 71 70 40 40 |
| g1-compare-numbers | 19 | Exit 1 | pill | sym | Write <, > or =. 93 39 62 69 |
| g1-compare-numbers | 21 | Extra Practice 2 ★ | line | words | ★ Circle the words that make each one true. 31 is less than greater than equal to 34. 16 is less than greater  |
| g1-compare-objects | 9 | I Do 2 | full | sym | Write <, > or =. 17 21 |
| g1-compare-objects | 10 | I Do 3 | full | sym | Write <, > or =. 32 32 |
| g1-compare-objects | 13 | Extra Practice 8 | line | sym | Write <, > or =. 45 54 |
| g1-compare-objects | 17 | You Do 2 ★ | line | sym | ★ Write <, > or =. 26 31 |
| g1-count-in-2s-5s-and-10s | 2 | Warm-up 3 | quick | pick | CompareCircle the greater number. 4664 |
| g1-count-sides-on-2d-shapes | 2 | Warm-up 3 | quick | pick | CompareCircle the greater number. 3553 |
| g1-divide-by-10 | 2 | Warm-up 3 | quick | pick | Place valueCircle the smaller number. 3883 |
| g1-draw-2d-shapes | 2 | Warm-up 4 | quick | order | Place valueOrder from smallest to greatest: 41, 14, 40 |
| g1-fact-families-addition-and-subtraction-bonds-within-20 | 2 | Warm-up 2 | quick | pick | CompareCircle the greater number. 4774 |
| g1-make-the-same-amount-us-dollars-cents | 2 | Warm-up 4 | quick | pick | Compare numbersWhich is greater? Circle. 4554 |
| g1-measure-in-grams | 2 | Warm-up 3 | quick | sym | Compare numbers45 54 |
| g1-missing-number-problems | 2 | Warm-up 2 | quick | pick | Place valueCircle the smaller number. 5335 |
| g1-order-objects-and-numbers | 5 | Check 5 | quick | pick | Which is smaller? Circle. 4554 |
| g1-order-objects-and-numbers | 5 | Check 6 | quick | pick | Which is greater? Circle. 3883 |
| g1-order-objects-and-numbers | 10 | I Do 3 | full | order | Write 49, 45 and 47 in order. < < |
| g1-order-objects-and-numbers | 13 | Extra Practice 9 | line | order | Write from smallest to greatest. , , |
| g1-order-objects-and-numbers | 15 | Extra Practice 7 | line | order | Write from smallest to greatest. |
| g1-order-objects-and-numbers | 19 | Exit 1 | pill | order | Write from greatest to smallest: 73, 37, 70 , , |
| g1-order-objects-and-numbers | 19 | Exit 2 | pill | order | Write from smallest to greatest: 58, 85, 8 , , |
| g1-order-objects-and-numbers | 22 | Extra Practice 3 ★ | line | order | ★ Write in order. Greatest first: , , |
| g1-order-objects-and-numbers | 23 | Extra Practice 4 ★★ | line | order | ★★ Write from greatest to smallest. , , |
| g1-order-objects-and-numbers | 31 | Extra Practice 12 ★★ | line | order | ★★ Write from smallest to greatest. |
| g1-recognise-a-half | 2 | Warm-up 3 | quick | pick | CompareCircle the greater number. 4334 |
| g1-recognise-equal-groups | 2 | Warm-up 2 | quick | pick | Place valueCircle the greater number. 4664 |
| g1-related-facts | 2 | Warm-up 3 | quick | pick | CompareCircle the greater number. 3993 |
| g1-temperature | 5 | Check 7 | quick | pick | Which is greater, 25 or 18? |
| g1-the-5-and-10-times-tables | 2 | Warm-up 3 | quick | pick | CompareCircle the smaller number. 4664 |
| g1-the-5-times-table | 2 | Warm-up 3 | quick | pick | CompareCircle the greater number. 7557 |
| g1-use-arrays | 2 | Warm-up 3 | quick | pick | CompareCircle the smaller number. 6886 |
| g2-compare-angles | 5 | Check 7 | quick | pick | Circle the greater number. 3443 |
| g2-compare-lengths | 2 | Warm-up 3 | quick | sym | Compare numbers405 450 |
| g2-compare-numbers-to-1000 | 5 | Check 5 | quick | pick | Which is greater? Circle. |
| g2-compare-numbers-to-1000 | 5 | Check 7 | quick | sym | Write < or >. 38 83 |
| g2-compare-numbers-to-1000 | 9 | I Do 2 | full | sym | Write <, > or =. |
| g2-compare-numbers-to-1000 | 10 | We Do 1 | full | sym | Write <, > or =. Hundreds: 5 and 5. The same. Tens: 3 and 1. 3 tens is more. |
| g2-compare-numbers-to-1000 | 11 | We Do 2 | line | sym | Write <, > or =. |
| g2-compare-numbers-to-1000 | 12 | We Do 3 | line | filter | Circle all the numbers greater than 350. |
| g2-compare-numbers-to-1000 | 13 | We Do 4 | line | words | Circle the missing words. 328 is less than is greater than 344 |
| g2-compare-numbers-to-1000 | 14 | We Do 5 | line | sym | Write <, > or =. 153 160 |
| g2-compare-numbers-to-1000 | 15 | You Do 1 ★ | line | sym | ★ Write <, > or =. |
| g2-compare-numbers-to-1000 | 16 | You Do 2 ★ | line | sym | ★ Write <, > or =. 757 747 |
| g2-compare-numbers-to-1000 | 17 | You Do 3 ★ | line | sym | ★ Write <, > or =. 614 641 |
| g2-compare-numbers-to-1000 | 19 | Exit 1 | pill | sym | Write <, > or =. 538 583 |
| g2-compare-numbers-to-1000 | 19 | Exit 2 | pill | filter | Circle all the numbers greater than 450. |
| g2-compare-numbers-to-1000 | 21 | Extra Practice 2 ★★ | line | filter | ★★ Circle all the numbers less than 718. |
| g2-compare-numbers-to-1000 | 23 | Extra Practice 4 ★★ | line | pick | ★★ Which number is the greatest? Circle. 489498849839 |
| g2-divide-a-2-digit-number-by-a-1-digit-number-with-remainders | 2 | Warm-up 4 | quick | sym | Compare numbers345 354. Write <, > or =. |
| g2-make-decisions | 2 | Warm-up 3 | quick | pick | Place valueCircle the greater number. 409490 |
| g2-measure-capacity-and-volume-in-millilitres | 2 | Warm-up 3 | quick | pick | Order numbersWhich is greatest? Circle. 615651156 |
| g2-order-numbers-to-1000 | 5 | Check 5 | quick | sym | Write <, > or =. 476 467 |
| g2-order-numbers-to-1000 | 5 | Check 6 | quick | pick | Which is greatest? Circle. 234432324 |
| g2-order-numbers-to-1000 | 9 | I Do 2 | full | order | Order from smallest to greatest. 43534843884 , , , |
| g2-order-numbers-to-1000 | 12 | We Do 2 | line | order | Order from smallest to greatest. 50959095 , , |
| g2-order-numbers-to-1000 | 18 | Exit 1 | pill | order | Order from smallest to greatest. 412718429405 , , , |
| g2-order-numbers-to-1000 | 19 | Extra Practice 1 ★ | line | order | ★ Order from smallest to greatest. 670760607 , , |
| g2-order-numbers-to-1000 | 20 | Extra Practice 2 ★ | line | order | ★ Order from smallest to greatest. 516165561156 , , , |
| g2-order-numbers-to-1000 | 21 | Extra Practice 3 ★★ | line | order | ★★ Order from greatest to smallest. 384438348 , , |
| g2-order-numbers-to-1000 | 25 | Extra Practice 7 ★★★ | line | order | ★★★ Order from smallest to greatest. 90999990900 , , , |
| g2-order-numbers-to-1000 | 26 | Extra Practice 8 ★★ | line | filter | ★★ Circle all the numbers greater than 450. 405504499450540 |
| g3-compare-amounts-of-money | 5 | Check 5 | quick | sym | Write <, > or =. 651 372 |
| g3-compare-areas | 5 | Check 5 | quick | sym | 24 18. Write <, > or =. |
| g3-compare-decimals | 2 | Warm-up 3 | quick | sym | Place valueWrite < or >. 4,307 4,370 |
| g3-compare-decimals | 5 | Check 5 | quick | sym | Write < or >. 27 21 |
| g3-compare-decimals | 8 | I Do 1 | full | sym | Compare. Write < or >. 2.35 1.62 |
| g3-compare-decimals | 9 | I Do 2 | full | sym | Compare. Write < or >. 3.42 3.27 |
| g3-compare-decimals | 10 | I Do 3 | full | sym | Compare. Write < or >. 4.56 4.52 |
| g3-compare-decimals | 12 | We Do 2 | line | sym | Write >, < or =. 0.4 0.40 |
| g3-compare-decimals | 13 | We Do 3 | line | sym | Compare. Write < or >. 3.16 2.76 5.34 5.39 |
| g3-compare-decimals | 14 | You Do 1 ★ | line | sym | ★ Compare. Write < or >. 1.47 0.76 |
| g3-compare-decimals | 15 | You Do 2 ★★ | line | pick | ★★ Which number is the greatest? Circle it. a) 0.75b) 0.8c) 0.09d) 0.5 |
| g3-compare-decimals | 18 | Exit 1 | pill | sym | Write >, < or =. 0.43 0.6 7.04 7.09 0.4 0.40 |
| g3-compare-decimals | 19 | Extra Practice 1 ★ | line | sym | ★ Compare. Write < or >. 6.73 2.98 4.5 4.8 |
| g3-compare-decimals | 20 | Extra Practice 2 ★ | line | sym | ★ Write >, < or =. 0.63 0.7 0.4 0.40 0.5 0.29 |
| g3-compare-decimals | 21 | Extra Practice 3 ★★ | line | filter | ★★ Circle all the numbers greater than 2.5. 2.482.62.053.12.52 |
| g3-compare-decimals | 22 | Extra Practice 4 ★★ | line | tf | ★★ Circle True or False. Explain why. 0.5 < 0.72 True False 3.08 > 3.8 True False because |
| g3-compare-decimals | 24 | Extra Practice 6 | line | tf | True or false? 0.5 < 0.72. Explain why. 0.5 < 0.72 True False because |
| g3-compare-numbers-to-10000 | 5 | Check 6 | quick | pick | Circle the greater number. 352523 |
| g3-compare-numbers-to-10000 | 8 | I Do 1 | full | pick | Compare 2,500 and 3,400. Which is greater? is greater. |
| g3-compare-numbers-to-10000 | 9 | I Do 2 | full | sym | Compare 4,751 and 4,758. 4,751 4,758 |
| g3-compare-numbers-to-10000 | 11 | We Do 1 | full | sym | Write <, > or =. 5,718 5,518 |
| g3-compare-numbers-to-10000 | 13 | We Do 3 | line | words | Circle the words that make it true: 4,720 4,635 4,720 4,635 is less thanis greater than |
| g3-compare-numbers-to-10000 | 15 | You Do 1 ★ | line | sym | ★ Write <, > or =. 3,195 3,591 |
| g3-compare-numbers-to-10000 | 16 | You Do 2 ★★ | line | sym | ★★ Write <, > or =. 5,100 800 |
| g3-compare-numbers-to-10000 | 19 | Exit 1 | pill | sym | Write <, > or =. 3,867 3,876 |
| g3-compare-numbers-to-10000 | 19 | Exit 2 | pill | pick | Which is greater: 7,050 or 7,005? Explain how you know. is greater because |
| g3-compare-numbers-to-10000 | 20 | Extra Practice 1 ★ | line | sym | ★ Write <, > or =. 1,490 2,075 |
| g3-compare-numbers-to-10000 | 21 | Extra Practice 2 ★ | line | pick | ★ Circle the greater number. 6,2016,235 |
| g3-compare-numbers-to-10000 | 22 | Extra Practice 3 ★★ | line | tf | ★★ True or false? 4,512 > 4,521 TrueFalse |
| g3-divide-a-3-digit-number-by-a-1-digit-number | 2 | Warm-up 2 | quick | sym | Compare numbersWrite > or <. 435 453 |
| g3-fractions-on-a-number-line | 2 | Warm-up 4 | quick | pick | Place valueWhich is greater? Circle. 389398 |
| g3-multiples-of-3 | 2 | Warm-up 3 | quick | pick | Place valueWhich is greater? Circle. 468486 |
| g3-order-decimals | 5 | Check 5 | quick | sym | Write < or >. 6.19 4.76 |
| g3-order-decimals | 5 | Check 6 | quick | pick | Which is greater? Circle. 2.312.38 |
| g3-order-decimals | 5 | Check 7 | quick | pick | Which is the smallest? Circle. 257252207527 |
| g3-order-decimals | 8 | I Do 1 | full | order | Order in descending order. , , , |
| g3-order-decimals | 9 | I Do 2 | full | order | Order in ascending order. , , , |
| g3-order-decimals | 12 | We Do 3 | line | order | Order in descending order. , , , |
| g3-order-decimals | 13 | You Do 1 ★ | line | order | ★ Order in ascending order. , , , |
| g3-order-decimals | 15 | You Do 3 ★ | line | order | ★ Order in descending order. , , , |
| g3-order-decimals | 20 | Exit 1 | pill | order | Order in ascending order: 3.65, 6.53, 3.56, 5.63 , , , |
| g3-order-decimals | 20 | Exit 2 | pill | order | Order in descending order: 0.82, 0.28, 0.8 , , |
| g3-order-numbers-to-10000 | 5 | Check 7 | quick | pick | Circle the smallest number: 625, 1,400, 4,000 |
| g3-order-numbers-to-10000 | 9 | I Do 2 | full | order | Order the numbers from greatest to smallest. > > |
| g3-order-numbers-to-10000 | 11 | We Do 1 | full | pick | Circle the greatest number. 1,7003,8037,5005,270 |
| g3-order-numbers-to-10000 | 12 | We Do 2 | line | pick | Circle the smallest number. 2,3722,4002,0892,103 |
| g3-order-numbers-to-10000 | 14 | Extra Practice 2 | line | order | Order the numbers from smallest to greatest. < < < |
| g3-order-numbers-to-10000 | 16 | You Do 2 ★★ | line | order | ★★ Order the numbers from greatest to smallest. > > > |
| g3-order-numbers-to-10000 | 19 | Exit 1 | pill | order | Order the numbers from smallest to greatest. < < |
| g3-order-numbers-to-10000 | 19 | Exit 2 | pill | pick | Circle the greatest number. Explain how you know. 9,0999,9099,990 |
| g3-order-numbers-to-10000 | 22 | Extra Practice 3 ★ | line | pick | ★ Circle the greatest number. 4,3264,6324,263 |
| g3-order-numbers-to-10000 | 23 | Extra Practice 4 ★ | line | pick | ★ Circle the smallest number. 6,1806,1756,1906,241 |
| g4-compare-and-order-negative-numbers | 5 | Check 5 | quick | sym | 24 42. Write < > or = |
| g4-compare-and-order-negative-numbers | 5 | Check 7 | quick | pick | Circle the greatest: 35, 53, 5 |
| g4-compare-and-order-numbers-to-100000 | 5 | Check 5 | quick | sym | Write <, > or =. 3,562 3,526 |
| g4-compare-and-order-numbers-to-100000 | 5 | Check 6 | quick | pick | Greatest: 4,012, 7,345 or 3,562? |
| g4-compare-and-order-numbers-to-100000 | 8 | I Do 1 | full | sym | Compare. Write <, > or =. 22,566 22,421 |
| g4-compare-and-order-numbers-to-100000 | 9 | I Do 2 | full | sym | Compare. Write <, > or =. 7,996 21,253 |
| g4-compare-and-order-numbers-to-100000 | 10 | I Do 3 | full | order | Order from smallest to greatest. 3,2102,3022,213321 , , , |
| g4-compare-and-order-numbers-to-100000 | 11 | We Do 1 | full | sym | Compare. Write <, > or =. TTh, Th and H are the same. Tens: 1 and 7. 1 ten is less. 53,418 53,472 |
| g4-compare-and-order-numbers-to-100000 | 12 | We Do 2 | line | sym | Compare. Write <, > or =. 81,227 80,999 |
| g4-compare-and-order-numbers-to-100000 | 13 | We Do 3 | line | order | Order from greatest to smallest. 11,0225,109995,122 , , , |
| g4-compare-and-order-numbers-to-100000 | 16 | You Do 1 ★ | line | sym | ★ Write <, > or =. 45,312 45,321 |
| g4-compare-and-order-numbers-to-100000 | 17 | You Do 2 ★ | line | sym | ★ Write <, > or =. 96,121 96,211 |
| g4-compare-and-order-numbers-to-100000 | 18 | You Do 3 ★ | line | sym | ★ Write <, > or =. 726,189 725,189 |
| g4-compare-and-order-numbers-to-100000 | 20 | Exit 1 | pill | sym | Write <, > or =. 418,532 418,352 |
| g4-compare-and-order-numbers-to-100000 | 20 | Exit 2 | pill | order | Order from smallest to greatest. 9,00090890,000972 , , , |
| g4-compare-and-order-numbers-to-100000 | 23 | Extra Practice 3 ★★ | line | order | ★★ Order from smallest to greatest. 62,4106,24162,40164,210 , , , |
| g4-compare-and-order-numbers-to-100000 | 25 | Extra Practice 5 ★★ | line | filter | ★★ Circle all the numbers greater than 50,500. 50,05055,00050,49951,000 |
| g4-compare-and-order-numbers-to-100000 | 27 | Extra Practice 7 ★★★ | line | tf | ★★★ “32,011 > 31,520.” Circle True or False. Explain. True False because |
| g4-compare-and-order-numbers-to-1000000 | 8 | I Do 1 | full | sym | Compare. Write <, > or =. 110,010 102,320 |
| g4-compare-and-order-numbers-to-1000000 | 9 | I Do 2 | full | sym | Count the digits. Compare. 100,001 64,032 |
| g4-compare-and-order-numbers-to-1000000 | 10 | We Do 1 | full | sym | Write <, > or =. HTh and TTh are the same. Th: 2 and 6. 2 is less. 382,145 386,145 |
| g4-compare-and-order-numbers-to-1000000 | 11 | We Do 2 | line | sym | Write <, > or =. 477,380 477,308 |
| g4-compare-and-order-numbers-to-1000000 | 12 | We Do 3 | line | sym | Write <, > or =. 726,189 725,189 96,121 96,211 |
| g4-compare-and-order-numbers-to-1000000 | 13 | We Do 4 | line | order | Order from greatest to smallest. , , , |
| g4-compare-and-order-numbers-to-1000000 | 15 | You Do 1 ★ | line | sym | ★ Write <, > or =. 365,008 356,008 |
| g4-compare-and-order-numbers-to-1000000 | 16 | You Do 2 ★ | line | sym | ★ Write <, > or =. 52,400 52,040 8,999 10,000 |
| g4-compare-and-order-numbers-to-1000000 | 19 | Exit 1 | pill | sym | Write <, > or =. 538,204 538,402 87,650 87,560 |
| g4-compare-and-order-numbers-to-1000000 | 19 | Exit 2 | pill | order | Order from smallest to greatest: 50,500 · 5,550 · 55,000 , , |
| g4-compare-and-order-numbers-to-1000000 | 20 | Extra Practice 1 ★★ | line | order | ★★ Order from smallest to greatest. , , , |
| g4-compare-and-order-numbers-to-1000000 | 21 | Extra Practice 2 ★★ | line | pick | ★★ Which number is greatest? Circle. a) 99,999b) 100,010c) 100,001d) 10,100 |
| g4-compare-and-order-numbers-to-1000000 | 22 | Extra Practice 3 ★★ | line | tf | ★★ Circle True or False. 206,000 < 260,000 True False 54,321 > 543,210 True False 1,000,000 > 999,999 True Fal |
| g4-compare-calculations | 5 | Check 6 | quick | pick | Which is greater? Circle. 361261 |
| g4-customary-capacity-cups-pints-quarts-and-gallons | 2 | Warm-up 4 | quick | sym | DecimalsWrite <, > or =. |
| g4-efficient-division | 2 | Warm-up 3 | quick | pick | Place valueCircle the greater number. 508580 |
| g4-measure-angles-up-to-180 | 2 | Warm-up 3 | quick | pick | DecimalsWhich is greater? Circle. 0.450.5 |
| g4-multiply-and-divide-multiples-of-10-using-basic-facts-e-g-90-x-50-300-30 | 2 | Warm-up 2 | quick | sym | Place valueWrite <, > or =. |
| g4-numbers-to-1000000 | 23 | Extra Practice 4 ★★ | line | sym | ★★ Write < or >. 99,999 100,000 |
| g4-order-and-compare-any-decimals-with-up-to-3-decimal-places | 5 | Check 5 | quick | sym | Write < or >. 965 987 |
| g4-order-and-compare-any-decimals-with-up-to-3-decimal-places | 8 | I Do 1 | full | sym | Compare. Write < or >. 0.441 0.463 |
| g4-order-and-compare-any-decimals-with-up-to-3-decimal-places | 9 | I Do 2 | full | sym | Compare. Write < or >. 3.41 3.063 |
| g4-order-and-compare-any-decimals-with-up-to-3-decimal-places | 14 | You Do 1 ★ | line | sym | ★ Write >, < or =. 4.8 4.75 0.6 0.600 |
| g4-order-and-compare-any-decimals-with-up-to-3-decimal-places | 15 | You Do 2 ★ | line | pick | ★ Which number is greater? Circle it. 0.50.48 |
| g4-order-and-compare-any-decimals-with-up-to-3-decimal-places | 16 | You Do 3 ★ | line | sym | ★ Write >, < or =. 135.40 135.4 289.68 289.7 |
| g4-order-and-compare-any-decimals-with-up-to-3-decimal-places | 20 | Exit 1 | pill | sym | Write >, < or =. 2.7 2.55 46.30 46.3 |
| g4-order-and-compare-any-decimals-with-up-to-3-decimal-places | 20 | Exit 2 | pill | order | Order from smallest to greatest: 0.45, 0.654, 0.546, 0.405 , , , |
| g4-order-and-compare-any-decimals-with-up-to-3-decimal-places | 22 | Extra Practice 2 ★★ | line | tf | ★★ Circle True or False for each one. 0.09 > 0.1 True False 4.3 = 4.30 True False 0.25 < 0.205 True False |
| g4-order-and-compare-decimals-same-number-of-decimal-places | 5 | Check 5 | quick | sym | Write < or >. 26 41 |
| g4-order-and-compare-decimals-same-number-of-decimal-places | 5 | Check 7 | quick | order | Order from smallest: 52, 25, 205 |
| g4-order-and-compare-decimals-same-number-of-decimal-places | 8 | I Do 1 | full | sym | Compare. Write < or >. 0.712 0.199 |
| g4-order-and-compare-decimals-same-number-of-decimal-places | 9 | I Do 2 | full | sym | Compare. Write < or >. 0.814 0.816 |
| g4-order-and-compare-decimals-same-number-of-decimal-places | 11 | We Do 2 | line | order | Order the numbers in ascending order. , , , |
| g4-order-and-compare-decimals-same-number-of-decimal-places | 14 | You Do 1 ★ | line | sym | ★ Compare. Write < or >. 0.932 0.798 0.423 0.413 |
| g4-order-and-compare-decimals-same-number-of-decimal-places | 15 | You Do 2 ★★ | line | sym | ★★ Compare. Write < or >. 0.026 0.206 1.208 1.198 3.087 3.102 |
| g4-order-and-compare-decimals-same-number-of-decimal-places | 18 | Exit 1 | pill | sym | Write >, < or =. 0.756 0.719 0.4 0.40 |
| g4-order-and-compare-decimals-same-number-of-decimal-places | 18 | Exit 2 | pill | order | Order in ascending order: 0.379, 0.209, 0.693, 0.172 , , , |
| g4-order-and-compare-decimals-same-number-of-decimal-places | 19 | Extra Practice 1 ★ | line | pick | ★ Which number is greater? Circle it. 0.4580.406 |
| g4-order-and-compare-decimals-same-number-of-decimal-places | 20 | Extra Practice 2 ★ | line | sym | ★ Write >, < or =. 0.63 0.7 0.4 0.40 0.5 0.29 |
| g4-order-and-compare-decimals-same-number-of-decimal-places | 22 | Extra Practice 4 ★★ | line | pick | ★★ Which number is the greatest? Circle it. a) 0.719b) 0.791c) 0.917d) 0.197 |
| g4-order-and-compare-decimals-same-number-of-decimal-places | 23 | Extra Practice 5 ★★★ | line | pick | ★★★ Which is greater, 0.565 or 0.556? Explain how you know. 0.5650.556 |
| g4-round-to-the-nearest-10-100-or-1000 | 2 | Warm-up 3 | quick | sym | Compare numbers72,160 71,980 |
| g5-add-and-subtract-decimals | 5 | Check 7 | quick | pick | Which is greater? Circle. 0.50.45 |
| g5-compare-and-order-any-integers | 5 | Check 6 | quick | pick | Greatest: 96,211, 96,121 or 92,611? |
| g5-compare-and-order-any-integers | 9 | I Do 2 | full | sym | Compare. Write <, > or =. 247,612 247,162 |
| g5-compare-and-order-any-integers | 11 | We Do 1 | full | sym | Compare. Write <, > or =. M and HTh: the same. TTh: 8 and 2. 8 is more. 4,682,150 4,627,903 |
| g5-compare-and-order-any-integers | 12 | We Do 2 | line | sym | Compare. Write <, > or =. 3,218,000 399,875 |
| g5-compare-and-order-any-integers | 16 | You Do 1 ★ | line | sym | ★ Write <, > or =. 726,189 725,189 |
| g5-compare-and-order-any-integers | 17 | You Do 2 ★ | line | sym | ★ Write <, > or =. 96,121 96,211 |
| g5-compare-and-order-any-integers | 18 | You Do 3 ★ | line | sym | ★ Write <, > or =. 4,597,093 4,597,093 |
| g5-compare-and-order-any-integers | 20 | Exit 1 | pill | sym | Write <, > or =. 3,218,000 3,281,000 |
| g5-compare-and-order-any-integers | 22 | Extra Practice 2 ★★ | line | filter | ★★ Circle all the numbers greater than 2,500,000. 2,050,0002,500,001999,9993,000,000 |
| g5-compare-and-order-any-integers | 23 | Extra Practice 3 ★★ | line | pick | ★★ Which is the smallest? Circle it. a) 1,010,101b) 1,001,110c) 1,100,011 |
| g5-consolidation-of-arithmetic | 2 | Warm-up 3 | quick | pick | DecimalsWhich is greater? Circle. 0.450.405 |
| g5-equivalent-fractions-on-a-number-line | 2 | Warm-up 4 | quick | sym | DecimalsCompare. 0.6 0.58 |
| g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern | 2 | Warm-up 2 | quick | sym | Compare decimalsWrite < or >. 2.47 2.5 |
| g5-numbers-to-1000000 | 23 | Extra Practice 4 ★★ | line | sym | ★★ Write < or >. 409,999 410,000 |
| g5-primes-to-100 | 2 | Warm-up 3 | quick | pick | DecimalsCircle the smallest. 0.50.450.54 |
| g5-read-and-write-numbers-to-10000000 | 2 | Warm-up 4 | quick | pick | DecimalsWhich is greater? Circle. 0.450.5 |
| g5-round-decimals | 2 | Warm-up 2 | quick | sym | Compare decimalsWrite <, > or =. 289.68 289.7 |
| g5-use-ratio-language | 2 | Warm-up 4 | quick | pick | DecimalsCircle the greater number. 0.80.75 |
| k-compare-any-two-numbers | 14 | Extra Practice 1 | line | tf | Which is true? Circle it. a) 51 < 24b) 51 > 24c) 51 = 24 |
| k-compare-numbers-with-the-same-number-of-tens | 23 | Extra Practice 1 ★★★ | line | filter | ★★★ Circle all the numbers that make it true. 63 < 65616862 |
| k-recognise-notes-us-dollars-cents | 5 | Check 7 | quick | pick | Circle the smaller number: 50 or 10. |
| g3-compare-numbers-to-10000 | 12 | We Do 2 | line | filter | Circle all the numbers that are greater than 4,500. 7,0003,9604,4999854,526 |
| g3-tenths-as-decimals | 26 | Extra Practice 6 ★★★ | line | order | ★★★ Order from smallest to greatest. 0.7 0.2 0.9 0.4 , , , |
| g4-compare-and-order-numbers-to-100000 | 15 | Extra Practice 2 | line | pick | Which is greater? Circle it. a) A: 30,500b) B: 38,890 |
| g4-order-and-compare-any-decimals-with-up-to-3-decimal-places | 21 | Extra Practice 1 ★★ | line | filter | ★★ Which number is less than 0.7? Circle it. a) 0.71b) 0.698c) 0.8d) 0.70 |
