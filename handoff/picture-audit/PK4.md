# Picture audit: PK4
Report only, 4 Dec 2026. Nothing in the site was changed. Branch `picture-audit-pk4`.

**Scope**
- Assessments and keys first: every PK cut-out in `lessons/tests/pk-*/paper/`, `lessons/tests/rung-*-pk/paper/` and the PK items in `lessons/tests/strand-*/paper/` (680 PNGs, 476 unique pictures after removing exact duplicates; duplicates are noted as "+n same"). Key papers were checked for the items with faults.
- Then all 110 `lessons/pk-*` lessons: `sheet.html`, `extra.html`, `cards.html` (screenshotted as printed pages), every slide of `index.html` (final reveal state, so answers show) and the first card of every No-writing access pop-up.

**Method:** the repo was served locally and every page was screenshotted with Playwright, then every picture was looked at by eye on contact sheets. Item data (`items.json`) was used to check keys where a picture looked wrong. Faults already listed in `handoff/mockups/audit/REPORT.md` (PK position answers F3, "fingers or number cards", UK words, "test" wording) are not repeated.

**Severity:** wrong = the count or answer is wrong; misleading = a child or teacher would be confused; cosmetic = looks off but does not change the answer.

**Limits:** No-writing pop-ups with several tabs (1, 2, 3, 4) were captured on the first tab only. Slides were captured in their final reveal state.

## Totals

| Severity | Count |
|---|---|
| wrong | 6 |
| misleading | 62 |
| cosmetic | 69 |
| all | 137 |

## Counts per assessment unit

| Unit folder | wrong | misleading | cosmetic |
|---|---|---|---|
| lessons/tests/pk-3-d-shapes-patterns | 0 | 3 | 3 |
| lessons/tests/pk-3-d-shapes-patterns (essential and priority post) | 0 | 0 | 1 |
| lessons/tests/pk-addition-subtraction | 0 | 1 | 0 |
| lessons/tests/pk-circles-triangles-position | 0 | 0 | 2 |
| lessons/tests/pk-compare-size-mass-capacity-patterns | 0 | 0 | 2 |
| lessons/tests/pk-compose-decompose-shapes | 0 | 2 | 2 |
| lessons/tests/pk-length-height-time | 0 | 1 | 1 |
| lessons/tests/pk-mass-capacity | 0 | 1 | 2 |
| lessons/tests/pk-match-sort-compare | 0 | 1 | 0 |
| lessons/tests/pk-numbers-0-to-5 | 0 | 1 | 0 |
| lessons/tests/pk-numbers-1-2-3 | 0 | 1 | 1 |
| lessons/tests/pk-numbers-4-5 | 2 | 2 | 0 |
| lessons/tests/pk-numbers-6-7-8-doubles | 0 | 0 | 1 |
| lessons/tests/pk-numbers-9-10-bonds-to-10 | 0 | 0 | 2 |
| lessons/tests/pk-numbers-beyond-10-to-20-beyond | 0 | 1 | 1 |
| lessons/tests/pk-patterns-position-maps | 0 | 4 | 6 |

## Counts per lesson

Lessons with no row here were checked and had no faults (see the "checked" list at the end).

| Lesson | wrong | misleading | cosmetic |
|---|---|---|---|
| pk-1-less | 1 | 3 | 0 |
| pk-1-more | 0 | 2 | 2 |
| pk-3-d-shapes-in-the-environment | 0 | 4 | 4 |
| pk-add-more | 0 | 0 | 4 |
| pk-bonds-to-10-2-parts | 0 | 1 | 1 |
| pk-bonds-to-10-3-parts | 0 | 1 | 4 |
| pk-build-numbers-beyond-10-10-13 | 0 | 3 | 3 |
| pk-build-numbers-beyond-10-14-20 | 0 | 1 | 2 |
| pk-combine-2-groups | 0 | 2 | 2 |
| pk-combine-shapes-with-4-sides | 0 | 2 | 4 |
| pk-compare-amounts | 0 | 3 | 0 |
| pk-compare-capacity | 0 | 4 | 1 |
| pk-compare-capacity-spring | 0 | 1 | 2 |
| pk-compare-circles-and-triangles | 2 | 1 | 2 |
| pk-compare-height | 0 | 0 | 2 |
| pk-compare-length | 0 | 2 | 1 |
| pk-compare-mass | 0 | 3 | 2 |
| pk-compare-mass-spring | 0 | 0 | 3 |
| pk-compare-numbers-to-10 | 1 | 2 | 0 |
| pk-compose-shapes | 0 | 1 | 2 |
| pk-composition | 0 | 3 | 1 |
| pk-composition-of-1-2-and-3 | 0 | 4 | 1 |
| pk-composition-to-10 | 0 | 1 | 2 |

## Faults: Assessments and keys (lessons/tests)

| File | Problem / slide / page | Fault type | What is wrong | Suggested fix | Severity |
|---|---|---|---|---|---|
| lessons/tests/pk-3-d-shapes-patterns | PK_G_4-priority-pre-5 | picture vs words | "Find the cylinder" but 2 cylinders are drawn (red can and purple cylinder); part 2 "Find a cube in our room" cannot be answered on paper; inner "1. 2." numbering | Say "Circle the cylinders" (or show one cylinder); move the room task to the teacher note | misleading |
| lessons/tests/pk-3-d-shapes-patterns | PK_G_4-standard-pre-3 | unclear picture | The cylinder stands on its flat face beside the ramp, so it would not roll as drawn; the ramp sits apart from the shapes | Draw the cylinder lying on its side (or a sphere) at the top of the ramp | misleading |
| lessons/tests/pk-3-d-shapes-patterns | PK_G_4-standard-pre-4 | picture vs words | Words ask to "show the same pattern" and "show the part that repeats", but the picture ends in 3 "?" boxes as if asking what comes next. Clapping hands icons (hands) | Either ask "What comes next? Draw it" or remove the "?" boxes and add a copy row; drop "1. 2." | misleading |
| lessons/tests/pk-3-d-shapes-patterns | PK_G_4-essential-pre-3 | words | Same "1. ... 2. ..." inner numbering after item number 3 | Drop the inner numbers | cosmetic |
| lessons/tests/pk-3-d-shapes-patterns | PK_G_4-priority-post-5 | unclear picture | Beach ball is a flat circle split in 4 colored quarters with no shading, so it reads as a 2D circle or pie, not a sphere | Add the highlight and curved seams used on the orange | cosmetic |
| lessons/tests/pk-3-d-shapes-patterns | PK_G_4-standard-post-6 | overlap | In the "not a pattern" box the green and red stars overlap each other and the small star and heart float at mixed heights, so it looks unfinished | Space the 5 shapes evenly on one baseline, no overlap (keep it random) | cosmetic |
| lessons/tests/pk-3-d-shapes-patterns (essential and priority post) | PK_G_4-essential-post-2, PK_G_4-priority-post-2 | words | Item 2 prompt starts "1. Find the sphere. 2. Explain..." so the sub-step numbers 1 and 2 sit next to the item number 2 | Use "Find the sphere. Does it roll or stack?" with no inner numbers | cosmetic |
| lessons/tests/pk-addition-subtraction | PK_OA_1-essential-post-6 and pre-6 (and priority, standard copies) | unclear picture | "Count the empty circles": the frame has 2 dashed empty circles (taken away) and 2 more plain empty cells, so a child can count 4 empties | Fill the last 2 cells gray or shrink the frame to 8 cells, so only the 2 dashed circles are empty | misleading |
| lessons/tests/pk-circles-triangles-position | PK_G_2-essential-pre-4, PK_G_2-priority-pre-6, PK_G_2-standard-post-6 | unclear picture | The cats are floating heads only (no body, no feet): the "under" cat hangs in mid air below the table top and the "on" cat head hovers above it | Draw a whole sitting cat resting on the table top and on the floor | cosmetic |
| lessons/tests/pk-circles-triangles-position | PK_G_2-standard-post-3 | details don't match | The 2 right-hand match cards have a second box drawn inside the card (double border) while the left cards have one border | Use the same single card border on both sides | cosmetic |
| lessons/tests/pk-compare-size-mass-capacity-patterns | PK_G_1-priority-post-3, PK_G_1-priority-post-4 | details don't match | Balance pictures look unfinished: the beam end runs into the book (post-3) or the balloon string (post-4) with no hanger down to the low pan, and the key floats above its pan instead of resting on it | Use one balance drawing with a hanger rod from each beam end to its pan, objects resting on the pans (as in priority-pre-4) | cosmetic |
| lessons/tests/pk-compare-size-mass-capacity-patterns | PK_G_1-standard-post-4 | cut off / wrap | "T-shirt" breaks across 2 lines at the hyphen ("T-" / "shirt") | Use a non-breaking hyphen (U+2011) or "T&#8209;shirt" | cosmetic |
| lessons/tests/pk-compose-decompose-shapes | PK_G_5-essential-pre-1, PK_G_5-priority-pre-5, PK_G_5-standard-pre-5 | picture vs words | The outline triangle is about twice the size of the trapezoid and triangle pieces, so the pieces shown cannot fill it as drawn | Draw the pieces at the same scale as the outline (trapezoid base = triangle base) | misleading |
| lessons/tests/pk-compose-decompose-shapes | PK_G_5-priority-pre-3 (+1 same) | picture vs words | "Circle the shape that fits the door": the door gap is a tall thin rectangle but the rectangle choice is wide and lying flat, so no choice fits as drawn | Draw the rectangle choice upright at the door's size | misleading |
| lessons/tests/pk-compose-decompose-shapes | PK_G_5-priority-post-4, PK_G_5-priority-pre-4 | details don't match | The gap is the lower-right half of the square, but the triangle choice is drawn as the upper-left half (the filled part), so it fits only after a turn | Draw the choice in the gap's orientation | cosmetic |
| lessons/tests/pk-compose-decompose-shapes | PK_G_5-standard-pre-6 | details don't match | "Copy the house": the model's orange body is a tall rectangle, but the started copy is a wide, shorter rectangle, so the roof and window will not match | Draw the copy body the same size and shape as the model | cosmetic |
| lessons/tests/pk-length-height-time | PK_MD_2-priority-pre-6, PK_MD_2-standard-post-6 (bottom row of cards also misaligned) | unclear picture | "Circle what happens next": 4 same-style cards in a 2 by 2 grid, 2 of them the same seed-planting picture; nothing marks which card is the "now" picture and which are the choices | Show the seed card on its own (labeled "first"), then a row of choices (sprout, flower, seed) with A, B, C letters | misleading |
| lessons/tests/pk-length-height-time | PK_MD_2-priority-post-5, PK_MD_2-standard-pre-3 | unclear picture | Towers (5, 1 and 3 cubes) are drawn tiny inside large cards; the 1-cube tower is a small red square easy to miss | Draw the towers at least 3 times larger, standing on a common baseline | cosmetic |
| lessons/tests/pk-mass-capacity | PK_MD_1-essential-pre-3 (+1 same), PK_MD_1-standard-pre-6 | picture vs words | "Fill the cup with stones. Count." cannot be done on paper; 3 loose stones are drawn between a mug and a bowl, so it is unclear what to count or circle; inner "1. 2." numbering | Make it a paper item ("Circle the one that holds more") and move the stones task to the teacher note | misleading |
| lessons/tests/pk-mass-capacity | PK_MD_1-essential-post-1, PK_MD_1-essential-post-2 (+1 same each), PK_MD_1-standard-post-1, PK_MD_1-standard-post-2 | details don't match | Same unfinished balance drawing as PK_G_1-priority-post-3/4: beam end runs into the book or balloon string with no hanger to the low pan; the key floats above its pan | One shared balance drawing with hangers and objects resting on pans | cosmetic |
| lessons/tests/pk-mass-capacity | PK_MD_1-standard-post-5, PK_MD_1-standard-pre-5 | details don't match | The cube towers stand on the end of the beam, above the pan, instead of in the pan; the fruit sits in its pan | Put the cubes in the pan (same as the fruit) | cosmetic |
| lessons/tests/pk-match-sort-compare | PK_CC_1-priority-pre-3 (+1 same) | words | "Circle the lunch box that is a set" is unclear for PK4: both boxes hold 3 things; the intended rule (all food, no toy car) is not stated | "Circle the lunch box with only food." | misleading |
| lessons/tests/pk-numbers-0-to-5 | PK_CC_4-essential-pre-6 (+2 same) | words | "Show what you see." gives no task: there is nothing to circle or write, so the paper copy cannot be marked | "How many dots? Circle the number." with number cards 3, 4, 5, or "1 red and 4 yellow make __" | misleading |
| lessons/tests/pk-numbers-1-2-3 | PK_CC_2-essential-pre-5 (+2 same); same item in pk-numbers-6-7-8-doubles (PK_CC_5-essential-pre-1, +2 same) and pk-numbers-9-10-bonds-to-10 (PK_CC_6-essential-pre-1 and copies) | picture vs words | Two questions with two different answers in one item: "Fold 1 down. How many?" (4) and "Which number is before 3?" (2); one track, nothing says which to mark | Keep one question, e.g. "Show 5 fingers. Fold 1 down. Point to how many on the track." | misleading |
| lessons/tests/pk-numbers-1-2-3 | PK_CC_2-essential-post-6 (+2 same) | too small | "Draw 3 sheep in the 2 fields": each field is a thin oval about 1.5 cm tall with a fence across its top, too small for a 4 year old to draw sheep in | Make the fields at least 4 cm tall with the fence around the edge | cosmetic |
| lessons/tests/pk-numbers-4-5 | PK_CC_3-essential-post-3 (+2 same: priority, standard) | wrong count | "Match each plate to a hand": the plates show 5 dots and a line of 3 dots, the hands show 2 fingers and 5 fingers. The key says "the line of 2 to 2 fingers": the number change (3 to 2) reached the hand and key but not the plate, so the 3-dot plate has no match | Draw the second plate with 2 dots in a line | wrong |
| lessons/tests/pk-numbers-4-5 | PK_CC_3-essential-pre-3 (+2 same: priority, standard) | wrong count | "Match each plate to a hand": plates show 5 dots and a line of 3 dots; hands show 4 and 5. Key says "the line of 4 to 4 fingers": the number change (3 to 4) reached the hand and key but not the plate | Draw the second plate with 4 dots in a line | wrong |
| lessons/tests/pk-numbers-4-5 | PK_CC_3-essential-pre-5 (+2 same) | picture vs words | "5 frogs. 2 are on the log. How many are in the pool?" but the pool is drawn empty, so the picture says 0; the five frame beside it shows only the 2 | Draw the 3 pool frogs hidden (e.g. 3 dashed outlines) or ask "How many frogs are missing?" and complete the frame with 3 dashed circles | misleading |
| lessons/tests/pk-numbers-4-5 | PK_CC_3-essential-pre-6 (+2 same) | picture vs words | "5 beanbags. 1 is inside. How many are outside?" but no beanbags are drawn outside the hoop, so the picture shows 0 outside | Draw the 4 outside beanbags, or show them as dashed outlines | misleading |
| lessons/tests/pk-numbers-6-7-8-doubles | PK_CC_5-priority-pre-6 (+1 same) | overlap | The 6 dots are drawn so big they overlap the green card border on every side (the 1-dot card too) | Shrink the dots to fit inside the card with a margin | cosmetic |
| lessons/tests/pk-numbers-9-10-bonds-to-10 | PK_CC_6-essential-pre-2 (and copies) | unclear count | The 2-hand distractor card is tiny and the right hand shows 2 fingers plus a stuck-out thumb, so it reads as 7 or 8; different hand style from the other PK hands; inner "1. 2." numbering | Use the new hand set at full card size with a clear count (e.g. 5 and 3 = 8) | cosmetic |
| lessons/tests/pk-numbers-9-10-bonds-to-10 | PK_CC_6-priority-post-5, pre-5, pre-6 (+1 same each) | answer box | The "10" number card is the same width as the 1-digit cards, so "10" touches both card edges | Widen the card for 2-digit numbers (one box per digit rule) | cosmetic |
| lessons/tests/pk-numbers-beyond-10-to-20-beyond | PK_CC_7-essential-pre-4 (+2 same) | too small | The 5 towers (11 to 15 cubes) and their number tags are tiny (cubes about 2 mm, tags about 4 mm); the post copy of this item is drawn 3 times larger | Draw at the post-4 size | misleading |
| lessons/tests/pk-numbers-beyond-10-to-20-beyond | PK_CC_7-essential-post-3 (+2 same) | too small | The 15-cube tower is one thin column of cubes about 5 mm each on paper, hard for a 4 year old to count one by one (count is right: 5 blue + 10 yellow = 15) | Draw the tower about twice as wide, or as a ten-stick plus 5 loose cubes | cosmetic |
| lessons/tests/pk-patterns-position-maps | PK_G_6-priority-post-5, PK_G_6-standard-post-4 | unclear picture | "Circle the playground": the map is small (about 5 cm wide) and the playground is a tiny orange square with a round shape and a blue bar that do not read as a slide or swings; the green football pitch could also be taken as the playground | Draw the map larger with a clear slide and swing in the playground, and label nothing else as play space | misleading |
| lessons/tests/pk-patterns-position-maps | PK_G_6-priority-pre-5, PK_G_6-standard-pre-4 | too small | The map is about 3 cm wide on the paper (cars, road and crossing are a few mm), too small to "find 1 thing" or the road; inner "1. 2." numbering | Draw the map at least 3 times larger (as in standard-post-4) | misleading |
| lessons/tests/pk-patterns-position-maps | PK_G_6-standard-post-6 | picture vs words | "Draw the way to Grandma's house": the whole path is already drawn as a dotted line, and neither house is marked as Grandma's (the path ends at the purple house next to the wolf) | Mark Grandma's house (label or Grandma at the door) and leave the path blank to draw, or say "Trace the way" | misleading |
| lessons/tests/pk-patterns-position-maps | PK_G_6-standard-pre-6 | unclear picture | "Find the end of the map path": the path has 2 ends (school and playground) and nothing marks the start; the palm trees and shop sit on top of the path | Mark the start (e.g. a child at the school) and keep landmarks off the path | misleading |
| lessons/tests/pk-patterns-position-maps | PK_G_6-essential-post-3 | unfinished | The school's flagpole floats above the roof slope and does not touch the building | Stand the pole on the roof or on the ground beside the school | cosmetic |
| lessons/tests/pk-patterns-position-maps | PK_G_6-essential-post-4 | overlap | Playground scene: the slide crosses the first tree trunk and the swing frame sits over the third tree trunk, so things look stacked on each other | Space the slide, trees and swing apart (ball still in between slide and swing) | cosmetic |
| lessons/tests/pk-patterns-position-maps | PK_G_6-essential-pre-3 (+1 same), PK_G_6-priority-pre-4 | unfinished | The dogs are heads only: the "on" dog head hovers over the bench top and the "under" dog head floats under the seat (same floating-head style as the cats in PK_G_2) | Draw a whole dog sitting on the bench and lying under it | cosmetic |
| lessons/tests/pk-patterns-position-maps | PK_G_6-essential-pre-2, PK_G_6-priority-post-1 (+1 same) | details don't match | The 2 choice cards have a second box drawn inside each card (double border) | Single card border, as on other choice cards | cosmetic |
| lessons/tests/pk-patterns-position-maps | PK_G_6-standard-post-5 | overlap | In the "model" the tree overlaps the house roof and the pond, and the roof pokes out over the board edge, so map and model do not match in layout | Draw the model with the same spacing as the map, all inside the board | cosmetic |
| lessons/tests/pk-patterns-position-maps | PK_G_6-standard-pre-5 | overlap | In the model the pond overlaps the house and the tree overlaps the roof | Space the model pieces like the map | cosmetic |

## Faults: Lessons: sheets, Extra Practice, slides, No-writing cards

| File | Problem / slide / page | Fault type | What is wrong | Suggested fix | Severity |
|---|---|---|---|---|---|
| lessons/pk-1-less/cards.html | cards 1-4 | 1 wrong/unclear count | Each card shows ONE frog but is labeled '5 frogs', '4 frogs', '3 frogs', '2 frogs' | Draw the matching number of frogs on each card (or drop the frog picture) | misleading |
| lessons/pk-1-less/extra.html | extra 1; slide 16; np slide 16 | 1 wrong/unclear count | 'Count the cars that stay': 3 red cars then gray '=' bars and a blue car; the bars read as an equals sign, so it is unclear the blue car is leaving (could count 4) | Draw clear motion lines behind the blue car or an arrow driving off the edge, or fade it | misleading |
| lessons/pk-1-less/index.html | np slide 15 (Exit 1) | 1 wrong/unclear count | Pop-up asks 'Point to the number that comes before 3' but choices are 3, 4, 5; the right answer 2 is not offered | Offer 1, 2, 3 (or split into a 'how many fingers' pop-up with 3/4/5 and a 'before 3' pop-up with 1/2/3) | wrong |
| lessons/pk-1-less/sheet.html | sheet Exit 1; slide 15 | 6 picture not matching words | Exit item asks two questions ('Fold 1 down. How many?' and 'Which number is before 3?') with one number track; no place for the 'how many' answer (4) and the hand shows 5, not the folded result | Split into two items or keep only one question | misleading |
| lessons/pk-1-more/index.html | np slide 10 (We Do 2) | 6 picture not matching words | Question is yes/no "Is the five frame full?" but the pop-up asks "Show how many on your fingers" with 4/5/6. | Offer yes/no cards, or reword question to "How many now?" | misleading |
| lessons/pk-1-more/index.html | slide 3 (Warm-up answers 3) | 4 cut off or overlapping | Green answer "= the second picture (the ball is in the box)" is printed on top of the two box pictures. | Move answer text below the pictures or shrink pictures. | cosmetic |
| lessons/pk-1-more/sheet.html | sheet Warm-up 3; slide 2; slide 3 | 6 picture not matching words | "Circle the ball in the box": left picture draws the ball on top of the box front, so it reads as a ball seen inside the box; right ball pokes out the top. Key says second picture. Both can look "in". | Put the left ball clearly beside/in front of the box on the ground (not overlapping the box face), keep right one in the box. | misleading |
| lessons/pk-1-more/sheet.html | sheet Warm-up 4; slide 2; slide 3 | 2 picture looks unfinished | Seesaw: brick floats above the right pan (sits on the beam end, pan hangs below it with a gap); bear also sits above its pan. | Rest the brick and bear in their pans, or drop pans to the beam ends. | cosmetic |
| lessons/pk-3-d-shapes-in-the-environment/cards.html | card 5 (orange) | 3 | Card labeled "orange" shows an orange rounded square, not an orange (sphere fruit) | Draw a round orange fruit | misleading |
| lessons/pk-3-d-shapes-in-the-environment/index.html | slide 10 (We Do 2); slide 11 (We Do 3); np slides 10, 11 | 1 | "Find the sphere" with a ball and a sphere (both spheres); "Find the cone" with a party hat and a cone (both cones): two right answers | Reword to "The ball is a sphere. Explain how you know." or add a non-matching shape | misleading |
| lessons/pk-3-d-shapes-in-the-environment/index.html | slide 2 (Warm-up 4) | 4 | Topic tag "Patterns" overlaps the word "Circle" in the question | Give the question text right padding or move the tag | cosmetic |
| lessons/pk-3-d-shapes-in-the-environment/index.html | slide 3 (Warm-up answers 4) | 4 | Green answer "= the star (in the middle)" overlaps the choice cards | Add space below the choice cards before the answer line | cosmetic |
| lessons/pk-3-d-shapes-in-the-environment/index.html | np slide 12 | 4 | Castle tower spills out of its choice box and across the "cylinder" label box below; the two dashed boxes overlap the pictures | Put castle and cylinder each in its own box with its label inside | cosmetic |
| lessons/pk-3-d-shapes-in-the-environment/index.html | np slide 17 (Extra 2) | 4 | Pop-up opens a 3-D shape tool that is clipped (header and Answer button cut off) and covered by a tip box; it names "rectangular prism" while the task says "cuboid" | Use a plain draw/point pop-up, or fit the tool and use "cuboid" | cosmetic |
| lessons/pk-3-d-shapes-in-the-environment/sheet.html | sheet Exit ticket; slide 15 (Exit ticket); np slide 15 | 1 | "Find the cylinder" but two cylinders are drawn (red tin and purple cylinder), so there are two right answers | Replace the tin with a sphere or cone so only one cylinder shows, or ask "Find a cylinder" | misleading |
| lessons/pk-3-d-shapes-in-the-environment/sheet.html | sheet Exit ticket part 2; np slide 15 | 6 | "Find a cube in our room" is a hands-on task printed on paper; np pop-up shows tin, cylinder, cube to point at, which does not match "in our room" | Keep part 2 as an oral/room task (teacher note) and drop it from the printed card and the pop-up choices | misleading |
| lessons/pk-add-more/index.html | slide 2 (Warm-up 3) | 4 overlap | Topic label "Numbers to 20" overlaps the question text "Circle the". | Move topic tag above the prompt or shorten the prompt line width. | cosmetic |
| lessons/pk-add-more/index.html | slide 3 (Warm-up answers 2) | 4 overlap | Answer text "= the green tower (on the right)" is drawn on top of the tower picture. | Put the answer below the picture like the other answer cards. | cosmetic |
| lessons/pk-add-more/index.html | np slide 13 (You Do 1), np slide 17 (Extra 2) | 3 details don't match | No-writing choices differ from the printed choices: You Do 1 sheet 3/8/5 vs pop-up 7/8/9; Extra 2 sheet 4/9/5 vs pop-up 8/9/10. | Use the same choice numbers in the pop-up as on the sheet. | cosmetic |
| lessons/pk-add-more/index.html | np slide 10 (We Do 2) | 2 unfinished | Choice card 11 has no dot pattern while 9 and 10 do (looks unfinished). | Add a 2-frame dot pattern for 11 or drop dots from all three. | cosmetic |
| lessons/pk-bonds-to-10-2-parts/index.html | slide 8 (I Do 2) | 4 cut off/overlapping | 8 strawberries on the left plate overlap each other heavily, hard to count | Space them in 2 rows of 4 | cosmetic |
| lessons/pk-bonds-to-10-2-parts/sheet.html | sheet Exit 1; slide 15 | 4 cut off/overlapping | Exit item crams two questions into one item with inline '1.' and '2.' after the item badge ('1 1. Show 2 parts... 2. 8 and ___ make 10'); reads as one run-on line and the blank ten frame and the 8-counter frame are not labeled to their question | Split into Exit 1 and Exit 2, each with its own picture | misleading |
| lessons/pk-bonds-to-10-3-parts/index.html | np slide 16 (Extra 1) | 6 picture not matching words | Task "Color 6 red, 2 yellow, 2 blue" but the ten-frame tool only offers red and yellow counters (no blue). | Add a blue counter color, or change task colors to the ones the tool has. | misleading |
| lessons/pk-bonds-to-10-3-parts/index.html | slide 3 (Warm-up answers 4) | 4 cut off or overlapping | Green "= the car (in the middle)" is printed over the three choice pictures. | Place answer text below the choice row. | cosmetic |
| lessons/pk-bonds-to-10-3-parts/index.html | np slide 13 (You Do 1) | 3 details that don't match | Choice card "11" has no ten-frame dot strip while 9 and 10 do. | Add the dot strip (two ten frames) to 11 or drop dots from all. | cosmetic |
| lessons/pk-bonds-to-10-3-parts/index.html | np slide 17 (Extra 2) | 3 details that don't match | Lesson is 3 parts but the tool opens a 2-part whole-part model (3 and 7). | Open the 3-part model (as on slide 12). | cosmetic |
| lessons/pk-bonds-to-10-3-parts/sheet.html | sheet Warm-up 3; slide 2; slide 3 | 2 picture looks unfinished | Seesaw: leaf rests on the raised beam end, floating above its pan. | Sit the leaf in the pan. | cosmetic |
| lessons/pk-build-numbers-beyond-10-10-13/index.html | slides 11-16 (We Do 3 to Extra 1); slide 17 | 4 | The "Build a staircase: 10, 11, 12, 13." tower tool from slide 10 stays open over every later slide, hiding We Do 3, We Do 4, You Do, Exit and Extra content (may be a capture artifact; check the tool closes on slide change) | Close any open tool panel when the slide changes | misleading |
| lessons/pk-build-numbers-beyond-10-10-13/index.html | slide 10 (We Do 2) tool | 3 | Staircase tool shows only two towers (10 and 13) with "Difference" and "Total" boxes, not the 10, 11, 12, 13 staircase the words ask for | Preload four towers 10, 11, 12, 13 or hide Difference/Total | misleading |
| lessons/pk-build-numbers-beyond-10-10-13/index.html | slide 17 (Extra 2) tool | 3 | Tool prompt says "Put 2 counters in the empty box." (Extra 1 task) while Extra 2 asks to draw counters to show 11 | Set Extra 2 tool prompt to "Show 11" with empty frames | misleading |
| lessons/pk-build-numbers-beyond-10-10-13/index.html | slide 3 (Warm-up answers 2 and 4); slide 5 (Check answers A) | 4 | Green answer text overlaps the pictures (runs over the towers in 2, over the 7 card in 4, over the 9/10/11 cards in A) | Put the answer line below the picture with spacing | cosmetic |
| lessons/pk-build-numbers-beyond-10-10-13/index.html | slide 2 (Warm-up 4) | 4 | Topic tag "Bonds to 10" overlaps the word "Circle" | Pad the question text or move the tag | cosmetic |
| lessons/pk-build-numbers-beyond-10-10-13/index.html | slide 1 title; sheet title | 4 | Title "(10 -13)" has a stray space and wraps as "(10" / "-13)" on the slide | Write "(10 to 13)" or "(10-13)" with a no-break | cosmetic |
| lessons/pk-build-numbers-beyond-10-14-20/cards.html | cards (master set list) | 3 details don't match | Card list is 8 to 16 only, but the lesson needs 17, 18, 19, 20 (Check B 17/20, We Do 2 = 17, We Do 4 = 20, Extra 18 and 19). | Add 17 to 20 to the master card list. | misleading |
| lessons/pk-build-numbers-beyond-10-14-20/index.html | slide 3 (Warm-up answers 3 and 4) | 4 overlap | Answer text ("= the heart (on the right): star, heart, ..." and "= the red ribbon (at the bottom)") is printed over the pattern strip and ribbons, making both unreadable. | Place answer text below the picture or shrink it. | cosmetic |
| lessons/pk-build-numbers-beyond-10-14-20/sheet.html | sheet Warm-up 2; slides 2-3 | 2 unfinished | Balance scale: feather and brick sit on the beam, not in the pans; the pans hang loose below and the brick overlaps the beam end. | Put each object inside its pan (pans attached to the beam ends). | cosmetic |
| lessons/pk-combine-2-groups/index.html | slide 3 (Warm-up answers 4) | 4 cut off/overlapping | Green answer text '= the picture on the right (the sun)' is drawn over the night/day pictures | Move the answer below the pictures or shrink the pictures | cosmetic |
| lessons/pk-combine-2-groups/index.html | np slide 17 (Extra 2) | 3 details don't match | Pop-up choice cards are 7, 8, 9 while the page shows 6, 7, 8 for the same question | Use the same choices (6, 7, 8) in the pop-up | cosmetic |
| lessons/pk-combine-2-groups/sheet.html | sheet You Do 2; slides 13, 14 | 6 picture not matching words | '5 fish here. Draw 1 fish here.' but only one tank with 5 fish is drawn and no second place is marked; slide 14 answer says '1 fish drawn on the right' though no right-hand space exists | Draw two marked areas (5 fish in one, an empty dashed area for the 1 fish), or reword to 'Draw 1 more fish in the tank' | misleading |
| lessons/pk-combine-2-groups/sheet.html | sheet Exit 1; slide 15 | 5 answer box | Exit asks 'How many altogether?' but gives no answer box or number choices to circle | Add an answer box or 6/7/8 choices | misleading |
| lessons/pk-combine-shapes-with-4-sides/extra.html | extra 1; slide 16; np slide 16 | 6 picture not matching words | Square with dashed line and an arrow pointing at empty space; prompt says only "Circle the shape you make" with no "fold". | Say "Fold the square. Circle the shape you make." and place choices after the arrow, as on the Exit ticket. | misleading |
| lessons/pk-combine-shapes-with-4-sides/index.html | np slide 15 (Exit 1); np slide 16 (Extra 1) | 1 wrong or unclear count | Pointing pop-up makes the source square and the arrow selectable choice cards (5 zones on Exit); on Extra 1 the zones cut across the square and arrow. | Only the 3 answer shapes should be choice zones. | misleading |
| lessons/pk-combine-shapes-with-4-sides/index.html | slide 3 (Warm-up answers 3) | 4 cut off or overlapping | Green "= the second picture (the ball is under the table)" overprints the two table pictures. | Move answer text below the pictures. | cosmetic |
| lessons/pk-combine-shapes-with-4-sides/index.html | slide 6 (Let's learn); slide 7 (I Do 1); np slide 7 | 3 details that don't match | Green rectangle + blue rectangle, but the joined result shows blue on the left and green on the right (order swapped). | Keep the same left/right order in the result. | cosmetic |
| lessons/pk-combine-shapes-with-4-sides/index.html | slide 8 (I Do 2); np slide 8 | 2 picture looks unfinished | "Fold the square" but the square has no dashed fold line (sheet Exit and slide 10 do show one). | Add the vertical dashed fold line on the square. | cosmetic |
| lessons/pk-combine-shapes-with-4-sides/sheet.html | sheet Warm-up 4; slide 2; slide 3 | 2 picture looks unfinished | Seesaw: brick sits on the beam end above the right pan (gap), feather also above its pan. | Rest objects inside the pans. | cosmetic |
| lessons/pk-compare-amounts/index.html | slide 10 (We Do 2); np slide 10 | 1 | "Which set has more?" but 4 acorns and 4 leaves are equal; the planned answer is "the same", which the question does not offer | Ask "Which set has more, or are they the same?" | misleading |
| lessons/pk-compare-amounts/index.html | slides 13-17 (You Do to Extra 2) | 4 | Matching tool from slide 12 ("Make the sets the same", mugs and spoons) stays open over later slides; on slides 16-17 a "Show the set with more" tool with 5 vs 2 dots covers Extra 1 (1 fish vs 4 fish, asks fewer) and Extra 2 (draw the same) (may be a capture artifact) | Close tool panels on slide change; set Extra tool data to match each problem | misleading |
| lessons/pk-compare-amounts/sheet.html | sheet Check B; slide 4 | 6 | "Show me: put these into 2 groups" is a hands-on sort printed on paper (socks cannot be moved) | Make it "Circle the red socks" on paper, or mark as a hands-on task with real socks | misleading |
| lessons/pk-compare-capacity-spring/cards.html | card 2 (wide) | 3 details don't match | 'tall' card has a picture (tall bar) but 'wide' card is text only | Add a matching wide-container picture to the wide card | cosmetic |
| lessons/pk-compare-capacity-spring/index.html | slides 8 (I Do 2), 9 (We Do 1), 10 (We Do 2); np slides 8, 9 | 1 wrong/unclear count | Each slide shows a row of 4 cups next to the glass, but the answers are 2, 2 and 3 (slide 11 shows glass=2, tall=2, big=3). A child counting the drawn cups says 4, which is not even offered in the np choices on slides 8 and 9 (1, 2, 3) | Draw only the number of cups that fill each glass (2, 2, 3), or show them stacked under the glass as on slide 11 | misleading |
| lessons/pk-compare-capacity-spring/index.html | slide 15 (Exit 1), slides 16, 17 (Extra); np slides 15, 16 | 2 unfinished look | Glass, bottle, bowl and tall glass sit on light-blue rectangular boxes on the slides (not on the sheet), looking like stray fills | Remove the background rectangle fill behind the containers | cosmetic |
| lessons/pk-compare-capacity/cards.html | card big box / small box; card big teddy | 3 details don't match | "big box" and "small box" cards use the same-size box drawing; "big teddy" is not drawn big. | Draw the big box clearly larger than the small box; size the teddy to match its label. | misleading |
| lessons/pk-compare-capacity/index.html | slide 11 (We Do 3); np slide 11 | 6 picture vs words | "Full or empty?" shows 3 bottles: full, half full and empty; the half bottle is neither and the pop-up has only full/empty cards. | Show only a full and an empty bottle, or add a "half full" option. | misleading |
| lessons/pk-compare-capacity/index.html | slide 3 (Warm-up answers 4) | 4 overlap | Answer text "= the set on the left (4 apples)" is drawn on top of the apple sets. | Place answer text below the picture. | cosmetic |
| lessons/pk-compare-capacity/sheet.html | sheet Check A; slides 4-5 | 6 picture vs words | "Is it full or empty?" asks about one thing but two mugs are drawn (one full, one empty). | Ask "Which cup is full? Which is empty?" or show one mug. | misleading |
| lessons/pk-compare-capacity/sheet.html | sheet You Do 3; slide 14 answer | 6 picture vs words | Answer says "big teddy to the big box", but the sheet teddy is drawn small (about the same size as the ball card) and is not called big; a small box next to it invites teddy to small box. | Draw the teddy larger than the small box or say "big teddy" in the prompt. | misleading |
| lessons/pk-compare-circles-and-triangles/cards.html | card big circle / small circle / big triangle / small triangle; np slide 12 (We Do 4) | 1 wrong or unclear count | "big" and "small" cards draw the circle and triangle at exactly the same size, so the big/small sort cannot be done from the cards. | Draw big shapes clearly larger than small ones. | wrong |
| lessons/pk-compare-circles-and-triangles/index.html | slide 2 (Warm-up 3 and 4) | 4 cut off or overlapping | Strand tags "Numbers to 3" and "Number" run into the prompt text ("Circle the"). | Give the tag its own line or wrap prompt earlier. | cosmetic |
| lessons/pk-compare-circles-and-triangles/sheet.html | sheet Warm-up 2; slide 2; slide 3 | 1 wrong or unclear count | Pattern cat, dog, cat, dog, dog, cat: positions 5 and 6 are both out of pattern (a swap). Key says only "the 5th picture", but fixing that leaves cat, cat at the end. | Change the row so only one item breaks the pattern, e.g. cat, dog, cat, dog, cat, cat (key: 6th picture). | wrong |
| lessons/pk-compare-circles-and-triangles/sheet.html | sheet Warm-up 1; slide 2; slide 3 | 2 picture looks unfinished | Hand drawing for "Count the fingers": 3 stick fingers on a block palm with the thumb a small floating circle; unclear whether the thumb counts (key 3). | Replace hand (hands being replaced) with a clear picture of 3 fingers. | misleading |
| lessons/pk-compare-circles-and-triangles/sheet.html | sheet Warm-up 3; slide 2; slide 3 | 6 picture not matching words | "How many dots?" shows a button with 2 small holes; tiny on the slide and not dots. | Use a dot card, or say "How many holes?" with a larger button. | cosmetic |
| lessons/pk-compare-height/index.html | slide 7 (I Do 1) | 2 | The cat next to the giraffe is only a head with ears (no body or legs), so the height comparison looks unfinished | Draw a whole sitting cat standing on the ground line | cosmetic |
| lessons/pk-compare-height/index.html | slide 2 (Warm-up 4) | 4 | Topic tag "Add 2 groups" overlaps the word "pears." | Pad the question text or move the tag | cosmetic |
| lessons/pk-compare-length/index.html | np slide 8 (I Do 2) | 3 details don't match | Pointing zones do not match the pencils: one dashed zone is only a thin strip at the left of the blue pencil, the other covers the right part of both pencils. | Make one tap zone around each whole pencil. | misleading |
| lessons/pk-compare-length/index.html | slide 2 (Warm-up 3); slide 3 (Warm-up answers 4) | 4 overlap | Topic label "Numbers to 8" overlaps "Circle the"; on slide 3 answer text "= the second picture (the cat is in the box)" is printed over the pictures. | Keep topic tag clear of the prompt; put answer text below the picture. | cosmetic |
| lessons/pk-compare-length/sheet.html | sheet Warm-up 4; slides 2-3 | 6 picture vs words | "Circle the cat in the box": in the first picture the cat face is drawn on top of the box front, so it also looks like it is in the box; key is the second picture. | Draw the first cat clearly beside or in front of the box (whole body, not overlapping the box). | misleading |
| lessons/pk-compare-mass-spring/index.html | slide 3 (Warm-up answers 2 and 3) | 4 cut off or overlapping | Green answers "= the empty plate (on the right)" and "= the bed at night (on the right)" are printed over the pictures. | Put answer text below the pictures. | cosmetic |
| lessons/pk-compare-mass-spring/index.html | slide 12 (We Do 4); np slide 12 | 4 cut off or overlapping | The second of the 2 apples overlaps the pivot post and beam. | Shrink apples or widen the left pan so both fit in it. | cosmetic |
| lessons/pk-compare-mass-spring/sheet.html | sheet You Do 1, You Do 2, Exit; extra 1; slides 8, 12, 15, 16; np slides 8, 12, 15, 16 | 2 picture looks unfinished | Balance scale: object on the raised side (feather) and on several lowered sides (brick, 2 apples) sits on the beam end, floating above its pan with a gap. | Draw each object resting in its pan. | cosmetic |
| lessons/pk-compare-mass/index.html | slides 7 (I Do 1), 9 (We Do 1), 15 (Exit); np slides 9, 15; sheet Exit 1 | 6 picture not matching words | 'Which is heavier/lighter?' shows 3 pictures in a row with a person in the middle (bucket, person, cushion; hat, person, envelope); the person reads as a third choice | Drop the person or show the person holding the two objects, one in each hand | misleading |
| lessons/pk-compare-mass/index.html | slides 7, 8 (I Do 1, 2); np slide 8 | 3 details don't match | Blue rounded square with dashed inner line is not a recognizable object (cushion? sponge?) | Use a clearly drawn pillow or sponge, and name it | cosmetic |
| lessons/pk-compare-mass/sheet.html | sheet Exit 1; slide 15 | 6 picture not matching words | Exit ticket is a hands-on task on paper: 'Hold a book and a pencil. Say...' with nothing to mark | Make it 'Circle the heavier one' with a book and a pencil on a balance, or move it to an adult-observed oral check | misleading |
| lessons/pk-compare-mass/sheet.html | sheet Check B; slides 4, 5 | 6 picture not matching words | 'Is it heavy or light?' asks about one thing ('it') but shows two (suitcase and feather) | Reword to 'Which is heavy? Which is light?' | misleading |
| lessons/pk-compare-mass/sheet.html | sheet You Do 1, You Do 2; extra 1, 2; slides 6, 8, 10, 11, 16, 17 | 2 unfinished look | Balance pictures: objects do not sit in the pans (key and feather rest on the beam end above an empty pan, balloon string ties to the beam, cushion on slide 8 floats); beam ends do not meet the pan hangers | Put each object inside its pan and join the beam ends to the pan hangers | cosmetic |
| lessons/pk-compare-numbers-to-10/index.html | slide 12 (We Do 4); np slide 12 | 1 | "Find who has more buttons" / "Point to who has more buttons" but Sara and Ali both have 7; the planned answer is "the same", so pointing to either child is wrong | Ask "Who has more, or is it the same?" and add a "the same" choice in the pop-up | wrong |
| lessons/pk-compare-numbers-to-10/index.html | slides 10-17 (We Do 2 to Extra 2) | 4 | Number track tool from We Do 1 ("Order the dominoes...") stays open over all later slides, hiding the ten frames, votes, buttons, You Do, Exit and Extra content (may be a capture artifact) | Close tool panels on slide change | misleading |
| lessons/pk-compare-numbers-to-10/index.html | slide 9 (We Do 1); np slide 9 | 6 | Four dominoes (4/5, 5/5, 3/3, 5/4) but three single-domino boxes; two dominoes have 9 spots and need the one "9 spots" box; the np pop-up shows a number track instead of the dominoes | Use 3 dominoes (one per box) or widen the "9 spots" box for two; use a domino pop-up | misleading |
| lessons/pk-compose-shapes/index.html | slide 3 (Warm-up answers 3, 4) | 4 cut off/overlapping | Green answer text ('= the set on the right (9 buttons)', '= the second picture...') is drawn over the button sets and the table pictures | Place answers below the pictures or shrink pictures | cosmetic |
| lessons/pk-compose-shapes/index.html | np slide 16 (Extra 1) | 3 details don't match | Pop-up choices are 5, 6, 7 while the page shows 4, 5, 6 | Use the page's choices 4, 5, 6 | cosmetic |
| lessons/pk-compose-shapes/sheet.html | sheet Exit 1; slide 15; np slide 15 | 6 picture not matching words | 'Show the triangle with shapes. Count the pieces.' is a hands-on build on paper; 4 loose shapes are shown but there is no place to show the build or write/circle the count, and the pop-up only asks to point to shapes | Make it 'Circle the 2 shapes that make the triangle' plus number choices 2/3/4, or move the build to an observed task | misleading |
| lessons/pk-composition-of-1-2-and-3/index.html | slide 12 (We Do 4) | 6 | "3 children. Give 1 apple to each child." but no children are drawn, only 3 apples | Draw 3 children (or 3 plates labeled with names) beside the apples | misleading |
| lessons/pk-composition-of-1-2-and-3/index.html | np slide 16 (Extra 1) | 3 | Pop-up shows the sheet's 1, 2, 3 cards and then a second set of choices 2, 3, 4 underneath; two different number rows for one answer (3) | Show only one row of choice cards | misleading |
| lessons/pk-composition-of-1-2-and-3/index.html | slides 13-17 (You Do to Extra 2) | 4 | Dealing tool and part-whole tool panels from We Do stay open and stack over the later slides; prompts ("Put 3 counters in the 2 fields", "Put 3 cubes in the 2 hoops") do not match the slide shown (may be a capture artifact) | Close tool panels on slide change | misleading |
| lessons/pk-composition-of-1-2-and-3/index.html | slide 3 (Warm-up answers 4); slide 2 (Warm-up 3) | 4 | Answer "= the plate with 3 apples (left)" overlaps the plates; tag "Number" overlaps the word "the" in Warm-up 3 | Add spacing below pictures; pad question text from the tag | cosmetic |
| lessons/pk-composition-of-1-2-and-3/sheet.html | sheet Exit ticket; slide 15 | 6 | "Put 3 cubes in the 2 hoops" is a hands-on task on paper; the 3 cubes are drawn stuck together beside the hoops and cannot be moved | Make it "Draw 3 dots in the 2 hoops", or keep as a hands-on task with real cubes | misleading |
| lessons/pk-composition-to-10/index.html | slide 17 (Extra 2) | 3 | Part-whole tool from Extra 1 stays open with whole 6 and prompt "Use counters on the mat to show the other part" while Extra 2 asks to show 8 (may be a capture artifact) | Close tool on slide change or give Extra 2 its own tool with whole 8 | misleading |
| lessons/pk-composition-to-10/index.html | slide 3 (Warm-up answers 3); slide 2 (Warm-up 4) | 4 | Answer "= the second picture (the ball is under the table)" is written over the two table pictures; tag "Compare numbers" overlaps "with" in Warm-up 4 | Put answer below the pictures; pad question text from the tag | cosmetic |
| lessons/pk-composition-to-10/sheet.html | sheet You Do 2 (first plate) | 2 | The 7-dot plate packs the dots into the top-left in a lopsided 3-2-2 shape that is hard to subitize and touches | Use a clear 7 pattern (e.g. 4 and 3, or dice 6 plus 1) centered on the plate | cosmetic |
| lessons/pk-composition/index.html | np slide 9 (We Do 1) | 1 wrong or unclear count | "Count the bean bags in and out" has two answers (3 in, 2 out) and a whole of 5, but the pop-up gives one finger choice from 2/3/4 (5 not offered). | Ask one thing ("How many in the bucket?") or offer 5 for the whole. | misleading |
| lessons/pk-composition/index.html | np slide 12 (We Do 4) | 6 picture not matching words | Slide asks "Is 0 a part?" (yes/no) but the pop-up asks "Show how many on your fingers" 3/4/5. | Give yes/no cards, or reword to match. | misleading |
| lessons/pk-composition/index.html | slide 3 (Warm-up answers 3) | 4 cut off or overlapping | Green "= the rectangle (in the middle)" overprints the three shape cards. | Move answer text below the shapes. | cosmetic |
| lessons/pk-composition/sheet.html | sheet Exit 1; slide 15 | 6 picture not matching words | "Show the parts of 5." with 5 identical red dots and no loops or colors: a hands-on task with no clear paper action. | Say "Draw a loop round each part" or "Color some red, some yellow". | misleading |

## Hand locations

Every drawn hand found (finger-count hands, clapping or pointing hands). Emoji icons in the No-writing pop-up title lines are not listed.

| File / lesson | Where | What |
|---|---|---|
| lessons/tests/pk-3-d-shapes-patterns | PK_G_4-standard-pre-4 | clapping hands icons in the clap-clap-stomp pattern (4 cards) |
| lessons/tests/pk-numbers-0-to-5 | PK_CC_4-essential-post-4 (+2 same: priority, standard) | open hand showing 5 in a match card |
| lessons/tests/pk-numbers-0-to-5 | PK_CC_4-essential-pre-3 (+2 same) | hand showing 2 fingers as a choice card |
| lessons/tests/pk-numbers-1-2-3 | PK_CC_2-essential-pre-1 (+2 same) | hand showing 2 fingers as a choice card |
| lessons/tests/pk-numbers-1-2-3 | PK_CC_2-essential-pre-5 (+2 same) | open hand showing 5 (finger lines run down into the palm) |
| lessons/tests/pk-numbers-4-5 | PK_CC_3-essential-post-3 (+2 same) | 2 hands in match cards: 2 fingers and 5 (open hand) |
| lessons/tests/pk-numbers-4-5 | PK_CC_3-essential-pre-3 (+2 same) | 2 hands in match cards: 4 fingers and 5 (open hand) |
| lessons/tests/pk-numbers-6-7-8-doubles | PK_CC_5-essential-pre-1 (+2 same) | open hand showing 5 |
| lessons/tests/pk-numbers-9-10-bonds-to-10 | PK_CC_6-essential-pre-1 (and copies) | open hand showing 5 |
| lessons/tests/pk-numbers-9-10-bonds-to-10 | PK_CC_6-essential-pre-2 (and copies) | 2 small hands in a choice card (5 and 2 fingers with the thumb out) |
| pk-1-less | sheet Warm-up 1; slides 2, 3 | hand showing 4 fingers (thumb folded) |
| pk-1-less | sheet Exit 1; slide 15; np slide 15 | open hand showing 5 (4 fingers and thumb) |
| pk-combine-2-groups | sheet Warm-up 1; slides 2, 3 | open hand showing 5 (4 fingers and thumb) |
| pk-compare-capacity-spring | sheet Warm-up 1; slides 2, 3 | hand showing 4 fingers (thumb folded) |
| pk-compare-circles-and-triangles | sheet Warm-up 1; slide 2; slide 3 | hand showing 3 fingers (count the fingers) |
| pk-compare-circles-and-triangles | np slide 8 (I Do 2); np slide 15 (Exit 1) | thumbs up / thumbs down yes-no choice cards |
| pk-compare-numbers-to-10 | sheet Warm-up 1; slide 2 (Warm-up 1); slide 3 (Warm-up answers 1) | drawn hand showing 5 fingers ("Count the fingers") |
| pk-composition-of-1-2-and-3 | sheet Warm-up 1; slide 2 (Warm-up 1); slide 3 (Warm-up answers 1) | drawn hand showing 3 fingers ("Count the fingers"; thumb drawn as a loose circle) |
| pk-add-more | slide 7 (I Do 1) | two drawn hands: one showing 5, one showing 2 (adding 2 more to 5) |
| pk-compare-capacity | sheet Warm-up 1; slides 2-3 (Warm-up 1) | hand showing 2 fingers (count the fingers) |

## Lessons checked

23 of 110 lessons checked by eye.

| Lesson | Images viewed | Faults |
|---|---|---|
| pk-1-less | 13 | 4 |
| pk-1-more | 12 | 4 |
| pk-3-d-shapes-in-the-environment | 13 | 8 |
| pk-add-more | 14 | 4 |
| pk-bonds-to-10-2-parts | 13 | 2 |
| pk-bonds-to-10-3-parts | 11 | 5 |
| pk-build-numbers-beyond-10-10-13 | 11 | 6 |
| pk-build-numbers-beyond-10-14-20 | 13 | 3 |
| pk-combine-2-groups | 13 | 4 |
| pk-combine-shapes-with-4-sides | 11 | 6 |
| pk-compare-amounts | 11 | 3 |
| pk-compare-capacity | 13 | 5 |
| pk-compare-capacity-spring | 13 | 3 |
| pk-compare-circles-and-triangles | 13 | 5 |
| pk-compare-height | 11 | 2 |
| pk-compare-length | 14 | 3 |
| pk-compare-mass | 13 | 5 |
| pk-compare-mass-spring | 11 | 3 |
| pk-compare-numbers-to-10 | 11 | 3 |
| pk-compose-shapes | 13 | 3 |
| pk-composition | 11 | 4 |
| pk-composition-of-1-2-and-3 | 11 | 5 |
| pk-composition-to-10 | 11 | 3 |
