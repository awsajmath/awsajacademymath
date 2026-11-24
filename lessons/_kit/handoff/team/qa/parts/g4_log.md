# g4 QA log (qa1)

## PK_Find_a_balance
- [wording-sped-ell] I Do 2: prompt "Is the scale balanced?" over 2 scales (asks about one, shows two; no command verb) -> "Find the scale that is balanced."

## PK_Give_instructions_to_build
- [unanswerable] Check B (sheet): "Circle the tower that is the same." did not say which tower is the model (the slide did) -> sheet now "Look at the yellow card. Circle the tower that is the same."
- [spelling-style] We Do 1 note: "with the fence all round" -> "all around"
- [picture-mismatch] We Do 1 / ★★★: _pk_b9d.farm "in_pen" draws the sheep behind the fence slats, hard to see -> not fixed: shared helper (see Needs shared fix)

## PK_Grouping
- [count-mismatch] I Do 1, I Do 2, We Do 1: the loose raisins were drawn AND the same raisins already on the biscuits (6+6, 9+9, 8+8 raisins on screen; also gives the grouping away) -> biscuits drawn empty under the loose raisins
- [count-mismatch] We Do 2: 12 loose cubes plus 4 finished towers of 3 (24 cubes shown, answer given) -> only the 12 cubes (2 rows of 6), towers are built live

## PK_How_many_did_I_add
- [layout-overflow] Warm-up slide box 3: strand tag "Numbers to 20" printed over the 2-line prompt -> not fixed: a shorter tag still overlaps; renderer (see Needs shared fix)

## PK_How_many_did_I_take_away
- [spelling-style] guide gate: "The question is turned round" -> "turned around"

## PK_Identify_a_set
- [wording-sped-ell] Check B: "Find one the same as this." (no mark to make on a sheet) and steps "the drink on top" (the model is on the left, in a yellow box) -> "Circle the one that is the same."; steps "Look at the drink in the yellow box. Circle the one that is the same."
- [layout-overflow] Warm-up answers slide box 1: the reveal "= the red balloon (in the middle)" is drawn over the balloons -> not fixed: renderer (see Needs shared fix)

## PK_Identify_and_name_circles_and_triangles
- [spelling-style] notes and steps: "round the edge", "round its edge", "Go round and round", "Go slowly round" -> "around"
- [layout-overflow] Warm-up slide box 3: strand tag "Numbers to 3" printed over the 2-line prompt -> not fixed: renderer (see Needs shared fix)

## PK_Identify_and_name_shapes_with_4_sides
- [spelling-style] notes: "all the way round", "Trace round a tile" -> "around"

## PK_Identify_more_complex_patterns
- [picture-mismatch] We Do 3: prompt "stomp, dinosaur, dinosaur." but the cards (and the answer) show stamp, clap, clap, stamp (ABBA) -> "Find the sound pattern: stomp, dinosaur, dinosaur, stomp."

## PK_Identify_units_of_repeating_patterns
- [other] We Do 1 "Find the repeat. Show it.": picture already showed the 3 repeats pulled out into boxes (gives the answer away) -> plain pattern line (pline); the class pulls out the repeat
- [spelling-style] ★ Extra prompt/answer/steps "Draw a loop round 1 repeat", "Trace round" -> "around"

## PK_Introduce_zero
- [wording-sped-ell] We Do 2: "Find the dates. Is it zero?" (unclear over 2 plates) -> "Count the dates on each plate. Find zero."

## PK_Make_arrangements_of_10
- [layout-fill] Check B (check_layout FAIL: picture off center, uses 40% of the free height): _pk_b6.tenframe squares were sized as write-in cells (its <g data-cell="0"> marker is ignored by render_sheet2._cells) -> lesson-local _pic() marks each rect data-cell="0"; the 2 frames stacked; now 0 FAIL
- [wording-sped-ell] Extra ★: "Count the moved counters." (the picture shows pom-poms in a circle) -> "Count the pom-poms in the circle. Circle the number."
- [layout-overflow] Warm-up slide box 4: strand tag "Number: 1 more" printed over the 2-line prompt -> not fixed: renderer (see Needs shared fix)
- [spelling-style] Check note: "Practise touch and count" (x2) -> "Practice"

## PK_Make_pairs_odd_and_even
- [wording-sped-ell] Warm-up 1 and 2: "How many fingers?", "How many? Circle the number." (no command verb, no noun) -> "Count the fingers.", "Count the counters. Circle the number."
- [wording-sped-ell] Exit: 2 questions in one line ("Make pairs. Is 6 odd or even? Add 1 more. Odd or even?") -> "1. Make pairs. Circle odd or even. 2. Add 1 more. Say odd or even."
- [spelling-style] ★ prompt/answer/note: "Draw a loop round each pair" -> "around"

## PK_Manipulate_shapes
- [spelling-style] Learn word "turn = spin it round" (sheet vocab, guide) and a flip note "the other way round" -> "around"

## PK_Match_objects
- clean

## PK_Match_pictures_and_objects
- [wording-sped-ell] Check A: "Find one the same as this." (nothing to mark) and steps "the spoon on top" (the model is on the left in a yellow box) -> "Circle the one that is the same."; steps "Look at the spoon in the yellow box. Circle the one that is the same."

## PK_My_day_and_night
- [wording-sped-ell] Exit: "Circle the pictures we see at night." (the cards are things we do, not things we see) -> "Circle what we do at night." (same words as You Do)
- [wording-sped-ell] We Do 2: "Order: first, then." -> "Order the cards: first, then."

## PK_Order_and_sequence_time
- [unanswerable] ★★: "Write 1, 2, 3. Order the towers." did not say the order (short to tall) -> "Order the towers from short to tall. Write 1, 2, 3."
- [wording-sped-ell] Exit: 3 cards but the frame was "First ___, then ___." (the guide asks for first, then, finally) -> "First ___, then ___, finally ___."

## PK_Patterns_and_relationships
- clean

## PK_Patterns_in_the_environment
- [spelling-style] prompts, notes and steps: "pattern round the plate", "counters round a paper plate", "all the way round", "go round a circle", "as you go round", "round a hoop" -> "around" (We Do 3, ★★★ prompt, guide)

## Needs shared fix
- render_html.py (warm-up slide, also the Warm-up answers slide): the strand tag (top right of each box, e.g. "Number", "Numbers to 20", "Subtraction", "Patterns") is drawn on top of the prompt when the prompt wraps to 2 lines (seen in PK_How_many_did_I_add, PK_Identify_and_name_circles_and_triangles, PK_Make_arrangements_of_10, PK_Manipulate_shapes, PK_Identify_more_complex_patterns, PK_Introduce_zero). Proposed: give the prompt a right padding equal to the tag width (or put the tag on its own line above the prompt).
- render_html.py (Warm-up answers slide): a long text answer is drawn large over the picture of box 1, e.g. "= the red balloon (in the middle)" (PK_Identify_a_set, PK_Match_pictures_and_objects). Proposed: put non-numeric answers under the picture at a smaller size (as the Check answers slide does).
- render_html.py:321 and render_slides.py:280: exit slide line "Then tick: ☐ I can do this ..." uses UK "tick"; proposed US "Then check:" (or "Then mark:").
- defs/_pk_b6.py tenframe(): the `<g data-cell="0">` marker does not stop render_sheet2._cells() from sizing the frame squares as write-in cells (it only skips rects/circles that carry data-cell="0" themselves), so a picture ten frame gets a forced min-height and is drawn off center (check_layout FAIL in PK_Make_arrangements_of_10 Check B; worked around in that def). Proposed: put data-cell="0" on each <rect> in tenframe() when write=False.
- defs/_pk_b9d.py farm() "in_pen": the animal is drawn behind the pen's posts and rails, so the sheep "inside the fence" is hard to see (PK_Give_instructions_to_build We Do 1, ★★★). Proposed: draw the pen animal in front of the back rail but between the posts (or lower the front rails), or use a lighter fence.

COUNTS reviewed=20 found=31 fixed=26 by type: math=0, picture-mismatch=2, count-mismatch=2, unanswerable=2, wording-sped-ell=10, teacher-notes=0, omission=0, fraction-slash=0, money=0, layout-overflow=4, layout-fill=1, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=9, repeat=0, other=1
