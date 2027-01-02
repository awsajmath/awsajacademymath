# Part 8: Number Fluency (F50 to F56)
Audited: main 9e7dcfd9d, 26 December 2026, on the published copy. Audit only, nothing on the site changed. Made by a team of helpers; the thread opened a sample again itself. Full notes: helpers/5-C, 5-D, 5-second-look. Where a number here and in the helper notes differ, this file is right (it has the second look).

**Short answer:** Much better than on 25 December. The math is perfect again, every new skill has a three step card, pictures are fixed, and every class opens its own grade. What is left: some levels come long after their lesson, printed packs repeat facts, and Help points at the wrong page.

## 1. What was checked
**By script**
- 126 levels x 30 rounds = 3,780 rounds: strategy card, example, Class echo, math on the card.
- 2,010 calendar rows (Standard 835, Priority 668, Essential 507): grade and level that opens.
- This week's level: 7 grades x 7 dates.
- 112 screens of picture questions: 8 clock, money, coin and fraction skills x 7 views, Chromebook Light and board Dark.
- Repo tests:

| Test | Result |
|---|---|
| nf_asktime | 165 pass, 0 fail |
| nf_cards | 3,988 pass, 0 fail |
| nf_classgrade | 160 pass, 0 fail |
| nf_groups | 19 pass, 0 fail |
| nf_rundrill | 141 pass, 0 fail |
| nf_topbar | 67 pass, 0 fail |
| nf_extra_skills | 58 pass, 0 fail |
| assign_nf | 39 pass, 0 fail |
| nf_midround | 41 pass when run alone. First run 1 fail, under a busy computer. The test is not steady. The site is right. |
| nf_ccss_ladder | 77 pass, 4 fail, both runs. All 4 are "lessons at their calendar level" and "Bonds to 10 opens Level 10" (it opens Level 3). The test expects the old calendar. But it points to a real site fault: see finding 1. |

**By eye**
- 173 strategy cards on contact sheets.
- About 20 rounds, every grade PK4 to G5: one at a time, four boxes, chain, one student, say it. Light, Dark and Lavender.
- Pause, new time, Harder, Go on, marking, one by one, big on screen, Again, result page.
- Marking a printed sheet from its code (one problem, section, whole PDF page, wrong code).
- 7 borrowed lessons, 3 groups, the settings, the Assign window, the student page (first screen only).
- Help tours at both sizes. Feedback opened in 4 places, not sent.

**Not checked:** sound, a real board and pens, a real printer, Seesaw and Google Classroom live, iPad size, the lesson "How do I" items, more than the first screen of the student page. Written methods (F53) and printing belong to other helpers.

**Printing and math**
**In full by script, with my own new solver (it reads the printed page, not the site's answers)**
- Printed sheets: 121,750 facts and answers on 11,560 pages (sheets and keys). Every one of the 126 levels and 247 skills, in all 14 styles that fit, 2 sets each. 0 wrong. Keys match their sheets. No answer on a student page. Numbers and totals right. Secret words right (535).
- Stored facts: every fact in the 7 grade files (levels and skills), text facts solved and picture facts counted (dots, ten frames, clocks, money, fractions). 0 wrong.
- Number of the Day: 7 levels x 2,997 codes, 363,909 answers. 0 wrong.
- Written methods: 933 problems (Grades 3 to 5, 3 paces, every week), 10,752 step lines, every digit, exchange and part product. 0 wrong.
- Homework facts: every row of the calendar, all 7 grades and all 3 paces: 677 pages opened, 4,837 facts. 0 wrong. The grade name and the level are right on all 677, 90 of them borrowed from another grade (Grade 3: 34).
**The site's own scripts**
- check_nfday 546,013 answers, check_nfprint 4,629 facts, check_nfrepeat 4,796 documents, check_nfwritten 6,675, check_nfpages_a (1 seed) 1,552 documents, _b (1 seed) 1,826 documents, _c 127, check_number_fluency 4,691, check_number_fluency_extra 1,792. 0 faults in all.
- Tests: nf_facts 50 of 50, nf_printmenu 31 of 31, nf_written 73 of 73, nf_drillsheets 80 of 81. The one fail: THE TEST IS WRONG, not the site. It looks for "Tick a level". The page now says "Check a level or a skill. Then print it, or run it as a drill." I took out the only choice by hand: the message is there and the Print box goes away.
**By eye**
- 59 papers printed by clicks to PDF (every style open for the week's level, PK4 to Grade 5), and part of the keys. 6 more skill sheets (clocks, lengths, shaded fractions, Sections). 7 Number of the Day pages, 4 half pages, 2 keys. 7 recording papers. Sets of 5 in 3 styles.
- Written methods: 9 dates (3 in each of Grades 3, 4, 5), board and paper, a mix of board and 1366x768.
- 6 borrowed Grade 3 homework papers, opened from the Grade 3 page with the HW button.
**Not checked:** real paper on a printer (PDF only). Not every key by eye. Written methods on an iPad. The Practice sheets page with every option at board size.

## 2. Scores
| Area | Old | New | Why, with an example | What makes it a 5 |
|---|---|---|---|---|
| Ease of use | 3 | 4 | Opens on this week's level and asks for the time. But Chain leads to an empty screen on 23 of 90 levels, and 14 sheet styles show at once | Only choices that work |
| Visual effectiveness | 3 | 4 | Clocks and money are large and right in all 112 screens. Pre-K ten frames on paper are still 22 mm wide | Large pictures on paper too |
| Teaching power | 3 | 4 | A card for all 81 levels with a new skill. 31 teach only half of it (plus, not minus) | Both halves |
| Curriculum coherence | 3 | 3 | Right grade in all 2,010 rows. But 23 lessons wait 5 to 15 weeks for their skill. Grade 1 Bonds to 10 opens "Count to 120" | Levels moved to the new calendar |
| Step by step explanations | 2 | 4 | Three steps with a picture each, 0 wrong in 3,780 rounds. Written methods show every exchange | Cards for the older skills too |
| ELL and SPED support | 3 | 4 | The teacher picks the time or No timer. Few words. Say it shows the answer before the class says it | Answer hidden at the start |
| Math accuracy | 5 | 5 | 0 wrong in 121,750 printed facts, 363,909 Number of the Day answers and 933 written methods, by a new solver | Keep |
| Thinking and talk | 3 | 3 | Class echo is good. No "How did you get it?" moment | One "tell how" at the end |
| Accessibility | 4 | 3 | Level bars are still 17 px. At 1366 x 768 Help and Feedback cover a third of Next in the drill steps, and words lie over Easier | Nothing covered, bars 24 px |

**What moved:** steps went from 2 to 4 (strategy cards). Ease, visual, teaching and ELL support went up by 1. Accessibility went down by 1, because the new Help button covers Next and two bars are crowded on a laptop.

## 3. Old findings and recommendations
| ID | Now | What I saw |
|---|---|---|
| 08-01 borrowed lessons, wrong grade | fixed | 0 of 2,010 rows open the wrong grade (was 93, 64, 43). 7 of 7 by eye right. 27 Standard rows are shared by two grades and use the remembered class. |
| 08-02 pictures out of the box | fixed | 0 of 112 screens. |
| 08-03 card does not fit the new skill | fixed | 81 of 81 levels with a new skill, 30 of 30 rounds. A new small gap: half skills, finding 6. |
| 08-04 example gives away a problem | fixed | 1 of 3,780 rounds (turned round fact, G1 Level 16). |
| 08-05 Class echo | partly | It now fits the new skill. It still opens before marking and can say an answer: finding 2. |
| 08-06 page opens at Level 1 | fixed | Opens on this week's level on all 7 dates. A class that is behind keeps its own level, with a chip to this week. |
| 08-07 7 seconds for all | fixed | The time is asked first. Suggestion 7, 12 or 20 s. The home page still says "7 seconds each". |
| 08-08 written methods | partly | Built as its own part for G3 to G5. I saw the buttons only. Not on the ladder. |
| 08-10 choices hard to see | fixed | They show without scrolling at 1366. |
| 08-15 skill before it is taught | not fixed | Priority Grade 2: 30 rows (was 24). Other grades 4 to 11. |
| 08-16 drill sheets test | not re-run | Not in my list. |
| Rec 1, 2, 3, 6, 8 | done | |
| Rec 4 echo | half | Right skill, wrong moment. |
| Rec 5 time by skill | done | the owner chose to be asked each time. The suggestion does the rest. |
| Rec 10 "Tell how" ending | not built | |
| Overall 1, 5, 17, 18, 39 | done (fluency part) | |
| Overall 30 | half | Example yes, echo no. |
| Overall 57 | done | As Written methods, not tested by me. |

**Printing and math**

- 08-08 (no written methods) | fixed | Written methods is there, on the board and on paper, Grades 3 to 5.
- 08-09 (tiny Pre-K ten frames) | not fixed | PK4 Level 8 Across still prints a ten frame about 22 mm wide in a big empty row. Pictures under 20 mm: 14 of 47 PK Across sheets, 26 of 34 PK Picture facts sheets, 11 of 26 K Picture facts sheets. 08-pk4-tiny-ten-frame-still.png
- 08-11 (letters over the cell line) | fixed | Script over every style and skill: 0 over a line. G2 lengths sheet by eye: "cm" and "m" are inside, every row.
- 08-12 (digit clock and "digits make a fraction") | not fixed | Level 6: on every page. Level 5: digit clock on 1,756 of 2,997 pages (59%).
- 08-13 ("1 riyals") | not fixed | "QR 1.14 = 1 riyals": 310 of 2,997 Level 7 pages (10%).
- 08-14 (sets that repeat) | partly | Across is fixed. Ladder of 20 still gives the same page 10 times for 12 older skills. Picture facts repeat a page on 10 of 68 levels in a set of 10.
- 08-16 (test fails) | fixed on the site, not in the test | The test is out of date (see 1).
- Recommendation 7 (Pre-K pictures, unit letters, 1 riyal, level bars) | partly | Unit letters yes. Pre-K pictures no. 1 riyal no. Level bars on the home page still thin.
- Recommendation 9 and overall 57 (written methods) | fixed |
- Section 6 and "show 3 styles first" | not fixed on the Print page | 14 styles and Number of the Day still show at once. Practice a skill does show a short list first ("All styles" opens the rest): copy that.

## 4. Features

Scores in order: ease, visual, teaching, coherence, steps, ELL and SPED, accuracy, talk, accessibility.

Scores in order: ease, visual, teaching, coherence, steps, ELL/SPED, accuracy, talk, accessibility.

**F50 Start a round, time asked first: works with a fault**
- Opened the page, chose the grade and level, pressed Start. The site asked for the time: 5, 7, 10, 12, 15, 20, 30 s or No timer. One says Suggested, and none is chosen for you. Then the card, the count, the problems, the echo, marking, result. No page errors.
- Faults: findings 3, 4, 5, 7, 8 and 9.
- Scores: 3, 4, 4, 4, 4, 4, 5, 3, 3
- Better: hide choices that cannot work, keep Help away from Next, start Say it with the answer hidden.

**F51 Strategy cards and Class echo: works with a fault**
- 3,780 rounds. A card came every time in One at a time and Say it. Four boxes and Chain have no card and no echo.
- 729 sums on cards, 0 wrong.
- Scores: 5, 4, 4, 4, 5, 4, 5, 4, 4
- Better: echo after marking. Both halves of a skill.

**F52 Change in the middle: works with a fault**
- Paused at problem 2, chose a new time, pressed Harder, pressed Go on. New problems came, with a new card line and echo.
- Fault: finding 5.
- Scores: 3, 3, 4, 5, 4, 4, 5, n/a, 4

**F55 Groups, levels, this week, borrowed lessons: works with a fault**
- Made 3 groups. Each keeps its own level after a reload. The intervention group opens at its own rung. "Week 16: Level 8" is right.
- Faults: finding 1. Two "about here" labels overlap on the ladder.
- Scores: 4, 4, 3, 3, 4, 4, 5, n/a, 3
- Better: move the ladder to the new calendar.

**F56 Assign fluency: works**
- Opened Assign: facts, screen or sheets, days, Seesaw, Google Classroom, student page, link, PDF, key. The student page opened with Type, Pen, Eraser, Undo, Next and Save my work.
- Small: at 1366 the Seesaw and Classroom buttons need a scroll.
- Scores: 4, 4, 4, 4, 4, 4, 5, n/a, 4

**Mark a printed sheet from its code: works.** A wrong code says "Not found" and Start marking stays off. Scores: 5, 4, 4, 5, 4, 4, 5, 4, 4

**F85 Feedback here: works.** On the page, in the panel, in a round and in Assign. It names the right page. Not sent.

**F86 Help here: works with a fault.** 5 steps on the page, 4 in the lesson panel, 3 "How do I". Each lights the right part and closes cleanly. Faults: finding 3. A step says "Press the gold Start", but Start today's round is black. No step says that the time is asked first.

**Whole area:** 4, 4, 4, 3, 4, 4, 5, 3, 3

### Curriculum
| Standard | Fit |
|---|---|
| K.OA.5 | Good. Levels 13 to 14, weeks 25 to 28. Taught weeks 25 to 27. |
| 1.OA.6 | Good content. Make 10 comes 13 to 15 weeks after its lesson. |
| 2.OA.2 | Good. Levels 1, 7, 9, 11. |
| 2.NBT.5 | Good content. Two 2-digit numbers come 12 weeks after the lesson. |
| 3.OA.7 | Good. All facts to 10 x 10 by Level 11. |
| 3.NBT.2, 4.NBT.4, 5.NBT.5 | Not on the daily ladder. In the topic strip and Written methods. |

**Printing**

**F53 Written methods | works with a fault**
Did: Number Fluency, grade, Written methods. Moved weeks. Printed the page. Ran the board to the last step, Back, Next, arrow keys, Show answer, Escape. Pressed "We had this lesson" (Grade 4, 14 September): 3 problems came at once, stayed after a reload, Undo works. Right week on all 9 dates. Only methods the class had (script: every week). Nothing cut at 1366x768. Paper: 2 pages, sheet then key, clean and big.
Scores: 5, 5, 4, 3, 5, 4, 5, 3, 4
Better: say "exchange" in Grade 5 too. Bigger squares on the Grade 4 and 5 paper (there is empty space). Name the method and the grade on the paper. One sentence for students to say. Help that fits this page.
**F54 Printed sheets, packets, Number of the Day, recording paper | works with faults**
Did: every open style, sets 1 to 10, keys after each, at the end, none (page order right). Week pack names, QR, Beat my score, Secret word, Fold strip, recording paper. My sheets, Print again: same page. Mark it with the full code: the sheet is found at once, even with the class on another grade. New problems changes the code.
Scores: 3, 4, 3, 3, 4, 3, 5, 3, 4
Better: fix the twice-in-a-row facts in packets, the code box, the small Pre-K pictures, and show 3 styles first.
**F66 homework facts part | works**
Did: Grade 3 page, HW button, 6 borrowed lessons (8 times-table, 5 and 10 times-tables, fractions on a number line, equivalent fractions, mass, time to the minute). All say "Grade 3 · Core", with Grade 3 facts at levels 3, 4, 9, 9, 12, 13. All facts and keys right. One page each, with room to write.
Scores: 5, 4, 4, 5, 5, 4, 5, n/a, 4
Better: do not print the same problem in Facts and again below (4 of 677 rows).
**F85 Feedback on these pages | works** Opens, says "Number Fluency · Print" and "Number Fluency · Written methods". Cancel and Escape close it. Not sent. Two Feedback buttons show at the same time.
**F86 Help on these pages | broken when a Number Fluency window is open** See finding 1. On the Number Fluency home page it works: the right button is lit, words are short, closes cleanly. Step 3's card covers the "Mark a sheet" box it talks about.

## 5. Strengths to copy
- 0 wrong math in 729 sums on cards.
- The time question is clear, with a suggestion and no hidden choice. the owner's wish is met.
- Cards are three short steps with a picture. Good for ELL and SPED. Shot: 08-strategy-card-after.png
- Clocks and money now fit in every view. Shot: 08-clock-in-box-after.png
- Every calendar row opens the right grade, and the page opens on this week.
- Pause, change and go on is quick. Dark and Lavender look clean.
- Marking from a sheet code is strong.
- The math: 0 wrong in about half a million answers of my own check.
- One code makes the sheet again and marks it on the board.
- Written methods follow the class's own lessons, and "We had this lesson" fixes the pace in one press.
- Borrowed homework carries the class's own grade and facts.
- A style that does not fit is gray and says why.

## 6. New findings
| ID | What is wrong | Where | Count | How counted | Severity | Second look | Screenshot |
|---|---|---|---|---|---|---|---|
| 26-08-01 | The lesson's skill comes long after the lesson. The ladder did not move when the calendar moved | Grade 1 Bonds to 10 (13 weeks later), Add by making 10 (15), Grade 2 two-digit sums (11 to 12) | 23 lessons wait 5 weeks or more. (50 of 107 open a level without the skill, but most get it in 1 to 4 weeks, which is good practice) | script, own mapping by two people | medium | yes, smaller than first said | 08-bonds-to-10-opens-count-to-120.png |
| 26-08-02 | Printed packs print the same fact twice in a row from the second sheet: 4 ÷ 1, 4 ÷ 1, 9 ÷ 3, 9 ÷ 3 | Ladder of 20, Runs, Stacked, Sprint, Picture facts, Sections, Eight-up, Half-page homework. Not in Across, the first style | 96 of 188 later sheets in 55 packs. Ladder nearly all | printed as a teacher, and by script | medium | yes | 08-stacked-set2-same-fact-twice.png |
| 26-08-03 | Help lights wrong places when Print, Recording paper or Written methods is open. It explains the page underneath | number-fluency.html | all 8 steps on Print and on Recording paper | followed to the end | medium | yes | 08-help-lights-wrong-place-on-print.png |
| 26-08-04 | Class echo says one answer before students mark their paper | One at a time, whole class, default settings | every such round, 1 problem in 10 | played | small to medium (can be turned off) | yes | 08-echo-answer-before-marking.png |
| 26-08-05 | Chain is offered where there is no chain, and ends on an empty screen | Grade 4: 6 levels, Grade 5: 17 | 23 of 90 | script and by eye | medium | seen again by the thread | 08-chain-dead-end-g5.png |
| 26-08-06 | Help and Feedback cover part of Next. The Pause and Four boxes bars overlap or are cut at 1366 | Run a drill, Pause, Four boxes | every such round at this size | cut() and by eye | medium | no | 08-help-over-next-cb.png |
| 26-08-07 | The card teaches one half of the skill (plus, never minus) | Grades 1 to 5 | 31 of 81 | script | medium | no | none |
| 26-08-08 | The answer shows from the start in Say it and One student | the usual PK4 and K round | every round | browser | medium | no | 08-say-it-answer-showing-cb.png |
| 26-08-09 | PK4 and K: One at a time looks chosen but Say it starts. The first tap on Four boxes jumps to Say it | number-fluency.html | 2 grades | browser | medium | no | 08-pk-home-dead-choices.png |
| 26-08-10 | "Type a code" on Print holds 4 letters, so a code from paper does nothing | Print | every sheet | typed | medium | no | 08-type-a-code-box-cuts-the-code.png |
| 26-08-11 | A style leaves out the level's new skill and does not say so | Half-page homework, Eight-up, Ladder | Half-page: PK 11 of 17, G4 8 of 18, G5 5 of 16 | script | medium | no | none |
| 26-08-12 | Grade 5 written methods say "Regroup", the lessons say "exchange" | Written methods | 315 problems | script | medium | no | none |

### Smaller things, and the full lists
**On the board**
**1. The ladder did not move when the calendar moved.** SERIOUS.
- Where: Fluency panel in lessons. Standard pacing.
- Count: 107 lessons teach a skill that is on the ladder. 50 of them open a level without that skill. 49 open too early, most by one level.
- Worst: Grade 1 Bonds to 10 and Add by making 10 open Level 3, "Count to 120". The skill is at Levels 10 and 11. Grade 2 two 2-digit numbers open Level 4 (skill at Level 10). Grade 3 Multiply by 10 opens Level 4 (skill at Level 2).
- How counted: script, lesson level against the skill list of each level. Bonds to 10 also by eye.
- Not wrong math. In Bonds to 10 the yellow Topic of the week strip does not help: it shows "Bonds to 100 with 10s" (10 + __ = 100). I did not count the strip in the other lessons.
- Shot: 08-bonds-to-10-opens-count-to-120.png

**2. Class echo comes before marking and can say an answer.** SERIOUS.
- Where: One at a time, whole class on paper (the usual round in G1 to G5).
- Count: the order is the same in every such round I ran. I saw an answer given away in 3 rounds: G2, G4 and G5. I did not count how many rounds repeat a problem.
- Example: "1/2 plus 1/6 is 4/6" is problem 1. The next button is Mark your paper.
- Shot: 08-echo-before-marking-cb.png

**3. Help and Feedback cover the Next button** in "Run a drill step by step". Medium.
- About a third of the button (16 of 45 test points), both sizes. The free part still works.
- Shot: 08-help-over-next-cb.png

**4. Chain is offered where there is no chain.** Medium.
- 23 of 90 levels in G1 to G5: G4 Levels 2, 9, 10, 11, 13, 15 and G5 Levels 2 to 18.
- The teacher picks Chain and a time, then reads "These skills have no whole-number steps for a chain".
- Shot: 08-chain-dead-end-g5.png

**5. Crowded bars at 1366.** Medium.
- Pause bar: the words "Grade 5 · Level 6" lie over Easier and are cut. Seen in every paused one-at-a-time round at this size. Fine at 1920.
- Four boxes: "Next set" runs off the right edge. With No timer the words lie over Easier.
- Shots: 08-pause-label-over-easier-cb.png, 08-four-boxes-next-cut-cb.png

**6. The card teaches one half of the skill.** Medium.
- 31 of 81 new-skill levels. For example plus but never minus, or times but never divide (G2 Levels 6 and 10, G3 Levels 3 to 6, G4 Level 3, G5 Levels 4 to 6). At least a quarter of the problems, and usually half, are the other half.
- K Level 5 is called "Count to 100 by 10s". Its card counts by 1s (47, 48, 49), 30 of 30 rounds.
- 41 of 247 skills, all extra skills, have no new card.
- How counted: script, then the cards by eye.

**7. The drill choice is wrong the first time in PK4 and K.** Medium.
- The page shows One at a time lit. Start gives Say it. The first tap on Four boxes jumps to Say it. The second tap works. Chain never stays, and nothing says why.
- Seen in PK4 and K on a fresh device.
- Shot: 08-pk-home-dead-choices.png (after one tap on Four boxes)

**8. The answer is showing in Say it and One student.** Medium.
- "Answer 6 · tap to hide" is on the board while the class says the answer. Hide lasts for the round. The next round shows it again. Say it is the usual PK4 and K round.
- Shot: 08-say-it-answer-showing-cb.png

**9. Small**
- Start today's round is below the first screen at 1366 x 768 (y 812).
- Two group labels overlap on the ladder. Shot: 08-group-labels-overlap.png
- Level bars are 17 px wide. The accessibility minimum is 24.
- Home page: "7 seconds each", although the time is asked.
- The round is called "This lesson's mix" on the home page, where there is no lesson.
- Marking says "Problems 11 to 20 · problems 11 to 20".
- Long skill names push number circles 9 and 10 behind Feedback at 1366.
- Card dots are blue and orange. The question dots are red and yellow.
- G4 coins card says 50 and 25 with no "dh" beside QR 10 notes.
- Weak K echo: "3 plus 0 is 3".

**On paper**
1. Help lights the wrong places when Print or Written methods is open. It explains the page underneath. "Print a practice sheet? Press Practice sheets. Press the lit button" lights a piece of the Picture facts card. "Choose your grade and level" lights the word Timer. There is no Help for Written methods or for the Print page. | Print (1366), Written methods (board): 1 of 1 "How do I" and all 5 "Show me" steps are about the page underneath | followed both to the end, 4 steps looked at in pictures | serious | 08-help-lights-wrong-place-on-print.png, 08-help-show-me-wrong-place-on-print.png
2. In a packet, from day 2, the same fact prints twice in a row. Example: Grade 3 Level 8, Ladder of 20, set 2: 4÷1, 4÷1, 9÷3, 9÷3, 5×6, 5×6 under "Each step is a new problem". | Pages with it, sets of 5, 126 levels x 3 codes: Ladder of 20 1,041 of 1,056. Runs 511 of 588. Stacked 788 of 1,008. Picture facts 565 of 816. Sections 712 of 1,500. Sprint 491 of 1,080. Eight-up 609 of 1,500. Half-page homework 431 of 1,476. Across 0 of 1,512. Day 1: small (Ladder 21 of 264). | script, and seen by clicks | serious | 08-ladder-day2-same-fact-twice.png, 08-g5-ladder-each-step-twice.png. The site's check_nfrepeat misses it: it tests side-by-side repeats in Across only.
3. "Type a code" on the Print page takes 4 letters only. The code on the paper is NF-1241-8010W6. The box keeps "NF-1" and Enter does nothing, with no message. | every sheet | typed it | medium | 08-type-a-code-box-cuts-the-code.png
4. The level's NEW skill is left out, with no note. | Half-page homework: PK 11 of 17 levels, K 2, G1 1, G2 1, G3 1, G4 8 of 18, G5 5 of 16. Eight-up: PK 11, K 5, G1 1, G2 3, G3 3, G4 4, G5 3. Ladder: G4 7, G5 5. | script | medium
5. Grade 5 written methods say "Regroup". The lesson says "exchange" (34 times, "regroup" 0 times). Grades 3 and 4 written methods say "Exchange". | all 315 Grade 5 problems | script | medium
6. At 1366x768 the floating Help and small Feedback buttons cover the corner of Print and part of Save. | Practice sheets | cut() and by eye | medium | 08-print-page-help-covers-save-1366.png
7. Wrong labels in Eight-up: "Convert units" on 43 m + 37 m (nothing to convert), "Times tables" on 5/6 × 1/6. | "Convert units": every problem of Grade 2 lengths and Grade 3 grams and milliliters (2 skills, 80 facts) | by eye and by the label rule | small
8. The "Topic of the week" line is cut with "…" on most pages. It also asks "Try What time is it?" with no clock. | most sheets with it | by eye | small
9. The Print page says "students see the level, never a grade". The paper says "Grade 3 · Level 8". | every level sheet | small
10. Four-box cards break equations over 2 or 3 lines. | G4 26 of 48, G5 30 of 44, G2 22 of 52 sheets | script | small
11. The menu says "7 kinds of page". There are 14, and Number of the Day. | small
12. Step practice says "Use the bar" when half the pictures are ten frames. "Short sheet" prints on the student page. | small

## 7. Recommendations (new only)
| ID | Change | Helps | Impact | Size | Depends on | What could go wrong | Group |
|---|---|---|---|---|---|---|---|
| 26-08-R1 | Move the 23 late skills to the right week | Grades 1 to 3 most | H | M | nothing | a level may get too full | 1 Fix now |
| 26-08-R2 | Spread repeated facts in every sheet style, as Across does, and test every style | all | M | S | nothing | old codes must still make the same sheet | 1 Fix now |
| 26-08-R3 | Help for Print and Written methods. Keep Help and Feedback off Next and Print | teachers | M | S | nothing | nothing | 1 Fix now |
| 26-08-R4 | Class echo after marking. Say it starts with the answer hidden. Hide Chain where there is none | all | M | S | nothing | nothing | 1 Fix now |
| 26-08-R5 | "Exchange" in Grade 5, "1 riyal", a code box that takes the whole code | all | L | S | nothing | nothing | 2 Quick win |
| 26-08-R6 | Show 3 sheet styles first, the rest under "All styles" | new teachers | M | S | nothing | a teacher looks for an old style | 2 Quick win |
| 26-08-R7 | The second half of 31 cards (minus, divide) | students who count or guess | M | M | nothing | more to read | 2 Quick win |
| 26-08-R8 | **Lesson skill first** (large, below) | every class, every day | H | L | mockup first | today's skill is very new: keep it untimed | 3 Bigger improvement |

### The large one in full
- **What:** in a lesson, a round starts with 4 problems on today's skill, then 6 from the ladder level.
- **Why a small fix is not enough:** the ladder follows weeks. Each time the calendar moves, lesson and level drift apart again.
- **Small first version:** Grade 1 addition and subtraction.
- **Steps:** 1. Mockup. 2. List the skill of each lesson. 3. Join the two parts in a round, on board and on paper. 4. Test every calendar row.
- **Rough usage (a guess):** 1 to 1.5 million tokens.
- **We know it worked when:** every lesson that has a fluency skill shows it in its own round.
- **Files and storage:** under 1 MB.

## 8. Remove, merge or simplify
- Fourteen sheet styles: show Across, Eight-up and Number of the Day first.
- "Run a drill step by step" and the three big cards do the same job. Keep one.
- Take "digits make a fraction" and "digits make a clock time" off Number of the Day.

## 9. Worth rethinking
- **The level follows the week.** It could follow the lessons the class was taught.
- **Repeat (not decided yet):** Grade 1 meets facts within 10 late, because Base Ten comes first. A 2 minute facts strand from week 1 would help.
