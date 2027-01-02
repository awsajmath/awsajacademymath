# Assessment papers and keys (part 11, helper tst1)
Version audited: 6b2c26af. Features F72, F73, F74, F75, F76, F79, F116. Changes 499, 525, 530, 550, 559, 565.

## Result for each feature
| Feature | Result | Why |
|---|---|---|
| F72 Strand assessments A and B | Works with a fault | All answers I solved are right. 4 questions are above Grade 5. 2 triangle pictures do not match their labels. |
| F73 Unit tests, before and after | Works with a fault | Answers and times are right. 6 Grade 5 keys hide one answer. 8 online questions mark a right answer wrong. |
| F74 Domain tests A and B | Works | 5 papers solved by eye with no wrong answer. Small layout faults only. |
| F75 Minimal help domain tests | Works | 2 papers solved by eye, 37 questions, no wrong answer. The lines to measure print at the right length. |
| F76 Explain pages | Works | 3 keys and 1 student page read. The marks 0, 1 and 2 cover every reply once. |
| F79 Recommended action tables | Works | Every scored question is in its table exactly once, in all 536 unit and domain keys. |
| F116 Keys made right, whole answer | Works with a fault | The whole answer is in the key table. The hidden answer in 6 Grade 5 keys is left over. |

## Result for each change
| Change | Result | Why |
|---|---|---|
| 550 decimal label off its bracket | Works | Seen on the Grade 5 Decimals Essential pre-assessment, question 18. The 0.2 and 0.3 labels are clear of their brackets. The second paper is a weekly quiz. I did not open it. |
| 565 time and whole answer | Works | The time covers Part 1 and Part 2 on all 268 pre-assessments, and the printed key says the same time as the data. |
| 559 Grade 3 strand test first | Works with a fault | The calendar is right in all three pacings. The lesson timeline is right for Standard only. See fault 1. |
| 525 new Priority lessons | Works here | Every Priority paper has a key, a time and a full action table. The lessons were not opened by me. |
| 499 answer keys | Not checked here | This change was mostly lesson keys. The unit and domain keys I tested are right. |
| 530 smaller capacity help | Not checked | Show me on test questions was not opened. |

## Scores (1 to 5)
These are for the papers and keys as one area.
| Area | Score | Reason |
|---|---|---|
| Ease | 4 | One layout everywhere, clear Part 1 and Part 2, times given. Keys are long (up to 16 pages). |
| Visual | 4 | Clean and large. A few key marks are cut or hidden. |
| Teaching | 4 | Each question names its lesson, and the action table says what to do next. |
| Coherence | 4 | Before and after papers match in lessons and in number of questions in 245 of 268 pairs. The timeline does not match the calendar. |
| Steps | Not scored | On-screen steps and Show me on test questions were not opened. |
| ELL and SPED | 4 | Short sentences, pictures, read-aloud lines, sentence frames. Some strand questions use words that are not taught at that grade (mean). |
| Accuracy | 4 | No wrong printed key found. Two false pictures and 8 online keys keep it from 5. |
| Talk | 4 | Explain pages ask for a drawing and a reason, and a spoken answer counts. Other papers have little talk, which is normal for a test. |
| Accessibility | 3 | See the note below. Judged on the files only, not with a screen reader. |

Accessibility note: the four PDF files I tested (one unit, one domain, one strand, one minimal help) have no reading tags, and almost none of the pictures in the web copies of three papers have a text label (2 of 58). A screen reader would miss them. Print is large and dark. Read-aloud lines help a teacher, not a student working alone.

## Faults
1. **Medium. The lesson timeline puts the strand test after the strand's first lessons.** Place: home/sequence.json, which feeds the timeline under each lesson. Grade 3 Multiplication and Division: Standard is right. In Priority and in Essential the test comes after 2 lessons (Multiplication: equal groups; Introduce the multiplication symbol). The calendar (home/calendar.js and the assessment sequence) puts it first in all three. Count: 22 cases where the first strand test of a grade comes after the first lesson of that strand (Standard 4, Priority 11, Essential 7), by comparing positions in the timeline list, with each lesson's strand taken from its unit. The same check on the assessment sequence gave 111 right and 0 late from Kindergarten to Grade 5. In the same file the Grade 3 Base Ten domain test (week 16) sits among week 4 lessons in all three pacings. I read the data. I did not open the timeline on screen.
2. **Serious, online form only. A right answer is marked wrong.** Place: Grade 4 Decimals (tenths and hundredths). "Write as a fraction" shows two parts (6 hundredths and 55 hundredths) but has one answer box, and only 55/100 is accepted. A student who types 6/100, or both, is marked wrong. "Write as a decimal or a fraction" has the same fault (only 19/100 is accepted). Count: 8 questions in 6 papers, found by running the site's own form code on every unit, domain and strand paper and then reading the questions where the number of blanks and answers differ. The printed paper and key are right.
3. **Medium. The key hides an answer.** Place: Grade 5 Decimals, "Subtract in columns" (3.15 before, 3.95 after). The red answer is behind the Ones heading and the answer boxes are empty. Count: 6 keys (before and after, three pacings), by a search of every key for red answers that sit under another shape. The same question on the Grade 5 domain test is right. The answer is also in the key table.
4. **Medium. Strand questions above Grade 5.** Geometry, Grade 5 section: "Find the missing angle in the triangle" (Common Core Grade 8, marked 5.G.B.3). Statistics, Grade 5 section: "Find the mean" (Common Core Grade 6, marked 5.MD.B.2). Count: 4 (Forms A and B of each). A Grade 5 student can lose 1 of 3 points for work not in the grade.
5. **Medium. The triangle picture does not match its labels.** Geometry strand, Grade 3 section, question 15. Form B says 4, 6 and 9 cm, but the 6 cm and 9 cm sides are drawn the same length. Form A says 5, 6 and 8 cm with the same drawing. The answer is scalene. The picture looks isosceles. Count: 2.
6. **Small. Some before and after papers do not match fully.** Count: 268 pairs compared by script. In 15 pairs at least one question comes from a different lesson (example: Kindergarten Place Value within 20). In 8 other pairs the before paper has 1 or 2 more questions than the after paper: Kindergarten Shape (9 and 7, 7 and 5, 10 and 8), Grade 1 Shape (Standard and Priority) and Grade 4 Operations and Algebra (all three). Use the percentage, not the raw score, to compare them.
7. **Small. The same question twice in one paper.** Grade 1 Place Value, Standard, before: "Count the cubes" has the answer 16 in questions 7 and 9. After: 26 twice. Pre-K Addition, after: "how many were added" is 3 twice, in three pacings.
8. **Small. The lowest band has two names.** Unit and other keys say "Beginning". Domain keys say "Not Yet". Count: 56 domain keys.
9. **Small. Cut or loose key marks.** Rings around A and C are cut at the bottom (Grade 3 Measurement domain A question 2, Grade 4 Geometry domain A question 1). "7 1/2" runs out of its box (Grade 3 Measurement domain A question 9). Seen on contact sheets, not counted elsewhere.

## How it was checked
- By script: 552 papers, 5,316 questions (4,549 different ones). Every question has an answer in the data. Every answer was found in its printed key, except 4 where the script could not match a fraction sign. Every paper and key file exists.
- 792 different questions were solved by script from their own numbers. Another 195 had the working in the answer checked. None was wrong after I looked at each flag.
- I read the question and answer lines of the rest that carry numbers, from Grade 1 to Grade 5 and the strand tests, and the Kindergarten and Pre-K lines with 4 or more digits. No wrong answer was found. A line that needs its picture could only be checked for sense.
- By eye, with pictures: 5 domain keys (Grade 1 Base Ten A, Grade 2 Measurement B, Grade 3 Measurement A, Grade 4 Geometry A, Grade 5 Measurement B), 7 unit keys (Pre-K Sharing, Kindergarten Place Value within 100, Grade 1 Place Value, Grade 2 Time, Grade 3 Statistics, Grade 4 Statistics, Grade 5 Decimals), 3 strand keys (Measurement A, Geometry B, Statistics A), 2 minimal help keys and 3 explain keys.
- Score bands are 80% or more, 50% or more, and below, so each score has one band. Strand results are 0 or 1 (missed) and 2 or 3 (passed), so each score has one result.

## Not checked
- The pictures of the other papers, so a wrong picture there would not be found.
- Papers on the screen, Show me, steps and tools on test questions, and real Google Forms.
- Weekly quizzes, step checks and the domain tests of Kindergarten by eye.
- The other 54 minimal help papers and the other explain pages were not solved.
- Whether each lesson named in an action table has a Short lesson with a Review part.
