# Part 3: Intervention pathway (F22, F23, F24)
Audited: main 9e7dcfd9d, 26 December 2026, on the published copy. Audit only, nothing on the site changed. Made by a team of helpers; the thread opened a sample again itself. Full notes: helpers/5-A, 5-B, 5-second-look. Where a number here and in the helper notes differ, this file is right (it has the second look).

**Short answer:** The lessons are strong and right, and there is now a 15 minute Catch-up path. But the site gives an Intervention group the wrong test each time it moves to a new strand, and in about 3 of 10 Catch-up lessons the check asks something the short lesson did not show.

## 1. What was checked
By script in the browser:
- All 8 strand pages, all 55 grade steps, every unit button, Short and Full. Catch-up path counts and starts.
- 9,188 lesson and paper links (2,722 files). All 782 homework files.
- 814 lesson rows: which buttons each has.
- All grades and 3 pacings: test dates against lesson dates, and every move to a new domain.
- Repo tests: intervention_look 543 pass, 0 fail. strand_day 2 pass, 13 fail. strand_poster 20 pass, 1 fail.
By eye:
- Walked a Grade 4 class (23 Nov to 21 Feb), a Grade 2 class (25 Oct to 15 Nov) and an all-Intervention class. Home with 1, 2 and 3 groups at both sizes. My Teaching.
- One lesson row: PDF, Slides, Group, Print, HW, Extra Practice, Mastery and the support lesson chips each opened the right thing. More resources opens.
- Help and Feedback on the strand page, Home and My Teaching. Feedback also on the Intervention hub. Board and Chromebook.
Not checked: the Assign button was not pressed. Only one row was pressed by eye. The content of the 235 short lessons. PK4 group moves are only counted by script. iPad. "Get this week ready" was opened, but nothing was printed or saved.

The strand_day failures are mostly old dates written in the test (the calendar moved on 25 Dec). Two lines were not looked into ("grade page countdown: null", "strand assessments again"). The strand_poster failure is also the test (385 key lessons; the site has 588).

**Lessons and Catch-up**
In full by script (site 9e7dcfd9d, 1366x768):
- All 228 Catch-up lessons (235 places): opens, Steps open at Make it, 4 problems, 2 check questions, Show answer, paper and key. No lesson failed. No page errors. No paper runs over.
- The paper and the screen compared for all 228. All answers worked again by reading the text. Pictures were only seen in the samples.
- check_catchup.py: 0 wrong. catchup_test.js: 72 pass, 0 fail (an earlier run had 2 fails because the computer was busy). tens_first_test.js: 574 pass.
By eye:
- 24 Catch-up lessons (3 per strand), each step and slide. Paper and key of 8.
- Whole path pressed by hand at both sizes with one lesson (Use arrays): start, steps, 4 problems, check, Not yet, full lesson, Try again, Passed, next lesson offered, Undo, paper.
- 16 Intervention lessons (2 per strand), every slide with Show answer. Steps of 2 problems for 13 of them. Paper of 4.
- 60 random Short path lessons, Steps of I Do 1, last window (55 reached the end, 5 stopped at step 1 in my script).
- 41 Steps windows of the 2 old "11 = 11" lessons.
Not checked: Passed and Not yet were not pressed in all 24 lessons, only in 1 by hand (the code is shared; the test covers it). The real time a lesson takes with a class. Steps of g3-find-the-rule, g4-round (1 problem only by eye is small) and g5-multi-step were read as text. iPad. Group switch: only by the test.

## 2. Scores
| Area | Old | New | Why, with an example | What makes it a 5 |
|---|---|---|---|---|
| Ease of use | 3 | 3 | Dates, stop day and REQUIRED tags are very clear in the first domain. After it, the next step is wrong. 19 of 55 grade steps still run out of order unit by unit | One right next step, all year |
| Visual effectiveness | 4 | 4 | Clean and large. One picture at a time in Steps now. Tables stay empty after Show answer in g3-find-the-rule | No empty tables |
| Teaching power | 3 | 3 | Full lessons are strong. Catch-up is a real faster way, but its check asks an untaught step in 11 of 40 lessons looked at | Each short lesson built from its check |
| Curriculum coherence | 3 | 3 | No lesson comes before one it builds on. But the wrong retest is asked at every new strand, and Grade 4 Geometry is tested after it is taught | The right test on the right day |
| Step by step explanations | 4 | 4 | "11 = 11" is gone. Question lines still run together in 10 of 60 | One sentence on each line |
| ELL and SPED support | 4 | 4 | Short sentences, sentence starts, Arabic key words. Catch-up Help talks about buttons that are not there | Help for Catch-up |
| Math accuracy | 4 | 4 | No wrong answer in 228 short lessons and 16 full ones. In 5 Catch-up lessons paper and board show different problems | Those 5 fixed |
| Thinking and talk | 3 | 4 | "Talk first" is in the lessons and on the Catch-up paper. 2 of 16 exits still miss the goal | Exits that match the goal |
| Accessibility | 4 | 4 | Judged by eye only. Help and Full screen cover some buttons on a laptop until you scroll | A test with a screen reader |

**What moved:** one area is up (talk, because of Talk first). Catch-up is a real gain, but its check and the wrong retest hold teaching and coherence at 3.

## 3. Old findings and recommendations
| ID | Now | What I saw |
|---|---|---|
| 03-02, 03-R2, rec 10 (unit order) | not fixed | Unit by unit gives lessons out of order in 19 of 55 steps on Short (same as before), 23 of 55 on Full. |
| 03-03, 03-R7 (time to catch up) | partly | Catch-up path is built. It fits 9 of 23 cases at one lesson a day, 16 at two, 18 at three. |
| 03-11, 03-R6 (countdown with no group) | partly | Grade and domain are now named. But all 8 strands count down to Grade 3 Fractions, with a required Geometry retest on 1 Feb. No "not taught now" sign. |
| 03-12 (critical lessons on a step check) | not fixed | 9 critical lessons on the Short path are on no step check (5 before; counted my own way). |
| Rec 6 (retest or domain test) | the owner decided: both | Both show as REQUIRED on Home, My Teaching, strand page and Help. |
| Rec 44 (get this week ready) | works | Opens from Home. Shows the group tabs and the week's lessons. |
| Rec 52 | partly | Catch-up built. Guided strand page taken off by the owner. |
| Grade 6 topics off the Short path | not fixed | Percent 6 lessons, ratio 5, expressions and equations 5, common factors and multiples. None critical. No note that the owner decided against it. |

**Lessons and Catch-up**

ID | now | what I saw
03-01 | fixed | All 41 windows in g5-form-equations and g5-formulae end right. The box shows 2x + 3, and 3v + 10
03-04 | fixed | Both lessons: one picture at a time, nothing on top
03-05 | partly | Inside a step card each sentence has its own line (3 of 60 still have 2 on a line: g2-add-1s-across-a-10, g1-add-across-a-10, g3-related-facts). But the question line at the top still runs them together in 10 of 60 (17%; old: 18 of 119, 15%). Example: "3 x 5 = [ ] [ ] - 2 = [ ] 3 x 4 = [ ]". shots/03-steps-header-runs-together.png
03-06 | fixed, small rest | Divisibility box now shows 9. Powers of 10 has no empty box. In the divisibility question line "Yes No" is printed as plain words and the choice is not ringed
03-07 | not fixed | All 3 exits are the same: count 3 X marks; 50 x 2; "most". In Catch-up a second question helps in 2 of them
03-08 | not fixed | g5-add-mixed-numbers still prints the common denominator in You Do 1, 2 and the exit. The answer bar also spills over the top band
03-09 | not fixed | k-compare-mass We Do 4 and Extra 1: same drawing. The apple is 4 cubes on one slide and 6 on another
03-10 | not fixed (3 of 3) | "monkeys" are red counters; "towers of cubes" are green circles; the Guide of g2-make-decisions still says 28 riyals (should be dirhams)
R1 | done. R3 | done. R4 | partly, see 03-05. R5 | not done for the 3 old lessons
Overall 4 | done. 12 | the overlap part is done (the 68 empty boxes are not mine). 24 | partly. 34 (exit matches I Do) | done in the full lessons as far as I saw, but Catch-up does not use the new I Do, see 4
45 | done, by test only. 46 | done in the lessons I read: every "explain" slide has a sentence start and a box
"Move percentages off the Short path" | not done: g5-understand-percentages is still on it. I do not know if the owner decided this

## 4. Features

Scores in order: ease, visual, teaching, coherence, steps, ELL and SPED, accuracy, talk, accessibility.

Scores in order: ease, visual, teaching, coherence, steps, ELL/SPED, accuracy, talk, accessibility.

**F22 Intervention strands: works with a fault.** 3, 4, 4, 3, n/a, 4, n/a, n/a, 4 (accessibility by eye only).
Page counts match the data on every step. No dead links. 0 of 304 "builds on" links on the Short path come later than the lesson (43 point to a lesson that is not on the Short path).
Better: order units by the lesson order. Start on "All lessons".

**F24 What a group does next: works with a serious fault.** 3, 4, 3, 2, n/a, 3, n/a, n/a, 4.
Up to the end of the first domain it is right and clear: Home, My Teaching and the strand page agree (retest 16 Feb, domain test 17 Feb, no lesson on test days). After that it goes wrong (section 4, 1 to 4).
Better: key the old retest to the old strand. Ask for the strand assessment before the start grade.

**F85 Feedback: works.** 5, 4, n/a, 4, n/a, 4, n/a, n/a, 4. Opens on 4 pages at both sizes and closes. Never sent. Fault: My Teaching says "About the site", not the page name.

**F86 Help: works with a fault.** 4, 4, 4, 4, 4, 5, n/a, n/a, 4. "Show me this page" ran to the end on 3 pages at both sizes. Every step lit something and it closed cleanly. Words agree with the owner's timing and two-tests rules. Fault: see 4, row 10.

**Catch-up and lesson content**

Order of scores: ease, visual, teaching, coherence, steps, ELL/SPED, accuracy, talk, accessibility
F23 Catch-up path | works with faults | Opens at the right grade. Start opens the short lesson. The end card asks "Did the group pass?" Not yet offers the full lesson. Passed offers the next one. The strand page updates at once. Undo works. Nothing cut at both sizes | 5, 4, 3, 3, 4, 4, 3, 4, 4 | Use the I Do that teaches the check. Fix the 5 wrong slides. On a laptop the link from the assessment opens at the top of the page, so the first lesson is below the screen
F85 Feedback | works | Strand page, lesson and paper: opens, names the right page or problem, closes. Send not pressed | 5, 5, -, 5, -, 4, 5, -, 4 |
F86 Help | works with faults | Opens, lights the right part and closes on all 3 pages. The words are wrong for Catch-up, see 4 | 4, 5, 3, 2, -, 4, 3, -, 4 | Its own tour for the Catch-up list and the Catch-up lesson
Intervention lessons (16) | strong | 4, 4, 4, 4, 4, 4, 5, 4, not scored | No wrong answer found
Best of the 16: g3-distributive-and-additive-area, g4-calculate-angles-on-a-straight-line, g4-two-way-tables. Weakest: g3-find-the-rule (tables stay empty), g4-round-within-1000000 (exit), g2-subtract-two-numbers-across-a-10 (exit)

## 5. Strengths to copy
- No dead link in 9,188.
- Every page count matches the data.
- REQUIRED tests, the two test days and the stop day are very clear in the first domain.
- The Catch-up path is simple: Start, Print, Answers, Passed or Not yet. It follows the group's start grade.
- Help says the owner's timing rule in plain words.
One clear next lesson, a big yellow button and an honest end card. The strand page changes at once. Talk first is on the paper too. Steps are short and one idea at a time. No wrong answer found in 228 short lessons. Best short lessons: g4-measure-angles, g5-divide-a-whole-number-by-a-unit-fraction, k-number-bonds, g5-line-graphs, pk-grouping.

## 6. New findings
| ID | What is wrong | Where | Count | How counted | Severity | Second look | Screenshot |
|---|---|---|---|---|---|---|---|
| 26-03-01 | At a new domain with a new strand, Home and My Teaching ask for the NEW strand's retest (Form B), late and required, before any lesson of it. "Mark given" removes its real start test (Form A) | Home, My Teaching (teaching.js testsOf) | 85 of 85 moves to a new strand; it is the top "Next" line in 58 | the site's own code over all grades and pacings, then by clicks | serious | yes, bigger than first said | 03-retest-asked-for-strand-never-taught.png |
| 26-03-02 | The Catch-up check asks a skill the short lesson never showed. The short lesson always uses I Do 1, but the exit is often taught in I Do 2 or 3 | Catch-up path, for example g3-properties-of-multiplication | 11 of 40 at random (28%, range 16 to 43%), so about 63 of 228. A count of all 228 by reading gave 41 | two people, reading | serious | yes | 03-catchup-check-not-taught.png |
| 26-03-03 | Paper and board show different problems, so students mark against another answer | g1-make-tally-charts, g2-add-up-to-four-two-digit-numbers, g2-solve-one-step-word-problems-using-bar-models, g5-dual-bar-charts (check 2), g4-lines-of-symmetry (problem 4) | 5 of 228 | all compared by script | medium | yes | 03-catchup-check2-paper-not-screen.png |
| 26-03-04 | "The Intervention pathway itself" is saved in the set-up but changes nothing. An all-Intervention class is still stopped by the grade calendar (16 Feb, not 3 Mar). the owner's rule says it should not be | Home, My Teaching, strand page | every class that picks it | two set-ups compared, 0 lines different | medium (the strand page has its own menu that works) | yes | 03-pathway-itself-two-dates.png |
| 26-03-05 | The Geometry strand test is dated after the last Geometry lesson | Grade 4: lessons 22 Feb to 16 Mar, test 21 Mar (Standard) | 3 of 3 pacings. Grade 3 Operations is 1 or 2 lessons late in 2 pacings | calendar script | medium | yes | none |
| 26-03-06 | The domain test is dated after the next domain has started | Grade 2 Base Ten 16 Nov, next domain 15 Nov | 8 places | script, Grade 2 walked | medium | no | none |
| 26-03-07 | The strand key names another first lesson than the Short path | strand keys | 14 of 54 grade steps | script | medium | no | none |
| 26-03-08 | Help in Catch-up explains things that are not on the screen ("Tap a unit", "I Do, We Do") | Catch-up list and lesson | 2 of 7 and 3 of 9 steps | followed to the end | medium | no | 03-help-tour-wrong-in-catchup-lesson.png |
| 26-03-09 | Tables stay empty after Show answer | g3-find-the-rule | 16 slides in 1 lesson, not counted site-wide | by eye, large | medium | seen again by the thread | 03-rule-table-stays-empty.png |
| 26-03-10 | Critical lessons that no step check asks | list in helpers/5-A.md | 9 | script | medium | no | none |
| 26-03-11 | Step checks and the Catch-up path are not shown in My Teaching or Home | My Teaching | all Intervention groups | walked | medium | no | none |
| 26-03-12 | Help "Set up my groups" lights the button that opens "Get this week ready" when a group exists | Home | both sizes | browser | medium | no | 03-help-set-up-groups-opens-week-window.png |

### Smaller things, and the full lists
**From helper A**
| # | What is wrong | Where | Count | How counted | Size |
|---|---|---|---|---|---|
| 1 | After a group moves to a domain with a new strand, the site asks for the Form B retest of the NEW strand, as required and late, before any lesson. Press "Mark given" and the real start test (Form A) is gone. The old retest, if not marked, is no longer asked. | Home, My Teaching. Cause: teaching.js testsOf uses the group's strand now, not the strand of the old domain | 49 of 58 moves to a new strand, K to Grade 5, 3 pacings (Standard 16 of 20) | Site's own code run on the first day of each new domain, group set up in the domain before, true tests marked given. Also walked by hand. | serious |
| 2 | "The Intervention pathway itself" is saved in set-up but nothing uses it. An all-Intervention class is still stopped on the grade calendar (16 Feb, not 3 Mar). This breaks the owner's rule. | Home, My Teaching, strand page | every such class | walk, and search of the code | serious |
| 3 | Picked by hand on the strand page, the countdown says retest Wed 3 Mar, but the boxes lower on the same page say 16 and 17 Feb. | strand page | 8 of 8 strands | browser | medium |
| 4 | The Geometry strand test comes AFTER every Geometry lesson, yet says "before the strand is first taught". First lessons 21 or 22 Feb. Test Sun 21 Mar (Standard), 16 Mar (Priority), 14 Mar (Essential). | Grade 4 calendar | 3 of 3 pacings | calendar script, seen on Home | serious |
| 5 | Grade 3 Multiplication strand test is 2 school days after the first lesson (6 Oct, 4 Oct). | calendar | 2 of 3 pacings | script | medium |
| 6 | Domain test falls after its domain has ended (Grade 2 Base Ten 16 Nov, next domain starts 15 Nov). On 15 Nov the Grade 2 group is moved on before its retest is given. | Standard: G2 Base Ten, G2 Geometry, G1 Measurement. Essential: 5 more | 8 (G3 Base Ten left out, the owner's choice) | script; G2 walked | medium |
| 7 | The strand key names a first lesson that is not the page's first lesson on the Short path. | strand test keys | 14 of 54 grade steps | script, key against data | medium |
| 8 | Next-domain window copies the old strand's start grade and asks to confirm it before the new strand assessment. | My Teaching | every new strand | walk and code | medium |
| 9 | Step checks are never shown in My Teaching or Home. The Catch-up path is not known there either: a Grade 3 start gives "Understand the denominators" there and "Understand the whole" on the Catch-up path. | My Teaching | all Intervention groups | walk | medium |
| 10 | Help, "Set up my groups": when a group exists, the lit button opens "Get this week ready" but Help says "Type your name and tap your grade". | Home | both sizes | browser | medium |
| 11 | After both tests are marked given, the path still says "Next: the strand retest and the domain assessment". | My Teaching | seen once | walk | small |
| 12 | A group keeps one strand when a domain has 2 or 3 strands. No message when the calendar moves to the next one. | My Teaching | 12 domains, Standard | script and code, not walked | medium |
| 13 | Next strand test shows the wrong unit name ("Measurement & Data, Unit: Shape"). | strand page | 2 seen | walk | small |
| 14 | Weekly quizzes: four are all called "Week 1". | My Teaching | seen once | walk | small |
| 15 | UK words: Recognise (2 fractions, 2 shapes), analogue, kilometres, Subitise (3). | strand pages | 9 names | script | small |
| 16 | Hub cards count "critical" lessons (68). Home counts "Short path" (97). Two words for near the same thing. The hub does not say who the pathway is for. | hub | 8 cards | by eye | small |
| 17 | On a Chromebook the Help and Full screen buttons cover the assessment buttons and the first lesson's chips until you scroll. The first lesson is far below the big poster. | strand page | all 8 have the same layout | cut() on one page, by eye | small |

Critical lessons on no step check (Short path): Grade 3: 7 times table facts; Multiply three numbers. Grade 5: Divide by a 2-digit number with an area model; Add and subtract any two fractions; Divide a fraction by an integer; Order and compare decimals; Multiply and divide decimals by powers of 10; Divide decimals by integers; Order of operations.

### Time to catch up (student 3 grades behind, Standard pacing)
Class days / key lessons / Catch-up lessons. Fits = one Catch-up lesson a day.
| Strand | Grade 3 | Grade 4 | Grade 5 |
|---|---|---|---|
| Place value | 3/50/16 no | 16/33/13 fits | 5/32/15 no |
| Add, subtract | 5/54/17 no | 7/45/17 no | none |
| Multiply, divide | 35/15/5 fits | 18/43/16 fits | 13/63/24 no |
| Fractions | 10/13/6 fits | 42/22/10 fits | 30/40/16 fits |
| Measurement | 30/44/14 fits | 14/56/17 no | 12/66/21 no |
| Geometry | 3/28/13 no | 13/20/11 fits | 6/23/12 no |
| Data | 6/9/6 fits | 2/12/9 no | 0/11/9 no |
| Algebra | 4/13/5 no | 4/13/7 no | 7/15/9 no |
Key lessons fit in 2 of 23. The days are those of that strand on the grade calendar. A group really keeps one strand for the whole domain, so it often has more days.

Lesson order is mostly sensible. Odd places: Grade 3 "Link multiplication and division" comes after all the tables. Grade 5 multiply and divide by 10, 100, 1,000 comes after long division.

Screenshots: 03-wrong-retest-new-domain-my-teaching.png, 03-wrong-retest-new-domain-home.png, 03-pathway-itself-two-dates.png, 03-help-set-up-groups-opens-week-window.png, 03-catch-up-path-group.png, 03-strand-page-chromebook-21-feb.png.

**From helper B**
1. The check asks for something the short lesson never shows | Catch-up always shows I Do 1. The site's own list (ido_exit) says I Do 2 or 3 teaches the exit in 66 of 228 lessons (29%). By my own reading, a check question needs a step no slide shows in about 41 of 228 (18%) | script for 66, reading for 41 (my judgment) | serious for this feature: groups will get "Not yet" for something not taught | shots/03-catchup-check-not-taught.png, 03-catchup-make-it-easier-than-check.png
   The 41: PK describe-positions, explore-capacity, compare-numbers-to-10. K compare-lengths-and-heights. G1 equal-and-unequal-parts, measure-in-centimetres. G2 find-1-10-or-100, measure-in-metres. G3 fractions-on-a-number-line, subtract 4-digit more than one exchange, properties-of-multiplication, round-10, round-100, thousands, polygons, add-fractions-and-mixed. G4 add-and-subtract-fractions, follow-a-given-rule, compare-fractions, convert-length, convert-time, divide-a-4-digit, place-value-10-times, perimeter, round-within-1000000, subtract-whole-numbers, read-and-write, multiplicative-comparison. G5 evaluate-braces, fractions-as-division, multiply-fractions-by-fractions, multiply-fractions-by-integers, numbers-to-10000000, read-and-write-10M, read-and-write-decimals, introduction-to-long-division, volume-of-composite-solids, customary length, customary weight, write-and-interpret-expressions, solve-problems-with-multiplication
2. Paper and screen show different problems | check 2 in g1-make-tally-charts, g2-add-up-to-four-two-digit-numbers, g2-solve-one-step-word-problems-using-bar-models, g5-dual-bar-charts; problem 4 in g4-lines-of-symmetry | 5 of 228 | all compared by script, all 5 seen | serious: students mark their paper against another answer | shots/03-catchup-check2-paper-not-screen.png, 03-catchup-problem4-paper-not-screen.png. Cause (likely): catchup.json names slides by number (X6, X8, X5) and a challenge slide was added later. check_catchup.py does not see it
3. Check 2 is an open three-star challenge | 14 of 228: the first 4 above and 10 PK4 lessons | script | medium: hard to mark pass or not yet
4. Help says things that are not on the screen | Catch-up list: "Tap a grade", "Tap a unit, then teach". Catch-up lesson: "I Do, We Do, You Do, Exit", "More practice or On my own", "2 groups or 3 groups", "Finish: corrections, homework" | 2 of 7 steps and 3 of 9 steps, plus 1 How do I. The same tour is used for every Catch-up lesson and strand | by eye | medium | shots/03-help-tour-wrong-in-catchup-lesson.png, 03-help-catchup-says-tap-a-unit.png. No help line for Passed and Not yet
5. Make it and See it shows only the easy case | g1-subtract-across-10 (18 - 8 does not cross a 10), g4-add, g4-subtract, g4-divide-4-digit, g4-multiply up to 4 digits, g4-multiply 2 by 2 digits | 6 | reading | medium
6. Answers do not go into the table | g3-find-the-rule: yellow boxes and the Rule box stay empty after Show answer. The answer is only in the small bar | 16 slides in 1 lesson. Not counted site-wide | by eye, large | medium | shots/03-rule-table-stays-empty.png
7. The answer covers the words | g1-sort-3d-shapes I Do 2: "rectangular prism" is wider than its box and covers "is the" | 1 in 16 lessons. Not counted site-wide | by eye, large | medium | shots/03-3d-answer-over-words.png
8. Exit does not test today's goal | g2-subtract-two-numbers-across-a-10: 3-digit lesson, exit is 62 - 18. g4-round-within-1000000: all You Do round to 100,000, exit asks 10,000 and 1,000 | 2 of 16 | reading | medium
9. Missing bridge lessons in the Catch-up list | dividing with remainders and 2-digit by 1-digit before larger division; multiplying by multiples of 10; decimals x and ÷ decimals; mixed numbers in G5 adding; the equal sign (G1); counting on from any number (K) | standards compared by script | medium
10. Small: 19 PK4 papers leave out problem 1 on purpose. 20 papers print under 75% size. Papers and keys can have different page counts. The Done button in Steps is read aloud as "Next step". g1-draw-pictograms Steps: key is a yellow circle, the drawn circles are blue. g4-divide-with-remainders We Do 4 shows no working after Show answer. Help and Feedback sit on top of "Not yet? Open the full lesson" on a laptop. UK and US spelling mixed in titles
Not a fault: the black "More for this problem" label after Steps only came from my script. It does not show with a real press.

## 7. Recommendations (new only)
| ID | Change | Helps | Impact | Size | Depends on | What could go wrong | Group |
|---|---|---|---|---|---|---|---|
| 26-03-R1 | Ask for the retest of the strand that was just taught, and the start test of the new strand | all Intervention groups | H | S | nothing | a retest already marked must not be asked again | 1 Fix now |
| 26-03-R2 | Point the 5 Catch-up lessons at the right problem. Make check_catchup.py compare paper with board | those groups | M | S | nothing | nothing | 1 Fix now |
| 26-03-R3 | Make "The Intervention pathway itself" work on Home and My Teaching | all-Intervention classes | H | M | 26-03-R1 | two calendars in one class | 1 Fix now |
| 26-03-R4 | Move the Grade 4 Geometry strand test before the first lesson, and the 8 late domain tests inside their domain | Grades 1 to 5 | M | S | nothing | dates on printed guides | 1 Fix now |
| 26-03-R5 | Catch-up: teach with the I Do the site already names for the exit, and never use a three star problem as the check | students far behind | H | M | nothing | the lesson gets longer than 15 minutes | 2 Quick win |
| 26-03-R6 | Catch-up gets its own Help. Step checks and Catch-up show in My Teaching | teachers | M | S | 26-03-R1 | more lines on My Teaching | 2 Quick win |
| 26-03-R7 | **One next step for each group** (large, below) | all Intervention teachers | H | L | the owner's yes, mockup first | a wrong step is wrong everywhere | 3 Bigger improvement |

### The large one in full
- **What:** one plan for each group, used by Home, My Teaching and the strand page: start test, path (Catch-up, Short or Full), step check, retest, domain test.
- **Why a small fix is not enough:** three pages each work out the next step. This audit found four different disagreements between them.
- **Small first version:** one Grade 4 group through two domains.
- **Steps:** 1. Mockup. 2. Write the plan as one list with dates. 3. Point the three pages at it. 4. Test every grade, pacing and move.
- **Rough usage (a guess):** about 1 to 2 million tokens.
- **We know it worked when:** a walk through the whole year gives the same next step on all three pages, for all 85 moves.
- **Files and storage:** no new files to speak of.

## 8. Remove, merge or simplify
- Say Catch-up, Short and Full everywhere. Drop "critical" on the hub.
- Percent, ratio, expressions and equations are Grade 6 work and are still on the Short path (about 20 lessons).
- Number the units in lesson order.

## 9. Worth rethinking
- **One Make it and See it only.** Some lessons need two short examples. "Not yet" could offer the second one before the full lesson.
- **Time.** With one 15 minute lesson a day, Catch-up fits the class time in 9 of 23 cases, with two a day 16, with three a day 18.
