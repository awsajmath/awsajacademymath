# Part 10: homework, Mastery Practice, Minimal help pages (commit 6b2c26af)

I read the files the pages are made from. I did not see the finished slides or pages on a screen (no browser). Pictures were drawn from their own SVG code with a script. The size of homework and Mastery is the owner's choice and is not judged.

## Verdicts
| Feature | Verdict |
|---|---|
| F66 Homework, core and support, class grade facts | Works with a fault (48 questions come at the wrong time of year) |
| F67 Mastery Practice | Works, from the files |
| F68 Minimal help pages (called "Skill page" on the site) | Works, from the files |
| PR 568 Mastery grids | Works, from the pictures |
| PR 574 Translation pictures | Works, from the pictures |

## Scores (1 to 5)
| Area | F66 Homework | F67 Mastery | F68 Minimal help |
|---|---|---|---|
| Ease | n/a, not seen on a screen | n/a, not seen on a screen | n/a, not seen on a screen |
| Visual | 4. The 40 pictures are plain and clear. The page itself was not seen. | 4. Pictures are clean, and the answer picture shows how. A few Grade 5 grids are crowded. | 4. Same pictures. The page itself was not seen. |
| Teaching | 4. Facts, today, this year, then earlier years. A few questions do not fit their lesson. | 5. Chart, finish it, on your own, exit ticket, with the same 3 steps all through. | 4. Good mix with a "Is it right?" type. It gives no help, as planned. |
| Coherence | 4. The facts follow the class grade and the calendar. 48 recall questions do not. | 5. Every type matches its lesson in the sample. | 5. It uses the same types as the Mastery pages. |
| Steps | 4. Short and right. 41 steps say "1 tens" or "1 parts". | 5. All steps that a script could solve are right. | 4. Steps are in the notes only, as planned. |
| ELL and SPED | 4. Short words, pictures in Support, and a line to read aloud. | 4. Short sentences and a speaking frame for each problem. The teacher words are the same for every problem. | 4. Short words. Pictures stay where the problem needs one. |
| Accuracy | 5. No wrong answer found. | 5. No wrong answer or picture found. | 5. No wrong answer or picture found. |
| Talk | 3. Only a line to read aloud and what to say if stuck. Homework has little to talk about. | 4. Each problem has 2 sentence frames, and "Is it right?" problems ask why. | 3. Frames are in the notes. The page asks for none. |
| Accessibility | n/a, not seen on a screen | n/a, not seen on a screen. The pictures I looked at in the code are hidden from a screen reader. | n/a, not seen on a screen |

## What the scripts checked, all 952 lessons
- Homework: 21,713 questions in the 1,904 files. Every one has an answer. A script solved 13,186, and all match.
- The facts in those files are the old set. The page changes them for the class grade's own set (paper.js, applyFluency). So I also checked the 7 fact ladders: 8,064 facts. All 6,375 that a script could solve match. All number patterns, "which is more", fraction to decimal and power facts match too. All 780 PK and K "How many?" pictures hold the right number of dots.
- The fact levels fit the calendar. Grade 3 starts × and ÷ facts in the week its × lessons start. Grade 1 has no × facts.
- Mastery: 17,616 problems. Every one has an answer. A script solved 4,062, and all match.
- Minimal help: 8,969 problems. Every one has an answer. A script solved 2,973, and all match.
- Number sentences inside steps and answers: about 55,000 in Mastery and Minimal help, and 7,372 in homework. None is wrong. The few the script flagged were ratios, times or short division, and I read those by hand.
- Word problems: 12,291 Mastery and Minimal help problems have a stored number sentence that a script could solve. All are true. 226 more with a remainder are also true. In the 298 that did not match, the ones I read were a way of writing (expanded form, fractions), not an error. This shows the sum is right. It does not prove that the sum fits the story. I checked that by eye in the samples only.
- Homework "Circle the group with more": 499 of 503 counted by script, all right. "How many?" pictures: 499 counted, all right. All 10 "What time is it?" clocks are right.
- Translations: a script compared the start and end points with the words in 94 of 134 problems. All 94 match.

## What I solved by eye
- 40 homework questions with pictures, 80 Mastery word problems and 40 Minimal help problems (seed 303). All 160 answers are right. One of the 40 homework pictures did not draw with my script (g4-use-known-facts-to-add-and-subt..., Support 8, a picture inside a picture), so I saw only part of it.
- 148 Mastery and Minimal help problems with their pictures: 50 from the samples, 28 at random, 28 grid problems (PR 568) and 42 translation problems (PR 574: 14 each from Grades 3, 4 and 5). No wrong picture. The arrows show the move across in blue, then up or down in orange, with the right numbers.

## Faults
1. **Medium. Homework asks something not taught yet, 48 questions.** These are "This year" recall questions, out of 5,712 "This year" questions (about 1,330 are recall in a lesson on the Standard calendar).
   - 21 come before their lesson on the Standard calendar. The earliest is 74 school days too soon. Examples: `g2-pounds-and-pence-us-dollars-cents` Support 9 asks for equal groups 48 days early, `g2-add-money-us-dollars-cents` Core 10 asks about units of time 12 days early, `g3-add-two-or-more-fractions` Support 9 (used in Grade 4) compares decimals 31 days early. By the same count, Priority has 26 and Essential has 16.
   - 27 come from a lesson of the same or a later grade that is not on the Standard calendar at all. 17 are Grade 1 homework with two 2-digit numbers, such as 44 + 24, 28 + 59 and 36 + 55. Two of them need a new ten. 2 are Grade 4 homework with different denominators (`g5-metric-measures` Core 10: 4 2/3 − 2 5/7). 3 are 11 and 12 times facts in Grade 3.
   - How counted: the lesson named by each question was looked up in home/calendar.js. "Too soon" means its first day is after the last day of the homework's lesson. The other 152 off-calendar questions come from a lower grade and are fair review.
2. **Small. One question does not fit its lesson.** `g2-tell-the-time-to-5-minutes` Core 9 shows 10:06, which needs single minutes. The answer is right. 1 of the 10 "What time is it?" questions.
3. **Small. "1 tens" and similar in steps.** 41 times in the homework's own steps ("1 tens" 14, "1 parts" 11, "1 ones" 7, "1 hundreds" 4, others 5) and 46 times in the fact ladders. A poor model for English learners.
4. **Small. A space before the full stop** ("Circle the cube ."). 31 homework questions in 18 lessons.
5. **Small. Crowded answer pictures in Grade 5 translations.** The move numbers sit beside the axis numbers in 3 of the 14 I saw (`g5-translations`, triangle left 5 and up 1, rectangle left 1 and up 5, rectangle right 1 and up 4). All are right and can be read.
6. **Small. The same plain problem twice in a lesson's Mastery set.** 156 repeats in 39 lessons, most in facts lessons (`g1-divide-by-2` has 8). Problems with a picture were left out of this count. This is fair for facts practice.

## Changes
- PR 568, Mastery grids: works. 28 grid problems drawn. Points, sides, lengths and coordinates all match the answers.
- PR 574, translation pictures: works. 42 drawn and 94 checked by script.

## Not checked
- The finished slides and printed pages. I do not know if anything overlaps, is cut off or is too small there.
- The Easier, Same and Harder buttons, Show answer, printing and the tools on these pages. I only read the code for the class grade facts.
- The small picture repairs in mastery.js that run when the page opens. I drew the pictures before those repairs.
- Problems that a script could not solve and that were not in my samples: about 13,500 Mastery problems, 6,000 Minimal help problems and 8,500 homework questions. For these I know only that an answer is there and that its number sentences are true.
- The picture homework questions outside the 40 and the script counts above.
- Whether the question fits the calendar for Mastery problems.
