# L5 Write it brief: tell-time (read and draw the time on an analog clock, K-G3)

The Write it text for "What time is it?", "Draw the hands", o'clock / half past / quarter past / quarter to, minutes past and to, matching analog and digital times, and claim problems. Students are ELL and SPED, K-5, so every line is short, plain and mathematically correct. The words follow L6's See it for this type (cpa_types.js tell-time template, PR 180): "Find the long hand. At the 12 it is o'clock, at the 6 half past, at the 3 quarter past, at the 9 quarter to." / "Find the short hand. The hour is the number it is on or has just passed." Make it is a geared clock.

## Input and output
- Problem list: the L6 template's problems with no entry (lessons/_kit/handoff/l6/types/tell-time.md, 173 problems in 73 lessons; 171 had no entry), split into 4 parts for 4 drafting agents (18 Dec).
- Output per lesson: lessons/steps-write/<slug>.json, { "<q>": { goal, steps, why, say, answer, note? } }.

## Entry format
- goal: starts "We find:" (or "We decide:" for a yes/no, true/false or which-one question). Never gives the answer.
- steps: 2 to 6 strings. Only the last starts with "So". Each step 15 words or fewer; the So line 17 or fewer. Count every token, numbers included.
- why: one sentence, the reason the method works.
- say: 2 to 4 short chunks, each 7 words or fewer.
- answer: the full answer, agreeing with the key.
- note (only when needed): "The time is only in the card's picture; it is taken from the key and guide." or, for an Exit with an empty key, "The Exit key is empty in the lesson data; the answer is worked out from the guide."

## Rules
1. Read a clock: long hand first, then short hand. "The long hand is at the 6: half past." / "The short hand has just passed 4." / "So it is half past 4." Minutes past: "Count in 5s from the 12 to the 4: 5, 10, 15, 20." Minutes to (G2-G3): "Count in 5s back from the 12 to the 8: 20 minutes to."
2. Draw the hands: "20 minutes is the 4: draw the long hand to the 4." / "The short hand goes just past the 6." / "So the long hand points to 4, the short hand just past 6." O'clock: the short hand ON the hour. Half past: just past halfway to the next hour, say "halfway between 4 and 5".
3. Words: long hand and short hand (the cards' words; say "minute hand" or "hour hand" only if the card does). "o'clock" with a straight apostrophe is fine. US spelling. No em dashes. Never "swap, regroup, trade, borrow, carry".
4. Digital: "4:30 is 30 minutes past 4: half past 4." "7:45 is quarter to 8."
5. Claims and choices: the check, then "So circle No. It is quarter past 3, not quarter past 4." One check per item for several clocks (Q1), then one So line.
6. The time is almost always only in the picture: use the key and the guide's "How to do it", add the picture note. If key and guide disagree, follow the guide's working and say so in the note.
7. Keep the method the card teaches (K-G1 o'clock and half past only; quarter past/to from G2; 5-minute steps G2; to the minute G3).

## QC
- /tmp/l5c/qc2.py on every part: 0 flagged (lengths, So, goal form, say, banned words).
- Every answer agrees with the key (or the guide when the key is empty).
- steps_write_test on the changed lessons: 0 failed.
