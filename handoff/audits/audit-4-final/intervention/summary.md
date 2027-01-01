# Part 3: Intervention pathway

Version checked: efe61ae45. Nothing on the site was changed. **0 serious, 5 medium, 11 small faults.** Nothing stops the PD on Sunday 3 January or the lessons on Monday 4 January.

## What was checked
- **By script, all of it:** the 8 strands, 588 places on the Short path, 814 on the Full path and 244 on Catch-up. Every lesson link exists. 840 start cases (strand, own grade, start grade, path) were walked to the end.
- **Read whole, 22 of the 117 lessons that only this pathway uses:** all 8 whose content changed since 49675a306, and 14 picked at random. This means the slides from the title to Extra Practice, as words and as pictures, and the words of the Steps. Advanced Practice was read in the 8 changed lessons, but only its first pages in the 14 random ones. Homework was not read. A few long Steps were cut off in my copy. Steps were looked at as pictures in 4 lessons.
- **"Where we are" slide:** 88 places opened (59 Short, 29 Full). All 88 name the right last and next lesson.
- **Site tests:** calendar 147 of 147 and Catch-up 88 of 88 pass. The look test passes 542 of 543. The one failure waits too short a time; the panel opened by hand on the strand page.

## 5 most important faults
1. Addition and Subtraction gives no lesson to a group that starts at Grade 5 (INT-01).
2. A group made in the last days of a domain gets the retest first, with Assess and Teach ticked (INT-02). In week 15 this is a Grade 3 group made on Wednesday 6 January.
3. With no group made, a strand page counts down to a domain that does not teach that strand (INT-03). Teachers can see this on Monday.
4. The Full path has about 15 lessons before the lesson they need (INT-04). The Short path does not.
5. One lesson says liters first in its rule, but milliliters first in its Steps (INT-05).

## Old serious faults, looked at again
| Old fault | Now |
|---|---|
| Steps box shows "11 = 11" in Form equations | fixed on I Do 1; the other places were not opened |
| A new strand asks for Form B before Form A | fixed for a Grade 3 group that moves to Fractions |
| "The Intervention pathway itself" was not used | fixed in the code: each strand has its own weeks |
| Grade 4 Geometry strand test came after its lessons | fixed on all 3 pacings, in the calendar file |
| Catch-up check asks what the short lesson did not show | fixed in 12 of 12 lessons picked at random |
| Catch-up paper and board show different problems | fixed: 0 differ in 244 places |

Two old medium faults are not fixed: INT-02 (was 28-03-01) and INT-03 (was 28-03-02).

## What is good
- The start grade leads to the right first lesson in all cases but two gaps (INT-01, INT-06).
- The Short path is in a sound order, and moves easier lessons to the grade that needs them.
- No math error was found in the 22 lessons read.

## Not checked
- The other 95 lessons used only here: links and order by script, not read.
- Accessibility by hand, the live site, sound, and the site test for the short view (short_view_test).
- Printed papers, tools and assessments: other threads.
- Groups have no fixed lessons in week 15, so there was no set week 15 list to read here.
