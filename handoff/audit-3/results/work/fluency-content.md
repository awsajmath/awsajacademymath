# Number Fluency, the content side (part 8, helper nf)
Version audited: 6b2c26af. Features F50 to F56, F112, F113. Changes 505, 520, 535, 553.
Read from the code and the data in node, with no browser. The look, touch and speed belong to the browser reader.

## In short
- The math is very strong. I found 0 wrong answers.
- Today's skill is there for 945 of 952 lessons. It matches the title of the lesson in every one. It is the best new part of fluency.
- What is left is small or medium: one lesson that should have it and does not, one word the owner changed, one kind of question with 2 good answers, and a few lessons where the same problem comes back in most rounds.

## What I did
| What | How many | Result |
|---|---|---|
| Today's skill, every problem in the 7 grade files | 45,360 problems in 945 lessons (12 rounds of 4 each) | See the next 4 rows |
| - number sentences solved again by my own solver | 15,231 | 0 wrong |
| - other problems in words (money, time, measures, fractions, stories) | about 6,900 different: 4,542 solved again, the other 2,357 read by kind (1 or 2 of each kind) | 0 wrong |
| - problems with a picture | about 13,200 different: 5,447 solved again from the numbers that draw the picture, the rest read by kind (1 to 2 for each kind or lesson) | 0 wrong |
| - title of the lesson beside its skill name and 1 problem | all 945 lessons | 0 wrong skill |
| Read by eye: title, I can, card, and 8 problems | 67 lessons, Pre-K to Grade 5 | 67 match |
| Strategy cards of today's skill | 1,171 different cards, 1,240 sums in them | 0 false |
| Strategy cards of the ladder | the 206 skills that have one (43 old extra skills have none) | Read. All true |
| Ladder facts (F50, F55) | 14,255 facts in 249 skills and 126 levels | 0 wrong in those solved again (14,183 of them; I read the other 72 shape, time and half facts: right) |
| Rounds of 20 made with the site's own code | 150,000 problems, 400 for each skill and level | Repeats only where a skill has fewer than 20 facts |
| Help lines (strategy under a problem) | 9,341 facts, 2,082 sums in the lines | 0 false |
| Written methods (F53) | 3,000 problems, 300 for each of 10 methods, with their worked grids and step sums | 0 wrong |

I also ran the site's own checks for written methods (6,676 passed), Number of the Day (546,013 answers, 0 wrong) and print (4,623 facts, 0 wrong). These are their checks, not mine.

## Each feature
| Feature | Result | Why |
|---|---|---|
| F50 Start a round | Works | Facts are right. No fact comes twice in a round when the level has enough facts. Only Pre-K Level 1 (14 facts) repeats in a round of 20. |
| F51 Strategy cards | Works with a fault | Every card is true, 3 short steps, and the last step has the answer. A few old extra skills show a card on another idea (fault 6). |
| F52 Change in the middle | Not checked | This needs the browser. |
| F53 Written methods | Works with a fault | All answers, exchanges and grids are right. Grade 5 multiplying says "Regroup" (fault 2). |
| F54 Printed sheets | Not checked by me | I only ran the site's own checks. The 3 page checks need a browser. |
| F55 Groups, levels, this week's level | Works | All 18 levels in 7 grades have right facts at the right size for the grade. I did not test groups or borrowed lessons on the screen. |
| F56 Assign fluency | Not checked | This needs the browser. |
| F112 Today's skill first (505, 553) | Works with a fault | See faults 1, 3 and 4. |
| F113 Only choices that work (520, 535) | Partly checked | The code gives Chain only where a chain can be made, and never in Pre-K and K. I did not press the buttons. |

## Faults
| No. | Fault | Where | Count and how I counted | Severity |
|---|---|---|---|---|
| 1 | The lesson has no today's skill and no level. Fluency falls back to Level 9 ("Practice: greater, 1 more and 1 less"), which is not its topic. The lesson has easy quick questions (Is it cut into equal parts?). | k-equal-parts (Kindergarten, Equal parts) | 1. I compared all 952 lesson folders with the 7 grade files. | Medium |
| 2 | The steps say "Regroup 2 tens". The owner's word is "exchange". Grade 3 and 4 adding was changed to "Exchange 10 ones for 1 ten", but multiplying was left. | Written methods, Grade 5, both methods. The words come from toolscol.js lines 78 and 205; nfwritten.js line 131 changes them only for adding. | 600 of 600 Grade 5 problems I made | Medium |
| 3 | "Estimate 604 + 49" has one answer, 650. The question does not say which place. The lesson's own rule is "a ten or a hundred", and its card changes 119 to 100. So 600 + 0, or 500 − 30 for 496 − 31, can also be good thinking, or a student may round 119 to 120. Only one is marked right. Grade 3 says "Nearest 100: 470 + 411 is about", which is clear. | g2-estimate-answers | All 48 different problems in 1 lesson | Medium |
| 4 | The same problem comes back in most rounds, so a class that plays twice sees it again and may just remember it. | One problem is in all 12 rounds in: pk-select-shapes-for-a-purpose, k-estimate-on-a-number-line-to-20, g1-add-by-making-10 (9 + 1), g1-count-sides-on-2d-shapes, g1-count-vertices-on-3d-shapes, g1-count-edges-on-3d-shapes. Fewest different problems: 5 (g1-find-a-quarter, g1-count-edges-on-3d-shapes, pk-my-day-and-night, pk-3-d-shapes-in-the-environment). | One problem in 9 or more of the 12 rounds: 40 lessons. Fewer than 8 different problems: 10 lessons. The middle lesson has 35. | Small (most of these are shapes, where few questions exist. 9 + 1 is easy to change) |
| 5 | 9 + 1 is given in every round of "Make 10 to add". It does not need making 10. | g1-add-by-making-10 | 12 of 12 rounds | Small |
| 6 | The card is not on the skill's name. "1 more and 1 less within 5" shows 3 + 2. "Comparison to 10" shows 6 + 3. "Doubles to 6" shows 4 + 4 = 8. | Extra skills PK-2, K-5, PK-m-double. These are old skills outside the ladder, picked by hand only. | 3 skills, read by eye | Small |
| 7 | "10³ means 3 tens multiplied." An English learner can read this as 3 × 10 = 30. The sum beside it (10 × 10 × 10) is right. "10³ = 10 × 10 × 10. Three 10s." is clearer. | Card of G5 Level 1, Powers of 10 | 1 skill (and the reviews that use it) | Small |
| 8 | "Add 10, then take away 1: 50 + 10 = 60, 60 − 1 = 59" is the help for 50 + 9. It is true, but it is harder than 5 tens and 9 ones. | Help line of G2-1, G1-c-tens, G1-11 | 9 facts of 9,341 | Small |
| 9 | Words do not agree: "There are 1", "3 centimeters and 1 millimeters". | Class echo of today's skill | At least 12 lessons, found by a word search for "are 1" and "and 1" | Small |
| 10 | Old or mixed words. "Square-based pyramid" in Grade 1 (US: square pyramid, as in Grade 5). "10 and a bit" (an extra skill). "Football" in 60 problems and "soccer" in 33. | Grade 1 cards and ladder, Grade 4 and 5 tables | Word search | Small |
| 11 | Four-digit numbers with no comma: "2 × 500 mL = □ mL, 1000", "500 + □ = 1000". Everywhere else it is 1,000. | g2-equivalent-capacities (9), g2-equivalent-masses (3), g2-make-connections (5) | 17 problems in 3 lessons | Small |
| 12 | One problem writes a negative number with a short hyphen and needs numbers below 0: "2t − 8 = -2". | g5-solve-2-step-equations | 1 problem | Small |

No serious fault found.

Not a fault: 6 Pre-K lessons (maps and building) have no today's skill on purpose. "8 + 11 = 19" in Kindergarten is what the lesson itself teaches.

## Scores (1 to 5)
| Area | Score | Reason |
|---|---|---|
| Teaching | 4 | A card with the lesson's own way, then 4 problems from easy to hard, then the ladder. The best idea in this part. Missing for 1 lesson. In 40 lessons the same problem comes back in most rounds. |
| Coherence | 4 | Today's skill matches the lesson in all 945. Number sizes, words and way of writing are the lesson's own. "Regroup" and "exchange" are mixed in Written methods. |
| Steps | 4 | Always 3 short steps, true, with the picture. The cards tell. 69 of 945 ask a question in a step. |
| ELL and SPED | 4 | Almost no sentence is longer than 9 words. One idea in each step. "3 tens multiplied" and "There are 1" are weak spots. |
| Accuracy | 5 | 0 wrong answers in about 45,000 today's problems, 14,000 ladder facts and 3,000 written problems, as far as the checks above go. The estimate question has one answer where more are fair. |
| Talk | 4 | Every card has a Class echo of 2 short parts, and every answer has a line to say. No card asks "How do you know?" |

Ease, visual and accessibility: not scored here.

## Strengths
- The first 4 problems start easy and grow. In Grade 3 "Use a fact you know": 7 × 9, then 7 × 90, then 3 × 900, then 270 ÷ 3.
- The card never uses a problem that is in the round, so it does not give an answer away.
- Written methods has the exact number of exchanges it promises (1, 2, or 2 to 4) in all 2,400 adding and subtracting problems.
- Money, names and foods fit Qatar. No dollars and no banned words found.

## Better ideas, most useful first
1. Give k-equal-parts a level and 4 quick problems.
2. Say "exchange" in the multiplying steps, in one place (toolscol.js), so the column tool agrees too.
3. Write the place in the Grade 2 estimate question: "Use the nearest 10: 604 + 49 is about".
4. In the 40 lessons with a problem that repeats, take turns: do not let the same first problem come in every round.
5. After the 4 problems, one short line to talk: "How did you do number 4? Tell a partner."

## Not checked
- The pictures as they look on the screen. I checked the numbers that draw them, not the drawing.
- About 7,800 different picture problems and 2,357 word problems were read by kind, not one by one.
- Buttons, sound, groups, Assign, printed pages, changing in the middle, and a real class.
- The teacher sheet codes, old codes, and the facts kept for sheets printed before 27 December.
