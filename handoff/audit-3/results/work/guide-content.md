# Teacher support by its data (F57, F58, F59, F60, F107, F108; PRs 515, 518, 542, 544, 547, 552, 561, 576, 577)

Version checked: commit 6b2c26af. All counts are for the 952 lessons. The 138 mixed review days are not in the counts.

## How it was checked
- **By script, all 952 lessons:** 24,135 Guide notes, 34,077 Class echo lines (some problems are counted again on an answers slide), 34,039 Concrete directions with their Materials lines.
- I read the player code (`guide3.js`, `stems.js`). It hides some bad lines, so I counted what the code lets through. **I did not open the lessons in a browser.** Someone who uses the served site should look at the slides listed below.
- **By eye:** 60 slides in 30 lessons (seed 303: 4 in Pre-K, K, Grades 1, 4 and 5, and 5 in Grades 2 and 3). I also read the lines that the scripts flagged and that are named as faults here. I did not read every flagged line: the loosest word-match lists were long, and I read only part of them.

## What is right
| Check | Result |
|---|---|
| Every slide has a note, in the right place in the file | 24,135 of 24,135 |
| Equations in Look for, Say, Ask, Class echo, Students say and Concrete that the script could read | About 29,000. **No false sum found that was not shown as a mistake.** The 302 it flagged were read or sorted by type: named mistakes, times, remainders, sums split over two lines, or fractions in words. |
| Class echo answer against the slide answer | 2 wrong lines found in 34,077 |
| Class echo against the Steps | 23,490 problems. All 2,533 challenge problems are in this. 3 challenge echoes use another right example than the Steps. All 3 are true. |
| Materials line there when Concrete uses things | 33,675 of 34,039. I read 15 of the other 364: they use fingers, clapping or thinking, so no line is needed. |
| Stacked fractions in the echo | The code handles whole numbers, answer parts and blanks. No fraction in the echo data has a form that it would split wrongly. |

## Faults

### Serious: the teacher reads something wrong for this slide
31 single-problem slides, all read by eye. That is about 2 in 1,000 of 16,101. Wrong lines can still hide where the numbers happen to match.

1. **Look for gives another problem's answer: 6 slides.**
   - g4-translation 18, 19 and 22: "No. B is bigger. Every vertex must move 3 squares." It belongs to slide 14. The Ask names a student who is not on the slide.
   - g2-estimate-answers 11: 300 + 50 = 350. The slide is 547 − 22.
   - g1-compare-number-sentences 24: 20 − 7 and 8 + 5. The slide is 19 − 5 = 8 + 6.
   - g1-describe-movement 27: "1 left, 1 right". The slide moves 2 squares.
2. **Say or Ask is for another problem, or is broken: 8 slides.**
   - Broken sums: g3-11-times-table-and-division-facts 14 ("What is 1.10 × 3?"), g3-make-a-whole-with-hundredths 9 ("What is 100 + 60100?"), g3-make-a-whole-with-tenths 14 ("What is 0.8 + 02?").
   - Another problem: g2-interpret-bar-charts 13 (asks about a dog; the chart has no dog), g1-multiplication-sentences 14 (shoes), k-the-number-line-to-100 20 (from 65; the line is 50 to 60), k-count-from-50-to-100 20 (from 75; the slide is 85), k-tell-the-time-to-the-hour 21.
3. **The common mistake is the right answer: 2 slides.** g4-lines-of-symmetry 16 ("Circles Yes"; Yes is right) and g4-regular-and-irregular-polygons 15 ("Says regular"; regular is right).
4. **The common mistake is from another problem: 13 slides.** g1-add-two-2-digit-numbers-not-across-a-10 14, g1-four-operations-with-lengths-and-heights 15, g1-introduce-the-multiplication-symbol 14, g1-interpret-pictograms-1-1 19, g1-solve-one-step-word-problems-within-20-using-bar-models 15 and 17, g1-subtract-two-2-digit-numbers-not-across-a-10 14, g2-add-1s-across-a-10 13, g2-compare-and-order-unit-fractions 14, g5-compare-and-order-denominator 15, g5-solve-problems-with-multiplication 14, g5-subtract-mixed-numbers 15, g5-the-first-quadrant 14. Two more are small: g1-numbers-to-20 33 has the wrong name, and g1-count-in-2s-5s-and-10s 16 says rods for counters.
5. **Class echo is wrong: 2 slides, and the class says it aloud.** g1-10-more-10-less 13 says 8, 14, 31 and 63 dh (right: 5, 12, 25 and 76). g1-estimate-numbers-on-a-number-line 23 says "between 50 and 60, about 58" (right: about 42).

### Medium
6. **You Do answers slides ask about a problem that is gone: about 70 of 952.** Grade 3 has 24, Grade 2 has 20, Grade 5 has 14, Grade 1 has 10, Grade 4 and K have 1 each. Example: g2-sharing-and-grouping 18 asks "How many stickers does each person get?" and names Dana, who is not there. It looks like the old challenge problem's question stayed when the problem changed. A script found them by names and numbers. A few can still be used as an extra question.
7. **Materials on the You Do answers slide do not match the directions: 113 lines in 105 lessons.** The same directions on the problem's own slide have another line. I read 25 at random: 19 were wrong, 5 were small differences, 1 was the same. Examples: "7 blank cards" for a clock (g2-solve-problems-with-time 19), "24 linking cubes" for a toy clock (g1-hours-in-a-day 18), 11 cubes for a tower of 14 (g1-word-problems-join-and-take-away 18). A teacher sees this in Support when that problem is picked on the answers slide.
8. **Concrete help on many challenge problems says nothing: 1,734 slides in most lessons.** "Use the counters to make 1 answer. Check it. Does it fit the question? Change it to make a different answer." Only the name of the thing changes. It does not say how to start. That is about 1 in 9 single-problem slides, and SPED students need this help most there.
9. **Ask often checks an answer and seldom asks for a reason.** Of 16,523 questions, 2,802 are a bare sum ("What is 32 + 15?"), 1,549 repeat the slide's words, and 131 start with why, how do you know or how can. 193 say only "What did you get for problem 1?" or "What is your answer?".

### Small
10. **153 problem slides have an answers-slide line in the data** ("Mark your own work with a colored pen", and the question of problem 1). Nearly all are in 44 lessons in Grades 4 and 5. The player hides these and uses the lesson's older notes, so the teacher should not see them. The data is still wrong and could show if that rule changes.
11. 88 slides with several problems have a common mistake that is also the right answer of another box. Many name the problem ("Writes 12 for 6"). Some do not ("Writing 5: reading the ones").
12. The repo's own checker (`check_guide3.py`) gives over 5,000 failures. Most are its old length and one-question rules. It should be brought up to date, because nobody can see a real fault in that list.

## The 60 slides by eye
- A new teacher with 5 minutes would know what to say on almost all of them. The Say, Ask and Look for were true and about that slide on all 60.
- The common mistake is the best part. It says what the student writes and why ("Writes 70: forgets the 10 tens from the exchange").
- The Class echo is short and gives the idea first, then the answer. The middle length is 14 words in Pre-K and 19 in Grade 5. The longest is 36.
- Weak spots: the odd question on pk-bonds-to-10-2-parts 17 ("Put this many on the ten frame. How many gaps?"), the empty Concrete help on 9 of the 60 slides, and "10 lives in the tens" (g4-10-100-1000-10000-100000-more-or-less 11), which an English learner may not understand.

## Verdict for each feature
| Feature | Verdict | Why |
|---|---|---|
| F57 Must say and Full guide | Works with a fault | Right on nearly every slide. Faults 1 to 4 and 6. |
| F58 Support tab | Works with a fault | Echo and directions fit the problem. Faults 7 and 8. |
| F59 Materials line | Works with a fault | Right on problem slides in the samples read. Fault 7 on answers slides. |
| F60 Class echo | Works with a fault | 2 wrong lines in 34,077. |
| F107 Stacked fractions | Works, by its code and data | Not seen on a screen. |
| F108 | Not scored | Minutes, next lesson, place colors, slide numbers and the Print box need a screen. |

## Verdict for each PR
| PR | Verdict | Why |
|---|---|---|
| 515 | Not checked here | Same reason as F108. |
| 518 | Works with a fault | One echo for each problem, sums true. The 2 wrong echo lines remain. The slide picture part was not checked here. |
| 542 | Works, by its code | The line is written only in Support, above Concrete. |
| 544 | Works with a fault | It says every line matches the directions. 113 lines on answers slides differ, and most of the 25 read were wrong. |
| 547 | Works | No challenge echo goes against its Steps. 3 use another true example. |
| 552 | Not tested | The code has a rule that drops such numbers. I did not make new problems. The same fault is in 2 of the lessons' own notes (fault 3). |
| 561 | Works with a fault | I found no lesson with its Extra Practice notes in the old order. Single wrong notes remain (faults 1 to 4). |
| 576 | Works, by its code and data | Not seen on a screen. |
| 577 | Works in what was checked | Exit notes and echoes agree with the new exit answers. A few I Do notes give only one part of a two-part answer, for example g4-mental-strategies 10 and g5-powers-of-10 9. I did not count them. |

## Scores (1 to 5)
| Area | Score | Why |
|---|---|---|
| Teaching | 4 | A new teacher knows what to say, and the mistakes are real ones. |
| Coherence | 4 | Notes, echo, Steps and slide agree, except on about 70 answers slides and the slides listed. |
| Steps (directions) | 3 | Clear on normal problems. Empty on 1,734 challenge slides. |
| ELL and SPED | 4 | Short echo with the key word in bold. The empty help on challenge problems keeps it from 5. |
| Accuracy | 4 | No false sums found, but 31 slides give a teacher or class the wrong line. Those 31 slides are capped at 2. |
| Talk with a reason | 3 | Each lesson has one partner talk about who is right. Most other questions ask for the answer only. |

## Most useful mends
1. Correct the 31 slides in faults 1 to 5. The list is complete for what was found.
2. Copy each problem's Materials line from its own slide to the answers slide (113 lines).
3. Write a new question for the answers slides in fault 6 (about 70).
4. Give each challenge problem one real first step in Concrete.
5. Change some bare sums to a question that needs a reason.

## Not checked
- Nothing was looked at in a browser: no Must say, Full guide, Support tab or echo strip was seen on a screen.
- F108, PR 515, and new numbers (PR 552) were not tested.
- The 138 review days were not checked.
- Pictures were not looked at, so a note about a picture was checked only against the slide's words and answer.
