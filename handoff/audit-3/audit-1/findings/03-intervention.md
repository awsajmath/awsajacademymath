# Part 3: Intervention pathway
Audited: main 5fffb4e9a (PR 408), 25 December. Audit only, nothing on the site changed.

**Short answer:** the content is strong and complete. The path is hard to finish in the time a class has, and the unit buttons do not follow the lesson order. One Grade 5 lesson shows false math in its Steps window.

## 1. What was checked
**In full, by script**
- All 8 strands and every grade step: lesson order, unit order, critical lessons, standards, step checks.
- All 588 places on the Short path: slides, printed sheet, Extra Practice and Mastery Practice all exist.
- Lessons needed to catch up, against the days the class spends on that strand (Standard pacing, Grades 3 to 5).
- The unit buttons on all 8 strand pages, pressed in a real browser.
- Every lesson page, searched for the answer box fault in 03-01. 19 algebra lessons then checked box by box.

**By eye**
- 16 full lessons, 2 per strand: every slide. Then the Steps window of 5 of them, step by step, and the printed sheet of 2.
- The finished Steps window of I Do 1 in 119 Short path lessons, chosen at random.
- Strand pages at board size and Chromebook size.

**Not checked**
- Every slide of all lessons. Two lessons per strand is a sample, not two per grade step.
- Steps for We Do, You Do and Extra Practice, except in the sample.
- The printed sheets of the other 14 sample lessons.
- Real students.

## 2. Scores
| Area | Score | Reason | What makes it a 5 |
|---|---|---|---|
| Ease of use | 3 | Clear countdown and labels. But in 19 of 55 grade steps, going unit by unit gives the wrong order | Unit buttons that follow the lesson order |
| Visual effectiveness | 4 | Large, clean pictures in 117 of 119 Steps windows. Two put one picture on top of another | No overlaps |
| Teaching power | 3 | Strong Make it, See it, Write it. But lessons are as long as grade level ones, so there is no faster way to catch up | A short catch-up route |
| Curriculum coherence | 3 | Each lesson says what it builds on. But all key lessons fit the class time in only 4 of 23 cases | A path that fits the time |
| Step by step explanations | 4 | One idea per step. Long answer lines run together in about 1 in 7 | One number sentence per line |
| ELL and SPED support | 4 | Arabic words, Say it frames and short sentences in the lessons I opened | Less text where answers run together |
| Math accuracy | 4 | No wrong answer on any slide of the 16 lessons. 1 of 119 Steps windows shows false math; that lesson alone scores 2 | Fix 03-01 |
| Thinking and talk | 3 | Good "Who is right?" questions. Several exit tickets ask less than the lesson goal | Exit tickets that match the goal |
| Accessibility | 4 | Every button has a name and the keyboard focus can be seen (15 of 15 on the strand page). Screen reader use not tested | Test with a screen reader |

## 3. Strengths to copy
- "Builds on" links on lessons, so a teacher can step back one lesson.
- The countdown to the stop day.
- Required and Suggested labels on every test.
- The Short path and Full path switch.
- Steps that build the same idea with objects, then a picture, then numbers.

## 4. Findings
| ID | What is wrong | Where | Count | How counted | Severity | Second look | Screenshot |
|---|---|---|---|---|---|---|---|
| 03-01 | The Steps window fills the top answer box with the wrong thing. The board shows "11 = 11" when the answer is 2x + 3 = 11. Show answer on the slide is right | g5-form-equations: I Do 1 to 3, We Do 1 and 2, and 5 You Do or Extra Practice problems. g5-formulae: 1 (box shows 34, not 3v + 10) | 11 problems in 2 lessons | whole site searched, then screenshots | serious | yes, confirmed. I first counted 13; 2 end right | shots/03-steps-box-wrong.jpg |
| 03-02 | Unit buttons teach lessons out of order. The page says "Tap a grade, then a unit" | 19 grade steps. Geometry PK4: unit 1 is lesson 11. Multiplication Grade 3: unit 1 is 1 to 4, 6 to 14, 16 to 23, 26, 27, 30 | 19 of 55 | pressed in the browser | medium (an "All lessons, in order" button exists) | yes, confirmed | shots/ord-geomPK4.png, ord-mult3.png, ord-mult4.png, ord-meas3.png |
| 03-03 | A student 3 grades behind cannot finish the key lessons in the class time | table below | 19 of 23 grade and strand pairs do not fit. Critical lessons only: 12 of 23 do not fit | lessons counted against class lesson days | medium | yes, the gap is real. My first day counts were wrong and are corrected here | |
| 03-04 | The finished Steps window puts the problem picture on top of the drawing | g3-two-step-word-problems-with-the-four-operations, g2-reasoning-about-multiplication, I Do 1 | 2 of 119 sampled. Both are two-part problems | by eye | medium | yes, confirmed at both screen sizes | shots/03-steps-overlap-g3-two-step.png |
| 03-05 | Two or more number sentences run together, such as "8 + 2 = 10 10 + 3 = 13" | g1-add-by-making-10, g3-7-times-table-and-division-facts, g5-solve-problems-with-multiplication | about 18 of 119 sampled | by eye | medium | no | |
| 03-06 | A box is filled with a piece of a sentence, or left empty at the end | g5-rules-of-divisibility I Do 2 ("9. 9 is divisible by 3 and by 9" in a yes or no box); g5-multiply-and-divide-decimals-by-powers-of-10 I Do 1 (3 empty boxes) | 2 seen | by eye | medium | no | shots/03-steps-overlap-and-empty-boxes.png |
| 03-07 | The exit ticket is easier than the goal | g5-fraction-line-plots (only counts X marks), g5-1-step-function-machines (only 50 × 2), g1-interpret-pictograms-1-1 (only "most") | 3 of 16 lessons | by eye | medium | no | |
| 03-08 | The answer is partly given on every independent problem: the common denominator is printed | g5-add-mixed-numbers, all You Do and the exit ticket | 1 of 16 | by eye | medium | no | |
| 03-09 | A level seesaw has an object on one side and nothing on the other. The same object also has a different mass on each slide | k-compare-mass We Do 4, Extra 1, Extra 4 | 3 slides, 1 lesson. Not searched site-wide | by eye | medium | no | |
| 03-10 | Words and picture or guide do not match | pk-represent-0-to-5 We Do 4 (no monkeys); g2-multiply-by-4 You Do 2 (says towers of cubes, shows counters); g2-make-decisions Guide slide 20 (says riyals, should be dirhams) | 3 in 16 lessons | by eye. Riyals mix-up searched in 946 lessons: only this one | small | no | |
| 03-11 | The countdown is for another topic. The Geometry page counts down to the Fractions test | all strand pages when the class is teaching something else | 8 of 8 pages can show it | browser | small | no | shots/ord-geomPK4.png |
| 03-12 | Two critical Grade 3 lessons, and three Grade 5 decimal lessons, are on no step check | g3-7-times-table-and-division-facts, g3-multiply-three-numbers, g5-divide-decimals-by-integers and 2 more | 5 of 220 critical places | script | small | no | |

### Time to catch up (finding 03-03)
Student 3 grades behind, one lesson a day, Standard pacing. "Class days" are days the class spends on that strand. They are a close count: some calendar lessons could not be matched by name, so a few numbers may be low.

| Strand | Grade 3: class days, key lessons (critical) | Grade 4 | Grade 5 |
|---|---|---|---|
| Counting and Place Value | 5, 50 (16) | 21, 33 (13) | 12, 32 (14) |
| Addition and Subtraction | 5, 54 (16) | 8, 45 (16) | no Grade 5 step |
| Multiplication and Division | 27, 15 (5) | 19, 43 (12) | 18, 63 (18) |
| Fractions and Decimals | 13, 13 (5) | 31, 22 (9) | 34, 40 (14) |
| Measurement | 42, 44 (13) | 14, 56 (16) | 17, 66 (20) |
| Geometry | 5, 28 (13) | 18, 20 (11) | 4, 23 (11) |
| Statistics | 5, 9 (6) | 3, 12 (9) | 2, 11 (9) |
| Operations and Algebra | 5, 13 (5) | 4, 13 (7) | 15, 15 (9) |

## 5. Recommendations
| ID | Change | Helps | Impact | Size | Depends on | What could go wrong | Group |
|---|---|---|---|---|---|---|---|
| 03-R1 | Fix the 11 answer boxes. Add a check that a box is never the same as the number after "=" | Grade 5 | H | S | none | the same code fills every box, so test other lessons too | 1 Fix now |
| 03-R2 | Number the units by first lesson and open "All lessons, in order" first. Best: cut units so they run in order | every Intervention teacher | H | S | none | saved places on the checklist must still work | 1 Fix now |
| 03-R3 | Move the problem picture away in the last view of two-part Steps | Grades 2 to 5 | M | S | none | check every two-part problem | 1 Fix now |
| 03-R4 | Put each number sentence on its own line in Steps | ELL and SPED students | M | S | none | taller text on small screens | 2 Quick win |
| 03-R5 | Match exit tickets to the lesson goal, starting with critical lessons | teachers deciding what is next | M | M | a check of all 220 critical places | sheet, key and guide must change together | 3 Bigger improvement |
| 03-R6 | Say on the countdown which strand it is for, or show "not taught now" | teachers | L | S | none | none | 2 Quick win |
| 03-R7 | **Catch-up path** (large, below) | students far behind | H | L | the owner's yes, mockup first | teachers may skip lessons a student needs | 4 New addition |

### 03-R7 Catch-up path (Large)
- **What:** a third choice beside Short and Full. It holds only the critical lessons, in order. Each has one Make it and See it, 4 problems and a 2 question check. If a student passes the check, go on. If not, open the full lesson.
- **Why a small fix is not enough:** hiding lessons still leaves 12 critical lessons at full length, with no room for practice. In 12 of 23 cases even the critical lessons do not fit.
- **Small first version:** Multiplication and Division for Grade 4 students. 12 critical lessons, using problems that already exist.
- **Steps:** 1. Mockup for the owner. 2. Choose problems for the 12 lessons. 3. Build the short lesson view. 4. Try it with one group. 5. Do the other strands one at a time.
- **Rough usage (a guess):** first version about the size of one medium job. All strands about 6 to 8 of those.
- **How we know it worked:** students pass the step check After A at the same rate, in fewer days.
- **Files and storage:** small. It points to existing lessons. About 220 small data files or one packed file, and few or no new PDFs.

## 6. Remove, merge or simplify
- Merge very small units. In Geometry PK4, two units have 1 lesson each.
- Remove the unit row when a grade has only one unit.
- Use the same words everywhere for the counts. The home tiles, the hub and the strand page say them differently.

## 7. Worth rethinking
- **Stop when the grade level domain ends.** This rule keeps groups together. But a Grade 5 student who starts at Grade 2 in Measurement has 66 key lessons and about 17 class days. The student will meet the same early lessons each time. Consider letting the group keep going in a short daily slot.
- **Lessons above Grade 5 on the Short path.** Percentages, ratio and one-step equations are Grade 6 in Common Core: 13 places in the Grade 5 steps. None is marked critical. They could move to the Full path to save time.
