# Guide3 status (SAY / ASK / LOOK FOR per slide)

Rules, slide order and the checker: `handoff/guide3/README.md`. Run `PYTHONDONTWRITEBYTECODE=1 python3 lessons/guide3/check_guide3.py` (must show 0 failures) before every push.
One section per grade; each grade's agent edits only its own section.

## Hand read of every lesson (4 Dec, after the first draft)

Every guide3 file has now been read by hand, slide by slide, against the slide text and (from PK4 on) a screenshot of each slide. Rules for the read: `/tmp` method notes, summarized in the commit messages ("Guide3 read <grade>: fix N lines ..."). Branches, in merge order: guide3-kg-read, guide3-read-2, guide3-read-3, guide3-sweep, guide3-read-pk, guide3-read-g1, guide3-read-g2, guide3-read-g5, guide3-read-g3, guide3-read-g4.

| grade | lessons read | fields fixed | wrong (not just weak) | wrong per lesson |
|---|---|---|---|---|
| K | 119 | 3,236 | about 300 | 2.5 |
| PK4 | 110 | 423 | 196 | 1.8 |
| G1 | 128 | 900 | 329 | 2.6 |
| G2 | 149 | 1,698 | 371 | 2.5 |
| G3 | 144 | 647 | 173 | 1.2 |
| G4 | 150 | 931 | 247 | 1.6 |
| G5 | 135 | 1,222 | 226 (+ about 170 SAY give-aways) | 1.7 |

Plus the scripted sweep (1,493 fields: bare "Writes N." mistakes and SAY lines that state the answer), 87 scripted Check-label fixes (A/B/C to 5/6/7) and 108 lines fixed after the checker fix below.

What was wrong most often: the Let's learn slide (6) written for other numbers than its picture; SAY lines that give the answer; mistake lines whose number does not follow from their reason, or that are really the right answer; lines that describe a picture, choice or object not on the slide; stale lines on lessons re-rendered with one You Do problem per slide.

Checker change: `check_guide3.py` now reads answers marked `class="answer inbox"` (re-rendered slides were not checked before). Run it after any lesson re-render. `sweep_guide3.py` lists SAY lines that give the answer and bare mistake lines.

Lesson errors found (slides, not guide lines): `handoff/guide3/LESSON_ERRORS.md`. Tim's decisions recorded there: keep "tick", keep "brackets".

## Final (4 Dec): all grades done

- **935 of 935 lessons, 19,372 slides** have hand-written lines (`--coverage`: PK4 110, K 119, G1 128, G2 149, G3 144, G4 150, G5 135).
- Checker over every file: 1 failure, the deliberate one (g4-decimals-up-to-2-decimal-places slide 12, wrong lesson key b) 5.3; the right answer is c) 0.53). It clears when the lesson def is fixed.
- origin/main merged into guide3 after all grades were done (clean merge).
- menus_test: not run in this session (the session's permission rules blocked starting the local web server). guide3 only adds `lessons/guide3/*.json` and this handoff folder, which no site page reads, so the site menus are unchanged.
- Lesson errors found this round are listed in each grade's section below (PK4 "altogether" and pk-sharing slide 14; G2 missing "<, >" and sentence frames; G3 "100ths", g3-translate-on-a-grid stray "3", g3-hours-minutes-and-seconds slide 18 cut text; G4 and G5 wording "test" on slides). None were changed; the lines follow the correct math.
- Still for a person: read a sample of the KG lines (drafted by script, then fixed by hand).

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
- **PK4 done: 110 of 110 lessons, 1,961 slides, checker 0 failures (`--grade pk`).**
- PK4 part A: 52 of 52 done. Lesson notes: `pk-explore-grouping` slides 6, 7, 9, 10, 11 and 15 say "altogether" on the slide (PK4 lines say "in all").
- PK4 part B: 53 of 53 done. Lesson notes: `pk-sharing` slides 6 to 9, 12 and 15, and `pk-verbal-counting-beyond-20` slide 6, say "altogether"; `pk-sharing` slide 14 answer 2 says "2 buttons on each plate" for a share between 4 teddies; `pk-talk-about-time` slide 1 says "in one minute" but slides 9 and 15 say "in 30 seconds".

## G3 (pilot)
Pilot done: 5 lessons, 112 slides, checker 0 failures (`--grade g3`).
- `g3-represent-numbers-to-1000` (place value, 24 slides), `g3-round-to-the-nearest-10` (place value, 25), `g3-related-facts-multiplication-and-division` (multiplication and division, 19), `g3-subtract-two-fractions` (fractions, 22), `g3-what-is-area` (measurement, 22).
- Left: 139 G3 lessons (after Tim checks the pilot).

G3 part B: 70 of 70 done (all part B lessons; this session: g3-patterns-on-the-multiplication-table to g3-years-months-weeks-and-days, 40 lessons, 837 slides). Lesson notes (lessons not changed):
- g3-patterns-on-the-multiplication-table slides 12 and 19: the charts are cut short (slide 12: rows 1 to 4, columns 1 to 8; slide 19: rows 3 to 6, columns 1 to 8), so "3 twelves" and "3 twenty-fours" are right for the chart shown; a full chart has 4 of each (6 × 2 and 2 × 6 are not both on slide 12; 8 × 3 and 3 × 8 are not both on slide 19). The lines follow the chart shown.
- g3-understand-the-numerators-of-non-unit-fractions slides 8 and 12 ("Complete the sentence.") and slide 16 Exit card 2 ("Complete."): no sentence frame shows on the slide, only the bar. The notes give the frame ("3 quarters is 3 lots of 1 quarter"; "how many lots of 1 sixth").
- g3-translate-on-a-grid slides 13 and 22: the answer text ends with a stray "3" ("False. The yellow shape is wider, not the same size. 3"), the fill for the "Every vertex must move __ squares" blank.
- g3-two-step-word-problems-with-the-four-operations slide 3, Warm-up box 3: the answer is fraction markup, and the checker reads it as raw HTML (`<span class="sfrac">...`), so it cannot match "1/2"; the line says "1 half".
- g3-subtract-two-4-digit-numbers-more-than-one-exchange and g3-subtract-two-4-digit-numbers-one-exchange: the slugs say 4-digit, but the titles and slides are 3-digit subtraction. The pounds and us-dollars slugs use riyals and dirhams on the slides; the lines do too.
- Non-Qatar names on slides (Mo, Ron, Jack, Kim, Max, Sam, Eva, Teddy, Huan, Rosie, Whitney, Dexter, Jo, Filip): the lines use the slide's own names.
G3 part A: 69 of 69 done (6s times-table to correspondence problems; then count beyond 1 to identify angles, 37 lessons, 741 slides; checker --grade g3: 0 failures). Lesson notes (lessons not changed): g3-hours-minutes-and-seconds slide 18, the guide's teaching point stops after "and 240" (the "<" in 240 < 250 seems to cut the text); several slides write hundredths as "100ths" ("36 100ths" g3-halves-and-quarters-as-decimals slides 2-3, "25 100ths" its slide 14, "7 100ths" and "30 100ths" g3-hundredths-as-fractions slides 14 and 19), the lines say "hundredths"; g3-estimate-with-money-us-dollars-cents uses QR and dh, the lines follow the slides; non-Qatar names on slides (Teddy, Dexter, Rosie, Whitney, Jack, Dora, Annie, Eva, Huan, Esther, Kim, Ron, Sam) kept as on the slides.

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

Lessons done: 149 / 149. Slides written: 3153. Checker (`--grade g2`): 149 lessons, 3153 slides checked: 0 failures.
Notes:
- Slides with several problems (Warm-up, Check, You Do list, 2-card Exit) list every answer with its badge, taken from the slide's own answers slide.
- Extra Practice slides that repeat a We Do problem word for word reuse that We Do slide's lines.
- Some slides use names that are not Qatar names (Kim, Max, Rosie, Mo, Jo, Eva, Dexter, Teddy, Dora). The lines use the slide's own names.

Lesson errors found (lessons not changed; for Tim):
- g2-fractions-and-scales slide 14 (You Do answers), problem 3: the answer text ends with a stray "Choose liter." (looks like a leftover from the problem wording).
- g2-number-line-to-100 slide 22 (also teacher notes): the answer says 27 is "a little before halfway between 20 and 30". 27 is a little PAST halfway (25). The guide says "past".
- g2-read-time-on-a-digital-clock slide 3, warm-up box 2: the answer is just "20" for "What time does the clock show?" (it means 20 minutes past). A time would be clearer. g2-tell-the-time-to-the-minute slide 3, warm-up box 2 has the same short "20".
- g2-understand-the-numerators-of-non-unit-fractions slides 12 and 21 ("Complete the sentence." / "Complete."): the slide shows only the bar; the sentence ("3/4 is ___ lots of 1/4", "5/6 is ___ lots of 1/6") is missing. Slide 19 shows it.
- "Compare. Write or =." with the "<, >" missing from the prompt: g2-units-of-time slides 8, 11, 14 and 15 (problem 2), 18; the same missing signs are in g2-compare-angles, g2-divide-a-2-digit-number-by-a-1-digit-number-no-exchange and g2-metres-centimetres-and-millimetres.
- g2-use-arrays slide 21: the answer says "2 rows of 5 is 10, 3 rows of 5 is 15"; for 5 equal rows it should be "5 rows of 2 is 10, 5 rows of 3 is 15".

## G4
150 / 150 lessons done, 3031 slides. Checker (`--grade g4`): 1 failure, on purpose: a wrong lesson key, listed below.
Method: lines written per slide from each lesson's slides, answers and notes (lessons/<slug>/index.html); multi-problem slides (Warm-up, Check, You Do, Exit) list every answer.
Extra Practice slides that repeat a We Do problem reuse that We Do slide's lines word for word (coordinator rule).
Lesson answers that look wrong (the guide line gives the right math; lessons not changed):
- g4-decimals-up-to-2-decimal-places slide 12 (We Do 3): "Which number has 5 in the tenths? a) 53 b) 5.3 c) 0.53 d) 0.35". The key says b) 5.3, but in 5.3 the 5 is in the ones; the right choice is c) 0.53. The def (lessons/_kit/defs/g4_decimals_up_to_2_decimal_places.py line 56) and its teacher notes need the fix. Guide line: right "c) 0.53".
- Not a key error, but a wording note: g4-measure-angles-up-to-180 slide 13 notes say "(test question)"; the house rule says "assessment".
- Wording note (not a key error): g4-subtract-two-mixed-numbers slide 21 guide "Watch for" says "(test: ...)"; the house rule says "assessment" or "check".
- Lessons 106-150: no other wrong keys found. Non-Qatar names on some slides (Teddy, Annie, Rosie, Jack, Kim, Ron, Sam, Max, Alex, Dexter, Whitney, Huan, Dora); the lines keep the slide's own names.

All 150 G4 lessons done.

## G5
Lessons done: 135 / 135. Slides written: 2679. Checker (`--grade g5`): 0 failures.
All 135 G5 lessons done.
- Multi-problem slides (Warm-up, Check, You Do lists and answers, 2-card exits) list every badge answer exactly as the slide gives it.
- Extra Practice slides that repeat a We Do problem reuse that We Do slide's lines word for word (found by matching the slide HTML).
- Slides that say "Test ..." (e.g. g5-rules-of-divisibility) get "check" in the lines.
- Odd: several lessons use names that are not Qatar names (Dora, Tommy, Whitney, Rosie, Scott, Ron, Eva, Max, Sam, Jack, Huan ...); the lines avoid adding new ones.
- Odd: some exit tickets have only 1 card (e.g. g5-number-line-to-10000000, g5-ratio-and-fractions, g5-primes-to-100, g5-read-and-interpret-pie-charts).
- Odd: g5-formulae We Do 3 says "Test it with 1 spider." on the slide itself; lessons/index.json slide counts are stale for some lessons.
Lesson errors (lessons not changed):
- No wrong slide keys found in the last 28 lessons (g5-round-any-integer to g5-write-and-interpret-numerical-expressions...); every LOOK FOR matches its slide's own answer.
- Wording on slides (not keys): g5-rules-of-divisibility slides 8, 9, 14-16 say "Test 513 ...", "Test 84 ...", "Test 7,425 ...", "Test 702 ..." (house rule: "check"). The guide lines say "check".
- g5-similar-shapes slide 18 key is just "Yes. same" (fill-in for "Every side is × the same number"); fine but terse.
- g5-solve-1-step-equations and g5-square-and-cube-numbers You Do slides say "Turn to page 3" (most lessons say page 4); the lines follow the slide.
