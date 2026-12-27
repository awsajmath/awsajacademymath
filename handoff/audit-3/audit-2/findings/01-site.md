# Part 1: Site and navigation (second audit, version 9e7dcfd9d, 26 Dec 2026)
## 1 What was checked
- Used in a browser at laptop (1366x768) and board (1920x1080): Home, set-up of 3 groups (2 grade level, 1 Intervention), My Teaching on 4 dates, all 7 grade pages, every tab of Grade 3, 8 strand pages (by script; 2 by eye), every button on a Grade 3 lesson row, search with 20 words, Get this week ready (both print sets made, lessons saved and opened with no internet), Assign and the student page, Help in 24 areas pressed through to the end, How the curriculum works and its map, This week and Today chips on 3 dates, About, How we teach, Common Core coverage, Fluency Up!, Power Up!, Back.
- By script: contrast, target size, covered buttons and small text on 25 views; 5 also at iPad size.
- Not checked: a real iPad or Promethean; other 6 grades' other tabs by eye; outside links (IXL, Drive, YouTube, Google Classroom, Seesaw) because this machine cannot reach them; Google Site frame; skills tracker (F19); looks (F14) here, they are in the player.
## 2 Scores
| Area | Old | New | Reason | What makes it a 5 |
|---|---|---|---|---|
| Ease of use | 4 | 4 | Search, Get this week ready and Help all work and save real time. But My Teaching gives wrong days in test weeks, and the first lesson is still below the screen | Right days; today's lesson first |
| Visual effectiveness | 3 | 3 | Dark grade numbers, steady style. Year map dates print into each other on every grade page; 40% of a laptop screen is title | Clean dates, smaller titles |
| Teaching power | 4 | 4 | Next lesson, print set and test stops in one place | One line: what this group learns this week |
| Curriculum coherence | 3 | 3 | Strand retest is now required for Intervention (good). Three end dates for one domain; old pages with old facts | One date everywhere; old pages updated or removed |
| Step by step explanations | n/a | n/a | | |
| ELL and SPED support | 4 | 4 | Student page is calm; search understands Arabic. Old pages use long sentences | Read aloud on the student page |
| Math accuracy | n/a | n/a | | |
| Thinking and talk | n/a | n/a | | |
| Accessibility | 3 | 4 | No contrast faults on main pages, nothing covered at iPad size. 31 small support pills on a grade page, 18 small level bars in Number Fluency | 24 px targets |
Mean 3.5 to 3.7.
## 3 Strengths to copy
- Search: finds "perimiter", "fraktion", the Arabic word for fraction, 3.NF.1, "borrow" and tools.
- Get this week ready: a 32 page student set in under 10 seconds, and lessons that open with no internet.
- Help lights the real button and lets the teacher press it.
## 4 Findings
| ID | What is wrong | Where | Count | How counted | Severity | Second look | Shot |
|---|---|---|---|---|---|---|---|
| 01-14 | "This week" in My Teaching puts a lesson on every school day and forgets that tests take a day. Grade 3 Standard, week of 10 Jan: the calendar gives Sunday to the domain test and Tuesday to the strand test, and starts Fractions on Thursday. My Teaching shows Lesson 1 on Sunday and Lesson 3 on Tuesday beside the required strand test, which should come before the strand is taught. The list below says "On the calendar: Thu 14 Jan" for the lesson it calls Today | My Teaching, any group in a week with a test | every test week; seen in G3 Standard on 3 dates | used on 10, 11, 14, 16 Jan; teaching.js weekBlocks | serious | waiting | mtf-cb |
| 01-15 | (Second look: now small, strand date part withdrawn) Different end dates for one domain: set-up says test Tue 2 Feb is "the last school day of Fractions" beside "to Thu 4 Feb"; next strand test is Wed 3 Feb in My Teaching but Sun 7 Feb on the grade page | set-up, My Teaching, grade page | G3 seen | read | medium | waiting | s2-cb, mtf-cb |
| 01-18 | Dates and weeks run into each other on the year map ("8 Sep to 29W01") | 7 grade pages, both sizes | 7 of 7 | seen on 3, same layout | medium | no | gr3-cb |
| 01-20 | Help, "Set up my groups", presses the wrong button once groups exist: it opens Get this week ready and says "Type your name" | Home | 1 | pressed through, both sizes; help-words.js line 203 | medium | no | home-cb-job0-2 |
| 01-24 | Old pages with old facts: "80 custom lessons still to be built, 36 past their start week", "one UK year ahead", pacings called strands, UK years, 946 lessons (now 952). Downloads still offers a "CCSS build list" | Common Core coverage, How we teach, Fluency Up!, About, Downloads | 5 places | read | medium | no | v-cover-cb, v-how-cb |
| 01-03 | First lesson button still low: 876 to 1062 of 768 on a laptop, 844 to 1007 of 1080 on a board | 7 grade pages | 7 | measured | medium | no | gr3-cb |
| 01-04 | First lesson on a strand page about 2 screens down (1354 to 1488) | strands | 3 of 3 measured | measured | medium | no | |
| 01-23 | The page opens the first unit of the week, not the unit of today, so Today is not seen (G1, Thu 14 Jan opens a unit that ended 11 Jan) | grade pages | G1 seen | 3 dates | small | no | |
| 01-25 | Student page and paper: the new challenge problem (You Do) comes after the Exit ticket | assigned work | 1 lesson seen | used | small | no | |
| 01-16 | Set-up: Feedback is behind the window and cannot be pressed; "Save wakes up when"; "Step 1 of 6" but Home says 4 steps; "Geometr y" broken | set-up | 4 screens | used | small | no | s2-cb |
| 01-17 | Two groups in the same domain have the same color; set-up gave them two colors | Home, My Teaching | seen | used | small | no | mtf-cb |
| 01-19 | Help and Feedback sit on Checklist and This week (laptop); the Checklist list opens off the bottom | grade pages | 7 | seen on 3 | small | no | gr3-cb |
| 01-21 | Help on the Standards tab: "Find this week's lessons" and "Assessments" light nothing. Group lesson "Close" and My Teaching with no groups also light nothing | Help | 5 of about 60 different steps | pressed through | small | no | |
| 01-26 | "homework", "exit ticket" and "how to group" find nothing in search; Guides are not in search | search | 3 of 20 words | used | small | no | |
| 01-27 | "Recognise a third": UK spelling in a title | Intervention | 1 | script | small | no | |
## 5 Old findings
01-01 changed: strand retest is now required beside the domain test (the owner's rule kept). 01-02 fixed (search). 01-03, 01-04 not fixed. 01-05 same, 13 buttons, now in 3 named groups. 01-06 fixed. 01-07 Home fixed, About still old. 01-08 same: Essential has more lessons than Priority in the current domain (K 9 and 8, G3 9 and 7). 01-09 fixed (Student practice, Assistant pre-teach). 01-10 better: nothing covered, no sideways scroll. 01-11 partly: the Back button returns to the lesson, browser Back jumps to the top. 01-12 same: RULE text repeats. 01-13 better: 0 to 3 names cut per page on a laptop.
Old recommendations: R01-1 done; R01-2 done; R01-3 done; R01-4 partly; R01-5 done; R01-6 the owner said no, My Teaching has it.
## 6 Feature by feature
F01 works · F02 works (01-16) · F03 FAULT 01-14 · F04 works, 01-18 · F05 works · F06 works well · F07 works · F08 works · F09 works; 32 and 109 pages, says 29 and 107 · F10 opens; outside links not checked · F11 works to the copied link; Google and Seesaw not checked · F12 works, old text · F13/F85 works on pages and pop-ups, missing in set-up · F15 partly · F16 works · F17 PD mode opens · F82/F86 works, 01-20 and 01-21 · F87 works · F88 works, 01-23
## 7 Recommendations
| ID | Change | Impact | Size | Depends on | Could go wrong | Group |
|---|---|---|---|---|---|---|
| R01-7 | My Teaching follows the calendar: a day with a required test shows the test, lessons move to the next free day | H | M | falling-behind plan uses the same days | a teacher who gives a 15 minute strand test and teaches too: let them press Taught early | 1 |
| R01-8 | One date for the domain test and the next strand test on every page | M | S | R01-7 | | 1 |
| R01-9 | Help "Set up my groups" opens My groups when groups exist | M | S | | | 1 |
| R01-10 | Year map: dates on one line, weeks and lessons on the next | M | S | | | 2 |
| R01-11 | Take away or rewrite Common Core coverage, How we teach, Fluency Up! and the build lists | M | M | the owner chooses | someone uses the mapping links: keep those | 2 |
| R01-12 | LARGE: grade page opens at today's lesson, year map folded to one line | H | L | the owner said the page already opens to the domain; show a mockup first | planners want the map: one tap | 3 |
| R01-13 | Search also finds Guides, Help questions, homework and exit tickets | M | S | | | 2 |
## 8 Remove, merge, simplify
Fluency Up!, Power Up! and Common Core coverage are old pages beside newer ones. Two prints in one place: Print and HW.
## 9 Worth rethinking
A student set of 32 pages a week is about 6 pages a day for each student. Start with fewer ticked.
## Second look (26 Dec, separate checker; helpers/second-look-part1.md)
- 01-14 CONFIRMED, serious. Also Grade 3 Essential: one lesson before the strand test of Mon 11 Jan and one the same day. Cause: home/teaching.js 469 to 475 fills every day with the next lesson; only Intervention end tests are kept free. Groups with every lesson marked on its day agree on 31 Jan; a group with nothing marked gets a lesson on test day.
- 01-15 LOWERED to small: the domain test date (Tue 2 Feb) agrees everywhere. The checker found the next strand test, Sun 7 Feb, the same on both pages, not Wed 3 Feb as I wrote; that part is withdrawn. Only the end of Fractions differs (4 Feb in set-up and My Teaching, 2 Feb on the grade page).
- 01-20 CONFIRMED, medium.
