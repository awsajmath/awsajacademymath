# Part 11: Assessments (F71 to F81)
Audited: main 9e7dcfd9d, 26 December 2026, on the published copy. Audit only, nothing on the site changed. Made by a team of helpers; the thread opened a sample again itself. Full notes: helpers/5-G, 5-H. Where a number here and in the helper notes differ, this file is right (it has the second look).

**Short answer:** The questions, answers and rules are strong, and keys now recommend an action. Two things are broken on the board: Show me explains another question on 155 test questions, and 116 questions are blank on the slide. Paper is fine. Placement, versions and questions for each skill are in tests-work.md.

## 1. What was checked
- **In full by script.** All 21 grade and pacing pages and 8 strand pages: 5,646 links, 3,212 files, 0 missing. 1,542 papers and 10,633 questions read as data. 10,124 questions: the Form answer against the printed key. All 9,905 questions with help: is the help about that question. All 952 lessons: does an Extra Practice slide have the steps of its own problem.
- **By eye.** 85 new domain questions. 20 unit tests (80 pages). 20 weekly quizzes (38 pages). All 56 explain keys and 14 explain student pages. A list of 40 quiz names against their questions.
- **Pressed in the browser at 1366x768.** Paper, On the board and Key: 72 presses on 24 rows in 7 grades by script, plus Grade 3 by hand. Week quiz opened in Grades 1 and 4. Assign on a domain test (1366 and 1920) and on a weekly quiz (1366). Explain window from Challenge, Grade 3. 76 Show me runs to the last step (12 domain, 26 weekly quiz, 14 pathway quiz, 14 step, 8 strand, 14 unit), 27 of them also with the first Best tool; then 8 more to prove the wrong ones.
- **Not checked.** Google sign-in (the test site is not allowed by Google, so the window says it can't sign in; on the page the message is clear). Priority and Essential rows by hand (script only). Strand pages by eye. Seesaw and Google Classroom windows. Real print. Explain pages for the other grades in the browser. Minimal help links were checked by script, not pressed.

### Repo tests
| Test | Result | Who is wrong |
|---|---|---|
| form_questions_test | 132,027 pass, 0 fail. 9,432 of 9,905 questions go on a Form, 473 stay on paper | |
| form_google_test | 23 pass, 0 fail | |
| paper_showme_test ALL=1 | 185 of 1,526 papers "wrong" | The TEST. It counts only Part 2 of a unit pre test. The number of buttons, 10,297, is right. **It also does not check that the help is about the question, so it missed finding 4.1** |
| paper_pilot_test | 953 pass, 2 fail (the same box twice) | The SITE, small. g4-round-to-check-answers You Do 9: the number sentence breaks over 2 lines, "+" starts the second line |

**Answers and measuring**
**In full by script**
- 9,905 test questions with my own solver (strand 336, domain 660, unit 3,566, step check 1,398, weekly quiz 2,801, pathway quiz 1,144). The solver can work out about 2,000 of them. All its flags were looked at by hand and were false alarms.
- check_key_match.py: 21 rows, all harmless (different way to fill boxes). fix_test_keys.py --check: 0 to correct.
- 1,543 keys: every student question number is on its key. 0 missing. Key PDF against key page (words and numbers): 48 differ, the ones listed are clock pages. I read the list, not each file.
- Repeats between versions, standards, lessons and weeks, stop rule and pass rule models.
- 707 papers opened in the board player: 56 domain, 480 unit, 171 step check. (16 strand papers too, see "Not checked".)

**By hand**
- 0 wrong answers in: strand 336 (all), domain 660 (all), minimal help 922 (all 56 keys), explain pages 56, changed unit questions 209, changed step check questions 26 (with their pictures).

**By eye**
- 16 strand papers, 28 pairs of domain papers, 28 minimal help A papers with 28 keys, 12 step checks, 10 other keys, 182 changed pictures.

**Not checked**
- Minimal help B papers by eye (words and keys were checked). Changed quiz questions by hand (278, solver only). Unit questions that did not change, by hand. Sending to Seesaw, Classroom or Google Form.
- 10 strand questions take their board picture from GitHub, which I cannot reach here: Addition and Subtraction A and B 7, 16, 19; Multiplication A and B 14, 21. Open them on the real site.
- Real students. The placement numbers are a model.

## 2. Scores
| Area | Old | New | Why, with an example | What makes it a 5 |
|---|---|---|---|---|
| Ease of use | 4 | 4 | REQUIRED and SUGGESTED tags and one RULE line. A new teacher knows in seconds what to give. The explain page is hard to find | "This week" on each grade page |
| Visual effectiveness | 3 | 3 | Papers are clean, and strand pictures no longer give the answer. But 91 of 707 papers have a blank question on the board | No blank slide |
| Teaching power | 3 | 4 | "Recommended action" on every domain, unit and strand key, with a link to the lesson | Shorter tables |
| Curriculum coherence | 4 | 4 | Every domain standard is tested, every unit question was taught. Some wrong labels and 7 standards only partly tested | Labels and full standards |
| Step by step explanations | 4 | 3 | Show me is excellent when right. In 155 questions on 137 papers it shows another question | Help that knows its own question |
| ELL and SPED support | 4 | 4 | Read-aloud lines, large answer boxes, Minimal help papers. 2 strand questions are still hard to read | Those reworded |
| Math accuracy | 4 | 4 | 0 wrong answers in about 2,200 questions worked by hand and all that a script could solve. 62 Show me runs give another question's answer; those score 2 | Show me fixed |
| Thinking and talk | 3 | 4 | An explain page for each domain test, both versions, very good. But 27 of 43 domain story problems print the sum | Stories without the sum |
| Accessibility | 4 | 4 | Every button has a name and can be reached with Tab. Help covers the end of the board toolbar at 1366 | Nothing covered |

**What moved:** teaching and talk are up by 1 (action tables, explain pages). Steps are down by 1, because the three star problems changed on 25 December changed the help on tests. The blank slides were there before too: 25 December's audit missed them.

## 3. Old findings and recommendations
| ID | Now | What I saw |
|---|---|---|
| 11-01, 11-R2, overall 20 | fixed | A "Recommended action" table on all 56 domain, 480 unit and 16 strand keys. Quizzes say "What to do next". Small: two names for one table |
| 11-02, 11-R3, overall 28 | partly | "Look again" line on 15 of 56 domain keys. 57 standards still have 1 question on a form, 175 have 2, 100 have 3 or more. 1-question parts such as 3.NF.A.3.A and 3.MD.C.7.A have no line |
| 11-03, 11-R4, overall 49 | partly | Domain G3 OA question 13 (QR 2 and 36 dh + QR 1 and 42 dh) still says 3.OA.D.8 (two-step problems), in A and B. 14 questions site-wide from the money lesson have it. Question 14 is now a true two-step problem |
| 11-04, 11-R5 | not fixed | Addition strand questions 18 and 20 still have the same words. Operations strand A3 still has no place to answer |
| 11-07 | mostly fixed | No unit test with 2 questions (was 4). 1 quiz with 1 question (was 6). 14 with 2. 6 step checks with 2 |
| 11-R6 | fixed another way | 56 explain pages, one for each domain and version, not in the score |
| Overall 27 | fixed | Same question in A and B: domain 0 of 330, unit 0 of 1,591, strand 0 of 168, step 1 of 466 |
| Overall 31 | partly, not all looked at | Dark numbers on the grade tiles: yes. Lesson counts not compared. "Pupil practice" is still in the code of the strand page (`lessons/intervention/pathway.js`) |
| Quiz review repeats | fixed | 10 of 1,212 (was 276 of 1,181 by the same script; the old report said 308) |
| Section 6 | mostly fixed | Pathway and strand keys now give the first lesson. Quiz names say the topic |

**From helper H** (11-02 and 11-R3 are partly fixed, as helper G says; the count of 11 is not right)

| ID | Now | What I saw |
|---|---|---|
| TW-01, TW-R1 | fixed | New rule works, table in F72. One new cost: more students can land too high |
| TW-02, TW-R2 | partly | Keys now say "These are suggestions... You know the student best" and ask "can access grade level work". The rule "start at the first of the two" is only on the last page (class record), not in the grade bars |
| TW-03, TW-R3 | fixed | All 14 pictures changed: empty bars, plain number lines, blank charts. Still showing the full answer: Multiplication 8, A and B (double 8 is fully drawn). It was not in the old list (Grade 1) |
| TW-04 | not fixed | 9 grade parts (Grades 1 to 5) still hold a lower grade standard: 20 questions in A and B. Worst: Addition and Subtraction Grade 5, 2 of 3 are Grade 4. Also Grade 3 Q13 (50 + 30) is far too easy for its label |
| TW-05, TW-R4 | fixed | 75 repeats before. Now 0 true repeats on paper. About 28 pairs use the same words and answer but a new picture. That is fine |
| TW-06, TW-R5 | partly | g3-oa Q3 is equal now (both already ringed), Q14 is good. B1, B4, B12 still help more. All 28 pairs (330 questions): 257 equal, 38 B easier, 35 B harder. The 60 new questions are all equal |
| TW-07 | partly | index.json now says stop after 2, but still says "start 3 grades below". Not seen by teachers |
| Section 5: start at PK4 | not fixed | Everyone still starts at PK4. Most students now need 18 to 21 questions |
| Section 5: K to Grade 2 | not fixed on the paper | The key uses "more than 2 grades below" for all grades |
| 11-02, 11-R3 | fixed for domain | 11 standards have 1 question (59 before). 15 domain keys say: "Only 1 question... write Look again and ask one more like it before you decide". Unit keys do not say it, and most lessons there have 1 question |
| 11-03 | partly | g3-oa 14 is now a true two-step problem. Q13 (only adds money) still says 3.OA.D.8 |
| 11-04 | not fixed | Strand Addition 20 ("Find the money left: get QR 14,375 and QR 8,650, spend QR 16,000") and 18. Operations A 3 still has no place to answer |
| 11-05 | not fixed | Assign still says "The whole assessment, 21 questions". No word on stopping |
| 11-06 | not fixed | No equal groups question for Grade 3 multiplication. No percent question |
| 11-07 | mostly fixed | No unit form has 2 questions or fewer. 1 quiz has 1 question (PK4 Essential week 1) |
| 11-R1, guided page | the owner decided not to | Taken off, paper only |
| 11-01, 11-R2 (key tables) | fixed | "Recommended action" on 480 unit, 56 domain, 16 strand keys. 819 quiz keys have "What to do next". 171 step check keys have their own rule |
| 11-R6 (explain question) | fixed | 56 explain pages with a 2, 1, 0 marking guide. Very good |
| Rec 7 | fixed | 14 strand pictures changed |
| Rec 8 | fixed | New stop rule. Keys say it in other words: "You know the student best" |
| Rec 27 | fixed | 75 repeated questions changed |
| Rec 28 | fixed | 15 domain keys say "Look again" for a 1-question standard |
| Rec 49 | partly | Explain pages done, very good. Labels: 7 kinds still wrong (part 4) |
| Rec 52 | the owner decided not to (guided page) | Strand test is paper only. I did not check the catch-up path |

## 4. Features

Scores in order: ease, visual, teaching, coherence, steps, ELL and SPED, accuracy, talk, accessibility.

| ID | State | What I did | Scores | Better |
|---|---|---|---|---|
| F71 Assessments page | works | Every grade, script and by eye | 4 4 n/a 4 n/a 4 5 n/a 4 | "This week" button. A week on the strand row. Say the count of the paper you press |
| F73 Unit tests | works with a fault | 20 read, pressed | 4 4 3 3 n/a 3 4 2 4 | Part 1 about the unit's own needs. Story problems without the sum |
| F74 Domain tests | works with a fault | 85 new questions read | 4 4 3 4 n/a 3 4 2 4 | Take the sum off story problems. Fix 2 labels. Make A and B equal |
| F76 Explain pages | works | All 56 read, window opened | 3 5 5 5 n/a 5 5 5 4 | A link on the domain test row |
| F77 Weekly quizzes | works with a fault | 20 read, 2 opened | 4 4 4 5 n/a 4 5 3 4 | Say 1 week number. Put the topic in the title on the board |
| F80 Show me, Steps, tools | **works with a serious fault** | 76 + 8 runs | 5 4 3 3 4 4 2 5 3 | Finding 4.1 first |
| F81 Google Form | works up to sign-in | Pressed at 2 sizes, script on all | 4 4 4 5 n/a 4 5 n/a 4 | Try once with a real school account |
| Assign on tests | works | 3 windows | 5 5 n/a 5 n/a 5 5 n/a 4 | |
| F85 Feedback | works with a fault | Opened on 4 pages, never sent | 4 4 n/a 3 n/a 4 3 n/a 4 | On a grade's Assessments page it says "About this page: Lessons list" and offers "Support chip is wrong". The key page says "Assessments", not which test |
| F86 Help | works | All steps followed on the grade page, key, paper and board | 5 5 n/a 4 5 5 4 n/a 4 | On the board it calls a test "A printed page" and has no "How do I". No step for Show me |

- **Which test, when, which version?** Clear. A black RULE line, REQUIRED and SUGGESTED tags, Form A or B, Pre or Post, "Version A for everyone, Version B to retake". the owner's rules are followed. The strand row says "Start of the unit below" and has no week.
- **Is help hidden from students?** Yes. Assign says "No answers, no Show me". The board opened from the Assessments page shows no answers and no help. Help comes only from the viewer.
- **Keyboard.** Every button can be reached with Tab and has a name. 0 buttons without a name on 4 pages. The 3 pacing buttons and "All assessments" show no focus ring that the script could see. When a toolbar button on the board is in focus its name is taken away (1 button at a time): small.

**From helper H**

Scores in order: ease, visual, teaching, coherence, steps, ELL/SPED, accuracy, talk, accessibility.

| ID | Works? | What I did and saw | Scores | Better |
|---|---|---|---|---|
| F72 Strand A and B | works with a fault | Assessments, a strand, Form A, On the board, Assign. Clear big papers, one grade bar at a time. Board shows question 14 well with a guide panel. The panel and the Assessments page never say the stop rule | 4, 4, 4, 4, 3, 4, 5, 3, 4 | Rule in the board guide and in "Assessment names". Fix the lower grade questions |
| F75 Minimal help | works | Assessments, Grade 3, small "Minimal help: Paper, Key". Clean, large, few pictures, good "Explain" questions. Fills gaps of the normal test | 4, 5, 4, 4, 4, 4, 5, 4, 4 | Add the action table and Look again line. No On the board and no Assign |
| F78 Step checks | works with a fault | Before, After A, After B. 2 questions a skill, clear pass box on the key ("Not met: teach again..., then give Form B"). 37 questions are blank on the board | 4, 3, 5, 5, 4, 4, 5, 3, 3 | Fix the blank slides |
| F79 Keys | works | Red answers in the boxes, then a table: question, lesson link, a few miss it, most miss it | 4, 3, 4, 5, 3, 4, 5, 3, 4 | The table says the same 2 sentences in every row. Say them once. Keep the table on one page |
| Domain tests | works with a fault | Every standard is there. 13 questions on 11 papers are blank on the board | 4, 3, 4, 4, 4, 4, 5, 4, 3 | Blank slides, labels, equal A and B |
| Unit tests | works with a fault | Every question is on a taught lesson and before the test. 66 questions on 56 papers are blank on the board | 4, 3, 4, 3, 4, 4, 5, 3, 3 | Blank slides, Look again line |
| Weekly and pathway quizzes | works | Read by script, 5 opened on paper | 4, 4, 4, 4, 4, 4, 4, 3, 4 | One question has no place to write |
| F86 Help (Assessments, one grade) | works | "Show me this page": 6 steps, right part lit, short and true, closes well. "Print an assessment": 1 step, right button | 5, 5, 4, 5, 5, 5, 5, n/a, 4 | Add "How do I read the results?" |
| F85 Feedback (Assessments) | works with a fault | Opens. It says "About this page: Lessons list" on the Assessments page. Not sent | 4, 4, n/a, 3, 4, 4, 3, n/a, 4 | Name the page and grade |

**Stop rule model (20,000 made-up students a case).** Student is secure in every grade below their own. Share placed 3 or more grades too low:
| Slips | Grade 3 old, new | Grade 4 old, new | Grade 5 old, new |
|---|---|---|---|
| 5% | 1.4%, 0% | 2.2%, 0% | 2.8%, 0% |
| 10% | 5.5%, 0.1% | 8.2%, 0.2% | 10.8%, 0.3% |
| 20% | 19.5%, 1.9% | 28.7%, 3.3% | 35.4%, 3.8% |

- Mean questions: Grade 3 about 18 (was 12 to 15). Grades 4 and 5 about 20 to 21 (was 14 to 20).
- Too high by 2 or more grades: about 3% when students guess 1 in 10 right. **About 20 to 25% when they guess 3 in 10 right (it was about 4%).** One lucky pass now forgives a missed grade. A simple guard: if one grade is missed and the next is passed with only 2 of 3, look again at the missed grade.
- Exact place right (10% slips, few guesses): 92 to 94%. It was 82 to 87%.

**Rule wording.** The same on the key, Home, strand pathway page and PD page: "Stop after 2 missed grades in a row (0 or 1 right). Start at the first of the two." The student paper only says "3 questions", as it should. The Assessments page, "Assessment names" and the board guide do not say it. Home and the pathway page also say to use judgement.

**Step check pass rule.** Chance to pass at 95, 90, 80, 60% right: 3 skills 97, 89, 66, 24. 5 skills 98, 90, 65, 15. 7 skills 96, 83, 43, 4. Good rule. Same as before.

**Questions per standard, domain:** 1 question 11, 2 questions 85, 3 questions 33, 4 or more 19. No standard is missing.
**Questions per lesson, unit (tested lessons):** one question 2,002 times, two 523, three 43.

## 5. Strengths to copy
- The rule and the tags. A new teacher knows in 5 seconds what must be given.
- Back goes to the same row, and the row is lit.
- The key: what counts as right, the lesson to teach next, a recommended action.
- The explain pages: 1 big idea, a wrong claim, a picture box, sentence starts. The best new part here. Shot: 11-good-challenge-explain-window.png
- Form answers equal the printed key in all 10,124 questions compared.
- Where Show me is right it is excellent: 4 stages, the real numbers, a class echo, 3 good tools.
- Explain pages: one common mistake, draw it, a sentence to finish, a 2, 1, 0 guide and "Listen for".
- Step check key: one clear pass box, and it says what to do when it is not met.
- Minimal help papers: big, calm, room to work.
- Domain keys: "Look again and ask one more like it before you decide".
- 0 wrong answers in every question worked by hand.

## 6. New findings
| ID | What is wrong | Where | Count | How counted | Severity | Second look | Screenshot |
|---|---|---|---|---|---|---|---|
| 26-11-01 | Show me shows another question. The paper asks for the name of a hexagon; Show me draws 9 sides and calls it "hexagon" | Show me on domain, unit, step check and quiz papers. List: helpers/5-G-wrong-show-me.csv. Domain: G1 G, G2 G, G4 MD A and B, G4 NF, G4 G, G5 NBT A and B, G5 G, G5 NF | 155 questions, 137 papers. In 62 the steps and answer are wrong too, in 93 only the words or picture | help of all 9,905 questions compared by script, then read | serious | yes: the thread opened 7 more at random, 7 of 7 wrong | 11-show-me-9-sides-called-hexagon.png |
| 26-11-02 | The same cause in lessons: a new three star Extra Practice problem plays the old problem's Steps | for example g2-draw-polygons, g4-read-and-interpret-tables | about 98 of 952 lessons (50 opened, 48 wrong) | script, read, opened | serious. Belongs to part 5 (thread 4), counted here | no: thread 4 should look | 11-lesson-extra-g2-draw-polygons.png |
| 26-11-03 | A question is blank on the board: a broken picture and one tiny line. Paper is fine | On the board, Key on the board. List in helpers/5-H.md | 116 questions on 91 of 707 papers (domain 13, unit 66, step check 37) | all papers opened on the published copy | serious | yes: the thread opened 3 other papers, the picture is missing (404) in 3 of 3. publish.py leaves out lessons/tests/*/img | 11-board-blank-question.jpg |
| 26-11-04 | Story problems print the sum: "12 birds. 5 fly away. 12 − 5 = □" | domain tests; also unit 54, quizzes 20, pathway quizzes 13, step checks 16 | 27 of about 43 domain stories, 130 in all | script, then read | medium | no | none |
| 26-11-05 | Part 1 of the pre-test has nothing to do with the unit | g1-time, g2-time, g4-converting-units, g5-fractions-b | 4 units | read | medium | no | none |
| 26-11-06 | Wrong standard labels | g3-oa 13, g1-oa 4, g1-nbt 5, g5-nf 9A and 12, two strand questions; calendar and 24 hour clock questions | 7 kinds, about 60 questions for the clocks | read, script | medium | no | none |
| 26-11-07 | Help and Feedback cover the end of the board toolbar | test viewer, On the board, 1366 x 768 | all tests | by eye | medium | seen again by the thread | 11-show-me-9-sides-called-hexagon.png |
| 26-11-08 | Unit names that do not fit: Grade 4 "Statistics" has timetables and angles, Grade 3 "Length and Perimeter" has mass and fractions | Assessments | 2 units | read | medium | no | none |
| 26-11-09 | Feedback calls the Assessments page "Lessons list" | a grade's Assessments page | 7 grades | browser | small | no | 11-feedback-names-lessons-list.png |
| 26-11-10 | Minimal help keys have no Recommended action | minimal help | 56 of 56 | script | small | no | none |
| 26-11-11 | Not seen here: 10 strand questions take their board picture from GitHub, which this machine cannot reach | Addition A and B 7, 16, 19; Multiplication A and B 14, 21 | 10 | needs the live site | not judged | open them on the live site | none |

### Smaller things, and the full lists
**From helper G**
### 4.1 SERIOUS. Show me shows another question
- **On tests: 155 questions in about 137 papers.** Press Show me and the board shows a different question from the paper. In 62 the steps and the answer are also for the other question. In 93 the steps are for the right question but the words, and often the picture and the boxes, are for the wrong one.
- Domain Grade 2 Geometry, Version B, question 8. Paper: "Write the name of the shape" (a hexagon). Show me: "Draw 2 polygons. They have 9 sides in all", a shape with 9 numbered sides, and the word **hexagon** under it.
- Domain Grade 5 Geometry B, question 5: a bean plant graph with "London is 15 °C colder".
- Grade 1 Statistics post, question 2: "Dog is the most popular pet" next to a table of fruit.
- 10 of the 56 domain tests are hit, in 8 domains: G1 G, G2 G, G4 MD (A and B), G4 NF, G4 G, G5 NBT (A and B), G5 G, G5 NF.
- **In lessons: about 98 of 952.** The same cause. An Extra Practice ★★★ slide has the new open problem, but its Show me has the steps of the old one. In g2-draw-polygons the class sees 9 sides and says "6 sides is a hexagon". In g4-read-and-interpret-tables a problem on boys and girls ends with "Rami wins".
- **Why.** On 25 December, ★★★ problems took the place of old ones. The test help reads the lesson's problem by its number (`lessons/paper/paper.js`, lessonProblem), so it now finds the new one. The written steps (`lessons/steps-write`) for the last key, exit-1, were not changed. It is the same change that made the wrong lesson keys.
- **How counted.** A script opened the help of all 9,905 questions the way the site does and compared its words with the paper. All 102 that did not match were read; 77 problems were true. 10 test questions were opened: all 10 wrong. For lessons a script listed all 102 ★★★ slides that use the key exit-1. All 102 were read: the steps have another goal. 50 of the 102 were opened and played to the end: 48 wrong, 2 right (g1-find-a-quarter, k-find-a-part). So about 98 lessons.
- **Fix.** Give those questions their own help (the files already allow it), write new steps for those lessons, and add a test that compares the words.
- Full list: helpers/5-G-wrong-show-me.csv
- Shots: 11-show-me-9-sides-called-hexagon.png, 11-paper-same-question-hexagon.png, 11-show-me-wrong-table-and-question.png, 11-show-me-plant-graph-london-answer.png, 11-lesson-extra-g2-draw-polygons.png, 11-lesson-extra-g4-read-and-interpret-tables.png

### Others
| What | Where | Count | How counted | Size |
|---|---|---|---|---|
| Story problems print the sum, so the test only checks the calculation. "12 birds. 5 fly away. 12 − 5 = □" | Domain tests | 27 of about 43 | script, then read | medium |
| Same | Unit 54 of 204, quizzes 20 of 115, pathway quizzes 13 of 54, step checks 16 of 86 | 103 | script, then read | medium |
| A and B are not equal. G2 OA question 8: A gives both sums, B asks the student to choose. K Addition within 20 Essential: A has an empty number line, B prints the jumps | 2 seen | 2 | by eye, not counted site-wide | medium |
| Part 1 of the pre test has nothing to do with the unit: "Cut the rectangle" before Time, "Khadija says it is a square" before Converting units, "Name the shape" before Fractions B | g1-time, g2-time, g4-converting-units, g5-fractions-b, 3 pacings each | 4 units | read | medium |
| Unit name does not fit. G4 "Statistics" has timetables and missing angles. G3 "Length and Perimeter" has area, mass, liquid volume and fractions | 2 units | 2 | read | medium |
| The wrong standard on calendar, leap year and 24-hour clock questions (2.MD.C.7, 3.MD.A.1, 4.MD.A.2) | all kinds of test | about 60 | script | small |
| "80 ÷ 4" has the label for multiplying, 4.NBT.B.5 | G4 quiz week 4 and pathway quiz, 5 papers | 1 question | script | small |
| Sharing shown as groups of the wrong size: 32 pencils in 4 boxes. The last picture has 8 circles of 4 | Domain G3 OA B, 17, Show me | 1 seen | by eye | small |
| No place to write the answer | L shape areas and "Find the area of each part. Add." and strand Operations A3 | about 12 | script, then read | small |
| Last box stays empty: "The missing number is □" though 866 is filled in before it | Domain G4 OA A and B, 7 | 2 | by eye | small |
| The black "Next step, Key: →" label covers the "Why?" line while the mouse is on the button | Show me at 1366 | nearly every question | 76 runs | small |
| Help and Feedback cover the right end of the board toolbar (Guide, settings) | Viewer, On the board, 1366 | all tests | seen | medium |
| The same tool twice in Best tools ("Bar model", "Bar model") | Show me | 6 of 76 | script | small |
| On the board from the Assessments page: no Back button, and the title says "Week 3 quiz" with no topic | all | all | seen | small |
| Name in the viewer is cut, so Version A or B is not seen | long domain names | many | seen, not counted | small |
| "Assessment names" says a quiz has 4 questions. Quizzes have 1 to 8; 174 of 628 have 4 | F71 | 454 | script | small |
| The number on a unit row is only for the post test. G3 Place Value says 4, the pre test has 7 | F71 | unit rows | seen, checked in data | small |
| Two week numbers on a quiz, "Week 1" and "W05". "Week 1 quiz" is the title of up to 17 quizzes in PK4 | F77 | 590 of 628 titles repeat | script | small |
| "This lesson's sheet is a PDF only" at the top of a test in Sheet view, and no Show me there | board, Sheet | all tests | seen | small |
| "Type the remainder with r" on a Form box that wants a whole number | F81 | 10 boxes | script | small |
| Bar model too small to read | quiz-path-measurement-g4 week 5, 5 | 1 | by eye | small |
| Hard words: "always true, sometimes true, never true", "Explain" with no room | g3-time post, 1 and 2 | 1 test | by eye | small |
| "2 parts are bigger than 4 parts" (it means each part is bigger) | Explain G1 Geometry A key | 1 of 56 | read | small |
| Escape on a grade's Assessments page goes to Home, not to Assessments | F71 | 1 | pressed | small |

No math error was found on a printed test, an explain page or a Form answer.

**From helper H**
| What is wrong | Where | Count | How counted | Level | Picture |
|---|---|---|---|---|---|
| **Blank question on the board.** The slide shows only a tiny line and a broken picture. The student sees no question, no boxes. The board needs picture files that the publish step leaves out (publish.py drops lessons/tests/*/img). Paper is fine | Assessments, On the board and Key on the board. List below | 116 questions on 91 of 707 papers (domain 13 on 11, unit 66 on 56, step check 37 on 24) | all papers opened in a browser on the published copy, 5 looked at | **serious** | shots/11-board-blank-question.jpg |
| Kindergarten "within 20" unit test compares and orders only numbers under 10 (4, 3, 0 or "1 is less than 3"). The lessons Compare and Order numbers to 20 have no question in most forms | k-place-value-within-20, all pacings | 8 questions in 6 forms | script and read | medium | |
| Standards not tested with their full meaning | domain: 3.MD.A.2 no liquid volume; 5.NF.B.5 never times a fraction over 1; 1.OA.A.1 no compare story; K.MD.A no length; 4.NBT.B.6 no 4-digit number; 3.OA.D.8 Q13; 5.NF.B.3 Q12 | 7 | read | medium | |
| Wrong standard labels | g1-oa 4 (42 + 3) should be 1.NBT.C.4; g1-nbt 5 (9 + 50) should be 1.NBT.C.4; g3-oa 13; g5-nf 9A and 12. Strand Statistics 21 (mean) says 5.MD.B.2 and Geometry 20 (angles in a triangle) says 5.G.B.3: both are later than Grade 5 | 7 kinds | read | medium | |
| New stop rule can place a guesser too high | strand tests | about 1 in 4 or 5 of students who guess 3 in 10 right | model | medium | |
| No Recommended action, no Look again line | minimal help keys | 56 of 56 | script | small | |
| Table breaks over the page; often only 1 or 2 rows alone on the next page. In Geometry and Multiplication strand keys the heading "Start at" is on one page and its rows on the next | domain, unit, strand keys | 153 split, 66 with 1 or 2 rows alone, of 648 key files counted (537 are main keys); strand 4 of 16 | script | small | |
| Show answer covers the buttons Back a step, Next step, Start over | Key on the board, Chromebook size | seen in 1 of 1 opened | browser | small | shots/11-key-answer-covers-steps.png |
| Feedback names the wrong page ("Lessons list") | Assessments, one grade | 1 | browser | small | shots/11-feedback-names-lessons-list.png |
| Pressing Escape leaves the page and goes to Home, also when "Assessment names" is open | Assessments, one grade | 3 of 3 tries | browser | small | |
| Pressing "Assessments" in the top bar does nothing on a strand page. "All assessments" works | Assessments | 1 | browser | small | |
| Asks for 3 numbers, but the only boxes are for a division | quiz-path-counting-place-value-g3 week 1, Q6 | 1 | by eye | small | shots/11-pathway-quiz-no-place-to-write.png |
| Answer box touches or crosses the frame | strand Statistics B 5, B 18; Counting A 1, B 1, B 12 | 5 | by eye | small | |
| Question squeezed in a narrow column beside squared paper | g4-oa B 5, g4-md A 9, g5-g A 4, strand Operations B 16 | 4 | by eye | small | |

**Blank on the board:** domain-g1-oa/post Q3; domain-g1-nbt/post Q5; domain-g1-nbt/pre Q5; domain-g1-oa/pre Q3; domain-g3-g/pre Q5; domain-g4-oa/pre Q3; domain-g4-oa/post Q3,5; domain-g4-nf/post Q14; domain-g5-md/post Q1; domain-g5-nbt/pre Q7; domain-g5-nbt/post Q3,7; g1-addition-and-subtraction/essential-post Q5; g1-addition-and-subtraction/priority-post Q2,6; g1-addition-and-subtraction/essential-pre Q13; g1-addition-and-subtraction/priority-pre Q14; g1-addition-and-subtraction/standard-pre Q14; g1-addition-and-subtraction/standard-post Q2,6; g1-place-value/priority-post Q4; g1-place-value/standard-pre Q10; g1-place-value/standard-post Q4; g1-place-value/priority-pre Q10; g3-addition-and-subtraction/priority-post Q2; g3-shape/essential-pre Q9; g3-shape/priority-pre Q9; g3-shape/standard-pre Q9; g3-time/essential-pre Q6; g3-time/standard-post Q1; g3-time/priority-pre Q6; g4-decimals-tenths-and-hundredths/essential-post Q4; g4-decimals-tenths-and-hundredths/priority-post Q4; g4-decimals-tenths-and-hundredths/priority-pre Q9; g4-decimals-tenths-and-hundredths/essential-pre Q9; g4-decimals-tenths-and-hundredths/standard-pre Q9; g4-decimals-tenths-and-hundredths/standard-post Q4; g4-multiplication-and-division-a/essential-pre Q4,16,17; g4-multiplication-and-division-a/essential-post Q5,6; g4-multiplication-and-division-a/priority-post Q4; g4-multiplication-and-division-a/standard-post Q6; g4-multiplication-and-division-a/priority-pre Q4,16; g4-multiplication-and-division-a/standard-pre Q4,18; g4-operations-and-algebra/essential-post Q8; g4-operations-and-algebra/priority-post Q8; g4-operations-and-algebra/standard-post Q8; g4-place-value/essential-pre Q9; g4-place-value/essential-post Q1; g4-place-value/priority-post Q1; g4-place-value/standard-post Q1; g4-place-value/standard-pre Q9; g4-place-value/priority-pre Q9; g5-converting-units/priority-pre Q8; g5-converting-units/standard-pre Q8; g5-decimals/essential-post Q1,7; g5-decimals/essential-pre Q12; g5-decimals/priority-post Q2,6; g5-decimals/priority-pre Q13; g5-four-operations/priority-post Q2; g5-four-operations/essential-post Q2; g5-operations-and-algebra/priority-pre Q8; g5-operations-and-algebra/essential-pre Q8; g5-place-value/essential-pre Q14; g5-place-value/essential-post Q8; g5-operations-and-algebra/standard-pre Q8; g5-projects-taskmaster/standard-post Q6; g5-projects-taskmaster/standard-pre Q7,12; g5-shape/essential-pre Q4; g5-shape/priority-pre Q4; g5-shape/standard-pre Q4; rung-addition-subtraction-g1/rung-postb Q12; rung-addition-subtraction-g1/rung-pre Q10; rung-addition-subtraction-g3/rung-postb Q2,4,6; rung-addition-subtraction-g3/rung-pre Q1,3,5; rung-addition-subtraction-k/rung-postb Q9; rung-addition-subtraction-g4/rung-pre Q6; rung-counting-place-value-g1/rung-pre Q8; rung-counting-place-value-g5/rung-postb Q6; rung-counting-place-value-g5/rung-post Q6; rung-counting-place-value-g5/rung-pre Q6; rung-counting-place-value-k/rung-postb Q4; rung-geometry-g3/rung-post Q3; rung-geometry-g4/rung-pre Q4; rung-measurement-g3/rung-pre Q5; rung-measurement-g4/rung-pre Q6; rung-multiplication-division-operations-g3/rung-postb Q8; rung-multiplication-division-operations-g3/rung-pre Q6,7; rung-multiplication-division-operations-g4/rung-post Q7; rung-multiplication-division-operations-g4/rung-pre Q7,11,12,13,14; rung-multiplication-division-operations-g4/rung-postb Q7,8,13,14; rung-multiplication-division-operations-g5/rung-postb Q2,4; rung-multiplication-division-operations-g5/rung-pre Q1; rung-operations-algebra-g4/rung-postb Q6; rung-operations-algebra-g4/rung-pre Q5

**Domain B easier than A:** k-cc 7; k-md 7; g1-g 5; g1-md 3, 7; g1-oa 8; g2-g 6, 7, 8; g2-md 14; g2-nbt 14; g3-g 3; g3-md 3, 4, 6; g3-nf 7; g3-oa 1, 4, 12; g4-g 7, 9; g4-md 7, 9; g4-nbt 10; g4-nf 3, 4, 5, 6; g5-g 8; g5-md 2; g5-nbt 3, 6, 8; g5-nf 9, 11, 12; g5-oa 3, 7.
**B harder:** k-g 1, 2, 4; g1-g 6, 7; g1-md 1; g1-nbt 9; g1-oa 11; g2-nbt 9; g2-oa 3, 8; g3-g 2; g3-nbt 3; g3-oa 8, 10; g4-g 1, 3; g4-md 4; g4-nbt 7, 11; g4-nf 8, 10; g4-oa 1, 5; g5-g 3, 7; g5-md 4, 8; g5-nbt 2, 10, 11, 14; g5-nf 1, 2, 8.

## 7. Recommendations (new only)
| ID | Change | Helps | Impact | Size | Depends on | What could go wrong | Group |
|---|---|---|---|---|---|---|---|
| 26-11-R1 | Give the 155 test questions their own help, write new Steps for the about 98 lessons, and test that help and question have the same words | every teacher who uses Show me after a test | H | M | nothing | the help is packed: publish again | 1 Fix now |
| 26-11-R2 | Publish the 116 missing pictures, and open every paper on the published copy before going live | classes that use the board | H | S | nothing | a little more space (only those files) | 1 Fix now |
| 26-11-R3 | Take the sum off story problems in domain tests | all | H | M | nothing | paper, key, Form and help change together | 2 Quick win |
| 26-11-R4 | Correct the labels and the 4 pre-test starts | teachers | M | M | nothing | old reports differ | 2 Quick win |
| 26-11-R5 | "Explain page" link and a "This week" button on the grade page | teachers | M | S | nothing | nothing | 2 Quick win |
| 26-11-R6 | **Reteach page after a test** (large, below) | all classes | H | L | 26-11-R1, mockup first | must save no student names | 4 New addition |

### The large one in full
- **What:** after a test the teacher taps the questions most students missed. The site makes a 10 minute page: those questions, their Show me, and 2 new problems each.
- **Why a small fix is not enough:** the key names the lesson, but a teacher must still find the lesson, pick problems and print them.
- **Small first version:** Grade 3 domain tests.
- **Steps:** 1. Mockup. 2. Tap screen, nothing saved. 3. Take 2 problems from Mastery for each lesson. 4. Print and board view. 5. Other grades.
- **Rough usage (a guess):** first version about 1 million tokens, all tests 2 to 3 million.
- **We know it worked when:** Version B scores go up on the missed questions.
- **Files and storage:** very small. It uses problems that exist.

## 8. Remove, merge or simplify
- One name for the action table ("Recommended action", "What to do next").
- Say the two action sentences once above the table, not in each row.
- "Week 1" and "W05" on the same quiz: keep one.

## 9. Worth rethinking
- **Every standard in every domain test.** 57 standards on a form have one question. One question cannot judge a skill: keep "Look again" on all of them, or ask two.
- **"A corrected lesson corrects the test too."** This link is the cause of 26-11-01. A test should keep its own help.
