# Whole site: the challenge problems (third audit, all grades; working version)
## Short answer
**They are right.** Of 60 challenge problems read and solved by eye, 59 keys are right and 1 is incomplete. Of 2,545 equations in keys checked by script, none is wrong. Most are open; about 35 to 40 lesson parts have only closed ones.
## 1 What was checked
- By script, all 952 lessons: 2,534 slides with ★★★. Present in You Do, present in Extra Practice, open or closed by the words, 2,545 equations in the answers.
- By hand: about 330 keys in Grades 2 to 5 that say "find all" or "only N ways". All counts are right (one lesson, g5-short-division 27, was fixed to 4 ways).
- By eye and solved: 60 slides (6 in PK, 9 in each other grade), picked by script, and every ★★★ in the lessons I read (see lessons/reader3.jsonl).
- I had opened the old challenge.md before I wrote this score.
## 2 Numbers
| | Number |
|---|---|
| Lessons with ★★★ in You Do | 945 of 952 |
| Lessons with ★★★ in Extra Practice | 951 of 952 |
| Lesson parts with ★★★ | 1,896 |
| Parts with no open problem, by script | 75; about half of these are open when read, so 35 to 40 |
| Wrong equations | 0 (121 flags, all false alarms or a planned mistake of a character) |
| Keys right, read by eye | 59 of 60 |
## 3 Score
Challenge problems: 4 (old 4). Right, short, with empty lines for each way. Not 5: some lessons have only a closed one, and 1 key turns away a right answer.
## 4 Old findings
| Item | Now | Seen |
|---|---|---|
| g5-short-division 27 number of ways | fixed | text |
| g5-multiply-decimals-by-decimals 15 | partly | Says "There are 4 ways", but asks "Find all the ways" with 3 lines |
| g5-area-of-a-triangle-counting-squares 27, g3-number-lines-with-mixed-numbers 18 | text right; picture still to look at | text |
| 7 lessons with no ★★★ in You Do | not fixed | script, list in fast-finishers.md |
## 5 New findings
| ID | What | Where | Right | Count | How | Severity |
|---|---|---|---|---|---|---|
| 27-C-01 | (3, 1) and (3, 3) are 2 vertices of a square. The key gives only (1, 1), (1, 3) and (5, 1), (5, 3). A student who draws the turned square is marked wrong | g3-draw-2-d-shapes-on-a-grid 17 | Add "(2, 2) and (4, 2) is right too" | 1 | large | medium |
| 27-C-02 | Only closed ★★★ | for example k-recognise-coins 17, k-recognise-numbers-as-words 28 to 30, k-compare-volume 27, g2-compare-capacity 25, g2-partition-numbers-to-1000 26, g4-compare-and-order-numbers-to-100000 28, g5-1-step-function-machines 25 | Ask for a second way or for "why" | 35 to 40 lesson parts | script, half read | small |
| 27-C-03 | ★★★ but no harder than ★★ | g5-fraction-of-an-amount 24, g5-introduction-to-long-division 22 | | 2 of 60 | read | small |
| 27-C-04 | "Draw 2 o'clock times" can be read as 2 o'clock | k-tell-the-time-to-the-hour 17 | "Draw two times" | 1 | read | small |
## 6 Recommendations
| ID | Change | Impact | Size | Could go wrong | Group |
|---|---|---|---|---|---|
| 27-RC-1 | Fix the key of g3-draw-2-d-shapes-on-a-grid 17 | M | S | None | 1 Fix now |
| 27-RC-2 | Give the closed ones one more line: "Find another way" | M | M | A new key each time | 3 Next |
## 7 Remove, merge, simplify
Some Extra Practice parts have 2 or 3 ★★★ in a row. One open one is enough.
