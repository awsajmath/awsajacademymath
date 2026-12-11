# M16: money and decimal addition / subtraction, column Steps

Made by `node lessons/_kit/money_column_scan.js --write` (2026-12-11). Scans every lesson slide problem with Steps (335 lessons whose problems show a decimal or a money amount) and counts the money (QR) and decimal add / subtract problems with two amounts; "column" is how many now get the decimal column Steps (points lined up, right to left, the point brought straight down, the answer last).

| Grade | Problems | Money (QR) | Decimal | Column Steps | Other Steps |
|---|---|---|---|---|---|
| PK | 0 | 0 | 0 | 0 | 0 |
| K | 0 | 0 | 0 | 0 | 0 |
| G1 | 1 | 1 | 0 | 0 | 1 |
| G2 | 34 | 34 | 0 | 0 | 34 |
| G3 | 43 | 33 | 10 | 0 | 43 |
| G4 | 133 | 8 | 125 | 43 | 90 |
| G5 | 41 | 8 | 33 | 24 | 17 |
| All | 252 | 84 | 168 | 67 | 185 |

## Why the other problems keep their own Steps (problems per grade)

| Reason | PK | K | G1 | G2 | G3 | G4 | G5 |
|---|---|---|---|---|---|---|---|
| a fraction | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| a mental strategy lesson | 0 | 0 | 0 | 0 | 3 | 8 | 0 |
| more than one box | 0 | 0 | 0 | 0 | 1 | 17 | 6 |
| more than one calculation | 0 | 0 | 0 | 0 | 0 | 6 | 0 |
| not a plain + or − (a choice, a claim, a missing digit, × or ÷) | 0 | 0 | 0 | 0 | 7 | 35 | 4 |
| not two amounts | 0 | 0 | 0 | 0 | 0 | 9 | 3 |
| riyals and dirhams written apart (QR 3 and 45 dh) | 0 | 0 | 1 | 34 | 32 | 0 | 0 |
| the lesson's steps teach a mental strategy | 0 | 0 | 0 | 0 | 0 | 13 | 0 |
| three amounts | 0 | 0 | 0 | 0 | 0 | 1 | 3 |

## Not on the column Steps (and why)

- g1-count-money-pounds-and-pence exit-1: Find the missing note. QR 10 + QR □ + QR 1 + 50 dh = QR 16 and 50 dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: hops)
- g2-add-money-us-dollars-cents exit-0: Add the money. QR 4 and 25 dh + QR 2 and 30 dh = QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g2-add-money-us-dollars-cents ido-1: Add the money. QR 2 and 50 dh + QR 7 and 50 dh = QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: hops)
- g2-add-money-us-dollars-cents wedo-0: Add the money. QR 3 and 12 dh + QR 5 and 20 dh = QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g2-add-money-us-dollars-cents wedo-1: Add the money. QR 6 and 30 dh + QR 1 and 41 dh = QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g2-add-money-us-dollars-cents wedo-2: Ali has QR 6 and 55 dh. Huda has QR 2 and 25 dh. How much money do they have altogether? QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: coins)
- g2-add-money-us-dollars-cents wedo-3: Add the money. QR 4 and 50 dh + QR 5 and 75 dh = QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: hops)
- g2-add-money-us-dollars-cents youdo-2: Add the money. QR 5 and 10 dh + QR 3 and 45 dh = QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g2-add-money-us-dollars-cents youdo-4: QR 1 and 50 dh + QR 1 and 50 dh. Circle the total. QR 2 QR 3 QR 2 and 50 dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: choice)
- g2-add-money-us-dollars-cents youdo-5: True or false? QR 2 and 60 dh + QR 1 and 30 dh = QR 3 and 90 dh True False — riyals and dirhams written apart (QR 3 and 45 dh) (now: hops)
- g2-convert-pounds-and-pence-us-dollars-cents youdo-6: Crayons cost QR 1 and 65 dh. A game costs 650 dh. Which costs more? How much more? — riyals and dirhams written apart (QR 3 and 45 dh) (now: column)
- g2-find-change-us-dollars-cents exit-1: A pencil costs QR 1 and 30 dh. You pay QR 5. How much change? QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g2-find-change-us-dollars-cents ido-1: A hot chocolate costs QR 2 and 60 dh. Hamad pays with a QR 5 note. How much change? QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g2-find-change-us-dollars-cents wedo-1: A teddy costs QR 8 and 50 dh. You pay with QR 10. How much change? QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: pic)
- g2-find-change-us-dollars-cents wedo-2: Crayons cost QR 5 and 25 dh. Noor pays QR 6. She gets 75 dh change. True or false? Explain. True False — riyals and dirhams written apart (QR 3 and 45 dh) (now: choice)
- g2-find-change-us-dollars-cents wedo-3: Dana pays with a QR 5 note. She gets QR 3 and 40 dh change. How much does the juice cost? QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g2-find-change-us-dollars-cents youdo-3: A teddy costs QR 8 and 75 dh. You pay with QR 10. How much change? QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: pic)
- g2-find-change-us-dollars-cents youdo-4: A book costs QR 3 and 60 dh. You pay QR 5. Circle the change. QR 1 and 40 dh QR 2 and 40 dh QR 2 and 60 dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: choice)
- g2-find-change-us-dollars-cents youdo-5: A cake costs QR 2 and 50 dh. Mona pays QR 5. True or false? Her change is QR 2 and 50 dh. True False — riyals and dirhams written apart (QR 3 and 45 dh) (now: choice)
- g2-find-change-us-dollars-cents youdo-6: Ms Noor has QR 9. She buys 1 breakfast. She gets QR 4 and 25 dh change. Which breakfast does she buy? She buys — riyals and dirhams written apart (QR 3 and 45 dh) (now: pic)
- g2-find-change-us-dollars-cents youdo-7: A train ticket costs QR 3 and 60 dh. A bus ticket costs QR 2 and 85 dh. Mr Khan buys both. He pays with a QR 1 — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g2-subtract-money-us-dollars-cents exit-0: Subtract the money. QR 6 and 75 dh − QR 2 and 40 dh = QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g2-subtract-money-us-dollars-cents exit-1: Ali has QR 4 and 80 dh. He spends QR 1 and 90 dh. How much is left? QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g2-subtract-money-us-dollars-cents ido-0: Subtract the money. QR 5 and 50 dh − QR 2 and 10 dh = QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: words)
- g2-subtract-money-us-dollars-cents ido-1: Subtract the money. QR 6 and 20 dh − QR 2 and 50 dh = QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: words)
- g2-subtract-money-us-dollars-cents ido-2: Count on to find the difference. QR 5 − QR 3 and 65 dh QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: pic)
- g2-subtract-money-us-dollars-cents wedo-0: Count back on the number line. Write the answer. QR 8 − QR 5 and 75 dh QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: words)
- g2-subtract-money-us-dollars-cents wedo-1: Omar has QR 4 and 80 dh. He buys a cap. How much money is left? QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: words)
- g2-subtract-money-us-dollars-cents wedo-2: Subtract the money. QR 3 and 50 dh − QR 1 and 60 dh = QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: hops)
- g2-subtract-money-us-dollars-cents youdo-0: Subtract the money. QR 7 and 90 dh − QR 4 and 40 dh = QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g2-subtract-money-us-dollars-cents youdo-1: Sara has this money. She puts QR 2 and 50 dh in her money box. How much is left? QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: words)
- g2-subtract-money-us-dollars-cents youdo-4: QR 3 and 50 dh − QR 1 and 60 dh. Circle the answer. QR 2 and 10 dh QR 1 and 90 dh QR 2 and 90 dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: hops)
- g2-subtract-money-us-dollars-cents youdo-5: True or false? QR 6 − QR 2 and 40 dh = QR 4 and 40 dh. Explain why. True False because — riyals and dirhams written apart (QR 3 and 45 dh) (now: hops)
- g2-subtract-money-us-dollars-cents youdo-6: Huda has QR 10. She buys a book for QR 4 and 50 dh. She buys juice for QR 2 and 25 dh. How much money is left? — riyals and dirhams written apart (QR 3 and 45 dh) (now: coins)
- g2-subtract-money-us-dollars-cents youdo-7: Find the difference: QR 5 and QR 4 and 85 dh. Count on or count back? Explain. □ dh count on count back — riyals and dirhams written apart (QR 3 and 45 dh) (now: choice)
- g3-calculate-with-money-us-dollars-cents exit-0: Add. QR 2 and 36 dh + QR 1 and 42 dh QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: hops)
- g3-calculate-with-money-us-dollars-cents exit-1: Subtract. QR 6 − QR 3 and 45 dh QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g3-calculate-with-money-us-dollars-cents ido-0: Add. QR 3 and 19 dh + QR 1 and 54 dh riyals: QR □ dirhams: □ dh total: QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: hops)
- g3-calculate-with-money-us-dollars-cents ido-1: Add. QR 2 and 65 dh + QR 1 and 50 dh riyals: QR □ dirhams: □ dh total: QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: hops)
- g3-calculate-with-money-us-dollars-cents pre-1: What is QR 1 more than QR 5 and 42 dh? — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g3-calculate-with-money-us-dollars-cents wedo-0: Subtract. QR 4 and 80 dh − QR 1 and 30 dh riyals: QR □ dirhams: □ dh QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: hops)
- g3-calculate-with-money-us-dollars-cents wedo-1: Add in columns. Use dirhams. QR 3 and 45 dh + QR 2 and 38 dh = QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: words)
- g3-calculate-with-money-us-dollars-cents youdo-0: Add. QR 2 and 30 dh + QR 4 and 50 dh QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g3-calculate-with-money-us-dollars-cents youdo-1: Subtract. QR 7 and 60 dh − QR 3 and 20 dh QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g3-calculate-with-money-us-dollars-cents youdo-3: Add. QR 3 and 75 dh + QR 2 and 50 dh QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: hops)
- g3-calculate-with-money-us-dollars-cents youdo-4: QR 10 − QR 4 and 35 dh. Circle the answer. a) QR 6 and 65 dh b) QR 5 and 65 dh c) QR 6 and 35 dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: choice)
- g3-calculate-with-money-us-dollars-cents youdo-5: True or false? QR 3 and 60 dh + QR 2 and 50 dh = QR 5 and 10 dh. Explain why. True False because — riyals and dirhams written apart (QR 3 and 45 dh) (now: hops)
- g3-calculate-with-money-us-dollars-cents youdo-6: Ali buys a pen for QR 2 and 45 dh and a notebook for QR 3 and 80 dh. He pays with QR 10. Find his change. QR □ — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g3-compare-amounts-of-money youdo-7: Hamad has QR 6 and 55 dh. Ali has QR 6 and 73 dh. Sara has more than Hamad but less than Ali. Circle all the a — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g3-compare-and-order-angles warm-1: QR 3 + QR 2 and 50 dh = □ — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g3-compare-decimals wedo-0: Tiny says: “0.16 is greater than 0.3 because 16 is greater than 3.” Is Tiny right? Yes No □ tenth is less than — more than one box (now: pic)
- g3-convert-from-the-24-hour-clock warm-2: Pay QR 5 for QR 3 and 40 dh: change? — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g3-divide-a-2-digit-number-by-10 youdo-6: Circle all that equal 4.5. 45 ÷ 10 54 ÷ 10 4 + 0.5 4.05 — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: eq)
- g3-draw-2-d-shapes-on-a-grid warm-2: QR 5 − QR 1 and 50 dh = □ — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g3-estimate-with-money-us-dollars-cents exit-1: Estimate: QR 4 and 85 dh + QR 2 and 70 dh. Round to the nearest riyal. about QR □ — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g3-estimate-with-money-us-dollars-cents wedo-3: What is the best estimate? QR 4 and 12 dh + QR 5 and 89 dh a) QR 9 b) QR 10 c) QR 11 — riyals and dirhams written apart (QR 3 and 45 dh) (now: choice)
- g3-estimate-with-money-us-dollars-cents youdo-3: Estimate the total. Round to the nearest riyal. QR 3 and 10 dh + QR 4 and 95 dh about QR □ — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g3-make-a-whole-with-hundredths exit-1: Tiny says, “0.8 + 0.92 = 1.” Is Tiny correct? Yes No 0.8 + □ = 1 — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: words)
- g3-make-a-whole-with-hundredths wedo-2: Tiny says, “0.6 + 0.94 = 1.” Is Tiny correct? Yes No 0.6 + □ = 1 — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: words)
- g3-make-a-whole-with-hundredths youdo-5: Circle the 2 bonds that make 1 whole. 0.4 + 0.6 0.04 + 0.6 0.37 + 0.63 0.5 + 0.05 — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: hops)
- g3-make-a-whole-with-hundredths youdo-6: Jo has QR 1. Jo spends QR 0.45. How much money is left? QR □ — a mental strategy lesson (now: words)
- g3-make-a-whole-with-hundredths youdo-7: Complete. 0.25 + 0.25 + □ = 1 — a mental strategy lesson (now: words)
- g3-make-a-whole-with-tenths exit-1: Tiny says, “0.9 + 0.1 = 0.10.” Is Tiny correct? Yes No 0.9 + 0.1 = □ — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: bar)
- g3-make-a-whole-with-tenths wedo-1: Tiny says, “0.6 + 0.4 = 0.10.” Is Tiny correct? Yes No 0.6 + 0.4 = □ — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: words)
- g3-make-a-whole-with-tenths youdo-5: Circle the 2 bonds that make 1 whole. 0.3 + 0.7 0.4 + 0.5 0.8 + 0.2 0.6 + 0.6 — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: hops)
- g3-make-a-whole-with-tenths youdo-7: Complete. 0.2 + 0.2 + □ = 1 — a mental strategy lesson (now: words)
- g3-pounds-tens-ones-and-pence-us-dollars-cents youdo-3: Which is the same as QR 3 and 7 dh? Circle one. a) QR 3 + 70 dh b) QR 3 + 7 dh c) QR 37 d) QR 7 + 3 dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: hops)
- g3-pounds-tens-ones-and-pence-us-dollars-cents youdo-4: Circle all the amounts that equal QR 2 and 50 dh. QR 2 + 50 dh QR 2 and 5 dh QR 1 + QR 1 + 50 dh QR 25 — riyals and dirhams written apart (QR 3 and 45 dh) (now: hops)
- g3-solve-problems-with-money-us-dollars-cents exit-0: Find the difference between QR 3 and 70 dh and QR 8 and 45 dh. QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g3-solve-problems-with-money-us-dollars-cents ido-0: A pen costs QR 2 and 40 dh. A book costs QR 3 more than the pen. How much is the book? QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: words)
- g3-solve-problems-with-money-us-dollars-cents ido-2: Find the difference between QR 3 and 70 dh and QR 8 and 45 dh. QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: pic)
- g3-solve-problems-with-money-us-dollars-cents wedo-2: Huda has QR 10. She buys a bag for QR 6 and 75 dh. Which calculation finds her change? Circle it. a) 1,000 dh  — riyals and dirhams written apart (QR 3 and 45 dh) (now: column)
- g3-solve-problems-with-money-us-dollars-cents wedo-3: A toy costs QR 7 and 95 dh. A book costs QR 4 and 50 dh. Tiny says the book is QR 3 and 45 dh cheaper. Is Tiny — riyals and dirhams written apart (QR 3 and 45 dh) (now: hops)
- g3-solve-problems-with-money-us-dollars-cents youdo-0: A juice costs QR 2 and 25 dh. A bag costs QR 3 and 50 dh. Find the total. QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: words)
- g3-solve-problems-with-money-us-dollars-cents youdo-1: Omar has QR 10. He spends QR 6 and 40 dh. How much is left? QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g3-solve-problems-with-money-us-dollars-cents youdo-3: Find the difference between QR 8 and 20 dh and QR 15 and 50 dh. QR □ and □ dh — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g3-solve-problems-with-money-us-dollars-cents youdo-4: A book costs QR 6 and 50 dh. A pen costs half the price of the book. Ali says the pen costs QR 3 and 50 dh. Tr — riyals and dirhams written apart (QR 3 and 45 dh) (now: groups)
- g3-solve-problems-with-money-us-dollars-cents youdo-5: Circle all the totals that are less than QR 10. 2 × QR 4 and 80 dh QR 6 and 50 dh + QR 3 and 75 dh 3 × QR 3 an — riyals and dirhams written apart (QR 3 and 45 dh) (now: chips)
- g4-add-and-subtract-decimals-across-1 exit-0: Add 0.8 + 0.5. Make 1 first. 0.8 + □ = 1 1 + □ = □ — more than one box (now: hops)
- g4-add-and-subtract-decimals-across-1 exit-1: Subtract 1.4 − 0.9. Take away down to 1 first. 1.4 − □ = 1 1 − □ = □ — more than one box (now: hops)
- g4-add-and-subtract-decimals-across-1 ido-0: Add 0.7 + 0.5. Fill the first ten frame first. 0.7 + 0.3 = □ 1 + 0.2 = □ — more than one box (now: words)
- g4-add-and-subtract-decimals-across-1 ido-1: Add 0.8 + 0.7. Jump to 1, then add the rest. 0.8 + 0.7 = □ — the lesson's steps teach a mental strategy (now: words)
- g4-add-and-subtract-decimals-across-1 ido-2: Subtract 1.3 − 0.7. Jump back to 1, then take away the rest. 1.3 − 0.7 = □ — the lesson's steps teach a mental strategy (now: words)
- g4-add-and-subtract-decimals-across-1 warm-1: 0.3 + 0.5 = □ — a mental strategy lesson (now: hops)
- g4-add-and-subtract-decimals-across-1 wedo-0: Add 0.6 + 0.5 by making 1. 0.6 + 0.4 = 1 1 + □ = □ — more than one box (now: words)
- g4-add-and-subtract-decimals-across-1 wedo-1: Subtract 1.5 − 0.6. Write each jump. 1.5 − 0.6 = □ — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: words)
- g4-add-and-subtract-decimals-across-1 wedo-2: Tiny says: “0.9 + 0.4 = 0.13.” Circle True or False. Explain. True False 0.9 + 0.1 = 1 0.9 + 0.4 = □ — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: bar)
- g4-add-and-subtract-decimals-across-1 wedo-3: Add 0.78 + 0.47. Partition 0.47 to make 1. 0.78 + 0.22 = 1 1 + □ = □ — more than one box (now: words)
- g4-add-and-subtract-decimals-across-1 youdo-0: Add 0.9 + 0.3. 0.9 + 0.3 = □ — a mental strategy lesson (now: words)
- g4-add-and-subtract-decimals-across-1 youdo-1: Add 0.7 + 0.6 by making 1. 0.7 + 0.3 = 1 1 + □ = □ — more than one box (now: words)
- g4-add-and-subtract-decimals-across-1 youdo-2: Subtract 1.2 − 0.5. 1.2 − 0.5 = □ — the lesson's steps teach a mental strategy (now: words)
- g4-add-and-subtract-decimals-across-1 youdo-4: 1.4 − 0.6 = ? Circle it. a) 0.8 b) 1.2 c) 0.2 d) 2.0 — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: hops)
- g4-add-and-subtract-decimals-across-1 youdo-5: Circle all the sums that are more than 1. 0.6 + 0.5 0.3 + 0.6 0.75 + 0.3 0.45 + 0.5 — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: hops)
- g4-add-and-subtract-decimals-across-1 youdo-7: Kim says: “1.78 − 0.8 is more than 1.” Circle True or False. Explain. True False 1.78 − 0.8 = □ — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: words)
- g4-add-decimals-with-different-numbers-of-decimal-places warm-1: 1.2 − 0.5 = □ — the lesson's steps teach a mental strategy (now: hops)
- g4-add-decimals-with-different-numbers-of-decimal-places wedo-1: Tiny adds 13.8 + 1.95 like this. Circle True or False. Explain. True False 13.8 + 1.95 = □ — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: words)
- g4-add-decimals-with-different-numbers-of-decimal-places wedo-3: Find 2.5 + 3.16. Circle the answer. a) 5.66 b) 3.41 c) 5.21 d) 2.816 — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: hops)
- g4-add-decimals-with-different-numbers-of-decimal-places youdo-4: Use the column method. 3.2 + 1.84 + 0.931 = — three amounts (now: hops)
- g4-add-decimals-with-different-numbers-of-decimal-places youdo-6: Here are 4 number cards: 3.8, 4.19, 0.72, 11.46. Add 2 cards to make the greatest total. □ + □ = □ — more than one box (now: eq)
- g4-add-decimals-with-different-numbers-of-decimal-places youdo-7: Find the missing digits. ___ 4.3 + 1 □ .37 = 39.67 — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: words)
- g4-add-decimals-with-the-same-number-of-decimal-places exit-1: Is it true? Circle True or False. 2.43 + 1.42 = 3.85 True False — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: hops)
- g4-add-decimals-with-the-same-number-of-decimal-places wedo-2: Write <, > or =. 0.64 + 4.79 □ 5.01 + 0.23 — more than one calculation (now: hops)
- g4-add-decimals-with-the-same-number-of-decimal-places youdo-5: Circle all the additions that make 5.5. 2.25 + 3.25 1.9 + 3.6 4.45 + 1.15 2.8 + 2.8 — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: hops)
- g4-add-decimals-with-the-same-number-of-decimal-places youdo-7: Tiny says: “1.62 + 1.18 cannot be 2.8. The answer must have 2 decimal places.” Circle True or False. Explain.  — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: hops)
- g4-common-factors warm-3: Find the total: 0.25, 0.25, 0.25, 0.10 and 0.05. — not two amounts (now: pic)
- g4-complements-to-1 wedo-2: Tiny says: “0.22 + 0.88 = 1.” Circle True or False. Explain. True False 0.22 + □ = 1 — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: words)
- g4-complements-to-1 youdo-3: Circle all the pairs that make 1. 0.12 + 0.88 0.3 + 0.8 0.21 + 0.79 0.45 + 0.65 — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: hops)
- g4-complements-to-1 youdo-7: Sara has QR 1. She buys a pen for QR 0.65. How much money is left? QR □ — a mental strategy lesson (now: words)
- g4-decimal-sequences ido-1: The rule is add 0.4. Find the next term. — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: pic)
- g4-decimal-sequences youdo-7: The rule is add 0.9. Find the 5th term. — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: pic)
- g4-divide-a-4-digit-number-by-a-1-digit-number warm-3: Find the total: 0.50, 0.50, 0.25 and 0.05. — not two amounts (now: pic)
- g4-divide-with-remainders warm-3: Find the total: 0.50, 0.25, 0.10, 0.05 and 0.05. — not two amounts (now: pic)
- g4-efficient-division warm-3: Find the total: 0.50, 0.25, 0.25, 0.10 and 0.10. — not two amounts (now: pic)
- g4-efficient-strategies-for-adding-and-subtracting-decimals exit-0: Find 15 − 4.25. 15 − 4.25 = □ — the lesson's steps teach a mental strategy (now: hops)
- g4-efficient-strategies-for-adding-and-subtracting-decimals exit-1: Find 2.99 + 1.4. 2.99 is close to 3. 3 + 1.4 = □ ___ − 0.01 = □ — more than one box (now: hops)
- g4-efficient-strategies-for-adding-and-subtracting-decimals ido-0: Find 3 + 1.76. Jump the ones, then the tenths, then the hundredths. — the lesson's steps teach a mental strategy (now: words)
- g4-efficient-strategies-for-adding-and-subtracting-decimals ido-1: Find 16 − 6.33. Subtract 6, then subtract 0.33. — the lesson's steps teach a mental strategy (now: words)
- g4-efficient-strategies-for-adding-and-subtracting-decimals pre-1: 6 + 3.4 = □ — a mental strategy lesson (now: hops)
- g4-efficient-strategies-for-adding-and-subtracting-decimals pre-2: 10 − 0.5 = □ — the lesson's steps teach a mental strategy (now: hops)
- g4-efficient-strategies-for-adding-and-subtracting-decimals wedo-0: Find 3.1 + 8. Start with the greater number. — the lesson's steps teach a mental strategy (now: words)
- g4-efficient-strategies-for-adding-and-subtracting-decimals wedo-1: Tiny says: “8 − 2.7 = 6.3.” Is Tiny right? Explain why. Yes No — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: words)
- g4-efficient-strategies-for-adding-and-subtracting-decimals wedo-2: Find 4.99 + 2.3. 4.99 is close to 5. 5 + 2.3 = □ □ − 0.01 = □ — more than one box (now: words)
- g4-efficient-strategies-for-adding-and-subtracting-decimals wedo-3: Which is the best way to find 18.02 + 34.19? Circle it. a) in my head b) count on in 1s c) the column method d — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: hops)
- g4-efficient-strategies-for-adding-and-subtracting-decimals youdo-0: Find 6 + 3.5. Jump 3, then jump 0.5. — the lesson's steps teach a mental strategy (now: words)
- g4-efficient-strategies-for-adding-and-subtracting-decimals youdo-1: Find 7 − 0.5 on the number line. — the lesson's steps teach a mental strategy (now: words)
- g4-efficient-strategies-for-adding-and-subtracting-decimals youdo-2: Find 4.2 + 3 on the number line. — the lesson's steps teach a mental strategy (now: words)
- g4-efficient-strategies-for-adding-and-subtracting-decimals youdo-3: Find 12 − 3.6. Subtract 3, then subtract 0.6. — the lesson's steps teach a mental strategy (now: words)
- g4-efficient-strategies-for-adding-and-subtracting-decimals youdo-4: Find 5.99 + 3.2. 5.99 is close to 6. 6 + 3.2 = □ ___ − 0.01 = □ — more than one box (now: hops)
- g4-efficient-strategies-for-adding-and-subtracting-decimals youdo-6: Sara buys a book for QR 9.99 and a pen for QR 2.50. She pays with QR 20. Find the total cost. Find her change. — more than one box (now: chips)
- g4-efficient-strategies-for-adding-and-subtracting-decimals youdo-7: Amir finds 9.99 + 4.5 like this: 10 + 4.5 − 0.01. Is Amir right? Explain why. Yes No 9.99 + 4.5 = □ — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: words)
- g4-factors warm-3: Find the total: 0.50, 0.25, 0.10 and 0.10. — not two amounts (now: eq+eq)
- g4-multiply-a-2-digit-number-by-a-2-digit-number warm-3: Find the total: 0.50, 0.50, 0.50 and 0.10. — not two amounts (now: pic)
- g4-order-and-compare-any-decimals-with-up-to-3-decimal-places youdo-4: Which number is less than 0.7? Circle it. a) 0.71 b) 0.698 c) 0.8 d) 0.70 — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: words)
- g4-order-and-compare-any-decimals-with-up-to-3-decimal-places youdo-7: Noor says: “0.8 is less than 0.75 because 8 is less than 75.” Is Noor right? Explain. Yes No — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: chips)
- g4-short-division warm-3: Find the total: 0.50, 0.25, 0.25 and 0.10. — not two amounts (now: pic)
- g4-subtract-decimals-with-different-numbers-of-decimal-places ido-2: Tiny says: “I cannot find 7.2 − 2.27. There are no hundredths counters.” Is Tiny right? True False 7.2 − 2.27  — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: words)
- g4-subtract-decimals-with-different-numbers-of-decimal-places wedo-1: Sami says: “7.6 − 2.38 = 5.38.” Circle True or False. Explain why. True False 7.60 − 2.38 = □ — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: words)
- g4-subtract-decimals-with-different-numbers-of-decimal-places wedo-2: Which is set out correctly for 7.289 − 5.72? Circle the letter A or B. — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: words)
- g4-subtract-decimals-with-different-numbers-of-decimal-places youdo-3: Find 8 − 3.65. Circle the answer. a) 5.35 b) 4.35 c) 5.65 d) 4.45 — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: hops)
- g4-subtract-decimals-with-different-numbers-of-decimal-places youdo-4: Circle all the calculations with the answer 2.5. a) 5 − 2.5 b) 4.75 − 2.2 c) 3.9 − 1.4 d) 7.5 − 5 — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: hops)
- g4-subtract-decimals-with-different-numbers-of-decimal-places youdo-6: A bag of marbles has a mass of 54.3 g. 2 marbles come out. They are 7.2 g and 14.54 g. What is the mass of the — more than one box (now: words)
- g4-subtract-decimals-with-different-numbers-of-decimal-places youdo-7: Tiny says: “4.9 − 3.84 = 1.14.” Circle True or False. Explain why. True False because — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: hops)
- g4-subtract-decimals-with-the-same-number-of-decimal-places wedo-1: Tiny works out 15.76 − 6.49. Tiny lines up the last digits. Is Tiny right? Explain why. Yes No — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: words)
- g4-subtract-decimals-with-the-same-number-of-decimal-places wedo-3: Find 6.3 − 2.5. Circle the answer. a) 3.8 b) 4.2 c) 3.2 d) 4.8 — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: hops)
- g4-subtract-decimals-with-the-same-number-of-decimal-places youdo-5: Circle True or False for each one. 1 tenth = 10 hundredths True False 4.6 − 1.9 = 3.3 True False 5.0 − 2.4 = 2 — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: hops)
- g4-subtract-decimals-with-the-same-number-of-decimal-places youdo-6: Dora walks 5.62 km. Ron walks 3.25 km. How much further does Dora walk? How far do they walk in total? ___ km  — not two amounts (now: eq)
- g4-subtract-decimals-with-the-same-number-of-decimal-places youdo-7: Tiny says: “6.4 − 2.7 = 4.3.” Is Tiny right? Explain why. Yes No — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: hops)
- g4-thousandths-as-decimals youdo-2: Complete. 0.5 + 0.06 + 0.008 = □ 0.004 + 0.3 = □ — more than one box (now: hops)
- g4-thousandths-as-decimals youdo-5: Complete the expanded form of 7.462. Then write 7.462 in words. 7.462 = 7 × 1 + 4 × 1⁄10 + □ × 1⁄100 + □ × 1⁄1 — a fraction (now: groups+hops)
- g4-thousandths-as-decimals youdo-7: Amir says: “0.504 = 0.5 + 0.004.” Noor says: “0.504 = 0.4 + 0.104.” Who is right? Explain. Amir Noor both — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: hops)
- g4-thousandths-on-a-place-value-chart youdo-3: Partition 0.235 in 2 ways. Complete. 0.235 = 0.2 + 0.03 + □ 0.235 = 0.2 + □ + 0.015 — more than one box (now: hops)
- g4-use-known-facts-to-add-and-subtract-decimals-within-1 exit-0: I know 56 + 12 = 68. Use it to add. 0.56 + 0.12 = □ — more than one calculation (now: hops)
- g4-use-known-facts-to-add-and-subtract-decimals-within-1 exit-1: Add. Think: tenths with tenths. 0.5 + 0.12 = □ — a mental strategy lesson (now: hops)
- g4-use-known-facts-to-add-and-subtract-decimals-within-1 ido-0: I know 3 + 4 = 7. Use it to add. 3 tenths + 4 tenths = □ tenths 0.3 + 0.4 = □ — more than one box (now: words)
- g4-use-known-facts-to-add-and-subtract-decimals-within-1 ido-1: I know 34 + 15 = 49. Use it to add. 0.34 + 0.15 = □ — more than one calculation (now: words)
- g4-use-known-facts-to-add-and-subtract-decimals-within-1 ido-2: I know 56 − 12 = 44. Use it to subtract. 0.56 − 0.12 = □ — more than one calculation (now: words)
- g4-use-known-facts-to-add-and-subtract-decimals-within-1 wedo-0: I know 2 + 6 = 8. Use it to add. 0.02 + 0.06 = □ — more than one calculation (now: words)
- g4-use-known-facts-to-add-and-subtract-decimals-within-1 wedo-1: Complete the part-whole model. 0.8 − 0.3 = □ — a mental strategy lesson (now: words)
- g4-use-known-facts-to-add-and-subtract-decimals-within-1 wedo-2: Tiny says: “0.15 + 0.4 = 0.19.” Circle True or False. Explain. True False 0.15 + 0.4 = □ — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: hops)
- g4-use-known-facts-to-add-and-subtract-decimals-within-1 wedo-3: Add. Exchange 10 hundredths for 1 tenth. 0.14 + 0.36 = □ — a mental strategy lesson (now: words)
- g4-use-known-facts-to-add-and-subtract-decimals-within-1 youdo-0: I know 5 + 3 = 8. Use it to add. 5 tenths + 3 tenths = □ tenths 0.5 + 0.3 = □ — more than one box (now: hops)
- g4-use-known-facts-to-add-and-subtract-decimals-within-1 youdo-1: I know 23 + 41 = 64. Use it to add. 0.23 + 0.41 = □ — more than one calculation (now: words)
- g4-use-known-facts-to-add-and-subtract-decimals-within-1 youdo-2: I know 9 − 4 = 5. Use it to subtract. 9 hundredths − 4 hundredths = □ hundredths 0.09 − 0.04 = □ — more than one box (now: hops)
- g4-use-known-facts-to-add-and-subtract-decimals-within-1 youdo-3: Subtract. 0.67 − 0.25 = — a mental strategy lesson (now: hops)
- g4-use-known-facts-to-add-and-subtract-decimals-within-1 youdo-4: 0.45 + 0.3 = ? Circle it. a) 0.48 b) 0.75 c) 0.18 d) 7.5 — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: words)
- g4-use-known-facts-to-add-and-subtract-decimals-within-1 youdo-5: Circle all the sums that equal 0.6. 0.2 + 0.4 0.25 + 0.35 0.51 + 0.1 0.3 + 0.03 — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: hops)
- g4-use-known-facts-to-add-and-subtract-decimals-within-1 youdo-6: A bottle has 0.75 L of juice. Sara drinks 0.2 L. Then Ali drinks 0.15 L. How much juice is left? □ L — not two amounts (now: eq+eq)
- g4-use-known-facts-to-add-and-subtract-decimals-within-1 youdo-7: Ron says: “I know 63 − 1 = 62, so 0.63 − 0.1 = 0.62.” Circle True or False. Explain. True False 0.63 − 0.1 = □ — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: words)
- g5-add-and-subtract-decimals youdo-3: Find 4.5 + 2.35. Circle the answer. a) 6.85 b) 2.80 c) 6.4 d) 68.5 — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: eq)
- g5-add-and-subtract-decimals youdo-5: Tiny says: “11.84 − 5.3 = 11.31.” Is Tiny correct? Explain. Yes No 11.84 − 5.3 = □ — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: eq)
- g5-add-and-subtract-decimals youdo-6: Plank A is 0.56 m. Plank B is 1.12 m. Plank C is 0.145 m shorter than plank B. What is the total length of all — more than one box (now: eq+eq)
- g5-calculate-with-metric-measures exit-1: A ribbon is 296 cm long. Ali cuts off 1.75 m. How long is the piece that is left in cm? □ cm — not two amounts (now: chips)
- g5-calculate-with-metric-measures wedo-1: A bottle has 1 L of water. Sara pours out 250 mL. Then Sara pours out 0.5 L. How much water is left? Draw a ba — not two amounts (now: hops)
- g5-calculate-with-metric-measures youdo-5: Find the total of 1.2 kg and 800 g. Circle it. a) 2 kg b) 1,208 g c) 9.2 kg d) 2,000 kg — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: choice)
- g5-divide-by-a-decimal youdo-7: Sara has QR 5. She buys a pen for QR 2.20. She spends the rest on stickers. A sticker costs QR 0.35. How many  — more than one box (now: eq)
- g5-mental-calculations-and-estimation youdo-3: Work out QR 10 − QR 5.99. Count on. QR 5.99 → QR 6 is □ QR 6 → QR 10 is □ QR 10 − QR 5.99 = □ — more than one box (now: chips)
- g5-multiply-and-divide-decimals-in-context youdo-3: 4 cans of paint cost QR 19.80. Which calculation finds the cost of 1 can? Circle it. a) 19.80 × 4 b) 19.80 ÷ 4 — not a plain + or − (a choice, a claim, a missing digit, × or ÷) (now: eq)
- g5-multiply-decimals-by-decimals youdo-5: Ribbon costs QR 2.40 for 1 m. Ella buys 1.5 m. She pays with QR 5. How much change does she get? Cost: QR □ Ch — more than one box (now: column)
- g5-multiply-decimals-by-integers youdo-7: A jar of dates has a mass of 3.25 kg. A shop has 4 jars and 1 bag of rice of 2.5 kg. Find the total mass. 4 ja — more than one box (now: eq)
- g5-order-fractions-decimals-and-percentages youdo-2: Circle all the amounts that are less than 1 half. 0.45 51% 2⁄5 0.6 9% — a fraction (now: words)
- g5-order-fractions-decimals-and-percentages youdo-7: Ali eats 1 fourth of a cake. Bea eats 0.3 of it. Cal eats 20%. Who eats the most? What percent is left? ___ ea — not two amounts (now: hops)
- g5-place-value-integers-and-decimals youdo-3: Complete. 36.205 = 30 + 6 + □ + 0.005 8.47 = 8 + □ + □ — more than one box (now: hops)
- g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form ido-2: Write the number. 5 + 0.3 + 0.008 = □ — three amounts (now: words)
- g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form wedo-3: Write the number. 6 + 0.04 + 0.009 = □ — three amounts (now: words)
- g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form youdo-2: Write the number. 3 + 0.4 + 0.06 = □ — three amounts (now: hops)

## On the column Steps

- g4-add-decimals-with-different-numbers-of-decimal-places exit-0: Add. Use the column method. 2.36 + 1.9 = □
- g4-add-decimals-with-different-numbers-of-decimal-places exit-1: Add. Use the column method. 0.59 + 11.9 = □
- g4-add-decimals-with-different-numbers-of-decimal-places ido-0: Add. Line up the decimal points. 1.4 + 2.53 = □
- g4-add-decimals-with-different-numbers-of-decimal-places ido-1: Add. Write a placeholder 0. 1.6 + 5.32 = □
- g4-add-decimals-with-different-numbers-of-decimal-places ido-2: Add. Exchange when a place has 10 or more. 8.95 + 4.1 = □
- g4-add-decimals-with-different-numbers-of-decimal-places pre-1: 3.51 + 1.36 = □
- g4-add-decimals-with-different-numbers-of-decimal-places wedo-0: Add. Line up the decimal points. 3.02 + 1.6 = □
- g4-add-decimals-with-different-numbers-of-decimal-places wedo-2: Add. Write a placeholder 0. 14.82 + 3.7 = □
- g4-add-decimals-with-different-numbers-of-decimal-places youdo-0: Add. Line up the decimal points. 2.4 + 3.45 = □
- g4-add-decimals-with-different-numbers-of-decimal-places youdo-1: Add. Write a placeholder 0. 4.7 + 2.15 = □
- g4-add-decimals-with-different-numbers-of-decimal-places youdo-2: Add. Write a placeholder 0. 6.15 + 13.8 = □
- g4-add-decimals-with-different-numbers-of-decimal-places youdo-3: Use the column method. 0.591 + 1.73 =
- g4-add-decimals-with-different-numbers-of-decimal-places youdo-5: A bus drives 72.5 km. Then it drives 103.64 km. Find the total distance. □ km
- g4-add-decimals-with-the-same-number-of-decimal-places exit-0: Add. Use the column method. 4.45 + 3.78 = □
- g4-add-decimals-with-the-same-number-of-decimal-places ido-0: Add. Line up the decimal points. 4.45 + 3.21 = □
- g4-add-decimals-with-the-same-number-of-decimal-places ido-1: Add. Exchange when a place has 10 or more. 0.85 + 0.26 = □
- g4-add-decimals-with-the-same-number-of-decimal-places ido-2: Add. Exchange when a place has 10 or more. 7.75 + 2.46 = □
- g4-add-decimals-with-the-same-number-of-decimal-places wedo-0: Add. Line up the decimal points. 5.67 + 2.58 = □
- g4-add-decimals-with-the-same-number-of-decimal-places wedo-1: Add. Line up the decimal points. 8.95 + 4.43 = □
- g4-add-decimals-with-the-same-number-of-decimal-places wedo-3: A book costs QR 5.75. A game costs QR 11.20. Find the total cost. QR □
- g4-add-decimals-with-the-same-number-of-decimal-places youdo-0: Add. Line up the decimal points. 5.3 + 2.5 = □
- g4-add-decimals-with-the-same-number-of-decimal-places youdo-1: Add. Line up the decimal points. 6.03 + 3.91 = □
- g4-add-decimals-with-the-same-number-of-decimal-places youdo-2: Add. Exchange when you need to. 2.37 + 1.46 = □
- g4-add-decimals-with-the-same-number-of-decimal-places youdo-3: Use the column method. 6.37 + 6.26 =
- g4-add-decimals-with-the-same-number-of-decimal-places youdo-4: Use the column method. 3.14 + 5.78 =
- g4-decimal-sequences pre-1: 8.9 + 0.4 = □
- g4-measurement-word-problems-distance-time-mass-money-and-capacity ido-2: A notebook costs QR 4.50. A pen costs QR 2.25. Find the total cost. QR □
- g4-measurement-word-problems-distance-time-mass-money-and-capacity wedo-2: Ali has QR 10. Ali buys juice for QR 3.75. Find the change. QR □
- g4-subtract-decimals-with-different-numbers-of-decimal-places exit-0: Find 8.4 − 2.15. Complete the column method.
- g4-subtract-decimals-with-different-numbers-of-decimal-places exit-1: Find the answer. 9.5 − 3.82 =
- g4-subtract-decimals-with-different-numbers-of-decimal-places ido-0: Find 6.73 − 1.3. Write the placeholder 0 first.
- g4-subtract-decimals-with-different-numbers-of-decimal-places ido-1: Find 3.18 − 1.6. Exchange 1 one for 10 tenths.
- g4-subtract-decimals-with-different-numbers-of-decimal-places pre-0: 8.6 − 4.3 = □
- g4-subtract-decimals-with-different-numbers-of-decimal-places wedo-0: Find 5.36 − 1.2. Complete the column method.
- g4-subtract-decimals-with-different-numbers-of-decimal-places wedo-3: Ali has a QR 10 note. Ali buys a book. The change is QR 5.55. How much does the book cost? The book costs QR □
- g4-subtract-decimals-with-different-numbers-of-decimal-places youdo-0: Find 5.36 − 3.5. Complete the column method.
- g4-subtract-decimals-with-different-numbers-of-decimal-places youdo-1: Find 4.7 − 1.35. Complete the column method.
- g4-subtract-decimals-with-different-numbers-of-decimal-places youdo-2: Find 9.59 − 1.8. Complete the column method.
- g4-subtract-decimals-with-the-same-number-of-decimal-places exit-1: Ali has QR 4.50. He spends QR 1.75. How much is left? QR □
- g4-subtract-decimals-with-the-same-number-of-decimal-places pre-2: 6.4 − 3.1 in columns
- g4-subtract-decimals-with-the-same-number-of-decimal-places wedo-2: Mona has QR 5.00. She buys a pen for QR 2.36. How much money is left? QR □
- g4-subtract-decimals-with-the-same-number-of-decimal-places youdo-2: 0.8 − 0.5 =
- g4-thousandths-on-a-place-value-chart wedo-1: Find 5.63 + 8.19. 5.63 + 8.19 = □
- g5-add-and-subtract-decimals exit-0: 12.25 + 3.09 =
- g5-add-and-subtract-decimals exit-1: Find 12.25 − 3.09. Where did you exchange? 12.25 − 3.09 = □
- g5-add-and-subtract-decimals ido-0: Find 2.5 + 3.16 on the place value chart. 2.5 + 3.16 = □
- g5-add-and-subtract-decimals ido-1: Find 3.18 − 1.6. Exchange 1 one for 10 tenths. 3.18 − 1.6 = □
- g5-add-and-subtract-decimals wedo-0: Find 6.73 − 1.3 on the place value chart. 6.73 − 1.3 = □
- g5-add-and-subtract-decimals wedo-1: Line up the points. Find the sum. 15.027 + 9.58 = □
- g5-add-and-subtract-decimals wedo-2: A bottle holds 1.5 L of water. Sara drinks 0.65 L. How much water is left? 1.5 − 0.65 = □ L
- g5-add-and-subtract-decimals youdo-0: Use the place value chart. 12.35 + 4.12 = ? 12.35 + 4.12 = □
- g5-add-and-subtract-decimals youdo-1: Use the place value chart. 18.62 − 4.31 = ? 18.62 − 4.31 = □
- g5-add-and-subtract-decimals youdo-2: Use the place value chart. 6.48 + 2.35 = ? Make an exchange. 6.48 + 2.35 = □
- g5-add-and-subtract-decimals youdo-4: 23.42 − 1.06 =
- g5-area-of-any-triangle warm-2: 6.2 − 2.5 = □
- g5-consolidation-of-arithmetic wedo-1: Find the value. 7.5 − 2.38 =
- g5-consolidation-of-arithmetic youdo-6: Find the value. 6.4 + 2.75 =
- g5-equivalent-fractions-decimals-and-percentages warm-3: 5.2 − 1.7 = □
- g5-multiply-fractions-by-integers warm-2: 3.45 + 1.2 = □
- g5-numbers-to-10000000 warm-3: QR 4.75 + QR 2.50 = QR □
- g5-place-value-integers-and-decimals warm-3: QR 2.50 + QR 1.25 = □
- g5-place-value-within-1 warm-3: 0.3 + 0.4 = □
- g5-problem-solving-across-strands pre-1: 5.00 − 1.75 = □
- g5-problem-solving-across-strands youdo-0: Ali has QR 20. He buys a pen for QR 4.75. How much is left? QR □
- g5-reason-from-known-facts warm-3: QR 5.00 − QR 1.75 = □
- g5-reasoning-tasks pre-0: 0.5 + 0.25 = □
- g5-volume-of-a-cuboid warm-3: 3.25 − 1.1 = □
