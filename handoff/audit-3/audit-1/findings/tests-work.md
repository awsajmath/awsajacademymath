# Do the tests work?
Audited: main 5fffb4e9a (PR 408), 25 December. Audit only, nothing on the site changed.

**Short answer:** the tests are complete, clean and well keyed. They are weaker as measuring tools. The placement rule sends some secure students too low, some pictures give the answer, and most skills are asked only once or twice.

## 1. What was checked
**In full, by script**
- All 9,086 test questions counted by test, grade, skill and version: strand 336, domain 600, unit 2,894, step check 1,398, grade quizzes 2,714, pathway quizzes 1,144.
- Version A against B, and Before against After: same number of questions, same lessons, same standards, and exact repeats (words and picture).
- All 1,528 test pages have their PDF, key page and key PDF. None missing.
- The site's own key check (`fix_test_keys.py --check`) and two answer box checks: 0 to correct.
- The placement rule: 20,000 made-up students per case, then worked out exactly by a second reviewer. Same result.

**Looked at by eye:** all 8 strand tests (Form A, 168 questions), and 12 more tests, keys or quizzes.

**Not checked**
- I did not solve all questions again. All 3,785 different questions were solved fresh on 22 and 23 December.
- Real students. The placement numbers are a model: they assume careless slips happen at random.
- Google Form sign-in and "With grades". These need a real account and a real class.

## 2. Results

### Does the placement rule work?
Rule on the paper: 3 questions a grade, pass with 2, stop after the first grade with 0 or 1 right, start there.

Share of students who are secure in every grade below their own, but are placed **3 or more grades too low**:

| Careless slips | Grade 3 | Grade 4 | Grade 5 | With "stop after 2 missed grades in a row" |
|---|---|---|---|---|
| 5% of questions | 1.5% | 2.2% | 2.9% | near 0 |
| 10% of questions | 5.5% | 8.2% | 10.8% | under 0.5% |
| 20% of questions | 20% | 28% | 35% | up to 4% |

- A Grade 5 student passes six gates in a row. One bad gate stops the test. This is why older students are hit most.
- Students can also land too high. With 10% slips about 25% to 47% land one grade too high, because the grade has only 3 questions and many have 2 choices.
- The strand page and home page say to use judgement. The keys do not: none of the 16 strand keys mentions it. The Geometry key says "Stop after this grade if 0 or 1 are right" at every grade.
- the owner's rule is "more than 2 years behind AND cannot access grade level". The test can only show the first half. It also cannot show it for K and Grade 1, because PK4 is the lowest grade. A Grade 2 student qualifies only by failing PK4.

### Does the step check exit rule work?
80% overall and at least 1 of 2 on every key skill. Chance of passing:

| How often the student gets a question right | 3 skills | 5 skills | 7 skills |
|---|---|---|---|
| 95% | 97% | 98% | 96% |
| 90% | 89% | 91% | 82% |
| 80% | 65% | 64% | 43% |
| 60% | 24% | 15% | 3% |

This rule works well. Strong students pass and weak students do not.

### Are versions A and B equal?
| Test | Pairs | Same number of questions | Same lessons | Exact repeats |
|---|---|---|---|---|
| Strand Form A and B | 8 | 8 | 4 | 0 of 168 |
| Domain A and B | 28 | 28 | 25 | 9 of 300 |
| Unit pre and post | 239 | 231 | 209 | 36 of 1,442 |
| Step check Before and After A | 57 | about all | about all | 30 of 466 |
| Step check After A and After B | 57 | about all | about all | 0 of 466 |

- Same skills: yes, nearly always.
- Same difficulty: not always. In the Grade 3 Operations domain test, B gives more help than A in questions 1, 3, 4, 12 and 14 (B4 is already shared out, B12 is already split). B is harder in 5, 8 and 10. Question 9 is the same in both.

### Are there enough questions per skill?
- Domain tests, questions for each standard: 1 question 59 times, 2 questions 184 times, 3 questions 30 times, 4 or more 18 times. No standard is missing.
- Unit tests: 1,756 lessons are asked once, 503 twice, 44 three times.
- 4 unit test forms have only 2 questions. 6 weekly quizzes have only 1.
- So a total score can be trusted more than a score for one skill.

## 3. Findings
| ID | What is wrong | Where | Count | How counted | Severity | Second look | Screenshot |
|---|---|---|---|---|---|---|---|
| TW-01 | One bad grade stops the strand test, so some secure students start 3 or more grades too low | all strand tests | 8 strands, 16 forms | model, then exact working | medium (the page asks for judgement) | yes, confirmed | shots/w2-strand.png |
| TW-02 | The key does not say to use judgement, but the page does | strand keys | 16 of 16 | read by script | medium | yes, confirmed | |
| TW-03 | The picture gives the answer or prints the method, so a pass may not show the skill | strand Form A, Grades 3 to 5. Fractions 13, 14, 16, 17, 19, 21; Counting 14, 17, 20, 21; Measurement 14, 16, 17; Operations 18 | 14 of 72 (my first count was 28; 12 are only helpful pictures) | by eye, two people | serious for Fractions, medium elsewhere | yes, corrected | shots/11-strand-fractions-A.jpg |
| TW-04 | A grade section holds questions from a lower grade | Addition and Subtraction Grade 5: 19 and 20 are Grade 4 skills in both forms. Also some in Grade 4, Counting G3, Fractions G5, Geometry G1 and G2, Statistics G2 and G4, Operations G1 | 9 of 56 grade sections | standard codes | medium | yes, for Addition and Subtraction | |
| TW-05 | The same question before and after, so growth may be memory | worst: g4-multiplication-and-division-b, Priority and Essential, 2 of 2 the same; Geometry PK4 step check 5 of 8; domain-k-nbt 2 of 8 | 75 repeats (9 domain, 36 unit, 30 step check) | words and picture | medium | yes, for the worst one | |
| TW-06 | Version B gives more help than Version A | domain-g3-oa 1, 3, 4, 12, 14 | seen in 1 of 1 pair compared closely. Not counted site-wide | by eye | medium | yes, confirmed | shots/11-domain-g3-oa-A.jpg, -B.jpg |
| TW-07 | The note in the test list describes an old rule (start 3 grades below, stop after 2 missed in a row) | lessons/tests/index.json | 1 | read | small | no | |

## 4. Recommendations
| ID | Change | Helps | Impact | Size | Depends on | What could go wrong | Group |
|---|---|---|---|---|---|---|---|
| TW-R1 | Change the stop rule to "stop after 2 missed grades in a row. Start at the lowest missed grade, unless the next grade was passed." Put the same words on the page, paper and key | students placed too low, teachers | H | S | the owner's yes, it is his rule | a few more questions for some students | 1 Fix now |
| TW-R2 | Add one line to every strand key: "This is a guide. Ask: can they access grade level work?" | teachers holding only the key | M | S | none | none | 1 Fix now |
| TW-R3 | Swap the 14 questions so the picture does not give the answer. Start with Fractions. Check Form B and the other tests the same way | teachers choosing a start | H | M | none | the picture must still help ELL students read the question | 1 Fix now |
| TW-R4 | Swap the 75 repeated questions for new ones | anyone measuring growth | M | M | none | keys, Forms and pictures must change together | 2 Quick win |
| TW-R5 | Compare every domain Version A and B question by question for help given | teachers using B as the retake | M | M | none | none | 3 Bigger improvement |

The Large idea for tests is 11-R1 in 11-assessments.md.

## 5. Worth rethinking
- **Everyone starts at PK4.** A secure Grade 5 student counts strawberries first and needs all 21 questions. Starting 2 grades below, and going down only if needed, saves time and feels more respectful. It also removes several of the gates that cause TW-01.
- **The Intervention rule in K, Grade 1 and Grade 2.** A student cannot be more than 2 years behind on a test that starts at PK4, except by failing PK4 in Grade 2. A different sign may be needed for young students.
