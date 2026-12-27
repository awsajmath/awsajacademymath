# Part 8: Number Fluency

Version audited: main 5fffb4e9a (PR 408), 25 December 2026. Pictures are in shots/08/, raw lists in data/08/.

## 1. What was checked

**In full, by script**
- Every stored fact in the 7 grade files (4,691) and the extra skills (1,792). 0 wrong.
- Printed sheets: 4,629 facts on 2,292 pages, and a second solver written fresh for this audit on 14,260 printed facts. 0 wrong keys.
- Number of the Day: 546,013 answers on 50,000 pages. 0 wrong.
- All 126 levels (18 per grade) against the week each skill is taught in Standard, Priority and Essential.
- Which ladder opens from each of the 824 Standard, 660 Priority and 449 Essential calendar rows.
- The strategy card and the Class echo on all 126 levels, 30 made-up rounds each (the reviewer used 200).
- The site's own fluency browser tests: 8 suites, 427 checks passed, 1 failed (see 08-16).

**By eye (sample)**
- Rounds on the board (1920) and Chromebook (1366): one at a time, four boxes, one student, marking, answers.
- The Fluency panel from about 12 lessons in Grades 1, 3 and 5, and the Number Fluency page in January.
- About 60 printed pages: every paper type, at least one page from every grade, Number of the Day levels 1 to 7.

**Not checked**
- Sound, real pens on the Promethean board, and a real printer.
- The Chain drill with picture questions. The Dark and Lavender looks were not opened.
- The "assign" test for fluency.

## 2. Scores

| Area | Score | Reason and example | What makes it a 5 |
|---|---|---|---|
| Ease of use | 3 | Good: one button starts a round, and Pause and change works. But the page always opens at Level 1, even in January, and 37 of 127 Grade 3 lessons open another grade's ladder. The teacher has to know to change it. | The panel always opens on this class's grade and this week's level. |
| Visual effectiveness | 3 | Problems are large and clear. But clock, money and shaded fraction questions break: the answer box is a tiny circle in the corner (08-02). Pre-K ten-frames print very small. | Picture questions as large and clean as number questions. |
| Teaching power | 3 | Short daily rounds, one by one answers, spaced review. But the strategy card has nothing for 46 of 126 levels and often shows a different skill. | Every level has its own strategy: picture, words, example. |
| Curriculum coherence | 3 | Levels follow the teaching order very closely in the normal case. 93 of 824 Standard lessons (11%) open the wrong grade, so this cannot go above 3. The within 1,000 and long written methods in the standards are missing. | Right grade every time, and all Common Core fluency standards on the ladder. |
| Step by step explanations | 2 | The strategy card is the only explanation. In Grade 5 Level 6 (unlike denominators) it showed place value 25 times out of 25. 36 of 81 levels with a new skill never showed it in 200 rounds. | Three short steps with a picture for each new skill. |
| ELL and SPED support | 3 | Clean screen, sound cue, untimed choice, big text, Class echo. But 7 seconds is the start time for every skill from 10 + 4 to 7/12 + 1/6, and the echo can speak about another skill. | Start time fits the skill, and an "extra time" choice is one tap. |
| Math accuracy | 5 | 0 wrong in every fact, sheet and key. | Copy this: two separate solvers check every fact. |
| Thinking and talk | 3 | Number of the Day and Class echo give talk. Drill rounds have no "how did you get it?" moment. | One "tell how" problem at the end of each round. |
| Accessibility | 4 | The page scan found one kind of fault: the 18 level bars are 16.6 px wide, below the 24 px minimum. | Bars at least 24 px wide, or one level list. |

Share of items with a math error: 0%.

## 3. Strengths to copy

- Facts are made by rule and checked by a second solver. Other parts of the site could copy this.
- Pause in the middle of a round to change the time, the level or the skill.
- Every sheet has a key and a code, so the teacher can mark it with the class on the board.
- Each drill has a short What, Why and When guide.
- No student data, no points, no game look.
- Levels start in the week a skill is taught or just after, with review built in.

## 4. Findings

| ID | What is wrong | Where | Count | How counted | Severity | Second look | Picture |
|---|---|---|---|---|---|---|---|
| 08-01 | The Fluency panel opens another grade's ladder. "The 5 and 10 times-tables" on the Grade 3 calendar opens Grade 1 Level 7 (7 − 1). "The 8 times-table" opens Grade 2 Level 6 (add across a 10). The topic of the week is also the other grade's. | Lessons that come from another grade's folder. numfluency.js line 27 takes the folder's grade. | Standard 93 of 824 (G3 37 of 127, G4 23 of 135, G5 17 of 109, G2 10 of 126, K 3, G1 3). Priority 64 of 660. Essential 43 of 449. | Script over the calendar, repeated by the reviewer | Serious | Yes, confirmed | wrong-ladder.jpg |
| 08-02 | Clock, money and shaded fraction questions are broken on screen. The answer box shrinks to a small circle in the card's top corner, "QR" is cut, and shown answers are tiny. In the setup panel the same box covers part of the Close button. | One at a time, four boxes, one student, marking, and the sample line. Printed sheets are fine. Class name "gq" is used for two different things (lines 129 and 230), and "gpic" too. | 8 of 247 skills (G1 2, G2 3, G3 2, G4 1). They are the topic of the week in 19 grade weeks: G1 3, G2 10, G3 6. | Script for skills, browser for the look | Serious | Yes, confirmed and found wider | b3-all.png, b2-cb-3--four-2.png, fraction-over-close.png |
| 08-03 | No strategy for the level's new skill, so the card shows another skill or no card. | Strategy card at the start of a round | 46 of 126 levels have none for their new skill. On 75 of 126 levels the card fits in under half of rounds. | 30 rounds each | Medium | Yes, confirmed | rounds-cb.jpg |
| 08-04 | The worked example on the card is one of the problems in the round, with its answer. | Strategy card | 98% of made-up rounds (reviewer) | Script, seen live | Medium | Found by reviewer | |
| 08-05 | The Class echo at the end says the answer to a problem before students mark it. It can also pick a weak fact ("5 plus 0 is 5") or another skill. | End of a round, default setting | Every round with the default setting | Browser | Medium | Yes: reviewer says small to medium, because it can be turned off | echo-before-marking.jpg, c-echo-g5.png |
| 08-06 | The Number Fluency page opens at Level 1 all year. On 11 January Grade 3 still says Level 1, beside a topic for Weeks 16 to 17. | number-fluency.html | All 7 grades | Browser with the date set | Medium | No | home-january-level1.png |
| 08-07 | 7 seconds is the start time for every skill. | Default settings | 126 of 126 levels | Read in the code | Medium | No | |
| 08-08 | Common Core written fluency is missing or thin: within 1,000 (3.NBT.A.2), adding and subtracting large numbers (4.NBT.B.4), multiplying large numbers (5.NBT.B.5). | Ladders for Grades 3 to 5 | 3 standards | Read against the standards | Medium | No | |
| 08-09 | Pre-K "across" sheets show ten-frames about one eighth of the page wide in large empty rows. One picture sheet repeats 4 + 4 and 1 + 1. | Pre-K sheets | Seen on 1 of 7 Pre-K papers looked at. Not counted for all. | Eye | Medium | No | pk-small-frames.jpg |
| 08-10 | On a Chromebook, "Start with today's choices" is below the fold in the lesson panel. | Lesson Fluency panel at 1366 by 768 | Every lesson with the panel | Browser | Small | No | |
| 08-11 | The unit letters cross the cell line on "Add and subtract lengths" in four columns. | One paper type | 1 skill | Eye | Small | No | bad.jpg |
| 08-12 | Weak games on Number of the Day: "digits make a fraction", "digits make a clock time". The math is right but has little meaning. | Levels 5 and 6 | 3 boxes | Eye | Small | No | nod.jpg |
| 08-13 | "1 riyals" on Number of the Day. | Level 7 | 1 line | Script | Small | No | |
| 08-14 | Asking for 10 sets of some picture skills gives repeated pages. | G1 and G2 Level 4 pictures | A few skills | Script | Small | No | |
| 08-15 | Priority opens a few skills before they are taught, because the ladder follows the week and not the lesson. | G2 Priority (10 or 100 more or less) | 24 lessons | Script | Small | No | data/08/fit.txt |
| 08-16 | One site test fails: "nothing picked: it says what to do". The cause was not found, so it may be the test. | nf_drillsheets_test.js | 1 check | Test | Small | No | |

## 5. Recommendations

**Group 1: Fix now**

1. **Open the class's own ladder (08-01).** Pass the calendar's grade in the lesson link, use it before the folder's grade, and add the 88 borrowed lessons to the level map of the grade that borrows them. The reviewer found that fixing the grade alone would open Level 9, so the map is needed too. Helps every teacher in Grades 2 to 5, most of all Grade 3. Impact high. Size S to M. Depends on nothing. Could go wrong: a lesson opened from Search has no calendar, so keep the folder's grade there and say which grade is showing.
2. **Give the picture questions their own class names (08-02).** Rename the two shared names and test all 8 skills in all drill types. Helps Grades 1 to 3. Impact high. Size S. Could go wrong: a style used only on print, so print one sheet of each.

**Group 2: Quick wins**

3. **Open the page at this week's level (08-06).** Show "Week 17: Level 9" as the first choice. Impact high. Size S. Could go wrong: a class that is behind. Keep the level bar beside it.
4. **Class echo after marking (08-05).** Move it after the last answer and take the fact from the level's new skill. Impact medium. Size S.
5. **Start time by skill (08-07).** Suggested: 5 seconds for facts within 10, 7 for other facts, 12 for two-digit work, 20 for fractions and decimals. Show the time on the card. Impact high for SPED students. Size S. the owner or a coach should confirm the numbers.
6. **Card example must not be in the round (08-04).** Impact medium. Size S.
7. **Bigger Pre-K pictures, unit letters inside the line, "1 riyal", wider level bars (08-09, 11, 13, accessibility).** Impact medium for Pre-K. Size S.

**Group 3: Bigger improvements**

8. **LARGE. A strategy for every level.** Today a round tests a skill but does not teach it.
   - Why a small fix is not enough: 46 levels have no strategy at all. Hiding the wrong card only leaves a gap.
   - What: for each of the 81 levels with a new skill, one card with a picture, three short steps, one example that is not in the round, and one matching Class echo.
   - First small version: Grade 3, the 11 to 12 new-skill levels, with mockups first.
   - Build steps: list the new skill of each level; write the strategy; draw it with the pictures the Steps already use; tie card, echo and level together; test that each card fits its level in 200 rounds.
   - Rough usage: 1 to 1.5 million tokens for all grades. This is a guess from earlier jobs, not measured.
   - How we know it worked: the card fits the new skill in 100% of rounds (today under half on 75 levels).
   - Files and storage: text and drawn shapes only, under 1 MB, no new files needed.
   - Impact high. Depends on 1. Could go wrong: the wording differs from the lesson, so take the words from the lesson that teaches the skill.

**Group 4: New additions**

9. **Written methods strand for Grades 3 to 5 (08-08).** Two or three untimed problems a week on grid paper: within 1,000, large numbers, long multiplication. Impact high for coherence. Size M. Untimed, because the standards ask for accuracy and method.
10. **"Tell how" ending.** The last problem of a round stays on screen with "How did you get it?" and one sentence frame. Impact medium. Size S. Could go wrong: longer rounds, so make it a choice.

## 6. Remove, merge or simplify

- Take the three weak digit games off Number of the Day (08-12).
- Eight sheet styles do nearly the same job. Show three first (mixed sheet, across, Ladder of 20) and put the rest under More.
- Remove the strategy card on levels where nothing fits, until recommendation 8 is built.

## 7. Worth rethinking

- **Facts within 10 come late in Grade 1.** Base Ten first is the owner's choice and is kept. But Grade 1 meets facts within 10 on the ladder only from Level 6 (Week 11) and Bonds to 10 as a lesson in Week 19. Kindergarten meets adding within 5 in about Week 25. A two-minute facts strand from Week 1, beside the calendar and not inside it, would help struggling students a lot.
- **One level for the whole class.** A low group often needs last year's ladder. The grade can be changed by hand, but nothing suggests it.
