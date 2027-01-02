# Whole site: does a lesson fit 45 minutes? (third audit, Grades 4 and 5; working version)
## Short answer
**Yes for the core, tight with the warm-up.** By the site's own minutes, all 292 lessons of Grades 4 and 5 have a core (I Do, We Do, You Do, Exit) of 23 to 32 minutes. With Warm-up and Check (14 minutes) they take 37 to 46. The bar and the You Do clock now use one number.
## 1 What was checked
- By script: the minutes of every part in the lesson bar, read on screen, for all 292 Grade 4 and 5 lessons at 1366x768.
- In the code: how the minutes are made (partbar.js), the 2 day list (twodays.js).
- By eye: the bar in the lessons I read.
- Not checked: a real class with a clock; the bar in grades PK to 3 (same code). All minutes are estimates.
- I had read the old timing.md before I wrote this score.
## 2 Minutes (from the lesson bar)
| Part | Grade 4 (152) | Grade 5 (140) |
|---|---|---|
| Warm-up and Check | 14 in all | 14 in all |
| I Do | 8 in 115, 6 in 37 | 8 in 104, 6 in 36 |
| We Do | 9 in 128, 12 in 14, 7 or 5 in 10 | 9 in 113, 12 in 7, 7 or 5 in 20 |
| You Do | 9 in 151, 4 in 1 | 9 in 139, 7 in 1 |
| Exit | 3 in all | 3 in all |
| Core | 23 to 32 (29 in 104 lessons) | 23 to 32 (29 in 92 lessons) |
| Core with Warm-up | 37 to 46 (43 in 104 lessons) | 37 to 46 (43 in 92 lessons) |

9 lessons show 46 minutes with the warm-up: g5-number-line-to-10000000, g5-compare-and-order-any-integers, g4-round-to-the-nearest-10-100-or-1000, g4-place-value-10-times-and-one-tenth-of-a-digit-s-value, g4-partition-numbers-to-1000000, g4-number-line-to-1000000, g4-multiply-and-divide-multiples-of-10-using-basic-facts, g4-compare-and-order-numbers-to-100000, g4-10-100-1000-10000-100000-more-or-less.

**When a class does every You Do problem** (4 minutes, then 2.5 for each more): the core is 33 minutes on average, and 1 lesson goes over 45 (g5-consolidation-of-arithmetic, 10 problems). With the warm-up, about 218 of 292 go over 45. That is why "Warm-up: if you have time" and "do 3 problems" must be easy to see.
## 3 Score
Lesson timing: 4 (old 4). Bar and clock agree now. Not 5: 238 of 292 lessons have 4 to 10 You Do problems but the 9 minutes are for 3, and the bar does not say so.
## 4 Old findings
| ID | Now | Seen |
|---|---|---|
| 26-T-01 bar 9 min, clock 15 min | fixed | Same number in the bar and on the clock (seen in 10 lessons, and in the code) |
| 26-T-02 long core, no stop point, 5 lessons | not fixed | twodays.js still has the same 11 lessons. By the bar their core is 27 to 32 minutes, so this is small |
| T-03 Warm-up and Check 14 minutes | partly | The bar says "If you have time" on some lessons and only "Warm-up 14 min" with a dashed line on others |
| 26-RT-3 time 8 real lessons | not known | Needs the owner |
## 5 New findings
| ID | What | Where | Count | How | Severity |
|---|---|---|---|---|---|
| 27-T-01 | "You Do 9 min" is for 3 problems. Nothing on the bar says "do 3, the rest if there is time" | lessons with 4 or more You Do problems | 238 of 292 in Grades 4 and 5, counted by script | bar seen, count by script | small |
| 27-T-02 | "If you have time" is printed over the Warm-up only when the lesson is not on the teacher's calendar; on calendar lessons the same place shows Yesterday's HW and no such words | lesson bar | seen in 4 of each kind | sheet, large | small, second look needed |
## 6 Recommendations
| ID | Change | Impact | Size | Could go wrong | Group |
|---|---|---|---|---|---|
| 27-RT-1 | In You Do write "Do 3 · 9 min" and make the other dots pale | M | S | Teachers may skip the challenge problem: count it as one of the 3 | 2 Quick win |
| 27-RT-2 | Time 8 real lessons (still open) | H | S | Needs a visitor | 2 Quick win |
## 7 Remove, merge, simplify
The site's own minutes and the 2 day list use 2 estimates. Keep one.
## 8 Worth rethinking
Warm-up and Check are 14 of 43 minutes, one third of the period. 7 boxes every day may be more than these students need.
