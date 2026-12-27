# Second look (fresh reviewer, 26 Dec 2026)

All 21 opened at 1366x768 before and after Show answer (Steps played to the end for 7 and 10; 2 read from extra.pdf). Nothing in the repo was changed.
**19 confirmed, 2 partly, 0 wrong.** Severity is mine.

| # | Lesson, slide | Verdict | What I saw | Severity |
|---|---|---|---|---|
| 1 | pk-bonds-to-10-2-parts, slide 15 | confirmed | 6 red counters in the frame, Guide says "Count the 4 counters", mistake "Draws 4" is the right answer | serious (teacher only) |
| 2 | pk-combine-shapes-with-4-sides, slide 20 | confirmed | extra.pdf: two boxes about 3 wide by 2 high under "Draw 1 line in each square"; slide has true squares | medium |
| 3 | pk-composition, slide 15 | confirmed | picture 1 and 2 apples; Ask "3 and 2 in all?", look for 3, mistake "Circles 3" | serious (teacher only) |
| 4 | pk-copy-2-d-shape-pictures, slide 19 | confirmed | model mast dark brown, answer mast bright orange, bar says brown | medium |
| 5 | pk-copy-and-continue-patterns, slide 10 | confirmed | pattern beads bright pink, answer bead dark purple-red; bar says pink | serious |
| 6 | pk-create-own-pattern-rules, slide 17 | confirmed | box says red, red, blue; necklace is red, blue, red, blue and prints "My rule is red, blue." | serious |
| 7 | pk-find-0-to-5, slide 16 | confirmed | Steps 4 of 4: ring on 0, words and dots say 4 | serious |
| 8 | pk-find-a-balance, slide 16 | confirmed | cup alone on a level scale before Show answer; it is the open drawing task, plum scale beside it is balanced | medium |
| 9 | pk-replicate-and-build-scenes-and-constructions, slide 9 | confirmed | copy has black cat, orange-faced figure in red, other car; the places are right | medium |
| 10 | pk-represent-0-to-5, slide 17 | confirmed | Steps 4 of 4: ring on 0, words and pictures say 3 | serious |
| 11 | k-add-and-subtract-within-5-written-vertically-column-form, slide 15 | confirmed | slide 1 + 1 apples, Guide 4 − 2 balloons; Class echo on the same card is right (1 add 1 is 2) | serious (teacher only) |
| 12 | k-add-and-subtract-within-5-written-vertically-column-form, slide 17 | confirmed | slide 4 − 2 balloons, Guide 5 − 3 marbles; both answers are 2 | serious (teacher only) |
| 13 | k-build-and-draw-shapes, slide 12 | partly | square covers 3 by 3 dots, words say 2 by 2 dots; it is 2 spaces each way and Class echo says "2 across, 2 down" | small |
| 14 | k-build-and-draw-shapes, slide 23 | partly | same: 3 by 2 spaces is 4 by 3 dots | small |
| 15 | k-compare-capacity, slide 20 | confirmed | You Do answers shows 3: A, Guide Look for shows 3: B | serious (teacher only) |
| 16 | k-compare-lengths-and-heights, slide 11 | confirmed | one red ring round both towers and both letters; bar says B | serious |
| 17 | k-make-doubles, slide 13 | confirmed | big red 0 where 2 more fingers must be, next to Double 2 is 4. The fist (0) in the picture was read as the thing to copy | serious |
| 18 | k-make-equal-groups-grouping, slide 8 | confirmed | 2 big red boxes, 4 balls in each, over the 4 rings of 2 which are already there before Show answer | serious |
| 19 | k-patterns-with-2d-and-3d-shapes, slide 9 | confirmed | flat purple triangle and flat red circle for pyramid and sphere; the ring on A is right | medium |
| 20 | k-sort-objects, slide 13 | confirmed | all 8 shapes red, also in the blue circle and blue triangle boxes; bar says 3 blue circles, 3 blue triangles | serious |
| 21 | g1-add-across-a-10, slide 19 | confirmed | 5 yellow in the second frame, 2 gaps left in the first; boxes say 2 and 10 + 3 | serious |

## a) Class echo prints code: confirmed, 112 lessons
**Count.** 85 lessons (483 slides) have < or > in the Class echo of a slide after the Warm-up. 27 more have it only on Warm-up slides 2 and 3; on the one I opened (g1-compare-mass 2) no Class echo showed, so treat those as not seen. No & found. Script over the guideSlides of all 952 lessons.
**Cause.** lessons/player/guide3.js, mustEcho() line 807 takes the line as innerHTML (already `&lt;`), then stems.js sayHtml() escapes it again. guide3.js line 959 does the same when the strip is off in Settings. Fix once: decode the text first.
**Seen in the browser:** k-compare-numbers 8, g3-compare-numbers-to-10000 9, g5-compare-and-order-any-integers 9, g3-what-is-area 13 (shots-features/sl-echo-*.png). Only the Must say card of the Guide.
**Second, smaller:** 13 Look for lines in 9 files hold `&lt;`/`&gt;` in lessons/guide3 (g1-minutes-in-an-hour 25; g3-compare-decimals 19; g3-compare-numbers-to-10000 16; g4-order-and-compare-any-decimals... 15, 16; g4-order-and-compare-decimals-same... 20, 21; g5-imperial-measures 20; g5-negative-numbers 20; k-compare-any-two-numbers 16, 18, 19; k-compare-numbers-with-the-same-number-of-tens 18). In the data; not opened on screen.

Lessons (85): g1-compare-amounts-of-money, g1-compare-lengths-and-heights, g1-compare-number-sentences, g1-compare-numbers, g1-compare-objects, g1-compare-volume-and-capacity, g1-minutes-in-an-hour, g1-order-objects-and-numbers, g2-compare-and-order-non-unit-fractions, g2-compare-and-order-unit-fractions, g2-compare-angles, g2-compare-capacity-and-volume, g2-compare-lengths, g2-compare-mass, g2-compare-numbers-to-1000, g2-compare-units-inches-feet-yards-and-centimetres, g2-days-and-hours, g2-hours-and-minutes-use-start-and-end-times, g2-interpret-pictograms, g2-metres-centimetres-and-millimetres, g2-minutes-and-seconds, g2-reasoning-about-multiplication, g2-subtract-two-numbers-no-exchange, g2-units-of-time, g2-years-months-and-days, g3-compare-amounts-of-money, g3-compare-and-order-angles, g3-compare-and-order-mixed-numbers, g3-compare-and-order-non-unit-fractions, g3-compare-areas, g3-compare-decimals, g3-compare-numbers-to-10000, g3-comparison-sum-and-difference, g3-divide-a-number-by-1-and-itself, g3-hours-minutes-and-seconds, g3-hundredths-as-fractions, g3-measure-in-kilometres-and-metres, g3-multiply-by-1-and-0, g3-multiply-by-100, g3-order-decimals, g3-order-numbers-to-10000, g3-tenths-as-decimals, g3-what-is-area, g3-years-months-weeks-and-days, g4-add-and-subtract-decimals-across-1, g4-compare-and-order-fractions-greater-than-1, g4-compare-and-order-negative-numbers, g4-compare-and-order-numbers-to-100000, g4-compare-and-order-numbers-to-1000000, g4-compare-calculations, g4-compare-fractions-less-than-1, g4-compare-volume, g4-convert-units-of-length, g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds, g4-equivalent-fractions-decimals-and-percentages, g4-numbers-to-1000000, g4-order-and-compare-any-decimals-with-up-to-3-decimal-places, g4-order-and-compare-decimals-same-number-of-decimal-places, g4-percentages-as-decimals, g4-percentages-as-fractions, g4-roman-numerals-to-1000, g4-thousandths-as-fractions, g5-add-mixed-numbers, g5-compare-and-order-any-integers, g5-compare-and-order-denominator, g5-compare-and-order-numerator, g5-convert-customary-units-of-length-inches-feet-yards-miles, g5-convert-customary-units-of-weight-and-capacity, g5-convert-metric-measures, g5-imperial-measures, g5-long-division-with-remainders, g5-multiplication-as-scaling, g5-multiply-fractions-by-fractions, g5-negative-numbers, g5-numbers-to-1000000, g5-order-fractions-decimals-and-percentages, g5-problem-solving-across-strands, g5-reasoning-tasks, g5-square-and-cube-numbers, k-compare-any-two-numbers, k-compare-capacity, k-compare-numbers, k-compare-numbers-to-20, k-compare-numbers-with-the-same-number-of-tens, k-less-than-greater-than-equal-to

Warm-up only (27): g1-compare-lengths-with-a-string, g1-compare-mass, g1-count-faces-on-3d-shapes, g1-find-the-missing-number-within-20, g1-measure-in-grams, g1-word-problems-how-many-more-how-many-fewer, g1-word-problems-join-and-take-away, g2-add-2-digit-and-3-digit-numbers, g2-add-money-us-dollars-cents, g2-add-two-numbers-across-a-10, g2-add-within-20-pick-a-fast-way, g2-divide-a-2-digit-number-by-a-1-digit-number-with-remainders, g2-find-change-us-dollars-cents, g2-solve-longer-by-problems-using-bar-models, g2-subtract-within-20-think-of-the-add-fact, g3-multiples-of-3, g4-find-fractions-equivalent-to-a-non-unit-fraction, g4-multiply-and-divide-multiples-of-10-using-basic-facts-e-g-90-x-50-300-30, g5-equivalent-fractions-on-a-number-line, g5-miles-and-kilometres, g5-mixed-questions-with-fractions, g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern, g5-multiply-decimals-by-decimals, g5-round-any-integer, g5-round-decimals, g5-solve-problems-with-multiplication, g5-volume-of-composite-solids

## b) Show answer draws in another color or shape: confirmed
**Mechanism.** Not show_answers.json (that fills number boxes). lessons/player/showpic.js draws hand-made marks from lessons/player/showpic/<grade>.json, built by _kit/show_pics from drawn.json and the last Show me picture. Paint has only red, blue, yellow, green, orange, purple, black, white: **no pink, brown, gray or light blue**, and animals and 3D shapes are redrawn as simple flat shapes.
**How many.** 7,404 entries; 924 slides have painted objects. Most are fine on purpose (yellow counters added to red). I looked at 40 more likely ones, chosen by script, all grades:
- **14 wrong or confusing:** k-sort-objects 24 (blue shapes drawn red); k-addition-add-together 12 (6 yellow and 1 green candy: 7 red) and 17 (1 blue and 8 red cars: 9 red); g2-draw-bar-charts 8 (the Green bar is red); pk-copy-2-d-shape-pictures 12 (brown mast orange); pk-copy-and-continue-simple-patterns 10 (brown date orange), 12 (gray cat black), 13 (light shell and feather dark); pk-explore-own-pattern-rules 9 and 14 (gray stone black, shell orange fan); pk-explore-grouping 10 (cows are black shapes); pk-explore-length 12 (pink straw red); pk-manipulate-shapes 8 (pink triangle dark red); pk-patterns-in-the-environment 13 (pink heart red, and the words star, heart show through behind the pictures).
- **8 small:** k-make-equal-groups-sharing 8 and 19, k-find-a-half-of-a-quantity 8 (dots for candies, blue dots for red apples), g3-draw-scaled-picture-and-bar-graphs 9, pk-patterns-and-relationships 11, pk-manipulate-shapes 9, pk-compare-length 9, pk-order-and-sequence-time 11.
- **18 fine.**
With claims 4, 5, 9, 19, 20: **19 slides seen wrong.** g2-draw-bar-charts 16 (Blue bar) has the same red paint in the data. The sample was the most likely ones, so I would expect about 20 to 40 in all, not hundreds. That total is an estimate.

## c) Steps ring on the wrong choice: confirmed, 3 slides site-wide
pk-find-0-to-5 16, pk-represent-0-to-5 17, **g4-multiples-of-10-100-and-1000 14 (new: rings Jassim, while the step says Badr is right)**. Show answer is right on all three.
**Cause.** probsteps.js chSplit(): when the answer line names one choice anywhere, that one is the answer ("If you circle 0, draw no dots", "Badr: 50. Jassim multiplied by 7..."). ringsOf() uses it when the last step has no "Circle ...".
**How counted.** Same rule run over the 3,332 slides with 2 to 6 choices and compared with Show answer's choice: 13 hits, all 13 played to the last step, 3 wrong.

## d) Guide lines for another slide, or the right answer called a mistake: 11 lines in 9 lessons (Pre-K, K, Grade 1)
- Another problem: pk-composition 15; pk-bonds-to-10-2-parts 15; k-add-and-subtract-within-5-written-vertically 15, 17; k-subtraction-counting-back 9 (new: slide is 10 − □ = 4, Guide says "8 − ___ = 4"); g1-the-10-times-table 15 and 21 (Ask "What is 9 × 10?" on 3 × 10 and 5 × 10; mistake about 10 × 0).
- Wrong answer in Look for: k-compare-capacity 20.
- Right answer given as the mistake: pk-combine-2-groups 15, pk-composition-of-4-and-5 15, pk-conceptual-subitising 15 (also pk-composition 15 and pk-bonds 15 above).
- All five Pre-K ones are You Do 1, slide 15.
**How counted.** Script over 5,824 slides (no Mastery or Homework): numbers in Say, Ask and mistake against the slide, its answer and its Steps; 1,397 lines of the You Do answers slides against the answers; then I read the hits (62 mistakes, 74 sums, 53 number mismatches). A wrong line without a number (wrong animal, wrong color) would not be found, so 11 is a minimum.

## e) Subtraction drawn as two groups with a minus sign: 2 slides
k-subtraction-take-away-cross-out-how-many-left 16 (5 red − 4 blue) and k-subtraction-take-away-how-many-left 19 (5 blue − 4 blue). It shows 9 cubes for 5 − 4. Medium. g1-subtract-two-2-digit-numbers-not-across-a-10 9 has it on purpose (Bilal's mistake). Counted: all slide pictures in Pre-K, K, Grade 1 with a − in the picture and 4 or more shapes, 15 hits read by their text, the 2 opened. Steps pictures and pictures with a minus drawn as a line are not in the count.

## f) "Go to this week" opens D1 in the Enrichment weeks: confirmed, 5 grades seen
Header "This week, W29 (Apr 11 to 15): D1 Number & Operations in Base Ten", "Domain assessment given", and the chart below says This week on E (shots-features/sl-gotoweek-G1-2027-04-12.png).
| Grade | Enrichment dates | Seen wrong on |
|---|---|---|
| K | 25 Apr to 24 Jun | 24 May, 8 Jun |
| 1 | 21 Mar to 24 Jun | 12 Apr, 24 May |
| 2 | 2 May to 24 Jun | 24 May, 8 Jun |
| 3 | 9 May to 24 Jun | 24 May, 8 Jun |
| 5 | 19 Apr to 24 Jun | 24 May, 8 Jun |
Grade 4 (20 to 24 Jun) not seen in that week; the code would do the same. PK4 has no Enrichment block: right on all 4 dates. All grades were right in February. Cause: home/pacing.js line 115, `B.find(q => q.c === x.cur) || B[0]`: the current block is not found, so it falls back to the first. Serious for K, 1, 2, 3 and 5 from spring on.

## g) Feedback prints Warm-up answers: confirmed
g1-word-problems-join-and-take-away 2: the window says "10 + 5 = 15" and "3 tens and 6 ones = 36" while the boxes on the slide are empty (shots-features/sl-feedback-warmup2.png, fbans-*.png). It opens on top of the slide, so a class that sees this screen sees it; only if the teacher presses Feedback on a problem before the answers. Small to medium. The Guide beside the slide shows the same answers all the time.

## Best before and after pictures (2x, before and after, in shots-features)
ba-k-sort-objects-13, ba-k-make-doubles-13, ba-pk-copy-and-continue-patterns-10, ba-pk-copy-and-continue-simple-patterns-12.
