# Second look at the teacher guide findings

Version 6b2c26af. This is a second reader who tried to prove `guide-content.md` wrong.

**How it was checked.** I read the slide, the guide file, the lesson note and the player code (`guide3.js`, `player.js`, `databundles.js`). I copied the player's hiding rules into a script and ran every slide below through them. The published bundles hold the same guide lines as the source files (952 lessons compared). I solved each problem twice. **I did not open a browser**, so "sees" means "the code sends this line to the panel".

**When a line shows.** A line of the guide file wins over the note. The player hides it only when it names another box or problem ("in problem 1", "3: ..."), when it is a filler line, or when a problem slide says "Mark your own work". None of the 31 lines meets those rules. While the Steps are open, the step's own lines show instead.

## A. The 31 slides called serious
**All 31 wrong lines are real and all 31 reach the teacher.** But I call 17 serious and 14 medium. A mistake line for another problem is odd and wastes time, but nothing in it is false. (The first reader named 2 more small ones outside the 31: g1-numbers-to-20 33 and g1-count-in-2s-5s-and-10s 16. Both are true and small.)

| Slide | Verdict | What the teacher sees | What it should be | Severity |
|---|---|---|---|---|
| g4-translation 18 | confirmed | Ask "Is Dawood right?" Look for "No. B is bigger. Every vertex must move 3 squares." | each vertex 3 right and 2 up | serious |
| g4-translation 19 | confirmed | Ask "Is Lulwa right?" Same Look for | 2 left; 3 down | serious |
| g4-translation 22 | confirmed | Ask "Is Hamad right?" Same Look for | 3 left; 2 up | serious |
| g2-estimate-answers 11 | confirmed | "What is the exact answer to 296 + 48?" "300 + 50 = 350 · Exact: 344" | 550 − 20 = 530. No, 327 is far from 530 | serious |
| g1-compare-number-sentences 24 | confirmed | "What is 8 + 5?" "True. 20 − 7 = 13 and 8 + 5 = 13." | True. 19 − 5 = 14 and 8 + 6 = 14 | serious |
| g1-describe-movement 27 | confirmed | "4 dots: 1 left, 1 right, 1 up, 1 down." | 2 squares each way | serious |
| g3-11-times-table-and-division-facts 14 | confirmed | "What is 1.10 × 3?" | What is 10 × 3? | serious |
| g3-make-a-whole-with-hundredths 9 | confirmed | "What is 100 + 60100?" | 40/100 + what makes 1? | serious |
| g3-make-a-whole-with-tenths 14 | confirmed | "What is 0.8 + 02?" | 0.8 + what makes 1? | serious |
| g2-interpret-bar-charts 13 | confirmed | "How many children have a dog?" with Look for 7. No dog on the chart | How many have a rabbit? | serious |
| k-the-number-line-to-100 20 | confirmed | "Let's count on from 65." The line is 50 to 60 | count on from 50 | serious |
| k-count-from-50-to-100 20 | confirmed | "Let's count backward from 75." | from 85 | serious |
| k-tell-the-time-to-the-hour 21 | confirmed | "Wafa says it is 12 o'clock." "Is Wafa right?" Look for 12 | Where does the minute hand point at 5 o'clock? | serious |
| g4-lines-of-symmetry 16 | confirmed | ✓ Yes, then ✗ "Circles Yes". Say "Fold on the slanted line": the line is upright | ✗ Circles No | serious |
| g4-regular-and-irregular-polygons 15 | confirmed | ✓ regular, then ✗ "Says regular: checks only the sides." | ✗ Says irregular | serious |
| g1-10-more-10-less 13 (echo) | confirmed | Class says 8, 14, 31, 63 dh (they belong to slide 23) | 5, 12, 25, 76 dh | serious |
| g1-estimate-numbers-on-a-number-line 23 (echo) | confirmed | "between 50 and 60 ... about 58" (belongs to slide 9) | between 40 and 50, about 42 | serious |
| g1-multiplication-sentences 14 | confirmed | "How many shoes are in 5 pairs?" The slide is 4 plates of 3 | How many groups? How many in each? | medium |
| The mistake line is from another problem, 13 slides: g1-add-two-2-digit-numbers-not-across-a-10 14, g1-four-operations-with-lengths-and-heights 15, g1-introduce-the-multiplication-symbol 14, g1-interpret-pictograms-1-1 19, g1-solve-one-step-word-problems-within-20-using-bar-models 15 and 17, g1-subtract-two-2-digit-numbers-not-across-a-10 14, g2-add-1s-across-a-10 13, g2-compare-and-order-unit-fractions 14, g5-compare-and-order-denominator 15, g5-solve-problems-with-multiplication 14, g5-subtract-mixed-numbers 15, g5-the-first-quadrant 14 | confirmed | For example "Agrees with Saad that 31 + 14 = 54." on 32 + 15 | the note's own mistake, "Writes 74: tens and ones swapped" | medium |


## B. The medium claims

| Claim | Verdict | What the teacher sees and what it should be | Count | Severity |
|---|---|---|---|---|
| You Do answers slides ask about a problem that is gone | **confirmed, and the count is too low** | g2-sharing-and-grouping 18 asks "How many stickers does each person get?" and "forgets Dana gets a share too". Dana and the stickers are not on the slide. It should ask about one of the problems shown. | I read all 70, not 25. 67 are right. 3 are wrong: g1-make-a-pound 18, g1-write-numbers-to-100-in-words 20 and g4-subtract-decimals-with-the-same-number-of-decimal-places 20 ask about a problem that is there. A wider search found 28 more; I read them all and 27 are right. **Total 94 of 952.** | medium |
| When it shows | | After the Next button no problem is picked, so the old question shows. When a problem is picked (a tap or the arrows), the player keeps the question only if it fits that problem best. For the first 70, that would still show it on 15. | | |
| Materials lines on answers slides differ | **confirmed** | g2-solve-problems-with-time 19, problem 1: "Materials: 7 blank cards", then "Set a geared clock to 2:15." It should be "1 clock". g1-word-problems-join-and-take-away 18, problem 1: "11 linking cubes", then "Make a tower of 14 cubes". It should be 14. | 113. I read 30: 21 wrong, 8 small differences, 1 the same in another order. 24 of the 113 are problem 1, whose line shows with no tap. | medium |
| Challenge slides have empty Concrete help | **partly** | The Concrete words are as quoted: "Use the counters to make 1 answer. Check it. Does it fit the question? Change it to make a different answer." No other line takes their place. But the help is not empty. The same Support tab shows "If stuck: Start with this one: 7/8 − 4/8 = 3/8. Ask, what could you change?" and a Visual part with the first real steps. The first reader missed this. | 1,734 slides have the plain Concrete words. **All 1,734 also have a real first answer in If stuck, a Visual part and worked steps.** The same words are in 885 boxes on answers slides. | small. The first Concrete line could name the first answer from If stuck. |
| 153 problem slides hold answers-slide lines, hidden by the player | **confirmed: hidden** | g4-subtract-fractions 16 to 19 hold "What is 5/6 − 2/3?" for other sums. The teacher does not see it. | not counted again | small |

## C. More of the same kind, not in the first list
I searched all 952 lessons in six ways: answers in Look for against the slide's answer; the same note on two slides; the same echo on two slides; names not on the slide; numbers not on the slide; and a mistake that is also the right answer. Every slide here was opened in the source and passes the player's hiding rules.

**The main cause is new.** In Grade 4 some You Do slides carry the note of an Extra Practice slide of the same lesson.

### Serious: 18 more slides
| Slide | What the teacher sees | What it should be |
|---|---|---|
| g4-problem-solving-with-coordinates 16 | Look for (6, 6) | (6, 7) and (2, 3) |
| g4-problem-solving-with-coordinates 20 | Look for (6, 6) | for example (7, 1), (7, 5), (1, 5) |
| g4-problem-solving-with-coordinates 19 | "Start at (2, 2) and add 4 each way." "What is the top right vertex?" on a triangle | the bottom side is 12, as long as the upright side |
| g4-read-and-plot-coordinates 19 | "Where is B?" "B on the y-axis at 7." | a straight line, next (7, 8) |
| g4-translation 15 | Look for "3 left; 1 up" | 3 right, 1 down |
| g4-understand-negative-numbers 17 | "Count back 6 degrees from 4" and "−2 °C" | −1, −2 |
| g4-divide-with-remainders 16 | "Which answer is definitely wrong?" "B: a remainder of 5 is too big" | 3,947 ÷ 3 = 1,315 r 2 |
| g4-regular-and-irregular-polygons 16 | "Irregular. The sides are equal but the angles are not." for a 6 cm by 3 cm rectangle. This is false. | the angles are equal, the sides are not |
| g4-3d-shapes 18 | "How many faces does a cube have?" "b) 6" | 12 edges; 6 vertices |
| g4-prime-numbers 22 | "Do you agree with Mo?" "Disagree. 2 is prime and even." | the only even prime is 2 |
| g4-prime-numbers 20 | "Do you agree with Mo?" on "Is 14 a prime number?" | What are the factors of 14? |
| pk-select-shapes-for-a-purpose 14 | "Look at the size." "The small triangle." The slide has 4 circles | the blue circle |
| g5-area-of-a-right-angled-triangle 15 | ✓ 8, then ✗ "Writes 8: forgets to halve." | 8, then 4 square cm |
| g5-form-ordered-pairs-from-corresponding-terms 13 | "Add 1 for x and add 4 for y." Look for "0, 1, 2" | add 3 for y; (0, 0), (1, 3), (2, 6), (3, 9) |
| g3-make-a-whole-with-tenths 15 | "What is 09 + 0.1?" | what + 0.1 makes 1? |
| g2-draw-bar-charts 21 | "How many chose Dog?" with Look for 7. No dog on the chart | How many chose Rabbit? |
| g3-understand-the-numerators-of-non-unit-fractions 14 (echo) | Class says "3 sevenths, 6 eighths and 5 twelfths" (slide 24) | 2 thirds, 5 ninths and 7 tenths |
| g1-10s-on-the-number-line-to-100 21 (echo) | Class says 20, 30, 40, 60, 70, 80, 90 (slide 22). The note's steps say it too | 10, 20, 40, 50, 70, 80, 90 |

**Serious total: 17 + 18 = 35 slides. The echo is wrong on 4 slides, not 2.**

### Medium
- **A line from another problem, 12 more slides:** g4-use-fractions-as-operators 16 and 17 ("Which ones are true?"), g4-round-to-check-answers 24 ("then subtract", but the sum adds), g4-multiplicative-comparison-times-as-many 18, g4-extend-growing-shape-patterns 16, g4-compare-fractions-less-than-1 15, g4-line-plots-with-fractions 16, g5-multiply-fractions-by-fractions 14, g1-measure-in-kilograms 15, g1-recognise-equal-groups 14, k-describe-position-forwards-and-backwards 20 and k-compare-lengths-and-heights 14 ("Shorter means not as high" for "Circle the taller flower"). With the 14 above: 26 slides.
- **Look for gives only one part of the answer: 25 slides, 23 in Grade 5** (1 is in the serious table). g5-mental-calculations-and-estimation 16 shows "QR 130"; the answer is QR 128. g5-multiply-decimals-by-decimals 13 shows "26"; the answer is 0.26. g5-area-of-a-triangle-counting-squares 15 and 16 leave out the area. The player has a rule that mends this, but it looks for ";", "," or "·" and these answers use a full stop.

## D. Not checked
- No screen was opened. The Steps panel's own lines were not checked.
- The 138 review days were not checked for these faults.
- The searches find wrong names, numbers and copied notes. A wrong line in plain words with no number, no name and no copy can still hide, and so can a stale mistake line that shares a number with the slide. The list of possible wrong mistake lines was long (1,094) and I read only its strongest part.
- The wider search of answers slides also marked 48 warm-up and check answers slides. They looked fine from the marked lines, but I did not open them.

## E. Scores this may change
- Accuracy: 35 serious slides instead of 31 of mixed weight, and about 1 in 500 single-problem slides. This stays far under 1 in 10.
- Steps (directions): the first reader gave 3 because Concrete was "empty on 1,734 challenge slides". That reason does not hold as written.
