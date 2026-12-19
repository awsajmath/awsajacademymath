# area-rectangles: the problems (L6 type 24)

156 problems after the Fable design check fixes (built 18 Dec by the L6 builder from 48ed084002 as 136; fixed 18 Dec from 54817816a6): G3 81, G4 44, G5 31. Modes: line 72, quick 40, full 28, pill 16.
Kinds: quick 40, rect 36 (+ rect-perimeter 9), split 20, compare 16, count 12, pick 9, cut 4, more 3, miss-perimeter 3, halves 2, miss 1, list 1.
CATALOG.md counted 295 area problems; the rest are declined (below) or wait on the times-table-array HOLD.

The template is the last in the list, so it only sees problems no other type takes. Grades 3 to 5 only.

## Rules
- Make it (always, full and line): square tiles. Rectangle: "Make 4 rows of 6 square tiles. Each tile is 1 square cm." (cm, inches, units: "is"; m, feet, mm: "stands for"), "Count the tiles, one row at a time." Shape on a grid: "Cover the shape with square tiles. No gaps, no overlaps." Split: "Make A with square tiles: 2 rows of 6. Make B: 3 rows of 3.", "Push A and B together". Cut-out: make the whole rectangle, take away the tiles in the cut-out. Missing side: count out the area in tiles, lay them in rows of the known side, count the rows. Half squares: cut a tile in half, put 2 halves together. Area + perimeter: add "Lay a string along the edge".
- See it: the shape drawn big on its grid or with labeled sides (read from the card's picture: grid cells, outlines, labels, red split lines, 2 fill colors, half-square triangles, key square; or built from the words "6 cm by 4 cm", "9 feet long and 8 feet wide", "rows of").
- Rows of squares: G3 with no × on the card counts in the row size and writes the running total at the end of each row ("Count in 5s ... 5, 10, ☐"); where the card writes × (and G4-G5, and side lengths) the times fact in the card's own order with number line skip count ("4 rows of 6 squares: 6 × 4 = ☐ square cm. Count in 6s on the number line, one jump for each row.").
- Irregular shapes on a grid: count the squares in each row, then add the rows.
- Rectilinear: split into 2 rectangles as the card splits them (red line, 2 colors, or the card's teaching point; "Draw a line to split it into 2 rectangles, A and B."), a found side ("Find the missing side: 9 − 5 = ☐ cm."), one fact per part, "Add the 2 areas". Whole minus cut-out where the card subtracts (picture or words: "A 3 m by 4 m corner is cut out", "A pond in it is 4 m by 3 m").
- Compare (2 to 4 named shapes, no labels): each shape counted (rows of, or count each row) with the others grayed, then "Compare the 2 areas. Write <, > or =." / "Circle the shape with the greater area." / "Order the areas. Start with the smallest." / "greatest".
- Shade more: count the shaded squares, then "11 − ☐ = ☐. Shade that many more squares, side to side."
- Lists a) to d) with a target area: one fact per rectangle, then "Which ones are 24 square cm? Circle them."
- Missing side from the area: "8 × ☐ = 48. Count up in 8s to 48. Count the jumps: ☐ cm." (then the perimeter where the card asks it).
- Rectangle area + perimeter (labeled rectangle or words, only "area and the perimeter" / "find the perimeter" cards): the rectangle steps, then the perimeter template's "Start at the dot. Tick each side as you add it".
- Units exactly as the card (square cm, cm², square units, squares, tiles, square feet); no unit where the card has none.
- Quick (Warm-up, Check): See it only, one step (rect or rows-of facts, count).
- No step gives the answer; no step starts with So; US spelling; no em dashes.

## Left out (declined) and why
- times-table-array HOLD: cards whose working is a bare times fact ("5 × 4 = cm²", "7 × 2 = cm²", "Use the split to find 6 × 9. A + B =") stay held. When the HOLD lifts these should come here, not to times-table-array: g3-distributive-and-additive-area ido-1, wedo-0, youdo-4; g5-shapes-same-area ido-0, youdo-2 (and the Area-tag warm-ups held now, e.g. g5-problem-solving-across-strands ido-1 garden area and perimeter). Check the held list again then.
- Lessons: area model multiplication and division, square and cube numbers, volume, coordinates, equations, formulae (A = lw), scaling, powers of 10, fractions (incl. fractional side lengths, multiply fractions); triangles and parallelograms (all 4 G5 triangle/parallelogram lessons apart from plain rectangle warm-ups); estimate area.
- Partition into equal areas (g3-partition-shapes-into-equal-areas): fractions and equal parts, not area.
- Reasoning and drawing: says, true or false, explain, Tiny, mistakes, "draw a shape with an area of", "make a shape", 2 different shapes with the same area, factor pairs / ways, "Split it another way. Is the area the same?", difference questions (High Street / Main Road playing fields), seed packets, tile strips.
- Rectilinear area and perimeter together (g5-area-and-perimeter ido-1, wedo-1, youdo-3, exit-1) and two-part Square A / Rectangle B (g4-area-of-rectangles youdo-6).
- Pictures the reader cannot read: one warm-up whose cell holds other elements (g4-equivalent-fractions-and-decimals-hundredths warm-3).

## Doubtful (kept)
- Area-tag warm-ups in other lessons (about 25): plain rectangle facts, claimed as quick facts.
- g4-extend-growing-shape-patterns pre-0 "How many squares?": a pattern lesson; the step only counts the rows.
- g3-make-shapes ido-1: ruled 18 Dec: last step "Look at the 2 areas. Are they the same?".
- Words "4 m wide and 5 m long" read as 4 rows of 5 (G3 cards write 4 × 5).
- g4-area-of-compound-shapes youdo-4 (find the missing length): fixed 18 Dec (fault 1).

## Design check fixes (18 Dec, from /tmp/review-area/REPORT.md)
Faults:
1. g4-area-of-compound-shapes youdo-4 (and the new wedo-2), a missing length: Make it lays the 2 sides in tiles first ("Lay 9 tiles along the bottom side. Lay 5 tiles along the top side. How many more are on the bottom?", picture: the 2 rows only), then "Now cover the shape: A, then B. ... Add."; See it draws the shape with no squares inside until the missing length is found.
2. g4-area-of-compound-shapes youdo-1: split kind (A 5 rows of 2: 2 × 5; B 2 rows of 3: 3 × 2). When 2 straight cuts both fit the card's sizes, the one the card writes in one order (width × height for both parts) wins.
3. One row only: the number at the end of the row is a "?" box (count, halves, compare, shade more), so g3-compare-areas exit-1, g3-what-is-area youdo-2, g3-make-shapes exit-0, g3-count-squares ido-2 no longer show the count.
4. The times fact follows the card's own order, also from its Make it and See it lines (g4-area-of-rectangles wedo-0: 2 × 7).
5. Perimeter picture units as the card writes them (feet, not ft, unless the card writes ft).
6. Cut-out from the words (g4-area-of-compound-shapes exit-1, youdo-6): the cut-out's 2 sides labeled, on the shape's side of them.
7. 3 or 4 shapes are drawn 2 to a row, all at one size (g3-compare-areas youdo-4: row labels 20 px and more).
8. Compare and pick: a rectangle counted in rows shows running totals ending in "?" (3, ?), in the shape's blue; more room between shapes.
9. Rectangle + perimeter: the perimeter picture keeps the given labels on the card's sides (black), the others blue.
Rulings: g3-make-shapes ido-1 ends "Look at the 2 areas. Are they the same?" (any "Find each area" card whose teaching point says Compare: also g3-what-is-area ido-1, 3 areas). Quick × warm-ups: a small labeled rectangle of the squares above the number line.
Recommendations: count kind step 1 shows empty boxes at the row ends, step 2 the numbers; shade more draws the card's whole grid (step 2 has a picture); side labels at least 22 px (placed clear of the side); past 50 tiles Make it says "Use grid paper. Draw 8 rows of 9 squares." (rect, split, cut); "Count the rows. Count the squares in one row." shows a "?" on the top side and one on the left side.
New claims (20): split g3-distributive-and-additive-area ido-0, youdo-0, youdo-2, exit-0 (a whole rectangle split by the card's red line into A and B), g4-area-of-compound-shapes wedo-2, exit-0 (the card's Make it sizes when the teaching point has none, never an "Or ..." line); miss g3-area-as-multiplication youdo-5; miss-perimeter g5-area-and-perimeter ido-2, youdo-4 (the area written inside the shape is read); rect-perimeter g5-area-and-perimeter youdo-1 (a square with one side label: "4 sides of 5 m: 4 × 5"); compare g3-what-is-area ido-1; new kind pick (9): g3-what-is-area wedo-2, youdo-4; g3-make-shapes wedo-2, youdo-3; g3-count-squares youdo-5, wedo-2; g3-area-as-multiplication youdo-6; g5-shapes-same-area wedo-1, youdo-3. Pick: each shape counted ("Shape A: 2 rows of 4. Count in 4s: 4, ☐. Is it 8?"), then "Circle all the shapes that are 8." / "Circle the shape that is 5 square units." / "Circle the shape that is not 8 square units." / "Circle the 2 rectangles that are 12 square units." Pictures of shapes each on their own grid, in nested pictures or groups are read by a second reader (arMulti) only for these pick cards.
Left as they were: g5-shapes-same-area youdo-4 stays count (its teaching point is row by row; "Or split it" is a second way).

## Checks
node --check; publish.py --check OK. Full dump one grade at a time (/tmp/area/{k,g1,g2,g3,g4,g5}.json) against /tmp/perfix (48ed084002): only untyped → area-rectangles (136); no other type's steps changed; K-G2 unchanged. Every claimed problem read; sums checked against the card answers. Rule script on every step: no undefined/NaN/null, em dash, he/she, swap/regroup/trade/borrow/carry, no So before the last step.
Mockups (before/after): /mnt/project-files/wrm-l6-l5/mockups/area-rectangles/ (47 after the fixes: the first 11 re-rendered, plus the fixed and new cases).
Fixes (18 Dec): per-grade dumps /tmp/areafix/{k,g1..g5}.json diffed against /tmp/dec (54817816a6), all 19,798: 20 untyped → area-rectangles, 12 area-rectangles problems' steps changed (more changed pictures only), 1 perimeter problem (g3-polygons youdo-7), nothing else. The resvg mockups draw step lines that hold ☐ in a serif fallback font; that is the mockup renderer only.
Browser tests not run (no Chromium here).

## Notes for Tim
- Shapes drawn side by side on a card each sit on their own grid; the reader moves each onto one grid (at least 1 square apart) before counting.
