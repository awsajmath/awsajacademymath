# Steps models: what each step shows

One section per problem type. Each step makes one change on the problem's own picture (or the written method), and the step's words name that change. `lessons/player/probsteps.js` follows these checklists, and the audit (`tools/checks.js`) scores every run against them. Where a model is not built yet, the section says so; those are the next batches of job 1c-2.

## Tim's teaching decisions (6 Dec, handoff/SPED_ELL_DECISIONS.md, "Teaching audit answers")

| Decision | In Steps |
|---|---|
| Addition counts on from the LARGER number; make 10 bridges from the larger number | Hops model; check 18. |
| Multiplication and division facts 0 to 12: skip counting, in general | Equal groups model (jumps of the group size from 0); check 18 flags a derived or anchor fact. |
| Written subtraction: follow each lesson's method | Column atoms only when the lesson's own steps work column by column; otherwise the lesson's steps. |
| Word problems: Read, Circle, Draw, Write, Solve, with schema names (Put together, Take away, Compare, Equal groups, Times as many); no key-word tricks | Word problem section below; check 23 flags a key-word rule. |
| "Jump" on number lines, never "hop"; "groups of", never "lots of" | The Steps words are changed as they are built (a lesson's "hop" shows as "jump"); check 23 flags any left. |
| Long division: the DMSB letters, each with the full word and an icon under it | Division section below (next batch). |
| Every Steps run ends with one Why prompt, answered by pointing ("Why? Point to the 10 we made.") | Built in batch 3: a line under the last step; check 22 flags a run without one. |
| No "Not this" step in Steps; the common mistake stays in the teacher's Guide card | Check 23 flags a "Not this" step. |
| The 8-word limit counts an equation as one word | Check 23 counts a number or an equation as one word. |

## House style for every Steps run (Tim, 6 Dec: "add these to all problems")

The generator gives every run, for every problem in every lesson, the same frame (not only the models rebuilt here):

- [ ] The goal line first: "We find: ..." or "We decide: ...", in the problem's own words. With nothing better, "We find the answer." (a worked example: "We look at a worked example.").
- [ ] One short action per numbered step, shown one per Next with its picture change; earlier steps grey, the current one highlighted.
- [ ] Fractions stacked (numerator over denominator), in the steps and the goal line; in a fraction lesson "1 over 4" is written 1/4 and stacked.
- [ ] The last step ends with the Why pill: [Why?] Point to ... (answered by pointing). The same prompt is the last step's ASK in the Guide.
- [ ] Audit: check 22 flags a run with no goal line or no Why prompt.

Worked example (Tim's model, fractions rewrite mockup):

| | Steps text |
|---|---|
| Goal | We find: 1/3 + 1/6 |
| 1 | Look at the denominators: 3 and 6. |
| 2 | Split each third into 2 sixths. |
| 3 | Write 1/3 = 2/6. |
| 4 | Add the sixths: 2/6 + 1/6 = 3/6. |
| 5 | [Why?] Point to the 2 sixths in 1 third. |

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
| Draw | The problem's picture (or a bar model when the card has none), the parts labelled, and the schema named: Put together, Take away, Compare, Equal groups or Times as many. |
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
| Now | gold `#C98A00` line, `#FFE08A` fill, `#6E4300` text | the change this step makes (the jump, the piece, the part) |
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
- [ ] The goal line and the current step are always fully in view (1366x768, Guide panel open). When the steps do not fit, the earlier steps shrink to one line each; if they still do not fit, the first ones fold into "Steps 1 to 3 done."; then the Why line gives way (it is also the last step's ASK in the Guide). Nothing is cut under the goal line.
- [ ] The last step is followed by one Why prompt to answer by pointing ("Why? Point to the 10 we made.").

## Which picture: the lesson's own model (D1, sped-strategy audit)

- [ ] The Steps picture is the lesson's Key model (the guide's "Key model" line), not a guess from the size of the numbers: column method to `column`, base ten or place value chart to `column` with the pieces named, number line to `hops`, bar model to a bar.
- [ ] Only when the lesson names no model does the size of the numbers decide (3-digit plus 3-digit, or 4 digits, goes in columns).
- [ ] Audit (C18): the lesson's model is column or place value but the run draws a number line; or the lesson's model is a bar but a word problem draws a number line, chips or groups.

## Number line, adding or subtracting (`hops`)

Tim's rule (6 Dec): every addition counts on from the LARGER number. This replaces "start at the first number".

The line shows a context range (Tim, 6 Dec), for every number line: jumps, more and less, add and subtract, rounding.

- [ ] Within 10 (and every K problem): 0 to 10, every tick labelled.
- [ ] Within 20: 0 to 20, every tick labelled.
- [ ] Larger: the surrounding ten, hundred or thousand (68 + 6 on 60 to 80; 270 + 60 on 200 to 400), ticks at a sensible step, small grey labels at every 5, 10, 50 or 100.
- [ ] The problem's own line keeps its range when the card draws one (next batch: read the card's range).
- [ ] The jumps are drawn to scale inside the range. The start is lit first, then each jump.
- [ ] The problem's numbers (start, landings, answer) keep their big coloured labels; a small context label never sits under one.
- [ ] Audit (C8): a line that shows only the start and the end.

- [ ] Goal: "We find: 7 + 9 = ?".
- [ ] Step 1: the line with the larger number (blue), for 7 + 9 "Start at 9." Subtraction starts at the first number, as written.
- [ ] Count on the smaller number: for 7 + 9, start at 9 and jump +7. The words and the picture agree (D2): the number the step says it starts at is the tick the jump starts from.
- [ ] Make 10 and bridging lessons bridge through 10 from the larger number: 9 + 7 is 9, +1 to 10, then +6 to 16 ("Take 1 from 7 to make 10." then "10 + 6 = 16.").
- [ ] Never count in ones past 3 jumps (G1 and up), unless the lesson is a counting lesson (sped rule S3).
- [ ] One jump per Next: a round arc from tick to tick, a filled arrowhead ending on the landing tick, the rule (+4) on top of the arc, the landing number in a box under its tick.
- [ ] Add the number in one jump. Split a one-digit jump at the ten (68 + 6: +2, +4) only in a lesson that teaches bridging, make 10 or adding across 10, or when the lesson's own steps split it.
- [ ] Last: the answer green on the line and in the answer box; "So 68 + 6 = 74."
- [ ] Why prompt: "Why? Point to the 10 we made." (bridging), "Why? Point to the larger number." (count on), "Why? Point to the jump we found." (missing number).

## Equal groups, repeated addition, skip counting (`hops`, groups)

- [ ] Goal: "We find: 4 + 4 + 4 = ?".
- [ ] One number line from 0. One jump per group (+4, +4, +4), the running total under each landing.
- [ ] Never Part 1 / Part 2 with "carry down". A shape's sides (perimeter) use the shape's own picture instead.
- [ ] Last: the total green in the answer box; "So 4 + 4 + 4 = 12."

## Number sequence (`seq`)

- [ ] Goal: "We find the missing number."
- [ ] Step 1: start at the first number, alone. (A blank inside the list: first find the rule from two known neighbours.)
- [ ] One rule jump per Next. A long run of given numbers: the first two one by one, then the rest together.
- [ ] The blank: "What comes next?", a dashed jump to "?" (predict).
- [ ] Next: the jump lands, the number fills its box (check).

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

Worked example for adding fractions (the house model above): goal "We find: 1/3 + 1/6"; look at the denominators; split each third into 2 sixths; write 1/3 = 2/6; add the sixths: 2/6 + 1/6 = 3/6; [Why?] Point to the 2 sixths in 1 third. Each line one short action, fractions stacked.


- [ ] Goal: "We find: what fraction is shaded?".
- [ ] Name the whole (the shape outlined).
- [ ] Check the parts are equal (side by side, =).
- [ ] Count the parts (numbered): the denominator.
- [ ] Count the shaded parts, one per Next: the numerator.
- [ ] Write the fraction; "So 3 quarters of the shape is shaded."

## Fraction of an amount (1/4 of 16): next batch (Tim, 6 Dec)

- [ ] Goal: "We find: 1/4 of 16".
- [ ] A double bar: 16 on the top bar; under it the bar cut into 4 equal parts, each saying 4; one part highlighted (gold, then green). Or a circle cut into 4 equal parts with the 16 shared out.
- [ ] Steps: look at the denominator: 4; split 16 into 4 equal parts; each part is 4; 1 part is 4; [Why?] Point to 1 of the 4 parts.

## Same amount? Equal parts of two wholes, equivalent shares (`amount`)

Built in batch 2, on the card's own two shapes (Tim's spec, 5 Dec; g2-understand-the-whole wedo-2).

- [ ] Goal: "We decide: is it true? The shaded parts are the same amount."
- [ ] Step 1: both wholes large, side by side, exactly as on the card.
- [ ] One unit piece (the size of the smallest part) placed on the first shaded part, gold, one per Next, numbered.
- [ ] The same pieces moved to the second shaded part: they fit exactly (true), or leave a gap or spill over, red (false).
- [ ] Each whole numbered with its pieces: "each whole holds 4".
- [ ] Last: a big green "=" and "True", or a big red "≠" and "False"; "So it is true: the shaded parts are the same amount."

## Column addition and subtraction (`column`): built in batch 3

Built as atoms when the lesson's own steps work column by column (ones, tens, exchange, line up) and the sum has at least one exchange. Not used in count on, compensate, round or bridging lessons, or for exchanges across a zero (those keep the lesson's steps). Say "exchange", never "carry" or "borrow" (sped rule W6).

Addition, 46 + 27:

| Step | Words | Picture |
|---|---|---|
| 1 | Line up the digits. Ones under ones. | The two numbers in T and O columns. |
| 2 | Ones: 6 + 7 = 13. | Ones column gold; 13 in a gold tag under the line. |
| 3 | Exchange 10 ones for 1 ten. Write 3. | 3 written under the ones. |
| 4 | Write the new 1 above the tens. | A small red circled 1 above the tens. |
| 5 | Tens: 4 + 2 + 1 = 7. Write 7. So 46 + 27 = 73. | 73 boxed green; the answer box fills. |

Subtraction, 74 − 29: "Ones: 4 − 9. Not enough ones." then "Exchange 1 ten for 10 ones. Now 14 ones." (the 7 crossed out red, 6 beside it) then "Ones: 14 − 9 = 5. Write 5." then "Tens: 6 − 2 = 4. Write 4." The exchange is always its own step before the ones are taken away (misconception S6).

- [ ] One move per step: add a column, exchange, write the new digit, next column.
- [ ] The column we work on is gold; finished columns grey; the answer green on the last step.
- [ ] Last: the answer green and in the answer box; "So 46 + 27 = 73."

## Multiplication: facts by skip counting, bigger numbers by the area model (next batch)

- [ ] Facts 0 to 12 (Tim, 6 Dec): skip counting, in general. 3 × 4 is 3 jumps of 4 from 0 (4, 8, 12), as in the equal groups model. No anchor or derived facts ("5 × 6 = 30, 2 × 6 = 12").

- [ ] Goal: "We find: 23 × 4 = ?".
- [ ] The rectangle split by place value (20 + 3 by 4).
- [ ] One part shaded gold per Next, its product written inside.
- [ ] The partial products added; exchanges red.
- [ ] Last: the product green; "So 23 × 4 = 92."

## Division (sharing, groups, remainder): next batch

- [ ] Goal: "We find: 13 ÷ 4 = ?".
- [ ] One item to each group per round (sharing) or one more group ringed (grouping), the running count.
- [ ] The items left over, red (remainder).
- [ ] Last: the answer (and remainder) green, in a sentence.
- [ ] Facts 0 to 12 (Tim, 6 Dec): skip count in jumps of the divisor from 0 (12 ÷ 3: 3, 6, 9, 12, so 4 jumps). No anchor or derived facts.
- [ ] Long division: the DMSB letters (Divide, Multiply, Subtract, Bring down), each letter with its full word and an icon under it, one letter per step.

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
| 22 | No Why prompt to answer by pointing at the end; only computes; only describes; no goal line and step 1 does not name what we find; the last step does not give the answer; the last step gives the answer but does not tie it to the question. |
| 23 | Two sums in one step; two actions on one line; a line over 8 words (a number or an equation counts as one word); a step that repeats the one before; one step from problem to answer; the picture straight to the answer; a word problem with no number sentence; a subtraction with an exchange and no exchange step (S6); a fraction run that skips the whole, equal parts, the parts or the shaded parts; a comparison that does not decide or has under 3 moves; regrouping with the tens before the ones. |

Batch 3 additions:

| # | Also a hit when |
|---|---|
| 18 | An addition that counts on from the smaller number (Tim, 6 Dec: count on from the larger number; sped rule S2); more than 3 jumps of 1 in G1 and up outside a counting lesson (S3); the lesson's Key model is column or place value but the run draws hops (D1); the lesson's Key model is a bar but a word problem draws hops, chips or groups (D1). |
| 23 | A line uses a word outside the house words: carry, borrow, bus stop, lots of, hop, magic, trick, crocodile, friendly number (W5, W6; DMSB is kept for long division); a "Not this" step; a key-word rule ("total means add"); a vague step that is only "Work it out", "Solve it", "Check" or "The answer" (W8). |

## Rules adopted from the sped-strategy audit

From `handoff/sped-strategy/AUDIT.md` (branch sped-strategy-audit), the rules that need no decision from Tim. The others are open questions for Tim in AUDIT.md.

| Rule | In Steps |
|---|---|
| W1, W2, W4 | One action verb, at most 8 words, one equation per line (check 23). |
| W5, W6 | House words only; "exchange", never "carry" or "borrow" (check 23; the column model's words). |
| W8 | No vague step (check 23). |
| S2 | Count on from the larger number (hops model; check 18). |
| S3 | No counting in ones past 3 (check 18). |
| D1 | The picture is the lesson's Key model (partOf reads the guide's Key model; check 18). |
| D2 | Words and picture agree: the start the words name is the tick the jump starts from. |
| D3, D5 | A picture on every step; never the answer early (checks 2 and 6). |
| D4 | Labels on the picture, no key (layout checklist). |
