# L5 Write it brief: quick-fact (one bare + or − fact in a Warm-up or Check box)

The Write it text for the quick facts: one + or − fact within 20 (8 + 7, 12 − 5), tens facts whose numbers are whole tens, hundreds, thousands or ten thousands and whose fact in those units is within 20 (40 + 30, 180 − 60, 3,000 + 1,000), and K stories that use only the fact's numbers ("4 balls. Take away 1. 4 − 1 ="). Students are ELL and SPED, K-5, and see these in quick mode (See it + Write it), so every entry is SHORT.

## Input and output
- Problem list: the L6 template's problems, lessons/_kit/handoff/l6/types/quick-fact.md (403 problems in 280 lessons: K 75, G1 212, G2 94, G3 10, G4 9, G5 3). There are no core lessons for this type.
- 35 of them already had a Write it entry from earlier passes (make-10, number bonds, times tables Warm-ups). They are kept, apart from 2 whose route fights the See it picture (g2-the-4-times-table warm-0 started 8 + 9 at 8, the picture starts at 9; g2-the-2-4-and-8-times-tables pre-1 counted on 6 from 6, the picture makes 10).
- Output per lesson: lessons/steps-write/<slug>.json, { "<q>": { goal, steps, why, say, answer, note? } }, bare problem ids as keys.

## Format
1. goal: "We find: 8 + 7 = ?" (the house form for bare facts). Never the answer.
2. steps: 2 to 4 working lines then the So line ("So 8 + 7 = 15."). Max about 12 words a line. The answer shows up only in the line that finds it, right before the So line.
3. why: one line for THIS fact ("We made 10 first. 10 and 5 make 15."). For subtraction add the think-addition check ("Check: 7 + 5 = 12.").
4. say: 2 to 4 chunks, max 7 words (numbers and signs count), plain, no rhymes.
5. answer: "8 + 7 = 15." (the same as the So line).
6. US spelling, no em dashes, "exchange" never swap, regroup, trade, borrow or carry (no quick fact needs it).

## One strategy per fact: the See it's strategy (cpa_types.js quick-fact template)
| fact | See it | Write it |
|---|---|---|
| K add | counters: red, blue, count them all | "Count the red counters: 4." / "Keep counting the blue: 5, 6, 7." |
| K take away | counters, n go away, count the ones left | "Count the counters: 6." / "Take away 2." / "Count the counters left: 1, 2, 3, 4." |
| K stories | same pictures | the story's nouns and verb ("Count the balls: 6." / "Cross out 1."); "Count on from 7" cards keep count on |
| G1+ add, sum 10 or less | ten frame, start at the bigger number, count on | "Start at 6, the bigger number." / "Count on 3: 7, 8, 9." |
| G1+ add across 10 | number line: jump to make 10, then the rest | "Start at 8." / "8 and 2 make 10. 7 is 2 and 5." / "10 and 5 more is 15." |
| 10 + n | one full ten and n more | "10 is one full ten." / "Add 3 more ones." / "1 ten and 3 ones is 13." |
| teen + n (no new ten past 20) | "16 is 10 and 6. Think 6 + 4." | "16 is 10 and 6." / "Think 6 + 4 = 10." / "10 and 10 make 20." |
| G1+ take away from 10 or less | ten frame, take away, count what is left | "Show 9 on the ten frame." / "Take away 4." / "Count what is left: 1, 2, 3, 4, 5." |
| teen − n, no ten crossed (and 20 − n) | "18 is 10 and 8. Think 8 − 6." | "18 is 10 and 8." / "Think 8 − 6 = 2." / "10 and 2 make 12." |
| teen − n, a ten crossed | number line back to 10, then the rest | "Start at 12." / "Jump back 2 to 10. 5 is 2 and 3." / "10 − 3 = 7." |
| teen − 10 / teen − teen | take away the full ten / jump back 10 then the rest | "Take away the full ten." / "Jump back 10 to 8." "Jump back 2 more to 6." |
| + 0, − 0 | 0 means none | "Add 0. Nothing joins." |
| tens facts | "40 is 4 tens. 30 is 3 tens. Think 4 + 3." | "40 is 4 tens. 30 is 3 tens." / "Think 4 + 3 = 7." / "7 tens is 70." (hundreds, thousands, ten thousands the same; 180 − 60 is 18 tens − 6 tens) |

Doubles get "6 + 6 is a double." in the Why but follow the same route as any other fact. Bonds to 10 get "7 and 3 make 10. They fill the ten frame."

## QC (done for every entry)
Every number worked again from the parsed fact and checked against the card key (403 of 403 keys agree, none empty). check_write.py, cw.py and chain.py: clean apart from the known comma false positive ("1,000 − 600" read as "000 − 600"). Word counts: no step over 12 words, no say chunk over 7. Answer not in the goal or the early lines (the only hits are facts where a given number equals the answer, 10 − 5, 16 − 8, 15 − 5).
