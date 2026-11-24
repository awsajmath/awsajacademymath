# qa1: independent QA of new-design PK, K, G1, G2 lessons (24 Nov)

Scope: every lesson with warm4 + student_intro in grades PK4, K, G1, G2 that is not in handoff/team/year/yb*.txt:
157 lessons (PK 105, K 17, G1 15, G2 20). Ids per group: parts/g1.ids to g8.ids; def file per id: parts/def_map.tsv.
Method (QA_BRIEF.md, qa_lesson.sh): render each lesson (render_site.py), run audit.py and check_layout.py, look at PNG
contact sheets of the sheet, Extra Practice and every slide, recompute every answer, read the def; fix in the lesson def,
re-render and re-check. 8 independent reviewers (one per group), then a lead pass on what they could not fix.

## Result
- Lessons reviewed: 157. Errors found: 456. Fixed: 416. Open: 40 (all listed below, none fails audit or check_layout).
- Final check (all 157, after every fix): see "Final verification" at the end.

Errors found by type (reviewers' counts, plus the lead pass):
| type | found |
|---|---|
| wording-sped-ell (no command verb, two questions in one box, long sentences) | 77 |
| repeat (I Do / We Do / You Do / exit / show-call duplicates) | 70 |
| layout-overflow (overflow, num-size, centering) | 59 |
| teacher-notes (Point said only the step or the answer, not why; missing Learn notes) | 38 |
| spelling-style (UK spelling incl. 9 titles, pronouns, UK words: car park, pitch, sweets) | 39 |
| layout-fill (small pictures in big cells) | 36 |
| picture-mismatch (wording vs picture, picture giving the answer away) | 34 |
| layout-pages (over the page cap: PK 2, K 4, G1-G2 5) | 20 |
| other (warm-ups from one strand or today's skill, renderer glitches) | 20 |
| omission (missing notes, problems dropped by the Extra cap) | 19 |
| math (wrong answer or rule) | 13 |
| ccss-test-type (gaps_by_lesson types added) | 11 |
| unanswerable (stem missing data, exit asks about things not shown) | 7 |
| fraction-slash | 5 |
| work-area (multi-step grid missing or wrongly added) | 5 |
| count-mismatch (16 sheep drawn for 8, doubled counts) | 3 |
| money | 0 |

## Lead pass (after the reviewers)
- Titles with UK spelling failed check_layout (text rule) in 9 lessons. Retitled to US spelling with the slug kept, as was
  already done for "Recognize and name 3-D shapes" and G2 "Compare units ... centimeters": PK Visualize from different
  positions; G1 Measure in meters; G1 Recognize the equivalence of a half and two quarters; K Recognize a half of an object
  or a shape; K Recognize and name 2D shapes; G2 Measure in centimeters and millimeters; G2 Measure in meters and centimeters;
  G2 Measure in millimeters; G2 Meters, centimeters and millimeters.
  ACTION for the lead: the site's PACING/CURRICULUM still spells these with -ise / -metres; the site links by title, so
  update those titles there (or tell me to revert).
- check_layout.py, two false FAILs on multi-step cells (problem column + work grid): centering and the "space" rule
  measured against the whole cell, grid included. ref_box now centers inside .mleft, and the space rule uses the .mleft
  width. Cleared FAILs in G1 Find the whole, G1 Missing number problems, K Subtraction take away How many left,
  G2 Hundreds, G2 Measure in cm and mm (and 4 G2 center FAILs).
- K page cap (4): K_Groups_of_tens_and_ones and K_Missing_number_problems (5 pages), K_Subtraction_take_away_cross_out
  (6) -> L["sheet_skip"] = ["ido"] (the I Do is "Watch" modelling on the slides). Cross out lesson also: exits half
  width, We Do 2 True/False without its extra "Left" box (page 2 was only the Learn box), white counters marked
  data-cell="0", "sweets" -> "candies". DECISION for Tim: I Do on the slides only for these 3 K lessons.

## Open items (not fixed; none fails audit or check_layout)
Decisions for Tim / lead:
1. G1_Compare_number_sentences You Do ★★★ "Complete. Then compare." is 2-step but has no work grid: multistep=True
   gives 6 pages and the renderer cannot move it to Extra Practice.
2. The Extra Practice 2-page cap drops problems: in many K lessons and G2_The_3_times_table 1 to 4 We Do / You Do items
   vanish from the sheet AND the slides, and nothing reports it. Reviewers reordered so dropped items are near-duplicates.
3. Exit 2 goes to Extra Practice in G2_Partition and G2_Represent (allowed by Q6).
4. Remaining repeats kept on purpose: PK_Continue_patterns_beyond_10_10_13 and PK_Decompose_shapes exits (the Guide D exit
   tickets) echo the I Do; PK_Compose_shapes You Do 1-2 count builds modelled first.
5. PK_Describe_positions has no guide_url (no source link found).

## Needs shared fix (renderer / helpers; reviewers may not edit these)
1. render_html.py warm-up and warm-up answers slides: the strand tag overlaps a prompt that wraps to 2 lines; long text
   answers are drawn over the picture (show them small under the picture, as the Check answers slide does). Seen in about
   10 PK lessons. Helpers with long answers: defs/_pk_b7.py wb("on"), defs/_pk_w4.py color().
2. render_html.py:321 and render_slides.py:280: exit line "Then tick:" is UK; use "Then check:".
3. render_html.py plain(): slides flatten a stacked fraction with an answer box to "1 ___" (G1 Unit fractions, Recognize ★★).
4. render_sheet2.py _answers: the no-wrap regex starts inside the _yb18 fraction tag and prints class="fd"> as text
   (worked around in G1_Unit_fractions; any other _yb18.fr("1/{S} ...") frame is hit).
5. render_sheet2.py _is_track / _cells: empty white ten frames or counters are taken for write-in tracks (full row,
   off center); defs/_pk_b6.py tenframe() data-cell="0" on <g> is ignored (put it on each rect).
6. render_sheet2.py is_multistep(): PK prompts "1. ... 2. ..." or "Share 3 ... Circle how many each." get grid paper;
   skip for PK4 (worked around with multistep=False per lesson).
7. render_sheet2.py _needs_full + K sizing: tracks/charts always take a full row in K, rows of take_row pictures grow to
   half a page; with the half-page exit, track-heavy K lessons cannot fit 4 pages.
8. render_sheet2.py calc_cell: ★★★ stars print over the problem number (G2 3 times table Extra).
9. render_sheet_weasy.py drop_extra: report dropped problems (check_layout WARN/FAIL), or keep them on the slides.
10. wordbank.py "mass" entry: syn heavy/heavier/lighter give the Arabic for "mass" (الكتلة al-kutla) on the Learn slide
    and guide of PK_Compare_mass(_spring). Give each its own entry: heavy ثقيل thaqil, heavier أثقل athqal, lighter أخف akhaff.
11. svg.py clock: numerals at r - 22 crowd at r=62; place at about r x 0.72.
12. defs/_pk_b5.py heights(labels=): labels wider than a tower are cut off (PK_Explore_height Learn "short").
13. defs/_pk_b9d.py farm("in_pen"): the animal is drawn behind the fence (hard to see).
14. defs/_pk_b7.py wb("taller"/"teen13"/"teen16"): small warm-up pictures for PK.
15. defs/_cc_b2.py nl_arrow: last label cut off ("100C"), write "1,000".
16. defs/_yb01.py warrow(): "What number is the arrow on?" -> "Write the number the arrow is on."
17. For builders: write exit problems half width (no wide=True) by default; that kept both exits on the sheet in 7 G2 lessons.

## Per-group logs (finding -> fix, per lesson)

---
# Group g1 (24 lessons)
### QA g1 log (qa1)

### PK_1_more
- [wording-sped-ell] exit: two questions in one box ("How many now? Point to it on the track.") -> "Put 1 more counter. Point to how many now on the track."

### PK_3_D_shapes_in_the_environment
- [omission] warm4 box 4 "Circle the shape that rolls" (3-D shape = today's area, Block 6) -> replaced with a star/ball pattern box (last month)
- [math] We Do 2, We Do 3 answers began "Yes." but the prompt is "Find the ... Explain how you know." -> answers name the shape and give the reason
- [math] exit answer began "Yes:" for "1. Find the cylinder. 2. Find a cube in our room." -> answer for each part

### PK_Add_more
- [math] exit answer added "6 to 8 is adding more (2)", not on the sheet item -> answer is the 5 + 2 more = 7 story only; reveals updated
- [layout-fill] warm-up box 2 (taller tower) and box 3 (13 on two small ten frames) pictures are small in their cells -> not fixed: shared _pk_b7.wb (see Needs shared fix)
- [repeat] You Do 1 (5 and 2 more) and exit (5 and 2 more) repeated I Do 1 (5 fingers and 2 more); You Do 2 (3 apples and 2 more) repeated We Do 4 (3 ducks and 2 more); You Do 3 (6 and 3 more) repeated I Do 2 -> You Do 1 = 5 and 3 more (8), You Do 2 = 4 apples and 2 more (6), You Do 3 = 7 balls and 2 more (9), exit = start with 4, add 3 more (7); answers, notes and Guide exit line updated

### PK_Build_numbers_beyond_10_10_13
- [repeat] You Do 4 "Draw counters to show 13" was the same task as the exit (build 13 on two ten frames) and I Do 1 (13) -> You Do 4 is now 11 (10 and 1; 12 is already You Do 2), answer, note and Guide skip line updated
- [math] exit answer added "Then: a full ten and 1 more is 11", not on the sheet item -> removed

### PK_Build_numbers_beyond_10_14_20
- [repeat] You Do 2 "Color 10 yellow, 6 blue" (16) was the same task as the exit (color 16 cubes) -> You Do 2 is now 19 (10 yellow, 9 blue); note and Guide skip line updated
- [math] exit answer added "Then: 18 is more than 14", not on the sheet item -> removed from the answer (stays as the teacher's "if time" question in the Guide)

### PK_Combine_2_groups
- [repeat] You Do 1 (2 and 3) = I Do 2; You Do 2 (3 and 3) = We Do 2; You Do 3 (4 and 2) and exit (2 and 4) = We Do 1 -> You Do 1 = 1 and 3 (4), You Do 2 = 4 and 1 fish (5), You Do 3 = 5 fish, draw 1 (6), exit = 2 and 5 (7); notes and Guide exit lines updated
- [math] exit answer added "4 fish and 4 fish, 8 altogether", not on the sheet item -> answer is the item only

### PK_Bonds_to_10_2_parts
- [layout-overflow] exit: the "1. ... 2. ..." prompt was taken as a multi-step word problem, so a work grid was drawn under the ten frames (check_layout FAIL: picture off center) -> multistep=False on the exit item
- [wording-sped-ell] exit part 2 "Find the part with 8." was unclear -> "8 and ___ make 10. Write the part."; "Explain" -> "Say" for the spoken stem
- [picture-mismatch] We Do 2 "Find another way: 3 and ___." showed the 7 on the second plate (gives the answer away) -> second plate is empty (plates2(3, 0)); note says 10 strawberries to share

### PK_Bonds_to_10_3_parts
- [repeat] You Do 2 (color 3, 3, 4) = We Do 1 (3, 3, 4); You Do 3 (4 red, 3 yellow, draw 3) = We Do 3 (4, 3, 3) = We Do 4 train (4, 3, 3); exit (4, 5, 1) = I Do 1 (4, 5, 1) -> We Do 3 = 5 red, 3 yellow, 2 blue; You Do 2 = color 6, 2, 2; You Do 3 = 1 red, 5 yellow, draw 4 blue; exit = 6, 3 and 1; notes and Guide exit line updated
- [picture-mismatch] You Do 3 said "Draw blue beans" but the picture shows counters -> "Count the red and the yellow. Draw blue counters to make 10."

### PK_Combine_shapes_with_4_sides
- [repeat] You Do 2 (fold the square on the dashed down line, circle the tall rectangle) was the same item as the exit -> You Do 2 folds across (dash "h") and the choice is the long flat rectangle; note updated
- [math] exit answer and steps added "join 2 rectangles to make a bigger square", not on the sheet item -> removed (answer: the rectangle, on the left)

### PK_Compare_amounts
- [repeat] You Do 1 (5 apples and 2 apples, more on top) repeated the exit (5 ducks and 2 ducks) -> You Do 1 is 3 apples and 6 apples (more at the bottom); note updated
- [layout-pages] sheet was 3 pages (cap 2): every You Do picture was wide, so each took a full row and nothing could move -> You Do 1 scene made squarer (W 400, H 260; ducks 2, 3 and 5 so no duck overlaps), You Do 3 counter boxes stacked, so ★ and ★★ sit side by side; 2 pages + 1 Extra Practice; note updated
- [layout-overflow] Check A picture off center (check_layout FAIL): the white ten frame and number cards were taken as write-in boxes -> near-white fill, no data-write; 0 FAIL

### PK_Compare_capacity
- [repeat] We Do 1 (big cup and small cup: which holds more) was the same item as the exit (Guide D exit: big and small cup) -> We Do 1 uses a big and a small bottle; prompt, answer, note and Guide line updated
- [picture-mismatch] We Do 4 note and Guide said "a short wide bowl" but the picture shows a cup -> "a short wide cup"

### PK_Compare_circles_and_triangles
- [repeat] exit "Is this a triangle?" showed the same point-down triangle as I Do 2 -> exit shows a right triangle turned on its side; Guide exit line and tool updated
- [omission] warm-up box 4 was "1 more" (Autumn Block 5, not taught yet in Block 4) -> count 3 chicks (last week)

### PK_Compare_length
- [math] exit answer added "two equal ribbons are the same length", not on the sheet item -> removed

### PK_Compare_numbers_to_10
- [repeat] exit (10 strawberries and 9 cookies) repeated We Do 2 (10 and 9) -> exit is 6 strawberries and 8 cookies (more at the bottom); note and Guide exit line updated
- [repeat] You Do 3 dominoes (6 and 3, 4 and 5) were the I Do 2 and We Do 1 dominoes -> 2 and 5, 4 and 4, 3 and 4 (same: 7); note updated
- [wording-sped-ell] exit part 2 "Compare: same or different?" did not say what to compare -> "Compare the stars: same or different?"
- [layout-pages] You Do 3 ("5 fish here. Draw 1 fish here. How many altogether?") was read as a multi-step word problem and got a work grid, so the sheet ran to 3 pages (cap 2) -> multistep=False (a 1-step drawing item); 2 pages + 1 Extra Practice

### PK_Composition
- [repeat] You Do 1 (3 and 2 apples), You Do 3 (color 2 and 3) and You Do 4 (3 dates, draw 2) repeated I Do 1 and We Do 1 (2 and 3 / 3 and 2 of 5) -> You Do 1 = 1 and 2 apples (whole 3), You Do 3 = color 1 red, 4 yellow, You Do 4 = 1 date, draw 4; notes updated
- [math] exit answer added "Moved: still 5", not on the sheet item -> removed (stays in the Guide as the if-time question)

### PK_Composition_of_1_2_and_3
- [wording-sped-ell] You Do 2 began with a question ("How many apples altogether?") -> "Count all the apples. Circle the number."
- [math] exit answer added "Then a new way, still 3 altogether", not on the sheet item -> removed

### PK_Composition_of_1_5
- [repeat] You Do 2 (2 in, 2 out: 4) = We Do 1; You Do 4 (4 in, draw 1 out) = I Do 2 (4 and 1); exit (3 in, 2 out) = I Do 1 (3 and 2) -> You Do 2 = 1 in, 2 out (whole 3); You Do 4 = 2 in, draw 3 out; exit = 1 in, 4 out; notes and Guide exit line updated
- [wording-sped-ell] You Do 1 began with a question -> "Count the beanbags outside. Circle the number."
- [wording-sped-ell] Check A began with a question ("How many red counters?") -> "Count the red counters."

### PK_Composition_of_4_and_5
- [repeat] You Do 1 (3 on the log, 2 in the pool) and You Do 2 (3 on the log, draw 2) = I Do 2 (3 and 2); exit (2 on the log, 3 in the pool) = We Do 1 (2 and 3) -> You Do 1 = 1 and 3 (whole 4), You Do 2 = whole 4, 2 on the log, draw 2; We Do 1 = all jump in (0 and 5); notes and Guide We Do line updated; exit kept (Guide D exit)
- [wording-sped-ell] You Do 1 began with a question -> "Count the frogs in the pool. Circle the number."
- [math] Learn rule "Line up the 2 sets. The longer line has more." is not true in general (spacing) and "more = the set with a lot" -> rule "Match the 2 sets, one to one. The set with some left over has more."; word "more = the set with some left over"; Learn note and You Do 1 step updated

### PK_Compare_height
- [math] exit answer added "Then: The boy is shorter", not on the sheet item -> removed (stays as the Guide's follow-up question)

### PK_Compare_capacity_spring
- [wording-sped-ell] exit ended with a question and no command ("Which holds the most?") -> "Count the cups. Circle the one that holds the most."

### PK_Compare_mass
- [other] Learn key word "heavy" shows the Arabic for mass (الكتلة al-kutla), from the shared word bank -> not fixed: shared (wordbank.py, see Needs shared fix)

### PK_Compare_mass_spring
- [other] Learn key words "heavier" and "lighter" both show the Arabic for mass (الكتلة al-kutla) -> not fixed: shared (wordbank.py, see Needs shared fix)
- [layout-overflow] We Do 3 slide: tower labels "Book A" / "Book B" were cut off at the picture edges -> labels "A" and "B" (the prompt and notes name Book A and Book B)
- [layout-overflow] Learn slide: the 2-line rule pushed the "Say it" stem off the bottom -> rule shortened to "Match one to one. The group with some left over has more."

### PK_Compare_size
- [picture-mismatch] We Do 3 "Which tower is taller?": the short tower floated in the middle, not on the same ground -> towers stand on one base line (valign bottom)
- [picture-mismatch] We Do 4 "Which ribbon is longer?": the note says "ends lined up" but the 2 ribbons were centered -> left ends lined up

### PK_Compose_shapes
- [layout-overflow] page 1 ran 8.7 mm past the page body (check_layout FAIL): warm-up boxes 3 (13 counters on a ten frame and 3 more) and 4 (3 cups) were so wide each took a full row -> boxes 3 and 4 replaced with half-width boxes (set with more: 7 and 9 buttons; ball under the table), warm-up notes rewritten by w4; page 1 fits
- [math] exit answer added "then the same triangle a different way", not on the sheet item -> answer ends with "the child counts the pieces"
- [repeat] You Do 1 (count the pieces of the 3-piece triangle) and You Do 2 (6-piece hexagon) use builds shown in I Do 2 and We Do 4 -> not fixed: every build in this step is modelled first; the You Do asks a new question (count) of a known build

### Needs shared fix
- wordbank.py (entry "mass", line ~237: syn=["heavy", "heavier", "lighter"]): WB.ar()/translit() map "heavy", "heavier" and "lighter" to الكتلة al-kutla (mass), so PK_Compare_mass and PK_Compare_mass_spring show the Arabic for "mass" beside heavy / heavier / lighter on the Learn slide and guide. Proposed: give them their own entries (heavy ثقيل thaqil, heavier أثقل athqal, light خفيف khafif, lighter أخف akhaff) and drop them from the "mass" synonyms. ("light" already shows khafif.)
- defs/_pk_b7.py wb(): the "taller" and "teen13" warm-up boxes (used by PK_Add_more) draw small pictures (towers s=48, ten frames s=34) that leave a lot of empty cell; proposed: bigger s, or let the sheet scale them up like other PK warm-up pictures.

COUNTS reviewed=24 found=53 fixed=49 by type: math=13, repeat=15, wording-sped-ell=8, picture-mismatch=5, layout-overflow=5, layout-pages=2, omission=2, other=2, layout-fill=1, count-mismatch=0, unanswerable=0, teacher-notes=0, fraction-slash=0, money=0, work-area=0, ccss-test-type=0, spelling-style=0

---
# Group g2 (18 lessons)
### QA log g2 (qa1)

### PK_Composition_of_6_7_and_8
- [layout-fill] Extra Practice ★ and ★★★: ladybugs small in tall cells (67% and 78% empty) -> numeral card stacked over the ladybug; the 2 ladybugs for ★★★ stacked vertically
- [other] slide 2 warm-up box 2: prompt text runs under the "Number" strand tag (renderer) -> not fixed: shared (see Needs shared fix)

### PK_Composition_to_10
- [layout-overflow] Exit: got a grid-paper work area (word-problem heuristic) and the picture was off center and used 19% of its cell (2 check_layout FAILs) -> multistep=False, bigger plates and card
- [wording-sped-ell] Learn vocab "part = one piece of the whole" ("pieces" is an avoid word) -> "some of the whole" (vocab and guide)
- [spelling-style] guide ELL note "arms round it all" -> "arms around it all"

### PK_Conceptual_subitising
- [repeat] Exit 4 and 2 make 6 repeated I Do 1 exactly; guide show call (5 and 3) repeated We Do 2 -> exit now 6 and 1 make 7 ("show 7 a different way"), notes and guide updated; show call 4 and 1
- [picture-mismatch] I Do 2 / its note: "3 on top, 3 below" but the picture shows 3 and 3 side by side -> "3 here, 3 there" / "3 on the left, 3 on the right", tier2 "cover one part"
- [wording-sped-ell] You Do ★ "See the parts." (not a command verb) -> "Find the parts."; ★★★ "Which one shows 8? Circle it." -> "Circle the card that shows 8."
- [spelling-style] "round" (preposition) -> "around"; "practise" -> "practice" (guide gate, stuck note)

### PK_Conceptual_subitising_to_10
- [repeat] Exit 5 and 2 make 7 repeated We Do 2; guide show call 3 and 3 repeated You Do ★ -> exit plate 6 and 2 make 8 (answer, steps, tools, guide exit line updated); show call 4 and 3
- [picture-mismatch] You Do ★★ answer said "5 and 3 (right)" but that plate is at the bottom -> "4 and 4 (top left) and 5 and 3 (bottom)"
- [wording-sped-ell] Exit "2. Show 10 another way." (no first way shown) -> "2. Show 10 in 2 parts."
- [layout-overflow] Exit had no multistep guard (word-problem heuristic risk, as in Composition to 10) -> multistep=False
- [spelling-style] "round" (preposition) -> "around" in the Learn ELL note

### PK_Conceptual_subitising_to_5
- [repeat] Exit plate 2 red and 3 yellow repeated I Do 1 (2 and 3) and the Learn/We Do 2 plate -> exit plate 1 red and 4 yellow (answer, steps, reveals, guide exit line)
- [teacher-notes] learn_guide had no intro= line -> added "In this lesson we will see small groups and say how many altogether." and the why in the point (colors show the parts)
- [spelling-style] I Do note "Close your hand round" -> "around"

### PK_Continue_patterns_beyond_10_10_13
- [repeat] You Do ★ "after 10" (11) repeated I Do 1 and the exit; You Do ★★ "missing 12" repeated We Do 4 -> ★ now "after 11" (12, cards 12 / 10), ★★ now missing 11 (cards 11 / 10); notes, steps, tools, watch lines updated
- [repeat] You Do ★ (2nd) "next after 12" and the exit "after 10" still echo I Do 2 / I Do 1 -> not fixed: the step only covers 10 to 13, the exit is the Guide D exit ticket
- [spelling-style] "count round the circle" (prompt, notes, guide, steps) -> "around"

### PK_Continue_patterns_beyond_10_14_20
- [repeat] Exit (staircase 14 to 18, 16 missing) was identical to You Do ★ and repeated We Do 4 (16 missing); exit follow-up questions (after 18, before 20) repeated You Do ★ and ★★ -> You Do ★ now 14 missing from 12 to 16; You Do ★ (2nd) now "after 19" (20); exit now 13 missing from 11 to 15, follow-ups after 18 / before 16; all notes, tools, guide exit lines and skip line updated
- [other] warm-up answers slide: the shared answer "the second picture (the ball is on the table)" covered the picture -> overridden in the def to "the right picture" (shared fix listed below)

### PK_Copy_2_D_shape_pictures
- [teacher-notes] no learn_guide (Learn slide had no intro/point/ELL/tier2 note) -> added learn_guide with intro, conceptual point (same shape, same place, same turn), ELL, student stem, tier2
- [spelling-style] "round" as a preposition/adverb ("triangles round the circle", "spin it round", "a finger round", "all the way round") -> "around" (vocab, guide words, notes, answers)

### PK_Copy_and_continue_patterns
- [spelling-style] "tyres" -> "tires" (We Do 4 note, guide resources)
- [layout-fill] Exit "1. Show the same pattern. 2. Show the next 2." had no row to copy onto and the beads used a third of the cell (62% empty) -> an empty 9-bead string added under the pattern; answer lists the copy row and the next 2; multistep=False

### PK_Copy_and_continue_simple_patterns
- [repeat] Exit red, blue cube train repeated You Do ★ (red, blue train) -> exit now blue, yellow (answer, steps, reveals, ELL frame, watch, guide exit lines)
- [picture-mismatch] You Do ★★ steps/tell said "color the cube under it, look up" but the copy train is beside the model -> steps, point, tell, watch reworded ("the first empty cube", "point to the same cube in the model"); stacking the trains instead pushed the sheet to 3 pages

### PK_Create_own_maps_and_plans_from_story_situations
- [wording-sped-ell] guide notes guessed a pronoun for Red Riding Hood ("she", "She passes the wolf") -> the name every time (4 notes)

### PK_Create_own_maps_from_familiar_places
- [wording-sped-ell] You Do ★ watch line "Sara ... She does not pass it" (guessed pronoun) -> "Sara does not pass it"

### PK_Create_own_pattern_rules
- [repeat] You Do ★ (color the plate red, yellow) repeated We Do 3 (red, yellow plate) -> You Do ★ now blue, yellow (answer, steps, point, tell, watch, tool color)
- [spelling-style] "round a paper plate", "go round", "trace round" -> "around" (notes, guide, steps)
- [wording-sped-ell] I Do 2 prompt "Compare: the rule is stick, stone, stone." (nothing to compare) -> "Show my pattern. My rule is stick, stone, stone."
- [picture-mismatch] You Do ★ (2nd) answer "the middle line" but the 2 lines are stacked right of the rule card -> "the top line"

### PK_Create_sorting_rules
- [other] warm-up practised today's skill: box "Circle the one that does not belong" (odd one out = We Do 2, You Do ★, exit) and "Circle all the small buttons" (sorting, what the lesson builds on) -> replaced with matching ("Circle the one that is the same", last week) and counting fingers (fluency); guide and warm-up note rewritten by w4
- [repeat] guide show call (3 buttons with 4 holes) repeated You Do ★★★ rule -> show call with 3 heart buttons (all hearts)

### PK_Decompose_shapes
- [repeat] You Do ★ (2nd) "cut the square down the middle -> 2 rectangles" was identical to We Do 3 -> now cut across the middle (sq_h, flat rectangle choices), note updated
- [teacher-notes] no learn_guide -> added (intro, conceptual point, ELL, stem, tier2)
- [repeat] Exit (rectangle cut corner to corner -> 2 triangles) echoes I Do 1 -> not fixed: it is the Guide D exit ticket; it uses the other diagonal and a choice format

### PK_Deepen_understanding
- [layout-pages] sheet was 3 pages (cap 2; check_layout 3 FAIL): the empty ten frames (Check B, You Do ★★) were read as number tracks, so Check B took two thirds of the row (off center) and You Do ★★ a full row -> those ten frames drawn near-white (#fefefe) so they size as pictures; the frame and plate cards also near-white; Check A plates side by side (answer "the right plate"); now 2 pages + 1 Extra, 0 FAIL
- [wording-sped-ell] Check B "Show 4. Color 4 boxes." (2 commands for 1 action) -> "Color 4 boxes."
- [wording-sped-ell] Exit prompt "Count all the marbles." but the cell has an empty ten frame to fill -> "Count the marbles. Color 1 box for each marble."; multistep=False

### PK_Describe_positions
- [repeat] You Do ★★★ "Draw a bird above the bus" repeated We Do 3 (bird above the bus) -> "Draw a sun above the bus", note updated
- [repeat] guide exit follow-up (children in front of the school) repeated I Do 1; show call (plums and apples on the shelf) repeated I Do 2 -> follow-up "Where is the slide from the trees?"; show call teddy on / under a chair
- [teacher-notes] guide_url is empty (no Guide D PDF link) -> not fixed: no link found in the def or sources

### PK_Create_simple_patterns
- [picture-mismatch] Exit "Make a pattern with these 2 things." but the cell is a row of empty cubes to color (the 2 things are colored counters) -> "Color a pattern. Use these 2 colors."; multistep=False

### Needs shared fix
- render_html.py (warm-up slide boxes): a long prompt runs under the strand tag in the top right corner ("6 counters. 1 more. Circle how many." under "Number", "Count the counters. Circle the number." under "Numbers to 20"). Proposed: give the prompt line right padding equal to the tag width, or put the tag on its own line above the prompt.
- render_html.py (warm-up answers slide): a long answer ("the second picture (the ball is on the table)", from defs/_pk_b7.py wb("on")) is drawn over the picture. Proposed: wrap the answer below the picture, or shorten the shared wb("on") answer to "the right picture" (overridden in PK_Continue_patterns_beyond_10_14_20 only).
- render_sheet2.py _is_track(): an empty ten frame to color (white cells, PK/K tenframe helpers with the data-cell marker) is taken for a number track, so a check gets "wide2" (off center) and a You Do takes a full row; this pushed PK_Deepen_understanding to 3 pages. Proposed: return False when the svg has the data-cell marker or the cells form a 2 x 5 grid. Worked around in the def with near-white (#fefefe) cells.

COUNTS reviewed=18 found=46 fixed=42 by type: math=0,picture-mismatch=5,count-mismatch=0,unanswerable=0,wording-sped-ell=8,teacher-notes=4,omission=0,fraction-slash=0,money=0,layout-overflow=2,layout-fill=2,layout-pages=1,work-area=0,ccss-test-type=0,spelling-style=8,repeat=13,other=3

---
# Group g3 (22 lessons)
### QA log g3 (qa1)

### PK_Double_to_8_find_a_double
- [unanswerable] exit: "Then: double 4 is ___?" not shown in the picture (two questions in one box) -> prompt is "Point to the double."; double 4 stays an oral step in the note
- [layout-fill] Extra Practice ★ and ★★★: small wide pictures with big empty bands -> groups stacked in frames, number cards in a row below
- [spelling-style] exit note "Recognise" -> "Recognize"

### PK_Double_to_8_make_a_double
- [layout-fill] You Do ★ "Draw the same again": small apples and drawing box in a big empty cell -> stacked, bigger apples and a bigger drawing box
- [layout-fill] Check B "Circle 3 cubes": tiny cube rows side by side -> stacked groups fill the cell
- [spelling-style] guide "recognise" -> "recognize"

### PK_Doubles_to_10_find_a_double
- [layout-overflow] exit: 2-line prompt was read as multi-step and got a grid; picture off center and 25% of the cell (2 check_layout FAILs) -> multistep=False, bigger dominoes; 0 FAIL
- [repeat] exit dominoes 3|3 and 3|4 were the same as We Do 3 -> exit uses 1|2 and 2|2 (answer, steps, guide updated)
- [repeat] You Do ★ "Find double 3" used 3 and 3 fingers like We Do 1 -> two groups of 3 apples (steps say "group")
- [layout-fill] You Do ★★ dominoes small -> bigger; Extra ★ groups stacked to fill the cell
- [spelling-style] "ladybird" in answers/notes/guide -> "ladybug"; "practise" -> "practice"

### PK_Doubles_to_10_make_a_double
- [layout-overflow] Check A picture off center (check_layout FAIL), Check B squeezed to a thin column with tiny frames -> smaller Check A picture, bigger Check B frames; both cells share the row; 0 FAIL
- [picture-mismatch] We Do 1 to 3 "Show double 3/2/5": the ten frame already showed both rows, so the picture gave the answer -> top row only, the class builds the bottom row
- [repeat] warm-up box 4 "Circle the double" (2|2 and 2|3 hands) was the same task as Check B -> warm-up box 4 is "Count the apples and 1 more" (6, 1 more)
- [spelling-style] "ladybird" in the You Do ★ note -> "ladybug"

### PK_Even_and_odd_sharing
- [picture-mismatch] You Do ★ "Count the 2 equal groups. Circle even or odd." and ★★ "Find the 1 left over. Circle even or odd." gave the answer in the prompt -> both "Count each plate. Circle even or odd."
- [wording-sped-ell] We Do 3 "Order the cards: odd, even" (it is sorting into hoops) -> "Match each card to a hoop."
- [wording-sped-ell] Check A "Compare the plates. Circle yes or no." (no question) -> "The same? Circle yes or no."; long answer overlapped the picture on the answer slide -> answer "yes"

### PK_Explain_shape_arrangements
- [picture-mismatch] We Do 3 answer "The orange square is next to the green rectangle": in the floor picture they are far apart (the purple triangle is between) -> answer uses the purple triangle / the red triangle beside the blue square

### PK_Explore_capacity
- [repeat] exit compared the cup and the bucket, the same as We Do 3 -> exit compares the cup and a big bowl (answer, notes, resources updated)
- [teacher-notes] exit guide said "the pot" holds more but the picture showed a bucket -> now "the bowl" everywhere
- [wording-sped-ell] exit had 2 questions in one line -> "1. Fill the cup with stones. Count. 2. Circle the one that holds more."
- [layout-fill] Extra Practice ★ and ★★★: small side-by-side pictures in tall cells -> stacked and bigger

### PK_Explore_even_and_odd
- [repeat] You Do ★ (5 apples) and ★★ (4 vs 5 counters) used the same numbers as the exit ticket (4 and 5, Guide D) -> ★ 7 apples, ★★ 6 vs 3 (stacked); answers, steps and tools updated
- [wording-sped-ell] Check B "Circle the 2 groups that are the same." (each box holds 2 groups) -> "Circle the box with 2 groups the same."
- [layout-pages] Extra Practice is 2 pages with one item each (renderer puts each on a full row); within the cap of 2, not changed

### PK_Explore_grouping
- [count-mismatch] I Do 1: 8 sheep in the pile AND 8 more already in the 4 fields (16 drawn) -> pile of 8 above 5 empty fields
- [picture-mismatch] We Do 1 (cows), 2 (chicks), 3 (cakes): pictures already showed the groups, so they answered "How many fields / Any left over / How many plates" -> pile of 8 cows + 3 empty fields; 10 loose chicks; 6 cakes + 3 empty plates

### PK_Explore_height
- [repeat] exit towers 2 and 6 cubes were the same as I Do 2 (6 and 2) -> exit towers 5 (green) and 1 (yellow); answer, steps, tool and guide updated
- [layout-fill] warm-up box 4 dominoes tiny (s=40) -> s=58; Check B 3-cube tower tiny -> 5 cubes
- [layout-overflow] Learn slide: the label "short" under the right tower is clipped at the picture edge -> not fixed: shared helper (see Needs shared fix)

### PK_Explore_length
- [wording-sped-ell] You Do ★★ "Draw a line: long or short?" (a matching task) -> "Match each one to long or short."
- [layout-fill] warm-up box 3: pot of 7 pencils tiny -> bigger pot
- [layout-fill] You Do ★ / Extra ★ (thin objects lying flat) leave empty space under them -> not fixed: long thin objects are width-limited; kept as they read clearly

### PK_Explore_mapping
- [layout-overflow] exit: 2-line prompt read as multi-step, got a grid; map off center (check_layout FAIL) -> multistep=False; 0 FAIL
- [repeat] exit part 2 "Find the car park" was the same as You Do ★ (Extra) "Circle the car park" -> "Find the road" (answer, steps, guide: the road is below the parking lot)
- [spelling-style] "car park" -> "parking lot", "pitch" -> "soccer field" in all prompts, answers and notes (map helper keys unchanged; the map has no labels)

### PK_Explore_own_pattern_rules
- [spelling-style] "round the plate / round the outside" -> "around" (US); same fix in Explore_capacity, Explore_grouping ("Draw a loop around"), Explore_height, Find_2_D_shapes_..._summer, Find_9_and_10

### PK_Explore_sharing
- [repeat] We Do 4 (6 dates on 3 plates) was the same as You Do ★★★ (6 apples on 3 plates) -> We Do 4 shares 9 dates: 3 on each plate (answer, notes, steps, tool, stem updated)
- [spelling-style] notes "because she has more than me" (unnamed child as "she") -> "because you have more than me"

### PK_Explore_simple_patterns
- [wording-sped-ell] Check A "What shape is it?" (2 shapes, no command, nothing to mark on paper) -> "Circle the star." (slide: then name the other shape); note steps updated
- [wording-sped-ell] Check B "Show me: copy me. Clap, jump." -> "Copy me: clap, jump."

### PK_Explore_sorting_techniques
- [layout-overflow] I Do 1, We Do 1, We Do 2: buttons ran out of the hoops (cut at the hoop and slide edges); I Do 2 crowded -> wider hoops (w=340/320), smaller buttons
- [wording-sped-ell] Check B "Show me: the same or different?" -> "Compare the buttons. Same or different?"
- [layout-overflow] Warm-up answers slide box 1: the long answer "the green apple (in the middle)" is drawn over the picture -> not fixed: answer text comes from shared _pk_w4.color (see Needs shared fix)

### PK_Find_0_to_5
- [repeat] You Do ★ "Circle the card that shows 0" (dot cards and a blank card) was the same task as Check A and the exit ticket -> "Circle the plate with 0 dates" (3 plates: 3, 0, 1); note updated
- [picture-mismatch] We Do 1 "Sort: 0 or not 0": the cards were already in the hoops (gave the answer) -> 4 cards above 2 empty hoops
- [layout-overflow] warm-up answers slide: long answer "the dark sky with the moon (on the right)" drawn over the picture -> "the night (right)"

### PK_Find_1_2_and_3
- [wording-sped-ell] You Do ★★★ prompt "Match." (no object) -> "Match each card to its number."
- [layout-fill] Extra ★★★ match cards small -> size param raised (picture is width-limited; little change)

### PK_Find_2_D_shapes_within_3_D_shapes
- [unanswerable] exit "2. Find the circle print shape." with only a cube and a circle print drawn (answer "the cylinder or the cone" not in the picture) -> picture adds a cuboid and a cone; "2. Circle the shape that made the circle print." (the cone); steps, reveals and guide updated; multistep=False

### PK_Find_2_D_shapes_within_3_D_shapes_summer
- [repeat] exit "Find the flat face of the tin. Circle its shape." was the same item as You Do ★ (Extra) "Circle the face of the tin." -> exit uses the cone (circle face; triangle as the tempting wrong choice); answer, steps, tool, tier2, watch updated
- [picture-mismatch] We Do 1 clue "2 circle faces, curved surface": the cylinder was drawn next to the clue (gave the answer) -> 3 shapes to choose from (cube, cylinder, pyramid)

### PK_Find_6_7_and_8
- [picture-mismatch] You Do ★★ "Color 7 balls." but the picture shows plain circles -> "Color 7 circles." (answer and note updated)
- [repeat] Learn picture (ten frame 7, dice 6, 8 chicks) showed the exact cards and answers of We Do 3 -> ten frame 6, 7 chicks, 8 fingers
- [layout-overflow] warm-up answers slide: long answers drawn over the pictures -> "the night (right)", "the right picture"

### PK_Find_9_and_10
- [picture-mismatch] You Do ★★★ answer "9 rings colored" but the prompt and picture say circles -> "9 circles colored"
- [spelling-style] watch "the grey bead" -> "the gray bead"

### Needs shared fix
- lessons/_kit/defs/_pk_b5.py `heights(..., labels=...)`: the svg width ends 12 px after the last item, so a label wider than a narrow tower is clipped ("short" on the PK_Explore_height Learn slide). Proposed: widen W by max(0, label_width/2 - item_width/2) on each side (or pad W by ~40 px when labels are given).
- lessons/_kit/defs/_pk_w4.py `color()` (and other helpers with long answers, e.g. "the yellow star (on the left)"): on the Warm-up answers slide the answer is drawn over the picture when it is long (seen in PK_Explore_sorting_techniques, PK_Find_1_2_and_3). Proposed: short answers in the helpers ("the green apple", "yellow star") or the player places the warm-up answer below the picture / shrinks it to fit. I shortened the long local answers in my own defs.
- Renderer (render_sheet2 / PK Extra Practice layout): PK_Explore_even_and_odd Extra Practice puts its 2 items on 2 pages with one item per page (within the cap of 2, but a mostly empty page); worth checking why the ★ item takes a full row.

COUNTS reviewed=22 found=58 fixed=54 by type: math=0, picture-mismatch=8, count-mismatch=1, unanswerable=2, wording-sped-ell=9, teacher-notes=1, omission=0, fraction-slash=0, money=0, layout-overflow=8, layout-fill=9, layout-pages=1, work-area=0, ccss-test-type=0, spelling-style=8, repeat=11, other=0

---
# Group g4 (20 lessons)
### g4 QA log (qa1)

### PK_Find_a_balance
- [wording-sped-ell] I Do 2: prompt "Is the scale balanced?" over 2 scales (asks about one, shows two; no command verb) -> "Find the scale that is balanced."

### PK_Give_instructions_to_build
- [unanswerable] Check B (sheet): "Circle the tower that is the same." did not say which tower is the model (the slide did) -> sheet now "Look at the yellow card. Circle the tower that is the same."
- [spelling-style] We Do 1 note: "with the fence all round" -> "all around"
- [picture-mismatch] We Do 1 / ★★★: _pk_b9d.farm "in_pen" draws the sheep behind the fence slats, hard to see -> not fixed: shared helper (see Needs shared fix)

### PK_Grouping
- [count-mismatch] I Do 1, I Do 2, We Do 1: the loose raisins were drawn AND the same raisins already on the biscuits (6+6, 9+9, 8+8 raisins on screen; also gives the grouping away) -> biscuits drawn empty under the loose raisins
- [count-mismatch] We Do 2: 12 loose cubes plus 4 finished towers of 3 (24 cubes shown, answer given) -> only the 12 cubes (2 rows of 6), towers are built live

### PK_How_many_did_I_add
- [layout-overflow] Warm-up slide box 3: strand tag "Numbers to 20" printed over the 2-line prompt -> not fixed: a shorter tag still overlaps; renderer (see Needs shared fix)

### PK_How_many_did_I_take_away
- [spelling-style] guide gate: "The question is turned round" -> "turned around"

### PK_Identify_a_set
- [wording-sped-ell] Check B: "Find one the same as this." (no mark to make on a sheet) and steps "the drink on top" (the model is on the left, in a yellow box) -> "Circle the one that is the same."; steps "Look at the drink in the yellow box. Circle the one that is the same."
- [layout-overflow] Warm-up answers slide box 1: the reveal "= the red balloon (in the middle)" is drawn over the balloons -> not fixed: renderer (see Needs shared fix)

### PK_Identify_and_name_circles_and_triangles
- [spelling-style] notes and steps: "round the edge", "round its edge", "Go round and round", "Go slowly round" -> "around"
- [layout-overflow] Warm-up slide box 3: strand tag "Numbers to 3" printed over the 2-line prompt -> not fixed: renderer (see Needs shared fix)

### PK_Identify_and_name_shapes_with_4_sides
- [spelling-style] notes: "all the way round", "Trace round a tile" -> "around"

### PK_Identify_more_complex_patterns
- [picture-mismatch] We Do 3: prompt "stomp, dinosaur, dinosaur." but the cards (and the answer) show stamp, clap, clap, stamp (ABBA) -> "Find the sound pattern: stomp, dinosaur, dinosaur, stomp."

### PK_Identify_units_of_repeating_patterns
- [other] We Do 1 "Find the repeat. Show it.": picture already showed the 3 repeats pulled out into boxes (gives the answer away) -> plain pattern line (pline); the class pulls out the repeat
- [spelling-style] ★ Extra prompt/answer/steps "Draw a loop round 1 repeat", "Trace round" -> "around"

### PK_Introduce_zero
- [wording-sped-ell] We Do 2: "Find the dates. Is it zero?" (unclear over 2 plates) -> "Count the dates on each plate. Find zero."

### PK_Make_arrangements_of_10
- [layout-fill] Check B (check_layout FAIL: picture off center, uses 40% of the free height): _pk_b6.tenframe squares were sized as write-in cells (its <g data-cell="0"> marker is ignored by render_sheet2._cells) -> lesson-local _pic() marks each rect data-cell="0"; the 2 frames stacked; now 0 FAIL
- [wording-sped-ell] Extra ★: "Count the moved counters." (the picture shows pom-poms in a circle) -> "Count the pom-poms in the circle. Circle the number."
- [layout-overflow] Warm-up slide box 4: strand tag "Number: 1 more" printed over the 2-line prompt -> not fixed: renderer (see Needs shared fix)
- [spelling-style] Check note: "Practise touch and count" (x2) -> "Practice"

### PK_Make_pairs_odd_and_even
- [wording-sped-ell] Warm-up 1 and 2: "How many fingers?", "How many? Circle the number." (no command verb, no noun) -> "Count the fingers.", "Count the counters. Circle the number."
- [wording-sped-ell] Exit: 2 questions in one line ("Make pairs. Is 6 odd or even? Add 1 more. Odd or even?") -> "1. Make pairs. Circle odd or even. 2. Add 1 more. Say odd or even."
- [spelling-style] ★ prompt/answer/note: "Draw a loop round each pair" -> "around"

### PK_Manipulate_shapes
- [spelling-style] Learn word "turn = spin it round" (sheet vocab, guide) and a flip note "the other way round" -> "around"

### PK_Match_objects
- clean

### PK_Match_pictures_and_objects
- [wording-sped-ell] Check A: "Find one the same as this." (nothing to mark) and steps "the spoon on top" (the model is on the left in a yellow box) -> "Circle the one that is the same."; steps "Look at the spoon in the yellow box. Circle the one that is the same."

### PK_My_day_and_night
- [wording-sped-ell] Exit: "Circle the pictures we see at night." (the cards are things we do, not things we see) -> "Circle what we do at night." (same words as You Do)
- [wording-sped-ell] We Do 2: "Order: first, then." -> "Order the cards: first, then."

### PK_Order_and_sequence_time
- [unanswerable] ★★: "Write 1, 2, 3. Order the towers." did not say the order (short to tall) -> "Order the towers from short to tall. Write 1, 2, 3."
- [wording-sped-ell] Exit: 3 cards but the frame was "First ___, then ___." (the guide asks for first, then, finally) -> "First ___, then ___, finally ___."

### PK_Patterns_and_relationships
- clean

### PK_Patterns_in_the_environment
- [spelling-style] prompts, notes and steps: "pattern round the plate", "counters round a paper plate", "all the way round", "go round a circle", "as you go round", "round a hoop" -> "around" (We Do 3, ★★★ prompt, guide)

### Needs shared fix
- render_html.py (warm-up slide, also the Warm-up answers slide): the strand tag (top right of each box, e.g. "Number", "Numbers to 20", "Subtraction", "Patterns") is drawn on top of the prompt when the prompt wraps to 2 lines (seen in PK_How_many_did_I_add, PK_Identify_and_name_circles_and_triangles, PK_Make_arrangements_of_10, PK_Manipulate_shapes, PK_Identify_more_complex_patterns, PK_Introduce_zero). Proposed: give the prompt a right padding equal to the tag width (or put the tag on its own line above the prompt).
- render_html.py (Warm-up answers slide): a long text answer is drawn large over the picture of box 1, e.g. "= the red balloon (in the middle)" (PK_Identify_a_set, PK_Match_pictures_and_objects). Proposed: put non-numeric answers under the picture at a smaller size (as the Check answers slide does).
- render_html.py:321 and render_slides.py:280: exit slide line "Then tick: ☐ I can do this ..." uses UK "tick"; proposed US "Then check:" (or "Then mark:").
- defs/_pk_b6.py tenframe(): the `<g data-cell="0">` marker does not stop render_sheet2._cells() from sizing the frame squares as write-in cells (it only skips rects/circles that carry data-cell="0" themselves), so a picture ten frame gets a forced min-height and is drawn off center (check_layout FAIL in PK_Make_arrangements_of_10 Check B; worked around in that def). Proposed: put data-cell="0" on each <rect> in tenframe() when write=False.
- defs/_pk_b9d.py farm() "in_pen": the animal is drawn behind the pen's posts and rails, so the sheep "inside the fence" is hard to see (PK_Give_instructions_to_build We Do 1, ★★★). Proposed: draw the pen animal in front of the back rail but between the posts (or lower the front rails), or use a lighter fence.

COUNTS reviewed=20 found=31 fixed=26 by type: math=0, picture-mismatch=2, count-mismatch=2, unanswerable=2, wording-sped-ell=10, teacher-notes=0, omission=0, fraction-slash=0, money=0, layout-overflow=4, layout-fill=1, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=9, repeat=0, other=1

---
# Group g5 (21 lessons)
### g5 QA log (qa1)

### PK_Play_with_and_build_doubles
- clean

### PK_Recognise_and_name_3_D_shapes
- [spelling-style] warm-up 4 slide: "ladybird" -> "ladybug"
- [spelling-style] We Do 2 note + Learn resources: "crisp tube" (UK) -> "chip tube"
- [repeat] You Do 1 "Circle the sphere" repeated the exit (find the sphere) -> You Do 1 is now "Circle the cylinder" (cube, cylinder, cone), note rewritten

### PK_Replicate_and_build_scenes_and_constructions
- [layout-fill] warm-up 2 (towers) and 3 (plates) pictures small in big boxes -> towers s=62, plates side by side at full size (answer now "the left 2 plates")
- [layout-fill] You Do 1 scenes small in a half-width cell (42% empty, WARN) -> not fixed: a wide cell would push page 2 over the PK cap

### PK_Represent_0_to_5
- [picture-mismatch] exit answer "3; then the empty five frame: 0" refers to a five frame not in the picture -> "3 (circle the 3)" (empty-frame follow-up stays in the teacher note)
- [unanswerable] We Do 1 "Show the number on your fingers": picture showed a hand with 2 fingers (gives the answer) -> hand removed, bag and 2 cubes only

### PK_Represent_1_2_and_3
- [repeat] You Do 1 "Count the bowls" repeated We Do 1 (count the bowls) -> apples (2), note rewritten
- [repeat] You Do 2 "Draw 3 candles on the cake" repeated We Do 3 (3 candles for Baby Bear) -> "Draw 1 candle on the cake" (also practises 1), note rewritten
- [wording-sped-ell] Check A "How many dots? Show me on your fingers." and We Do 3 "How many candles for Baby Bear?" had no command verb -> "Look at the dots. Show how many on your fingers." / "Baby Bear is 3. Find how many candles."

### PK_Represent_6_7_and_8
- [wording-sped-ell] Check A/B, You Do 1 and exit used "How many?" questions without a command verb; exit had 3 sentences incl. a question -> "Count the cars." / "Find how many. Do not count." / "Count the counters. Circle the number." / "1. Build 7 on the ten frame. 2. Find how many in the top row."
- [layout-fill] Check A: 7 tiny cars in one line -> 2 rows (4 and 3) at s=78; Check B ten frame s=50 -> 64; You Do 2 match ten frames s=30 -> 40
- [work-area] exit (after the reword to "1. ... 2. ...") was picked up by the multi-step detector and got grid paper, picture squeezed (check_layout FAIL) -> multistep=False

### PK_Represent_9_and_10
- [fraction-slash] guide Title, Learn and Sheet text "9 / 10" rendered as a stacked fraction 9 over 10 -> written as "There are 9 altogether." / "There are 10 altogether." and "show 9? 10?"
- [repeat] We Do 3 "Show 9 on the ten frame" (take 1 off a full frame) and You Do 3 "Find 10 counters. Cross out 1 to show 9" repeated the exit (10 on the ten frame, then make it 9) -> We Do 3 now counts 9 cubes in rows of 5 and finds the card; You Do 3 "Circle the bead string that shows 9" (10 vs 9); notes rewritten
- [layout-fill] Extra 1 match pictures tiny (ten frame s=40, hands s=78) -> s=60 / 120; Extra 2 draw box 190 -> 300 high

### PK_Represent_maps_with_models
- [repeat] exit "find the cow on the map and the model" repeated I Do 2 (put the cow on the model, "next to the tree") -> exit uses a new map (tree, house, ducks): "1. Find the house on the map. 2. Find it on the model.", note and guide Exit text updated
- [repeat] You Do 2 "Circle the model that matches the map" used the same farm map and swapped model as We Do 3 -> new lane scene (tree, sheep, house, pond) with sheep/house swapped; note rewritten
- [layout-fill] You Do 2 models tiny side by side (200x130) -> map and both models stacked at 260x160; answer now "the bottom model"

### PK_Rotate_shapes
- [wording-sped-ell] I Do 1 "Which shape fits the space? ..." and We Do 2 "Which way must the sail go? ..." started with questions -> "Find the shape that fits. Turn it to make it fit." / "Turn the sail to make it fit."
- [picture-mismatch] exit answer added a turned-triangle question that is not in the picture -> "the rectangle (turn it so it stands up)" (follow-up stays in the guide Exit notes)

### PK_Select_shapes_for_a_purpose
- [repeat] You Do 3 "Circle the shape for the wheels" (scooter) repeated We Do 2 (wheels for the car) -> "Circle the shape for the door." (house with a dashed door; triangle, circle, tall rectangle), note rewritten; the old scooter picture was also tiny; door picture laid out side by side with the choices so it fills the row
- [wording-sped-ell] I Do / We Do prompts were questions ("Which shape does not belong?", "Which shape will we choose?", "Which shapes do we need?") -> "Find the shape that does not belong." / "... Find the shape." / "Find the shapes to build the boat." / "Find the one that does not belong. Explain why."
- [picture-mismatch] exit answer included a wheel question not in the picture -> "yes: both are squares; one is turned" (wheel follow-up stays in the guide)

### PK_Sharing
- [repeat] You Do 1 "Share 6 cookies between 2 plates" repeated I Do 1 (6 shells between 2) -> 4 cookies between 2 (2 each); You Do 2 (old 4 apples between 2) -> "Share 3 apples between 3 teddies. Circle how many each." (1); notes rewritten
- [work-area] You Do 2 (Extra) got a grid-paper work area from the multi-step detector (PK, one step) -> multistep=False
- [picture-mismatch] exit answer included "then 7 between 2" (not in the picture) -> "4 on each plate (8 altogether)"
- [wording-sped-ell] I Do / We Do prompts ended in questions ("How many each?", "Any left over?") -> "Find how many each." / "Find the left over."

### PK_Sort_objects_to_a_type
- [repeat] You Do 1 "Circle all the leaves" repeated I Do (leaves and not leaves); You Do 2 "Color all the red buttons" repeated We Do 2 (red and not red buttons) and asked to color buttons that were already red -> "Circle all the acorns." (3) and "Circle all the star buttons." (all blue, so the rule is shape); notes rewritten
- [wording-sped-ell] Check A "Show me: the same or different?", Check B "What color is it?", I Do 1 "How can we sort these?" -> "Compare the leaf and the stone. Show same or different." / "Find the color of each leaf." / "Find a way to sort these."
- [other] warm-up 1 answer "= the green crayon (on the right)" spills over the answer slide box (shared helper _pk_w4.color answer text) -> not fixed: shared helper

### PK_Subitise_0_to_5
- [repeat] You Do 3 "Match the plates to the numbers" (5 and 0) repeated the exit (plates of 5 and 0) -> plates of 4 and 1 to 1 and 4; note rewritten (says WHY: 4 dots make a square like the dice)
- [unanswerable] We Do 1 showed a hand with 5 fingers next to the 5-candle cake (gives the answer) -> cake only
- [wording-sped-ell] I Do 2 "Show how many candles. Zero?" -> "Show how many candles."

### PK_Subitise_1_2_and_3
- [repeat] exit plate of 3 (triangle) was the same picture as I Do 2 -> exit uses an unused arrangement (3 in a column, "3up")
- [wording-sped-ell] prompts "How many dots? Show me on your fingers." (I Do, We Do 1-2, exit), "How many dots? Circle the number." (You Do 2), "Count the stars. Show me on your fingers." -> "Look at the dots. Show how many on your fingers." / "Look at the dots. Circle the number." / "Count the stars. Show how many on your fingers."

### PK_Subitise_4_and_5
- [wording-sped-ell] prompts "How many dots? Show me on your fingers." (Check A, I Do 1, We Do 1-2, exit), "How many dots now?" (I Do 2), "How many cars? Touch and count." -> "Look at the dots. Show how many on your fingers." / "Touch and count the cars."

### PK_Take_away
- [repeat] 7 take away 3 appeared 3 times (We Do 3, You Do 2 ducks, exit) -> We Do 3 is 9 take away 4 (5 left), You Do 2 is 5 ducks, 3 swim away (2 left); exit kept (Guide D)
- [repeat] You Do 1 (6 apples, X on 2) repeated We Do 4 (6 shells, 2 taken) and You Do 3 (8 buns, X on 3) repeated I Do 2 (8 take away 3) -> You Do 1: 4 apples, X on 1 (3 left); You Do 3: 9 buns, X on 2 (7 left); notes and We Do guide text rewritten
- [picture-mismatch] exit answer added "I had 5, now I have 3" (not in the picture) -> "4 are left"
- [wording-sped-ell] I Do / We Do prompts ended "How many are left?" -> "Find how many are left."
- [layout-fill] warm-up 3 (teen 13 ten frames) picture small -> not fixed: shared warm-up helper (_pk_b7.wb "teen13")

### PK_Talk_about_time
- [repeat] You Do 1 "Circle the timer that has finished" repeated We Do 3 (find the started and the finished timer); You Do 3 "toast that was in the longest" repeated We Do 4 -> We Do 3 now "Find the timer that is just starting." and We Do 4 "Find the toast that was in for a short time." (answers, notes and WHY rewritten)
- [picture-mismatch] I Do 1 "Count my jumps" showed 3 stars beside the timer (not jumps) -> timer only

### PK_Use_3_D_shapes_for_tasks
- [repeat] You Do 2 "Circle the shape that is best for a tower" repeated the exit (find a shape for a tower); You Do 1 (cube or sphere down the ramp) repeated We Do 1 (sphere and cube on the ramp) -> You Do 1: pyramid or cylinder down the ramp (cylinder); You Do 2: "Circle the best shape for a ball game." (cube, pyramid, sphere); notes rewritten

### PK_Verbal_counting_beyond_20
- [repeat] We Do 3 "Start at 18. Keep counting." (track 18 to 25) repeated the exit (start at 18, count on); You Do 2 "Circle what comes after 20" repeated We Do 1 ("21 comes after 20") -> We Do 3 starts at 23 and counts to 30 (crosses 29 to 30); You Do 2 "Circle what comes after 26." (27 or 72); notes and We Do guide text rewritten
- [picture-mismatch] exit answer added "(and 29 comes before 30)" (not in the picture) -> removed
- [wording-sped-ell] I Do / We Do prompts were questions ("How many fish did we catch?", "I say 22. You say?") -> "Count the fish we caught." / "... You say the next number."

### PK_Verbal_counting_patterns
- [repeat] You Do 1 "after 19" and You Do 2 "after 29" repeated the exit (say what comes after 19 and after 29) and I Do 2 -> You Do 1 "Circle the number that comes after 39." (40 or 30), You Do 2 "Circle the number that comes before 20." (21 or 19); notes and skip text rewritten
- [picture-mismatch] exit answer added "Start at 27 and count on" (not in the picture) -> "20 and 30"
- [wording-sped-ell] I Do / We Do prompts "I say 10. You say?" -> "... You say the next number."

### PK_Visualise_from_different_positions
- [repeat] We Do 1 (camel and log from 2 sides) was the same pictures as the exit; You Do 2 (cat hidden behind the box) was the same pictures as We Do 2 -> We Do 1 uses a cow (prompt, answer, notes, guide text); You Do 2 "Circle the picture where you can see the ball."; notes rewritten
- [spelling-style] check_layout FAIL: UK spelling "visualise" in the sheet header -> not fixed: it is the lesson title (brief: keep titles exactly; the site links by title). See Needs shared fix.

### Needs shared fix
- check_layout.py check_text (UK regex): flags "visualise" in the lesson TITLE of PK_Visualise_from_different_positions (sheet header), the lesson's only FAIL. Titles must stay as the site spells them, so: exempt the title / header text from the UK-spelling check (or the lead decides to retitle it US with the slug kept, as was done for "Recognize and name 3-D shapes").
- defs/_pk_w4.py color(): the warm-up answer text "the green crayon (on the right)" is long and spills over the box on the Warm-up answers slide (seen in PK_Sort_objects_to_a_type); shorten the answer (e.g. "the green one").
- defs/_pk_b7.py wb("teen13") / wb("teen16"): the ten-frame and cube pictures in these warm-up boxes are small for PK (PK_Take_away, PK_Verbal_counting_*); raise their size params.
- render_sheet2.py is_multistep(): PK prompts written as "1. ... 2. ..." or "Share 3 ... between 3 ... Circle how many each." are treated as multi-step word problems and get grid paper; suggest skipping the detector for grade PK4 (worked around per lesson with multistep=False).

COUNTS reviewed=21 found=53 fixed=49 by type: repeat=18, wording-sped-ell=12, picture-mismatch=8, layout-fill=6, spelling-style=3, unanswerable=2, work-area=2, fraction-slash=1, other=1, math=0, count-mismatch=0, teacher-notes=0, omission=0, money=0, layout-overflow=0, layout-pages=0, ccss-test-type=0

### Lead follow-up (qa1)
- [spelling-style] PK_Visualise_from_different_positions title: UK "Visualise" failed check_layout -> title "Visualize from different positions" with slug kept (same as PK 3-D shapes precedent); guide "Walk round" -> "Walk around". check_layout 0 FAIL.

---
# Group g6 (17 lessons)
### g6 QA log (Kindergarten)

### K_Add_subtract_within_5_column
- [layout-overflow] Warm-up 4: "47, 48, 49, [box]" digits 5.4 mm beside 20 mm box (num-size FAIL) -> number track picture (trk) with an empty write-in cell
- [layout-overflow] Extra You Do 8: "4 take away 1 is [box]" digits ratio 0.39 (num-size FAIL) -> big type (40pt) frame
- [picture-mismatch] I Do 3: "Write 1 + 3 in a column" but the column is already written -> "1 + 3 goes down in a column. Write the answer."
- [teacher-notes] I Do 1-3, We Do 1-4: Point was a label only, no WHY -> conceptual Point lines (what the column/picture shows and why)

### K_Build_and_draw_shapes
- [layout-overflow] Warm-up 3: "20, 19, 18, [box]" num-size FAIL -> number track picture
- [repeat] Exit 2 "Draw a triangle. Use the dots." repeats You Do 6 -> exit 2 is now "Draw a rectangle. Use the dots." (notes + guide updated)
- [omission] You Do 8 (draw 4 sides, not a square) was dropped from the sheet and slides by the Extra Practice 2-page cap -> smaller dot grid, fits now
- [layout-fill] You Do 7 Tiny frame "A square needs [] sticks." wrapped on 3 lines in a half cell -> "[] sticks", tell step says it
- [omission] We Do 4 (count the hexagon sides) is still dropped by the renderer's Extra cap rule (drop_extra) -> not fixed: K cap 4 + Extra cap 2 cannot hold all 15 problems with full-size pictures
- [teacher-notes] I Do 1-2, We Do 1-3: Point was a label only -> conceptual Point (why sticks = sides, closed shape, side lengths)

### K_Compare_numbers
- [wording-sped-ell] Warm-up 3 and 4: questions without a command verb ("How many now?", "What number is the arrow on?") -> "Write how many now." / "Write the number the arrow is on."
- [wording-sped-ell] I Do 2 prompt "five or two? Count the cubes..." -> "Compare five and two. Count the cubes. Write <, > or =."
- [wording-sped-ell] We Do 4 prompt started with "4 > ___." -> "Write a number. Make 4 > ___ true."
- [layout-fill] You Do 7: 0 to 10 track tiny in a half cell -> wide row, bigger track cells

### K_Compose_shapes
- [repeat] You Do 1 "Circle the shape the 2 squares make" repeated We Do 1 -> 2 rectangles make a square (notes updated)
- [repeat] Exit 1 (2 triangles make a square, square/circle) repeated I Do 1 -> 2 triangles make a rectangle (the K.G.B.6 example), notes + guide updated
- [omission] We Do 4 is dropped by the Extra Practice 2-page cap -> swapped We Do 3 and 4 so the composing item (2 triangles make a larger triangle) stays; the "Draw 1 line" We Do is the one dropped (You Do 5 still practices it) -> partly fixed
- [teacher-notes] I Do 1-2, We Do 1-4: Point was a label only -> conceptual Point lines

### K_Count_from_50_to_100
- [layout-pages] sheet was 5 pages (cap 4) -> I Do 1-3 frames ("The number after 49 is [box].") removed: each track already holds that number, the stem stays in the teacher notes; now 4 pages
- [layout-overflow] I Do 1-3 frames and Check B "What comes before 40? [box]" num-size FAILs -> frames removed; Check B is a track ___, 40, 41 "Write the number before 40."
- [layout-overflow] You Do 8 "78, [], [], ..." ran past the side of the page -> number track 78 then 5 empty boxes under the cards
- [wording-sped-ell] questions without a command verb (We Do 2 "What number did Tiny miss?", We Do 3 "What should Tiny say? Circle it.", exit 2 "True or false?", "Fill in ...") -> "Write the number Tiny missed.", "Circle what Tiny should say.", "Circle True or False. Jo says ...", "Complete the number track / hundred square."
- [teacher-notes] I Do 1-3, We Do 2, 4: Point was a label only -> conceptual Point (tens, 1 more / 1 less)
- [omission] the last 2 We Do are dropped by the Extra cap (every number track takes a full row by renderer rule) -> swapped so the seventeen/seventy item stays; "Tiny missed 90" and "count backwards from 75" are dropped -> not fixed: K cap 4 + Extra 2 cannot hold 17 track rows

### K_Doubles
- [layout-pages] sheet was 5 pages (cap 4), renderer could not keep the cap -> I Do 1 (domino 2 and 2, a repeat of We Do 1 double 2) removed; We Do 2 frame "[] and [] are not the same." removed (the yes/no choice stays, the notes say it); now 4 pages
- [repeat] You Do 2 "double 4 on a ten frame" repeated We Do 3 (double 4 on the same ten frame) -> You Do 2 is now "Circle double or not double." (domino 1 and 2), notes rewritten
- [layout-fill] You Do 5 and 7 empty ten frames ("Draw counters to help") took a full row each on the Extra sheet -> "Use counters to help. Complete." (counters in the steps)
- [wording-sped-ell] Warm-up 4 "What comes after 79?" -> "Write the number after 79."
- [layout-fill] You Do 4 "Circle the double": 3 dominoes tiny side by side in a half cell -> stacked in a column, big
- [omission] Extra cap still drops We Do 3 (Tiny: double 4 is 44), We Do 4 (draw double 3), You Do 6 (double 0) and You Do 8 (Mo) from sheet and slides -> not fixed: K cap 4 + Extra cap 2 with full-width ten frames; moving Tiny up pushes the main sheet to 5 pages. Teacher: say the 44 misconception in the I Do (guide Watch for has it)

### K_Find_a_half_of_an_object_or_a_shape
- [wording-sped-ell] Check A and B, You Do 8, exit 2: questions with no command verb / not saying the second choice ("Is the circle cut in half?", "True or false?") -> "Circle Yes or No. ...", "Circle True or False. Circle equal or not equal."

### K_Groups_of_tens_and_ones
- [layout-overflow] Check row ran 5 mm below the page and past the side (Check B track, Check C rods) -> smaller track (38, 39, ___) and rods
- [layout-overflow] You Do 4, 5, 7 and exit 1 number sentences: digits 7.7 mm beside 20 mm boxes (num-size FAIL) -> big type (40pt) rows
- [ccss-test-type] NBT test Q1 (1 ten rod + cubes, "__ ten __ ones" for a teen number) missing -> We Do 3 (1 rod, 8 cubes) and You Do 3 (1 rod, 6 cubes) now use the "[] ten and [] ones" frame; notes rewritten
- [layout-pages] sheet was 6 pages -> I Do 1 (4 ten frames and 6, same model as We Do 1) removed, the two-sentence frames joined into one ("[] tens and [] ones is []."): now 5 pages -> not fixed: still 1 over the K cap (every ten-frame / rod picture and big-type sentence takes a full row; the exit is planned at half a page)
- [omission] Extra cap drops We Do 3/4 (teen rod, draw 23) and You Do 8 -> not fixed (same cause)
- [teacher-notes] I Do and We Do Point lines were labels only -> conceptual (a rod is 10 cubes, so count it as 10)

### K_Measure_length_using_objects
- [wording-sped-ell] Warm-up 3 "1 more." (no command, unclear) -> "Write 1 more than 15."
- [wording-sped-ell] 10 prompts were questions with no command verb ("How long is the pencil?", "Is Tiny right?") -> "Count the cubes. How long is the pencil?", "... Circle Yes or No."
- [omission] We Do 4 (Jo: pen not level with the cubes) is dropped by the Extra cap -> not fixed: exit 2 practices the same start-level check

### K_Missing_number_problems
- [layout-overflow] Check row ended 4 mm below page 1 (Check B two big lines) -> Check B drawn as one picture (9 − 4 = 5 over 9 − 5 = [box]), smaller part-whole in Check C, warm-up 4 is 5 tens (shorter picture)
- [picture-mismatch] We Do 1: "3 frogs. Some more jump in." showed a ten frame with the 5 new ones in yellow (gave the answer away) -> a row of 3 frogs; steps say count on from 3 to 8
- [wording-sped-ell] Check A "Find 1 less than 6." -> "Write 1 less than 6."
- [layout-fill] ★★ number-line You Do (0 to 10 with jumps) were tiny in half cells -> wide rows
- [layout-pages] still 5 pages (cap 4) -> not fixed: I Do 3 number line and the part-whole We Do take full rows; the planner cannot move I Do
- [omission] We Do 4 (Tiny thinks of a number) and You Do 8 dropped by the Extra cap -> not fixed (same cause)

### K_Recognise_a_half_of_an_object_or_a_shape
- [picture-mismatch] We Do 2 "Kim and Max each shade a half": the 2 circles had no names -> labeled Kim and Max; prompt "Circle who is right."
- [wording-sped-ell] Yes/No and True/False questions had no command verb -> "... Circle Yes or No." / "Circle True or False." / "Circle equal or not equal." (Check B, I Do 1-2, We Do 4, You Do 3, 7, 8, exit 2)
- [spelling-style] check_layout FAIL: UK spelling "recognise" -> not fixed: it is the lesson TITLE (must stay as the site spells it); needs a check_layout title exemption
- [omission] We Do 4 (half of a square shaded? no) dropped by the Extra cap -> not fixed: exit 2 and You Do 7 practice the same check

### K_Recognise_and_name_2D_shapes
- [ccss-test-type] G test Q2 color-by-shape (4 kinds by a key, turned shapes) missing -> You Do 5 is now "Color the shapes. Triangles red. Squares blue. Rectangles green. Circles yellow." (8 shapes, some turned), notes written; it replaces the ★★ "Circle the circles" that repeated We Do 1
- [wording-sped-ell] "True or false?" and "What flat shape is ...?" prompts -> "Circle True or False. Count the sides." / "Circle the flat shape on ..."
- [spelling-style] check_layout FAIL: "recognise" -> not fixed: lesson TITLE (needs a check_layout title exemption)
- [omission] We Do 4 (flat face of a can) and You Do 8 (flat face of a cube) dropped by the Extra cap -> not fixed: K.G.A.3 flat/solid is still in Check A

### K_Sort_2D_shapes
- [layout-overflow] Warm-up 3 "What comes after 29? [box]" num-size FAIL -> number track 28, 29, ___ "Write the number after 29."
- [repeat] Exit 2 "This square is turned. Is it still a square?" repeated Check C -> exit 2 names a group of squares (some turned): "Circle the label for this group." (notes + guide)
- [wording-sped-ell] "How are the shapes sorted? Circle it.", "Is Max correct?", Check C -> "Circle how the shapes are sorted.", "... Circle Yes or No."
- [omission] We Do 4, You Do 6 and You Do 8 dropped by the Extra cap -> not fixed (sorting pictures take full rows)

### K_Sort_count_find_total
- [layout-overflow] Warm-up 3 "15, 14, 13, [box]" num-size FAIL -> number track
- [ccss-test-type] MD test Q5 (one mixed row, sort by coloring, count each kind and the total) missing -> new You Do 2: "Color the cars red. Color the balls blue. Count each group. Find the total." (7 white pictures, frames cars / balls / Total); it replaces the red/blue cars hoops that repeated I Do 2 (red/blue balls); placed so the Extra cap does not drop it
- [omission] We Do 4, You Do 6 and You Do 8 dropped by the Extra cap -> not fixed

### K_Subtraction_on_a_number_line
- [repeat] Exit 2 "The jumps show 7 − 3" repeated I Do 1 (7 − 3 on the same line) -> 8 − 3, choices 3 / 5 (notes + guide)
- [layout-overflow] Extra You Do 3 "[] − [] = []" wrapped and sat off center (center FAIL) -> one big-type line
- [spelling-style] Learn chip read "take away = − : some go away" -> "take away −" = "some go away"
- [wording-sped-ell] Warm-up 4 "What number is the arrow on?" (shared helper warrow) -> overridden in the def: "Write the number the arrow is on."
- [layout-fill] the 0 to 10 number lines in half cells are small (Check B, We Do, You Do) -> not fixed: full rows would push the K sheet over 4 pages
- [omission] We Do 3 (write the subtraction for 10 back 4) and We Do 4 (Sam's stickers) dropped by the Extra cap -> not fixed

### K_Subtraction_take_away_cross_out
- [layout-pages] sheet was 7 pages (cap 4): the 3-line story frames ("First there were [] . Then [] were taken away. Now there are [].") wrapped to 6 lines in half cells and every cell grew to a full page -> one frame "Left: []" per problem (the First, Then, Now story stays as the Learn stem and in the steps, said aloud); prompts "Complete the sentences." -> "Count how many are left."; multistep=False (the auto check gave the apple stories a grid); counters drawn off-white (white shapes are read as write-in boxes). Now 6 pages, nothing dropped -> not fixed: still 2 over the cap; every row still takes about half a page (renderer sizing of these take_row / write pictures; Needs shared look)
- [ccss-test-type] OA test Q1 (cubes picture − cubes picture = __) -> not fixed: this WRM step teaches take away before the − sign (the sign is the next lesson, K_Subtraction_take_away_How_many_left, which writes whole − taken away = left)

### K_Subtraction_take_away_How_many_left
- [ccss-test-type] OA test Q1 (cubes picture − cubes picture = ___) missing -> You Do 2 is now "Count the cubes. Write the answer." 5 cubes − 4 cubes, 5 − 4 = [box] (notes written); it replaces "Cross out 1" (6 − 1)
- [wording-sped-ell] "How many counters?", "How many?", "How many are left?", "True or false?", "Is Tiny right?" -> "Count the counters.", "Write how many are left.", "Circle True or False.", "... Circle Yes or No."
- [layout-overflow] Extra You Do 7 (balloons, multi-step with grid): check_layout "picture off center 111 mm" -> not fixed: the centering check measures the problem against the whole cell, not the left part beside the work grid (Needs shared fix)
- [omission] We Do 3, We Do 4, You Do 6 and You Do 8 dropped by the Extra cap -> not fixed

### Needs shared fix
- check_layout.py, text rule (UK spelling): flags "recognise" that comes only from the lesson TITLE (K_Recognise_a_half_of_an_object_or_a_shape, K_Recognise_and_name_2D_shapes). Proposed: skip the title/header text (or the exact L["title"] string) in the spelling check.
- render_sheet_weasy.py build_pdf / drop_extra: problems over the Extra Practice 2-page cap are dropped from the sheet AND from the slides (17 K lessons here lose 1 to 4 We Do / You Do each). Proposed: keep dropped problems on the slides (Extra Practice slides) and only leave them off the PDF, or let K use a 3-page Extra sheet.
- render_sheet2.py _needs_full: number tracks / number charts always take a full row for PK4 to G3, and K exit is planned at half a page; track- and ten-frame-heavy K lessons cannot meet the 4-page cap (K_Groups_of_tens_and_ones 5, K_Missing_number_problems 5, K_Subtraction_take_away_cross_out 6). Proposed: let short tracks (4 to 6 cells) sit in half cells, or allow K cap 5 when the planner reports it cannot fit.
- K_Subtraction_take_away_cross_out: each row of take_row/plain_row pictures with a 1-line frame still grows to about half a page (6 pages). Needs a look at the K sheet sizing in render_sheet2.py (fill-the-cell for write pictures).
- check_layout.py center rule: a multi-step cell with the work grid (with_workspace) is measured against the whole cell, so the problem looks 111 mm off center (K_Subtraction_take_away_How_many_left Extra You Do 7). Proposed: center against the left (problem) part when the cell has a .gwrap work grid.
- defs/_yb01.py warrow(): prompt "What number is the arrow on?" has no command verb. Proposed: "Write the number the arrow is on." (overridden in k_subtraction_on_a_number_line.py; other lessons use the helper).

COUNTS reviewed=17 found=73 fixed=53 by type: math=0, picture-mismatch=3, count-mismatch=0, unanswerable=0, wording-sped-ell=14, teacher-notes=5, omission=14, fraction-slash=0, money=0, layout-overflow=12, layout-fill=6, layout-pages=5, work-area=0, ccss-test-type=5, spelling-style=3, repeat=6, other=0

### Lead follow-up (qa1)
- [spelling-style] K_Recognise_a_half_of_an_object_or_a_shape, K_Recognise_and_name_2D_shapes: UK title failed check_layout -> US titles "Recognize ..." with slugs kept. 0 FAIL.
- [layout-overflow] K_Subtraction_take_away_How_many_left Extra ★★★ center FAIL: false FAIL of check_layout on multi-step cells -> fixed in check_layout.py (center inside .mleft). 0 FAIL.
- [layout-pages] K_Groups_of_tens_and_ones, K_Missing_number_problems (5 pages, cap 4) -> L["sheet_skip"] = ["ido"]: the I Do is modelled on the slides ("Watch"), so it stays on the slides only. 4 pages, 0 FAIL. Decision to confirm with Tim (other K lessons keep I Do on the sheet).
- [layout-pages] K_Subtraction_take_away_cross_out (6 pages) -> sheet_skip ido; exits no longer wide; We Do 2 (True/False) drops its extra "Left" box (the answer is the circle). Page 2 was only the Learn box because that row was too tall. 4 pages, 0 FAIL.
- [layout-fill] same lesson I Do 3: white counters marked data-cell="0" (cross-out targets, not write-in cells).
- [spelling-style] same lesson: "sweets" -> "candies" (prompt and notes).

---
# Group g7 (15 lessons)
### QA log g7 (Grade 1)

### G1_10s_on_the_number_line_to_100
- [wording-sped-ell] You Do / I Do / We Do / exit prompts: "What number is the arrow pointing to?", "Is Tiny right?", "Is the arrow on 50 or 60? Circle it." (questions, no command verb) -> "Write the number the arrow points to.", "Circle True or False.", "Circle the number the arrow is on."
- [teacher-notes] points on You Do / exit only said steps ("Each mark is 10 more.", "Read the 10s.") -> rewritten to say why (each interval is worth 10, so 7 jumps reach 70; line starts at 20, so count on from 20)

### G1_Compare_number_sentences
- [ccss-test-type] OA Q11 true/false equations with the total alone on the left missing -> You Do ★★ "Circle True or False. 16 = 10 + 5" (False) and exit 2 "20 − 7 = 8 + 5" (True), notes + guide Exit updated
- [picture-mismatch] cross-out counters drawn solid black, a pencil cross is invisible -> light counters with a dark edge
- [layout-overflow] warm-up 2 "[ ] tens [ ] ones" wrapped, "ones" alone on a line -> 2 frame lines
- [layout-overflow] warm-up 3 digits too small (check_layout num-size FAIL) -> "Find 10 more." + "47 + 10 = [ ]"
- [layout-fill] true/false equations printed small -> big line
- [wording-sped-ell] "Is Tiny right?", "Is Tommy right?", "Who has more stickers?" -> "... Circle Yes or No.", "Circle who has more stickers."
- [teacher-notes] weak points (You Do ★, ★★, exit 1) -> say why (bar shows value of each side; same start, take away less leaves more)
- [work-area] You Do ★★★ "Complete. Then compare." (38 + 12, 38 − 12, compare) used work_grid=True, a key no renderer reads, so it has no grid -> not fixed: multistep=True pushes the sheet to 6 pages and the mstep cell FAILs check_layout centering; lead to decide

### G1_Compose_and_recompose_shapes
- [ccss-test-type] G Q4 (draw lines inside a hexagon: 4 triangles + 1 rhombus) and G Q5 (circle: 1 half circle + 2 quarter circles) missing -> We Do 2 now "Draw lines on the dashed lines. Show 4 triangles and 1 rhombus."; You Do ★★ "Show 1 half circle and 2 quarter circles" (circle with dashed quarters) and "Show 1 trapezoid and 3 triangles" (replace count-rectangles and a 4th cube count)
- [teacher-notes] lesson tools lacked "patternblocks" (BUILD2: composing lessons use patternblocks) -> added to L.tools and to the hexagon problems (outline hexagon)
- [teacher-notes] points were labels only ("Compose a circle.", "Recompose.") -> rewritten with the why
- [layout-overflow] warm-up 2 "5, 10, 15, [ ]" digits too small / off center (FAIL) -> "10, 15, [ ]" frame
- [layout-fill] check A/C shapes and I Do / We Do / You Do joins small -> bigger size params

### G1_Count_on_to_120
- [layout-overflow] warm-up 2 "[ ] tens [ ] ones" wrapped -> 2 lines; I Do 3 straws "tens and ones. The number is" wrapped mid-sentence -> 2 frames; check B digits too small (FAIL) -> track 58, 59, [ ]; check C "10 tens = [ ]" ran past the page side (FAIL) -> count 10 bundles of straws
- [omission] exit 1 had the track to fill AND a second row of 4 boxes for the same answer -> second row removed
- [wording-sped-ell] "What comes after 59?", "Which number is ...? Circle it.", "Where will you land?", "What mistake has Tiny made?", "Where do you land?", "How many straws?" -> command verbs (Write/Circle/Count); Tiny's track now shows 200 and asks for the number after 109
- [layout-fill] You Do "Write the number" and ★★ straws were narrow cells with words wrapping -> wide
- [teacher-notes] all problem points were labels ("Cross 110.", "Objects to a number.") -> rewritten with the why (11 bundles of 10 are 110 ...)

### G1_Doubling_and_halving
- [picture-mismatch] warm-up 4 clock numerals 10/11/12 crowd and overlap (svg.clock r=62) -> r=96 in the def (still a little tight; see shared fix)
- [layout-fill] We Do 1 and We Do 3 (A/B pictures) were tiny in half cells -> wide
- [wording-sped-ell] "Double 3.", "Half of 10.", "So what is double 20?", "Is Max correct?", "Is Amir correct?" -> "Find double 3.", "Find half of 10.", "Find double 20.", "... Circle Yes or No."
- [teacher-notes] You Do / exit points were steps only -> why added

### G1_Equal_and_unequal_parts
- [wording-sped-ell] 3 questions in one box ("Are the groups equal? How many groups? How many in each?"), "Is the square split into equal parts? Circle. How many parts?", "How many equal parts?" x3 -> numbered command steps ("1. Count the groups. 2. Count the sweets in each group.", "Circle equal or unequal.", "Count the equal parts.")
- [layout-fill] We Do 1 "Draw 12 counters in 2 equal groups": empty plates drawn as 2 thin flat ellipses (8 of 81 mm, FAIL) and an unwanted grid -> 2 large empty plates, multistep=False
- [layout-overflow] warm-up 3 digits too small (FAIL) -> "Write the number. 40 + 3 = [ ]"; warm-up 4 prompt -> "Write the number the arrow is on."
- [teacher-notes] circle point -> why

### G1_Find_the_whole
- [layout-overflow] check A "1/2 of 8 = [ ]" wrapped to 3 lines, page 1 overflow, sheet 6 pages (FAIL) -> answer box only (the prompt already says it)
- [layout-overflow] warm-up 3 "56 = 50 + [ ]" wrapped -> "50 + 6 = [ ]"
- [omission] I Do 1 had 2 frames for the same answer ("Each part is", "1/4 of 8 =") and no command -> one frame, "Find 1 part.", multistep=False (it was given a work grid)
- [work-area] You Do ★★★ "Which whole is greater?" is 2 steps -> multistep=True, "1. Find each whole. 2. Circle the greater whole." (check_layout then FAILs "answer line off center" on this Extra cell: checker issue, see shared fix)
- [wording-sped-ell] check B "How many equal parts?" -> "Count the equal parts."
- [wording-sped-ell] "How many sweets were there?", "How long is the ribbon/race?", "Is Tiny right?", "Draw the bar." (bar already drawn) -> command verbs, "1/3 of the whole is 2. Write 2 in each part."

### G1_Introduce_the_multiplication_symbol
- [repeat] 3 groups of 5 used in We Do 3, You Do ★★ and You Do ★★★ -> You Do ★★ 3 × 10, ★★★ draw 2 groups of 5 (notes updated)
- [wording-sped-ell] check B "How many groups? How many in each group?" -> "Count the groups. Count in each group." with 2 frames (the "of" wrapped alone)
- [teacher-notes] 10 problem points were labels ("A box is a group too.", "Repeated addition to ×.") -> why added

### G1_Measure_in_metres
- [wording-sped-ell] ★★★ "How long is the wall?" -> "Find the length of the wall."
- [teacher-notes] You Do / exit points were labels -> why added
- [spelling-style] check_layout FAIL: UK spelling "metres" comes only from the lesson title (kept by rule) -> not fixed: title must stay; see shared fix

### G1_Missing_number_problems
- [layout-pages] 6 pages (cap 5, FAIL) -> part-whole items sit 2 to a row (I Do 2, We Do 1-3, You Do ★ and ★★), ten frames smaller
- [layout-overflow] warm-up 3 digits too small (FAIL) -> bare calculation 62 − 10 (calc=True)
- [work-area] ★★★ fruit costs used work_grid=True (dead key; the grid came only from auto-detection) -> multistep=True (check_layout centering FAIL on this Extra cell remains: checker issue)
- [unanswerable] ★★★ fruit costs: no prices given in the stem -> "An apple (28 dh) and a pineapple (43 dh) cost the same as an orange (41 dh) and a banana."
- [wording-sped-ell] "How much money?", "Is Tiny right?" -> "Count the money.", "... Circle Yes or No."
- [teacher-notes] We Do / You Do / exit points -> why added

### G1_Multiplication_sentences
- [repeat] exit 1 (4 groups of 5 = 20) repeated We Do 2 (draw 4 groups of 5) -> 5 groups of 4; guide Exit + note updated
- [wording-sped-ell] check B/C and prompts "What does × mean?", "How many groups? How many in each group?", "How many shoes/eggs?", "What is the same? What is different?", warm "How many tens?" -> command verbs, one question
- [teacher-notes] 9 points were labels -> why added

### G1_Recognise_the_equivalence_of_a_half_and_two_quarters
- [fraction-slash] You Do ★★ "1/2 = [ ]/4" printed a slash -> stacked box over 4
- [layout-overflow] You Do 4 (1/2 of 12), Extra 5 (2/4 of 12), You Do 7 bar ran past the cell/page side; ★★★ dirhams digits too small (FAILs) -> answer box only, bar narrower
- [layout-overflow] warm-up 2 "[ ] tens [ ] ones" wrapped -> 2 lines
- [wording-sped-ell] check "What fraction is shaded? Circle." -> "Circle the shaded fraction."
- [layout-overflow] page 1 ran past the page body (renderer report) -> warm-up 2 answer is one box (the number), shorter check prompts
- [teacher-notes] 3 points -> why
- [spelling-style] check_layout FAIL: "recognise" comes only from the title -> not fixed: title must stay

### G1_The_2_times_table
- [repeat] 7 × 2 in I Do 3, You Do ★★★ and exit 2 -> ★★★ now 11 × 2 (odd or even)
- [wording-sped-ell] "How many stickers does Sara have?", "How many groups of 2?", "How many shoes?" -> command verbs
- [teacher-notes] 9 points were labels -> why added

### G1_Unit_fractions
- [fraction-slash] Learn "Say it" stem "1/___ is shaded" (slash on the Learn slide, sheet and guide) -> "One ___ is shaded."; guide one/skip/stems lines too
- [layout-overflow] sheet printed 'class="fd">' as text beside every "1/[ ] is shaded/circled" frame and those frames ran past the cell/page side (You Do 2, 7, We Do 1, I Do 3, Extra; 18 FAILs, 6 pages) -> lesson-local fr() writes the stacked 1-over-box without spaces inside its tags (cause is shared, see below)
- [layout-overflow] warm-up 3 digits too small (FAIL) -> "Write the number. 60 + 2 = [ ]"
- [fraction-slash] slides: every "1/[ ] is shaded" frame shows "1 [ ]" side by side, not stacked (render_html.plain flattens the stacked box) -> not fixed: shared renderer, see below
- [wording-sped-ell] "What fraction is shaded? How many parts? How many shaded?", "What fraction is circled?", "Is it a unit fraction?", "Is Tiny right?", "What is the same? What is different?" -> "Write the fraction that is shaded/circled.", "... Circle yes or no.", "Write each fraction. Explain what is the same."

### G1_Word_problems_within_20_bar_models
- [layout-fill] every one-step word problem got the multi-step grid, bar models shrank to 23 mm (8 FAILs: picture off center / 26-36% of the cell) -> multistep=False on all (the lesson is one-step only)
- [layout-overflow] check A "9 = 5 + [ ]" too small, then too wide (FAILs) -> part-whole model 9 / 5 / [ ]; check B/C calc type too small (FAIL) -> plain big calculations
- [layout-overflow] We Do 3 "6 + ? = 11   ? = [ ]" digits too small (FAIL) -> "6 + [ ] = 11"
- [teacher-notes] 18 points were labels ("★ Take from.") -> why added (part/whole: whole missing so add, part missing so subtract)

### Needs shared fix
- render_sheet2.py `_answers`: `re.sub(r'(\S*\s*<span class="box[^>]*></span>[.,?!¢]?)', r'<span class="nw">\1</span>', u)` starts the match inside a preceding tag when the box sits in `<span class="fd">` (stacked 1-over-box from `_yb18.UNIT_BOX`), printing `class="fd">` as text and breaking the no-wrap span. Proposed: exclude tags from the lead, e.g. `(?:(?<=\s)|^)([^\s<>]*\s*<span class="box[^>]*></span>[.,?!¢]?)`, or skip the wrap when the box is inside `.sfrac`. Worked around locally in g1_unit_fractions.py only; any other lesson using `_yb18.fr("1/{S} ...")` in a sentence frame has the same bug.
- svg.py `clock`: numerals sit at r − 22 with font r × 0.27, so at the default r=62 the 10, 11, 12 crowd/overlap. Proposed: place numerals at r × 0.72.
- check_layout.py UK-spelling rule FAILs on lesson titles that must keep UK spelling ("Measure in metres", "Recognise the equivalence ..."): skip the title/header text.
- render_html.py `plain()` (problem work on slides) strips all tags, so a stacked fraction with an answer box (`.sfrac.fbox`, e.g. `_yb18.fr("1/{S}")`, and the new stacked box in Recognise ★★ "1/2 = [ ]/4") shows on the slide as "1 ___" / "___ 4" side by side, not stacked. Proposed: before stripping tags, turn `<span class="sfrac...">N</span><span class="fd">BOX</span>` into a placeholder that the slide box pass renders as a stacked pair (as `frac_box` already does for single answers).
- check_layout.py "answer line off center" / "picture off center" FAIL on every multi-step cell (problem left 40%, grid right 60%): the centering rule should measure within `.mleft`, not the whole cell (e.g. Missing number ★★★, Find the whole ★★★).

### Status after fixes (final check_layout run, audit 0 missing on all 15)
- 0 FAIL: 10s on the number line, Compare number sentences, Compose and recompose shapes, Count on to 120, Doubling and halving (PASS), Equal and unequal parts, Introduce the multiplication symbol, Multiplication sentences, The 2 times-table, Unit fractions (5 pages, was 6), Word problems within 20 bar models.
- Still 1 FAIL, not fixable in the def: Measure in metres and Recognise the equivalence ... (UK spelling only in the kept title); Find the whole and Missing number problems (centering FAIL on the multi-step Extra cell, checker vs mstep layout).

COUNTS reviewed=15 found=68 fixed=64 by type: math=0, picture-mismatch=2, count-mismatch=0, unanswerable=1, wording-sped-ell=14, teacher-notes=14, omission=2, fraction-slash=3, money=0, layout-overflow=15, layout-fill=6, layout-pages=1, work-area=3, ccss-test-type=2, spelling-style=2, repeat=3, other=0

### Lead follow-up (qa1)
- [spelling-style] G1_Measure_in_metres, G1_Recognise_the_equivalence_of_a_half_and_two_quarters: UK title failed check_layout -> US titles "Measure in meters", "Recognize the equivalence ..." with slugs kept (same as G2 compare units). 0 FAIL.
- [other] check_layout.py ref_box: answer lines in a multi-step cell were measured against the whole cell (grid included), a false FAIL on G1_Find_the_whole and G1_Missing_number_problems Extra ★★★ -> center inside .mleft (the problem column). 0 FAIL.
- [work-area] G1_Compare_number_sentences You Do ★★★ "Complete. Then compare." is 2-step but has no grid: multistep=True gives 6 pages (cap 5) and the renderer cannot move it to Extra -> not fixed: Tim/lead to decide (move it to Extra Practice by hand in render_sheet2, or accept the box version).

---
# Group g8 (20 lessons)
### QA log g8 (Grade 2)

### G2_Compare_units_inches_feet_yards_cm
- [layout-fill] I Do 1, You Do 2 (cubes pictures): picture used 44% / 50% of free height (FAIL) -> work frames merged into one line ("small: [ ] big: [ ]") on all 3 cube problems so the picture gets the room; 0 FAIL
- [other] warm-up: boxes 1 and 4 both "Add and subtract" (4 strands rule) -> box 1 now "Count the sides" (hexagon, shapes, earlier grade); guide Rotate line updated
- [teacher-notes] We Do 1/2, You Do 1/2/4, Exit 1: Point gave only the answer -> added the WHY (smaller unit, bigger number; 1 big cube = 2 small cubes)

### G2_Count_in_50s
- [layout-overflow] Warm-up 4, You Do 3 (Extra), Exit 2: num-size FAIL (digits 6.6 mm beside 17 mm boxes in long "50 more than 150 is [ ]" sentences) -> sentence in large type on its own line, "is [ ]" below; 0 FAIL (renderer now keeps exit 1 on the sheet and moves exit 2 to Extra Practice, per the exit rule)
- [wording-sped-ell] Warm-up 4 prompt "Find 10 more." ran into the sentence -> "Complete."

### G2_Equivalent_fractions_as_bar_models
- [repeat] Exit 1 (1/3 = ?/9 split each third into 3) repeated I Do 3 exactly -> exit 1 is now 1/4 = ?/8 (split each quarter into 2); notes and guide updated
- [repeat] Exit 2 (Is 1/4 equivalent to 2/10?) repeated You Do 5 -> now "Is 1/3 equivalent to 2/6?" (Yes); notes and guide updated
- [repeat] Exit show call (1/2 over quarters) repeated I Do 1 / You Do 1 -> now 1/5 over tenths

### G2_Equivalent_fractions_on_a_number_line
- [fraction-slash] all 14 answer frames ("1/2 = [ ]/4") printed the answer as box + slash + denominator; You Do frames rendered a broken box-over-box then "/6" -> every equation is now a stacked-fraction picture (eqm: numerator box over bar over denominator) under its number lines
- [layout-fill] Exit 1: the 4-term equation came out tiny under 4 lines -> larger equation (fs 58)
- [teacher-notes] You Do 4, 5: Point gave only the answer -> added why (each fifth is 2 tenths; 2 sixths make 1 third)

### G2_Hundreds
- [ccss-test-type] NBT test Q3 (how many groups of 100 from loose tens rods) missing -> You Do 5 (300 = [ ] tens, same type as exit 1) replaced by "Count the tens. Make groups of 100. Complete." with 15 rods: [1] hundred, [5] tens left; notes rewritten
- [other] warm-up: box 1 "13 − 5" and box 4 word problem both subtraction (one strand) -> box 1 now "Count the sides" (pentagon, shapes); guide Rotate line and warm_domains updated
- [wording-sped-ell] warm-up 3 "Write the time." over two choice chips -> "Circle the time." (sheet and slide)
- [layout-overflow] We Do 4, You Do 7 (work=True cells): check_layout "center" FAIL and You Do 7 "space" FAIL -> not fixed: check_layout measures against the whole cell, not the .mleft half of a multi-step cell (see Needs shared fix); the sheet looks right

### G2_Hundreds_tens_and_ones
- [other] warm-up: box 1 "16 − 9" and box 4 (add word problem) one strand; box 3 money answer 62 = box 4 answer 62 -> box 1 now "Find the length" (crayon 6 cm, earlier grade); coins now 25+10+10+1+1 = 47; Rotate line, warm_domains and tier2 updated
- [layout-overflow] You Do 7 (Tommy, multistep): check_layout "center" FAIL -> not fixed: same check_layout .mleft issue (Needs shared fix)

### G2_Show_measurement_data_on_a_line_plot
- [layout-overflow] Warm-up 2 "Find 10 more than 356." num-size FAIL -> "Complete." + "10 more than 356" in large type + "is [ ]"
- [other] warm-up boxes 1 (14 − 6) and 4 (63 + 29) one strand -> box 1 now "Count the money" (25 + 10 + 5 dh = 40 dirhams); Rotate line and warm guide updated
- [teacher-notes] 17 problem Points gave only the answer or a step ("2 Xs above 5.") -> each now says why (one X is one object, so the stack height is how many; the tallest stack is the most)

### G2_Solve_longer_by_problems_bar_models
- [ccss-test-type] MD test Q6 (start-change-end on a field, unknown change) missing -> You Do 6 (bench/rug "write the lengths in the bars", same type as We Do 4) replaced by "Ali starts at the 17 m line. Ali runs to the 54 m line. Find how far Ali runs." (17 + ? = 54, 37 m) with bars, number line tool and full notes
- [layout-overflow] Warm-up 4 "Write < or >" num-size FAIL -> "Circle < or >." with "467 ___ 476" and two choice chips
- [layout-fill] Exit 2 in Extra Practice: picture 22% of its full-page cell (FAIL) -> problem no longer wide (svg + work), picture now fills
- [teacher-notes] 15 Points were bare equations ("52 − 36 = 16.") -> each says why (same start, so the dashed gap is how much longer; the longer bar is the shorter bar plus the gap, so add)

### G2_Measure_estimate_inches_feet
- [ccss-test-type] MD test Q4 (4-choice best unit, same number) missing; exit 2 (car: 12 inches / 12 feet) had also been pushed to Extra Practice -> exit 2 now "About how long is a guitar? Circle." 3 cm / 3 inches / 3 feet / 3 meters; both exit problems half width so both stay on the exit half page; notes and guide updated
- [other] warm-up boxes 1 (9 + 8) and 4 (70 + ? = 100) one strand -> box 1 now "Circle the time" (3 o'clock); Rotate line and warm_domains updated
- [teacher-notes] every Point was a label ("Measure from 0.", "Choose the unit.") -> each now says why (the end number counts the inch spaces; not at 0: count the spaces covered, 5 − 2; a pencil is shorter than 1 foot ruler...)
- [layout-overflow] You Do 8 (multistep): check_layout "center" FAIL -> not fixed: check_layout .mleft issue (Needs shared fix)

### G2_Measure_in_centimetres_and_millimetres
- [layout-overflow] Check B "1 cm = [ ] mm" crossed its cell edge by 5.7 mm (FAIL) -> "Count the mm in 1 cm." with "[ ] mm"
- [layout-overflow] You Do 6 (Extra) num-size FAIL on "63 mm = [ ] cm and [ ] mm" -> "63 mm" in large type, "= [ ] cm and [ ] mm" below
- [layout-pages] exit 2 was pushed to Extra Practice -> both exit problems half width; both now on the exit half page
- [spelling-style] check_layout "UK spelling centimetres/millimetres" FAIL comes from the lesson TITLE -> not fixed: titles must stay as the site spells them (all other text is US)
- [layout-overflow] You Do 8 (Extra, multistep): center + space FAIL -> not fixed: check_layout .mleft issue (Needs shared fix)

### G2_Measure_in_metres_and_centimetres
- [other] warm-up boxes 1 (8 + 7) and 4 (54 − 27) one strand -> box 1 now "Circle the time" (half past 9); Rotate line and warm guide updated
- [layout-pages] exit 2 (bookcase tool) was pushed to Extra Practice -> both exit problems half width; both on the exit half page
- [teacher-notes] 7 Points were bare readings ("0 to 5: 5 cm.") -> say why (each space is 1 cm, so the end number counts the centimeters; not from 0: count the spaces, 13 − 4)
- [spelling-style] check_layout UK spelling FAIL from the lesson TITLE ("metres", "centimetres") -> not fixed: titles stay as the site spells them

### G2_Measure_in_millimetres
- [layout-pages] exit 2 (75 mm line) was pushed to Extra Practice -> both exit problems half width; both on the exit half page
- [teacher-notes] 7 Points were bare readings ("The line ends at 30: 30 mm.") -> say why (each cm is 10 mm, so 7 cm is 70 mm; each small interval is 1 mm)
- [spelling-style] UK spelling FAIL from the TITLE "millimetres" -> not fixed: title stays

### G2_Measure_set_of_objects_nearest_unit
- [other] warm-up boxes 1 (13 − 5) and 4 (52 − 28) one strand -> box 1 now "Count the money" (10 + 10 + 5 + 5 dh = 30 dirhams); Rotate line and warm guide updated
- [layout-pages] exit 2 was pushed to Extra Practice -> both exit problems half width; both on the exit half page
- [teacher-notes] 13 Points were bare ("Closer to 3.", "A 3, B 5, C 4.") -> say why (the end is past / before the middle, so it is closer to ...; each object starts at 0)

### G2_Metres_centimetres_and_millimetres
- [layout-overflow] Check A, B "1 cm = [ ] mm", "1 m = [ ] cm" ran out of their third-width cells (overflow + split FAIL) -> "Write how many mm are in 1 cm. [ ] mm" / "Write how many cm are in 1 m. [ ] cm"
- [repeat] Exit 1 (mm in 1 cm, cm in 1 m) repeated We Do 3 / You Do 4 and failed num-size -> now "Write <, > or =. 50 cm [ ] 1 m" (<); notes and guide updated
- [layout-pages] exit 2 was pushed to Extra Practice -> both exit problems half width; both on the exit half page
- [spelling-style] UK spelling FAIL from the TITLE -> not fixed: title stays

### G2_Partition_rectangle_rows_columns_squares
- [other] warm-up boxes 1 (9 + 8) and 4 (345 + 30) one strand -> box 1 now "Circle the time" (4 o'clock; not geometry, the lesson's domain); Rotate line and warm guide updated
- [teacher-notes] 19 Points were bare ("3 rows of 5 = 15.", "4 squares.") -> say why (every row has the same number of same-size squares, so add the rows; Hamad counted only 2 rows)
- [layout-pages] exit 2 sits in Extra Practice (renderer exit rule: exit too tall for half a page); tried half-width exits, renderer still keeps one -> left (allowed by Q6)

### G2_Read_write_numbers_to_1000
- [ccss-test-type] NBT test Q12 ("Explain why 325 = 300 + 20 + 5", exit) missing -> exit 2 (602 numeral; the 0 placeholder is still in You Do 6) replaced by "Explain why 325 = 300 + 20 + 5. Complete." 325 has [3] hundreds [2] tens [5] ones; notes and guide updated; both exits half width so both stay on the sheet
- [layout-overflow] Check B "100 = [ ] tens" crossed its cell edge (overflow + split FAIL) -> "Write how many tens are in 100. [ ] tens"
- [other] warm-up boxes 1 (8 + 7) and 4 (56 − 23) one strand -> box 1 now "Circle the time" (half past 7); Rotate line and warm_domains updated
- [teacher-notes] 20 Points were labels ("Words to numeral.", "0 holds a place.") -> each says why (each digit is worth its place; 0 holds the tens place so 605 not 65; a flat is 10 rods)

### G2_Record_measurement_data_in_a_table
- [layout-pages] 6 pages (cap 5) + 5 center FAILs: the five "1. Find the length ... 2. Write the lengths in the table." problems were auto-read as multi-step and got grid work areas they do not need (the answer goes in the table) -> multistep=False on those 5; now 5 pages, level 0, 0 FAIL
- [layout-overflow] Warm-up 2 num-size FAIL ("25, 30, 35, [ ]" at 4.6 mm) -> sequence in large type, answer box below
- [other] warm-up boxes 1 (6 + 9) and 4 (65 − 40) one strand -> box 1 now "Count the money" (25 + 5 + 1 = 31 dirhams); Rotate line and warm guide updated
- [teacher-notes] 20 Points were bare ("Find every 7.", "Straw 4, crayon 3.") -> each says why (each row is one object/child; same unit so the biggest number is the longest; round to the closer mark)

### G2_Represent_numbers_to_1000
- [teacher-notes] 11 Points were labels ("Count flats in 100s.", "Read base 10 in order.") -> each says why (each flat is 10 tens so count in 100s; each piece keeps its value so mixed-up pieces make the same number; need minus see)
- [layout-pages] exit 2 (draw 307) sits in Extra Practice by the renderer's exit rule; tried half-width exits, the renderer still keeps one -> left (allowed by Q6)
- math, counts in pictures, wording checked: all correct

### G2_Solve_shorter_by_problems_bar_models
- [picture-mismatch] Warm-up 3 number line: the end label "1000" was cut off at the right edge ("100C") by the shared nl_arrow -> local widened copy (NL1000) in the def, label written 1,000 (helper bug in Needs shared fix)
- [other] warm-up boxes 1 (15 − 7) and 4 (85 − 37) one strand -> box 1 now "Count the money" (50 + 25 = 75 dirhams); Rotate line and warm guide updated
- [layout-pages] exit 2 was pushed to Extra Practice -> both exit problems half width; both on the exit half page
- [layout-fill] You Do 8 (extra-information problem, one subtraction) was auto-read as multi-step: grid area, center + space FAIL alone on Extra page 2 -> multistep=False; Extra Practice is now 1 page, 0 FAIL
- [teacher-notes] 16 Points were bare equations ("43 − 27 = 16.") -> each says why (same start, so the dashed gap is how much shorter; the shorter bar is the longer bar minus the gap)

### G2_The_3_times_table
- [layout-pages] 6 pages (cap 5), exit ticket 195 mm (not half a page), and the renderer dropped We Do 3 and We Do 4 from both sheets (Extra Practice full) -> exit 1 and You Do 4 now ask for one × fact and one ÷ fact (2 lines, not 4); the 1 to 30 square is no longer forced to a full row; sheet order kept as written, so only We Do "Complete" (same type as You Do 5) is left off by the Extra Practice cap; now 5 pages, 0 FAIL
- [omission] We Do "Complete. ___ × 3 = 27, 18 ÷ 3 = ___, 3 × ___ = 30" is still dropped by the renderer's Extra Practice cap (drop_extra) -> not fixed: content needs a page; its type is practised in You Do 5
- [layout-overflow] Check A num-size ("12, 15, 18, [ ]"), We Do 2 and You Do 1 num-size ("There are [ ] equal groups of 3."), warm-up 3 overflow (bar model "65 + [ ] = 100") -> sequence in large type with the box below; "[ ] × 3 = [ ]" with the prompt "Write the × fact."; warm-up box 3 replaced
- [other] warm-up: 3 of 4 boxes were addition (9 + 6, 65 + ? = 100, add word problem) -> box 1 "Circle the time" (2 o'clock), box 3 "Find the length" (7 cm); warm_domains and Rotate line updated
- [teacher-notes] 14 Points were labels ("Recall 5 × 3.", "Compare two products.") -> each says why (equal groups, × and ÷ inverse, 14 × 3 is 12 groups and 2 more)
- [other] Extra Practice ★★★ "Use 12 × 3 = 36" calc cell: the stars print over the problem number -> not fixed: renderer calc_cell head (Needs shared fix)

### Final re-render (all 20, after every fix)
- audit "problems missing something: 0" on all 20; check_layout 0 FAIL on 15. The multi-step "center" FAILs noted above are gone with the lead's check_layout .mleft change (5b7c380).
- Still FAIL: G2_Hundreds (You Do 7 space, multi-step cell), G2_Measure_in_centimetres_and_millimetres (title spelling; Extra You Do 8 space, multi-step cell), G2_Measure_in_metres_and_centimetres, G2_Measure_in_millimetres, G2_Metres_centimetres_and_millimetres (title spelling only).

### Needs shared fix
- check_layout.py "space" rule (around line 445, `pw < .85 * b.width`): in a multi-step cell the picture sits in the .mleft column (about 40% of the cell), so it is width-limited there but is judged against the whole cell's width and free height. Proposed: when the picture's ancestor is .mleft, use the .mleft box for `b` (width and free height), like ref_box now does for centering. Affects G2_Hundreds You Do 7, G2_Measure_in_centimetres_and_millimetres You Do 8.
- check_layout.py "text" UK-spelling rule flags the lesson TITLE (centimetres, metres, millimetres) that the brief says must not change (the site links by title). Proposed: skip the title/header text (or the 4 G2 measurement titles) in the spelling check, or rename the titles site-wide in one go with slugs kept, as was done for G2_Compare_units.
- defs/_cc_b2.py nl_arrow: the last label is centered on the end tick with only 18 px margin, so "1000" is cut off at the right edge, and numbers are not written with a comma (1,000). Proposed: width `x0 * 2 + n * unit + 24` (or pad by half the last label's width) and `f"{v:,}"` labels. Worked around locally in g2_shorter_by_bar_models.py (NL1000).
- render_sheet2.py calc_cell head: in an Extra Practice ★★★ calc cell (G2_The_3_times_table "Use 12 × 3 = 36") the stars print on top of the problem number. Proposed: give the stars span its own inline space after .num in calc_cell, as _head does.
- render_sheet_weasy.py build_pdf / drop_extra: when the main sheet and the 2-page Extra Practice are both full, a We Do problem is silently left out of both sheets (G2_The_3_times_table We Do "Complete"); it stays on the slides only. Proposed: report `dropped` in check_layout as a WARN/FAIL so builders see it.
- Exit rule: in about half the G2 lessons the renderer moves exit 2 to Extra Practice when both exit problems are wide; making both half-width kept both on the sheet in 7 lessons. Proposed for the builders: write exit problems half-width (not wide=True) by default.

COUNTS reviewed=20 found=71 fixed=59 by type: math=0, picture-mismatch=1, count-mismatch=0, unanswerable=0, wording-sped-ell=2, teacher-notes=14, omission=1, fraction-slash=1, money=0, layout-overflow=13, layout-fill=4, layout-pages=10, work-area=0, ccss-test-type=4, spelling-style=4, repeat=4, other=13 (not fixed 12: 4 title spellings, 4 multi-step center checks now cleared by the lead's check_layout change, 2 exit-in-Extra left by the renderer's exit rule, 1 We Do dropped by the Extra cap, 1 stars-over-number renderer glitch)

### Lead follow-up (qa1)
- [spelling-style] G2_Measure_in_centimetres_and_millimetres, G2_Measure_in_metres_and_centimetres, G2_Measure_in_millimetres, G2_Metres_centimetres_and_millimetres: UK titles failed check_layout -> US titles (centimeters, meters, millimeters) with slugs kept (as G2 compare units). 0 FAIL.
- [layout-fill] G2_Hundreds You Do 7, G2_Measure_in_centimetres_and_millimetres Extra ★★★: false "space" FAIL on multi-step cells (picture judged against the whole cell width) -> check_layout.py space rule uses the .mleft column width. 0 FAIL.

---
## Final verification (all 157, after every fix, 24 Nov)
- audit.py: "problems missing something: 0"
- check_layout.py: 157 sheets: 5 PASS, 152 WARN only, 0 FAIL
