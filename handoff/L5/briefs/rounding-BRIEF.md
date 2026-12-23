# L5 Write it brief: rounding (round to the nearest 10, 100, 1,000 ... whole number, tenth, hundredth)

The Write it text for rounding problems. Students are ELL and SPED, so every line is short, plain and mathematically correct. The words follow L6's See it for this type (cpa_types.js rounding template): "86 is between 80 and 90. Draw a number line. Mark halfway: 85." then "Mark 86. Is it before or after halfway? Is it nearer 80 or 90?" ("closer to" where the card says closer). Make it is a paper strip folded at halfway.

## Input and output
- Problem list: the L6 template's problems (lessons/_kit/handoff/l6/types/rounding.md, 187 problems in 17 lessons) plus the non-quick problems of the 14 core lessons (g3-round-to-the-nearest-10, -100, -1000, -10-100-or-1000, -whole-number, g3-estimate-answers, g4-round-to-1-decimal-place, -to-check-answers, -to-the-nearest-10-100-or-1000, -whole-number, g4-round-within-100000, -1000000, g5-round-any-integer, g5-round-decimals): 272 problems; no key had an entry yet.
- Left to the rounding engine on purpose (5 problems): g3-round-to-the-nearest-10 ido-0 and youdo-0, g4-round-to-the-nearest-10-100-or-1000 ido-1 and youdo-2, g5-round-decimals ido-1. rounding_steps_test.js pins them to the roundModel run (Rounding mountain, Rest / Up buttons). Give them Write it entries only when that test is changed (Tim's call: the mountain and its rhyme are M14, 8 Dec).
- Output per lesson: lessons/steps-write/<slug>.json, { "<q>": { goal, steps, why, say, answer, note? } }, bare problem ids as keys.

## The player (probsteps.js, this pass)
roundModel used to replace any rounding problem's steps with its own script (circle the place, underline the decider, the rhyme). Now a Write it source keeps its own steps, and the picture is the number line alone (drawRoundLine): the two multiples at the ends, the number marked, halfway labelled from the step that names halfway, the green jump to the answer from the step that finds it. Several numbers: the line shows the number the step talks about. The roundModel run is unchanged for every problem without Write it data (papers, assessment keys, the 5 above).

## One number
1. goal: "We find: 78 rounded to the nearest 10." ("to 1 decimal place", "to the nearest riyal" where the card says so). Never the answer.
2. steps (5):
   - "78 is between 70 and 80." (decimals: "Count in tenths: 3.72 is between 3.7 and 3.8.", hundredths the same)
   - "Mark halfway: 75."
   - "78 is after halfway." / "before halfway" / "exactly halfway"
   - "78 is nearer 80 than 70." ("closer to" when the card, key or guide says closer) / halfway: "Halfway rounds up to 80."
   - So line in the card's own sentence: "So 78 rounds to 80."; with boxes "78 is between □ and □": "So 78 is between 70 and 80. It rounds to 80."; "It is closer to □": "So 2,400 is closer to 2,000. It rounds to 2,000."; choices: "So 21.8 rounds to 22. Circle b) 22."
3. why: "78 is after halfway, 75, so it is nearer 80." / "75 is exactly halfway between 70 and 80, and halfway rounds up."
4. say: "78 is between 70 and 80." / "It is after halfway." / ("Halfway rounds up.") / "78 rounds to 80."

## Several numbers, or one number to several places (Q1)
One line per item with its check and verdict, then one So line:
- "34 is between 30 and 40, before 35. It is nearer 30." / "145 is halfway between 140 and 150. Halfway rounds up."
- "Nearest 100: 2,755 is between 2,700 and 2,800, after 2,750. It is nearer 2,800."
- So: "So 34 → 30, 145 → 150, 898 → 900." (arrows when the card uses them) / "So 3,851 rounds to 3,850 (nearest 10), 3,900 (nearest 100) and 4,000 (nearest 1,000)."
- say: "Find the two tens." (or "Find the numbers before and after." for several places), "Mark halfway.", "Go to the nearer one.", ("Halfway rounds up.").

## Other kinds (written by hand)
- Estimates: round each number (one line each: "5,867 is between 5,000 and 6,000. It rounds to 6,000."), the sum or difference, then "So 5,867 − 2,134 is about 4,000." Checks: "3,141 is far from 5,900." "Circle No: Ali is not right."
- Which numbers round to N: one verdict per number ("234 → 230, 235 → 240, 239 → 240." three to a line when there are more than 4), then "So circle 235, 239 and 244."
- Tiny / True or False claims: the number line check, then "So circle False. 8.2 rounds to 8."
- Smallest and greatest: the two halfways ("Halfway between 360 and 370 is 365. It rounds up to 370."), "So 374 is the last one before 375.", "So the smallest is 365 and the greatest is 374."
- Missing digits: halfway decides ("It must be 3,500 or more"), "So circle 5, 6, 7, 8 and 9."
- Money: story text says riyals, prices keep QR: "QR 3.60 is between QR 3 and QR 4." "Mark halfway: QR 3.50." "So the pen costs about QR 4."
- The 5 rule said plainly: "Halfway rounds up." Never a rhyme, never "Rest / Up".
- US spelling, no em dashes, "exchange" (no rounding line needs it).

## QC (done for every entry)
Entries 1 to 4 kinds built from the parsed numbers (gen.py / build.py in the work folder) and every answer checked against the card key (or the guide's teaching point where an Exit key is empty); the rest written by hand and checked one by one. check_write.py, cw.py and chain.py clean apart from known false positives (comma numbers read as "1 = 1", "shop" read as "hop"). No step over 15 words, no say chunk over 7. Card or key faults kept as a "note" (empty Exit keys; numbers that are only in a table picture; a run-together card list).
