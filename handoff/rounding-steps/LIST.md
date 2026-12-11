# Rounding problems in Steps (M14)

Made by `lessons/_kit/handoff/team/tests/rounding_scan.js` (opens every page with a rounding problem in Chromium at 1366 x 768,
opens each rounding problem's Steps, steps through to the end) and `rounding_list.py` (this list). BEFORE is origin/main, AFTER is branch m14-build.
Pages opened: 225 lessons, 910 papers, 84 assessment keys (6 could not be read).

A rounding problem rounds a number (to 10, 100, 1,000, 10,000 and more, a whole number, a tenth, a hundredth, a riyal).
Measuring to the nearest unit is not counted. "Routed" = its Steps use the new rounding model (mockup D). "Pass" = the
script stepped through it: the answer is the problem's own, nothing shows the answer before its step, nothing overflows.

## Counts by grade and form

| Grade | Form | Found | Routed to the new model | Pass | Not routed (other kind of rounding task) | No Steps at all | Before: old number-line model |
|---|---|---:|---:|---:|---:|---:|---:|
| G1 | slides: I Do / We Do / You Do | 1 | 0 | 0 | 1 | 0 | 0 |
| G2 | paper: homework | 1 | 0 | 0 | 1 | 0 | 0 |
| G2 | paper: warm-up | 9 | 0 | 0 | 9 | 0 | 0 |
| G3 | assessment (key) | 24 | 16 | 16 | 0 | 8 | 0 |
| G3 | paper: exit | 13 | 9 | 9 | 1 | 3 | 8 |
| G3 | paper: homework | 198 | 195 | 195 | 3 | 0 | 193 |
| G3 | paper: warm-up | 166 | 166 | 166 | 0 | 0 | 164 |
| G3 | slides: Check | 6 | 6 | 6 | 0 | 0 | 6 |
| G3 | slides: Exit | 12 | 9 | 9 | 3 | 0 | 3 |
| G3 | slides: I Do / We Do / You Do | 97 | 66 | 66 | 31 | 0 | 41 |
| G3 | slides: warm-up | 31 | 29 | 29 | 2 | 0 | 29 |
| G4 | assessment (key) | 18 | 16 | 16 | 0 | 2 | 0 |
| G4 | paper: exit | 10 | 9 | 9 | 0 | 1 | 8 |
| G4 | paper: homework | 181 | 175 | 175 | 6 | 0 | 172 |
| G4 | paper: warm-up | 162 | 151 | 151 | 11 | 0 | 148 |
| G4 | slides: Check | 8 | 8 | 8 | 0 | 0 | 7 |
| G4 | slides: Exit | 11 | 9 | 9 | 2 | 0 | 4 |
| G4 | slides: I Do / We Do / You Do | 82 | 52 | 52 | 30 | 0 | 24 |
| G4 | slides: warm-up | 57 | 57 | 57 | 0 | 0 | 51 |
| G5 | assessment (key) | 12 | 12 | 12 | 0 | 0 | 0 |
| G5 | paper: exit | 4 | 3 | 3 | 0 | 1 | 3 |
| G5 | paper: homework | 155 | 153 | 153 | 2 | 0 | 137 |
| G5 | paper: warm-up | 128 | 125 | 125 | 3 | 0 | 86 |
| G5 | slides: Check | 3 | 3 | 3 | 0 | 0 | 2 |
| G5 | slides: Exit | 4 | 3 | 3 | 1 | 0 | 1 |
| G5 | slides: I Do / We Do / You Do | 32 | 19 | 19 | 13 | 0 | 9 |
| G5 | slides: warm-up | 38 | 38 | 38 | 0 | 0 | 31 |
| Strand | assessment (key) | 8 | 4 | 4 | 0 | 4 | 0 |
| **All** | | **1471** | **1333** | **1333** | **119** | **19** | **1127** |

By grade: G1 1 found / 0 routed, G2 10 found / 0 routed, G3 547 found / 496 routed, G4 529 found / 477 routed, G5 376 found / 356 routed, Strand 8 found / 4 routed.

Where the routed problems' Steps came from before (their words are replaced by the rounding steps): paper 976, guide 183, engine 97, own 65, example 12.

## Not routed, by kind of task (138)

These are rounding tasks of another shape. They keep the Steps they have; see STATUS.md, questions for Tim.

- estimate or a calculation first: 61
- which numbers round to a number: 41
- true / false or explain: 24
- one number: 7
- several places: 5

  - [estimate or a calculation first] G1 g1-hours-in-a-day/index.html ido-0: The hour hand goes round 2 times. Add the hours. 12 + 12 = □ □ hours (Steps: parts)
  - [estimate or a calculation first] G2 paper/?src=papers/g2-divide-a-2-digit-number-by-a-1-digit-number-no-exchange/warmup-core.json q-8: 8 Estimate 392 + 293. Round to the nearest 100. (Steps: parts)
  - [estimate or a calculation first] G2 paper/?src=papers/g2-divide-a-2-digit-number-by-a-1-digit-number-no-exchange/warmup-support.json q-6: 6 Estimate 38 + 51. Round to the nearest 10. (Steps: parts)
  - [estimate or a calculation first] G2 paper/?src=papers/g2-estimate-answers/homework-support.json q-7: 7 Estimate 79 − 19. Round to the nearest 10. (Steps: parts)
  - [estimate or a calculation first] G2 paper/?src=papers/g2-multiply-a-2-digit-number-by-a-1-digit-number-no-exchange/warmup-core.json q-8: 8 Estimate 393 − 280. Round to the nearest 100. (Steps: parts)
  - [estimate or a calculation first] G3 g3-estimate-answers/index.html ido-1: Estimate 5,867 − 2,134. Round to the nearest 1,000. □ − □ = □ (Steps: parts)
  - [estimate or a calculation first] G3 g3-estimate-answers/index.html wedo-2: Find 3,456 + 2,389. Kim rounds to the nearest 100. Mo rounds to the nearest 1,000. The exact answer is 5,845.  (Steps: parts)
  - [estimate or a calculation first] G3 g3-estimate-answers/index.html youdo-0: Estimate 682 + 219. Round to the nearest 100. Then find the exact answer. (Steps: parts)
  - [estimate or a calculation first] G3 g3-estimate-answers/index.html youdo-2: Estimate 791 − 312. Round to the nearest 100. □ − □ = □ (Steps: parts)
  - [estimate or a calculation first] G3 g3-estimate-answers/index.html youdo-3: A school has 1,476 books. It buys 2,318 more books. Estimate to the nearest 100. Then find the exact number of (Steps: parts)
  - [estimate or a calculation first] G3 g3-estimate-answers/index.html youdo-4: Estimate 4,762 + 3,195. Round to the nearest 1,000. □ + □ = □ (Steps: parts)
  - [estimate or a calculation first] G3 g3-estimate-with-money-us-dollars-cents/index.html exit-1: Estimate: QR 4 and 85 dh + QR 2 and 70 dh. Round to the nearest riyal. about QR □ (Steps: chips)
  - [estimate or a calculation first] G3 g3-estimate-with-money-us-dollars-cents/index.html ido-2: Estimate the total cost. Round each price to the nearest riyal. QR □ + QR □ = QR □ (Steps: parts)
  - [estimate or a calculation first] G3 g3-estimate-with-money-us-dollars-cents/index.html youdo-3: Estimate the total. Round to the nearest riyal. QR 3 and 10 dh + QR 4 and 95 dh about QR □ (Steps: chips)
  - [estimate or a calculation first] G3 g3-related-facts-multiplication-and-division/index.html warm-1: Round to the nearest 10. Estimate 49 + 32. □ (Steps: parts)
  - [estimate or a calculation first] G3 g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models/index.html warm-2: Estimate 398 + 205. Round to the nearest 100. (Steps: parts)
  - [estimate or a calculation first] G3 g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models/index.html wedo-3: Omar says, “412 + 297 = 609.” Round to the nearest 100 to check. Circle: does it make sense? About □ makes sen (Steps: parts)
  - [estimate or a calculation first] G3 g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models/index.html youdo-7: Huda says, “703 − 348 = 455.” Round to the nearest 10 to check. Circle: does it make sense? About □ makes sens (Steps: parts)
  - [estimate or a calculation first] G3 paper/?src=papers/g3-estimate-answers/exit.json q-1: Estimate 219 + 791. Round to the nearest 100. □ + □ = □ (Steps: parts)
  - [estimate or a calculation first] G3 paper/?src=papers/g3-estimate-with-money-us-dollars-cents/exit.json q-2: 2Estimate: QR 4 and 85 dh + QR 2 and 70 dh. Round to the nearest riyal.about QR (no Steps)
  - [estimate or a calculation first] G4 g4-round-to-check-answers/index.html exit-0: Estimate 6,789 + 2,870. Round to the nearest 1,000. The actual answer is 9,659. Is it reasonable? □ + □ = □ Ye (Steps: parts)
  - [estimate or a calculation first] G4 g4-round-to-check-answers/index.html ido-0: Estimate 4,616 + 7,475. Round to the nearest 1,000. 4,616 → □ 7,475 → □ □ + □ = □ (Steps: parts)
  - [estimate or a calculation first] G4 g4-round-to-check-answers/index.html ido-2: Round to the nearest 100 this time. Which estimate is closer to 12,091? 4,600 + 7,500 = □ a) 12,000 b) 12,100 (Steps: parts)
  - [estimate or a calculation first] G4 g4-round-to-check-answers/index.html wedo-0: Estimate 2,937 + 1,870. Round to the nearest 1,000. Find the actual answer. Check that it is close. (Steps: parts)
  - [estimate or a calculation first] G4 g4-round-to-check-answers/index.html wedo-3: Estimate each shop's total. Round to the nearest 1,000. Which shop made the most money? (Steps: parts)
  - [estimate or a calculation first] G4 g4-round-to-check-answers/index.html youdo-1: Estimate 8,207 − 2,950. Round to the nearest 1,000. 8,207 → □ 2,950 → □ Estimate: □ (Steps: parts)
  - [estimate or a calculation first] G4 g4-round-to-check-answers/index.html youdo-3: Circle True or False. Round to the nearest 1,000. 4,821 + 3,109 is about 8,000 True False (Steps: parts)
  - [estimate or a calculation first] G4 g4-round-to-check-answers/index.html youdo-5: 1. Find 2,348 + 3,519. Estimate to check. Round to the nearest 1,000. (Steps: parts)
  - [estimate or a calculation first] G4 paper/?src=papers/g4-common-factors/warmup-core.json q-8: 8 Fatima says 2,833 + 4,983 = 7,816. Round to check. Is it reasonable? Yes No (Steps: parts)
  - [estimate or a calculation first] G4 paper/?src=papers/g4-common-factors/warmup-support.json q-6: 6 Estimate 4,074 + 2,595. Round to the nearest 1,000. (Steps: parts)
  - [estimate or a calculation first] G4 paper/?src=papers/g4-common-multiples/warmup-core.json q-8: 8 Ahmed says 5,573 − 4,144 = 1,429. Round to check. Is it reasonable? Yes No (Steps: parts)
  - [estimate or a calculation first] G4 paper/?src=papers/g4-find-missing-numbers/warmup-core.json q-8: 8 Round 2,882 to the nearest 1,000. Then estimate 2,882 × 6. A 180,000 B 12,000 C 18,000 (Steps: parts)
  - [estimate or a calculation first] G4 paper/?src=papers/g4-inverse-operations-addition-and-subtraction/homework-core.json q-10: 10 Estimate 5,993 + 4,011. Round to the nearest 1,000. (Steps: parts)
  - [estimate or a calculation first] G4 paper/?src=papers/g4-inverse-operations-addition-and-subtraction/homework-core.json q-9: 9 Mariam says 6,014 + 1,223 = 10,237. Round to check. Is it reasonable? Yes No (Steps: parts)
  - [estimate or a calculation first] G4 paper/?src=papers/g4-inverse-operations-addition-and-subtraction/warmup-core.json q-7: 7 Mariam says 7,429 + 2,264 = 9,693. Round to check. Is it reasonable? Yes No (Steps: parts)
  - [estimate or a calculation first] G4 paper/?src=papers/g4-multi-step-addition-and-subtraction-problems/homework-core.json q-11: 11 Ali says 4,139 − 2,661 = 4,478. Round to check. Is it reasonable? Yes No (Steps: parts)
  - [estimate or a calculation first] G4 paper/?src=papers/g4-multi-step-addition-and-subtraction-problems/warmup-core.json q-7: 7 Salma says 3,305 − 2,562 = 743. Round to check. Is it reasonable? Yes No (Steps: parts)
  - [estimate or a calculation first] G4 paper/?src=papers/g4-round-to-check-answers/exit.json q-1: 1Estimate 6,789 + 2,870. Round to the nearest 1,000. The actual answer is 9,659. Is it reasonable? + = Yes No (no Steps)
  - [estimate or a calculation first] G4 paper/?src=papers/g4-round-to-check-answers/homework-core.json q-9: 9 Khalid says 4,245 + 2,031 = 2,214. Round to check. Is it reasonable? Yes No (Steps: parts)
  - [estimate or a calculation first] G4 paper/?src=papers/g4-square-numbers/warmup-core.json q-8: 8 Yousef says 4,708 − 1,351 = 6,059. Round to check. Is it reasonable? Yes No (Steps: parts)
  - [estimate or a calculation first] G5 g5-mental-calculations-and-estimation/index.html youdo-5: Round each price to the nearest QR 1,000. Estimate the total cost of all 4 things. Total ≈ QR □ (Steps: pic)
  - [estimate or a calculation first] G5 paper/?src=papers/g5-mental-calculations-and-estimation/homework-support.json q-9: 9 Estimate 593 − 315. Round to the nearest 100. 200 300 (Steps: parts)
  - [estimate or a calculation first] G5 paper/?src=papers/g5-rules-of-divisibility/homework-core.json q-10: 10 Estimate 664 − 299. Round to the nearest 100. 400 300 500 (Steps: parts)
  - [estimate or a calculation first] G5 paper/?src=papers/g5-rules-of-divisibility/warmup-core.json q-7: 7 Estimate 806 + 471. Round to the nearest 100. 1,200 1,300 1,400 (Steps: parts)
  - [estimate or a calculation first] Strand paper/?pdf=tests/strand-addition-subtraction/A-key.pdf q-15: 15Check Omar's answer 487 + 312 = 699 by rounding to the nearest 100.487312?About 800makes sensedoes not make  (no Steps)
  - [one number] G3 g3-round-to-the-nearest-whole-number/index.html wedo-1: Write the 2 whole numbers. Then round 7.4. 7.4 rounds to □ (Steps: pic)
  - [one number] G3 paper/?src=papers/g3-round-to-the-nearest-whole-number/homework-support.json q-7: 7 Round to the nearest whole number. (Steps: pic)
  - [one number] G4 g4-round-to-the-nearest-whole-number/index.html exit-1: Round 5.38 to the nearest whole number. Complete the sentence. 5.38: □ It is less than □ . (Steps: chips)
  - [one number] G4 g4-round-within-100000/index.html ido-1: Round 65,124 to the nearest 10,000. Look at the thousands digit. The thousands digit is □ . (Steps: pv)
  - [one number] G5 g5-round-decimals/index.html youdo-6: A bag of rice is 2.46 kg. A bag of flour is 1.38 kg. Find the total mass. Round it to the nearest tenth. □ kg (Steps: parts)
  - [several places] G4 g4-round-to-the-nearest-10-100-or-1000/index.html wedo-0: Round 86 to the nearest 10. Then to the nearest 100. to the nearest 10: 90 to the nearest 100: □ (Steps: pic)
  - [several places] G4 paper/?pdf=tests/rung-counting-place-value-g4/rung-post-key.pdf q-6: 6Round 37,472.nearest 100:37500nearest 1,000:37000Show stepsStep 0 of 11The answer37,500; 37,000Back a stepNex (no Steps)
  - [several places] G5 g5-round-any-integer/index.html wedo-2: Round 547,639 to the nearest: (Steps: pv)
  - [several places] G5 g5-round-any-integer/index.html youdo-3: Round 68,547 to the nearest: (Steps: pv)
  - [true / false or explain] G3 g3-estimate-with-money-us-dollars-cents/index.html youdo-4: True or false? QR 6 and 50 dh rounds to QR 6. Explain why. True False because (Steps: choice)
  - [true / false or explain] G3 g3-round-to-the-nearest-10/index.html youdo-6: Mona says 562 rounded to the nearest 10 is 570. Is Mona right? Yes No 562 rounds to □ (Steps: pv)
  - [true / false or explain] G3 g3-round-to-the-nearest-100/index.html wedo-4: Tiny says 523 rounded to the nearest 100 is 520. Is Tiny correct? Yes No 523 rounds to □ (Steps: choice)
  - [true / false or explain] G3 g3-round-to-the-nearest-100/index.html youdo-7: Omar says 40 cannot be rounded to the nearest 100. Is Omar right? Yes No 40 rounds to □ (Steps: choice)
  - [true / false or explain] G3 g3-round-to-the-nearest-1000/index.html wedo-3: Tiny says 6,432 rounds to 5,000. Is Tiny correct? Yes No 6,432 rounds to □ (Steps: pv)
  - [true / false or explain] G3 g3-round-to-the-nearest-1000/index.html youdo-7: Noor rounds a number to the nearest 1,000. She gets 3,000. Circle the numbers it can be. 2,400 2,500 2,950 3,4 (Steps: chips)
  - [true / false or explain] G3 g3-round-to-the-nearest-whole-number/index.html exit-1: Round 3.5 to the nearest whole number. Explain. 3.5 rounds to □ It is halfway, so it rounds □ (Steps: chips)
  - [true / false or explain] G3 g3-round-to-the-nearest-whole-number/index.html wedo-2: Tiny says: “8.2 rounds to 7. 2 tenths is less than 5 tenths.” Circle True or False. Explain. True False 8.2 ro (Steps: choice)
  - [true / false or explain] G3 g3-round-to-the-nearest-whole-number/index.html youdo-7: Rosie says: “3.5 rounds to 3.” Circle True or False. Explain. True False 3.5 rounds to □ (Steps: choice)
  - [true / false or explain] G3 paper/?src=papers/g3-round-to-the-nearest-whole-number/exit.json q-2: 2Round 3.5 to the nearest whole number. Explain.3.5 rounds to It is halfway, so it rounds (no Steps)
  - [true / false or explain] G4 g4-round-to-1-decimal-place/index.html wedo-2: Tiny says: “34.04 rounds to 34 to 1 decimal place.” Circle True or False. Explain. True False 34.04: □ (Steps: pv)
  - [true / false or explain] G4 g4-round-to-1-decimal-place/index.html youdo-7: Max says: “9.96 rounds to 9.10.” Circle True or False. Explain. True False 9.96: □ (Steps: choice)
  - [true / false or explain] G4 g4-round-to-the-nearest-10-100-or-1000/index.html wedo-3: Tiny says 4,725 rounds to 5,025 (nearest 1,000). Circle True or False. Explain. True False 4,725 rounds to □ (Steps: choice)
  - [true / false or explain] G4 g4-round-to-the-nearest-10-100-or-1000/index.html youdo-7: Omar says 37 rounds to 0 (nearest 100). Circle True or False. Explain. True False 37 is closer to □ (Steps: choice)
  - [true / false or explain] G4 g4-round-to-the-nearest-whole-number/index.html youdo-7: Rosie says: “9.5 rounds to 9. It is in the middle.” Circle True or False. Explain. True False 9.5: □ (Steps: choice)
  - [true / false or explain] G4 g4-round-within-100000/index.html wedo-2: Circle True or False: 53,555 rounded to the nearest 10,000 is 60,000. True False It rounds to □ . (Steps: pv)
  - [true / false or explain] G4 g4-round-within-100000/index.html youdo-6: Tiny says: “24,555 rounds to 30,000 (nearest 10,000).” Explain why Tiny is wrong. The thousands digit is □ . I (Steps: pv)
  - [true / false or explain] G4 g4-round-within-1000000/index.html youdo-7: Circle True or False. 96,000 rounds to 100,000 (nearest 10,000) True False 849,999 rounds to 900,000 (nearest  (Steps: chips)
  - [true / false or explain] G5 g5-round-any-integer/index.html exit-1: Round 4,712,300 to the nearest 1,000,000. Explain how you know. □ (Steps: chips)
  - [true / false or explain] G5 g5-round-any-integer/index.html ido-2: Tiny says: “To round 32,847 to the nearest 1,000, look at the 2.” Round it. Rounded to the nearest 1,000: □ (Steps: pv)
  - [true / false or explain] G5 g5-round-any-integer/index.html youdo-4: Ali says: “428,513 rounded to the nearest 100,000 is 328,513.” Circle True or False. Explain. True False It is (Steps: pv)
  - [true / false or explain] G5 g5-round-decimals/index.html wedo-1: Tiny says 2.5 rounded to the nearest whole number is 2. Circle True or False. Explain. True False 2.5 rounds t (Steps: pic)
  - [true / false or explain] G5 g5-round-decimals/index.html youdo-7: Tiny rounds 4.96 to the nearest tenth. Tiny gets 4.10. Circle True or False. Explain. True False 4.96 rounds t (Steps: choice)
  - [true / false or explain] G5 paper/?src=papers/g5-round-any-integer/exit.json q-2: 2Round 4,712,300 to the nearest 1,000,000. Explain how you know. (no Steps)
  - [which numbers round to a number] G3 g3-estimate-with-money-us-dollars-cents/index.html youdo-5: Circle all the amounts that round to QR 4. QR 3 and 60 dh QR 4 and 45 dh QR 4 and 50 dh QR 3 and 49 dh (Steps: chips)
  - [which numbers round to a number] G3 g3-round-to-the-nearest-10-100-or-1000/index.html youdo-5: Circle the numbers that round to 5,000 to the nearest 1,000. 4,499 4,500 4,950 5,050 5,499 5,500 (Steps: chips)
  - [which numbers round to a number] G3 g3-round-to-the-nearest-10-100-or-1000/index.html youdo-6: Fatima rounds 4,549 to 4,550. Then she rounds 4,550 to 4,600. Does 4,549 round to 4,600 to the nearest 100? Ye (Steps: choice)
  - [which numbers round to a number] G3 g3-round-to-the-nearest-10-100-or-1000/index.html youdo-7: A number rounds to 2,600 to the nearest 100. It rounds to 3,000 to the nearest 1,000. What could the number be (Steps: chips)
  - [which numbers round to a number] G3 g3-round-to-the-nearest-10/index.html exit-1: Circle the numbers that round to 760. 761 765 763 767 (Steps: pv)
  - [which numbers round to a number] G3 g3-round-to-the-nearest-10/index.html wedo-4: Circle the numbers that round to 240. 234 235 239 244 245 248 (Steps: pv)
  - [which numbers round to a number] G3 g3-round-to-the-nearest-100/index.html youdo-6: What is the smallest and the greatest whole number that rounds to 400? smallest □ greatest □ (Steps: pv)
  - [which numbers round to a number] G3 g3-round-to-the-nearest-1000/index.html wedo-2: Circle the numbers that round to 4,000. 3,300 3,850 4,230 4,800 (Steps: chips)
  - [which numbers round to a number] G3 g3-round-to-the-nearest-1000/index.html youdo-6: 3,?48 rounds to 4,000. Circle the digits that can be ?. 0 1 2 3 4 5 6 7 8 9 (Steps: pv)
  - [which numbers round to a number] G3 g3-round-to-the-nearest-whole-number/index.html youdo-3: Circle all the numbers that round to 5. 4.6 5.4 5.5 4.4 (Steps: chips)
  - [which numbers round to a number] G3 g3-round-to-the-nearest-whole-number/index.html youdo-6: A number has 1 decimal place. It rounds to 32. Write 2 numbers it could be. □ □ (Steps: pv)
  - [which numbers round to a number] G3 paper/?pdf=tests/g3-place-value/essential-post-key.pdf q-3: 3Round each number to the nearest 10.612 rounds to 610135 rounds to 140597 rounds to 600Show stepsStep 0 of 41 (no Steps)
  - [which numbers round to a number] G3 paper/?src=papers/g3-round-to-the-nearest-10/exit.json q-2: 2Circle the numbers that round to 760.761765763767 (no Steps)
  - [which numbers round to a number] G4 g4-round-to-1-decimal-place/index.html youdo-3: Circle all the numbers that round to 2.5. a) 2.45 b) 2.54 c) 2.56 d) 2.49 (Steps: choice)
  - [which numbers round to a number] G4 g4-round-to-1-decimal-place/index.html youdo-6: A number has 2 decimal places. It rounds to 4.3. Find the smallest and the largest number it can be. smallest: (Steps: chips)
  - [which numbers round to a number] G4 g4-round-to-the-nearest-10-100-or-1000/index.html wedo-2: Circle all the numbers that round to 650 (nearest 10). 653 655 645 545 648 641 (Steps: chips)
  - [which numbers round to a number] G4 g4-round-to-the-nearest-10-100-or-1000/index.html youdo-4: Circle all the numbers that round to 5,400 (nearest 100). 5,430 5,450 5,380 5,340 5,425 5,325 (Steps: chips)
  - [which numbers round to a number] G4 g4-round-to-the-nearest-10-100-or-1000/index.html youdo-8: A number rounds to 370 (nearest 10). What are the smallest and the greatest whole numbers it can be? smallest: (Steps: pv)
  - [which numbers round to a number] G4 g4-round-to-the-nearest-whole-number/index.html youdo-3: Circle all the numbers that round to 8. a) 7.5 b) 8.4 c) 8.5 d) 7.49 (Steps: choice)
  - [which numbers round to a number] G4 g4-round-to-the-nearest-whole-number/index.html youdo-6: A number has 1 decimal place. It rounds to 6. Find the smallest and the largest number it can be. smallest: □  (Steps: chips)
  - [which numbers round to a number] G4 g4-round-within-100000/index.html wedo-3: Circle all the numbers that round to 90,000 (nearest 10,000). 84,999 85,000 91,500 95,000 (Steps: pv)
  - [which numbers round to a number] G4 g4-round-within-100000/index.html youdo-5: Which number rounds to 40,000 (nearest 10,000)? Circle. a) 34,999 b) 35,000 c) 45,000 d) 46,000 (Steps: choice)
  - [which numbers round to a number] G4 g4-round-within-100000/index.html youdo-7: A number rounds to 90,000 (nearest 10,000). What are the smallest and the greatest whole numbers? smallest: □  (Steps: pv)
  - [which numbers round to a number] G4 g4-round-within-1000000/index.html youdo-6: Circle the number that rounds to 300,000 (nearest 100,000). a) 249,999 b) 351,000 c) 275,600 d) 350,000 (Steps: choice)
  - [which numbers round to a number] G4 g4-round-within-1000000/index.html youdo-8: A number rounds to 600,000 to the nearest 100,000. Write the smallest and greatest whole numbers it can be. Sm (Steps: pv)
  - [which numbers round to a number] G5 g5-round-any-integer/index.html wedo-3: Circle all the numbers that round to 38,000 (nearest 1,000). 37,500 38,499 38,500 37,499 38,050 (Steps: chips)
  - [which numbers round to a number] G5 g5-round-any-integer/index.html youdo-5: Which rounds to 500,000 (nearest 100,000)? Circle it. a) 449,999 b) 550,000 c) 512,300 (Steps: choice)
  - [which numbers round to a number] G5 g5-round-any-integer/index.html youdo-6: It rounds to 14,000 (nearest 1,000). Write all the digits that work. 14, □ 00 (Steps: pv)
  - [which numbers round to a number] G5 g5-round-any-integer/index.html youdo-7: Find the greatest whole number that rounds to 70,000 (nearest 10,000). □ (Steps: pv)
  - [which numbers round to a number] G5 g5-round-decimals/index.html youdo-2: Which numbers round to 8? Round to the nearest whole number. Circle all that apply. a) 7.5 b) 8.49 c) 8.5 d) 7 (Steps: choice)
  - [which numbers round to a number] Strand paper/?pdf=tests/strand-counting-place-value/A-key.pdf q-15: 15Circle the number that rounds to 560.554555566Show stepsStep 0 of 11The answerB, 555Back a stepNext stepStar (no Steps)

(one line per shape of problem; repeats left out)

## Routed problems that fail a check (0)


## Pages that could not be read (6)

- lessons/paper/?pdf=lessons/tests/g3-place-value/post-key.pdf: page.waitForFunction: Timeout 45000ms exceeded.
- lessons/paper/?pdf=lessons/tests/g3-place-value/pre-key.pdf: page.waitForFunction: Timeout 45000ms exceeded.
- lessons/paper/?pdf=lessons/tests/g4-place-value/post-key.pdf: page.waitForFunction: Timeout 45000ms exceeded.
- lessons/paper/?pdf=lessons/tests/g4-place-value/pre-key.pdf: page.waitForFunction: Timeout 45000ms exceeded.
- lessons/paper/?pdf=lessons/tests/g5-place-value/post-key.pdf: page.waitForFunction: Timeout 45000ms exceeded.
- lessons/paper/?pdf=lessons/tests/g5-place-value/pre-key.pdf: page.waitForFunction: Timeout 45000ms exceeded.

## Every routed problem (1333)

| Grade | Form | Page | Problem | Words | Answer | Steps | Check |
|---|---|---|---|---|---|---:|---|
| G3 | assessment (key) | g3-place-value | q-4 | Round 733 to the nearest 100. 733 is between □ and □ . 733 rounds to □ | 700 | 5 | pass |
| G3 | assessment (key) | g3-place-value | q-5 | Round 3,252 to the nearest 10. 3,252 → □ | 3,250 | 5 | pass |
| G3 | assessment (key) | g3-place-value | q-4 | Round 613 to the nearest 100. 613 is between □ and □ . 613 rounds to □ | 600 | 5 | pass |
| G3 | assessment (key) | g3-place-value | q-5 | Round 3,152 to the nearest 10. 3,152 → □ | 3,150 | 5 | pass |
| G3 | assessment (key) | g3-place-value | q-5 | Round 733 to the nearest 100. 733 is between □ and □ . 733 rounds to □ | 700 | 5 | pass |
| G3 | assessment (key) | g3-place-value | q-6 | Round 3,252 to the nearest 10. 3,252 → □ | 3,250 | 5 | pass |
| G3 | assessment (key) | g3-place-value | q-5 | Round 613 to the nearest 100. 613 is between □ and □ . 613 rounds to □ | 600 | 5 | pass |
| G3 | assessment (key) | g3-place-value | q-6 | Round 3,152 to the nearest 10. 3,152 → □ | 3,150 | 5 | pass |
| G3 | assessment (key) | g3-place-value | q-5 | Round 733 to the nearest 100. 733 is between □ and □ . 733 rounds to □ | 700 | 5 | pass |
| G3 | assessment (key) | g3-place-value | q-6 | Round 3,252 to the nearest 10. 3,252 → □ | 3,250 | 5 | pass |
| G3 | assessment (key) | g3-place-value | q-5 | Round 613 to the nearest 100. 613 is between □ and □ . 613 rounds to □ | 600 | 5 | pass |
| G3 | assessment (key) | g3-place-value | q-6 | Round 3,152 to the nearest 10. 3,152 → □ | 3,150 | 5 | pass |
| G3 | assessment (key) | rung-counting-place-value-g3 | q-4 | Round 743 to the nearest 100. 743 is between □ and □ . 743 rounds to □ | 700 | 5 | pass |
| G3 | assessment (key) | rung-counting-place-value-g3 | q-5 | Round 3,352 to the nearest 10. 3,352 → □ | 3,350 | 5 | pass |
| G3 | assessment (key) | rung-counting-place-value-g3 | q-4 | Round 513 to the nearest 100. 513 is between □ and □ . 513 rounds to □ | 500 | 5 | pass |
| G3 | assessment (key) | rung-counting-place-value-g3 | q-5 | Round 1,452 to the nearest 10. 1,452 → □ | 1,450 | 5 | pass |
| G3 | paper: exit | g3-estimate-with-money-us-dollars-cents | q-1 | Round QR 6 and 55 dh to the nearest riyal. about QR □ | QR 7 | 5 | pass |
| G3 | paper: exit | g3-round-to-the-nearest-10-100-or-1000 | q-1 | Round 7,126 to the nearest 10. 7,126 → □ | 7,130 | 5 | pass |
| G3 | paper: exit | g3-round-to-the-nearest-10-100-or-1000 | q-2 | Round 1,039 to the nearest 100. | 1,000 | 5 | pass |
| G3 | paper: exit | g3-round-to-the-nearest-10 | q-1 | Round 576 to the nearest 10. | 580 | 5 | pass |
| G3 | paper: exit | g3-round-to-the-nearest-100 | q-1 | Round 713 to the nearest 100. 713 is between □ and □ . 713 rounds to □ | 700 | 5 | pass |
| G3 | paper: exit | g3-round-to-the-nearest-100 | q-2 | Round 34 to the nearest 100. | 0 | 5 | pass |
| G3 | paper: exit | g3-round-to-the-nearest-1000 | q-1 | Round 5,300 to the nearest 1,000. 5,000 and □ It rounds to □ . | 5,000 | 5 | pass |
| G3 | paper: exit | g3-round-to-the-nearest-1000 | q-2 | Round 6,011 to the nearest 10. | 6,010 | 5 | pass |
| G3 | paper: exit | g3-round-to-the-nearest-whole-number | q-1 | Round 65 to the nearest 10. | 70 | 5 | pass |
| G3 | paper: homework | g3-11-times-table-and-division-facts | q-3 | 3 Round 82 to the nearest 10 | 80 | 5 | pass |
| G3 | paper: homework | g3-11-times-table-and-division-facts | q-8 | 8 Round 459 to the nearest 100 | 500 | 5 | pass |
| G3 | paper: homework | g3-11-times-table-and-division-facts | q-2 | 2 Round 34 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: homework | g3-7-times-table-and-division-facts | q-4 | 4 Round 28 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: homework | g3-7-times-table-and-division-facts | q-4 | 4 Round 66 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: homework | g3-9-times-table-and-division-facts | q-4 | 4 Round 202 to the nearest 100 | 200 | 5 | pass |
| G3 | paper: homework | g3-9-times-table-and-division-facts | q-4 | 4 Round 655 to the nearest 100 | 700 | 5 | pass |
| G3 | paper: homework | g3-add-and-subtract-1s-10s-100s-and-1000s | q-6 | 6 Round 785 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: homework | g3-add-and-subtract-1s-10s-100s-and-1000s | q-6 | 6 Round 26 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: homework | g3-add-fractions-and-mixed-numbers | q-6 | 6 Round 74 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: homework | g3-add-fractions-and-mixed-numbers | q-6 | 6 Round 130 to the nearest 100 | 100 | 5 | pass |
| G3 | paper: homework | g3-add-two-or-more-fractions | q-6 | 6 Round 74 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: homework | g3-add-two-or-more-fractions | q-6 | 6 Round 130 to the nearest 100 | 100 | 5 | pass |
| G3 | paper: homework | g3-add-up-to-two-4-digit-numbers-no-exchange | q-6 | 6 Round 785 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: homework | g3-add-up-to-two-4-digit-numbers-no-exchange | q-6 | 6 Round 26 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: homework | g3-area-as-multiplication | q-4 | 4 Round 21 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: homework | g3-area-as-multiplication | q-4 | 4 Round 164 to the nearest 100 | 200 | 5 | pass |
| G3 | paper: homework | g3-build-a-line-plot-from-inch-measurements | q-4 | 4 Round 335 to the nearest 100 | 300 | 5 | pass |
| G3 | paper: homework | g3-build-a-line-plot-from-inch-measurements | q-4 | 4 Round 16 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: homework | g3-checking-strategies | q-6 | 6 Round 785 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: homework | g3-checking-strategies | q-6 | 6 Round 26 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: homework | g3-compare-amounts-of-money | q-4 | 4 Round 37 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: homework | g3-compare-amounts-of-money | q-4 | 4 Round 974 to the nearest 100 | 1,000 | 5 | pass |
| G3 | paper: homework | g3-compare-and-order-mixed-numbers | q-6 | 6 Round 74 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: homework | g3-compare-and-order-mixed-numbers | q-6 | 6 Round 130 to the nearest 100 | 100 | 5 | pass |
| G3 | paper: homework | g3-compare-and-order-non-unit-fractions | q-3 | 3 Round 742 to the nearest 100 | 700 | 5 | pass |
| G3 | paper: homework | g3-compare-and-order-non-unit-fractions | q-8 | 8 Round 443 to the nearest 100 | 400 | 5 | pass |
| G3 | paper: homework | g3-compare-and-order-non-unit-fractions | q-2 | 2 Round 409 to the nearest 100 | 400 | 5 | pass |
| G3 | paper: homework | g3-compare-decimals | q-6 | 6 Round 49 to the nearest 10 | 50 | 5 | pass |
| G3 | paper: homework | g3-compare-decimals | q-6 | 6 Round 852 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-compare-numbers-to-10000 | q-6 | 6 Round 922 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-compare-numbers-to-10000 | q-6 | 6 Round 31 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: homework | g3-convert-improper-fractions-to-mixed-numbers | q-6 | 6 Round 74 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: homework | g3-convert-improper-fractions-to-mixed-numbers | q-6 | 6 Round 130 to the nearest 100 | 100 | 5 | pass |
| G3 | paper: homework | g3-convert-mixed-numbers-to-improper-fractions | q-6 | 6 Round 74 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: homework | g3-convert-mixed-numbers-to-improper-fractions | q-6 | 6 Round 130 to the nearest 100 | 100 | 5 | pass |
| G3 | paper: homework | g3-correspondence-problems | q-4 | 4 Round 361 to the nearest 100 | 400 | 5 | pass |
| G3 | paper: homework | g3-correspondence-problems | q-4 | 4 Round 99 to the nearest 10 | 100 | 5 | pass |
| G3 | paper: homework | g3-count-beyond-1 | q-6 | 6 Round 74 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: homework | g3-count-beyond-1 | q-6 | 6 Round 130 to the nearest 100 | 100 | 5 | pass |
| G3 | paper: homework | g3-count-squares | q-4 | 4 Round 508 to the nearest 100 | 500 | 5 | pass |
| G3 | paper: homework | g3-count-squares | q-4 | 4 Round 68 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: homework | g3-describe-position-using-coordinates | q-6 | 6 Round 21 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: homework | g3-describe-position-using-coordinates | q-6 | 6 Round 348 to the nearest 100 | 300 | 5 | pass |
| G3 | paper: homework | g3-describe-translation-on-a-grid | q-6 | 6 Round 21 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: homework | g3-describe-translation-on-a-grid | q-6 | 6 Round 348 to the nearest 100 | 300 | 5 | pass |
| G3 | paper: homework | g3-distributive-and-additive-area | q-3 | 3 Round 770 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: homework | g3-distributive-and-additive-area | q-8 | 8 Round 381 to the nearest 100 | 400 | 5 | pass |
| G3 | paper: homework | g3-distributive-and-additive-area | q-2 | 2 Round 37 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: homework | g3-divide-a-1-digit-number-by-10 | q-6 | 6 Round 906 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-divide-a-1-digit-number-by-10 | q-6 | 6 Round 17 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: homework | g3-divide-a-1-or-2-digit-number-by-100 | q-6 | 6 Round 906 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-divide-a-1-or-2-digit-number-by-100 | q-6 | 6 Round 17 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: homework | g3-divide-a-2-digit-number-by-10 | q-6 | 6 Round 906 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-divide-a-2-digit-number-by-10 | q-6 | 6 Round 17 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: homework | g3-divide-a-2-digit-number-by-a-1-digit-number-1 | q-4 | 4 Round 66 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: homework | g3-divide-a-2-digit-number-by-a-1-digit-number-1 | q-4 | 4 Round 24 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: homework | g3-draw-2-d-shapes-on-a-grid | q-6 | 6 Round 21 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: homework | g3-draw-2-d-shapes-on-a-grid | q-6 | 6 Round 348 to the nearest 100 | 300 | 5 | pass |
| G3 | paper: homework | g3-efficient-subtraction | q-6 | 6 Round 785 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: homework | g3-efficient-subtraction | q-6 | 6 Round 26 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: homework | g3-equivalent-fraction-families | q-4 | 4 Round 270 to the nearest 100 | 300 | 5 | pass |
| G3 | paper: homework | g3-equivalent-fraction-families | q-4 | 4 Round 996 to the nearest 100 | 1,000 | 5 | pass |
| G3 | paper: homework | g3-estimate-answers | q-11 | 11 Round 795 to the nearest 100. | 800 | 5 | pass |
| G3 | paper: homework | g3-estimate-answers | q-6 | 6 Round 785 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: homework | g3-estimate-answers | q-6 | 6 Round 26 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: homework | g3-estimate-answers | q-9 | 9 Round 795 to the nearest 100. | 800 | 5 | pass |
| G3 | paper: homework | g3-estimate-on-a-number-line-to-10000 | q-6 | 6 Round 922 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-estimate-on-a-number-line-to-10000 | q-6 | 6 Round 31 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: homework | g3-estimate-with-money-us-dollars-cents | q-7 | 7 Round QR 2 and 80 dh to the nearest riyal. QR | QR 3 | 5 | pass |
| G3 | paper: homework | g3-factor-pairs | q-3 | 3 Round 103 to the nearest 100 | 100 | 5 | pass |
| G3 | paper: homework | g3-factor-pairs | q-8 | 8 Round 585 to the nearest 100 | 600 | 5 | pass |
| G3 | paper: homework | g3-factor-pairs | q-2 | 2 Round 888 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-find-1-10-100-1000-more-or-less | q-6 | 6 Round 922 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-find-1-10-100-1000-more-or-less | q-6 | 6 Round 31 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: homework | g3-find-the-rule-in-an-input-output-table | q-4 | 4 Round 17 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: homework | g3-find-the-rule-in-an-input-output-table | q-4 | 4 Round 532 to the nearest 100 | 500 | 5 | pass |
| G3 | paper: homework | g3-flexible-partitioning-of-numbers-to-10000 | q-6 | 6 Round 922 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-flexible-partitioning-of-numbers-to-10000 | q-6 | 6 Round 31 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: homework | g3-flexibly-partition-decimals | q-6 | 6 Round 49 to the nearest 10 | 50 | 5 | pass |
| G3 | paper: homework | g3-flexibly-partition-decimals | q-6 | 6 Round 852 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-fractions-on-a-number-line | q-4 | 4 Round 935 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-fractions-on-a-number-line | q-4 | 4 Round 710 to the nearest 100 | 700 | 5 | pass |
| G3 | paper: homework | g3-halves-and-quarters-as-decimals | q-6 | 6 Round 49 to the nearest 10 | 50 | 5 | pass |
| G3 | paper: homework | g3-halves-and-quarters-as-decimals | q-6 | 6 Round 852 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-hundredths-as-decimals | q-6 | 6 Round 906 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-hundredths-as-decimals | q-6 | 6 Round 17 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: homework | g3-hundredths-as-fractions | q-6 | 6 Round 906 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-hundredths-as-fractions | q-6 | 6 Round 17 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: homework | g3-hundredths-on-a-place-value-chart | q-6 | 6 Round 906 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-hundredths-on-a-place-value-chart | q-6 | 6 Round 17 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: homework | g3-make-a-whole-with-hundredths | q-6 | 6 Round 49 to the nearest 10 | 50 | 5 | pass |
| G3 | paper: homework | g3-make-a-whole-with-hundredths | q-6 | 6 Round 852 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-make-a-whole-with-tenths | q-6 | 6 Round 49 to the nearest 10 | 50 | 5 | pass |
| G3 | paper: homework | g3-make-a-whole-with-tenths | q-6 | 6 Round 852 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l | q-3 | 3 Round 16 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: homework | g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l | q-8 | 8 Round 89 to the nearest 10 | 90 | 5 | pass |
| G3 | paper: homework | g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l | q-2 | 2 Round 33 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: homework | g3-multiply-and-divide-by-7 | q-6 | 6 Round 682 to the nearest 100 | 700 | 5 | pass |
| G3 | paper: homework | g3-multiply-and-divide-by-7 | q-6 | 6 Round 77 to the nearest 10 | 80 | 5 | pass |
| G3 | paper: homework | g3-multiply-three-numbers | q-4 | 4 Round 990 to the nearest 100 | 1,000 | 5 | pass |
| G3 | paper: homework | g3-multiply-three-numbers | q-4 | 4 Round 457 to the nearest 100 | 500 | 5 | pass |
| G3 | paper: homework | g3-number-line-to-1000 | q-3 | 3 Round 73 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: homework | g3-number-line-to-1000 | q-8 | 8 Round 567 to the nearest 100 | 600 | 5 | pass |
| G3 | paper: homework | g3-number-line-to-1000 | q-2 | 2 Round 112 to the nearest 100 | 100 | 5 | pass |
| G3 | paper: homework | g3-number-line-to-10000 | q-6 | 6 Round 922 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-number-line-to-10000 | q-6 | 6 Round 31 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: homework | g3-number-lines-with-mixed-numbers | q-6 | 6 Round 74 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: homework | g3-number-lines-with-mixed-numbers | q-6 | 6 Round 130 to the nearest 100 | 100 | 5 | pass |
| G3 | paper: homework | g3-order-decimals | q-6 | 6 Round 49 to the nearest 10 | 50 | 5 | pass |
| G3 | paper: homework | g3-order-decimals | q-6 | 6 Round 852 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-order-numbers-to-10000 | q-6 | 6 Round 922 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-order-numbers-to-10000 | q-6 | 6 Round 31 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: homework | g3-partition-a-mixed-number | q-6 | 6 Round 74 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: homework | g3-partition-a-mixed-number | q-6 | 6 Round 130 to the nearest 100 | 100 | 5 | pass |
| G3 | paper: homework | g3-partition-decimals | q-6 | 6 Round 49 to the nearest 10 | 50 | 5 | pass |
| G3 | paper: homework | g3-partition-decimals | q-6 | 6 Round 852 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-partition-numbers-to-1000 | q-4 | 4 Round 23 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: homework | g3-partition-numbers-to-1000 | q-4 | 4 Round 76 to the nearest 10 | 80 | 5 | pass |
| G3 | paper: homework | g3-partition-numbers-to-10000 | q-6 | 6 Round 922 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-partition-numbers-to-10000 | q-6 | 6 Round 31 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: homework | g3-patterns-on-the-multiplication-table | q-6 | 6 Round 56 to the nearest 10 | 60 | 5 | pass |
| G3 | paper: homework | g3-patterns-on-the-multiplication-table | q-6 | 6 Round 59 to the nearest 10 | 60 | 5 | pass |
| G3 | paper: homework | g3-perimeter-of-polygons | q-4 | 4 Round 627 to the nearest 100 | 600 | 5 | pass |
| G3 | paper: homework | g3-perimeter-of-polygons | q-4 | 4 Round 799 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: homework | g3-perimeter-on-a-grid | q-6 | 6 Round 49 to the nearest 10 | 50 | 5 | pass |
| G3 | paper: homework | g3-perimeter-on-a-grid | q-6 | 6 Round 852 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-plot-coordinates | q-6 | 6 Round 21 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: homework | g3-plot-coordinates | q-6 | 6 Round 348 to the nearest 100 | 300 | 5 | pass |
| G3 | paper: homework | g3-polygons | q-6 | 6 Round 758 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: homework | g3-polygons | q-6 | 6 Round 47 to the nearest 10 | 50 | 5 | pass |
| G3 | paper: homework | g3-pounds-tens-ones-and-pence-us-dollars-cents | q-3 | 3 Round 679 to the nearest 100 | 700 | 5 | pass |
| G3 | paper: homework | g3-pounds-tens-ones-and-pence-us-dollars-cents | q-8 | 8 Round 768 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: homework | g3-pounds-tens-ones-and-pence-us-dollars-cents | q-2 | 2 Round 56 to the nearest 10 | 60 | 5 | pass |
| G3 | paper: homework | g3-represent-numbers-to-10000 | q-6 | 6 Round 922 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-represent-numbers-to-10000 | q-6 | 6 Round 31 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: homework | g3-roman-numerals | q-6 | 6 Round 922 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-roman-numerals | q-6 | 6 Round 31 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-10-100-or-1000 | q-11 | 11 Round 628 to the nearest 10. | 630 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-10-100-or-1000 | q-6 | 6 Round 922 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-10-100-or-1000 | q-9 | 9 Round 1,749 to the nearest 100. | 1,700 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-10-100-or-1000 | q-6 | 6 Round 31 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-10-100-or-1000 | q-7 | 7 Round 764 to the nearest 100. | 800 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-10-100-or-1000 | q-8 | 8 Round 37 to the nearest 10. | 40 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-10-100-or-1000 | q-9 | 9 Round 628 to the nearest 10. | 630 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-10 | q-4 | 4 Round 83 to the nearest 10 | 80 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-10 | q-9 | 9 Round 272 to the nearest 10. | 270 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-10 | q-4 | 4 Round 57 to the nearest 10 | 60 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-10 | q-7 | 7 Round 82 to the nearest 10. | 80 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-100 | q-10 | 10 Round 156 to the nearest 10. | 160 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-100 | q-3 | 3 Round 490 to the nearest 100 | 500 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-100 | q-8 | 8 Round 912 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-100 | q-9 | 9 Round 1,221 to the nearest 100. | 1,200 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-100 | q-2 | 2 Round 71 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-100 | q-7 | 7 Round 785 to the nearest 100. | 800 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-100 | q-8 | 8 Round 246 to the nearest 10. | 250 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-1000 | q-10 | 10 Round 583 to the nearest 100. | 600 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-1000 | q-6 | 6 Round 922 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-1000 | q-9 | 9 Round 301 to the nearest 10. | 300 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-1000 | q-6 | 6 Round 31 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-1000 | q-7 | 7 Round 1,396 to the nearest 100. | 1,400 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-1000 | q-8 | 8 Round 583 to the nearest 100. | 600 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-whole-number | q-11 | 11 Round 31.3 to the nearest whole number. | 31 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-whole-number | q-6 | 6 Round 49 to the nearest 10 | 50 | 5 | pass |
| G3 | paper: homework | g3-round-to-the-nearest-whole-number | q-6 | 6 Round 852 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-subtract-from-mixed-numbers | q-6 | 6 Round 74 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: homework | g3-subtract-from-mixed-numbers | q-6 | 6 Round 130 to the nearest 100 | 100 | 5 | pass |
| G3 | paper: homework | g3-subtract-from-whole-amounts | q-6 | 6 Round 74 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: homework | g3-subtract-from-whole-amounts | q-6 | 6 Round 130 to the nearest 100 | 100 | 5 | pass |
| G3 | paper: homework | g3-subtract-two-4-digit-numbers-more-than-one-exchange | q-3 | 3 Round 260 to the nearest 100 | 300 | 5 | pass |
| G3 | paper: homework | g3-subtract-two-4-digit-numbers-more-than-one-exchange | q-8 | 8 Round 66 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: homework | g3-subtract-two-4-digit-numbers-more-than-one-exchange | q-2 | 2 Round 497 to the nearest 100 | 500 | 5 | pass |
| G3 | paper: homework | g3-subtract-two-4-digit-numbers-no-exchange | q-6 | 6 Round 785 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: homework | g3-subtract-two-4-digit-numbers-no-exchange | q-6 | 6 Round 26 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: homework | g3-subtract-two-4-digit-numbers-one-exchange | q-4 | 4 Round 426 to the nearest 100 | 400 | 5 | pass |
| G3 | paper: homework | g3-subtract-two-4-digit-numbers-one-exchange | q-4 | 4 Round 761 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: homework | g3-subtract-two-fractions | q-6 | 6 Round 74 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: homework | g3-subtract-two-fractions | q-6 | 6 Round 130 to the nearest 100 | 100 | 5 | pass |
| G3 | paper: homework | g3-tenths-on-a-number-line | q-4 | 4 Round 92 to the nearest 10 | 90 | 5 | pass |
| G3 | paper: homework | g3-tenths-on-a-number-line | q-4 | 4 Round 143 to the nearest 100 | 100 | 5 | pass |
| G3 | paper: homework | g3-tenths-on-a-place-value-chart | q-6 | 6 Round 906 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-tenths-on-a-place-value-chart | q-6 | 6 Round 17 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: homework | g3-the-3-6-and-9-times-tables | q-3 | 3 Round 195 to the nearest 100 | 200 | 5 | pass |
| G3 | paper: homework | g3-the-3-6-and-9-times-tables | q-8 | 8 Round 63 to the nearest 10 | 60 | 5 | pass |
| G3 | paper: homework | g3-the-3-6-and-9-times-tables | q-2 | 2 Round 68 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: homework | g3-thousands | q-6 | 6 Round 922 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-thousands | q-6 | 6 Round 31 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: homework | g3-translate-on-a-grid | q-6 | 6 Round 21 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: homework | g3-translate-on-a-grid | q-6 | 6 Round 348 to the nearest 100 | 300 | 5 | pass |
| G3 | paper: homework | g3-use-factor-pairs | q-6 | 6 Round 42 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: homework | g3-use-factor-pairs | q-6 | 6 Round 144 to the nearest 100 | 100 | 5 | pass |
| G3 | paper: homework | g3-write-money-using-decimals | q-6 | 6 Round 49 to the nearest 10 | 50 | 5 | pass |
| G3 | paper: homework | g3-write-money-using-decimals | q-6 | 6 Round 852 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: homework | g3-years-months-weeks-and-days | q-4 | 4 Round 76 to the nearest 10 | 80 | 5 | pass |
| G3 | paper: homework | g3-years-months-weeks-and-days | q-4 | 4 Round 21 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: warm-up | g3-11-times-table-and-division-facts | q-4 | 4 Round 96 to the nearest 10 | 100 | 5 | pass |
| G3 | paper: warm-up | g3-11-times-table-and-division-facts | q-4 | 4 Round 999 to the nearest 100 | 1,000 | 5 | pass |
| G3 | paper: warm-up | g3-7-times-table-and-division-facts | q-6 | 6 Round 119 to the nearest 100 | 100 | 5 | pass |
| G3 | paper: warm-up | g3-9-times-table-and-division-facts | q-6 | 6 Round 974 to the nearest 100 | 1,000 | 5 | pass |
| G3 | paper: warm-up | g3-add-and-subtract-1s-10s-100s-and-1000s | q-2 | 2 Round 28 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: warm-up | g3-add-and-subtract-1s-10s-100s-and-1000s | q-2 | 2 Round 16 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: warm-up | g3-add-fractions-and-mixed-numbers | q-2 | 2 Round 816 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: warm-up | g3-add-fractions-and-mixed-numbers | q-2 | 2 Round 44 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: warm-up | g3-add-two-or-more-fractions | q-2 | 2 Round 816 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: warm-up | g3-add-two-or-more-fractions | q-2 | 2 Round 44 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: warm-up | g3-add-up-to-two-4-digit-numbers-no-exchange | q-2 | 2 Round 28 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: warm-up | g3-add-up-to-two-4-digit-numbers-no-exchange | q-2 | 2 Round 16 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: warm-up | g3-area-as-multiplication | q-6 | 6 Round 682 to the nearest 100 | 700 | 5 | pass |
| G3 | paper: warm-up | g3-build-a-line-plot-from-inch-measurements | q-6 | 6 Round 290 to the nearest 100 | 300 | 5 | pass |
| G3 | paper: warm-up | g3-checking-strategies | q-2 | 2 Round 28 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: warm-up | g3-checking-strategies | q-2 | 2 Round 16 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: warm-up | g3-compare-amounts-of-money | q-6 | 6 Round 511 to the nearest 100 | 500 | 5 | pass |
| G3 | paper: warm-up | g3-compare-and-order-mixed-numbers | q-2 | 2 Round 816 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: warm-up | g3-compare-and-order-mixed-numbers | q-2 | 2 Round 44 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: warm-up | g3-compare-and-order-non-unit-fractions | q-4 | 4 Round 825 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: warm-up | g3-compare-and-order-non-unit-fractions | q-4 | 4 Round 818 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: warm-up | g3-compare-decimals | q-2 | 2 Round 959 to the nearest 100 | 1,000 | 5 | pass |
| G3 | paper: warm-up | g3-compare-decimals | q-2 | 2 Round 14 to the nearest 10 | 10 | 5 | pass |
| G3 | paper: warm-up | g3-compare-numbers-to-10000 | q-2 | 2 Round 74 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: warm-up | g3-compare-numbers-to-10000 | q-2 | 2 Round 894 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: warm-up | g3-convert-improper-fractions-to-mixed-numbers | q-2 | 2 Round 816 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: warm-up | g3-convert-improper-fractions-to-mixed-numbers | q-2 | 2 Round 44 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: warm-up | g3-convert-mixed-numbers-to-improper-fractions | q-2 | 2 Round 816 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: warm-up | g3-convert-mixed-numbers-to-improper-fractions | q-2 | 2 Round 44 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: warm-up | g3-correspondence-problems | q-6 | 6 Round 57 to the nearest 10 | 60 | 5 | pass |
| G3 | paper: warm-up | g3-count-beyond-1 | q-2 | 2 Round 816 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: warm-up | g3-count-beyond-1 | q-2 | 2 Round 44 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: warm-up | g3-count-squares | q-6 | 6 Round 27 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: warm-up | g3-describe-position-using-coordinates | q-3 | 3 Round 875 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: warm-up | g3-describe-position-using-coordinates | q-2 | 2 Round 119 to the nearest 100 | 100 | 5 | pass |
| G3 | paper: warm-up | g3-describe-translation-on-a-grid | q-3 | 3 Round 875 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: warm-up | g3-describe-translation-on-a-grid | q-2 | 2 Round 119 to the nearest 100 | 100 | 5 | pass |
| G3 | paper: warm-up | g3-distributive-and-additive-area | q-4 | 4 Round 69 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: warm-up | g3-distributive-and-additive-area | q-4 | 4 Round 137 to the nearest 100 | 100 | 5 | pass |
| G3 | paper: warm-up | g3-divide-a-1-digit-number-by-10 | q-3 | 3 Round 44 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: warm-up | g3-divide-a-1-digit-number-by-10 | q-8 | 8 Round 653 to the nearest 100. | 700 | 5 | pass |
| G3 | paper: warm-up | g3-divide-a-1-digit-number-by-10 | q-2 | 2 Round 529 to the nearest 100 | 500 | 5 | pass |
| G3 | paper: warm-up | g3-divide-a-1-digit-number-by-10 | q-6 | 6 Round 207 to the nearest 10. | 210 | 5 | pass |
| G3 | paper: warm-up | g3-divide-a-1-or-2-digit-number-by-100 | q-3 | 3 Round 44 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: warm-up | g3-divide-a-1-or-2-digit-number-by-100 | q-8 | 8 Round 255 to the nearest 100. | 300 | 5 | pass |
| G3 | paper: warm-up | g3-divide-a-1-or-2-digit-number-by-100 | q-2 | 2 Round 529 to the nearest 100 | 500 | 5 | pass |
| G3 | paper: warm-up | g3-divide-a-1-or-2-digit-number-by-100 | q-6 | 6 Round 36 to the nearest 10. | 40 | 5 | pass |
| G3 | paper: warm-up | g3-divide-a-2-digit-number-by-10 | q-3 | 3 Round 44 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: warm-up | g3-divide-a-2-digit-number-by-10 | q-8 | 8 Round 2,164 to the nearest 100. | 2,200 | 5 | pass |
| G3 | paper: warm-up | g3-divide-a-2-digit-number-by-10 | q-2 | 2 Round 529 to the nearest 100 | 500 | 5 | pass |
| G3 | paper: warm-up | g3-divide-a-2-digit-number-by-10 | q-6 | 6 Round 293 to the nearest 10. | 290 | 5 | pass |
| G3 | paper: warm-up | g3-divide-a-2-digit-number-by-a-1-digit-number-1 | q-6 | 6 Round 37 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: warm-up | g3-draw-2-d-shapes-on-a-grid | q-3 | 3 Round 875 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: warm-up | g3-draw-2-d-shapes-on-a-grid | q-2 | 2 Round 119 to the nearest 100 | 100 | 5 | pass |
| G3 | paper: warm-up | g3-efficient-subtraction | q-2 | 2 Round 28 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: warm-up | g3-efficient-subtraction | q-2 | 2 Round 16 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: warm-up | g3-equivalent-fraction-families | q-6 | 6 Round 77 to the nearest 10 | 80 | 5 | pass |
| G3 | paper: warm-up | g3-estimate-answers | q-10 | 10 Round 437 to the nearest 100. | 400 | 5 | pass |
| G3 | paper: warm-up | g3-estimate-answers | q-2 | 2 Round 28 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: warm-up | g3-estimate-answers | q-2 | 2 Round 16 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: warm-up | g3-estimate-answers | q-8 | 8 Round 437 to the nearest 100. | 400 | 5 | pass |
| G3 | paper: warm-up | g3-estimate-on-a-number-line-to-10000 | q-2 | 2 Round 74 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: warm-up | g3-estimate-on-a-number-line-to-10000 | q-2 | 2 Round 894 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: warm-up | g3-estimate-with-money-us-dollars-cents | q-10 | 10 Round 46 to the nearest 10. | 50 | 5 | pass |
| G3 | paper: warm-up | g3-estimate-with-money-us-dollars-cents | q-8 | 8 Round 46 to the nearest 10. | 50 | 5 | pass |
| G3 | paper: warm-up | g3-factor-pairs | q-4 | 4 Round 764 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: warm-up | g3-factor-pairs | q-4 | 4 Round 61 to the nearest 10 | 60 | 5 | pass |
| G3 | paper: warm-up | g3-find-1-10-100-1000-more-or-less | q-2 | 2 Round 74 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: warm-up | g3-find-1-10-100-1000-more-or-less | q-2 | 2 Round 894 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: warm-up | g3-find-the-rule-in-an-input-output-table | q-6 | 6 Round 22 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: warm-up | g3-flexible-partitioning-of-numbers-to-10000 | q-2 | 2 Round 74 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: warm-up | g3-flexible-partitioning-of-numbers-to-10000 | q-2 | 2 Round 894 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: warm-up | g3-flexibly-partition-decimals | q-2 | 2 Round 959 to the nearest 100 | 1,000 | 5 | pass |
| G3 | paper: warm-up | g3-flexibly-partition-decimals | q-2 | 2 Round 14 to the nearest 10 | 10 | 5 | pass |
| G3 | paper: warm-up | g3-fractions-on-a-number-line | q-6 | 6 Round 280 to the nearest 100 | 300 | 5 | pass |
| G3 | paper: warm-up | g3-halves-and-quarters-as-decimals | q-2 | 2 Round 959 to the nearest 100 | 1,000 | 5 | pass |
| G3 | paper: warm-up | g3-halves-and-quarters-as-decimals | q-2 | 2 Round 14 to the nearest 10 | 10 | 5 | pass |
| G3 | paper: warm-up | g3-hundredths-as-decimals | q-3 | 3 Round 44 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: warm-up | g3-hundredths-as-decimals | q-2 | 2 Round 529 to the nearest 100 | 500 | 5 | pass |
| G3 | paper: warm-up | g3-hundredths-as-fractions | q-3 | 3 Round 44 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: warm-up | g3-hundredths-as-fractions | q-2 | 2 Round 529 to the nearest 100 | 500 | 5 | pass |
| G3 | paper: warm-up | g3-hundredths-on-a-place-value-chart | q-3 | 3 Round 44 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: warm-up | g3-hundredths-on-a-place-value-chart | q-2 | 2 Round 529 to the nearest 100 | 500 | 5 | pass |
| G3 | paper: warm-up | g3-interpret-line-graphs | q-8 | 8 Round QR 10 and 85 dh to the nearest riyal. QR | QR 11 | 5 | pass |
| G3 | paper: warm-up | g3-interpret-line-graphs | q-6 | 6 Round QR 2 and 30 dh to the nearest riyal. QR | QR 2 | 5 | pass |
| G3 | paper: warm-up | g3-make-a-whole-with-hundredths | q-2 | 2 Round 959 to the nearest 100 | 1,000 | 5 | pass |
| G3 | paper: warm-up | g3-make-a-whole-with-hundredths | q-2 | 2 Round 14 to the nearest 10 | 10 | 5 | pass |
| G3 | paper: warm-up | g3-make-a-whole-with-tenths | q-2 | 2 Round 959 to the nearest 100 | 1,000 | 5 | pass |
| G3 | paper: warm-up | g3-make-a-whole-with-tenths | q-2 | 2 Round 14 to the nearest 10 | 10 | 5 | pass |
| G3 | paper: warm-up | g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l | q-4 | 4 Round 32 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: warm-up | g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l | q-4 | 4 Round 335 to the nearest 100 | 300 | 5 | pass |
| G3 | paper: warm-up | g3-multiply-and-divide-by-7 | q-2 | 2 Round 289 to the nearest 100 | 300 | 5 | pass |
| G3 | paper: warm-up | g3-multiply-and-divide-by-7 | q-2 | 2 Round 870 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: warm-up | g3-multiply-three-numbers | q-6 | 6 Round 88 to the nearest 10 | 90 | 5 | pass |
| G3 | paper: warm-up | g3-number-line-to-1000 | q-4 | 4 Round 411 to the nearest 100 | 400 | 5 | pass |
| G3 | paper: warm-up | g3-number-line-to-1000 | q-4 | 4 Round 96 to the nearest 10 | 100 | 5 | pass |
| G3 | paper: warm-up | g3-number-line-to-10000 | q-2 | 2 Round 74 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: warm-up | g3-number-line-to-10000 | q-2 | 2 Round 894 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: warm-up | g3-number-lines-with-mixed-numbers | q-2 | 2 Round 816 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: warm-up | g3-number-lines-with-mixed-numbers | q-2 | 2 Round 44 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: warm-up | g3-order-decimals | q-2 | 2 Round 959 to the nearest 100 | 1,000 | 5 | pass |
| G3 | paper: warm-up | g3-order-decimals | q-2 | 2 Round 14 to the nearest 10 | 10 | 5 | pass |
| G3 | paper: warm-up | g3-order-numbers-to-10000 | q-2 | 2 Round 74 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: warm-up | g3-order-numbers-to-10000 | q-2 | 2 Round 894 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: warm-up | g3-partition-a-mixed-number | q-2 | 2 Round 816 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: warm-up | g3-partition-a-mixed-number | q-2 | 2 Round 44 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: warm-up | g3-partition-decimals | q-2 | 2 Round 959 to the nearest 100 | 1,000 | 5 | pass |
| G3 | paper: warm-up | g3-partition-decimals | q-2 | 2 Round 14 to the nearest 10 | 10 | 5 | pass |
| G3 | paper: warm-up | g3-partition-numbers-to-1000 | q-6 | 6 Round 73 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: warm-up | g3-partition-numbers-to-10000 | q-2 | 2 Round 74 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: warm-up | g3-partition-numbers-to-10000 | q-2 | 2 Round 894 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: warm-up | g3-patterns-on-the-multiplication-table | q-2 | 2 Round 77 to the nearest 10 | 80 | 5 | pass |
| G3 | paper: warm-up | g3-patterns-on-the-multiplication-table | q-2 | 2 Round 997 to the nearest 100 | 1,000 | 5 | pass |
| G3 | paper: warm-up | g3-perimeter-of-polygons | q-6 | 6 Round 719 to the nearest 100 | 700 | 5 | pass |
| G3 | paper: warm-up | g3-perimeter-on-a-grid | q-2 | 2 Round 959 to the nearest 100 | 1,000 | 5 | pass |
| G3 | paper: warm-up | g3-perimeter-on-a-grid | q-2 | 2 Round 14 to the nearest 10 | 10 | 5 | pass |
| G3 | paper: warm-up | g3-plot-coordinates | q-2 | 2 Round 875 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: warm-up | g3-plot-coordinates | q-2 | 2 Round 119 to the nearest 100 | 100 | 5 | pass |
| G3 | paper: warm-up | g3-polygons | q-2 | 2 Round 68 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: warm-up | g3-polygons | q-2 | 2 Round 440 to the nearest 100 | 400 | 5 | pass |
| G3 | paper: warm-up | g3-pounds-tens-ones-and-pence-us-dollars-cents | q-4 | 4 Round 249 to the nearest 100 | 200 | 5 | pass |
| G3 | paper: warm-up | g3-pounds-tens-ones-and-pence-us-dollars-cents | q-4 | 4 Round 82 to the nearest 10 | 80 | 5 | pass |
| G3 | paper: warm-up | g3-represent-numbers-to-10000 | q-2 | 2 Round 74 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: warm-up | g3-represent-numbers-to-10000 | q-2 | 2 Round 894 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: warm-up | g3-roman-numerals | q-2 | 2 Round 74 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: warm-up | g3-roman-numerals | q-2 | 2 Round 894 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: warm-up | g3-round-to-the-nearest-10-100-or-1000 | q-2 | 2 Round 74 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: warm-up | g3-round-to-the-nearest-10-100-or-1000 | q-7 | 7 Round 1,576 to the nearest 100. | 1,600 | 5 | pass |
| G3 | paper: warm-up | g3-round-to-the-nearest-10-100-or-1000 | q-2 | 2 Round 894 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: warm-up | g3-round-to-the-nearest-10-100-or-1000 | q-5 | 5 Round 222 to the nearest 10. | 220 | 5 | pass |
| G3 | paper: warm-up | g3-round-to-the-nearest-10 | q-6 | 6 Round 41 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: warm-up | g3-round-to-the-nearest-100 | q-4 | 4 Round 678 to the nearest 100 | 700 | 5 | pass |
| G3 | paper: warm-up | g3-round-to-the-nearest-100 | q-7 | 7 Round 43 to the nearest 10. | 40 | 5 | pass |
| G3 | paper: warm-up | g3-round-to-the-nearest-100 | q-4 | 4 Round 596 to the nearest 100 | 600 | 5 | pass |
| G3 | paper: warm-up | g3-round-to-the-nearest-100 | q-5 | 5 Round 1,966 to the nearest 100. | 2,000 | 5 | pass |
| G3 | paper: warm-up | g3-round-to-the-nearest-1000 | q-2 | 2 Round 74 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: warm-up | g3-round-to-the-nearest-1000 | q-2 | 2 Round 894 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: warm-up | g3-round-to-the-nearest-whole-number | q-10 | 10 Round 32 to the nearest 10. | 30 | 5 | pass |
| G3 | paper: warm-up | g3-round-to-the-nearest-whole-number | q-2 | 2 Round 959 to the nearest 100 | 1,000 | 5 | pass |
| G3 | paper: warm-up | g3-round-to-the-nearest-whole-number | q-2 | 2 Round 14 to the nearest 10 | 10 | 5 | pass |
| G3 | paper: warm-up | g3-round-to-the-nearest-whole-number | q-8 | 8 Round 32 to the nearest 10. | 30 | 5 | pass |
| G3 | paper: warm-up | g3-subtract-from-mixed-numbers | q-2 | 2 Round 816 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: warm-up | g3-subtract-from-mixed-numbers | q-2 | 2 Round 44 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: warm-up | g3-subtract-from-whole-amounts | q-2 | 2 Round 816 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: warm-up | g3-subtract-from-whole-amounts | q-2 | 2 Round 44 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: warm-up | g3-subtract-two-4-digit-numbers-more-than-one-exchange | q-4 | 4 Round 59 to the nearest 10 | 60 | 5 | pass |
| G3 | paper: warm-up | g3-subtract-two-4-digit-numbers-more-than-one-exchange | q-4 | 4 Round 798 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: warm-up | g3-subtract-two-4-digit-numbers-no-exchange | q-2 | 2 Round 28 to the nearest 10 | 30 | 5 | pass |
| G3 | paper: warm-up | g3-subtract-two-4-digit-numbers-no-exchange | q-2 | 2 Round 16 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: warm-up | g3-subtract-two-4-digit-numbers-one-exchange | q-6 | 6 Round 22 to the nearest 10 | 20 | 5 | pass |
| G3 | paper: warm-up | g3-subtract-two-fractions | q-2 | 2 Round 816 to the nearest 100 | 800 | 5 | pass |
| G3 | paper: warm-up | g3-subtract-two-fractions | q-2 | 2 Round 44 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: warm-up | g3-tenths-on-a-number-line | q-6 | 6 Round 648 to the nearest 100 | 600 | 5 | pass |
| G3 | paper: warm-up | g3-tenths-on-a-place-value-chart | q-3 | 3 Round 44 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: warm-up | g3-tenths-on-a-place-value-chart | q-2 | 2 Round 529 to the nearest 100 | 500 | 5 | pass |
| G3 | paper: warm-up | g3-the-3-6-and-9-times-tables | q-4 | 4 Round 740 to the nearest 100 | 700 | 5 | pass |
| G3 | paper: warm-up | g3-the-3-6-and-9-times-tables | q-4 | 4 Round 73 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: warm-up | g3-thousands | q-2 | 2 Round 74 to the nearest 10 | 70 | 5 | pass |
| G3 | paper: warm-up | g3-thousands | q-2 | 2 Round 894 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: warm-up | g3-translate-on-a-grid | q-3 | 3 Round 875 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: warm-up | g3-translate-on-a-grid | q-2 | 2 Round 119 to the nearest 100 | 100 | 5 | pass |
| G3 | paper: warm-up | g3-use-factor-pairs | q-2 | 2 Round 926 to the nearest 100 | 900 | 5 | pass |
| G3 | paper: warm-up | g3-use-factor-pairs | q-2 | 2 Round 39 to the nearest 10 | 40 | 5 | pass |
| G3 | paper: warm-up | g3-write-money-using-decimals | q-2 | 2 Round 959 to the nearest 100 | 1,000 | 5 | pass |
| G3 | paper: warm-up | g3-write-money-using-decimals | q-2 | 2 Round 14 to the nearest 10 | 10 | 5 | pass |
| G3 | paper: warm-up | g3-years-months-weeks-and-days | q-6 | 6 Round 267 to the nearest 100 | 300 | 5 | pass |
| G3 | slides: Check | g3-estimate-answers | pre-0 | Round 437 to the nearest 100. □ | 400 | 5 | pass |
| G3 | slides: Check | g3-estimate-answers | pre-1 | Round 795 to the nearest 100. □ | 800 | 5 | pass |
| G3 | slides: Check | g3-estimate-with-money-us-dollars-cents | pre-0 | Round 46 to the nearest 10. □ | 50 | 5 | pass |
| G3 | slides: Check | g3-round-to-the-nearest-10-100-or-1000 | pre-1 | Round 628 to the nearest 10. □ | 630 | 5 | pass |
| G3 | slides: Check | g3-round-to-the-nearest-1000 | pre-1 | Round 583 to the nearest 100. □ | 600 | 5 | pass |
| G3 | slides: Check | g3-round-to-the-nearest-whole-number | pre-0 | Round 32 to the nearest 10. □ | 30 | 5 | pass |
| G3 | slides: Exit | g3-estimate-with-money-us-dollars-cents | exit-0 | Round QR 6 and 55 dh to the nearest riyal. about QR □ | QR 7 | 5 | pass |
| G3 | slides: Exit | g3-round-to-the-nearest-10-100-or-1000 | exit-0 | Round 7,126 to the nearest 10. 7,126 → □ | 7,130 | 5 | pass |
| G3 | slides: Exit | g3-round-to-the-nearest-10-100-or-1000 | exit-1 | Round 4,996 to the nearest 100 and 2,006 to the nearest 1,000. 4,996 → | 5,000 · 2,000 | 8 | pass |
| G3 | slides: Exit | g3-round-to-the-nearest-10 | exit-0 | Round each number to the nearest 10. Write it in the box. 34 → □ 145 → | 30 · 150 · 900 | 11 | pass |
| G3 | slides: Exit | g3-round-to-the-nearest-100 | exit-0 | Round 713 to the nearest 100. 713 is between □ and □ . 713 rounds to □ | 700 | 5 | pass |
| G3 | slides: Exit | g3-round-to-the-nearest-100 | exit-1 | Round 44 and 250 to the nearest 100. 44 rounds to □ 250 rounds to □ | 0 · 300 | 8 | pass |
| G3 | slides: Exit | g3-round-to-the-nearest-1000 | exit-0 | Round 5,300 to the nearest 1,000. 5,000 and □ It rounds to □ . | 5,000 | 5 | pass |
| G3 | slides: Exit | g3-round-to-the-nearest-1000 | exit-1 | Round 2,904 to the nearest 10, 100 and 1,000. 10: □ 100: □ 1,000: □ | 2,900 · 2,900 · 3,000 | 11 | pass |
| G3 | slides: Exit | g3-round-to-the-nearest-whole-number | exit-0 | Round to the nearest whole number. 4.2 rounds to □ 13.7 rounds to □ | 4 · 14 | 8 | pass |
| G3 | slides: I Do / We Do / You Do | g3-estimate-answers | youdo-1 | Round 682 to the nearest 100. Circle it. 600 700 | 700 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-estimate-with-money-us-dollars-cents | ido-0 | Round QR 6 and 55 dh to the nearest riyal. about QR □ | QR 7 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-estimate-with-money-us-dollars-cents | ido-1 | Round 234 dh to the nearest 10 dirhams. about □ dh | 230 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-estimate-with-money-us-dollars-cents | wedo-0 | Round QR 8 and 49 dh to the nearest riyal. about QR □ | QR 8 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-estimate-with-money-us-dollars-cents | wedo-1 | Round 395 dh to the nearest 10 dirhams. about □ dh | 400 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-estimate-with-money-us-dollars-cents | youdo-0 | Round QR 5 and 20 dh to the nearest riyal. about QR □ | QR 5 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-estimate-with-money-us-dollars-cents | youdo-1 | Round QR 7 and 80 dh to the nearest riyal. about QR □ | QR 8 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-estimate-with-money-us-dollars-cents | youdo-2 | Round 146 dh to the nearest 10 dirhams. about □ dh | 150 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10-100-or-1000 | ido-0 | Round 2,478 to the nearest 10. 2,478 → □ | 2,480 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10-100-or-1000 | ido-1 | Round 2,478 to the nearest 100. 2,478 → □ | 2,500 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10-100-or-1000 | ido-2 | Round 2,478 to the nearest 1,000. 2,478 → □ | 2,000 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10-100-or-1000 | wedo-0 | Round 5,836 to the nearest 10. 5,836 is between 5,830 and 5,840. It is | 5,840 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10-100-or-1000 | wedo-1 | Round 9,515 to the nearest 100. 9,515 is between □ and □ . 9,515 round | 9,500 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10-100-or-1000 | wedo-2 | Round 9,515 to the nearest 10. 9,515 → □ | 9,520 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10-100-or-1000 | wedo-3 | Round 9,515 to the nearest 1,000. 9,515 → □ | 10,000 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10-100-or-1000 | wedo-4 | Round 3,851 to the nearest 10, 100 and 1,000. nearest 10: □ nearest 10 | 3,850 · 3,900 · 4,000 | 11 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10-100-or-1000 | youdo-0 | Round 3,452 to the nearest 10. 3,452 → □ | 3,450 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10-100-or-1000 | youdo-1 | Round 7,329 to the nearest 100. 7,329 → □ | 7,300 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10-100-or-1000 | youdo-2 | Round 6,700 to the nearest 1,000. 6,700 → □ | 7,000 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10-100-or-1000 | youdo-3 | Round 2,004 to the nearest 10, 100 and 1,000. nearest 10: □ nearest 10 | 2,000 · 2,000 · 2,000 | 11 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10-100-or-1000 | youdo-4 | Round 8,962 to the nearest 100. Round 1,705 and 7,511 to the nearest 1 | 9,000 · 2,000 · 8,000 | 11 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10 | ido-0 | Round 73 to the nearest 10. 73 rounds to □ | 70 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10 | ido-1 | Round 75 to the nearest 10. 75 rounds to □ | 80 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10 | ido-2 | Round 144 to the nearest 10. 144 rounds to □ | 140 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10 | wedo-0 | Round 86 to the nearest 10. 86 is between 80 and 90. It is after halfw | 90 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10 | wedo-1 | Round 78 to the nearest 10. 78 is between □ and □ . 78 rounds to □ | 80 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10 | wedo-2 | Round 304 to the nearest 10. 304 is between □ and □ . 304 rounds to □ | 300 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10 | wedo-3 | Round 153 to the nearest 10. 153 rounds to □ | 150 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10 | youdo-0 | Round 27 to the nearest 10. 27 rounds to □ | 30 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10 | youdo-1 | Round 23 to the nearest 10. 23 rounds to □ | 20 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10 | youdo-2 | Round 45 to the nearest 10. 45 rounds to □ | 50 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10 | youdo-3 | Round each number to the nearest 10. 41 rounds to □ 79 rounds to □ 99  | 40 · 80 · 100 | 11 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-10 | youdo-4 | Round each number to the nearest 10. 712 rounds to □ 125 rounds to □ 6 | 710 · 130 · 700 | 11 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-100 | ido-0 | Round 130 to the nearest 100. 130 rounds to □ | 100 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-100 | ido-1 | Round 270 to the nearest 100. 270 rounds to □ | 300 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-100 | ido-2 | Round 138 to the nearest 100. 138 rounds to □ | 100 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-100 | wedo-0 | Round 460 to the nearest 100. 460 is between 400 and 500. It is after  | 500 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-100 | wedo-1 | Round 384 to the nearest 100. 384 is between □ and □ . 384 rounds to □ | 400 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-100 | wedo-2 | Round 650 to the nearest 100. 650 is between □ and □ . 650 rounds to □ | 700 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-100 | wedo-3 | Round 31 to the nearest 100. 31 rounds to □ | 0 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-100 | youdo-0 | Round 230 to the nearest 100. 230 rounds to □ | 200 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-100 | youdo-1 | Round 580 to the nearest 100. 580 rounds to □ | 600 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-100 | youdo-2 | Round 750 to the nearest 100. 750 rounds to □ | 800 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-100 | youdo-3 | Round each number to the nearest 100. 432 → □ 167 → □ 819 → □ | 400 · 200 · 800 | 11 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-100 | youdo-4 | Round each number to the nearest 100. 95 → □ 450 → □ 909 → □ | 100 · 500 · 900 | 11 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-100 | youdo-5 | Round 346 to the nearest 100. | 300 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-1000 | ido-0 | Round 2,400 to the nearest 1,000. It is closer to □ . | 2,000 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-1000 | ido-1 | Round 5,750 to the nearest 1,000. It is closer to □ . | 6,000 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-1000 | ido-2 | This is 4,351. Look at the hundreds. Round to the nearest 1,000. □ | 4,000 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-1000 | wedo-0 | Round 7,800 to the nearest 1,000. It is closer to □ . | 8,000 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-1000 | wedo-1 | This is 1,602. Look at the hundreds. Round to the nearest 1,000. □ | 2,000 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-1000 | youdo-0 | Round 2,700 to the nearest 1,000. It is closer to □ . | 3,000 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-1000 | youdo-1 | Round 9,200 to the nearest 1,000. It is closer to □ . | 9,000 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-1000 | youdo-2 | This is 3,260. Round to the nearest 1,000. □ | 3,000 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-1000 | youdo-3 | Round each number to the nearest 1,000. 3,500 → □ 1,795 → □ 4,591 → □ | 4,000 · 2,000 · 5,000 | 11 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-1000 | youdo-5 | Round 2,463 to the nearest 10, 100 and 1,000. 10: □ 100: □ 1,000: □ | 2,460 · 2,500 · 2,000 | 11 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-whole-number | ido-0 | Round 6.7 to the nearest whole number. 6.7 rounds to □ | 7 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-whole-number | ido-1 | Round 3.2 to the nearest whole number. 3.2 rounds to □ | 3 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-whole-number | ido-2 | Round 9.5 to the nearest whole number. 9.5 rounds to □ | 10 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-whole-number | wedo-0 | Round 4.3 to the nearest whole number. 4.3 is closer to □ 4.3 rounds t | 4 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-whole-number | wedo-3 | Round 21.8 to the nearest whole number. Circle it. a) 21 b) 22 c) 21.9 | 22 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-whole-number | youdo-0 | Round 2.4 to the nearest whole number. 2.4 rounds to □ | 2 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-whole-number | youdo-1 | Round 15.8 to the nearest whole number. 15.8 rounds to □ | 16 | 5 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-whole-number | youdo-2 | Round to the nearest whole number. 1.8 rounds to □ 4.2 rounds to □ | 2 · 4 | 8 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-whole-number | youdo-4 | Round to the nearest whole number. 0.9 rounds to □ 99.8 rounds to □ | 1 · 100 | 8 | pass |
| G3 | slides: I Do / We Do / You Do | g3-round-to-the-nearest-whole-number | youdo-5 | A pen costs QR 3.60. Round it to the nearest riyal. QR □ | QR 4 | 5 | pass |
| G3 | slides: warm-up | g3-11-times-table-and-division-facts | warm-2 | Round 67 to the nearest 10: □ | 70 | 5 | pass |
| G3 | slides: warm-up | g3-12-times-table-and-division-facts | warm-3 | Round 467 to the nearest 10. □ | 470 | 5 | pass |
| G3 | slides: warm-up | g3-add-and-subtract-1s-10s-100s-and-1000s | warm-3 | Round 462 to the nearest 100. □ | 500 | 5 | pass |
| G3 | slides: warm-up | g3-calculate-with-money-us-dollars-cents | warm-1 | Round 347 to the nearest 10. □ | 350 | 5 | pass |
| G3 | slides: warm-up | g3-checking-strategies | warm-1 | Round 462 to the nearest 100. □ | 500 | 5 | pass |
| G3 | slides: warm-up | g3-compare-amounts-of-money | warm-3 | Round 2,748 to the nearest 10. □ | 2,750 | 5 | pass |
| G3 | slides: warm-up | g3-compare-numbers-to-10000 | warm-2 | Round 47 to the nearest 10. □ | 50 | 5 | pass |
| G3 | slides: warm-up | g3-convert-between-pounds-and-pence | warm-2 | Round 68 to the nearest 10. □ | 70 | 5 | pass |
| G3 | slides: warm-up | g3-describe-translation-on-a-grid | warm-3 | Round 367 to the nearest 10. □ | 370 | 5 | pass |
| G3 | slides: warm-up | g3-distributive-and-additive-area | warm-1 | Round 347 to the nearest 100. □ | 300 | 5 | pass |
| G3 | slides: warm-up | g3-draw-2-d-shapes-on-a-grid | warm-3 | Round 260 to the nearest 100. □ | 300 | 5 | pass |
| G3 | slides: warm-up | g3-equivalent-fractions-on-a-number-line | warm-2 | Round 462 to the nearest 100. □ | 500 | 5 | pass |
| G3 | slides: warm-up | g3-estimate-with-money-us-dollars-cents | warm-2 | Round 352 to the nearest 100. □ | 400 | 5 | pass |
| G3 | slides: warm-up | g3-interpret-line-graphs | warm-1 | Round 47 to the nearest 10. □ | 50 | 5 | pass |
| G3 | slides: warm-up | g3-multiply-a-2-digit-number-by-a-1-digit-number | warm-1 | Round 462 to the nearest 100. □ | 500 | 5 | pass |
| G3 | slides: warm-up | g3-multiply-by-1-and-0 | warm-3 | Round 238 to the nearest 100. □ | 200 | 5 | pass |
| G3 | slides: warm-up | g3-number-line-to-10000 | warm-2 | Round 460 to the nearest 100. □ | 500 | 5 | pass |
| G3 | slides: warm-up | g3-order-numbers-to-10000 | warm-1 | Round 46 to the nearest 10. □ | 50 | 5 | pass |
| G3 | slides: warm-up | g3-partition-decimals | warm-2 | Round 347 to the nearest 10. | 350 | 5 | pass |
| G3 | slides: warm-up | g3-perimeter-of-a-rectangle | warm-3 | Round 4,362 to the nearest 100. □ | 4,400 | 5 | pass |
| G3 | slides: warm-up | g3-perimeter-of-rectilinear-shapes | warm-3 | Round 750 to the nearest 100. □ | 800 | 5 | pass |
| G3 | slides: warm-up | g3-perimeter-of-regular-polygons | warm-3 | Round 846 to the nearest 10. □ | 850 | 5 | pass |
| G3 | slides: warm-up | g3-plot-coordinates | warm-3 | Round 682 to the nearest 100. | 700 | 5 | pass |
| G3 | slides: warm-up | g3-pounds-tens-ones-and-pence-us-dollars-cents | warm-3 | Round 4,362 to the nearest 100. □ | 4,400 | 5 | pass |
| G3 | slides: warm-up | g3-properties-of-multiplication-commutative-identity-and-distributive | warm-0 | Round 74 to the nearest 10: □ | 70 | 5 | pass |
| G3 | slides: warm-up | g3-quadrilaterals | warm-3 | Round 4,385 to the nearest 100. □ | 4,400 | 5 | pass |
| G3 | slides: warm-up | g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models | warm-0 | Round 74 to the nearest 10. □ | 70 | 5 | pass |
| G3 | slides: warm-up | g3-understand-angles-as-turns | warm-3 | Round 481 to the nearest 100. □ | 500 | 5 | pass |
| G3 | slides: warm-up | g3-write-money-using-decimals | warm-3 | Round 345 to the nearest 10. □ | 350 | 5 | pass |
| G4 | assessment (key) | g4-place-value | q-6 | Round 64 to the nearest 10. □ | 60 | 5 | pass |
| G4 | assessment (key) | g4-place-value | q-7 | Round 785,210 to the nearest 1,000. 785,210 rounds to □ . | 785,000 | 5 | pass |
| G4 | assessment (key) | g4-place-value | q-6 | Round 54 to the nearest 10. □ | 50 | 5 | pass |
| G4 | assessment (key) | g4-place-value | q-7 | Round 565,210 to the nearest 1,000. 565,210 rounds to □ . | 565,000 | 5 | pass |
| G4 | assessment (key) | g4-place-value | q-6 | Round 64 to the nearest 10. □ | 60 | 5 | pass |
| G4 | assessment (key) | g4-place-value | q-7 | Round 785,210 to the nearest 1,000. 785,210 rounds to □ . | 785,000 | 5 | pass |
| G4 | assessment (key) | g4-place-value | q-6 | Round 54 to the nearest 10. □ | 50 | 5 | pass |
| G4 | assessment (key) | g4-place-value | q-7 | Round 565,210 to the nearest 1,000. 565,210 rounds to □ . | 565,000 | 5 | pass |
| G4 | assessment (key) | g4-place-value | q-6 | Round 64 to the nearest 10. □ | 60 | 5 | pass |
| G4 | assessment (key) | g4-place-value | q-7 | Round 785,210 to the nearest 1,000. 785,210 rounds to □ . | 785,000 | 5 | pass |
| G4 | assessment (key) | g4-place-value | q-6 | Round 54 to the nearest 10. □ | 50 | 5 | pass |
| G4 | assessment (key) | g4-place-value | q-7 | Round 565,210 to the nearest 1,000. 565,210 rounds to □ . | 565,000 | 5 | pass |
| G4 | assessment (key) | rung-counting-place-value-g4 | q-5 | Round 4,552 to the nearest 100. □ | 4,600 | 5 | pass |
| G4 | assessment (key) | rung-counting-place-value-g4 | q-7 | Round 865,210 to the nearest 1,000. 865,210 rounds to □ . | 865,000 | 5 | pass |
| G4 | assessment (key) | rung-counting-place-value-g4 | q-5 | Round 1,752 to the nearest 100. □ | 1,800 | 5 | pass |
| G4 | assessment (key) | rung-counting-place-value-g4 | q-7 | Round 665,210 to the nearest 1,000. 665,210 rounds to □ . | 665,000 | 5 | pass |
| G4 | paper: exit | g4-round-to-1-decimal-place | q-1 | Round 6.51 to the nearest tenth. 6.51: □ | 6.5 | 5 | pass |
| G4 | paper: exit | g4-round-to-the-nearest-10-100-or-1000 | q-1 | Round 4,688 to the nearest 10. | 4,690 | 5 | pass |
| G4 | paper: exit | g4-round-to-the-nearest-10-100-or-1000 | q-2 | Round 8,500 to the nearest 1,000. Circle the answer. | 9,000 | 5 | pass |
| G4 | paper: exit | g4-round-to-the-nearest-whole-number | q-1 | Round 16.03 to 1 decimal place. 16.03 rounds to □ | 16.0 | 5 | pass |
| G4 | paper: exit | g4-round-to-the-nearest-whole-number | q-2 | Round 5.38 to the nearest whole number. Complete the sentence. 5.38: □ | 5 | 5 | pass |
| G4 | paper: exit | g4-round-within-100000 | q-1 | Round 46,830 to the nearest 10,000. It is closer to □ . It rounds to □ | 50,000 | 5 | pass |
| G4 | paper: exit | g4-round-within-100000 | q-2 | Round 31,194 to the nearest 100. | 31,200 | 5 | pass |
| G4 | paper: exit | g4-round-within-1000000 | q-1 | Round 979,576 to the nearest 10. | 979,580 | 5 | pass |
| G4 | paper: exit | g4-round-within-1000000 | q-2 | Round 765,210 to the nearest 1,000. 765,210 rounds to □ . | 765,000 | 5 | pass |
| G4 | paper: homework | g4-add-and-subtract-decimals-across-1 | q-6 | 6 Round 509 to the nearest 10 | 510 | 5 | pass |
| G4 | paper: homework | g4-add-and-subtract-decimals-across-1 | q-6 | 6 Round 109 to the nearest 10 | 110 | 5 | pass |
| G4 | paper: homework | g4-add-decimals-with-different-numbers-of-decimal-places | q-6 | 6 Round 509 to the nearest 10 | 510 | 5 | pass |
| G4 | paper: homework | g4-add-decimals-with-different-numbers-of-decimal-places | q-6 | 6 Round 109 to the nearest 10 | 110 | 5 | pass |
| G4 | paper: homework | g4-add-fractions-with-total-greater-than-1 | q-4 | 4 Round 107 to the nearest 10 | 110 | 5 | pass |
| G4 | paper: homework | g4-add-fractions-with-total-greater-than-1 | q-8 | 8 Round 467 to the nearest 100 | 500 | 5 | pass |
| G4 | paper: homework | g4-add-fractions-with-total-greater-than-1 | q-2 | 2 Round 709 to the nearest 10 | 710 | 5 | pass |
| G4 | paper: homework | g4-add-fractions-within-1 | q-4 | 4 Round 62,193 to the nearest 1,000 | 62,000 | 5 | pass |
| G4 | paper: homework | g4-add-fractions-within-1 | q-5 | 5 Round 909 to the nearest 10 | 910 | 5 | pass |
| G4 | paper: homework | g4-add-to-a-mixed-number | q-6 | 6 Round 715 to the nearest 100 | 700 | 5 | pass |
| G4 | paper: homework | g4-add-to-a-mixed-number | q-6 | 6 Round 806 to the nearest 10 | 810 | 5 | pass |
| G4 | paper: homework | g4-add-two-mixed-numbers | q-3 | 3 Round 59,298 to the nearest 1,000 | 59,000 | 5 | pass |
| G4 | paper: homework | g4-add-two-mixed-numbers | q-5 | 5 Round 345 to the nearest 100 | 300 | 5 | pass |
| G4 | paper: homework | g4-add-two-mixed-numbers | q-3 | 3 Round 702 to the nearest 10 | 700 | 5 | pass |
| G4 | paper: homework | g4-angles-are-additive-find-an-unknown-angle-in-a-decomposed-angle | q-3 | 3 Round 78,108 to the nearest 1,000 | 78,000 | 5 | pass |
| G4 | paper: homework | g4-angles-are-additive-find-an-unknown-angle-in-a-decomposed-angle | q-5 | 5 Round 206 to the nearest 10 | 210 | 5 | pass |
| G4 | paper: homework | g4-angles-are-additive-find-an-unknown-angle-in-a-decomposed-angle | q-2 | 2 Round 383 to the nearest 100 | 400 | 5 | pass |
| G4 | paper: homework | g4-area-of-compound-shapes | q-2 | 2 Round 591 to the nearest 100 | 600 | 5 | pass |
| G4 | paper: homework | g4-area-of-compound-shapes | q-8 | 8 Round 709 to the nearest 10 | 710 | 5 | pass |
| G4 | paper: homework | g4-area-of-compound-shapes | q-3 | 3 Round 342 to the nearest 100 | 300 | 5 | pass |
| G4 | paper: homework | g4-area-of-rectangles | q-4 | 4 Round 7,780 to the nearest 1,000 | 8,000 | 5 | pass |
| G4 | paper: homework | g4-area-of-rectangles | q-4 | 4 Round 108 to the nearest 10 | 110 | 5 | pass |
| G4 | paper: homework | g4-calculate-a-fraction-of-a-quantity | q-4 | 4 Round 27,226 to the nearest 1,000 | 27,000 | 5 | pass |
| G4 | paper: homework | g4-calculate-a-fraction-of-a-quantity | q-4 | 4 Round 202 to the nearest 10 | 200 | 5 | pass |
| G4 | paper: homework | g4-classify-angles | q-2 | 2 Round 196 to the nearest 100 | 200 | 5 | pass |
| G4 | paper: homework | g4-classify-angles | q-8 | 8 Round 609 to the nearest 10 | 610 | 5 | pass |
| G4 | paper: homework | g4-classify-angles | q-2 | 2 Round 306 to the nearest 10 | 310 | 5 | pass |
| G4 | paper: homework | g4-common-factors | q-10 | 10 Round QR 6 and 10 dh to the nearest riyal. QR | QR 6 | 5 | pass |
| G4 | paper: homework | g4-compare-and-order-negative-numbers | q-6 | 6 Round 342 to the nearest 100 | 300 | 5 | pass |
| G4 | paper: homework | g4-compare-and-order-negative-numbers | q-6 | 6 Round 107 to the nearest 10 | 110 | 5 | pass |
| G4 | paper: homework | g4-compare-and-order-numbers-to-1000000 | q-4 | 4 Round 101 to the nearest 10 | 100 | 5 | pass |
| G4 | paper: homework | g4-compare-and-order-numbers-to-1000000 | q-5 | 5 Round 182 to the nearest 100 | 200 | 5 | pass |
| G4 | paper: homework | g4-compare-calculations | q-2 | 2 Round 882 to the nearest 100 | 900 | 5 | pass |
| G4 | paper: homework | g4-compare-calculations | q-6 | 6 Round 202 to the nearest 10 | 200 | 5 | pass |
| G4 | paper: homework | g4-compare-calculations | q-2 | 2 Round 278 to the nearest 100 | 300 | 5 | pass |
| G4 | paper: homework | g4-compare-volume | q-7 | 7 Round 45,423 to the nearest 1,000 | 45,000 | 5 | pass |
| G4 | paper: homework | g4-compare-volume | q-6 | 6 Round 407 to the nearest 10 | 410 | 5 | pass |
| G4 | paper: homework | g4-complements-to-1 | q-6 | 6 Round 509 to the nearest 10 | 510 | 5 | pass |
| G4 | paper: homework | g4-complements-to-1 | q-6 | 6 Round 109 to the nearest 10 | 110 | 5 | pass |
| G4 | paper: homework | g4-convert-improper-fractions-to-mixed-numbers | q-5 | 5 Round 396 to the nearest 100 | 400 | 5 | pass |
| G4 | paper: homework | g4-convert-improper-fractions-to-mixed-numbers | q-6 | 6 Round 24,909 to the nearest 1,000 | 25,000 | 5 | pass |
| G4 | paper: homework | g4-convert-improper-fractions-to-mixed-numbers | q-3 | 3 Round 806 to the nearest 10 | 810 | 5 | pass |
| G4 | paper: homework | g4-convert-mixed-numbers-to-improper-fractions | q-7 | 7 Round 4,680 to the nearest 1,000 | 5,000 | 5 | pass |
| G4 | paper: homework | g4-convert-mixed-numbers-to-improper-fractions | q-6 | 6 Round 785 to the nearest 100 | 800 | 5 | pass |
| G4 | paper: homework | g4-convert-units-of-length | q-4 | 4 Round 10,705 to the nearest 1,000 | 11,000 | 5 | pass |
| G4 | paper: homework | g4-convert-units-of-length | q-4 | 4 Round 903 to the nearest 10 | 900 | 5 | pass |
| G4 | paper: homework | g4-convert-units-of-time | q-5 | 5 Round 603 to the nearest 10 | 600 | 5 | pass |
| G4 | paper: homework | g4-convert-units-of-time | q-6 | 6 Round 33,468 to the nearest 1,000 | 33,000 | 5 | pass |
| G4 | paper: homework | g4-convert-units-of-time | q-2 | 2 Round 387 to the nearest 100 | 400 | 5 | pass |
| G4 | paper: homework | g4-count-through-zero-in-1s | q-6 | 6 Round 342 to the nearest 100 | 300 | 5 | pass |
| G4 | paper: homework | g4-count-through-zero-in-1s | q-6 | 6 Round 107 to the nearest 10 | 110 | 5 | pass |
| G4 | paper: homework | g4-count-through-zero-in-multiples | q-6 | 6 Round 342 to the nearest 100 | 300 | 5 | pass |
| G4 | paper: homework | g4-count-through-zero-in-multiples | q-6 | 6 Round 107 to the nearest 10 | 110 | 5 | pass |
| G4 | paper: homework | g4-cubic-centimetres | q-7 | 7 Round 45,423 to the nearest 1,000 | 45,000 | 5 | pass |
| G4 | paper: homework | g4-cubic-centimetres | q-6 | 6 Round 407 to the nearest 10 | 410 | 5 | pass |
| G4 | paper: homework | g4-customary-capacity-cups-pints-quarts-and-gallons | q-6 | 6 Round 15,417 to the nearest 1,000 | 15,000 | 5 | pass |
| G4 | paper: homework | g4-customary-capacity-cups-pints-quarts-and-gallons | q-6 | 6 Round 704 to the nearest 10 | 700 | 5 | pass |
| G4 | paper: homework | g4-divide-a-4-digit-number-by-a-1-digit-number | q-7 | 7 Round 74,438 to the nearest 1,000 | 74,000 | 5 | pass |
| G4 | paper: homework | g4-divide-a-4-digit-number-by-a-1-digit-number | q-6 | 6 Round 208 to the nearest 10 | 210 | 5 | pass |
| G4 | paper: homework | g4-divide-with-remainders | q-4 | 4 Round 409 to the nearest 10 | 410 | 5 | pass |
| G4 | paper: homework | g4-divide-with-remainders | q-5 | 5 Round 499 to the nearest 100 | 500 | 5 | pass |
| G4 | paper: homework | g4-draw-line-graphs | q-6 | 6 Round 106 to the nearest 10 | 110 | 5 | pass |
| G4 | paper: homework | g4-draw-line-graphs | q-6 | 6 Round 642 to the nearest 100 | 600 | 5 | pass |
| G4 | paper: homework | g4-draw-lines-and-angles-accurately | q-7 | 7 Round 990 to the nearest 100 | 1,000 | 5 | pass |
| G4 | paper: homework | g4-draw-lines-and-angles-accurately | q-6 | 6 Round 806 to the nearest 10 | 810 | 5 | pass |
| G4 | paper: homework | g4-efficient-division | q-3 | 3 Round 35,140 to the nearest 1,000 | 35,000 | 5 | pass |
| G4 | paper: homework | g4-efficient-division | q-5 | 5 Round 904 to the nearest 10 | 900 | 5 | pass |
| G4 | paper: homework | g4-efficient-division | q-2 | 2 Round 207 to the nearest 10 | 210 | 5 | pass |
| G4 | paper: homework | g4-estimate-angles | q-4 | 4 Round 407 to the nearest 10 | 410 | 5 | pass |
| G4 | paper: homework | g4-estimate-angles | q-4 | 4 Round 215 to the nearest 100 | 200 | 5 | pass |
| G4 | paper: homework | g4-estimate-capacity | q-4 | 4 Round 21,802 to the nearest 1,000 | 22,000 | 5 | pass |
| G4 | paper: homework | g4-estimate-capacity | q-4 | 4 Round 771 to the nearest 100 | 800 | 5 | pass |
| G4 | paper: homework | g4-estimate-volume | q-7 | 7 Round 45,423 to the nearest 1,000 | 45,000 | 5 | pass |
| G4 | paper: homework | g4-estimate-volume | q-6 | 6 Round 407 to the nearest 10 | 410 | 5 | pass |
| G4 | paper: homework | g4-extend-growing-shape-patterns | q-7 | 7 Round 45,423 to the nearest 1,000 | 45,000 | 5 | pass |
| G4 | paper: homework | g4-extend-growing-shape-patterns | q-6 | 6 Round 407 to the nearest 10 | 410 | 5 | pass |
| G4 | paper: homework | g4-find-emergent-features-e-g-units-digit-cycle | q-4 | 4 Round 569 to the nearest 100 | 600 | 5 | pass |
| G4 | paper: homework | g4-find-emergent-features-e-g-units-digit-cycle | q-5 | 5 Round 106 to the nearest 10 | 110 | 5 | pass |
| G4 | paper: homework | g4-find-the-difference | q-6 | 6 Round 342 to the nearest 100 | 300 | 5 | pass |
| G4 | paper: homework | g4-find-the-difference | q-6 | 6 Round 107 to the nearest 10 | 110 | 5 | pass |
| G4 | paper: homework | g4-line-plots-with-fractions | q-6 | 6 Round 106 to the nearest 10 | 110 | 5 | pass |
| G4 | paper: homework | g4-line-plots-with-fractions | q-6 | 6 Round 642 to the nearest 100 | 600 | 5 | pass |
| G4 | paper: homework | g4-measure-angles-up-to-180 | q-4 | 4 Round 15,255 to the nearest 1,000 | 15,000 | 5 | pass |
| G4 | paper: homework | g4-measure-angles-up-to-180 | q-4 | 4 Round 102 to the nearest 10 | 100 | 5 | pass |
| G4 | paper: homework | g4-mental-strategies | q-2 | 2 Round 303 to the nearest 10 | 300 | 5 | pass |
| G4 | paper: homework | g4-mental-strategies | q-8 | 8 Round 598 to the nearest 100 | 600 | 5 | pass |
| G4 | paper: homework | g4-mental-strategies | q-2 | 2 Round 101 to the nearest 10 | 100 | 5 | pass |
| G4 | paper: homework | g4-mental-strategies | q-7 | 7 Round 32,259 to the nearest 10,000. | 30,000 | 5 | pass |
| G4 | paper: homework | g4-multi-step-addition-and-subtraction-problems | q-4 | 4 Round 312 to the nearest 100 | 300 | 5 | pass |
| G4 | paper: homework | g4-multi-step-addition-and-subtraction-problems | q-5 | 5 Round 506 to the nearest 10 | 510 | 5 | pass |
| G4 | paper: homework | g4-multiples-of-10-100-and-1000 | q-2 | 2 Round 706 to the nearest 10 | 710 | 5 | pass |
| G4 | paper: homework | g4-multiples-of-10-100-and-1000 | q-6 | 6 Round 851 to the nearest 100 | 900 | 5 | pass |
| G4 | paper: homework | g4-multiples-of-10-100-and-1000 | q-2 | 2 Round 814 to the nearest 100 | 800 | 5 | pass |
| G4 | paper: homework | g4-multiplicative-comparison-times-as-many | q-6 | 6 Round 308 to the nearest 100 | 300 | 5 | pass |
| G4 | paper: homework | g4-multiplicative-comparison-times-as-many | q-6 | 6 Round 707 to the nearest 10 | 710 | 5 | pass |
| G4 | paper: homework | g4-multiplicative-comparison-word-problems-how-many-times-as-many-unknown-multiplier | q-4 | 4 Round 608 to the nearest 10 | 610 | 5 | pass |
| G4 | paper: homework | g4-multiplicative-comparison-word-problems-how-many-times-as-many-unknown-multiplier | q-4 | 4 Round 618 to the nearest 100 | 600 | 5 | pass |
| G4 | paper: homework | g4-multiply-a-2-digit-number-by-a-2-digit-number | q-4 | 4 Round 409 to the nearest 10 | 410 | 5 | pass |
| G4 | paper: homework | g4-multiply-a-2-digit-number-by-a-2-digit-number | q-5 | 5 Round 571 to the nearest 100 | 600 | 5 | pass |
| G4 | paper: homework | g4-multiply-a-3-digit-number-by-a-2-digit-number | q-7 | 7 Round 74,438 to the nearest 1,000 | 74,000 | 5 | pass |
| G4 | paper: homework | g4-multiply-a-3-digit-number-by-a-2-digit-number | q-6 | 6 Round 208 to the nearest 10 | 210 | 5 | pass |
| G4 | paper: homework | g4-multiply-a-4-digit-number-by-a-2-digit-number | q-6 | 6 Round 74,438 to the nearest 1,000 | 74,000 | 5 | pass |
| G4 | paper: homework | g4-multiply-a-4-digit-number-by-a-2-digit-number | q-6 | 6 Round 208 to the nearest 10 | 210 | 5 | pass |
| G4 | paper: homework | g4-multiply-a-mixed-number-by-an-integer | q-6 | 6 Round 809 to the nearest 10 | 810 | 5 | pass |
| G4 | paper: homework | g4-multiply-a-mixed-number-by-an-integer | q-6 | 6 Round 596 to the nearest 100 | 600 | 5 | pass |
| G4 | paper: homework | g4-multiply-a-non-unit-fraction-by-an-integer | q-5 | 5 Round 406 to the nearest 10 | 410 | 5 | pass |
| G4 | paper: homework | g4-multiply-a-non-unit-fraction-by-an-integer | q-6 | 6 Round 4,682 to the nearest 1,000 | 5,000 | 5 | pass |
| G4 | paper: homework | g4-multiply-a-non-unit-fraction-by-an-integer | q-3 | 3 Round 603 to the nearest 10 | 600 | 5 | pass |
| G4 | paper: homework | g4-multiply-a-unit-fraction-by-an-integer | q-4 | 4 Round 249 to the nearest 100 | 200 | 5 | pass |
| G4 | paper: homework | g4-multiply-a-unit-fraction-by-an-integer | q-5 | 5 Round 140 to the nearest 100 | 100 | 5 | pass |
| G4 | paper: homework | g4-multiply-and-divide-decimals-missing-values | q-6 | 6 Round 606 to the nearest 10 | 610 | 5 | pass |
| G4 | paper: homework | g4-multiply-and-divide-decimals-missing-values | q-6 | 6 Round 862 to the nearest 100 | 900 | 5 | pass |
| G4 | paper: homework | g4-multiply-by-10-100-and-1000 | q-4 | 4 Round 607 to the nearest 10 | 610 | 5 | pass |
| G4 | paper: homework | g4-multiply-by-10-100-and-1000 | q-5 | 5 Round 204 to the nearest 10 | 200 | 5 | pass |
| G4 | paper: homework | g4-numbers-to-10000 | q-4 | 4 Round 45,202 to the nearest 1,000 | 45,000 | 5 | pass |
| G4 | paper: homework | g4-numbers-to-10000 | q-5 | 5 Round 553 to the nearest 100 | 600 | 5 | pass |
| G4 | paper: homework | g4-numbers-to-100000 | q-2 | 2 Round 104 to the nearest 10 | 100 | 5 | pass |
| G4 | paper: homework | g4-numbers-to-100000 | q-6 | 6 Round 706 to the nearest 10 | 710 | 5 | pass |
| G4 | paper: homework | g4-numbers-to-100000 | q-2 | 2 Round 709 to the nearest 10 | 710 | 5 | pass |
| G4 | paper: homework | g4-numbers-to-1000000 | q-6 | 6 Round 307 to the nearest 10 | 310 | 5 | pass |
| G4 | paper: homework | g4-numbers-to-1000000 | q-6 | 6 Round 308 to the nearest 10 | 310 | 5 | pass |
| G4 | paper: homework | g4-perimeter-of-polygons | q-6 | 6 Round 62,891 to the nearest 1,000 | 63,000 | 5 | pass |
| G4 | paper: homework | g4-perimeter-of-polygons | q-6 | 6 Round 686 to the nearest 100 | 700 | 5 | pass |
| G4 | paper: homework | g4-perimeter-of-rectangles | q-4 | 4 Round 904 to the nearest 10 | 900 | 5 | pass |
| G4 | paper: homework | g4-perimeter-of-rectangles | q-4 | 4 Round 606 to the nearest 10 | 610 | 5 | pass |
| G4 | paper: homework | g4-perimeter-of-rectilinear-shapes | q-5 | 5 Round 642 to the nearest 100 | 600 | 5 | pass |
| G4 | paper: homework | g4-perimeter-of-rectilinear-shapes | q-6 | 6 Round 23,410 to the nearest 1,000 | 23,000 | 5 | pass |
| G4 | paper: homework | g4-perimeter-of-rectilinear-shapes | q-2 | 2 Round 306 to the nearest 10 | 310 | 5 | pass |
| G4 | paper: homework | g4-place-value-10-times-and-one-tenth-of-a-digit-s-value | q-6 | 6 Round 609 to the nearest 10 | 610 | 5 | pass |
| G4 | paper: homework | g4-place-value-10-times-and-one-tenth-of-a-digit-s-value | q-6 | 6 Round 302 to the nearest 10 | 300 | 5 | pass |
| G4 | paper: homework | g4-place-value-10-times-and-one-tenth-of-a-digit-s-value | q-7 | 7 Round 96,869 to the nearest 1,000. | 97,000 | 5 | pass |
| G4 | paper: homework | g4-powers-of-10 | q-2 | 2 Round 36,544 to the nearest 1,000 | 37,000 | 5 | pass |
| G4 | paper: homework | g4-powers-of-10 | q-8 | 8 Round 32,185 to the nearest 1,000 | 32,000 | 5 | pass |
| G4 | paper: homework | g4-powers-of-10 | q-2 | 2 Round 608 to the nearest 10 | 610 | 5 | pass |
| G4 | paper: homework | g4-prime-numbers | q-4 | 4 Round 967 to the nearest 100 | 1,000 | 5 | pass |
| G4 | paper: homework | g4-prime-numbers | q-5 | 5 Round 307 to the nearest 10 | 310 | 5 | pass |
| G4 | paper: homework | g4-read-and-interpret-line-graphs | q-6 | 6 Round 106 to the nearest 10 | 110 | 5 | pass |
| G4 | paper: homework | g4-read-and-interpret-line-graphs | q-6 | 6 Round 642 to the nearest 100 | 600 | 5 | pass |
| G4 | paper: homework | g4-read-and-interpret-timetables | q-4 | 4 Round 707 to the nearest 10 | 710 | 5 | pass |
| G4 | paper: homework | g4-read-and-interpret-timetables | q-3 | 3 Round 703 to the nearest 10 | 700 | 5 | pass |
| G4 | paper: homework | g4-read-and-write-numbers-to-1000000 | q-4 | 4 Round 728 to the nearest 100 | 700 | 5 | pass |
| G4 | paper: homework | g4-read-and-write-numbers-to-1000000 | q-5 | 5 Round 352 to the nearest 100 | 400 | 5 | pass |
| G4 | paper: homework | g4-recognise-equivalent-fractions | q-4 | 4 Round 999 to the nearest 100 | 1,000 | 5 | pass |
| G4 | paper: homework | g4-recognise-equivalent-fractions | q-5 | 5 Round 103 to the nearest 10 | 100 | 5 | pass |
| G4 | paper: homework | g4-round-to-check-answers | q-11 | 11 Round 3,845 to the nearest 100. | 3,800 | 5 | pass |
| G4 | paper: homework | g4-round-to-check-answers | q-9 | 9 Round 3,845 to the nearest 100. | 3,800 | 5 | pass |
| G4 | paper: homework | g4-round-to-the-nearest-10-100-or-1000 | q-2 | 2 Round 663 to the nearest 100 | 700 | 5 | pass |
| G4 | paper: homework | g4-round-to-the-nearest-10-100-or-1000 | q-8 | 8 Round 103 to the nearest 10 | 100 | 5 | pass |
| G4 | paper: homework | g4-round-to-the-nearest-10-100-or-1000 | q-9 | 9 Round 1,792 to the nearest 100. | 1,800 | 5 | pass |
| G4 | paper: homework | g4-round-to-the-nearest-10-100-or-1000 | q-2 | 2 Round 903 to the nearest 10 | 900 | 5 | pass |
| G4 | paper: homework | g4-round-to-the-nearest-10-100-or-1000 | q-7 | 7 Round 981 to the nearest 100. | 1,000 | 5 | pass |
| G4 | paper: homework | g4-round-to-the-nearest-whole-number | q-9 | 9 Round 49.35 to the nearest whole number. | 49 | 5 | pass |
| G4 | paper: homework | g4-round-to-the-nearest-whole-number | q-7 | 7 Round 5.7 to the nearest whole number. | 6 | 5 | pass |
| G4 | paper: homework | g4-round-within-100000 | q-10 | 10 Round 8,244 to the nearest 10. | 8,240 | 5 | pass |
| G4 | paper: homework | g4-round-within-100000 | q-7 | 7 Round 979 to the nearest 100 | 1,000 | 5 | pass |
| G4 | paper: homework | g4-round-within-100000 | q-9 | 9 Round 31,683 to the nearest 1,000. | 32,000 | 5 | pass |
| G4 | paper: homework | g4-round-within-100000 | q-6 | 6 Round 433 to the nearest 100 | 400 | 5 | pass |
| G4 | paper: homework | g4-round-within-100000 | q-7 | 7 Round 7,672 to the nearest 100. | 7,700 | 5 | pass |
| G4 | paper: homework | g4-round-within-100000 | q-8 | 8 Round 322 to the nearest 10. | 320 | 5 | pass |
| G4 | paper: homework | g4-round-within-1000000 | q-11 | 11 Round 9,736 to the nearest 100. | 9,700 | 5 | pass |
| G4 | paper: homework | g4-round-within-1000000 | q-4 | 4 Round 376 to the nearest 100 | 400 | 5 | pass |
| G4 | paper: homework | g4-round-within-1000000 | q-9 | 9 Round 295,227 to the nearest 100,000. | 300,000 | 5 | pass |
| G4 | paper: homework | g4-round-within-1000000 | q-5 | 5 Round 204 to the nearest 10 | 200 | 5 | pass |
| G4 | paper: homework | g4-round-within-1000000 | q-7 | 7 Round 22,752 to the nearest 10,000. | 20,000 | 5 | pass |
| G4 | paper: homework | g4-round-within-1000000 | q-8 | 8 Round 449 to the nearest 100. | 400 | 5 | pass |
| G4 | paper: homework | g4-short-division | q-2 | 2 Round 903 to the nearest 10 | 900 | 5 | pass |
| G4 | paper: homework | g4-short-division | q-8 | 8 Round 604 to the nearest 10 | 600 | 5 | pass |
| G4 | paper: homework | g4-short-division | q-2 | 2 Round 808 to the nearest 10 | 810 | 5 | pass |
| G4 | paper: homework | g4-two-way-tables | q-5 | 5 Round 506 to the nearest 10 | 510 | 5 | pass |
| G4 | paper: homework | g4-two-way-tables | q-6 | 6 Round 86,193 to the nearest 1,000 | 86,000 | 5 | pass |
| G4 | paper: homework | g4-two-way-tables | q-2 | 2 Round 407 to the nearest 10 | 410 | 5 | pass |
| G4 | paper: homework | g4-understand-negative-numbers | q-6 | 6 Round 342 to the nearest 100 | 300 | 5 | pass |
| G4 | paper: homework | g4-understand-negative-numbers | q-6 | 6 Round 107 to the nearest 10 | 110 | 5 | pass |
| G4 | paper: homework | g4-use-known-facts-to-add-and-subtract-decimals-within-1 | q-6 | 6 Round 509 to the nearest 10 | 510 | 5 | pass |
| G4 | paper: homework | g4-use-known-facts-to-add-and-subtract-decimals-within-1 | q-6 | 6 Round 109 to the nearest 10 | 110 | 5 | pass |
| G4 | paper: warm-up | g4-add-and-subtract-decimals-across-1 | q-5 | 5 Round 607 to the nearest 10 | 610 | 5 | pass |
| G4 | paper: warm-up | g4-add-and-subtract-decimals-across-1 | q-2 | 2 Round 509 to the nearest 10 | 510 | 5 | pass |
| G4 | paper: warm-up | g4-add-decimals-with-different-numbers-of-decimal-places | q-5 | 5 Round 607 to the nearest 10 | 610 | 5 | pass |
| G4 | paper: warm-up | g4-add-decimals-with-different-numbers-of-decimal-places | q-2 | 2 Round 509 to the nearest 10 | 510 | 5 | pass |
| G4 | paper: warm-up | g4-add-fractions-with-total-greater-than-1 | q-4 | 4 Round 507 to the nearest 10 | 510 | 5 | pass |
| G4 | paper: warm-up | g4-add-fractions-with-total-greater-than-1 | q-4 | 4 Round 369 to the nearest 100 | 400 | 5 | pass |
| G4 | paper: warm-up | g4-add-fractions-within-1 | q-6 | 6 Round 503 to the nearest 10 | 500 | 5 | pass |
| G4 | paper: warm-up | g4-add-to-a-mixed-number | q-2 | 2 Round 39,015 to the nearest 1,000 | 39,000 | 5 | pass |
| G4 | paper: warm-up | g4-add-to-a-mixed-number | q-2 | 2 Round 637 to the nearest 100 | 600 | 5 | pass |
| G4 | paper: warm-up | g4-add-two-mixed-numbers | q-4 | 4 Round 603 to the nearest 10 | 600 | 5 | pass |
| G4 | paper: warm-up | g4-add-two-mixed-numbers | q-3 | 3 Round 403 to the nearest 10 | 400 | 5 | pass |
| G4 | paper: warm-up | g4-angles-are-additive-find-an-unknown-angle-in-a-decomposed-angle | q-4 | 4 Round 521 to the nearest 100 | 500 | 5 | pass |
| G4 | paper: warm-up | g4-angles-are-additive-find-an-unknown-angle-in-a-decomposed-angle | q-3 | 3 Round 872 to the nearest 100 | 900 | 5 | pass |
| G4 | paper: warm-up | g4-area-of-compound-shapes | q-3 | 3 Round 107 to the nearest 10 | 110 | 5 | pass |
| G4 | paper: warm-up | g4-area-of-compound-shapes | q-3 | 3 Round 367 to the nearest 100 | 400 | 5 | pass |
| G4 | paper: warm-up | g4-area-of-rectangles | q-6 | 6 Round 808 to the nearest 10 | 810 | 5 | pass |
| G4 | paper: warm-up | g4-calculate-a-fraction-of-a-quantity | q-6 | 6 Round 102 to the nearest 10 | 100 | 5 | pass |
| G4 | paper: warm-up | g4-classify-angles | q-4 | 4 Round 36,303 to the nearest 1,000 | 36,000 | 5 | pass |
| G4 | paper: warm-up | g4-classify-angles | q-4 | 4 Round 144 to the nearest 100 | 100 | 5 | pass |
| G4 | paper: warm-up | g4-compare-and-order-negative-numbers | q-2 | 2 Round 904 to the nearest 10 | 900 | 5 | pass |
| G4 | paper: warm-up | g4-compare-and-order-negative-numbers | q-2 | 2 Round 716 to the nearest 100 | 700 | 5 | pass |
| G4 | paper: warm-up | g4-compare-and-order-numbers-to-1000000 | q-6 | 6 Round 280 to the nearest 100 | 300 | 5 | pass |
| G4 | paper: warm-up | g4-compare-calculations | q-4 | 4 Round 704 to the nearest 10 | 700 | 5 | pass |
| G4 | paper: warm-up | g4-compare-calculations | q-3 | 3 Round 104 to the nearest 10 | 100 | 5 | pass |
| G4 | paper: warm-up | g4-compare-volume | q-2 | 2 Round 683 to the nearest 100 | 700 | 5 | pass |
| G4 | paper: warm-up | g4-compare-volume | q-2 | 2 Round 537 to the nearest 100 | 500 | 5 | pass |
| G4 | paper: warm-up | g4-complements-to-1 | q-5 | 5 Round 607 to the nearest 10 | 610 | 5 | pass |
| G4 | paper: warm-up | g4-complements-to-1 | q-2 | 2 Round 509 to the nearest 10 | 510 | 5 | pass |
| G4 | paper: warm-up | g4-convert-improper-fractions-to-mixed-numbers | q-4 | 4 Round 909 to the nearest 10 | 910 | 5 | pass |
| G4 | paper: warm-up | g4-convert-improper-fractions-to-mixed-numbers | q-4 | 4 Round 609 to the nearest 10 | 610 | 5 | pass |
| G4 | paper: warm-up | g4-convert-mixed-numbers-to-improper-fractions | q-2 | 2 Round 506 to the nearest 10 | 510 | 5 | pass |
| G4 | paper: warm-up | g4-convert-mixed-numbers-to-improper-fractions | q-2 | 2 Round 151 to the nearest 100 | 200 | 5 | pass |
| G4 | paper: warm-up | g4-convert-units-of-length | q-6 | 6 Round 865 to the nearest 100 | 900 | 5 | pass |
| G4 | paper: warm-up | g4-convert-units-of-time | q-4 | 4 Round 63,033 to the nearest 1,000 | 63,000 | 5 | pass |
| G4 | paper: warm-up | g4-convert-units-of-time | q-3 | 3 Round 803 to the nearest 10 | 800 | 5 | pass |
| G4 | paper: warm-up | g4-count-through-zero-in-1s | q-2 | 2 Round 904 to the nearest 10 | 900 | 5 | pass |
| G4 | paper: warm-up | g4-count-through-zero-in-1s | q-2 | 2 Round 716 to the nearest 100 | 700 | 5 | pass |
| G4 | paper: warm-up | g4-count-through-zero-in-multiples | q-2 | 2 Round 904 to the nearest 10 | 900 | 5 | pass |
| G4 | paper: warm-up | g4-count-through-zero-in-multiples | q-2 | 2 Round 716 to the nearest 100 | 700 | 5 | pass |
| G4 | paper: warm-up | g4-cubic-centimetres | q-2 | 2 Round 683 to the nearest 100 | 700 | 5 | pass |
| G4 | paper: warm-up | g4-cubic-centimetres | q-2 | 2 Round 537 to the nearest 100 | 500 | 5 | pass |
| G4 | paper: warm-up | g4-customary-capacity-cups-pints-quarts-and-gallons | q-2 | 2 Round 897 to the nearest 100 | 900 | 5 | pass |
| G4 | paper: warm-up | g4-customary-capacity-cups-pints-quarts-and-gallons | q-2 | 2 Round 104 to the nearest 10 | 100 | 5 | pass |
| G4 | paper: warm-up | g4-divide-a-4-digit-number-by-a-1-digit-number | q-2 | 2 Round 606 to the nearest 10 | 610 | 5 | pass |
| G4 | paper: warm-up | g4-divide-a-4-digit-number-by-a-1-digit-number | q-8 | 8 Round 139,817 to the nearest 100,000. | 100,000 | 5 | pass |
| G4 | paper: warm-up | g4-divide-a-4-digit-number-by-a-1-digit-number | q-2 | 2 Round 906 to the nearest 10 | 910 | 5 | pass |
| G4 | paper: warm-up | g4-divide-a-4-digit-number-by-a-1-digit-number | q-6 | 6 Round 53,587 to the nearest 100. | 53,600 | 5 | pass |
| G4 | paper: warm-up | g4-divide-with-remainders | q-6 | 6 Round 47,074 to the nearest 1,000 | 47,000 | 5 | pass |
| G4 | paper: warm-up | g4-draw-line-graphs | q-2 | 2 Round 19,883 to the nearest 1,000 | 20,000 | 5 | pass |
| G4 | paper: warm-up | g4-draw-line-graphs | q-2 | 2 Round 909 to the nearest 10 | 910 | 5 | pass |
| G4 | paper: warm-up | g4-draw-lines-and-angles-accurately | q-2 | 2 Round 11,466 to the nearest 1,000 | 11,000 | 5 | pass |
| G4 | paper: warm-up | g4-draw-lines-and-angles-accurately | q-2 | 2 Round 808 to the nearest 10 | 810 | 5 | pass |
| G4 | paper: warm-up | g4-efficient-division | q-4 | 4 Round 351 to the nearest 100 | 400 | 5 | pass |
| G4 | paper: warm-up | g4-efficient-division | q-3 | 3 Round 248 to the nearest 100 | 200 | 5 | pass |
| G4 | paper: warm-up | g4-estimate-angles | q-3 | 3 Round 608 to the nearest 10 | 610 | 5 | pass |
| G4 | paper: warm-up | g4-estimate-capacity | q-6 | 6 Round 606 to the nearest 10 | 610 | 5 | pass |
| G4 | paper: warm-up | g4-estimate-volume | q-2 | 2 Round 683 to the nearest 100 | 700 | 5 | pass |
| G4 | paper: warm-up | g4-estimate-volume | q-2 | 2 Round 537 to the nearest 100 | 500 | 5 | pass |
| G4 | paper: warm-up | g4-extend-growing-shape-patterns | q-2 | 2 Round 683 to the nearest 100 | 700 | 5 | pass |
| G4 | paper: warm-up | g4-extend-growing-shape-patterns | q-2 | 2 Round 537 to the nearest 100 | 500 | 5 | pass |
| G4 | paper: warm-up | g4-factors | q-7 | 7 Round QR 3 and 20 dh to the nearest riyal. QR | QR 3 | 5 | pass |
| G4 | paper: warm-up | g4-find-emergent-features-e-g-units-digit-cycle | q-6 | 6 Round 29,169 to the nearest 1,000 | 29,000 | 5 | pass |
| G4 | paper: warm-up | g4-find-fractions-equivalent-to-a-unit-fraction | q-8 | 8 Round 311,151 to the nearest 10,000. | 310,000 | 5 | pass |
| G4 | paper: warm-up | g4-find-fractions-equivalent-to-a-unit-fraction | q-6 | 6 Round 34,671 to the nearest 100. | 34,700 | 5 | pass |
| G4 | paper: warm-up | g4-find-the-difference | q-2 | 2 Round 904 to the nearest 10 | 900 | 5 | pass |
| G4 | paper: warm-up | g4-find-the-difference | q-2 | 2 Round 716 to the nearest 100 | 700 | 5 | pass |
| G4 | paper: warm-up | g4-inverse-operations-addition-and-subtraction | q-10 | 10 Round 6,212 to the nearest 100. | 6,200 | 5 | pass |
| G4 | paper: warm-up | g4-inverse-operations-addition-and-subtraction | q-8 | 8 Round 6,212 to the nearest 100. | 6,200 | 5 | pass |
| G4 | paper: warm-up | g4-line-plots-with-fractions | q-2 | 2 Round 19,883 to the nearest 1,000 | 20,000 | 5 | pass |
| G4 | paper: warm-up | g4-line-plots-with-fractions | q-2 | 2 Round 909 to the nearest 10 | 910 | 5 | pass |
| G4 | paper: warm-up | g4-measure-angles-up-to-180 | q-6 | 6 Round 106 to the nearest 10 | 110 | 5 | pass |
| G4 | paper: warm-up | g4-mental-strategies | q-4 | 4 Round 50,120 to the nearest 1,000 | 50,000 | 5 | pass |
| G4 | paper: warm-up | g4-mental-strategies | q-7 | 7 Round 255,772 to the nearest 10,000. | 260,000 | 5 | pass |
| G4 | paper: warm-up | g4-mental-strategies | q-3 | 3 Round 503 to the nearest 100 | 500 | 5 | pass |
| G4 | paper: warm-up | g4-mental-strategies | q-5 | 5 Round 29,389 to the nearest 10,000. | 30,000 | 5 | pass |
| G4 | paper: warm-up | g4-multi-step-addition-and-subtraction-problems | q-6 | 6 Round 965 to the nearest 100 | 1,000 | 5 | pass |
| G4 | paper: warm-up | g4-multiples-of-10-100-and-1000 | q-4 | 4 Round 24,513 to the nearest 1,000 | 25,000 | 5 | pass |
| G4 | paper: warm-up | g4-multiples-of-10-100-and-1000 | q-4 | 4 Round 484 to the nearest 100 | 500 | 5 | pass |
| G4 | paper: warm-up | g4-multiplicative-comparison-times-as-many | q-2 | 2 Round 718 to the nearest 100 | 700 | 5 | pass |
| G4 | paper: warm-up | g4-multiplicative-comparison-times-as-many | q-2 | 2 Round 364 to the nearest 100 | 400 | 5 | pass |
| G4 | paper: warm-up | g4-multiplicative-comparison-word-problems-how-many-times-as-many-unknown-multiplier | q-6 | 6 Round 404 to the nearest 100 | 400 | 5 | pass |
| G4 | paper: warm-up | g4-multiply-a-2-digit-number-by-a-2-digit-number | q-6 | 6 Round 213 to the nearest 100 | 200 | 5 | pass |
| G4 | paper: warm-up | g4-multiply-a-3-digit-number-by-a-2-digit-number | q-2 | 2 Round 606 to the nearest 10 | 610 | 5 | pass |
| G4 | paper: warm-up | g4-multiply-a-3-digit-number-by-a-2-digit-number | q-2 | 2 Round 906 to the nearest 10 | 910 | 5 | pass |
| G4 | paper: warm-up | g4-multiply-a-4-digit-number-by-a-2-digit-number | q-2 | 2 Round 606 to the nearest 10 | 610 | 5 | pass |
| G4 | paper: warm-up | g4-multiply-a-4-digit-number-by-a-2-digit-number | q-8 | 8 Round 657,149 to the nearest 10,000. | 660,000 | 5 | pass |
| G4 | paper: warm-up | g4-multiply-a-4-digit-number-by-a-2-digit-number | q-2 | 2 Round 906 to the nearest 10 | 910 | 5 | pass |
| G4 | paper: warm-up | g4-multiply-a-4-digit-number-by-a-2-digit-number | q-6 | 6 Round 74,345 to the nearest 100. | 74,300 | 5 | pass |
| G4 | paper: warm-up | g4-multiply-a-mixed-number-by-an-integer | q-2 | 2 Round 838 to the nearest 100 | 800 | 5 | pass |
| G4 | paper: warm-up | g4-multiply-a-mixed-number-by-an-integer | q-2 | 2 Round 607 to the nearest 10 | 610 | 5 | pass |
| G4 | paper: warm-up | g4-multiply-a-non-unit-fraction-by-an-integer | q-4 | 4 Round 306 to the nearest 10 | 310 | 5 | pass |
| G4 | paper: warm-up | g4-multiply-a-non-unit-fraction-by-an-integer | q-4 | 4 Round 501 to the nearest 100 | 500 | 5 | pass |
| G4 | paper: warm-up | g4-multiply-a-unit-fraction-by-an-integer | q-6 | 6 Round 44,820 to the nearest 1,000 | 45,000 | 5 | pass |
| G4 | paper: warm-up | g4-multiply-and-divide-decimals-missing-values | q-2 | 2 Round 808 to the nearest 10 | 810 | 5 | pass |
| G4 | paper: warm-up | g4-multiply-and-divide-decimals-missing-values | q-2 | 2 Round 906 to the nearest 10 | 910 | 5 | pass |
| G4 | paper: warm-up | g4-multiply-by-10-100-and-1000 | q-6 | 6 Round 815 to the nearest 100 | 800 | 5 | pass |
| G4 | paper: warm-up | g4-numbers-to-10000 | q-6 | 6 Round 319 to the nearest 100 | 300 | 5 | pass |
| G4 | paper: warm-up | g4-numbers-to-100000 | q-4 | 4 Round 76,588 to the nearest 1,000 | 77,000 | 5 | pass |
| G4 | paper: warm-up | g4-numbers-to-100000 | q-4 | 4 Round 202 to the nearest 10 | 200 | 5 | pass |
| G4 | paper: warm-up | g4-numbers-to-1000000 | q-2 | 2 Round 76,032 to the nearest 1,000 | 76,000 | 5 | pass |
| G4 | paper: warm-up | g4-numbers-to-1000000 | q-2 | 2 Round 352 to the nearest 100 | 400 | 5 | pass |
| G4 | paper: warm-up | g4-perimeter-of-polygons | q-2 | 2 Round 823 to the nearest 100 | 800 | 5 | pass |
| G4 | paper: warm-up | g4-perimeter-of-polygons | q-2 | 2 Round 204 to the nearest 10 | 200 | 5 | pass |
| G4 | paper: warm-up | g4-perimeter-of-rectangles | q-3 | 3 Round 891 to the nearest 100 | 900 | 5 | pass |
| G4 | paper: warm-up | g4-perimeter-of-rectilinear-shapes | q-4 | 4 Round 651 to the nearest 100 | 700 | 5 | pass |
| G4 | paper: warm-up | g4-perimeter-of-rectilinear-shapes | q-4 | 4 Round 308 to the nearest 10 | 310 | 5 | pass |
| G4 | paper: warm-up | g4-place-value-10-times-and-one-tenth-of-a-digit-s-value | q-2 | 2 Round 49,695 to the nearest 1,000 | 50,000 | 5 | pass |
| G4 | paper: warm-up | g4-place-value-10-times-and-one-tenth-of-a-digit-s-value | q-7 | 7 Round 328,234 to the nearest 100,000. | 300,000 | 5 | pass |
| G4 | paper: warm-up | g4-place-value-10-times-and-one-tenth-of-a-digit-s-value | q-3 | 3 Round 706 to the nearest 10 | 710 | 5 | pass |
| G4 | paper: warm-up | g4-place-value-10-times-and-one-tenth-of-a-digit-s-value | q-5 | 5 Round 96,738 to the nearest 100. | 96,700 | 5 | pass |
| G4 | paper: warm-up | g4-powers-of-10 | q-4 | 4 Round 506 to the nearest 10 | 510 | 5 | pass |
| G4 | paper: warm-up | g4-powers-of-10 | q-3 | 3 Round 202 to the nearest 10 | 200 | 5 | pass |
| G4 | paper: warm-up | g4-prime-numbers | q-6 | 6 Round 37,673 to the nearest 1,000 | 38,000 | 5 | pass |
| G4 | paper: warm-up | g4-prime-numbers | q-8 | 8 Round 926,166 to the nearest 100,000. | 900,000 | 5 | pass |
| G4 | paper: warm-up | g4-prime-numbers | q-6 | 6 Round 56,213 to the nearest 10,000. | 60,000 | 5 | pass |
| G4 | paper: warm-up | g4-read-and-interpret-line-graphs | q-2 | 2 Round 19,883 to the nearest 1,000 | 20,000 | 5 | pass |
| G4 | paper: warm-up | g4-read-and-interpret-line-graphs | q-2 | 2 Round 909 to the nearest 10 | 910 | 5 | pass |
| G4 | paper: warm-up | g4-read-and-interpret-timetables | q-6 | 6 Round 80,762 to the nearest 1,000 | 81,000 | 5 | pass |
| G4 | paper: warm-up | g4-read-and-write-numbers-to-1000000 | q-6 | 6 Round 7,035 to the nearest 1,000 | 7,000 | 5 | pass |
| G4 | paper: warm-up | g4-recognise-equivalent-fractions | q-6 | 6 Round 481 to the nearest 100 | 500 | 5 | pass |
| G4 | paper: warm-up | g4-round-to-check-answers | q-10 | 10 Round 3,845 to the nearest 1,000. | 4,000 | 5 | pass |
| G4 | paper: warm-up | g4-round-to-check-answers | q-8 | 8 Round 3,845 to the nearest 1,000. | 4,000 | 5 | pass |
| G4 | paper: warm-up | g4-round-to-the-nearest-10-100-or-1000 | q-10 | 10 Round 728 to the nearest 10. | 730 | 5 | pass |
| G4 | paper: warm-up | g4-round-to-the-nearest-10-100-or-1000 | q-4 | 4 Round 708 to the nearest 10 | 710 | 5 | pass |
| G4 | paper: warm-up | g4-round-to-the-nearest-10-100-or-1000 | q-3 | 3 Round 806 to the nearest 10 | 810 | 5 | pass |
| G4 | paper: warm-up | g4-round-to-the-nearest-10-100-or-1000 | q-8 | 8 Round 728 to the nearest 10. | 730 | 5 | pass |
| G4 | paper: warm-up | g4-round-to-the-nearest-whole-number | q-10 | 10 Round 36 to the nearest 10. | 40 | 5 | pass |
| G4 | paper: warm-up | g4-round-to-the-nearest-whole-number | q-8 | 8 Round 36 to the nearest 10. | 40 | 5 | pass |
| G4 | paper: warm-up | g4-round-within-100000 | q-10 | 10 Round 470 to the nearest 100. | 500 | 5 | pass |
| G4 | paper: warm-up | g4-round-within-100000 | q-2 | 2 Round 208 to the nearest 10 | 210 | 5 | pass |
| G4 | paper: warm-up | g4-round-within-100000 | q-7 | 7 Round 6,523 to the nearest 100. | 6,500 | 5 | pass |
| G4 | paper: warm-up | g4-round-within-100000 | q-2 | 2 Round 466 to the nearest 100 | 500 | 5 | pass |
| G4 | paper: warm-up | g4-round-within-100000 | q-5 | 5 Round 841 to the nearest 10. | 840 | 5 | pass |
| G4 | paper: warm-up | g4-round-within-100000 | q-8 | 8 Round 470 to the nearest 100. | 500 | 5 | pass |
| G4 | paper: warm-up | g4-round-within-1000000 | q-10 | 10 Round 23,000 to the nearest 10,000. | 20,000 | 5 | pass |
| G4 | paper: warm-up | g4-round-within-1000000 | q-6 | 6 Round 561 to the nearest 100 | 600 | 5 | pass |
| G4 | paper: warm-up | g4-round-within-1000000 | q-7 | 7 Round 6,854 to the nearest 10. | 6,850 | 5 | pass |
| G4 | paper: warm-up | g4-round-within-1000000 | q-5 | 5 Round 982 to the nearest 100. | 1,000 | 5 | pass |
| G4 | paper: warm-up | g4-round-within-1000000 | q-8 | 8 Round 23,000 to the nearest 10,000. | 20,000 | 5 | pass |
| G4 | paper: warm-up | g4-short-division | q-4 | 4 Round 601 to the nearest 10 | 600 | 5 | pass |
| G4 | paper: warm-up | g4-short-division | q-8 | 8 Round 487,556 to the nearest 1,000. | 488,000 | 5 | pass |
| G4 | paper: warm-up | g4-short-division | q-4 | 4 Round 804 to the nearest 10 | 800 | 5 | pass |
| G4 | paper: warm-up | g4-short-division | q-6 | 6 Round 21,876 to the nearest 1,000. | 22,000 | 5 | pass |
| G4 | paper: warm-up | g4-subtract-fractions | q-7 | 7 Round QR 8 and 70 dh to the nearest riyal. QR | QR 9 | 5 | pass |
| G4 | paper: warm-up | g4-two-way-tables | q-4 | 4 Round 601 to the nearest 10 | 600 | 5 | pass |
| G4 | paper: warm-up | g4-two-way-tables | q-4 | 4 Round 607 to the nearest 10 | 610 | 5 | pass |
| G4 | paper: warm-up | g4-understand-and-use-degrees | q-9 | 9 Round QR 1 and 5 dh to the nearest riyal. QR | QR 1 | 5 | pass |
| G4 | paper: warm-up | g4-understand-negative-numbers | q-2 | 2 Round 904 to the nearest 10 | 900 | 5 | pass |
| G4 | paper: warm-up | g4-understand-negative-numbers | q-2 | 2 Round 716 to the nearest 100 | 700 | 5 | pass |
| G4 | paper: warm-up | g4-use-known-facts-to-add-and-subtract-decimals-within-1 | q-2 | 2 Round 607 to the nearest 10 | 610 | 5 | pass |
| G4 | paper: warm-up | g4-use-known-facts-to-add-and-subtract-decimals-within-1 | q-2 | 2 Round 509 to the nearest 10 | 510 | 5 | pass |
| G4 | slides: Check | g4-inverse-operations-addition-and-subtraction | pre-0 | Round 6,212 to the nearest 100. □ | 6,200 | 5 | pass |
| G4 | slides: Check | g4-round-to-1-decimal-place | pre-2 | Round 4.7 to the nearest whole number. □ | 5 | 5 | pass |
| G4 | slides: Check | g4-round-to-check-answers | pre-0 | Round 3,845 to the nearest 1,000. □ | 4,000 | 5 | pass |
| G4 | slides: Check | g4-round-to-check-answers | pre-1 | Round 3,845 to the nearest 100. □ | 3,800 | 5 | pass |
| G4 | slides: Check | g4-round-to-the-nearest-10-100-or-1000 | pre-0 | Round 728 to the nearest 10. □ | 730 | 5 | pass |
| G4 | slides: Check | g4-round-to-the-nearest-whole-number | pre-0 | Round 36 to the nearest 10. □ | 40 | 5 | pass |
| G4 | slides: Check | g4-round-within-100000 | pre-0 | Round 470 to the nearest 100. □ | 500 | 5 | pass |
| G4 | slides: Check | g4-round-within-1000000 | pre-0 | Round 23,000 to the nearest 10,000. □ | 20,000 | 5 | pass |
| G4 | slides: Exit | g4-round-to-1-decimal-place | exit-0 | Round 6.51 to the nearest tenth. 6.51: □ | 6.5 | 5 | pass |
| G4 | slides: Exit | g4-round-to-1-decimal-place | exit-1 | Round 8.45 to 1 decimal place. 8.45: □ | 8.5 | 5 | pass |
| G4 | slides: Exit | g4-round-to-the-nearest-10-100-or-1000 | exit-0 | Round 4,368. to the nearest 10: □ to the nearest 100: □ to the nearest | 4,370 · 4,400 · 4,000 | 11 | pass |
| G4 | slides: Exit | g4-round-to-the-nearest-10-100-or-1000 | exit-1 | Round 8,500 to the nearest 1,000. Circle the answer. a) 8,000 b) 8,500 | 9,000 | 5 | pass |
| G4 | slides: Exit | g4-round-to-the-nearest-whole-number | exit-0 | Round to the nearest whole number. 6.4: □ 6.85: □ | 6 · 7 | 8 | pass |
| G4 | slides: Exit | g4-round-within-100000 | exit-0 | Round 46,830 to the nearest 10,000. It is closer to □ . It rounds to □ | 50,000 | 5 | pass |
| G4 | slides: Exit | g4-round-within-100000 | exit-1 | Round 38,472. nearest 100: □ nearest 1,000: □ | 38,500 · 38,000 | 8 | pass |
| G4 | slides: Exit | g4-round-within-1000000 | exit-0 | Round 362,815 to the nearest hundred thousand and ten thousand. Neares | 400,000 · 360,000 | 8 | pass |
| G4 | slides: Exit | g4-round-within-1000000 | exit-1 | Round 765,210 to the nearest 1,000. 765,210 rounds to □ . | 765,000 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-1-decimal-place | ido-0 | Round 3.72 to 1 decimal place. □ | 3.7 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-1-decimal-place | ido-1 | Round 3.48 to 1 decimal place. □ | 3.5 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-1-decimal-place | ido-2 | Round 6.95 to 1 decimal place. □ | 7.0 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-1-decimal-place | wedo-0 | Round 5.63 to 1 decimal place. □ | 5.6 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-1-decimal-place | wedo-1 | Round 3.75 to 1 decimal place. □ | 3.8 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-1-decimal-place | wedo-3 | Round 10.65 to 1 decimal place. Circle it. a) 10.6 b) 10.7 c) 11 | 10.7 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-1-decimal-place | youdo-0 | Round 2.31 to 1 decimal place. □ | 2.3 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-1-decimal-place | youdo-1 | Round 8.57 to 1 decimal place. □ | 8.6 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-1-decimal-place | youdo-2 | Round to 1 decimal place. 4.26: □ 7.92: □ | 4.3 · 7.9 | 8 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-1-decimal-place | youdo-4 | Round 3,086.157 to the nearest tenth. □ | 3086.2 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-1-decimal-place | youdo-5 | A bottle holds 1.68 L. Round it to 1 decimal place. □ L | 1.7 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-the-nearest-10-100-or-1000 | ido-0 | Round 62 to the nearest 10. Then to the nearest 100. to the nearest 10 | 60 · 100 | 8 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-the-nearest-10-100-or-1000 | ido-1 | Round 2,755 to the nearest 10, 100 and 1,000. to the nearest 10: □ to  | 2,760 · 2,800 · 3,000 | 11 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-the-nearest-10-100-or-1000 | ido-2 | Round 3,500 to the nearest 1,000. It is exactly halfway. □ | 4,000 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-the-nearest-10-100-or-1000 | wedo-1 | Round 6,143 to the nearest 100. □ | 6,100 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-the-nearest-10-100-or-1000 | wedo-4 | Round 547,639. to the nearest 10: □ to the nearest 100: □ to the neare | 547,640 · 547,600 · 548,000 | 11 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-the-nearest-10-100-or-1000 | youdo-0 | Round 74 to the nearest 10. □ | 70 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-the-nearest-10-100-or-1000 | youdo-1 | Round 1,552 to the nearest 100. □ | 1,600 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-the-nearest-10-100-or-1000 | youdo-2 | Round 4,630 to the nearest 1,000. □ | 5,000 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-the-nearest-10-100-or-1000 | youdo-3 | Round 9,867. to the nearest 10: □ to the nearest 100: □ to the nearest | 9,870 · 9,900 · 10,000 | 11 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-the-nearest-10-100-or-1000 | youdo-5 | Round 21,075 to the nearest 1,000. Circle the answer. a) 20,000 b) 21, | 21,000 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-the-nearest-10-100-or-1000 | youdo-6 | 36,482 people come to a match. Round the number of people to the neare | 36,000 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-the-nearest-whole-number | ido-0 | Round 12.3 to the nearest whole number. □ | 12 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-the-nearest-whole-number | ido-1 | Round 7.9 to the nearest whole number. □ | 8 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-the-nearest-whole-number | ido-2 | Round 8.5 to the nearest whole number. □ | 9 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-the-nearest-whole-number | wedo-0 | Round 4.6 to the nearest whole number. □ | 5 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-the-nearest-whole-number | wedo-1 | Round 6.97 to the nearest whole number. □ | 7 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-the-nearest-whole-number | wedo-3 | Round 3.28 to the nearest whole number. Circle it. a) 3 b) 4 c) 3.3 | 3 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-the-nearest-whole-number | youdo-0 | Round 2.4 to the nearest whole number. □ | 2 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-the-nearest-whole-number | youdo-1 | Round 15.8 to the nearest whole number. □ | 16 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-the-nearest-whole-number | youdo-2 | Round to the nearest whole number. 3.6: □ 10.2: □ | 4 · 10 | 8 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-the-nearest-whole-number | youdo-4 | Round 3,086.157 to the nearest whole number. □ | 3,086 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-to-the-nearest-whole-number | youdo-5 | A book costs QR 12.75. Round it to the nearest riyal. QR □ | QR 13 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-within-100000 | ido-0 | Round 84,000 to the nearest 10,000. It is closer to □ . It rounds to □ | 80,000 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-within-100000 | wedo-0 | Round 67,300 to the nearest 10,000. Between 60,000 and 70,000. Halfway | 70,000 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-within-100000 | wedo-1 | Use the number line. Round to the nearest 10,000. 22,000 rounds to □ . | 20,000 · 30,000 · 30,000 | 11 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-within-100000 | youdo-0 | Round 32,442 to the nearest 10,000. It is closer to □ . It rounds to □ | 30,000 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-within-100000 | youdo-1 | Round 7,906 to the nearest 10,000. It is closer to □ . It rounds to □  | 10,000 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-within-100000 | youdo-2 | Round 56,210 to the nearest 10,000. It is closer to □ . It rounds to □ | 60,000 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-within-100000 | youdo-3 | Round 78,675 to the nearest 10,000. 78,675 rounds to □ . | 80,000 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-within-1000000 | ido-0 | Round 370,000 to the nearest 100,000. 370,000 rounds to □ . | 400,000 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-within-1000000 | ido-1 | Round 350,931 to the nearest 100,000. Look at the ten thousands digit. | 400,000 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-within-1000000 | wedo-0 | Round 620,000 to the nearest 100,000. Between 600,000 and 700,000. Hal | 600,000 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-within-1000000 | wedo-1 | Round 704,872 to the nearest 100,000. 704,872 rounds to □ . | 700,000 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-within-1000000 | wedo-2 | Round 547,639. Nearest hundred: □ Nearest thousand: □ Nearest ten thou | 547,600 · 548,000 · 550,000 · 500,000 | 14 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-within-1000000 | wedo-3 | Round 82,519 to the nearest 1,000. Circle the answer. a) 82,000 b) 83, | 83,000 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-within-1000000 | youdo-0 | Round 230,000 to the nearest 100,000. 230,000 rounds to □ . | 200,000 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-within-1000000 | youdo-1 | Round 480,000 to the nearest 100,000. 480,000 rounds to □ . | 500,000 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-within-1000000 | youdo-2 | Round 815,000 to the nearest 100,000. 815,000 rounds to □ . | 800,000 | 5 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-within-1000000 | youdo-3 | Round to the nearest 10,000. 64,500 → □ 185,000 → □ | 60,000 · 190,000 | 8 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-within-1000000 | youdo-4 | Round to the nearest 100,000. 612,000 → □ 450,000 → □ | 600,000 · 500,000 | 8 | pass |
| G4 | slides: I Do / We Do / You Do | g4-round-within-1000000 | youdo-5 | Round 432,442. Nearest hundred: □ Nearest thousand: □ Nearest ten thou | 432,400 · 432,000 · 430,000 · 400,000 | 14 | pass |
| G4 | slides: warm-up | g4-10-100-1000-10000-100000-more-or-less | warm-3 | Round 46 to the nearest 10. □ | 50 | 5 | pass |
| G4 | slides: warm-up | g4-add-and-subtract-decimals-across-1 | warm-2 | Round 4.7 to the nearest whole number. □ | 5 | 5 | pass |
| G4 | slides: warm-up | g4-add-decimals-with-different-numbers-of-decimal-places | warm-2 | Round 12.5 to the nearest whole number. □ | 13 | 5 | pass |
| G4 | slides: warm-up | g4-add-decimals-with-the-same-number-of-decimal-places | warm-2 | Round 367 to the nearest 10. □ | 370 | 5 | pass |
| G4 | slides: warm-up | g4-add-fractions-with-total-greater-than-1 | warm-1 | Round 4,682 to the nearest 100. □ | 4,700 | 5 | pass |
| G4 | slides: warm-up | g4-add-whole-numbers-with-more-than-four-digits | warm-2 | Round 46,382 to the nearest 1,000. □ | 46,000 | 5 | pass |
| G4 | slides: warm-up | g4-calculate-a-fraction-of-a-quantity | warm-1 | Round 482 to the nearest 100. □ | 500 | 5 | pass |
| G4 | slides: warm-up | g4-classify-angles | warm-1 | Round 682 to the nearest hundred. □ | 700 | 5 | pass |
| G4 | slides: warm-up | g4-common-multiples | warm-1 | Round 638 to the nearest 10. □ | 640 | 5 | pass |
| G4 | slides: warm-up | g4-compare-calculations | warm-2 | Round 4,372 to the nearest hundred. □ | 4,400 | 5 | pass |
| G4 | slides: warm-up | g4-compare-fractions-less-than-1 | warm-3 | Round 7,481 to the nearest 100. □ | 7,500 | 5 | pass |
| G4 | slides: warm-up | g4-convert-units-of-time | warm-1 | Round 647 to the nearest ten. □ | 650 | 5 | pass |
| G4 | slides: warm-up | g4-count-through-zero-in-multiples | warm-2 | Round 347 to the nearest 10. □ | 350 | 5 | pass |
| G4 | slides: warm-up | g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds | warm-2 | Round 7,451 to the nearest hundred. □ | 7,500 | 5 | pass |
| G4 | slides: warm-up | g4-divide-a-4-digit-number-by-a-1-digit-number | warm-2 | Round 462 to the nearest 100. □ | 500 | 5 | pass |
| G4 | slides: warm-up | g4-divide-by-10-100-and-1000 | warm-1 | Round 46 to the nearest 10. □ | 50 | 5 | pass |
| G4 | slides: warm-up | g4-divide-with-remainders | warm-2 | Round 785 to the nearest 100. □ | 800 | 5 | pass |
| G4 | slides: warm-up | g4-draw-line-graphs | warm-3 | Round 734 to the nearest 10. □ | 730 | 5 | pass |
| G4 | slides: warm-up | g4-efficient-strategies-for-adding-and-subtracting-decimals | warm-2 | Round 682 to the nearest 10. □ | 680 | 5 | pass |
| G4 | slides: warm-up | g4-estimate-angles | warm-2 | Round 682 to the nearest 100. □ | 700 | 5 | pass |
| G4 | slides: warm-up | g4-estimate-area | warm-2 | Round 347 to the nearest 10. □ | 350 | 5 | pass |
| G4 | slides: warm-up | g4-estimate-volume | warm-2 | Round 463 to the nearest 10. □ | 460 | 5 | pass |
| G4 | slides: warm-up | g4-find-emergent-features-e-g-units-digit-cycle | warm-2 | Round 3,749 to the nearest 10. □ | 3,750 | 5 | pass |
| G4 | slides: warm-up | g4-find-the-difference | warm-2 | Round 486 to the nearest 10. □ | 490 | 5 | pass |
| G4 | slides: warm-up | g4-follow-a-given-rule-to-extend-a-number-pattern | warm-2 | Round 4,682 to the nearest 1,000. □ | 5,000 | 5 | pass |
| G4 | slides: warm-up | g4-lengths-and-angles-in-shapes | warm-3 | 4,682 to the nearest 100? □ | 4,700 | 5 | pass |
| G4 | slides: warm-up | g4-measurement-word-problems-distance-time-mass-money-and-capacity | warm-1 | Round 467 to the nearest 10. □ | 470 | 5 | pass |
| G4 | slides: warm-up | g4-multiples-of-10-100-and-1000 | warm-2 | Round 6,482 to the nearest 100. □ | 6,500 | 5 | pass |
| G4 | slides: warm-up | g4-multiples | warm-0 | Round 372 to the nearest 100. □ | 400 | 5 | pass |
| G4 | slides: warm-up | g4-multiplicative-comparison-word-problems-how-many-times-as-many-unknown-multiplier | warm-1 | Round 362 to the nearest 10. □ | 360 | 5 | pass |
| G4 | slides: warm-up | g4-multiply-a-2-digit-number-by-a-2-digit-number-area-model | warm-2 | Round 4,368 to the nearest 100. □ | 4,400 | 5 | pass |
| G4 | slides: warm-up | g4-multiply-a-2-digit-number-by-a-2-digit-number | warm-2 | Round 6,749 to the nearest 10. □ | 6,750 | 5 | pass |
| G4 | slides: warm-up | g4-multiply-a-4-digit-number-by-a-2-digit-number | warm-2 | Round 47,382 to the nearest 1,000. □ | 47,000 | 5 | pass |
| G4 | slides: warm-up | g4-multiply-a-mixed-number-by-an-integer | warm-3 | Round 34,567 to the nearest 1,000. □ | 35,000 | 5 | pass |
| G4 | slides: warm-up | g4-multiply-a-non-unit-fraction-by-an-integer | warm-1 | Round 4,628 to the nearest hundred. □ | 4,600 | 5 | pass |
| G4 | slides: warm-up | g4-multiply-a-unit-fraction-by-an-integer | warm-3 | Round 3,684 to the nearest hundred. □ | 3,700 | 5 | pass |
| G4 | slides: warm-up | g4-multiply-by-10-100-and-1000 | warm-2 | Round 4,562 to the nearest 1,000. □ | 5,000 | 5 | pass |
| G4 | slides: warm-up | g4-perimeter-of-rectilinear-shapes | warm-1 | Round 6,250 to the nearest 1,000. □ | 6,000 | 5 | pass |
| G4 | slides: warm-up | g4-place-value-10-times-and-one-tenth-of-a-digit-s-value | warm-1 | Round 46,382 to the nearest 1,000. □ | 46,000 | 5 | pass |
| G4 | slides: warm-up | g4-problem-solving-with-coordinates | warm-1 | Round 4,862 to the nearest hundred. | 4,900 | 5 | pass |
| G4 | slides: warm-up | g4-read-and-plot-coordinates | warm-3 | Round 567 to the nearest 100. □ | 600 | 5 | pass |
| G4 | slides: warm-up | g4-recognise-equivalent-fractions | warm-2 | Round 6,750 to the nearest 1,000. □ | 7,000 | 5 | pass |
| G4 | slides: warm-up | g4-reflection-in-horizontal-and-vertical-lines | warm-3 | Round 6,482 to the nearest 1,000. □ | 6,000 | 5 | pass |
| G4 | slides: warm-up | g4-regular-and-irregular-polygons | warm-3 | Round 4,672 to the nearest 100. □ | 4,700 | 5 | pass |
| G4 | slides: warm-up | g4-round-to-1-decimal-place | warm-1 | Round 8.3 to the nearest whole number. □ | 8 | 5 | pass |
| G4 | slides: warm-up | g4-round-to-the-nearest-whole-number | warm-3 | Round 6,481 to the nearest 100. □ | 6,500 | 5 | pass |
| G4 | slides: warm-up | g4-solve-problems-with-multiplication-and-division | warm-2 | Round 3,482 to the nearest 100. □ | 3,500 | 5 | pass |
| G4 | slides: warm-up | g4-square-numbers | warm-3 | Round 4,637 to the nearest 100. □ | 4,600 | 5 | pass |
| G4 | slides: warm-up | g4-subtract-decimals-with-different-numbers-of-decimal-places | warm-2 | Round 367 to the nearest 10. □ | 370 | 5 | pass |
| G4 | slides: warm-up | g4-subtract-decimals-with-the-same-number-of-decimal-places | warm-2 | Round 3.47 to the nearest whole number. □ | 3 | 5 | pass |
| G4 | slides: warm-up | g4-subtract-fractions | warm-1 | Round 2,486 to the nearest 10. □ | 2,490 | 5 | pass |
| G4 | slides: warm-up | g4-subtract-from-a-mixed-number-breaking-the-whole | warm-3 | Round 6,482 to the nearest 1,000. □ | 6,000 | 5 | pass |
| G4 | slides: warm-up | g4-subtract-whole-numbers-with-more-than-four-digits | warm-2 | Round 67,450 to the nearest 10,000. □ | 70,000 | 5 | pass |
| G4 | slides: warm-up | g4-thousandths-as-fractions | warm-1 | Round 46,382 to the nearest 1,000. □ | 46,000 | 5 | pass |
| G4 | slides: warm-up | g4-understand-negative-numbers | warm-1 | Round 6.47 to the nearest whole number. □ | 6 | 5 | pass |
| G4 | slides: warm-up | g4-use-fractions-as-operators | warm-1 | Round 3,482 to the nearest 100. □ | 3,500 | 5 | pass |
| G4 | slides: warm-up | g4-use-known-facts-to-add-and-subtract-decimals-within-1 | warm-1 | Round 346 to the nearest 10. □ | 350 | 5 | pass |
| G5 | assessment (key) | g5-decimals | q-3 | Round 5.63 to the nearest tenth. □ | 5.6 | 5 | pass |
| G5 | assessment (key) | g5-decimals | q-3 | Round 3.3 to the nearest whole number. □ | 3 | 5 | pass |
| G5 | assessment (key) | g5-decimals | q-3 | Round 5.63 to the nearest tenth. □ | 5.6 | 5 | pass |
| G5 | assessment (key) | g5-decimals | q-3 | Round 3.3 to the nearest whole number. □ | 3 | 5 | pass |
| G5 | assessment (key) | g5-place-value | q-7 | Round 373,815 to the nearest 10,000. □ | 370,000 | 5 | pass |
| G5 | assessment (key) | g5-place-value | q-7 | Round 263,815 to the nearest 10,000. □ | 260,000 | 5 | pass |
| G5 | assessment (key) | g5-place-value | q-7 | Round 373,815 to the nearest 10,000. □ | 370,000 | 5 | pass |
| G5 | assessment (key) | g5-place-value | q-7 | Round 263,815 to the nearest 10,000. □ | 260,000 | 5 | pass |
| G5 | assessment (key) | g5-place-value | q-7 | Round 373,815 to the nearest 10,000. □ | 370,000 | 5 | pass |
| G5 | assessment (key) | g5-place-value | q-7 | Round 263,815 to the nearest 10,000. □ | 260,000 | 5 | pass |
| G5 | assessment (key) | rung-fractions-decimals-percentages-g5 | q-2 | Round 6.63 to the nearest tenth. □ | 6.6 | 5 | pass |
| G5 | assessment (key) | rung-fractions-decimals-percentages-g5 | q-2 | Round 8.63 to the nearest tenth. □ | 8.6 | 5 | pass |
| G5 | paper: exit | g5-round-any-integer | q-1 | Round 34,148 to the nearest 1,000. | 34,000 | 5 | pass |
| G5 | paper: exit | g5-round-decimals | q-1 | Round 73 to the nearest 10. | 70 | 5 | pass |
| G5 | paper: exit | g5-round-decimals | q-2 | Round 22.745 to the nearest hundredth. 22.745 rounds to □ | 22.75 | 5 | pass |
| G5 | paper: homework | g5-1-step-function-machines | q-6 | 6 Round 62,559 to the nearest 1,000 | 63,000 | 5 | pass |
| G5 | paper: homework | g5-1-step-function-machines | q-6 | 6 Round 306 to the nearest 10 | 310 | 5 | pass |
| G5 | paper: homework | g5-add-and-subtract-any-two-fractions | q-2 | 2 Round 11,293 to the nearest 1,000 | 11,000 | 5 | pass |
| G5 | paper: homework | g5-add-and-subtract-any-two-fractions | q-4 | 4 Round 601 to the nearest 10 | 600 | 5 | pass |
| G5 | paper: homework | g5-add-and-subtract-decimals | q-3 | 3 Round 87,760 to the nearest 1,000 | 88,000 | 5 | pass |
| G5 | paper: homework | g5-add-and-subtract-decimals | q-4 | 4 Round 709 to the nearest 10 | 710 | 5 | pass |
| G5 | paper: homework | g5-add-mixed-numbers | q-2 | 2 Round 69,262 to the nearest 1,000 | 69,000 | 5 | pass |
| G5 | paper: homework | g5-add-mixed-numbers | q-8 | 8 Round 85,914 to the nearest 1,000 | 86,000 | 5 | pass |
| G5 | paper: homework | g5-add-mixed-numbers | q-3 | 3 Round 841 to the nearest 100 | 800 | 5 | pass |
| G5 | paper: homework | g5-add-or-multiply | q-1 | 1 Round 66,380 to the nearest 1,000 | 66,000 | 5 | pass |
| G5 | paper: homework | g5-add-or-multiply | q-3 | 3 Round 41,702 to the nearest 1,000 | 42,000 | 5 | pass |
| G5 | paper: homework | g5-add-or-multiply | q-3 | 3 Round 502 to the nearest 10 | 500 | 5 | pass |
| G5 | paper: homework | g5-circles | q-11 | 11 Round QR 5 and 30 dh to the nearest riyal. QR | QR 5 | 5 | pass |
| G5 | paper: homework | g5-classify-two-dimensional-figures-in-a-hierarchy | q-2 | 2 Round 28,197 to the nearest 1,000 | 28,000 | 5 | pass |
| G5 | paper: homework | g5-classify-two-dimensional-figures-in-a-hierarchy | q-4 | 4 Round 812 to the nearest 100 | 800 | 5 | pass |
| G5 | paper: homework | g5-common-factors | q-6 | 6 Round 703.4 to the nearest whole number | 703 | 5 | pass |
| G5 | paper: homework | g5-common-factors | q-6 | 6 Round 808 to the nearest 10 | 810 | 5 | pass |
| G5 | paper: homework | g5-common-multiples | q-6 | 6 Round 703.4 to the nearest whole number | 703 | 5 | pass |
| G5 | paper: homework | g5-common-multiples | q-6 | 6 Round 808 to the nearest 10 | 810 | 5 | pass |
| G5 | paper: homework | g5-convert-customary-units-of-length-inches-feet-yards-miles | q-6 | 6 Round 691.3 to the nearest whole number | 691 | 5 | pass |
| G5 | paper: homework | g5-convert-customary-units-of-length-inches-feet-yards-miles | q-6 | 6 Round 106 to the nearest 10 | 110 | 5 | pass |
| G5 | paper: homework | g5-decimal-and-fraction-equivalents | q-2 | 2 Round 239,491 to the nearest 10,000 | 240,000 | 5 | pass |
| G5 | paper: homework | g5-decimal-and-fraction-equivalents | q-4 | 4 Round 875 to the nearest 100 | 900 | 5 | pass |
| G5 | paper: homework | g5-divide-a-fraction-by-an-integer | q-1 | 1 Round 31,222 to the nearest 1,000 | 31,000 | 5 | pass |
| G5 | paper: homework | g5-divide-a-fraction-by-an-integer | q-8 | 8 Round 461.2 to the nearest whole number | 461 | 5 | pass |
| G5 | paper: homework | g5-divide-a-fraction-by-an-integer | q-3 | 3 Round 201 to the nearest 100 | 200 | 5 | pass |
| G5 | paper: homework | g5-divide-any-fraction-by-an-integer | q-6 | 6 Round 353.6 to the nearest whole number | 354 | 5 | pass |
| G5 | paper: homework | g5-divide-any-fraction-by-an-integer | q-6 | 6 Round 545 to the nearest 100 | 500 | 5 | pass |
| G5 | paper: homework | g5-divide-by-10-100-and-1000 | q-6 | 6 Round 851.8 to the nearest whole number | 852 | 5 | pass |
| G5 | paper: homework | g5-divide-by-10-100-and-1000 | q-6 | 6 Round 206 to the nearest 10 | 210 | 5 | pass |
| G5 | paper: homework | g5-draw-pie-charts | q-6 | 6 Round 56,697 to the nearest 1,000 | 57,000 | 5 | pass |
| G5 | paper: homework | g5-draw-pie-charts | q-6 | 6 Round 376 to the nearest 100 | 400 | 5 | pass |
| G5 | paper: homework | g5-dual-bar-charts | q-3 | 3 Round 73,591 to the nearest 1,000 | 74,000 | 5 | pass |
| G5 | paper: homework | g5-dual-bar-charts | q-4 | 4 Round 208 to the nearest 10 | 210 | 5 | pass |
| G5 | paper: homework | g5-equivalent-fractions-decimals-and-percentages | q-6 | 6 Round 46,111 to the nearest 1,000 | 46,000 | 5 | pass |
| G5 | paper: homework | g5-equivalent-fractions-decimals-and-percentages | q-6 | 6 Round 464 to the nearest 100 | 500 | 5 | pass |
| G5 | paper: homework | g5-find-the-area-of-a-rectangle-with-fractional-side-lengths | q-4 | 4 Round 2,858 to the nearest 1,000 | 3,000 | 5 | pass |
| G5 | paper: homework | g5-find-the-area-of-a-rectangle-with-fractional-side-lengths | q-4 | 4 Round 802 to the nearest 10 | 800 | 5 | pass |
| G5 | paper: homework | g5-fraction-line-plots | q-6 | 6 Round 56,697 to the nearest 1,000 | 57,000 | 5 | pass |
| G5 | paper: homework | g5-fraction-line-plots | q-6 | 6 Round 376 to the nearest 100 | 400 | 5 | pass |
| G5 | paper: homework | g5-fractions-as-division | q-1 | 1 Round 51,896 to the nearest 1,000 | 52,000 | 5 | pass |
| G5 | paper: homework | g5-fractions-as-division | q-3 | 3 Round 74,061 to the nearest 1,000 | 74,000 | 5 | pass |
| G5 | paper: homework | g5-fractions-as-division | q-3 | 3 Round 190 to the nearest 100 | 200 | 5 | pass |
| G5 | paper: homework | g5-fractions-to-percentages | q-6 | 6 Round 46,111 to the nearest 1,000 | 46,000 | 5 | pass |
| G5 | paper: homework | g5-fractions-to-percentages | q-6 | 6 Round 464 to the nearest 100 | 500 | 5 | pass |
| G5 | paper: homework | g5-generate-two-sequences-using-two-different-rules | q-14 | 14 Round 22,256 to the nearest 10,000. | 20,000 | 5 | pass |
| G5 | paper: homework | g5-imperial-measures | q-2 | 2 Round 86,929 to the nearest 1,000 | 87,000 | 5 | pass |
| G5 | paper: homework | g5-imperial-measures | q-8 | 8 Round 898,899 to the nearest 10,000 | 900,000 | 5 | pass |
| G5 | paper: homework | g5-imperial-measures | q-3 | 3 Round 209 to the nearest 10 | 210 | 5 | pass |
| G5 | paper: homework | g5-introduction-to-the-ratio-symbol | q-6 | 6 Round 62,559 to the nearest 1,000 | 63,000 | 5 | pass |
| G5 | paper: homework | g5-introduction-to-the-ratio-symbol | q-6 | 6 Round 306 to the nearest 10 | 310 | 5 | pass |
| G5 | paper: homework | g5-measure-and-classify-angles | q-4 | 4 Round 440,125 to the nearest 10,000 | 440,000 | 5 | pass |
| G5 | paper: homework | g5-measure-and-classify-angles | q-4 | 4 Round 107 to the nearest 10 | 110 | 5 | pass |
| G5 | paper: homework | g5-miles-and-kilometres | q-5 | 5 Round 9,647 to the nearest 1,000 | 10,000 | 5 | pass |
| G5 | paper: homework | g5-miles-and-kilometres | q-4 | 4 Round 271 to the nearest 100 | 300 | 5 | pass |
| G5 | paper: homework | g5-mixed-questions-with-fractions | q-2 | 2 Round 43,989 to the nearest 1,000 | 44,000 | 5 | pass |
| G5 | paper: homework | g5-mixed-questions-with-fractions | q-4 | 4 Round 803 to the nearest 10 | 800 | 5 | pass |
| G5 | paper: homework | g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern | q-2 | 2 Round 27,726 to the nearest 1,000 | 28,000 | 5 | pass |
| G5 | paper: homework | g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern | q-4 | 4 Round 386 to the nearest 100 | 400 | 5 | pass |
| G5 | paper: homework | g5-multiply-and-divide-decimals-in-context | q-2 | 2 Round 541,368 to the nearest 10,000 | 540,000 | 5 | pass |
| G5 | paper: homework | g5-multiply-and-divide-decimals-in-context | q-4 | 4 Round 264 to the nearest 100 | 300 | 5 | pass |
| G5 | paper: homework | g5-multiply-by-10-100-and-1000 | q-1 | 1 Round 35,242 to the nearest 1,000 | 35,000 | 5 | pass |
| G5 | paper: homework | g5-multiply-by-10-100-and-1000 | q-3 | 3 Round 4,187 to the nearest 1,000 | 4,000 | 5 | pass |
| G5 | paper: homework | g5-multiply-by-10-100-and-1000 | q-3 | 3 Round 169 to the nearest 100 | 200 | 5 | pass |
| G5 | paper: homework | g5-multiply-up-to-a-4-digit-number-by-a-2-digit-number | q-1 | 1 Round 31,809 to the nearest 1,000 | 32,000 | 5 | pass |
| G5 | paper: homework | g5-multiply-up-to-a-4-digit-number-by-a-2-digit-number | q-8 | 8 Round 48,642 to the nearest 1,000 | 49,000 | 5 | pass |
| G5 | paper: homework | g5-multiply-up-to-a-4-digit-number-by-a-2-digit-number | q-3 | 3 Round 732 to the nearest 100 | 700 | 5 | pass |
| G5 | paper: homework | g5-negative-numbers | q-6 | 6 Round 119.6 to the nearest whole number | 120 | 5 | pass |
| G5 | paper: homework | g5-negative-numbers | q-6 | 6 Round 706 to the nearest 10 | 710 | 5 | pass |
| G5 | paper: homework | g5-numbers-to-1000000 | q-5 | 5 Round 31,100 to the nearest 1,000 | 31,000 | 5 | pass |
| G5 | paper: homework | g5-numbers-to-1000000 | q-4 | 4 Round 109 to the nearest 10 | 110 | 5 | pass |
| G5 | paper: homework | g5-numbers-to-10000000 | q-2 | 2 Round 6,102 to the nearest 1,000 | 6,000 | 5 | pass |
| G5 | paper: homework | g5-numbers-to-10000000 | q-8 | 8 Round 87,433 to the nearest 1,000 | 87,000 | 5 | pass |
| G5 | paper: homework | g5-numbers-to-10000000 | q-3 | 3 Round 204 to the nearest 10 | 200 | 5 | pass |
| G5 | paper: homework | g5-order-fractions-decimals-and-percentages | q-6 | 6 Round 46,111 to the nearest 1,000 | 46,000 | 5 | pass |
| G5 | paper: homework | g5-order-fractions-decimals-and-percentages | q-6 | 6 Round 464 to the nearest 100 | 500 | 5 | pass |
| G5 | paper: homework | g5-percentage-of-an-amount-multi-step | q-6 | 6 Round 46,111 to the nearest 1,000 | 46,000 | 5 | pass |
| G5 | paper: homework | g5-percentage-of-an-amount-multi-step | q-6 | 6 Round 464 to the nearest 100 | 500 | 5 | pass |
| G5 | paper: homework | g5-percentage-of-an-amount-one-step | q-6 | 6 Round 46,111 to the nearest 1,000 | 46,000 | 5 | pass |
| G5 | paper: homework | g5-percentage-of-an-amount-one-step | q-6 | 6 Round 464 to the nearest 100 | 500 | 5 | pass |
| G5 | paper: homework | g5-percentages-missing-values | q-6 | 6 Round 46,111 to the nearest 1,000 | 46,000 | 5 | pass |
| G5 | paper: homework | g5-percentages-missing-values | q-6 | 6 Round 464 to the nearest 100 | 500 | 5 | pass |
| G5 | paper: homework | g5-pie-charts-with-percentages | q-6 | 6 Round 6,083 to the nearest 1,000 | 6,000 | 5 | pass |
| G5 | paper: homework | g5-pie-charts-with-percentages | q-6 | 6 Round 376 to the nearest 100 | 400 | 5 | pass |
| G5 | paper: homework | g5-place-value-integers-and-decimals | q-2 | 2 Round 744,756 to the nearest 10,000 | 740,000 | 5 | pass |
| G5 | paper: homework | g5-place-value-integers-and-decimals | q-4 | 4 Round 836 to the nearest 100 | 800 | 5 | pass |
| G5 | paper: homework | g5-place-value-within-1 | q-6 | 6 Round 703.4 to the nearest whole number | 703 | 5 | pass |
| G5 | paper: homework | g5-place-value-within-1 | q-6 | 6 Round 808 to the nearest 10 | 810 | 5 | pass |
| G5 | paper: homework | g5-powers-of-10 | q-2 | 2 Round 386,637 to the nearest 10,000 | 390,000 | 5 | pass |
| G5 | paper: homework | g5-powers-of-10 | q-4 | 4 Round 301 to the nearest 10 | 300 | 5 | pass |
| G5 | paper: homework | g5-proportion-problems | q-6 | 6 Round 62,559 to the nearest 1,000 | 63,000 | 5 | pass |
| G5 | paper: homework | g5-proportion-problems | q-6 | 6 Round 306 to the nearest 10 | 310 | 5 | pass |
| G5 | paper: homework | g5-ratio-and-fractions | q-6 | 6 Round 62,559 to the nearest 1,000 | 63,000 | 5 | pass |
| G5 | paper: homework | g5-ratio-and-fractions | q-6 | 6 Round 306 to the nearest 10 | 310 | 5 | pass |
| G5 | paper: homework | g5-ratio-problems | q-6 | 6 Round 62,559 to the nearest 1,000 | 63,000 | 5 | pass |
| G5 | paper: homework | g5-ratio-problems | q-6 | 6 Round 306 to the nearest 10 | 310 | 5 | pass |
| G5 | paper: homework | g5-read-and-interpret-pie-charts | q-6 | 6 Round 56,697 to the nearest 1,000 | 57,000 | 5 | pass |
| G5 | paper: homework | g5-read-and-interpret-pie-charts | q-6 | 6 Round 376 to the nearest 100 | 400 | 5 | pass |
| G5 | paper: homework | g5-read-and-plot-points-in-four-quadrants | q-6 | 6 Round 42,074 to the nearest 1,000 | 42,000 | 5 | pass |
| G5 | paper: homework | g5-read-and-plot-points-in-four-quadrants | q-6 | 6 Round 302 to the nearest 10 | 300 | 5 | pass |
| G5 | paper: homework | g5-read-and-write-numbers-to-10000000 | q-6 | 6 Round 119.6 to the nearest whole number | 120 | 5 | pass |
| G5 | paper: homework | g5-read-and-write-numbers-to-10000000 | q-6 | 6 Round 706 to the nearest 10 | 710 | 5 | pass |
| G5 | paper: homework | g5-reason-from-known-facts | q-2 | 2 Round 184,681 to the nearest 10,000 | 180,000 | 5 | pass |
| G5 | paper: homework | g5-reason-from-known-facts | q-8 | 8 Round 646,169 to the nearest 10,000 | 650,000 | 5 | pass |
| G5 | paper: homework | g5-reason-from-known-facts | q-3 | 3 Round 158 to the nearest 100 | 200 | 5 | pass |
| G5 | paper: homework | g5-recipes | q-6 | 6 Round 62,559 to the nearest 1,000 | 63,000 | 5 | pass |
| G5 | paper: homework | g5-recipes | q-6 | 6 Round 306 to the nearest 10 | 310 | 5 | pass |
| G5 | paper: homework | g5-reflections | q-6 | 6 Round 42,074 to the nearest 1,000 | 42,000 | 5 | pass |
| G5 | paper: homework | g5-reflections | q-6 | 6 Round 302 to the nearest 10 | 300 | 5 | pass |
| G5 | paper: homework | g5-round-any-integer | q-10 | 10 Round 3,404 to the nearest 100. | 3,400 | 5 | pass |
| G5 | paper: homework | g5-round-any-integer | q-9 | 9 Round 599,148 to the nearest 1,000. | 599,000 | 5 | pass |
| G5 | paper: homework | g5-round-any-integer | q-7 | 7 Round 46,442 to the nearest 10,000. | 50,000 | 5 | pass |
| G5 | paper: homework | g5-round-any-integer | q-9 | 9 Round 3,404 to the nearest 100. | 3,400 | 5 | pass |
| G5 | paper: homework | g5-round-decimals | q-9 | 9 Round 70.724 to the nearest tenth. | 70.7 | 5 | pass |
| G5 | paper: homework | g5-round-decimals | q-7 | 7 Round 13.9 to the nearest whole number. | 14 | 5 | pass |
| G5 | paper: homework | g5-scale-drawing | q-6 | 6 Round 62,559 to the nearest 1,000 | 63,000 | 5 | pass |
| G5 | paper: homework | g5-scale-drawing | q-6 | 6 Round 306 to the nearest 10 | 310 | 5 | pass |
| G5 | paper: homework | g5-shapes-same-area | q-3 | 3 Round 57,117 to the nearest 1,000 | 57,000 | 5 | pass |
| G5 | paper: homework | g5-shapes-same-area | q-4 | 4 Round 249 to the nearest 100 | 200 | 5 | pass |
| G5 | paper: homework | g5-short-division | q-2 | 2 Round 22,239 to the nearest 1,000 | 22,000 | 5 | pass |
| G5 | paper: homework | g5-short-division | q-4 | 4 Round 715 to the nearest 100 | 700 | 5 | pass |
| G5 | paper: homework | g5-similar-shapes | q-6 | 6 Round 62,559 to the nearest 1,000 | 63,000 | 5 | pass |
| G5 | paper: homework | g5-similar-shapes | q-6 | 6 Round 306 to the nearest 10 | 310 | 5 | pass |
| G5 | paper: homework | g5-solve-problems-with-coordinates | q-6 | 6 Round 42,074 to the nearest 1,000 | 42,000 | 5 | pass |
| G5 | paper: homework | g5-solve-problems-with-coordinates | q-6 | 6 Round 302 to the nearest 10 | 300 | 5 | pass |
| G5 | paper: homework | g5-solve-problems-with-division | q-4 | 4 Round 3,483 to the nearest 1,000 | 3,000 | 5 | pass |
| G5 | paper: homework | g5-solve-problems-with-division | q-4 | 4 Round 957 to the nearest 100 | 1,000 | 5 | pass |
| G5 | paper: homework | g5-solve-problems-with-multiplication | q-6 | 6 Round 49,441 to the nearest 1,000 | 49,000 | 5 | pass |
| G5 | paper: homework | g5-solve-problems-with-multiplication | q-6 | 6 Round 897 to the nearest 100 | 900 | 5 | pass |
| G5 | paper: homework | g5-square-and-cube-numbers | q-6 | 6 Round 703.4 to the nearest whole number | 703 | 5 | pass |
| G5 | paper: homework | g5-square-and-cube-numbers | q-6 | 6 Round 808 to the nearest 10 | 810 | 5 | pass |
| G5 | paper: homework | g5-subtract-mixed-numbers | q-6 | 6 Round 262.7 to the nearest whole number | 263 | 5 | pass |
| G5 | paper: homework | g5-subtract-mixed-numbers | q-6 | 6 Round 514 to the nearest 100 | 500 | 5 | pass |
| G5 | paper: homework | g5-the-first-quadrant | q-6 | 6 Round 5,209 to the nearest 1,000 | 5,000 | 5 | pass |
| G5 | paper: homework | g5-the-first-quadrant | q-4 | 4 Round 556 to the nearest 100 | 600 | 5 | pass |
| G5 | paper: homework | g5-the-mean | q-2 | 2 Round 713,944 to the nearest 10,000 | 710,000 | 5 | pass |
| G5 | paper: homework | g5-the-mean | q-8 | 8 Round 73.6 to the nearest whole number | 74 | 5 | pass |
| G5 | paper: homework | g5-the-mean | q-3 | 3 Round 915 to the nearest 100 | 900 | 5 | pass |
| G5 | paper: homework | g5-translations | q-1 | 1 Round 4,331 to the nearest 1,000 | 4,000 | 5 | pass |
| G5 | paper: homework | g5-translations | q-6 | 6 Round 302 to the nearest 10 | 300 | 5 | pass |
| G5 | paper: homework | g5-understand-percentages | q-6 | 6 Round 46,111 to the nearest 1,000 | 46,000 | 5 | pass |
| G5 | paper: homework | g5-understand-percentages | q-6 | 6 Round 464 to the nearest 100 | 500 | 5 | pass |
| G5 | paper: homework | g5-use-ratio-language | q-6 | 6 Round 62,559 to the nearest 1,000 | 63,000 | 5 | pass |
| G5 | paper: homework | g5-use-ratio-language | q-6 | 6 Round 306 to the nearest 10 | 310 | 5 | pass |
| G5 | paper: homework | g5-use-scale-factors | q-6 | 6 Round 62,559 to the nearest 1,000 | 63,000 | 5 | pass |
| G5 | paper: homework | g5-use-scale-factors | q-6 | 6 Round 306 to the nearest 10 | 310 | 5 | pass |
| G5 | paper: homework | g5-volume-counting-cubes | q-2 | 2 Round 32,650 to the nearest 1,000 | 33,000 | 5 | pass |
| G5 | paper: homework | g5-volume-counting-cubes | q-4 | 4 Round 77,025 to the nearest 1,000 | 77,000 | 5 | pass |
| G5 | paper: homework | g5-volume-counting-cubes | q-3 | 3 Round 656 to the nearest 100 | 700 | 5 | pass |
| G5 | paper: homework | g5-volume-of-a-cuboid | q-6 | 6 Round 104.7 to the nearest whole number | 105 | 5 | pass |
| G5 | paper: homework | g5-volume-of-a-cuboid | q-6 | 6 Round 801 to the nearest 100 | 800 | 5 | pass |
| G5 | paper: homework | g5-write-and-interpret-numerical-expressions-words-to-expressions-expressions-to-words | q-2 | 2 Round 114,152 to the nearest 10,000 | 110,000 | 5 | pass |
| G5 | paper: homework | g5-write-and-interpret-numerical-expressions-words-to-expressions-expressions-to-words | q-4 | 4 Round 864 to the nearest 100 | 900 | 5 | pass |
| G5 | paper: warm-up | g5-1-step-function-machines | q-3 | 3 Round 589.4 to the nearest whole number | 589 | 5 | pass |
| G5 | paper: warm-up | g5-1-step-function-machines | q-2 | 2 Round 834 to the nearest 100 | 800 | 5 | pass |
| G5 | paper: warm-up | g5-add-and-subtract-any-two-fractions | q-6 | 6 Round 593,750 to the nearest 10,000 | 590,000 | 5 | pass |
| G5 | paper: warm-up | g5-add-and-subtract-decimals | q-6 | 6 Round 259,388 to the nearest 10,000 | 260,000 | 5 | pass |
| G5 | paper: warm-up | g5-add-and-subtract-integers | q-6 | 6 Round QR 8 and 80 dh to the nearest riyal. QR | QR 9 | 5 | pass |
| G5 | paper: warm-up | g5-add-mixed-numbers | q-2 | 2 Round 44,027 to the nearest 1,000 | 44,000 | 5 | pass |
| G5 | paper: warm-up | g5-add-mixed-numbers | q-4 | 4 Round 801 to the nearest 10 | 800 | 5 | pass |
| G5 | paper: warm-up | g5-add-or-multiply | q-4 | 4 Round 723.6 to the nearest whole number | 724 | 5 | pass |
| G5 | paper: warm-up | g5-add-or-multiply | q-4 | 4 Round 707 to the nearest 10 | 710 | 5 | pass |
| G5 | paper: warm-up | g5-area-and-perimeter | q-7 | 7 Round 244 to the nearest 10. | 240 | 5 | pass |
| G5 | paper: warm-up | g5-classify-two-dimensional-figures-in-a-hierarchy | q-2 | 2 Round 554,175 to the nearest 10,000 | 550,000 | 5 | pass |
| G5 | paper: warm-up | g5-common-factors | q-3 | 3 Round 861.2 to the nearest whole number | 861 | 5 | pass |
| G5 | paper: warm-up | g5-common-factors | q-2 | 2 Round 709 to the nearest 10 | 710 | 5 | pass |
| G5 | paper: warm-up | g5-common-multiples | q-3 | 3 Round 861.2 to the nearest whole number | 861 | 5 | pass |
| G5 | paper: warm-up | g5-common-multiples | q-2 | 2 Round 709 to the nearest 10 | 710 | 5 | pass |
| G5 | paper: warm-up | g5-convert-customary-units-of-length-inches-feet-yards-miles | q-1 | 1 Round 5,314 to the nearest 1,000 | 5,000 | 5 | pass |
| G5 | paper: warm-up | g5-convert-customary-units-of-length-inches-feet-yards-miles | q-2 | 2 Round 906 to the nearest 10 | 910 | 5 | pass |
| G5 | paper: warm-up | g5-decimal-and-fraction-equivalents | q-6 | 6 Round 904,063 to the nearest 10,000 | 900,000 | 5 | pass |
| G5 | paper: warm-up | g5-divide-a-fraction-by-an-integer | q-2 | 2 Round 69,783 to the nearest 1,000 | 70,000 | 5 | pass |
| G5 | paper: warm-up | g5-divide-a-fraction-by-an-integer | q-4 | 4 Round 145 to the nearest 100 | 100 | 5 | pass |
| G5 | paper: warm-up | g5-divide-any-fraction-by-an-integer | q-1 | 1 Round 762,808 to the nearest 10,000 | 760,000 | 5 | pass |
| G5 | paper: warm-up | g5-divide-any-fraction-by-an-integer | q-2 | 2 Round 101 to the nearest 10 | 100 | 5 | pass |
| G5 | paper: warm-up | g5-divide-by-10-100-and-1000 | q-3 | 3 Round 151.1 to the nearest whole number | 151 | 5 | pass |
| G5 | paper: warm-up | g5-divide-by-10-100-and-1000 | q-2 | 2 Round 603 to the nearest 10 | 600 | 5 | pass |
| G5 | paper: warm-up | g5-draw-pie-charts | q-2 | 2 Round 894,652 to the nearest 10,000 | 890,000 | 5 | pass |
| G5 | paper: warm-up | g5-draw-pie-charts | q-2 | 2 Round 851 to the nearest 100 | 900 | 5 | pass |
| G5 | paper: warm-up | g5-dual-bar-charts | q-6 | 6 Round 147.6 to the nearest whole number | 148 | 5 | pass |
| G5 | paper: warm-up | g5-equivalent-fractions-decimals-and-percentages | q-3 | 3 Round 955.7 to the nearest whole number | 956 | 5 | pass |
| G5 | paper: warm-up | g5-equivalent-fractions-decimals-and-percentages | q-9 | 9 Round 88,024 to the nearest 10,000. | 90,000 | 5 | pass |
| G5 | paper: warm-up | g5-equivalent-fractions-decimals-and-percentages | q-2 | 2 Round 726 to the nearest 100 | 700 | 5 | pass |
| G5 | paper: warm-up | g5-find-the-area-of-a-rectangle-with-fractional-side-lengths | q-6 | 6 Round 408,663 to the nearest 10,000 | 410,000 | 5 | pass |
| G5 | paper: warm-up | g5-formulae | q-9 | 9 Round 927 to the nearest 100. | 900 | 5 | pass |
| G5 | paper: warm-up | g5-formulae | q-7 | 7 Round 11 to the nearest 10. | 10 | 5 | pass |
| G5 | paper: warm-up | g5-fraction-line-plots | q-2 | 2 Round 894,652 to the nearest 10,000 | 890,000 | 5 | pass |
| G5 | paper: warm-up | g5-fraction-line-plots | q-2 | 2 Round 851 to the nearest 100 | 900 | 5 | pass |
| G5 | paper: warm-up | g5-fractions-as-division | q-4 | 4 Round 880.3 to the nearest whole number | 880 | 5 | pass |
| G5 | paper: warm-up | g5-fractions-as-division | q-4 | 4 Round 108 to the nearest 100 | 100 | 5 | pass |
| G5 | paper: warm-up | g5-fractions-to-percentages | q-3 | 3 Round 955.7 to the nearest whole number | 956 | 5 | pass |
| G5 | paper: warm-up | g5-fractions-to-percentages | q-2 | 2 Round 726 to the nearest 100 | 700 | 5 | pass |
| G5 | paper: warm-up | g5-imperial-measures | q-4 | 4 Round 773.4 to the nearest whole number | 773 | 5 | pass |
| G5 | paper: warm-up | g5-imperial-measures | q-4 | 4 Round 501 to the nearest 10 | 500 | 5 | pass |
| G5 | paper: warm-up | g5-introduction-to-long-division | q-8 | 8 Round QR 8 and 45 dh to the nearest riyal. QR | QR 8 | 5 | pass |
| G5 | paper: warm-up | g5-introduction-to-the-ratio-symbol | q-3 | 3 Round 589.4 to the nearest whole number | 589 | 5 | pass |
| G5 | paper: warm-up | g5-introduction-to-the-ratio-symbol | q-2 | 2 Round 834 to the nearest 100 | 800 | 5 | pass |
| G5 | paper: warm-up | g5-measure-and-classify-angles | q-6 | 6 Round 956.8 to the nearest whole number | 957 | 5 | pass |
| G5 | paper: warm-up | g5-miles-and-kilometres | q-6 | 6 Round 12,922 to the nearest 1,000 | 13,000 | 5 | pass |
| G5 | paper: warm-up | g5-mixed-questions-with-fractions | q-6 | 6 Round 805.6 to the nearest whole number | 806 | 5 | pass |
| G5 | paper: warm-up | g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern | q-6 | 6 Round 299,300 to the nearest 10,000 | 300,000 | 5 | pass |
| G5 | paper: warm-up | g5-multiply-and-divide-decimals-in-context | q-6 | 6 Round 240,001 to the nearest 10,000 | 240,000 | 5 | pass |
| G5 | paper: warm-up | g5-multiply-by-10-100-and-1000 | q-2 | 2 Round 35,537 to the nearest 10,000 | 40,000 | 5 | pass |
| G5 | paper: warm-up | g5-multiply-by-10-100-and-1000 | q-4 | 4 Round 807 to the nearest 10 | 810 | 5 | pass |
| G5 | paper: warm-up | g5-multiply-up-to-a-4-digit-number-by-a-2-digit-number | q-4 | 4 Round 321.6 to the nearest whole number | 322 | 5 | pass |
| G5 | paper: warm-up | g5-multiply-up-to-a-4-digit-number-by-a-2-digit-number | q-4 | 4 Round 202 to the nearest 10 | 200 | 5 | pass |
| G5 | paper: warm-up | g5-negative-numbers | q-3 | 3 Round 832.6 to the nearest whole number | 833 | 5 | pass |
| G5 | paper: warm-up | g5-negative-numbers | q-2 | 2 Round 406 to the nearest 10 | 410 | 5 | pass |
| G5 | paper: warm-up | g5-numbers-to-1000000 | q-6 | 6 Round 17,854 to the nearest 1,000 | 18,000 | 5 | pass |
| G5 | paper: warm-up | g5-numbers-to-10000000 | q-4 | 4 Round 141,348 to the nearest 10,000 | 140,000 | 5 | pass |
| G5 | paper: warm-up | g5-numbers-to-10000000 | q-4 | 4 Round 601 to the nearest 10 | 600 | 5 | pass |
| G5 | paper: warm-up | g5-order-fractions-decimals-and-percentages | q-3 | 3 Round 955.7 to the nearest whole number | 956 | 5 | pass |
| G5 | paper: warm-up | g5-order-fractions-decimals-and-percentages | q-9 | 9 Round 1,394 to the nearest 100. | 1,400 | 5 | pass |
| G5 | paper: warm-up | g5-order-fractions-decimals-and-percentages | q-2 | 2 Round 726 to the nearest 100 | 700 | 5 | pass |
| G5 | paper: warm-up | g5-order-fractions-decimals-and-percentages | q-7 | 7 Round 171 to the nearest 10. | 170 | 5 | pass |
| G5 | paper: warm-up | g5-percentage-of-an-amount-multi-step | q-3 | 3 Round 955.7 to the nearest whole number | 956 | 5 | pass |
| G5 | paper: warm-up | g5-percentage-of-an-amount-multi-step | q-2 | 2 Round 726 to the nearest 100 | 700 | 5 | pass |
| G5 | paper: warm-up | g5-percentage-of-an-amount-one-step | q-3 | 3 Round 955.7 to the nearest whole number | 956 | 5 | pass |
| G5 | paper: warm-up | g5-percentage-of-an-amount-one-step | q-2 | 2 Round 726 to the nearest 100 | 700 | 5 | pass |
| G5 | paper: warm-up | g5-percentages-missing-values | q-3 | 3 Round 955.7 to the nearest whole number | 956 | 5 | pass |
| G5 | paper: warm-up | g5-percentages-missing-values | q-2 | 2 Round 726 to the nearest 100 | 700 | 5 | pass |
| G5 | paper: warm-up | g5-pie-charts-with-percentages | q-2 | 2 Round 894,652 to the nearest 10,000 | 890,000 | 5 | pass |
| G5 | paper: warm-up | g5-pie-charts-with-percentages | q-2 | 2 Round 851 to the nearest 100 | 900 | 5 | pass |
| G5 | paper: warm-up | g5-place-value-integers-and-decimals | q-6 | 6 Round 455,235 to the nearest 10,000 | 460,000 | 5 | pass |
| G5 | paper: warm-up | g5-place-value-within-1 | q-3 | 3 Round 861.2 to the nearest whole number | 861 | 5 | pass |
| G5 | paper: warm-up | g5-place-value-within-1 | q-2 | 2 Round 709 to the nearest 10 | 710 | 5 | pass |
| G5 | paper: warm-up | g5-powers-of-10 | q-6 | 6 Round 518.1 to the nearest whole number | 518 | 5 | pass |
| G5 | paper: warm-up | g5-proportion-problems | q-3 | 3 Round 589.4 to the nearest whole number | 589 | 5 | pass |
| G5 | paper: warm-up | g5-proportion-problems | q-2 | 2 Round 834 to the nearest 100 | 800 | 5 | pass |
| G5 | paper: warm-up | g5-ratio-and-fractions | q-3 | 3 Round 589.4 to the nearest whole number | 589 | 5 | pass |
| G5 | paper: warm-up | g5-ratio-and-fractions | q-2 | 2 Round 834 to the nearest 100 | 800 | 5 | pass |
| G5 | paper: warm-up | g5-ratio-problems | q-3 | 3 Round 589.4 to the nearest whole number | 589 | 5 | pass |
| G5 | paper: warm-up | g5-ratio-problems | q-2 | 2 Round 834 to the nearest 100 | 800 | 5 | pass |
| G5 | paper: warm-up | g5-read-and-interpret-pie-charts | q-2 | 2 Round 894,652 to the nearest 10,000 | 890,000 | 5 | pass |
| G5 | paper: warm-up | g5-read-and-interpret-pie-charts | q-2 | 2 Round 851 to the nearest 100 | 900 | 5 | pass |
| G5 | paper: warm-up | g5-read-and-plot-points-in-four-quadrants | q-1 | 1 Round 187,096 to the nearest 10,000 | 190,000 | 5 | pass |
| G5 | paper: warm-up | g5-read-and-plot-points-in-four-quadrants | q-2 | 2 Round 910 to the nearest 100 | 900 | 5 | pass |
| G5 | paper: warm-up | g5-read-and-write-numbers-to-10000000 | q-3 | 3 Round 832.6 to the nearest whole number | 833 | 5 | pass |
| G5 | paper: warm-up | g5-read-and-write-numbers-to-10000000 | q-2 | 2 Round 406 to the nearest 10 | 410 | 5 | pass |
| G5 | paper: warm-up | g5-reason-from-known-facts | q-2 | 2 Round 29,979 to the nearest 1,000 | 30,000 | 5 | pass |
| G5 | paper: warm-up | g5-reason-from-known-facts | q-4 | 4 Round 503 to the nearest 100 | 500 | 5 | pass |
| G5 | paper: warm-up | g5-recipes | q-3 | 3 Round 589.4 to the nearest whole number | 589 | 5 | pass |
| G5 | paper: warm-up | g5-recipes | q-2 | 2 Round 834 to the nearest 100 | 800 | 5 | pass |
| G5 | paper: warm-up | g5-reflections | q-1 | 1 Round 187,096 to the nearest 10,000 | 190,000 | 5 | pass |
| G5 | paper: warm-up | g5-reflections | q-2 | 2 Round 910 to the nearest 100 | 900 | 5 | pass |
| G5 | paper: warm-up | g5-round-decimals | q-10 | 10 Round 4,372 to the nearest 100. | 4,400 | 5 | pass |
| G5 | paper: warm-up | g5-round-decimals | q-8 | 8 Round 4,372 to the nearest 100. | 4,400 | 5 | pass |
| G5 | paper: warm-up | g5-scale-drawing | q-3 | 3 Round 589.4 to the nearest whole number | 589 | 5 | pass |
| G5 | paper: warm-up | g5-scale-drawing | q-2 | 2 Round 834 to the nearest 100 | 800 | 5 | pass |
| G5 | paper: warm-up | g5-shapes-same-area | q-6 | 6 Round 318,032 to the nearest 10,000 | 320,000 | 5 | pass |
| G5 | paper: warm-up | g5-short-division | q-6 | 6 Round 93.4 to the nearest whole number | 93 | 5 | pass |
| G5 | paper: warm-up | g5-similar-shapes | q-3 | 3 Round 589.4 to the nearest whole number | 589 | 5 | pass |
| G5 | paper: warm-up | g5-similar-shapes | q-2 | 2 Round 834 to the nearest 100 | 800 | 5 | pass |
| G5 | paper: warm-up | g5-solve-problems-with-coordinates | q-1 | 1 Round 187,096 to the nearest 10,000 | 190,000 | 5 | pass |
| G5 | paper: warm-up | g5-solve-problems-with-coordinates | q-2 | 2 Round 910 to the nearest 100 | 900 | 5 | pass |
| G5 | paper: warm-up | g5-solve-problems-with-division | q-6 | 6 Round 730,555 to the nearest 10,000 | 730,000 | 5 | pass |
| G5 | paper: warm-up | g5-solve-problems-with-multiplication | q-3 | 3 Round 536.8 to the nearest whole number | 537 | 5 | pass |
| G5 | paper: warm-up | g5-solve-problems-with-multiplication | q-2 | 2 Round 307 to the nearest 10 | 310 | 5 | pass |
| G5 | paper: warm-up | g5-square-and-cube-numbers | q-3 | 3 Round 861.2 to the nearest whole number | 861 | 5 | pass |
| G5 | paper: warm-up | g5-square-and-cube-numbers | q-2 | 2 Round 709 to the nearest 10 | 710 | 5 | pass |
| G5 | paper: warm-up | g5-subtract-mixed-numbers | q-1 | 1 Round 179,400 to the nearest 10,000 | 180,000 | 5 | pass |
| G5 | paper: warm-up | g5-subtract-mixed-numbers | q-2 | 2 Round 504 to the nearest 10 | 500 | 5 | pass |
| G5 | paper: warm-up | g5-the-first-quadrant | q-6 | 6 Round 788,679 to the nearest 10,000 | 790,000 | 5 | pass |
| G5 | paper: warm-up | g5-the-mean | q-4 | 4 Round 931.4 to the nearest whole number | 931 | 5 | pass |
| G5 | paper: warm-up | g5-the-mean | q-4 | 4 Round 609 to the nearest 10 | 610 | 5 | pass |
| G5 | paper: warm-up | g5-translations | q-1 | 1 Round 187,096 to the nearest 10,000 | 190,000 | 5 | pass |
| G5 | paper: warm-up | g5-translations | q-2 | 2 Round 910 to the nearest 100 | 900 | 5 | pass |
| G5 | paper: warm-up | g5-understand-percentages | q-3 | 3 Round 955.7 to the nearest whole number | 956 | 5 | pass |
| G5 | paper: warm-up | g5-understand-percentages | q-2 | 2 Round 726 to the nearest 100 | 700 | 5 | pass |
| G5 | paper: warm-up | g5-use-ratio-language | q-3 | 3 Round 589.4 to the nearest whole number | 589 | 5 | pass |
| G5 | paper: warm-up | g5-use-ratio-language | q-2 | 2 Round 834 to the nearest 100 | 800 | 5 | pass |
| G5 | paper: warm-up | g5-use-scale-factors | q-3 | 3 Round 589.4 to the nearest whole number | 589 | 5 | pass |
| G5 | paper: warm-up | g5-use-scale-factors | q-2 | 2 Round 834 to the nearest 100 | 800 | 5 | pass |
| G5 | paper: warm-up | g5-volume-counting-cubes | q-4 | 4 Round 201.6 to the nearest whole number | 202 | 5 | pass |
| G5 | paper: warm-up | g5-volume-counting-cubes | q-4 | 4 Round 183 to the nearest 100 | 200 | 5 | pass |
| G5 | paper: warm-up | g5-volume-of-a-cuboid | q-2 | 2 Round 771,692 to the nearest 10,000 | 770,000 | 5 | pass |
| G5 | paper: warm-up | g5-volume-of-a-cuboid | q-2 | 2 Round 399 to the nearest 100 | 400 | 5 | pass |
| G5 | paper: warm-up | g5-write-and-interpret-numerical-expressions-words-to-expressions-expressions-to-words | q-6 | 6 Round 395.3 to the nearest whole number | 395 | 5 | pass |
| G5 | slides: Check | g5-mental-calculations-and-estimation | pre-0 | Round 39 to the nearest 10. □ | 40 | 5 | pass |
| G5 | slides: Check | g5-round-any-integer | pre-1 | Round 3,404 to the nearest 100. □ | 3,400 | 5 | pass |
| G5 | slides: Check | g5-round-decimals | pre-0 | Round 4,372 to the nearest 100. □ | 4,400 | 5 | pass |
| G5 | slides: Exit | g5-round-any-integer | exit-0 | Round 34,682. To the nearest 1,000: □ To the nearest 10,000: □ | 35,000 · 30,000 | 8 | pass |
| G5 | slides: Exit | g5-round-decimals | exit-0 | Round 6.84. nearest whole number: □ nearest tenth: □ | 7 · 6.8 | 8 | pass |
| G5 | slides: Exit | g5-round-decimals | exit-1 | Round 22.745 to the nearest hundredth. 22.745 rounds to □ | 22.75 | 5 | pass |
| G5 | slides: I Do / We Do / You Do | g5-round-any-integer | ido-0 | Round 427,241 to the nearest 10,000. Rounded to the nearest 10,000: □ | 430,000 | 5 | pass |
| G5 | slides: I Do / We Do / You Do | g5-round-any-integer | ido-1 | Round 427,241 to the nearest 100,000. Rounded to the nearest 100,000:  | 400,000 | 5 | pass |
| G5 | slides: I Do / We Do / You Do | g5-round-any-integer | wedo-0 | Round 563,180 to the nearest 10,000. Multiples: 560,000 and 570,000. M | 560,000 | 5 | pass |
| G5 | slides: I Do / We Do / You Do | g5-round-any-integer | wedo-1 | Round 8,982,604 to the nearest 1,000,000. Rounded to the nearest 1,000 | 9,000,000 | 5 | pass |
| G5 | slides: I Do / We Do / You Do | g5-round-any-integer | wedo-4 | Round 65,000 to the nearest 10,000. Circle it. a) 60,000 b) 70,000 c)  | 70,000 | 5 | pass |
| G5 | slides: I Do / We Do / You Do | g5-round-any-integer | youdo-0 | Round 46,372 to the nearest 1,000. Rounded to the nearest 1,000: □ | 46,000 | 5 | pass |
| G5 | slides: I Do / We Do / You Do | g5-round-any-integer | youdo-1 | Round 273,815 to the nearest 10,000. Rounded to the nearest 10,000: □ | 270,000 | 5 | pass |
| G5 | slides: I Do / We Do / You Do | g5-round-any-integer | youdo-2 | Round 3,250,000 to the nearest 1,000,000. □ | 3,000,000 | 5 | pass |
| G5 | slides: I Do / We Do / You Do | g5-round-decimals | ido-0 | Round 6.7 to the nearest whole number. 6.7 rounds to □ | 7 | 5 | pass |
| G5 | slides: I Do / We Do / You Do | g5-round-decimals | ido-1 | Round 5.47 to the nearest tenth. 5.47 rounds to □ | 5.5 | 5 | pass |
| G5 | slides: I Do / We Do / You Do | g5-round-decimals | ido-2 | Round 3.821 to the nearest hundredth. 3.821 rounds to □ | 3.82 | 5 | pass |
| G5 | slides: I Do / We Do / You Do | g5-round-decimals | wedo-0 | Round 2.8 to the nearest whole number. 2.8 rounds to □ | 3 | 5 | pass |
| G5 | slides: I Do / We Do / You Do | g5-round-decimals | wedo-2 | Round 7.349. nearest whole number: □ nearest tenth: □ nearest hundredt | 7 · 7.3 · 7.35 | 11 | pass |
| G5 | slides: I Do / We Do / You Do | g5-round-decimals | wedo-3 | Round 3,086.157. nearest whole number: □ nearest tenth: □ nearest hund | 3,086 · 3086.2 · 3086.16 | 11 | pass |
| G5 | slides: I Do / We Do / You Do | g5-round-decimals | youdo-0 | Round 3.3 to the nearest whole number. □ | 3 | 5 | pass |
| G5 | slides: I Do / We Do / You Do | g5-round-decimals | youdo-1 | Round 5.63 to the nearest tenth. □ | 5.6 | 5 | pass |
| G5 | slides: I Do / We Do / You Do | g5-round-decimals | youdo-3 | Round 0.89 to the nearest tenth. 0.89 rounds to □ | 0.9 | 5 | pass |
| G5 | slides: I Do / We Do / You Do | g5-round-decimals | youdo-4 | Round 2.094 to the nearest hundredth. 2.094 rounds to □ | 2.09 | 5 | pass |
| G5 | slides: I Do / We Do / You Do | g5-round-decimals | youdo-5 | Round 12.209. nearest whole number: □ nearest tenth: □ nearest hundred | 12 · 12.2 · 12.21 | 11 | pass |
| G5 | slides: warm-up | g5-2-step-function-machines | warm-3 | Round 3.47 to the nearest tenth: 3.4, 3.5 or 3.0? | 3.5 | 5 | pass |
| G5 | slides: warm-up | g5-add-and-subtract-any-two-fractions | warm-2 | Round 4,672 to the nearest hundred. □ | 4,700 | 5 | pass |
| G5 | slides: warm-up | g5-add-and-subtract-integers | warm-2 | Round 4,682 to the nearest thousand. □ | 5,000 | 5 | pass |
| G5 | slides: warm-up | g5-add-or-multiply | warm-3 | Round 4,567,890 to the nearest million. □ | 5,000,000 | 5 | pass |
| G5 | slides: warm-up | g5-area-of-a-right-angled-triangle | warm-1 | Round 6,482 to the nearest hundred. □ | 6,500 | 5 | pass |
| G5 | slides: warm-up | g5-area-of-a-triangle-counting-squares | warm-2 | Round 3,650 to the nearest thousand. □ | 4,000 | 5 | pass |
| G5 | slides: warm-up | g5-circles | warm-3 | Round 3.47 to the nearest tenth. □ | 3.5 | 5 | pass |
| G5 | slides: warm-up | g5-compare-and-order-denominator | warm-3 | Round 4.67 to the nearest tenth. | 4.7 | 5 | pass |
| G5 | slides: warm-up | g5-decimal-and-fraction-equivalents | warm-3 | Round 47,362 to the nearest thousand. □ | 47,000 | 5 | pass |
| G5 | slides: warm-up | g5-divide-a-whole-number-by-a-unit-fraction | warm-1 | Round 6,482 to the nearest hundred. □ | 6,500 | 5 | pass |
| G5 | slides: warm-up | g5-division-using-factors | warm-3 | Round 3,456,789 to the nearest 100,000. □ | 3,500,000 | 5 | pass |
| G5 | slides: warm-up | g5-draw-shapes-accurately | warm-2 | Round 6,482 to the nearest 100. □ | 6,500 | 5 | pass |
| G5 | slides: warm-up | g5-evaluate-expressions-with-parentheses-brackets-and-braces | warm-3 | Round 248,615 to the nearest 10,000. □ | 250,000 | 5 | pass |
| G5 | slides: warm-up | g5-find-pairs-of-values | warm-1 | Round 7,350 to the nearest thousand. □ | 7,000 | 5 | pass |
| G5 | slides: warm-up | g5-form-equations | warm-1 | Round 4,862 to the nearest hundred. □ | 4,900 | 5 | pass |
| G5 | slides: warm-up | g5-form-expressions | warm-1 | Round 4,678 to the nearest 100. □ | 4,700 | 5 | pass |
| G5 | slides: warm-up | g5-form-ordered-pairs-from-corresponding-terms | warm-1 | Round 3,452 to the nearest 100. □ | 3,500 | 5 | pass |
| G5 | slides: warm-up | g5-formulae | warm-1 | Round 6,482 to the nearest 100. □ | 6,500 | 5 | pass |
| G5 | slides: warm-up | g5-fraction-line-plots | warm-3 | Round 6,750 to the nearest thousand. □ | 7,000 | 5 | pass |
| G5 | slides: warm-up | g5-fraction-of-an-amount-find-the-whole | warm-3 | Round 6,749 to the nearest 10. □ | 6,750 | 5 | pass |
| G5 | slides: warm-up | g5-generate-two-sequences-using-two-different-rules | warm-1 | Round 5,349 to the nearest hundred. □ | 5,300 | 5 | pass |
| G5 | slides: warm-up | g5-introduction-to-long-division | warm-2 | Round 356,812 to the nearest 1,000. □ | 357,000 | 5 | pass |
| G5 | slides: warm-up | g5-measure-and-classify-angles | warm-3 | Round 7,350 to the nearest 1,000. □ | 7,000 | 5 | pass |
| G5 | slides: warm-up | g5-multiply-decimals-by-integers | warm-1 | Round 3,762 to the nearest 100. □ | 3,800 | 5 | pass |
| G5 | slides: warm-up | g5-negative-numbers | warm-1 | Round 4,762 to the nearest 100. □ | 4,800 | 5 | pass |
| G5 | slides: warm-up | g5-place-value-integers-and-decimals | warm-2 | Round 6,451,309 to the nearest 10,000. □ | 6,450,000 | 5 | pass |
| G5 | slides: warm-up | g5-place-value-within-1 | warm-2 | Round 3,748,215 to the nearest million. □ | 4,000,000 | 5 | pass |
| G5 | slides: warm-up | g5-reflections | warm-1 | Round 5,280 to the nearest 100. □ | 5,300 | 5 | pass |
| G5 | slides: warm-up | g5-round-any-integer | warm-3 | Round 46 to the nearest 10. □ | 50 | 5 | pass |
| G5 | slides: warm-up | g5-rules-of-divisibility | warm-2 | Round 4.68 to the nearest tenth. | 4.7 | 5 | pass |
| G5 | slides: warm-up | g5-shapes-same-area | warm-3 | Round 3,462 to the nearest 1,000. □ | 3,000 | 5 | pass |
| G5 | slides: warm-up | g5-short-division | warm-1 | Round 4,562,318 to the nearest million. □ | 5,000,000 | 5 | pass |
| G5 | slides: warm-up | g5-similar-shapes | warm-1 | Round 4,650 to the nearest 100. □ | 4,700 | 5 | pass |
| G5 | slides: warm-up | g5-solve-problems-with-division | warm-3 | Round 4,567 to the nearest 100. □ | 4,600 | 5 | pass |
| G5 | slides: warm-up | g5-solve-problems-with-multiplication | warm-2 | Round 3,748,215 to the nearest 100,000. □ | 3,700,000 | 5 | pass |
| G5 | slides: warm-up | g5-use-ratio-language | warm-2 | Round 6,750 to the nearest 1,000. □ | 7,000 | 5 | pass |
| G5 | slides: warm-up | g5-volume-of-a-cuboid | warm-1 | Round 3,462 to the nearest 100. □ | 3,500 | 5 | pass |
| G5 | slides: warm-up | g5-write-and-interpret-numerical-expressions-words-to-expressions-expressions-to-words | warm-2 | Round 4,850 to the nearest 100. □ | 4,900 | 5 | pass |
| Strand | assessment (key) | strand-counting-place-value | q-14 | Round 640 to the nearest 100. □ | 600 | 5 | pass |
| Strand | assessment (key) | strand-counting-place-value | q-17 | Round 6,712 to the nearest 1,000. □ | 7,000 | 5 | pass |
| Strand | assessment (key) | strand-counting-place-value | q-14 | Round 370 to the nearest 100. □ | 400 | 5 | pass |
| Strand | assessment (key) | strand-counting-place-value | q-17 | Round 3,481 to the nearest 1,000. □ | 3,000 | 5 | pass |
