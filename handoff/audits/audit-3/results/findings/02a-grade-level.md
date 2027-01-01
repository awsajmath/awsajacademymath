# Part 2a. Grade level pathway: Pre-K, Kindergarten, Grade 1 (Audit 3.0, working version)
Version 49675a306. Reader 1. Lesson averages come later. Scores of old audits were not opened.

## 1. What was checked
- By script, in full: the 9 calendars (3 grades, 3 pacings) in index.html, home/sequence.json, home/calendar.js. Titles of weeks 1 to 39 (weeks 15 to 38 for K and Grade 1 closely) were read one by one.
- By eye in the browser at 1920 x 1080: the grade pages of Pre-K, K and Grade 1 (Standard), and the last blocks of the year.
- Review days: 8 of 58 read as text (K 1, 9, 16, 22; Grade 1 6, 14, 27, 35), 64 problems solved.
- Sheets: page 1 of 10 Grade 1 lessons and page 6 of Describe turns.
- Not checked: Priority and Essential on screen, 1366 x 768, unit tests question by question.

## 2. Scores (working)
| Grade | Ease | Teaching | Coherence | ELL and SPED | Accuracy | Why | What makes it a 5 |
|---|---|---|---|---|---|---|---|
| Pre-K | 3 | 4 | 3 | 4 | 3 | Order is sound, but the grade page puts the end of the year on days with no school, and My Teaching shows other days | One set of dates, no lesson after 24 June |
| K | 4 | 4 | 4 | 4 | 5 | Every standard is taught before its test on all pacings; days match lessons. The last 3 weeks are an empty block | Something to teach or a clear 'review' note in weeks 36 to 38 |
| Grade 1 | 4 | 4 | 4 | 4 | 5 | Every standard is taught before its test. Time lessons are out of order and come before their own pre-assessment | Hours before half hours, pre-assessment first |
Visual, Steps, Talk, Accessibility: not judged in this part.

## 3. Old findings, opened again
| ID | Now | What was seen |
|---|---|---|
| A17 Pre-K week 39 | **Partly** | home/calendar.js (My Teaching) now ends 24 June with every block. The grade page still dates lessons 27 June, 29 June and 1 July (year ends 24 June). Weeks 14, 15 and 38 still have no lesson |
| A10 Guide of another problem, 8 rows of these grades | Fixed (8 of 8 as text) | g1-compare-number-sentences 24, g1-describe-movement 27, k-the-number-line-to-100 20, k-count-from-50-to-100 20, k-tell-the-time-to-the-hour 21, g1-10-more-10-less 13, g1-estimate-numbers-on-a-number-line 23, g1-10s-on-the-number-line-to-100 21. Class echo of the last three was not opened |
| A11 answers printed on 14 student problems | Fixed | Page 1 of 10 sheets looked at: no answer shows |
| B2 g1-describe-turns exit arc | Fixed on the sheet | Quarter arc |
| B3 g1-multiplication-sentences 14, pk-select-shapes 14 | Fixed | Text |
| B5 answers slides that ask about a replaced problem | Fixed, 13 of 13 of these grades | Text |
| B12 K.G.B.4 on Essential | Fixed | 'Count sides on 2D shapes' (week 21) and 'Find 2-D shapes within 3-D shapes' (week 22) |
| B10 strand assessment after the first lessons | Partly | Sequence is right. On the K Priority calendar 2 adding lessons come in weeks 22 and 23, the strand assessment in week 25 |
| B18 K number cards | Printed again 28 Dec for the 5 medium lessons; the sets were not compared with the questions | |
| C1, C2, C3 | Fixed | 'cuboid' is only in tool settings; 'pour each into the same glass'; title 'Tell time to the next hour' |
| D4 'find 2 ways' Steps that stop at one | Fixed in 173 of 184 (script). The other 11 mostly give all ways | |
| D38 Priority lessons after their test (Grade 1: 4) | Owner kept the order. Count in 3s, Find the whole, Recognize three quarters, Compare objects are still in weeks 36 and 37 | No standard is first taught after its test |
| D39 Grade 1 Essential, 11 empty weeks | Fixed | Every week from 15 to 38 has a lesson or a test, but week 24 (1 day) |
| E22 'QR 20 note' | Fixed | |

## 4. Features
- F20 Essential lists: works. All 22 K and 21 Grade 1 standards on all 3 pacings.
- F21 Added lessons: works.
- F110 Assessment days: works with a fault (Time pre-assessment, K Priority strand assessment).
- F118 Mixed review days: they are on no calendar now (owner's plan). The 58 days open only from search. 64 of 64 answers read are right.
- F130 January calendar: works with a fault (Pre-K dates, empty K block).
- F131 Review days: words and answers read are right; not opened on screen.

## 5. Strengths to copy
- K and Grade 1: each domain is one block, the domain assessment is on its own day, and Day 2 rows are marked on the page.

## 6. New findings
| ID | What | Where | Count | How counted | Size |
|---|---|---|---|---|---|
| 3-02a-01 | The grade page dates the last Pre-K lessons after the last school day: 'Visualize, build and map 27 May to 27 Jun', 'Make connections 29 Jun to 1 Jul'. home/calendar.js ends them 17 June and 24 June, so 2 pages of the site give 2 dates | Grade level, PK4, D17 and D18 | 3 lessons Standard, 3 Priority, 2 Essential | script and screen | serious |
| 3-02a-02 | Pre-K: 3 lessons on 1 school day (week 24: Explore even and odd, Recognize and name 3-D shapes, Find 2-D shapes within 3-D shapes) and 4 lessons in 3 days (week 27), while weeks 14, 15, 38 have none | PK Standard and Priority; Essential week 24 has 2 in 1 day | 5 weeks over 3 pacings | script | medium |
| 3-02a-03 | An empty domain tile: 'Enrichment lessons, 6 Jun to 24 Jun, 0 lessons'. It opens an empty list. 15 school days with nothing said | Kindergarten, all pacings | 1 tile | screen | medium |
| 3-02a-04 | 'Tell the time to the half hour' comes before 'Tell the time to the hour' | Grade 1 weeks 17 and 18, Standard and Priority | 2 pacings | script | medium |
| 3-02a-05 | The Time pre-assessment (week 19) comes after 3 Time lessons, and the Length post-assessment comes after them too | Grade 1 Standard | 1 | script | medium |
| 3-02a-06 | 'Introduce parts and wholes' and 'Part-whole model' are in weeks 22 and 23, before the required Addition strand assessment in week 25 | K Priority | 1 | script | medium |
| 3-02a-07 | Three Kindergarten lessons (Count from 50 to 100, half and quarter of an object) are 'New lesson' for Grade 1 in June, after harder Grade 1 lessons on the same skill | Grade 1 weeks 36 to 38 | 3 or 4 | script | small |
| 3-02a-08 | On the sheet the Check problems print 6, 5, 7 | g1-count-money-notes-and-coins page 1 | 1 seen of 10 | sheet | small |

## 9. Worth rethinking
- Hours before half hours in Grade 1. The owner keeps the lesson order, so this is a question, not a change.
