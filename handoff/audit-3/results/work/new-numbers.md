# F97 and F38: Easier, Same, Harder

Reader: fresh, built none of this. Version 6b2c26af. The site's own code was run in node on every lesson (952) and review day (138). No screen was opened for this part. The screen facts about the old window come from `player-1.md`; I checked them only against the code.

## The short answer

The new numbers in the slide are very good. I made 103,882 of them and found **no wrong answer**. The weak part is the other 36 percent. On those problems the same buttons open the old window, which has no working Show answer, leaves the old problem's Guide beside it, and often changes the skill.

## Counts

| What | Lessons | Review days | All |
|---|---|---|---|
| Problems on slides (Warm-up, Check, I Do, We Do, You Do, Extra Practice, Exit) | 23,498 | 1,104 | 24,602 |
| Have the buttons | 9,511 | 402 | 9,913 |
| Change in the slide itself | 6,119 | 193 | **6,312 (64%)** |
| Open the old window | 3,392 | 209 | **3,601 (36%)** |
| No Easier, Same, Harder | 13,987 | 702 | 14,689 |

- The 702 review-day problems with no buttons are the known number. They are counted once here and not graded.
- 13,987 lesson problems (60 percent) also have no buttons. It is in the same known gap in kind, but the notes give no count for lessons.
- Of the 952 lessons, 594 have both kinds, so the same button acts in two ways in one lesson. 324 always change in the slide, 14 always open the window, and 20 have no buttons on slide problems.
- Changes in the slide, by grade (review days left out): Pre-K 37%, Kindergarten 56%, Grade 1 67%, Grade 2 70%, Grade 3 69%, Grade 4 72%, Grade 5 64%. The youngest students get the old window most.
- By code, the PDF view always opens the window, and homework problems never change in the slide. Homework is not in the counts.
- Of the 6,312: 4,447 have an Easier level and 4,947 have a Harder level. **1,865 (30%) have no Easier**, 1,365 have no Harder, and 214 have only Same.

How it was counted: each lesson page was read and its problems were matched as `regenbtns.js` does. All 9,913 matches found their problem. My 6,312 agrees with the "about 6,300" in PR 545. The page was rebuilt without a browser, so a few problems could fall on the other side on a real screen.

## The changes, one by one

| PR | Promised | Result | What I opened | Fault and where | Severity |
|---|---|---|---|---|---|
| 512 | Grade 3 facts change in the slide | Works | Every fact problem this part takes (580 in all grades), 5 at each level | None. Levels go from 2, 5, 10 to 3, 4, to 6 to 9, then a missing number | |
| 540 | "Use 6 ÷ 2 = 3", not 2 | Works | 1,200 made for that problem and its exit problem, all "Use" facts true | None | |
| 545 | About 6,300 more problems change in the slide | Works with a fault | All 6,312 | Faults 3, 4 and 5 below. The other 3,601 still open the window (faults 1 and 2) | Medium |
| 552 | The common mistake is never the right answer | Works with a fault | The mistake line of all 103,882 | Never the whole answer. On 7 problems it is the right answer to one of the boxes (fault 6) | Small to medium |
| 556 | Show answer finishes the picture | Works, as far as data shows | 2,565 drawn endings with numbers; 6,611 pictures measured | None found. Not seen on screen | |
| 562 | New numbers on review days | Works with a fault | All 402 review problems with buttons | 193 change in the slide, 209 open the window | Medium |
| 570 | Button list up to date | Works | All 9,913 rows | None. Every row has its problem | |

## What was checked on the 103,882 new problems

- **Answers.** I checked about 67,000 again with my own solver, from the words and numbers on the slide (for about 12,000 of these, mostly columns and stories, against the number sentence). Every mismatch it raised was looked at by kind. All came from my solver misreading a form ("0.9 = 9 tenths", rounding up cars, "1/4 of"). None was a wrong answer. For the rest, the answer agrees with the worked steps, except where my reader could not match the wording.
- **Number sentences.** About 337,000 in the slides, answers and steps were worked out. Every one flagged was a reading error of mine or a sentence the slide marks as false.
- **Pictures.** Counters, clocks, rulers, number line arrows, base ten blocks and shaded shapes were measured for 6,611 new problems with a clear answer. The mismatches flagged (511) were looked at by kind and a sample opened. All were forms my reader could not read (mm, "past" and "to", two-part drawings). Bar charts, picture graphs and equal group pictures were not measured.
- **Level.** The kit's own difficulty number never falls when the level goes up (15,180 steps, 0 falls, 61 the same). In 432 steps the numbers get smaller, and the ones I read are harder for another reason (10 + 90, then 31 + 10).
- **By eye.** 71 problems of 71 different types were read whole, at every level, with the introduction, steps, mistake, response and Class echo of one or more levels. The words are short and exact, and the mistakes are real student mistakes.

## Scores

| Teaching | Coherence | ELL and SPED | Accuracy |
|---|---|---|---|
| 3 | 3 | 3 | 4 |

- **Teaching 3.** In the slide it is a 5: right answers, good steps, real mistakes. But 36 percent of the presses give a problem with no working Show answer and the wrong Guide beside it. That is more than 1 in 10, so it cannot be above 3.
- **Coherence 3.** One button does two things. In the window, Easier changes to another kind of problem in 36 percent and Harder in 29 percent. Some number line and Kindergarten lessons leave their own range.
- **ELL and SPED 3.** The language is excellent. But 30 percent of the slide problems have no Easier, and these students are often behind. Pre-K and Kindergarten get the old window most.
- **Accuracy 4.** No wrong number in any new problem. It is not 5 because the Guide still gives the old answer beside a window problem.

## Faults

1. **The old window: Show answer does nothing and the Guide belongs to another problem. Serious for a teacher.** 3,601 of 9,913 problems (36%), in 608 lessons and in review days. Example: Kindergarten number line to 20, We Do 1. The first reader saw it 4 times of 4. The code has nothing that changes the Guide when the window opens. The first reader called it medium to serious, so a second reader should judge it. By code the window does hold its own answer for the Magic answer pen, but I did not see that work.
2. **In the window, Harder often gives another skill, and often an easier task. Medium.** One press of Harder changes the kind of problem on 1,033 of 3,601 (29%). 739 of those are a "True or False?" or other "is it right?" problem, which a student can guess. Example: Grade 4 efficient division, "Circle the way that is the same as ÷ 8". One press of Easier changes the kind on 1,301 (36%). Those are named "Prerequisite" on the window, which is fair, but it is not the same problem made easier. Example: Grade 5 the mean, We Do 2, Easier gives a bar chart to read.
3. **New numbers leave the lesson's own range. Medium.** I tested 560 problems in the 63 lessons whose name gives a limit.
   - **Same** goes past it on 28 problems in 7 lessons (9 more were only a wrong choice or a false claim one step over). Worst: Grade 2 "Number line to 100", 13 problems, with lines to 1,000. Kindergarten "Compare numbers to 20", We Do 4 and You Do 3: "86 ○ 68", which is Grade 1 work. Even **Easier** does it on these (12 ○ 42). Also Kindergarten "Estimate on a number line to 20" and "The number line to 50", Grade 1 "10s and 1s" and "10s on the number line to 100", and Grade 4 "Numbers to 100,000".
   - **Harder** goes past it on 188 problems in 30 lessons. Example: Kindergarten "Count backwards within 10" gives "Count back from 80 to 70". Going past the range can be fair for Harder. Some of the 188 are only a wrong choice over the limit.
4. **"No exchange" lessons give exchange. Medium.** In the 4 lessons named "no exchange", Harder needs an exchange on 31 of 35 problems. Same does it on 2, both in Grade 2 "Add two numbers, no exchange". Example: its Extra Practice 1, Same gives 91 + 88. The Guide then teaches exchange, which these students have not met.
5. **30 percent have no Easier. Medium.** 1,865 of 6,312 slide problems start at the lowest level, so the button is hidden. 214 have only Same.
6. **The common mistake is right for one box. Small to medium.** 7 problems. Example: Grade 3 related facts, We Do 2: "12 ÷ 6 = ▢, 120 ÷ 6 = ▢, 1,200 ÷ 6 = ▢". The Guide says "Writes 2: does not make the answer bigger". 2 is right in the first box. Also Grade 5 divide decimals by integers, We Do 4.
7. **An odd step in counting problems. Small.** 117 problems in 96 lessons say the same list twice: "So the numbers are 53, 54, 55, 56, 57. The other numbers are 53, 54, 55, 56, 57." English learners will look for a second list.
8. **A Class echo line that says nothing. Small.** 16 problems in 8 lessons, all decimals: "6.07 is [6.07]."
9. **A mistake about signs where there are no signs. Small.** 7 Grade 3 and 4 warm-up problems say "Circle the greater fraction" and the mistake is "mixes up the signs < and >".
10. **Graph steps with no numbers. Small.** 27 problems in 12 lessons say only "Read the numbers. Subtract the numbers."
11. **A desk 17 cm long. Small.** 1 problem, Grade 2 mixed review 36, We Do 2, at Easier.
12. **For a note, not a fault.** About 151 word problems that change in the slide have Arabic for the lesson's own words. By code the English and Arabic buttons go away when the numbers change, so the new story has no Arabic. Not seen on screen.

## What would help most

1. Give the window a working Show answer, and hide the Guide's answer while the window is open.
2. In the window, keep Harder on the same kind of problem, and name a new skill clearly.
3. Keep Same and Easier inside the range in the lesson's name, and keep "no exchange" lessons free of exchange at Same.
4. Add one easier level where there is none.

## Not checked

- Nothing here was seen on a screen: the fit of long numbers, the rings and boxes after Show answer, and the pens.
- Problems made by the old window were not solved. Only their kind at one press of Easier and Harder was read (one problem for each).
- Bar charts, picture graphs, equal group pictures and the look of any picture.
- Reteach pages, papers and homework.
