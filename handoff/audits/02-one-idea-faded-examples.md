# Audit 2: One idea per lesson and faded examples (decision 7)

Branch `audit-reports-4dec`, 4 Dec 2026. Report only: no lesson files were changed.

**Decision 7:** one new idea per lesson; worked examples that fade (fully worked, then partly worked, then on your own). A reviewer said lessons do not practice one problem type enough before moving on. Flag lessons with two new ideas so Tim can decide whether to split them.

## How this was checked
- 934 lessons from the sources (`g1_the_5_and_10_times_tables` does not load and is left out).
- **Problem type (estimated):** each problem's prompt with numbers, names and quotes taken out, the verb made standard (find / write / work out / calculate all count as "find"), first 5 words kept. Word problems (a named person or a long "How many ... ?") and "someone says ... true or false?" problems are one type each. This splits a few types that a teacher would call the same, so counts of types are a little high; the full list per lesson is in `02-problem-types.csv` for checking.
- **Partly worked step (measured, then checked by hand):** a We Do problem whose answer frame shows at least one finished line (with a number from the answer) next to a line with empty boxes. The detector was checked by hand on Counting and Place Value lessons (for example `g1-10-more-10-less`, `g1-recognise-tens-and-ones`, `g2-hundreds`): none of them has a partly worked We Do. Searching the notes for "the first step is done", "finish", "the rest" found the same.
- **Two new ideas (candidates for Tim):** the title joins two operations ("add and subtract", "multiply and divide", "measure and estimate") or two skills ("compare and order", "read and write"); extra weight if the CCSS codes come from two domains or the I Do teaches each idea in a separate example. Every lesson teaches exactly 3 key words, so vocabulary count does not separate them.

## Summary

| Check | Lessons flagged | Of |
|---|---|---|
| No partly worked step in We Do (straight from fully worked I Do to blank We Do and You Do) | **927** | 934 |
| Too little practice of one type before switching | **481** | 934 |
| I Do 1 type not practiced in the ★ You Do problems | **516** | 934 |
| Two new ideas: strong candidates (score 2 or more) | **38** | 934 |
| Two new ideas: weaker candidates (score 1: "compare and order", "read and write") | **21** | 934 |

**Problem types:** a You Do has on average **6.0 types in 7.5 problems**. In **641** lessons no type appears 3 or more times in You Do; in **286** every You Do problem is a different type. This supports the reviewer: the You Do is a tour of problem types (★ fluency, ★★ varied, ★★★ reasoning and word problems), not practice of one type.

### Counts per grade

| Grade | Lessons | No partly worked step | Too little practice | I Do 1 type not in ★ | Two ideas (strong) |
|---|---|---|---|---|---|
| PK4 | 110 | 110 | 102 | 105 | 0 |
| K | 119 | 119 | 55 | 68 | 3 |
| G1 | 127 | 125 | 61 | 65 | 2 |
| G2 | 149 | 146 | 74 | 83 | 8 |
| G3 | 144 | 144 | 65 | 66 | 6 |
| G4 | 150 | 149 | 64 | 63 | 10 |
| G5 | 135 | 134 | 60 | 66 | 9 |

### Counts per strand

| Strand | Lessons | No partly worked step | Too little practice | Two ideas (strong) |
|---|---|---|---|---|
| Counting and Place Value | 147 | 147 | 94 | 3 |
| Addition and Subtraction | 81 | 79 | 43 | 7 |
| Multiplication, Division, Operations | 97 | 96 | 45 | 5 |
| Fractions, Decimals and Percentages | 88 | 88 | 30 | 10 |
| Measurement | 123 | 120 | 64 | 3 |
| Geometry | 89 | 89 | 60 | 2 |
| Statistics and Data | 20 | 20 | 12 | 0 |
| Enrichment | 260 | 260 | 122 | 5 |
| Not mapped | 29 | 28 | 11 | 3 |

## Finding 1: no partly worked step (template level)

The lesson template goes I Do (2 or 3 fully worked examples with teacher notes) to We Do (4 problems, blank answer frames, the teacher guides aloud) to You Do. Only these lessons show a finished first line in a We Do frame: `g1-fact-families-addition-and-subtraction-bonds-within-20`, `g1-subtract-across-10`, `g5-1-step-function-machines`, `g2-solve-longer-by-problems-using-bar-models`, `g2-solve-shorter-by-problems-using-bar-models`, `g2-subtract-money-us-dollars-cents`, `g4-add-and-subtract-decimals-across-1`.

**Suggested fix (template, then content):**
1. Add a `given` field to We Do problems: the frame lines that are already filled in. Render them in gray, already written.
2. Fade across We Do: We Do 1 shows all steps but the last; We Do 2 shows the first step only; We Do 3 and 4 are blank. Example for `g1-10-more-10-less` We Do 1 (29): "10 less than 29 is **19**" shown, "10 more than 29 is ___" blank.
3. Reuse the Show steps engine (decision 14) so the same steps can be shown one at a time on the slide.
4. Start with Counting and Place Value (pilot), then the strands in the order below.

## Finding 2: too little practice of one type

**Suggested fix:** reorder the You Do into blocks: ★ = 3 or 4 problems of the I Do type (same frame, numbers changing), ★★ = 2 or 3 of the second type, ★★★ = 1 or 2 reasoning or word problems. Move the extra one-off types to Extra Practice. This is also the shape the Regenerate and Practice pages need (one type, many problems).

## Finding 3: two new ideas (for Tim to decide)

| Score | Strand | Grade | Lesson | Evidence | Suggested decision |
|---|---|---|---|---|---|
| 4 | Multiplication, Division, Operations | G5 | `g5-add-or-multiply` | title joins "add" and "multiply"; CCSS from 2 domains (NF, OA); I Do teaches them in separate examples (I Do 1: add; I Do 2: multiply); rule has 2 sentences: "One pair, two links: how much MORE (add) and how many TIMES the size (multiply). Each link" | Split into 2 lessons (one per idea), or teach the second idea as the next day's review |
| 3 | Addition and Subtraction | K | `k-add-or-subtract-1-or-2` | title joins "add" and "subtract"; I Do teaches them in separate examples (I Do 2: add; I Do 3: subtract); rule has 2 sentences: "2 more: add 2. Jump forward 2. 2 fewer: subtract 2. Jump back 2. The number you land on is" | Split into 2 lessons (one per idea), or teach the second idea as the next day's review |
| 3 | Addition and Subtraction | G1 | `g1-add-and-subtract-1s` | title joins "add" and "subtract"; CCSS from 2 domains (NBT, OA); rule has 2 sentences: "Add or subtract 1s. Only the ones change. The tens stay the same. 25 + 2 = 27." | Split into 2 lessons (one per idea), or teach the second idea as the next day's review |
| 3 | Multiplication, Division, Operations | G5 | `g5-add-and-subtract-integers` | title joins "add" and "subtract"; I Do teaches them in separate examples (I Do 1: add; I Do 3: subtract); rule has 2 sentences: "Line up the ones under the ones. Add from the right. 8 + 7 = 15: write 5, exchange 10 ones" | Split into 2 lessons (one per idea), or teach the second idea as the next day's review |
| 3 | Fractions, Decimals and Percentages | G4 | `g4-add-and-subtract-fractions-with-the-same-denominator` | title joins "add" and "subtract"; I Do teaches them in separate examples (I Do 2: add; I Do 3: subtract); rule has 2 sentences: "When the denominators are the same, add or subtract the numerators. The denominator stays " | Split into 2 lessons (one per idea), or teach the second idea as the next day's review |
| 3 | Measurement | G2 | `g2-add-and-subtract-within-100-on-a-number-line-jumps-of-tens-and-ones` | title joins "add" and "subtract"; CCSS from 2 domains (MD, NBT); rule has 2 sentences: "Start at the first number. Split the other number into tens and ones. Jump the tens first," | Split into 2 lessons (one per idea), or teach the second idea as the next day's review |
| 3 | Enrichment | G3 | `g3-add-and-subtract-1s-10s-100s-and-1000s` | title joins "add" and "subtract"; I Do teaches them in separate examples (I Do 1: add; I Do 3: subtract); rule has 2 sentences: "Find the place you add or subtract. Change only that digit. If it passes 9 or goes below 0" | Split into 2 lessons (one per idea), or teach the second idea as the next day's review |
| 3 | Not mapped | G4 | `g4-add-and-subtract-decimals-across-1` | title joins "add" and "subtract"; I Do teaches them in separate examples (I Do 1: add; I Do 3: subtract); rule has 2 sentences: "To add across 1, make 1 first, then add the rest. To subtract across 1, take away down to " | Split into 2 lessons (one per idea), or teach the second idea as the next day's review |
| 3 | Not mapped | G4 | `g4-use-known-facts-to-add-and-subtract-decimals-within-1` | title joins "add" and "subtract"; I Do teaches them in separate examples (I Do 1: add; I Do 3: subtract); rule has 2 sentences: "Use a fact you know. Keep each digit in its place: tenths with tenths, hundredths with hun" | Split into 2 lessons (one per idea), or teach the second idea as the next day's review |
| 2 | Counting and Place Value | G4 | `g4-compare-and-order-numbers-to-100000` | title joins "compare" and "order"; I Do teaches them in separate examples (I Do 1: compare; I Do 3: order); rule has 2 sentences: "Line up the columns. Start at the greatest column. TTh: 2 and 2. Th: 2 and 2. H: 5 and 4. " | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Counting and Place Value | G4 | `g4-multiply-and-divide-multiples-of-10-using-basic-facts-e-g-90-x-50-300-30` | title joins "multiply" and "divide"; rule has 2 sentences: "Find the basic fact. Then say the place: 3 × 4 tens = 12 tens = 120." | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Counting and Place Value | G5 | `g5-compare-and-order-any-integers` | title joins "compare" and "order"; I Do teaches them in separate examples (I Do 1: compare; I Do 3: order); rule has 2 sentences: "Line up the ones. 132,812 has 1 hundred thousand; 73,421 has none. So 132,812 > 73,421, ev" | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Addition and Subtraction | K | `k-add-and-subtract-within-5-written-vertically-column-form` | title joins "add" and "subtract"; rule has 2 sentences: "The numbers can go across or down. The answer goes under the line." | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Addition and Subtraction | G1 | `g1-add-and-subtract-10s` | title joins "add" and "subtract"; rule has 2 sentences: "To add 20, add 2 tens. To subtract 30, take away 3 tens. The ones stay the same." | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Addition and Subtraction | G2 | `g2-add-and-subtract-100s` | title joins "add" and "subtract"; rule has 2 sentences: "Add or subtract 100s: only the hundreds digit changes. I know 4 + 2 = 6, so 4 hundreds + 2" | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Addition and Subtraction | G2 | `g2-add-and-subtract-10s` | title joins "add" and "subtract"; rule has 2 sentences: "Add or subtract 10s: only the tens digit changes. The hundreds and the ones stay the same." | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Addition and Subtraction | G2 | `g2-add-and-subtract-1s` | title joins "add" and "subtract"; rule has 2 sentences: "Add or subtract 1s: only the ones digit changes. I know 5 + 2 = 7, so 125 + 2 = 127." | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Multiplication, Division, Operations | G3 | `g3-multiply-and-divide-by-6` | title joins "multiply" and "divide"; rule has 2 sentences: "3 rows of 6 = 18, so 3 × 6 = 18 and 6 × 3 = 18. 18 ÷ 6 = 3." | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Multiplication, Division, Operations | G3 | `g3-multiply-and-divide-by-7` | title joins "multiply" and "divide"; rule has 2 sentences: "7 = 5 + 2. So 7 × 6 = 5 × 6 + 2 × 6 = 30 + 12 = 42." | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Multiplication, Division, Operations | G3 | `g3-multiply-and-divide-by-9` | title joins "multiply" and "divide"; rule has 2 sentences: "3 rows of 9 = 27. 3 × 9 = 27, 9 × 3 = 27, 27 ÷ 9 = 3, 27 ÷ 3 = 9." | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Fractions, Decimals and Percentages | G3 | `g3-compare-and-order-non-unit-fractions` | title joins "compare" and "order"; I Do teaches them in separate examples (I Do 1: compare; I Do 3: order); rule has 2 sentences: "Use the same whole. Same denominator: the greater the numerator, the greater the fraction." | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Fractions, Decimals and Percentages | G4 | `g4-compare-and-order-fractions-greater-than-1` | title joins "compare" and "order"; I Do teaches them in separate examples (I Do 1: compare; I Do 3: order); rule has 2 sentences: "Same denominator: the greater numerator is greater. Different denominators: make them the " | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Fractions, Decimals and Percentages | G4 | `g4-order-and-compare-any-decimals-with-up-to-3-decimal-places` | title joins "compare" and "order"; CCSS from 2 domains (NBT, NF); rule has 2 sentences: "Line up the decimal points. Write placeholder zeros so both numbers have the same decimal " | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Fractions, Decimals and Percentages | G4 | `g4-order-and-compare-decimals-same-number-of-decimal-places` | title joins "compare" and "order"; CCSS from 2 domains (NBT, NF); rule has 2 sentences: "Line up the decimal points. Start at the column with the greatest value. If the digits are" | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Fractions, Decimals and Percentages | G5 | `g5-add-and-subtract-any-two-fractions` | title joins "add" and "subtract"; rule has 2 sentences: "Find a common multiple of the denominators. Change both fractions. Add or subtract the num" | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Fractions, Decimals and Percentages | G5 | `g5-add-and-subtract-decimals` | title joins "add" and "subtract"; rule has 2 sentences: "Line up the decimal points. Start with the smallest column. Exchange 10 for 1 when you nee" | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Fractions, Decimals and Percentages | G5 | `g5-add-and-subtract-simple-fractions` | title joins "add" and "subtract"; rule has 2 sentences: "Make the denominators the same. Add or subtract the numerators. The denominator stays the " | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Fractions, Decimals and Percentages | G5 | `g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern` | title joins "multiply" and "divide"; rule has 2 sentences: "10² = 10 × 10 = 100. The exponent tells how many zeros, and how many places the digits mov" | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Fractions, Decimals and Percentages | G5 | `g5-multiply-and-divide-decimals-in-context` | title joins "multiply" and "divide"; rule has 2 sentences: "Draw the bar. Whole unknown: multiply. One part unknown: divide. Keep the decimal point in" | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Measurement | G2 | `g2-measure-and-estimate-in-inches-and-feet` | title joins "measure" and "estimate"; rule has 2 sentences: "Line up the end with 0. Read the number at the other end. Small things: inches. Big things" | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Measurement | G3 | `g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l` | title joins "measure" and "estimate"; rule has 2 sentences: "Find the numbers on each side of the pointer or the top of the liquid. Count the steps bet" | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Geometry | G2 | `g2-measure-and-draw-accurately` | title joins "measure" and "draw"; rule has 2 sentences: "Line up the end of the line with 0. Read the number at the other end. 1 cm = 10 mm." | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Geometry | G5 | `g5-measure-and-classify-angles` | title joins "measure" and "classify"; rule has 2 sentences: "Compare with a right angle first. Put the center of the protractor on the vertex. Line up " | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Enrichment | K | `k-find-and-make-number-bonds-to-20` | title joins "find" and "make"; rule has 2 sentences: "Fill 2 ten frames. 16 red and 4 yellow. Both frames are full, so altogether there are 20." | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Enrichment | G2 | `g2-add-and-subtract-capacity-and-volume` | title joins "add" and "subtract"; rule has 2 sentences: "Add liters with liters. Add milliliters with milliliters. Then put them together. 1 L = 1," | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Enrichment | G2 | `g2-add-and-subtract-mass` | title joins "add" and "subtract"; rule has 2 sentences: "Add the kilograms: 1 kg + 2 kg = 3 kg. Add the grams: 100 g + 700 g = 800 g. The total mas" | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Enrichment | G4 | `g4-compare-and-order-negative-numbers` | title joins "compare" and "order"; I Do teaches them in separate examples (I Do 1: compare; I Do 3: order); rule has 2 sentences: "Further left is less. Further right is greater. Every positive number is greater than ever" | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |
| 2 | Not mapped | G4 | `g4-multiply-and-divide-decimals-missing-values` | title joins "multiply" and "divide"; rule has 2 sentences: "Left = multiply. Right = divide. 1 place = 10, 2 places = 100, 3 places = 1,000. To find a" | Keep, but teach idea 1 fully (I Do, We Do, ★) before idea 2 appears |

Weaker candidates (score 1, usually two closely linked skills such as "compare and order"): `g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form`, `g4-compare-and-order-numbers-to-1000000`, `g4-read-and-write-numbers-to-1000000`, `g5-read-and-write-numbers-to-10000000`, `g5-write-and-interpret-numerical-expressions-words-to-expressions-expressions-to-words`, `g5-compare-and-order-denominator`, `g5-compare-and-order-numerator`, `g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form`, `g2-recognise-and-describe-2d-shapes`, `g2-recognise-and-describe-3d-shapes`, `g4-read-and-interpret-tables`, `g4-read-and-interpret-timetables`, `g2-compare-and-order-non-unit-fractions`, `g2-compare-and-order-unit-fractions`, `g3-add-two-or-more-fractions`, `g3-compare-and-order-angles`, `g3-compare-and-order-mixed-numbers`, `g4-read-and-interpret-line-graphs`, `g4-read-and-plot-coordinates`, `g5-read-and-interpret-pie-charts`, `g5-read-and-plot-points-in-four-quadrants`.

## Counting and Place Value: problem types per lesson (pilot strand)

Type counts are for We Do and You Do together; "max" is the most times one type appears in You Do.

| Grade | Lesson | You Do problems | You Do types | Max | Types (We Do + You Do, count) |
|---|---|---|---|---|---|
| PK4 | `pk-1-less` | 4 | 4 | 1 | # buns (1); count back # # # (1); word problem (1); # bun (1); cross out # balloon (1); count the cars that stay (1); match each group to # (1); draw # less dot than (1) |
| PK4 | `pk-1-more` | 4 | 4 | 1 | # apples (1); # balls (1); which tower is missing (1); word problem (1); draw # more date on (1); # balls # more (1); here are # ducks (1); draw # more flower (1) |
| PK4 | `pk-bonds-to-10-2-parts` | 4 | 4 | 1 | find another way # and (2); count the gaps (2); draw # cars in # (1); draw counters to make # (1); match the parts that make (1); color the ten frame in (1) |
| PK4 | `pk-bonds-to-10-3-parts` | 4 | 4 | 1 | count each part (1); count the ducks (1); count red and yellow (1); find the dots for the (1); count the ducks in each (1); color # red # yellow (1); count the red and the (1); draw # ducks (1) |
| PK4 | `pk-build-numbers-beyond-10-10-13` | 4 | 4 | 1 | mo fills a box with (1); build a staircase # # (1); the egg box game how (1); find # # and # (1); count the pom poms (1); draw # pom poms in (1); match each picture to its (1); draw counters to show # (1) |
| PK4 | `pk-build-numbers-beyond-10-14-20` | 4 | 4 | 1 | match the picture to # (1); build a tower to match (1); find a partner (1); build # (1); count the cubes (1); color # cubes yellow (1); match each picture to its (1); draw counters to show # (1) |
| PK4 | `pk-combine-2-groups` | 4 | 4 | 1 | how many flowers in each (1); can you see other groups (1); how many on each mat (1); how many fish and starfish (1); count each group (1); # here and # here (1); # fish here (1); count the flowers (1) |
| PK4 | `pk-compare-amounts` | 4 | 4 | 1 | which set has more (2); grab a handful (1); make the sets the same (1); circle the set with more (1); circle the set with fewer (1); match each mug to a (1); draw the same amount of (1) |
| PK4 | `pk-compare-numbers-to-10` | 4 | 4 | 1 | order the dominoes fewer than (1); find the ten frame with (1); find the book with more (1); find who has more buttons (1); circle the group with more (1); circle the ten frame with (1); circle the # dominoes with (1); draw a group with more (1) |
| PK4 | `pk-composition` | 4 | 4 | 1 | count the bean bags in (1); shake and drop # beans (1); find # parts (1); find the parts (1); count the whole (1); draw a loop round each (1); color # red (1); draw the other part (1) |
| PK4 | `pk-composition-of-1-2-and-3` | 4 | 4 | 1 | word problem (1); # beanbags (1); shake and drop # counters (1); # children (1); draw # sheep in the (1); count all the apples (1); color the counters red and (1); draw # a different way (1) |
| PK4 | `pk-composition-of-1-5` | 4 | 3 | 2 | # beanbags (3); the whole is # (2); # teddies (1); count the beanbags outside (1); count all the beanbags (1) |
| PK4 | `pk-composition-of-4-and-5` | 4 | 3 | 2 | word problem (3); the whole is # (2); build a tower of # (1); count the frogs in the (1); color the five frame red (1) |
| PK4 | `pk-composition-of-6-7-and-8` | 4 | 3 | 2 | put # spots on the (2); # spots (2); the whole is # (2); count the spots (1); draw # spots on the (1) |
| PK4 | `pk-composition-to-10` | 4 | 3 | 2 | find # plates that make (3); circle # plates that make (2); find the dots on the (1); draw the other part (1); draw dots on both sides (1) |
| PK4 | `pk-conceptual-subitising` | 4 | 4 | 1 | what do you see (2); can you see it in (2); find the parts (1); draw a loop around each (1); color # parts one red (1); circle the card that shows (1) |
| PK4 | `pk-conceptual-subitising-to-10` | 4 | 4 | 1 | find the small groups (3); draw it on your ten (1); count the dots altogether (1); count the counters altogether (1); circle the # plates that (1); draw # dots in # (1) |
| PK4 | `pk-conceptual-subitising-to-5` | 4 | 3 | 2 | circle how many altogether (2); flip the pancakes (1); draw what you see (1); find the groups (1); color # red (1); draw # red dots and (1) |
| PK4 | `pk-continue-patterns-beyond-10-10-13` | 4 | 4 | 1 | which number comes next (1); what do you notice (1); roll the dice (1); word problem (1); circle the number that comes (1); count on (1); find the missing number (1); draw the counters for # (1) |
| PK4 | `pk-continue-patterns-beyond-10-14-20` | 4 | 3 | 2 | # comes after and before (2); circle the number that comes (2); put the towers in order (1); which birthday card is missing (1); find the missing tower (1); color the missing tower (1) |
| PK4 | `pk-create-sorting-rules` | 4 | 4 | 1 | guess my rule (1); find the odd one out (1); which button can go in (1); make a rule for pens (1); circle the odd one out (1); my rule is all red (1); my rule is all round (1); my rule is all have (1) |
| PK4 | `pk-double-to-8-find-a-double` | 4 | 3 | 2 | double or not double (4); circle the double (2); count (1) |
| PK4 | `pk-double-to-8-make-a-double` | 4 | 4 | 1 | put # cubes into the (1); put # apples into the (1); make the double on the (1); draw the same again (1); make double # (1); put # in the pot (1); make the wings the same (1) |
| PK4 | `pk-doubles-to-10-find-a-double` | 4 | 4 | 1 | draw double # (1); find a double (1); compare the sides (1); find a partner with the (1); circle the double (1); find double # (1); circle every double (1); circle # cards that make (1) |
| PK4 | `pk-doubles-to-10-make-a-double` | 4 | 4 | 1 | draw double # (3); find # equal parts of (1); draw the same spots on (1); draw the same in the (1); draw the same dots on (1); draw # equal groups that (1) |
| PK4 | `pk-explore-even-and-odd` | 4 | 4 | 1 | count the teeth (1); count the arms (1); count the hairs (1); count the spots (1); circle the apple with no (1); circle the group where everyone (1); circle the alien with an (1); # (1) |
| PK4 | `pk-explore-sorting-techniques` | 4 | 4 | 1 | how have the buttons been (2); sort the animals (1); line up if you are (1); circle all the big buttons (1); circle all the round buttons (1); circle all the buttons with (1); draw # more button in (1) |
| PK4 | `pk-find-0-to-5` | 4 | 4 | 1 | sort # or not # (1); count the bean bags in (1); find your partner the same (1); count the balls (1); circle the plate with # (1); match the cards with the (1); count the fish (1) |
| PK4 | `pk-find-1-2-and-3` | 4 | 4 | 1 | find the cards that show (2); match the cards to the (1); circle the cards that show (1); count the fish (1); count the fingers (1); match each card to its (1) |
| PK4 | `pk-find-4-and-5` | 4 | 4 | 1 | match the number (1); which show # (1); say the sentence there are (1); find the shape with # (1); how many ducks (1); color # balls (1); circle the box with # (1); draw the same number of (1) |
| PK4 | `pk-find-6-7-and-8` | 4 | 4 | 1 | count the fingers (1); count the pencils (1); sort the cards # # (1); count out # buttons from (1); count the strawberries (1); circle the ten frame with (1); color # circles (1); match each card to its (1) |
| PK4 | `pk-find-9-and-10` | 4 | 4 | 1 | find the cards that show (2); count all the ducks (1); count the beads on the (1); circle the ten frame that (1); count the cookies (1); circle every card that shows (1); color # circles (1) |
| PK4 | `pk-identify-a-set` | 4 | 4 | 1 | is this a lunch set (1); word problem (1); find a set a red (1); which set does not match (1); circle the lunch box that (1); draw the missing apple (1); circle the one that does (1); circle the set that matches (1) |
| PK4 | `pk-introduce-zero` | 4 | 4 | 1 | count back # # # (1); count the dates on each (1); sort zero or not zero (1); circle the bowl with zero (1); circle the tree with zero (1); circle the # (1); circle the pictures that show (1) |
| PK4 | `pk-make-arrangements-of-10` | 4 | 4 | 1 | count each part (3); compare the # pictures (1); count # and # (1); count the pom poms in (1); circle every group of # (1); draw # dots your way (1) |
| PK4 | `pk-make-pairs-odd-and-even` | 4 | 4 | 1 | # children (1); # socks (1); # shoes (1); draw a loop around each (1); circle the sock with no (1); make pairs (1); join the apples in pairs (1) |
| PK4 | `pk-match-objects` | 4 | 3 | 2 | find the match for the (2); circle the match (2); feely bag take out one (1); find the one that does (1); match (1); circle the one that does (1) |
| PK4 | `pk-match-pictures-and-objects` | 4 | 4 | 1 | snap (2); match the button to its (1); find the shadow of the (1); tidy up where does the (1); circle the card that matches (1); match each one to its (1); match each object to its (1) |
| PK4 | `pk-represent-0-to-5` | 4 | 4 | 1 | draw the number on your (1); find # shells (1); draw the monkeys on the (1); draw # counters on the (1); match the same number (1); circle the picture that shows (1); draw # things (1) |
| PK4 | `pk-represent-1-2-and-3` | 4 | 4 | 1 | count the bowls (1); count the spoons (1); baby bear is # (1); listen (1); count the apples (1); draw # candle on the (1); color # cups (1); draw # spoons (1) |
| PK4 | `pk-represent-4-and-5` | 4 | 4 | 1 | how many dates (1); draw # on your fingers (1); how many counters (1); word problem (1); draw # candles on the (1); color # boxes (1); how many camels (1); draw # dots a different (1) |
| PK4 | `pk-represent-6-7-and-8` | 4 | 4 | 1 | draw the dots on the (4); count the counters (1); color # (1); match the plate to the (1); make # (1) |
| PK4 | `pk-represent-9-and-10` | 4 | 4 | 1 | draw # on the bead (2); count the cubes (1); find the missing number card (1); draw # counters on the (1); match each picture to its (1); circle the bead string that (1); draw # things (1) |
| PK4 | `pk-sort-objects-to-a-type` | 4 | 4 | 1 | sort brown and not brown (1); sort red and not red (1); tidy up animals in one (1); sort another way (1); circle all the acorns (1); circle all the star buttons (1); match each one to its (1); draw # more that belongs (1) |
| PK4 | `pk-subitise-0-to-5` | 4 | 4 | 1 | draw how many candles on (1); draw how many dots (1); find # cards with the (1); circle how many candles (1); circle how many dots (1); match the plates to the (1); draw # dots on the (1) |
| PK4 | `pk-subitise-1-2-and-3` | 4 | 3 | 2 | look at the dots (3); circle the plates with # (2); match the numbers to the (1); find a partner with the (1); draw the same number of (1) |
| PK4 | `pk-subitise-4-and-5` | 4 | 4 | 1 | look at the dots (2); match the number to the (1); throw the beanbag on the (1); color the plate with # (1); match each plate to a (1); circle the # plates with (1); draw # dots on the (1) |
| PK4 | `pk-verbal-counting-beyond-20` | 4 | 4 | 1 | count the starfish we caught (1); number ping pong i say (1); start at # (1); count back from # (1); count the fish (1); circle what comes after # (1); count the shells (1); find the missing number (1) |
| PK4 | `pk-verbal-counting-patterns` | 4 | 3 | 2 | circle the number that comes (2); i say # (1); find the missing number on (1); point and say # # (1); count back from # (1); find the missing number (1); count on (1) |
| K | `k-1-less` | 8 | 8 | 1 | complete the table (2); reasoning: someone says ... true or false? (2); roll the dice (1); count the cubes (1); take # cube away (1); cross out # counter (1); find # less than # (1); circle # less than # (1); find # less (1); # less each time (1) |
| K | `k-1-more` | 8 | 7 | 2 | draw # more counter (2); circle # more than # (2); find the missing number (2); use the track (2); reasoning: someone says ... true or false? (1); # more ball comes (1); word problem (1); color the number that is (1) |
| K | `k-1-more-1-less` | 8 | 7 | 2 | word problem (5); # counters (2); complete the table (1); find # less and # (1); make each number (1); complete the missing numbers (1); reasoning: someone says ... true or false? (1) |
| K | `k-1-more-and-1-less` | 8 | 8 | 1 | use the track (3); reasoning: someone says ... true or false? (2); word problem (1); # children sit down (1); there are # cars (1); color # more than # (1); add # more (1); find # less and # (1); complete the sentence (1) |
| K | `k-20-30-40-and-50` | 8 | 8 | 1 | which pictures show # (2); word problem (2); reasoning: someone says ... true or false? (2); complete the table (1); how many straws (1); complete the sentences (1); how many tens (1); count in tens (1); each bag has # dates (1) |
| K | `k-compare-groups-by-matching` | 8 | 4 | 5 | draw lines (8); # children get in a (1); draw # worm for each (1); reasoning: someone says ... true or false? (1); draw # ball for each (1) |
| K | `k-compare-numbers` | 8 | 5 | 3 | count (4); circle the words that fit (2); one card is false (1); count the cars (1); find a number (1); find < > or = (1); reasoning: someone says ... true or false? (1); find a number that makes (1) |
| K | `k-compare-numbers-to-20` | 8 | 8 | 1 | circle the words that fit (3); find < or > (2); word problem (1); who made the greater number (1); circle the greater number (1); circle the smaller number (1); circle the greatest number (1); find a number that makes (1); reasoning: someone says ... true or false? (1) |
| K | `k-count-backwards-within-10` | 8 | 5 | 2 | find the missing numbers (2); what comes before # (2); count back from # to (2); count back (1); count the counters (1); word problem (1); count the cubes (1); reasoning: someone says ... true or false? (1) |
| K | `k-count-by-making-groups-of-tens` | 8 | 6 | 2 | circle groups of ten (3); each pack has # pencils (2); count the groups of ten (2); word problem (1); reasoning: someone says ... true or false? (1); each rod is # cubes (1); count the counters (1); circle the number for # (1) |
| K | `k-count-from-20-to-50` | 8 | 6 | 2 | word problem (3); complete the number track (2); count forwards (2); count backwards (2); which number is forty one (1); complete the numbers (1); this track counts backwards (1) |
| K | `k-count-from-50-to-100` | 8 | 5 | 3 | word problem (5); complete the number track (2); reasoning: someone says ... true or false? (1); count backwards from # (1); count backwards (1); complete the hundred square (1); put the numbers in order (1) |
| K | `k-count-objects` | 7 | 7 | 1 | reasoning: someone says ... true or false? (3); count the counters (2); count the crayons (1); count the balls (1); count the bears (1); count the frogs (1); draw # counters (1); circle the group with # (1) |
| K | `k-count-objects-from-a-larger-group` | 7 | 7 | 1 | count only the yellow cubes (1); circle # apples (1); tiny must circle # frogs (1); count the bears (1); circle # balls (1); count only the red cubes (1); count the apples (1); count only the yellow counters (1); circle # cars (1); circle # frogs (1); jo must count out # (1) |
| K | `k-count-on-from-any-number` | 8 | 4 | 3 | complete the number track (5); start at # (4); word problem (1); what comes after # (1); count on from three (1) |
| K | `k-count-within-20` | 5 | 5 | 1 | word problem (2); count back (1); count on (1); count the frogs (1); circle the number after # (1); count the counters (1) |
| K | `k-estimate-on-a-number-line-to-20` | 8 | 7 | 2 | which arrow shows # (2); find # numbers between # (2); is # closer to # (2); reasoning: someone says ... true or false? (1); the arrow is close to (1); draw an arrow to estimate (1); estimate the number at the (1); paint covers a number (1); this line is # to (1) |
| K | `k-estimate-on-a-number-line-to-50` | 8 | 8 | 1 | word problem (3); which arrow shows # (2); the arrow is close to (1); find the number at halfway (1); find a number between # (1); where does # go (1); draw arrows to show where (1); estimate the numbers at the (1); what number could each arrow (1) |
| K | `k-fewer-more-same` | 8 | 5 | 4 | word problem (7); circle the box with more (2); circle the word (1); circle the box with fewer (1); circle all the boxes with (1) |
| K | `k-groups-of-tens-and-ones` | 6 | 4 | 3 | complete (3); word problem (2); count the tens and ones (2); count the counters (1); draw tens and ones to (1); count the tens (1) |
| K | `k-less-than-greater-than-equal-to` | 8 | 6 | 2 | count (3); find < > or = (2); draw towers to show # (1); circle the card that is (1); circle the words (1); reasoning: someone says ... true or false? (1); circle all the numbers that (1); draw a picture to show (1) |
| K | `k-order-numbers-to-20` | 8 | 4 | 4 | find the numbers in order (5); word problem (3); do all the numbers have (1); true or false (1); circle the greatest number (1); count the tiles in each (1) |
| K | `k-order-objects-and-numbers` | 7 | 7 | 1 | count each group (2); order from smallest to greatest (2); reasoning: someone says ... true or false? (1); order the cube trains from (1); circle the greatest number (1); order from greatest to smallest (1); the order is # # (1); draw a cube train between (1) |
| K | `k-partition-into-tens-and-ones` | 7 | 6 | 2 | partition # into tens and (4); how many tens (2); reasoning: someone says ... true or false? (2); find the missing part (1); circle the parts of # (1); draw tens and ones to (1) |
| K | `k-recognise-numbers-as-words` | 8 | 8 | 1 | match the numerals to the (2); find the numeral for each (2); reasoning: someone says ... true or false? (2); draw nine counters (1); draw two counters (1); circle four cubes (1); count the cubes (1); circle the word for # (1); find the numerals in order (1) |
| K | `k-represent-objects` | 8 | 6 | 2 | draw # counter for each (3); count all the dots (3); circle the ten frame that (2); how many counters (1); word problem (1); there are # cookies (1) |
| K | `k-sort-objects` | 8 | 7 | 2 | circle the rule (4); circle each group (2); draw each shape in its (2); circle the one in the (1); circle another way to sort (1); circle true or false (1); count each group (1) |
| K | `k-tens-to-100` | 8 | 7 | 2 | how many tens (2); how many (1); count in tens to # (1); complete the table (1); how many apples (1); circle the multiples of # (1); complete the missing numbers (1); each bag has # sweets (1); word problem (1); ron throws # darts (1) |
| K | `k-the-number-line` | 8 | 7 | 2 | find the missing numbers (3); circle # less than # (1); the arrow points to # (1); circle the number # (1); circle a number greater than (1); how many jumps from # (1); which number is the greatest (1); reasoning: someone says ... true or false? (1); word problem (1) |
| K | `k-the-number-line-to-100` | 8 | 5 | 4 | complete the number line (4); find the number at each (2); complete the number line in (2); reasoning: someone says ... true or false? (2); where does # go (1); match each number to an (1) |
| K | `k-the-number-line-to-20` | 8 | 4 | 5 | complete the number line (6); find the missing numbers (1); ron s number is after (1); word problem (1); find the number at the (1); find the start and the (1); count back from # (1) |
| K | `k-the-number-line-to-50` | 8 | 5 | 4 | complete the number line (4); circle all the numbers that (2); word problem (1); what number is at the (1); find the numbers at the (1); mo s number is # (1); reasoning: someone says ... true or false? (1) |
| K | `k-understand-10` | 8 | 8 | 1 | is the ten frame full (2); count the counters (2); reasoning: someone says ... true or false? (2); draw counters to fill the (2); count the apples (1); circle the ten frame that (1); count the cubes in the (1); circle all the sets that (1) |
| K | `k-understand-11-12-and-13` | 8 | 7 | 2 | complete the sentence (3); how many beads (2); circle the number for twelve (1); reasoning: someone says ... true or false? (1); find the number (1); how many tens (1); circle the number for thirteen (1); draw counters to show # (1); circle all the pictures that (1) |
| K | `k-understand-14-15-and-16` | 8 | 7 | 2 | find the missing number (3); complete the part whole model (2); reasoning: someone says ... true or false? (1); find the number (1); how many tens (1); circle the number for fifteen (1); draw counters to show # (1); circle the one that is (1) |
| K | `k-understand-17-18-and-19` | 8 | 8 | 1 | complete the number sentence (2); circle the number (2); reasoning: someone says ... true or false? (2); count the beads (1); find the number (1); count the empty spaces (1); complete the sentence (1); draw # (1); complete the part whole model (1) |
| K | `k-understand-20` | 8 | 8 | 1 | # tens (1); circle the ten frames that (1); find the missing number (1); circle the number (1); find the number (1); count the beads (1); how many tens (1); draw # more counters (1); reasoning: someone says ... true or false? (1); complete the number sentence (1); circle all the pictures that (1); word problem (1) |
| K | `k-use-a-number-line-to-20` | 8 | 5 | 3 | word problem (5); what number is the arrow (2); find the missing numbers (2); count the crayons (2); is # closer to # (1) |
| G1 | `g1-10s-and-1s-on-the-number-line-to-100` | 8 | 6 | 2 | complete the number line (3); find the numbers the arrows (2); word problem (2); find the number the arrow (2); draw arrows to show sixty (1); draw arrows to show # (1); draw arrows to show eighty (1) |
| G1 | `g1-10s-on-the-number-line-to-100` | 8 | 4 | 3 | complete the number line (3); reasoning: someone says ... true or false? (3); find the number the arrow (3); draw arrows to show # (2); find the numbers the arrows (1) |
| G1 | `g1-compare-numbers` | 8 | 6 | 3 | find < > or = (6); find # and # on (2); circle the words that make (1); find a number to make (1); find the numbers i could (1); reasoning: someone says ... true or false? (1) |
| G1 | `g1-compare-objects` | 8 | 5 | 4 | find < > or = (5); reasoning: someone says ... true or false? (2); draw base # to show (2); rosie and mo collect shells (1); find how many (1); ron and jo have bags (1) |
| G1 | `g1-count-in-2s-5s-and-10s` | 8 | 6 | 3 | count in #s (5); count back in #s (2); color the numbers you say (1); count the counters in #s (1); circle the number that does (1); count in #s from # (1); word problem (1) |
| G1 | `g1-count-in-3s` | 8 | 6 | 2 | count in #s (3); count back in #s (2); word problem (2); count in #s from # (2); tiny colored the numbers you (1); count the counters in #s (1); circle the numbers you say (1) |
| G1 | `g1-count-objects-to-100-by-making-10s` | 8 | 8 | 1 | count the stars (2); count the cubes (2); reasoning: someone says ... true or false? (2); count the straws (1); circle groups of # (1); how many cubes (1); circle true or false (1); word problem (1) |
| G1 | `g1-count-on-to-120` | 8 | 8 | 1 | complete the # chart (2); count on (2); start at # (2); circle (1); count on to # (1); find the number (1); count back (1); count the straws (1); word problem (1) |
| G1 | `g1-estimate-numbers-on-a-number-line` | 8 | 6 | 2 | draw arrows to estimate # (3); estimate the number the arrow (3); word problem (2); which # is it closer (1); the letters show # # (1); kim spills paint on a (1); ron and ben estimate where (1) |
| G1 | `g1-flexibly-partition-numbers-to-100` | 8 | 7 | 2 | complete the part whole model (2); reasoning: someone says ... true or false? (2); partition # in # ways (2); count the tens and ones (1); count (1); circle all the ways to (1); # tens and # ones (1); find the missing number (1) |
| G1 | `g1-numbers-to-20` | 8 | 7 | 2 | count the tens and the (2); reasoning: someone says ... true or false? (2); word problem (2); find the number on the (1); add (1); complete the number track (1); count (1); subtract (1); circle all the ways to (1) |
| G1 | `g1-order-objects-and-numbers` | 8 | 8 | 1 | find from smallest to greatest (3); word problem (1); find as numbers then from (1); count each group (1); find # # and # (1); find in order (1); find from greatest to smallest (1); count each picture (1); reasoning: someone says ... true or false? (1); use two cards to make (1) |
| G1 | `g1-partition-numbers-to-100` | 8 | 8 | 1 | complete the part whole model (2); complete the sentence (1); tiny partitions # into # (1); circle the one that makes (1); count the base # (1); find the missing part (1); complete the sentences (1); find the whole (1); word problem (1); circle the models that show (1); use # cards (1) |
| G1 | `g1-recognise-tens-and-ones` | 8 | 4 | 3 | find the number (5); count the straws (4); word problem (2); draw tens and ones to (1) |
| G1 | `g1-use-a-place-value-chart` | 8 | 7 | 2 | complete the sentences (3); draw base # to show (2); word problem (2); what number is shown (1); there are # tens and (1); which number has # tens (1); circle true or false for (1) |
| G1 | `g1-write-numbers-to-100-in-expanded-form` | 8 | 7 | 2 | complete (3); word problem (2); how many tens (1); find the number (1); find # in expanded form (1); draw # with tens and (1); circle all that are equal (1); explain why # = # (1) |
| G1 | `g1-write-numbers-to-100-in-words` | 8 | 5 | 3 | find # in words (4); count the cubes (2); word problem (2); find the number in numerals (1); reasoning: someone says ... true or false? (1); find the numeral (1); circle all the words spelled (1) |
| G2 | `g2-compare-numbers-to-1000` | 8 | 6 | 3 | find < > or = (5); circle all the numbers greater (1); circle the missing words (1); which number is greater (1); circle all the numbers less (1); which number is the greatest (1); film a lasts # minutes (1); find a digit to make (1) |
| G2 | `g2-count-in-50s` | 8 | 8 | 1 | count in #s (2); how much money (2); count back in #s (2); find the numbers the arrows (2); each pack has # cards (1); complete (1); we count in #s from (1); word problem (1) |
| G2 | `g2-estimate-on-a-number-line-to-1000` | 8 | 7 | 2 | estimate where # # and (3); estimate the numbers the arrows (2); word problem (2); find the missing numbers (1); find halfway between # and (1); circle the closer number (1); tiny put # here (1); whitney put a number here (1) |
| G2 | `g2-find-1-10-or-100-more-or-less` | 8 | 4 | 3 | find # more than # (4); find # less than # (4); complete (3); circle true or false (1) |
| G2 | `g2-flexible-partitioning-of-numbers-to-1000` | 8 | 6 | 3 | complete (4); complete the part whole model (2); word problem (2); circle the # that make (1); circle the value of # (1); circle true or false (1); partition # in # new (1) |
| G2 | `g2-hundreds` | 9 | 7 | 2 | word problem (3); count in #s (2); count the tens (2); which shows # (1); there are # pencils in (1); there are # balloons in (1); what number is shown (1); count back in #s (1); reasoning: someone says ... true or false? (1) |
| G2 | `g2-hundreds-tens-and-ones` | 8 | 5 | 2 | what number is shown (3); word problem (3); draw counters to show # (2); reasoning: someone says ... true or false? (2); complete (2) |
| G2 | `g2-number-line-to-100` | 8 | 5 | 3 | complete the number line (3); draw an arrow to show (2); what numbers are the arrows (2); what are the missing numbers (1); word problem (1); estimate the number the arrow (1); estimate the numbers the arrows (1); estimate where # # and (1) |
| G2 | `g2-number-line-to-1000` | 8 | 7 | 2 | find the missing numbers (3); draw an arrow to # (2); find the number halfway (2); find the number (1); complete (1); # (1); word problem (1); a is # (1) |
| G2 | `g2-order-numbers-to-1000` | 8 | 5 | 4 | order from smallest to greatest (5); order the bags from heaviest (1); reasoning: someone says ... true or false? (1); which list is in ascending (1); order from greatest to smallest (1); order the prices from most (1); circle all the numbers greater (1); the numbers are in ascending (1) |
| G2 | `g2-partition-numbers-to-100` | 8 | 8 | 1 | complete the part whole model (2); find it # ways (1); partition # a different way (1); reasoning: someone says ... true or false? (1); find the missing part (1); find the whole (1); circle the one that is (1); find the missing numbers (1); circle true or false (1); find # ways to partition (1); explain why # = # (1) |
| G2 | `g2-partition-numbers-to-1000` | 8 | 7 | 2 | complete the part whole model (2); word problem (2); complete (2); partition # (2); circle the value of the (1); find the value of the (1); circle true or false (1); find the whole (1) |
| G2 | `g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form` | 9 | 8 | 2 | find # in expanded form (3); find the numeral for # (2); find the numeral for four (1); circle the numeral for six (1); find the numeral (1); find the numeral for two (1); find # in words (1); explain why # = # (1); circle true or false (1); circle the # that are (1) |
| G2 | `g2-represent-numbers-to-100` | 8 | 8 | 1 | exchange # ten for # (2); draw # with lines and (2); circle all the pictures that (1); reasoning: someone says ... true or false? (1); count the tens and ones (1); count the beads (1); find the number (1); which number is # tens (1); # tens make # (1); use the cards # # (1) |
| G2 | `g2-represent-numbers-to-1000` | 8 | 7 | 2 | complete the part whole model (3); count the sweets (2); the number is # (2); circle # crayons (1); what number is shown (1); the pieces are mixed up (1); draw base # to show (1); reasoning: someone says ... true or false? (1) |
| G3 | `g3-number-line-to-1000` | 8 | 6 | 3 | find the numbers the arrows (4); complete the number line (2); draw an arrow to # (1); find the midpoint (1); each interval is # (1); word problem (1); estimate the numbers the arrows (1); the apples weigh # g (1) |
| G3 | `g3-partition-numbers-to-1000` | 8 | 7 | 2 | find the number shown (3); complete the part whole model (2); partition # (2); put the counters in order (1); complete (1); word problem (1); use all # cards (1); find the missing numbers (1) |
| G3 | `g3-represent-numbers-to-1000` | 8 | 5 | 3 | find the number shown (4); count the sweets (2); word problem (2); the pieces are mixed up (1); draw base # to show (1); the counters are mixed up (1); draw counters to show # (1) |
| G3 | `g3-round-to-the-nearest-10` | 8 | 5 | 3 | round # to the nearest (6); circle the numbers that round (2); round each number to the (2); word problem (1); # is the greatest whole (1) |
| G3 | `g3-round-to-the-nearest-10-100-or-1000` | 8 | 4 | 5 | round # to the nearest (9); circle the numbers that round (1); eva rounds # to # (1); a number rounds to # (1) |
| G3 | `g3-round-to-the-nearest-100` | 8 | 4 | 3 | round # to the nearest (6); word problem (3); round each number to the (2); a number has # tens (1) |
| G4 | `g4-10-100-1000-10000-100000-more-or-less` | 8 | 5 | 4 | complete (4); reasoning: someone says ... true or false? (2); the numbers go up by (1); find # more than # (1); which number is # more (1); complete for # (1); add # to each number (1); circle true or false (1) |
| G4 | `g4-compare-and-order-numbers-to-100000` | 8 | 5 | 4 | find < > or = (4); compare (1); order from greatest to smallest (1); reasoning: someone says ... true or false? (1); word problem (1); order from smallest to greatest (1); circle all the numbers greater (1); find a digit to make (1); circle true or false (1) |
| G4 | `g4-compare-and-order-numbers-to-1000000` | 8 | 6 | 3 | find < > or = (5); reasoning: someone says ... true or false? (2); order from greatest to smallest (1); order from smallest to greatest (1); which number is greatest (1); circle true or false (1); find a digit to make (1) |
| G4 | `g4-multiply-and-divide-multiples-of-10-using-basic-facts-e-g-90-x-50-300-30` | 8 | 3 | 4 | find # × # (6); find # ÷ # (4); word problem (1); there are # boxes (1) |
| G4 | `g4-number-line-to-1000000` | 8 | 6 | 3 | find the number at the (3); label the marks (2); estimate the number at the (2); reasoning: someone says ... true or false? (2); circle the midpoint of # (1); draw an arrow at # (1); the line has # intervals (1) |
| G4 | `g4-numbers-to-10000` | 8 | 6 | 2 | word problem (3); complete (3); find # + # (2); reasoning: someone says ... true or false? (1); what number is shown (1); circle all the numbers with (1); explain why # has a (1) |
| G4 | `g4-numbers-to-100000` | 8 | 8 | 1 | complete (2); find the number the arrow (2); find the number with a (1); reasoning: someone says ... true or false? (1); what number is shown (1); word problem (1); circle all the numbers with (1); find the numeral (1); find # + # (1); explain why # and # (1) |
| G4 | `g4-numbers-to-1000000` | 8 | 8 | 1 | word problem (2); reasoning: someone says ... true or false? (1); find the number with an (1); complete (1); what number is shown (1); find # in the chart (1); circle all the numbers with (1); find < or > (1); add # counters to the (1); true or false (1); explain why every # digit (1) |
| G4 | `g4-partition-numbers-to-1000000` | 8 | 6 | 3 | complete (3); find # in expanded form (2); find # in words (2); find the number in standard (2); word problem (2); complete the part whole model (1) |
| G4 | `g4-place-value-10-times-and-one-tenth-of-a-digit-s-value` | 10 | 10 | 1 | find # times # (2); find one tenth of # (2); word problem (2); compare the two #s in (1); find the value of each (1); which number has a # (1); find the number with a (1); find # ÷ # (1); complete the chain (1); compare the # in # (1); compare the # in the (1) |
| G4 | `g4-powers-of-10` | 8 | 8 | 1 | complete (3); find one tenth the size (2); reasoning: someone says ... true or false? (1); find # times the size (1); which number is # times (1); look at the # in (1); circle all the numbers that (1); word problem (1); explain why # × # (1) |
| G4 | `g4-read-and-write-numbers-to-1000000` | 8 | 7 | 2 | find # in expanded form (2); find in standard form (2); find # in words (2); word problem (1); find the number in standard (1); circle seven hundred thousand eleven (1); circle all the ways to (1); # + # + # (1); explain how the comma helps (1) |
| G4 | `g4-round-to-the-nearest-10-100-or-1000` | 8 | 6 | 3 | round # to the nearest (4); circle all the numbers that (2); word problem (2); round # (2); # people come to a (1); a number rounds to # (1) |
| G4 | `g4-round-within-100000` | 7 | 5 | 3 | round # to the nearest (3); use the number line (1); circle true or false # (1); circle all the numbers that (1); complete the table (1); which number rounds to # (1); reasoning: someone says ... true or false? (1); a number rounds to # (1) |
| G4 | `g4-round-within-1000000` | 8 | 7 | 2 | round # to the nearest (3); round # (2); round to the nearest # (2); reasoning: someone says ... true or false? (1); circle the number that rounds (1); circle true or false (1); a number rounds to # (1); eggs come in boxes of (1) |
| G5 | `g5-compare-and-order-any-integers` | 8 | 6 | 3 | find < > or = (3); find a digit to make (2); compare (1); order the mountains from tallest (1); circle true or false (1); order from smallest to greatest (1); circle all the numbers greater (1); word problem (1); eva orders # # # (1) |
| G5 | `g5-number-line-to-10000000` | 8 | 6 | 3 | find the number at the (3); label the marks (2); estimate the number at the (2); reasoning: someone says ... true or false? (1); the line goes from # (1); draw an arrow at # (1); a is # (1); the midpoint of a line (1) |
| G5 | `g5-numbers-to-1000000` | 8 | 8 | 1 | reasoning: someone says ... true or false? (1); add # counters to the (1); find the total (1); circle the value of the (1); find the number shown (1); find the value of the (1); partition # (1); circle all the numbers with (1); find < or > (1); find the missing part (1); true or false (1); explain why # has a (1) |
| G5 | `g5-numbers-to-10000000` | 8 | 8 | 1 | complete (2); find the number with commas (2); find the value of the (1); there are # hundred thousands (1); find the number shown (1); circle the value of the (1); find # in the chart (1); circle all the numbers with (1); partition # (1); explain why # needs # (1) |
| G5 | `g5-powers-of-10` | 8 | 7 | 2 | complete (3); find # ÷ # (1); start with # (1); reasoning: someone says ... true or false? (1); find # × # (1); find one hundredth the size (1); circle the number that is (1); circle all the ways to (1); look at the pattern (1); a school bus drives # (1) |
| G5 | `g5-read-and-write-numbers-to-10000000` | 8 | 6 | 2 | complete (2); find in digits (2); reasoning: someone says ... true or false? (2); find # in words (2); word problem (2); find # in expanded form (1); circle all the numbers that (1) |
| G5 | `g5-round-any-integer` | 8 | 5 | 4 | round # to the nearest (7); circle all the numbers that (1); reasoning: someone says ... true or false? (1); which rounds to # nearest (1); it rounds to # nearest (1); find the greatest whole number (1) |

## Worst examples (Counting and Place Value first, then other strands)

Lessons where every You Do problem is a different type, or only one type repeats once.

| Strand | Grade | Lesson | You Do types / problems | I Do 1 type in ★? | Suggested fix |
|---|---|---|---|---|---|
| Counting and Place Value | K | `k-1-less` | 8 / 8 | yes | ★ = 3 or 4 problems like I Do 1 ("take # cube away"); add a partly worked We Do 1 |
| Counting and Place Value | K | `k-1-more-and-1-less` | 8 / 8 | no | ★ = 3 or 4 problems like I Do 1 ("word problem"); add a partly worked We Do 1 |
| Counting and Place Value | K | `k-20-30-40-and-50` | 8 / 8 | no | ★ = 3 or 4 problems like I Do 1 ("we put the counters in"); add a partly worked We Do 1 |
| Counting and Place Value | K | `k-compare-numbers-to-20` | 8 / 8 | yes | ★ = 3 or 4 problems like I Do 1 ("who made the greater number"); add a partly worked We Do 1 |
| Counting and Place Value | K | `k-estimate-on-a-number-line-to-50` | 8 / 8 | no | ★ = 3 or 4 problems like I Do 1 ("# and # are on"); add a partly worked We Do 1 |
| Counting and Place Value | K | `k-recognise-numbers-as-words` | 8 / 8 | no | ★ = 3 or 4 problems like I Do 1 ("match the numerals to the"); add a partly worked We Do 1 |
| Counting and Place Value | K | `k-understand-10` | 8 / 8 | yes | ★ = 3 or 4 problems like I Do 1 ("is the ten frame full"); add a partly worked We Do 1 |
| Counting and Place Value | K | `k-understand-17-18-and-19` | 8 / 8 | yes | ★ = 3 or 4 problems like I Do 1 ("complete the sentence"); add a partly worked We Do 1 |
| Counting and Place Value | K | `k-understand-20` | 8 / 8 | no | ★ = 3 or 4 problems like I Do 1 ("# and # more"); add a partly worked We Do 1 |
| Counting and Place Value | G1 | `g1-count-objects-to-100-by-making-10s` | 8 / 8 | yes | ★ = 3 or 4 problems like I Do 1 ("count the straws"); add a partly worked We Do 1 |
| Counting and Place Value | G1 | `g1-count-on-to-120` | 8 / 8 | no | ★ = 3 or 4 problems like I Do 1 ("count on from #"); add a partly worked We Do 1 |
| Counting and Place Value | G1 | `g1-order-objects-and-numbers` | 8 / 8 | no | ★ = 3 or 4 problems like I Do 1 ("dora mo and jo have"); add a partly worked We Do 1 |
| Counting and Place Value | G1 | `g1-partition-numbers-to-100` | 8 / 8 | no | ★ = 3 or 4 problems like I Do 1 ("partition #"); add a partly worked We Do 1 |
| Counting and Place Value | G2 | `g2-count-in-50s` | 8 / 8 | no | ★ = 3 or 4 problems like I Do 1 ("each box has # pencils"); add a partly worked We Do 1 |
| Counting and Place Value | G2 | `g2-partition-numbers-to-100` | 8 / 8 | no | ★ = 3 or 4 problems like I Do 1 ("partition # into tens and"); add a partly worked We Do 1 |
| Counting and Place Value | G2 | `g2-represent-numbers-to-100` | 8 / 8 | yes | ★ = 3 or 4 problems like I Do 1 ("count the beads"); add a partly worked We Do 1 |
| Counting and Place Value | G4 | `g4-numbers-to-100000` | 8 / 8 | yes | ★ = 3 or 4 problems like I Do 1 ("what number is shown"); add a partly worked We Do 1 |
| Counting and Place Value | G4 | `g4-numbers-to-1000000` | 8 / 8 | yes | ★ = 3 or 4 problems like I Do 1 ("what number is shown"); add a partly worked We Do 1 |
| Counting and Place Value | G4 | `g4-place-value-10-times-and-one-tenth-of-a-digit-s-value` | 10 / 10 | no | ★ = 3 or 4 problems like I Do 1 ("compare the # in #"); add a partly worked We Do 1 |
| Counting and Place Value | G4 | `g4-powers-of-10` | 8 / 8 | yes | ★ = 3 or 4 problems like I Do 1 ("find # times the size"); add a partly worked We Do 1 |
| Counting and Place Value | G5 | `g5-numbers-to-1000000` | 8 / 8 | yes | ★ = 3 or 4 problems like I Do 1 ("find the number shown"); add a partly worked We Do 1 |
| Counting and Place Value | G5 | `g5-numbers-to-10000000` | 8 / 8 | yes | ★ = 3 or 4 problems like I Do 1 ("find the number shown"); add a partly worked We Do 1 |
| Addition and Subtraction | K | `k-fact-families-the-eight-facts` | 8 / 8 | no | ★ = 3 or 4 problems like I Do 1 ("# red balloons"); add a partly worked We Do 1 |
| Addition and Subtraction | G1 | `g1-add-and-subtract-1s` | 8 / 8 | yes | ★ = 3 or 4 problems like I Do 1 ("add # ones"); add a partly worked We Do 1 |
| Addition and Subtraction | G1 | `g1-bonds-to-10` | 8 / 8 | no | ★ = 3 or 4 problems like I Do 1 ("count the red"); add a partly worked We Do 1 |
| Addition and Subtraction | G2 | `g2-add-1s-across-a-10` | 8 / 8 | yes | ★ = 3 or 4 problems like I Do 1 ("# + #"); add a partly worked We Do 1 |
| Addition and Subtraction | G2 | `g2-apply-number-bonds-within-10` | 8 / 8 | no | ★ = 3 or 4 problems like I Do 1 ("# ones + # ones"); add a partly worked We Do 1 |
| Addition and Subtraction | G2 | `g2-subtract-1s-across-a-10` | 8 / 8 | yes | ★ = 3 or 4 problems like I Do 1 ("# − #"); add a partly worked We Do 1 |
| Addition and Subtraction | G2 | `g2-subtract-a-2-digit-number-from-a-3-digit-number` | 8 / 8 | no | ★ = 3 or 4 problems like I Do 1 ("find # − #"); add a partly worked We Do 1 |
| Addition and Subtraction | G2 | `g2-subtract-two-numbers-across-a-100` | 8 / 8 | no | ★ = 3 or 4 problems like I Do 1 ("find # − #"); add a partly worked We Do 1 |
| Addition and Subtraction | G4 | `g4-round-to-check-answers` | 8 / 8 | yes | ★ = 3 or 4 problems like I Do 1 ("estimate # + #"); add a partly worked We Do 1 |
| Multiplication, Division, Operations | K | `k-count-in-10s` | 8 / 8 | no | ★ = 3 or 4 problems like I Do 1 ("use the bead string"); add a partly worked We Do 1 |
| Multiplication, Division, Operations | G2 | `g2-multiples-of-10` | 8 / 8 | no | ★ = 3 or 4 problems like I Do 1 ("there are # eggs in"); add a partly worked We Do 1 |
| Multiplication, Division, Operations | G2 | `g2-multiples-of-2` | 8 / 8 | yes | ★ = 3 or 4 problems like I Do 1 ("count in #s"); add a partly worked We Do 1 |
| Multiplication, Division, Operations | G2 | `g2-multiply-by-3` | 8 / 8 | no | ★ = 3 or 4 problems like I Do 1 ("find how many altogether"); add a partly worked We Do 1 |
| Multiplication, Division, Operations | G2 | `g2-odd-and-even-numbers` | 8 / 8 | no | ★ = 3 or 4 problems like I Do 1 ("make pairs"); add a partly worked We Do 1 |
| Multiplication, Division, Operations | G3 | `g3-11-times-table-and-division-facts` | 8 / 8 | no | ★ = 3 or 4 problems like I Do 1 ("split each row into #"); add a partly worked We Do 1 |
| Multiplication, Division, Operations | G3 | `g3-6-times-table-and-division-facts` | 8 / 8 | yes | ★ = 3 or 4 problems like I Do 1 ("count in #s"); add a partly worked We Do 1 |
| Measurement | G5 | `g5-convert-customary-units-of-length-inches-feet-yards-miles` | 9 / 9 | no | ★ = 3 or 4 problems like I Do 1 ("complete the table"); add a partly worked We Do 1 |
| Geometry | G5 | `g5-the-first-quadrant` | 9 / 9 | no | ★ = 3 or 4 problems like I Do 1 ("find the coordinates of point"); add a partly worked We Do 1 |

## Full data
`handoff/audits/02-problem-types.csv`: one row per lesson with strand, grade, slug, counts, flags and the type list for I Do, We Do and You Do.

## Recommended order
1. Template: add the `given` (partly worked) frame lines and the ★ block rule to the lesson checker.
2. Counting and Place Value (pilot): add partly worked We Do 1 and 2, regroup You Do into blocks, and decide on its two-idea lessons.
3. Addition and Subtraction, then Multiplication and Division (most "add and subtract" / "multiply and divide" titles).
4. The other strands by grade.
