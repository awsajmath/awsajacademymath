# Second look at the serious claims (Audit 3.0, main 49675a306, 29 December 2026)
Done by a reader who had not seen the old scores. Each claim was opened on a fresh page at 1366x768 with real clicks, 3.8 seconds after each animation. The scripts were pointed at the claim to prove it wrong. "Repeated" means seen on 2 fresh pages by me. Pictures: results/shots/second-NAME.png (scale 2). Nothing was changed.

| Claim | Verdict | Size | Count to trust | Picture |
|---|---|---|---|---|
| 26/3-05-01 homework Steps never say the answer | **partly** | medium (serious where the answer is nowhere) | about 1 in 10 leave it out of the step words; about 1 in 50 show it nowhere in the window | second-homework-steps |
| 26/3-05-03 "79 is 7 tens and 9 ones" beside 8 tens 0 ones | confirmed, repeated | serious | 1 | second-k79 |
| 26/3-05-03b 12 edges as 1 ten and 2 ones | confirmed, opened once | medium | 1 seen; the other 3 not opened by me | second-edges |
| 26/3-07-01 and 26/3-06-01 Scale | confirmed, repeated | serious | 13 of 16 problems opened | second-scale |
| 26/3-07-02 chart counts up for 60 - 40 | confirmed, opened once by me | serious | 1 | second-chart |
| 26/3-07-03 and 26/3-06-02 number line ends on 70, not 85 | confirmed, opened once by me | serious | 1 | second-numberline |
| A3-player-01 old sign stays | confirmed on 3 lessons, and **worse than written** | serious | at least 40 slides in 11 lessons, of 60 comparison lessons | second-sign |
| 3-02a-01 last Pre-K dates | confirmed on all 3 pacings | medium | 3 lessons Standard, 3 Priority, 2 Essential | second-pk-dates |
| k-sort-3-d-shapes, slide 9 | confirmed, repeated | serious | 1 | second-sphere |
| pk-build-numbers-beyond-10-14-20, slide 8 | confirmed, seen on slides 8 and 12 | serious | 2 seen by me, 4 in the claim | second-tower |
| pk-find-9-and-10, slide 11 | confirmed, repeated | medium | 1 | second-domino |
| g1-count-in-2s-5s-and-10s, slide 8 | confirmed, opened once | serious | 1 | second-belowzero |
| 28-11-01 class tracker bands | confirmed | serious | 8 of 8 files | second-tracker |
| 28-10-01 page 3 printed over itself | confirmed | serious, few pages | 3 files | second-pdf-overlap |
| 28-11-06 "3,667 keys with empty boxes" | **partly, count too high** | medium | about 4 in 10 of the 3,667, near 1,400 | second-key-boxes |
| 28-11-02 "358 questions with a wide box" | confirmed as boxes, not questions | medium | 358 boxes in 104 web papers | second-wide-box |

No serious row was found in 01 or 09.

## What I did for each
**26/3-05-01.** The rule read the wrong text for many problems. The 8 quick facts of each homework are changed when the page opens (homework.js, applyFluency), so the facts in homework-core.json are not the facts on the board. With my version of the rule 20 random "bad" problems were drawn; the first 7 opened showed other problems than the list. So the count of 1,652 does not measure the site. I stopped that run and measured the window itself: 28 random lessons, 352 homework problems, 333 finished (19 lost when the browser closed), 320 with a number as answer. I read only text a person can see. The window also holds hidden text that says "So the answer is 6": a script that reads all text would call it fine, which is wrong.
- Step words never hold the answer: 36 of 320 (11%). So 1 in 10 is right as a pattern.
- In 22 of the 36 the top line fills with the answer ("8 + 7 = 15").
- In 7 only the picture shows it.
- In 7 (2%) it is nowhere: 1/10 + 4/5, 7/12 + 1/6, "50, 60, 70,", "90, 80, 70,", "106, 105, 104,", "120, 119, 118,", "1 more than 8 is".
For the whole site that is near 250 problems, somewhere between 120 and 530. The first example (g5-fraction-line-plots homework 4) is true: 5/10 and 6 are never shown and the bar stays at 1 of 10. The Guide beside it does say the answer.

**26/3-05-03.** From step 1 the picture is the answer: 8 tens, 0 ones, 8 rods, beside "79 is 7 tens and 9 ones".

**26/3-05-03b.** The answer 12 is right. The way is wrong: a ten rod and 2 cubes, "Point to the tens". Medium, as nothing false is written.

**Scale.** 16 problems opened: 13 wrong, 3 right (g1-interpret-pictograms-1-1 Warm-up 2, g2-compare-mass You Do 1, pk-compare-mass You Do 1). Remove these 3 from any list. In the wrong ones a thing hangs beside the pans, stands on the wrong pan, or is not drawn. In g1-compare-mass I Do 3 the words say the can is heavier and the can sits on the high pan. A longer wait before the press did not help.

**Chart.** We Do 2 asks 60 - 40 and 80 - 30. The chart counts 10, 20 ... 80 and ends "10 more than 70 is 80".

**Number line.** Part 1 ends 15, part 2 ends 70, then Done. 15 + 70 = 85 is never said.

**Old sign.** 52 m > 25 m, then Same: 67 m, empty box, 76 m with the old > above it. The file says "press Show answer again" is a way round. It is not: the old sign turns red, the box stays empty, and only the green label is right ("Answer: <"). In g4-compare-and-order-numbers-to-1000000 slide 12 both old signs lie on each other in the first box. Only Hide answer before Same works (tried on 1 slide). The first reader's log holds 39 slides in 10 lessons; the money lesson makes it at least 40 in 11.

**Pre-K dates.** Grade page: 27 May to 27 Jun and 29 Jun to 1 Jul (Priority from 26 May; Essential 23 May to 30 May and 27 Jun to 30 Jun). home/calendar.js ends 24 June. Medium: dates only, no lesson is wrong.

**Four lessons.** Sphere and green cube are never drawn; an empty box says "sphere". The tower has no cubes and the small numbers lie on the card. The domino is cut and its numbers miss the dots. The first I Do of Grade 1 goes 0, -2, -4, -6, -8 on the number line in 5 steps. Other lessons were not searched for the same kinds.

**Class tracker.** Rules in all 8 files: 79.5% and 49.5%. In a copy I typed scores: 59, 55 and 50% turn yellow like 79%, only 49% turns red.

**PDF.** 6 pages in each file, page 3 cannot be read. The week pack on the home page is built from sheet.pdf (home/pack.js, read, not clicked), so these pages can reach paper. I did not search all PDFs again.

**3,667 keys.** The script counted every key question with a small red "Answer:" note. I looked at 30 of them drawn at random: 12 have empty number boxes, the others ask to circle, draw, color or trace, and nothing is marked on the picture. 5,517 other key questions have their boxes filled. Say it so: "3,667 key questions give the answer only as small red text; in about 4 of 10 of them number boxes stay empty."

**358 boxes.** Counted again: 358 boxes in 104 web papers. The claim said questions and 122 papers.

**Homework answers upside down (28-10-06).** The owner's decision, not a fault. Take it out of the counts.

## New serious fault found on the way
**The Guide says "1 more than 8 is 1." and "Look for 1"** at step 3 of homework 8 in k-the-number-line. In k-the-number-line-to-20 homework 8 it says "1 less than 13 is 1." The paper has the right steps ("So 1 more than 8 is 9"); the Steps window puts other ones in their place. 2 of 2 homework problems of this kind outside the quick facts; quick facts of this kind were not counted. Picture: second-8-and-1-more-is-1.
