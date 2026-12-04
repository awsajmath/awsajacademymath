# Drawing audit (report first)

Branch `regen2-objects`, 4 Dec. Problems are listed first; **nothing in `regen.js` is fixed yet** and the new objects are **not yet used by `T.count`** (the coordinator checks the sheet first).

- Checker: `lessons/regen/pictures/drawing_audit.js` (run `node lessons/regen/pictures/drawing_audit.js --seeds 20 --md OUT.md --json OUT.json --sheet OUT.png`; `--selftest` proves it catches a wrong count, a wrong object, an overlap, a cut-off, a low fill and text over text).
- New objects sheet: `handoff/regen-engine/pictures-new-sheet.png`. Contact sheet of every object and every picture type: `handoff/regen-engine/drawing-contact-sheet.png`.
- Run: 16,806 pictures, 20 seeds, rendered in Chrome at 1x and 2x (canvas), Andika loaded from `lessons/_kit/fonts`. 4,861 pictures have a problem; 4,688 of those are the "fill" rule on scattered objects.

## How it checks

For each picture (geometry from `getBBox`, in viewBox units, strokes included):

- **right**: it is the right object or picture: every object is the kind the question names and is the checked drawing from `objects.js` (or `objects_new.js`); blocks up to 999, place value counters above; no `undefined`, `NaN` or `null` text.
- **count**: the count shown matches the answer: objects or counters drawn = `meta.n` = the answer; blocks (100 x flats + 10 x rods + cubes) and place value counters (per column) = the number; both sides of a side-by-side = the two numbers; the chart digits = the number; the arrow's value read from the labels = the answer, and the arrow is on a tick; the hops chart digits and hop count; the number track's shown numbers and blanks = the sequence and the answer.
- **overlap**: no two objects, counters or blocks overlap (box test, as in `regen_test.js`); objects stay inside their ten frame cells; no text over text; no text over a mark (arrow, hop arc, counter), with the arcs sampled along the stroke.
- **cut**: every element, stroke included, lies inside the viewBox (0.75 unit allowance). Text is measured by its ink (cap height above the baseline, a comma or descender below), not its line box.
- **fill**: the drawn content's bounding box covers at least 75% of the viewBox area.
- **render**: the picture draws at 1x and 2x, and its inked box agrees with the geometry within 5%.

Groups: every counting object (26 in `objects.js`, 11 new) in groups of 1 to 20 in a ten frame and scattered (20 layouts each), and 21, 30, 37 and 50 in rows; then every type in `Regen.TYPES` (count, moreless, tensones, partition, compare, order, numberline, round, digitvalue, times10, sequence, numwords) over its grades, every tier and the parameter variants (delta and dir; place; op and power; step; dir), 20 seeds per type and tier. `order`, `round` and `numwords` draw no picture. No types are registered from `lessons/regen/types/` on this branch (the folder is not here yet); the checker loads them when it is.

## Problems found

### 1. New objects (11): problems first

Machine checks (4,664 pictures; groups 1 to 20 and rows to 50): **right 0, count 0, overlap 0, cut 0, render 0**. **Fill 1,381**, all scattered: 1,016 at 1 to 5 objects (the engine never scatters fewer than 6) and 365 at 6 to 20 (bead 52, bear 26, bowl 74, candle 23, crab 42, cup 25, dot 29, pom-pom 24, spoon 23, starfish 24, straw 23). This is the scatter layout's problem (section 3), not the drawings'. The smallest new object at problem size is 23.7 px (cup, in rows of 10); the old ones are the same (23.7 to 24.3 px).

By eye (`pictures-new-sheet.png`, color and grayscale, groups of 5, 10 and 20):

1. **Straw** (and the old pencil and crayon): a thin object, so in a ten frame it is only about 5 px wide and 34 px tall. It still reads as a bendy straw, but it is the smallest thing on the sheet. `drawObj` fits the long side into 0.86 of the cell.
2. **Bowl** (and the old fish and candy): a wide, flat object, so it is only about 17 px tall in a ten frame. It also has the lowest fill when scattered (74 of 365).
3. **Candle**: in gray print the flame is a light gray shape with only a thin orange edge (the lesson's own `_candle`). The candle body is clear.
4. **Beads and straws are counted in a structure in the lessons, not loose.** All 9 bead counting slides use a bead string (beads pushed to the left, the rest white). All 17 straw counting slides use bundles of 10 with a red band, some with loose straws for the ones (the loose straw is plain yellow, like ours). Loose beads or straws in a ten frame are the right object but a different picture. Wiring them needs a bead-string layout and a bundles layout (and the bundle slides are tens, the tensones type, not count).
5. **Pom-poms**: the lessons count them in egg boxes (PK_Build_numbers_beyond_10_10_13), which the engine's ten frame matches. The lessons' own pom-pom (`_pk_b6.pompom`, a jagged edge) read as a badge or a gear at sheet size. So ours keeps its pink ball and softens the edge (14 round bumps and a few yarn curls).
6. **Starfish**: the lessons draw a starfish as the plain yellow star (`_pk_b7.starfish` calls the star motif), which is the same picture as our `star`. Ours has fat round arms, spots and an orange color, so the two are told apart. It does not match the lesson's picture, and that is on purpose.
7. **Dots**: one black dot (the lesson's `pkpic('dot')`), the same as the lessons' dot plates. 54 of the 85 dot slides do not ask how many (they ask to draw, show, match or subitize), and the dot slides draw dots in dice or plate patterns, not a ten frame. "Count the red dots" (PK_Conceptual_subitising_to_10, Check 2) needs two colors, which the engine's one-kind pictures do not do.
8. **Lesson picture problem (not ours):** PK_Represent_1_2_and_3, We Do 4 asks "Baby Bear is 3. How many candles?" (answer 3), but the lesson's picture is a cake with **no candles**. It is on the new sheet beside our candle.
9. **Not drawn:** dogs (1 slide: K_Compare_groups_by_matching, Check 3; the lessons' `dog` was left out for its small face) and children (1 slide: PK_Make_pairs_odd_and_even, Check 1; people). The audit's other "objects not in the picture set" are misreads of its noun pattern, not missing objects: "bean"/"beanbags" (bean bags are already drawn, 2 slides), "can" ("How many can you see?", counters, 2), "red" (red counters or dots, 3), "top" (top row, 1), "single" (single cubes, 1) and "in" ("How many in a full ten frame?", 1). Of the 48 open "object not in the picture set" problems in MATCH_AUDIT (after the range fix): 36 now have a new drawing, 2 already had one (bean bags), 2 are not drawn (dog, children) and 8 are misreads.

How each is drawn (all centered at 0, 0, about 50 wide, #222 outline of 1.8 like the 26, lesson colors):

| Object | Drawn with |
|---|---|
| pom-pom | the soft ball of `defs/_pk_b6.pompom`, with a rounder fluffy edge, pink `#e85d9a` |
| bead | a ball with its hole on a short string, from `_pk_b6.beads` and `_pk_b2.beads`, blue `#2f6fd1` |
| dot | `defs/_pk_a.pkpic('dot')` (lesson code), `#222` |
| straw | a bendy straw in the yellow `#f2c94c` of `_yb12.straws`, with a ribbed bend |
| cup | `defs/_pk_b9b._cup` (lesson code), light blue |
| bowl | `defs/_pk_b2._bowl` (lesson code), light blue |
| spoon | `defs/_pk_b2._spoon` (lesson code), with an outline on the handle (the lesson's handle has none and fades in gray) |
| candle | `defs/_pk_b5._candle` (lesson code), purple, with a wick |
| starfish | drawn here: five round arms with spots, orange `#f28c28` |
| crab | `defs/_pk_b7.crab` (lesson code) |
| bear | drawn here: a counting bear in the lessons' brown `#8a5a2b`, with the face of `_k_addition` `bear` |

Lesson slides that use each (every CPV lesson problem whose text names it; "Count" = it asks how many):

- **Pom-poms** (`pompom`): 10 CPV slides name it, 9 ask to count it.
  - How many (count): PK PK_Make_arrangements_of_10, You Do 4; PK PK_Build_numbers_beyond_10_10_13, I Do 1; PK PK_Build_numbers_beyond_10_10_13, I Do 2; PK PK_Build_numbers_beyond_10_10_13, We Do 1; PK PK_Build_numbers_beyond_10_10_13, We Do 2; PK PK_Build_numbers_beyond_10_10_13, We Do 4; PK PK_Build_numbers_beyond_10_10_13, You Do 1; PK PK_Build_numbers_beyond_10_10_13, You Do 2; PK PK_Build_numbers_beyond_10_10_13, You Do 3.
  - Other uses (draw, show, subitize, match, reason): PK PK_Build_numbers_beyond_10_10_13 (You Do 4).
- **Beads** (`bead`): 14 CPV slides name it, 9 ask to count it.
  - How many (count): PK PK_Find_9_and_10, We Do 5; K K_Understand_11_12_and_13, We Do 3; K K_Understand_11_12_and_13, You Do 8; K K_Understand_11_12_and_13, Exit ticket 1; K K_Understand_14_15_and_16, I Do 2; K K_Understand_17_18_and_19, We Do 3; K K_Understand_20, You Do 5; G2 G2_Represent_numbers_to_100, I Do 1; G2 G2_Represent_numbers_to_100, You Do 2.
  - Other uses (draw, show, subitize, match, reason): PK PK_Represent_9_and_10 (We Do 2, We Do 3, You Do 6); G1 G1_Compare_objects (We Do 4); G2 G2_Represent_numbers_to_100 (Exit ticket 2).
- **Dots** (`dot`): 85 CPV slides name it, 31 ask to count it.
  - How many (count): PK PK_Composition_of_1_2_and_3, Check 2; PK PK_Find_4_and_5, I Do 2; PK PK_Composition_of_4_and_5, Check 2; PK PK_Find_0_to_5, You Do 3; PK PK_Subitise_0_to_5, Check 1; PK PK_Subitise_0_to_5, We Do 3; PK PK_Subitise_0_to_5, You Do 2; PK PK_Subitise_0_to_5, You Do 3; PK PK_Subitise_0_to_5, Exit ticket 1; PK PK_Composition, Check 1; PK PK_Find_6_7_and_8, Exit ticket 1; PK PK_Composition_of_6_7_and_8, Check 2; PK PK_Double_to_8_find_a_double, Check 1; PK PK_Combine_2_groups, Check 2; PK PK_Conceptual_subitising, Check 1; PK PK_Compare_numbers_to_10, I Do 2; PK PK_Represent_9_and_10, I Do 1; PK PK_Represent_9_and_10, We Do 1; PK PK_Conceptual_subitising_to_10, Check 1; PK PK_Conceptual_subitising_to_10, Check 2; PK PK_Conceptual_subitising_to_10, You Do 1; PK PK_Conceptual_subitising_to_10, You Do 3; PK PK_Composition_to_10, Check 1; PK PK_Composition_to_10, Check 2; PK PK_Doubles_to_10_make_a_double, I Do 1; PK PK_Doubles_to_10_make_a_double, I Do 2; K K_Count_objects, Check 2; K K_Represent_objects, We Do 3; K K_Represent_objects, You Do 6; K K_Represent_objects, You Do 9; K K_Understand_10, Check 1.
  - Other uses (draw, show, subitize, match, reason): PK PK_Subitise_1_2_and_3 (I Do 1, I Do 2, We Do 1, We Do 2, We Do 3, We Do 4, We Do 5, You Do 1, You Do 2, You Do 3, You Do 4, You Do 5, You Do 6, Exit ticket 1); PK PK_Represent_1_2_and_3 (Check 1); PK PK_1_less (You Do 6); PK PK_Composition_of_1_2_and_3 (You Do 6); PK PK_Find_4_and_5 (You Do 7); PK PK_Subitise_4_and_5 (Check 1, I Do 1, I Do 2, We Do 1, We Do 2, We Do 3, You Do 1, You Do 2, You Do 3, You Do 5, You Do 6, Exit ticket 1); PK PK_Represent_4_and_5 (You Do 6); PK PK_Find_0_to_5 (I Do 1); PK PK_Subitise_0_to_5 (You Do 5); PK PK_Conceptual_subitising_to_5 (Check 1, You Do 5); PK PK_Represent_6_7_and_8 (I Do 1, I Do 2, We Do 1, We Do 2, We Do 3, We Do 4, We Do 5); PK PK_Double_to_8_make_a_double (I Do 2, We Do 1); PK PK_Compare_numbers_to_10 (You Do 6); PK PK_Conceptual_subitising_to_10 (You Do 5); PK PK_Composition_to_10 (We Do 5, You Do 6); PK PK_Make_arrangements_of_10 (You Do 6); PK PK_Bonds_to_10_3_parts (We Do 5); PK PK_Doubles_to_10_make_a_double (You Do 5); G2 G2_Represent_numbers_to_100 (We Do 4, You Do 4, Exit ticket 1).
- **Straws** (`straw`): 21 CPV slides name it, 17 ask to count it.
  - How many (count): K K_20_30_40_and_50, I Do 2; K K_20_30_40_and_50, You Do 4; K K_Tens_to_100, I Do 1; K K_Tens_to_100, We Do 1; G1 G1_Count_objects_to_100_by_making_10s, I Do 1; G1 G1_Count_objects_to_100_by_making_10s, We Do 1; G1 G1_Count_objects_to_100_by_making_10s, You Do 1; G1 G1_Count_objects_to_100_by_making_10s, You Do 2; G1 G1_Count_objects_to_100_by_making_10s, Exit ticket 1; G1 G1_Recognise_tens_and_ones, We Do 4; G1 G1_Recognise_tens_and_ones, We Do 5; G1 G1_Recognise_tens_and_ones, You Do 4; G1 G1_Recognise_tens_and_ones, You Do 6; G1 G1_Count_on_to_120, Check 3; G1 G1_Count_on_to_120, I Do 3; G1 G1_Count_on_to_120, You Do 6; G1 G1_Count_on_to_120, Exit ticket 2.
  - Other uses (draw, show, subitize, match, reason): K K_Tens_to_100 (You Do 8); G1 G1_Numbers_to_20 (We Do 4); G1 G1_Count_objects_to_100_by_making_10s (We Do 4); G1 G1_Recognise_tens_and_ones (You Do 8).
- **Cups** (`cup`): 3 CPV slides name it, 2 ask to count it.
  - How many (count): PK PK_Represent_1_2_and_3, I Do 2; PK PK_Represent_1_2_and_3, You Do 2.
  - Other uses (draw, show, subitize, match, reason): PK PK_Represent_1_2_and_3 (You Do 5).
- **Bowls** (`bowl`): 2 CPV slides name it, 1 ask to count it.
  - How many (count): PK PK_Represent_1_2_and_3, We Do 2.
  - Other uses (draw, show, subitize, match, reason): PK PK_Introduce_zero (You Do 1).
- **Spoons** (`spoon`): 3 CPV slides name it, 1 ask to count it.
  - How many (count): PK PK_Represent_1_2_and_3, We Do 3.
  - Other uses (draw, show, subitize, match, reason): PK PK_Compare_amounts (You Do 5); PK PK_Represent_1_2_and_3 (You Do 6).
- **Candles** (`candle`): 10 CPV slides name it, 7 ask to count it.
  - How many (count): PK PK_Represent_1_2_and_3, We Do 4; PK PK_Subitise_0_to_5, I Do 1; PK PK_Subitise_0_to_5, I Do 2; PK PK_Subitise_0_to_5, We Do 1; PK PK_Subitise_0_to_5, We Do 2; PK PK_Subitise_0_to_5, You Do 1; G1 G1_Recognise_tens_and_ones, You Do 9.
  - Other uses (draw, show, subitize, match, reason): PK PK_Represent_1_2_and_3 (You Do 4); PK PK_Represent_4_and_5 (We Do 5, You Do 4).
- **Starfish** (`starfish`): 3 CPV slides name it, 3 ask to count it.
  - How many (count): PK PK_Combine_2_groups, We Do 5; PK PK_Verbal_counting_beyond_20, We Do 2; PK PK_Verbal_counting_beyond_20, You Do 3.
- **Crabs** (`crab`): 2 CPV slides name it, 2 ask to count it.
  - How many (count): PK PK_Verbal_counting_beyond_20, I Do 2; PK PK_Verbal_counting_beyond_20, We Do 1.
- **Bears** (`bear`): 8 CPV slides name it, 3 ask to count it.
  - How many (count): PK PK_Represent_1_2_and_3, I Do 1; K K_Count_objects, You Do 2; K K_Count_objects_from_a_larger_group, We Do 5.
  - Other uses (draw, show, subitize, match, reason): PK PK_Match_pictures_and_objects (We Do 3); PK PK_Represent_1_2_and_3 (I Do 2, We Do 4); K K_Compare_groups_by_matching (You Do 1, Exit ticket 1).

### 2. Picture types: problems by kind

1,118 distinct pictures from `Regen.generate` (20 seeds per type and tier). Problem kinds counted once per picture:

| Picture type | Pictures | right | count | overlap | cut | fill | render |
|---|---|---|---|---|---|---|---|
| count: ten frame | 72 | 0 | 0 | 0 | 0 | 0 | 0 |
| count: scattered | 40 | 0 | 0 | 0 | 0 | **7** | 0 |
| count: rows | 40 | 0 | 0 | 0 | 0 | 0 | 0 |
| blocks (moreless) | 54 | 0 | 0 | 0 | 0 | **6** | 0 |
| blocks (tensones) | 67 | 0 | 0 | 0 | 0 | 0 | 0 |
| blocks (partition) | 47 | 0 | 0 | 0 | 0 | 0 | 0 |
| place value counters (moreless) | 20 | 0 | 0 | 0 | 0 | 0 | 0 |
| place value counters (tensones) | 160 | 0 | 0 | 0 | 0 | 0 | 0 |
| side by side, ten frames or blocks (compare) | 74 | 0 | 0 | 0 | 0 | 0 | 0 |
| number line (numberline) | 179 | 0 | 0 | 0 | **54** | 0 | 0 |
| place value chart (digitvalue) | 118 | 0 | 0 | 0 | 0 | 0 | 0 |
| hops chart (times10) | 147 | **6** | 0 | 0 | **6** | 0 | 0 |
| number track (sequence) | 100 | 0 | 0 | **8** | **100** | 0 | 0 |

Plus 1 generate error: `times10`, G4, tier 4, ÷ 1,000, seed 16: "Could not make a safe times10 problem".

The problems, worst first:

1. **Hops chart: a column headed "undefined" (6 pictures, G5).** When the number reaches 10,000,000 (8 digits), `hopsChart` makes a column for place 7, and `PLACE_SHORT` stops at M (place 6). So the header reads "undefined", and that column is also cut off at the left (x from -3). Examples: "Find 10,000 × 1,000.", "Find 10,000,000 ÷ 1,000.", "Find 100,000 × 100." (`times10` tiers 5 to 7 at G5).
2. **Number line: the end label is cut off (54 pictures).** The last label is centered on the last tick, 56 px from the right edge. A label wider than 112 px runs past the edge: "100,000" (16), "10,000,000" (12), "1,000,000" (10), and mid or end millions "2,000,000" to "8,000,000" (16, on the `m100k` lines that start at a million). Tiers `n100km`, `n100k`, `n1M`, `m100k`, `n10M`, `q10M`.
3. **Number track: numbers wider than their cells (8 pictures, 17 pairs of numbers touching).** 6-digit numbers in G5 tracks ("320,352" next to "320,354") are wider than the 74 px cell at font size 24, so they run into the next cell's number.
4. **Number track: the first cell's left edge is cut (all 100).** The first cell starts at x 0 with a 2.5 stroke, so half the left line (1.25 px) is outside the picture. It shows as a thinner left edge.
5. **Blocks with only ones: mostly empty (6 pictures, `moreless` 1 more at G1 and G2).** The blocks picture is always 10 cubes tall (112 high), so "Find 1 more than 4." draws 4 small cubes at the bottom of a tall empty box: 10% fill (23% for 8 cubes).
6. **Scattered objects leave empty space (7 problem pictures; 4,688 in the object runs).** `scatter` lays out a grid with 3 spare cells (`rows = ceil((n + 3) / cols)`), so when a whole edge row or column is empty the objects cover less of the picture. At the engine's own sizes (6 to 20 scattered): 1,263 of 11,100 object pictures are under 75%, the lowest 43%. At 1 to 5 objects, which the engine never scatters, most are under 75%.

Nothing wrong in: ten frames, rows, the place value chart, place value counters, the side-by-side compare pictures, and every count check (every picture shows the number in its answer). No object overlaps another, and none crosses a ten frame line.

### 3. The 26 existing objects

11,024 pictures (each object in groups of 1 to 20, ten frame and scattered, and rows to 50): **right 0, count 0, overlap 0, cut 0, render 0; fill 3,307**, all scattered (2,409 at 1 to 5, 898 at 6 to 20: the scatter problem above). Every object is the checked drawing, one kind per picture, named by the question. The smallest at problem size is 23.8 px (date, in rows of 10). Thin objects (pencil, crayon) are about 5 px wide in a ten frame and wide ones (fish, candy) about 16 px tall, as for straw and bowl above.

### 4. Clocks

The CPV engine (`lessons/regen/regen.js`) draws **no clocks**: no type, picture helper or object in it makes a clock face, so there is nothing to check here. For any engine that draws clocks, Tim's rules (checked by this audit when one exists):
- The clock is at least 3.5 cm across on paper.
- It covers at least 60% of the picture area.
- The hands never hide a number.
- The hour hand is thick and shorter than the minute hand.

### 5. Not yet done (on purpose)

- No fixes in `regen.js` (other agents are editing it). The fixes the list points to: a `PLACE_SHORT` entry for place 7 (or a cap) in `hopsChart`; room for the end labels in `numberLine` (or smaller labels for 7-character numbers); wider track cells (or a smaller font) for 6-digit numbers, and a 1.25 px inset for the first cell; a blocks picture only as tall as its tallest part; a scatter grid trimmed to the rows and columns it uses.
- The new objects are data only (`lessons/regen/pictures/objects_new.js`, `window.RegenObjectsNew`). `LESSON_OBJECTS` and `objects.js` are unchanged, so `T.count`, `regen_test.js` and the match audit are unchanged. To wire them in after the sheet is checked: move the kinds into `objects.js` (the `KEEP` list in `build_pictures.js` and `dump_kinds.py`) and choose per lesson object (beads and straws need their own layouts first).

## After the fix

Branch `regen2-drawfix` (on `regen-engine-2`), 4 Dec. Everything above is the report as it was first written; this section is what changed. The new objects are still **not** wired into `T.count`, and no problem's numbers or answers are chosen differently, except the one times10 tier in item 5.

**Audit counts.** Before (this branch, with the `lessons/regen/types/` families now loaded by the checker): 20,187 pictures, **7,633 with problems, 1 generate error**. After: 16,487 pictures, **0 with problems, 0 generate errors** (`node lessons/regen/pictures/drawing_audit.js --seeds 20`; `--selftest` still catches all 8 known-bad cases). `node lessons/regen/regen_test.js 60`: 96,225 problems, 1,747,608 checks passed, **0 failed**.

What changed, per problem:

1. **Number line: end labels cut off (54, plus 51 in `tiny_numberline`).** `numberLine` in `regen.js` now leaves room at each end for half the widest end label (Andika bold, about 0.62 em a digit and 0.32 em a comma, plus 6). The room is never under 56 (the old margin, so short lines are unchanged). If the room would pass 86, the labels shrink 1 size at a time; only 10,000,000 goes from 30 to 28. The estimate family's own line (`types/estimate.js`) already had end room; its 1 cut picture was the red dot's number ("500,000" over a dot near 0 on a 0 to 10,000,000 line). The line's ends now move in just enough for that number to stay inside, still centered on its dot.
2. **Number track: first cell clipped, 6-digit numbers too wide (100, plus 86 in `tiny_count`).** `track()` draws everything 1.5 in from the left (the first outline is whole) and each cell is as wide as its widest number needs at font size 24 (never under 74). For example, "320,352" gets 111 instead of 74, so the numbers never touch. The font size is unchanged.
3. **Hops chart: "undefined" column (6).** `hopsChart` names place 7 "TM" (ten millions) in a brown header. This label and color are used only in this chart. `PLACE_SHORT` and `PV_COLOR` are unchanged, so the place value counters, the chart and the test readers are not affected. 10,000 × 1,000 now reads TM, M, HTh, TTh, ... with 3 hops.
4. **Fill below 75%.**
   - **Scattered objects:** `scatter` keeps its grid, its 3 spare cells and its seeded jitter (the same random draws, so the same arrangement). The picture is then trimmed to the objects' own boxes plus a 3 px margin for the outlines, so empty edge rows and columns go. The objects are placed directly at their trimmed positions (no wrapping transform, so `regen_test.js`'s object reader is unchanged). Objects stay 40 units (smallest 31.7 px at 1x), with no overlap and nothing cut off. The lowest scattered fill at 6 to 20 objects is now 86%.
   - **1 to 5 scattered objects (skipped, explained):** the audit no longer checks these. The engine never scatters fewer than 6: `T.count` scatters only at 6 to 10 and 11 to 20, and 1 to 5 are always in a ten frame. Trimmed to its objects, such a picture is tiny (one apple is 36 x 41), so the 3 px outline margin alone takes it under 75% fill (66% for 1 apple). Its antialiased edges also move the inked area by more than 5% (the render rule). It is the only case the audit skips.
   - **Ones-only blocks** (`moreless`, `match_blocks`, `story_moreless`, `tiny_moreless`): with no flat or rod to set the height, the cubes are drawn at 22 (twice the size) in rows of 5, and the picture is only as tall as its rows. For example, 4 cubes is one row 25 high, not a 112-high box. The audit then found 2 more: a blocks picture with rods and no ones kept the spacing after its last rod (1 rod: 50% fill). `blocks` now ends the picture at its last block. Blocks pictures with a size given (the compare pictures, `c: 9`) keep the old cube size.
   - **Family pictures:** the estimate line sits as high as what is above it allows. With arrows (and letters) it is as before; with only the dot's number it is at 50; with nothing above it (`est_half`), it is at 20. The `tiny_compare` pair is 64 high, not 70: the circle's outline (to 61.3) and a comma (to 58.8) are the lowest ink.
5. **Generate error (times10 G4 tier 4 ÷ 1,000).** At G4 the only "big" number for ÷ 1,000 is 1,000,000, and 1,000,000 ÷ 1,000 = 1,000 puts its answer in the question, so every seed was refused. That tier is left out of the list only in this case (÷, the only number is 1 followed by 2p zeros). G4 ÷ 1,000 has 6 tiers, not 7. Every times10 grade, op and power now generates at every tier for 40 seeds.

**Checker changes (`drawing_audit.js`).** These rules are new or more exact; none is weaker:
- Count rules for the family pictures, which it had not met before (the families were not on the first branch):
  - The rounding line (`round`, `story_round`): 2 candidates, halfway at the middle with its number, the number in its box, its dot and arrow at its place, and the answer is a candidate.
  - The estimate line (`est_*`): the end labels are the ones named, each under its end mark; the halfway mark is at halfway; the arrows are between the ends; the dot's number is at the dot; the `?` is at halfway and the answer is halfway.
  - The word card (`match_numeral`, `match_parts`): the card says what the question names, and the right choice is the number.
  - The two numbers to compare (`tiny_compare`): the 2 numbers, and the circle for the sign.
  - `tiny_count`'s track, which leaves the missed number out (no `?` cell).
- The render rule draws the SVG as an image, and an image cannot use the page's fonts. The checker now puts the Andika @font-face inside each SVG it renders, as on a card, where the picture is inline and uses Andika. Without it, labels that reach the picture's edge were measured in a fallback font: 85% inked against 90% from the geometry.
- Estimate lines are reported as one picture kind ("estimate number line"), not one per range.

**Screenshots re-taken** (1366 x 768, deviceScaleFactor 2, file://, same option and key view as before; only where the demo's picture changed): `types-count`, `types-moreless`, `types-partition`, `types-est_closer-key`, `types-est_half-key`, `types-match_blocks-key`, `types-story_compare-key`, `types-story_moreless-key`, `types-story_tensones-key`, `types-tiny_compare-key`, `types-tiny_count-key`, `types-tiny_moreless-key`, `types-tiny_partition-key`, `types-tiny_tensones-key`. `drawing-contact-sheet.png` is regenerated. The other screenshots draw the same pictures as before (checked by comparing the demo's SVG before and after for every type, options 0 to 5, key on and off).

## Rebuild

```
node lessons/regen/pictures/build_new_objects.js       # objects_new.js and pictures-new-sheet.png
node lessons/regen/pictures/drawing_audit.js --selftest
node lessons/regen/pictures/drawing_audit.js --seeds 20 --md OUT.md --json OUT.json --sheet handoff/regen-engine/drawing-contact-sheet.png
```

`dump_new.py` and `lesson_uses.py` read `lessons/_kit` and never write to it.

## Appendix: the checker's tables (20 seeds)

| Group | Picture | Pictures | With problems | right | count | overlap | cut | fill | render | Smallest object (px at 1x) | Lowest fill |
|---|---|---|---|---|---|---|---|---|---|---|---|
| objects | ten frame (objects) | 520 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 31.7 | 97% |
| objects | scatter (objects) | 10400 | 3307 | 0 | 0 | 0 | 0 | 3307 | 0 | 31.7 | 3% |
| objects | rows (objects) | 104 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 23.8 | 76% |
| new objects | ten frame (objects) | 220 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 31.6 | 97% |
| new objects | scatter (objects) | 4400 | 1381 | 0 | 0 | 0 | 0 | 1381 | 0 | 31.6 | 4% |
| new objects | rows (objects) | 44 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 23.7 | 79% |
| types | count / ten frame (objects) | 72 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 31.7 | 97% |
| types | count / scatter (objects) | 40 | 7 | 0 | 0 | 0 | 0 | 7 | 0 | 31.7 | 59% |
| types | count / rows (objects) | 40 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 23.8 | 78% |
| types | moreless / blocks | 54 | 6 | 0 | 0 | 0 | 0 | 6 | 0 | 12.5 | 10% |
| types | moreless / place value counters | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.3 | 100% |
| types | tensones / blocks | 67 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12.5 | 91% |
| types | tensones / place value counters | 160 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.3 | 100% |
| types | partition / blocks | 47 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12.5 | 91% |
| types | compare / side by side | 74 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10.5 | 93% |
| types | numberline / number line | 179 | 54 | 0 | 0 | 0 | 54 | 0 | 0 |  | 77% |
| types | digitvalue / place value chart | 118 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  | 99% |
| types | times10 / hops chart | 147 | 6 | 6 | 0 | 0 | 6 | 0 | 0 |  | 85% |
| types | sequence / track | 100 | 100 | 0 | 0 | 8 | 100 | 0 | 0 |  | 93% |

### Per object

| Object | New | Pictures | right | count | overlap | cut | fill | render | Smallest (px at 1x) | First example of each problem |
|---|---|---|---|---|---|---|---|---|---|---|
| bead | yes | 424 | 0 | 0 | 0 | 0 | 152 | 0 | 24.3 | fill: scatter (objects), 1: content fills 5% of the picture (34 x 23 of 280 x 56) |
| bear | yes | 424 | 0 | 0 | 0 | 0 | 116 | 0 | 24.3 | fill: scatter (objects), 1: content fills 6% of the picture (28 x 34 of 280 x 56) |
| bowl | yes | 424 | 0 | 0 | 0 | 0 | 174 | 0 | 24.3 | fill: scatter (objects), 1: content fills 4% of the picture (34 x 20 of 280 x 56) |
| candle | yes | 424 | 0 | 0 | 0 | 0 | 113 | 0 | 28.8 | fill: scatter (objects), 1: content fills 4% of the picture (15 x 41 of 280 x 56) |
| crab | yes | 424 | 0 | 0 | 0 | 0 | 137 | 0 | 24.3 | fill: scatter (objects), 1: content fills 6% of the picture (34 x 27 of 280 x 56) |
| cup | yes | 424 | 0 | 0 | 0 | 0 | 115 | 0 | 23.7 | fill: scatter (objects), 1: content fills 7% of the picture (34 x 32 of 280 x 56) |
| dot | yes | 424 | 0 | 0 | 0 | 0 | 120 | 0 | 23.8 | fill: scatter (objects), 1: content fills 6% of the picture (32 x 32 of 280 x 56) |
| pompom | yes | 424 | 0 | 0 | 0 | 0 | 114 | 0 | 24.2 | fill: scatter (objects), 1: content fills 7% of the picture (33 x 34 of 280 x 56) |
| spoon | yes | 424 | 0 | 0 | 0 | 0 | 113 | 0 | 24.2 | fill: scatter (objects), 1: content fills 8% of the picture (36 x 33 of 280 x 56) |
| starfish | yes | 424 | 0 | 0 | 0 | 0 | 114 | 0 | 24.2 | fill: scatter (objects), 1: content fills 7% of the picture (34 x 32 of 280 x 56) |
| straw | yes | 424 | 0 | 0 | 0 | 0 | 113 | 0 | 28.4 | fill: scatter (objects), 1: content fills 4% of the picture (14 x 41 of 280 x 56) |
| apple |  | 424 | 0 | 0 | 0 | 0 | 114 | 0 | 24.2 | fill: scatter (objects), 1: content fills 6% of the picture (29 x 34 of 280 x 56) |
| ball |  | 424 | 0 | 0 | 0 | 0 | 114 | 0 | 24 | fill: scatter (objects), 1: content fills 7% of the picture (33 x 33 of 280 x 56) |
| balloon |  | 424 | 0 | 0 | 0 | 0 | 125 | 0 | 24.3 | fill: scatter (objects), 1: content fills 5% of the picture (21 x 33 of 280 x 56) |
| banana |  | 424 | 0 | 0 | 0 | 0 | 113 | 0 | 24 | fill: scatter (objects), 1: content fills 8% of the picture (35 x 35 of 280 x 56) |
| beanbag |  | 424 | 0 | 0 | 0 | 0 | 131 | 0 | 23.9 | fill: scatter (objects), 1: content fills 6% of the picture (33 x 27 of 280 x 56) |
| bird |  | 424 | 0 | 0 | 0 | 0 | 151 | 0 | 24.3 | fill: scatter (objects), 1: content fills 5% of the picture (33 x 24 of 280 x 56) |
| camel |  | 424 | 0 | 0 | 0 | 0 | 113 | 0 | 24 | fill: scatter (objects), 1: content fills 7% of the picture (35 x 33 of 280 x 56) |
| car |  | 424 | 0 | 0 | 0 | 0 | 152 | 0 | 24.3 | fill: scatter (objects), 1: content fills 5% of the picture (34 x 24 of 280 x 56) |
| chick |  | 424 | 0 | 0 | 0 | 0 | 114 | 0 | 24.2 | fill: scatter (objects), 1: content fills 6% of the picture (30 x 34 of 280 x 56) |
| cookie |  | 424 | 0 | 0 | 0 | 0 | 113 | 0 | 24.1 | fill: scatter (objects), 1: content fills 7% of the picture (33 x 33 of 280 x 56) |
| counter |  | 424 | 0 | 0 | 0 | 0 | 114 | 0 | 24 | fill: scatter (objects), 1: content fills 7% of the picture (33 x 33 of 280 x 56) |
| cow |  | 424 | 0 | 0 | 0 | 0 | 114 | 0 | 24 | fill: scatter (objects), 1: content fills 7% of the picture (35 x 33 of 280 x 56) |
| crayon |  | 424 | 0 | 0 | 0 | 0 | 115 | 0 | 27.9 | fill: scatter (objects), 1: content fills 3% of the picture (11 x 41 of 280 x 56) |
| cube |  | 424 | 0 | 0 | 0 | 0 | 114 | 0 | 24 | fill: scatter (objects), 1: content fills 7% of the picture (33 x 33 of 280 x 56) |
| date |  | 424 | 0 | 0 | 0 | 0 | 120 | 0 | 23.8 | fill: scatter (objects), 1: content fills 5% of the picture (23 x 35 of 280 x 56) |
| duck |  | 424 | 0 | 0 | 0 | 0 | 150 | 0 | 24.3 | fill: scatter (objects), 1: content fills 5% of the picture (33 x 24 of 280 x 56) |
| fish |  | 424 | 0 | 0 | 0 | 0 | 183 | 0 | 24.2 | fill: scatter (objects), 1: content fills 4% of the picture (34 x 19 of 280 x 56) |
| flower |  | 424 | 0 | 0 | 0 | 0 | 114 | 0 | 24.1 | fill: scatter (objects), 1: content fills 7% of the picture (33 x 33 of 280 x 56) |
| frog |  | 424 | 0 | 0 | 0 | 0 | 122 | 0 | 24.1 | fill: scatter (objects), 1: content fills 6% of the picture (33 x 29 of 280 x 56) |
| orange |  | 424 | 0 | 0 | 0 | 0 | 114 | 0 | 24.2 | fill: scatter (objects), 1: content fills 6% of the picture (29 x 34 of 280 x 56) |
| pencil |  | 424 | 0 | 0 | 0 | 0 | 116 | 0 | 28.3 | fill: scatter (objects), 1: content fills 3% of the picture (10 x 41 of 280 x 56) |
| sheep |  | 424 | 0 | 0 | 0 | 0 | 123 | 0 | 24 | fill: scatter (objects), 1: content fills 6% of the picture (35 x 28 of 280 x 56) |
| shell |  | 424 | 0 | 0 | 0 | 0 | 127 | 0 | 24.2 | fill: scatter (objects), 1: content fills 6% of the picture (34 x 28 of 280 x 56) |
| star |  | 424 | 0 | 0 | 0 | 0 | 114 | 0 | 24.2 | fill: scatter (objects), 1: content fills 7% of the picture (34 x 32 of 280 x 56) |
| strawberry |  | 424 | 0 | 0 | 0 | 0 | 122 | 0 | 24.3 | fill: scatter (objects), 1: content fills 5% of the picture (24 x 33 of 280 x 56) |
| sweet |  | 424 | 0 | 0 | 0 | 0 | 205 | 0 | 24.3 | fill: scatter (objects), 1: content fills 3% of the picture (34 x 16 of 280 x 56) |

### Problem types: first examples of each problem

- **count / scatter (objects) / fill** (7):
  - PK tier 3 seed 3: "How many ducks?" (answer 6): content fills 71% of the picture (265 x 84 of 280 x 112)
  - G1 tier 3 seed 5: "How many balloons?" (answer 6): content fills 75% of the picture (246 x 95 of 280 x 112)
  - PK tier 3 seed 6: "How many ducks?" (answer 7): content fills 72% of the picture (253 x 89 of 280 x 112)
- **moreless / blocks / fill** (6):
  - G1 tier 0 seed 1 {"delta":1,"dir":"more"}: "Find 1 more than 4." (answer 5): content fills 10% of the picture (55 x 13 of 58 x 112)
  - G2 tier 0 seed 2 {"delta":1,"dir":"more"}: "Find 1 more than 3." (answer 4): content fills 10% of the picture (41 x 13 of 44 x 112)
  - G1 tier 1 seed 1 {"delta":1,"dir":"more"}: "Find 1 more than 8." (answer 9): content fills 23% of the picture (69 x 27 of 72 x 112)
- **numberline / number line / cut** (54):
  - K tier 12 seed 1: "What number is the arrow pointing to?" (answer 10,000): 1 element(s) outside the viewBox (620 x 128), e.g. text "100,000" at x 504.6 to 623.4, y 95.8 to 124.0
  - G1 tier 12 seed 2: "What number is the arrow pointing to?" (answer 30,000): 1 element(s) outside the viewBox (620 x 128), e.g. text "100,000" at x 504.6 to 623.4, y 95.8 to 124.0
  - G2 tier 12 seed 3: "What number is the arrow pointing to?" (answer 40,000): 1 element(s) outside the viewBox (620 x 128), e.g. text "100,000" at x 504.6 to 623.4, y 95.8 to 124.0
- **sequence / track / cut** (100):
  - K tier 0 seed 1 {"step":1}: "Count on in 1s. Write the missing number." (answer 5): 1 element(s) outside the viewBox (492 x 66), e.g. rect at x -1.3 to 75.3, y 0.8 to 63.3
  - G1 tier 0 seed 2 {"step":1}: "Count on in 1s. Write the missing numbers." (answer 4, 5): 1 element(s) outside the viewBox (492 x 66), e.g. rect at x -1.3 to 75.3, y 0.8 to 63.3
  - G2 tier 0 seed 3 {"step":1}: "Count on in 1s. Write the missing numbers." (answer 5, 6): 1 element(s) outside the viewBox (492 x 66), e.g. rect at x -1.3 to 75.3, y 0.8 to 63.3
- **sequence / track / overlap** (17):
  - G5 tier 1 seed 13 {"step":2}: "Count on in 2s. Write the missing numbers." (answer 320,358, 320,360): text "320,352" over text "320,354"
  - G5 tier 1 seed 13 {"step":2}: "Count on in 2s. Write the missing numbers." (answer 320,358, 320,360): text "320,354" over text "320,356"
  - G5 tier 2 seed 13 {"step":2}: "Count back in 2s. Write the missing numbers." (answer 267,578, 267,576): text "267,582" over text "267,580"
- **times10 / hops chart / cut** (6):
  - G5 tier 5 seed 8 {"op":"×","power":3}: "Find 10,000 × 1,000." (answer 10,000,000): 1 element(s) outside the viewBox (514 x 144), e.g. text "undefined" at x -3.2 to 69.2, y 73.9 to 85.3
  - G5 tier 5 seed 17 {"op":"÷","power":3}: "Find 10,000,000 ÷ 1,000." (answer 10,000): 1 element(s) outside the viewBox (514 x 144), e.g. text "undefined" at x -3.2 to 69.2, y 73.9 to 85.3
  - G5 tier 6 seed 5 {"op":"×","power":2}: "Find 100,000 × 100." (answer 10,000,000): 1 element(s) outside the viewBox (514 x 144), e.g. text "undefined" at x -3.2 to 69.2, y 73.9 to 85.3
- **times10 / hops chart / right** (6):
  - G5 tier 5 seed 8 {"op":"×","power":3}: "Find 10,000 × 1,000." (answer 10,000,000): text "undefined" in the picture
  - G5 tier 5 seed 17 {"op":"÷","power":3}: "Find 10,000,000 ÷ 1,000." (answer 10,000): text "undefined" in the picture
  - G5 tier 6 seed 5 {"op":"×","power":2}: "Find 100,000 × 100." (answer 10,000,000): text "undefined" in the picture

### Generate errors

- times10 G4 tier 4 seed 16 {"op":"÷","power":3}: Could not make a safe times10 problem
