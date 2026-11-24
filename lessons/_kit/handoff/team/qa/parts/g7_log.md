# QA log g7 (Grade 1)

## G1_10s_on_the_number_line_to_100
- [wording-sped-ell] You Do / I Do / We Do / exit prompts: "What number is the arrow pointing to?", "Is Tiny right?", "Is the arrow on 50 or 60? Circle it." (questions, no command verb) -> "Write the number the arrow points to.", "Circle True or False.", "Circle the number the arrow is on."
- [teacher-notes] points on You Do / exit only said steps ("Each mark is 10 more.", "Read the 10s.") -> rewritten to say why (each interval is worth 10, so 7 jumps reach 70; line starts at 20, so count on from 20)

## G1_Compare_number_sentences
- [ccss-test-type] OA Q11 true/false equations with the total alone on the left missing -> You Do ★★ "Circle True or False. 16 = 10 + 5" (False) and exit 2 "20 − 7 = 8 + 5" (True), notes + guide Exit updated
- [picture-mismatch] cross-out counters drawn solid black, a pencil cross is invisible -> light counters with a dark edge
- [layout-overflow] warm-up 2 "[ ] tens [ ] ones" wrapped, "ones" alone on a line -> 2 frame lines
- [layout-overflow] warm-up 3 digits too small (check_layout num-size FAIL) -> "Find 10 more." + "47 + 10 = [ ]"
- [layout-fill] true/false equations printed small -> big line
- [wording-sped-ell] "Is Tiny right?", "Is Tommy right?", "Who has more stickers?" -> "... Circle Yes or No.", "Circle who has more stickers."
- [teacher-notes] weak points (You Do ★, ★★, exit 1) -> say why (bar shows value of each side; same start, take away less leaves more)

## G1_Compose_and_recompose_shapes
- [ccss-test-type] G Q4 (draw lines inside a hexagon: 4 triangles + 1 rhombus) and G Q5 (circle: 1 half circle + 2 quarter circles) missing -> We Do 2 now "Draw lines on the dashed lines. Show 4 triangles and 1 rhombus."; You Do ★★ "Show 1 half circle and 2 quarter circles" (circle with dashed quarters) and "Show 1 trapezoid and 3 triangles" (replace count-rectangles and a 4th cube count)
- [teacher-notes] lesson tools lacked "patternblocks" (BUILD2: composing lessons use patternblocks) -> added to L.tools and to the hexagon problems (outline hexagon)
- [teacher-notes] points were labels only ("Compose a circle.", "Recompose.") -> rewritten with the why
- [layout-overflow] warm-up 2 "5, 10, 15, [ ]" digits too small / off center (FAIL) -> "10, 15, [ ]" frame
- [layout-fill] check A/C shapes and I Do / We Do / You Do joins small -> bigger size params

## G1_Count_on_to_120
- [layout-overflow] warm-up 2 "[ ] tens [ ] ones" wrapped -> 2 lines; I Do 3 straws "tens and ones. The number is" wrapped mid-sentence -> 2 frames; check B digits too small (FAIL) -> track 58, 59, [ ]; check C "10 tens = [ ]" ran past the page side (FAIL) -> count 10 bundles of straws
- [omission] exit 1 had the track to fill AND a second row of 4 boxes for the same answer -> second row removed
- [wording-sped-ell] "What comes after 59?", "Which number is ...? Circle it.", "Where will you land?", "What mistake has Tiny made?", "Where do you land?", "How many straws?" -> command verbs (Write/Circle/Count); Tiny's track now shows 200 and asks for the number after 109
- [layout-fill] You Do "Write the number" and ★★ straws were narrow cells with words wrapping -> wide
- [teacher-notes] all problem points were labels ("Cross 110.", "Objects to a number.") -> rewritten with the why (11 bundles of 10 are 110 ...)

## G1_Doubling_and_halving
- [picture-mismatch] warm-up 4 clock numerals 10/11/12 crowd and overlap (svg.clock r=62) -> r=96 in the def (still a little tight; see shared fix)
- [layout-fill] We Do 1 and We Do 3 (A/B pictures) were tiny in half cells -> wide
- [wording-sped-ell] "Double 3.", "Half of 10.", "So what is double 20?", "Is Max correct?", "Is Amir correct?" -> "Find double 3.", "Find half of 10.", "Find double 20.", "... Circle Yes or No."
- [teacher-notes] You Do / exit points were steps only -> why added

## G1_Equal_and_unequal_parts
- [wording-sped-ell] 3 questions in one box ("Are the groups equal? How many groups? How many in each?"), "Is the square split into equal parts? Circle. How many parts?", "How many equal parts?" x3 -> numbered command steps ("1. Count the groups. 2. Count the sweets in each group.", "Circle equal or unequal.", "Count the equal parts.")
- [layout-fill] We Do 1 "Draw 12 counters in 2 equal groups": empty plates drawn as 2 thin flat ellipses (8 of 81 mm, FAIL) and an unwanted grid -> 2 large empty plates, multistep=False
- [layout-overflow] warm-up 3 digits too small (FAIL) -> "Write the number. 40 + 3 = [ ]"; warm-up 4 prompt -> "Write the number the arrow is on."
- [teacher-notes] circle point -> why

## G1_Find_the_whole
- [layout-overflow] check A "1/2 of 8 = [ ]" wrapped to 3 lines, page 1 overflow, sheet 6 pages (FAIL) -> answer box only (the prompt already says it)
- [layout-overflow] warm-up 3 "56 = 50 + [ ]" wrapped -> "50 + 6 = [ ]"
- [omission] I Do 1 had 2 frames for the same answer ("Each part is", "1/4 of 8 =") and no command -> one frame, "Find 1 part.", multistep=False (it was given a work grid)
- [work-area] You Do ★★★ "Which whole is greater?" is 2 steps -> multistep=True, "1. Find each whole. 2. Circle the greater whole."
- [wording-sped-ell] "How many sweets were there?", "How long is the ribbon/race?", "Is Tiny right?", "Draw the bar." (bar already drawn) -> command verbs, "1/3 of the whole is 2. Write 2 in each part."

## G1_Introduce_the_multiplication_symbol
- [repeat] 3 groups of 5 used in We Do 3, You Do ★★ and You Do ★★★ -> You Do ★★ 3 × 10, ★★★ draw 2 groups of 5 (notes updated)
- [wording-sped-ell] check B "How many groups? How many in each group?" -> "Count the groups. Count in each group." with 2 frames (the "of" wrapped alone)
- [teacher-notes] 10 problem points were labels ("A box is a group too.", "Repeated addition to ×.") -> why added

## G1_Measure_in_metres
- [wording-sped-ell] ★★★ "How long is the wall?" -> "Find the length of the wall."
- [teacher-notes] You Do / exit points were labels -> why added
- [spelling-style] check_layout FAIL: UK spelling "metres" comes only from the lesson title (kept by rule) -> not fixed: title must stay; see shared fix

## G1_Missing_number_problems
- [layout-pages] 6 pages (cap 5, FAIL) -> part-whole items sit 2 to a row (I Do 2, We Do 1-3, You Do ★ and ★★), ten frames smaller
- [layout-overflow] warm-up 3 digits too small (FAIL) -> bare calculation 62 − 10 (calc=True)
- [unanswerable] ★★★ fruit costs: no prices given in the stem -> "An apple (28 dh) and a pineapple (43 dh) cost the same as an orange (41 dh) and a banana."
- [wording-sped-ell] "How much money?", "Is Tiny right?" -> "Count the money.", "... Circle Yes or No."
- [teacher-notes] We Do / You Do / exit points -> why added

## G1_Multiplication_sentences
- [repeat] exit 1 (4 groups of 5 = 20) repeated We Do 2 (draw 4 groups of 5) -> 5 groups of 4; guide Exit + note updated
- [wording-sped-ell] check B/C and prompts "What does × mean?", "How many groups? How many in each group?", "How many shoes/eggs?", "What is the same? What is different?", warm "How many tens?" -> command verbs, one question
- [teacher-notes] 9 points were labels -> why added

## G1_Recognise_the_equivalence_of_a_half_and_two_quarters
- [fraction-slash] You Do ★★ "1/2 = [ ]/4" printed a slash -> stacked box over 4
- [layout-overflow] You Do 4 (1/2 of 12), Extra 5 (2/4 of 12), You Do 7 bar ran past the cell/page side; ★★★ dirhams digits too small (FAILs) -> answer box only, bar narrower
- [layout-overflow] warm-up 2 "[ ] tens [ ] ones" wrapped -> 2 lines
- [wording-sped-ell] check "What fraction is shaded? Circle." -> "Circle the fraction that is shaded."
- [teacher-notes] 3 points -> why
- [spelling-style] check_layout FAIL: "recognise" comes only from the title -> not fixed: title must stay

## G1_The_2_times_table
- [repeat] 7 × 2 in I Do 3, You Do ★★★ and exit 2 -> ★★★ now 11 × 2 (odd or even)
- [wording-sped-ell] "How many stickers does Sara have?", "How many groups of 2?", "How many shoes?" -> command verbs
- [teacher-notes] 9 points were labels -> why added

## G1_Unit_fractions
- [fraction-slash] Learn "Say it" stem "1/___ is shaded" (slash on the Learn slide, sheet and guide) -> "One ___ is shaded."; guide one/skip/stems lines too
- [layout-overflow] sheet printed 'class="fd">' as text beside every "1/[ ] is shaded/circled" frame and those frames ran past the cell/page side (You Do 2, 7, We Do 1, I Do 3, Extra; 18 FAILs, 6 pages) -> lesson-local fr() writes the stacked 1-over-box without spaces inside its tags (cause is shared, see below)
- [layout-overflow] warm-up 3 digits too small (FAIL) -> "Write the number. 60 + 2 = [ ]"
- [wording-sped-ell] "What fraction is shaded? How many parts? How many shaded?", "What fraction is circled?", "Is it a unit fraction?", "Is Tiny right?", "What is the same? What is different?" -> "Write the fraction that is shaded/circled.", "... Circle yes or no.", "Write each fraction. Explain what is the same."

## G1_Word_problems_within_20_bar_models
- [layout-fill] every one-step word problem got the multi-step grid, bar models shrank to 23 mm (8 FAILs: picture off center / 26-36% of the cell) -> multistep=False on all (the lesson is one-step only)
- [layout-overflow] check A digits small (FAIL); check B/C calc type too small (FAIL) -> frame line and plain big calculations
- [teacher-notes] 18 points were labels ("★ Take from.") -> why added (part/whole: whole missing so add, part missing so subtract)

## Needs shared fix
- render_sheet2.py `_answers`: `re.sub(r'(\S*\s*<span class="box[^>]*></span>[.,?!¢]?)', r'<span class="nw">\1</span>', u)` starts the match inside a preceding tag when the box sits in `<span class="fd">` (stacked 1-over-box from `_yb18.UNIT_BOX`), printing `class="fd">` as text and breaking the no-wrap span. Proposed: exclude tags from the lead, e.g. `(?:(?<=\s)|^)([^\s<>]*\s*<span class="box[^>]*></span>[.,?!¢]?)`, or skip the wrap when the box is inside `.sfrac`. Worked around locally in g1_unit_fractions.py only; any other lesson using `_yb18.fr("1/{S} ...")` in a sentence frame has the same bug.
- svg.py `clock`: numerals sit at r − 22 with font r × 0.27, so at the default r=62 the 10, 11, 12 crowd/overlap. Proposed: place numerals at r × 0.72.
- check_layout.py UK-spelling rule FAILs on lesson titles that must keep UK spelling ("Measure in metres", "Recognise the equivalence ..."): skip the title/header text.
- check_layout.py "answer line off center" / "picture off center" FAIL on every multi-step cell (problem left 40%, grid right 60%): the centering rule should measure within `.mleft`, not the whole cell (e.g. Missing number ★★★, Find the whole ★★★).
