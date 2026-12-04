# Guide3 status (SAY / ASK / LOOK FOR per slide)

Rules, slide order and the checker: `handoff/guide3/README.md`. Run `PYTHONDONTWRITEBYTECODE=1 python3 lessons/guide3/check_guide3.py` (must show 0 failures) before every push.
One section per grade; each grade's agent edits only its own section.

## Pilot summary (PK4 + G3; for Tim and the coordinator)

**PK4 and G3 pilot lines are ready.** The simplify-player session can read `lessons/guide3/<slug>.json` first and fall back to its own derivation when a lesson has no file (format and slide numbering: `handoff/guide3/README.md`; slide n = the n-th `<section>` of `lessons/<slug>/index.html`, the player's `#slide=n`).

- Checker: `PYTHONDONTWRITEBYTECODE=1 python3 lessons/guide3/check_guide3.py` checks slide coverage and order, LOOK FOR answers against each slide's own answer, one-sentence SAY, one-question ASK, word limits per grade, US spelling, no em dashes, no "test"/"TA". Result over every file on the branch at the pilot's end: **0 failures** (see the grade sections for counts).
- Screenshots (1366 x 768, the real player slide on the left, the 3 lines on the right): `handoff/guide3/shots/<slug>-sNN.png`, 4 slides per pilot lesson (Warm-up, first I Do, a We Do, Exit), 40 in all. Made with `lessons/guide3/preview.html?slug=<slug>&n=<slide>` (a new page, not linked from the site; arrow keys step through the slides). Checked by eye: lines match the slide, nothing clipped.
- Tests: `menus_test.js` 110 passed, 0 failed.

### Full job size (all 935 lessons with slides: 19,372 slides)

| grade | lessons | slides | slides per lesson |
|---|---|---|---|
| PK4 | 110 | 1,961 | 17.8 |
| K | 119 | 2,808 | 23.6 |
| G1 | 128 | 2,794 | 21.8 |
| G2 | 149 | 3,153 | 21.2 |
| G3 | 144 | 2,946 | 20.5 |
| G4 | 150 | 3,031 | 20.2 |
| G5 | 135 | 2,679 | 19.8 |

Split (as the coordinator started it): one agent per grade, each writing only `lessons/guide3/<its grade prefix>-*.json` and its own section below, running `--grade <g>` before every push (commit, `git pull --rebase origin guide3`, push). About 2,700 to 3,200 slides per agent. A pace of about 20 lessons per agent session (one lesson is one careful read of the slides plus its lines) means 6 to 8 sessions per grade. Batches of 10 lessons per commit keep each push small. A grade agent never edits the checker; checker changes come from the PK4/G3 owner (here) so every grade is checked the same way.

### Questions for Tim (each with a recommendation)

1. **Slides with several problems** (Warm-up, Check, the You Do list, a 2-card Exit): LOOK FOR lists every answer with its number ("1: 28 · 2: 69 · 3: < · 4: 324"), and the question slide and its answers slide share these answers (the ASK differs). *Recommendation: keep; the teacher sees every answer on the slide where students work.*
2. **Mistake line on multi-problem slides**: one mistake only (the most common across the boxes). *Recommendation: keep one; More help still has the per-problem "Watch for".*
3. **Names on the slides**: some lessons use names that are not Qatar names (Teddy, Annie in G3 Related facts and What is area). The lines follow the slide, so the teacher's words match what students see. *Recommendation: rename in the lesson generators (a separate job); the guide3 lines then get a one-line find-and-replace.*
4. **"dice" for one die** on PK4 slides (Find 4 and 5): the lines avoid the word ("the dots"). *Recommendation: say "dot cube" on the slides too, in the next wording pass.*
5. **Title and Learn slides** have no answer: LOOK FOR "right" is a good answer to the ASK, and "mistake" is the lesson's main misconception. *Recommendation: keep.*
6. **Extra Practice slides that repeat a We Do problem** (for example G3 Round to the nearest 10, slides 12 and 18): new SAY/ASK wording, the same answer. *Recommendation: either is fine; G2 reuses the We Do lines word for word. Tim to pick one for all grades (I suggest reuse: less to read, the same answer).*

## PK4 (pilot)
Pilot done: 5 lessons, 91 slides, checker 0 failures (`--grade pk`).
- `pk-find-4-and-5` (counting, 20 slides), `pk-combine-2-groups` (addition, 20), `pk-compare-mass` (measurement, 17), `pk-compare-circles-and-triangles` (shape, 17), `pk-copy-and-continue-simple-patterns` (patterns, 17).
- Words: SAY at most 10 words, ASK at most 8; "in all", never "altogether".
- Left: 105 PK4 lessons (after Tim checks the pilot).
- PK4 part A: 52 of 52 done. Lesson notes: `pk-explore-grouping` slides 6, 7, 9, 10, 11 and 15 say "altogether" on the slide (PK4 lines say "in all").
- PK4 part B: 52 of 53 done (left: pk-visualise-from-different-positions). Lesson notes: `pk-sharing` slides 6 to 9, 12 and 15 and `pk-verbal-counting-beyond-20` slide 6 say "altogether"; slide 14 answer 2 says "2 buttons on each plate" for a share between 4 teddies.; `pk-talk-about-time` slide 1 says "in one minute" but slides 9 and 15 say "in 30 seconds".

## G3 (pilot)
Pilot done: 5 lessons, 112 slides, checker 0 failures (`--grade g3`).
- `g3-represent-numbers-to-1000` (place value, 24 slides), `g3-round-to-the-nearest-10` (place value, 25), `g3-related-facts-multiplication-and-division` (multiplication and division, 19), `g3-subtract-two-fractions` (fractions, 22), `g3-what-is-area` (measurement, 22).
- Left: 139 G3 lessons (after Tim checks the pilot).

G3 part B: 43 of 70 done (next: g3-round-to-the-nearest-10-100-or-1000)
G3 part A: 46 of 69 done (6s times-table to correspondence problems, then count beyond 1 onward; next: g3-efficient-subtraction)

## K

- Lessons done: 119 / 119. Slides written: 2,808.
- Checker (`--grade k`): 119 lessons, 2808 slides checked: 0 failures.
- Method: each slide's lines come from that slide's own prompt, answer box and per-problem guide (`window.LESSON.guideSlides`: Introduce, Watch for) in `lessons/<slug>/index.html`, shortened to the K word limits; then every checker failure and every weak line found in review was rewritten by hand. Multi-problem slides list every badge answer from the slide's answers slide. Sign answers name both numbers ("40 < 70"). True/False slides name the speaker ("Is Tiny right?") and, where the claim is wrong, the mistake states the wrong belief ("Thinks 1 less than 6 is 7.").
- Odd things (lessons not changed; for Tim):
  - `lessons/index.json` slide counts are out of date for 55 K lessons (e.g. k-1-less says 25; the built page has 30 slides). The lines follow the built page.
  - Some K slides use names that are not Qatar names (Jack, Max, Ron, Kim, Ben, Kay, Sam, Alex, Tom, Ned, Mo, Jo). The lines use the slide's own names so they match.
  - Draw, estimate and "show it 2 ways" slides have no single answer; LOOK FOR describes a right drawing (e.g. "Any 3 lines through the middle").
  - k-1-more-1-less slide 26: the lesson's own Watch for ("Writes 1 less than 10 is 19 or 0") does not match the problem (1 more than 36, 1 less than 41); the guide line uses "Writes 35 or 42: goes the wrong way."
  - Many Warm-up / Check slides hold 3 or 4 problems; the ASK line asks about one of them (box 1 on the question slide, box 3 or C on the answers slide).

## G1

- Lessons done: 128 / 128. Slides written: 2,794.
- Checker (`--grade g1`): 128 lessons, 2794 slides checked: 0 failures.
- Odd things found so far (lessons not changed; for Tim):
  - Some slides use non-Qatar names (Max, Rosie, Sam, Jack, Kim, Alex, Ben, Ana, Lin, Dora, Ron, Eva, Tommy, Jo, Annie, Kay). The lines use the slide's own names.
  - g1-find-three-quarters slide 12 (We Do 4) and its Extra copy: the choices are labeled A to D but the answer says "b) 6" (lowercase). The lines say "b) 6" as the slide does.
  - Some slugs say "us-dollars-cents" or "pound" but the slides use riyals and dirhams. g1-measure-in-centimetres measures with cubes, not centimeters.
  - g1-recognise-tens-and-ones Extra 7: "Tiny says the number is 14" but the answer is 86, so the picture must carry the real number.
  - g1-use-arrays, g1-use-lines-of-symmetry-to-complete-shapes, g1-write-numbers-to-100-in-expanded-form, g1-write-numbers-to-100-in-words: no lesson errors found. Extra Practice slides that repeat a We Do slide reuse its lines word for word (e.g. g1-use-arrays 16 = 11, 22 = 12).

## G2

Lessons done: 149 / 149. Slides written: 3153. Checker (`--grade g2`): 0 failures.
Notes:
- Slides with several problems (Warm-up, Check, You Do list, 2-card Exit) list every answer with its badge, taken from the slide's own answers slide.
- Extra Practice slides that repeat a We Do problem word for word reuse that We Do slide's lines.
- g2-fractions-and-scales slide 14 (You Do answers), problem 3: the answer text ends with a stray "Choose liter." (looks like a leftover from the problem wording).
- g2-number-line-to-100 slide 22 (also teacher notes): the answer says 27 is "a little before halfway between 20 and 30". 27 is a little PAST halfway (25). The guide says "past".
- g2-read-time-on-a-digital-clock slide 3, warm-up box 2: the answer is just "20" for "What time does the clock show?" (it means 20 minutes past). A time would be clearer.
- Left (15): g2-the-3-times-table, g2-the-4-times-table, g2-the-8-times-table, g2-turns-and-angles, g2-two-way-tables, g2-understand-the-denominators-of-unit-fractions, g2-understand-the-numerators-of-non-unit-fractions, g2-understand-the-whole, g2-unit-fractions-of-a-set-of-objects, g2-units-of-time, g2-use-am-and-pm, g2-use-arrays, g2-use-scales, g2-what-is-perimeter, g2-years-months-and-days.
- g2-tell-the-time-to-the-minute slide 3, warm-up box 2: the same short answer "20" for "What time does the clock show?".
- Left (15): g2-the-3-times-table, g2-the-4-times-table, g2-the-8-times-table, g2-turns-and-angles, g2-two-way-tables, g2-understand-the-denominators-of-unit-fractions, g2-understand-the-numerators-of-non-unit-fractions, g2-understand-the-whole, g2-unit-fractions-of-a-set-of-objects, g2-units-of-time, g2-use-am-and-pm, g2-use-arrays, g2-use-scales, g2-what-is-perimeter, g2-years-months-and-days.
- g2-tell-the-time-to-the-minute slide 3, warm-up box 2: the same short answer "20" for "What time does the clock show?".
- Left (11): g2-two-way-tables, g2-understand-the-denominators-of-unit-fractions, g2-understand-the-numerators-of-non-unit-fractions, g2-understand-the-whole, g2-unit-fractions-of-a-set-of-objects, g2-units-of-time, g2-use-am-and-pm, g2-use-arrays, g2-use-scales, g2-what-is-perimeter, g2-years-months-and-days.
- g2-tell-the-time-to-the-minute slide 3, warm-up box 2: the same short answer "20" for "What time does the clock show?".
- g2-understand-the-numerators-of-non-unit-fractions slides 12 and 21 ("Complete the sentence." / "Complete."): the slide shows only the bar; the sentence ("3/4 is ___ lots of 1/4", "5/6 is ___ lots of 1/6") is missing. Slide 19 shows it.
- Left (8): g2-understand-the-whole, g2-unit-fractions-of-a-set-of-objects, g2-units-of-time, g2-use-am-and-pm, g2-use-arrays, g2-use-scales, g2-what-is-perimeter, g2-years-months-and-days.
- g2-tell-the-time-to-the-minute slide 3, warm-up box 2: the same short answer "20" for "What time does the clock show?".
- g2-understand-the-numerators-of-non-unit-fractions slides 12 and 21 ("Complete the sentence." / "Complete."): the slide shows only the bar; the sentence ("3/4 is ___ lots of 1/4", "5/6 is ___ lots of 1/6") is missing. Slide 19 shows it.
- "Compare. Write or =." with the "<, >" missing from the prompt: g2-units-of-time slides 8, 11, 14 (problem 2), 15, 18; the same text is in g2-compare-angles, g2-divide-a-2-digit-number-by-a-1-digit-number-no-exchange and g2-metres-centimetres-and-millimetres.
- Left (5): g2-use-am-and-pm, g2-use-arrays, g2-use-scales, g2-what-is-perimeter, g2-years-months-and-days.
- g2-tell-the-time-to-the-minute slide 3, warm-up box 2: the same short answer "20" for "What time does the clock show?".
- g2-understand-the-numerators-of-non-unit-fractions slides 12 and 21 ("Complete the sentence." / "Complete."): the slide shows only the bar; the sentence ("3/4 is ___ lots of 1/4", "5/6 is ___ lots of 1/6") is missing. Slide 19 shows it.
- "Compare. Write or =." with the "<, >" missing from the prompt: g2-units-of-time slides 8, 11, 14 (problem 2), 15, 18; the same text is in g2-compare-angles, g2-divide-a-2-digit-number-by-a-1-digit-number-no-exchange and g2-metres-centimetres-and-millimetres.
- g2-use-arrays slide 21: the answer says "2 rows of 5 is 10, 3 rows of 5 is 15"; for 5 equal rows it should be "5 rows of 2 is 10, 5 rows of 3 is 15".
- Left (2): g2-what-is-perimeter, g2-years-months-and-days.
- g2-tell-the-time-to-the-minute slide 3, warm-up box 2: the same short answer "20" for "What time does the clock show?".
- g2-understand-the-numerators-of-non-unit-fractions slides 12 and 21 ("Complete the sentence." / "Complete."): the slide shows only the bar; the sentence ("3/4 is ___ lots of 1/4", "5/6 is ___ lots of 1/6") is missing. Slide 19 shows it.
- "Compare. Write or =." with the "<, >" missing from the prompt: g2-units-of-time slides 8, 11, 14 (problem 2), 15, 18; the same text is in g2-compare-angles, g2-divide-a-2-digit-number-by-a-1-digit-number-no-exchange and g2-metres-centimetres-and-millimetres.
- g2-use-arrays slide 21: the answer says "2 rows of 5 is 10, 3 rows of 5 is 15"; for 5 equal rows it should be "5 rows of 2 is 10, 5 rows of 3 is 15".
- All 149 G2 lessons done.

## G4
133 / 150 lessons done, 2701 slides. Checker (`--grade g4`): 1 failure, on purpose: a wrong lesson key, listed below.
Method: lines written per slide from each lesson's slides, answers and notes (lessons/<slug>/index.html); multi-problem slides (Warm-up, Check, You Do, Exit) list every answer.
Extra Practice slides that repeat a We Do problem reuse that We Do slide's lines word for word (coordinator rule).
Lesson answers that look wrong (the guide line gives the right math; lessons not changed):
- g4-decimals-up-to-2-decimal-places slide 12 (We Do 3): "Which number has 5 in the tenths? a) 53 b) 5.3 c) 0.53 d) 0.35". The key says b) 5.3, but in 5.3 the 5 is in the ones; the right choice is c) 0.53. The def (lessons/_kit/defs/g4_decimals_up_to_2_decimal_places.py line 56) and its teacher notes need the fix. Guide line: right "c) 0.53".
- Not a key error, but a wording note: g4-measure-angles-up-to-180 slide 13 notes say "(test question)"; the house rule says "assessment".

Still to do (17 lessons):
- g4-subtract-decimals-with-the-same-number-of-decimal-places
- g4-subtract-fractions
- g4-subtract-from-a-mixed-number
- g4-subtract-from-a-mixed-number-breaking-the-whole
- g4-subtract-two-mixed-numbers
- g4-subtract-whole-numbers-with-more-than-four-digits
- g4-thousandths-as-decimals
- g4-thousandths-as-fractions
- g4-thousandths-on-a-place-value-chart
- g4-translation
- g4-translation-with-coordinates
- g4-two-way-tables
- g4-understand-and-use-degrees
- g4-understand-negative-numbers
- g4-understand-percentages
- g4-use-fractions-as-operators
- g4-use-known-facts-to-add-and-subtract-decimals-within-1

## G5
Lessons done: 128 / 135. Slides written: 2546. Checker (`--grade g5`): 0 failures.
Still to do (7): g5-use-ratio-language, g5-use-scale-factors, g5-vertically-opposite-angles, g5-volume-counting-cubes, g5-volume-of-a-cuboid, g5-volume-of-composite-solids, g5-write-and-interpret-numerical-expressions-words-to-expressions-expressions-to-words.
- Multi-problem slides (Warm-up, Check, You Do lists and answers, 2-card exits) list every badge answer exactly as the slide gives it.
- Extra Practice slides that repeat a We Do problem reuse that We Do slide's lines word for word (found by matching the slide HTML).
- Slides that say "Test ..." (e.g. g5-rules-of-divisibility) get "check" in the lines.
- Odd: several lessons use names that are not Qatar names (Dora, Tommy, Whitney, Rosie, Scott, Ron, Eva, Max, Sam, Jack, Huan ...); the lines avoid adding new ones.
- Odd: some exit tickets have only 1 card (e.g. g5-number-line-to-10000000, g5-ratio-and-fractions, g5-primes-to-100, g5-read-and-interpret-pie-charts).
- Odd: g5-formulae We Do 3 says "Test it with 1 spider." on the slide itself; lessons/index.json slide counts are stale for some lessons.
