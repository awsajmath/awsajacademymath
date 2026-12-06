# Steps models: what each step shows

One section per problem type. Each step makes one change on the problem's own picture (or the written method), and the step's words name that change. `lessons/player/probsteps.js` follows these checklists, and the audit (`tools/checks.js`) scores every run against them. Where a model is not built yet, the section says so; those are the next batches of job 1c-2.

## The pedagogy every model follows (Tim, 6 Dec; Atomisation Lesson Planner V20)

These rules come from the planner's pedagogy (atomisation, readability, dual coding, CRA, Read, Circle, Draw, Write, Solve, and the misconceptions list). They are for the Steps wording and demonstrations only, not for how a lesson is made up.

### C22: the main idea

- [ ] The run drives at the problem's main question, the thing the lesson teaches, not a side detail.
- [ ] Before step 1, a goal line names what we find or decide, in the problem's own words: "We find: how many cards now?", "We decide: is it true? The shaded parts are the same amount.", "We find: 4 + 4 + 4 = ?". It stays above the steps the whole time.
- [ ] Each later step moves toward that goal.
- [ ] The last step answers the question in the problem's own words and ties it to the idea: "So 7 children chose strawberry.", "So it is true: the shaded parts are the same amount.", "So 900 g < 1 kg." The generator adds this "So ..." line when the lesson's last step does not already say it.
- [ ] Flagged: a run that only computes (every step a bare sum), only describes (no step works toward the answer), or ends without tying back to the question.

### C23: atomized

- [ ] One small thinking move (one atom) per step. Each step is one of the planner's atom types: a decision (category), a change (comparative), a fact, or one task.
- [ ] No skipped reasoning: never from the picture straight to the answer; never one step for the whole problem.
- [ ] A step never makes two decisions (two sums in one step, "and then" with a second action).
- [ ] No padding: no step repeats the step before or adds nothing to the picture.
- [ ] Readability: one action verb per line, at most 8 words per line. The Steps notes show each sentence on its own line.
- [ ] The critical atom (the invisible decision experts skip, the source of the common mistake) gets its own step and its own colour; the guide's LOOK FOR names the mistake as the non-example.

### Dual coding, no split attention

- [ ] The words sit beside the picture they describe, in the step column next to the drawing; the step's number or word is also drawn on the picture in the same colour (check 16, "every step shows what it says").
- [ ] Labels go inside the drawing, next to the part they name, never in a key or a second picture.
- [ ] One picture: the problem's own, large and centred. It is never swapped for another drawing between steps.

### CRA (concrete, representational, abstract)

- [ ] The picture is the representational stage: the card's own objects, pieces or shape.
- [ ] The number sentence (abstract) is written under or beside the picture as the steps reach it, in the same colours as the parts it names.
- [ ] Base-ten work names the concrete pieces (flats, rods, cubes; place value counters) before the digits.

### Word problems: Read, Circle, Draw, Write, Solve

| Step | Shows |
|---|---|
| Read | Goal line: the question in its own words. |
| Circle | The numbers in the problem blue, the question named. |
| Draw | The problem's picture (or a bar model when the card has none), the parts labelled. |
| Write | The number sentence, written on its own step. |
| Solve | One step per move of the calculation, then "So ..." with the answer in a sentence. |

Audit: a word problem with no number sentence before the answer is a C23 hit.

### Misconceptions the models guard against (planner list S1 to S10)

| ID | Misconception | Where the model guards against it |
|---|---|---|
| S1 | = means "the answer is" | Number sentences are written both ways where the lesson does ("8 = 3 + 5"); the "same amount" model ends with = between two equal amounts, not after a sum. |
| S2 | Face value only | Base-ten and place value models name each digit's value ("6 tens is worth 60"). |
| S3 | Larger denominator means larger fraction | Fraction comparisons draw both fractions of the same whole to scale. |
| S6 | Subtract the smaller digit from the larger | Column subtraction shows the exchange as its own step before the ones are subtracted (C23 hit if missing). |
| S8 | Zero means nothing | A 0 in a place value chart is drawn as an empty column and named ("0 tens"). |
| S9 | Area and perimeter confused | Perimeter models walk the sides; area models count the squares; never both in one run. |
| S10 | Keyword reliance in word problems | The Draw step shows the structure (parts and whole) before the operation is chosen. |

## Colours (one colour per idea, the same on every page)

| Idea | Colour | Used for |
|---|---|---|
| Given | blue `#1565C0`, underlined | numbers the problem gives, the group size, the first part compared, the goal line |
| Now | gold `#C98A00` line, `#FFE08A` fill, `#6E4300` text | the change this step makes (the hop, the piece, the part) |
| Result | green `#2E7D32` | the running total that is the answer, the answer box, "=" verdicts |
| Carry / exchange / not equal | red `#D32F2F` | carried digits, exchanged digits, crossed-out digits, "≠" |
| Done | grey `#5F6B7A` | earlier steps, thinner |
| Ones / tens / hundreds | the place value chart's own column tints | place value charts and base-ten pieces |

## Layout (every type)

- [ ] The problem line at the top, with the slide's own answer box (never a □ glyph). The box fills on the step that finds the answer, or on the last step.
- [ ] Step 1 is the problem's own picture, large and centred, exactly as in the problem. Later steps draw on it; the picture is never swapped.
- [ ] The picture uses at least 80% of the drawing area's width or height. No thumbnail in a corner. No "?" stand-in.
- [ ] The goal line, then the step list, in a side column; the words wrap, one sentence per line.
- [ ] The coloured step bar only beside the step list, never across the drawing.

## Number line, adding or subtracting (`hops`)

- [ ] Goal: "We find: 68 + 6 = ?".
- [ ] Step 1: the line with the first number (blue).
- [ ] One hop per Next: a round arc from tick to tick, a filled arrowhead ending on the landing tick, the rule (+4) on top of the arc, the landing number in a box under its tick.
- [ ] Add the number in one hop. Split a one-digit hop at the ten (68 + 6: +2, +4) only in a lesson that teaches bridging, make 10 or adding across 10, or when the lesson's own steps split it.
- [ ] Last: the answer green on the line and in the answer box; "So 68 + 6 = 74."

## Equal groups, repeated addition, skip counting (`hops`, groups)

- [ ] Goal: "We find: 4 + 4 + 4 = ?".
- [ ] One number line from 0. One hop per group (+4, +4, +4), the running total under each landing.
- [ ] Never Part 1 / Part 2 with "carry down". A shape's sides (perimeter) use the shape's own picture instead.
- [ ] Last: the total green in the answer box; "So 4 + 4 + 4 = 12."

## Number sequence (`seq`)

- [ ] Goal: "We find the missing number."
- [ ] Step 1: start at the first number, alone. (A blank inside the list: first find the rule from two known neighbours.)
- [ ] One rule hop per Next. A long run of given numbers: the first two one by one, then the rest together.
- [ ] The blank: "What comes next?", a dashed hop to "?" (predict).
- [ ] Next: the hop lands, the number fills its box (check).

## Base-ten counting (`b10`, `b10pic`)

- [ ] Goal: "We find: what number is shown?".
- [ ] Name the pieces first (concrete): flats are hundreds, rods are tens, cubes are ones.
- [ ] One piece per Next (or the card's own jars), ringed gold, the running total under it; the place value chart fills as each place is counted.
- [ ] Last: the number in the answer box; "So the number shown is 358."

## Are the parts the same size? Equal parts, halves, thirds, quarters (`split`)

Built in batch 2, on the card's own shape: a bar or rectangle cut by lines, cells drawn side by side (rects or triangles), or a circle cut through its centre.

- [ ] Goal: "We decide: are the parts the same size?".
- [ ] Step 1: "Look at each part": every part numbered 1, 2, 3 on the shape.
- [ ] The smallest part filled blue, with a bracket and the word "thin" ("small").
- [ ] The biggest part filled gold, with "wide" ("thick", "big").
- [ ] Side by side: copies of the two parts at the same scale with a big red "≠" between them. Equal parts: every part side by side with a big green "=".
- [ ] Last: "Yes" or "No" in green; "So: are the parts the same size? No."
- [ ] A question that names a fraction ("Does this show a quarter?") also checks the count: "5 parts ≠ 4 parts".

## Fractions of a shape (shade): next batch

- [ ] Goal: "We find: what fraction is shaded?".
- [ ] Name the whole (the shape outlined).
- [ ] Check the parts are equal (side by side, =).
- [ ] Count the parts (numbered): the denominator.
- [ ] Count the shaded parts, one per Next: the numerator.
- [ ] Write the fraction; "So 3 quarters of the shape is shaded."

## Same amount? Equal parts of two wholes, equivalent shares (`amount`)

Built in batch 2, on the card's own two shapes (Tim's spec, 5 Dec; g2-understand-the-whole wedo-2).

- [ ] Goal: "We decide: is it true? The shaded parts are the same amount."
- [ ] Step 1: both wholes large, side by side, exactly as on the card.
- [ ] One unit piece (the size of the smallest part) placed on the first shaded part, gold, one per Next, numbered.
- [ ] The same pieces moved to the second shaded part: they fit exactly (true), or leave a gap or spill over, red (false).
- [ ] Each whole numbered with its pieces: "each whole holds 4".
- [ ] Last: a big green "=" and "True", or a big red "≠" and "False"; "So it is true: the shaded parts are the same amount."

## Column addition and subtraction (`column`): exchange step next batch

- [ ] Goal: "We find: 64 + 29 = ?".
- [ ] Line up the digits in place value columns (ones, tens, hundreds tints).
- [ ] Ones first: the ones digits gold, their sum written.
- [ ] Make a ten (its own step): 13 ones is 1 ten and 3 ones; the 3 written under the line.
- [ ] Carry the 1: drawn small and red above the tens column.
- [ ] Add the tens, including the carried 1.
- [ ] Subtraction: the exchange (1 ten for 10 ones) is its own step before the ones are subtracted; the exchanged digit crossed out red, the new digit beside it (misconception S6).
- [ ] Last: the answer green and in the answer box; "So 64 + 29 = 93."

## Multiplication (area model, partial products): next batch

- [ ] Goal: "We find: 23 × 4 = ?".
- [ ] The rectangle split by place value (20 + 3 by 4).
- [ ] One part shaded gold per Next, its product written inside.
- [ ] The partial products added; carries red.
- [ ] Last: the product green; "So 23 × 4 = 92."

## Division (sharing, groups, remainder): next batch

- [ ] Goal: "We find: 13 ÷ 4 = ?".
- [ ] One item to each group per round (sharing) or one more group ringed (grouping), the running count.
- [ ] The items left over, red (remainder).
- [ ] Last: the answer (and remainder) green, in a sentence.

## Rows and columns of squares (`rcgrid`)

Built in batch 2, on the card's own rectangle (its lines, and the marks where lines are still to be drawn).

- [ ] Goal: "We draw lines to make 3 rows and 3 columns." or "We find: how many squares?".
- [ ] Each line drawn one at a time from mark to mark, gold (earlier lines darker gold).
- [ ] The rows numbered 1, 2, 3 on the left; the rows box fills.
- [ ] Row 1 tinted gold, its squares numbered 1, 2, 3; the "in each row" box fills.
- [ ] Every square numbered with the running count, one row per Next; the row's last number boxed.
- [ ] Last: the total green, in the answer box; "So there are 9 squares."

## Tally marks (`tally`)

Built in batch 2, on the card's own marks (Tim's spec, 5 Dec).

- [ ] Goal: "We find: how many tally marks?".
- [ ] The gate of 5 ringed gold with its running total under it; a big "= 5" beside the marks.
- [ ] The next single mark gold with its number under it; the big number changes: "= 6", "= 7".
- [ ] Last: "= 7" green; 7 in the answer box; "So there are 7 tally marks."

## Compare two amounts with units, "Write <, > or =" (`cmp`)

Built in batch 2, for problems with units and no picture of their own. Plain numbers (153 and 160) keep the place value model.

- [ ] Goal: "We decide: <, > or =?".
- [ ] Find the first amount: a blue bar to scale.
- [ ] Find the second amount: a gold bar to scale.
- [ ] Line them up: different units written in the smaller unit, red ("1 kg = 1,000 g").
- [ ] Decide: "900 g is less than 1,000 g".
- [ ] Write the sign: a big sign between the bars, green; the sign in the answer box; "So 900 g < 1 kg."

## Choose an answer (`choice`)

Built in batch 2, for choice problems with no picture of their own (the problem's own choices, `.sch` and `.spick`).

- [ ] Goal: the question, "We find: ...".
- [ ] Step 1: the choices as big cards.
- [ ] Per thinking step: the lesson's own thinking step; one wrong choice crossed out in red (a non-example).
- [ ] Last: the right choice ringed green; the other choices crossed out.

A choice problem with its own picture keeps the picture model (the picture, ringed per step).

## Checks 22 and 23 in the audit

| # | Hit when |
|---|---|
| 22 | Only computes; only describes; no goal line and step 1 does not name what we find; the last step does not give the answer; the last step gives the answer but does not tie it to the question. |
| 23 | Two sums in one step; two actions on one line; a line over 8 words; a step that repeats the one before; one step from problem to answer; the picture straight to the answer; a word problem with no number sentence; a subtraction with an exchange and no exchange step (S6); a fraction run that skips the whole, equal parts, the parts or the shaded parts; a comparison that does not decide or has under 3 moves; regrouping with the tens before the ones. |
