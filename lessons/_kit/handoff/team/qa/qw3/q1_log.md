# qw3 q1 log (G2 content QA + 26 Nov additions, 27 Nov)

## G2_Add_1s_across_a_10
- [picture-mismatch] You Do 1 (47 + 6): the number line labeled 50 and 53, so it gave the answer away -> 50 and 53 are write-in boxes now (a="50; 53. 47 + 6 = 53.")
- [practice-level] warm-up box 2: 243 + 5 -> 43 + 5 (G1 level, within 100)
- [tools] You Do 1, 3, 4, 5, 8, We Do 3: number lines had no jumps -> jumps pre-loaded with the problem's split; You Do 6 adds the 8 + 6 ten frame; You Do 7 adds a 57 to 68 number line; exits had no tools -> number lines 348 to 355, 250 to 262
- [support] support cards on 18 problems + 4 warm4_guides (intro, steps, point, ell, tier2, watch, tools, support); tools preloaded
- result: audit 0 missing, check_layout 0 FAIL (5 + 2 pages); import OK

## G2_Add_fractions
- [repeat] 3 eighths + 4 eighths was in We Do 3, You Do 5 and Exit 1 -> You Do 5 is now 1 quarter + 2 quarters (choices 3 eighths, 3 quarters, 1 quarter, 5 quarters; note and tools updated); Exit 1 is now 5 eighths + 2 eighths (guide exit line updated)
- [support] support cards on 19 problems (check notes are old strings: card appended) + 4 warm4_guides; tools preloaded (fraction bar + number line hops per problem, column 45 + 38, coins, clock 8:45, pvchart 632)
- [practice-level] warm-up checked: 45 + 38 (2-digit + 2-digit, G1 level), money 76 dh: no change
- result: audit 0 missing, check_layout 0 FAIL (5 + 2 pages; We Do 4 slides only, as before); import OK

## G2_Compare_capacity_and_volume
- [practice-level] warm-up box 2: 256 + 132 (3-digit, column) -> 56 + 32 (2-digit + 2-digit, G1 level); strand label and guide rotate line updated
- [repeat] Exit 2 "half a liter or 600 mL" repeated You Do 7 -> Exit 2 is "half a liter or 400 mL" (answer half a liter, 500 mL; note, tools and guide exit line updated)
- [layout-overflow] compare sentences broke amounts across lines ("200 / mL", "400 / mL") -> amounts kept together with no-break spaces; I Do 2 and You Do 2 made wide so they fit (check_layout 0 FAIL)
- [layout-fill] jug pictures were small -> jugs drawn bigger (single jugs h 280, pairs h 250, check C h 220); check C jug is still small in its short cell -> not fixed: check cell height (renderer)
- [tools] exits had no tools -> compare 5,000 / 200 and jug 500 + compare 500 / 400
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (jug value / max / step per problem, compare pairs in mL, convert l-ml, array 3 x 5, column 56 + 32, grid 7 x 5, ruler 12 in)
- result: audit 0 missing, check_layout 0 FAIL (5 + 2 pages); import OK

## G2_Divide_2digit_by_1digit_flexible_partitioning
- [math] You Do 4 (circle all ways to partition 64 for ÷ 4): "60 and 4" also works (60 = 15 × 4) but was marked wrong -> option replaced by "54 and 10"; note updated (answer b and c)
- [repeat] 42 ÷ 3 was I Do 1 and Exit 1 -> Exit 1 is 81 ÷ 3 (60 and 21: 27)
- [repeat] 48 ÷ 3 with 30 and 18 was We Do 1, You Do 8 (Jack) and Exit 2 -> Jack is 75 ÷ 3 (70 and 5 -> 60 and 15: 25); Exit 2 is "Why partition 87 into 60 and 27"; guide exits / show call updated
- [repeat] 54 ÷ 3 was We Do 3 and We Do 4 (Tiny) -> Tiny is 78 ÷ 3 = 25 with 70 and 8 (False: 26); We Do watch line updated
- [practice-level] warm-up: 8 × 3 -> 5 × 4; 84 ÷ 4 (today's skill family) -> half of 18; 24 × 3 -> 34 + 25; 452 − ___ = 400 -> 86 − ___ = 60; strands, rotate line and warm tier 2 updated
- [tools] You Do 8 and exits had no tools -> part-whole 75 / 81 and 3 multiplication chart
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded (pvchart, part-whole and share bar model with each problem's numbers, multchart column)
- result: audit 0 missing, check_layout 0 FAIL (5 + 2 pages); import OK

## G2_Draw_bar_charts
- [picture-mismatch] bars named for colors were drawn in other colors (the "Red" bar blue, "Red" yellow in You Do 8, "Blue" orange in check C) -> a def wrapper colors color-name categories to match (Red red, Blue blue, Green green, Yellow yellow)
- [layout-fill] I Do 2 table and graph were tiny in a half cell -> I Do 2 wide
- [other] check order printed B, A, C (full-width check placed first) -> checks reordered so A (count in 2s) is the full-width one; guide check list updated
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded (barchart with each graph's cats / vals / step / max, empty barchart to draw, compare bar model for how many more, tally 9, pictogram, coins 25 + 5, column 52 − 18)
- [practice-level] warm-up checked (9 + 6, 25 dh + 5 dh, 52 − 18): G1 level, no change
- result: audit 0 missing, check_layout 0 FAIL (5 + 2 pages); import OK

## G2_Find_1_10_or_100_more_or_less
- [repeat] "1 more than 239" was I Do 3 and You Do 8 (Tiny) -> Tiny now says 1 more than 459 is 4510 (False, 460); note updated
- [layout-fill] page 2 holds only the Learn box (I Do needs a full page; the Learn picture does not print on the sheet) -> not fixed: renderer page break (WARN only)
- [support] support cards on 21 problems (notes are plain _gd strings: card appended) + 4 warm4_guides; tools preloaded (pvchart with each start number shown, number line jump of 1 / 10 / 100 with the problem's numbers, ten frames 8 and 6, clock 9:00, coins, bundles 83)
- [practice-level] warm-up checked (6 + 8, 83 − 50, 60 dh): G1 level, no change
- result: audit 0 missing, check_layout 0 FAIL (5 + 2 pages); import OK

## G2_Inverse_operations
- [tools] You Do 2 (26 + 10 = 36, write 36 − 10) loaded jumps for an old 2-part item (28 + 20) -> jumps 26 to 36 and back; exits had no tools -> bar models 45 = 32 + 13 and 50 = 22 + 28
- [layout-pages] You Do 4 (3-number fact family) and You Do 7 (Kim's book) are on the slides only: render_sheet2 reports "Extra Practice PDF full" although extra.pdf has 1 page -> not fixed: renderer (see Needs shared fix)
- [support] support cards on 16 problems + 4 warm4_guides; tools preloaded (bar model and part-whole with each problem's whole and parts, number line jumps, ten frames 10 + 4, hundred square to 64, pvchart 407, coins)
- [practice-level] warm-up checked (14 − 6, 100 − ___ = 64, 407, 60 dh): within 100, no change
- result: audit 0 missing, check_layout 0 FAIL (5 + 1 pages); import OK

## G2_Multiples_of_10
- [money] You Do 8 "Omar saves QR 10 each week ... QR 120" (G2 uses dirhams) -> "10 dh each week ... 120 dirhams"; note updated
- [practice-level] warm-up box 2: 3 × 4 -> 2 × 6 (2 times table); warm tier 2 hint updated
- [other] check order printed C, A, B (full-width check placed first) -> "7 tens" check moved to A; guide check list reordered
- [layout-fill] ten-frame pictures are small at shrink level 2 (I Do 2, You Do 4, Exit 1) -> not fixed: making them bigger breaks the 5-page cap
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded (bundles n tens, 10 column, number lines in 10s with each range, hundred square multiples, coins 6 x 10 dh / 12 x 10 dh, clock 7:30, octagon vertices)
- result: audit 0 missing, check_layout 0 FAIL (5 + 2 pages); import OK

## G2_Multiply_by_8
- [practice-level] warm-up box 2: count in 4s (4, 8, 12, ___, ___) -> count in 10s (30, 40, 50, ___, ___); warm tier 2 hint updated
- [tools] check A (double 4) loaded 1 group of 8 -> 2 groups of 4; exits had no tools -> equal groups 7 x 8, array 9 x 8
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded (equal groups g x 8, array g rows of 8, bar model, 8 column, column 47 + 35)
- result: audit 0 missing, check_layout 0 FAIL (5 + 1 pages); import OK

## G2_Partition_the_whole
- [repeat] Exit 1 "3 sevenths + ___ = 1" repeated I Do 3 (Mo and Dora, 3 sevenths) -> Exit 1 is 5 ninths + ___ = 1 (4 ninths); note and guide exit line updated
- [support] support cards on 21 problems (notes are plain _gd strings: card appended) + 4 warm4_guides; tools preloaded (fraction bar with each denominator and shaded parts, part-whole with 1 as the whole, bar model 28 = 12 + 9 + ?, coins, pvchart 604, fraction lines 3 and 5)
- [practice-level] warm-up checked (5 × 4, 80 dh, 604, compare unit fractions): no change
- result: audit 0 missing, check_layout 0 FAIL (5 + 1 pages); import OK

## G2_Represent_numbers_to_100
- [unanswerable] You Do 7 asked "How many groups of 100?" with no place to answer -> second line is "___ tens = ___ group of 100" (a = 10 tens = 1 group of 100); note steps updated
- [other] check order printed C, A, B (full-width check placed first) -> "count in 10s" check moved to A; guide check list reordered
- [repeat] warm-up box 2 (count in 10s: 10, 20, 30) was the same task as the count-in-10s check -> warm-up box 2 is count in 2s (2, 4, 6, ___); rotate line and tier 2 hint updated
- [tools] "rod" tool entries (key with no setup fields in TOOLS_SPEC) -> bundles with the problem's tens and ones
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded (bundles tens / ones, T O pvchart with the number, number lines in 2s / 5s, ten frames, hundred square)
- result: audit 0 missing, check_layout 0 FAIL (5 + 2 pages); import OK

## G2_Subtract_10s_across_a_100
- [repeat] You Do 7 "Explain why 430 − 80 crosses a hundred" repeated I Do 2 (430 − 80) -> "Explain why 520 − 70 crosses a hundred" (520 has only 2 tens); note and tools updated
- [practice-level] warm-up box 2: 380 + 50 -> 38 + 50; box 4: count back in 10s 460, 450, 440 (3-digit, next to today's check) -> 90, 80, 70, ___ (60)
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded (two-jump number lines with each problem's hundred, pvchart, part-whole split of the tens, number tracks, ten frames, coins, bundles 38)
- result: audit 0 missing, check_layout 0 FAIL (5 + 2 pages); import OK

## G2_Tell_the_time_to_the_minute
- [practice-level] warm-up box 4: 520 − 140 (3-digit column) -> 52 − 14 (2-digit, G1 level); strand and rotate line updated
- [tools] "bar" tool key (not in the fixed list) on We Do 3 and You Do 7 -> barmodel part-whole 60 with 41 / ? and 35 / 25; lesson tools list "bar" -> "barmodel"; exits had no tools -> clocks 6:18 and 12:54
- [layout-fill] clocks in half-width cells print small (r 120 shrinks under the big "___ minutes past ___" frame; the small minute marks are hard to read) -> not fixed: a one-line smaller frame (frame hto) had no effect; needs the cell fill to grow the clock (renderer)
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded (clock at each problem's time, number line 0 to 60 marking the minutes, bar model 60 = minutes past + ?, array 7 x 5, column 52 − 14)
- result: audit 0 missing, check_layout 0 FAIL (5 + 2 pages); import OK

## G2_Two_way_tables
- [picture-mismatch] We Do 1 (how many boys chose Football?) showed the Total column (20, 14), which gives away We Do 2 "Find the totals" -> We Do 1 table has no Total column; watch line updated
- [repeat] Exit 2 "row total 10, one part 5" repeated I Do 3 (total 10, part 5) -> total 12, part 7 (12 − 7 = 5); note, tools and guide exit line updated
- [other] warm-up box 2 was a picture graph "how many more" (data, today's strand) -> "A hexagon has ___ sides." (shape); rotate line and tier 2 hint updated
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded (datatable with each table and the row / column highlighted, hidden totals, part-whole whole − part, compare bar models, coins 10 x 10 dh, bundles 65, hexagon)
- result: audit 0 missing, check_layout 0 FAIL (5 + 2 pages; You Do 6 slides only, as before); import OK

## G2_Use_arrays
- [layout-fill] You Do 6 (circle the cards that match the array): array and cards printed tiny -> wide cell, bigger array beside 2 rows of bigger cards
- [support] support cards on 21 problems (check notes are plain _gd strings: card appended) + 4 warm4_guides; tools preloaded (array r x c with total, multchart column and hit, counters 14 / 12 / 18 in rows, equal groups 4 x 2, pvchart 253, coins, clock 11:00)
- [practice-level] warm-up checked (14 − 6, 253, 28 dh, 11 o’clock): no change
- result: audit 0 missing, check_layout 0 FAIL (5 + 2 pages); import OK

## Needs shared fix
- render_sheet2.py (Extra Practice packing): "slides only (Extra Practice PDF full)" is reported while extra.pdf has only 1 page (G2_Inverse_operations: You Do 4 and You Do 7 dropped to slides only). Proposed: allow a second Extra Practice page before dropping problems (cap is 2 pages).
- render_sheet2.py (cell fill): a picture above a big sentence frame in a half-width cell stays small; clocks in G2_Tell_the_time_to_the_minute (r 120) print about 30 mm wide, so the minute marks are hard to read; check C jug in G2_Compare_capacity_and_volume likewise. Proposed: grow the picture (data-hs) to the free height of the cell before the frame, or let "time to the minute" clocks take a full row.
- render_sheet2.py (page 1 order): when one check needs a full row it is printed first, so the letters read C, A, B or B, A, C (seen in G2_Draw_bar_charts, G2_Multiples_of_10, G2_Represent_numbers_to_100; fixed in those defs by reordering). Proposed: re-letter checks in print order, or keep the def order and place the full-row check last.
- render_sheet2.py: page 2 of G2_Find_1_10_or_100_more_or_less holds only the Learn box (the Learn picture does not print on the sheet, then I Do starts a new page).
- player tools: partwhole / barmodel parts given as fraction strings ("5/8", "2/7") in G2 fraction lessons may print with a slash inside the tool; the tool should draw a/b strings stacked.

COUNTS reviewed=15 found=42 fixed=38 by type: math=1, picture-mismatch=3, count-mismatch=0, unanswerable=1, wording-sped-ell=0, teacher-notes=0, omission=0, fraction-slash=0, money=1, layout-overflow=1, layout-fill=6 (3 not fixed), layout-pages=1 (not fixed), work-area=0, ccss-test-type=0, spelling-style=0, repeat=10, other=4, practice-level=7 (lessons changed; 6 checked with no change), tools=7, support=15 (15 lessons: support cards on every problem + 4 warm4_guides each)
