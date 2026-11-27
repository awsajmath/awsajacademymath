# QA qw1 part w6 log (27 Nov run: full review + 26 Nov additions)

## K_Add_equal_groups
- [layout-fill] I Do 2, Extra 1/3, You Do: groups of 5 drawn 5 in a row made the pictures tiny (I Do 2 box 50% empty) -> P() lays 4 as 2+2 and 5 as 3+2, pictures bigger (I Do 2 45%, Extra 1 43%, WARN only)
- [teacher-notes] exit 1 and 2 had no tools -> equal groups 3 of 2; fingers 10 + number line 0-20 in 5s
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (each with the problem's numbers)
- practice level: warm-ups within 10 (count 6, 7 + 2): PK/K fluency, no change

## K_Compare_groups_by_matching
- [repeat] exit 1 was the same item as We Do 1 (4 children, 3 apples) -> 4 bears, 2 apples (No); guide exits line and note updated
- [teacher-notes] exit 1 and 2 had no tools -> picture counters preloaded (4 teddy + 2 apple; 3 fish + 4 cube)
- [layout-fill] Extra 7 "Draw 1 ball for each cat": cats very small in a short full-width cell -> bigger cats (s=90) and marked as a write-in picture; still smallish because the Extra page squeezes it (renderer sizing), readable
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded
- practice level: warm-ups count 9, 4 + 3, cups, 14 on ten frames: all within PK/K, no change

## K_Count_by_making_groups_of_tens
- [layout-fill] I Do 2, We Do 2, You Do ★★ (circle groups of ten) and Extra ★★: pictures in rows of 5 made tall thin columns drawn tiny (41 balls hard to count) -> rows of 10 (gap after 5), one row = one ten; notes changed to "a row of 10"
- [teacher-notes] You Do ★★★ (3 full frames and 6) tool was one full ten frame -> bundles 3 tens 6 ones + ten frame 6; exit 1 and 2 had no tools -> bundles 3, 4; ten frames 8 and 9 + 21 counters
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded
- practice level: warm-ups count 7, 5 − 2 (within 5): PK level, no change

## K_Count_objects_from_a_larger_group
- [omission] warm-up: all 4 boxes were counting (today's skill and one strand) -> 4 strands from before, none counting: 3 + 1 (addition, fluency), circle the circle (shape), the longer pencil (length), the heavier one (mass); guide Rotate line and warm tier2 updated
- [repeat] exit 2 (circle 3 of 8 balls, 5 not circled) had the same numbers as We Do 2 (3 of 8 apples) -> circle 4 of 9 balls, 5 not circled; note and guide exit line updated
- [teacher-notes] tools: "bear" and "frog" are not picture-counter kinds -> teddy / counters; red-and-yellow cube problems now open picture counters with the exact red and yellow cubes; ten frame 6 red 3 yellow as 2-color dot card; exit 1 and 2 had no tools -> added
- [other] Learn word "count out" has no Arabic in the word bank -> not fixed: shared wordbank.py (see Needs shared fix)
- [support] support cards on 18 problems + 4 warm4_guides; tools preloaded
- [practice-level] warm-up box 1: count 4 apples (today's skill) -> 3 + 1 (within 5)

## K_Describe_turns
- answers recomputed (Kim quarter clockwise and Mo three-quarter counterclockwise both end right; down + quarter clockwise = left; left + quarter = up): all correct
- [teacher-notes] exit 1 and 2 had no tools -> turns tool preloaded (right, half turn; left, quarter turn)
- [layout-fill] You Do ★★ "What turn is it?" picture small beside 3 choices -> tried 2 choices; that pushed We Do 4 off the printed pages, so reverted (picture readable, all problems print)
- [other] exit slide: the 3 choices wrap and "c) full turn" is cut at the slide bottom -> not fixed: slide layout of mc choices under a picture (renderer; see Needs shared fix)
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (turns tool with start, quarter turns and way; clock)
- practice level: warm-ups count 9, 14 on ten frames, 6 − 4 (within 10): no change

## K_Find_a_part
- [omission] warm-up: 3 of 4 boxes were counting (count apples, count in 10s, count forwards 88 to 91) -> box 4 is now shape (circle the triangle); Rotate line and warm tier2 updated
- [repeat] You Do ★★★ True or False used the same whole and part as Kim's number (9 and 2) -> whole 9, part 3, "the other part is 5" (False, 6); note updated
- [wording-sped-ell] exit 2 "Complete the sentence." shows only 3 + ___ = 7 -> "Complete the number sentence."
- [teacher-notes] I Do 1 and You Do 1 notes named "Ron" / "Mo", who are not in the problem -> "there are 5 coins" / "there are 8 marbles"
- [support] support cards on 15 problems (notes are plain _gd strings: card added at the end of each) + 4 warm4_guides; tools preloaded (part-whole with the problem's whole and part)
- practice level: warm-ups count 7, count in 10s to 40: K/PK, no change
- [teacher-notes] (K_Compare_groups_by_matching and K_Find_a_part, later pass) teacher steps written as "1. ... 2. ..." strings / list items with leading numbers (player splits them, double numbers) -> plain lists, no leading numbers; both re-rendered (audit 0, 0 FAIL)

## K_Hours_minutes_and_seconds
- [math] exit 1 "A football game. Circle the unit." key minutes, but a match is 90 minutes (1.5 hours): two units fit -> "Wash your hands." (seconds); note, exits line and show call updated
- [teacher-notes] 12 of 18 problems had no tools -> clock (with the problem's time / elapsed time), timer, number track, race table (datatable with the names and seconds) on every problem
- [layout-fill] Check C and warm-up 3 clocks drawn small in narrow cells; space WARNs on text-only problems -> not changed (cell widths are the renderer's; still readable)
- [support] support cards on 18 problems + 4 warm4_guides; tools preloaded
- practice level: 4 + 3, count on 12 to 15: no change

## K_Make_equal_groups_sharing
- [repeat] exit 1 (8 into 2) repeated I Do 1 (8 sweets into 2) and exit 2 (10 into 5) repeated We Do 3 (10 apples, 5 children) -> exit 12 counters into 3 groups (4) and 15 counters into 5 groups (3); notes, tools and guide exits line updated
- [picture-mismatch] You Do ★★ 9 bananas and ★★★ 20 bananas: bananas drawn as tiny thin marks, hard to see and count -> 9 stars and 20 balls; notes updated
- [teacher-notes] steps had leading "1. 2. 3." in the list items -> plain lists; exit notes had no tools -> bar model share 12 / 3 and 15 / 5
- [support] support cards on 18 problems (plain _gd notes: card added at the end) + 4 warm4_guides; tools preloaded
- practice level: warm-ups count 7, 15 vs 18, after 69: K level, no operations, no change

## K_Number_bonds_to_10
- [ccss-test-type] OA test Q6 (cubes + ___ = ten rod) was missing -> You Do ★★ "How many more cubes make 10?": 6 red cubes above a ten rod, 6 + ___ = 10 (replaces the second "Complete the bar model", 6 + 4); note with bundles / ten frame / part-whole tools
- [omission] warm-up box 4 "Find the whole" (part-whole: what today's lesson builds on) -> circle the triangle (shape); Rotate line, warm_domains, warm guide tools and watch line updated
- [wording-sped-ell] warm-up 2 "Circle the bigger number" -> "greater" (fixed math word)
- [support] support cards on 19 problems (plain _gd notes: card added at the end) + 4 warm4_guides; tools preloaded
- shared helpers in this file (wshapes, wlines, wtowers, tower ...) unchanged; lessons that import them still import

## K_Recognise_a_half_of_a_quantity
- [repeat] exit 1 (6 in 2 groups of 3) repeated I Do (6 oranges, 3 and 3); exit 2 (4 and 2) repeated You Do ★★ (4 circled, 2 not) -> exit 12 grapes in 2 groups of 6 (Yes) and 5 and 2 (No); notes and guide exits updated
- [teacher-notes] steps list items had leading "1. 2. 3." -> plain lists; exit notes had no tools -> equal groups 2 of 6, counters 7
- [layout-fill] Extra "Circle half of the counters": 10 tiny counters in one row (77% empty) -> 2 rows of 5, bigger (62%, WARN only)
- [support] support cards on 18 problems (plain _gd notes: card added at the end) + 4 warm4_guides; tools preloaded
- practice level: warm-ups count 5, 12 vs 21, double 4: within 10 / K, no change

## K_Recognise_notes
- checked: Qatari notes only (QR 1, 5, 10, 50), no $ or cents in student text (the slug keeps the old URL only); answers correct
- [teacher-notes] exit 1 and 2 had no tools -> money tool with the exit's notes
- [layout-fill] warm-up 1 cube tower drawn thin -> bigger cubes
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (money tool with each problem's notes, compare, number line)
- practice level: no operations in warm-ups or Extra; no change

## K_Subtraction_counting_back
- [layout-pages] page 1 ran 13 mm past the page body (check_layout 5 FAIL: page cap / overflow at Check B and C): the Check A track took a row of its own and the warm-up ten frames were drawn large -> Check A "15, 14, 13, ___" and Check B "1 less than 11 is ___" as number frames, warm-up 1 dots instead of a ten frame, warm-up 2 "Double 5 is 5 + 5 = ___"; now 4 pages, 0 FAIL
- [repeat] exit 2 (count the jumps 13 to 8) was the same item as We Do 4 -> 14 − ___ = 10 (4); note, tools and guide exit line updated
- [teacher-notes] You Do steps were numbered inside the text ("1. Find 9 ...") -> plain lists
- [support] support cards on 20 problems (plain _gd notes: card added at the end) + 4 warm4_guides; tools preloaded (number line with the start and the jumps back, number track counting back)
- practice level: warm-ups count 9, double 5: within 10, no change

## K_The_number_line_to_20
- [repeat] You Do ★★★ "Write the start and the end" used the same line as We Do 4 Tiny (9 to 19, showing 12 and 13) -> a 7 to 17 line showing 11 and 12 (start 7, end 17); note and tool updated
- [support] support cards on 20 problems (plain _gd notes: card added at the end) + 4 warm4_guides; tools preloaded (number line with the hidden marks, number track, bead string)
- practice level: warm-up "5 and 2 more" (within 10): PK/K, no change

## K_Unitising
- [omission] warm-up: 3 boxes were counting and box 4 was money (today's strand: money / counting in a value) -> count apples (fluency), circle the square (shape), 17, 18, 19, ___ (count to 50), 3 + 2 (addition); Rotate line and warm tier2 updated
- [repeat] exit 1 (three 10-counters, 30) was the same as We Do 3, exit 2 (5-counter to the 5 dh coin) the same as You Do ★★ -> exit five 2-counters (10) and a 1-dot counter to the 1 dh coin; notes and guide exits updated
- [teacher-notes] We Do 3 tool was a ten frame with frames 3 (the tool takes 1 or 2) -> bundles 3 tens + hundred square in 10s; exit notes had no tools -> added
- [other] Learn word "counter" has no Arabic in the word bank -> not fixed: shared wordbank.py
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (dot card with the value, money tool with the coins, hundred square in the counting step; no 2 dh coin: 2s use equal groups)
- [practice-level] warm-up box 4: money (today's strand) -> 3 + 2 (within 5)

## Needs shared fix
- lessons/_kit/wordbank.py: no Arabic for the Learn words "count out" (K_Count_objects_from_a_larger_group) and "counter" (K_Unitising); add entries, e.g. count out = عدّ (ʿadd) / counter = عدّاد or قطعة عدّ (qit'at ʿadd), so the vocab box shows Arabic.
- render_html.py slides: an exit / problem slide with a picture plus 3 multiple-choice options wraps the choices and cuts the last one at the slide bottom (K_Describe_turns exit 1 "c) full turn"); fit or scale the choices row.
- render_sheet2.py: a full-width Extra Practice cell with a short picture (K_Compare_groups_by_matching Extra 7, 3 cats to draw under) draws the picture small; let a write-in picture grow to the cell height.
- Not mine but seen: defs/k_describe_position_left_and_right.py fails to import (S() got an unexpected keyword argument 'ptools'), so render_site skips it (another reviewer's lesson).

COUNTS reviewed=14 found=44 fixed=39 by type: math=1, picture-mismatch=1, count-mismatch=0, unanswerable=0, wording-sped-ell=2, teacher-notes=13, omission=4, fraction-slash=0, money=0, layout-overflow=0, layout-fill=7 (5 fixed), layout-pages=1, work-area=0, ccss-test-type=1, spelling-style=0, repeat=11, other=3 (0 fixed: shared); support=261 problems + 56 warm4_guides (14 lessons), practice-level=2, tools=preloaded on every problem and warm-up box (all 14 lessons; 9 tool fixes counted under teacher-notes)
