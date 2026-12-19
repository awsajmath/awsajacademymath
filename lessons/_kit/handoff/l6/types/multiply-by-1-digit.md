# multiply-by-1-digit: problem list for L5 (Write it pass)

117 problems in 51 lessons (by grade: G2 19, G3 41, G4 32, G5 25; by mode: quick 49, line 41, full 17, pill 10; See it kinds: area model 62, short method 28, part-whole 20, expanded columns 7). Template: lessons/player/cpa_types.js, multiply-by-1-digit. Each line: lesson, problem id, mode, problem text, then the Make it (M) and See it (S) steps.

## Design check fixes (other account, 19 Dec)
Fable report /tmp/review-multiply-by-1-digit/REPORT.md, all 17 template faults fixed in this block only (new helpers MB_B10, mbSlot, mbPiece, mbMat, mbPW inside the block; mbRows and mbCoin kept as they were because multiply-by-2-digit draws with them).
- The card decides the method: its tp, Make it and See it are read. G4-G5 Warm-up and Check items whose card partitions get the area model (T1); cards that double, halve, count in steps, add the number to itself or use factors are declined, and so are the "Multiplication facts" / "Multiply facts" tags (T2: 9 problems leave the type).
- Part-whole model (whole on top, parts under it, "× n" and an empty box under each part) where the problem or the card's See it says part-whole or "the partition" (T3). The card's facts keep their way round and order ("2 × 4 and 2 × 20") (T4).
- Make it: one step for each place from the ones (push together; 10 or more: each 10 ringed and crossed out, the new piece dashed gold in the next place with an arrow; fewer than 10: no exchange, said once when no place exchanges), then "Count what is in each place." with a picture (T5, T6). Counters r 14 (17 thousands, 20 above), labels 11 px or more (T7). Base ten pieces in the site colors from tk.css: cubes red #e8352e, rods yellow #ffd21f, flats blue #3d8be0, unit lines in the edge colors (T8, BASE 10 COLORS rule). Base ten also when the card's Make it says base 10, rods or cubes (G2-G3, under 100) (T9).
- Short method: "Exchange each 10 ones for 1 ten" (T10); one step per place with its column ringed, exchange words only where an exchange happens, no small boxes when nothing is exchanged and none past the top place (T11); one answer box for each digit of the answer (T12); "0 × 4. There are no ones. Write the digit for none in the ones." (T13).
- Coordinator ruling on T14: the 8 G3 problems keep partition; the word "grid" is gone ("Draw an area model"). Expanded columns: one row a step (T15). Claimed g4-multiply-up-to-a-4-digit-number-by-a-1-digit-number ido-1 and g3-multiples-of-3 ido-1 (T16). This list re-made (T17).
- Declined now (Write it entries stay): g4-classify-angles warm-0, g5-end-of-year-investigation-projects warm-0, g5-fractions-to-percentages warm-0 (25 × 4 counted or doubled), g4-estimate-capacity pre-2 (250, 500, 750), g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds pre-1 (16 + 16), g5-circles pre-0 (double), g5-solve-problems-with-multiplication youdo-2 (× 10 then halve) and youdo-5 (factors), g4-measurement-word-problems-distance-time-mass-money-and-capacity wedo-3 (doubles twice; a measure story).
- Left as it is: the arrow of an exchange crosses the rows of the next column on big mats; on a place with no exchange the last push picture and the count picture are the same.


## g2-multiply-a-2-digit-number-by-a-1-digit-number-no-exchange
- **ido-1** (full): Find 24 × 2. Use the chart. 2 × 4 = 2 × 20 = 24 × 2 =
  - M: Make 24 with place value counters: 2 tens and 4 ones.
  - M: Make 2 rows of 24, all the same. That is 24 × 2.
  - M: Push the ones together. There are fewer than 10: no exchange.
  - M: Push the tens together.
  - M: Count what is in each place.
  - S: Partition 24: 20 + 4. Draw an area model: 2 at the side, the parts on top.
  - S: Multiply each part by 2: 2 × 4 and 2 × 20. Write each in its box.
  - S: So add the parts.
- **wedo-0** (full): Find 31 × 3. Use the chart. 3 × 1 = 3 × 30 = 31 × 3 =
  - M: Make 31 with place value counters: 3 tens and 1 one.
  - M: Make 3 rows of 31, all the same. That is 31 × 3.
  - M: Push the ones together. There are fewer than 10: no exchange.
  - M: Push the tens together.
  - M: Count what is in each place.
  - S: Partition 31: 30 + 1. Draw an area model: 3 at the side, the parts on top.
  - S: Multiply each part by 3: 3 × 1 and 3 × 30. Write each in its box.
  - S: So add the parts.
- **wedo-1** (line): Find 22 × 4. Complete the column method.
  - M: Make 22 with place value counters: 2 tens and 2 ones.
  - M: Make 4 rows of 22, all the same. That is 22 × 4.
  - M: Push the ones together. There are fewer than 10: no exchange.
  - M: Push the tens together.
  - M: Count what is in each place.
  - S: Write 22 with 4 under the ones. Line up the digits.
  - S: Ones first: 2 × 4. Write it on the first row.
  - S: Then the tens: 20 × 4. Write it on the next row.
  - S: So add the rows. Write the answer.
- **youdo-0** (line): ★ Find 32 × 3. Use the chart. 3 × 2 = 3 × 30 = 32 × 3 =
  - M: Make 32 with place value counters: 3 tens and 2 ones.
  - M: Make 3 rows of 32, all the same. That is 32 × 3.
  - M: Push the ones together. There are fewer than 10: no exchange.
  - M: Push the tens together.
  - M: Count what is in each place.
  - S: Partition 32: 30 + 2. Draw an area model: 3 at the side, the parts on top.
  - S: Multiply each part by 3: 3 × 2 and 3 × 30. Write each in its box.
  - S: So add the parts.
- **exit-0** (pill): Find 23 × 2. Partition. 2 × 20 = 2 × 3 = 23 × 2 =
  - M: Make 23 with place value counters: 2 tens and 3 ones.
  - M: Make 2 rows of 23, all the same. That is 23 × 2.
  - M: Push the ones together. There are fewer than 10: no exchange.
  - M: Push the tens together.
  - M: Count what is in each place.
  - S: Partition 23: 20 + 3. Draw an area model: 2 at the side, the parts on top.
  - S: Multiply each part by 2: 2 × 20 and 2 × 3. Write each in its box.
  - S: So add the parts.
- **exit-1** (pill): Find the answer. 14 × 2 =
  - M: Make 14 with place value counters: 1 ten and 4 ones.
  - M: Make 2 rows of 14, all the same. That is 14 × 2.
  - M: Push the ones together. There are fewer than 10: no exchange.
  - M: Push the tens together.
  - M: Count what is in each place.
  - S: Partition 14: 10 + 4. Draw an area model: 2 at the side, the parts on top.
  - S: Multiply each part by 2: 10 × 2 and 4 × 2. Write each in its box.
  - S: So add the parts.
- **youdo-1** (line): ★ Find 21 × 4. Complete the column method.
  - M: Make 21 with place value counters: 2 tens and 1 one.
  - M: Make 4 rows of 21, all the same. That is 21 × 4.
  - M: Push the ones together. There are fewer than 10: no exchange.
  - M: Push the tens together.
  - M: Count what is in each place.
  - S: Write 21 with 4 under the ones. Line up the digits.
  - S: Ones first: 1 × 4. Write it on the first row.
  - S: Then the tens: 20 × 4. Write it on the next row.
  - S: So add the rows. Write the answer.

## g2-multiply-a-2-digit-number-by-a-1-digit-number-with-exchange
- **pre-2** (quick): 23 × 2 =
  - S: Partition 23: 20 + 3. Multiply each part by 2: 20 × 2 and 3 × 2. Add the parts.
- **ido-0** (full): Each shelf has 24 rolls. There are 4 shelves. Find how many rolls. 4 × 4 = 20 × 4 = + =
  - M: Make 24 with base ten: 2 ten rods and 4 cubes.
  - M: Make 4 rows of 24, all the same. That is 24 × 4.
  - M: Push the cubes together. There are 10 or more: exchange each 10 cubes for 1 ten rod.
  - M: Push the ten rods together, with the new ten rod. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: The story is 24 × 4. Draw a part-whole model: 24 is 20 and 4.
  - S: Write × 4 under each part: 20 × 4 and 4 × 4.
  - S: So add the parts.
- **ido-1** (full): Work out 26 × 3. 6 × 3 = 20 × 3 = + =
  - M: Make 26 with base ten: 2 ten rods and 6 cubes.
  - M: Make 3 rows of 26, all the same. That is 26 × 3.
  - M: Push the cubes together. There are 10 or more: exchange each 10 cubes for 1 ten rod.
  - M: Push the ten rods together, with the new ten rod. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Draw a part-whole model: 26 is 20 and 6.
  - S: Write × 3 under each part: 6 × 3 and 20 × 3.
  - S: So add the parts.
- **wedo-2** (line): Use the partition to work out 14 × 4. 10 × 4 = 4 × 4 = 14 × 4 =
  - M: Make 14 with base ten: 1 ten rod and 4 cubes.
  - M: Make 4 rows of 14, all the same. That is 14 × 4.
  - M: Push the cubes together. There are 10 or more: exchange each 10 cubes for 1 ten rod.
  - M: Push the ten rods together, with the new ten rod. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Draw a part-whole model: 14 is 10 and 4.
  - S: Write × 4 under each part: 10 × 4 and 4 × 4.
  - S: So add the parts.
- **youdo-0** (line): ★ There are 23 marbles in each jar. There are 5 jars. Find how many marbles. 5 × 3 = 5 × 20 = + =
  - M: Make 23 with base ten: 2 ten rods and 3 cubes.
  - M: Make 5 rows of 23, all the same. That is 23 × 5.
  - M: Push the cubes together. There are 10 or more: exchange each 10 cubes for 1 ten rod.
  - M: Push the ten rods together, with the new ten rod. There are 10 or more: exchange each 10 ten rods for 1 hundred flat.
  - M: Count what is in each place.
  - S: The story is 23 × 5. Draw a part-whole model: 23 is 20 and 3.
  - S: Write × 5 under each part: 5 × 3 and 5 × 20.
  - S: So add the parts.
- **youdo-3** (line): ★★ Work out. 3 × 17 =
  - M: Make 17 with base ten: 1 ten rod and 7 cubes.
  - M: Make 3 rows of 17, all the same. That is 17 × 3.
  - M: Push the cubes together. There are 10 or more: exchange each 10 cubes for 1 ten rod.
  - M: Push the ten rods together, with the new ten rods. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Draw a part-whole model: 17 is 10 and 7.
  - S: Write × 3 under each part: 10 × 3 and 7 × 3.
  - S: So add the parts.
- **exit-0** (pill): Work out 27 × 3. 7 × 3 = 20 × 3 = 27 × 3 =
  - M: Make 27 with base ten: 2 ten rods and 7 cubes.
  - M: Make 3 rows of 27, all the same. That is 27 × 3.
  - M: Push the cubes together. There are 10 or more: exchange each 10 cubes for 1 ten rod.
  - M: Push the ten rods together, with the new ten rods. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Draw a part-whole model: 27 is 20 and 7.
  - S: Write × 3 under each part: 7 × 3 and 20 × 3.
  - S: So add the parts.
- **exit-1** (pill): Work out. 45 × 3 =
  - M: Make 45 with base ten: 4 ten rods and 5 cubes.
  - M: Make 3 rows of 45, all the same. That is 45 × 3.
  - M: Push the cubes together. There are 10 or more: exchange each 10 cubes for 1 ten rod.
  - M: Push the ten rods together, with the new ten rod. There are 10 or more: exchange each 10 ten rods for 1 hundred flat.
  - M: Count what is in each place.
  - S: Draw a part-whole model: 45 is 40 and 5.
  - S: Write × 3 under each part: 40 × 3 and 5 × 3.
  - S: So add the parts.
- **youdo-1** (line): ★ Work out 3 × 24. 3 × 4 = 3 × 20 = 3 × 24 =
  - M: Make 24 with base ten: 2 ten rods and 4 cubes.
  - M: Make 3 rows of 24, all the same. That is 24 × 3.
  - M: Push the cubes together. There are 10 or more: exchange each 10 cubes for 1 ten rod.
  - M: Push the ten rods together, with the new ten rod. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Draw a part-whole model: 24 is 20 and 4.
  - S: Write × 3 under each part: 3 × 4 and 3 × 20.
  - S: So add the parts.
- **youdo-2** (line): ★ Work out 35 × 4. 4 × 5 = 4 × 30 = 35 × 4 =
  - M: Make 35 with base ten: 3 ten rods and 5 cubes.
  - M: Make 4 rows of 35, all the same. That is 35 × 4.
  - M: Push the cubes together. There are 10 or more: exchange each 10 cubes for 1 ten rod.
  - M: Push the ten rods together, with the new ten rods. There are 10 or more: exchange each 10 ten rods for 1 hundred flat.
  - M: Count what is in each place.
  - S: Draw a part-whole model: 35 is 30 and 5.
  - S: Write × 4 under each part: 4 × 5 and 4 × 30.
  - S: So add the parts.
- **youdo-4** (line): ★★ Work out. 34 × 4 =
  - M: Make 34 with base ten: 3 ten rods and 4 cubes.
  - M: Make 4 rows of 34, all the same. That is 34 × 4.
  - M: Push the cubes together. There are 10 or more: exchange each 10 cubes for 1 ten rod.
  - M: Push the ten rods together, with the new ten rod. There are 10 or more: exchange each 10 ten rods for 1 hundred flat.
  - M: Count what is in each place.
  - S: Draw a part-whole model: 34 is 30 and 4.
  - S: Write × 4 under each part: 30 × 4 and 4 × 4.
  - S: So add the parts.
- **youdo-5** (line): ★★ Work out. 25 × 5 =
  - M: Make 25 with base ten: 2 ten rods and 5 cubes.
  - M: Make 5 rows of 25, all the same. That is 25 × 5.
  - M: Push the cubes together. There are 10 or more: exchange each 10 cubes for 1 ten rod.
  - M: Push the ten rods together, with the new ten rods. There are 10 or more: exchange each 10 ten rods for 1 hundred flat.
  - M: Count what is in each place.
  - S: Draw a part-whole model: 25 is 20 and 5.
  - S: Write × 5 under each part: 20 × 5 and 5 × 5.
  - S: So add the parts.

## g3-informal-written-methods-for-multiplication
- **ido-0** (full): Find 24 × 3 with base 10.
  - M: Make 24 with base ten: 2 ten rods and 4 cubes.
  - M: Make 3 rows of 24, all the same. That is 24 × 3.
  - M: Push the cubes together. There are 10 or more: exchange each 10 cubes for 1 ten rod.
  - M: Push the ten rods together, with the new ten rod. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Draw a part-whole model: 24 is 20 and 4.
  - S: Write × 3 under each part: 20 × 3 and 4 × 3.
  - S: So add the parts.
- **wedo-0** (full): Find 23 × 4 with base 10.
  - M: Make 23 with base ten: 2 ten rods and 3 cubes.
  - M: Make 4 rows of 23, all the same. That is 23 × 4.
  - M: Push the cubes together. There are 10 or more: exchange each 10 cubes for 1 ten rod.
  - M: Push the ten rods together, with the new ten rod. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Draw a part-whole model: 23 is 20 and 3.
  - S: Write × 4 under each part: 20 × 4 and 3 × 4.
  - S: So add the parts.
- **youdo-0** (line): ★ Find 32 × 3 with the part-whole model.
  - M: Make 32 with base ten: 3 ten rods and 2 cubes.
  - M: Make 3 rows of 32, all the same. That is 32 × 3.
  - M: Push the cubes together. There are fewer than 10: no exchange.
  - M: Push the ten rods together.
  - M: Count what is in each place.
  - S: Draw a part-whole model: 32 is 30 and 2.
  - S: Write × 3 under each part: 30 × 3 and 2 × 3.
  - S: So add the parts.
- **youdo-6** (line): ★★★ There are 6 buses. Each bus has 35 seats. Find the seats. seats
  - M: Make 35 with place value counters: 3 tens and 5 ones.
  - M: Make 6 rows of 35, all the same. That is 35 × 6.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new tens. There are 10 or more: exchange each 10 tens for 1 hundred.
  - M: Count what is in each place.
  - S: The story is 35 × 6. Partition 35: 30 + 5. Draw an area model: 6 at the side, the parts on top.
  - S: Multiply each part by 6: 30 × 6 and 5 × 6. Write each in its box.
  - S: So add the parts.
- **exit-0** (pill): Find 28 × 3. Partition 28 first.
  - M: Make 28 with base ten: 2 ten rods and 8 cubes.
  - M: Make 3 rows of 28, all the same. That is 28 × 3.
  - M: Push the cubes together. There are 10 or more: exchange each 10 cubes for 1 ten rod.
  - M: Push the ten rods together, with the new ten rods. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Draw a part-whole model: 28 is 20 and 8.
  - S: Write × 3 under each part: 20 × 3 and 8 × 3.
  - S: So add the parts.
- **exit-1** (pill): A box has 46 pens. Find the pens in 3 boxes. pens
  - M: Make 46 with base ten: 4 ten rods and 6 cubes.
  - M: Make 3 rows of 46, all the same. That is 46 × 3.
  - M: Push the cubes together. There are 10 or more: exchange each 10 cubes for 1 ten rod.
  - M: Push the ten rods together, with the new ten rod. There are 10 or more: exchange each 10 ten rods for 1 hundred flat.
  - M: Count what is in each place.
  - S: The story is 46 × 3. Draw a part-whole model: 46 is 40 and 6.
  - S: Write × 3 under each part: 40 × 3 and 6 × 3.
  - S: So add the parts.
- **youdo-1** (line): ★ Find 13 × 4 with base 10.
  - M: Make 13 with base ten: 1 ten rod and 3 cubes.
  - M: Make 4 rows of 13, all the same. That is 13 × 4.
  - M: Push the cubes together. There are 10 or more: exchange each 10 cubes for 1 ten rod.
  - M: Push the ten rods together, with the new ten rod. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Draw a part-whole model: 13 is 10 and 3.
  - S: Write × 4 under each part: 10 × 4 and 3 × 4.
  - S: So add the parts.
- **youdo-2** (line): ★ Partition 21. Multiply each part by 4. Add the parts.
  - M: Make 21 with base ten: 2 ten rods and 1 cube.
  - M: Make 4 rows of 21, all the same. That is 21 × 4.
  - M: Push the cubes together. There are fewer than 10: no exchange.
  - M: Push the ten rods together.
  - M: Count what is in each place.
  - S: Draw a part-whole model: 21 is 20 and 1.
  - S: Write × 4 under each part: 20 × 4 and 1 × 4.
  - S: So add the parts.
- **youdo-4** (line): ★★ Find 31 × 7 with the part-whole model.
  - M: Make 31 with base ten: 3 ten rods and 1 cube.
  - M: Make 7 rows of 31, all the same. That is 31 × 7.
  - M: Push the cubes together. There are fewer than 10: no exchange.
  - M: Push the ten rods together. There are 10 or more: exchange each 10 ten rods for 1 hundred flat.
  - M: Count what is in each place.
  - S: Draw a part-whole model: 31 is 30 and 1.
  - S: Write × 7 under each part: 30 × 7 and 1 × 7.
  - S: So add the parts.
- **youdo-5** (line): ★★ Partition 36. Multiply each part by 3. Add the parts.
  - M: Make 36 with base ten: 3 ten rods and 6 cubes.
  - M: Make 3 rows of 36, all the same. That is 36 × 3.
  - M: Push the cubes together. There are 10 or more: exchange each 10 cubes for 1 ten rod.
  - M: Push the ten rods together, with the new ten rod. There are 10 or more: exchange each 10 ten rods for 1 hundred flat.
  - M: Count what is in each place.
  - S: Draw a part-whole model: 36 is 30 and 6.
  - S: Write × 3 under each part: 30 × 3 and 6 × 3.
  - S: So add the parts.

## g3-make-shapes
- **warm-1** (quick): Multiply34 × 2 =
  - S: Partition 34: 30 + 4. Multiply each part by 2: 30 × 2 and 4 × 2. Add the parts.

## g3-multiples-of-3
- **ido-1** (full): Find 19 × 3. Partition 19 into 10 and 9. 19 × 3 = 30 + 27 =
  - M: Make 19 with place value counters: 1 ten and 9 ones.
  - M: Make 3 rows of 19, all the same. That is 19 × 3.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new tens. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Partition 19: 10 + 9. Draw an area model: 3 at the side, the parts on top.
  - S: Multiply each part by 3: 10 × 3 and 9 × 3. Write each in its box.
  - S: So add the parts.
- **youdo-4** (line): ★★ Find 15 × 3. Partition 15 into 10 and 5. 15 × 3 =
  - M: Make 15 with place value counters: 1 ten and 5 ones.
  - M: Make 3 rows of 15, all the same. That is 15 × 3.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new ten. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Partition 15: 10 + 5. Draw an area model: 3 at the side, the parts on top.
  - S: Multiply each part by 3: 10 × 3 and 5 × 3. Write each in its box.
  - S: So add the parts.

## g3-multiply-a-2-digit-number-by-a-1-digit-number
- **ido-0** (full): Find 21 × 4. Build 21 four times. 21 × 4 =
  - M: Make 21 with place value counters: 2 tens and 1 one.
  - M: Make 4 rows of 21, all the same. That is 21 × 4.
  - M: Push the ones together. There are fewer than 10: no exchange.
  - M: Push the tens together.
  - M: Count what is in each place.
  - S: Partition 21: 20 + 1. Draw an area model: 4 at the side, the parts on top.
  - S: Multiply each part by 4: 20 × 4 and 1 × 4. Write each in its box.
  - S: So add the parts.
- **ido-1** (full): Find 32 × 4. Use the column method. 32 × 4 =
  - M: Make 32 with place value counters: 3 tens and 2 ones.
  - M: Make 4 rows of 32, all the same. That is 32 × 4.
  - M: Push the ones together. There are fewer than 10: no exchange.
  - M: Push the tens together. There are 10 or more: exchange each 10 tens for 1 hundred.
  - M: Count what is in each place.
  - S: Write 32 with 4 under the ones. Line up the digits.
  - S: Ones first: 2 × 4. Write it on the first row.
  - S: Then the tens: 30 × 4. Write it on the next row.
  - S: So add the rows. Write the answer.
- **ido-2** (full): Find 24 × 4 with the short method. 24 × 4 =
  - M: Make 24 with place value counters: 2 tens and 4 ones.
  - M: Make 4 rows of 24, all the same. That is 24 × 4.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new ten. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Write 24 with 4 under the ones. Line up the digits.
  - S: Start with the ones: 4 × 4. It is 10 or more. Write the ones digit. Exchange each 10 ones for 1 ten: write the tens small under the tens.
  - S: Now the tens: 2 × 4. Add the small digit. Write it.
  - S: So read the digits you wrote. That is 24 × 4.
- **wedo-0** (full): Badr builds 32 five times. Find 5 × 32. 5 × 32 =
  - M: Make 32 with place value counters: 3 tens and 2 ones.
  - M: Make 5 rows of 32, all the same. That is 32 × 5.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new ten. There are 10 or more: exchange each 10 tens for 1 hundred.
  - M: Count what is in each place.
  - S: Partition 32: 30 + 2. Draw an area model: 5 at the side, the parts on top.
  - S: Multiply each part by 5: 30 × 5 and 2 × 5. Write each in its box.
  - S: So add the parts.
- **wedo-1** (line): Find 6 × 28. Complete the column method.
  - M: Make 28 with place value counters: 2 tens and 8 ones.
  - M: Make 6 rows of 28, all the same. That is 28 × 6.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new tens. There are 10 or more: exchange each 10 tens for 1 hundred.
  - M: Count what is in each place.
  - S: Write 28 with 6 under the ones. Line up the digits.
  - S: Ones first: 8 × 6. Write it on the first row.
  - S: Then the tens: 20 × 6. Write it on the next row.
  - S: So add the rows. Write the answer.
- **wedo-3** (line): Tickets cost QR 5 each. 56 tickets are sold. How much money is that? QR
  - M: Make 56 with place value counters: 5 tens and 6 ones.
  - M: Make 5 rows of 56, all the same. That is 56 × 5.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new tens. There are 10 or more: exchange each 10 tens for 1 hundred.
  - M: Count what is in each place.
  - S: The story is 56 × 5. Partition 56: 50 + 6. Draw an area model: 5 at the side, the parts on top.
  - S: Multiply each part by 5: 50 × 5 and 6 × 5. Write each in its box.
  - S: So add the parts.
- **youdo-0** (line): ★ Find 4 × 23. Use the chart. 4 × 23 =
  - M: Make 23 with place value counters: 2 tens and 3 ones.
  - M: Make 4 rows of 23, all the same. That is 23 × 4.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new ten. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Partition 23: 20 + 3. Draw an area model: 4 at the side, the parts on top.
  - S: Multiply each part by 4: 20 × 4 and 3 × 4. Write each in its box.
  - S: So add the parts.
- **youdo-3** (line): ★★ Find the answer. 38 × 6 =
  - M: Make 38 with place value counters: 3 tens and 8 ones.
  - M: Make 6 rows of 38, all the same. That is 38 × 6.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new tens. There are 10 or more: exchange each 10 tens for 1 hundred.
  - M: Count what is in each place.
  - S: Partition 38: 30 + 8. Draw an area model: 6 at the side, the parts on top.
  - S: Multiply each part by 6: 30 × 6 and 8 × 6. Write each in its box.
  - S: So add the parts.
- **exit-0** (pill): Find the answer. 34 × 6 =
  - M: Make 34 with place value counters: 3 tens and 4 ones.
  - M: Make 6 rows of 34, all the same. That is 34 × 6.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new tens. There are 10 or more: exchange each 10 tens for 1 hundred.
  - M: Count what is in each place.
  - S: Partition 34: 30 + 4. Draw an area model: 6 at the side, the parts on top.
  - S: Multiply each part by 6: 30 × 6 and 4 × 6. Write each in its box.
  - S: So add the parts.
- **exit-1** (pill): Find 71 × 3 in columns.
  - M: Make 71 with place value counters: 7 tens and 1 one.
  - M: Make 3 rows of 71, all the same. That is 71 × 3.
  - M: Push the ones together. There are fewer than 10: no exchange.
  - M: Push the tens together. There are 10 or more: exchange each 10 tens for 1 hundred.
  - M: Count what is in each place.
  - S: Write 71 with 3 under the ones. Line up the digits.
  - S: Ones first: 1 × 3. Write it on the first row.
  - S: Then the tens: 70 × 3. Write it on the next row.
  - S: So add the rows. Write the answer.
- **youdo-1** (line): ★ Find 3 × 27. Complete the column method.
  - M: Make 27 with place value counters: 2 tens and 7 ones.
  - M: Make 3 rows of 27, all the same. That is 27 × 3.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new tens. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Write 27 with 3 under the ones. Line up the digits.
  - S: Ones first: 7 × 3. Write it on the first row.
  - S: Then the tens: 20 × 3. Write it on the next row.
  - S: So add the rows. Write the answer.
- **youdo-2** (line): ★ Find the answer. 52 × 5 =
  - M: Make 52 with place value counters: 5 tens and 2 ones.
  - M: Make 5 rows of 52, all the same. That is 52 × 5.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new ten. There are 10 or more: exchange each 10 tens for 1 hundred.
  - M: Count what is in each place.
  - S: Partition 52: 50 + 2. Draw an area model: 5 at the side, the parts on top.
  - S: Multiply each part by 5: 50 × 5 and 2 × 5. Write each in its box.
  - S: So add the parts.
- **youdo-4** (line): ★★ Find 45 × 9 in columns.
  - M: Make 45 with place value counters: 4 tens and 5 ones.
  - M: Make 9 rows of 45, all the same. That is 45 × 9.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new tens. There are 10 or more: exchange each 10 tens for 1 hundred.
  - M: Count what is in each place.
  - S: Write 45 with 9 under the ones. Line up the digits.
  - S: Ones first: 5 × 9. Write it on the first row.
  - S: Then the tens: 40 × 9. Write it on the next row.
  - S: So add the rows. Write the answer.

## g3-multiply-a-3-digit-number-by-a-1-digit-number
- **pre-0** (quick): 34 × 3 =
  - S: Partition 34: 30 + 4. Multiply each part by 3: 30 × 3 and 4 × 3. Add the parts.
- **ido-0** (full): Work out 243 × 4 with place value counters. 243 × 4 =
  - M: Make 243 with place value counters: 2 hundreds, 4 tens and 3 ones.
  - M: Make 4 rows of 243, all the same. That is 243 × 4.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new ten. There are 10 or more: exchange each 10 tens for 1 hundred.
  - M: Push the hundreds together, with the new hundred. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Partition 243: 200 + 40 + 3. Draw an area model: 4 at the side, the parts on top.
  - S: Multiply each part by 4: 200 × 4, 40 × 4 and 3 × 4. Write each in its box.
  - S: So add the parts.
- **ido-1** (full): Work out 251 × 3. Use the column method.
  - M: Make 251 with place value counters: 2 hundreds, 5 tens and 1 one.
  - M: Make 3 rows of 251, all the same. That is 251 × 3.
  - M: Push the ones together. There are fewer than 10: no exchange.
  - M: Push the tens together. There are 10 or more: exchange each 10 tens for 1 hundred.
  - M: Push the hundreds together, with the new hundred. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Write 251 with 3 under the ones. Line up the digits.
  - S: Start with the ones: 1 × 3. It is less than 10: write it in the ones.
  - S: Now the tens: 5 × 3. It is 10 or more. Write the ones digit. Exchange for hundreds: write the tens digit small under the hundreds.
  - S: Now the hundreds: 2 × 3. Add the small digit. Write it.
  - S: So read the digits you wrote. That is 251 × 3.
- **wedo-0** (full): Work out 213 × 3 with place value counters. 213 × 3 =
  - M: Make 213 with place value counters: 2 hundreds, 1 ten and 3 ones.
  - M: Make 3 rows of 213, all the same. That is 213 × 3.
  - M: Push the ones together. There are fewer than 10: no exchange.
  - M: Push the tens together.
  - M: Push the hundreds together.
  - M: Count what is in each place.
  - S: Partition 213: 200 + 10 + 3. Draw an area model: 3 at the side, the parts on top.
  - S: Multiply each part by 3: 200 × 3, 10 × 3 and 3 × 3. Write each in its box.
  - S: So add the parts.
- **wedo-1** (line): Work out 216 × 4 in the column method.
  - M: Make 216 with place value counters: 2 hundreds, 1 ten and 6 ones.
  - M: Make 4 rows of 216, all the same. That is 216 × 4.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new tens. There are fewer than 10: no exchange.
  - M: Push the hundreds together. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Write 216 with 4 under the ones. Line up the digits.
  - S: Start with the ones: 6 × 4. It is 10 or more. Write the ones digit. Exchange each 10 ones for 1 ten: write the tens small under the tens.
  - S: Now the tens: 1 × 4. Add the small digit. It is less than 10: write it.
  - S: Now the hundreds: 2 × 4. Write it.
  - S: So read the digits you wrote. That is 216 × 4.
- **youdo-0** (line): ★ Work out 312 × 3 with place value counters. 312 × 3 =
  - M: Make 312 with place value counters: 3 hundreds, 1 ten and 2 ones.
  - M: Make 3 rows of 312, all the same. That is 312 × 3.
  - M: Push the ones together. There are fewer than 10: no exchange.
  - M: Push the tens together.
  - M: Push the hundreds together.
  - M: Count what is in each place.
  - S: Partition 312: 300 + 10 + 2. Draw an area model: 3 at the side, the parts on top.
  - S: Multiply each part by 3: 300 × 3, 10 × 3 and 2 × 3. Write each in its box.
  - S: So add the parts.
- **youdo-3** (line): ★★ 163 × 5 =
  - M: Make 163 with place value counters: 1 hundred, 6 tens and 3 ones.
  - M: Make 5 rows of 163, all the same. That is 163 × 5.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new ten. There are 10 or more: exchange each 10 tens for 1 hundred.
  - M: Push the hundreds together, with the new hundreds. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Partition 163: 100 + 60 + 3. Draw an area model: 5 at the side, the parts on top.
  - S: Multiply each part by 5: 100 × 5, 60 × 5 and 3 × 5. Write each in its box.
  - S: So add the parts.
- **youdo-6** (line): ★★★ A bus travels 156 km each day. Find the km in 3 days. 156 × 3 = km
  - M: Make 156 with place value counters: 1 hundred, 5 tens and 6 ones.
  - M: Make 3 rows of 156, all the same. That is 156 × 3.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new ten. There are 10 or more: exchange each 10 tens for 1 hundred.
  - M: Push the hundreds together, with the new hundred. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: The story is 156 × 3. Partition 156: 100 + 50 + 6. Draw an area model: 3 at the side, the parts on top.
  - S: Multiply each part by 3: 100 × 3, 50 × 3 and 6 × 3. Write each in its box.
  - S: So add the parts.
- **exit-0** (pill): 214 × 4 =
  - M: Make 214 with place value counters: 2 hundreds, 1 ten and 4 ones.
  - M: Make 4 rows of 214, all the same. That is 214 × 4.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new ten. There are fewer than 10: no exchange.
  - M: Push the hundreds together. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Partition 214: 200 + 10 + 4. Draw an area model: 4 at the side, the parts on top.
  - S: Multiply each part by 4: 200 × 4, 10 × 4 and 4 × 4. Write each in its box.
  - S: So add the parts.
- **youdo-1** (line): ★ 122 × 4 =
  - M: Make 122 with place value counters: 1 hundred, 2 tens and 2 ones.
  - M: Make 4 rows of 122, all the same. That is 122 × 4.
  - M: Push the ones together. There are fewer than 10: no exchange.
  - M: Push the tens together.
  - M: Push the hundreds together.
  - M: Count what is in each place.
  - S: Partition 122: 100 + 20 + 2. Draw an area model: 4 at the side, the parts on top.
  - S: Multiply each part by 4: 100 × 4, 20 × 4 and 2 × 4. Write each in its box.
  - S: So add the parts.
- **youdo-2** (line): ★ 106 × 5 =
  - M: Make 106 with place value counters: 1 hundred and 6 ones.
  - M: Make 5 rows of 106, all the same. That is 106 × 5.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together. There are no tens in the rows, only the new tens. There are fewer than 10: no exchange.
  - M: Push the hundreds together. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Partition 106: 100 + 6. Draw an area model: 5 at the side, the parts on top.
  - S: Multiply each part by 5: 100 × 5 and 6 × 5. Write each in its box.
  - S: So add the parts.
- **youdo-7** (line): ★★★ A school has 7 grades. Each grade has 112 students. Find the students. 112 × 7 = students
  - M: Make 112 with place value counters: 1 hundred, 1 ten and 2 ones.
  - M: Make 7 rows of 112, all the same. That is 112 × 7.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new ten. There are fewer than 10: no exchange.
  - M: Push the hundreds together. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: The story is 112 × 7. Partition 112: 100 + 10 + 2. Draw an area model: 7 at the side, the parts on top.
  - S: Multiply each part by 7: 100 × 7, 10 × 7 and 2 × 7. Write each in its box.
  - S: So add the parts.

## g3-perimeter-of-a-rectangle
- **warm-2** (quick): Multiply 2-digit by 1-digit43 × 3 =
  - S: Partition 43: 40 + 3. Multiply each part by 3: 40 × 3 and 3 × 3. Add the parts.
- **pre-1** (quick): 2 × 14 =
  - S: Partition 14: 10 + 4. Multiply each part by 2: 10 × 2 and 4 × 2. Add the parts.

## g3-what-is-area
- **warm-1** (quick): Multiply23 × 3 =
  - S: Partition 23: 20 + 3. Multiply each part by 3: 20 × 3 and 3 × 3. Add the parts.

## g4-add-and-subtract-fractions-with-the-same-denominator
- **warm-0** (quick): Multiply23 × 4 =
  - S: Partition 23: 20 + 3. Multiply each part by 4: 20 × 4 and 3 × 4. Add the parts.

## g4-add-fractions-with-total-greater-than-1
- **warm-3** (quick): Multiply23 × 4 =
  - S: Partition 23: 20 + 3. Multiply each part by 4: 20 × 4 and 3 × 4. Add the parts.

## g4-area-of-rectangles
- **warm-3** (quick): Multiplication36 × 4 =
  - S: Partition 36: 30 + 6. Multiply each part by 4: 30 × 4 and 6 × 4. Add the parts.

## g4-cube-numbers
- **pre-2** (quick): 16 × 4 =
  - S: Partition 16: 10 + 6. Multiply each part by 4: 10 × 4 and 6 × 4. Add the parts.

## g4-decimals-up-to-2-decimal-places
- **warm-2** (quick): Multiply35 × 4 =
  - S: Partition 35: 30 + 5. Multiply each part by 4: 30 × 4 and 5 × 4. Add the parts.

## g4-equivalent-fractions-and-decimals-tenths
- **warm-2** (quick): Multiply46 × 3 =
  - S: Partition 46: 40 + 6. Multiply each part by 3: 40 × 3 and 6 × 3. Add the parts.

## g4-multiply-a-2-digit-number-by-a-2-digit-number
- **pre-1** (quick): 47 × 3 =
  - S: Partition 47: 40 + 7. Multiply each part by 3: 40 × 3 and 7 × 3. Add the parts.

## g4-multiply-a-2-digit-number-by-a-2-digit-number-area-model
- **warm-1** (quick): Multiply 2-digit by 1-digit46 × 3 =
  - S: Partition 46: 40 + 6. Multiply each part by 3: 40 × 3 and 6 × 3. Add the parts.

## g4-multiply-a-3-digit-number-by-a-2-digit-number
- **pre-0** (quick): 123 × 3 =
  - S: Partition 123: 100 + 20 + 3. Multiply each part by 3: 100 × 3, 20 × 3 and 3 × 3. Add the parts.

## g4-multiply-a-4-digit-number-by-a-2-digit-number
- **warm-1** (quick): Multiply 2-digit by 1-digit37 × 4 =
  - S: Partition 37: 30 + 7. Multiply each part by 4: 30 × 4 and 7 × 4. Add the parts.
- **pre-0** (quick): 2,313 × 2 =
  - S: Write 2,313 with 2 under the ones. Multiply the ones, then the tens, hundreds and thousands. No place gets to 10: no exchange.

## g4-multiply-up-to-a-4-digit-number-by-a-1-digit-number
- **warm-1** (quick): Multiply 2-digit by 1-digit56 × 3 =
  - S: Partition 56: 50 + 6. Multiply each part by 3: 50 × 3 and 6 × 3. Add the parts.
- **pre-0** (quick): 243 × 3 =
  - S: Write 243 with 3 under the ones. Multiply the ones, then the tens and hundreds. Exchange when you get 10 or more.
- **ido-0** (full): Find 4,232 × 2. 2 rows of 4,232. No exchange.
  - M: Make 4,232 with place value counters: 4 thousands, 2 hundreds, 3 tens and 2 ones.
  - M: Make 2 rows of 4,232, all the same. That is 4,232 × 2.
  - M: Push the ones together. There are fewer than 10: no exchange.
  - M: Push the tens together.
  - M: Push the hundreds together.
  - M: Push the thousands together.
  - M: Count what is in each place.
  - S: Write 4,232 with 2 under the ones. Line up the digits.
  - S: Start with the ones: 2 × 2. It is less than 10: write it in the ones.
  - S: Now the tens: 3 × 2. It is less than 10: write it.
  - S: Now the hundreds: 2 × 2. It is less than 10: write it.
  - S: Now the thousands: 4 × 2. Write it.
  - S: So read the digits you wrote. That is 4,232 × 2.
- **ido-1** (full): Find 2,114 × 3. 12 ones: exchange 10 ones for 1 ten.
  - M: Make 2,114 with place value counters: 2 thousands, 1 hundred, 1 ten and 4 ones.
  - M: Make 3 rows of 2,114, all the same. That is 2,114 × 3.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new ten. There are fewer than 10: no exchange.
  - M: Push the hundreds together. There are fewer than 10: no exchange.
  - M: Push the thousands together. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Write 2,114 with 3 under the ones. Line up the digits.
  - S: Start with the ones: 4 × 3. It is 10 or more. Write the ones digit. Exchange each 10 ones for 1 ten: write the tens small under the tens.
  - S: Now the tens: 1 × 3. Add the small digit. It is less than 10: write it.
  - S: Now the hundreds: 1 × 3. It is less than 10: write it.
  - S: Now the thousands: 2 × 3. Write it.
  - S: So read the digits you wrote. That is 2,114 × 3.
- **wedo-0** (full): Find 2,420 × 4. Keep the 0 in the ones.
  - M: Make 2,420 with place value counters: 2 thousands, 4 hundreds and 2 tens.
  - M: Make 4 rows of 2,420, all the same. That is 2,420 × 4.
  - M: Start with the ones. There are no ones.
  - M: Push the tens together. There are fewer than 10: no exchange.
  - M: Push the hundreds together. There are 10 or more: exchange each 10 hundreds for 1 thousand.
  - M: Push the thousands together, with the new thousand. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Write 2,420 with 4 under the ones. Line up the digits.
  - S: Start with the ones: 0 × 4. There are no ones. Write the digit for none in the ones.
  - S: Now the tens: 2 × 4. It is less than 10: write it.
  - S: Now the hundreds: 4 × 4. It is 10 or more. Write the ones digit. Exchange for thousands: write the tens digit small under the thousands.
  - S: Now the thousands: 2 × 4. Add the small digit. Write it.
  - S: So read the digits you wrote. That is 2,420 × 4.
- **wedo-1** (line): 3 rows of 2,213. Count each column. Complete. thousands hundreds tens ones 2,213 × 3 =
  - M: Make 2,213 with place value counters: 2 thousands, 2 hundreds, 1 ten and 3 ones.
  - M: Make 3 rows of 2,213, all the same. That is 2,213 × 3.
  - M: Push the ones together. There are fewer than 10: no exchange.
  - M: Push the tens together.
  - M: Push the hundreds together.
  - M: Push the thousands together.
  - M: Count what is in each place.
  - S: Write 2,213 with 3 under the ones. Line up the digits.
  - S: Start with the ones: 3 × 3. It is less than 10: write it in the ones.
  - S: Now the tens: 1 × 3. It is less than 10: write it.
  - S: Now the hundreds: 2 × 3. It is less than 10: write it.
  - S: Now the thousands: 2 × 3. Write it.
  - S: So read the digits you wrote. That is 2,213 × 3.
- **wedo-3** (line): Multiply. 5,193 × 4 =
  - M: Make 5,193 with place value counters: 5 thousands, 1 hundred, 9 tens and 3 ones.
  - M: Make 4 rows of 5,193, all the same. That is 5,193 × 4.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new ten. There are 10 or more: exchange each 10 tens for 1 hundred.
  - M: Push the hundreds together, with the new hundreds. There are fewer than 10: no exchange.
  - M: Push the thousands together. There are 10 or more: exchange each 10 thousands for 1 ten thousand.
  - M: Count what is in each place.
  - S: Write 5,193 with 4 under the ones. Line up the digits.
  - S: Start with the ones: 3 × 4. It is 10 or more. Write the ones digit. Exchange each 10 ones for 1 ten: write the tens small under the tens.
  - S: Now the tens: 9 × 4. Add the small digit. It is 10 or more. Write the ones digit. Exchange for hundreds: write the tens digit small under the hundreds.
  - S: Now the hundreds: 1 × 4. Add the small digit. It is less than 10: write it.
  - S: Now the thousands: 5 × 4. It is 10 or more. This is the last place: write both digits.
  - S: So read the digits you wrote. That is 5,193 × 4.
- **youdo-0** (line): ★ Multiply.
  - M: Make 3,126 with place value counters: 3 thousands, 1 hundred, 2 tens and 6 ones.
  - M: Make 3 rows of 3,126, all the same. That is 3,126 × 3.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new ten. There are fewer than 10: no exchange.
  - M: Push the hundreds together. There are fewer than 10: no exchange.
  - M: Push the thousands together. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Write 3,126 with 3 under the ones. Line up the digits.
  - S: Start with the ones: 6 × 3. It is 10 or more. Write the ones digit. Exchange each 10 ones for 1 ten: write the tens small under the tens.
  - S: Now the tens: 2 × 3. Add the small digit. It is less than 10: write it.
  - S: Now the hundreds: 1 × 3. It is less than 10: write it.
  - S: Now the thousands: 3 × 3. Write it.
  - S: So read the digits you wrote. That is 3,126 × 3.
- **youdo-1** (line): ★ Multiply.
  - M: Make 1,502 with place value counters: 1 thousand, 5 hundreds and 2 ones.
  - M: Make 5 rows of 1,502, all the same. That is 1,502 × 5.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together. There are no tens in the rows, only the new ten. There are fewer than 10: no exchange.
  - M: Push the hundreds together. There are 10 or more: exchange each 10 hundreds for 1 thousand.
  - M: Push the thousands together, with the new thousands. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Write 1,502 with 5 under the ones. Line up the digits.
  - S: Start with the ones: 2 × 5. It is 10 or more. Write the ones digit. Exchange each 10 ones for 1 ten: write the tens small under the tens.
  - S: Now the tens: 0 × 5. There are no tens. Add the small digit. It is less than 10: write it.
  - S: Now the hundreds: 5 × 5. It is 10 or more. Write the ones digit. Exchange for thousands: write the tens digit small under the thousands.
  - S: Now the thousands: 1 × 5. Add the small digit. Write it.
  - S: So read the digits you wrote. That is 1,502 × 5.
- **youdo-3** (line): ★★ 872 × 6 =
  - M: Make 872 with place value counters: 8 hundreds, 7 tens and 2 ones.
  - M: Make 6 rows of 872, all the same. That is 872 × 6.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new ten. There are 10 or more: exchange each 10 tens for 1 hundred.
  - M: Push the hundreds together, with the new hundreds. There are 10 or more: exchange each 10 hundreds for 1 thousand.
  - M: Count what is in each place.
  - S: Write 872 with 6 under the ones. Line up the digits.
  - S: Start with the ones: 2 × 6. It is 10 or more. Write the ones digit. Exchange each 10 ones for 1 ten: write the tens small under the tens.
  - S: Now the tens: 7 × 6. Add the small digit. It is 10 or more. Write the ones digit. Exchange for hundreds: write the tens digit small under the hundreds.
  - S: Now the hundreds: 8 × 6. Add the small digit. It is 10 or more. This is the last place: write both digits.
  - S: So read the digits you wrote. That is 872 × 6.
- **exit-0** (pill): Multiply. Use the column method.
  - M: Make 1,430 with place value counters: 1 thousand, 4 hundreds and 3 tens.
  - M: Make 6 rows of 1,430, all the same. That is 1,430 × 6.
  - M: Start with the ones. There are no ones.
  - M: Push the tens together. There are 10 or more: exchange each 10 tens for 1 hundred.
  - M: Push the hundreds together, with the new hundred. There are 10 or more: exchange each 10 hundreds for 1 thousand.
  - M: Push the thousands together, with the new thousands. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: Write 1,430 with 6 under the ones. Line up the digits.
  - S: Start with the ones: 0 × 6. There are no ones. Write the digit for none in the ones.
  - S: Now the tens: 3 × 6. It is 10 or more. Write the ones digit. Exchange for hundreds: write the tens digit small under the hundreds.
  - S: Now the hundreds: 4 × 6. Add the small digit. It is 10 or more. Write the ones digit. Exchange for thousands: write the tens digit small under the thousands.
  - S: Now the thousands: 1 × 6. Add the small digit. Write it.
  - S: So read the digits you wrote. That is 1,430 × 6.
- **youdo-4** (line): ★★ 4,132 × 6 =
  - M: Make 4,132 with place value counters: 4 thousands, 1 hundred, 3 tens and 2 ones.
  - M: Make 6 rows of 4,132, all the same. That is 4,132 × 6.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new ten. There are 10 or more: exchange each 10 tens for 1 hundred.
  - M: Push the hundreds together, with the new hundred. There are fewer than 10: no exchange.
  - M: Push the thousands together. There are 10 or more: exchange each 10 thousands for 1 ten thousand.
  - M: Count what is in each place.
  - S: Write 4,132 with 6 under the ones. Line up the digits.
  - S: Start with the ones: 2 × 6. It is 10 or more. Write the ones digit. Exchange each 10 ones for 1 ten: write the tens small under the tens.
  - S: Now the tens: 3 × 6. Add the small digit. It is 10 or more. Write the ones digit. Exchange for hundreds: write the tens digit small under the hundreds.
  - S: Now the hundreds: 1 × 6. Add the small digit. It is less than 10: write it.
  - S: Now the thousands: 4 × 6. It is 10 or more. This is the last place: write both digits.
  - S: So read the digits you wrote. That is 4,132 × 6.
- **youdo-5** (line): ★★ A stadium holds 2,214 people. It is full for 4 matches. Find how many people come in all. people
  - M: Make 2,214 with place value counters: 2 thousands, 2 hundreds, 1 ten and 4 ones.
  - M: Make 4 rows of 2,214, all the same. That is 2,214 × 4.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new ten. There are fewer than 10: no exchange.
  - M: Push the hundreds together. There are fewer than 10: no exchange.
  - M: Push the thousands together. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: The story is 2,214 × 4. Write 2,214 with 4 under the ones. Line up the digits.
  - S: Start with the ones: 4 × 4. It is 10 or more. Write the ones digit. Exchange each 10 ones for 1 ten: write the tens small under the tens.
  - S: Now the tens: 1 × 4. Add the small digit. It is less than 10: write it.
  - S: Now the hundreds: 2 × 4. It is less than 10: write it.
  - S: Now the thousands: 2 × 4. Write it.
  - S: So read the digits you wrote. That is 2,214 × 4.

## g4-order-and-compare-decimals-same-number-of-decimal-places
- **warm-3** (quick): Multiply46 × 3 =
  - S: Partition 46: 40 + 6. Multiply each part by 3: 40 × 3 and 6 × 3. Add the parts.

## g4-percentages-as-decimals
- **warm-3** (quick): Multiply34 × 3 =
  - S: Partition 34: 30 + 4. Multiply each part by 3: 30 × 3 and 4 × 3. Add the parts.

## g4-round-to-1-decimal-place
- **warm-2** (quick): Multiply 2-digit by 1-digit34 × 6 =
  - S: Partition 34: 30 + 4. Multiply each part by 6: 30 × 6 and 4 × 6. Add the parts.

## g4-solve-problems-with-multiplication
- **youdo-2** (line): ★ 134 dinners a day. How many in 5 days? 134 × 5 = Answer: dinners
  - M: Make 134 with place value counters: 1 hundred, 3 tens and 4 ones.
  - M: Make 5 rows of 134, all the same. That is 134 × 5.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new tens. There are 10 or more: exchange each 10 tens for 1 hundred.
  - M: Push the hundreds together, with the new hundred. There are fewer than 10: no exchange.
  - M: Count what is in each place.
  - S: The story is 134 × 5. Partition 134: 100 + 30 + 4. Draw an area model: 5 at the side, the parts on top.
  - S: Multiply each part by 5: 100 × 5, 30 × 5 and 4 × 5. Write each in its box.
  - S: So add the parts.

## g4-solve-problems-with-multiplication-and-division
- **warm-3** (quick): Multiply46 × 3 =
  - S: Partition 46: 40 + 6. Multiply each part by 3: 40 × 3 and 6 × 3. Add the parts.
- **youdo-0** (line): ★ 7 boxes of 24 eggs. How many eggs? 24 × 7 = Answer: eggs
  - M: Make 24 with place value counters: 2 tens and 4 ones.
  - M: Make 7 rows of 24, all the same. That is 24 × 7.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new tens. There are 10 or more: exchange each 10 tens for 1 hundred.
  - M: Count what is in each place.
  - S: The story is 24 × 7. Partition 24: 20 + 4. Draw an area model: 7 at the side, the parts on top.
  - S: Multiply each part by 7: 20 × 7 and 4 × 7. Write each in its box.
  - S: So add the parts.

## g4-subtract-two-mixed-numbers
- **warm-3** (quick): Multiply58 × 4 =
  - S: Partition 58: 50 + 8. Multiply each part by 4: 50 × 4 and 8 × 4. Add the parts.

## g4-translation-with-coordinates
- **warm-3** (quick): Multiply23 × 4 =
  - S: Partition 23: 20 + 3. Multiply each part by 4: 20 × 4 and 3 × 4. Add the parts.

## g5-2-step-function-machines
- **warm-2** (quick): Multiply1,236 × 4 =
  - S: Write 1,236 with 4 under the ones. Multiply the ones, then the tens, hundreds and thousands. Exchange when you get 10 or more.

## g5-angles-in-polygons
- **pre-2** (quick): 180 × 3 =
  - S: Partition 180: 100 + 80. Multiply each part by 3: 100 × 3 and 80 × 3. Add the parts.

## g5-area-and-perimeter
- **warm-3** (quick): Multiplication345 × 6 =
  - S: Write 345 with 6 under the ones. Multiply the ones, then the tens and hundreds. Exchange when you get 10 or more.

## g5-consolidation-of-arithmetic
- **youdo-2** (line): ★ Find the value of 342 × 6. 342 × 6 =
  - M: Make 342 with place value counters: 3 hundreds, 4 tens and 2 ones.
  - M: Make 6 rows of 342, all the same. That is 342 × 6.
  - M: Push the ones together. There are 10 or more: exchange each 10 ones for 1 ten.
  - M: Push the tens together, with the new ten. There are 10 or more: exchange each 10 tens for 1 hundred.
  - M: Push the hundreds together, with the new hundreds. There are 10 or more: exchange each 10 hundreds for 1 thousand.
  - M: Count what is in each place.
  - S: Write 342 with 6 under the ones. Line up the digits.
  - S: Start with the ones: 2 × 6. It is 10 or more. Write the ones digit. Exchange each 10 ones for 1 ten: write the tens small under the tens.
  - S: Now the tens: 4 × 6. Add the small digit. It is 10 or more. Write the ones digit. Exchange for hundreds: write the tens digit small under the hundreds.
  - S: Now the hundreds: 3 × 6. Add the small digit. It is 10 or more. This is the last place: write both digits.
  - S: So read the digits you wrote. That is 342 × 6.

## g5-convert-customary-units-of-weight-and-capacity
- **warm-0** (quick): Multiply16 × 4 =
  - S: Partition 16: 10 + 6. Multiply each part by 4: 10 × 4 and 6 × 4. Add the parts.
- **pre-2** (quick): 6 × 16 =
  - S: Partition 16: 10 + 6. Multiply each part by 6: 6 × 10 and 6 × 6. Add the parts.

## g5-divide-by-a-2-digit-number-with-an-area-model
- **warm-0** (quick): Multiply23 × 4 =
  - S: Partition 23: 20 + 3. Multiply each part by 4: 20 × 4 and 3 × 4. Add the parts.

## g5-imperial-measures
- **pre-1** (quick): 16 × 3 =
  - S: Partition 16: 10 + 6. Multiply each part by 3: 10 × 3 and 6 × 3. Add the parts.

## g5-multi-step-problems
- **warm-2** (quick): Multiply1,236 × 4 =
  - S: Write 1,236 with 4 under the ones. Multiply the ones, then the tens, hundreds and thousands. Exchange when you get 10 or more.

## g5-multiply-and-divide-decimals-in-context
- **warm-2** (quick): Multiply3,456 × 3 =
  - S: Write 3,456 with 3 under the ones. Multiply the ones, then the tens, hundreds and thousands. Exchange when you get 10 or more.

## g5-multiply-decimals-by-decimals
- **warm-2** (quick): Multiply2,345 × 6 =
  - S: Write 2,345 with 6 under the ones. Multiply the ones, then the tens, hundreds and thousands. Exchange when you get 10 or more.

## g5-multiply-decimals-by-integers
- **pre-0** (quick): 28 × 3 =
  - S: Write 28 with 3 under the ones. Multiply the ones, then the tens. Exchange when you get 10 or more.

## g5-multiply-up-to-a-4-digit-number-by-a-2-digit-number
- **pre-0** (quick): 147 × 6 =
  - S: Write 147 with 6 under the ones. Multiply the ones, then the tens and hundreds. Exchange when you get 10 or more.

## g5-numbers-to-1000000
- **warm-0** (quick): Multiply36 × 4 =
  - S: Partition 36: 30 + 6. Multiply each part by 4: 30 × 4 and 6 × 4. Add the parts.

## g5-numbers-to-10000000
- **warm-0** (quick): Multiply245 × 3 =
  - S: Write 245 with 3 under the ones. Multiply the ones, then the tens and hundreds. Exchange when you get 10 or more.

## g5-order-fractions-decimals-and-percentages
- **warm-3** (quick): Multiply2,508 × 3 =
  - S: Write 2,508 with 3 under the ones. Multiply the ones, then the tens, hundreds and thousands. Exchange when you get 10 or more.

## g5-percentage-of-an-amount-multi-step
- **warm-0** (quick): Multiply6 × 45 =
  - S: Partition 45: 40 + 5. Multiply each part by 6: 6 × 40 and 6 × 5. Add the parts.

## g5-reason-from-known-facts
- **warm-2** (quick): Multiply4,213 × 3 =
  - S: Partition 4,213: 4,000 + 200 + 10 + 3. Multiply each part by 3: 3 × 4,000, 3 × 200, 3 × 10 and 3 × 3. Add the parts.

## g5-scale-drawing
- **warm-3** (quick): Multiply1,205 × 4 =
  - S: Partition 1,205: 1,000 + 200 + 5. Multiply each part by 4: 1,000 × 4, 200 × 4 and 5 × 4. Add the parts.

## g5-solve-2-step-equations
- **warm-3** (quick): Multiply2,406 × 3 =
  - S: Partition 2,406: 2,000 + 400 + 6. Multiply each part by 3: 2,000 × 3, 400 × 3 and 6 × 3. Add the parts.

## g5-solve-multi-step-problems
- **pre-0** (quick): 55 × 6 =
  - S: Partition 55: 50 + 5. Multiply each part by 6: 50 × 6 and 5 × 6. Add the parts.

## g5-solve-problems-with-coordinates
- **warm-0** (quick): Multiply7 × 13 =
  - S: Partition 13: 10 + 3. Multiply each part by 7: 7 × 10 and 7 × 3. Add the parts.

## g5-square-and-cube-numbers
- **warm-3** (quick): Multiplication1,250 × 4 =
  - S: Partition 1,250: 1,000 + 200 + 50. Multiply each part by 4: 1,000 × 4, 200 × 4 and 50 × 4. Add the parts.

## g5-the-first-quadrant
- **warm-2** (quick): Multiply1,245 × 3 =
  - S: Write 1,245 with 3 under the ones. Multiply the ones, then the tens, hundreds and thousands. Exchange when you get 10 or more.

## g5-use-scale-factors
- **warm-3** (quick): Multiply324 × 6 =
  - S: Write 324 with 6 under the ones. Multiply the ones, then the tens and hundreds. Exchange when you get 10 or more.
