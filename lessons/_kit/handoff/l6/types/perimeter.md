# perimeter: the problems (L6 type 23)

223 problems after the Fable design check fixes (built 18 Dec by the L6 builder from f555be63bf as 221: G2 38, G3 90, G4 78, G5 15; now G2 38, G3 89, G4 80, G5 16). The counts of modes and kinds below are from the build. Modes: line 90, quick 77, full 36, pill 18. Kinds: add the sides 87 (picture or words: rectangles, squares, regular and other polygons, rectilinear), quick facts 77, grid count 21, rectilinear find the missing sides then add 10, find one rectilinear side ("Find a.") 5, ruler 5, missing side of a rectangle 6, missing side of a regular shape or square 4, missing side of a polygon 2, list of shapes to check or compare 4. Catalog estimate ~317: it also counted area-and-perimeter cards, reasoning cards, drawing and measuring tasks, formulas with letters, scale and similar shapes, fractions, and the times-table facts (× or ÷ in the card's own working), all left out below. No problem changed type and no other type's steps changed (dump diffed against /tmp/divfix, all 19,798 problems: only untyped → perimeter). Many warm-ups in non-perimeter lessons carry a Perimeter tag ("PerimeterA square has sides of 5 cm."); they are claimed as quick facts (68 of the 77 are outside perimeter lessons).

The template is the last in the list, so it only sees problems no other type takes.

## Rules
- Only perimeter questions: the word perimeter in the text, a perimeter lesson, or a Perimeter tag. Area, square cm, ² are left for a later area type.
- The shape comes from the card's own picture (polygon, closed path, thick rectangle, grid cells, rulers), its labels, equal marks and grid; from the words when there is no picture ("a rectangle 7 cm by 4 cm", "8 equal sides. Each side is 4 inches", "A triangle has sides of 6 cm, 10 cm and 8 cm"). Words and picture must agree or the problem is declined.
- Units exactly as the card: cm, mm, m, inches, feet, units; no unit where the card has none ("Add the sides. 4 + 9 + 4 + 9 ="). mm to cm only where the card asks ("Find the perimeter in cm"): Make it stays in mm ("4 strips of 30 mm", "Lay one 30 mm strip on a ruler. How many cm long is it?"); See it starts "Change 30 mm to cm first: 10 mm = 1 cm. 30 mm = ☐ cm." with the shape in mm; cm labels only after it.
- Make it (always, full and line): paper strips, one per side ("as long as the side" for cm/mm/inches; for m and feet "4 strips of 7 cm. Each cm stands for 1 meter."; more than 2 lengths: "Make each strip as long as its side."), laid end to end in order round the shape, with a "?" total. Grid: a counter moved one square side at a time round the edge ("Do not count the squares inside."). Ruler: lay a ruler along each side, 0 at a corner. Missing side: one strip as long as the perimeter ("Cut a paper strip 26 cm long."), the known sides marked on it, folded in half (rectangle) or into n equal parts (regular), or the part left over (polygon). Rectilinear missing sides: "Lay 10 cm in a line. Lay 7 cm under it. The gap is a."
- See it: the shape drawn big, every side labeled (given in black, found in blue, unknowns in gold boxes). Labels are placed so none meet and each sits nearest its own side. Rectangles: "Opposite sides of a rectangle are equal." only where the card's words say opposite; otherwise "A rectangle has 2 long sides and 2 short sides." (picture) or "Write 9 cm on both long sides and 4 cm on both short sides." (words only). Regular: "All 6 sides are equal." Marks: "Sides with the same mark are equal."
- Adding: "Start at the dot. Tick each side as you add it: 7 + 3 + 7 + 3 = ☐ cm." with the start dot and gold ticked sides; the card's own sum order when the card writes the sum. Methods only where the card teaches them: add the length and the width then double; double each side then add; "6 sides of 5 cm: 6 × 5 = ☐ cm" where the card multiplies.
- Rectilinear: "Find a. The top sides make the bottom side: 6 + a = 10. a = 10 − 6 = ☐ cm." (the across sides named top/bottom/left/right from the picture), then the sum with a and b in it. "Find a." problems show only the steps for the sides asked.
- Missing side of a rectangle: "The 2 sides of 8 cm: 2 × 8 = ☐ cm." / "Take them away from the perimeter: 26 − ☐ = ☐ cm. That is the 2 other sides." / "Halve it to find the width: ☐ ÷ 2 = ☐ cm." (long/short words follow the real sizes). Regular: "Share the perimeter into 6 equal parts: 30 ÷ 6 = ☐ cm." Polygon: "Add the sides you know ... Take that away from the perimeter."
- Choices and stories: "Find your answer in the list. Circle it." (also "Circle the perimeter" with bare choices); left-over fence: "Take the perimeter away from the 40 m of fence: 40 − ☐ = ☐ m."; lists of rectangles a) to d): one line per shape, then "Which ones are 16 cm? Circle them."; Rectangle A and B: "Compare the two perimeters. Circle the longer one."
- Quick (Warm-up, Check): See it only, one step.
- No step gives the answer; no step starts with So; US spelling (meter); no em dashes.

## Left out (declined) and why
- times-table-array HOLD: cards whose own working is a times or division fact ("2 × 8 = cm", "4 × 9 = cm", "24 ÷ 6 = cm", "2 × 7 + 2 × 5", "Find the perimeter 2 ways") stay untyped until that type lands.
- Area and perimeter together (most of g5-area-and-perimeter, g4 area lessons): later area type.
- Reasoning: says, true or false, explain, who is right, mistake, Tiny, which sum or calculation gives the perimeter, which shapes have a perimeter (open/closed), "distance around or space inside".
- Draw a shape with a given perimeter, measure real objects with a ruler, estimate.
- Formulas and letters (P = 4t, a + b + ... expressions), fractions of a cm, scale drawings, similar shapes, coordinates.
- Pictures the reader cannot read exactly: two shapes on one card (A and B), joined squares, a side not found from the picture (g3 polygons youdo-3 marked pentagon), g4 perimeter-of-polygons youdo-7. (g3 perimeter-of-a-rectangle pre-0, g4 perimeter-of-polygons wedo-2 and youdo-3, g3 perimeter-of-rectilinear-shapes exit-0 are now claimed: see below.)
- Bare sums with no shape in a perimeter lesson ("8 + 5 + 8 + 5 ="): the card adds 4 numbers in pairs; no shape, no unit.

## Doubtful (kept)
- Warm-ups with a Perimeter tag in other lessons (68): plain perimeter facts, claimed as quick facts.
- g4 square warm-ups use "4 sides of 9 cm: 4 × 9 = ☐ cm" (G4 multiplies for a square); G2-G3 add all 4 sides.
- g4 perimeter-of-rectangles youdo-5 (list a to d): the card's See it writes length + width; the steps add all 4 sides of each.
- Hexagon "?" boxes: now centered on their sides (design check).

## Checks
node --check; publish.py --check OK. Full dump one grade at a time (/tmp/per/{k,g1,g2,g3,g4,g5}.json) against /tmp/divfix: only untyped → perimeter (221); no other type's steps changed. Every claimed problem read. Rule script on every step: no undefined/NaN/null, em dash, swap/regroup/trade/borrow/carry, he/she, double spaces, step starting So, British spelling. Mockups: wrm-l6-l5/mockups/perimeter/ (10). Browser tests not run (no Chromium here).

## Fable design check fixes (18 Dec)
From /tmp/review-per/REPORT.md (commit 2276e94c1f). STATUS.md has the full list. In short:
- U shapes: the missing inner side of a U is found from the other inner side ("The U goes down 4 cm and comes back up. The 2 sides of the U are equal. ? = ☐ cm."); other rectilinear sides still "The top sides make the bottom side".
- Bare sums with no shape in a perimeter lesson are declined (3); "Add the sides. a + b + a + b =" keeps steps with no unit.
- Missing side of a rectangle: strip drawn 6 | 6 | a | a; adds ("6 + 6") in G2 and where the card adds; "Half of ☐ is ☐" in G2 and where the card says half; G2 square from its perimeter adds 4 boxes.
- Quick facts follow the card's teaching text: square cards that add 4 sides add; rectangle cards that add length and width then double do that.
- One ruler on a square: "Read the ruler. All the sides are equal. Write the length on every side."
- "Find a / Find the missing side": found sides nobody asked for are drawn plain.
- Pictures: labels kept clear of sides, rulers, the start dot and the add ticks; inner sides of a U label inside the arm; grid lines over the fill; equal marks mostly inside the outline; hexagon boxes centered on their sides; n × side steps show a plain shape; grid step 1 shows "?" boxes; list problems a strip row per line; 6+ strips show numbers only.
- Strip wording: long lists say "Make each strip as long as its side."; m and feet "4 strips of 7 cm. Each cm stands for 1 meter."; "regular" only where the card says regular. Where the problem's own words say "N equal sides" (g3-polygons youdo-7, an octagon), only its own words count: the card's notes say "regular octagon", and the old rule read them too, so it said "the regular octagon" (fixed 18 Dec).
- Claimed: g5-end-of-year-investigation-projects youdo-1, g3-perimeter-of-a-rectangle pre-0, g4-perimeter-of-polygons wedo-2 and youdo-3, g3-perimeter-of-rectilinear-shapes exit-0 (by geometry).

## Notes for Tim
- Card pictures are not always to scale (g4-perimeter-of-polygons wedo-3: the 6 cm side is drawn shorter than a 3.5 cm side) and the template copies the card's proportions. Not a template fault; the card pictures would need redrawing to fix it.
- g3-perimeter-of-rectilinear-shapes exit-0: on the card itself "3 cm" and "2 cm" overlap; the template reads the sides from the drawing (7, 3, 3, 2, 4, 5) and labels them apart. Worth fixing on the card (L5 Write it should use the same sides).
