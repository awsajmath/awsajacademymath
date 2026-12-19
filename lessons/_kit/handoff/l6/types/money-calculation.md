# money-calculation: the problems (L6 type 27)

169 problems in 70 lessons after the design check fixes (19 Dec; built as 172 from e0b292aa59): G1 54, G2 50, G3 43, G4 11, G5 11 (K 0). Modes: line 76, quick 50, full 27, pill 16.
Kinds: total 57, change 26, diff 18, columns 12, subtract 10, left 7, total-change 6, times-change 6, times 6, take-away 5, missing 5, total-left 3, gain-left 3, share 2, times-left 2, diff-back 1.
CATALOG.md counted about 277 money problems; the rest are declined (below) or already typed by count-money and other types (the template sits above the TYPES 1-10 marker, so it only sees problems no earlier type takes). The dump diff shows only untyped -> money-calculation.

## Rules
- Amounts are read from the words: "QR 3 and 45 dh", "QR 3.45", "QR 12", "45 dh", "1,000 dh". A price only on the card's price tag picture (a book with "QR 6 and 75 dh") is read from the picture when the words have none.
- Amounts are written as the card writes them (QR 5.00 stays QR 5.00); "riyals" only in story words; dh = hundredths of a riyal.
- Make it: play money (QR notes and dirham coins, biggest first, at most 12 pieces a row). Totals: put each amount down, notes together, coins together, "100 dh or more? Exchange 100 dh for a QR 1 note." Change, what is left and differences: put down the smaller amount (the price, the money spent) and count up with coins to the next riyal, then notes, to the money paid; "Count the money you added."
- See it: totals get a bar model (parts, whole "?") and "Add the riyals: QR 3 + QR 1 = QR ☐." then "Add the dirhams". Count up gets an empty number line with the stops (next riyal, whole riyals, then the dirhams; dirham-only amounts: next 10 dh, next 100 dh) and an empty box on each jump; "Add the jumps." Two-step stories (buy 2 things and pay, buy 3 of the same and pay) get a bar model with the money paid as the whole.
- "in columns": the column method with QR 1 notes, 10 dh and 1 dh coins, and "Exchange 1 from the next column for 10".
- "Count back on the number line": take away the riyals, then the dirhams, landing in empty boxes.
- No step names the answer; no step starts with So; "exchange" only; US spelling; no em dashes. "Circle the answer" cards end "Find your answer in the list. Circle it."
- Quick (Warm-up, Check): one See it step ("Count up from QR 7 to QR 20: QR 10, then QR 20. Add the jumps.").

## Design check fixes (19 Dec, /tmp/review-money/REPORT.md, 26 faults)
- New kind subtract (10): "Subtract the money" and "left" stories where both amounts have riyals and the bigger one has dirhams: put down the bigger amount (QR 1 notes, 10 dh and 1 dh coins when 12 pieces or fewer), take away the riyals in notes, "Not enough dirhams. Exchange a QR 1 note for 100 dh in coins." in its own step, take away the dirhams in coins. See it: bar model (whole, one part, ?), the exchange line ("20 dh is less than 50 dh. Exchange QR 1 for 100 dh: QR 5 and 120 dh."), subtract the riyals, subtract the dirhams. Count up stays where the card says count on, count up or difference, and where the bigger amount is whole riyals.
- New kind take-away (5): dirhams only or riyals only with no exchange ("50 dh − 20 dh", "QR 7 − QR 3", g1-calculate-with-money wedo-2): one piece a digit (five 10 dh coins), take away, jump back on the line.
- Count up: the two-step stories name the stops ("Add 1 dh coins to make 40 dh." ...) instead of "Use coins to the next riyal, then notes", and draw the count-up line from an empty box; dirham jumps of 100 dh or more get an exchange step (g3-solve youdo-3); 20 dh to 50 dh says "Add 10 dh coins"; QR 0.45 to QR 1 stops at QR 0.50 with "QR 0.45 is 45 dh." first; "the money at the start" when the story says has.
- Totals: one part a sentence when a part has riyals and dirhams; "the 3 amounts" for 3 parts; chained frames ("25 + 32 = _ + 19 =") add the first two, then the next; See it boxes carry their unit (QR ☐, ☐ dh, QR ☐ and ☐ dh); "2 notes of QR 10" counted first (g1-two-step wedo-0); gain-left second line "Take away QR 17 from that total."
- Quick totals: "biggest amount" for 3 or more, no "bigger" on a tie; "Add the tens, then the ones" (hundreds too) when the amount counted on is past 10, not one coin, and has 2 digits that are not 0; coin totals show the coins in a row.
- Columns: take away by digits ("Take away 7 coins of 10 dh, then 3 notes of QR 1."), one exchange a step; See it "Add the ones, then the tens." plus one exchange line naming what is exchanged (only when it happens).
- Share: piles, exchange the big notes, share the notes, exchange the coins, share the coins: one idea a step.
- Pictures: past 6 pieces a row or 4 rows, one row and "Picture 8 rows like this."; put-together pictures dropped past 12 pieces; 6 or more equal bar parts label the first part and get a bracket "8 parts"; equal parts one color; number lines with 2-row labels 240 tall.
- Claims: unclaimed g1-calculate-with-money ido-1 (who has more), g3-related-facts wedo-3 (past QR 100), g3-one-step youdo-6 (times sentence to write), the 3 decimal column problems (g4-add/subtract-decimals), and g2-subtract-1s-across-a-10 youdo-6 (take away twice; belongs to the subtract lesson). Claimed g1-find-change youdo-3, g2-find-change youdo-4 ("Circle the change"), g2-partition-numbers-to-100 warm-2, g2-the-2-4-and-8-times-tables warm-3 ("Find the total: 10, 10 and 5 dh.").
- Not taken: recommendation 2 (a shop picture after the count-up steps: a new drawing), recommendation 7 (bold serif ☐ lines: the render.js mockup font only, needs a browser check).

## Left out (declined) and why
- Estimates and rounding (g3-estimate-with-money, "about QR", nearest, round and adjust).
- Reasoning: true or false, "says", explain, right or wrong, which, enough, can buy, choose the things.
- Counting coins and notes, lists of coins, "Find the missing note", "Circle 3 coins" (count-money's job).
- Compare: "Who has more", "more than the", multiplicative comparison ("times as").
- Fractions, percents, half, double, per, rates, savings over weeks, budgets, profit.
- Proportion lessons (unit cost and scaling).
- Missing part bar models in the card's picture, "missing", "complete".
- Two prices with counts ("3 pens at QR 2 and 2 books at QR 5"), and stories with 3 or more questions.
- Cost from change ("He gets QR 3 change. How much does the juice cost?").
- Amounts over QR 100 (G4-G5 big numbers, 3-digit riyal warm-ups): a written method, not play money. "Add in columns" for QR 9.99 (too many coins).
- Maha "I need to add / subtract" (g2-make-decisions youdo-4).
- One g1-missing-number item ("dh = QR" frame).

## Doubtful (for the design check)
- g3-related-facts-multiplication-and-division wedo-3 (7 × QR 30) and g3-one-step-multiplication-and-division-word-problems youdo-6 (5 packs × QR 3) are times-table lessons; claimed as money "times" with play money rows.
- G1-G3 Warm-ups like "10 dh + 10 dh + 5 dh + 1 dh =" are claimed as totals ("Start at 10 dh, the bigger amount. Count on ...").
- Decimal hundredths items: g3-make-a-whole-with-hundredths youdo-6 and g4-complements-to-1 youdo-7 (QR 1 − QR 0.45), counted up with coins.
- The one diff-back (g2-subtract-money wedo-0) uses take away in Make it and the count back line in See it.
- Share (QR 50 ÷ 4) says "with QR 2 left over" before exchanging to dirhams; that is a middle number, not the answer.
- Number line labels for long amounts wrap to 2 lines ("QR 6 and / 75 dh").

## Card faults
- None found: every card answer key matched the computed answer (172 of 172 where a key exists).

## Mockups
wrm-l6-l5/mockups/money-calculation/ (24 build; 23 fix-*.png after the design check): totals, change, left, diff, diff-back, columns add and subtract, total-change, times-change, times, share, missing, gain-left, total-left, quick, choose, decimals G4-G5.
