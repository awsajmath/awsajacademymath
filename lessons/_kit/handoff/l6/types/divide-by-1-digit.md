# divide-by-1-digit: the problems (L6 type 22)

196 problems after the Fable design check fixes (18 Dec; 195 at build, 9 claimed, 8 declined; see STATUS.md). At build, modes: line 90, full 50, quick 38, pill 16. Kinds by See it: short division 82, part-whole 43, small (under 10 × the divisor: groups, dealt rows, number line) 30, sharing chart sketch 25, area model 15. Built 18 Dec by the L6 builder from 1351f8fc38. Catalog estimate 331: it also counted times-table facts (times-table-array is HELD and keeps them), 2-digit divisors, decimals and fractions, reasoning cards and multi-step problems, all left out below. No problem changed type and no other type's steps changed (dump diffed against /tmp/pvfix, all 19,798 problems: only untyped → divide-by-1-digit).

## Rules
- Make it, column by column from the biggest place. G2-G3 under 1,000: base ten blocks ("Make 72 with ten rods and cubes.", hundred flats for 3 digits) unless the text or card says counters; G4-G5 and 1,000 and over: place value counters on a Th H T O chart.
- Sharing (the story's words: share, equally, between, into 4 equal pieces, people "Omar and his 2 friends" = 3): a "to share" band and one row per share. "Share the 7 tens into 3 rows, one at a time. 1 ten is left. Exchange it for 10 ones." / "Now there are 13 ones. Share them into 3 rows, one at a time." / "The 1 hundred cannot go into 6 rows. Exchange it for 10 tens." / "There are no ones to share." Ends "Count the blocks (counters) in one row, column by column." plus "The ones left over are the remainder."
- Grouping (holds 8, boxes of 6, seats 6, 8 guests sit at each table, ring groups of 3): "In the hundreds, ring groups of 4." gold rings per column; ends "Count the rings in each column."
- Remainder stories: the question is asked once, as the last Make it step: round up ("needed", "so all go"): "Do the students left over need a minibus?"; drop it ("full", "fill"): "Do the eggs left over fill a box?"; "left over" asks just read the remainder.
- A last column smaller than the divisor: "The 5 ones cannot make a group of 6. They are left over." Grouping in the tens and up: "A ring in the tens is 10 boxes." Small grouping stories: "Count the boxes." (story noun).
- Small (N < 10 × divisor, with a remainder): count out counters (cubes, sticks when the story says), groups of d or dealt into d rows; See it is ringed dots, dots dealt into rows (sharing) or a number line of jumps of d with the gap "left over", whichever the card uses.
- Part-whole: parts given in the text ("Partition 42 into 30 and 12", "Use 456 = 300 + 150 + 6", "800 ÷ 4 = 40 ÷ 4 = ...") are split and shared part by part; parts the student must find are never named ("Split 86 into its place value parts." / "Find the most tens that share equally into 3 groups. That is one part. The rest is the last part."). See it: part-whole model with "÷ d = [ ]" under each part.
- Area model only where the card teaches it: "Draw a rectangle. Write 6 on the side and 158 for the area." / "How many tens of 6 fit in 158? Write that many tens on top. Take it away." / "How many 6s fit in what is left? Write it on top. Take it away." / "Add the parts on top. What is left is the remainder." Pictures keep every box empty.
- Written division (G4-G5, 1,000 and over, or "short division"): bar split into d parts (sharing only), then short division with an empty box over every digit and the place labels above, small gold exchange digits just left of their digit, r box when there is a remainder: "Write 4,914 under the bar and 7 in front." / "4 is less than 7. Leave its box empty. Start with 49." (only then) / "Divide each place by 7, from the left. Write the answer digit above it." / "Write what is left small, just before the next digit." / "A place that cannot share gets a 0." (grouping: "A place with no group gets a 0"). Never "bus stop". No D M S B strip (later job).
- Part-whole with given parts: split picture, then each part shared column by column with its picture and its exchange named.
- G2-G3 See it for sharing: a Tens | Ones chart with d rows, tens as sticks, ones as dots, exchanged pieces crossed out, "Read one row."
- Quick (Warm-up, Check): See it only, one step (short division, sharing chart, dots in rows, or count up in d's).
- Plain written facts ("852 ÷ 4 ="): a Warm-up is claimed in any lesson, a Check in any division lesson. Outside a division lesson: no remainder, no story; a Check with a 1- or 2-digit answer is declined; a full problem only when its words are the bare division ("Find the value of 864 ÷ 4.").
- Number line: the end number in a box below the ticks; jumps not numbered. Quick sharing sketch: empty rows, the number to share above.
- No step gives the answer; no step starts with So (the L5 Write it carries the So line).

## Left out (declined) and why
- times-table-array HOLD: exact facts inside the times tables (48 ÷ 4, 72 ÷ 6, 96 ÷ 8 ...) stay untyped until that type lands.
- Reasoning: Tiny / Mo / Eman says, true or false, agree, explain, circle, compare, which partition, greatest remainder, possible remainders, missing number, "definitely wrong", "find a number from 300 to 330".
- Multi-step (× then ÷, n =, − after ÷, packs then trucks), two problems on one card ("Find the answers. 963 ÷ 3 = 884 ÷ 4 ="), one place at a time / "What goes in the tens place?".
- 2-digit divisors (130 ÷ 40, long division, 2,000 ÷ 250), decimals, fractions, pizza "how much", money (QR, riyals, dh), empty seats.
- Lessons for divide by 10/100, multiples of 10, factors, efficient methods, related facts, link multiplication and division, sharing and grouping, divide by 1 and itself (the lesson id test), stories outside division lessons (bar charts, volume, percent, angles).

## Doubtful (kept)
- "3 friends share 36 dates" and "4 teachers share 48 pencils" (G2, exact 12): times-table facts written as stories in a division lesson; claimed because times-table-array does not match stories.
- G5 warm-ups in non-division lessons ("Divide848 ÷ 4 =") get the short division quick step.

## Checks
dump.js per grade: /tmp/div/{k,g1,g2,g3,g4,g5}.json; diff script /tmp/div/diff.py (no em dashes, no swap/regroup/trade/borrow/carry, no he/she, no So, no undefined/NaN). Every claimed problem read. Mockups (before/after, 9): /mnt/project-files/wrm-l6-l5/mockups/divide-by-1-digit/. jsdom and resvg only; browser tests not run (no Chromium here).

## Small fixes (18 Dec, L6 fixer)
- Grouping stories: the part-whole See it step says "Find the most tens that make full groups of 6" (was "share equally into 6 groups"); only g3-divide-a-2-digit-number-by-a-1-digit-number-2 youdo-6 (75 eggs, boxes of 6) uses it.
- Short division: "Write N under the division bar and d in front." only where the same problem draws a bar model ("Draw a bar for N", sharing words; 36 problems); elsewhere "under the bar".
