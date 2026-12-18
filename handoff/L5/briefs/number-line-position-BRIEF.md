# L5 Write it brief: number-line-position (read, mark, estimate and label on a number line)

The Write it text for number line problems. Students are ELL and SPED, so every line is short, plain and mathematically correct. The words follow L6's See it for this type (cpa_types.js number-line-position template, nlRead / nlDraw): the ends, the intervals counted as gaps, each interval's worth, then count on to the arrow or the mark. K and G1 count jumps ("Count in 10s: 10, 20, 30."); G2 and up divide ("100 ÷ 10 = 10. Each interval is 10.").

## Input and output
- Problem list: the L6 template's problems (lessons/_kit/handoff/l6/types/number-line-position.md, 207 in 24 lessons; 3 already had Write it entries and were kept: g1-the-2-times-table wedo-1, g2-count-in-50s wedo-4 and youdo-7) plus the non-quick problems of the 18 core lessons with no entry yet (k-the-number-line, -to-20, -to-50, -to-100, k-use-a-number-line-to-20, k-estimate-on-a-number-line-to-20, -to-50, g1-10s-on- and g1-10s-and-1s-on-the-number-line-to-100, g1-estimate-numbers-on-a-number-line, g2-number-line-to-100, -to-1000, g2-estimate-on-a-number-line-to-1000, g3-number-line-to-1000, -to-10000, g3-estimate-on-a-number-line-to-10000, g4-number-line-to-1000000, g5-number-line-to-10000000): 321 problems (204 typed number-line-position, 5 times-table-array, 112 untyped). 30 problems of these lessons already had entries from the count-sequence and add-sub passes and were left alone.
- Output per lesson: lessons/steps-write/<slug>.json, { "<q>": { goal, steps, why, say, answer, note? } }, bare problem ids as keys.
- The numbers come from the card picture (nlRead: ends, step, labels, arrows, boxes) and are checked against the key; where the picture has no line data the guide's How to do it gives them.

## The interval (every kind starts here unless the card gives it)
- Asked for ("Each interval is worth □"): count the gaps, then divide. "The line starts at 0. It ends at 100." / "Count the intervals: 10." / "So each interval is worth 100 ÷ 10 = 10."
- Not asked, G2 up: one or two lines. "There are 10 intervals from 0 to 100." / "From 200 to 300 is 100. There are 10 intervals." then "100 ÷ 10 = 10. Each interval is 10."
- Not asked, G1: one line, "There are 10 intervals from 0 to 100. Each interval is 10." (asked: "10 jumps of 10 make 100. Each interval is 10.").
- K, or labels on neighbouring marks: "Each mark is 1 more." / "The marks go up in 10s."
- Count the gaps, never the marks ("There are 6 marks, but 5 intervals.").

## Kinds
1. Value at the arrow. K-G2: "Start at 50. Count on in 10s: 60, 70, ..." / "Stop at the arrow: 2 jumps." / "So the arrow points to 70." G3 up: "The arrow is 3 intervals after 0." / "So the arrow points to 3 × 1,000 = 3,000." (or "b + k × step"). Several arrows: one line each ("First arrow: count on from 70: 71, 72."), then one So line with all values. The So line uses the card's verb (points to / is pointing to / is on / is at).
2. Mark a number. Exact: "Count on in 10s from 0 to 40: 4 intervals." / "So draw the arrow on the 4th mark after 0." Estimate: "43 is between 40 and 50. It is before halfway, near 40." / "So draw 43 near 40." Several: one line each, short So ("So draw 43 near 40, 97 near 100, 61 near 60.").
3. Halfway / midpoint. K-G1 by jumps; G2 up: "From 3,000 to 4,000 is 1,000." / "Half of 1,000 is 500." / "So the midpoint is 3,000 + 500 = 3,500." From 0: "So halfway is 100 ÷ 2 = 50." End from the midpoint: "The end is double the midpoint." / "So the end point is 4,000 + 4,000 = 8,000."
4. Between which marks / closer to: "The arrow is between 300 and 400." / "Halfway is 350." / "The arrow is before 350." / "So the arrow is closer to 300." Left or right of halfway: "Less is left. More is right."
5. Interval worth: kind "The interval" above, ending in the So line.
6. Estimate the arrow: "It is between 35,000 and 40,000." / "Halfway is 37,500." / "It is before halfway, near 35,000." / "So it is about 35,000." An arrow on halfway gets an exact line ("50 + 5 = 55"), not "about".
7. Missing labels: missing numbers are the empty boxes; count back below the smallest label, count on above it, at most 7 numbers a line ("Keep going: 60, 70, 80."); long G4-G5 lines with few boxes get one line per box ("3 intervals after 200,000 is 350,000."). The So line lists only the missing numbers; first / last / "goes up in" come as their own lines before it.
8. Claims (Tiny / True or False / Yes or No / who is right): work the value with kinds 1 to 6, then "So circle False. The arrow is on 70." One verdict, then the right value, in the So line.
9. Choices and matching: one line per item ("36 is between 30 and 40: C."), then "So 36 is C, 63 is A, 84 is B." / "So circle c) 280,000."
10. Open answers (paint, "could be", between): name the range, then "So it could be 45 or 52."; the answer field gives the whole range.
11. Counting cards in k-use-a-number-line-to-20 (crayons): touch and count, "So there are 8 crayons."

## Class echo (say)
2 to 4 chunks, 7 words or fewer, plain, no rhymes: "Each interval is 10." / "Start at 50. Count on." / "The arrow points to 70." Estimates: "Halfway is 35." / "It is past halfway." Claims end on the verdict: "Circle False."

## Answer rules
- goal names what we find or decide, never the answer: "We find: the number the arrow points to." / "We decide: is the arrow on 58?"
- Never give the answer before the last step; only the last step starts with "So". Per-item verdicts may come before the So line (Q1).
- One idea a step, about 15 words or fewer; So lines 15 words or fewer except long lists of missing numbers.
- Numbers with commas from 1,000 (as the cards write them). US spelling, no em dashes.
- why: one sentence on the reason ("7 jumps of 1 from 40 land on 47.").

## QC (done for every entry)
193 entries built by script from the parsed picture (gen.py / drive.py in the work folder), 128 by hand. Every So line checked against the key (or the guide where an Exit key is empty): every key number is in the So line or the answer, except numbers the key only uses to explain. check_write.py, cw.py and chain.py clean apart from known false positives (comma numbers; "1,000 − 100 − 100 = 800" read as one sum). No step over 17 words, no say chunk over 7. Card or key faults kept as a "note" (19 empty Exit keys, an arrow that does not sit where the key says, boxes filled in already).
