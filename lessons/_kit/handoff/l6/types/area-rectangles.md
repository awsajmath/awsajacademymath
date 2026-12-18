# area-rectangles: the problems (L6 type 24)

136 problems (built 18 Dec by the L6 builder from 48ed084002): G3 68, G4 42, G5 26. Modes: line 57, quick 40, full 25, pill 14.
Kinds: rect 36 (+ rect-perimeter 8), compare 15, count 13, split 13, quick 40, cut 4, more 3, halves 2, list 1, miss-perimeter 1.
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
- Pictures the reader cannot read: g3-count-squares wedo-2 ("Circle the shape with an area of 6 squares", picture not on one lattice with labels), one warm-up whose cell holds other elements (g4-equivalent-fractions-and-decimals-hundredths warm-3).

## Doubtful (kept)
- Area-tag warm-ups in other lessons (about 25): plain rectangle facts, claimed as quick facts.
- g4-extend-growing-shape-patterns pre-0 "How many squares?": a pattern lesson; the step only counts the rows.
- g3-make-shapes ido-1: the card's point is "different shapes, the same area"; steps find each area and stop (no compare line, the card asks none).
- Words "4 m wide and 5 m long" read as 4 rows of 5 (G3 cards write 4 × 5).
- g4-area-of-compound-shapes youdo-4 (find the missing length): Make it covers the whole shape (so the tiles do not tell the missing length first).

## Checks
node --check; publish.py --check OK. Full dump one grade at a time (/tmp/area/{k,g1,g2,g3,g4,g5}.json) against /tmp/perfix (48ed084002): only untyped → area-rectangles (136); no other type's steps changed; K-G2 unchanged. Every claimed problem read; sums checked against the card answers. Rule script on every step: no undefined/NaN/null, em dash, he/she, swap/regroup/trade/borrow/carry, no So before the last step.
Mockups (before/after): /mnt/project-files/wrm-l6-l5/mockups/area-rectangles/ (11). The resvg mockups draw step lines that hold ☐ in a serif fallback font; that is the mockup renderer only.
Browser tests not run (no Chromium here).

## Notes for Tim
- Shapes drawn side by side on a card each sit on their own grid; the reader moves each onto one grid (at least 1 square apart) before counting.
