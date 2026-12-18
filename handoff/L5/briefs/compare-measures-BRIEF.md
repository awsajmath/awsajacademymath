# L5 Write it brief: compare-measures (compare and order lengths, heights, masses, capacities and volumes)

The Write it text for "Circle the longer pencil", balance scales, "The apple balances 3 cubes ...", "Write <, > or =. 3 L 300 mL", "Order the lengths", water lines in glasses, cups that fill a container, G4 cube shapes, and the core comparing lessons' full / empty, claim, draw and reading problems. Students are ELL and SPED, mostly K-G2, so every line is short, plain and concrete. The words follow L6's See it (cpa_types.js compare-measures template): line up from the same start or stand on the same floor; on a balance down is heavier, up is lighter; count the cubes or cups; read each scale or jug; same unit first when units differ; "The open side faces the greater one".

## Input and output
- Problem list: the L6 template's problems (lessons/_kit/handoff/l6/types/compare-measures.md, 244 in 81 lessons; 19 already had entries and were kept: g1-partition-numbers-to-100 warm-2, g1-the-2-times-table warm-2, g2-equivalent-masses-kilograms-and-grams ido-0, g3-measure-in-kilometres-and-metres youdo-5, g4-convert-units-of-length youdo-5, 9 in g2-metres-centimetres-and-millimetres, 5 K Warm-ups) = 225, plus the non-quick problems with no entry of the 14 core lessons = 99 (all untyped): k-compare-lengths-and-heights 5, k-compare-mass 9, k-heavier-and-lighter 10, k-compare-capacity 3, k-compare-volume 8, k-full-and-empty 13, g1-compare-lengths-and-heights 4, g1-order-lengths-and-heights 4, g1-compare-mass 8, g1-compare-volume-and-capacity 8, g2-compare-lengths 5, g2-compare-mass 4, g2-compare-capacity-and-volume 8, g4-compare-volume 10. 324 new entries in 71 lessons (5 new files).
- Text, keys, guides and L6 steps from a fresh dump.js run on the 81 lessons only (after the main merge).
- Output per lesson: lessons/steps-write/<slug>.json, { "<q>": { goal, steps, why, say, answer, note? } }.
- Work folder: /tmp/l5w6/cm/ (lib.py: place value compare and Class echo from the guide; kinds.py: line-up, balance, cubes, cups, <, > or =, pick and order builders with unit conversion; spec1-5.py: every entry; build.py: checks and drafts).

## Rules
1. Compare words as the cards use them: longer / shorter, taller / shorter, heavier / lighter, holds more / less, greater / smaller capacity, more / less water, full / half full / nearly full / nearly empty / empty, the same mass.
2. Line up: "They start at the same line." or "They stand on the same floor.", "Put your finger on the end (top) of each one." or "Count the cubes in A: 7.", then one verdict ("B goes further.", "A stops first.", "B reaches higher.", "B has the lower top."), then "So circle B. It is longer." Quick Warm-ups and Checks: 3 steps.
3. Balance: "Look at the scale. Down is heavier. Up is lighter." / "The melon side is down." / "The apple side is up." / "So circle the melon. It is heavier." Level: "The scale is level: the same mass." Cubes on a balance: "The cup balances 2 cubes." per thing, "4 is more than 2.", then the So line.
4. Units differ: state the fact, then convert to the smaller unit as L6 does ("1 m = 100 cm." / "2 m is 2 groups of 100 cm: 200 cm."; mixed "1 m 12 cm is 100 cm and 12 cm: 112 cm."; "Half a liter is half of 1,000 mL: 500 mL."). Mixed amounts with the same big part: "The kg are the same: 12 kg." / "Look at the g. Compare the hundreds: 7 and 6."
5. Numbers compared by place value: small numbers "7 is less than 10."; same digit count, the first place that differs ("The tens are the same. Compare the ones: 4 and 7."); different digit counts "1,000 has more digits than 100, so 1,000 is greater."
6. Q1: one verdict per item ("8 cm: 8 is less than 10. No."), then one So line. Order problems convert, then "Order the numbers, shortest first: 98, 109, 112." and the So line with the card's own amounts or letters.
7. Symbols <, >, = only where the card uses them; the So line writes the sign and the sentence ("So write <: 400 mL < 700 mL."); Why "The open side of the sign faces the greater amount."
8. Water: "The glasses are the same." / "Find the water line in A and in B." / "The water in A is higher." Capacity by cups: "Count the cups that fill A: 5." Capacity with no cups (bath, bucket, gallon): "Think: fill the bottle. Pour it into the bath." / "The bottle does not fill the bath."
9. Core kinds by hand: True / False and Tiny claims (the right fact in the So line), level scales and "how many cubes balance", how much heavier (count the extra cubes, then "9 − 3 = 6"), draw more / fewer cubes or a higher / lower water line (answers vary, with a note), full / half full / nearly full / nearly empty / empty, "circle all the words" (one check per word), reading jugs and scales (capacity is the top mark, volume is the water line), G4 volume by counting cubes and by layers, "between 12 and 18", 3 lengths for 24 cm³, measure-your-book differences (answers vary).

## Answer rules
- goal: "We decide: which pencil is longer?" / "We find: <, > or = for 3 L and 300 mL." Never the answer.
- The answer comes only in the So line; only the last step starts with "So"; 2 to 6 steps, 17 words or fewer each.
- answer: one sentence ("B is longer.", "3 L > 300 mL.", "The order is B, A, C.", "False. 1 L = 1,000 mL, so 1 L is more.").
- say: 2 to 4 chunks of 7 words or fewer, from the guide's "Students say" where it fits, ending with a short answer chunk where the guide gives only one.
- No pronouns guessed from names (Sara, Mo, Ali, Huda, Amir, Joud, Badr, Tariq: names only). US spelling, no em dashes.

## QC (done for every entry)
- build.py: step and say counts and lengths, early "So", banned words, pronouns; every key token (letter, sign, number, True / False / Yes / No, compare word) checked against the So line and answer: the only misses are explanation numbers in keys ("1 m (1 m = 100 cm)", "A (7 cubes)") and keys with card text glued on.
- Conversions and verdicts computed by the builders (no hand arithmetic); hand entries checked against the key and guide.
- check_write.py, cw.py and chain.py: clean apart from the known chained-product false positives (4 × 3 × 2 = 24); chain.py only the 4 known errors on main.
- Card faults: guide text is cut off at each "<" sign in 19 problems (listed in STATUS); 3 answer fields start with card text.
- Notes: 70 entries whose numbers (cube, cup, gram, mL or cm counts) are only in the picture, taken from the guide and key; 18 empty Exit keys (answer from the guide); 10 "answers vary" (draw, measure your own book or desk).
