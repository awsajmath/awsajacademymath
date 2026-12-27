# The written Steps (part 5: F101, F102, F44; PRs 510, 517, 523, 531, 534, 536, 547, 571)

Version 6b2c26af. Data read: every file in `lessons/steps-write` (952 lessons and 138 review days, 24,601 problems, 97,951 steps). A script joined each problem to its slide text, picture words and answer. The script could not join 69 problems. 68 are in `g2-estimate-answers`, `g3-estimate-answers` and `g4-round-to-check-answers`. I compared the last step of those with the slides by eye, and they agree. One, in `g2-read-time-on-a-digital-clock`, was not checked.
**Not checked:** I did not open the Steps window in a browser. I read the words, the picture data and the code. So "draws as it speaks" and "the same step number" are judged from data and code only. A picture may still look wrong on the screen.

## Changes, one by one
| PR | Promised | Verdict | What I opened | Fault and where | Severity |
|---|---|---|---|---|---|
| 510, 517, 534 | Challenge Steps draw as they speak | Not judged on screen. The data is there | 2,523 challenge problems (★★★): 2,386 have a written picture. 137 have none, and the window must make its own. Picture list and step count differ in 10 | 38 of the 137 tell the student to draw, color, put or make something, for example `g2-horizontal-and-vertical` You Do 4. They need a look in the window | Not rated |
| 523 | One question before the answer, a Why at the end | Works with a fault | All 24,601 by script, 150 by eye | Every problem has a Why. 23,976 (97%) ask a question. 625 ask none. In 1,726 (7%) the only question comes after the answer was already said | Medium |
| 531 | Test only | Works | The change itself | Nothing on the site changed | None |
| 536 | As many number boxes as the slide | Works | Data and code. "Start at 12, add 2": slide, Steps and answer all stop at 20 | Not seen on the screen | None |
| 547 | Class echo and Steps use the same answer | Works with a small fault | All 2,523 challenge echoes by script. 63 read by eye | 4 still use another right example: `g1-partition-numbers-to-100` youdo-9 (echo 59, Steps 15), `g4-area-of-compound-shapes` youdo-7 (16 + 4, Steps 12 + 8), `k-compare-any-two-numbers` youdo-7 (50, Steps 55), `pk-composition-of-6-7-and-8` youdo-5 (7 and 1, Steps 5 and 3) | Small |
| 571 | Guide and Steps window show the same step and problem number | Not judged on screen. The code does it | Code: the Guide now reads its number from the window | None seen in code | Not rated |

F44 (Steps on homework and tests), by script only: all 21,713 homework problems have steps. 16 say only "Answer." See fault 5.

## What the script found
| Question | Result |
|---|---|
| Do the Steps end on the slide's answer? | 23,227 problems have an answer on the slide that could be compared. 1,695 did not match word for word. A second filter left 122, and I read about 110 of them. None is a wrong answer. The rest have the same final number, and the key adds working or other examples |
| Do the numbers belong to today's problem? | 737 goals have a number not in the slide's text. I read 60. All come from the picture or are counts like "2 numbers". 158 Steps use fewer than half of the slide's numbers. I read about 110. All are fine (choices not taken, or "find 3 ways") |
| Is every equation true? | About 37,000 number sentences. None is wrong. The false ones on the list are the mistake that the student must find |
| How long are the steps? | Middle 8 words. Longest 29. 4,142 steps (4%) have more than 14 words or numbers. 874 have more than 18 |
| How many steps? | Most have 3 to 5. 85 have 7 to 10 |
| UK words | None that breaks a decision. "Exchange", "rectangular prism", "ten frame", "parentheses" are used. "Football" is in 35 problems, the same as their slides |
| Raw code | None seen by a student. The marks for a pause ("||", 562) are taken out by the player |

## Scores
| Area | Score | Reason |
|---|---|---|
| Teaching | 4 | One clear idea a step, good strategies (make ten, exchange, compare from the left). Long multiplication by 2 digits says each row in one jump. |
| Coherence | 3 | The Steps fit the slide in every normal problem. But one third of the challenge problems ask for 2, 3 or all ways, and the Steps stop after fewer. |
| Steps | 4 | Short, in order, true. The fault above keeps it from 5. |
| ELL | 4 | Short plain sentences and repeated patterns. Some lines are packed with numbers. |
| SPED | 4 | Small steps and one action each. A small group of last steps lists 6 to 8 facts at one time. |
| Accuracy | 5 | No wrong answer and no false equation found. |
| Talk | 3 | The Why is there every time. About half of the problems (12,437) ask only for a sum or a missing number, and 1,726 ask it after the answer was said. |

## Faults
1. **Medium. "Find 3 ways", and the Steps show fewer.** 1,001 challenge problems ask for 2 or 3 ways, numbers, pairs and so on. In 859 the Steps leave out at least one way that their own answer line gives. Only 30 of the 1,001 use a word like "another" or "also". The goal still says "3 ways that work". Examples: `g4-prime-numbers` youdo-6 (find all 3 ways, Steps end on 7 + 23), `g5-convert-customary-units-of-weight-and-capacity` youdo-6, `g1-divide-by-10` youdo-6 ("Find all", Steps end on 40 ÷ 10). In my 30 challenge problems, 17 ask for more than one way and stop after one. The owner's line for tools, "Now find another way.", would mend it.
   How counted: the slide's words (2, 3, two, three with ways, pairs, numbers ...), then numbers in the answer line that no step has.
2. **Medium. The question comes too late.** In 1,726 problems (7%) the only question asks for a number that an earlier step already said. "Count in 8s, 7 times: 8 ... 56. That is 7 jumps. So 7 × 8 = ?" 642 are in warm-ups. All of these are worked out with the player's own rule for questions, run outside the browser, so the count is close, not exact.
3. **Small. No question.** 625 problems (3%), most in Kindergarten (172) and Grade 1 (166). Example: `k-count-in-10s` You Do 3.
   482 more written questions were made for another number of steps than the file has now. The window may cut the steps in another way, so I do not call these a fault. Somebody should open 10 of them.
4. **Small. The Why is only a sum.** 1,290 (5%), most in Grade 1 (327). Many are a useful check ("5 × 2 = 10" for 10 ÷ 2). Some say nothing new: "8 and 5 make 13". Another 603 say "7 jumps of 8 land on 56". 21 repeat a step word for word.
5. **Small. Homework steps that teach nothing.** 16 problems have one step, "Answer.", for example `g1-compare-objects` homework 8 and `g3-roman-numerals` homework 7. No homework problem has a written Why. The window may add its own, which I did not see.
6. **Small. A goal with a hole.** 460 goals in 275 lessons read "We find: 243 + 172 = ." The box is gone and no "?" stands there. The goal bar in the window prints these words.
7. **Small. An empty goal.** 660 challenge goals say only "We find: one that works." or "We find: an answer that works."
8. **Small. Packed last steps.** `k-fact-families-the-eight-facts` ido-1 says 8 facts in one step. The line plot lessons in Grade 3 have 28 words.

No serious fault was found.

## Strengths
- The Steps are right. I found no wrong answer in 23,227 and no wrong number sentence in about 37,000.
- "Find the mistake" problems name the mistake and then do it right (`g1-subtract-across-10` wedo-3).
- Many hand-written questions make students think: "Where should the string start?", "To round up, what must the thousands digit be?", "Does an acute angle open more or less than a quarter turn?"
- Wrong choices are answered one by one, with a reason.
- The best Whys give the idea: "Area is the number of squares, not the number of rows."

## How I read by eye
150 whole Steps (seed 303, 21 or more a grade, 30 of them challenge) beside the slide's words, its picture words and its answer, as a student and as a coach. No math error in the 150.
