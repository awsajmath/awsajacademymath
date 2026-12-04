# Grade 4 warm-up review (W08 to W13, 22 lessons)

## How the new warm-ups were built
- Lessons W08 to W11 are 4.OA lessons (multiples, factors, primes, patterns, multiplicative comparison, word problems). Every one had a times-table or division row, and most also had a factors, multiples, remainders, "times as many" or ×10 row: all practise the lesson's own OA work or its Check skill. They now draw from place value, add and subtract, Grade 3 fractions, time, money, measure (perimeter, length) and shapes. Multiplication and division are left out of all OA lessons.
- Lessons W11 to W13 are 4.NF lessons. Every one had fraction rows (shaded parts, equivalent fractions, mixed numbers, comparing): all 4.NF, the lesson's own domain. Most also had times or divide facts, which are the Check skill for equivalent fractions and conversions. They now draw from place value, add and subtract, time, money, measure, shapes, and (only in Add and subtract fractions and Decompose, where facts are not the Check skill) multi-digit multiplication and division from W06 to W07.
- Extra avoidances taken from the Check items: no add/subtract row in the pattern lessons (their Check is extending an add rule), Find missing numbers (inverse add/subtract), Add and subtract fractions or Decompose (number bonds). No place value row in Emergent features (units digit Check), Multiples of 10, 100 and 1,000 (×10 / ÷10 Check) or Solve problems with multiplication (×100 Check). No fractions row in Divide and interpret the remainder (its Check shares a pizza into quarters). No pictograph rows, because a scaled key is multiplication.
- Every row is earlier: 4.NBT from W01 to W07, or Grade 3 and below: 3.NF fractions, 3.MD.A.1 elapsed time, 3.MD.D.8 perimeter, 2.MD length and money with coins and $/¢ (no decimal money, because that is 4.MD.A.2 in W31), and 2.G/3.G shapes. No unit conversions (4.MD.A.1 is W29 to W31).
- ★ add/subtract is now 3-digit (Grade 3 level), not 2-digit. ★★ is 4-digit in the same row.
- Layout: new column add/subtract rows sit only where the old row already had a work grid. Every other new row is one short line plus a small box, a choice, or one write-on line, with no new pictures. Word equations use `<p class="frame">`, as the files already do. No row is taller than the one it replaced.
- Every file: `warm_domains`, the guide "Rotate:" line (in row order) and `warm_guide` tier2 were updated. Two imports were added (`lines` in g4_multiples_of_10_100_1000.py, `choices` in g4_multiplicative_comparison_word_problems.py).

## Lessons

| # | Week | Lesson (file) | Result | Old domains | New domains |
|---|---|---|---|---|---|
| 0 | W08 | Multiples (lessons.py, G4 block) | FIXED | Number, Operations, Fractions, Measure | Add and subtract, Place value, Fractions, Time |
| 1 | W09 | Find emergent features | FIXED | Times, Add and subtract, Odd and even, Money | Fractions, Money, Shapes, Measure |
| 2 | W09 | Follow a rule to extend a number pattern | FIXED | Times, Add and subtract, Multiples, Money | Place value, Fractions, Measure, Time |
| 3 | W09 | Multiples of 10, 100 and 1,000 | FIXED | Times, Factors, Place value, Money | Fractions, Time, Shapes, Money |
| 4 | W09 | Prime numbers | FIXED (Add kept) | Times, Factors, Add, Money | Place value, Measure, Add, Money |
| 5 | W10 | Extend growing shape patterns | FIXED | Times, Add and subtract, Patterns, Money | Place value, Fractions, Time, Money |
| 6 | W10 | Find missing numbers | FIXED (Place value kept) | Add, Subtract, Times, Place value | Fractions, Shapes, Measure, Place value |
| 7 | W10 | Multiplicative comparison: times as many | FIXED (Place value kept, Add ★★ kept) | Times, Add, Place value, Divide | Fractions, Add, Place value, Money |
| 8 | W10 | Multiplicative comparison word problems | FIXED | Times, Divide, Compare, Subtract | Place value, Fractions, Time, Subtract |
| 9 | W10 | Solve problems with multiplication | FIXED (Add kept) | Times, Factors, × 10 and 100, Add | Fractions, Time, Money, Add |
| 10 | W11 | Divide and interpret the remainder | FIXED | Times, Divide, Remainders, Subtract | Place value, Measure, Money, Subtract |
| 11 | W11 | Equivalent to a non-unit fraction | FIXED | Fractions, Times, Divide, Add | Place value, Time, Money, Add |
| 12 | W11 | Equivalent to a unit fraction | FIXED | Fractions, Times, Divide, Add | Place value, Measure, Shapes, Subtract |
| 13 | W11 | Solve problems with × and ÷ | FIXED | Times, Divide, Multiply, Subtract | Fractions, Time, Shapes, Subtract |
| 14 | W12 | Convert improper fractions to mixed numbers | FIXED | Fractions, Times, Divide, Add | Place value, Money, Shapes, Add |
| 15 | W12 | Convert mixed numbers to improper fractions | FIXED | Fractions, Times, Divide, Add | Place value, Time, Measure, Add |
| 16 | W12 | Recognise equivalent fractions | FIXED | Fractions, Times, Factors, Divide | Time, Measure, Shapes, Money |
| 17 | W13 | Add and subtract fractions, same denominator | FIXED | Units, Mixed numbers, Compare, Subtract | Place value, Multiply and divide, Time, Money |
| 18 | W13 | Compare fractions less than 1 | FIXED | Fractions, Times, Mixed numbers, Compare | Place value, Time, Measure, Shapes |
| 19 | W13 | Compare and order fractions greater than 1 | FIXED | Times, Add, Mixed numbers, Compare | Time, Add, Measure, Shapes |
| 20 | W13 | Decompose a fraction | FIXED | Fractions, Add, Wholes, Bonds | Place value, Multiply and divide, Measure, Money |
| 21 | W13 | Order fractions less than 1 | FIXED | Compare, Times, Equivalent, Subtract | Place value, Money, Shapes, Subtract |

## Replaced rows, one reason each

0. Multiples: Number (40 + 10, round 67): ★ is the brief's "too easy" example, and ★★ is Grade 3. Now Add and subtract: 367 + 245, 6,358 + 2,794. Operations (5 + 5 + 5, 4 × 6): this is the lesson's own times-table/multiples work. Now Place value: round 4,372 to the nearest hundred, 386,519 to the nearest 10,000. Fractions (shade half, ½ or ¼): Grade 1 to 2 level. Now Grade 3 comparing: 1/4 or 1/6, 3/4 ◯ 3/8. Measure (dime and pennies, 1 hour =): two strands in one row and both too easy. Now Time: elapsed minutes.
1. Emergent features: Times: OA facts, the lesson's domain. Add and subtract: the lesson extends add rules (Check: add 3). Odd and even: this is the lesson's own feature. Money ($3.40 + $2.35): decimal money is 4.MD.A.2 (W31), so later. Now coin money, Grade 3 fractions, shapes (sides and vertices), perimeter.
2. Follow a rule: Times and Multiples: OA, and skip counting is the Check. Add and subtract: the Check is 47 + 6 and 60 − 8, the add rule the lesson uses. Money ($1.75 + 25¢, 5 quarters = $1.25): decimal money is later. Now value of a digit, simple equivalent fractions (3.NF.A.3), perimeter, quarter past/to.
3. Multiples of 10, 100 and 1,000: Times (×100), Place value (×10, "times the size") and Money (3 ten-dollar bills): all are the lesson's own ×10/×100 skill. Factors: 4.OA.B, the same cluster. Now fractions (fifths in a whole), bus times, shapes, coins.
4. Prime numbers: Times and Factors: the lesson's own cluster. Money: decimal money is later. Now rounding, perimeter, coins. The Add row is kept.
5. Growing shape patterns: Times is OA. Add and subtract is the add rule the patterns use. Patterns is the lesson itself. Money (75¢ + 75¢ = $1.50, 3 × $1.25): decimal money and decimal multiplication are later. Now write in digits, smallest unit fraction, time after, fewest coins.
6. Find missing numbers: Add and Subtract: inverse add/subtract is this lesson's Check. Times is OA. Now fraction compare, quadrilaterals, perimeter. The Place value row is kept.
7. Times as many: Times and Divide: the multiplication the comparison is built on. Add ★ 36 + 25 was 2-digit (Grade 2), so it is now 428 + 315 (★★ 2,458 + 1,375 kept). Now fractions (a 1/6 part, 8/4 = 2 wholes) and coins. The Place value row is kept.
8. Word problems (unknown multiplier): Times, Divide and Compare ("___ times as many"): the lesson's own skill and Check. Subtract (50 − 18, 700 − 245) was below level. Now 524 − 186 and 6,003 − 2,457. Also expanded form, fractions equal to 1 and compare, time before.
9. Solve problems with multiplication: Times, Factors and × 10 and 100: the Check (100 × 35, factors of 12) and the OA domain. Now fraction compare and 4/6 = 2/3, reading time, coin values. The Add row is kept.
10. Divide and interpret the remainder: Times, Divide and Remainders: the lesson's own skill. Subtract (100 − 36, 403 − 158) was below level. Now 800 − 345 and 7,200 − 3,456. Also 100 less / 100,000 less, perimeter, coins. Fractions are left out because the Check shares a pizza in quarters.
11. Equivalent to a non-unit fraction: Fractions is 4.NF, the lesson's own domain. Times and Divide: × and ÷ facts are the Check skill for equivalence. Add (58 + 27, 486 + 237) was below level. Now 456 + 378 and 4,567 + 3,688. Also partitioning, elapsed time, ¢ to $ and ¢.
12. Equivalent to a unit fraction: the same reasons as 11. Now compare whole numbers, perimeter, shape riddles, and 732 − 458 / 9,000 − 6,725.
13. Solve problems with × and ÷: Times, Divide and Multiply are the lesson's own skill. Subtract (90 − 37, 500 − 263) was below level. Now 913 − 467 and 7,005 − 2,368. Also Grade 3 fractions, minutes to prayer time, quadrilaterals.
14. Improper to mixed: Fractions is 4.NF. Times and Divide: division is the conversion's Check (17 ÷ 5 r 2). Add was below level. Now tens/hundreds in a number, coins, sides in all, 589 + 236 / 3,749 + 4,659.
15. Mixed to improper: Fractions is 4.NF. Times is the Check (5 × 6). Divide (with remainder) is the inverse conversion. Add was below level. Now rounding, swim class minutes, length difference, 645 + 289 / 3,764 + 4,587.
16. Recognise equivalent fractions: Fractions is 4.NF. Times, Factors and Divide: × facts and common factors are the Check. Now time after, perimeter, faces of 3D shapes, comparing coin amounts.
17. Add and subtract fractions, same denominator: Units ("5 thirds + 2 thirds"), Mixed numbers and Compare are all 4.NF (Units is the lesson itself). Subtract (10 − 4, 1,000 − 365) is the add/subtract skill the lesson rests on, and ★ was babyish. Now halfway numbers, 23 × 4 / 1,206 × 7, game minutes, coins.
18. Compare fractions less than 1: Fractions and Mixed numbers are 4.NF. Times is the Check (2/5 = ___/20). Compare (47 ◯ 74) was Grade 1 level and the same < > routine as the lesson. Now 1,000 / 10,000 more, break and lesson end times, perimeter (with a reverse ★★), shapes (every rhombus a square?).
19. Compare and order fractions greater than 1: Times is the Check (7/5 = ___/10). Mixed numbers and Compare are 4.NF. Add (36 + 47) was below level. Now 278 + 564 / 5,876 + 2,349, football practice times, perimeter, vertices and sides in all.
20. Decompose a fraction: Fractions and Wholes are 4.NF. Add (3 + 2 + 1) and Bonds are the number-bond Check. Now expanded place value, 96 ÷ 4 / 2,436 ÷ 6, perimeter, coins and change.
21. Order fractions less than 1: Compare and Equivalent are 4.NF. Times is the Check (1/5 = ___/20). Subtract (63 − 28) was below level. Now 621 − 354 / 9,040 − 5,186, hundreds/thousands in a number, bills and coins, vertices and sides.

## Counts
- Lessons checked: 22
- Lessons fixed: 22 (none passed as they were). Rows kept whole: 4 (Prime Add, Find missing numbers Place value, Times as many Place value, Solve problems with multiplication Add). One more row kept its ★★ side (Times as many Add).
- Rows replaced: 84 of 88 (one of them, Times as many Add, only on its ★ side)
- Checks: `import lessons` gives 123 with no skipped defs. audit.py ends "problems missing something: 0". Every new answer was recomputed (the column sums by script, the rest by hand). The page renderer's own `needs_grid` was used to confirm that work grids appear only in rows that already had them. No em dashes and no pig-related words. Each Rotate line matches `warm_domains` in order.

## Not fixed / notes
- Nothing left unfixed. I did not render the sheets (the brief does not allow it). Page-1 fit is reasoned from the layout code (row heights, grid rows in the same place, frame class for long word equations), not from a printed page. A quick look at one rendered W10 and one W13 sheet would confirm it.
- Money rows use coins, whole dollars and "$___ and ___¢", never decimal money, because decimal money is 4.MD.A.2 in W31.
- Data is not used: the only short Grade 3 data item is a scaled pictograph, which is multiplication, and that strand is off-limits in most of these lessons.
- Backup of the original defs: /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/warm/g4_defs_backup/
