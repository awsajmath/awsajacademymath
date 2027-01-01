# Part 5: Steps (F41 to F44, F101, F102, F106, F132, F133, F134)
Audited: main 49675a306, 28 and 29 December 2026, published copy at 1366x768, 9 windows also at 1920x1080. Nothing was changed.

**Short answer:** Steps in lessons are good: the whole problem stays on top, one card is one move, the question comes before the answer, and fractions of a whole number are now very clear. Steps in homework are the weak place. In 1 of 7 homework problems the window never says the answer, and every homework window opened ends with an order to point, or with nothing, in place of a reason.

## 1. What was checked
**By eye, real clicks:** 49 random lessons (7 in each grade) with 2 Steps windows each, plus 14 windows picked to look again at old and doubtful faults. 101 windows (76 lesson, 25 homework) looked at press by press, about 560 pictures.
**By script:**
- `ones_first.py`: 1,960,730 explanations, 0 the wrong way round. It cannot see sums written without place words, or tool steps made live. My own check of sums without place words found the leftovers in 26/3-05-09.
- My check of 24,601 written Steps: 0 false sums (17 flagged ones read, all right in their place).
- My check of 12,162 homework problems and their steps.
- `steps_head_check.js`: 99 of 952 lessons, 0 faults. Stopped for time. It cannot see a box lost out of a fraction, or a top line box that is never filled.
**Not checked:** a real board or finger; F44 on tests by eye (`paper` tests are in part 11); the other 853 lessons with `steps_head_check.js`; Challenge Steps beyond FIXLIST B15 (F102: not checked by eye); Mastery problems.

## 2. Scores
| Area | Old (1st, 2nd) | New | Why, with an example | What makes it a 5 |
|---|---|---|---|---|
| Ease of use | 3, 4 | 4 | One large Next step, arrows and Escape work. Tab still leaves the window after about 10 presses | Keep Tab inside |
| Visual effectiveness | 3, 4 | 4 | The whole problem stays on top. The picture shrinks as cards grow and much of the box stays white (g1-subtract-two-2-digit-numbers-across-a-10 You Do 1) | The picture keeps its size |
| Teaching power | 4, 4 | 4 | Fraction bars add one piece at a time (6 x 1/7). Homework tells, and does not teach | A homework run that says the answer and why |
| Coherence | 4, 3 | 4 | The steps now follow their own problem, also in the ★★★ places that were wrong. The class echo still uses other sums in some | One echo from the same steps |
| Step by step quality | 3, 4 | 3 | Lessons 4. Homework: 25 of 25 windows have no Class echo, 20 say "Point to ...", 5 have no Why. 1,652 of 12,162 never say the answer. That is more than 1 in 10, so 3 is the cap | Mend 26/3-05-01 and 02 |
| ELL and SPED support | 4, 4 | 4 | Short sentences, Make it with real things, place colors | Join the run on heads ("Circle even or odd. even odd") |
| Mathematical accuracy | 4, 4 | 4 | 0 false sums in 24,601 written Steps. A few false pictures (12 edges as 1 ten and 2 ones) | Mend the 4 false pictures below |
| Thinking and talk | 3, 3 | 3 | Lessons ask one question. Many homework windows show the answer before the question or ask nothing | One question before the answer in homework too |
| Accessibility | 3, 4 | 4 | Large words, clear ring for the keyboard. Tab goes out to "Back to My Teaching" behind the window | Keep Tab inside |

## 3. Old findings
| ID | Now | What I saw |
|---|---|---|
| 26-05-01 ★★★ plays another problem's steps | fixed where seen | g1-make-equal-groups You Do 4 to 8 keys play their own steps; no mismatch in 76 lesson windows |
| 26-05-03 1 x 8 drawn as 1 and 8 | **not fixed** | g3-multiply-by-1-and-0 You Do 6: step 1 "1 × 8 is 1 group of 8" beside a bar split 1 and 8. From step 4 on ("Eman added: 1 + 8 = 9") the bar is right |
| 26-05-04 edges as a ten rod and 2 ones | **not fixed** | g1-count-edges-on-3d-shapes homework 9 |
| 26-05-05, 05-06 plates 4, 2, 3 all labeled 3 | fixed | labels 4, 2, 3, then "?" |
| 05-15 250 x 0 beside 250 x 1 | fixed | both parts shown in turn |
| 26-05-08 number in the window | fixed | Check 6, Extra Practice 6, Homework 4 and You Do 6 all agree with the slide (F106) |
| 26-05-10, D6 no question | partly | nearly every lesson window seen asks one; in homework many do not. Not counted again by script |
| 26-05-11 no Why | mostly fixed in lessons | 0 of 24,601 written sets without a Why; 8 of 76 windows seen show no Why line on the last card (the class echo card takes the place: g4-multiply-a-unit-fraction We Do 2) |
| 26-05-12 window and Guide echo differ | fixed where seen | no clash of numbers seen in the windows opened again; not counted |
| 26-05-13 place colors | fixed where seen | green hundreds, yellow tens, red ones |
| F43 Tab leaves the window | **not fixed** | 14 Tabs end on "Back to My Teaching" |
| "More steps" small old window | not fixed | 16 steps in the small box (g3 151 + 352) |
| D4 2 or 3 ways asked, fewer shown | not counted again | |
| D5 question after an earlier step said the number | partly | 95 of 24,601 written sets by my rule; the old list used a wider rule |
| D7 goal "243 + 172 = ." | fixed | 0 found |
| D8 vague goal | not counted again | |
| D16 "1 tens" in homework | **worse** by a wider count | 134 homework problems say "1 tens" or "1 ones" |
| D31 echo with another example | not opened again | |
| B15 91 Challenge pictures never fill | not checked | |
| E10 the window covers a large tool | not checked | |

## 4. Features
Scores: ease, visual, teaching, coherence, steps, ELL and SPED, accuracy, talk, access.
| ID | Verdict | What I did | Scores | Better |
|---|---|---|---|---|
| F41 shorter Steps, More steps | works with a fault | 101 windows to Done; More steps opened | 4 4 4 4 4 4 4 3 4 | More steps in the large window |
| F42 Make it to Know it | works | seen in all I Do windows | 4 4 4 4 4 5 4 4 4 | |
| F43 keys, Back, Next | works with a fault | right, left, Escape work; Tab leaves | 4 4 n/a n/a n/a 4 n/a n/a 3 | Keep Tab in |
| F44 homework | works with a fault | 25 windows | 4 2 2 3 2 3 3 2 4 | 26/3-05-01, 02 |
| F101 one question, then a Why | works with a fault | lessons yes, homework no | 4 4 4 4 3 4 4 3 4 | homework |
| F102 Challenge Steps | not checked by eye | | | |
| F106 same step number in window and Guide | works | same number in every window with the Guide open | 5 4 4 5 5 4 5 n/a 4 | |
| F132 whole problem on top | works with a fault | on top in 101 of 101. Boxes empty to the end in some fraction and "How many" heads; a box inside a fraction is lost ("1/10 + 1/2 = /10"); choices run on | 4 4 4 4 4 4 3 n/a 4 | 26/3-05-04 |
| F133 fraction bars | works | 6 windows at 1920x1080 and `frac_bars_test.js` (59 pass). One homework bar is made at once (10 x 9/10) | 5 5 5 5 5 5 5 4 4 | homework bars too; stacked 1/8 in the small boxes, not 1/8 on one line |
| F134 smallest place first | works, few leftovers | script and eye | 4 4 4 4 4 4 5 4 4 | 26/3-05-09 |

## 5. Strengths to copy
- Fraction bars: pieces on top, bar below, color changes with each group (g4-multiply-a-unit-fraction-by-an-integer We Do 2).
- A mistake shown as what the child did, then the right way (g3-multiply-by-1-and-0 You Do 6, steps 4 and 5).
- "Why is 10 × 9 too big?" with the empty corner in red (g4-area-of-compound-shapes We Do 4).
- g1-subtract-two-2-digit-numbers-across-a-10 We Do 1; g2 perimeter; Kindergarten number track.

## 6. New findings
| ID | What | Where | Count | How counted | Size | Second look | Shot |
|---|---|---|---|---|---|---|---|
| 26/3-05-01 | The homework window leaves out the number work. Homework 4, 1/10 + 1/2 = ?/10: step 1 "Make the denominators the same: 10ths.", step 2 "Add the numerators.", Done. 5/10 and 6 are never shown and the bar stays at 1 of 10. The paper key and the Guide's small "Say" have them | g5-fraction-line-plots homework 4; g2-draw-polygons 5; g2-link-multiplication-and-division 4; g4-count-through-zero 3; g3-count-beyond-1 11 | 1,652 of 12,162 homework problems: the step words never hold the answer (Pre-K 72, K 302, G1 184, G2 186, G3 290, G4 352, G5 266). Some of these show it only in the last picture | script; 6 opened | **serious** | yes, 2 fresh pages | 3-05-01-homework |
| 26/3-05-02 | Homework "Why?" is an order, not a reason: "Point to the whole bar.", "Point to one group.", "Point to the step that found the answer." No Class echo | `player/probsteps.js` (line 4250 and the lines before) | 20 of 25 seen, 5 more have no Why; 0 of 25 have a Class echo | eye | medium | yes | 3-05-01-homework |
| 26/3-05-03 | False or early picture. "79 is 7 tens and 9 ones" stands beside 8 tens and 0 ones from step 1 | k-the-number-line-to-100 Check 6 | 1 seen in 76 lesson windows | eye | **serious** | yes, at both sizes | 3-05-02-k79 |
| 26/3-05-03b | 12 edges counted as 1 ten and 2 ones, "Point to the tens." The homework file has the right steps ("An edge is where 2 surfaces meet. Count the edges you can see."), the window swaps them | g1-count-edges-on-3d-shapes homework 9; the same question in g4-round-within-100000 14, g3-find-the-rule-in-an-input-output-table 12, g2-recognise-and-describe-3d-shapes 9 | 1 seen, 4 problems of the kind | script, 1 opened | **serious** | yes (old fault) | 3-05-03-edges-ten-rod |
| 26/3-05-04 | Top line: the box in a fraction is lost ("= /10", "4/5 = /100") or boxes stay empty to the end (g5-multiply-fractions-by-integers Warm-up 4, k-months-of-the-year homework 7, g3-count-beyond-1 homework 11). A question card is only "?" (g5-measure-and-classify-angles homework 7) | see left | 6 of 101 | eye | medium | 2 of them | 3-05-01-homework |
| 26/3-05-05 | Homework picture or first step gives the answer before the question: "612 + 245 = 857" (g3-solve-addition-and-subtraction-problems homework 9), "18 is 10 and 8 more" (k-sort-3-d-shapes 8) | also g3-interpret-line-graphs 1, g4-add-decimals 14, g5-multiply-fractions 13, pk-composition 1 | 7 of 25 | eye | medium | no | |
| 26/3-05-06 | "Put on 2 zeros for the tens and hundreds." for 600 x 2 = 1,200. The zeros stand in the ones and tens. "Put on 1 zero for the tens and hundreds" for 120. It is also a trick, not a reason | `papers/fluency/G4.json`, `G5.json`; seen in g4-area-of-compound-shapes homework 5 | 314 texts | script, 1 opened | medium | no | |
| 26/3-05-07 | "1 tens", "1 ones" | homework steps | 134 problems; lesson Steps 3 (g1-mixed-review-34 We Do 1, g2-mixed-review-3 You Do 4, g3-represent-numbers-to-1000 You Do 11) | script, read | small | | |
| 26/3-05-08 | A ring or line misses its mark: ring beside "6 cm", red lines over "5 cm"; "8 is the slant side" under the 10 cm base | g5-area-of-a-parallelogram I Do 3, You Do 4 | 2 of 76 | eye | medium | no | |
| 26/3-05-09 | Leftover big place first, against the owner's rule: say line "40 + 30 = 70. 7 + 5 = 12" | g2-multiply-by-8 Warm-up 4, g3-round-to-the-nearest-100 Warm-up 1, g1-subtract-two-2-digit-numbers-across-a-10 You Do 6 step 1, g2-estimate-answers I Do 2 and Exit 1, g1-calculate-with-money You Do 6 (20s then 5s), g5-recipes Check 7 | 8 sets | script, read | small | | |
| 26/3-05-10 | Pattern picture for "Which is more: 7 or 1?": a row 7, 1, ? that ends 7, 1, 7 | pk-recognise-and-name-3-d-shapes homework 3 | 1 of 25 | eye | small | | |
| 26/3-05-11 | Slash fractions (1/8, 4/7) in the small boxes beside stacked ones | g4-multiply-a-unit-fraction-by-an-integer I Do 1, You Do 2 | 5 of 101 | eye | small | | |

## 7. Recommendations
| Change | Who it helps | Impact | Size | Depends on | Could go wrong | Group |
|---|---|---|---|---|---|---|
| The homework window prints the "change" of each step (the number work) after its words. The data is there already | every class that goes over homework | H | S | nothing | long lines in some cards: read 30 | 1 Fix now |
| The four "How many edges?" problems keep their own steps | G1 to G4 | H | S | nothing | | 1 Fix now |
| Mend k-the-number-line-to-100 Check 6 and the first bar of 1 x 8 | those classes | H | S | nothing | | 1 Fix now |
| "The zeros are in the ones and tens." in the 314 texts, or better "6 hundreds × 2 = 12 hundreds" | G4, G5 | M | S | owner's choice of words | | 1 Fix now |
| Top line keeps the box inside a fraction and fills every box at the end | everyone | M | M | nothing | | 2 Quick win |
| **LARGE: homework Steps made by the same writer as lesson Steps.** First version: the 40 most used homework question kinds get a written reason and an echo by kind, not by problem. Worked if 0 of 25 random windows say "Point to" | going over homework, ELL | H | L | the first line above | many problems: do it by kind | 3 Bigger improvement |

## 8. Remove, merge, simplify
- More steps: 16 presses in a small box for 151 + 352. Drop it outside I Do, or open it in the large window.

## 9. Worth rethinking
- Homework facts of one line ("Which is more: 7 or 1?") may not need a window. Show answer is enough.
