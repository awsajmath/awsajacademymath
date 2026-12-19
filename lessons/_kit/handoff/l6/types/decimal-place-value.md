# decimal-place-value: the problems (L6 type 26)

186 problems in 41 lessons (G3 71, G4 54, G5 61; line 80, quick 65, full 25, pill 16). Kinds: units 37, pic 34, compose 28, value 22, part 17, flex 11, fromExp 9, draw 7, n2w 6, expfrac 5, w2n 4, digit 3, pickPlace 2, counts 1. Built 18 Dec by the L6 builder on top of area-rectangles (05e48f5543) as 163; Fable design check (/tmp/review-dec/REPORT.md, at 54817816a6) fixed 18 Dec on top of 0ecada7a4e: 13 faults, the G3 flex ruling, the design recommendations and 23 new claims (163 to 186). Each grade dumped on its own and diffed against /tmp/areafix/{k,g1..g5}.json (all 19,798): only decimal-place-value problems changed (65 with new steps) and 23 None to decimal-place-value; no other type changed, no times-table-array (HOLD) problem claimed. No L5 Write it yet.

## Rules
- Grades 3-5 only. The template sits last in cpa_types.js, so it only claims problems no other type holds.
- Make it: place value counters labeled 10, 1, 0.1, 0.01, 0.001 on a T O . t h th chart, the card's own counters when it has them ("Take place value counters. Make the same as the card."). A hundred square (a column for each tenth, a small square for each hundredth) or a 10-part strip where the problem is tenths and hundredths of 1. Exchange: ring each 10 and exchange for 1 of the next place (13 tenths, 26 hundredths, 10 thousandths), or exchange 1 tenth for 10 hundredths when taking away in a flexible partition.
- See it: the place value chart with the decimal point (r 8, at digit mid-height, same as compare-multi-digit), digits, a gold 0 in an empty column ("The 0 holds the place."; a 0 at the end: "No hundredths. A 0 at the end changes nothing."), the expanded form (3 + 0.4 + 0.05) or the card's part-whole model. Compose and fromExp (line, full, pill): dashed empty boxes while the digits are written, the digits only in the last step's chart.
- Counters use the cards' colors (10 gold, 1 red, 0.1 pink, 0.01 purple, 0.001 light teal with dark labels), labels 11 px or more; more than 9 in a column go in groups of 10 (two rows of 5, a gap between groups) so the counters stay big; the decimal point sits on the bottom line between the ones and the tenths, as the cards draw it. Exchanges show an after picture (1 counter in the next column, the rest left).
- Kinds:
  - pic: the number on the card's chart (counters, white or dark labels; digit charts), "Complete the sentences. Tens: Ones: ... The number is", "Write the missing zero.", "Circle the decimal the counters show."
  - compose: "Write 7 tenths as a decimal.", "Write the number: 5 tens, 0 ones, 3 tenths, 8 hundredths.", mixed order (6 hundredths and 8 tenths, kept in the card's order), counts over 9 with an exchange, pick from options.
  - fromExp: "5 + 0.3 + 0.008 =", part-whole models with the parts given.
  - part: "Partition 8.75 into 3 parts.", "Write 4.62 in expanded form. 4.62 = + +", "0.36 = + 0.06", "36.205 = 30 + 6 + + 0.005", part-whole models with the whole given.
  - flex: "Partition 0.35 in 2 ways.", "0.137 = 0.1 + 0.02 +", "? + 0.16 = 0.86", two part-whole models side by side: Make it takes the known parts away (counters crossed out). See it, G3 wholes under 1 (Fable ruling): shade the whole on a hundred square, ring the known part, count the shaded squares not in the ring. G3 1.53 and 2.78, and G4-G5: the chart (whole, known parts under it, a thick line, an empty dashed row for what is left), take away column by column (exchange when a column runs out). The missing part is counted, never said.
  - value / digit: "What is the value of the 5 in 6.51?", "Write the value of the 4 in each number.", "Write the value of each digit in 43.027.", "Write the tenths digit in 8.63.", "Which digit of 19.08 is in the hundredths place?"
  - units: "1 tenth = hundredths", "0.6 = hundredths", "Write 7 tenths as hundredths.", "How many hundredths are in 0.73?", "10 hundredths = tenth", "26 hundredths as tenths and hundredths", "13 tenths ... Exchange", "3.1 = tenths" (bars of 10 tenths), "Count the thousandths. 10 thousandths = hundredth".
  - n2w / w2n / expfrac: "Write 0.456 in word form and in expanded form.", "Circle the word form of 0.7.", "Write the number: nine and forty-two thousandths.", "7.462 = 7 × 1 + 4 × 1/10 + × 1/100 + × 1/1000" (and words).
  - draw: "Draw counters to show 0.24.", "Write 1.057 in the chart."
  - counts: "Write 4.27 in ones, tenths and hundredths." (each digit with its column name).
  - units also: "0.5 = tenths", "0.34 = 3 tenths and hundredths" (read the digit in that column), "10 hundredths = 1 tenth, 10 tenths or 1 whole?" and "10 tenths: is it 0.10 or 1?" (the ring goes to the next column; circle), "Complete. 10 counters make 1 counter to the left. 10 thousandths = hundredth ..." (first fact in full, then "Do the same for"), "Tiny counts 87 hundredths one by one. Exchange 10 hundredths for 1 tenth." (a narrative, not a claim).
  - fromExp also: fraction sums "Write the sum as a decimal. 7/10 + 3/100 + 9/1000 =" ("7/10 is 7 tenths ..."), "Write 7/10 as a decimal."; w2n also "Write 4 and 27 hundredths as a decimal."
- Quick (Warm-up, Check): See it only, one step.
- Never the answer before the last step; no step starts with "So" (like place-value-3-4-digit, See it has no So line). Values are said as how to write them ("0, the decimal point, a 0 for the tenths, then the digit"), never the value asked for. Numbers come from the problem text or the card's picture, never the key; every claimed problem was read against its key.
- Money (riyals, dirhams) is left to count-money: no problem with riyals, QR, dh or dirhams is claimed.
- "10 tenths = one" style items (n = 10): the steps say where the ring goes ("The ring goes to the ones column."), not "1 one", before the last step.

## Left out (declined)
- Fraction sums and "Write 7/10 as a decimal." were wrongly listed here as held by fraction-decimal-percent; they were untyped, and are claimed now (fromExp and compose with fraction parts). Still declined: g3-tenths-as-decimals youdo-1 ("Complete." with a 2/10 card and a second item the card read does not show).
- Compare, order, greatest, round, number lines, number tracks, sequences, "halfway", arrow and interval problems: compare-multi-digit, rounding, number-line-position, count-sequence.
- "Write the two parts." with counters (several right answers per slide), "Which chart shows 1.2? Circle A or B.", "Circle all that ...", "true or false", "says", "Use each card once" and other reasoning items.
- "How many tenths are in 0.73?" (the key wants whole tenths only), "0.016 = thousandths", "0.48 = 0.4 and hundredths", "Partition 0.348 in 2 ways" (one canonical with 2 blanks and one flexible: the mixed steps do not fit), "Which column is worth 0.01?".
- Shaded hundred squares and bars on the card ("shaded" items): the card's own picture is not read yet.
- Possible but left (do not fit cleanly): g4-decimals-up-to-2-decimal-places wedo-0 and wedo-1 ("83 hundredths = 80 hundredths + hundredths 0.83 = tenths and hundredths": two different facts per card), g3-tenths-on-a-place-value-chart ido-0 (two charts, 42 and 4.2: the card read takes one chart).
- Whole-number gap items for another type (left, as the check says): g3-tenths-on-a-place-value-chart pre-1 ("10 ones make 1 ten, 1 hundred or 1 tenth?") and pre-2 ("In 42, what is the 4 worth: 4, 40 or 400?").

## Doubtful
- Resolved by the design check: "Count the thousandths in 0.001s" with 1 counter stays; G3 Make it keeps counters (the cards use them); multi-number value items keep "find the 4. Which column is it in?" after the first in full.
- n = 10 unit facts ("10 thousandths = hundredth"): the after picture shows the 1 new counter at the last Make it step, and the See it step says where the ring goes. The answer (1) is what the student counts; Fable may want another look.

## Design check fixes (18 Dec, on 0ecada7a4e)
1. "1 one = tenths" (5 quick): "This strip is 1 whole. Each part is 1 tenth. Count the parts." (full See it too: "This bar is 1 whole. Each part is 1 tenth." / "Count the parts."; Make it "Exchange it for tenth counters with the same value.").
2. Two-digit counts (45, 23, 12 hundredths): "10 hundredths make 1 tenth. Write the tenths, then the hundredths left. Write 0 for no ones." (full: "Write each count after the exchange in its column.").
3. Value of a digit (line, pill): "Find the 3. Circle its column. Read the heading." (the picture rings the column), then the how-to-write step.
4. Words to number: the exchange step rings the groups of 10 (picture), the count step shows the after picture; See it "write 15 so the last digit is in the hundredths column", "Write 0 in the empty place after the point." only when a place is empty (9.042).
5. "Write 7 tenths as hundredths": "Count the hundredths counters: in 10s." (no "then 1s" when there are none).
6. "0.004 + 0.3": "Do the same for 0.004 + 0.3. Start with the biggest place. Write 0 in an empty column."
7. A 0 at the end (4.20): "No hundredths. A 0 at the end changes nothing." Also: an empty tenths after the point in 0.0x is now written as a 0 that holds the place.
8. "Circle 6 hundredths": the quick step ends "Circle that number."
9. "Write 4.09 in words": "Do not say a 0 at the front." (n2w, expfrac words and quick).
10. Legibility: labels 11 px or more, counters r 16 to 17, groups of 10 as two rows of 5 (see Rules).
11. Decimal point on counter charts: on the bottom line, as the cards draw it.
12. 43.027 each digit: step 2 circles each digit (gold circles); the 36-word step split into "Before the point: ..." / "After the point: write 0 and the decimal point." / "Then write a 0 for each empty place, then the digit."
13. Fraction sums: claimed (see Left out).
- G3 flex ruling: hundred square, ring the known part, count the rest (wholes under 1); chart kept for 1.53, 2.78 and G4.
- Recommendations: card colors; the long "each empty place" step split into short steps everywhere (part, n2w expanded form); dashed empty row in the flex chart; after picture for exchange Make it (units and compose); "Each column is 10 hundredths." dropped from quick hundred square steps; dashed boxes until the last step in compose and fromExp.
- Card reading: chips with "a) 63" letters are read without the letter; part-whole models side by side in <g transform="translate(...)"> groups are read as 2 models.
- New claims (23): the report's Belong list (g5-place-value-within-1 ido-0, wedo-0, ido-1, pre-1, pre-2; g5-multiply-decimals-by-integers pre-2; g5-divide-any-fraction-by-an-integer warm-3; g5-solve-problems-with-coordinates warm-3; g4-thousandths-as-fractions pre-0; g5-add-and-subtract-decimals pre-1; g3-hundredths-on-a-place-value-chart ido-2; g3-tenths-on-a-place-value-chart youdo-3; g4-thousandths-as-decimals youdo-1; g4-equivalent-fractions-and-decimals-hundredths youdo-7; g3-tenths-as-decimals exit-1), Possible that fit cleanly (g3-flexibly-partition-decimals wedo-3 and youdo-3; g4-decimals-up-to-2-decimal-places wedo-3), fault 13 (g4-thousandths-as-decimals wedo-2, exit-0, youdo-4; g5-read-and-write... pre-0), and g5-place-value-integers-and-decimals youdo-4 ("Which number has 6 thousandths?", the same kind as wedo-3, freed by the chip fix).

## Checks
- node --check; python3 lessons/_kit/publish.py --check (bundles up to date).
- jsdom dumps, one grade at a time, at /tmp/decfix/{k,g1,g2,g3,g4,g5}.json, diffed against /tmp/areafix/{k,g1..g5}.json (state at 0ecada7a4e), all 19,798: 23 None to decimal-place-value, 65 decimal-place-value problems with new steps, nothing else changed. Every changed and new step read. Rule scan of all 186: no "So" start, no dashes, no swap/regroup/trade/borrow/carry, no UK spelling. Browser tests not run (no Chromium here).
- Mockups (before/after, resvg): /mnt/project-files/wrm-l6-l5/mockups/decimal-place-value/ (33 PNGs, re-rendered 18 Dec after the fixes).

## The problems
| lesson | slide | part | mode | kind | problem |
|---|---|---|---|---|---|
| g3-compare-decimals | 5 | Check 6 | quick | value | What is the value of the 5 in 6.51? 5, 0.5 or 0.05? |
| g3-compare-decimals | 5 | Check 7 | quick | compose | 4 ones, 2 tenths, 3 hundredths. Write the number. |
| g3-divide-a-1-digit-number-by-10 | 5 | Check 6 | quick | units | 1 one = tenths |
| g3-divide-a-1-or-2-digit-number-by-100 | 5 | Check 7 | quick | compose | Write 7 hundredths as a decimal. |
| g3-divide-a-2-digit-number-by-10 | 5 | Check 7 | quick | units | 1 one = tenths |
| g3-flexibly-partition-decimals | 2 | Warm-up 2 | quick | compose | Decimals2 ones, 0 tenths, 6 hundredths = |
| g3-flexibly-partition-decimals | 5 | Check 7 | quick | units | How many hundredths are in 0.73? |
| g3-flexibly-partition-decimals | 11 | We Do 1 | full | flex | Partition 0.35 in 2 ways. |
| g3-flexibly-partition-decimals | 12 | We Do 2 | line | flex | Partition 0.52 in 2 ways. |
| g3-flexibly-partition-decimals | 14 | We Do 4 | line | flex | Complete each part-whole model. |
| g3-flexibly-partition-decimals | 16 | You Do 2 ★★ | line | flex | ★★ Complete each part-whole model. |
| g3-flexibly-partition-decimals | 17 | You Do 3 ★★★ | line | flex | ★★★ Find the missing numbers. |
| g3-flexibly-partition-decimals | 19 | Exit 2 | pill | flex | Find the missing number. |
| g3-flexibly-partition-decimals | 21 | Extra Practice 2 ★ | line | flex | ★ Partition 0.74 in 2 ways. |
| g3-flexibly-partition-decimals | 22 | Extra Practice 3 ★★ | line | flex | ★★ Find the missing numbers. |
| g3-flexibly-partition-decimals | 23 | Extra Practice 4 ★★ | line | flex | ★★ Find the missing numbers. |
| g3-hundredths-as-decimals | 13 | We Do 3 | line | pic | Circle the decimal the counters show. 0.410.140.5 |
| g3-hundredths-as-decimals | 20 | Exit 2 | pill | part | Partition 0.36 into tenths and hundredths. 0.36 = + 0.06 |
| g3-hundredths-on-a-place-value-chart | 5 | Check 5 | quick | units | How many hundredths make 1 tenth? |
| g3-hundredths-on-a-place-value-chart | 5 | Check 6 | quick | compose | Write 8 tenths as a decimal. |
| g3-hundredths-on-a-place-value-chart | 5 | Check 7 | quick | compose | Write 7 hundredths as a decimal. |
| g3-hundredths-on-a-place-value-chart | 8 | I Do 1 | full | pic | Write the number shown on the place value chart. The number is |
| g3-hundredths-on-a-place-value-chart | 9 | I Do 2 | full | pic | The tenths are empty. Write the number. The number is |
| g3-hundredths-on-a-place-value-chart | 10 | I Do 3 | full | units | Tiny counts 87 hundredths one by one. Exchange 10 hundredths for 1 tenth. tenths and 7 hundredths 87 hundredth |
| g3-hundredths-on-a-place-value-chart | 12 | We Do 2 | line | draw | Draw counters to show 0.24. tenths hundredths |
| g3-hundredths-on-a-place-value-chart | 13 | We Do 3 | line | part | Complete the part-whole model. |
| g3-hundredths-on-a-place-value-chart | 14 | We Do 4 | line | units | Write 7 tenths as hundredths. hundredths |
| g3-hundredths-on-a-place-value-chart | 15 | You Do 1 ★ | line | pic | ★ Write the number. |
| g3-hundredths-on-a-place-value-chart | 16 | You Do 2 ★ | line | pic | ★ Write the number. |
| g3-hundredths-on-a-place-value-chart | 17 | You Do 3 ★ | line | pic | ★ Write the number. Use a 0 for the empty place. |
| g3-hundredths-on-a-place-value-chart | 18 | You Do 4 ★★ | line | draw | ★★ Draw counters to show 1.72. |
| g3-hundredths-on-a-place-value-chart | 19 | You Do 5 ★★ | line | part | ★★ Complete the part-whole model. |
| g3-hundredths-on-a-place-value-chart | 20 | You Do 6 ★★ | line | units | ★★ Write 2 tenths as hundredths. hundredths |
| g3-hundredths-on-a-place-value-chart | 21 | You Do 7 ★★★ | line | units | ★★★ Write 26 hundredths as tenths and hundredths. tenths hundredths |
| g3-hundredths-on-a-place-value-chart | 23 | Exit 1 | pill | pic | Write the number. |
| g3-hundredths-on-a-place-value-chart | 23 | Exit 2 | pill | units | Write 7 tenths and 4 hundredths as hundredths. hundredths |
| g3-partition-decimals | 5 | Check 6 | quick | value | What is the 6 worth in 0.06? |
| g3-partition-decimals | 5 | Check 7 | quick | units | 1 tenth = hundredths |
| g3-partition-decimals | 8 | I Do 1 | full | pic | Write the number. |
| g3-partition-decimals | 9 | I Do 2 | full | pic | Write the number. |
| g3-partition-decimals | 10 | I Do 3 | full | part | Complete the part-whole model. |
| g3-partition-decimals | 12 | We Do 2 | line | pic | Write the number. Use a zero. |
| g3-partition-decimals | 13 | We Do 3 | line | fromExp | Complete the part-whole model. |
| g3-partition-decimals | 14 | Extra Practice 1 | line | part | Partition 8.75 into 3 parts. |
| g3-partition-decimals | 15 | You Do 1 ★ | line | pic | ★ Write the number. |
| g3-partition-decimals | 16 | You Do 2 ★★ | line | pic | ★★ Write the missing zero. Then write the number. |
| g3-partition-decimals | 17 | You Do 3 ★★★ | line | part | ★★★ Complete the part-whole model. |
| g3-partition-decimals | 19 | Exit 1 | pill | part | Partition 3.45 into ones, tenths and hundredths. |
| g3-partition-decimals | 21 | Extra Practice 2 ★ | line | pic | ★ Write the number. |
| g3-partition-decimals | 22 | Extra Practice 3 ★ | line | value | ★ Write the value of the 3 in 6.31. |
| g3-partition-decimals | 23 | Extra Practice 4 ★★ | line | fromExp | ★★ Complete the part-whole model. |
| g3-partition-decimals | 24 | Extra Practice 5 ★★ | line | part | ★★ Complete the part-whole model. |
| g3-partition-decimals | 26 | Extra Practice 7 | line | compose | Write the number: 3 ones, 0 tenths, 4 hundredths. |
| g3-round-to-the-nearest-whole-number | 2 | Warm-up 2 | quick | compose | TenthsWrite 7 tenths as a decimal. |
| g3-round-to-the-nearest-whole-number | 5 | Check 7 | quick | digit | What is the tenths digit in 6.7? |
| g3-tenths-as-decimals | 24 | Extra Practice 4 ★★ | line | compose | ★★ Which is 3 tenths? Circle one. 30.3300.03 |
| g3-tenths-as-decimals | 27 | Extra Practice 7 | line | units | 10 tenths: is it 0.10 or 1? Circle one. 0.101 |
| g3-tenths-on-a-number-line | 2 | Warm-up 2 | quick | compose | TenthsWrite 2 ones and 3 tenths as a decimal. |
| g3-tenths-on-a-number-line | 5 | Check 7 | quick | compose | 3 tenths as a decimal |
| g3-tenths-on-a-place-value-chart | 5 | Check 5 | quick | compose | Write 7 tenths as a decimal. |
| g3-tenths-on-a-place-value-chart | 9 | I Do 2 | full | pic | Complete the sentences. There are ones and tenths. The number is . |
| g3-tenths-on-a-place-value-chart | 10 | We Do 1 | full | pic | Complete the sentences. There are ones and tenths. The number is . |
| g3-tenths-on-a-place-value-chart | 13 | Extra Practice 2 | line | pic | The chart shows digits. Complete. ones and tenths The number is . |
| g3-tenths-on-a-place-value-chart | 14 | You Do 1 ★ | line | pic | ★ Complete the sentences. There are ones and tenths. The number is . |
| g3-tenths-on-a-place-value-chart | 15 | You Do 2 ★★ | line | compose | ★★ Which number has 6 ones and 3 tenths? Circle it. a) 63b) 6.3c) 3.6d) 0.6 |
| g3-tenths-on-a-place-value-chart | 18 | Exit 1 | pill | pic | Write the number. The number is . |
| g3-tenths-on-a-place-value-chart | 21 | Extra Practice 3 ★ | line | pic | ★ Write the number. The number is . |
| g3-tenths-on-a-place-value-chart | 22 | Extra Practice 4 ★ | line | draw | ★ Draw counters to show 3.2. |
| g3-tenths-on-a-place-value-chart | 24 | Extra Practice 6 ★★ | line | units | ★★ There are 13 tenths. Exchange 10 tenths for 1 one. Complete. There are one and tenths. The number is . |
| g3-write-money-using-decimals | 5 | Check 6 | quick | compose | Write 45 hundredths as a decimal. |
| g3-write-money-using-decimals | 5 | Check 7 | quick | compose | Write 3 tenths and 2 hundredths as a decimal. |
| g4-add-decimals-with-different-numbers-of-decimal-places | 5 | Check 7 | quick | units | 10 tenths make how many ones? |
| g4-add-decimals-with-the-same-number-of-decimal-places | 5 | Check 6 | quick | value | What is the 4 in 1.45 worth: 4, 0.4 or 0.04? |
| g4-add-decimals-with-the-same-number-of-decimal-places | 5 | Check 7 | quick | units | 10 hundredths = tenth |
| g4-decimal-sequences | 5 | Check 7 | quick | units | 0.7 = hundredths |
| g4-decimals-up-to-2-decimal-places | 5 | Check 6 | quick | units | 10 tenths = whole |
| g4-decimals-up-to-2-decimal-places | 5 | Check 7 | quick | compose | Write 7 tenths as a decimal. |
| g4-decimals-up-to-2-decimal-places | 9 | I Do 2 | full | pic | Write the number on the chart. ones, tenths, hundredths The number is |
| g4-decimals-up-to-2-decimal-places | 13 | We Do 4 | line | pickPlace | Which number has 5 in the tenths? Circle it. a) 53b) 5.3c) 0.53d) 0.35 |
| g4-decimals-up-to-2-decimal-places | 14 | You Do 1 ★ | line | pic | ★ Write the number on the chart. The number is |
| g4-decimals-up-to-2-decimal-places | 18 | Exit 1 | pill | compose | Write the number: 0 ones, 5 tenths and 6 hundredths. The number is |
| g4-decimals-up-to-2-decimal-places | 18 | Exit 2 | pill | value | What is the value of the 7 in 3.07? The value is |
| g4-decimals-up-to-2-decimal-places | 20 | Extra Practice 2 ★ | line | compose | ★ Complete. 3 tenths and 5 hundredths = 6 hundredths and 8 tenths = |
| g4-decimals-up-to-2-decimal-places | 21 | Extra Practice 3 ★★ | line | value | ★★ Write the value of the 4 in each number. 14.8: 8.04: 42.03: |
| g4-efficient-strategies-for-adding-and-subtracting-decimals | 5 | Check 5 | quick | part | 2.3 = 2 + |
| g4-equivalent-fractions-and-decimals-hundredths | 5 | Check 7 | quick | digit | Which digit of 19.08 is in the hundredths place? Circle. 089 |
| g4-equivalent-fractions-and-decimals-hundredths | 25 | Extra Practice 5 ★★★ | line | counts | ★★★ Write 4.27 in ones, tenths and hundredths. ones tenths hundredths |
| g4-order-and-compare-any-decimals-with-up-to-3-decimal-places | 2 | Warm-up 2 | quick | value | DecimalsWrite the value of the 5 in 2.035. |
| g4-order-and-compare-any-decimals-with-up-to-3-decimal-places | 5 | Check 6 | quick | units | Write the number of hundredths in 0.3. |
| g4-order-and-compare-any-decimals-with-up-to-3-decimal-places | 5 | Check 7 | quick | value | Write the value of the 6 in 0.463. |
| g4-order-and-compare-decimals-same-number-of-decimal-places | 2 | Warm-up 2 | quick | compose | DecimalsWrite 9 thousandths as a decimal. |
| g4-order-and-compare-decimals-same-number-of-decimal-places | 5 | Check 6 | quick | digit | Write the tenths digit in 8.63. |
| g4-subtract-decimals-with-different-numbers-of-decimal-places | 5 | Check 7 | quick | units | 0.1 = hundredths |
| g4-subtract-decimals-with-the-same-number-of-decimal-places | 5 | Check 5 | quick | units | 1 one = tenths |
| g4-subtract-decimals-with-the-same-number-of-decimal-places | 5 | Check 6 | quick | units | 1 tenth = hundredths |
| g4-thousandths-as-decimals | 5 | Check 5 | quick | compose | Write 23 hundredths as a decimal. |
| g4-thousandths-as-decimals | 5 | Check 6 | quick | units | 10 hundredths = tenth |
| g4-thousandths-as-decimals | 5 | Check 7 | quick | value | What is the 4 worth in 0.34? |
| g4-thousandths-as-decimals | 8 | I Do 1 | full | pic | Write the number on the chart. The decimal is |
| g4-thousandths-as-decimals | 10 | We Do 1 | full | part | Partition 0.137. Complete. 0.137 = 0.1 + + |
| g4-thousandths-as-decimals | 11 | We Do 2 | line | flex | Partition 0.137 another way. Complete. 0.137 = 0.1 + 0.02 + |
| g4-thousandths-as-decimals | 12 | We Do 3 | line | fromExp | Write the sum as a decimal. 7/10 + 3/100 + 9/1000 = |
| g4-thousandths-as-decimals | 14 | You Do 1 ★ | line | pic | ★ Write the number on the chart. The decimal is |
| g4-thousandths-as-decimals | 15 | You Do 2 ★ | line | compose | ★ Which decimal is 1 thousandth? Circle it. a) 0.1b) 0.01c) 0.001d) 1,000 |
| g4-thousandths-as-decimals | 16 | You Do 3 ★ | line | fromExp | ★ Complete. 0.5 + 0.06 + 0.008 = 0.004 + 0.3 = |
| g4-thousandths-as-decimals | 20 | Exit 1 | pill | fromExp | Write the sum as a decimal. 6/10 + 2/100 + 5/1000 = |
| g4-thousandths-as-decimals | 20 | Exit 2 | pill | compose | Write the number: 2 ones, 4 tenths and 2 thousandths. The number is |
| g4-thousandths-as-decimals | 21 | Extra Practice 1 ★★ | line | fromExp | ★★ Write each sum as a decimal. 2 + 7/100 + 1/1000 = 2/10 + 7/1000 = |
| g4-thousandths-as-decimals | 22 | Extra Practice 2 ★★ | line | expfrac | ★★ Complete the expanded form of 7.462. Then write 7.462 in words. 7.462 = 7 × 1 + 4 × 1/10 + × 1/100 + × 1/10 |
| g4-thousandths-as-fractions | 5 | Check 5 | quick | units | 10 hundredths = 1 tenth, 10 tenths or 1 whole? |
| g4-thousandths-on-a-place-value-chart | 5 | Check 5 | quick | pic | What number is on the chart? |
| g4-thousandths-on-a-place-value-chart | 5 | Check 6 | quick | units | 1 tenth = hundredths |
| g4-thousandths-on-a-place-value-chart | 5 | Check 7 | quick | value | What is the 7 worth in 3.07? |
| g4-thousandths-on-a-place-value-chart | 8 | I Do 1 | full | pic | Write the number on the chart. The number is |
| g4-thousandths-on-a-place-value-chart | 9 | I Do 2 | full | pic | Write the number. Look at the empty column. The number is |
| g4-thousandths-on-a-place-value-chart | 10 | We Do 1 | full | units | Count the thousandths. Complete. 10 thousandths = hundredth The number is |
| g4-thousandths-on-a-place-value-chart | 13 | Extra Practice 1 | line | draw | Draw counters to show 0.508. |
| g4-thousandths-on-a-place-value-chart | 14 | You Do 1 ★ | line | pic | ★ Write the number on the chart. The number is |
| g4-thousandths-on-a-place-value-chart | 15 | You Do 2 ★ | line | compose | ★ Write the number: 5 tenths and 7 thousandths. The number is |
| g4-thousandths-on-a-place-value-chart | 16 | You Do 3 ★★ | line | flex | ★★ Partition 0.235 in 2 ways. Complete. 0.235 = 0.2 + 0.03 + 0.235 = 0.2 + + 0.015 |
| g4-thousandths-on-a-place-value-chart | 19 | Exit 1 | pill | compose | Write the number: 6 tenths and 3 thousandths. The number is |
| g4-thousandths-on-a-place-value-chart | 21 | Extra Practice 2 ★ | line | draw | ★ Write 1.057 in the chart. One digit in each column. |
| g4-thousandths-on-a-place-value-chart | 23 | Extra Practice 4 ★★ | line | value | ★★ Write the value of the 6 in each number. 0.006: 2.165: 6.34: |
| g4-use-known-facts-to-add-and-subtract-decimals-within-1 | 5 | Check 5 | quick | value | In 0.34, what is the 3 worth? |
| g4-use-known-facts-to-add-and-subtract-decimals-within-1 | 5 | Check 6 | quick | units | How many hundredths make 1 tenth? |
| g5-add-and-subtract-decimals | 5 | Check 5 | quick | units | 3.1 = tenths |
| g5-add-and-subtract-decimals | 5 | Check 6 | quick | units | 10 hundredths = 1 : one, tenth or ten? |
| g5-divide-any-fraction-by-an-integer | 2 | Warm-up 4 | quick | w2n | DecimalsWrite 4 and 27 hundredths as a decimal. |
| g5-divide-by-10-100-and-1000 | 5 | Check 6 | quick | value | What is the 6 worth in 5.06? 6, 0.6 or 0.06? |
| g5-divide-by-a-decimal | 5 | Check 7 | quick | units | 2.4 = tenths |
| g5-divide-decimals-by-integers | 5 | Check 6 | quick | units | 1 one = tenths |
| g5-fractions-as-division | 5 | Check 6 | quick | units | 1 one = tenths |
| g5-multiply-by-10-100-and-1000 | 5 | Check 6 | quick | value | What is the 4 worth in 2.41? 4, 0.4 or 0.04? |
| g5-multiply-decimals-by-decimals | 5 | Check 6 | quick | compose | 12 hundredths = |
| g5-multiply-decimals-by-integers | 5 | Check 6 | quick | units | 10 tenths = one |
| g5-multiply-decimals-by-integers | 5 | Check 7 | quick | units | 0.4 = tenths |
| g5-place-value-integers-and-decimals | 5 | Check 5 | quick | units | 0.6 = hundredths |
| g5-place-value-integers-and-decimals | 5 | Check 6 | quick | value | 0.307: the 7 is worth |
| g5-place-value-integers-and-decimals | 8 | I Do 1 | full | pic | Complete the sentences. Tens: Ones: Tenths: Hundredths: Thousandths: The number is . |
| g5-place-value-integers-and-decimals | 9 | I Do 2 | full | value | Write the value of each digit in 43.027. The 4 is worth . The 3 is worth . The 2 is worth . The 7 is worth . |
| g5-place-value-integers-and-decimals | 10 | We Do 1 | full | draw | Write 7.08 in the chart. |
| g5-place-value-integers-and-decimals | 11 | We Do 2 | line | value | Write the value of the 5 in each number. 5.24: 0.512: 50.6: |
| g5-place-value-integers-and-decimals | 13 | You Do 1 ★ | line | pic | ★ Complete the sentences. Tens: Ones: Tenths: Hundredths: Thousandths: The number is . |
| g5-place-value-integers-and-decimals | 14 | You Do 2 ★★ | line | part | ★★ Complete. 36.205 = 30 + 6 + + 0.005 8.47 = 8 + + |
| g5-place-value-integers-and-decimals | 17 | Exit 1 | pill | value | Write the value of the 3 in each number. 3.041: 70.36: 0.003: |
| g5-place-value-integers-and-decimals | 17 | Exit 2 | pill | compose | Write the number: 6 tens, 1 one, 0 tenths, 5 hundredths, 9 thousandths. |
| g5-place-value-integers-and-decimals | 18 | Extra Practice 1 ★ | line | compose | ★ Write the number: 5 tens, 0 ones, 3 tenths, 8 hundredths. |
| g5-place-value-integers-and-decimals | 19 | Extra Practice 2 ★ | line | value | ★ Write the value of the 8. 2.381 The 8 is worth . |
| g5-place-value-integers-and-decimals | 20 | Extra Practice 3 ★★ | line | pickPlace | ★★ Which number has 6 thousandths? Circle the answer. a) 6.215b) 2.165c) 1.256d) 5.162 |
| g5-place-value-within-1 | 5 | Check 5 | quick | units | 10 tenths = one |
| g5-place-value-within-1 | 5 | Check 6 | quick | units | 0.5 = tenths |
| g5-place-value-within-1 | 5 | Check 7 | quick | units | 0.34 = 3 tenths and hundredths |
| g5-place-value-within-1 | 8 | I Do 1 | full | pic | Complete the sentences. Ones: Tenths: Hundredths: Thousandths: The number is . |
| g5-place-value-within-1 | 9 | I Do 2 | full | units | Complete. 10 counters make 1 counter to the left. 10 thousandths = hundredth 10 hundredths = tenth 10 tenths = |
| g5-place-value-within-1 | 10 | We Do 1 | full | pic | Write the number. Why do we write a 0? The number is . |
| g5-place-value-within-1 | 11 | We Do 2 | line | part | Partition 0.381. 0.381 = + + |
| g5-place-value-within-1 | 12 | We Do 3 | line | draw | Write 0.208 in the chart. |
| g5-place-value-within-1 | 13 | You Do 1 ★ | line | pic | ★ Write the number. The number is . |
| g5-place-value-within-1 | 14 | You Do 2 ★ | line | pic | ★ Write the number. The number is . |
| g5-place-value-within-1 | 15 | You Do 3 ★★ | line | part | ★★ Complete. 0.648 = 0.6 + + 0.008 0.405 = + 0.005 |
| g5-place-value-within-1 | 18 | Exit 1 | pill | pic | Write the number. The number is . |
| g5-place-value-within-1 | 18 | Exit 2 | pill | part | Partition 0.573. 0.573 = + + |
| g5-place-value-within-1 | 19 | Extra Practice 1 ★ | line | value | ★ Write the value of the 9. 0.392 The 9 is worth . |
| g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | 5 | Check 5 | quick | compose | Write 7/10 as a decimal. |
| g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | 5 | Check 6 | quick | value | What is the value of the 4 in 3.45? |
| g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | 5 | Check 7 | quick | compose | Circle 6 hundredths: 0.6, 0.06, 6.00. |
| g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | 8 | I Do 1 | full | n2w | Write 0.456 in word form and in expanded form. thousandths 0.456 = + + |
| g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | 9 | I Do 2 | full | n2w | Write 3.27 in word form and in expanded form. 3 and hundredths 3.27 = 3 + + |
| g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | 10 | I Do 3 | full | fromExp | Write the number. 5 + 0.3 + 0.008 = |
| g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | 11 | We Do 1 | full | n2w | Write 0.384 in word form. thousandths |
| g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | 12 | We Do 2 | line | part | Write 4.62 in expanded form. 4.62 = + + |
| g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | 13 | We Do 3 | line | w2n | Write the number: two and fifteen hundredths. |
| g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | 14 | Extra Practice 6 | line | fromExp | Write the number. 6 + 0.04 + 0.009 = |
| g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | 15 | You Do 1 ★ | line | n2w | ★ Circle the word form of 0.7. 7 tenths7 hundredths |
| g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | 16 | You Do 2 ★ | line | part | ★ Write 0.25 in expanded form. 0.25 = + |
| g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | 17 | You Do 3 ★★ | line | n2w | ★★ Write 0.637 in word form. thousandths |
| g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | 18 | You Do 4 ★★★ | line | expfrac | ★★★ 1. Complete the expanded form of 6.215. 2. Write 6.215 in words. 6.215 = 6 × 1 + × 1/10 + × 1/100 + × 1/10 |
| g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | 20 | Exit 1 | pill | expfrac | Write 5.093 in expanded form with fractions. 5 × 1 + × 1/10 + × 1/100 + × 1/1000 |
| g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | 21 | Extra Practice 1 ★ | line | fromExp | ★ Write the number. 3 + 0.4 + 0.06 = |
| g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | 22 | Extra Practice 2 ★★ | line | expfrac | ★★ 1. Write 7.462 in expanded form with fractions. 2. Write it in words. 7 × 1 + × 1/10 + × 1/100 + × 1/1000 7 |
| g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | 23 | Extra Practice 3 ★★ | line | part | ★★ Write 8.502 in expanded form. 8.502 = + + |
| g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | 28 | Extra Practice 8 ★★ | line | w2n | ★★ Write the number: nine and forty-two thousandths. |
| g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | 27 | Extra Practice 7 ★★ | line | n2w | ★★ Write 4.09 in words. |
| g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | 25 | Extra Practice 5 | line | expfrac | Complete the expanded form of 2.375. 2.375 = 2 × 1 + × 1/10 + × 1/100 + × 1/1000 |
| g5-solve-problems-with-coordinates | 2 | Warm-up 4 | quick | w2n | DecimalsWrite 3 and 5 tenths as a decimal. |
| g5-the-first-quadrant | 2 | Warm-up 4 | quick | value | Place value of decimalsWhat is the value of the 6 in 3.164? |
