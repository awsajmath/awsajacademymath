# The lesson player: F25 to F40, F85, F86, F89, F94 (second audit, version 9e7dcfd9d, 26 Dec 2026)
F36 and F91 (key word and word problem sound) are in hear-it.md. F34 is in 04b-slides.md and challenge.md. How each test was done, step by step: helpers/player-A.md, player-B.md, player-C.md.
## 1 What was checked
- By hand with real clicks, by 3 testers at 1366x768 (HP) and 1920x1080 (board): every feature in the table, mostly in Grades 2 and 3, some in every grade. iPad size in 3 lessons.
- Second look by a fresh reviewer, in other lessons and as a teacher's browser: all serious and medium claims (helpers/second-look-player.md). Where it changed a claim, this file has the new wording.
- By script: 160 Show answer slides, 526 unit rows for Next lesson, 2,850 "Harder" problems, 297 lessons for missing buttons, 103 jump pictures.
- Not checked: sounds by ear, a real board, printer or full screen, the live address, touch by finger, Next lesson by hand on Priority and Essential.
## 2 Scores
The first audit scored the player only inside parts 1 and 4, so there is no old number.
| Area | New | Why | What makes it a 5 |
|---|---|---|---|
| Ease of use | 3 | Back, Next, Slides and PDF keep the place. But Next is dead in 2 places, and Help's lit Next does nothing | No button that does nothing |
| Visual effectiveness | 3 | Calm and clear. The Talk first box covers the picture on teachers' screens; tool names overlap in Both view | Nothing covered at 1366x768 |
| Teaching power | 4 | Good pens, Magic pen, timer, group plans. A new problem on a slide cannot be taught (F38) | F38 works like Homework slides |
| Curriculum coherence | 3 | Two different minute plans in one row. Harder often leaves the skill | One plan; Harder of the same kind |
| Step by step | 4 | Steps and jumps come one by one (F40) | Steps follow a new problem |
| ELL and SPED | 4 | Word cards, tens first in Arabic, sentence starts, text to 180% | Names readable at 180% |
| Math accuracy | 4 | All 160 answers and rings tested were right. The Guide shows the old answer beside a new problem | Guide follows the problem |
| Thinking and talk | 4 | Talk first in every lesson | The listener has a sentence too |
| Accessibility | 3 | Slide dots 8 to 11 px, corner buttons 22 px, 216 of 222 pictures without a name | 24 px or more, names on pictures |
## 3 Old findings
| ID | Now | Seen |
|---|---|---|
| 04-09 tiny dots, no picture names | not fixed | 4 of 4 lessons; 216 of 222 pictures |
| Known fault: Show me Steps cut off on Warm-up at 1366x768 | fixed | 8 lessons, all 4 boxes, first to last step |
| Yesterday's rule: answers show only on Show answer | fixed | See F89 |
## 4 Features
| ID | Result | Steps and what happened | Scores (ease, visual, teaching, coherence, steps, ELL, accuracy, talk, access) | Better |
|---|---|---|---|---|
| F25 Slides, PDF, Both, Next, dots | works with a fault | 30 times Next and 6 times Back in 4 lessons, keys, all 3 views, unit list. No slide skipped. Faults 26-PL-05 to 08 | 3 3 4 4 n/a 4 5 n/a 2 | Dot button 24 px |
| F26 Whole class, 2 and 3 groups | works with a fault | Group from the grade page, plans of 20 and 13 minutes to the end, twice in one tab. Faults 26-PL-03, 04 | 3 4 4 4 n/a 4 4 n/a 4 | Card "Group 1 done. Start Group 2" |
| F27 Stop point, 11 long lessons | works | 4 opened. Card in the right place; day 2 opens at You Do | 4 5 5 4 n/a 5 5 n/a 4 | Next on the card must not skip You Do 1 |
| F28 Clocks and timer | works with a fault | Start, Pause, Plan, Set up, rounds, names, small. Faults 26-PL-09, 10 | 3 3 4 2 n/a 4 3 n/a 4 | One plan; "+1 min" |
| F29 Yesterday's homework, Homework, Extra Practice | works with a fault | Right homework 4 of 4, back to the same slide 4 of 4. Fault 26-PL-11 | 3 4 4 5 n/a 4 4 n/a 4 | Next at the end goes back to today |
| F30 Pens, board, zoom, undo | works with a fault | All pens, 2 slides, undo, zoom, Board, PDF. With a pen on, the corner buttons draw a dot | 4 5 5 4 n/a 5 5 n/a 4 | Corner buttons work with a pen on |
| F31 Text size, Settings, looks | works with a fault | Every switch on, off and loaded again; 3 looks in 8 lessons. Fault 26-PL-12 | 4 4 4 3 n/a 5 5 n/a 4 | Take away the switch that does nothing |
| F32 Show answer | works with a fault | 160 slides: every answer and ring right. Fault 26-PL-13 | 4 3 4 4 3 4 5 n/a 4 | Answer under the title bar |
| F33 Talk first | works with a **serious** fault | Right student ringed, sentence always there, 2 minutes shown. But the box covers the picture (26-PL-01) | 2 2 4 4 n/a 4 4 5 3 | PR 498 |
| F35 Key word highlights and cards | works with a small fault | 98 lessons by script, 25 cards by hand. 27 words have another Arabic word on the card than on the slide; 7 cards have no Arabic sound | 5 4 5 3 n/a 4 4 4 4 | One Arabic word for each idea |
| F37 Sum size, "I know because" | works | 1,145 of 1,146 sums as large as the directions. 3 of 75 explain slides have no start: g2-related-calculations 13 and 21, g2-compare-lengths 17 | 5 5 5 4 n/a 4 5 4 5 | Add the 3 |
| F38 Same, Easier, Harder | **serious** fault on slides | 38 problems by hand. All new problems and stored answers are right. Homework slides work fully. On lesson slides see 26-PL-02 | 2 4 2 2 1 2 3 2 3 | Do what Homework slides do |
| F39 Finish and Next lesson | works with a fault | 13 lessons on 4 pages, Mark as taught, Undo. Faults 26-PL-14, 15 | 3 4 4 3 n/a n/a 3 n/a 4 | Next lesson at the top of the card |
| F40 Number lines and jumps | works with a fault | 15 slides large, one full Steps. Fault 26-PL-16 | 5 4 4 3 5 4 4 n/a 4 | Heads on the 31 |
| F85 Feedback on problems, panels, windows | works with a fault | About 20 places opened, right name each time, never sent. "Arabic is wrong" is there | 5 4 4 4 n/a 5 4 n/a 3 | Red bar of a new problem |
| F13 Places without a Feedback button | list | New Same, Easier or Harder problem (its Guide button names the old problem); Help panel; unit list; empty Tools tab; Aa box | | |
| F86 Help in the lesson | works with a fault | "Show me this screen" is right, 9 steps, both sizes. 4 of 7 "How do I" jobs fail (26-PL-17) | 3 4 4 4 3 n/a 3 n/a 4 | Let the press do its work |
| F82 Windows without help | list | Lesson clock, Plan, timer Set up, Who does what, Stop card, unit list, More, Lesson menu, Yesterday's homework, tools' own "?" | | |
| F89 Answers hidden | works with a fault | 0 answers shown early; next problem and coming back stay hidden. Big view of "You Do answers" is smaller than the slide (43 to 24 px) | 4 3 4 4 n/a 4 5 n/a 3 | Big view fills the box |
| F94 Tens first in Arabic | works | 11 openings, 17 words read, all right. Shows on some slides where it does not help (money, 0.45) | 5 5 4 4 n/a 5 5 4 5 | Hide on money, clocks, decimals |
## 5 Strengths to copy
Homework slides: new numbers in the slide, and Guide and answer follow. The place is kept from Slides to PDF and Both. "Who does what" table. Magic pen. The 2 day stop point.
## 6 New findings
| ID | What | Where | Count | How counted | Severity | Second look | Picture |
|---|---|---|---|---|---|---|---|
| 26-PL-01 | Talk first box covers the picture (same as 26-04b-01) | We Do 1 | 643 of 722 lessons, G1 to G5 | Script and eye | Serious | Yes | 04-2x-talk-first-covers-picture.png |
| 26-PL-02 | **A new Same, Easier or Harder problem cannot be taught on a lesson slide.** Show answer is gray, Magic answer does nothing; Pen, Highlight, Magic, Zoom or Board close it (only the key P keeps it); Guide, Show me and Best tools stay on the old numbers; Next is dead; "Warm-up answers" has empty boxes | All lesson parts, not Homework | Every lesson tried | Hand | Serious | Yes, 4 lessons | 04-2x-new-problem-no-answer-old-guide.png |
| 26-PL-02b | Harder is often not harder, or another skill | G2, G3 | 791 of 2,850 by type (28%); 12 of 25 by eye. 57 are 2 or more grades up | Script, eye | Serious | Yes | 04-F38-harder-off-topic |
| 26-PL-02c | No buttons at all | G2, G3 lesson parts | 4,622 of 7,472 problems (62%) | Script | Medium | No | |
| 26-PL-03 | Next is dead at the end of a group plan | 2 and 3 groups | 7 of 7 | Hand | Medium | Yes | 04-F26-group-end-next-dead |
| 26-PL-04 | The second group opens on the last slide | Same tab | 7 of 7 | Hand, script | Medium | Yes | 04-F26-second-group-opens-at-exit |
| 26-PL-05 | First PDF press from Extra Practice or Homework jumps to Warm-up | Every lesson, first time | 14 of 14 | Hand | Medium | Yes | 04-F25-pdf-from-extra-practice-lands-warm-up |
| 26-PL-06 | Start card covers the PDF until Skip | PDF view | 7 of 7 | Hand | Medium | Yes | 04-F25-pdf-intro-card-covers |
| 26-PL-07 | Best tools names overlap in Both view on the HP (and on the board with 5 tools) | Both view | 10 of 10 lessons | Script, eye | Medium | Yes | 04-F25-both-view-best-tools-cut |
| 26-PL-08 | 148 lessons are in no calendar: no unit list, no week, no Yesterday's homework | Site | 148 of 952 | Script | Small | No | |
| 26-PL-09 | Two minute plans in one row: bar says Warm-up 14, clock says 5. In groups the clock still says 45 min | Every lesson | 10 of 10 | Hand | Medium | Yes | 04-F28-two-minute-plans |
| 26-PL-10 | The running timer covers Homework in the bar | Both sizes | 3 of 3 | Hand | Medium | No | 04-F28-timer-covers-homework |
| 26-PL-11 | After Yesterday's homework, Next shows yesterday's "Lesson done" card. Open there loads another lesson inside today's | Every lesson with the button | card 7 of 7 | Hand | Medium | Yes; the "inside" part is small to medium | 04-F29-yesterday-homework-end-card |
| 26-PL-12 | "Tools open blank" is not true, and "Lesson sequence timeline" changes nothing. Tool names overlap at 180% | Settings | 2 switches | Hand | Medium | No | 04-F31-blank-tools-switch |
| 26-PL-13 | The green answer covers Know it and Write it | I Do, We Do 1 | 23 of 72 slides; 12 of 30 in the second look | Script | Medium | Yes | 04-2x-answer-covers-write-know.png |
| 26-PL-14 | With groups set up, the end card hides Next lesson, Print and Back under the edge | HP | 3 of 4 | Hand | Medium | Yes | 04-F39-end-card-next-lesson-cut-HP |
| 26-PL-15 | Before a review day the card shows the date of the first time, and no word "Review" | 218 review days, Standard | 6 of 6 opened | Hand, script | Medium | Yes | 04-F39-next-lesson-old-date |
| 26-PL-16 | Jumps without an arrowhead | 5 G2, 3 G3 and 6 G1 lessons | 31 pictures: G1 12, G2 13, G3 6 | Script | Medium | No | 04-F40-jumps-no-heads |
| 26-PL-17 | Help's lit button does not work: Next and Show answer do nothing, Guide and Tools stay on step 1 (help.js lines 151 to 165) | Help, How do I | 4 of 7 jobs | Hand | Medium, fix first | Yes | 04-F86-lit-guide-stays-step-1 |
| 26-PL-18 | iPad: Homework is out of sight in the bar, and "Who does what" is behind Finish | 1180x820 | 2 of 2 | Hand | Medium | Found by the second reviewer | |
| 26-PL-19 | The test browser hides what teachers see (goal line, first visit tour) | All tests | all | Code | Medium | Yes | |
## 7 New recommendations
| ID | Change | Who | Impact | Size | Depends on | Could go wrong | Group |
|---|---|---|---|---|---|---|---|
| 26-RPL-1 | Talk first box: PR 498, waits for the owner's yes | All | H | S | Nothing | Smaller pictures | 1 Fix now |
| 26-RPL-2 | Help: let the lit button do its job, and test it | New teachers | H | S | Nothing | Test all 7 jobs | 1 Fix now |
| 26-RPL-3 | Groups: always open on slide 1; a card at the end | Group teachers | H | S | Nothing | | 1 Fix now |
| 26-RPL-4 | One set of minutes for bar, clock and groups | All | M | S | the owner picks which minutes | Old saved plans | 2 Quick win |
| 26-RPL-5 | Yesterday's homework ends with "Back to today's lesson"; PDF opens at the same part; start card closes by itself | All | M | S | Nothing | | 2 Quick win |
| 26-RPL-6 | End card: Next lesson at the top, real date, "Review" | All | M | S | Nothing | | 2 Quick win |
| 26-RPL-7 | 24 px dots, one tool on a line when narrow, arrowheads on 31 pictures, picture names | All | M | M | Nothing | | 2 Quick win |
| 26-RPL-8 | LARGE: a new problem goes into the slide itself | All | H | L | Nothing | See below | 3 Bigger improvement |

**26-RPL-8, full case.** Why small is not enough: turning Show answer on would still leave the pen closing the problem, and the Guide and Steps on the old numbers. Homework slides already do all of it, so the way is known. First small version: Multiply and divide facts in Grade 3, all lesson parts. Then all kinds with buttons, then Harder: stay in the same skill, or say "No harder one". Rough usage: 0.4 million tokens for the first version, 1.5 million for all grades with tests. It worked if, in 25 random problems, the answer shows, the pen writes, the Guide has the new numbers, and at least 22 Harder ones are truly harder. Storage: almost none. Needs a mockup first.
## 8 Remove, merge, simplify
Take away "Lesson sequence timeline". Use one name for Extra Practice (the bar says More practice) and one for Mastery (the bar says On my own). Three different "Lesson x of y" counts can be one.
## 9 Worth rethinking
The top of a lesson holds two rows of buttons, a clock, a timer and Finish. On an iPad they do not fit. A teacher uses about 5 of them each day.
