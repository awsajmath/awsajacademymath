# Do the tests work? (second audit)
Audited: main 9e7dcfd9d, 26 December 2026, on the published copy. Audit only, nothing on the site changed. Made by a team of helpers; the thread opened a sample again itself. Full notes: helpers/5-H, 5-G. Where a number here and in the helper notes differ, this file is right (it has the second look).

**Short answer:** yes, better than before. Placement no longer sends secure students far too low, repeats are gone, and no wrong answer was found. Still open: a student who guesses may now start too high, some strand questions are too easy for their grade, and about 1 in 5 pairs of Version A and B are not equally hard.

## 1. What was checked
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

## 2. Results
| Question | 25 December | Now |
|---|---|---|
| Secure Grade 5 students placed 3 or more grades too low (10% slips) | 10.8% | 0.3% |
| Students who guess 3 in 10 right, placed 2 or more grades too high | about 4% | 20 to 25% (Grades 3 and 4) |
| Strand questions a Grade 5 student answers | 14 to 20 | 20 to 21 |
| Strand pictures that give the answer | 14 of 72 | 0 of those 14; 1 other (Multiplication 8, both forms) |
| Same question in two versions | 75 | 0 on paper (1 in step checks by a looser count) |
| Domain standards with 1 question on a form (each code counted) | 59 of 291 | 57 of 332, counted again by the thread. Helper H's note says 11: that count is wrong or uses another rule, do not use it |
| Domain A and B pairs that are equal | not counted | 257 of 330. B is easier in 38, harder in 35 |
| Wrong answers found | 0 | 0 |
| Lower grade questions in strand tests | 9 grade parts | the same 9 parts, 20 questions |

The placement numbers are a model with 20,000 made-up students a case, not real students.

## 3. Old findings and recommendations
Read with this change: 11-02 and 11-R3 are PARTLY fixed (57 standards still have 1 question; 15 of 56 keys say Look again).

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

## 4. Features and models

Scores in order: ease, visual, teaching, coherence, steps, ELL and SPED, accuracy, talk, accessibility.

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

## 5. New findings
| ID | What is wrong | Where | Count | How counted | Severity | Second look |
|---|---|---|---|---|---|---|
| 26-TW-01 | The new stop rule can place a guesser too high: one lucky pass now forgives a missed grade | strand tests | about 1 in 4 or 5 of students who guess 3 in 10 | model | medium | no |
| 26-TW-02 | Kindergarten "within 20" unit test compares and orders only numbers under 10 | k-place-value-within-20 | 8 questions, 6 forms | script, read | medium | no |
| 26-TW-03 | Standards tested only in part: 3.MD.A.2 (no liquid volume), 5.NF.B.5, 1.OA.A.1 (no compare story), K.MD.A (no length), 4.NBT.B.6 (no 4-digit number), 3.OA.D.8 question 13, 5.NF.B.3 question 12. the owner's rule: a domain test leaves nothing out | domain tests | 7 | read | medium | no |
| 26-TW-04 | A and B are not equally hard | domain tests, list in helpers/5-H.md | 73 of 330 pairs | read by one person | medium | no |
| 26-TW-05 | Blank questions on the board, see 26-11-03 | | 116 | | serious | yes |

## 6. Recommendations (new only)
| ID | Change | Helps | Impact | Size | Depends on | What could go wrong | Group |
|---|---|---|---|---|---|---|---|
| 26-TW-R1 | One line on the key: "Missed a grade, then passed the next with only 2 of 3? Look at the missed grade again." | students who guess | M | S | the owner's yes, it is his rule | one more line to read | 2 Quick win |
| 26-TW-R2 | Swap the 20 strand questions that are below their grade | all placed students | H | M | nothing | both forms and keys change together | 2 Quick win |
| 26-TW-R3 | Add the missing parts of 7 standards and the Kindergarten numbers to 20 | Kindergarten to Grade 5 | M | M | nothing | longer tests | 2 Quick win |
| 26-TW-R4 | Make the 73 pairs equal, those where B helps more first | anyone who uses B as the retake | M | M | nothing | nothing | 3 Bigger improvement |

**Large idea: start near the student's grade.** Every student starts with PK4 counting and most answer 18 to 21 questions. Start 2 grades below, and go down only if a grade is missed. Why a small fix is not enough: the paper is one long list from PK4. Small first version: a "Start here" mark for each grade on the Multiplication paper, used with one class. Steps: 1. Card for the owner. 2. Model the rule. 3. Marks on 16 papers and keys. Rough usage (a guess): under 1 million tokens. We know it worked when the placement stays the same with about half the questions. Files: 32 PDFs replaced, none added.

## 7. Worth rethinking
- **Small:** publish the missing pictures, or draw the question from the paper. Add a check that opens every paper on the published copy and fails on a blank slide. Put the stop rule in the board guide. Say the 2 action sentences once above the table.
- **Large:** let the strand test start 2 grades below the student and go down only if needed. Most students now answer 18 to 21 questions, starting with counting strawberries.
- **Remove or merge:** the 20 lower grade questions (9 grade parts) in the strand tests; swap them for questions of the right grade.
- **Rule worth rethinking:** "more than 2 grades below" cannot show a need in Kindergarten and Grade 1, and almost never in Grade 2.
