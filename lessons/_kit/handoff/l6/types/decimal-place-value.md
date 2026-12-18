# decimal-place-value: the problems (L6 type 26)

163 problems in 38 lessons (G3 66, G4 47, G5 50; line 70, quick 57, full 21, pill 15). Kinds: pic 32, units 29, compose 25, value 22, part 17, flex 9, draw 7, fromExp 6, n2w 6, expfrac 5, digit 3, w2n 2. Built 18 Dec by the L6 builder on top of area-rectangles (05e48f5543). Catalog estimate about 290: it also counts problems that belong to other types (fractions to decimals, compare and order, rounding, money, number lines, decimal sequences, add and subtract) and items declined below. No problem changed type and no other type's steps changed (each grade dumped on its own and diffed against /tmp/area/{k,g1..g5}.json, all 19,798 problems: the only change is None to decimal-place-value 163). No times-table-array problem is claimed. Not yet design checked (Fable) and no L5 Write it yet.

## Rules
- Grades 3-5 only. The template sits last in cpa_types.js, so it only claims problems no other type holds.
- Make it: place value counters labeled 10, 1, 0.1, 0.01, 0.001 on a T O . t h th chart, the card's own counters when it has them ("Take place value counters. Make the same as the card."). A hundred square (a column for each tenth, a small square for each hundredth) or a 10-part strip where the problem is tenths and hundredths of 1. Exchange: ring each 10 and exchange for 1 of the next place (13 tenths, 26 hundredths, 10 thousandths), or exchange 1 tenth for 10 hundredths when taking away in a flexible partition.
- See it: the place value chart with the decimal point (r 8, at digit mid-height, same as compare-multi-digit), digits, a gold 0 in an empty column ("The 0 holds the place."), the expanded form (3 + 0.4 + 0.05) or the card's part-whole model.
- Kinds:
  - pic: the number on the card's chart (counters, white or dark labels; digit charts), "Complete the sentences. Tens: Ones: ... The number is", "Write the missing zero.", "Circle the decimal the counters show."
  - compose: "Write 7 tenths as a decimal.", "Write the number: 5 tens, 0 ones, 3 tenths, 8 hundredths.", mixed order (6 hundredths and 8 tenths, kept in the card's order), counts over 9 with an exchange, pick from options.
  - fromExp: "5 + 0.3 + 0.008 =", part-whole models with the parts given.
  - part: "Partition 8.75 into 3 parts.", "Write 4.62 in expanded form. 4.62 = + +", "0.36 = + 0.06", "36.205 = 30 + 6 + + 0.005", part-whole models with the whole given.
  - flex: "Partition 0.35 in 2 ways.", "0.137 = 0.1 + 0.02 +", "? + 0.16 = 0.86": take away the known parts column by column (exchange when a column runs out); the missing part is counted, never said.
  - value / digit: "What is the value of the 5 in 6.51?", "Write the value of the 4 in each number.", "Write the value of each digit in 43.027.", "Write the tenths digit in 8.63.", "Which digit of 19.08 is in the hundredths place?"
  - units: "1 tenth = hundredths", "0.6 = hundredths", "Write 7 tenths as hundredths.", "How many hundredths are in 0.73?", "10 hundredths = tenth", "26 hundredths as tenths and hundredths", "13 tenths ... Exchange", "3.1 = tenths" (bars of 10 tenths), "Count the thousandths. 10 thousandths = hundredth".
  - n2w / w2n / expfrac: "Write 0.456 in word form and in expanded form.", "Circle the word form of 0.7.", "Write the number: nine and forty-two thousandths.", "7.462 = 7 × 1 + 4 × 1/10 + × 1/100 + × 1/1000" (and words).
  - draw: "Draw counters to show 0.24.", "Write 1.057 in the chart."
- Quick (Warm-up, Check): See it only, one step.
- Never the answer before the last step; no step starts with "So" (like place-value-3-4-digit, See it has no So line). Values are said as how to write them ("0, the decimal point, a 0 for the tenths, then the digit"), never the value asked for. Numbers come from the problem text or the card's picture, never the key; every claimed problem was read against its key.
- Money (riyals, dirhams) is left to count-money: no problem with riyals, QR, dh or dirhams is claimed.

## Left out (declined)
- Fractions to decimals and decimals to fractions (7/10 + 3/100 + 9/1000 =, "Write the sum as a decimal", 2/10 = 0.2): fraction-decimal-percent and the fraction types hold them.
- Compare, order, greatest, round, number lines, number tracks, sequences, "halfway", arrow and interval problems: compare-multi-digit, rounding, number-line-position, count-sequence.
- "Write the two parts." with counters (several right answers per slide), "Which chart shows 1.2? Circle A or B.", "Circle all that ...", "true or false", "says", "Use each card once" and other reasoning items.
- "How many tenths are in 0.73?" (the key wants whole tenths only), "0.016 = thousandths", "0.48 = 0.4 and hundredths", "Partition 0.348 in 2 ways" (one canonical with 2 blanks and one flexible: the mixed steps do not fit), "Which column is worth 0.01?".
- Shaded hundred squares and bars on the card ("shaded" items): the card's own picture is not read yet.

## Doubtful
- Partition with a part that is one counter (0.381 = 0.3 + 0.08 + 0.001): the Make it step "Count the thousandths in 0.001s" is the general rule, but with 1 thousandth it is close to the answer.
- G3 tenths/hundredths items use place value counters (the G3 cards show 0.1 and 0.01 counters); a strip or hundred square is used only where the problem is tenths or hundredths of 1. Tim may want the hundred square more often in G3.
- Multi-number value items ("the 4 in each number") show the first number in full and "find the 4. Which column is it in?" for the rest.

## Checks
- node --check; python3 lessons/_kit/publish.py --check (bundles up to date).
- jsdom dumps per grade at /tmp/dec/{k,g1,g2,g3,g4,g5}.json, diffed against /tmp/area: only None to decimal-place-value (163). Browser tests not run (no Chromium here).
- Mockups (before/after, resvg): /mnt/project-files/wrm-l6-l5/mockups/decimal-place-value/ (9 PNGs).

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
| g3-tenths-on-a-number-line | 2 | Warm-up 2 | quick | compose | TenthsWrite 2 ones and 3 tenths as a decimal. |
| g3-tenths-on-a-number-line | 5 | Check 7 | quick | compose | 3 tenths as a decimal |
| g3-tenths-on-a-place-value-chart | 5 | Check 5 | quick | compose | Write 7 tenths as a decimal. |
| g3-tenths-on-a-place-value-chart | 9 | I Do 2 | full | pic | Complete the sentences. There are ones and tenths. The number is . |
| g3-tenths-on-a-place-value-chart | 10 | We Do 1 | full | pic | Complete the sentences. There are ones and tenths. The number is . |
| g3-tenths-on-a-place-value-chart | 13 | Extra Practice 2 | line | pic | The chart shows digits. Complete. ones and tenths The number is . |
| g3-tenths-on-a-place-value-chart | 14 | You Do 1 ★ | line | pic | ★ Complete the sentences. There are ones and tenths. The number is . |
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
| g4-decimals-up-to-2-decimal-places | 14 | You Do 1 ★ | line | pic | ★ Write the number on the chart. The number is |
| g4-decimals-up-to-2-decimal-places | 18 | Exit 1 | pill | compose | Write the number: 0 ones, 5 tenths and 6 hundredths. The number is |
| g4-decimals-up-to-2-decimal-places | 18 | Exit 2 | pill | value | What is the value of the 7 in 3.07? The value is |
| g4-decimals-up-to-2-decimal-places | 20 | Extra Practice 2 ★ | line | compose | ★ Complete. 3 tenths and 5 hundredths = 6 hundredths and 8 tenths = |
| g4-decimals-up-to-2-decimal-places | 21 | Extra Practice 3 ★★ | line | value | ★★ Write the value of the 4 in each number. 14.8: 8.04: 42.03: |
| g4-efficient-strategies-for-adding-and-subtracting-decimals | 5 | Check 5 | quick | part | 2.3 = 2 + |
| g4-equivalent-fractions-and-decimals-hundredths | 5 | Check 7 | quick | digit | Which digit of 19.08 is in the hundredths place? Circle. 089 |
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
| g4-thousandths-as-decimals | 14 | You Do 1 ★ | line | pic | ★ Write the number on the chart. The decimal is |
| g4-thousandths-as-decimals | 16 | You Do 3 ★ | line | fromExp | ★ Complete. 0.5 + 0.06 + 0.008 = 0.004 + 0.3 = |
| g4-thousandths-as-decimals | 20 | Exit 2 | pill | compose | Write the number: 2 ones, 4 tenths and 2 thousandths. The number is |
| g4-thousandths-as-decimals | 22 | Extra Practice 2 ★★ | line | expfrac | ★★ Complete the expanded form of 7.462. Then write 7.462 in words. 7.462 = 7 × 1 + 4 × 1/10 + × 1/100 + × 1/10 |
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
| g5-divide-by-10-100-and-1000 | 5 | Check 6 | quick | value | What is the 6 worth in 5.06? 6, 0.6 or 0.06? |
| g5-divide-by-a-decimal | 5 | Check 7 | quick | units | 2.4 = tenths |
| g5-divide-decimals-by-integers | 5 | Check 6 | quick | units | 1 one = tenths |
| g5-fractions-as-division | 5 | Check 6 | quick | units | 1 one = tenths |
| g5-multiply-by-10-100-and-1000 | 5 | Check 6 | quick | value | What is the 4 worth in 2.41? 4, 0.4 or 0.04? |
| g5-multiply-decimals-by-decimals | 5 | Check 6 | quick | compose | 12 hundredths = |
| g5-multiply-decimals-by-integers | 5 | Check 6 | quick | units | 10 tenths = one |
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
| g5-place-value-within-1 | 5 | Check 5 | quick | units | 10 tenths = one |
| g5-place-value-within-1 | 11 | We Do 2 | line | part | Partition 0.381. 0.381 = + + |
| g5-place-value-within-1 | 12 | We Do 3 | line | draw | Write 0.208 in the chart. |
| g5-place-value-within-1 | 13 | You Do 1 ★ | line | pic | ★ Write the number. The number is . |
| g5-place-value-within-1 | 14 | You Do 2 ★ | line | pic | ★ Write the number. The number is . |
| g5-place-value-within-1 | 15 | You Do 3 ★★ | line | part | ★★ Complete. 0.648 = 0.6 + + 0.008 0.405 = + 0.005 |
| g5-place-value-within-1 | 18 | Exit 1 | pill | pic | Write the number. The number is . |
| g5-place-value-within-1 | 18 | Exit 2 | pill | part | Partition 0.573. 0.573 = + + |
| g5-place-value-within-1 | 19 | Extra Practice 1 ★ | line | value | ★ Write the value of the 9. 0.392 The 9 is worth . |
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
| g5-the-first-quadrant | 2 | Warm-up 4 | quick | value | Place value of decimalsWhat is the value of the 6 in 3.164? |
