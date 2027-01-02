# Part 3 Intervention: the content side (no browser)

Version 6b2c26af. Features F22, F23, F24, F109, F111, F114. Changes PR 501, 503, 504, 509, 529, 537, 543.
Nothing was looked at in a browser here. How each page looks and presses is for the browser helper.

## What was read and run
- All 236 Catch-up lessons (244 places in 8 strands): the example, the practice and the 2 question check, from the slides. Pictures were read as their labels and shape counts, not seen.
- Every Extra Practice, We Do and You Do problem of those lessons compared with the paper it prints (1,192 slides; 32 have no paper on purpose).
- `home/nextstep.js` run in node with made-up groups, day by day through all 177 school days: 6 grades x 3 paths x 3 paces = 54 school years, starting 2 grades behind. Also a late group, a Not yet, a change of path and all lessons passed early.
- 72 reteach picks (24 written, 24 from Mastery Practice, 24 made by the problem engine). All 5,047 engine picks were looked up.
- `clips.json` and `pathways.json` counted. The files behind the links were not opened.

## Results by feature
| Feature | Result | Teaching | Coherence | Steps | ELL and SPED | Accuracy | Talk with a reason |
|---|---|---|---|---|---|---|---|
| F22 strands, rungs, short path (data only) | works | not scored | 4 | not scored | not scored | 4 | not scored |
| F23 Catch-up path | works with a serious fault | 4 | 3 | 4 | 4 | 3 | 4 |
| F24 what a group does next | works with a fault | 4 | 3 | 4 | 4 | 4 | not scored |
| F109 one next step on 3 pages | works with a fault | 4 | 3 | 4 | 4 | 4 | not scored |
| F111 bridge lessons, example teaches the check | works with a serious fault | 4 | 3 | 4 | 4 | 3 | 4 |
| F114 reteach page (picks only) | works | 4 | 4 | not scored | 4 | 4 | not scored |

- "Steps" for Catch-up means the order example, practice, check. The Show me steps were not opened here.
- F22 lessons outside the Catch-up path were not read here, so they have no teaching score.

| Change | Result (as far as the content shows) |
|---|---|
| 501 | Works with a fault: faults 2, 3 and 4 |
| 503 | Works |
| 504, 529 | Works: Form A comes with a new strand, a retest marked given does not come back, no day in 54 years was late or empty |
| 509 | Works with a serious fault: fault 1. Fault 5 lists the gaps left |
| 537 | Works: picks are there for all but 6 questions outside the strand tests |
| 543 | Works with a serious fault: fault 1 came back after it |

## Faults

### 1. SERIOUS. The board and the paper show different problems in 52 of 236 Catch-up lessons (22%)
60 problems: 40 of them in the 2 question check, 20 in the practice.
The slide number in `lessons/intervention/catchup.json` points to one Extra Practice problem. The paper and the answer key print another one. Both are right as math, but the class sees one question and writes on another. The key then marks the paper, not the board. The Passed or Not yet decision rests on this check.

| Lesson | On the board | On the paper and in the key |
|---|---|---|
| g1-add-across-a-10, check 2 | Find 18 + 4 | Complete 5 + 6 = 10 + __, 8 + 7 = 10 + __, 9 + 4 = 10 + __ |
| k-count-from-50-to-100, check 2 | Count backward from 65 | Complete the number track with 80, 84 and 86 (forward) |
| g2-odd-and-even-numbers, check 2 | I am even, between 13 and 21. Find 3 ways | 18 is even. Write it as a doubles fact |
| g1-solve-one-step-word-problems, check 2 | 16 stickers and 9 stickers, how many fewer | 7 red cars and 8 blue cars, how many in all |
| g2-subtract-a-2-digit-number-from-a-3-digit-number, check 2 | Make your own, answer 276, 2 ways | 302 - 45 |
| g5-solve-problems-with-multiplication, check 2 | 126 x 5 | 86 x 5 |

- The published copy has the same fault: its 60 slides were unpacked and are the same as in the repo, and so are the papers.
- 11 of the 40 check problems on the board are now 3 star challenges. The site's own rule says a check has none.
- Counted 2 ways: the site's own `lessons/_kit/check_catchup.py` (60 problems, 71 lines in all) and a separate comparison of the words on the slide and the paper (54 clear differences, all inside the 60). The other 6 were opened as text: they also differ.
- Likely cause: Extra Practice problems were added and put in a new order after the Catch-up list was made. The list was not updated. No other script in the repo runs this check, so nothing warned anyone.
- Repair to consider: run the check with `--write`, read the 60 lines again, and add the check to the publish check.

### 2. Medium. The first strand never asks for the start grade after Form A
A teacher must choose the starting grade when the group is made. They can also say "I will give it later". After "Mark given" the card goes straight to a lesson at the guessed grade. It does not say "Use the Form A results". Every later strand does ask ("Choose the start grade").
Count: the first strand in all 54 walked years, and a group made in the middle of the year.

### 3. Medium. Two messages disagree after the last Catch-up lesson
When every lesson is passed, the card says "Practice until the strand retest" with its date. The Catch-up list under it says "Every lesson is passed. Give the strand retest." The lesson's end card says "Give the strand retest (Form B)."
In one walked Grade 3 year this was 29 November, with the retest on 5 January. A teacher could give Form B 5 weeks early.
Places: `home/nextstep.js`, `lessons/intervention/catchup.js`, `lessons/player/catchup.js`.

### 4. Medium. The path does not stop at the group's own grade
A Grade 3 group that starts at Grade 1 is told to teach Grade 4 and then Grade 5 lessons before its retest. On the Catch-up path, above-grade lessons came in all 15 walked years for Kindergarten to Grade 4: 25 to 67 lessons of about 90 to 118. This is the fastest case, one lesson passed each day. The start grade choice already stops at the group's grade. The lessons do not.
Short path: 6 to 33 lessons. Full path: 0 to 20.

### 5. Medium. The check asks something the example does not teach (7 lessons)
These stay after fault 1 is mended, because they are in the exit question.

| Lesson | Gap |
|---|---|
| g5-fraction-line-plots | The example and practice only read a plot. The check draws one and finds 3 x 3/4 |
| g5-solve-problems-with-division | The example is a part-whole model. The check rounds a remainder up. The one remainder problem in practice rounds down |
| g4-partition-numbers-to-1000000 | The check asks 58,274 = 50,000 + 7,000 + __ + 70 + 4 (1,200). Only the usual way is taught |
| k-compare-lengths-and-heights | The example and practice are about taller and shorter. The check asks for the longer pencil |
| k-count-from-50-to-100 | The example only counts forward. The check also counts backward from 88 |
| g2-interpret-bar-charts | The scale in 2s, with a bar between 2 lines, is only in the check |
| g1-order-lengths-and-heights | All the work is shortest first. The check is longest first |

### 6. Small
- 2 second checks are about something else: g1-compose-and-recompose-shapes (count 5 cubes) and pk-compare-numbers-to-10 (find 2 dominoes with the same total).
- g1-sort-3d-shapes: both check questions have the same answer, "C, the sphere".
- 6 Catch-up titles have UK words on the card and in the list, while the slides have US words: Recognise a half, Recognise a quarter, Recognise and describe 2D shapes, Recognise and describe 3D shapes, analogue, kilometres.
- A lesson marked Taught on the Short path is skipped by the card after a change to Catch-up, but the Catch-up list still shows it as the one to teach now.
- Reteach: 86 of 5,047 engine picks (1.7%) no longer point to a problem. 20 fall back to the same kind of problem. 66 fall back to any Mastery Practice problem of the lesson, which may be another skill. 6 questions outside the strand tests have no pick.

## What is good
- No wrong answer was found in the 236 lessons. 345 number sentences in the answers were also checked by computer. It marked 25, all because it cut a number short. Those 25 were read by eye and are right.
- 112 lessons have 2 short examples because their check asks 2 skills, and most fit well.
- The words are short and plain. Most lessons have a "Who is right? Why?" with a sentence to say.
- Home, My Teaching and the strand page all load the same `home/nextstep.js` and draw the same card. Only the messages in faults 3 and 6 are outside it.
- The order is right in all 54 years: Form A, lessons, retest the school day before, domain assessment, then a new strand. Not yet leads to the full lesson and back to the check.
- Reteach picks: 71 of 72 could be checked, 1 has no match. No wrong answer in the 48 written and Mastery picks. The 23 engine picks were read as text only. One pair repeats the test's number (6 votes, then 6 books, quiz-g2-priority-w23-3). Three are weaker than the test question (name a hexagon, then a triangle; draw a triangle without the dots; draw 1 face of a cube).
- `clips.json` has an entry for all 782 lessons on the strands, with no empty address.

## Clips
- 57 of 782 lessons have no guide and no slides link. The ones opened are added lessons with no White Rose lesson, and 4 Grade 5 project or review pages.
- 162 of 782 have no video link (YouTube, BrainPOP and Vimeo were counted). 37 of the 57 lessons with no slides link are Catch-up lessons, so the site's own lesson is all the teacher has there.

## Better ideas, most useful first
1. Mend the 60 slide numbers and make the publish check fail when board and paper differ.
2. After the first Form A, show "Choose the start grade", the same as for a new strand.
3. Use one sentence after the last lesson on all pages: practice, then the retest on its date.
4. Stop the path at the group's own grade, then offer "Practice" or "Go on to the next grade".
5. Change the example in the 7 lessons of fault 5.

## Worth rethinking
Grade 3 Standard: after the winter break an Intervention group has 2 retests and 2 domain assessments on 4, 5, 6 and 10 January, then Form A on 11 January. That is 5 assessments on 5 school days in a row.

## Not checked
- No page was opened in a browser. Pictures were not seen.
- The steps on the reteach page, the paper's layout and Arabic.
- The files behind the clips links.
- The Short path and Full path lessons that are not also on the Catch-up path.
