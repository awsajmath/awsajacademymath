# SPED strategy audit: the process we teach for each kind of problem

Branch `sped-strategy-audit` (from origin/main). Report only: no lesson content, Steps code or generator was changed.

**The standard.** Pedagogy from `handoff/pedagogy/Atomisation_Lesson_Planner_V20.md` (branch
`claude/admiring-noether-fe7cbh`, 512371c04): the ELL/SPED baseline (one action verb and at most 8 words per student
line, frames, no idioms, a visual with every worked example), atomisation, CRA, dual coding, cognitive load, faded
examples, self-explanation, the misconceptions library (S1 to S10), the language standards and Read, Circle, Draw,
Write, Solve. Its page set, timings, colours and HTML were ignored. Also the What Works Clearinghouse practice guide
*Assisting Students Struggling with Mathematics* (explicit and systematic instruction, visual representations,
schema-based word problems, timed fact fluency) and NCII intensive intervention guidance.

**What was read.** All 935 lessons by script: each lesson's guide (`window.LESSON.guide`: "Lesson in one sentence",
"Key model", "Avoid", "Do not miss"), every guide slide (Teaching point, How to do it, ELL access, Tier 2-3 access,
Watch for, Concrete, Teacher words, the visual tools), `lessons/guide3/*.json` (SAY / ASK / LOOK FOR), every paper
step (`lessons/papers/*/*.json`, `steps` and `steps_detail`) and one worked example per Regenerate type used by a
lesson (`Regen.example`, 703 of the 870 type-and-setting pairs). That is 50,218 guide steps, 94,447 paper steps and 2,251 engine steps.
The Steps pictures were read in `lessons/player/probsteps.js` and in the steps-audit branch's `hits.csv` (161-lesson
sample; there is no `MODELS.md` on that branch yet, only `AUDIT.md` and `STATUS.md`). Representative lessons were then
read in full for each family. The scripts are in `tools/` (see the end).

`strategies.csv` has one row per lesson: slug, grade, family, the current strategy (the lesson's own Key model and
one-sentence method), the recommended strategy, `change_needed` (y/n) and the flags that made it y. "y" means a
strategy, model or wording change for that lesson. The universal Steps rules (self-explanation prompt, point/show
alternatives) apply to every lesson and are not counted in the y/n.

---

## Top 10 changes (by impact)

| # | Change | Impact | Where |
|---|---|---|---|
| 1 | **Steps draw the lesson's own model.** The Steps picture is chosen from the size of the numbers (`partOf()` in `probsteps.js`: under 100 means hops, 3-digit means column), not from what the lesson teaches. Word problems taught with a bar model get a number line; 2-digit column and base-ten lessons get hops. In the 161-lesson sample: 53 bar-model problems, 31 column problems and 36 place-value problems drawn with another picture. Pick the picture from the lesson's Key model first. | High | add/sub, word problems, place value |
| 2 | **One fact strategy, said the same way everywhere.** 66 boxes teach "make 10" in the Teaching point and then give "Count on 5 from 8" as the Watch-for response (e.g. `g1-measure-in-litres` Warm-up 1, `g1-compare-volume-and-capacity`, `g1-add-three-1-digit-numbers`). The Steps picture for 7 + 9 starts at 7 (`hopsPart()` always starts at the first number) while the guide says "Start at 9". Teach count on from the larger number (K), then make 10 and doubles (G1 on); make the response, the words and the picture use the same one. | High | K-G2 facts, all warm-ups |
| 3 | **One word-problem routine K-5, with schema names.** We have the right model (bar models in 35 word-problem lessons, and their Avoid lists ban key words), but no shared routine: K uses First, Then, Now; G1-G4 the bar; G5 a "step planner". And 43 lessons' teacher words still teach key words ("Total means add", "Fewer means take away", "In all means add every row"; `g4-multiply-and-divide-decimals-missing-values` says "Left means multiply"). Use Read, Circle, Draw, Write, Solve every time, name the schema (Total, Difference, Change, Equal groups, Times as many) and delete the key-word lines. | High | word problems, data, money, measurement |
| 4 | **Multiplication facts: anchor facts and one derived-fact chain.** The table lessons do teach derived facts (`g2-the-8-times-table` doubles the 4s, `g3-multiply-and-divide-by-7` splits 5 + 2), but 310 of 586 multiplication warm-up boxes teach only "x means groups" and respond with skip counting on fingers from 0, and the Steps do the same, and the Steps picture is equal groups ringed one by one or skip-count hops from 0 (`partOf()` lines 795-796). The engine says "Start from a fact you know" without naming it. Use x2, x5, x10 anchors and one chain (x4 = double x2, x8 = double x4, x3 = x2 + x1, x6 = x5 + x1, x9 = x10 - x1, x7 = x5 + x2) in the lesson, the warm-up response and the Steps. | High | G1-G5 multiplication and division facts |
| 5 | **Multi-digit add/subtract: one written method, one mental method.** G1-G2 move between base ten in a chart, a 2-jump number line and the column inside a few weeks, and some lessons teach two methods for one problem (`g2-add-10s-across-a-100` slide 8 "split 50 to jump to the next hundred", slide 9 "13 tens make 1 hundred 3 tens"). Then `g3-efficient-subtraction`, `g4-mental-strategies` and `g5-mental-calculations-and-estimation` ask students to choose among methods. For students with IEPs: the column method with a place-value chart beside it as the one written method; an open number line jumping to the next 10 or 100 as the one mental method; constant difference and compensation as enrichment after both are secure. | High | G1-G5 |
| 6 | **Add a self-explanation step and a point/show answer.** Only 229 of 21,352 guide ASKs (1%) ask why, and 117 (0.5%) offer "point to" or "show me". Every Steps worked example should end with one WHY prompt that can be answered by pointing or one word ("Point to the 10 we made."), and every ASK needs a point/show option (V20 language standard). | High | all |
| 7 | **Steps wording: one verb, 8 words.** Guide steps: 1,806 lines over 8 words, 3,036 with two or more sentences (actions), 5,404 with no verb (an equation only, e.g. "10 and 4 is 14."). Paper steps: 8,046 multi-sentence, 12,074 verbless. Engine steps are close (2% over 8 words). Split, start each line with the verb, move equations to the picture's "change". | Medium | all, worst in G3-G5 fractions and measurement |
| 8 | **Remove inefficient engine steps.** "Hop forward 9 times." (`addsub_numberline`, G2), "Double 16: Count on 16 from 16." (`multdiv_double`), "Count on in 1s." for every sequence, "Work it out." (`multdiv_story`), "Make the denominators the same." for every fraction compare (also unit and same-numerator fractions), "8 ÷ 3 = 2 r 2." with no verb (`multdiv_divide`). | Medium | `lessons/regen/strands/*.js`, `types/*.js` |
| 9 | **One house word bank, checked by the generators.** "groups of" is the house word (Avoid lists ban "lots of"), but 34 lessons' steps or teacher words and 330 paper steps ("Double means 2 lots of the number.") use "lots of". "jump" (660 lessons) and "hop" (engine, Steps) mean the same thing. The DMSB card (19 lessons) and the "bus stop" layout are labels, not words. "exchange" is already consistent (221 lessons; "carry" 6, "borrow" 0): keep it. | Medium | all |
| 10 | **Fewer models per lesson, the same models across grades.** The median lesson shows 3 to 4 different visual tools in I Do, We Do and You Do; 58 lessons show 6 or more (`g3-7-times-table-and-division-facts` 8, `g4-measurement-word-problems...` 8, `pk-find-4-and-5` 8). For working memory: one concrete tool and one drawn model per lesson, the drawn model the one the next grade uses. Add a Check step to multi-step runs (5% of How-to lists have one). | Medium | all |

---

## Family table

Counts are lessons (935). "Change" is lessons marked y in `strategies.csv`.

| Family | Lessons (change) | What we teach now (examples) | Consistent across grades? | SPED recommendation | Priority |
|---|---|---|---|---|---|
| Counting and early number | 41 (3) | Ten frame, five frame, number track, dot cards, fingers (`pk-subitise-4-and-5`, `k-count-within-20`, `k-understand-11-12-and-13`) | Yes: frames and track from PK to K; teen numbers as "a full ten and more" | Keep. One-to-one touch and move; subitise in 5s; the same 0-20 track that becomes the number line | Low |
| Add/subtract facts to 20 | 50 (50) | K: count on, number bonds, part-whole, ten frames, 4 meanings of subtraction (`k-subtraction-take-away-...`, `k-subtraction-counting-back`, `k-subtraction-find-a-part`, `k-subtraction-finding-the-difference`). G1: make 10 (`g1-add-by-making-10`), subtract across 10 by a 2-jump line (`g1-subtract-across-10`) | Partly: make 10 is taught, but responses and Steps revert to counting on in ones; 4 subtraction calculations in K | Count on from the larger (K); then make 10 and doubles; subtraction as "think addition" on the part-whole model for every subtraction meaning | High |
| Add/subtract within 100 and multi-digit | 52 (52) | G1: base ten in a T/O chart with exchange (`g1-add-two-2-digit-numbers-across-a-10`); G2: 2-jump number line (`g2-add-1s-across-a-10`, `g2-add-10s-across-a-100`) and column with counters (`g2-add-two-numbers-across-a-100`); G3-G4 column; choose-a-method lessons (`g3-efficient-subtraction`, `g4-mental-strategies`, `g5-mental-calculations-and-estimation`) | No: two methods taught for the same size of problem in G2; three "choose" lessons | Column with a place-value chart beside it (CRA) as the one written method; open number line to the next 10/100 as the one mental method; other strategies as enrichment | High |
| Place value, compare, round | 96 (19) | Base ten, place-value chart, part-whole; rounding on a number line with halfway marked (`g3-round-to-the-nearest-10`, `g5-round-any-integer`); compare by the chart (`g2-compare-numbers-to-1000`) | Yes, strong | Keep; draw the same chart every grade; Steps must use the chart and base ten, not hops (`g1-10-more-10-less`) | Low |
| Multiplication | 95 (68) | Equal groups, arrays, number line in jumps, bar; each table its own trick; multi-digit: counters in a chart, then expanded column (G2-G3), area model and column (G4), column (G5) | Concept: yes. Facts: no (derived facts in the table lesson, skip counting from 0 in warm-ups and Steps). Multi-digit: yes | Anchor facts and one derived-fact chain; multi-digit: area model, then expanded column, then compact column, on squared paper | High |
| Division | 38 (38) | Sharing and grouping (PK-G2), part-whole with place value (`g3-divide-a-3-digit-number-by-a-1-digit-number`), short division with the DMSB card (`g4-short-division`, `g5-short-division`), factor chains (`g4-efficient-division`, `g5-division-using-factors`), long division with multiples (`g5-introduction-to-long-division`) | Mostly; `g4-efficient-division` and `g5-division-using-factors` add a second method | Grouping ("how many groups of 6?") as the one fact model, solved by the related multiplication fact; written: part-whole, then short division with a plain-word step card | High |
| Fractions | 100 (44) | Fraction bar (70 lessons), fraction lines, number line; compare by aligned bars then common denominator; area grid for x | Yes: the same bar from G1 to G5 is a strength | Keep the bar. Compare: same denominator, same numerator, then common denominator, one at a time. One method per operation (`g4-subtract-from-a-mixed-number-breaking-the-whole` offers improper fractions "as a second method") | Medium |
| Decimals and percentages | 59 (16) | Hundred square, O / Tenths / Hundredths chart, column with points lined up | Yes | Keep; Steps engine step "Think in tenths" needs the picture to show tenths | Low |
| Measurement | 112 (21) | Real tool, scale read as a number line (`g2-use-scales`), tick each side for perimeter (`g3-perimeter-of-polygons`), rows of squares for area, ratio tables for conversion | Yes | Keep; one conversion model (2-column ratio table) G2-G5; area and perimeter never in the same I Do (S9) | Low |
| Time | 33 (2) | Geared clock, time line jumping to the o'clock | Yes | Keep | Low |
| Money | 26 (4) | Coins on a number track, count from the greatest; change by counting up | Yes | Keep; remove "Total means add" teacher lines | Low |
| Data | 35 (15) | L-shaped trace, find the scale step | Yes | Keep; remove key-word lines (`g1-draw-pictograms-1-1`, `g2-interpret-pictograms`, `g5-dual-bar-charts`) | Medium |
| Geometry and position | 116 (6) | Real shapes, sorting hoops, grids with a finger step | Yes | Keep; V20 orientation variation on the second example | Low |
| Patterns, algebra, ratio | 47 (10) | Rule tables, function machines, ratio tables, double number lines | Yes | Keep; one model per lesson | Low |
| Word problems | 35 (35) | Bar models (part-whole, comparison, equal parts) in G1-G5, First, Then, Now in K, step planners in G5 | Model yes, routine no; key words still in teacher lines | Read, Circle, Draw, Write, Solve with schema names, every grade | High |

---

## Family detail

### Counting and early number (PK-K)
- **Now:** five and ten frames, number tracks, dot cards, fingers; teen numbers built as "a full ten and some more"
  (`k-understand-14-15-and-16`, `pk-build-numbers-beyond-10-10-13`); subitising before counting
  (`pk-subitise-1-2-and-3`). The Avoid lists ban counting all from 1 and "fiveteen".
- **Good:** this is textbook CRA and the frames become the G1 make-10 model.
- **Change:** the engine `sequence` step "Count on in 1s." is the whole step for every sequence; say the start number
  ("Start at 35."), as the steps-audit already does for scripted sequences.

### Add and subtract facts within 10 and 20 (PK-G1, warm-ups to G5)
- **Now:** K teaches four subtraction calculations in a row (cross out and count what is left, count back on a line,
  find the hidden part, line up and compare). G1 teaches make 10 (`g1-add-by-making-10`: ten frames, then a line with a
  jump to 10) and bridging back through 10 (`g1-subtract-across-10`).
- **Competing methods:** the warm-up template teaches make 10 and answers errors with counting on. 66 boxes in 26 or
  more lessons, e.g. `g1-measure-in-litres` Warm-up 1: Teaching point "We make 10 first: 8 + 7 is the same as 10 + 5",
  Watch for "Writing 14. Response: Count on 7 from 8." `g1-bonds-to-10`: "Count on from 3 to 10." For a student with
  working-memory needs, the fallback becomes the method.
- **Steps:** `hopsPart()` starts at the first addend and bridges through 10 from there: 2 + 9 is drawn as +8, +1 from 2;
  7 + 9 as +3, +6 from 7 while the guide's words say "Start at 9". Words and picture disagree (split attention), and the
  picture shows the less efficient start. (This conflicts with steps-audit check 4, "a sum starts at its first
  number": see the open questions.)
- **Recommendation:** K: count on from the larger number (turn the sum round first: "Put the big number first.").
  G1 on: make 10 (bridge) and doubles / near doubles as the two derived-fact strategies, always on the same two ten
  frames then the same number line. Subtraction: keep the four meanings as story types (schemas), but one way to
  calculate: "think addition" on the part-whole model (13 - 5: 5 and what make 13?). Timed fact practice daily
  (WWC Recommendation 6) once a strategy is secure.

### Add and subtract within 100 and multi-digit (G1-G5)
- **Now:** G1: base ten in a Tens / Ones chart with an exchange (`g1-add-two-2-digit-numbers-across-a-10`), and a
  part-whole split with a 2-jump line (`g1-subtract-a-1-digit-number-from-a-2-digit-number-across-a-10`). G2: jumps on
  a line (`g2-add-1s-across-a-10`, `g2-add-10s-across-a-100`, `g2-subtract-10s-across-a-100`,
  `g2-add-and-subtract-within-100-on-a-number-line-jumps-of-tens-and-ones`) and the column with counters
  (`g2-add-two-numbers-across-a-10`, `g2-add-two-numbers-across-a-100`, `g2-subtract-two-numbers-across-a-100`).
  G3-G4: column with the chart. G3-G5: choose-a-strategy lessons.
- **Several strategies at once:** `g2-add-10s-across-a-100` (bridge the hundred on a line, and regroup 13 tens on a
  chart, in consecutive slides; its own guide says "Leave the ★★★ ... until one method is secure"),
  `g2-subtract-10s-across-a-100`, `g3-efficient-subtraction` (count on, constant difference), `g4-mental-strategies`
  (compensation, partition), `g5-mental-calculations-and-estimation` ("Forcing one strategy on every question" is on
  its Avoid list).
- **Inefficient:** engine `addsub_numberline` "Hop forward 9 times." in G2 (the lesson bans counting every 1).
- **Good:** the column is always taught beside a place-value chart with counters, "exchange" is the one word, the
  Avoid lists ban "carry", "borrow" and "smaller from bigger" (S6), and estimates sit beside the exact answer.
- **Recommendation:** one written method (column + chart, CRA: base ten, then drawn chart, then digits); one mental
  method (open number line to the next 10 or 100). Teach the "choose" lessons only after both are secure, as
  enrichment for students with IEPs. Steps for column lessons must draw the column (see "Demonstrations").

### Place value, compare, round (K-G5)
- **Now:** base ten (style A), the place-value chart, part-whole, expanded form; rounding always on a number line
  with halfway (`g3-round-to-the-nearest-10-100-or-1000`, `g4-round-within-1000000`); compare by aligning in the chart.
  Avoid lists ban "add a zero", "the crocodile" and digit rules without the line.
- **Good:** consistent from G1 to G5; S2 (face value) is addressed by the chart everywhere.
- **Change:** Steps for "10 more / 10 less" draw hops (`g1-10-more-10-less`: key model is base ten on a chart);
  draw the rod added or taken. Number-line lessons (`g2-number-line-to-1000`, `g3-number-line-to-1000`): the
  routine "find the whole, count the gaps, divide, count on" has four new atoms; V20 says use the chunked flow.

### Multiplication (K-G5)
- **Now:** equal groups, arrays, number lines in jumps, bars (G1-G2); each table lesson has its own strategy
  (`g2-the-4-times-table` 2s track above 4s, `g2-the-8-times-table` double the 4s, `g3-6-times-table-and-division-facts`
  double the 3s, `g3-multiply-and-divide-by-9` x10 then take a group, `g3-11-times-table-and-division-facts` 10 + 1).
  Multi-digit: counters in a chart then expanded column (`g2-multiply-a-2-digit-number-by-a-1-digit-number-no-exchange`,
  `g3-multiply-a-2-digit-number-by-a-1-digit-number`), area model and column (`g4-multiply-a-2-digit-number-by-a-2-digit-number-area-model`,
  `g4-multiply-a-2-digit-number-by-a-2-digit-number`), column (`g5-multiply-up-to-a-4-digit-number-by-a-2-digit-number`).
- **Competing methods:** 310 of 586 multiplication warm-up boxes teach only "x means groups" and respond "Count in 5s on
  fingers" from 0 (e.g. `g2-read-time-on-a-digital-clock`), for any fact; `g5-add-and-subtract-any-two-fractions` Warm-up 1
  teaches "split 7 into 5 and 2" and responds "Count on 7 from 49". `g3-efficient-multiplication` teaches partition,
  halve and double, and adjust in one lesson. `g3-informal-written-methods-for-multiplication` uses base ten, a number
  line and a part-whole in one lesson.
- **Steps:** facts up to 60 are equal groups ringed and counted one group at a time; bigger facts are skip-count hops
  from 0. Neither shows the derived fact the lesson teaches.
- **Recommendation:** concept with groups and arrays (keep). Facts: x2, x5, x10 anchors, then one chain for the rest
  (x4 double x2; x8 double x4; x3 = x2 + x1; x6 = x5 + x1; x9 = x10 - x1; x7 = x5 + x2), the same split drawn on the
  same array every time, and the same chain in the warm-up response and the Steps. Multi-digit: area model, then
  expanded column (partial products), then compact column; drop the number line for multiplication after G2.

### Division (PK-G5)
- **Now:** sharing and grouping are taught as two separate models (PK-G2), then part-whole with place value
  (`g3-divide-a-2-digit-number-by-a-1-digit-number-1`), short division with the DMSB card (`g4-short-division`),
  factor chains (`g4-efficient-division`, `g5-division-using-factors`) and long division with a multiples track
  (`g5-introduction-to-long-division`).
- **Recommendation:** grouping as the calculation model ("How many 6s make 24?"), solved by the related
  multiplication fact on the same array; sharing stays as a story type. One written method: part-whole with counters,
  then short division with a plain step card (Share, Multiply, Take away, Bring down: words, not letters). Factor
  chains as enrichment. Remainders: always interpret in the story (`g4-multi-step-word-problems-divide-and-interpret-the-remainder` is good).

### Fractions (G1-G5)
- **Now:** the same fraction bar from G1 to G5 (70 lessons), stacked equal-length bars to compare, a fraction
  number line, an area grid for fraction x fraction. Avoid lists cover S3 (bigger denominator, bigger fraction).
- **Good:** the most consistent visual model on the site.
- **Change:** the engine step "Make the denominators the same." is the first step of every compare
  (`fractions_compare`), also for unit fractions and same-numerator fractions that the lessons teach by part size
  (`g2-compare-and-order-unit-fractions`). One method per operation: `g4-subtract-from-a-mixed-number-breaking-the-whole`
  adds improper fractions "as a second method"; `fractions_addsub` "Make the denominators the same" is two atoms
  (find the common denominator, then rename each fraction). Steps lines in G4-G5 fractions are the longest on the
  site (equations with three fractions in one step).

### Decimals and percentages (G3-G5)
- **Now:** hundred square, O / Tenths / Hundredths chart, column with the points lined up and a placeholder 0
  (`g4-add-decimals-with-different-numbers-of-decimal-places`); "the digits move, the point stays" for x10.
- **Good:** consistent and tied to whole-number place value. `g4-efficient-strategies-for-adding-and-subtracting-decimals`
  is a choose lesson (enrichment for IEPs).

### Measurement, time, money, data, geometry
- **Good:** real tools first; scales read as number lines; perimeter by ticking each side; area by rows of squares,
  then length x width; one geared clock; time durations on a time line jumping to the o'clock; coins counted from the
  greatest on a track; graphs read with an L-shaped trace; geometry from real shapes with the rule card visible.
- **Change:** key-word teacher lines in data and money lessons (`g1-make-tally-charts`, `g1-calculate-with-money`,
  `g2-add-money-us-dollars-cents`: "Total means add"). Conversions: one model (the 2-column ratio table) from G2 to G5;
  some lessons use a ladder, others a double number line (`g4-convert-units-of-time`). V20 orientation variation:
  second examples should turn the shape or graph.

### Word problems (K-G5)
- **Now:** K: First, Then, Now and the part-whole model (`k-missing-number-problems`); G1-G4: part-whole bars,
  comparison bars, equal-part bars (`g2-solve-one-step-word-problems-using-bar-models`,
  `g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models`); G5: step planners
  (`g5-solve-multi-step-problems`). The Avoid lists rightly say "decide from the bar, not one word".
- **Problems:** no common routine; the bar is the Draw step but there is no Read / Circle / Write / Solve; key words
  survive in 43 lessons' teacher lines (S10); Steps draw a number line, not the bar (item 1); `multdiv_story` step 2 is
  "Work it out."
- **Recommendation (WWC Rec. 4, schema-based instruction; V20 Read, Circle, Draw, Write, Solve):**
  Read it (teacher reads aloud first), Circle the numbers and underline the question, Draw the bar and name the
  schema (Total, Difference, Change, Equal groups, Times as many), Write the equation and the answer sentence (frame),
  Solve and check. The same five icons on every word problem, K to G5.

---

## Steps wording (one atom, one verb, 8 words)

| Source | Lines | Over 8 words | 2+ sentences | No verb (equation only) | WHY / because |
|---|---|---|---|---|---|
| Guide "How to do it" | 50,218 | 1,806 (4%) | 3,036 (6%) | 5,404 (11%) | 94 (0.2%) |
| Paper steps | 94,447 | 1,422 (2%) | 8,046 (9%) | 12,074 (13%) | n/a |
| Engine examples | 2,251 | 41 (2%) | 74 (3%) | 13 (1%) | 0 |

- **Good:** steps are already atomised (median 3 lines per problem; only 81 lists have 5 or more), 95% of slides
  have a concrete step and 73% an ELL frame; every lesson has 3 key words with Arabic and transliteration.
- **Fail examples:** "Point to the next cookie. Draw 1 counter. Keep going to the last cookie." (`k-represent-objects`:
  3 actions); "34 + 50: ones 4 + 0 = 4. Tens 3 + 5 = 8. 84." (`g1-add-two-2-digit-numbers-across-a-10`); "4 x 4 = 16.
  Write 6. Exchange 1 ten." (`g3-multiply-a-2-digit-number-by-a-1-digit-number`); "Top: 1 x ? = 5. It is 5."
  (`g4-recognise-equivalent-fractions`); "Check." alone (`g5-add-and-subtract-integers`).
- **Self-explanation:** none in Steps; 1% of ASKs. V20 makes it mandatory at I Do to We Do.
- **Idioms and labels:** "bus stop", "DMSB", "carry" (6 lessons), "Left means multiply", "flip" (fine in PK
  geometry), "the crocodile" (banned already). "on the dot" is literal (ruler) and fine.
- **SAY:** 918 of 21,374 SAY sentences (4%) are over 12 words (V20: under 12, never over 15).

## Steps demonstrations (the pictures)

The steps-audit branch fixed most drawing faults (every step changes the picture, never the answer early, the card's
own picture, style A base ten, labelled number lines). What is left is pedagogical:

1. **Model match (dual coding with the lesson):** the picture comes from the numbers, not the lesson (item 1). A
   student who learned the bar model in the I Do sees a number line in the Steps: two models, double load.
2. **Words and picture disagree:** guide words "Start at 9" with hops starting at 7 (item 2); "Use the inverse" with no
   picture of the fact family.
3. **CRA:** Steps are representational only. That is right for the Steps view, but the first step of an I Do run could
   show the concrete tool the lesson names (a photo-style ten frame or rods), as V20 asks the I Do to reference the
   concrete stage.
4. **Fact pictures count instead of derive:** equal groups ringed one at a time and skip-count hops from 0 (item 4).
5. **Misconception prevention:** Steps never show a wrong example. LOOK FOR has the mistake for the teacher only.
   One "Not this:" step on I Do runs, using the misconceptions library (S1 to S10), would match V20 I Do Step 4.
6. **Check step:** 5% of runs end with a check (inverse, estimate, "does it make sense"); multi-step problems should
   always end with one.

## Lesson explanations and supports (guide, slides) by family

- **Strong everywhere:** each lesson names one key model and an Avoid list; concrete then visual access on 95% of
  slides; Tier 2-3 access lines; frames; key words with Arabic.
- **Facts (K-G2) and multiplication warm-ups:** the Teaching point and the Watch-for response often teach different
  strategies (items 2, 4).
- **Multi-digit and word problems:** the Teacher words carry key-word rules and "lots of" that the Avoid list bans.
- **Too many tools:** median 3 to 4 tools per lesson's main slides; 18 lessons show 7 or more
  (`g5-reasoning-tasks` 9, `g5-end-of-year-investigation-projects` 9, `g3-7-times-table-and-division-facts` 8).
- **ASK:** almost never offers a point/show answer; correction scripts rarely use "Point to step one".

## Other flags

- **Several strategies to the same students in one lesson:** `g2-add-10s-across-a-100`, `g2-subtract-10s-across-a-100`,
  `g3-efficient-multiplication`, `g3-efficient-subtraction`, `g3-informal-written-methods-for-multiplication`,
  `g4-efficient-division`, `g4-efficient-strategies-for-adding-and-subtracting-decimals`, `g4-mental-strategies`,
  `g4-solve-problems-with-multiplication`, `g4-subtract-from-a-mixed-number-breaking-the-whole`, `g2-make-decisions`,
  `g5-mental-calculations-and-estimation`, `g5-solve-problems-with-multiplication`,
  `g5-percentage-of-an-amount-multi-step`.
- **Inefficient methods:** count on from the smaller addend in the Steps; "Count on 7 from 8" responses after make 10;
  "Hop forward 9 times"; doubles by "count on 16 from 16"; facts by skip counting from 0; "Count on in 1s" sequences.
- **Skills not yet taught:** the lessons respect their own Avoid lists from I Do to Exit (a script checking each
  lesson's steps against its own Avoid list found 11 hits, all false positives on reading). Warm-ups are the risk:
  their spaced boxes use strategies (make 10, derived facts) from lessons that may not have been taught yet in a
  re-sequenced unit; check warm-up strand dates against the CCSS order.
- **ELL vocabulary load:** 3 key words per lesson is right, but the step text uses more terms than the 3 (exchange,
  partition, placeholder, denominator, inverse, multiple, factor) with no picture beside the word. Generators should
  check that each academic word in a step is either a lesson key word or in a house word bank already met.

## Where our method is already good

- CRA is built into every lesson (concrete step on 95% of slides; base ten, frames, bars).
- One model per strand across grades for place value (chart), fractions (bar), decimals (chart and hundred square),
  rounding (number line with halfway), time (clock and time line), data (L-trace).
- Avoid lists ban the tricks that do not scale ("add a zero", "carry", "borrow", "move the decimal point", key words,
  digit rules, the finger trick for 9s).
- The written column is always taught beside a place-value chart; "exchange" is the one word.
- Word-problem lessons use the bar model (the right schema model).
- Steps are short (median 3 lines), every step has a picture, never shows the answer early, colours have one meaning
  each (given blue, now gold, answer green, exchange red).
- ELL: frames, Arabic key words, "In this problem we..." intros on every slide.

---

## Rules the generators can check automatically

Each rule: what to check, then a pass and a fail. "Line" is one Steps line (`text`) or one student instruction.

| # | Rule | How to check | Pass | Fail |
|---|---|---|---|---|
| W1 | One action verb per line | Split on sentence ends and ", then"; at most one imperative verb from the verb list (count, add, take, write, circle, draw, find, jump, ring, put, read, check, say, point, share, multiply, divide, split, exchange) | "Circle the numbers." | "Circle the numbers and underline the question." |
| W2 | At most 8 words per line | Count words after removing the step number; an equation (digits, signs, = ) counts as 1 word | "Take 1 from 7 to make 10." | "Find the one with a point and a round bottom." (10) |
| W3 | Starts with a verb | First word is in the verb list, or the line is a question; pure equations go in `change`, not `text` | "Add 10 and 4: 14." | "10 and 4 is 14." |
| W4 | One atom per line | At most one equation per line | "Ones: 4 + 0 = 4." | "Ones 4 + 0 = 4. Tens 3 + 5 = 8. 84." |
| W5 | House words only | Every content word is in the word bank (`lessons/_kit/WORDBANK.md` plus the lesson's key words); flag synonyms | "3 groups of 4" | "3 lots of 4", "hop" next to "jump" |
| W6 | No idioms or labels | Regex list: bus stop, DMSB, carry, borrow, magic, trick, crocodile, friendly number, chop | "Exchange 10 ones for 1 ten." | "Carry the 1." |
| W7 | No key-word rule | Regex `(total\|altogether\|in all\|left\|fewer\|more than\|each) means (add\|subtract\|take away\|multiply\|divide)` | "The ? is the whole, so we add." | "Total means add." |
| W8 | No vague step | Reject lines that are only: Work it out, Solve it, Check, The answer, Box n | "Multiply 9 by 12: 108." | "Work it out." |
| W9 | Self-explanation | Each I Do / worked-example run has one WHY prompt answerable by pointing or one word | "Point to the 10 we made." | (none) |
| W10 | Point/show alternative | Every ASK has "Point to", "Show me" or a one-word answer option | "What is 7 + 9? Point to 10 first." | "Why did you split 7?" |
| W11 | Short SAY | Each SAY sentence 12 words or fewer (never over 15) | "We make 10 first." | A 16-word SAY sentence |
| W12 | Frame without the answer | ELL frame has a blank and does not contain the key | "7 + 9 = ___." | "7 + 9 = 16 because ___." |
| S1 | Strategy matches the teaching point | The Watch-for response and Tier line name the same strategy family as the Teaching point (make 10, doubles, count on, column, number line) | TP make 10, response "9 needs 1. Make 10." | TP make 10, response "Count on 7 from 8." |
| S2 | Start at the larger addend | For a + b with b > a and a <= 10, words and picture start at b | 2 + 9: start at 9, +1 to 10, +1 | 2 + 9: start at 2, +8, +1 |
| S3 | No counting in ones past 3 | G1 and up: a run of more than 3 single-unit hops or counts fails, unless the lesson is a counting lesson | 68 + 6: +2 to 70, +4 | "Hop forward 9 times." |
| S4 | Facts are derived, not recounted | x and ÷ facts not in x2, x5, x10: the steps name the anchor and the split | 7 x 6: "5 x 6 = 30. 2 x 6 = 12. 42." | "Count in 6s: 6, 12, 18 ... 42." |
| S5 | Doubles by a known double | Double n > 5: double the tens and the ones, or a known double | Double 16: "Double 10 is 20. Double 6 is 12. 32." | "Count on 16 from 16." |
| S6 | One strategy per lesson | Count distinct strategy markers in I Do and We Do; more than 1 fails unless the lesson is tagged "choose a method" | `g2-add-two-numbers-across-a-100`: column only | `g2-add-10s-across-a-100`: line bridge and 13 tens |
| S7 | Uses only what is taught | Steps text does not use a method or word on the lesson's Avoid list or a later lesson's key words | `g1-add-two-2-digit-numbers-not-across-a-10` with no exchange | A remainder in a lesson before remainders |
| D1 | Picture is the lesson's model | Map the Key model to a picture kind (bar model to bar, column to column, base ten or chart to pv) and compare with the Steps `vis` | Word problem with a bar | Word problem drawn as hops |
| D2 | Words and picture agree | The number a line names as a start or a change is the one the picture lights | "Start at 9." and the hop starts at 9 | "Start at 9." and the hop starts at 7 |
| D3 | A picture on every worked example | Every I Do, We Do and Steps run has a picture on every step (steps-audit check 2) | Each Next changes the drawing | A talking step |
| D4 | No split attention | Picture and its words in one view; labels on the picture, not in a key | Labels beside the bars | A legend under the picture |
| D5 | Never the answer early | No step draws the final value before the step that finds it (steps-audit check 6) | Answer green on the last step | Answer drawn on step 2 |
| D6 | One wrong example | Each I Do run has one "Not this:" step from the misconceptions library (S1 to S10) | "Not 25. 2 - 7 needs an exchange." | No non-example |
| D7 | Ends with a check | Multi-step runs and word problems end with a check step (inverse, estimate or "Does it make sense?") | "Check: 19 + 5 = 24." | Ends at the answer |
| D8 | At most 2 models per lesson | Distinct visual tools in I Do, We Do and You Do: one concrete plus one drawn | Ten frame, then number line | 7 different tools |
| D9 | Orientation variation | Geometry, fractions and graphs: the second example turns the picture | A vertical then a horizontal bar | Both examples the same way up |
| D10 | Same model across grades | The family's drawn model (table above) is the one used in every grade's lesson of that family | Fraction bar G1 to G5 | Ladder in G4, ratio table in G5 for the same conversion |

---

## Open questions for Tim

1. **White Rose order vs one method:** may students with IEPs skip or defer the choose-a-method lessons
   (`g3-efficient-subtraction`, `g4-mental-strategies`, `g4-efficient-division`, `g5-mental-calculations-and-estimation`
   and the others listed), teaching them as enrichment once one method is secure?
2. **Start at the larger number:** the steps-audit rule says a sum starts at its first number. For SPED, count on
   (and make 10) from the larger addend is the efficient strategy. Which rule wins for the Steps?
3. **The one written subtraction method:** column with exchange from G2 (with the chart), and the number line only for
   mental work near a 10 or 100. Agree?
4. **Word problems:** adopt Read, Circle, Draw, Write, Solve on every word problem K to G5, with the five schema names
   (Total, Difference, Change, Equal groups, Times as many)? Which English names suit our ELL students?
5. **House words:** "jump" or "hop"? Ban "lots of" everywhere (330 paper steps use it)? Replace the DMSB card with words?
6. **Self-explanation and wrong examples on screen:** should the Steps show the WHY prompt and a "Not this:" step to
   students, or only in the teacher's Guide card? (V20 bans a printed self-explanation box on worksheets.)
7. **The 8-word limit:** count an equation as one word (as in the checks above), or count every number?
8. **Fact fluency:** do you want a daily timed fact routine (WWC Rec. 6) added to the warm-up, using the derived-fact
   chain, or is the warm-up enough?
9. **Which grades first?** If the instructional assistants and SPED teachers mostly use G1 to G3, items 2, 4 and 5 are
   where to start.

---

## Files and how to rerun

- `AUDIT.md` (this file), `strategies.csv` (935 rows).
- `tools/extract.py <repo> all.json`: guides, guide slides and paper steps for every lesson.
- `tools/eng.js out.json` (run from `lessons/regen`): one worked example per Regenerate type used by a lesson.
- `tools/fam.py`: the family of each lesson (slug rules plus overrides).
- `tools/wording.py`: the wording counts (reads `all.json` and `engine.json`).
- `tools/tools.py`: the visual tools per guide slide.
- `tools/build_csv.py`: `strategies.csv` (reads `all.json`, `toolsper.json` and the steps-audit `hits.csv`).
