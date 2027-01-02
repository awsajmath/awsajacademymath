# Part 11: Assessments
Audited: main 5fffb4e9a (PR 408), 25 December. Audit only, nothing on the site changed.
Placement, versions and questions per skill are in **tests-work.md**. They are not repeated here.

**Short answer:** this is a full, clean set. Every test has paper, a board view, a key, and a way to assign it. The biggest gaps: the results do not always lead to a next step, and most skills get only one or two questions.

## 1. What was checked
**In full, by script**
- 9,086 questions in 1,528 student tests. Every test has a page, PDF, key and key PDF.
- The site's own key check and two answer box checks: 0 to correct.
- Which keys tell the teacher what to do next.
- Buttons with no name and keyboard focus on the assessment page, a strand page and the board view.

**By eye**
- 8 strand tests (Form A), 4 domain papers, 2 unit papers, 2 step checks, 2 weekly quizzes and 5 keys (some of these 23 are the same test with its key).
- In the browser: the Grade 3 assessment page, How this works, On the board, and the Assign window.

**Not checked**
- All questions were not solved again. All 3,785 different questions were solved fresh on 22 and 23 December, and 948 were corrected then.
- Signing in to Google, a real Google Form, and "With grades". They need a real account and class.
- Every PDF by eye.

## 2. Scores
| Area | Score | Reason | What makes it a 5 |
|---|---|---|---|
| Ease of use | 4 | One list in teaching order, with Paper, On the board, Key and Assign on every row | A next step after every test |
| Visual effectiveness | 4 | Large, clean papers with blue circled numbers. A few pictures give too much | Pictures that show the question, not the answer |
| Teaching power | 3 | Weekly quiz keys say what to do next. Domain, unit and strand keys do not | "What to do next" on every key |
| Curriculum coherence | 4 | Every domain standard is tested. Every question comes from a lesson that was taught | Fix wrong standard labels |
| Step by step explanations | 4 | Show me teaches each question after the test, and is off for students. Known from the 23 December work; I did not open it again | A few Show me windows checked per grade |
| ELL and SPED support | 4 | A read-aloud line for every question. Students may point, say or write | Clearer words in 11-04 |
| Math accuracy | 4 | No wrong key in the tests I opened, and key check at 0. Wrong standard labels on some questions | Labels match the skill |
| Thinking and talk | 3 | A few "Who is right?" questions. Most ask for one number | One explain question on every domain test |
| Accessibility | 4 | Every button has a name. Keyboard focus seen on 11 of 15 stops on the assessment page | Focus seen on every stop |

## 3. Strengths to copy
- The "What to do next" table on weekly quiz keys: what to do if a few miss it, and if most miss it.
- "Counts as right" on each key, with other ways to write the answer.
- Each key row links to the lesson that teaches the question.
- A read-aloud line that tells the teacher not to read out numbers that are only in the picture.
- Clear Required and Suggested labels.

## 4. Findings
Already being fixed in another thread, so not counted here: unclear quiz and assessment names.

| ID | What is wrong | Where | Count | How counted | Severity | Second look | Screenshot |
|---|---|---|---|---|---|---|---|
| 11-01 | The key has no "What to do next" table. The rows link to the lesson, but do not say when to reteach the class and when to help a few | all domain keys (56), strand keys (16) and unit keys (479). All 806 weekly quiz keys have it. Step check keys have their own rule | 551 keys | script | medium | no | |
| 11-02 | One skill is judged on 1 or 2 questions. Domain keys still ask for Secure, Developing or Not yet for each standard. With 1 question that is all or nothing | domain keys | 59 standards on a form have 1 question, 184 have 2 | script | medium | no | |
| 11-03 | The standard label is wrong. Adding and subtracting money is marked as two-step word problems (3.OA.D.8), so that standard is not tested by them | domain-g3-oa 13 and 14, Versions A and B | 4 questions. Not searched site-wide | by eye | medium | yes, confirmed | shots/11-domain-g3-oa-A.jpg |
| 11-04 | Hard to read or no place to answer | strand-addition-subtraction A 18 and 20 ("Find the money left: get QR 14,375 and QR 8,650, spend QR 16,000"); strand-operations-algebra A 3 (no answer place) | 3 in 168 strand questions read | by eye | small | no | |
| 11-05 | Assign sends the whole strand test, all 21 questions, to every student. The stop rule cannot work for a student alone | Assign window, strand tests | 16 forms | browser | medium | no | shots/11-assign.png |
| 11-06 | The Multiplication strand test does not ask what equal groups mean in Grade 3. The Fractions test has no percentage question | strand tests, Form A | 2 of 8 strands | by eye | small | no | |
| 11-07 | Some tests are too short to say much | 4 unit forms with 2 questions, 6 quizzes with 1 | 10 | script | small | no | |

See tests-work.md for: placement (TW-01, TW-02), pictures that give the answer (TW-03), lower grade questions (TW-04), repeats (TW-05), and versions that are not equal (TW-06).

## 5. Recommendations
| ID | Change | Helps | Impact | Size | Depends on | What could go wrong | Group |
|---|---|---|---|---|---|---|---|
| 11-R1 | **Guided strand assessment** (large, below) | all teachers, students far behind | H | L | the owner's yes, mockup first. TW-R1 first | must not save student results | 4 New addition |
| 11-R2 | Put the weekly quiz "What to do next" table on every domain, unit and strand key | teachers | H | M | none | keys grow by about one page | 2 Quick win |
| 11-R3 | On domain keys, say "look again" when a standard has 1 question, not Secure or Not yet | teachers | M | S | none | none | 2 Quick win |
| 11-R4 | Check every standard label against what the question asks | teachers who report by standard | M | M | none | reports made before will differ | 3 Bigger improvement |
| 11-R5 | Reword the 3 hard questions | ELL students | M | S | none | change paper, key, Form and picture together | 1 Fix now |
| 11-R6 | Add one "explain" question to each domain test, with a sample answer on the key | thinking and talk | M | M | none | takes longer to mark | 3 Bigger improvement |

### 11-R1 Guided strand assessment (Large)
- **What:** a board view that shows one question at a time. The teacher taps Right or Not yet. The page chooses the next grade up or down, stops at the right time, and shows the starting grade and first lesson. Nothing is saved.
- **Why a small fix is not enough:** a paper rule can be reworded, but the teacher must still count, turn pages and decide. Everyone also starts with PK4 questions.
- **Small first version:** Multiplication and Division, Form A, using the 21 questions that exist.
- **Steps:** 1. Mockup for the owner. 2. Agree the start grade and stop rule. 3. Build it for one strand. 4. Test it with made-up students. 5. Add the other 7 strands and Form B. 6. Write more questions where one grade needs a fourth.
- **Rough usage (a guess):** first version about one medium job. All strands and new questions about 3 more.
- **How we know it worked:** in the made-up results, fewer than 1 in 100 secure students start 3 grades too low, and most students need fewer questions.
- **Files and storage:** very small. One page and the questions that exist.

## 6. Remove, merge or simplify
- Unit tests with 2 questions: merge with the next unit, or use the weekly quiz.
- Weekly quizzes with 1 question: merge with the next week.
- The strand key tells teachers to enter every paper copy in the Google Form. Make that optional.

## 7. Worth rethinking
- **Giving the strand test again each time a strand starts.** On Standard, Grade 4 and Grade 5 give the Fractions strand test 3 times, and Kindergarten gives Counting 4 times in 9 weeks. There are only 2 forms, so students see the same questions again. Give it once, then use the step checks, or write a Form C.
