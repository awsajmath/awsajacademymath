# L5 Write it brief: count-money (how much money, how many coins make an amount, coins that make an amount)

The Write it text for counting Qatari money. Students are ELL and SPED, K-5, so every line is short, plain and mathematically correct. The words follow L6's See it for this type (cpa_types.js count-money template): the money drawn biggest first with the total so far under each (notes first, then the coins in dirhams, "Exchange 100 dh for QR 1" when the coins reach 100 dh); a number line of equal jumps for "how many 25 dh coins make QR 1"; an empty bar to fill, the biggest coin that fits first, for making an amount. Make it is play money sorted biggest first, touched and counted on.

Currency: riyals and dirhams in story words, QR beside a price or amount ("QR 15", "QR 6 and 21 dh"), dirhams (dh) are hundredths of a riyal (100 dh = QR 1). The So line uses the card key's form ("16 dirhams", "25 dh", "QR 16 and 15 dh", "6 riyals and 66 dirhams", "QR 15.90").

## Input and output
- Problem list: the L6 template's problems (lessons/_kit/handoff/l6/types/count-money.md, 203 problems in 108 lessons) plus the non-quick problems of the 12 core lessons (k-count-in-coins, g1-count-money-notes-and-coins, g1-count-money-pence, g1-count-money-pounds-and-pence, g1-count-money-pounds-notes-and-coins, g1-make-a-pound, g1-choose-notes-and-coins, g1-make-the-same-amount, g2-pounds-and-pence, g2-convert-pounds-and-pence, g3-pounds-tens-ones-and-pence, g3-convert-between-pounds-and-pence): 308 problems, 23 already had entries (k-count-in-coins and a few Warm-ups from the count-sequence pass), so 285 are new.
- Output per lesson: lessons/steps-write/<slug>.json, { "<q>": { goal, steps, why, say, answer, note? } }.
- Work folder: /home/claude/l5work/count-money/ (sel.json the list; drafts/lib.py reads the money from the words, else from the L6 See it picture, and checks it against the key; total.py the builder; h.py how many / to dirhams / to riyals / to QR 1; b1-b4.py the entries; fix.py; build.py writes out/).

## How much money (total)
- Coins only, mixed: "Start with the biggest coin: 25 dh." / "Count on: 35, 40, 41 dh." / "So the total is 41 dh."
- One kind: "Count the 5 dh coins in 5s: 5, 10, 15, 20 dh." / notes "Count the notes in 10s: QR 10, QR 20, QR 30."
- Notes and coins: "Count on the notes: QR 10, QR 15." / "Then count on the coins in dirhams: 50, 100, 110, 115 dh." / "That is 115 dh. Exchange 100 dh for QR 1: QR 1 and 15 dh." / "So the total is QR 16 and 15 dh."
- Write it 2 ways: "Write it 2 ways: 100 dh is QR 1." / "So the total is QR 2 and 66 dh, or 266 dh."
- Decimals (G3): "QR 3 and 45 dh. The dirhams go after the point: 3.45."
- why: the sum ("25 + 10 + 5 + 1 = 41 dh.") or "The notes make QR 15 and the coins make 115 dh, and 100 dh is QR 1." say: "Biggest first." / "Count on: 25, 35, 40, 41." / "It is 41 dh."

## How many coins make an amount (equal jumps)
"QR 1 is 100 dh." / "Count in 25s to 100: 25, 50, 75, 100." / "That is 4 jumps of 25." / "So 4 coins of 25 dh make QR 1." Why: "4 × 25 = 100 dh."

## Make an amount (fill the bar)
"Start with the biggest coin that fits: 25 dh." / "35 is 10 more: add a 10 dh coin." / "Check: 25, 35." / "So circle 25 dh and 10 dh." Two ways: one line per way, the last way in the So line. "Use 3 coins": count the coins in the check line.

## Other kinds in the core lessons (written by hand)
How much more makes QR 1 (to the next ten, then tens to 100: "Jump 8 to the next ten: 40." / "Jump in tens from 40 to 100: 60." / "Add the jumps: 8 + 60 = 68."), convert ("QR 1 is 100 dh, so QR 3 is 300 dh." / "Add the dirhams: 300 + 52 = 352."; "Split 718: 700 + 18." / "700 dh is QR 7. 18 dh stays."), missing note (look at the riyals), the coin or note worth the most (read the values; size does not tell the value), who has more (count each, compare the riyals first), sets A / B / C (count each set; totals from the key or guide, with a note), True / False and Tiny (the check, then "So circle False. ..."), add in columns ("Exchange 10 ones for 1 ten"), the hundred square and the place value chart (riyals tens and ones, dirhams tens and ones).

## QC (done for every entry)
Every total built from money that sums to the card key (the words first, then the L6 See it picture); empty Exit keys worked out from the guide's counts, with a note; the rest written by hand and checked one by one against the key. check_write rules, cw.py and chain.py clean (0 chain errors; cw.py's chained-sum flags are false positives). Only the last step starts with "So"; no So line over 15 words, no other step over 17; say chunks at most 7 words. US spelling, no em dashes, "exchange" only.
