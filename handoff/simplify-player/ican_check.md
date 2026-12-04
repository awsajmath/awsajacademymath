# "I can" vs the slide question (coordinator, 4 Dec)

Problem: PK4 Compare mass slide 9 showed "I CAN find the heavier one." over "Which is lighter?". The "I can" line came
from the Title slide, which sometimes names one side only.

Fix (stems.js): the "I can" line is now the lesson's objective, from its studentIntro ("In this lesson we will find the
heavier one and the lighter one." -> "I can find the heavier one and the lighter one"); the Title slide's line is only
the fallback. All 935 lessons have a studentIntro in that form.

Scan of every slide of every lesson (`ican_scan.py`, word pairs heavier/lighter, more/fewer, longer/shorter,
taller/shorter, greater/less, bigger/smaller and the -est forms; the I can names one side, the slide only the other):

| "I can" source | lessons flagged | slides flagged | real contradictions |
|---|---|---|---|
| Title slide (before) | 5 | 7 | pk-compare-mass (3 slides), pk-compare-amounts (1) |
| Objective (now) | 2 | 2 | 0 (both false hits: "subtract from 10, 20, 30 and more", "numbers less than 1") |

The stems test now also fails any slide where the I can names one side of heavier/lighter, more/fewer, longer/shorter or
taller/shorter and the question only the other.
