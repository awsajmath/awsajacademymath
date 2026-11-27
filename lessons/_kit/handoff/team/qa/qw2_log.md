# qw2 log: G1 content QA wave 3 + 26 Nov additions (27 Nov)

Scope: 87 new-design G1 lessons (not in qa1/qa2 logs, not in r7_fail_ids.txt), 6 reviewers (qw2/part00..05).
Final state: all 87 audit "problems missing something: 0", check_layout 0 FAIL, slashcheck 0. Every problem has a
support card; every lesson has 4 warm4_guides, also copied onto L["warm4"][i]["guide"] (render_site reads that field).

## Totals
reviewed=87 found=364 fixed=334. Not fixed: WARN-only layout (slides-only items where sheet 5 pp + Extra 2 pp are full;
small pictures held by renderer caps) and 6 omission items in part02 (slides only). Content: math 1, picture 7,
unanswerable 2, wording 49, teacher-notes 10, money 2, ccss-test-type 5, repeat 55, practice-level 47, tools 54.

## Needs shared fix (merged)
1. render_site / player: nothing reads L["warm4_guides"]; each def now also sets warm4[i]["guide"] as a workaround.
2. render_sheet2 / render_sheet_weasy Extra Practice packing: items marked "slides only" while the last Extra page has
   room (Related facts, Find change, Partition numbers to 100...). Fill leftover space before dropping.
3. render_sheet2: full-row check box prints first (C, A, B order); pictograms always take a full row; long sums wrap
   mid-expression (wrap only before "="); pagination left G1_Find_a_quarter page 2 half empty.
4. Small pictures: picture beside Yes/No does not grow; defs/_yb65 hthermo small in half cells; defs/_yb26 coins_row
   label reaches rim at r=26; check_layout 50% height FAIL on height-capped coin pictures.
5. render_site: "&lt;"/"&gt;" in answers double-escaped on slides/guide (fixed in 3 defs by plain < >).
6. audit.py: does not check support cards / warm4_guides / tools.
7. Scale tool lacks melon, book, pencil, bottle, can objects.
8. For Tim: "vertices" kept in G1_Sort_2D_shapes (WRM + CCSS use it; Fixed math words says "corner" to G1).


# qw2 part 00 log (G1, content QA wave 3 + 26 Nov additions)

## G1_10_more_10_less
- [practice-level] warm4 box 4: 34 + 52 -> 8 + 7 (= 15, make 10; K level); warm_guide tier2 updated
- [ccss-test-type] NBT Q9 column +10 / −10 missing -> youdo[3] (★★ missing-start sentences, same type as wedo[2]) replaced by column 15 + 10 and 72 − 10 (vcol with T/O heads), notes rewritten
- [wording-sped-ell] check A slide "20, ___, 40" had no instruction -> "Count in 10s: 20, ___, 40"
- [teacher-notes] wedo[0] slide notes "draws 56" for the 29 problem -> 29
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (bundles, hundred windows, number lines, column)
- answers recomputed: all correct. slashcheck 0.

## G1_10s_and_1s_on_the_number_line_to_100
- [wording-sped-ell] 4 x "What number is the arrow pointing to?", 2 x "What numbers are the arrows pointing to?", check B/C questions -> "Write the number(s) the arrow(s) point(s) to.", "Count the intervals (gaps) ..." (sheet + slides)
- [wording-sped-ell] wedo[1] "What mistake has Tiny made?" -> "Find the mistake."; youdo[6] "Is Tiny correct?" -> "Circle Yes or No."
- [tools] no problem had a Tools row -> every problem now has pre-loaded tools (number line with its start/end and "?" marks, hundred windows, number tracks)
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded
- practice level OK (8 + 5, 17 dh). Answers recomputed: correct. No CCSS gaps listed. slashcheck 0.

## G1_Add_across_a_10
- [layout-fill] warm4 box 3 "{BOX} tens {BOX} ones" wrapped with the first box alone on a line -> two frame lines ("___ tens", "___ ones")
- [layout-fill] youdo[0] number line 16 to 22 tiny in a tall cell -> unit 46 -> 64
- [wording-sped-ell] youdo "Max says ... Is Max right?" -> "Circle Yes or No."
- [tools] generic tools (number line 10 to 30, hundred square 1 to 100, line 78 to 85 with no jumps) -> each problem's own jumps / numbers
- [support] support cards on 17 problems + 4 warm4_guides; tools preloaded
- practice level OK (6 + 4, 15 dh, 52, 40 + 30). CCSS column + "10 + ___" formats already present. Answers recomputed: correct. slashcheck 0.

## G1_Add_and_subtract_10s
- [practice-level] warm4 box 4: 38 + 5 (2-digit across 10, G1) -> 15 − 6 (= 9, subtract within 20); Rotate line updated
- [unanswerable] youdo Kim: "Kim has [ ]" box first (answer 40, reads as the result) -> "40 + 30 = [ ]", "Kim has [ ] marbles." (70 · 70)
- [wording-sped-ell] check B "What number?", wedo "Work out both. Why are the answers the same?", "What is 50 more than 23?", "How many now?", exit "True or false?" -> Write / Find / Explain / Circle True or False
- [tools] exit problems had no tools; Kim, Alex, shapes had generic bundles -> pre-loaded (bundles, number-line jumps, bar model)
- [support] support cards on 15 problems + 4 warm4_guides; tools preloaded
- answers recomputed: correct. CCSS column subtraction of tens present (wedo + youdo). slashcheck 0.

## G1_Add_and_subtract_1s
- [picture-mismatch] wedo "Start at 19. Count back 13" and youdo "Start at 5. Count on 7": the hops were drawn to the end number (gave the answer away) -> plain 0 to 20 line, students draw the hops
- [layout-overflow] those 0 to 20 lines: labels 10 to 20 ran together ("1011121314") -> font 24 -> 19, labels now separate
- [wording-sped-ell] check A "What number is shown?" -> "Write the number."; youdo "Which is the same as 64 + 3? Circle." -> "Circle the answer to 64 + 3."
- [tools] tools loaded the ANSWER (bundles 69 for 65 + 4, 45 for 42 + 3, 55 for 57 − 2, 67 for 64 + 3, 24 for 23 + 1) and exits had none -> each problem's start numbers, hops, columns
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded
- practice level OK (6 + 3, 9 − 4). CCSS count on/back, column, MC, T/F present. Answers recomputed: correct. slashcheck 0.

## G1_Add_by_making_10
- [wording-sped-ell] 5 prompts began with a bare sum ("8 + 5. Fill the ten frame first.") -> "Find 8 + 5. ..."; "Fill in the blank." x3 -> "Complete the sentence."; story "How many cars are there now?" -> "Find how many ..."; "Which is easier to add ...? Explain." -> "Find 9 + 6 and 10 + 5. Explain which is easier."
- [layout-fill] ido[1] number line 9 to 13 tiny (w 300) -> w 520
- [tools] exits had no tools; wedo T/F, circle-all, story had one frame only -> all their numbers pre-loaded
- [support] support cards on 18 problems + 4 warm4_guides; tools preloaded
- practice level OK (5 + 5, 7 + _ = 10, 9 − 4). CCSS "is the same as 10 + ___", column, MC, T/F present. Answers recomputed: correct. slashcheck 0.
- [layout-fill] page 5 has an empty top half above the exit ticket (renderer page break, WARN only) -> not fixed: renderer placement

## G1_Add_equal_groups
- [practice-level] warm4 box 3: "10 more than 45" (G1 place value skill) -> "1 more than 45" (= 46); Rotate line updated
- [wording-sped-ell] check A/B, wedo "How many fingers?", "How many dirhams?", "True or false?", youdo Kim "How many ... could Kim have?", "Is 2 + 2 + 2 + 3 equal groups?" -> Count / Circle the answer / Find / Circle True or False / Circle Yes or No (sheet + slides)
- [layout-fill] check C count-in-2s track tiny (48 x 40) -> 70 x 58; wedo towers of 5 tiny (s 20) -> s 32
- [tools] exits had no tools -> equal groups 3 x 6, 3 x 5; circle-all now loads each grouping
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded
- answers recomputed: correct. No CCSS gaps listed. slashcheck 0.

## G1_Add_to_the_next_10
- [picture-mismatch] wedo[0] 84 + ___ = 90: base 10 showed the 6 yellow ones already added (answer in the picture) -> plain 84 to draw on, "Draw ones to make the next 10."
- [layout-fill] youdo[0] ten frames tiny (cell 24) -> 30; youdo[3] number line 30 to 40 tiny (unit 40) -> 60
- [wording-sped-ell] check B/C questions, "Is Rosie right?", "Is Sam right?", "Fill in the missing numbers." -> Write / Circle Yes or No / Complete (sheet + slides)
- [tools] generic tools (hundred square 1 to 100, number lines with no jump, ten frame 7 for a 4-line list, exit lines with no jump) -> each problem's own start, jump and bond
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded
- practice level OK (8 + 2, 40 dh, 58/85, 60 + 30). MC test format present. Answers recomputed: correct. slashcheck 0.

## G1_Add_two_2digit_across_10
- [ccss-test-type] NBT Q7 column addition (2-digit + 1-digit with exchange, 2-digit + tens) missing -> wedo[3] (37 + 43 part-whole) -> column 36 + 27; youdo[5] (exchange yes/no, same as wedo[1] and exit[1]) -> columns 28 + 6 and 34 + 50; notes written
- [practice-level] warm4 box 4: 57 + 30 (G1) -> 7 + 6 (= 13); Rotate line updated
- [wording-sped-ell] 4 x "Work out", "What is 14?", "What mistake has Tiny made?", "What do you notice?", "What could the missing digits be?", "Do you agree?", "Will it need an exchange?", "How does Kim know?" -> Find / Write / Explain / Circle Yes or No
- [layout-fill] check B and youdo[0] "[ ] ten [ ] ones" frames wrapped with a box alone -> two lines
- [tools] tools loaded the ANSWER (pvchart 82 for 45 + 37, 62, 41, 63, 73 ...) and exits had none -> bundles for both addends + column with the problem's numbers
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded
- answers recomputed: correct. slashcheck 0.

## G1_Block_diagrams
- [wording-sped-ell] "Which is the tallest tower? Circle.", "Which flavor did 0 children choose? Circle.", "Which color is the most popular? Circle.", "Which pet is the least popular? Circle.", "Is Tiny right? Explain why." -> "Circle the tallest tower." etc., "Circle Yes or No. Explain why." (sheet + slides)
- [layout-fill] check B towers tiny (cw 56) -> 80; youdo ★★★ Tiny chart tiny in a half cell -> full row
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (bar graphs with the data, cube counters, compare bars)
- tools were already problem-specific. Practice level OK (8 + 7, 12 − 5, double 4). Answers recomputed: correct. slashcheck 0.

## G1_Bonds_to_10
- [wording-sped-ell] 2 warm-up and 3 check questions ("What fraction is shaded?", "What number is the arrow on?", "How many more make 5?", "How many counters?", "What number is shown?"), ido "How many red? How many yellow? How many altogether?" (3 questions in 1 box), "How many counters does Kim have?", "How many more make 10?", "How many did Ali eat?" -> Write / Find / Count (sheet + slides)
- [layout-fill] check A/B/C frames tiny in their cells -> five frame cell 40 -> 56, ten frame 36 -> 46, two frames 30 -> 34
- [tools] exits had no tools; circle-all loaded 5 + 4 only -> all 5 cards; exit bonds and columns pre-loaded
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded
- practice level OK (6 + 3; 14 − 8 is in today's column ★★★). CCSS column format present. Answers recomputed: correct. slashcheck 0.

## G1_Bonds_to_100_tens
- [practice-level] warm4 box 4: "10 more than 46" (G1 place value) -> "Double 4" (= 8); Rotate line and help line updated
- [layout-fill] warm4 box 3 "{BOX} tens {BOX} ones" wrapped -> two lines; rekenreks r 8 -> 11 (ido 70, wedo 90, youdo 60); hundred square cell 20 -> 26
- [wording-sped-ell] 3 x "What bonds can you see?", 3 x "How many more to make 100?", "What mistake has Tiny made?", "Fill in the missing numbers." x2, "True or false? Circle.", "What do you notice?", "Is Tiny right?", exit "what is 80 + ___ = 100? How do you know?" -> Write / Find / Complete / Circle / Explain
- [tools] generic tools (hundred 1 to 100 multiples, 1 rod for 1 ten, empty rekenrek, a 3-rod bundle for Tiny's 30 + 7) -> each problem's own tens, rekenrek count and jumps
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded
- answers recomputed: correct. T/F test format present. slashcheck 0.

## G1_Choose_notes_and_coins
- [layout-fill] check_layout FAIL x2 (I Do 3 "2 ways to make 40 dh", Extra You Do 5 "2 ways to make 20 dh": coins used under half the free height) -> coins in one row so they fill the width; check B and youdo "50 dh" coins enlarged
- [wording-sped-ell] check A "What is this coin worth?", check B and warm box 2 "How much money?", "Which 2 coins?", "Which note does she still need?" -> Circle the value / Count the money / Write the 2 coins / Find the note Sara still needs
- [wording-sped-ell] Sara item used a guessed pronoun ("She needs ...") -> "Sara needs ..." (prompt and answer frame)
- [tools] exits had no tools; circle-all sets loaded set A only -> all 3 sets loaded
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (coins / notes with the target, number-line jumps of each value)
- practice level OK (6 + 7, half of 8). Money Qatari only. Answers recomputed: correct. slashcheck 0.

## Lead note (27 Nov): warm4 guides attached
- [other] all 13 lessons above: added `for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g` after warm4_guides; checked in python (4 of 4 equal) and re-rendered

## G1_Compare_amounts_of_money
- [repeat] exit[0] was an exact copy of ido[2] (QR 5 and 67 dh vs QR 2 and 67 dh) and wedo[1] (QR 10 and 9 dh vs QR 10 and 20 dh) -> QR 4 and 15 dh < QR 7 and 15 dh; QR 8 and 30 dh > QR 8 and 3 dh (note + guide exit line updated)
- [other] answers with "&lt;" / "&gt;" showed as literal "&lt;" on the slides (6 answers) -> plain < and > in a=
- [wording-sped-ell] "How much money?" (warm, check), check slides "Which is greater ...?", "Which is a riyal note ...?", "Is Tiny right? Explain why." -> Count the money / Circle ... / Circle Yes or No. Explain why.
- [tools] 12 problems had no tools (check B/C, ido riyal/dirham, wedo, youdo, exits) -> money trays, compare mat with the two values, number lines
- [support] support cards on 21 problems + 4 warm4_guides (attached to warm4 boxes); tools preloaded
- practice level OK (8 + 7, 50 − 20). Money Qatari only. Answers recomputed: correct. slashcheck 0.

## G1_Compare_mass
- [unanswerable] youdo ★★ "Circle the words." (level scale, choices heavier / lighter / the same mass) did not say about what -> "Look at the scale. Circle the words that match the cup."
- [wording-sped-ell] warm box 2 "How much money?", check slides "Which is bigger ...?", "Harder to lift: ...?", "Is Tiny right? Explain why." -> Count / Circle / Circle Yes or No
- [tools] 11 problems had no tools (check, cube-count comparisons, read-the-scale items, exits); ido melon/apple loaded apple vs 1 cube -> balance scale with labelled stand-ins (the tool has no melon/book/pencil kinds) and compare bars with the cube counts
- [support] support cards on 20 problems + 4 warm4_guides (attached to warm4 boxes); tools preloaded
- [layout-fill] several balance pictures render small (sheet compression level 2, WARN only) -> not fixed: page cap holds the level
- practice level OK (9 + 6, 25 dh, count in 5s, 45 < 54). Answers recomputed: correct. slashcheck 0.

## G1_Compare_numbers
- [other] 26 places showed a literal "&lt;" / "&gt;" on slides, the teacher guide and lesson wording (answers, vocab "greater than (&gt;)", the Say-it stem) -> plain < and > in a=, vocab and stem; slashcheck 28 -> 0
- [wording-sped-ell] check A/B questions, 2 x "True or false?", "What number could I be?", "Which is greater: 9 tens or 9 ones?", warm "Is 38 closer to 30 or 40?", "How much money?", "Circle the words." -> Write / Circle True or False / Write the numbers I could be / Circle ... / Count the money / Circle the words that make each one true
- [spelling-style] Warm-up Rotate line listed "estimate" (no such box) -> "number line"
- [layout-fill] number lines with tiny labels (check B, warm box 3, wedo 41/38, youdo 27/23) -> bigger font, shorter line
- [tools] no problem had a Tools row -> compare mat with the two numbers, bundles, T/O chart, number lines with both marks
- [support] support cards on 19 problems + 4 warm4_guides (attached to warm4 boxes); tools preloaded
- practice level OK (9 + 4). No CCSS gaps listed. Answers recomputed: correct.

## G1_Compare_objects
- [money] dead old warm-up list in the def still had US coins (penny, nickel, dime, "2 dimes = ___ cents"); not rendered, but removed (warm=[])
- [other] answers with "&lt;" / "&gt;" would show literally on slides -> plain < and > in a=
- [wording-sped-ell] check "How many?", "How many counters?", "How many tens are in 50?", 3 x "Who has more / fewer?", "True or false?", "Do you agree?", exit "Who has more stickers?", warm "What number is the arrow on?" -> Write / Count / Circle who ... / Circle True or False / Circle Yes or No. Explain why.
- [spelling-style] Warm-up Rotate line "add, shapes, time, money" did not match the boxes -> "add, shape, missing number, number line"
- [layout-fill] check B ten frames tiny (cell 15) -> 22
- [tools] exits had no tools -> bundles for both groups + compare mat
- [support] support cards on 20 problems + 4 warm4_guides (attached to warm4 boxes); tools preloaded
- practice level OK (8 + 6, 7 + _ = 15). Answers recomputed: correct. slashcheck 0.

## Needs shared fix
- render_site.py / slides: an answer (a=) or vocab text written with "&lt;" / "&gt;" is escaped again and shows as literal "&lt;" on slides and in the teacher guide (fixed def-side with plain < >; other compare lessons may still have it: grep `a="[^"]*&lt;` in defs/).
- check_layout.py: the "picture uses under 50% of the free height" FAIL fires on coin pictures whose height is capped by the renderer (size params change nothing); only a picture that fills 85% of the width passes. Worked around with one-row coin pictures.
- The scale tool (balance) has no melon / book / pencil / bottle / can kinds; mass lessons use labelled stand-ins (ball, teddy, leaf, cup).

COUNTS reviewed=17 found=86 fixed=84 by type: math=0, picture-mismatch=2, count-mismatch=0, unanswerable=2, wording-sped-ell=19, teacher-notes=1, omission=0, fraction-slash=0, money=1, layout-overflow=1, layout-fill=14, layout-pages=0, work-area=0, ccss-test-type=2, spelling-style=2, repeat=1, other=4, support=17, practice-level=5, tools=15 (not fixed: 2 layout-fill WARN-only, renderer page level)

# qw2 part 01 log (G1, 27 Nov)

## G1_Compare_volume_and_capacity
- [practice-level] warm4 box 2: 23 + 45 (2-digit add, G2-style) -> 30 + 20 = 50 (add tens); guide strands updated
- [repeat] exit 2: same bottle/pot scene as We Do 3 -> tall glass vs wide glass (kinds tall, wide)
- [support] support cards on 20 problems + 4 warm4_guides; exit notes got tools; tools preloaded (jug levels, compare 7/4, tenframe 9+6, bundles 3 tens, triangle vertices, fractionbar 4)
- answers recomputed (A, B, >, half full, more, B, B, A<B, pour, B A C, B, B, A, A=B, less, B and D, spoon cup bucket, True True): correct. No CCSS gaps listed. slashcheck 0. audit 0, check_layout 0 FAIL (5+2 pages).

## G1_Count_faces_on_3D_shapes
- [practice-level] warm4 box 2: "10 more than 46" (G1 skill) -> count tens and ones, 46; box 3: 34 + 5 -> 14 + 5 = 19 stickers; Warm-up guide text updated
- [layout-fill] exit 1: cuboid/cylinder picture small (130) -> 190
- [support] support cards on 19 problems + 4 warm4_guides (notes are plain _gd strings: tools prepended, card appended in the def); tools preloaded (shapes3d per problem with faces/net/faces2d, shapes2d, equalgroups 5x2 and 3x6, tenframe 8, bundles 46, compare 67/76)
- answers recomputed (A, B, 5, 6, 5 = 1+4, No 6, 2 and 3, 2 flat 1 curved, B cone, 6, 6, 4, No cuboid, 6 5 6 5, C A B, cylinders, 3 cubes, 6 and 2, False): correct. slashcheck 0. audit 0, check_layout 0 FAIL (5+2).

## G1_Count_in_2s_5s_and_10s
- [layout-fill] I Do 1: cube towers tiny with unreadable totals -> towers min-height 42 mm, totals dropped (the track below has them)
- [support] support cards on 20 problems + 4 warm4_guides (plain _gd strings: tools prepended, card appended in the def); tools preloaded (numberline jumps of 2/5/10 from each start, hundred square multiples/shade windows, equalgroups, bundles 37/82, numbertrack 86, coins 10+10+10+5)
- practice level: warm4 10 − 7, shape, 46 vs 64, 35 dh: all K/G1 review, no change. CCSS gap (NBT Q5, off-multiple skip count) is covered by You Do ★★★ "count in 10s from 37" and exit "back in 10s from 82".
- answers recomputed (20, 88 89, 2, 12 14, 15..30, 30 40 50, 8..18, 15..40, 14..4, 5s to 50, 6..14, 4 6 10, 30 35 45, 50 60 80, 45 40 30, 9 and 26, 47 57 67 / 27 17 7, No, 75 80, 72 62 52): correct. slashcheck 0. audit 0, check_layout 0 FAIL (5+2).

## G1_Count_in_3s
- [practice-level] warm4 box 4: 46 + 30 (G1 2-digit + tens) -> 30 + 40 = 70 (add tens)
- [layout-fill] I Do 1: cube towers tiny, totals unreadable -> min-height 42 mm, totals dropped (in the track)
- [tools] I Do 1 tool {"k": "cube"} (no values) -> counters 21 in rows of 3; You Do 8 hundred {"end": 20} (end must be 100/120) -> window 1 to 20 with 2s and 3s shaded; H3 hundred tools: end 30 -> window [1, end]
- [support] support cards on 20 problems + 4 warm4_guides (card appended to the upall notes; tools added where a note had none); tools preloaded (+3 / −3 number lines from each start, hundred 3s windows, equalgroups of 3, tenframe 9 and 6, pvchart 27, bundles 3+4 tens)
- answers recomputed (8, 9, 3, 18 21, 9 12 15, 39 42 45, 9..24, 33..18, 18, 30 -> 31, 6..15, 6 9 15 18, 3..15, 54 51 48, 24..33, Yes No, 24, 6 12 18, 72 75, 87 84 81): correct. slashcheck 0. audit 0, check_layout 0 FAIL (5+2).

## G1_Count_money_notes_and_coins
- [practice-level] warm4 box 4: 63 − 10 (G1 skill) -> 60 − 10 = 50 (subtract tens); strand + tier2 note updated
- [picture-mismatch] check A: "How many 50 dh coins make QR 1?" showed the 2 coins (gives the answer away) -> 1 coin of 50 dh shown
- [repeat] exit 1: same set as We Do 3 (QR 5, QR 1, 50, 25, 25 dh = QR 7) -> QR 10, QR 1, QR 1, 50, 25, 25 dh = QR 13; note, exits line updated
- [teacher-notes] You Do 6 note: "carry 1" (banned word) -> "exchange 10 ones for 1 ten"; You Do steps had typed "1. 2. 3." inside numbered lists (shown twice) -> numbers dropped
- [support] support cards on 19 problems + 4 warm4_guides; exit notes got tools; tools preloaded (coins/bills per set, barmodel 50+50, 25s number line, column 36 + 27, bundles, fractionbar 2, tenframe 9+6)
- answers recomputed (2 coins, 100 dh, 100, QR 7, QR 16, QR 21, QR 16, b) QR 7, False QR 11, QR 6, QR 12, A and C, QR 16 and 15 dh, QR 61 and 25 dh, QR 63, Sara, QR 16, QR 13, QR 21 and 25 dh): correct. slashcheck 0. audit 0, check_layout 0 FAIL (5+1).

## G1_Count_money_pence
- [practice-level] warm4 box 4: 24 + 10 (G1 skill) -> 20 + 10 = 30 (add tens); strand + tier2 note updated
- [repeat] exit 1: same coins as I Do 2 (10, 10, 10, 5, 1 = 36 dh) -> 10, 5, 25, 1, 10 = 51 dh; note and exits line updated; show call (also the I Do 2 set) -> 10, 10, 5, 1, 1 dh = 27 dh
- [teacher-notes] You Do 6 note: "carry 1" -> "exchange 10 ones for 1 ten"
- [support] support cards on 19 problems + 4 warm4_guides; exit notes got tools; tools preloaded (coins per set, number line with one jump per coin, compare bar models A/B and Sara/Omar, column 25 + 36, bundles, tenframe 8+7, fractionbar 4 shaded 3)
- answers recomputed (20, 10 dh, 8, 40, 36, 30, 86, 66, False, 50, 20, 25 dh, 46, 96, 61, Omar, 60, 51, 25 dh): correct. slashcheck 0. audit 0, check_layout 0 FAIL (5+2).

## G1_Count_money_pounds
- [practice-level] warm4 box 4: 47 + 10 (G1 skill) -> 40 + 10 = 50 (add tens); strand + tier2 note updated
- [repeat] exit 1: same notes as I Do 2 (QR 36) -> QR 10, 5, 10, 1, 5 = QR 31; exit 2 set A = You Do 7 Sara (QR 5, 5, 5, 1) -> A QR 5, 5, 1, 1 = QR 12 vs B QR 11; notes, exits and show call (was the I Do 2 set) updated (show: QR 10, 5, 1, 1 = QR 17)
- [teacher-notes] You Do 6 note: "carry 1" -> "exchange 10 ones for 1 ten"
- [support] support cards on 19 problems + 4 warm4_guides; exit notes got tools; tools preloaded (coins bills per set, jump number lines per note, compare bar models, part-whole 35 + 50, column 45 + 38, bundles, tenframe 13, fractionbar 4 shaded 3)
- answers recomputed (40, QR 5, 20, QR 20, QR 36, QR 30, QR 77, QR 71, True, QR 50, QR 15, QR 50, QR 27, QR 85, QR 83, Sara, QR 85, QR 31, A): correct. slashcheck 0. audit 0, check_layout 0 FAIL (5+2).

## G1_Count_money_pounds_and_pence
- [repeat] exit 1: same set as I Do 2 (QR 5, QR 1, 50, 25, 5 dh = QR 6 and 80 dh) -> QR 5, QR 1, QR 1, 25, 10, 1 dh = QR 7 and 36 dh; note and exits line updated
- [support] support cards on 19 problems + 4 warm4_guides; exit notes got tools; tools preloaded (coins/bills per set, part-whole QR part and dh part, missing-note bar models 15/11/16, compare bar of riyals, tenframes 16 and 3, 5s hundred window)
- practice level: warm4 16 − 8, 25 dh, 5s from 35, 3 + 7: K/G1 review, no change.
- answers recomputed (41 dh, QR 16, QR 5, QR 6 and 21 dh, QR 6 and 80 dh, QR 11 and 75 dh, QR 15 and 36 dh, QR 5, False, QR 6 and 15 dh, QR 20 and 51 dh, QR 5 and 50 dh, QR 7 and 40 dh, QR 2 and 66 dh, QR 1, Huda, QR 6 and 50 dh, QR 7 and 36 dh, QR 5): correct. slashcheck 0. audit 0, check_layout 0 FAIL (5+2).

## G1_Count_objects_to_100_by_making_10s
- [repeat] exit 1: straws 3 bundles and 6 (= I Do 1, 36) -> 5 bundles and 4 = 54; exit 2: 42 cubes (= We Do 3's 42) -> 46 cubes; notes and exits line updated
- [layout-fill] We Do 1 stars s=30 -> 40 (width-bound, only a little bigger)
- [support] support cards on 20 problems + 4 warm4_guides; exit notes got tools; tools preloaded (bundles tens/ones + pvchart T O with each number, number line in 10s to 50, tenframes 10+4 / 6 / 10+3, hundred square 10s column)
- practice level: warm4 10 + 4, 20 30 _, 6 + _ = 10, 13: K level, no change.
- answers recomputed (50, 14, 30, 36, 23, 45, 48, No 42, 27, 51, 35, 32, b) 67, True False, 64, No 100, 54, 46): correct. slashcheck 0. audit 0, check_layout 0 FAIL (5+2).

## G1_Count_sides_on_2D_shapes
- [practice-level] warm4 box 4: 42 + 35 (2-digit + 2-digit) -> 40 + 30 = 70 (add tens); warm guide bundles tool 4 tens 2 -> 4 tens
- [support] support cards on 20 problems + 4 warm4_guides (notes are plain _gd strings with tools already set: card appended in the def); tools preloaded (shapes2d per shape with sides, counters = number of sides, grid for the plus shape, part-whole 15 = 5 + 5 + 5, tenframe 14, compare 35/53, bundles 7 tens)
- answers recomputed (circle, A, 9, 4 5 3 6, 6, 6, 12, No 6, No 5 pentagon, 5 and 3, square 4, hexagon 6, No 4, B C F, A C D (the star has 12 sides), D B A C, sticks e.g. 5+5+5, pentagon 5, No 6 hexagon): correct. slashcheck 0. audit 0, check_layout 0 FAIL (5+2).

## G1_Count_vertices_on_2D_shapes
- [practice-level] warm4 box 4: 68 − 25 (2-digit subtract, G2) -> 70 − 30 = 40 (subtract tens)
- [support] support cards on 20 problems + 4 warm4_guides (plain _gd strings with tools already set: card appended); tools preloaded (shapes2d with vertices, counters = vertices, part-whole 10 = 5 + 5 for the star, jumps +4 +3 +4 +3 for the term pattern, tenframe 8+7, 120 chart 111 to 120, part-whole 47 = 40 + 7, bundles 7 tens)
- answers recomputed (4, hexagon, Yes, 4 5 3 8, 5, 6, same, No 10, A C F, 5 and 3, square 4, hexagon 6, 8, B C E, A C D, 4 or 5, 4 7 11 -> 14, 5 and 6, 7): correct. slashcheck 0. audit 0, check_layout 0 FAIL (5+2).

## G1_Count_vertices_on_3D_shapes
- [practice-level] warm4 box 4: 34 + 25 (2-digit + 2-digit) -> 30 + 20 = 50 (add tens); warm_domains and guide Warm-up text updated
- [support] support cards on 20 problems + 4 warm4_guides (plain _gd strings with tools already set: card appended, in the final We Do order); tools preloaded (shapes3d per solid with vertices, counters = vertices, part-whole 12 = 6 + 6, number lines marking 0 5 6 8 / 4 6 8 10 / 1 4 6 8, compare 8/0, 0/1, 0/8, tenframe 7, bundles 52 and 5 tens)
- answers recomputed (6, B, 3, 8, 3 + 3 = 6, 0 0, No 8, 1, B (0 8 5 6), Yes 8, 4, 8 and 0, B sphere, D C A B, more, fewer, No 12, A and C, 5, fewer): correct. slashcheck 0. audit 0, check_layout 0 FAIL (5+2, PASS).

## G1_Describe_movement
- [support] support cards on 19 problems + 4 warm4_guides; exit notes got tools; tools preloaded (gridmap with each problem's start, goal and facing, position, turns down, numbertrack 1 to 6, tenframe 9+6, fractionbars 2 and 4 shaded 3, pvchart 43)
- practice level: warm4 9 + 6 and non-operation boxes (equal parts, 43, 3 quarters): no change. No CCSS gaps listed.
- answers recomputed (left, 6, down, 3 right, dot 2 up, 3 up, dot 3 left, False, 3 right 2 up, right, 3, dot 2 left, dot 3 right, dot 2 right, 3 up 2 right, both, dot 1 up 3 right, dot 2 left 1 up, down): correct. slashcheck 0. audit 0, check_layout 0 FAIL (5+2).

## G1_Describe_movement_and_turns
- [tools] 15 notes had only blank grid paper ({"k": "grid", cols, rows}) as their tool -> gridmap pre-loaded with the sheet's grid, start square, facing, goal (house / school / tree as a word card) and the route words ("2 forwards, turn left, 3 forwards") for Follow the route; turn problems -> turns tool with start, quarter / half, clockwise / counterclockwise, end shown
- [support] support cards on 19 problems + 4 warm4_guides; exit notes got tools
- practice level: warm4 12 − 5 and non-operation boxes: no change. No CCSS gaps listed.
- answers recomputed (3, quarter, B, 2 left 3, route drawn ends 2nd column top row, backwards, turn right, 2 right 3, always, 3, B, backwards, 1 right 2, route to the star, True, 2 left 2, yes, counterclockwise, 1 right 3): correct. slashcheck 0. audit 0, check_layout 0 FAIL (5+2).

## Needs shared fix
- lessons.py / render_*.py / player: L["warm4_guides"] is set in all 14 defs but nothing reads it yet (grep finds no renderer or player use), so the 4 warm-up notes and their support cards do not show anywhere. Proposed: render warm4_guides[i] as the note of warm-up box i (slides teacher panel + guide), like the other problems' p["guide"].
- check_layout WARN "slides only (Extra Practice PDF full)" in G1_Count_faces_on_3D_shapes (We Do 3, We Do 4, You Do 6) and G1_Compare_volume_and_capacity (We Do 4): those problems are on the slides only, not on paper. Not fixed (the pages are at the caps: sheet 5, Extra 2).

COUNTS reviewed=14 found=45 fixed=45 by type: math=0, picture-mismatch=1, count-mismatch=0, unanswerable=0, wording-sped-ell=0, teacher-notes=4, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=4, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=10, other=0, support=14, practice-level=10, tools=2

# qw2 part 02 log (G1, 27 Nov)

## G1_Describe_turns
- [picture-mismatch] ido[1], wedo[1], youdo[3]: the before/after picture printed the direction word ("counterclockwise" / "clockwise") under the turn arrow, giving away the answer to "Which way?" / the sentence to complete -> local `ba()` draws the turn arrow without the word (def-only, via dir_sym(label=False))
- [repeat] exit[1] "True or false? A half turn clockwise ends the same as a half turn counterclockwise." was word for word We Do 4 -> "True or false? A full turn ends where it started." (True); exit note, tools and guide exits updated
- [repeat] warm4 box 2 "The arrow is left of / right of the car" (position = today's domain, same format as check B) -> place value "3 tens and 4 ones = ___" (34, last term); strand list and warm tier2 updated
- [repeat] guide show-call "arrow up, then down" = You Do 1 -> "arrow left, then right"
- [layout-overflow] Extra Practice 1 (wedo[3]) dial label "counterclockwise" cut at the cell edge -> label font 20 -> 16
- [tools] every I Do/We Do/You Do/exit tool was a generic clock (12:00) -> "turns" tool pre-loaded (start, turn, dir, char, hide/end) for each problem; exit tools added
- [support] support cards on 22 problems + 4 warm4_guides (set on L["warm4_guides"] and on each warm4 box's "guide", which is what render_site reads); tools preloaded
- answers recomputed: all correct. No CCSS gaps listed. slashcheck 0. audit 0, check_layout 0 FAIL (5 pages + 2 Extra).

## G1_Divide_by_5
- [repeat] guide show-call "35 ÷ 5 = 6, Tiny says" = We Do 3 -> "55 ÷ 5 = 10" (11 jumps)
- [tools] youdo[1], youdo[5], exit[0], exit[1] had no tools -> equal groups / 5s number line / share bar model with the problem's numbers
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded
- practice level: warm-up 10 − 3, 12 ÷ 2 (halving within 20), 10 dh coins, count in 10s: all at K/Y1 level, unchanged
- answers recomputed: all correct. No CCSS gaps listed. slashcheck 0. audit 0, check_layout 0 FAIL (5 pages + 2 Extra).

## G1_Draw_2D_shapes
- [practice-level] warm4 box 2: "30 + ___ = 100" (Y2 bonds to 100) -> time "1 hour after 5 o’clock is ___ o’clock" (6 o’clock)
- [practice-level] warm4 box 3: "48 dates, 6 eaten" (2-digit subtraction, G1 level) -> length "Ali is taller than Omar. Omar is taller than Sara. Circle the shortest." (Sara)
- [other] warm4 strands were Subtract, Add, Subtract, Compare (3 boxes one strand) -> Subtract, Time, Length, Place value; guide Warm-up line updated
- [omission] We Do 3 (Kim), We Do 4 (Mo) and You Do 6 (Sam) were dropped from print ("slides only, Extra Practice PDF full") -> drawing grids smaller (SQ 10x7 minh 46 -> 10x6 minh 30; WIDE 20x8 -> 20x6); now only We Do 4 (Mo's painted shape) stays slides only -> not fixed fully: 22 drawing cells do not fit 5 + 2 pages at full size
- [tools] no problem had tools -> shapes2d (the problem's shape, sides/vertices shown), grid or dot paper on every problem
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded
- answers checked: all correct. No CCSS gaps listed. slashcheck 0. audit 0, check_layout 0 FAIL (5 pages + 2 Extra).

## G1_Draw_pictograms_1_1
- [practice-level] warm4 box 4: "4 + 3 + 6 + 3 =" (4 addends, above K/Y1) -> "20 + 30 =" (50, add 10s)
- [repeat] warm4 box 3: "Count the tally marks" (13; data = today's domain, same format as check A) -> "Half of 12 =" (6, halves); strands, warm tier2 updated
- [tools] ido[1] tool was "objects: fish 4" for cats/dogs/birds; most tools were bare counters -> pictogram tool (cats, vals, key 1, icon) and tally tool with each problem's data, on every problem
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded
- answers and picture counts recomputed (animals 4/6/3, shapes 5/3, 4 + 3 + 5 = 12): all correct. No CCSS gaps listed. slashcheck 0. audit 0, check_layout 0 FAIL (5 pages + 2 Extra).

## G1_Draw_pictograms_2_5_and_10
- [repeat] warm4 box 3 "Half of 10" and box 4 "Count in 2s: 4, 6, ___" practise what the lesson builds on (half symbols, skip counting = check C and the method) -> time "1 hour after 2 o’clock" (3 o’clock) and place value "4 tens and 3 ones" (43); strands and warm tier2 updated
- [repeat] exit[1] "1 circle = 2. How many circles show 6?" = I Do 2 apple row (6, key 2) -> 12 (6 circles); note, tools and guide exits updated
- [wording-sped-ell] check A slide "10, 20, 30, ___" did not match the sheet "20, 30, ___" -> slide matches
- [tools] tools were a 0 to 50 number track in 1s labelled "Count in 5s" -> number line in the key's steps with the jumps to that number, plus the pictogram tool (cats, values, key 2/5/10) for every table problem
- [support] support cards on 22 problems + 4 warm4_guides; tools preloaded
- answers recomputed (half symbols 3 = 1 and a half, 7 = 3 and a half, 25 = 2 and a half, 35 = 3 and a half): correct. No CCSS gaps listed. slashcheck 0. audit 0, check_layout 0 FAIL (5 pages + 1 Extra).

## G1_Estimate_numbers_on_a_number_line
- [repeat] warm4 box 3 "60 to 70 number line, read the arrow" (number lines = today's skill) -> time "half past 7 or half past 6" (clock); guide Warm-up rotate line updated
- [omission] We Do 4 (Mo, true or false) is "slides only (Extra Practice PDF full)" -> not fixed: renderer moves it; 22 full-width number-line cells do not fit 5 + 2 pages
- [tools] no problem had tools -> numberline on every problem with its own range, marks and "?" at the arrow (plus a zoomed 10s interval with the halfway mark)
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded
- answers checked (estimates accept a range): correct. No CCSS gaps listed. slashcheck 0. audit 0, check_layout 0 FAIL (5 pages + 2 Extra).

## G1_Fact_families_addition_and_subtraction_bonds_within_20
- [practice-level] warm4 box 4: "23 + 14 =" (2-digit addition, G1 level; also today's add/subtract domain) -> money "How much money? 10 dh, 10 dh, 5 dh" (25 dh); warm_domains and guide rotate line updated
- [omission] We Do 3, We Do 4 and You Do 6 are "slides only (Extra Practice PDF full)" -> tried narrower bar models (wide off) -> not fixed: the renderer's cell heights for 2-line fact frames do not fit 5 + 2 pages; needs a layout look
- [support] support cards on 22 problems + 4 warm4_guides; existing tools already pre-loaded with each problem's numbers (kept)
- [ccss-test-type] "___ + 7 = 13 and 13 − 7 = ___" think-addition (OA Q6, listed for unbuilt Related facts): already practised by exit 2 "13 + ___ = 15, 15 − ___ = 13"; no change
- answers recomputed: all correct. slashcheck 0. audit 0, check_layout 0 FAIL (5 pages + 2 Extra).

## G1_Find_a_quarter
- [repeat] warm4 box 3 "Is 1 half shaded?" (fractions = today's domain, same as check B) -> money "How much money? 10 dh, 5 dh, 1 dh" (16 dh)
- [practice-level] warm4 box 4: "56 − 30 =" (2-digit minus tens, G1/G2) -> "50 − 30 =" (20, subtract tens); strands and warm tier2 updated
- [layout-fill] page 2 holds only the Learn box (I Do starts page 3, half a page empty) -> not fixed: renderer pagination (0 FAIL)
- [support] support cards on 22 problems + 4 warm4_guides; existing tools already pre-loaded with each problem's numbers (kept)
- answers and picture counts recomputed: all correct. No CCSS gaps listed. slashcheck 0. audit 0, check_layout 0 FAIL (5 pages + 2 Extra).

## G1_Find_a_third
- [repeat] warm4 box 2 "Find a quarter of 8" (fractions = today's domain; what the lesson builds on) -> money "How much money? 10 dh, 10 dh, 1 dh" (21 dh); strands and warm tier2 updated
- [repeat] exit 1 "Share 9 into 3 equal groups. Find a third of 9." = I Do 1 -> "Share 24 into 3 equal groups" (8); note and guide exits updated
- [tools] exit problems had no tools -> equal groups / fraction bar with their numbers
- [support] support cards on 22 problems + 4 warm4_guides; tools preloaded
- practice level: 8 + 7, 70 − 40 at K/Y1 level (unchanged)
- answers recomputed (2-step: 18 − 6 = 12): correct. No CCSS gaps listed. slashcheck 0. audit 0, check_layout 0 FAIL (5 pages + 2 Extra).

## G1_Find_change
- [repeat] warm4 box 2 "How many 25 dh coins make QR 1?" (money = today's skill, the step it builds on) -> time "half past ___" (clock, 4)
- [repeat] warm4 box 4 "40 + ___ = 100" (bonds to 100 = check B and the lesson's method; Y2 level) -> "Half of 14 =" (7); strands and warm tier2 updated
- [tools] coins tool prices were plain numbers with notes only (30, 40, 72, 54 read as riyals; QR 6 written 600, QR 8 800, QR 40 4000) -> price strings "30 dh", "QR 6" ...; Huda gets a bar model 100 = 36 + 18 + ?; exit tools added
- [omission] We Do 4 (Tiny), You Do 3 (56 dh count on) and You Do 6 (QR 50) are "slides only (Extra Practice PDF full)" although Extra page 2 is two thirds empty -> not fixed: renderer packing (see Needs shared fix)
- [support] support cards on 22 problems + 4 warm4_guides; tools preloaded
- answers recomputed (7, 72, 70, QR 4, 55, 65, 60, QR 2, 44, 28, 36, QR 10, 64, 54 -> 46, 60, 35): correct. No CCSS gaps listed. slashcheck 0. audit 0, check_layout 0 FAIL (5 pages + 2 Extra).

## G1_Flexibly_partition_numbers_to_100
- [repeat] warm4 box 4 "Count in 10s: 30, 40, 50, ___" (tens = what the lesson builds on) -> time "half past ___" (9); strands and warm tier2 updated
- [other] ccss was empty (footer showed nothing) -> "1.NBT.B.2, 2.NBT.A.1"
- [layout-fill] We Do 1 (3 tens 12 ones), You Do 1 (1 ten 17 ones) and check A, C base-10 pictures tiny in their cells -> bigger (s 28 -> 44 / 36)
- [tools] exit problems had no tools -> bundles / part-whole with their numbers
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded
- answers recomputed (5, 15, 16, 12, 14, 16, 17, 18, 5 and 15, 13 and 23, 35, 60, 33, 3 and 13): correct. No CCSS gaps listed. slashcheck 0. audit 0, check_layout 0 FAIL (5 pages + 2 Extra).

## G1_Four_operations_with_mass
- [practice-level] warm4 box 2: "Share 20 into 5 equal groups" (divide by 5, Y2) -> "Share 10 into 2 equal groups" (5)
- [practice-level] warm4 box 4: "47 + 31" column (2-digit addition, G1 level) -> "40 + 30 =" (70, add tens); strands and warm tier2 updated
- [tools] check B, You Do 8 (balance) and both exit problems had no tools -> number line 12/24, bar model 12 + 8 with equal groups 4 x 5 kg, bar model 40 + 50, equal groups 6 x 2 kg
- [omission] We Do 4 (Noor 64 − 23, column) is "slides only (Extra Practice PDF full)" -> not fixed: renderer packing
- [layout-fill] I Do 1 and 2 dial scales print very small (sheet squeezed to level 2) -> not fixed: renderer level; readable on slides
- [support] support cards on 22 problems + 4 warm4_guides; tools preloaded
- answers recomputed (60, 20, 20 kg, 80, 20, 6, 41, 80, 30, 10 kg, 77, 17, 10, 5 and 13, True 20 = 20, 90, 12): correct. No CCSS gaps listed. slashcheck 0. audit 0, check_layout 0 FAIL (5 pages + 2 Extra).

## G1_Four_operations_with_volume_and_capacity
- [practice-level] warm4 box 3: "5 × 4 =" (multiplication sign, Y2) -> "Count in 5s: 5, 10, 15, ___" (20)
- [practice-level] warm4 box 4: "64 − 30 =" (2-digit minus tens) -> "60 − 30 =" (30); strands and warm tier2 updated
- [repeat] exit 1 "A has 40 mL. B has 25 mL. Find the total. Find the difference." = I Do 1 + I Do 2 -> 50 mL and 35 mL (85 mL; 15 mL); note and guide exits updated
- [wording-sped-ell] I Do 3 "Sam pours 3 bottles ... Each bottle has 2 L." had no command -> "... Find the total volume."
- [tools] We Do 2, You Do 3, You Do 6, You Do 8 and both exits had no tools -> equal groups (bottles x L), number line jumps 12 − 7 + 6, bar models with the exit numbers
- [omission] We Do 4 (share 30 mL) is "slides only (Extra Practice PDF full)" -> not fixed: renderer packing
- [support] support cards on 22 problems + 4 warm4_guides; tools preloaded
- answers recomputed (65, 15, 6 L, 90, 20 L, 85 then 35, 15, 80, 50, 20 L, 77, 25, three cards = 20 L, 83 then 49, False 11 L, 85 and 15, 8 L): correct. No CCSS gaps listed. slashcheck 0. audit 0, check_layout 0 FAIL (5 pages + 2 Extra).

## Needs shared fix
- warm4_guides are not read by the renderer: render_site.py (guideProblems 'warm-i') and the slide notes use L["warm4"][i]["guide"] only. Every def here sets both L["warm4_guides"] and each warm4 box's "guide". Proposed: in render_html.warm4(), `w.setdefault("guide", (L.get("warm4_guides") or [None]*4)[i])`.
- render_sheet_weasy.py Extra Practice packing: items are reported "slides only (Extra Practice PDF full)" while the Extra PDF has room (G1_Find_change: Extra page 2 two thirds empty, 3 items dropped; also G1_Fact_families 3, G1_Draw_2D_shapes 1, G1_Estimate 1, G1_Four_operations_with_mass 1, G1_Four_operations_with_volume 1). Proposed: after placing, try each dropped item again in leftover space before giving up, or shrink cells to level 1/2 on the Extra PDF before dropping.
- render_sheet_weasy.py pagination: G1_Find_a_quarter page 2 holds only the Learn box (half a page empty) because the 2 I Do cells move to page 3 together.

COUNTS reviewed=13 found=63 fixed=55 by type: math=0, picture-mismatch=1, count-mismatch=0, unanswerable=0, wording-sped-ell=2, teacher-notes=0, omission=6 (0 fixed; Draw_2D_shapes reduced 3 -> 1), fraction-slash=0, money=0, layout-overflow=1, layout-fill=3 (1 fixed), layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=15, other=2, support=13, practice-level=9, tools=11

# qw2 part03 log (G1, 27 Nov)

## G1_Interpret_pictograms_1_1
- [spelling-style] We Do 4 pictogram row "ladybird" -> "ladybug" (US)
- [other] warm-up box 3 was a tally count (data, the lesson's own domain, builds directly to pictograms) -> place value "4 tens and 3 ones = [ ]" (43); warm tier2 line and guide Rotate strands updated
- [tools] balance tool given "book"/"cup" kinds it cannot draw -> teddy/leaf balance with a label; every support card pre-loads a pictogram tool with the lesson's rows (cats, vals, key 1) or the compare bars / part-whole with the problem's numbers
- [support] support cards on 19 problems (3 check, 2 I Do, 4 We Do, 8 You Do, 2 exit; Extra items are moved You Do / We Do) + 4 warm4_guides with tools
- [other] the planner keeps We Do 3, We Do 4 and You Do 6 on slides only (sheet 5/5 + Extra 2/2 full) -> not fixed: pictograms take full rows; caps reached
- audit 0 missing, check_layout 0 FAIL, slashcheck 0

## G1_Interpret_pictograms_2_5_and_10
- [other] warm-up box 4 "Count in 10s: 30, 40, ___" practised the lesson's own method (skip counting by the key; the check already does 2s and 5s) -> place value "5 tens and 7 ones = [ ]" (57); tier2 line and Rotate strands updated
- [tools] "Count in Ns" tools were a 0-to-N number track with no steps -> number line in the key's steps; support cards pre-load the pictogram tool (key 2 / 5 / 10, exact row values) and number lines with the skip-count jumps to each answer, compare bars and part-whole with the row values
- [support] support cards on 19 problems + 4 warm4_guides with tools
- [other] the planner moves exit 2 to Extra Practice (sheet 5/5 full) -> not fixed: pictograms take full rows
- audit 0 missing, check_layout 0 FAIL, slashcheck 0

## G1_Introduction_to_parts_and_whole
- [wording-sped-ell] no command verb: Check C "A slice is a ___ of the pizza." -> "Circle the word. ..."; We Do 3 "Is Tiny right?" -> "+ Circle Yes or No."; You Do 4 "True or false?" -> "Circle True or False."; You Do 7 "... Explain." -> "Circle Yes or No. Explain why."
- [picture-mismatch] We Do 2 "Find the whole and the parts." but the cell only asks for the whole -> "Find the whole."
- [spelling-style] learn ELL "sweep both hands round" -> "around"
- [support] support cards on 18 problems + 4 warm4_guides; tools preloaded (part-whole and bar model with each problem's whole and parts, cubes, ruler 0 to 7 cm, pentagon vertices)
- audit 0 missing, check_layout 0 FAIL, slashcheck 0

## G1_Language_of_position
- [tools] exit 1 and exit 2 notes had no tools -> a picture row (gridmap, 1 row) with the problem's own objects; support cards pre-load each problem's own row / column of objects (gridmap items), the 3 by 3 grid with the ball / car, the tower colors, hexagon sides, quarter fraction bars
- [support] support cards on 20 problems + 4 warm4_guides
- content checked (all answers, pictures, left/right, clues): no errors
- audit 0 missing, check_layout 0 FAIL, slashcheck 0

## G1_Lines_of_symmetry_on_shapes
- [wording-sped-ell] no command verb: Check A, B, C, I Do 1, We Do 1, We Do 3 ("Both right?"), We Do 4 ("Agree?"), exit 2 -> "Circle the word." / "Circle Yes or No." / "Circle the name of this shape." / "Are both right? Circle Yes or No." / "Is Ron right? Circle Yes or No."
- [practice-level] warm-up box 2: 10 less than 58 -> 10 less than 40 (tens only, K level); box 3: 47 − 20 -> 60 − 20 (subtract tens, K level)
- [spelling-style] I Do 2 note "turn A round" -> "around"
- [tools] no problem had tools -> every note now pre-loads shapes2d with the problem's own shapes and symmetry shown (grid paper for the complete-the-shape items)
- [teacher-notes] notes were built with lessons._gd directly (fields lost) -> def-local _gd wrapper keeps the fields so the support card and tools can be added (def-only)
- [layout-fill] Ron's pentagon picture made bigger (size 140 -> 210) -> still small in its Extra cell (the planner caps it beside Yes/No and the frame); not a FAIL
- [support] support cards on 20 problems + 4 warm4_guides
- audit 0 missing, check_layout 0 FAIL, slashcheck 0

## G1_Make_a_pound
- [money] You Do ★★★ Omar (2 balls at QR 1 each) answer "QR 1 and 43 dh" (G1 writes amounts of 100 or more in dirhams, Tim Q7) -> "2 balls cost 200 dh. 57 + 43 = 100, then 100 more: 143 dh"; steps and point rewritten; its number line tool now 50 to 200 with the +100 jump
- [wording-sped-ell] We Do 4 "True or false? ... Explain." -> "... Circle True or False. Explain why."
- [tools] Check A ten frame tool used "n" (not a tenframe field) -> count 6; exit 1 and 2 had no tools -> ten 10 dh coins / number line 58 to 60 to 100
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (coins with each problem's coins, number lines with the next-ten jumps, 100 square shaded to the amount, part-whole bonds to 100, equal-coins bar models)
- [other] lesson title reads "Make a riyal" (slug g1-make-a-pound kept) -> left as is (title not changed by QA)
- audit 0 missing, check_layout 0 FAIL, slashcheck 0

## G1_Make_equal_groups
- [practice-level] warm-up box 4: 56 − 23 -> 18 − 6 (within 20); warm tier2 line updated
- [wording-sped-ell] "Describe the groups." (Describe is not a command verb from the set; 5 places) -> "Complete the sentence."; "Describe the dice." -> "Look at the dice. Complete the sentence."; warm box 3 and Check C bare number strings -> "Count in 5s." / "Count in 2s."; Check A "Circle." -> "Circle Yes or No."
- [tools] Check C number line jumps were bare numbers [2, 2, ...] (not the jumps format) -> [[6, 8, "+2"], [8, 10, "+2"]]; We Do 3 counters 11 -> part-whole 4, 4, 3; exit 1 and 2 had no tools -> equal groups 5 of 4, 2 of 6
- [spelling-style] guide "rings drawn round counters" -> "around"
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (equalgroups with each problem's groups and size, counters total, number lines in 2s / 5s)
- [other] the sheet prints the check as C (full row) above A and B -> not fixed: renderer box order (Needs shared fix)
- audit 0 missing, check_layout 0 FAIL, slashcheck 0

## G1_Make_equal_groups_grouping
- [practice-level] warm-up box 4: 53 − 20 -> 40 − 20 (subtract tens, K level)
- [other] warm-up box 3 "Share 12 into 3 equal groups" practised division (the lesson's own cluster, last week's step) -> place value "3 tens and 6 ones = [ ]" (36); tier2 line and Rotate strands updated
- [repeat] exit 1 (10 apples, 2 on each plate) repeated I Do 1 -> 12 apples, 2 on each plate (6; 12 ÷ 2 = 6), prompt now has a command ("Circle groups of 2."); exit 2 (15 in groups of 3) repeated We Do 1 -> 20 in groups of 4 (5); notes and guide exit lines updated
- [wording-sped-ell] We Do 4 "Is Sam right? Explain." -> "Is Sam right? Circle Yes or No. Explain why."
- [tools] exit tools added (equal groups 6 of 2; 5 of 4 and a number line in 4s); support tools pre-load equal groups and numbered jumps for each total and group size
- [support] support cards on 19 problems + 4 warm4_guides
- audit 0 missing, check_layout 0 FAIL, slashcheck 0

## G1_Make_equal_groups_sharing
- [practice-level] warm-up box 4: 47 − 5 -> 17 − 5 (within 20)
- [repeat] You Do ★ "Share 12 counters into 3 equal groups" repeated We Do 4 (12 dates between 3 friends) -> 9 counters into 3 groups (3); exit 1 "Share 20 into 5 equal groups" repeated You Do ★★ (20 into 5 parts) -> 18 into 3 groups (6), with "Draw them."; notes, tools and guide exit line updated
- [wording-sped-ell] We Do 3 "True or false?" -> "Circle True or False."; You Do 1 (no command) -> "... Complete the sentence."
- [spelling-style] "go round (again)", "round and round" in notes and guide -> "around"
- [tools] bar model tools were bare {"k": "barmodel"} (no values) -> share mode with total, groups and answer (12 ÷ 4, 20 ÷ 5); exit tools added (3 groups of 6; 30 flowers into 5 vases)
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (equal groups, share bar models, ten rods)
- audit 0 missing, check_layout 0 FAIL, slashcheck 0

## G1_Make_tally_charts
- [practice-level] warm-up box 4: 26 + 10 -> 30 + 20 (add tens, K level)
- [other] warm-up box 1 "Count in 5s" was the lesson's own method (gates are counted in 5s; Check A also counts in 5s) -> "Count in 2s: 2, 4, 6, ___, ___"; Rotate strands and tier2 line updated
- [repeat] exit 1 "Draw tally marks for 12" repeated I Do 2 -> 14; exit 2 (count 6 marks) repeated You Do ★★★ Sam's 6 marks -> 11 marks; notes, tools and guide exit lines updated
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded (tally with each number or chart rows, counters, picture counters per shape, compare bars)
- [other] We Do 4 and You Do 6 stay slides-only (sheet 5/5 and Extra 2/2 full) -> not fixed: caps
- audit 0 missing, check_layout 0 FAIL, slashcheck 0

## G1_Make_the_same_amount
- [wording-sped-ell] We Do 4 "True or false? Explain." -> "Circle True or False. Explain why."
- [tools] exit 1 and exit 2 had no tools -> coins 50, 10, 10 and 25, 25, 10, 10; sets A (25, 25) and C (10 x 4, 5)
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (coins / notes with each problem's own set, equal-parts bar models for swaps, part-whole and number line for the missing coin)
- [layout-fill] Extra Practice QR 50 / QR 10 notes and exit 2 coin sets print small in their cells -> not fixed: helper C() sizes (g1_count_money_pence), not a FAIL
- [other] lesson title reads "Make the same amount (riyals and dirhams)" (slug keeps the old US title) -> left as is
- audit 0 missing, check_layout 0 FAIL, slashcheck 0

## G1_Measure_in_centimetres
- [tools] ruler tools for objects that do not start at 0 were loaded with the LENGTH as the end mark (straw 2 to 9 instead of 2 to 11; Kim's crayon 1 to 5 instead of 1 to 6; stick 3 to 7 instead of 3 to 10; exit line 2 to 6 instead of 2 to 8) -> end marks fixed; exit 2 also gets the number line with the 2 to 8 jump
- [practice-level] warm-up box 4: 42 − 7 -> 15 − 7 (within 20); warm tier2 help updated
- [wording-sped-ell] Check B "Is the arrow the length or the height?" -> "... Circle."
- [teacher-notes] notes were built with lessons._gd directly (fields lost) -> def-local _gd wrapper keeps the fields so the support card can be added (def-only)
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (ruler with each object's start and end, cm cubes, number line jumps for not-at-0 items)
- audit 0 missing, check_layout 0 FAIL, slashcheck 0

## G1_Measure_in_litres
- [practice-level] warm-up box 4: 68 − 35 (column) -> 16 − 5 (within 20); strand, Rotate and tier2 updated
- [repeat] exit 1 (bucket at 8 L, lines in 2s) repeated I Do 2 -> 4 L (lines in 2s); notes, tools and guide exit line updated
- [layout-fill] exit 1 bucket printed tiny in a full-width exit row -> both exit problems half width; bucket now fills its cell
- [picture-mismatch] You Do ★★ "Each bucket holds 10 L" but the picture shows bottles -> "Each bottle holds 10 L"; steps updated
- [wording-sped-ell] You Do ★★★ "Circle True or False. Explain." -> "Explain why."
- [tools] We Do 3, You Do 3, You Do 6, You Do 8 and exit 2 had no tools -> jug (big/small containers, 1 L), equal-groups bar of 3 x 10 L, jug 6 L in 2s
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (jug with each value, max and line step; number lines in the scale's step; bar models for totals)
- [layout-fill] You Do ★★★ Kim's bucket prints small in its Extra cell -> not fixed (not a FAIL)
- audit 0 missing, check_layout 0 FAIL, slashcheck 0

## G1_Measure_in_millilitres
- [practice-level] warm-up box 4: 54 + 32 (column) -> 40 + 30 (add tens, K level)
- [other] warm-up box 2 "Circle the glass with more water" (volume: the lesson's own measure, and the Check does full/not full) -> place value "5 tens and 2 ones = [ ]" (52); Rotate strands and tier2 line updated
- [repeat] exit 1 (70 mL) repeated We Do 3 (draw 70 mL) -> 20 mL; exit 2 (45 mL) repeated I Do 2 -> 85 mL (lines worth 5); notes, tools and guide exit lines updated
- [tools] Check B / C and We Do 4 number lines had no step, marks or jumps -> 10s with the 30 to 40 jump, 40 to 45 jump, 5s jumps to 15; exit tools added (jug 20 mL; 85 mL in 5s)
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (jug with each volume and line step, number lines around each reading)
- [other] Check prints B (full row) above A and C -> renderer box order (Needs shared fix)
- audit 0 missing, check_layout 0 FAIL, slashcheck 0

## G1_Non_unit_fractions
- [other] warm-up box 2 "What fraction is shaded?" (1 third: last week's unit fractions, what today's lesson builds on) -> money "Count the money: 10 dh and 5 dh" (15); Rotate strands and tier2 line updated
- [wording-sped-ell] "What fraction is shaded? / circled?" (no command verb, 8 prompts) -> "Write the shaded fraction." / "Write the circled fraction." (a longer wording pushed the sheet to 6 pages)
- [repeat] exit 1 (square, 3 of 4 shaded) repeated I Do 1 / You Do ★ 3 quarters -> bar with 4 of 5 shaded; notes, tools and guide exit line updated
- [tools] exit 1 and exit 2 had no tools -> fraction bars (5 / 4 shaded; thirds 1 and 2)
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (fraction bars with each denominator and shaded count, fraction lines with the fraction marked as {den, num}); support text passes through the def's _finish so its fractions are written in words
- [layout-fill] I Do 1 triangle prints small above the 2 stem frames -> not fixed (planner; not a FAIL)
- audit 0 missing, check_layout 0 FAIL, slashcheck 0

## Needs shared fix
- render_sheet2 check / box order: when one check box needs a full row it prints first, so the sheet reads C, A, B (G1_Make_equal_groups) or B, A, C (G1_Measure_in_millilitres). Proposed: keep the A, B, C order (full-row box last, or letter boxes in print order).
- Planner caps: pictogram lessons (G1_Interpret_pictograms_1_1, G1_Make_tally_charts) leave 2 to 3 We Do / You Do problems slides-only because every pictogram takes a full row and sheet 5/5 + Extra 2/2 are full. Proposed: let pictograms with 3 or 4 rows sit in half-width cells.
- Small pictures in half cells next to a Yes/No pair plus a frame line (symmetry Ron's pentagon, litres Kim's bucket, non-unit fractions I Do 1 triangle, same-amount QR notes): planner gives the work area the height. Proposed: scale the picture up to the free cell height (Tim's "fill the cell").
- L["warm4_guides"] is set in every def of this part, but no renderer / player code reads it yet (grep finds it only in defs). Proposed: render each warm-up box's guide on the warm-up slide and in the guide like the problem notes.

COUNTS reviewed=15 found=65 fixed=54 by type: math=0, picture-mismatch=2, count-mismatch=0, unanswerable=0, wording-sped-ell=10, teacher-notes=2, omission=0, fraction-slash=0, money=1, layout-overflow=0, layout-fill=5, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=5, repeat=6, other=13, practice-level=8, tools=13, support=15 lessons (293 support cards + 60 warm4_guides)

# qw2 part 04 log (G1, 27 Nov)

## G1_Numbers_to_20
- [repeat] exit 1 "Count. Use the full ten frame first." 13 repeated You Do ★ (ten frames, 13) -> exit now 11 (10 + 1 = 11); notes, tools, guide exit line updated
- [repeat] We Do 2 rekenrek 16 (sixty / sixteen / six) repeated the Learn picture and rule example (16) -> rekenrek 19 (ninety / nineteen / nine); notes, tool and We Do watch line updated
- [support] support cards on 22 problems + 4 warm4_guides; tools preloaded (number track hides, ten frames 2-frame counts, bundles, rekenrek, column, coins, number lines with jumps)
- answers recomputed: correct. Practice level: warm-up 4 + 3, count 8, 1 more than 9, 6 vs 9 (K level); Extra Practice items are today's skill. No CCSS gaps listed. slashcheck TOTAL 0. Audit 0, check_layout 0 FAIL (5 pages + 1 Extra).

## G1_Oclock_and_half_past
- [repeat] You Do ★ 1 half past 7 repeated We Do 1 (circle half past 7) -> half past 1
- [repeat] We Do 4 Tiny's half past 4 and You Do ★★★ Mo (clock at half past 4) repeated I Do 2 (draw 4:30) -> Tiny draws half past 11 (hour hand on 11), Mo's clock half past 12 ("It is half past 1"); notes, tools, show call updated; You Do ★★ "circle all half past" 9:30 (= You Do draw 9:30) -> 10:30
- [ccss-test-type] MD Q7 "draw the hands for a digital time" asked in You Do + Exit; exit had none -> exit 2 is now "Draw the hands. Show 6:30." and, as the exit keeps one problem on the page, the exits are ordered so the draw item stays in the exit (8:30 write goes to Extra Practice)
- [wording-sped-ell] Check B "The hour hand is long or short? Circle." (question, no verb first) -> "Circle the word. The hour hand is long / short"
- [practice-level] warm-up box 4: 45 + 20 -> 50 + 30 (K level: add tens); strand "adding tens", warm tier2 line updated
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded (clock with each time, digital clock, turns, fraction bar, bundles, number lines)
- answers recomputed: correct. slashcheck TOTAL 0 (the warm quarter is stacked). Audit 0, check_layout 0 FAIL (5 pages + 2 Extra).

## G1_Order_lengths_and_heights
- [picture-mismatch] I Do 1 "Order the crayons": the picture is 3 colored bars, not crayons -> "Order the bars. Start with the shortest." (note: the bars are 3 crayon lengths)
- [repeat] Learn picture (bars 8, 5, 7 cm) was exactly I Do 1 -> Learn bars 10, 6, 8 cm
- [other] warm-up box 2 "Circle the longer line" practised the lesson's own strand (compare lengths, the check's job) and boxes 1 and 4 were both addition -> box 2 count in 2s (2, 4, 6, 8, ___), box 4 fractions (is 1 half shaded?); strand lists updated
- [practice-level] warm-up box 4: 45 + 20 (G1 level) -> replaced by the fractions box (see above); box 1 6 + 7 stays (K level)
- [wording-sped-ell] We Do 2 "Is Tiny right?" (no command) -> "... Is Tiny right? Circle."
- [support] support cards on 22 problems + 4 warm4_guides; tools preloaded (measure-with-units tool loaded with each problem's 3 lengths or towers, ruler start/end, number lines with the marks, m-cm convert, compare bar model for the buildings)
- answers recomputed: correct (B, C, A; B, C, A; B, A, C; C, A, B; A, C, B; B; C, A, B; 18, 25, 31; False; 12 cm and 1 m; A, C, B; B, A, C). CCSS MD Q1 to Q3 present (dotted lines, bars, longest to shortest in the exit). slashcheck 0. Audit 0, check_layout 0 FAIL (5 + 2 Extra).

## G1_Partition_numbers_to_100
- [practice-level] warm-up box 4: 45 − 12 (G1 2-digit subtraction) -> 50 − 20 (K level: subtract tens); warm tools number line updated
- [wording-sped-ell] Check A "What number is shown?" and Check B "How many tens are in 67?" (questions, no command verb) -> "Write the number." / "Write the tens in 67. 67 has ___ tens"; We Do 3 and You Do ★★ Tiny "Is Tiny right?" -> "... Is Tiny right? Circle."
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded (bundles, part-whole with the parts, T | O chart digits, ten frames, number track 106 to 112, hundred square window, unitmeasure lines)
- answers recomputed: correct. slashcheck 0. Audit 0, check_layout 0 FAIL (5 + 2 Extra; We Do 4 "80 + 7" is slides only because the 2-page Extra Practice is full: renderer choice, left as is).

## G1_Quarter_past_and_quarter_to
- [repeat] exit 1 "Draw the hands. Show quarter past 3." repeated We Do 3 (draw quarter past 3) -> quarter past 12
- [repeat] exit 2 quarter to 9 (8:45) repeated You Do ★★ "Draw the hands. Show quarter to 9." -> quarter to 2 (1:45); exit notes, tools and guide exit lines updated
- [wording-sped-ell] warm box 2 "What time is it?", warm box 3 "How many quarters make a whole?" and Check A "It is half past what? Write the hour." -> "Write the hour.", "Count the quarters in the whole. ___ quarters", "Write the hour. half past ___"
- [practice-level] warm-up box 4: 63 − 30 -> 70 − 30 (K level: subtract tens); strand "subtracting tens"
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded (clock with each time, fraction circles, fraction bars, bundles, number lines)
- answers recomputed: correct. slashcheck 0. Audit 0, check_layout 0 FAIL (5 + 2 Extra; the exit keeps 1 problem on the page, the other is in Extra Practice).

## G1_Recognise_a_quarter
- [repeat] You Do ★★★ Tiny's bar (parts 1, 2, 1, 2, first shaded) was the exact I Do 2 picture -> parts 1, 1, 1, 3 with the big part shaded
- [repeat] exit 1 "Color 1 quarter" of a 2 by 2 square repeated We Do 1 (color 1 quarter of the square) -> a bar in 4 equal parts
- [other] warm-up box 3 "Is 1 half shaded?" practised the lesson's own strand (fractions; also Check C) -> count in 5s (5, 10, 15, ___); strand list and warm tier2 line updated (first try overflowed the cell by 0.8 mm: check_layout FAIL, fixed with a smaller frame line)
- [practice-level] warm-up box 4: 45 − 20 -> 60 − 20 (K level: subtract tens)
- [wording-sped-ell] Check B "How many equal parts?" and I Do 1 "What fraction is shaded?" -> "Count the equal parts." / "Write the fraction that is shaded."
- [support] support cards on 22 problems + 4 warm4_guides; tools preloaded (fraction bars with den and shaded parts, 2D shapes, ten frames, bundles, hundred square multiples of 5)
- answers recomputed: correct. CCSS G Q6 word multiple choice present (We Do 4, You Do ★ and ★★ "one whole"). slashcheck 0. Audit 0, check_layout 0 FAIL (5 + 2 Extra; We Do 4 slides only, Extra Practice full: renderer choice).

## G1_Recognise_a_third
- [repeat] Check A picture (parts 1, 2, 1) was the I Do 2 picture -> parts 1, 3, 2; You Do ★ "Is 1 third shaded?" and exit 1 used the same bar as We Do 4 and Learn (3 parts, first shaded) -> a tall 3-part rectangle (last part shaded) and a bar with the middle part shaded
- [other] warm-up box 3 "Is 1 quarter shaded?" practised the lesson's own strand (fractions) -> count in 10s (20, 30, ___); strand list and warm tier2 updated (first try "10, 20, 30, ___" overflowed the cell: check_layout FAIL, shortened)
- [wording-sped-ell] Check C "How many equal parts?" and I Do 1 "What fraction is shaded?" -> "Count the equal parts." / "Write the fraction that is shaded."
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded (fraction bars den 2, 3, 4 with shaded parts, 2D shapes, bundles, counters)
- answers recomputed: correct. Practice level: warm 9 + 6, 70 − 30 (K level). slashcheck 0. Audit 0, check_layout 0 FAIL after the fix (see final render).

## G1_Recognise_equal_groups
- [other] warm-up had 2 addition boxes (7 + 3 and 8 + 5) -> box 4 is shape (count the sides of a pentagon, last term); strands and the guide's Warm-up line updated
- [repeat] exit 1 "Draw 4 equal groups of 3" repeated We Do 2 (4 groups of 3) -> "Draw 3 equal groups of 2" (3, 2, 6); exit 2 joined / spread groups of 2 repeated We Do 1 (groups of 2 joined and spread) -> groups of 3; Learn picture 3 plates of 5 was exactly You Do ★ 2 -> 3 plates of 6; exit notes, tools and guide exit lines updated
- [wording-sped-ell] Check A "How many counters?", Check C "Do the plates have the same number?", I Do 1 "Are the groups equal or unequal?", We Do 1 "Are they equal?", We Do 4 and You Do ★★★ "True or false?", exit "Equal or unequal?" (questions, no command) -> "Count the counters.", "Count each plate. The same number? Circle.", "Circle equal or unequal.", "Circle true or false."
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded (equal groups with groups / each / total, counters in rows, number track for 3s, compare 46 and 64, pentagon)
- answers recomputed: correct. slashcheck 0. Audit 0, check_layout 0 FAIL (5 + 2 Extra).

## G1_Recognise_tens_and_ones
- [practice-level] warm-up box 4: 36 + 10 (G1 level) -> count in 5s (10, 15, ___); this also removes the second addition box (boxes 1 and 4 were both add); strand list and the guide's Warm-up line updated (first try "5, 10, 15, ___" was off center: check_layout FAIL, shortened)
- [wording-sped-ell] Check A "How many?", warm box 3 "Count on. What comes after 49?", every "What number is shown?" (I Do, We Do, You Do, exit) and "How many straws?" (questions, no command), You Do ★★★ "Is Tiny right?" -> "Count the counters.", "Circle the number after 49.", "Write the number.", "Count the straws.", "... Is Tiny right? Circle."
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded (bundles with each number's tens and ones, T | O chart digits, hundred square, bar model and number line for Jo's 68 candles)
- answers recomputed: correct. slashcheck 0. Audit 0, check_layout 0 FAIL (5 + 2 Extra).

## G1_Recognise_three_quarters
- [other] warm-up box 4 "Find half. Half of 10" practised the lesson's own strand (fractions) -> count in 2s (2, 4, 6, 8, ___)
- [wording-sped-ell] warm box 3 "How many faces?" (the picture shows only 3 faces) -> "Write the number of faces on a cube." (note: the hidden faces are at the back); Check C and You Do ★ "How many quarters are shaded?" -> "Count the shaded quarters."
- [repeat] exit 1 "Color three quarters of the bar" repeated We Do 2 (color three quarters of the bar) -> color three quarters of a circle
- [teacher-notes] We Do 4 tool {"k": "cube"} (generic) -> picture counters: 3 red cubes and 1 blue cube; exit notes had no tools -> fraction circles with the shaded parts
- [support] support cards on 22 problems + 4 warm4_guides; tools preloaded (fraction bars / circles den 4 with the shaded quarters, part-whole 3 and 1, cube with faces and net)
- answers recomputed: correct. Practice level: 14 − 6 (K level). CCSS G Q6 word multiple choice present (You Do and exit, "one whole" included). slashcheck 0. Audit 0, check_layout 0 FAIL (5 + 2 Extra).

## G1_Related_facts
- [repeat] Learn picture 3 + 5 / 30 + 50 was exactly I Do 1 -> Learn shows 2 + 5 / 20 + 50 (rule text updated)
- [wording-sped-ell] Check B "How many?", warm box 2 "How much money?", We Do 4 "Is Mo right?" -> "Count the tens.", "Count the money.", "... Is Mo right? Circle."
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (bundles for both parts, part-whole in ones and tens, ten frames and number lines for ___ + 7 = 13 / 13 − 7 = ___, bar model and number line for the 2-step dates story, coins 4 x 5 dh, compare 39 and 93)
- answers recomputed: correct. Practice level: warm 9 + 1, 4 x 5 dh, 39 vs 93, 16 + 4 (K level); fluency items are today's skill. CCSS OA Q6 (___ + 7 = 13 and 13 − 7 = ___) present (We Do 3, You Do ★★, exit 2). slashcheck 0. Audit 0, check_layout 0 FAIL (5 + 2 Extra; We Do 3, We Do 4 and You Do 3 are slides only: see Needs shared fix).

## G1_Shape_patterns_with_turns
- [other] warm-up boxes 2 (name a quarter turn) and 3 (continue triangle, square ...) practised the lesson's own strand (position / patterns; the check's job) -> time (half past 9, last week) and fractions (is 1 quarter shaded?, last term); strand list and warm tier2 updated
- [practice-level] warm-up box 4: 52 − 20 -> 50 − 20 (K level: subtract tens)
- [repeat] exit 1 triangle quarter turns clockwise repeated You Do ★★ 2 (the same triangle pattern and rule) -> half circle, quarter turns counterclockwise; notes, tools and guide exit line updated
- [wording-sped-ell] I Do 2 "Who is right?", You Do ★★ and exit "A ... turn is the same as:" (no command) -> "Circle who is right.", "Circle the turn that is the same as ..."
- [teacher-notes] every turns tool was {"k": "turns"} with no setup (15 notes) -> each loaded with its start, turn, direction and end; the exit notes had no tools -> added
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded
- answers recomputed: correct (incl. the half circle exit: dome up, curve left, curve down, next curve right). slashcheck 0. Audit 0, check_layout 0 FAIL (5 + 2 Extra).

## G1_Sort_2D_shapes
- [ccss-test-type] G test Q2 "Circle all the rectangles" (turned square, parallelogram distractor) missing -> You Do ★★★ 7 (was "Draw 3 different pentagons") is now "Circle all the rectangles." (turned square, rectangle, parallelogram, triangle, thin rectangle, hexagon; A, B, E) with notes
- [ccss-test-type] G test Q3 "Circle the word that names this shape" (triangle / trapezoid / square) missing in the exit -> exit 2 (was true / false 5 sides) is now that item, and the exits are ordered so it stays on the exit page (Kay's sort, a near repeat of You Do ★★ 4, goes to Extra Practice)
- [teacher-notes] no problem had tools (lesson tools counters, grid, timer) -> every note now has a 2D shapes tool with that problem's shapes (sides / vertices / angles shown); lesson tools shapes2d, patternblocks, grid
- [practice-level] warm-up box 3: 25 + 10 (G1 level, and a second addition box) -> 15 − 5 (K level); warm_domains and the guide's Warm-up line updated
- [wording-sped-ell] Check A "What is this shape called?", B "How many sides?", C "How many vertices?", I Do 2 and You Do ★ 3 "How have the shapes been sorted?", "Is Kay right?" -> "Circle the name of the shape.", "Count the sides.", "Count the vertices.", "Write the sorting rule.", "... Is Kay right? Circle."
- [wording-sped-ell] the lesson says "vertices" in G1 (Fixed math words: say "corner" in PK4 to G1) -> not fixed: WRM Y2 and the CCSS test use vertex; for Tim to decide
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded
- answers recomputed: correct. slashcheck 0. Audit 0, check_layout 0 FAIL (5 + 2 Extra; We Do 4 slides only).

## G1_Subtract_1digit_from_2digit_across_10
- [practice-level] warm-up box 4: 26 + 7 (G1 level: 2-digit add across 10) -> 8 + 7 (K level)
- [wording-sped-ell] warm box 3 "How much money?", I Do 2 (no command), You Do ★★★ "Is Tiny correct?", exit 2 "Which did you choose? Why?" -> "Count the money.", "... Write the answer.", "... Is Tiny correct? Circle.", "Work out 46 − 9. Circle the method you used. Explain why."
- [support] support cards on 14 problems + 4 warm4_guides; tools preloaded (number lines with the 2 jumps through the ten, part-whole of the number taken away, bundles, T | O chart, coins 25 and 5 dh)
- answers recomputed: correct (37, 16, 36, 30, 27, 20, 15, 3, 27, 24, 55, 24, 65, 27, 28, 37). slashcheck 0. Audit 0, check_layout 0 FAIL (5 pages + 1 Extra; page 5 has an empty band above the exit: renderer places the exit at the page foot).

## Needs shared fix
- L["warm4_guides"] is set in all 14 lessons, but nothing reads it yet (grep: no use in render_html.py, render_site.py, player/*). The warm-up slides still show the shared warm_guide. Proposed: render_html.py / player guide panel use L["warm4_guides"][i] for warm-up box i when present (with its tools and support card).
- render_sheet2 Extra Practice packing: "slides only (Extra Practice PDF full)" drops problems from print although the last Extra page has room (G1_Related_facts: Extra page 2 holds 1 problem, yet We Do 3, We Do 4 and You Do 3 are slides only; also G1_Partition_numbers_to_100 We Do 4, G1_Recognise_a_quarter We Do 4, G1_Sort_2D_shapes We Do 4). Proposed: fill the last Extra page before marking items slides only.
- audit.py does not check the 26 Nov additions (support card on every problem, warm4_guides length 4, tools present). Proposed: add those checks so gaps show up.

COUNTS reviewed=14 found=50 fixed=49 by type: math=0, picture-mismatch=1, count-mismatch=0, unanswerable=0, wording-sped-ell=14, teacher-notes=3, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=3, spelling-style=0, repeat=14, other=6, practice-level=9, support=14 (all 14 lessons: 290 problem cards + 56 warm4_guides), tools=3 (generic or missing tools; every tools list is now preloaded)

# qw2 part 05 log (G1, 27 Nov)

## G1_Subtract_across_10
- [repeat] exit 1 "Find 14 − 6" repeated I Do 2 -> 13 − 5 (13 − 3 = 10, 10 − 2 = 8); notes, guide exits line updated
- [repeat] exit 2 column 14 − 8 repeated You Do 5 -> 17 − 9 = 8
- [repeat] You Do 7 Amir 16 − 7 repeated We Do 3 -> 17 − 8 partitioned into 7 and 1 (True, 9); note + tool updated
- [tools] tenframe tools used field "n" (not in TOOLS_SPEC) -> count / frames / count2
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (ten frames, part-whole, number lines with labelled jumps, column 14 − 8 / 17 − 9)
- answers recomputed: correct. Practice level: warm-up 6 + 3, 8 + 5, 15 = 10 + 5, 10 = 3 + 7 (K level). No CCSS gaps listed. slashcheck TOTAL 0. Audit 0, check_layout 0 FAIL (5 + 2 Extra).

## G1_Subtract_two_2digit_not_across_10
- [wording-sped-ell] You Do 3 had an empty prompt (bare 48 − 11) -> "Subtract."
- [tools] exit 1 and 2 had no tools -> pvchart 47 + bundles; part-whole 54 / 24 + pvchart 54
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (bundles, pvchart T/O, column −, part-whole, bar models, number lines with jumps, coins 10 10 5)
- [other] the planner keeps We Do 4 (Tommy) and You Do 6 (Jo and Tom, 2-step) on slides only (sheet 5/5 + Extra 2/2 full) -> not fixed: caps reached (tried dropping the ★★★ work grid: no change, reverted)
- [practice-level] warm4 box 4: 68 − 20 (2-digit minus tens) -> 60 − 20 = 40 (subtract tens); slide, warm guide updated
- answers recomputed: correct (32, 32, 33, 21, 35, 31, 38 − 15 = 23, 45 − 34 = 11, 37, 68, 34, 14/39, digits 3 apart, 26, 35, 30). Practice level: warm-up 9 + 6, after 69, 10 + 10 + 5 dh, 60 − 20 (K level). No CCSS gaps listed. slashcheck TOTAL 0. Audit 0, check_layout 0 FAIL (5 + 2 Extra).

## G1_Tables
- [repeat] exit 2 "Which sport is the most popular?" (same sport table) repeated We Do 2 -> new pet table (cat 5, dog 12, fish 7): most popular = dog; note, tools, guide exits line updated
- [practice-level] warm4 box 4: 47 − 20 -> 50 − 20 = 30 (subtract tens)
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded (datatable rows/values, bar graph, compare bar models with the gap, tally cats/counts, objects to sort, ten frames, number lines)
- answers recomputed: correct (cow 2 sheep 6 bird 3; 9/8/14; 8; football; 8 more; 7/5/6; 4; orange; 4/6; banana; 5 more; 6/11/3; 25; No 5; 6 more; dog). No CCSS gaps listed. slashcheck TOTAL 0. Audit 0, check_layout 0 FAIL (5 + 2 Extra).

## G1_Tell_time_past_the_hour
- [practice-level] warm4 box 4: 34 + 25 (2-digit add) -> 30 + 20 = 50 (add tens); strand "Add tens", tier2 line and guide strands updated
- [tools] prereq C (minute hand) and both exits had no tools -> clock 3:00, 2:20 + number line in 5s, 9:15
- [layout-fill] Extra Practice clocks for You Do 6 and 8 (circle all / same or different) print small under 3 stacked choices -> not fixed: making them half-width pushed You Do 6 to slides only; reverted (renderer sizing)
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (clock times, number line 0 to 60 in 5s with the jumps, turns half, bundles)
- answers recomputed: correct; clocks match the times (hour hands past the hour; Tiny's wrong clock shows the minute hand on 10). No CCSS gaps listed. slashcheck TOTAL 0. Audit 0, check_layout 0 FAIL (5 + 2 Extra).

## G1_Tell_time_to_the_hour
- [repeat] warm4 box 2 read half past 4 and box 4 drew half past 4 (same time twice) -> box 2 now half past 7
- [wording-sped-ell] warm4 box 4 "Show 4:30." (digital notation; slide says half past 4) -> "Show half past 4."
- [tools] prereq C number line 0 to 20 with no step or jumps -> step 5, jumps back 20, 15, 10, 5; exits had no tools -> clock 7:50 / 4:45 + count-back number line
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded (clock times, number line 0 to 60 counting back in 5s from 60 to the minute hand, ten frame 10, part-whole 10)
- answers recomputed: correct (20 past 2, 9, 5; 20 to 7, 10 to 5, quarter to 3; 25 to 9, 5 to 11, quarter to 2, False 20 to 6; 10 to 4, quarter to 12, 7 o'clock, 20 to 10, 25 to 3, 10 to 6, B and C, 25; 10 to 8, quarter to 5). Practice level: 10 − 4 (K). No CCSS gaps listed. slashcheck TOTAL 0. Audit 0, check_layout 0 FAIL (5 + 2 Extra).

## G1_Temperature
- [repeat] exit 1 read the arrow at 14 °C on the 0 to 20 thermometer (marks of 2) = I Do 1 -> arrow at 12 °C; note, watch line, guide exits line updated
- [tools] I Do 3, We Do 3, You Do 5, 6, 8 and both exits had no tools -> number lines with the thermometer's marks and the reading marked / jumps +5, −3 (the fixed-list "thermometer" key has no player tool, so a number line with the same scale stands in)
- [layout-fill] horizontal thermometers in half-width cells print short (11 to 13 space WARNs) -> not fixed: a shorter tube (w=260) only crowded the labels; reverted. Needs renderer/helper sizing (see Needs shared fix)
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (thermometer number lines, compare 24/18, bar model Doha 32 / London 14, ten frames, equal groups 14 into 2, coins 10 5 5)
- answers recomputed: correct (40, 6, 25; 2/14, 35, 30; 70, False 38, B, 17; 9, 40, 60, 2/16, 45, 9, 18, True; 2/12, 14). Practice level: 8 + 6, half of 14, 10 + 5 + 5 dh, count in 2s (K). No CCSS gaps listed. slashcheck TOTAL 0. Audit 0, check_layout 0 FAIL (5 + 2 Extra).

## G1_The_5_and_10_times_tables
- [repeat] You Do 8 true/false "6 × 5 = 3 × 10" repeated I Do 1 (6 × 5 and 3 × 10) -> "10 × 5 = 5 × 10" (True); steps updated
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded (arrays 6×5 / 3×10 etc., equal groups, number lines in 5s and 10s with jumps, 100 square multiples, coins 10 dh ×4 and 5 5 5 10 10, compare 30/60 and 46/64)
- answers recomputed: correct (40, 15, 40; 30/30, tracks; 35 5s only / 80 both / 65 5s only, 20/20, <, 6; 40/40 dh, 25/50, 20 40 60, 25 30 45 50, 1/10, b) 40, 35 dh, T T F; 35/70, 8). Practice level: 6 + 4, 3 coins of 5 dh, 46 vs 64, 4 × 5 (K: small equal groups of 5). No CCSS gaps listed. slashcheck TOTAL 0. Audit 0, check_layout 0 FAIL (5 + 2 Extra).

## G1_The_5_times_table
- [repeat] exit 1 "8 × 5 = ___" repeated We Do 4 (40 = 5 × 8) and "___ × 5 = 25" repeated exit 2 (5 coins, 5 × 5) -> "10 × 5 = 50", "3 × 5 = 15"; note, tools, guide exit line updated
- [wording-sped-ell] You Do 7 "He pays with 50 dh" (guessed pronoun for Jack) -> "Jack pays with 50 dh"; watch line too
- [layout-overflow] You Do 6 "6 × 5 ? 4 × 5 + 2 × 5" wrapped inside "2 × 5" in a half cell -> wide=True (one line)
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded (equal groups of 5 with totals, 5s number lines with the jumps, fingers 5, coins 5 dh ×4/5/6, arrays, compare 35/40, bar model 50 = 20 + ?)
- [other] the planner keeps We Do 4 (missing numbers 9 × 5, 5 × 8) on slides only (sheet 5/5 + Extra 2/2 full) -> not fixed: caps reached
- answers recomputed: correct (20, 10, 15; 15, 35; 30, 20, <, 45/8; 10, 20, 20 25, 55/7/0/2, c), =, 30 dh, No 35; 50/3, 25). Practice level: 8 + 2, 2 coins of 10 dh, 75 vs 57, 2 × 3 array (K). No CCSS gaps listed. slashcheck TOTAL 0. Audit 0, check_layout 0 FAIL (5 + 2 Extra).

## G1_Two_step_problems
- [wording-sped-ell] guessed pronouns for named characters (Ali, Tom, Sara, Omar, Huda, Ben, Lina: "he/she/her/his") in 9 prompts and 4 notes -> the name each time
- [practice-level] warm4 box 4: 45 + 30 -> 40 + 30 = 70 (add tens); box 3: 70 + ___ = 100 (bonds to 100, G1 level) -> 13 + ___ = 20 (bonds to 20); strands, tier2 line and guide Rotate updated
- [layout-overflow] Check A and B "QR 15 + QR 12 = QR ___" crossed the 54 mm cell (2 FAIL each after the warm change re-flowed page 1) -> the sum on one line, "QR ___" on the next
- [tools] exits had no tools -> bar models 30 + 15 / 45 − 20 and 8 + 5 / 20 − 13
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded (bar models per step, play QR notes and dh coins, number lines for change, column 64 − 28 / 47 + 26 / 61 − 37, compare bars 18 vs 9)
- [other] the planner keeps We Do 4 and You Do 6 on slides only (sheet 5/5 + Extra 2/2 full) -> not fixed: caps reached
- answers recomputed: correct (27, 13, 4; 10, 39 dh; 8, False 25 dh, 76, 36; 10, 25/15, 9/1, 73, b) 25 dh, 24, 4, 9; 45/25, 13/7). No CCSS gaps listed. slashcheck TOTAL 0. Audit 0, check_layout 0 FAIL (5 + 2 Extra).

## G1_Use_a_place_value_chart
- [tools] exits had no tools -> bundles 4 tens 7 ones + pvchart 47; pvchart 60
- [layout-fill] I Do 3 (write the digits for 4 rods) prints a small chart in its half cell -> not fixed: wide=True pushed the sheet to 6 pages; reverted (renderer sizing)
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (pvchart T/O with each number, bundles tens/ones, 100 square tens, column 15 − 4, ten frames)
- answers recomputed: correct (26, 4/3, 70; 53, 25 drawn, 40; 32, 47 drawn, No 75; 62, 26, 9, 36 drawn, 94, b) 81, T T F, Yes 63; 47, 60). Practice level: 8 + 5, 3 tens 4 ones, 15 − 4, count in tens (K). No CCSS gaps listed. slashcheck TOTAL 0. Audit 0, check_layout 0 FAIL (5 + 2 Extra).

## G1_Use_arrays
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (array rows/cols with showTotal, counters in rows, equal groups, bar model 12 = 2 + ?, coins 10 dh ×3, compare 68/86, bundles 7 tens)
- [other] We Do 4 (draw 7 × 3) stays on slides only (sheet 5/5 + Extra 2/2 full) -> not fixed: caps reached
- [layout-fill] warm4 box 2 coins_row(3, 10, r=26) prints small coins whose "10 dh" labels touch the rims -> not fixed (shared helper defs/_yb26.coins_row; same in G1_The_5_times_table box 2)
- answers recomputed: correct (15, 6, row; 15/15, 15/15; 12/12, 3×4 & 4×3 = 12, 5 × 3, 21; 10/10, 8/8, 2 rows of 3 = 6, 2×9 & 9×2 = 18, a), 3 × 2, 10, Yes 20/20; 18/18, T T F). Practice level: 7 + 3, 3 coins of 10 dh, 68 vs 86, 30 + 40 (K). No CCSS gaps listed. slashcheck TOTAL 0. Audit 0, check_layout 0 FAIL (5 + 2 Extra).

## G1_Use_lines_of_symmetry_to_complete_shapes
- [practice-level] warm4 box 3: 56 − 20 (2-digit minus tens) -> 50 − 20 = 30 (subtract tens)
- [math] We Do 1 answer "vertices at 4 and 5 squares; an upside-down L" (counted from the grid edge, wrong shape name) -> "vertices 1 and 2 squares right of the line; a T shape"
- [tools] every grid tool was generic {"k": "grid"} -> 6 by 6 grid like the pictures; "circle the shapes with a line of symmetry" opened plain pattern blocks -> shapes2d with that problem's 5 shapes and symmetry shown
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (6 × 6 grid, geoboard, shapes2d lists with symmetry, hexagon sides, bundles 5 tens, number lines)
- answers recomputed: correct (Yes, Yes, 3; rectangle 2 each side, triangle vertex 2 right; T shape, No (a copy), B C E, middle lines; rectangle 4 × 2, triangle 1 right, trapezoid 1 and 2, lines, A C E, I shape, arrow, True; house 2 right, lines). Practice level: 7 + 6, hexagon sides, 50 − 20, count in 2s (K). No CCSS gaps listed (test types already in: circle shapes with a line of symmetry, draw the line). slashcheck TOTAL 0. Audit 0, check_layout 0 FAIL (5 + 2 Extra).

## G1_Write_numbers_to_100_in_expanded_form
- [repeat] You Do 4 "Write 45 in expanded form" repeated You Do 7 (Explain why 45 = 40 + 5) -> "Write 52 in expanded form" (50 + 2); note + tools updated
- [layout-pages] check_layout 4 FAIL on page 1 (warm-up 1 and 2 calc grids only 22 mm, 37% not grid) because check C "4 tens = ___" took a row of its own -> check C is now "Count the tens." with a picture of 4 rods (3 checks in one row); 0 FAIL
- [layout-fill] Extra You Do 3 "60 + 7 = ___" got a calc grid (36% not grid, FAIL) -> calc=False (an answer box; the task is to write the number)
- [tools] You Do 6, You Do 8 and both exits had no tools -> bundles + part-whole / pvchart with each number
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded (bundles tens/ones, part-whole with the tens value and ones, pvchart T/O, ten frames, number lines, coins 10 10 10 5)
- answers recomputed: correct (5/3, 53, 40; 5 tens 3 ones / 50 + 3, 70 + 6; 8 1 / 80 + 1 = 81, 40 + 4, False 84; 30 + 6, 20 + 9, 67, 50 + 2, 40 + 7, 50 + 8 and 8 + 50, 4 5 40, b); 60 + 8, False 67). Practice level: 8 + 5, 14 − 6, 6 tens 2 ones, 35 dh (K). No CCSS gaps listed. slashcheck TOTAL 0. Audit 0, check_layout 0 FAIL (5 + 2 Extra).

## G1_Write_numbers_to_100_in_words
- [tools] check A and B, We Do 4 (Tiny "twenty-ten"), You Do 6 and 7 and both exits had no tools -> ten frame 9, bundles 17, 100 square 29/30, bundles + pvchart 42 / 53 / 91, rods for forty and twenty
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (bundles tens/ones, part-whole with the tens value, 100 square with the number shaded, pvchart T/O, ten frames, number line −5 −2)
- answers recomputed: correct (nine, seventeen, 3/5; seventy-six, eighty-three, 58; 45 forty-five, thirty-nine, 48, False thirty; seventy, twenty-one, 64, 36, eighty-seven, b) 42, forty and twenty, False fifty-seven; 53 fifty-three, 91); cube pictures checked (48, 36, 53 in rows of 10). Practice level: 9 + 4, 15 − 7, 4 tens 7 ones, count in 10s (K). No CCSS gaps listed. slashcheck TOTAL 0. Audit 0, check_layout 0 FAIL (5 + 1 Extra).

## All 14 lessons above (lead note)
- [support] each def now also sets L["warm4"][i]["guide"] = L["warm4_guides"][i] (render_site shows the warm-up note from warm4); checked in lessons.LESSONS (all 14 equal) and re-rendered all 14: audit 0 missing, check_layout 0 FAIL.

## Needs shared fix
- defs/_yb65.py hthermo(): a horizontal thermometer is very wide and short, so in a half-width cell it prints small (G1_Temperature: 11 to 13 "space" WARNs; labels crowd if w is reduced). Proposed: an upright (vertical) option, or let the renderer give thermometer cells a full row.
- defs/_yb26.py coins_row(..., r=26): coin labels "10 dh" touch or cross the coin rim at warm-up size (G1_Use_arrays and G1_The_5_times_table warm box 2). Proposed: scale the label font to r (e.g. fs = r * 0.55) or a minimum r of 30.
- render_sheet2.py: when You Do / Extra Practice are full, items go to "slides only" (G1_Subtract_two_2digit_not_across_10 We Do 4 + You Do 6, G1_The_5_times_table We Do 4, G1_Two_step_problems We Do 4 + You Do 6, G1_Use_arrays We Do 4). Not an error, but these items never print.
- render_sheet2.py: long sums wrap mid-expression in half cells ("3 + 3 + 3 + 3 / + 3 =" in G1_Use_arrays I Do 2; "QR 15 + / QR 12 =" style). Proposed: wrap only before "=".

COUNTS reviewed=14 found=55 fixed=47 by type: repeat=9, practice-level=6, tools=10, support=14, wording-sped-ell=4, math=1, layout-overflow=2, layout-pages=1, layout-fill=5 (1 fixed), other=4 (0 fixed: slides-only items), fraction-slash=0, money=0, ccss-test-type=0


# qw2 follow-up (27 Nov): remaining 10 new-design G1 lessons (parts 06-10)
Scope recheck after merging drafts-w09: 128 G1 lessons, all new design; 31 in r7_fail_ids.txt skipped; 87 logged above;
10 not yet logged -> qw2/part06..part10 (2 each). All 10: audit "missing something: 0", check_layout 0 FAIL, slashcheck 0,
support cards on every problem, 4 warm4_guides (also on warm4[i]["guide"]), tools preloaded.
reviewed=10 found=51 fixed=48 (not fixed: 3 WARN-only layout/renderer items).
Needs shared fix (new): slides lose the fraction line on the stacked "1 over box" frame (_yb18.unit_slots, G1_Unit_fractions);
render_sheet_weasy exit_plan silently moves exit 2 to Extra Practice (add a check_layout WARN); shapes2d tool lacks a quarter
circle; qa_lesson.sh uses /usr/local/bin/python3 which lacks weasyprint in fresh containers (put /usr/bin first or pip install).
