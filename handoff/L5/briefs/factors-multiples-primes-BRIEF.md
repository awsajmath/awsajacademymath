# L5 Write it brief: factors-multiples-primes (factors, multiples, primes, square and cube numbers)

The Write it text for "Find the factors of 24", "Is 4 a factor of 30?", "Circle the multiples of 6", "Is 51 prime?", "Find the common factors of 12 and 18", "the first common multiple of 8 and 12", "6 squared", "4³" and the claims, sorts, trees and stories of the core lessons. Students are ELL and SPED, G2-G5, so every line is short, plain and mathematically correct. The words follow L6's See it for the type (factor pairs found in order, skip counting on a number line, arrays).

## Input and output
- Problem list: the L6 template's problems (lessons/_kit/handoff/l6/types/factors-multiples-primes.md, 109 typed problems; 7 already had entries and were kept: g2-divide-by-3 pre-1, g2-the-2-4-and-8-times-tables wedo-2, g3-11-times-table youdo-4, g3-7-times-table wedo-3, g3-9-times-table wedo-3, g3-the-3-6-and-9-times-tables pre-2 and wedo-2) plus the non-quick problems (not Warm-up or Check) of the 14 core lessons: g3-factor-pairs, g3-use-factor-pairs, g4-factors, g4-multiples, g4-common-factors, g4-common-multiples, g4-prime-numbers, g4-square-numbers, g4-cube-numbers, g5-factors, g5-common-factors, g5-common-multiples, g5-primes-to-100, g5-square-and-cube-numbers. 102 typed + 176 core (139 untyped, 37 times-table-array) = 278 new entries in 40 lessons. Not core here: g5-division-using-factors, g3-multiples-of-3 (only their typed problems are in).
- Output per lesson: lessons/steps-write/<slug>.json, { "<q>": { goal, steps, why, say, answer, note? } }.
- Work folder: /tmp/l5w3/fmp/ (dump.json, sel.json with a kind per problem; lib.py builders; hand1-3.py hand entries; fix.py; build.py merges and runs the QC; drafts/ the output).

## Patterns per kind
- Factors, systematic pairs: "Go in order. Start at 1: 1 × 24 = 24." / "Try 2: 2 × 12 = 24." / "5 does not work. Try 6: 6 × 4 = 24." / "4 is in a pair already. Stop." (or "6 pairs with itself. Write 6 once.") / "So the factors of 24 are 1, 2, 3, 4, 6, 8, 12 and 24." Arrays say rows: "Try 3 rows: 3 rows of 7." Rainbows: "So the arcs join 1 and 28, 2 and 14, 4 and 7."
- Is a a factor of n (a factor divides with no remainder): skip count "Count in 6s: we land on 42 after 7 jumps." or the two facts either side "4 × 7 = 28. 4 × 8 = 32." / "30 ÷ 4 = 7 r 2. There is a remainder." / "So 4 is not a factor of 30."
- Multiples by skip counting (Q2): jumps on the number line "Count in 7s: 7, 14, 21, 28, 35." Is n a multiple: "12 is in the count. Yes." / "16 is between 12 and 18. No."
- Circle all that are (Q1): one verdict per item, then one So line ("So circle 12, 18 and 30.").
- Prime = exactly 2 factors: "Prime means exactly 2 factors." / "Try 2 up to 6. None divides 37 exactly." or "51 = 3 × 17." / "So 37 is prime." 1 is not prime: "1 has only 1 factor. It is not prime." 2 is the only even prime.
- Common factors = in both lists: pairs line and factor list per number, "Ring each number that is in both lists.", "So the common factors of 14 and 21 are 1 and 7." Greatest: "Find the greatest ringed number."
- Common multiples: "Write the multiples of 12 in a row." / "Under them, the multiples of 8." / "Ring the first number in both rows." / "So 24 is the first common multiple of 8 and 12."
- Square numbers as n × n arrays: "6 squared means 6 × 6: 6 rows of 6." then a skip count or known fact, "So 6² = 36."
- Cube numbers: "1 layer is 3 rows of 3: 9." / "There are 3 layers." / "So 3³ = 9 × 3 = 27."
- By hand: factor trees, Venn and Carroll sorts, claims (Tiny is right / not right), odd one out, missing factors, stories (rows of chairs, packs, buses that meet), splitting with factor pairs (16 × 25 = 4 × 4 × 25).

## Class echo and answer
- say: 2-4 chunks, at most 7 words each, no rhymes ("A common factor divides both." / "Ring the ones in both lists." / "Common factors: 1 and 7.").
- answer: one sentence in words that carries every box value ("9: 1, 3, 9, not prime. 11: 1, 11, prime.").

## QC (done for every entry)
build.py: 2-6 steps, only the last starts with "So", no answer before the last step, step and say lengths, goal starts "We find:" / "We decide:", banned words (swap, regroup, trade, borrow, carry, em dash), key numbers in the So line or answer, verdicts and circled numbers against the key, every factor list, common factor, greatest common factor, common multiple, prime verdict and power recomputed by script. 22 flags left, all checked by hand (any-answer keys, explanatory key numbers that sit in the steps, power-check false positives on "4² = 2⁴"). check_write (on the drafts), cw.py and chain.py: clean apart from known false positives (chained "=", 2 × 2 × 2 = 8, comma numbers, decimals).
- Notes: 26 empty Exit keys (answer worked out from the guide) and 3 cards whose data is only in the picture (g4-multiples youdo-7 clues; g4-prime-numbers youdo-5 grid 51-80; g5-primes-to-100 youdo-4 grid 31-50). 13 core cards show their choice lists run together in the dump text ("123458", "2457"); read with the guide and key, no note kept.
