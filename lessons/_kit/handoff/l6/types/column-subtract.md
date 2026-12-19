# column-subtract: problem list for L5 (Write it pass)

139 problems in 110 lessons (by grade: G3 52, G4 57, G5 30). Template: lessons/player/cpa_types.js, column-subtract. Each line: lesson, problem id, mode, problem text, then the Make it (M) and See it (S) steps.

## Design check fixes (other account, 19 Dec)

Fable design check /tmp/review-column-subtract/REPORT.md, all 13 template faults fixed in this block (new helper csPv inside the block; csChart unchanged, so subtract-2-digit-exchange is untouched):
- Declined 18 Warm-up/Check items whose card counts on, takes away a place at a time or uses hundreds facts (card's `tp` has no exchange/column words, or says count on/up): g4-estimate-angles warm-3, g4-estimate-volume warm-3, g4-lengths-and-angles-in-shapes warm-1, g4-two-way-tables pre-1, g4-compare-and-order-numbers-to-100000 warm-2, g4-compare-fractions-less-than-1 warm-1, g5-angles-in-a-triangle pre-1, g5-angles-in-quadrilaterals pre-2, g5-calculate-angles pre-0 and pre-1, g5-measure-and-classify-angles pre-2, g5-vertically-opposite-angles pre-0, g5-consolidation-of-arithmetic pre-1, g5-divide-by-10-100-and-1000 warm-2, g5-negative-numbers warm-3, g5-solve-problems-with-division warm-2, g5-divide-by-a-2-digit-number-with-an-area-model pre-1, g5-add-and-subtract-integers warm-0 ("Subtraction facts" tag no longer accepted). Their Write it entries stay (rewritten to the card's own method).
- Claimed g4-multi-step-addition-and-subtraction-problems pre-0 (7,114 − 2,009; the card draws the sum in a row).
- Make it: every exchange its own step, with the counter given faded and crossed ("1 exchanged") and the 10 new counters ringed gold ("10 more"); a column with more than 10 keeps its old counters in one block and the 10 new ones in a full block, and the take-away crosses the last ones of that block, so the crossed counters sit together; columns with no exchange joined in one take-away step ("Take away 1 ten and 5 hundreds."); "There are no tens to take away 9." for an empty column; "We take away 119, so do not make it." in step 1; last step "Count the counters that are left in each column."; one chart size through a problem; counter labels at least 11 px; at most 8 steps (an exchange column's take-away joins the plain take-away after it, then the count folds into the last step).
- See it: one step per exchange in a chain past zeros (first two on their own, the rest together); "Tens: there are no tens to take away 9." for a 0; from 4 digits the last step names only the columns with new numbers ("Nothing is under the ten thousands: write the top number there.").
- Quick: names each of the first two exchanges ("Ones: 3 is less than 8. Exchange 1 ten for 10 ones. Tens: 1 is less than 4. Exchange 1 hundred for 10 tens."), then "Do the same in the ..." for more.
- Card notes: g4-subtract-whole-numbers-with-more-than-four-digits exit-1 and g4-multi-step-addition-and-subtraction-problems pre-0: the card's See it uses a number line (count on) while its text or teaching point asks for the column method; kept as column-subtract.


## g3-build-a-line-plot-from-inch-measurements
- **warm-2** (quick): Add and subtract805 − 368 =
  - S: Write 805 over 368, ones under ones. Ones: 5 is less than 8. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g3-calculate-with-money-us-dollars-cents
- **warm-2** (quick): Subtraction523 − 248 =
  - S: Write 523 over 248, ones under ones. Ones: 3 is less than 8. Exchange 1 ten for 10 ones. Tens: 1 is less than 4. Exchange 1 hundred for 10 tens. Take away in each column.

## g3-checking-strategies
- **warm-2** (quick): Subtract534 − 245 =
  - S: Write 534 over 245, ones under ones. Ones: 4 is less than 5. Exchange 1 ten for 10 ones. Tens: 2 is less than 4. Exchange 1 hundred for 10 tens. Take away in each column.

## g3-compare-and-order-angles
- **warm-3** (quick): Subtract 3-digit numbers500 − 125 =
  - S: Write 500 over 125, ones under ones. Ones: there are no ones to take away 5. There are no tens either. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g3-comparison-sum-and-difference
- **warm-3** (quick): Subtract 3-digit numbers503 − 276 = (column method)
  - S: Write 503 over 276, ones under ones. Ones: 3 is less than 6. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g3-convert-between-analogue-and-digital-times
- **warm-3** (quick): Subtract 3-digit numbers706 − 348 =
  - S: Write 706 over 348, ones under ones. Ones: 6 is less than 8. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g3-convert-from-the-24-hour-clock
- **warm-3** (quick): Subtract500 − 125 =
  - S: Write 500 over 125, ones under ones. Ones: there are no ones to take away 5. There are no tens either. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g3-convert-improper-fractions-to-mixed-numbers
- **warm-2** (quick): Subtract503 − 278 =
  - S: Write 503 over 278, ones under ones. Ones: 3 is less than 8. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g3-convert-mixed-numbers-to-improper-fractions
- **warm-3** (quick): Subtraction (4-digit)5,236 − 1,415 =
  - S: Write 5,236 over 1,415, ones under ones. Hundreds: 2 is less than 4. Exchange 1 thousand for 10 hundreds. Take away in each column.

## g3-count-beyond-1
- **warm-1** (quick): Add and subtract703 − 256 =
  - S: Write 703 over 256, ones under ones. Ones: 3 is less than 6. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g3-divide-a-1-or-2-digit-number-by-100
- **warm-2** (quick): Subtract4,215 − 1,342 =
  - S: Write 4,215 over 1,342, ones under ones. Tens: 1 is less than 4. Exchange 1 hundred for 10 tens. Hundreds: 1 is less than 3. Exchange 1 thousand for 10 hundreds. Take away in each column.

## g3-divide-by-100
- **warm-1** (quick): Subtract5,000 − 1,250 =
  - S: Write 5,000 over 1,250, ones under ones. Tens: there are no tens to take away 5. There are no hundreds either. Exchange 1 thousand for 10 hundreds, then exchange 1 hundred for 10 tens. Take away in each column.

## g3-draw-line-graphs
- **warm-3** (quick): Subtract618 − 245 =
  - S: Write 618 over 245, ones under ones. Tens: 1 is less than 4. Exchange 1 hundred for 10 tens. Take away in each column.

## g3-efficient-subtraction
- **pre-2** (quick): 700 − 348 = (column method)
  - S: Write 700 over 348, ones under ones. Ones: there are no ones to take away 8. There are no tens either. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g3-equivalent-fraction-families
- **warm-2** (quick): Add and subtract604 − 258 =
  - S: Write 604 over 258, ones under ones. Ones: 4 is less than 8. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g3-estimate-answers
- **warm-2** (quick): Subtract531 − 215 =
  - S: Write 531 over 215, ones under ones. Ones: 1 is less than 5. Exchange 1 ten for 10 ones. Take away in each column.

## g3-estimate-with-money-us-dollars-cents
- **warm-3** (quick): Subtraction1,000 − 350 =
  - S: Write 1,000 over 350, ones under ones. Tens: there are no tens to take away 5. There are no hundreds either. Exchange 1 thousand for 10 hundreds, then exchange 1 hundred for 10 tens. Take away in each column.

## g3-find-missing-lengths-in-rectilinear-shapes
- **warm-2** (quick): Subtract 3-digit numbers532 − 127 =
  - S: Write 532 over 127, ones under ones. Ones: 2 is less than 7. Exchange 1 ten for 10 ones. Take away in each column.

## g3-flexible-partitioning-of-numbers-to-10000
- **warm-3** (quick): Subtract602 − 245 =
  - S: Write 602 over 245, ones under ones. Ones: 2 is less than 5. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g3-halves-and-quarters-as-decimals
- **warm-2** (quick): Subtract503 − 247 =
  - S: Write 503 over 247, ones under ones. Ones: 3 is less than 7. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g3-hundredths-as-fractions
- **warm-2** (quick): Subtract452 − 138 =
  - S: Write 452 over 138, ones under ones. Ones: 2 is less than 8. Exchange 1 ten for 10 ones. Take away in each column.

## g3-lines-of-symmetry
- **warm-3** (quick): Column subtraction503 − 268 =
  - S: Write 503 over 268, ones under ones. Ones: 3 is less than 8. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g3-make-shapes
- **warm-3** (quick): Subtract406 − 158 =
  - S: Write 406 over 158, ones under ones. Ones: 6 is less than 8. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g3-multiply-a-3-digit-number-by-a-1-digit-number
- **warm-0** (quick): Add and subtract305 − 128 =
  - S: Write 305 over 128, ones under ones. Ones: 5 is less than 8. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g3-multiply-by-1-and-0
- **warm-2** (quick): Subtract 3-digit numbers503 − 128 =
  - S: Write 503 over 128, ones under ones. Ones: 3 is less than 8. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g3-order-decimals
- **warm-3** (quick): Subtraction602 − 245 =
  - S: Write 602 over 245, ones under ones. Ones: 2 is less than 5. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g3-properties-of-multiplication-commutative-identity-and-distributive
- **warm-3** (quick): Add and subtract352 − 27 =
  - S: Write 352 over 27, ones under ones. Ones: 2 is less than 7. Exchange 1 ten for 10 ones. Take away in each column.

## g3-round-to-the-nearest-whole-number
- **warm-3** (quick): Subtract 3-digit numbers500 − 236 =
  - S: Write 500 over 236, ones under ones. Ones: there are no ones to take away 6. There are no tens either. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models
- **youdo-4** (line): ★★ Solve in columns. 837 − 659 =
  - M: Make 837 with place value counters: 8 hundreds, 3 tens and 7 ones. We take away 659, so do not make it.
  - M: Start with the ones. There are not enough ones to take away 9. Exchange 1 ten for 10 ones.
  - M: Take away 9 ones.
  - M: There are not enough tens to take away 5. Exchange 1 hundred for 10 tens.
  - M: Take away 5 tens.
  - M: Take away 6 hundreds.
  - M: Count the counters that are left in each column.
  - S: Write 837 over 659 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: 7 is less than 9. Exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 2 and ones 17.
  - S: Tens: 2 is less than 5. Exchange 1 hundred for 10 tens. Cross out and write the new numbers: hundreds 7 and tens 12.
  - S: So take away in each column: ones 17 − 9, tens 12 − 5 and hundreds 7 − 6. Write the answer in each column.

## g3-subtract-two-4-digit-numbers-more-than-one-exchange
- **ido-0** (full): Subtract 435 − 268. Use the place value chart.
  - M: Make 435 with place value counters: 4 hundreds, 3 tens and 5 ones. We take away 268, so do not make it.
  - M: Start with the ones. There are not enough ones to take away 8. Exchange 1 ten for 10 ones.
  - M: Take away 8 ones.
  - M: There are not enough tens to take away 6. Exchange 1 hundred for 10 tens.
  - M: Take away 6 tens.
  - M: Take away 2 hundreds.
  - M: Count the counters that are left in each column.
  - S: Write 435 over 268 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: 5 is less than 8. Exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 2 and ones 15.
  - S: Tens: 2 is less than 6. Exchange 1 hundred for 10 tens. Cross out and write the new numbers: hundreds 3 and tens 12.
  - S: So take away in each column: ones 15 − 8, tens 12 − 6 and hundreds 3 − 2. Write the answer in each column.
- **ido-1** (full): Subtract 402 − 119. There are no tens.
  - M: Make 402 with place value counters: 4 hundreds and 2 ones. We take away 119, so do not make it.
  - M: Start with the ones. There are not enough ones to take away 9. There are no tens either. Exchange 1 hundred for 10 tens.
  - M: Then exchange 1 ten for 10 ones.
  - M: Take away 9 ones.
  - M: Take away 1 ten and 1 hundred.
  - M: Count the counters that are left in each column.
  - S: Write 402 over 119 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: 2 is less than 9, and there are no tens. Exchange 1 hundred for 10 tens. Cross out and write the new numbers: hundreds 3 and tens 10.
  - S: Now exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 9 and ones 12.
  - S: So take away in each column: ones 12 − 9, tens 9 − 1 and hundreds 3 − 1. Write the answer in each column.
- **ido-2** (full): Subtract 500 − 174.
  - M: Make 500 with place value counters: 5 hundreds. We take away 174, so do not make it.
  - M: Start with the ones. There are no ones to take away 4. There are no tens either. Exchange 1 hundred for 10 tens.
  - M: Then exchange 1 ten for 10 ones.
  - M: Take away 4 ones.
  - M: Take away 7 tens and 1 hundred.
  - M: Count the counters that are left in each column.
  - S: Write 500 over 174 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: there are no ones to take away 4, and there are no tens. Exchange 1 hundred for 10 tens. Cross out and write the new numbers: hundreds 4 and tens 10.
  - S: Now exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 9 and ones 10.
  - S: So take away in each column: ones 10 − 4, tens 9 − 7 and hundreds 4 − 1. Write the answer in each column.
- **wedo-0** (full): Subtract 461 − 278.
  - M: Make 461 with place value counters: 4 hundreds, 6 tens and 1 one. We take away 278, so do not make it.
  - M: Start with the ones. There are not enough ones to take away 8. Exchange 1 ten for 10 ones.
  - M: Take away 8 ones.
  - M: There are not enough tens to take away 7. Exchange 1 hundred for 10 tens.
  - M: Take away 7 tens.
  - M: Take away 2 hundreds.
  - M: Count the counters that are left in each column.
  - S: Write 461 over 278 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: 1 is less than 8. Exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 5 and ones 11.
  - S: Tens: 5 is less than 7. Exchange 1 hundred for 10 tens. Cross out and write the new numbers: hundreds 3 and tens 15.
  - S: So take away in each column: ones 11 − 8, tens 15 − 7 and hundreds 3 − 2. Write the answer in each column.
- **youdo-0** (line): ★ Subtract 725 − 436.
  - M: Make 725 with place value counters: 7 hundreds, 2 tens and 5 ones. We take away 436, so do not make it.
  - M: Start with the ones. There are not enough ones to take away 6. Exchange 1 ten for 10 ones.
  - M: Take away 6 ones.
  - M: There are not enough tens to take away 3. Exchange 1 hundred for 10 tens.
  - M: Take away 3 tens.
  - M: Take away 4 hundreds.
  - M: Count the counters that are left in each column.
  - S: Write 725 over 436 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: 5 is less than 6. Exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 1 and ones 15.
  - S: Tens: 1 is less than 3. Exchange 1 hundred for 10 tens. Cross out and write the new numbers: hundreds 6 and tens 11.
  - S: So take away in each column: ones 15 − 6, tens 11 − 3 and hundreds 6 − 4. Write the answer in each column.
- **youdo-1** (line): ★ Subtract 712 − 398. Line up the digits.
  - M: Make 712 with place value counters: 7 hundreds, 1 ten and 2 ones. We take away 398, so do not make it.
  - M: Start with the ones. There are not enough ones to take away 8. Exchange 1 ten for 10 ones.
  - M: Take away 8 ones.
  - M: There are no tens to take away 9. Exchange 1 hundred for 10 tens.
  - M: Take away 9 tens.
  - M: Take away 3 hundreds.
  - M: Count the counters that are left in each column.
  - S: Write 712 over 398 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: 2 is less than 8. Exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 0 and ones 12.
  - S: Tens: there are no tens to take away 9. Exchange 1 hundred for 10 tens. Cross out and write the new numbers: hundreds 6 and tens 10.
  - S: So take away in each column: ones 12 − 8, tens 10 − 9 and hundreds 6 − 3. Write the answer in each column.
- **youdo-2** (line): ★ Subtract 654 − 178. Use the place value chart. 654 − 178 =
  - M: Make 654 with place value counters: 6 hundreds, 5 tens and 4 ones. We take away 178, so do not make it.
  - M: Start with the ones. There are not enough ones to take away 8. Exchange 1 ten for 10 ones.
  - M: Take away 8 ones.
  - M: There are not enough tens to take away 7. Exchange 1 hundred for 10 tens.
  - M: Take away 7 tens.
  - M: Take away 1 hundred.
  - M: Count the counters that are left in each column.
  - S: Write 654 over 178 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: 4 is less than 8. Exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 4 and ones 14.
  - S: Tens: 4 is less than 7. Exchange 1 hundred for 10 tens. Cross out and write the new numbers: hundreds 5 and tens 14.
  - S: So take away in each column: ones 14 − 8, tens 14 − 7 and hundreds 5 − 1. Write the answer in each column.
- **youdo-3** (line): ★★ 502 − 263 =
  - M: Make 502 with place value counters: 5 hundreds and 2 ones. We take away 263, so do not make it.
  - M: Start with the ones. There are not enough ones to take away 3. There are no tens either. Exchange 1 hundred for 10 tens.
  - M: Then exchange 1 ten for 10 ones.
  - M: Take away 3 ones.
  - M: Take away 6 tens and 2 hundreds.
  - M: Count the counters that are left in each column.
  - S: Write 502 over 263 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: 2 is less than 3, and there are no tens. Exchange 1 hundred for 10 tens. Cross out and write the new numbers: hundreds 4 and tens 10.
  - S: Now exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 9 and ones 12.
  - S: So take away in each column: ones 12 − 3, tens 9 − 6 and hundreds 4 − 2. Write the answer in each column.
- **exit-0** (pill): Subtract 634 − 275.
  - M: Make 634 with place value counters: 6 hundreds, 3 tens and 4 ones. We take away 275, so do not make it.
  - M: Start with the ones. There are not enough ones to take away 5. Exchange 1 ten for 10 ones.
  - M: Take away 5 ones.
  - M: There are not enough tens to take away 7. Exchange 1 hundred for 10 tens.
  - M: Take away 7 tens.
  - M: Take away 2 hundreds.
  - M: Count the counters that are left in each column.
  - S: Write 634 over 275 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: 4 is less than 5. Exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 2 and ones 14.
  - S: Tens: 2 is less than 7. Exchange 1 hundred for 10 tens. Cross out and write the new numbers: hundreds 5 and tens 12.
  - S: So take away in each column: ones 14 − 5, tens 12 − 7 and hundreds 5 − 2. Write the answer in each column.
- **exit-1** (pill): Subtract 702 − 128.
  - M: Make 702 with place value counters: 7 hundreds and 2 ones. We take away 128, so do not make it.
  - M: Start with the ones. There are not enough ones to take away 8. There are no tens either. Exchange 1 hundred for 10 tens.
  - M: Then exchange 1 ten for 10 ones.
  - M: Take away 8 ones.
  - M: Take away 2 tens and 1 hundred.
  - M: Count the counters that are left in each column.
  - S: Write 702 over 128 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: 2 is less than 8, and there are no tens. Exchange 1 hundred for 10 tens. Cross out and write the new numbers: hundreds 6 and tens 10.
  - S: Now exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 9 and ones 12.
  - S: So take away in each column: ones 12 − 8, tens 9 − 2 and hundreds 6 − 1. Write the answer in each column.
- **youdo-4** (line): ★★ 910 − 456 =
  - M: Make 910 with place value counters: 9 hundreds and 1 ten. We take away 456, so do not make it.
  - M: Start with the ones. There are no ones to take away 6. Exchange 1 ten for 10 ones.
  - M: Take away 6 ones.
  - M: There are no tens to take away 5. Exchange 1 hundred for 10 tens.
  - M: Take away 5 tens.
  - M: Take away 4 hundreds.
  - M: Count the counters that are left in each column.
  - S: Write 910 over 456 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: there are no ones to take away 6. Exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 0 and ones 10.
  - S: Tens: there are no tens to take away 5. Exchange 1 hundred for 10 tens. Cross out and write the new numbers: hundreds 8 and tens 10.
  - S: So take away in each column: ones 10 − 6, tens 10 − 5 and hundreds 8 − 4. Write the answer in each column.

## g3-subtract-two-4-digit-numbers-one-exchange
- **ido-0** (full): Work out 454 − 182. Use the counters. 454 − 182 =
  - M: Make 454 with place value counters: 4 hundreds, 5 tens and 4 ones. We take away 182, so do not make it.
  - M: Start with the ones. Take away 2 ones.
  - M: There are not enough tens to take away 8. Exchange 1 hundred for 10 tens.
  - M: Take away 8 tens.
  - M: Take away 1 hundred.
  - M: Count the counters that are left in each column.
  - S: Write 454 over 182 in a place value chart. Line up the ones. Start with the ones.
  - S: Tens: 5 is less than 8. Exchange 1 hundred for 10 tens. Cross out and write the new numbers: hundreds 3 and tens 15.
  - S: So take away in each column: ones 4 − 2, tens 15 − 8 and hundreds 3 − 1. Write the answer in each column.
- **ido-1** (full): Work out 829 − 145.
  - M: Make 829 with place value counters: 8 hundreds, 2 tens and 9 ones. We take away 145, so do not make it.
  - M: Start with the ones. Take away 5 ones.
  - M: There are not enough tens to take away 4. Exchange 1 hundred for 10 tens.
  - M: Take away 4 tens.
  - M: Take away 1 hundred.
  - M: Count the counters that are left in each column.
  - S: Write 829 over 145 in a place value chart. Line up the ones. Start with the ones.
  - S: Tens: 2 is less than 4. Exchange 1 hundred for 10 tens. Cross out and write the new numbers: hundreds 7 and tens 12.
  - S: So take away in each column: ones 9 − 5, tens 12 − 4 and hundreds 7 − 1. Write the answer in each column.
- **ido-2** (full): Work out 472 − 238.
  - M: Make 472 with place value counters: 4 hundreds, 7 tens and 2 ones. We take away 238, so do not make it.
  - M: Start with the ones. There are not enough ones to take away 8. Exchange 1 ten for 10 ones.
  - M: Take away 8 ones.
  - M: Take away 3 tens and 2 hundreds.
  - M: Count the counters that are left in each column.
  - S: Write 472 over 238 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: 2 is less than 8. Exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 6 and ones 12.
  - S: So take away in each column: ones 12 − 8, tens 6 − 3 and hundreds 4 − 2. Write the answer in each column.
- **wedo-1** (line): Work out 583 − 264.
  - M: Make 583 with place value counters: 5 hundreds, 8 tens and 3 ones. We take away 264, so do not make it.
  - M: Start with the ones. There are not enough ones to take away 4. Exchange 1 ten for 10 ones.
  - M: Take away 4 ones.
  - M: Take away 6 tens and 2 hundreds.
  - M: Count the counters that are left in each column.
  - S: Write 583 over 264 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: 3 is less than 4. Exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 7 and ones 13.
  - S: So take away in each column: ones 13 − 4, tens 7 − 6 and hundreds 5 − 2. Write the answer in each column.
- **youdo-0** (line): ★ Complete the column subtraction.
  - M: Make 476 with place value counters: 4 hundreds, 7 tens and 6 ones. We take away 158, so do not make it.
  - M: Start with the ones. There are not enough ones to take away 8. Exchange 1 ten for 10 ones.
  - M: Take away 8 ones.
  - M: Take away 5 tens and 1 hundred.
  - M: Count the counters that are left in each column.
  - S: Write 476 over 158 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: 6 is less than 8. Exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 6 and ones 16.
  - S: So take away in each column: ones 16 − 8, tens 6 − 5 and hundreds 4 − 1. Write the answer in each column.
- **youdo-1** (line): ★ Complete the column subtraction.
  - M: Make 629 with place value counters: 6 hundreds, 2 tens and 9 ones. We take away 472, so do not make it.
  - M: Start with the ones. Take away 2 ones.
  - M: There are not enough tens to take away 7. Exchange 1 hundred for 10 tens.
  - M: Take away 7 tens.
  - M: Take away 4 hundreds.
  - M: Count the counters that are left in each column.
  - S: Write 629 over 472 in a place value chart. Line up the ones. Start with the ones.
  - S: Tens: 2 is less than 7. Exchange 1 hundred for 10 tens. Cross out and write the new numbers: hundreds 5 and tens 12.
  - S: So take away in each column: ones 9 − 2, tens 12 − 7 and hundreds 5 − 4. Write the answer in each column.
- **youdo-2** (line): ★ Work out. 835 − 416 =
  - M: Make 835 with place value counters: 8 hundreds, 3 tens and 5 ones. We take away 416, so do not make it.
  - M: Start with the ones. There are not enough ones to take away 6. Exchange 1 ten for 10 ones.
  - M: Take away 6 ones.
  - M: Take away 1 ten and 4 hundreds.
  - M: Count the counters that are left in each column.
  - S: Write 835 over 416 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: 5 is less than 6. Exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 2 and ones 15.
  - S: So take away in each column: ones 15 − 6, tens 2 − 1 and hundreds 8 − 4. Write the answer in each column.
- **youdo-3** (line): ★★ Work out. 527 − 62 =
  - M: Make 527 with place value counters: 5 hundreds, 2 tens and 7 ones. We take away 62, so do not make it.
  - M: Start with the ones. Take away 2 ones.
  - M: There are not enough tens to take away 6. Exchange 1 hundred for 10 tens.
  - M: Take away 6 tens.
  - M: Count the counters that are left in each column.
  - S: Write 527 over 62 in a place value chart. Line up the ones. Start with the ones.
  - S: Tens: 2 is less than 6. Exchange 1 hundred for 10 tens. Cross out and write the new numbers: hundreds 4 and tens 12.
  - S: So take away in each column: ones 7 − 2, tens 12 − 6 and hundreds: nothing to take away. Write the answer in each column.
- **exit-0** (pill): Work out. 361 − 255 =
  - M: Make 361 with place value counters: 3 hundreds, 6 tens and 1 one. We take away 255, so do not make it.
  - M: Start with the ones. There are not enough ones to take away 5. Exchange 1 ten for 10 ones.
  - M: Take away 5 ones.
  - M: Take away 5 tens and 2 hundreds.
  - M: Count the counters that are left in each column.
  - S: Write 361 over 255 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: 1 is less than 5. Exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 5 and ones 11.
  - S: So take away in each column: ones 11 − 5, tens 5 − 5 and hundreds 3 − 2. Write the answer in each column.

## g3-subtract-two-fractions
- **warm-2** (quick): Subtract612 − 347 =
  - S: Write 612 over 347, ones under ones. Ones: 2 is less than 7. Exchange 1 ten for 10 ones. Tens: there are no tens to take away 4. Exchange 1 hundred for 10 tens. Take away in each column.

## g3-tenths-on-a-number-line
- **warm-3** (quick): Subtract 3-digit numbers504 − 238 = (column method)
  - S: Write 504 over 238, ones under ones. Ones: 4 is less than 8. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g3-what-is-area
- **warm-3** (quick): Subtract562 − 238 =
  - S: Write 562 over 238, ones under ones. Ones: 2 is less than 8. Exchange 1 ten for 10 ones. Take away in each column.

## g4-add-and-subtract-decimals-across-1
- **warm-3** (quick): Subtract 3-digit numbers400 − 135 = (column method)
  - S: Write 400 over 135, ones under ones. Ones: there are no ones to take away 5. There are no tens either. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-add-decimals-with-the-same-number-of-decimal-places
- **warm-1** (quick): Subtraction632 − 258 =
  - S: Write 632 over 258, ones under ones. Ones: 2 is less than 8. Exchange 1 ten for 10 ones. Tens: 2 is less than 5. Exchange 1 hundred for 10 tens. Take away in each column.

## g4-add-fractions-within-1
- **warm-3** (quick): Subtraction524 − 187 =
  - S: Write 524 over 187, ones under ones. Ones: 4 is less than 7. Exchange 1 ten for 10 ones. Tens: 1 is less than 8. Exchange 1 hundred for 10 tens. Take away in each column.

## g4-add-to-a-mixed-number
- **warm-3** (quick): Subtract605 − 238 =
  - S: Write 605 over 238, ones under ones. Ones: 5 is less than 8. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-calculate-angles-around-a-point
- **warm-3** (quick): Column subtraction502 − 148 =
  - S: Write 502 over 148, ones under ones. Ones: 2 is less than 8. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-calculate-with-timetables
- **warm-3** (quick): Subtraction604 − 275 =
  - S: Write 604 over 275, ones under ones. Ones: 4 is less than 5. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-classify-angles
- **warm-3** (quick): Subtraction756 − 389 =
  - S: Write 756 over 389, ones under ones. Ones: 6 is less than 9. Exchange 1 ten for 10 ones. Tens: 4 is less than 8. Exchange 1 hundred for 10 tens. Take away in each column.

## g4-common-factors
- **warm-2** (quick): Subtract524 − 267 =
  - S: Write 524 over 267, ones under ones. Ones: 4 is less than 7. Exchange 1 ten for 10 ones. Tens: 1 is less than 6. Exchange 1 hundred for 10 tens. Take away in each column.

## g4-compare-and-order-numbers-to-1000000
- **warm-3** (quick): Subtraction612 − 348 =
  - S: Write 612 over 348, ones under ones. Ones: 2 is less than 8. Exchange 1 ten for 10 ones. Tens: there are no tens to take away 4. Exchange 1 hundred for 10 tens. Take away in each column.

## g4-convert-between-metric-and-imperial-units
- **warm-3** (quick): Subtraction700 − 365 =
  - S: Write 700 over 365, ones under ones. Ones: there are no ones to take away 5. There are no tens either. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-convert-improper-fractions-to-mixed-numbers
- **warm-3** (quick): Subtract567 − 289 =
  - S: Write 567 over 289, ones under ones. Ones: 7 is less than 9. Exchange 1 ten for 10 ones. Tens: 5 is less than 8. Exchange 1 hundred for 10 tens. Take away in each column.

## g4-convert-units-of-time
- **warm-3** (quick): Subtract702 − 358 =
  - S: Write 702 over 358, ones under ones. Ones: 2 is less than 8. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-count-through-zero-in-1s
- **warm-3** (quick): Subtraction615 − 238 =
  - S: Write 615 over 238, ones under ones. Ones: 5 is less than 8. Exchange 1 ten for 10 ones. Tens: there are no tens to take away 3. Exchange 1 hundred for 10 tens. Take away in each column.

## g4-count-through-zero-in-multiples
- **warm-1** (quick): Subtract653 − 248 =
  - S: Write 653 over 248, ones under ones. Ones: 3 is less than 8. Exchange 1 ten for 10 ones. Take away in each column.

## g4-customary-capacity-cups-pints-quarts-and-gallons
- **warm-2** (quick): Subtract605 − 238 =
  - S: Write 605 over 238, ones under ones. Ones: 5 is less than 8. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-decimals-up-to-2-decimal-places
- **warm-3** (quick): Subtract406 − 258 =
  - S: Write 406 over 258, ones under ones. Ones: 6 is less than 8. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-divide-with-an-area-model
- **warm-2** (quick): Subtract3,605 − 1,248 =
  - S: Write 3,605 over 1,248, ones under ones. Ones: 5 is less than 8. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-equivalent-fractions-decimals-and-percentages
- **warm-3** (quick): Subtract452 − 178 =
  - S: Write 452 over 178, ones under ones. Ones: 2 is less than 8. Exchange 1 ten for 10 ones. Tens: 4 is less than 7. Exchange 1 hundred for 10 tens. Take away in each column.

## g4-factors
- **warm-2** (quick): Subtract736 − 258 =
  - S: Write 736 over 258, ones under ones. Ones: 6 is less than 8. Exchange 1 ten for 10 ones. Tens: 2 is less than 5. Exchange 1 hundred for 10 tens. Take away in each column.

## g4-find-fractions-equivalent-to-a-unit-fraction
- **warm-0** (quick): Subtract732 − 458 =
  - S: Write 732 over 458, ones under ones. Ones: 2 is less than 8. Exchange 1 ten for 10 ones. Tens: 2 is less than 5. Exchange 1 hundred for 10 tens. Take away in each column.

## g4-find-missing-numbers
- **pre-2** (quick): 1,000 − 473 =
  - S: Write 1,000 over 473, ones under ones. Ones: there are no ones to take away 3. There are no tens or hundreds either. Exchange 1 thousand for 10 hundreds, then exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-fraction-of-an-amount
- **warm-2** (quick): Subtract526 − 318 =
  - S: Write 526 over 318, ones under ones. Ones: 6 is less than 8. Exchange 1 ten for 10 ones. Take away in each column.

## g4-kilograms-and-kilometres
- **warm-3** (quick): Subtract504 − 167 =
  - S: Write 504 over 167, ones under ones. Ones: 4 is less than 7. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-line-plots-with-fractions
- **warm-2** (quick): Add and subtract402 − 156 =
  - S: Write 402 over 156, ones under ones. Ones: 2 is less than 6. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-measure-angles-up-to-180
- **warm-3** (quick): Subtraction400 − 125 =
  - S: Write 400 over 125, ones under ones. Ones: there are no ones to take away 5. There are no tens either. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-measurement-word-problems-distance-time-mass-money-and-capacity
- **warm-2** (quick): Subtract500 − 365 =
  - S: Write 500 over 365, ones under ones. Ones: there are no ones to take away 5. There are no tens either. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-mental-strategies
- **youdo-5** (line): ★★ Find 6,254 − 2,138. Use the column method.
  - M: Make 6,254 with place value counters: 6 thousands, 2 hundreds, 5 tens and 4 ones. We take away 2,138, so do not make it.
  - M: Start with the ones. There are not enough ones to take away 8. Exchange 1 ten for 10 ones.
  - M: Take away 8 ones.
  - M: Take away 3 tens, 1 hundred and 2 thousands.
  - M: Count the counters that are left in each column.
  - S: Write 6,254 over 2,138 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: 4 is less than 8. Exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 4 and ones 14.
  - S: So take away in each column, from the ones. Use the new numbers: ones 14 − 8 and tens 4 − 3. Write the answer in each column.

## g4-millimetres-and-millilitres
- **warm-3** (quick): Subtract 3-digit numbers635 − 248 =
  - S: Write 635 over 248, ones under ones. Ones: 5 is less than 8. Exchange 1 ten for 10 ones. Tens: 2 is less than 4. Exchange 1 hundred for 10 tens. Take away in each column.

## g4-multi-step-addition-and-subtraction-problems
- **pre-0** (quick): 7,114 − 2,009 =
  - S: Write 7,114 over 2,009, ones under ones. Ones: 4 is less than 9. Exchange 1 ten for 10 ones. Take away in each column.

## g4-multiples
- **warm-1** (quick): Add and subtract506 − 248 =
  - S: Write 506 over 248, ones under ones. Ones: 6 is less than 8. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-multiplicative-comparison-word-problems-how-many-times-as-many-unknown-multiplier
- **warm-2** (quick): Subtract603 − 257 =
  - S: Write 603 over 257, ones under ones. Ones: 3 is less than 7. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-multiply-a-mixed-number-by-an-integer
- **warm-1** (quick): Subtract702 − 348 =
  - S: Write 702 over 348, ones under ones. Ones: 2 is less than 8. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-multiply-and-divide-multiples-of-10-using-basic-facts-e-g-90-x-50-300-30
- **warm-2** (quick): Add and subtract604 − 278 =
  - S: Write 604 over 278, ones under ones. Ones: 4 is less than 8. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-order-and-compare-any-decimals-with-up-to-3-decimal-places
- **warm-3** (quick): Subtract503 − 276 =
  - S: Write 503 over 276, ones under ones. Ones: 3 is less than 6. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-order-fractions-less-than-1
- **warm-3** (quick): Subtract904 − 518 =
  - S: Write 904 over 518, ones under ones. Ones: 4 is less than 8. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-percentages-as-fractions
- **warm-3** (quick): Subtract532 − 164 =
  - S: Write 532 over 164, ones under ones. Ones: 2 is less than 4. Exchange 1 ten for 10 ones. Tens: 2 is less than 6. Exchange 1 hundred for 10 tens. Take away in each column.

## g4-perimeter-of-polygons
- **warm-3** (quick): Subtract 3-digit numbers500 − 125 = (column method)
  - S: Write 500 over 125, ones under ones. Ones: there are no ones to take away 5. There are no tens either. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-perimeter-of-rectangles
- **warm-3** (quick): Subtraction530 − 147 =
  - S: Write 530 over 147, ones under ones. Ones: there are no ones to take away 7. Exchange 1 ten for 10 ones. Tens: 2 is less than 4. Exchange 1 hundred for 10 tens. Take away in each column.

## g4-points-lines-line-segments-and-rays
- **warm-2** (quick): Subtract702 − 358 =
  - S: Write 702 over 358, ones under ones. Ones: 2 is less than 8. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-read-and-interpret-line-graphs
- **warm-2** (quick): Subtract642 − 318 =
  - S: Write 642 over 318, ones under ones. Ones: 2 is less than 8. Exchange 1 ten for 10 ones. Take away in each column.

## g4-read-and-interpret-tables
- **warm-3** (quick): Column subtraction604 − 275 =
  - S: Write 604 over 275, ones under ones. Ones: 4 is less than 5. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-roman-numerals-to-1000
- **warm-3** (quick): Subtract605 − 287 =
  - S: Write 605 over 287, ones under ones. Ones: 5 is less than 7. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-subtract-decimals-with-the-same-number-of-decimal-places
- **warm-3** (quick): Subtract425 − 168 =
  - S: Write 425 over 168, ones under ones. Ones: 5 is less than 8. Exchange 1 ten for 10 ones. Tens: 1 is less than 6. Exchange 1 hundred for 10 tens. Take away in each column.

## g4-subtract-fractions
- **warm-3** (quick): Subtract506 − 245 =
  - S: Write 506 over 245, ones under ones. Tens: there are no tens to take away 4. Exchange 1 hundred for 10 tens. Take away in each column.

## g4-subtract-from-a-mixed-number
- **warm-3** (quick): Subtract723 − 458 =
  - S: Write 723 over 458, ones under ones. Ones: 3 is less than 8. Exchange 1 ten for 10 ones. Tens: 1 is less than 5. Exchange 1 hundred for 10 tens. Take away in each column.

## g4-subtract-whole-numbers-with-more-than-four-digits
- **pre-0** (quick): 5,841 − 1,920 =
  - S: Write 5,841 over 1,920, ones under ones. Hundreds: 8 is less than 9. Exchange 1 thousand for 10 hundreds. Take away in each column.
- **ido-1** (full): Find 31,534 − 3,274. Line up the ones first.
  - M: Make 31,534 with place value counters: 3 ten thousands, 1 thousand, 5 hundreds, 3 tens and 4 ones. We take away 3,274, so do not make it.
  - M: Start with the ones. Take away 4 ones.
  - M: There are not enough tens to take away 7. Exchange 1 hundred for 10 tens.
  - M: Take away 7 tens.
  - M: Take away 2 hundreds.
  - M: There are not enough thousands to take away 3. Exchange 1 ten thousand for 10 thousands.
  - M: Take away 3 thousands.
  - M: Count the counters that are left in each column.
  - S: Write 31,534 over 3,274 in a place value chart. Line up the ones. Start with the ones.
  - S: Tens: 3 is less than 7. Exchange 1 hundred for 10 tens. Cross out and write the new numbers: hundreds 4 and tens 13.
  - S: Thousands: 1 is less than 3. Exchange 1 ten thousand for 10 thousands. Cross out and write the new numbers: ten thousands 2 and thousands 11.
  - S: So take away in each column, from the ones. Use the new numbers: tens 13 − 7, hundreds 4 − 2 and thousands 11 − 3. Nothing is under the ten thousands: write the top number there. Write the answer in each column.
- **ido-2** (full): Find 30,723 − 4,516. There is a 0. Exchange across it.
  - M: Make 30,723 with place value counters: 3 ten thousands, 7 hundreds, 2 tens and 3 ones. We take away 4,516, so do not make it.
  - M: Start with the ones. There are not enough ones to take away 6. Exchange 1 ten for 10 ones.
  - M: Take away 6 ones.
  - M: Take away 1 ten and 5 hundreds.
  - M: There are no thousands to take away 4. Exchange 1 ten thousand for 10 thousands.
  - M: Take away 4 thousands.
  - M: Count the counters that are left in each column.
  - S: Write 30,723 over 4,516 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: 3 is less than 6. Exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 1 and ones 13.
  - S: Thousands: there are no thousands to take away 4. Exchange 1 ten thousand for 10 thousands. Cross out and write the new numbers: ten thousands 2 and thousands 10.
  - S: So take away in each column, from the ones. Use the new numbers: ones 13 − 6, tens 1 − 1 and thousands 10 − 4. Nothing is under the ten thousands: write the top number there. Write the answer in each column.
- **wedo-0** (full): Subtract. Use the columns.
  - M: Make 4,214 with place value counters: 4 thousands, 2 hundreds, 1 ten and 4 ones. We take away 2,539, so do not make it.
  - M: Start with the ones. There are not enough ones to take away 9. Exchange 1 ten for 10 ones.
  - M: Take away 9 ones.
  - M: There are no tens to take away 3. Exchange 1 hundred for 10 tens.
  - M: Take away 3 tens.
  - M: There are not enough hundreds to take away 5. Exchange 1 thousand for 10 hundreds.
  - M: Take away 5 hundreds and 2 thousands.
  - M: Count the counters that are left in each column.
  - S: Write 4,214 over 2,539 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: 4 is less than 9. Exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 0 and ones 14.
  - S: Tens: there are no tens to take away 3. Exchange 1 hundred for 10 tens. Cross out and write the new numbers: hundreds 1 and tens 10.
  - S: Hundreds: 1 is less than 5. Exchange 1 thousand for 10 hundreds. Cross out and write the new numbers: thousands 3 and hundreds 11.
  - S: So take away in each column, from the ones. Use the new numbers: ones 14 − 9, tens 10 − 3, hundreds 11 − 5 and thousands 3 − 2. Write the answer in each column.
- **youdo-1** (line): ★ Subtract. Is there an exchange?
  - M: Make 46,832 with place value counters: 4 ten thousands, 6 thousands, 8 hundreds, 3 tens and 2 ones. We take away 19,024, so do not make it.
  - M: Start with the ones. There are not enough ones to take away 4. Exchange 1 ten for 10 ones.
  - M: Take away 4 ones.
  - M: Take away 2 tens.
  - M: There are not enough thousands to take away 9. Exchange 1 ten thousand for 10 thousands.
  - M: Take away 9 thousands.
  - M: Take away 1 ten thousand.
  - M: Count the counters that are left in each column.
  - S: Write 46,832 over 19,024 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: 2 is less than 4. Exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 2 and ones 12.
  - S: Thousands: 6 is less than 9. Exchange 1 ten thousand for 10 thousands. Cross out and write the new numbers: ten thousands 3 and thousands 16.
  - S: So take away in each column, from the ones. Use the new numbers: ones 12 − 4, tens 2 − 2, thousands 16 − 9 and ten thousands 3 − 1. Write the answer in each column.
- **youdo-2** (line): ★ Subtract. 34,520 − 679 =
  - M: Make 34,520 with place value counters: 3 ten thousands, 4 thousands, 5 hundreds and 2 tens. We take away 679, so do not make it.
  - M: Start with the ones. There are no ones to take away 9. Exchange 1 ten for 10 ones.
  - M: Take away 9 ones.
  - M: There are not enough tens to take away 7. Exchange 1 hundred for 10 tens.
  - M: Take away 7 tens.
  - M: There are not enough hundreds to take away 6. Exchange 1 thousand for 10 hundreds.
  - M: Take away 6 hundreds.
  - M: Count the counters that are left in each column.
  - S: Write 34,520 over 679 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: there are no ones to take away 9. Exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 1 and ones 10.
  - S: Tens: 1 is less than 7. Exchange 1 hundred for 10 tens. Cross out and write the new numbers: hundreds 4 and tens 11.
  - S: Hundreds: 4 is less than 6. Exchange 1 thousand for 10 hundreds. Cross out and write the new numbers: thousands 3 and hundreds 14.
  - S: So take away in each column, from the ones. Use the new numbers: ones 10 − 9, tens 11 − 7 and hundreds 14 − 6. Nothing is under the thousands and ten thousands: write the top numbers there. Write the answer in each column.
- **youdo-3** (line): ★★ Subtract. Use the columns.
  - M: Make 245,630 with place value counters: 2 hundred thousands, 4 ten thousands, 5 thousands, 6 hundreds and 3 tens. We take away 128,415, so do not make it.
  - M: Start with the ones. There are no ones to take away 5. Exchange 1 ten for 10 ones.
  - M: Take away 5 ones.
  - M: Take away 1 ten and 4 hundreds.
  - M: There are not enough thousands to take away 8. Exchange 1 ten thousand for 10 thousands.
  - M: Take away 8 thousands.
  - M: Take away 2 ten thousands and 1 hundred thousand.
  - M: Count the counters that are left in each column.
  - S: Write 245,630 over 128,415 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: there are no ones to take away 5. Exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 2 and ones 10.
  - S: Thousands: 5 is less than 8. Exchange 1 ten thousand for 10 thousands. Cross out and write the new numbers: ten thousands 3 and thousands 15.
  - S: So take away in each column, from the ones. Use the new numbers: ones 10 − 5, tens 2 − 1, thousands 15 − 8 and ten thousands 3 − 2. Write the answer in each column.
- **exit-0** (pill): Subtract. Use the columns.
  - M: Make 52,413 with place value counters: 5 ten thousands, 2 thousands, 4 hundreds, 1 ten and 3 ones. We take away 18,265, so do not make it.
  - M: Start with the ones. There are not enough ones to take away 5. Exchange 1 ten for 10 ones.
  - M: Take away 5 ones.
  - M: There are no tens to take away 6. Exchange 1 hundred for 10 tens.
  - M: Take away 6 tens and 2 hundreds.
  - M: There are not enough thousands to take away 8. Exchange 1 ten thousand for 10 thousands.
  - M: Take away 8 thousands and 1 ten thousand.
  - M: Count the counters that are left in each column.
  - S: Write 52,413 over 18,265 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: 3 is less than 5. Exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 0 and ones 13.
  - S: Tens: there are no tens to take away 6. Exchange 1 hundred for 10 tens. Cross out and write the new numbers: hundreds 3 and tens 10.
  - S: Thousands: 2 is less than 8. Exchange 1 ten thousand for 10 thousands. Cross out and write the new numbers: ten thousands 4 and thousands 12.
  - S: So take away in each column, from the ones. Use the new numbers: ones 13 − 5, tens 10 − 6, hundreds 3 − 2, thousands 12 − 8 and ten thousands 4 − 1. Write the answer in each column.
- **exit-1** (pill): Subtract. Use the column method. 10,000 − 3,456 =
  - M: Make 10,000 with place value counters: 1 ten thousand. We take away 3,456, so do not make it.
  - M: Start with the ones. There are no ones to take away 6. There are no tens, hundreds or thousands either. Exchange 1 ten thousand for 10 thousands.
  - M: Then exchange 1 thousand for 10 hundreds.
  - M: Then exchange 1 hundred for 10 tens.
  - M: Then exchange 1 ten for 10 ones.
  - M: Take away 6 ones.
  - M: Take away 5 tens, 4 hundreds and 3 thousands.
  - M: Count the counters that are left in each column.
  - S: Write 10,000 over 3,456 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: there are no ones to take away 6, and there are no tens, hundreds or thousands. Exchange 1 ten thousand for 10 thousands. Cross out and write the new numbers: ten thousands 0 and thousands 10.
  - S: Now exchange 1 thousand for 10 hundreds. Cross out and write the new numbers: thousands 9 and hundreds 10.
  - S: Then do the same: exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Cross out and write the new numbers: hundreds 9, tens 9 and ones 10.
  - S: So take away in each column, from the ones. Use the new numbers: ones 10 − 6, tens 9 − 5, hundreds 9 − 4 and thousands 9 − 3. No ten thousands are left. Write the answer in each column.

## g4-thousandths-on-a-place-value-chart
- **warm-3** (quick): Subtract400 − 136 =
  - S: Write 400 over 136, ones under ones. Ones: there are no ones to take away 6. There are no tens either. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-understand-negative-numbers
- **warm-2** (quick): Subtract500 − 125 =
  - S: Write 500 over 125, ones under ones. Ones: there are no ones to take away 5. There are no tens either. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g4-use-fractions-as-operators
- **warm-3** (quick): Subtract400 − 165 =
  - S: Write 400 over 165, ones under ones. Ones: there are no ones to take away 5. There are no tens either. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g5-add-and-subtract-integers
- **ido-2** (full): Subtract. Exchange when the top digit is too small.
  - M: Make 52,316 with place value counters: 5 ten thousands, 2 thousands, 3 hundreds, 1 ten and 6 ones. We take away 18,245, so do not make it.
  - M: Start with the ones. Take away 5 ones.
  - M: There are not enough tens to take away 4. Exchange 1 hundred for 10 tens.
  - M: Take away 4 tens.
  - M: Take away 2 hundreds.
  - M: There are not enough thousands to take away 8. Exchange 1 ten thousand for 10 thousands.
  - M: Take away 8 thousands and 1 ten thousand.
  - M: Count the counters that are left in each column.
  - S: Write 52,316 over 18,245 in a place value chart. Line up the ones. Start with the ones.
  - S: Tens: 1 is less than 4. Exchange 1 hundred for 10 tens. Cross out and write the new numbers: hundreds 2 and tens 11.
  - S: Thousands: 2 is less than 8. Exchange 1 ten thousand for 10 thousands. Cross out and write the new numbers: ten thousands 4 and thousands 12.
  - S: So take away in each column, from the ones. Use the new numbers: tens 11 − 4, hundreds 2 − 2, thousands 12 − 8 and ten thousands 4 − 1. Write the answer in each column.
- **wedo-2** (line): 703,450 − 268,125 =
  - M: Make 703,450 with place value counters: 7 hundred thousands, 3 thousands, 4 hundreds and 5 tens. We take away 268,125, so do not make it.
  - M: Start with the ones. There are no ones to take away 5. Exchange 1 ten for 10 ones.
  - M: Take away 5 ones.
  - M: Take away 2 tens and 1 hundred.
  - M: There are not enough thousands to take away 8. There are no ten thousands either. Exchange 1 hundred thousand for 10 ten thousands.
  - M: Then exchange 1 ten thousand for 10 thousands.
  - M: Take away 8 thousands, 6 ten thousands and 2 hundred thousands.
  - M: Count the counters that are left in each column.
  - S: Write 703,450 over 268,125 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: there are no ones to take away 5. Exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 4 and ones 10.
  - S: Thousands: 3 is less than 8, and there are no ten thousands. Exchange 1 hundred thousand for 10 ten thousands. Cross out and write the new numbers: hundred thousands 6 and ten thousands 10.
  - S: Now exchange 1 ten thousand for 10 thousands. Cross out and write the new numbers: ten thousands 9 and thousands 13.
  - S: So take away in each column, from the ones. Use the new numbers: ones 10 − 5, tens 4 − 2, thousands 13 − 8, ten thousands 9 − 6 and hundred thousands 6 − 2. Write the answer in each column.
- **youdo-3** (line): ★★ Work out 640,215 − 312,108. 640,215 − 312,108 =
  - M: Make 640,215 with place value counters: 6 hundred thousands, 4 ten thousands, 2 hundreds, 1 ten and 5 ones. We take away 312,108, so do not make it.
  - M: Start with the ones. There are not enough ones to take away 8. Exchange 1 ten for 10 ones.
  - M: Take away 8 ones.
  - M: Take away 1 hundred.
  - M: There are no thousands to take away 2. Exchange 1 ten thousand for 10 thousands.
  - M: Take away 2 thousands.
  - M: Take away 1 ten thousand and 3 hundred thousands.
  - M: Count the counters that are left in each column.
  - S: Write 640,215 over 312,108 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: 5 is less than 8. Exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 0 and ones 15.
  - S: Thousands: there are no thousands to take away 2. Exchange 1 ten thousand for 10 thousands. Cross out and write the new numbers: ten thousands 3 and thousands 10.
  - S: So take away in each column, from the ones. Use the new numbers: ones 15 − 8, tens 0 − 0, thousands 10 − 2 and ten thousands 3 − 1. Write the answer in each column.
- **youdo-1** (line): ★ Work out 4,214 − 2,539. 4,214 − 2,539 =
  - M: Make 4,214 with place value counters: 4 thousands, 2 hundreds, 1 ten and 4 ones. We take away 2,539, so do not make it.
  - M: Start with the ones. There are not enough ones to take away 9. Exchange 1 ten for 10 ones.
  - M: Take away 9 ones.
  - M: There are no tens to take away 3. Exchange 1 hundred for 10 tens.
  - M: Take away 3 tens.
  - M: There are not enough hundreds to take away 5. Exchange 1 thousand for 10 hundreds.
  - M: Take away 5 hundreds and 2 thousands.
  - M: Count the counters that are left in each column.
  - S: Write 4,214 over 2,539 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: 4 is less than 9. Exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 0 and ones 14.
  - S: Tens: there are no tens to take away 3. Exchange 1 hundred for 10 tens. Cross out and write the new numbers: hundreds 1 and tens 10.
  - S: Hundreds: 1 is less than 5. Exchange 1 thousand for 10 hundreds. Cross out and write the new numbers: thousands 3 and hundreds 11.
  - S: So take away in each column, from the ones. Use the new numbers: ones 14 − 9, tens 10 − 3, hundreds 11 − 5 and thousands 3 − 2. Write the answer in each column.

## g5-add-and-subtract-simple-fractions
- **warm-3** (quick): Subtract7,500 − 2,368 =
  - S: Write 7,500 over 2,368, ones under ones. Ones: there are no ones to take away 8. There are no tens either. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g5-angles-in-a-triangle-special-cases
- **warm-3** (quick): Subtract4,306 − 1,580 =
  - S: Write 4,306 over 1,580, ones under ones. Tens: there are no tens to take away 8. Exchange 1 hundred for 10 tens. Hundreds: 2 is less than 5. Exchange 1 thousand for 10 hundreds. Take away in each column.

## g5-common-factors
- **warm-2** (quick): Subtract6,000 − 2,450 =
  - S: Write 6,000 over 2,450, ones under ones. Tens: there are no tens to take away 5. There are no hundreds either. Exchange 1 thousand for 10 hundreds, then exchange 1 hundred for 10 tens. Take away in each column.

## g5-consolidation-of-arithmetic
- **youdo-1** (line): ★ Find the value of 4,503 − 2,178. 4,503 − 2,178 =
  - M: Make 4,503 with place value counters: 4 thousands, 5 hundreds and 3 ones. We take away 2,178, so do not make it.
  - M: Start with the ones. There are not enough ones to take away 8. There are no tens either. Exchange 1 hundred for 10 tens.
  - M: Then exchange 1 ten for 10 ones.
  - M: Take away 8 ones.
  - M: Take away 7 tens, 1 hundred and 2 thousands.
  - M: Count the counters that are left in each column.
  - S: Write 4,503 over 2,178 in a place value chart. Line up the ones. Start with the ones.
  - S: Ones: 3 is less than 8, and there are no tens. Exchange 1 hundred for 10 tens. Cross out and write the new numbers: hundreds 4 and tens 10.
  - S: Now exchange 1 ten for 10 ones. Cross out and write the new numbers: tens 9 and ones 13.
  - S: So take away in each column, from the ones. Use the new numbers: ones 13 − 8, tens 9 − 7 and hundreds 4 − 1. Write the answer in each column.

## g5-convert-customary-units-of-length-inches-feet-yards-miles
- **warm-2** (quick): Subtract3,508 − 1,276 =
  - S: Write 3,508 over 1,276, ones under ones. Tens: there are no tens to take away 7. Exchange 1 hundred for 10 tens. Take away in each column.

## g5-decimal-and-fraction-equivalents
- **warm-2** (quick): Subtract5,608 − 2,749 =
  - S: Write 5,608 over 2,749, ones under ones. Ones: 8 is less than 9. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Hundreds: 5 is less than 7. Exchange 1 thousand for 10 hundreds. Take away in each column.

## g5-divide-by-a-2-digit-number-with-an-area-model
- **warm-2** (quick): Subtract5,000 − 1,875 =
  - S: Write 5,000 over 1,875, ones under ones. Ones: there are no ones to take away 5. There are no tens or hundreds either. Exchange 1 thousand for 10 hundreds, then exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g5-end-of-year-investigation-projects
- **warm-3** (quick): Subtract5,000 − 2,346 =
  - S: Write 5,000 over 2,346, ones under ones. Ones: there are no ones to take away 6. There are no tens or hundreds either. Exchange 1 thousand for 10 hundreds, then exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g5-evaluate-expressions-with-parentheses-brackets-and-braces
- **warm-2** (quick): Subtract4,312 − 1,856 =
  - S: Write 4,312 over 1,856, ones under ones. Ones: 2 is less than 6. Exchange 1 ten for 10 ones. Tens: there are no tens to take away 5. Exchange 1 hundred for 10 tens. Do the same in the hundreds. Take away in each column.

## g5-find-the-area-of-a-rectangle-with-fractional-side-lengths
- **warm-2** (quick): Subtract4,206 − 1,358 =
  - S: Write 4,206 over 1,358, ones under ones. Ones: 6 is less than 8. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Hundreds: 1 is less than 3. Exchange 1 thousand for 10 hundreds. Take away in each column.

## g5-fraction-of-an-amount-find-the-whole
- **warm-1** (quick): Subtract7,205 − 3,468 =
  - S: Write 7,205 over 3,468, ones under ones. Ones: 5 is less than 8. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Hundreds: 1 is less than 4. Exchange 1 thousand for 10 hundreds. Take away in each column.

## g5-multiplication-as-scaling
- **warm-2** (quick): Subtract5,204 − 1,368 =
  - S: Write 5,204 over 1,368, ones under ones. Ones: 4 is less than 8. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Hundreds: 1 is less than 3. Exchange 1 thousand for 10 hundreds. Take away in each column.

## g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern
- **warm-2** (quick): Subtract4,005 − 1,238 =
  - S: Write 4,005 over 1,238, ones under ones. Ones: 5 is less than 8. There are no tens or hundreds. Exchange 1 thousand for 10 hundreds, then exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g5-multiply-by-10-100-and-1000
- **warm-2** (quick): Subtract6,203 − 2,875 =
  - S: Write 6,203 over 2,875, ones under ones. Ones: 3 is less than 5. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Hundreds: 1 is less than 8. Exchange 1 thousand for 10 hundreds. Take away in each column.

## g5-multiply-fractions-by-fractions
- **warm-2** (quick): Subtract4,600 − 1,250 =
  - S: Write 4,600 over 1,250, ones under ones. Tens: there are no tens to take away 5. Exchange 1 hundred for 10 tens. Take away in each column.

## g5-number-line-to-10000000
- **warm-2** (quick): Subtraction4,108 − 1,659 =
  - S: Write 4,108 over 1,659, ones under ones. Ones: 8 is less than 9. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Hundreds: there are no hundreds to take away 6. Exchange 1 thousand for 10 hundreds. Take away in each column.

## g5-order-of-operations
- **warm-2** (quick): Subtract3,000 − 1,275 =
  - S: Write 3,000 over 1,275, ones under ones. Ones: there are no ones to take away 5. There are no tens or hundreds either. Exchange 1 thousand for 10 hundreds, then exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g5-reasoning-tasks
- **warm-2** (quick): Subtraction3,452 − 1,267 =
  - S: Write 3,452 over 1,267, ones under ones. Ones: 2 is less than 7. Exchange 1 ten for 10 ones. Tens: 4 is less than 6. Exchange 1 hundred for 10 tens. Take away in each column.

## g5-reflections
- **warm-3** (quick): Subtract6,005 − 2,348 =
  - S: Write 6,005 over 2,348, ones under ones. Ones: 5 is less than 8. There are no tens or hundreds. Exchange 1 thousand for 10 hundreds, then exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g5-round-any-integer
- **warm-2** (quick): Subtraction45,662 − 28,915 =
  - S: Write 45,662 over 28,915, ones under ones. Ones: 2 is less than 5. Exchange 1 ten for 10 ones. Hundreds: 6 is less than 9. Exchange 1 thousand for 10 hundreds. Do the same in the thousands. Take away in each column.

## g5-short-division
- **warm-2** (quick): Subtract45,210 − 18,635 =
  - S: Write 45,210 over 18,635, ones under ones. Ones: there are no ones to take away 5. Exchange 1 ten for 10 ones. Tens: there are no tens to take away 3. Exchange 1 hundred for 10 tens. Do the same in the hundreds and thousands. Take away in each column.

## g5-solve-1-step-equations
- **warm-3** (quick): Subtraction5,031 − 2,784 =
  - S: Write 5,031 over 2,784, ones under ones. Ones: 1 is less than 4. Exchange 1 ten for 10 ones. Tens: 2 is less than 8. There are no hundreds. Exchange 1 thousand for 10 hundreds, then exchange 1 hundred for 10 tens. Take away in each column.

## g5-solve-problems-with-two-unknowns
- **warm-2** (quick): Subtraction6,432 − 2,519 =
  - S: Write 6,432 over 2,519, ones under ones. Ones: 2 is less than 9. Exchange 1 ten for 10 ones. Hundreds: 4 is less than 5. Exchange 1 thousand for 10 hundreds. Take away in each column.

## g5-volume-counting-cubes
- **warm-3** (quick): Subtraction5,204 − 1,867 =
  - S: Write 5,204 over 1,867, ones under ones. Ones: 4 is less than 7. There are no tens. Exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Hundreds: 1 is less than 8. Exchange 1 thousand for 10 hundreds. Take away in each column.

## g5-volume-of-composite-solids
- **warm-3** (quick): Subtract6,003 − 2,478 =
  - S: Write 6,003 over 2,478, ones under ones. Ones: 3 is less than 8. There are no tens or hundreds. Exchange 1 thousand for 10 hundreds, then exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.

## g5-write-and-interpret-numerical-expressions-words-to-expressions-expressions-to-words
- **warm-3** (quick): Subtract7,003 − 2,648 =
  - S: Write 7,003 over 2,648, ones under ones. Ones: 3 is less than 8. There are no tens or hundreds. Exchange 1 thousand for 10 hundreds, then exchange 1 hundred for 10 tens, then exchange 1 ten for 10 ones. Take away in each column.
