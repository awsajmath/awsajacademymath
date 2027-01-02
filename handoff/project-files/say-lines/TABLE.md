# Say-line number sentences: before and after

Fixed (Say lines only; Ask, Look for and Why untouched):

| Lesson | Slide | Slide shows | Say before | Say after |
|---|---|---|---|---|
| g2-make-connections | 14 | 15 − 8 = 7. Use it. 150 − 80 | Use 13 − 6 = 7 to help you. | Use 15 − 8 = 7 to help you. |
| g5-2-step-function-machines | 13 | Input 2 → × 5 → + 2 | Do − 3 first, then ÷ 2. | Do × 5 first, then + 2. |
| g4-understand-negative-numbers | 21 | Order 3 °C, −5 °C, −1 °C | Find −10 and −1 on the number line. | Find −5, −1 and 3 on the number line. |

Checked and left as they are: 56 Say lines whose number sentence is false on purpose,
because they quote the slide's "Tiny says…" (or Kim, Sam, Omar, Moe, Ali, Aisha, Huda,
Filip, Noor, Max) claim for the class to check. Each one matches its slide word for word.

Left for the session fixing Ask/Look for (same slides, wrong numbers in the Ask):
- g2-make-connections slide 14: Ask "What is 130 − 60?" (slide is 150 − 80)
- g5-2-step-function-machines slide 13: Ask "What is 13 − 3?" (slide is 2 × 5 + 2)
- g4-understand-negative-numbers slide 21: Ask "Is Sam right?" (slide asks to order temperatures)

## The owner's list (say-lines-to-hand-check.csv, 62 rows), checked by hand in the player on 11 Dec

None of these lines are in lessons/guide3/*.json. They are the step-by-step (Steps button) Say lines, which the
player builds at run time in lessons/player/probsteps.js and the regen engine. So there is no Say-line data to edit for them.

**Right, no change (55 rows).** The checker misread them: angle and total lines ("180 − 122 = 58" read backwards
as "122 − 180"), times as sums ("8 × 9 = 72" read as "8 + 9"), clock times ("7:30 + 30 = 8:00"), and
long- or short-division digit steps ("58 ÷ 19 = 3", "3 ÷ 6 = 0: write 0"), which are right for that step.
g5-powers-of-10 wedo-3 and g5-negative-numbers ido-0 now read right in the player
("24,000 ÷ 100 = 240", "1 − 4 = −3"), so the list caught an older build.

**Really wrong (7 rows, 5 problems). Fixed in PR 61 (the owner chose "This thread fixes them"):**

| Lesson | Problem | Before | After | Fix |
|---|---|---|---|---|
| g2-the-2-4-and-8-times-tables | We Do 2, step 3 | So 48 ÷ 2 = 24, 12 ÷ 2 = 6, 8 ÷ 2 = 6. | So 48 ÷ 2 = 24, 24 ÷ 2 = 12, 12 ÷ 2 = 6. | slide answer boxes were 24, 12, 6, 8, 6; now 24, 24, 12, 12, 6 (slide, sheet, PDF) |
| g1-compare-number-sentences | You Do 4, step 3 | So 38 + 12 = 38 + 12 > 38 − 12 38 − 12 = 12, … | So 38 + 12 = 50, 38 − 12 = 26, 38 + 12 > 38 − 12. | probsteps.js reads "50 · 26 · …" one part per box |
| g5-short-division | I Do 2, step 4 | So 5,291 ÷ 4 = 1,322 r, 3. | So 5,291 ÷ 4 = 1,322 r 3. | probsteps.js: no comma after r |
| g4-multiples-of-10-100-and-1000 | I Do 3, We Do 3 | worked example: Split 600 into 6 × 100 … divide by 6 | 5,600 ÷ 10 = 560, 560 ÷ 8 = 70 / 6,400 ÷ 100 = 64, 64 ÷ 2 = 32 | How-to steps as a list |
| g4-efficient-division | We Do 1, You Do 3 | worked example: 7 ÷ 7 = 1. 7 ÷ 7 = 1. | 36 ÷ 3 = 12, 12 ÷ 3 = 4 / 96 ÷ 2 = 48, 48 ÷ 3 = 16 | How-to steps as a list |

Checked across all 935 lessons: the only other changes are remainder lines without the stray comma and
10 problems that now get a correct "So …" line.
