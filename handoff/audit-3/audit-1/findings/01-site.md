# Part 1: Site and navigation
## What was checked
- In full by script: every main page at board (1920x1080), Chromebook (1366x768) and iPad (1180x820) size for script errors, missing files and accessibility (axe). Overlapping buttons on 4 grades x 4 tabs x 3 sizes.
- By eye: Home, set-up (all 4 steps with 2 groups), My Teaching, grade pages (PK4, 3) with every tab, one strand page, print pop-up, Assign and the student page, More resources, About, Guides, lesson open and browser Back.
- Keyboard: first 34 Tab stops on Home, all show a clear outline.
- Not checked: K, 1, 2, 4, 5 pages by eye on every tab; a real iPad; other 7 strands by eye.
## Scores
| Area | Score | Reason | What makes it a 5 |
|---|---|---|---|
| Ease of use | 4 | Set-up is 4 clear steps, Home shows each group's next lesson with one button. But no search, first lesson on a grade page is about 870 px down, 13 controls on one lesson row | Search, "Today" at the top of a grade page, 4 main buttons on a row |
| Visual effectiveness | 3 | Clean, one style. But small text on a 1920 board with much empty space; big titles push content off a Chromebook | Text grows with the board; smaller title bands |
| Teaching power | 4 | Next lesson, assessment countdown and pacing are all in one place | Say in one line what each group should learn this week |
| Curriculum coherence | 3 | An Intervention group is told a grade level domain test is required (01-01); lesson counts differ between Home and About | Right test for each group, one set of counts |
| Step by step explanations | not applicable | | |
| ELL and SPED support | 4 | Student page for assigned work is calm: one problem, big buttons, 4 tools | Read-aloud button on the student page |
| Math accuracy | not applicable | | |
| Thinking and talk | not applicable | | |
| Accessibility | 3 | axe: 0 faults on 5 of 7 main pages; keyboard outlines clear. But grade numbers 1, 3, 4 are 2.4 to 3.0 to 1 against their color, small targets on grade, fluency and lesson pages | Dark numbers on all grade pills, 24 px targets |
## Strengths to copy
- Home after set-up: group name, next lesson, next test, one black button. Everything a teacher needs at 7:55 am.
- Assigned work page for students (w5-student.png): one problem, one task, Back and Next only.
- Set-up in 4 steps with a visible path and "you can change this at any time".
## Findings
| ID | What is wrong | Where | Count | How counted | Severity | Second look | Shot |
|---|---|---|---|---|---|---|---|
| 01-01 | An Intervention group is told a grade level domain assessment is REQUIRED. A group on PK4 "Match objects" gets the Grade 3 Fractions domain test; Paper opens domain-g3-nf. The test that shows its growth (strand assessment again) is only "suggested, give it or skip it". The Guides page says to retake the strand assessment | Home and My Teaching, any Intervention group | all Intervention groups | walked with a made-up group; second reviewer: 8 of 8 strands on K to Grade 5 calendars, no Skip button. It follows the owner's 20 Dec rule, so it is a decision for the owner, not a bug | serious | yes, confirmed | w7-mt2, w5-home |
| 01-02 | No search. A teacher who wants "perimeter" must know grade, domain and unit | whole site | 1 | code search for search boxes | medium | no | |
| 01-03 | Grade page: title, year map, unit row and tests come before the first lesson (y about 870 of 1080 on a board; off screen on a Chromebook) | all 7 grade pages | 7 | measured on Grade 3, same layout | medium | no | w1, w3-g3-ipad |
| 01-04 | Strand opens under the Home tiles; on a Chromebook only a huge title shows, first lesson is about 2 screens down | all 8 strands | 8 | seen on 1, same layout | medium | no | w5-strand1 |
| 01-05 | 13 controls on every lesson row | every row | all | counted | medium | no | |
| 01-06 | Grade numbers hard to see: white on color, contrast 1: 2.99, 3: 2.70, 4: 2.43, 5: 3.24 (large text needs 3) | top bar | 3 of 7 below 3 | worked out from colors | small | no | |
| 01-07 | Lessons per grade differ: Home 119/116/105/126/127/134/109, About 110/120/129/149/146/152/140. Neither says what it counts | Home, About | 7 grades | read | small | no | w4-about_html |
| 01-08 | Pacing choice looks wrong: Grade 3 Fractions shows Standard 10, Priority 7, Essential 9 | grade page header | check others | read | small | no | |
| 01-09 | "PUPIL PRACTICE", "TA SHEET", "TA ANS" in More resources: British word, and TA should be instructional assistant | More resources panel | site-wide labels | seen in 1 panel | small | no | w2-row-more |
| 01-10 | iPad: top bar wraps to two rows, Feedback sits on top of Assign, player's bottom bar runs off the right edge | iPad size | 3 pages | seen | medium | no | w3-*-ipad |
| 01-11 | Browser Back from a lesson keeps the strand open but jumps to the top of the page | strand page | 1 seen | walked | small | no | w5-back |
| 01-12 | The same RULE bar repeats on Home, grade tabs, strand, Assessments and My Teaching, in small text | 5 places | 5 | read | small | no | |
| 01-13 | Lesson names are cut off on a Chromebook ("10s on the nu...", "Order objects and num..."), because the buttons and standards take the room | lesson rows at 1366 wide | 3 of 6 rows in Grade 1 Essential Place Value; other units not counted | seen | medium | no | |
| known | Unit test Assign buttons covered by the next button on the Assessments tab (all sizes, 8 to 10 pairs a grade) | Assessments tab | K, 1, 3, 5 measured | script | known | | w5-assess-board |
## Recommendations
| ID | Change | Helps | Impact | Size | Depends on | Could go wrong | Group |
|---|---|---|---|---|---|---|---|
| R01-1 | Intervention groups: make "Strand assessment again" the required stop, show the grade level domain test as "only if this group was taught it" | struggling students, teachers | H | S | the owner's rule (20 Dec) | teachers who track one test for all | 1 |
| R01-2 | One search box in the top bar: lesson names, standards, key words, fluency skills (one packed list, about 60 KB) | all teachers | H | M | none | poor matches: add everyday words | 3 |
| R01-3 | Dark numbers on grade pills 1, 3, 4, 5 | all | L | S | none | none | 2 |
| R01-4 | One set of lesson counts, with a label | new teachers | L | S | none | none | 2 |
| R01-5 | Rename the old labels in More resources | teachers | L | S | none | none | 2 |
| R01-6 | LARGE: "Teach today" view. One screen per group: goal, the lesson in 6 parts with minutes, materials, the exit question, print and start. Grade page opens on today, year map folded | new teachers, everyone at 7:55 | H | L | R01-1 | hiding the year map from planners: keep it one tap away | 3 |
### R01-6 full case
Small fixes (shorter title, fewer buttons) still leave the teacher to put the plan together from the row, the Guide and the paper. First version: Grade 3 Fractions only. Steps: 1 mockups, 2 build from data already in lessons (no new files per lesson), 3 try with 2 teachers, 4 all grades. Usage: about two working sessions. Worked if a new teacher goes from Home to first slide with paper printed in under 2 minutes. Storage: under 100 KB.
## Remove, merge or simplify
- Merge HW, Extra and Mastery under Print and Assign (4 main buttons: Slides, Print, Assign, More).
- Keep the RULE text once, in How this works, plus the REQUIRED tag.
- Fluency Up! and Power Up! in the footer beside Number Fluency: three names for practice.
## Worth rethinking
- Domain assessment mandatory for every group (20 Dec rule) may cost an Intervention group a full lesson on a test it was not taught for, and it gives no useful result.
- Standard row everywhere (16 Dec rule) helps consistency but puts 13 choices in front of a new teacher.
