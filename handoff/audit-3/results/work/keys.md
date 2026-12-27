# Are the printed answers right? (F116; PRs 499, 524, 547, 567, 568, 589)
Version 6b2c26af. 952 lessons and 138 review days. My own checker; the repo's check_copies.py was not used.

## Result
**No wrong mathematical answer was found on a slide or in a printed answer key.** Share of lessons with a wrong number found: 0 of 952. Review days: 0 of 138.
Nothing serious was found. There is one answer key line that a teacher cannot match to the choices, one lesson with a word the student never sees, and small wording leftovers.
This is not proof for every picture problem. See "Not checked".

## What was checked and how
1. I read every sheet.html, extra.html and index.html: 23,213 printed problems and 24,603 slide problems. The printed answer is the text the teacher sees when the answer key view is open.
2. All 23,213 printed problems were paired with a slide. For each pair I compared the question numbers, the answer boxes and the answer text (question slide, answer slide, You Do answer list, answer key). 1,390 slide problems have no printed copy. Almost all are extra We Do and I Do slides (six are only my reader stopping early in 3 files; I read those by eye and all are right).
3. A script worked out the arithmetic on 9,945 problems again: sums, differences, products, quotients, remainders (424 number sentences), missing numbers, fractions, decimals, percents, units, comparison signs, rounding, number patterns, times, true or false, written columns, and clock hands read from the drawing.
4. For 6,478 more, the script only tested that the answer can be made from the numbers in the question. This is a weak test. I read about 1,300 of these by eye, mostly word problems and "who is right" problems.
5. I read by eye all 518 number problems that failed the weak test. All 518 are right.
6. I read every mismatch by eye. All but those listed below were wording.
7. Random sample with the picture opened: 140 problems no script can solve (seed 303, 20 in each of Pre-K, K and Grades 1 to 5), then 96 more in Pre-K, K and Grade 1 (seed 404). 235 different problems. All 235 answers are right.
8. The question numbers in all 2,042 PDFs match the web copy of the sheets.

| Grade | Lessons | Problems | Printed and paired | Arithmetic solved by script | Weak number test only | Wrong answers found |
|---|---|---|---|---|---|---|
| Pre-K | 110 | 2,144 | 1,452 | 0 | 563 | 0 |
| K | 120 | 3,067 | 2,910 | 682 | 810 | 0 |
| K review | 22 | 176 | 176 | 46 | 27 | 0 |
| 1 | 133 | 3,405 | 3,239 | 1,453 | 752 | 0 |
| 1 review | 36 | 288 | 288 | 69 | 79 | 0 |
| 2 | 151 | 3,795 | 3,661 | 1,876 | 941 | 0 |
| 2 review | 37 | 296 | 296 | 96 | 101 | 0 |
| 3 | 146 | 3,677 | 3,567 | 1,814 | 962 | 0 |
| 3 review | 29 | 232 | 232 | 122 | 52 | 0 |
| 4 | 152 | 3,868 | 3,794 | 1,980 | 1,024 | 0 |
| 4 review | 5 | 40 | 40 | 23 | 11 | 0 |
| 5 | 140 | 3,543 | 3,486 | 1,762 | 1,117 | 0 |
| 5 review | 9 | 72 | 72 | 22 | 39 | 0 |
| All | 1,090 | 24,603 | 23,213 | 9,945 | 6,478 | 0 |

## Answers that do not fit the question (not wrong numbers)
| Lesson | Problem | Printed key | Should say | Severity |
|---|---|---|---|---|
| g1-compare-volume-and-capacity | Extra Practice 6 | "pour one into the other" (this is not one of the 2 choices) | "pour each into the same glass" (the slide says this) | Medium |
| k-recognise-and-name-3d-shapes | We Do 2, Extra Practice 1 | "cuboid" (the choices are cube or rectangular prism) | "rectangular prism" (the slide says this) | Medium |
| g1-recognise-three-quarters | We Do 1, Extra Practice 6 | "three quarters", "one quarter" (the choices say fourths) | "three fourths", "one fourth" | Small |
| g1-count-in-fractions-up-to-a-whole (Check 5), g1-find-three-quarters (Check 6), g2-understand-the-whole (We Do 1), g3-convert-mixed-numbers-to-improper-fractions (Extra 5), g4-compare-fractions-less-than-1 (You Do 2) | 5 problems | quarter, quarters | fourth, fourths, as on the slide | Small |
| g5-draw-pie-charts | I Do 2 | "The pie chart in the Learn box." The Learn box on the paper has no picture. | apple 100°, banana 50°, grapes 30°, orange 180° (as on the slide) | Small |

I looked for British words in every key (cuboid, metre, litre, colour, and quarter where the page and slide say fourth). That gives 2 cuboid problems and 7 quarter problems.

**A different number on the paper than on the slide.** In 2 lessons one We Do slide is not on the paper, so the numbers after it move by 1. g1-introduce-the-multiplication-symbol: paper We Do 2 and 3 are slides 3 and 4. k-addition-problems: paper We Do 2 is slide 3. Small. The answers are right.

**The same list said twice in one key.** 9 problems, for example g2-add-and-subtract-100s Extra 6: "There are 5 answers: 400, 500, 600, 700, 800. 400, 500, 600, 700 and 800." The others: g1-10s-on-the-number-line-to-100 Extra 14, g2-count-in-fractions-on-a-number-line You Do 4, g2-represent-numbers-to-1000 Extra 7, g3-divide-a-2-digit-number-by-10 Extra 7, g3-perimeter-of-regular-polygons Extra 7, g4-draw-line-graphs You Do 6, k-tens-to-100 You Do 4, k-the-number-line-to-20 Extra 6. Cosmetic.

## Old faults looked at again
| Old fault | Now |
|---|---|
| "17 − 9" key said 40 | Mended. g1-subtract-across-10 Extra 1 says 17 − 7 = 10, 10 − 2 = 8. Every other 17 − 9 (g1-fact-families Exit 1, g1-mixed-review-3, g2-make-connections, g2-subtract-within-20, g2-tell-the-time-to-5-minutes) also says 8. |
| g5-vertically-opposite-angles | Mended. All 24 printed answers were read. The angle answers fit the angles printed on the page (for example 62°, 118°, 118°). |
| k-subtract-ones-using-number-bonds, You Do 6 | Mended. It is now Extra Practice 5: 8 − 5 = 3, 18 − 5 = 13. The lesson has 5 You Do problems. |
| g4-multiply-a-2-digit-number-by-a-2-digit-number, Extra 5 | Mended. 50 × 60 = 3,000, 423 is too small, the placeholder 0 is missing, 47 × 63 = 2,961. Slide and paper agree. |
| Dividing with remainders (g4-divide-with-remainders) | Right. Every quotient and remainder was worked out again, also in g2, g3 and g5. |

## Not checked
- About 12,500 problems, mostly picture problems (count, circle, color, draw), were compared slide to paper only. Their answers were not worked out one by one, apart from the sample. If slide and paper share the same mistake there, I would not have seen it. Pre-K rests on 52 sampled problems and the comparison.
- The PDFs were compared by their question numbers only, not their pictures. The student PDFs carry no answers.
- Homework, Mastery rows, tests, Show me steps and the Class echo are not part of this file. So PR 547 (echo) was not checked here.
- Whether an answer covers part of a picture on the slide was not checked here (PR 589, position only).
- The answer key view was read from the page data, not opened in a browser.
