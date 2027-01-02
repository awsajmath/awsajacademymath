# PD audit, round 5: the January week (PR 652, 81ff24aeb) and practice groups

## The January week passes
- Only the start day of week 15 changed. Home checked for all 7 grades and 3 paces on 3, 4, 5 and 7 January: every first lesson and assessment day matches the book (Grade 1 and Grade 5 Priority Thu 7 Jan, Grade 5 Priority strand assessment Tue 5 Jan).
- The change in home/teaching.js: 90 comparisons with the old file (6 grades, 3 paces each, 15 pairs of "group made" and "viewed" days, holidays and weekends too). The only difference is the one wanted: Grade 1 on 3 January no longer says "Unit finished".
- home_row 42, my_teaching 65, one_calendar 37 and strand_poster 21 checks pass.
- Not tested: Intervention groups made on a day with no school.
- The slides still have the old days until their own list is made again, so put both live close together.

## Practice groups (the owner: practice in the PD, delete, real groups only after the strand assessment)
1. **Blocker on the site: the last group cannot be deleted.** My Teaching, My groups, × on the only group: Save turns gray ("Save wakes up when each group has a name"), and after Cancel the group is still there. A pair that makes 1 to 3 practice groups can delete all but one.
   Fix, tested: home/teaching.js, `ok = (groups.length > 0 || s0.groups.length > 0) && bad.every(...)`.
2. **After deleting, the Home button says "Continue the set-up", not "Start"**, because the name and grade stay. Name that button in the book and slides for the real groups.
3. **The owner's order works on the site.** With all practice groups deleted, step 3 of the set-up shows the same strand assessment as the grade page in all 7 grades. Real groups made on Monday 4 January show the right first lesson on Monday and still on Tuesday.
   Groups first made on Tuesday or later can show another lesson. Keep: "Made them later? Teach the lesson on your grade page first."
4. **Same words in both:** "Today is practice. Delete the practice groups at the end. Give the strand assessment, mark it, then make your real groups. Do this again for each new domain or strand."
5. **Teachers who already have real groups must not delete them.** Say: "Already have real groups? Add one group called Practice, and delete only that one."
6. **Lines that now say the opposite:**
   - Slides: 2 ("Your groups ... saved on the site"), 9 ("your real class", "Save today"), 10 ("Email it to myself": practice groups should not go to the classroom computer), 17 ("My groups are saved"), 20 (Home keeps the lesson: true only after the real groups are made), and the notes of 9, 10 and 17. Pair page: part 2.
   - Book: p. 2, p. 5 (title line, tip, "Whose groups go on this computer?"), Session 1 check on p. 8, p. 18 (rows 2 and 3), p. 32, and the grade pages ("Home keeps the lesson").
7. **Time:** delete replaces "Use on another computer" in activity 2, so the 9 minutes stay.
8. First assessment and first lesson are opened from the pair page, so both still work with no groups.
