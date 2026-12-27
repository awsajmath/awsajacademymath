# The written Show me steps for the Best tools (F104, F124, F125; PR 560, 564, 569, 582, 583, 585, 586, 588)

Audited version: 6b2c26af. No browser was used. The steps, the slides, the tool rows and the player's data were read by script and by eye. How the pictures move, and what a button shows when it is tapped, was not seen.

"Written steps" are the hand-written ones in `lessons/player/tk/gaps`. "Older steps" are the ones the tools make by themselves.

## The changes

| PR | Promised | Result | What I opened | Fault and where | Severity |
|---|---|---|---|---|---|
| 560 | Steps for Number line, Place value chart, Base-ten blocks, Array and Counting stick | Works with a fault | The site's own tool check record (it is up to date for 1,087 of 1,090 lessons), 105 of its flagged endings by eye, and all 83 of its flagged "compare" endings | Some older steps stop before the answer (fault 2) | Medium |
| 564 | Extra tool buttons (4 and up) mended or taken off | Not judged by use | The list `to-fix.csv` only | About 2,770 extra buttons are off, mostly "no Show me" (1,684) or "same steps as another button" (980). I did not open the buttons that stayed | Not scored |
| 569 | 265 tools that did not suit swapped | Works | All 303 swaps in its list against the rows today | 297 are in a row exactly as written. The other 6 were changed again by a later PR (5 of the 6 tools are still in the lesson) | None |
| 582 | Big four tools mended, second copies off, 146 first-three buttons off | Works | All 24,102 Best tools rows | No row lost every tool. One first-three button is off today: Number line, g4-multiply-a-2-digit-number-by-a-2-digit-number, Extra Practice (exit-1). 2 tools stay there. 526 rows still show the same tool twice, 21 of them with the same set-up | Small |
| 583 | Show me on 2,727 more problems, a third tool on short rows | Works with a fault | All 3,605 of its written sets (files a and b) | 4 written sets can never open, because their row was not changed (fault 3) | Medium |
| 585 | Steps for 3,132 problems in 483 lessons | Works with a fault | All 4,591 of its written sets (c1 to c29) | The sets are right. The count left out problems that have no Best tools row (fault 1). 4 more sets can never open (fault 3) | Medium |
| 586 | Old steps end on the whole answer, the last tools without steps done | Works with a fault | All 1,346 of its written sets, and the endings above | The tools it touched end well. Older ones it did not touch still stop early (fault 2) | Medium |
| 588 | The number sentence at the top names every way | Works with a fault | All 70 new top lines, and the 935 sets that work 2 or 3 ways | All 70 are live. 5 others name fewer ways than the steps (fault 4) | Small |

## What the scripts found (all written sets)

There are 9,672 written sets on 6,363 problems (the notes say about 5,900). 20 of the problems are in Mastery Practice. I did not check those 20 against their problem. Everything below is about the other 6,343 slide problems and their 9,522 sets.

| Question | Result |
|---|---|
| Is each problem still on the slide, with the same words and answer? | Yes, 6,343 of 6,343. I worked out the player's own mark from the slide and compared. |
| Does the player's file hold every written set? | Yes, 9,672 of 9,672. |
| Does the end agree with the slide's own answer? | Yes. 9,522 compared. A script flagged about 1,860. I read the flagged ones that are not open problems (347), and the open ones where the answer has something the steps never say and the steps do not say "another way" (about 150 of them, not the whole list). Every one was a false alarm: the key only adds a note, or an open problem shows 1 good way. |
| Do the numbers belong to the problem? | Yes. 30 sets share no number with the first slide found. I read them all. They count a picture, or belong to a twin slide with the same words. |
| Is every sum true? | Yes. 15,337 "=", "<" and ">" were worked out by script, and about 1,980 more in words ("half of", "r 2", "15% of", clock times). 1,152 and 80 were flagged. I read the ones left after "of", "r", units and clock times were set aside (about 500). None was wrong. Sums inside "True or false?" that are wrong on purpose are called false. |

**0 math errors** in the written sets.

## Tools for each problem

| Question | Count |
|---|---|
| Best tools rows on slides | 24,102 |
| Rows with 3 tools that show | 24,098 |
| Rows with fewer than 3 | 4 (three with 2, one with 1) |
| Rows that lost every tool | 0 |
| Slide problems with **no** Best tools row at all | **391**, in 146 lessons |
| First-three tools with no steps | Not known. This needs a browser. The site's check does not record it either: it skips a first-three tool with no Show me. By script, 15 of 3,044 buttons that are only a name have no written steps. They may have older ones. |

## Faults

**1. 391 slide problems have no Best tools row. Medium.**
- The count of the job skipped them (`scan.js` leaves out problems with no row), and so does the tool check. So "every first-three tool works" is true only for problems that have a row.
- On 125 the teacher gets no tool. On 168 one old guide tool, on 55 two, on 43 three. Nobody has checked if those old tools end on the answer.
- Where: Extra Practice 143, You Do 114, We Do 63, I Do 53, Exit 17, Check 1. Grade 3 has 89, Grade 5 78, Grade 2 64, Grade 1 59, Grade 4 53, Pre-K 37, Kindergarten 11. 99 are three-star problems.
- Examples: g1-find-the-whole You Do 3 (no tool), pk-match-objects You Do 4 (no tool), g1-choose-notes-and-coins We Do 4 (Money only, old row).
- At least 91 of the 391 slide places had a row on 20 December. Slides move, so this is a rough count.
- How counted: every numbered slide, not the answer slides, whose guide note has no Best tools row.

**2. Older steps that stop before the answer, or do not answer. Medium.**
- These are not the written ones. The site's own check flags 2,251 first-three tools for a person to read. 610 are open problems. 1,641 are not.
- I read 105 of the flagged endings by eye, in two random samples. 29 do not answer the question.
- By eye, 32 of the 43 flagged "compare" endings work out one side and never write the sign. Example: g2-reasoning-about-multiplication youdo-1, "5 × 2 or 4 × 2?". Array, Equal groups and Bar model all end on 5 × 2 = 10.
- More examples: g5-area-of-any-triangle Check 6, 9 × 4 ÷ 2, the Bar model ends on "The whole is 36" (the answer is 18). g3-number-line-to-10000, "What number is the arrow pointing to?", the Bar model ends on "One part is 10" (7,140). g5-multiplication-as-scaling, 1/3 × 7 and 7, the Fraction bar says "Look for a shape with 1 of 3 equal parts shaded".
- My estimate is about 350 tools of about 72,000. That is an estimate from the samples, not a count. The endings come from the check's record. I did not see them in a browser.

**3. 8 written sets on 4 problems can never open. Medium.**
- g2-add-and-subtract-capacity-and-volume youdo-3 (2 sets) and youdo-6 (2 sets), g5-pie-charts-with-percentages youdo-6 (3 sets), g2-right-angles youdo-6 (1 set). The tool is not in the row of the slide.
- So one three-star problem shows 1 tool (capacity youdo-6) and two show no Best tools row.

**4. 5 top lines name fewer ways than the steps. 1 has no numbers. Small.**
- g1-recognise-tens-and-ones youdo-8 Bundles (32 only, the steps show 32, 52 and 53). g2-equivalent-capacities-and-volumes youdo-10 Convert (1 of 3). g4-convert-units-of-time youdo-8 Hundred chart (1 of 3). g5-classify-two-dimensional-figures youdo-8 Table (1 of 3). g1-subtract-across-10 youdo-10 Ten frame (1 of 2).
- g4-convert-units-of-time youdo-9 Convert shows "hours = minutes ; minutes = seconds" with no numbers.
- Counted by reading the 227 of 935 sets where the last step had numbers that the top line does not.

**5. The steps tell. They almost never ask. Small, but it costs talk.**
- Only 245 of 9,522 sets (3%) have a question in a step. The owner's rule is one question before the answer.

**6. Some Whys are not a reason. Small.**
- 255 of 9,522 (3%) are only a sum, like "50 + 25 = 75." 36 only say a step again.
- 29 Class echoes are or hold a question, like "12 more. How many times?".

**7. A few tools do not suit the problem. Small.**
- 7 of the 200 I read: Compare for the vertices of a sphere (g1-count-vertices-on-3d-shapes youdo-2), a bar chart for a line graph (3 times), Counters for drawing a farm map (pk-represent-maps-with-models youdo-3), an Area model for a recipe (g5-recipes youdo-5), Match for a horizontal line (g3-describe-position-using-coordinates pre-0).

## Read by eye: 200 whole sets (seed 303, all 7 grades, 100 tools)

- Right math: 200 of 200. Ends on the answer, or on one way and "Now find another way": 200 of 200.
- One idea at a time: 190 or more. A few last steps pack 3 or 4 short sentences.
- Short words: the mean is under 8 words a step. 350 of 33,354 steps (1%) have more than 16 words, and 49 have more than 20.
- Every set has a Why and a Class echo.

## Scores

| Area | Score | Why |
|---|---|---|
| Teaching | 4 | Clear, real work on the problem's own numbers. Older steps beside them sometimes stop early. |
| Coherence | 4 | 3 tools on nearly every row, each with its own idea. 391 problems have no row. |
| Steps | 4 | 3 or 4 small steps, whole answer at the end. Almost no question before the answer. |
| ELL and SPED | 4 | Very short, plain sentences, US words, one idea. A few long last steps. |
| Accuracy | 5 | No wrong number found in 9,522 sets. |
| Talk with a reason | 3 | Every set has a Why and an echo. The steps do not ask, and some Whys are only a sum. |

These scores are for the written steps, with the rows around them. No score for PR 564 (buttons 4 and up).

## Strengths

- The math is right everywhere I could check it.
- A changed problem loses its steps. It never shows another problem's steps.
- "Find 3 ways" problems show real ways and say when all are found.
- "Is this right?" problems say why the child in the story is wrong.
- The same problem looks truly different in each tool.

## Not checked

- Nothing was seen in a browser: no picture, no motion, no sound, no tap.
- First-three tools with no steps, buttons 4 and up, and the 20 written Mastery problems.
- The rest of the 2,251 flagged older endings.
