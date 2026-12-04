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
| wrong | 3 |
| misleading | 27 |
| cosmetic | 31 |
| all | 61 |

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

## Counts per lesson

Lessons with no row here were checked and had no faults (see the "checked" list at the end).

| Lesson | wrong | misleading | cosmetic |
|---|---|---|---|
| pk-1-less | 1 | 3 | 0 |
| pk-1-more | 0 | 2 | 2 |
| pk-3-d-shapes-in-the-environment | 0 | 4 | 4 |
| pk-add-more | 0 | 1 | 4 |
| pk-bonds-to-10-3-parts | 0 | 1 | 4 |
| pk-build-numbers-beyond-10-10-13 | 0 | 3 | 3 |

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
| lessons/tests/pk-numbers-1-2-3 | PK_CC_2-essential-pre-5 (+2 same) | picture vs words | Two questions with two different answers in one item: "Fold 1 down. How many?" (4) and "Which number is before 3?" (2); one track, nothing says which to mark | Keep one question, e.g. "Show 5 fingers. Fold 1 down. Point to how many on the track." | misleading |
| lessons/tests/pk-numbers-1-2-3 | PK_CC_2-essential-post-6 (+2 same) | too small | "Draw 3 sheep in the 2 fields": each field is a thin oval about 1.5 cm tall with a fence across its top, too small for a 4 year old to draw sheep in | Make the fields at least 4 cm tall with the fence around the edge | cosmetic |
| lessons/tests/pk-numbers-4-5 | PK_CC_3-essential-post-3 (+2 same: priority, standard) | wrong count | "Match each plate to a hand": the plates show 5 dots and a line of 3 dots, the hands show 2 fingers and 5 fingers. The key says "the line of 2 to 2 fingers": the number change (3 to 2) reached the hand and key but not the plate, so the 3-dot plate has no match | Draw the second plate with 2 dots in a line | wrong |
| lessons/tests/pk-numbers-4-5 | PK_CC_3-essential-pre-3 (+2 same: priority, standard) | wrong count | "Match each plate to a hand": plates show 5 dots and a line of 3 dots; hands show 4 and 5. Key says "the line of 4 to 4 fingers": the number change (3 to 4) reached the hand and key but not the plate | Draw the second plate with 4 dots in a line | wrong |
| lessons/tests/pk-numbers-4-5 | PK_CC_3-essential-pre-5 (+2 same) | picture vs words | "5 frogs. 2 are on the log. How many are in the pool?" but the pool is drawn empty, so the picture says 0; the five frame beside it shows only the 2 | Draw the 3 pool frogs hidden (e.g. 3 dashed outlines) or ask "How many frogs are missing?" and complete the frame with 3 dashed circles | misleading |
| lessons/tests/pk-numbers-4-5 | PK_CC_3-essential-pre-6 (+2 same) | picture vs words | "5 beanbags. 1 is inside. How many are outside?" but no beanbags are drawn outside the hoop, so the picture shows 0 outside | Draw the 4 outside beanbags, or show them as dashed outlines | misleading |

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
| lessons/pk-add-more/index.html | slide 17 (Extra Practice 2) | 3 details don't match | Ten-frame tool open on Extra 2 says "Put 2 more counters." with 4 red + 2 yellow (the Extra 1 apple task, key youdo-1); Extra 2 shows 5 counters and asks for 4 more (answer 9). | Attach the Extra 1 tool to slide 16 only; give Extra 2 a tool with count 5 and task "Put 4 more counters". | misleading |
| lessons/pk-add-more/index.html | slide 2 (Warm-up 3) | 4 overlap | Topic label "Numbers to 20" overlaps the question text "Circle the". | Move topic tag above the prompt or shorten the prompt line width. | cosmetic |
| lessons/pk-add-more/index.html | slide 3 (Warm-up answers 2) | 4 overlap | Answer text "= the green tower (on the right)" is drawn on top of the tower picture. | Put the answer below the picture like the other answer cards. | cosmetic |
| lessons/pk-add-more/index.html | np slide 13 (You Do 1), np slide 17 (Extra 2) | 3 details don't match | No-writing choices differ from the printed choices: You Do 1 sheet 3/8/5 vs pop-up 7/8/9; Extra 2 sheet 4/9/5 vs pop-up 8/9/10. | Use the same choice numbers in the pop-up as on the sheet. | cosmetic |
| lessons/pk-add-more/index.html | np slide 10 (We Do 2) | 2 unfinished | Choice card 11 has no dot pattern while 9 and 10 do (looks unfinished). | Add a 2-frame dot pattern for 11 or drop dots from all three. | cosmetic |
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
| pk-1-less | sheet Warm-up 1; slides 2, 3 | hand showing 4 fingers (thumb folded) |
| pk-1-less | sheet Exit 1; slide 15; np slide 15 | open hand showing 5 (4 fingers and thumb) |
| pk-add-more | slide 7 (I Do 1) | two drawn hands: one showing 5, one showing 2 (adding 2 more to 5) |

## Lessons checked

6 of 110 lessons checked by eye.

| Lesson | Images viewed | Faults |
|---|---|---|
| pk-1-less | 13 | 4 |
| pk-1-more | 12 | 4 |
| pk-3-d-shapes-in-the-environment | 13 | 8 |
| pk-add-more | 13 | 5 |
| pk-bonds-to-10-3-parts | 11 | 5 |
| pk-build-numbers-beyond-10-10-13 | 11 | 6 |
