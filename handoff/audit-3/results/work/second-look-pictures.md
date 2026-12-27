# Second look: pictures, the old window and three tools

Second reader, fresh. Version 6b2c26af. No screen was opened. The site's own code (`cpa_types.js`, `cpa.js`, `regenview.js`, the Regenerate engine) was run in node with small stubs. "By code" means I did not see it on a screen.

| Claim | Result | Evidence | Count and how | My severity |
|---|---|---|---|---|
| 1. S1: the last picture says 1/3 = 1/6 and 2/3 = 2/6 | **Confirmed, and wider** | The answer is 1/3 = 2/6 and 2/3 = 4/6. The code gives exactly the wrong picture the first reader saw | **12 test questions**, not 8. 0 found in lessons | **Serious** |
| 2. Old window: no Show answer, Guide still shows the old problem | **Confirmed, and worse** | The Magic answer pen was meant to be the other way. By code it does nothing there | 3,599 of 3,601 | **Serious** |
| 2b. It is the owner's choice | **No** | The owner's spec asks for the opposite: "Nothing ever shows the old numbers" | | |
| 3a. Equal groups shows 1 of 2 rectangles | **Partly** | True for this problem by its set-up. The size is only a limit | At most 48 of 222 challenge problems with this tool | Medium |
| 3b. Sorter draws the cup larger than the bucket | **Confirmed** | Every picture fills the same square, so true size is lost. The kit's cup is 88 by 83, its bucket 64 by 76 | 6 of 1,026 Sorter rows compare how much two different things hold. All 6 lose true size. I measured the cup and bucket only, which are in 2 of them | Medium |
| 3c. The Grade 4 challenge Steps picture never fills in | **Confirmed** | The same unfinished sentence is set for every step | 91 of 1,736 challenge problems (5%) | Medium |

## 1. The wrong fractions

**How the picture is filled.** On the last step a number sentence with ? gets its numbers in one of two ways. A list written by hand (`fill`) goes in, in order. With no list, `fillAll` in `cpa.js` reads the numbers that stand on the same line as the ?. In "1/3 = ?/6" the ? is at the top. The code sees the top 1, the equals sign and the ?, reads "1 = ?", and writes 1. So the number of blanks is not the cause. A picture with **one** blank goes wrong too.

**The 12 questions.**
- 1/3 = 1/6 and 2/3 = 2/6 (8 questions): domain-g3-nf Version A question 8; g3-fractions before the unit, standard 5, priority 5, essential 3; quiz-g3-standard w18 question 4; quiz-g3-priority w18 question 3; quiz-g3-essential w18 question 3; quiz-path-fractions-decimals-percentages-g3 w04 question 1.
- New, 4 questions in the strand test strand-fractions-decimals-percentages:
  - FDP-G3-A2: the picture says 1/2 = 1/10. Right is 5/10.
  - FDP-G3-B2: 2/3 = 2/15. Right is 10/15.
  - FDP-G4-A1: 4/5 = 4/15. Right is 12/15.
  - FDP-G4-B1: 3/7 = 3/21. Right is 9/21.

The Reteach page copies the finished Show me picture, so the same 12 are wrong there. That is the same fault, not 12 more.

**How sure.** The row test depends on text height. With the bare font height the code leaves the ? empty (0 wrong). With 2 to 5 units more it gives the 12, with the exact wrong numbers the first reader saw on the screen, so I used that setting. The 4 new ones use the same drawing and the same code. Someone should open one of them to be certain.

**What was checked.** Every last picture with a ? in the test help and in the lesson steps, where the picture could be drawn.

| | Pictures sets | Last picture has a ? | 2 or more ? | Number sentence with ? | Same, 2 or more ? | Wrong |
|---|---|---|---|---|---|---|
| Tests | 2,007 | 865 | 400 | 287 | 91 | **12** |
| Lessons | 10,332 | 2,099 | 750 | 1,081 | 374 | **0 proved** |

Every filled number sentence was worked out with fractions. In lessons most are filled by hand, which is why they are right. One lesson picture came out wrong in my run (g3-partition-a-mixed-number, We Do 2: 5 6/7 = 5 + 51/7). I could not show that this picture is the one the lesson uses, so it is a place to look, not a fault.

**Not checked.** 575 lesson and 11 test pictures did not draw in node. For 5,053 lesson pictures that use the slide's own drawing, I drew only the parts beside it. Pictures made by the other problem types (not this data) were not run. Earlier steps were read in the code only.

## 2. The old window

- **Show answer:** gray, because the window is a pop-up and its answer is looked up from the lesson's own You Do answers. A made problem has none.
- **The pen:** `magic.js` (`regenAnswerAt`) draws the problem again with its key and compares the two piece by piece. If the number of pieces differs, it stops and says nothing. In most (at least 2,333) the only extra piece is the key's own line, "Common mistake: ...". Others also have extra marks in the picture. I made the "Same" problem for all 3,601 and compared: 3,599 differ, 2 match. So a tap on the box does nothing, with no message.
- **Other ways:** Practice page opens other problems with a key, not this one. I found no other way to see this answer. The answer is held in the window, so this looks like a small mend.
- **The Guide:** nothing in the code changes it when the window opens.
- **Owner's choice?** I searched PLAN.md, NEXT_JOBS.md, the Regenerate plan, spec and answers, the regen status files and decisions.md. No line says the window should have no answer or that the Guide should stay. The owner's spec asks for the opposite. `REGENERATE_SPEC.md` line 14: "Everything updates with it: the answer ... the teacher wording script ... Nothing ever shows the old numbers." `REGENERATE_PLAN.md` line 26 asks for a "Show answer" toggle. The only note is the builders' own in `player/newnums/README.md`: a problem that is not taken "keeps the old window, which is safe". That is not the owner's word. The 702 review problems with no buttons are a different, known thing.
- **Severity:** serious. Not a wrong number in the new problem, but the teacher has no answer and the page beside it shows another one.

## 3. The three tools

**Equal groups.** g3-area-as-multiplication You Do 4 is set up as 3 groups of 6 and has no steps written for this tool. 3 × 6 = 18 is right, but 2 × 9 is missing. By the owner's choice one full way is fine **if** it then says "Now find another way." This one does not.
- Challenge problems with Equal groups in the first row: 222. Of these, 174 have steps written by hand and 48 do not.
- I read the ends of many of the 174, not all. Those I read give several ways, or say that more ways work.
- The 48 have one set-up with one pair of numbers. 2 of the 48 match a written rule for the problem. I could not run the tool's own plan, so 48 is the most it can be, not a count of faults.

**Sorter.** Each card's picture is fitted to one 100 by 100 square. In the kit's art the cup is about 88 wide and 83 high, and the bucket about 64 wide and 76 high, so the cup is larger. No true size is kept.
- 1,026 Sorter rows; 80 have size words on their boxes; I read these 80.
- 6 compare how much different things hold: pk-compare-capacity You Do 1 (cup, bucket), pk-compare-capacity-spring You Do 1 (mug, bucket), k-full-and-empty I Do 1 (bath, bottle), We Do 1 (pitcher, cup), You Do 1 (bucket, spoon), Exit 1 (bucket, cup).
- "Big" and "small" cards of one thing are named big and small. I did not measure how each is drawn.
- The cup is the larger drawing. A slide with its own cup art may differ. The words and answers are right.

**Challenge Steps picture.** g4-divide-with-remainders You Do 4: all 4 written steps have the same picture, "? ÷ 5 = 246 r ?". The filler leaves it because the answer is 4 numbers.
- 1,736 challenge problems. The last picture still has a ? in 108. In 17 of these a finished drawing stands above the sentence, which is fine.
- In **91** the picture is only the sentence and never changes: Grade 1 9, Grade 2 17, Grade 3 28, Grade 4 17, Grade 5 20.
- The words are right in the ones I read, and many of these have several answers, so an open ? is not wrong. But the picture teaches nothing for 4 steps.

## Most useful first
1. Give the 12 questions their own `fill` list, and make `fillAll` skip a ? that is part of a fraction.
2. Let the Magic answer pen ignore the "Common mistake" line and the extra key marks, and let Show answer use the same key.
3. Write one worked answer into the 91 challenge pictures on the last step.
