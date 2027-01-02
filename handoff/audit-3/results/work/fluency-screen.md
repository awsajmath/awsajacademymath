# Number Fluency on the live site, used like a teacher

Reader: nfb. Live site, 27 December. Main checks at 1366 x 768 (laptop), one lesson at 1920 x 992 (board). Code looked at: commit 6b2c26af.

**One thing to know about fairness.** An early text search of the audit folder printed one line about Number Fluency from the old scores file, which I was told not to open. I did not use it, but I did see it. A second reader should confirm these scores if that matters.

## Result for each feature

| Feature | Result | What I saw |
|---|---|---|
| F50 Start a round | Works with a fault | The time is asked first, with big tiles. Every round started. Faults: 2, 3, 5 below. |
| F51 Strategy cards | Works with a fault | Clear 3-step cards in Grade 3 and Grade 5. Four boxes skips the card for today's skill (fault 6). |
| F52 Change the drill in the middle | Works with a fault | Harder changed the level and all problems at once and began again at problem 1. The number of problems changed from 10 to 20. The level label lies over the buttons at 1366 (fault 7). |
| F53 Written methods, Grades 3 to 5 | Works | Grade 3, Week 15. I went through 518 - 339 in 7 steps to 179, which is right. "Your turn first" comes before the steps. Correctly hidden for Grade 1. |
| F54 Printed sheets | Works, as far as opened | 15 kinds of page. Choices that do not fit are grey and say why. Set code, answer key and Mark with the class all open, and the code was found. I did not print. |
| F55 Groups and levels | Works with a small fault | Each group keeps its own grade and level. "Use the suggestion" puts the level right, but the note and its button stay on the screen after it is pressed. |
| F56 Assign fluency | Works, as far as opened | Four numbered steps: facts, practice, days, where. I stopped before Seesaw or Google Classroom. At 1366 those two buttons are cut and need a scroll. |
| F112 Today's skill first | Works with a fault | Matches the lesson in Grade 1, 4 and 5. k-equal-parts has none (fault 4). Choosing Chain leaves it out without saying so. |
| F113 Only choices that work | Works on the home page, **fault in lessons** | Fault 1. |
| F113 Hidden answers | Works with a fault | Hidden at the start of every round. Fault 2. |
| F113 Help for the open screen | Works | Help in a round said "You are on: Number Fluency: a round" and offered 4 short steps for that screen. I did not run the 4 steps. |
| PR 535 Numbers in the top bar at 1366 | Works for 10 and 20 | 10 fit in one row. 20 fit in two rows (18 and 2), small but all in sight. 30 is not offered in Settings, step by step or the pause bar (10, 15, 20 only), so I could not see it. |
| k-equal-parts: level that opens | Level 9 of 18 | Facts: which is greater to 10, 1 more and 1 less to 20, how many to 10. Not the topic of the lesson. |

## Rounds I played (6) and solved

1. Grade 3, home page, One at a time, 10 problems, changed from Level 8 to Level 9 in the middle.
2. Kindergarten, k-equal-parts, Say it, 11 problems. I marked one Wrong and it came back after 2 more problems.
3. Grade 5, g5-add-mixed-numbers, at 1920: 4 of today's skill, then 6 ladder problems.
4. Grade 1, g1-add-three-1-digit-numbers, Four boxes, 8 problems.
5. Grade 4, g4-round-within-1000000, Chain, 1 chain of 3 (5 steps).
6. Pre-K, home page, One student. I stopped at problem 3 of 20.

Written methods was one more: Grade 3, 1 problem of 3.

**No wrong answer in any answer I saw.** One answer in round 2 was not seen. The Pre-K answers were not shown.

## Scores

| Area | Score | Why |
|---|---|---|
| Ease of use | 3 | Easy at 1920. On a laptop, inside a lesson, main buttons are cut or out of sight. |
| Visual | 3 | Problems are very big and clear. Overlaps and cut text at 1366. |
| Teaching | 4 | Strategy first, then practice, then marking with a picture. |
| Coherence | 4 | Today's skill matched in 3 of 4 lessons. |
| Steps | 4 | Written methods are very clear. Four boxes skips the card. |
| ELL and SPED | 4 | Short sentences, pictures, Class echo, No timer. The suggested 7 seconds is short for Pre-K and Kindergarten. |
| Accuracy | 5 | No wrong answer seen. |
| Talk | 4 | Class echo and Say it get every student speaking. |
| Accessibility | 4 | Keys work in a round. The empty box is not named for a screen reader. |

## Faults

No serious fault found.

| No. | Severity | Where | Fault | Tries and size |
|---|---|---|---|---|
| 1 | Medium | Fluency panel in a Kindergarten lesson | Chain is offered but does nothing when pressed, and there is no message. The home page hides it. | 2 presses in k-equal-parts. The code (nfswitch.js line 122) always lists it, so by the code it is in all 120 Kindergarten and 110 Pre-K lessons. I pressed it in one lesson only. |
| 2 | Medium | Say it and One student | After the teacher shows one answer, every later answer is already showing before the student speaks. | Seen on problems 2 to 11 of round 2. By the code it is only hidden again when a new round starts. |
| 3 | Medium | Four boxes, last set, in a lesson at 1366 | The bottom bar is too wide. "Done" is off the screen, "Back to the lesson" is nearly off, "No timer" is cut. Stop still works. | Seen once, Grade 1. |
| 4 | Medium | k-equal-parts | No today's skill. The round is off the topic. | One lesson. See fluency-content.md for the wider count. |
| 5 | Medium | Today panel in a lesson at 1366 | The main Start button is out of sight in Grade 4 (Chain chosen) and cut in Kindergarten. It lies over the Topic of the week card in Grades 4 and 5. | 3 of 4 lessons. Fine at 1920. |
| 6 | Medium | Four boxes with today's skill | No strategy card and no time question for today's skill. Chain drops today's skill without saying so. | Seen once each. |
| 7 | Small | Pause bar at 1366 | The level label lies over Easier and goes behind Harder. | 2 of 2 (Grade 3 and Pre-K). |
| 8 | Small | Next lesson on the same device | Say it carries over from Kindergarten to a Grade 5 lesson. No drill button is lit, and the panel has no Say it button. | Seen once. |
| 9 | Small | Result screen in a lesson at 1366 | "Play again" sticks out of its button. Three buttons go past the card. One fact reads "Which is greater: 9 or 6? = 9". | Seen once. |
| 10 | Small | Marking screen in a lesson at 1366 | Two lines of text at the bottom run into each other. | Seen once. |
| 11 | Small | During a round | A black tip covers the first problem numbers while the mouse rests on the problem. | Seen in more than one round. |
| 12 | Small | Home page round | The title says "This lesson's mix" when no lesson is open, and "Whole class" when a group is chosen. | Seen in rounds 1 and 6. |
| 13 | Small | Home page line | It says "10 facts, 7 seconds each" even when 20 problems and No timer are chosen. | Seen once. |
| 14 | Small | Home page at 1366 | A big empty yellow area pushes Start below the first screen. Help and Feedback cover part of "Follow the ladder". | Every opening. |
| 15 | Small | Teaching words | The Grade 4 chain goes x2, ÷2, x2, ÷2, x10, so it goes back and forth. In Class echo, the strategy said together does not match the one just shown for 8 x 9. The mixed number card does not show parts that make more than 1, which problem 4 needs. | One example each. |

**Not proven.** With 5 seconds chosen, each problem lasted about 8 or 9 seconds in this remote browser. The code looks right. Please try it on a real laptop.

**Not Number Fluency.** A red "Time is up: rotate" note showed on each lesson I opened and covered part of Homework at 1366. It may be left over from a station timer in this browser.

## What is strong

- The problem fills the screen and is easy to read from the back.
- The time is asked first, and No timer is always there.
- Written methods is the best screen: one column lit, one short sentence, one step at a time.
- A wrong fact comes back in the same round.
- Marking shows the picture, the strategy and the Class echo.

## What would make it better, most useful first

1. Hide the answer again on each new problem.
2. Make the lesson panel and the Four boxes bottom bar fit at 1366.
3. Take Chain out of the Kindergarten and Pre-K lesson panel, and add Say it.
4. Show the strategy card before Four boxes.
5. Give Pre-K and Kindergarten a longer suggested time.

## What I did not open or check

- The printed pages themselves, Number of the Day, Recording paper, My sheets and Paper options.
- Marking a sheet after "Start marking".
- Seesaw, Google Classroom, the student page and the student link.
- Written methods in Grades 4 and 5, and problems 1 and 3 of Week 15 on the board.
- A Grade 2 round, chains 2 and 3, and changing the time in the middle of a round.
- 30 problems in the top bar.
- At 1920, only the Grade 5 lesson. The home page, written methods and sheets were seen at 1366 only.
- Dark and Soft lavender, sound, and a touch board.

I put the group level and the number of problems back to the usual choices. Nothing was sent.
