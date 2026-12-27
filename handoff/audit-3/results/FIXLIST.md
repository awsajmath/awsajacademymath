# Fix list from audit 3.0

Version read: main `6b2c26af7`, 27 December 2026. Written for the thread that mends the site.

**How to read it.** Paths start at `lessons/` when no folder is named. `work/X.md` and `fix-lists/X.tsv` stand beside this file. "Count" says how many places. "2nd: yes" means that a second fresh reader tried to prove it wrong and could not. Section D was counted by script over the whole site with a sample read by eye, by one reader only.

**What this list is not.** The 952 lessons have not been read whole yet. Most answer pictures, slide layout and lesson teaching are not judged here. More faults may come.

**Choice** marks a fault that needs the owner's answer before it is mended.

## A. Serious, confirmed by a second reader

| ID | Where | What is wrong | What right looks like | Count |
|---|---|---|---|---|
| A1 | `intervention/catchup.json`. List: `fix-lists/catch-up.tsv` | The board opens a slide by its place (X2). The paper and key print by the problem's key (youdo-4). Extra Practice was put in star order (557), so they now show different problems. Example: g1-add-across-a-10 check 2, board 18 + 4, paper 5 + 6 = 10 + __ | Board, paper and key show the same problem. `python3 lessons/_kit/check_catchup.py --write` offers the mend. Read all 60 after it. Put check_catchup into the publish check. 11 more places use a three star problem in the check, which the site's rule forbids: `catch-up-three-star.tsv` | 60 problems, 52 of 236 lessons |
| A2 | `player/newnums.js`, `player/regenview.js`, `player/magic.js` (`regenAnswerAt`). List: `old-window.tsv` | Easier, Same and Harder open the old window. Show answer is gray. The Magic answer pen does nothing on 3,599 (an extra "Common mistake" line in the key stops its comparison). The Guide beside it still shows the old problem's answer | Show answer works in the window with its own key. The pen skips the "Common mistake" line. The Guide's answer is hidden or changed while the window is open. `REGENERATE_SPEC.md`: "Nothing ever shows the old numbers." | 3,601 of 9,913 problems, 608 lessons and review days |
| A3 | `player/wordproblem.js` (`slides()`, `data-t`), `player/newnums.js`. List: `sounds-old-numbers.tsv` | After Easier, Same or Harder, the English and Arabic buttons still say the old problem | When the words change, the buttons go away or say the new words. Reset brings them back | 141 slides, 65 lessons |
| A4 | `student/form-questions.js`. List: `form-boxes-order-or-value.tsv` (its "order" and "equal" parts) | A question with 2 or more boxes drops the other right answers that the paper key lists. 7 × 2 for 2 × 7 is marked wrong. 1 1/2 for 1 2/4 too | Use the accepted list for every box. Where order is free, take both orders or make it one box. Where order is taught (rows, then groups) name the box. About 136 order places and the 55 equal value places are clear faults; the other order places can be argued (**Choice**) | 313 places, about 105 questions |
| A5 | same file. List: `form-remainders.tsv` | "7 r4" and "7r4" are marked wrong. Only "7 r 4" is right | Take all three ways, and show an example | 55 places, 18 questions |
| A6 | quiz-g5-essential w23 q1 and w24 q2 | Open question, one fixed answer, though any (4, y) is right | Take any right point, or keep it on paper | 6 places |
| A7 | quiz-k-essential w28 q3 | Box 1 takes only "6 frogs. 2" | Takes 2 | 1 |
| A8 | tests of g4-decimals-tenths-and-hundredths, 6 papers | The question has two parts, the Form has one box and takes only 55/100 (or 19/100) | A box for each part | 8 places, 4 questions |
| A9 | `player/cpa.js` (`fillAll`), `player/cpa_types.js`, test help data | The last Show me picture is false: 1/3 = 1/6 and 2/3 = 2/6. The code reads the top line "1 = ?" and writes 1. The Reteach page copies it | 1/3 = 2/6, 2/3 = 4/6. `fillAll` must skip a ? that is part of a fraction, and these questions get their own `fill` list. Questions: domain-g3-nf Version A 8; g3-fractions before unit test standard 5, priority 5, essential 3; quiz-g3-standard w18 q4, priority w18 q3, essential w18 q3; quiz-path-fractions-decimals-percentages-g3 w04 q1; strand test FDP-G3-A2 (shows 5/10), G3-B2 (10/15), G4-A1 (12/15), G4-B1 (9/21). Open the four strand questions on screen after the mend | 12 questions |
| A10 | `guide3/SLUG.json` (some also in the lesson note). Today's words and the right words for all 35: `work/second-look-guide.md`, tables A and C | Look for, Say, Ask or Class echo belongs to another problem, or is broken. Example: g4-translation 18, 19, 22. In Grade 4 some You Do slides carry an Extra Practice slide's note. Class echo ones: g1-10-more-10-less 13, g1-estimate-numbers-on-a-number-line 23, g3-understand-the-numerators-of-non-unit-fractions 14, g1-10s-on-the-number-line-to-100 21 | The words in the last column of those tables | 35 slides |
| A11 | sheet.html and sheet.pdf of 11 Grade 1 lessons | The answer is printed on the student page: g1-count-money-pounds-and-pence Warm-up 3; g1-fact-families-addition-and-subtraction-bonds-within-20 Check 5, 6; g1-choose-notes-and-coins Check 7; g1-count-money-notes-and-coins-us-dollars-cents Warm-up 3; g1-count-money-pence-us-dollars-cents Warm-up 2; g1-count-sides-on-2d-shapes Warm-up 1, 2, 4; g1-count-vertices-on-2d-shapes Warm-up 2, 4; g1-divide-by-10 Warm-up 4; g1-divide-by-5 Warm-up 4; g1-calculate-with-money Check 7 (the coin is ringed) | The answer layer is hidden on the student page and shows on the key only | 14 problems |
| A12 | g5-order-fractions-decimals-and-percentages, sheet p3 We Do 1 | "Write each letter", but no letters are printed | Print the slide's line: A: 0.55, B: 90%, C: 3 fourths, D: 1 tenth | 1 |
| A13 | g4-classify-angles sheet p2 I Do 2; g3-thousands sheet Warm-up 4 | Picture 7 to 9 mm wide, cannot be read | Large enough to read, about 40 mm | 2 |
| A14 | g4-perimeter-of-polygons: sheet p2, slide key words, Guide | "irregular = the sides are not all equal" is false (a rhombus) | "the sides or the angles are not all equal". Check You Do 5 shape F after it | 1 lesson |
| A15 | g5-read-and-plot-points-in-four-quadrants (8 problems, serious); g4-read-and-plot-coordinates (1), g5-solve-problems-with-coordinates (2, one is the exit), g5-translations (2), g5-reflections (1), these four medium | Axis numbers vanish in the PDF: a white edge (paint-order) is drawn over them | Numbers show in the PDF. Print the 7 PDFs again | 14 problems, 7 PDFs |
| A16 | g2-tell-the-time-to-the-minute, sheet p3 | The talk line is printed on top of "Write the time." | No overlap. See B1 | 1 |
| A17 | `home/teaching.js` (`calLists`), `home/calendar.js`, and the pacing data (folder `home/` is at the top of the repo) | Pre-K week 39 has 0 school days but holds lessons, so My Teaching drops the last blocks: 13 lessons Standard, 7 Priority, 2 Essential | No block is dropped. The lessons move: weeks 14, 15 and 38 have room. **Choice** where | 8 lesson rows |

## B. Medium, confirmed by a second reader

| ID | Where | What is wrong | What right looks like | Count |
|---|---|---|---|---|
| B1 | Sheets: g5-problem-solving-across-strands p3, g5-end-of-year-investigation-projects p2 (answer box also cut), g5-metric-measures p3, g5-area-of-a-parallelogram p3, g5-volume-of-a-cuboid p3, g5-solve-1-step-equations p3, g5-percentages-missing-values p3, g5-introduction-to-the-ratio-symbol p3, g4-multiply-a-unit-fraction-by-an-integer p2, g2-measure-capacity-and-volume-in-millilitres p3 | A box is printed over words or over an answer box | Row heights grow with the work grid and the talk line | these 10 and A16. In about 71 lessons frames only touch |
| B2 | g1-describe-turns Exit 2, sheet and slide | The arc is three quarters of a circle for a quarter turn | A quarter arc | 1 |
| B3 | `guide3`: 13 slides in table A and 12 in table C of `work/second-look-guide.md`, and g1-multiplication-sentences 14 | The mistake line or the question is from another problem | The note's own mistake | 26 |
| B4 | `guide3`. Examples: g5-mental-calculations-and-estimation 16, g5-multiply-decimals-by-decimals 13, g5-area-of-a-triangle-counting-squares 15, 16 | Look for gives one part of the answer. The player's rule looks for ";", "," or "·", and these answers use a full stop | The whole answer. Find the rest by the full stop between answers | 25, 23 of them in Grade 5 |
| B5 | `guide3`, You Do answers slides. `answers-slides-old-question.tsv` | Asks about a problem that was replaced | A question about a problem that is there. The list has 95 rows and one of them is fine, so read each first | 94 |
| B6 | Materials lines on answers slides. `materials-on-answers-slides.tsv` | Names other things than the problem's own slide | Copy the line from the problem's own slide | 113 |
| B7 | `student/form-questions.js`. `form-remainders.tsv` | An unfinished answer counts as right: "2" for 2/9 (3 questions, 10 places), a count where letters, shapes or fruit are asked (38 places), no a.m. or p.m. (2) | Do not strip words as units there | 50 places |
| B8 | 6 keys, Grade 5 Decimals unit test (before and after, 3 pacings) | "Subtract in columns" hides the last digit | 3.15 and 3.95 in the boxes | 6 |
| B9 | Geometry strand test, Grade 3 section q15, Forms A and B | Triangle drawn isosceles, labels are of a scalene one | Draw it to its labels | 2 |
| B10 | `home/build_sequence.js`, `home/sequence.json`, `player/seqbar.js` | The lesson timeline puts a strand test after the first lessons. The calendar is right | Same order as the calendar | 18 to 22 |
| B11 | Grade 5 Essential, week 22 "Read and plot coordinates" | In no domain block, so it shows nowhere | In a domain block | 1 lesson |
| B12 | Essential, K.G.B.4 and 2.NBT.B.9 | No lesson. **Choice**: add one lesson each, or accept. (3.OA.A.4 follows from the owner's own list) | | 2 standards |
| B13 | Grade page countdown: Grade 3 Base Ten on 3 pacings, Grade 1 Priority Measurement, Grade 3 Essential Fractions | "then the new strand assessment" with a date that has passed | Name only a test that comes later, or none | 5 |
| B14 | `home/nextstep.js` `plan()` | A group that starts late gets its retest after 0 to 2 lessons. **Choice**: the smallest number of lessons before a retest | The retest waits for that number | 109 of 813 start days tried |
| B15 | Challenge Steps pictures. `challenge-pictures-never-fill.tsv` | The picture stays an unfinished number sentence in every step | One worked answer fills in on the last step | 91 |
| B16 | Sorter tool: pk-compare-capacity You Do 1, pk-compare-capacity-spring You Do 1, k-full-and-empty I Do 1, We Do 1, You Do 1, Exit 1 | Every card fills the same square, so true size is lost | True relative size | 6 |
| B17 | g2-fractions-and-scales cards.pdf | "1 3", "2 3", "3 3" | 1/3, 2/3, 3/3. Check the tap cards on the board too | 3 cards |
| B18 | Kindergarten cards.pdf. Medium: k-measure-mass (15), k-patterns-with-2d-and-3d-shapes (16), k-find-a-half-of-a-quantity (18), k-compare-volume (16), k-describe-position-above-and-below (15) | A number card is missing | Print the sets again from today's questions. The other 10: `work/family-cards-corrections.md` | 15 lessons |

## C. Small, confirmed by a second reader

- C1. Key says "cuboid": k-recognise-and-name-3d-shapes We Do 2 and Extra 1. Should be "rectangular prism".
- C2. g1-compare-volume-and-capacity Extra 6: the key should say "pour each into the same glass".
- C3. g1-tell-time-to-the-hour: the title misleads. **Choice** of title.
- C4. 1,734 challenge slides: the first Concrete line is general. It could name the first answer that "If stuck" already gives.

## D. Counted by script, one reader. Check a few before mending each

| ID | Where and list | What is wrong | What right looks like | Count | Size |
|---|---|---|---|---|---|
| D1 | Best tools rows. `no-tools-row.tsv` | Slide problems with no Best tools row. 125 show no tool | A row of tools that work | 391, 146 lessons | medium |
| D2 | g2-add-and-subtract-capacity-and-volume youdo-3, youdo-6; g5-pie-charts-with-percentages youdo-6; g2-right-angles youdo-6 | Written steps that can never open: the tool is not in the row | Put the tools in the row | 8 sets | medium |
| D3 | Older tool steps. `older-tool-endings-to-read.tsv` | Some stop before the answer. The list holds all 2,251 flagged ones and most are right (29 of 105 read were wrong). Read each before a change | Ends on the answer | about 350, an estimate | medium |
| D4 | `steps-fewer-ways.tsv` | The problem asks for 2 or 3 ways, the Steps show fewer and do not say so | Show each, or end "Now find another way." | 859 (list 874, a slightly wider rule) | medium |
| D5 | `steps-question-too-late.tsv` | The question asks for a number that an earlier step already said | Question before the answer | 1,726 | medium |
| D6 | `steps-no-question.tsv` | No question in the Steps | One question before the answer | 625 | small |
| D7 | `steps-goal-hole.tsv` | Goal reads "243 + 172 = ." | "243 + 172 = ?" | 460 | small |
| D8 | `steps-goal-vague.tsv` | The goal does not say what we find | Say what | 660 | small |
| D9 | Same button. `work/new-numbers.md` | Same leaves the lesson's own range: g2 number line to 100 (13), k compare numbers to 20 We Do 4, You Do 3, and others | Same stays in range | 28 problems, 7 lessons | medium |
| D10 | "No exchange" lessons | Harder needs exchange on 31 of 35, Same on 2 | Same without exchange. **Choice** for Harder | 33 | medium |
| D11 | Old window | Harder changes the skill, 739 to true or false. **Choice** with D10 | Same skill, harder numbers | 1,033 | medium |
| D12 | New numbers | The mistake is right for one box: g3 related facts We Do 2, g5 divide decimals by integers We Do 4, and 5 more in `work/new-numbers.md` | Another mistake | 7 | small |
| D13 | New numbers. `work/new-numbers.md` | Steps say the list twice (117), empty echo (16), a desk of 17 cm (g2-mixed-review-36 We Do 2) | | 134 | small |
| D14 | Hear it. `stories-no-sound.tsv` | Story problems with no sound: 221 in lessons, 182 on review days. The list also holds 775 with only a name or a claim | Sound in both languages. **Choice**: it needs new recordings | 403 | medium |
| D15 | Homework. `homework-too-early.tsv` | Asks something not taught yet | A taught skill. 27 more come from lessons not on the calendar: `work/homework-mastery.md` | 21 and 27 | medium |
| D16 | Homework steps and fact ladders | "1 tens" | "1 ten" | 41 and 46 | small |
| D17 | `player/toolscol.js` (78, 205), `player/nfwritten.js` (131) | Grade 5 written multiplying says "Regroup" | "Exchange" | all of them | medium |
| D18 | k-equal-parts | No today's skill in Number Fluency, opens Level 9 | A fitting level | 1 | medium |
| D19 | `player/nfswitch.js` (122) | Pre-K and Kindergarten lesson panel offers Chain, and it does nothing | Not offered there | 230 lessons | medium |
| D20 | g2-estimate-answers fluency | The place to round to is not named | "Nearest 10:" | see `work/fluency-content.md` | medium |
| D21 | shapes_3d.pdf, containers.pdf | Old words "cuboid" and "Jug" | Make the 2 PDFs again | 2 files | medium |
| D22 | About page | 247 fluency skills | 249 | 1 | small |
| D23 | Sheets. `paper-find-all-one-box.tsv` | "Find all" has one small box | A long box where the list is long. Not all are too small | 110 | small |
| D24 | Sheets. `paper-half-empty-pages.tsv` (Pre-K to Grade 1) | Pages at least half white | Fill the page | see list | small |
| D25 | You Do out of star order, 9 lessons named in `work/papers-1.md` to `papers-3.md` | Two stars before one | Star order | 9 | small |
| D26 | Keys. `work/keys.md` | "quarter" where the slide says fourth (7), a list said twice (9), g5-draw-pie-charts I Do 2 | One word, said once | 17 | small |
| D27 | `_kit/add_keys.py` | Its next run brings a false sentence back on k-subtract-ones-using-number-bonds Extra You Do 6 | The builder makes today's right sentence | 1 | small |
| D28 | 12 domain keys | Old Recommended action table: `work/tests-work.md` | Make them again | 12 | medium |
| D29 | No-writing card files | A card for a choice is missing | Print again | 67 of 513 | medium |
| D30 | Arabic key words. `work/arabic-qatar.md` | About 15 labels lose their number, "scale drawing" should be رسم بمقياس | As written there. **Choice**: an Arabic reader should check | about 16 | small |
| D31 | Class echo uses another example than the Steps: g1-partition-numbers-to-100 youdo-9, g4-area-of-compound-shapes youdo-7, k-compare-any-two-numbers youdo-7, pk-composition-of-6-7-and-8 youdo-5 | | Same example | 4 | small |
| D32 | Tool top line names too few ways or no numbers: g1-recognise-tens-and-ones youdo-8, g2-equivalent-capacities-and-volumes-litres-and-millilitres youdo-10, g4-convert-units-of-time youdo-8 and 9, g5-classify-two-dimensional-figures-in-a-hierarchy youdo-8, g1-subtract-across-10 youdo-10 | | Every way | 6 | small |
| D33 | `_kit/check_copies.py` | Finds 73 of 272 planted faults | `work/checks.md` says which it misses and why | tool | medium |
| D34 | Publish checks | A broken player or a wrong homework answer would go live. GitHub Pages does not run `publish.py --check`. **Choice**: extra checks that can stop a publish | See `work/checks.md` | tool | medium |
| D35 | The repo's own older checks | About 14 are out of date and always red. The ones where the site is wrong are named in `work/tests-work.md` | | see file | small |
| D36 | Google Forms points | 1 point a box, the paper gives 1 a question, so the 80% bar does not fit. **Choice** of one rule | | 3,102 questions | medium |
| D37 | Google Forms lists | A list with no space after the commas is wrong | Both | 12 places, 5 questions | medium |
| D38 | Priority: lessons first taught after their test (Grade 1: 4, Grade 2: 4, Grade 3: 2, Grade 4: 3). Grade 5: 7 easy decimal lessons in weeks 34 to 38. Names in `work/pathway.md` | **Choice**: it moves the calendar | | 20 | medium |
| D39 | Essential: 51 late repeats and no review days; Grade 1 has 11 empty weeks; Grade 3 lacks the Counting and Place Value strand test. `work/pathway.md` | **Choice** | | | medium |
| D40 | Must say in tests | "Say: 'Say: Complete.'" | The question once | 5,692 items start with "Say:"; only a few were seen on screen | medium |
| D41 | Unit test rows on the grade page | Count is too low, papers now have Part 1 | The real count | 185 of 240 | medium |
| D42 | Catch-up lessons whose check asks what the example does not teach | Named in `work/intervention-content.md` | Change the example | 7 | medium |
| D43 | Reteach picks | May give another skill | Same skill | 66 | small |
| D44 | Strand tests: triangle angle sum and mean, above Grade 5. **Choice**: keep or swap | | | 4 | medium |

## E. Seen on screen by one reader, not looked at twice

- E1. Home: Escape with More resources open leaves the grade page.
- E2. Group set-up step 3 ticks an assessment that is not marked.
- E3. My Teaching: no Undo after Taught.
- E4. Domain tiles: dates run into the week.
- E5. At 1366 wide: Fluency is missing on strand rows, and Paper links on Home.
- E6. A group's next step is dated in the school break. The path shown differs from the group's path.
- E7. After the first Form A the card never asks for the start grade. After the last lesson two messages disagree. The path goes past the group's grade (**Choice**: stop at the grade or go on).
- E8. Number Fluency: after one Show answer, later answers show at once.
- E9. Number Fluency at 1366: "Done" in Four boxes and Start in the Today panel are cut. Four boxes skips the strategy card.
- E10. The Steps window covers a large tool. Pause is dark on dark blue. An open tool's tab can go out of sight at 1366.
- E11. Equal groups stops after one of two answers with no "Now find another way.": g3-area-as-multiplication You Do 4. At most 48 like it: `equal-groups-one-way.tsv`.
- E12. g3-area-as-multiplication You Do 4, Guide: "Look for ✓ A turned rectangle" is cut.
- E13. Grade 5 powers of 10 with exponents, slide 19 problem 3: True and False run on beside the wrong sum. Up to 47 answers slides like it.
- E14. Answers slides leave boxes empty or choices with no ring, though the green words are right: g4-convert-improper-fractions-to-mixed-numbers 22, g4-order-fractions-less-than-1 20, g5-compare-and-order-numerator 23, g5-angles-in-a-triangle 23, k-recognise-and-name-3d-shapes 19, pk-verbal-counting-beyond-20 18, g1-the-2-times-table 3. Not counted over the site.
- E15. Next after the stop point skips You Do 1 (g5-short-division, one try).
- E16. Three sets of group names.
- E17. Homework quick facts carry the goal line (`stems.js`).
- E18. "Homework" is cut in the bar at 1366 when the Stations timer shows.
- E19. The Print pop-up inside the player: the bottom bar covers the "Answer keys" words.
- E20. Printables: k/within-50 Go further has 10 answers and 6 boxes; g3/statistics has 1 blank graph; pk/beyond-10 and pk/add-subtract need too much writing (**Choice**).
- E21. Sheets: g2-hours-and-minutes-use-durations p3 arrows; g2-measure-in-metres-and-centimetres ruler not true size; answer box too small in g2-recognise-and-describe-3d-shapes and g4-short-division You Do 5; no work space in g3-use-factor-pairs; g3-equivalent-fractions-on-a-number-line p3 runs to the paper edge; g3-subtract-two-4-digit-numbers-one-exchange p6 grid over the exit words; g1-word-problems-how-many-more-how-many-fewer p5 names cut; g5-rules-of-divisibility I Do 2 two questions; g5-formulae "8l" reads as 81; g5-end-of-year-investigation-projects exit 2 stores 1/5 twice (should be 1 and 5). More in `work/papers-1.md` to `papers-3.md`.
- E22. "QR 20 note" in g1-two-step-problems-us-dollars-cents You Do 3 (no such note). Western names in 6 lessons. "WRM Year" on 757 title slides.

Other small ones stand in the "Small" part of each file in `work/`.

## F. Not confirmed. Look before you change anything

- F1. g3-partition-a-mixed-number We Do 2: the last picture may be wrong in the way of A9.
- F2. The key word meanings have no sound button of their own (one lesson seen).
- F3. 450 family pages have Arabic word-ending marks. The approved samples have them too. **Choice**.
- F4. "Type the 1st answer" on the Form may be unclear (62 questions).
- F5. The numbers for E13, E11 and D3 are upper limits or estimates.

## G. The 36 changes that work with a fault, and the item that holds it

| Change | Item | Change | Item | Change | Item |
|---|---|---|---|---|---|
| 497 | F2 | 501 | E6 | 502 | D33 |
| 503 | A9 | 504 | B14 | 505 | D18 |
| 506 | A9 | 509 | A1 | 511 | D33 |
| 515 | E19 | 516 | D22 | 518 | A10 |
| 520 | D19, E8 | 521 | A9 | 523 | D6 |
| 534 | B15 | 543 | A1 | 544 | B6 |
| 545 | A2, A3 | 547 | D31 | 552 | D12 |
| 554 | E18 | 555 | A4 to A8 | 557 | A1 |
| 559 | B10 | 560 | D3 | 561 | A10, B3 |
| 562 | A2 | 567 | E14 | 568 | D23; its slides were not seen |
| 572 | E14 | 583 | D2 | 585 | D1, D2 |
| 586 | D3 | 588 | D32 | 589 | E14 |

## H. Choices for the owner, in one place

A4 (order in "times as many" and rows), A17 (where the 8 Pre-K lessons go), B12, B14, C3, D10 with D11, D14, D30, D34, D36, D38, D39, D44, E7, E20, F3. Everything else has one clear right answer.
