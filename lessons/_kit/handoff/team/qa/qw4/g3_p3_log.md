# qw4 G3 p3 log (Make_a_whole_with_tenths, Partition_a_mixed_number, Round_to_nearest_10_100_or_1000)

## G3_Make_a_whole_with_tenths
- [layout-overflow] warm4 box 4: array frame "___ × ___ = 18" wrapped and crossed the cell edge by 1.2 mm -> box is now "3 rows of 6. How many dots? 3 × 6 = ___" (18), guide updated
- [fraction-slash] exit 1 and You Do 5 (Extra 3): "___/10" answer boxes shown with a slash -> stacked box-over-10 (FB10 in the def, with a hidden "/" so the slides stack it too)
- [repeat] exit 1 was the same picture and bond as We Do 4 (2 tenths shaded, 0.2 + 0.8) -> exit 1 now 1 tenth shaded: 0.1 + ___ = 1, 1/10 + 9/10 = 1; guide Exit list and note updated
- [repeat] guide show call (4 tenths shaded) repeated You Do 2 -> part-whole: whole 1, parts 0.5 and 0.2 (0.3, 3/10)
- [teacher-notes] exit 1 watch ("Writing 0.8/10") unclear -> rewritten for the new item; ELL frame added
- [support-card] all 19 problems (check 3, I Do 2, We Do 4, You Do 8, exit 2): added support cards
- [support-card] warm4: added L["warm4_guides"] (4 guides with intro, steps, point, watch, ell, tier2, tools, support) and attached them to the boxes
- [tools-preload] all problem tools already pre-loaded; added a fraction bar (1 of 10 shaded) to exit 1; warm-up tools pre-loaded (number line jumps 28 to 62, column 62 − 28, hexagon, QR 5 + 1 + 1, 3 × 6 array)
- [practice-level] warm4 checked: 62 − 28, sides, QR 7, 3 × 6: all at G3 fluency level -> no change
- [layout-overflow] exit slide (slide 15): the exit work line ("0.1 + ___ = 1 ...") sits below the single exit cell and overlaps the "Then tick" line; same before the change -> not fixed: renderer (see Needs shared fix)
- clean otherwise: answers recomputed, We Do 3 / We Do 4 slide-only (Extra Practice PDF full) as the renderer reports

## G3_Partition_a_mixed_number
- [other] warm4: box 1 (6 × 8) and box 4 (36 ÷ 4) were one strand (multiply and divide), and box 3 (count on in fifths) was the lesson's own domain (fractions, like the check) -> box 3 now 456 + 238 = 694 (add and subtract), box 4 now a clock, 7:45 (time); warm tier 2 note updated
- [fraction-slash] Learn vocab (guide key words): "the 2 in 2 3/4", "the 3/4 in 2 3/4" -> "how many wholes", "the part less than 1 whole"
- [teacher-notes] You Do 1, 3, 4, 7, 8 (and 6) steps were one string "1. ... 2. ..." that the guide split in the wrong places ("Count the full bars: / 2. Name ...") -> real step lists; You Do 2 and 5 got problem-specific steps
- [tools-preload] exit 1 and 2 had no tools -> part-whole (4 2/3; 2 4/5 with 1) and fraction bars; You Do 5, 7, 8 got a second pre-loaded tool
- [support-card] all 20 problems (check 3, I Do 3, We Do 4, You Do 8, exit 2): added support cards (passed through finish(), so fractions read in words)
- [support-card] warm4: added L["warm4_guides"] (4 guides with tools: multiplication chart col 6 row 8, QR 1.85 coins, column 456 + 238, clock 7:45) and attached them
- [practice-level] warm4: 6 × 8, QR 1.85, 456 + 238, 7:45: G3 fluency level -> ok
- clean otherwise: all answers recomputed (2 3/5, 3 + 1/4, 4 + 2/5 and 3 + 1 2/5, 1 5/6, 5 + 6/7, 5/8 and 1/3, 2 2/5, 3 1/6, 1/2 and 1, 7 and 2/9, 2 7/9, 1 3/4 and 3 1/3, circle-all, Both, exit 4 + 2/3 and 1 4/5); pictures match

## G3_Round_to_nearest_10_100_or_1000
- [tools-preload] You Do 4 (2,004) had only a place value chart, You Do 5 had no line for 1,705, exit 2 had no line for 2,006 -> added pre-loaded number lines (2,000 to 2,010; 1,000 to 2,000; 2,000 to 3,000)
- [layout-overflow] We Do 4 / You Do 4 slides: "nearest 1,000:" broke between "nearest" and "1,000" -> non-breaking spaces in R3()
- [support-card] all 20 problems (check 3, I Do 3, We Do 4, You Do 8, exit 2): added support cards (number line from/to/marks and place value chart digits of each problem); no "round up / round down" wording
- [support-card] warm4: added L["warm4_guides"] (4 guides: multiplication chart col 8 row 6 + 6 × 8 array, clock 7:15, 2D shapes pentagon + octagon, coins QR 1.80) and attached them
- [practice-level] warm4: 8 × 6, 7:15, 5 + 8 sides, QR 1.80: G3 fluency level -> ok
- [ccss-test-type] gaps_by_lesson.md lists this id only as the "now only in" place for the unbuilt "Round within 1,000,000" lesson (6-digit table, 4.NBT.A.3); no type is listed for this lesson itself -> no change
- clean otherwise: all answers recomputed (2,480 / 2,500 / 2,000; 9,500 / 9,520 / 10,000; 3,850 · 3,900 · 4,000; 3,450; 7,300; 7,000; 2,000 x3; 9,000 · 2,000 · 8,000; 4,500 · 4,950 · 5,050 · 5,499; Eva No, 4,500; 2,550 to 2,649; exit 7,130 and 5,000 · 2,000); number line marks match the numbers

## Needs shared fix
- lessons/_kit/render_html.py, exit_body() / the .ecell exit slide: when the sheet shows one exit problem with a tall picture (G3_Make_a_whole_with_tenths exit 1: whole square + "0.1 + ___ = 1, ___/10 + ___/10 = 1"), the work line is drawn below the cell and overlaps the "Then tick: I can do this / I need more practice" line. Proposed: let .ecell grow (or cap .evis svg height, e.g. max-height 55% of the cell) so the frame stays inside the cell above the tick line.
- lessons/_kit/render_html.py, plain(): a stacked fraction written as sfrac markup in a def (box over 10, frac_html) loses its bar on the slides ("3 10", "___ 10"), because plain() strips the spans. Worked around in G3_Make_a_whole_with_tenths with a display:none "/" between numerator and denominator spans so plain() reads "___/10" and stacks it. Proposed: in plain(), turn <span class="sfrac">..fn..fd..</span> into "n/d" before stripping tags, so any stacked fraction in work HTML stays stacked on slides.

COUNTS reviewed=3 found=19 fixed=18 by type: layout-overflow=3, fraction-slash=2, repeat=2, teacher-notes=2, other=1, tools-preload=3, support-card=6, practice-level=0, math=0, money=0, ccss-test-type=0
