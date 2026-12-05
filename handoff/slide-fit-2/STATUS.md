# slide-fit-2: STATUS (job 1b part 2, 5 Dec)

Branch `slide-fit-2` (from origin/main, origin/main merged in at b7204a0e4). Head: the commit that adds this file
(`git log -1 origin/slide-fit-2`). All changes are in the player (no re-render): `lessons/player/player.js`,
`probsteps.js`, `guide3.js`, `guide3.css`, and `lessons/_kit/handoff/team/tests/probsteps_test.js`.

## 1. (b) Lesson slide pictures: beside the words (player.js `fillOne`)
One-problem slides (I Do, We Do, You Do one at a time) now use part 1's `fillSide`: a square or tall picture (grid,
clock, array, shapes; width under 1.7x its height) goes words left, picture right, full height, up to 66% of the width,
when that makes the picture at least 10% bigger and the words stay at 0.75x or more. Wide strips (number lines, bars, two
clocks side by side) stay stacked at the full width. The fill area now keeps clear of the Steps / Regenerate button column
(both sides the same, so the problem stays centered); `probsteps.js sizeOwn` fills again when that column comes or moves.

Re-audit: part 1's audit script, lesson slides and You Do rows only, every lesson, 1366 x 768 and 1920 x 1080
(`slide_hits_after.csv`, every hit). Before = part 1's `hits.csv` (same rules).

| Lesson slides | Before | After |
|---|---|---|
| a: words or picture under the Steps button | 36 | **0** |
| a: words past the card edge | 156 | 122 (G1 26, G2 10, G3 28, G4 30, G5 28) |
| a: picture past the card edge | 14 | 18 |
| a: answer box past the card edge | 10 | 10 |
| b: picture under the words (could sit beside them) | 2,724 | **524** |
| b: picture under 40% of the card | 11,166 | 13,278 |
| b total | 13,890 | 13,802 |

Read the (b) rows together: 2,200 pictures moved from "under the words" to beside them, and many of those are still under
40% of the slide. 40% of the slide is out of reach for a square picture beside the words (the slide below the bar is about
2 : 1; a square picture the full height is about 38%), and for any wide strip (a number line at the full width is 25 to
35%). Same-slide comparison on a sample (every 12th lesson, 77 lessons, 1,704 slides with a picture, both screens):
336 pictures bigger, **0 smaller**; mean picture area 34.2% -> 36.2%; beside the words 108 -> 444; "neither 80% of the
height nor 80% of the width" 736 -> 520. By type: grids 26.5% -> 32.0%, arrays and counters 33.3% -> 35.8%, shapes
31.6% -> 35.2%; number lines and coordinate planes unchanged (already full width / their own grid layout).

## 2. PK4, K, G1, G2: Concrete/visual access on by default (guide3.js)
In the guide panel the problem's support card (Concrete (hands-on), Visual, their tool buttons) now shows with each
problem, under Supports, instead of folded under More help. A close button (✕) on the card turns it off on this device
(`awsajPlayer:cvGuide`, a note says Settings brings it back); Settings (A+ sheet and the classic dock menu) has a
"Concrete/visual access in the Guide" switch. G3 to G5 unchanged. The printed teacher wording already includes the cards
by default (`printTw` switches all on), so nothing changed there.

## 3. (c) Steps on the card's own picture (probsteps.js `pic` visual)
A problem whose steps had no number picture now plays on a copy of the card's picture. `picOf` finds the objects in it
(shapes that overlap are one object: a plate and its candies, a box and its word; when there are many small pieces,
touching pieces of one colour join: a rod, a chart column; empty chart cells and axis numbers are left out), with their
shape name, colour, label and the things on them. `picActs` reads each step:
- "Count ..." numbers the objects one by one under each (2, 4, 6 for "count in 2s"; only the rods, cubes, flats, a shape
  or a colour when the step names one; the things on one plate when there is one object). The numbers never disagree with
  the step: "Count the gaps: 5" over 3 objects outlines them instead.
- "Circle / Find / Point to / Choose ..." rings the object named: its word or number ("three", "5", "B"), its shape or
  sides ("the square", "4 straight sides, all the same"), its colour ("a red button", "Yellow: 11"), the tallest /
  longest / most, the top / bottom / left / right set, "both" (the last ones ringed), "one has 3" (the plate with 3).
- "Look / Read / Name each" outlines every object (with the shape's name under it for "Name").
- The last step rings the answer green, or writes it in a green box under the picture.
It is used before the plain-box fallback, for "how many" when the picture has that many objects, and for an equation
that would otherwise be plain boxes (scales, number lines, loops).

Re-audit (every lesson, 1366, Steps opened on every problem whose card has a picture: 11,786 problems, 0 errors):
**steps with plain number boxes 5,649 -> 293** (PK4 12, K 44, G1 24, G2 51, G3 41, G4 70, G5 51; 180 chips, 113 eq).
5,723 problems now play on the card's picture (PK4 1,504, K 1,191, G1 833, G2 723, G3 667, G4 446, G5 359).
Every one left: `steps_left.csv`.

probsteps_test: 20 new checks (K "Count each plate" 1 to 4 under the plates then the plate with 3 ringed; K "Circle the
square" ringed gold then green; K "Circle the word for 3"; PK "Find a red button"; no picture problem in those lessons
falls back to boxes).

## What is left
1. (c) 293 steps with plain boxes (`steps_left.csv`): "Find the rule / Count on in 5s / Fill the empty boxes" sequences
   (the boxes are the picture, no object to light), "Draw ..." steps (a line, marks, a shape to draw: nothing on the card
   yet to point at), multiplication and division with an array or base-ten picture (G3 to G5 "Multiply ...": the column
   or groups visual would be better than the picture), pictures with more than 30 pieces after joining (dot grids,
   geoboards), and images (img, not svg).
2. (c) The picture visual is general, so some steps light nothing (the picture stays, muted rings of the step before):
   "Write 4.", "Line them up.", "Match them, one with one." A next pass could draw the matching lines, the empty box
   filled, and number lines read from the card (hop to the mark named).
3. (b) The 40% rule: no layout reaches it for wide strips or for square pictures beside words; the rule may want to be
   "the picture fills the height (beside) or the width (stacked)". Warm-up / check / exit boxes (part 1 next step 3) and
   papers (step 4) not touched here (the papers are the other session's).
4. (a) Lesson slides: 122 words past the edge (mostly You Do list rows with long words, part 1 item 5), 18 pictures,
   10 answer boxes.
5. The Concrete/visual card is long (tools, Concrete, Visual, Teacher words): on a 768 px screen it starts below Say /
   Ask / Look for and Supports, so the teacher scrolls the guide to see it.

## Tests (on the merge with origin/main)
| Test | Result |
|---|---|
| menus | 110 passed, 0 failed |
| lessonlist | 3057 passed, 0 failed |
| paper_player | 134 passed, 0 failed |
| papers_land | 7880 passed, 0 failed |
| home | 167 passed, 0 failed |
| guide_tabs | 660 passed, 0 failed |
| probsteps | 228 passed, 0 failed (20 new) |
| fullscreen_link | 77 passed, 0 failed |
| station_timer | 87 passed, 0 failed |
| regen_buttons | 110 passed, 0 failed |
| check_guide3 | 935 lessons, 20,867 slides: 0 failures |
| escape_scan | 4,228 pages: 0 failed |
| publish --check | OK (cloudflare 16,051 of 19,000 files; pages 0.873 GB) |

probsteps was run again after the last probsteps.js change: 228 passed, 0 failed.

## Screenshots (1366 x 768 unless named, deviceScaleFactor 2)
- Lesson slides, before / after: `b1-grid-g1-draw-2d-shapes-slide10-before.png` / `-after.png` (+ `-after-1920.png`),
  `b2-clock-g1-hours-in-a-day-slide8-before.png` / `-after.png`, `b3-numberline-k-the-number-line-slide9-before.png` /
  `-after.png` (a wide strip: stays stacked at the full width, unchanged).
- PK4 guide panel, Concrete/visual on: `c1-pk4-guide-concrete-visual-on.png` (the card with its close button),
  `c2-pk4-guide-top.png` (the top of the panel on the same slide).
- Steps on the picture, each step: `d1-steps-pk-compare-amounts-warm1-step1..3.png` (PK: touch each dot, count 1, 2,
  there are 2), `d2-steps-k-add-equal-groups-wedo3-step1..3.png` (K: count the plates 1 to 4, the plate with 3, Circle
  False), `d3-steps-k-1-less-warm1-step1..3.png` (K: look at the 3 shapes, 4 straight sides all the same, circle the
  square in green).

## Questions for Tim
1. The 40% picture rule cannot be met by a square picture beside the words or by a number line at the full width. Change
   it to "the picture fills the slide's height (beside the words) or its width (under them)"?
   Recommendation: yes; then (b) on lesson slides is mostly about the 524 still under the words.
2. The Concrete/visual card for PK4 to G2 sits under Supports and needs a scroll on a 1366 x 768 screen. Show only the
   Concrete and Visual lines (hide Teacher words and the tool rows in that card), so it fits without scrolling?
   Recommendation: yes.
3. Steps on the picture light only what the step names; steps like "Write 4." or "Line them up." show the picture with the
   last step's ring muted. Good enough for now, or draw those too (the box filled, matching lines)?
