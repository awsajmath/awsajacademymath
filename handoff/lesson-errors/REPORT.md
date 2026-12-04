# Lesson errors: fixes and report (branch `lesson-errors`)

Source list: `handoff/alt-account-2/CONTINUE.md` on `guide3`, "Notes found on the way". Every fix is in the lesson's
generator (`lessons/_kit/defs/*.py`), then the lesson was re-rendered (`cd lessons/_kit && python3 render_site.py <Id>`,
then `python3 render_group.py <Id>`). One commit per fix. Before and after screenshots are in `handoff/lesson-errors/shots/`.
`lessons/index.json` was not committed.

## Fixed

| # | Lesson | Slide | What changed | Commit | Screenshots |
|---|---|---|---|---|---|
| 1 | g4-decimals-up-to-2-decimal-places | 12 (We Do 4) | Key `b) 5.3` -> `c) 0.53`. The guide's point, watch-for and place value tool now follow 0.53 too. | b97e2993 | 01-g4-decimals-s12-before/after.png |
| 2 | g4-measure-angles-up-to-180 | 13 (We Do 4) and its Extra copy | The line read to students said "(test question)". The def already said "(assessment question)" but the page was never re-rendered. Students do not need the bracket, so it is gone. | de9a6792 | 02-g4-angles-s13-before/after.png |
| 3 | g2-fractions-and-scales | 14 (You Do answers, problem 3) | Answer `False. Both have 1/2 liter. Choose liter.` -> `False. Both have 1/2 liter.` (also its no-pencil card). | fff6f0da | 03-g2-fractions-scales-s14-before/after.png |
| 4 | g2-number-line-to-100 | 22 (Extra Practice 5) | 27 is "a little past halfway" between 20 and 30, not "before" (also its no-pencil card). | 76142a0c | 04-g2-number-line-s22-before/after.png |
| 5 | g2-read-time-on-a-digital-clock | 3 (Warm-up answers, box 2) | The slide asks "What time does the clock show?"; the answer is now `20 minutes past 4`, not just `20`. | 3b2f4591 | 05-g2-digital-clock-s3-before/after.png |
| 6 | g1-find-three-quarters | 12 (We Do 4) and its Extra copy | The choices are lettered A to D; the answer is now `B. 6` (was `b) 6`). The guide step "Circle b." is "Circle B." and the no-pencil card matches. | 4175f1b6 | 06-g1-three-quarters-s12-before/after.png |

After guide3 reached main, its file for fix 6 still said `b) 6`; `lessons/guide3/g1-find-three-quarters.json` slide 12 now
says `B. 6` (its own commit). Its ASK on that slide is "What is a quarter of 8?" (answer 2) while LOOK FOR is the final
answer 6; left for the guide3 owner. The guide3 file for fix 1 already had `c) 0.53`. `check_guide3.py`: 935 lessons,
0 failures.

Checks on the tree after merging origin/main (twice, the second time with guide3): menus_test 106 passed, 0 failed;
lessonlist_test 2879 passed, 0 failed; `unembed_fonts.py --only` on the 6 re-rendered folders: 0 pages to change.

Side effects of re-rendering: each page picks up every renderer change made on main since it was last rendered (for
example the boxed multiple-choice cards and the You Do answers layout). That is expected; nothing else in the defs changed.

## Checked, no change needed

**g3-patterns-on-the-multiplication-table, slides 12 and 19.** The charts are cut short on purpose. Slide 12 shows rows 1
to 4 only, so 2 × 6 (row 6) is not on it; its 12s are 6 × 2, 4 × 3 and 3 × 4, and the key says 3. Slide 19 shows rows 3 to
6 only, so 3 × 8 (row 8) is not on it; its 24s are 8 × 3, 6 × 4 and 4 × 6, and the key says 3. Both keys are right for
the chart shown. Small optional wording point: slide 19's guide says "24 shows up in pairs", but the partner of 8 × 3 is
not on that chart. Screenshots: 07-g3-mult-table-s12-checked.png, 07-g3-mult-table-s19-checked.png.

## Not fixed: CPV lessons (owned by cpv-lesson-fixes)

These were on the fix list, but each lesson was part of the CPV rollout on main (`CPV rollout G1 (17 of 17)` and the PK4
rollout commits), and the brief says not to touch CPV lessons. The exact fixes are below so the CPV session (or this branch,
if the coordinator says so) can apply them.

**g1-recognise-tens-and-ones, Extra Practice 7 (slide 23).** `defs/g1_recognise_tens_and_ones.py` line 72:
"Tiny says the number is 14. What is the number?", picture 8 rods and 6 cubes, answer 86. The math is right: Tiny counted
pieces (8 + 6 = 14), and the guide says so. The slide never asks whether Tiny is right, so it reads like a mistake.
Suggested prompt: "Tiny says the number is 14. Is Tiny right? What is the number?" with work `yes_no()` + the frame, and
answer "No. 86 (8 tens and 6 ones)". Screenshot: 08-g1-tens-ones-extra7-report.png.

**PK4 "dice" wording (should be dot cards).** The pictures are dot cards; the best tool on pk-find-1-2-and-3 is already
called "Dot cards", but the text says "dice". Lines to change ("dice" -> "dot card", "a dice of 6" -> "a dot card with 6"):
- `defs/pk_find_1_2_and_3.py`: answers on lines 46, 52, 56; guide 84, 86, 101, 106, 139, 169; no-pencil cards 310, 313, 314.
  Screenshot: 09-pk-find-1-2-3-s10-report.png ("Answer: the 3 pears, the dice (3) ...").
- `defs/pk_find_6_7_and_8.py`: prompt and notes 37, 39 ("Is the dice 6 too?"); answers 49, 66; guide 87, 97, 98, 129;
  no-pencil cards 324, 329, 336; tool lists 226, 234, 246, 257 use the `dice` tool (shown as "Dice" in Best tools; the
  `dotcards` tool would match). Screenshot: 09-pk-find-6-7-8-s8-report.png.
- `defs/pk_play_with_and_build_doubles.py`: notes 74 and guide 121, 124, 184 to 188. Here "roll a 1 to 5 dice" is a real
  game with a real die, so only the picture wording (184 to 188: "Look at the dice", "The dice shows 1") needs "dot card";
  the game can keep "dice" or say "number cube".

## Not fixed: other things seen on the way

- "(assessment question)" is still in the line read to students in 5 defs: g4_area_of_rectangles, g4_draw_lines_and_angles_accurately,
  g4_perimeter_of_rectangles, g5_area_and_perimeter, g5_the_first_quadrant. Two pages still show the older "(test question)"
  because they were not re-rendered after the wording pass: g4-area-of-rectangles, g5-area-and-perimeter. Same fix as #2.
- The same "answer is just 20" warm-up box is in g2_tell_the_time_to_the_minute.py line 25 and g1_tell_time_to_the_hour.py line 34.
- Warm-up boxes with a clock picture draw the clock very small on the slide (g2-read-time-on-a-digital-clock box 2: about
  40 px). That is the warm-up layout in the renderer, not the def.
- You Do answers slides (new layout): with a work row beside the question, the answer column is narrow and long answers wrap
  one word per line (g2-fractions-and-scales slide 14), and a fraction inside the work row prints flat as "1 2".
- g2-number-line-to-100 no-pencil card for Extra Practice 4 (def line 446): `correct_when` reads "15: 15 · about 45 ...".

## Slugs that say dollars or pounds (report only, no slugs renamed)

Every money lesson teaches riyals and dirhams. What still shows the old currency:

| Slug | Title shown | Where dollars or pounds still show |
|---|---|---|
| g3-calculate-with-money-us-dollars-cents | Calculate with money (US: dollars & cents) | Title on every slide bar and the page title (about 22 times) |
| g3-estimate-with-money-us-dollars-cents | Estimate with money (US: dollars & cents) | Title (about 20 times) |
| g3-solve-problems-with-money-us-dollars-cents | Solve problems with money (US: dollars & cents) | Title (about 23 times) |
| g3-pounds-tens-ones-and-pence-us-dollars-cents | Pounds, tens, ones and pence (US: dollars & cents) | Title (about 19 times) |
| g3-convert-between-pounds-and-pence | Convert between pounds and pence | Title (about 27 times) |
| g1-count-money-pounds-and-pence | Count money - riyals and dirhams | Lesson id and guide source line only |
| g1-make-a-pound | Make a riyal | Lesson id and guide source line only |
| g2-pounds-and-pence-us-dollars-cents | Riyals and dirhams | Lesson id and guide source line only |
| g1-count-money-notes-and-coins-us-dollars-cents, g1-count-money-pence-us-dollars-cents, g1-count-money-pounds-notes-and-coins-us-dollars-cents, g1-find-change-us-dollars-cents, g1-make-the-same-amount-us-dollars-cents, g1-two-step-problems-us-dollars-cents, g2-add-money-us-dollars-cents, g2-convert-pounds-and-pence-us-dollars-cents, g2-find-change-us-dollars-cents, g2-subtract-money-us-dollars-cents, k-recognise-notes-us-dollars-cents | riyal titles | Slug only |

The 5 G3 titles are the only place a student sees the old currency; they can be fixed in the defs' `title=` without
renaming any slug. (g4-customary-length-and-weight-...-pounds is weight in pounds, not money.)

## Report only: g1-measure-in-centimetres measures with cubes

This is on purpose. The def header (`defs/g1_measure_in_centimetres.py` lines 1 to 8) says: restored and adapted on 27 Nov
("as long as it does not add to our CCSS gaps"); the White Rose step measures with a cm ruler, which is Grade 2
(2.MD.A.1), so every problem measures with same-size cubes (Grade 1, 1.MD.A.2). The title is already "Measure length with
cubes"; only the slug says centimetres. The guide says "Rulers and centimeters are Grade 2: not in this lesson."
**One real problem:** the tool lists still offer a cm ruler on 20 problems, sometimes as the first tool (lines 512 to 555,
for example `{"k": "ruler", "unit": "cm", ...}` on line 513). Suggest taking the ruler out of those lists (keep
`unitmeasure` with cubes and `numrods`).

## Report only: g3-add-two-4-digit-numbers-* taught as 3-digit addition

Also on purpose for two of the three. `defs/g3_add_two_4digit_one_exchange.py` and `defs/g3_add_two_4digit_more_exchanges.py`
say: restored and adapted on 27 Nov; the White Rose step adds 4-digit numbers (Grade 4, 4.NBT.B.4), so every problem adds
3-digit numbers within 1,000 (3.NBT.A.2). Their titles are "Add two 3-digit numbers - one exchange" and "... - more than one
exchange"; only the slugs (`g3-add-two-4-digit-numbers-one-exchange`, `g3-add-two-4-digit-numbers-more-than-one-exchange`)
still say 4-digit. The third, g3-add-up-to-two-4-digit-numbers-no-exchange, still teaches 4-digit numbers (CCSS
"3.NBT.A.2, 4.NBT.B.4") and is marked enrichment ("Beyond the Grade 3 CCSS"). g3-subtract-two-4-digit-numbers-no-exchange is
the same (4-digit). Nothing to fix unless Tim wants the slugs or the no-exchange lessons changed.

## Report only: non-Qatar names, per lesson, with suggested Qatar names

Found by scanning every generator for these names: Kim, Sam, Ron, Jo, Teddy, Eva, Max, Ben, Jack, Dora, Rosie, Tom, Alex,
Tommy, Dexter, Annie, Kay, Huan, Whitney, Lee, Mia, Filip, Brett, Ann, Nijah, Dan, Esther, Fay, Ana, Pia, Ned, Joe, Lily,
Ella, Bea, Lin, Leo, Moe, Juan, Cal, Kipper, Amy, Ty, Dev, Scott, Ray, Mo, Dani, Al. Counts are matches in the def (slide,
answer, notes and guide). Suggestions keep the same first letter where possible, match he or she in the lesson, and avoid
a Qatar name the lesson already uses. "Tiny" is the class character and is left alone. "Mo" may be short for Mohammed;
the suggestion spells it out. "Kipper" (pk_represent_4_and_5) is a storybook character. "Ray" in g4_points_lines_segments_rays
is the geometry word and is not listed. Rows marked (CPV) belong to the cpv-lesson-fixes session.

| Generator (lesson) | Non-Qatar names (times) | Suggested Qatar names |
|---|---|---|
| `_pk_b7.py` | Al (1) | Al → Ali |
| `_yb59_tab.py` | Al (1) | Al → Ali |
| `g1_10_more_10_less.py` | Kim (9), Jo (9), Mo (6), Eva (1) | Kim → Khadija, Jo → Jawaher, Mo → Mohammed, Eva → Eman |
| `g1_add_across_a_10.py` | Max (7), Jack (4) | Max → Majed, Jack → Jassim |
| `g1_add_and_subtract_10s.py` | Alex (6), Kim (5), Max (5), Tom (5), Sam (1) | Alex → Hessa, Kim → Khadija, Max → Majed, Tom → Talal, Sam → Saad |
| `g1_add_equal_groups.py` | Kim (3), Max (3) | Kim → Khadija, Max → Majed |
| `g1_add_to_the_next_10.py` | Sam (7), Rosie (7), Max (3) | Sam → Saad, Rosie → Reem, Max → Majed |
| `g1_add_two_2digit_across_10.py` | Kim (7) | Kim → Khadija |
| `g1_bonds_to_10.py` | Kim (6) | Kim → Khadija |
| `g1_compare_amounts_of_money.py` | Ann (8), Ben (3) | Ann → Asma, Ben → Badr |
| `g1_compare_number_sentences.py` | Sam (13), Mo (8), Tommy (5) | Sam → Saad, Mo → Mohammed, Tommy → Turki |
| `g1_count_faces_on_3d_shapes.py` | Dan (3), Jo (1) | Dan → Fahad, Jo → Jawaher |
| `g1_count_in_fractions_up_to_a_whole.py` | Sam (3) | Sam → Saad |
| `g1_count_sides_on_2d_shapes.py` | Kim (8), Mo (2), Eva (1) | Kim → Khadija, Mo → Mohammed, Eva → Eman |
| `g1_count_vertices_on_2d_shapes.py` | Mo (4) | Mo → Mohammed |
| `g1_count_vertices_on_3d_shapes.py` | Ron (12), Dora (7) | Ron → Rashid, Dora → Dalal |
| `g1_describe_movement.py` | Sam (4), Ron (3) | Sam → Saad, Ron → Rashid |
| `g1_divide_by_10.py` | Sam (4), Ron (3), Jo (2) | Sam → Saad, Ron → Rashid, Jo → Jawaher |
| `g1_divide_by_2.py` | Jo (1), Mo (1) | Jo → Jawaher, Mo → Mohammed |
| `g1_doubling_and_halving.py` | Max (9), Kim (1) | Max → Majed, Kim → Khadija |
| `g1_draw_2d_shapes.py` | Sam (4) | Sam → Saad |
| `g1_draw_pictograms_1_1.py` | Sam (7) | Sam → Saad |
| `g1_draw_pictograms_2_5_and_10.py` | Kim (1) | Kim → Khadija |
| `g1_estimate_numbers_on_a_number_line.py` (CPV) | Sam (1) | Sam → Saad |
| `g1_find_change.py` | Tom (4), Sam (2), Jo (2), Eva (2), Ann (2) | Tom → Talal, Sam → Saad, Jo → Jawaher, Eva → Eman, Ann → Asma |
| `g1_find_the_whole.py` | Ron (2), Max (2), Kay (2) | Ron → Rashid, Max → Majed, Kay → Hessa |
| `g1_four_operations_with_lengths_and_heights.py` | Max (10), Ann (10), Dan (2), Ana (1) | Max → Majed, Ann → Asma, Dan → Fahad, Ana → Amna |
| `g1_four_operations_with_volume_and_capacity.py` | Sam (1), Ron (1), Max (1), Ann (1) | Sam → Saad, Ron → Rashid, Max → Majed, Ann → Asma |
| `g1_interpret_pictograms_2_5_and_10.py` | Ben (12), Tom (12), Sam (7) | Ben → Badr, Tom → Talal, Sam → Saad |
| `g1_introduction_to_parts_and_whole.py` | Sam (3) | Sam → Saad |
| `g1_lines_of_symmetry_on_shapes.py` | Ron (7), Jo (2), Dora (2), Mo (2) | Ron → Rashid, Jo → Jawaher, Dora → Dalal, Mo → Mohammed |
| `g1_make_a_pound.py` | Ben (2) | Ben → Badr |
| `g1_make_equal_groups.py` | Mo (3) | Mo → Mohammed |
| `g1_make_equal_groups_grouping.py` | Sam (9) | Sam → Saad |
| `g1_make_tally_charts.py` | Sam (6) | Sam → Saad |
| `g1_make_the_same_amount.py` | Mo (3) | Mo → Mohammed |
| `g1_measure_in_centimetres.py` | Kim (7) | Kim → Khadija |
| `g1_measure_in_grams.py` | Max (1) | Max → Majed |
| `g1_measure_in_litres.py` | Kim (2) | Kim → Khadija |
| `g1_measure_in_metres.py` | Ron (1), Jo (1) | Ron → Rashid, Jo → Jawaher |
| `g1_minutes_in_an_hour.py` | Ann (12) | Ann → Asma |
| `g1_missing_number_problems.py` | Kim (2) | Kim → Khadija |
| `g1_oclock_and_half_past.py` | Mo (5) | Mo → Mohammed |
| `g1_quarter_past_and_quarter_to.py` | Jo (9) | Jo → Jawaher |
| `g1_related_facts.py` | Mo (7) | Mo → Mohammed |
| `g1_shape_patterns_with_turns.py` | Kim (4), Mo (3) | Kim → Khadija, Mo → Mohammed |
| `g1_sort_2d_shapes.py` | Kay (8), Annie (1) | Kay → Hessa, Annie → Anoud |
| `g1_sort_3d_shapes.py` | Kay (3) | Kay → Hessa |
| `g1_subtract_1digit_from_2digit_across_10.py` | Mo (2) | Mo → Mohammed |
| `g1_subtract_across_10.py` | Jo (9), Eva (1) | Jo → Jawaher, Eva → Eman |
| `g1_subtract_from_a_10.py` | Dora (5), Ron (4), Rosie (4), Kim (2), Mo (2), Jo (1), Jack (1) | Dora → Dalal, Ron → Rashid, Rosie → Reem, Kim → Khadija, Mo → Mohammed, Jo → Jawaher, Jack → Jassim |
| `g1_subtract_two_2digit_across_10.py` | Mo (7), Kim (3), Ron (1), Tommy (1) | Mo → Mohammed, Kim → Khadija, Ron → Rashid, Tommy → Turki |
| `g1_subtract_two_2digit_not_across_10.py` | Tom (13), Tommy (13), Jo (8), Eva (1) | Tom → Talal, Tommy → Turki, Jo → Jawaher, Eva → Eman |
| `g1_tell_the_time_to_5_minutes.py` | Sam (4) | Sam → Saad |
| `g1_the_10_times_table.py` | Kim (4) | Kim → Khadija |
| `g1_the_5_times_table.py` | Jack (7) | Jack → Jassim |
| `g1_two_step_problems.py` | Ben (12), Sam (7), Tom (6), Jo (2) | Ben → Badr, Sam → Saad, Tom → Talal, Jo → Jawaher |
| `g1_use_arrays.py` | Sam (4) | Sam → Saad |
| `g1_use_lines_of_symmetry_to_complete_shapes.py` | Eva (2) | Eva → Eman |
| `g1_word_problems_within_20_bar_models.py` | Sam (17), Ben (14), Lin (11), Ana (8) | Sam → Saad, Ben → Badr, Lin → Lulwa, Ana → Amna |
| `g2_add_1s_across_a_10.py` | Whitney (5) | Whitney → Wafa |
| `g2_add_and_subtract_100s.py` | Tommy (11), Eva (6) | Tommy → Turki, Eva → Eman |
| `g2_add_and_subtract_10s.py` | Eva (3) | Eva → Eman |
| `g2_add_and_subtract_mass.py` | Rosie (6), Tommy (5) | Rosie → Reem, Tommy → Turki |
| `g2_add_money.py` | Eva (2) | Eva → Eman |
| `g2_add_subtract_number_line.py` | Sam (9), Ben (8) | Sam → Saad, Ben → Badr |
| `g2_add_up_to_four_two_digit_numbers.py` | Ray (9) | Ray → Rashid |
| `g2_apply_number_bonds_within_10.py` | Kim (6), Max (1) | Kim → Khadija, Max → Majed |
| `g2_calculate_perimeter.py` | Rosie (11), Eva (7) | Rosie → Reem, Eva → Eman |
| `g2_collect_and_represent_data.py` | Dev (2) | Dev → Majed |
| `g2_compare_and_order_non_unit_fractions.py` | Dexter (6) | Dexter → Hamad |
| `g2_compare_and_order_unit_fractions.py` | Mo (3) | Mo → Mohammed |
| `g2_compare_lengths.py` | Tommy (1) | Tommy → Turki |
| `g2_count_in_fractions_on_a_number_line.py` | Tom (5), Kim (4) | Tom → Talal, Kim → Khadija |
| `g2_divide_2digit_by_1digit_flexible_partitioning.py` | Jack (3) | Jack → Jassim |
| `g2_divide_2digit_by_1digit_with_remainders.py` | Eva (2) | Eva → Eman |
| `g2_divide_by_3.py` | Esther (1) | Esther → Shaikha |
| `g2_divide_by_4.py` | Mo (8) | Mo → Mohammed |
| `g2_doubling_and_halving.py` | Max (13), Jo (9), Sam (1) | Max → Majed, Jo → Jawaher, Sam → Saad |
| `g2_draw_pictograms.py` | Eva (1) | Eva → Eman |
| `g2_fractions_on_a_number_line.py` | Tom (12) | Tom → Talal |
| `g2_how_many_ways.py` | Mo (9), Sam (7), Kim (1), Ron (1), Eva (1), Dexter (1) | Mo → Mohammed, Sam → Saad, Kim → Khadija, Ron → Rashid, Eva → Eman, Dexter → Hamad |
| `g2_hundreds.py` | Mo (2) | Mo → Mohammed |
| `g2_hundreds_tens_and_ones.py` | Mo (5) | Mo → Mohammed |
| `g2_interpret_bar_charts.py` | Sam (14), Teddy (14) | Sam → Saad, Teddy → Tamim |
| `g2_interpret_pictograms.py` | Jo (5), Max (4) | Jo → Jawaher, Max → Majed |
| `g2_inverse_operations.py` | Teddy (11), Lee (5), Kim (3), Sam (2) | Teddy → Tamim, Lee → Maryam, Kim → Khadija, Sam → Saad |
| `g2_make_3d_shapes.py` | Annie (1) | Annie → Anoud |
| `g2_make_decisions.py` | Nijah (16), Filip (15), Ben (14), Mia (5), Mo (4), Ron (3), Tommy (3) | Nijah → Najla, Filip → Faisal, Ben → Badr, Mia → Maha, Mo → Mohammed, Ron → Rashid, Tommy → Turki |
| `g2_measure_estimate_inches_feet.py` | Kim (1) | Kim → Khadija |
| `g2_multiples_of_2.py` | Ron (5), Whitney (1) | Ron → Rashid, Whitney → Wafa |
| `g2_multiplication_equal_groups.py` | Filip (2) | Filip → Faisal |
| `g2_multiply_by_3.py` | Dora (10), Jack (1) | Dora → Dalal, Jack → Jassim |
| `g2_multiply_by_4.py` | Ron (6), Dora (4) | Ron → Rashid, Dora → Dalal |
| `g2_multiply_by_8.py` | Jack (8), Ron (5) | Jack → Jassim, Ron → Rashid |
| `g2_non_unit_fractions_of_a_set_of_objects.py` | Eva (1) | Eva → Eman |
| `g2_odd_and_even_numbers.py` | Sam (9) | Sam → Saad |
| `g2_one_step_bar_models.py` | Lee (23), Tom (19), Kay (14), Ana (12), Pia (12), Jo (11), Sam (10), Max (5) | Lee → Maryam, Tom → Talal, Kay → Hessa, Ana → Amna, Pia → Moza, Jo → Jawaher, Sam → Saad, Max → Majed |
| `g2_partition_the_whole.py` | Dora (7), Mo (7) | Dora → Dalal, Mo → Mohammed |
| `g2_pounds_and_pence.py` | Jo (14), Mo (12) | Jo → Jawaher, Mo → Mohammed |
| `g2_reasoning_with_fractions_of_an_amount.py` | Sam (7), Eva (4), Mo (4), Alex (2) | Sam → Saad, Eva → Eman, Mo → Mohammed, Alex → Hessa |
| `g2_recognise_and_describe_2d_shapes.py` | Dora (2), Ron (1) | Dora → Dalal, Ron → Rashid |
| `g2_related_calculations.py` | Dora (1) | Dora → Dalal |
| `g2_right_angles.py` | Sam (4) | Sam → Saad |
| `g2_scaling.py` | Ron (33), Esther (14), Annie (13), Alex (10), Lee (9), Teddy (7), Sam (6) | Ron → Rashid, Esther → Shaikha, Annie → Anoud, Alex → Hessa, Lee → Maryam, Teddy → Tamim, Sam → Saad |
| `g2_solve_problems_with_time.py` | Sam (3), Eva (3), Annie (2) | Sam → Saad, Eva → Eman, Annie → Anoud |
| `g2_subtract_10s_across_a_100.py` | Nijah (11) | Nijah → Najla |
| `g2_subtract_fractions.py` | Kim (8), Jack (7), Mo (6), Tom (5) | Kim → Khadija, Jack → Jassim, Mo → Mohammed, Tom → Talal |
| `g2_subtract_lengths.py` | Sam (3) | Sam → Saad |
| `g2_the_3_times_table.py` | Eva (10), Mo (7) | Eva → Eman, Mo → Mohammed |
| `g2_the_4_times_table.py` | Teddy (14) | Teddy → Tamim |
| `g2_the_8_times_table.py` | Kim (7) | Kim → Khadija |
| `g2_two_step_word_problems.py` | Kim (18), Sam (18), Ben (15), Tom (11), Mia (10), Amy (9), Lily (5), Jo (4) | Kim → Khadija, Sam → Saad, Ben → Badr, Tom → Talal, Mia → Maha, Amy → Amal, Lily → Ghalia, Jo → Jawaher |
| `g2_understand_the_numerators_of_non_unit_fractions.py` | Rosie (12), Whitney (2) | Rosie → Reem, Whitney → Wafa |
| `g2_unit_fractions_of_a_set.py` | Rosie (4), Eva (1), Dexter (1) | Rosie → Reem, Eva → Eman, Dexter → Hamad |
| `g2_units_of_time.py` | Jo (8) | Jo → Jawaher |
| `g2_use_am_and_pm.py` | Mo (3) | Mo → Mohammed |
| `g2_use_arrays.py` | Mo (6) | Mo → Mohammed |
| `g2_what_is_perimeter.py` | Max (10) | Max → Majed |
| `g3_add_fractions_and_mixed_numbers.py` | Whitney (14) | Whitney → Wafa |
| `g3_add_two_4digit_more_exchanges.py` | Alex (4), Teddy (2) | Alex → Hessa, Teddy → Tamim |
| `g3_add_two_4digit_one_exchange.py` | Mo (12) | Mo → Mohammed |
| `g3_checking_strategies.py` | Teddy (5), Mo (4) | Teddy → Tamim, Mo → Mohammed |
| `g3_compare_numbers_to_10000.py` | Sam (2) | Sam → Saad |
| `g3_compare_order_mixed_numbers.py` | Dora (4) | Dora → Dalal |
| `g3_compare_order_non_unit_fractions.py` | Dexter (6) | Dexter → Hamad |
| `g3_convert_from_the_24_hour_clock.py` | Dani (3) | Dani → Dana |
| `g3_convert_improper_fractions_to_mixed_numbers.py` | Kim (6) | Kim → Khadija |
| `g3_convert_mixed_to_improper.py` | Teddy (19), Alex (13) | Teddy → Tamim, Alex → Jawaher |
| `g3_convert_to_the_24_hour_clock.py` | Mo (2) | Mo → Mohammed |
| `g3_correspondence_problems.py` | Kim (5), Mo (5) | Kim → Khadija, Mo → Mohammed |
| `g3_count_beyond_1.py` | Ben (2), Sam (1) | Ben → Badr, Sam → Saad |
| `g3_count_squares.py` | Jack (4), Mo (2) | Jack → Jassim, Mo → Mohammed |
| `g3_divide_2digit_by_1digit_1.py` | Kim (3), Teddy (1) | Kim → Khadija, Teddy → Tamim |
| `g3_divide_2digit_by_1digit_2.py` | Annie (4) | Annie → Anoud |
| `g3_divide_a_1digit_number_by_10.py` | Dora (6), Alex (6) | Dora → Dalal, Alex → Hessa |
| `g3_divide_a_2digit_number_by_10.py` | Rosie (3), Dexter (2) | Rosie → Reem, Dexter → Hamad |
| `g3_divide_by_10.py` | Whitney (4) | Whitney → Wafa |
| `g3_efficient_multiplication.py` | Ron (7), Esther (6), Jack (1) | Ron → Rashid, Esther → Shaikha, Jack → Jassim |
| `g3_efficient_subtraction.py` | Eva (11) | Eva → Eman |
| `g3_estimate_answers.py` | Kim (7), Sam (6), Mo (5), Ron (4) | Kim → Khadija, Sam → Saad, Mo → Mohammed, Ron → Rashid |
| `g3_estimate_number_line_to_10000.py` | Teddy (8), Huan (6), Sam (5), Mo (1) | Teddy → Tamim, Huan → Hassan, Sam → Saad, Mo → Mohammed |
| `g3_find_missing_lengths_in_rectilinear_shapes.py` | Alex (1) | Alex → Hessa |
| `g3_find_more_or_less.py` | Rosie (8), Dora (6), Ron (1) | Rosie → Reem, Dora → Dalal, Ron → Rashid |
| `g3_flexible_partitioning_of_numbers_to_10000.py` | Dani (3) | Dani → Dana |
| `g3_fractions_on_a_number_line.py` | Eva (5), Mo (2) | Eva → Eman, Mo → Mohammed |
| `g3_halves_and_quarters_as_decimals.py` | Annie (1) | Annie → Anoud |
| `g3_hours_minutes_and_seconds.py` | Mo (4) | Mo → Mohammed |
| `g3_hundredths_as_decimals.py` | Sam (5), Rosie (5), Jack (3), Dora (3) | Sam → Saad, Rosie → Reem, Jack → Jassim, Dora → Dalal |
| `g3_hundredths_as_fractions.py` | Eva (5) | Eva → Eman |
| `g3_hundredths_on_a_place_value_chart.py` | Ron (5) | Ron → Rashid |
| `g3_informal_written_methods_multiplication.py` | Sam (2) | Sam → Saad |
| `g3_make_a_whole_with_hundredths.py` | Jo (6), Kim (1), Mo (1) | Jo → Jawaher, Kim → Khadija, Mo → Mohammed |
| `g3_make_a_whole_with_tenths.py` | Mo (4) | Mo → Mohammed |
| `g3_make_shapes.py` | Whitney (7), Tommy (6), Dora (1) | Whitney → Wafa, Tommy → Turki, Dora → Dalal |
| `g3_measure_in_kilometres_and_metres.py` | Al (3) | Al → Ali |
| `g3_multiples_of_3.py` | Eva (2) | Eva → Eman |
| `g3_multiply_3_digit_by_1_digit.py` | Moe (13), Ron (7), Teddy (7) | Moe → Mubarak, Ron → Rashid, Teddy → Tamim |
| `g3_multiply_a_2digit_number_by_a_1digit_number.py` | Rosie (4), Brett (1) | Rosie → Reem, Brett → Bilal |
| `g3_multiply_and_divide_by_9.py` | Max (5) | Max → Majed |
| `g3_multiply_by_10.py` | Ben (14), Eva (11) | Ben → Badr, Eva → Eman |
| `g3_multiply_by_100.py` | Eva (9), Ron (8), Kim (1) | Eva → Eman, Ron → Rashid, Kim → Khadija |
| `g3_multiply_by_1_and_0.py` | Eva (5) | Eva → Eman |
| `g3_number_line_to_10000.py` | Annie (9), Kim (8) | Annie → Anoud, Kim → Khadija |
| `g3_number_lines_with_mixed_numbers.py` | Dexter (3), Sam (1) | Dexter → Hamad, Sam → Saad |
| `g3_order_numbers_to_10000.py` | Jack (4) | Jack → Jassim |
| `g3_partition_a_mixed_number.py` | Jack (6), Sam (5) | Jack → Jassim, Sam → Saad |
| `g3_partition_shapes_into_equal_areas.py` | Ben (2) | Ben → Badr |
| `g3_related_facts_multiplication_and_division.py` | Teddy (4), Annie (4) | Teddy → Tamim, Annie → Anoud |
| `g3_represent_numbers_to_10000.py` | Mo (13) | Mo → Mohammed |
| `g3_roman_numerals.py` | Eva (4), Alex (3), Jack (1) | Eva → Eman, Alex → Hessa, Jack → Jassim |
| `g3_round_to_the_nearest_whole_number.py` | Rosie (2) | Rosie → Reem |
| `g3_solve_problems_with_money.py` | Rosie (8) | Rosie → Reem |
| `g3_subtract_4digit_more_than_one_exchange.py` | Mo (3) | Mo → Mohammed |
| `g3_subtract_from_mixed_numbers.py` | Ron (2) | Ron → Rashid |
| `g3_subtract_from_whole_amounts.py` | Huan (10), Teddy (3), Alex (1), Mo (1) | Huan → Hassan, Teddy → Tamim, Alex → Jawaher, Mo → Mohammed |
| `g3_subtract_two_4_digit_numbers_no_exchange.py` | Kim (7) | Kim → Khadija |
| `g3_subtract_two_4digit_one_exchange.py` | Filip (6), Sam (3) | Filip → Faisal, Sam → Saad |
| `g3_tenths_as_decimals.py` | Ron (2) | Ron → Rashid |
| `g3_tenths_as_fractions.py` | Jack (10), Kim (9), Sam (1), Eva (1), Max (1), Mo (1) | Jack → Jassim, Kim → Khadija, Sam → Saad, Eva → Eman, Max → Majed, Mo → Mohammed |
| `g3_tenths_on_a_place_value_chart.py` | Jo (6), Whitney (5) | Jo → Jawaher, Whitney → Wafa |
| `g3_thousands.py` | Rosie (7), Dexter (4) | Rosie → Reem, Dexter → Hamad |
| `g3_triangles.py` | Ron (4) | Ron → Rashid |
| `g3_understand_angles_as_turns.py` | Mo (8) | Mo → Mohammed |
| `g3_understand_improper_fractions.py` | Jack (5), Kim (4), Dexter (4) | Jack → Jassim, Kim → Khadija, Dexter → Hamad |
| `g3_understand_the_numerators_of_non_unit_fractions.py` | Rosie (6), Whitney (5), Dexter (4), Sam (2) | Rosie → Reem, Whitney → Wafa, Dexter → Hamad, Sam → Saad |
| `g3_understand_the_whole.py` | Eva (4), Kim (2), Ben (2) | Eva → Eman, Kim → Khadija, Ben → Badr |
| `g3_use_factor_pairs.py` | Mo (3) | Mo → Mohammed |
| `g3_what_is_area.py` | Teddy (7) | Teddy → Tamim |
| `g3_write_money_using_decimals.py` | Mo (3) | Mo → Mohammed |
| `g4_3d_shapes.py` | Mo (7) | Mo → Mohammed |
| `g4_add_and_subtract_decimals_across_1.py` | Kim (1) | Kim → Khadija |
| `g4_add_decimals_with_different_numbers_of_decimal_places.py` | Filip (1) | Filip → Faisal |
| `g4_add_fractions_within_1.py` | Mo (6) | Mo → Mohammed |
| `g4_add_two_mixed_numbers.py` | Ron (6), Teddy (1), Mo (1) | Ron → Rashid, Teddy → Tamim, Mo → Mohammed |
| `g4_add_whole_numbers_more_than_four_digits.py` | Kim (4) | Kim → Khadija |
| `g4_calculate_a_fraction_of_a_quantity.py` | Ron (8) | Ron → Rashid |
| `g4_calculate_angles_on_a_straight_line.py` | Mo (7) | Mo → Mohammed |
| `g4_calculate_with_timetables.py` | Al (13) | Al → Ali |
| `g4_classify_angles.py` | Rosie (1) | Rosie → Reem |
| `g4_common_factors.py` | Mo (3) | Mo → Mohammed |
| `g4_compare_fractions_less_than_1.py` | Esther (6), Scott (4) | Esther → Shaikha, Scott → Saif |
| `g4_compare_volume.py` | Jo (4), Brett (1) | Jo → Jawaher, Brett → Bilal |
| `g4_convert_improper_to_mixed.py` | Dexter (11), Eva (1) | Dexter → Hamad, Eva → Eman |
| `g4_convert_mixed_to_improper.py` | Whitney (12), Sam (3) | Whitney → Wafa, Sam → Saad |
| `g4_convert_units_of_time.py` | Eva (5), Jo (4), Mo (4) | Eva → Eman, Jo → Jawaher, Mo → Mohammed |
| `g4_count_through_zero_in_1s.py` | Jack (8) | Jack → Jassim |
| `g4_count_through_zero_in_multiples.py` | Jack (2) | Jack → Jassim |
| `g4_cube_numbers.py` | Kim (2) | Kim → Khadija |
| `g4_cubic_centimetres.py` | Sam (2) | Sam → Saad |
| `g4_decimals_up_to_2_decimal_places.py` | Huan (7) | Huan → Hassan |
| `g4_divide_by_10_100_and_1000.py` | Sam (2) | Sam → Saad |
| `g4_divide_interpret_remainder.py` | Sam (4) | Sam → Saad |
| `g4_divide_with_remainders.py` | Mo (6), Sam (5) | Mo → Mohammed, Sam → Saad |
| `g4_efficient_division.py` | Mo (7), Rosie (6) | Mo → Mohammed, Rosie → Reem |
| `g4_efficient_strategies_for_adding_and_subtracting_decimals.py` | Rosie (1) | Rosie → Reem |
| `g4_equivalent_fractions_and_decimals.py` | Kim (8), Ron (2) | Kim → Khadija, Ron → Rashid |
| `g4_equivalent_fractions_and_decimals_tenths.py` | Huan (4) | Huan → Hassan |
| `g4_estimate_angles.py` | Mo (3) | Mo → Mohammed |
| `g4_estimate_volume.py` | Jack (2) | Jack → Jassim |
| `g4_factors.py` | Mo (7) | Mo → Mohammed |
| `g4_find_emergent_features.py` | Ann (3) | Ann → Asma |
| `g4_find_the_difference.py` | Kim (6), Jack (2) | Kim → Khadija, Jack → Jassim |
| `g4_find_the_whole.py` | Max (3) | Max → Majed |
| `g4_inverse_operations_add_sub.py` | Tommy (10), Alex (4), Dora (3), Ron (2), Sam (1) | Tommy → Turki, Alex → Hessa, Dora → Dalal, Ron → Rashid, Sam → Saad |
| `g4_lengths_and_angles_in_shapes.py` | Mo (3) | Mo → Mohammed |
| `g4_measure_angles_up_to_180.py` | Max (8), Annie (6) | Max → Majed, Annie → Anoud |
| `g4_multi_step_addition_and_subtraction_problems.py` | Ben (18), Whitney (12), Dora (10), Jack (9), Mo (9), Eva (8), Teddy (7) | Ben → Badr, Whitney → Wafa, Dora → Dalal, Jack → Jassim, Mo → Mohammed, Eva → Eman, Teddy → Tamim |
| `g4_multiples_of_10_100_1000.py` | Jack (12), Brett (6) | Jack → Jassim, Brett → Bilal |
| `g4_multiplicative_comparison_times_as_many.py` | Joe (15), Ben (14), Mia (11), Leo (11), Kim (9) | Joe → Jaber, Ben → Badr, Mia → Maha, Leo → Nasser, Kim → Khadija |
| `g4_multiplicative_comparison_word_problems.py` | Sam (20), Ben (15), Ty (14), Al (11), Tom (8), Ella (8), Jo (7), Max (7), Ana (7), Leo (7), Mia (6), Lily (4) | Sam → Saad, Ben → Badr, Ty → Tariq, Al → Hamad, Tom → Talal, Ella → Latifa, Jo → Jawaher, Max → Majed, Ana → Amna, Leo → Nasser, Mia → Maha, Lily → Ghalia |
| `g4_multiply_2digit_by_2digit.py` | Kim (13), Sam (9) | Kim → Khadija, Sam → Saad |
| `g4_multiply_2digit_by_2digit_area_model.py` | Eva (11) | Eva → Eman |
| `g4_multiply_4digit_by_2digit.py` | Kim (4) | Kim → Khadija |
| `g4_multiply_a_3digit_number_by_a_2digit_number.py` | Brett (7) | Brett → Bilal |
| `g4_multiply_a_mixed_number_by_an_integer.py` | Teddy (1) | Teddy → Tamim |
| `g4_multiply_a_non_unit_fraction_by_an_integer.py` | Ron (1) | Ron → Rashid |
| `g4_multiply_by_10_100_and_1000.py` | Sam (2) | Sam → Saad |
| `g4_multiply_divide_decimals_missing_values.py` | Mo (9), Ron (6), Sam (3) | Mo → Mohammed, Ron → Rashid, Sam → Saad |
| `g4_multiply_up_to_4digit_by_1digit.py` | Dani (9), Ron (3) | Dani → Dana, Ron → Rashid |
| `g4_percentages_as_decimals.py` | Sam (6) | Sam → Saad |
| `g4_percentages_as_fractions.py` | Dora (8), Jack (6), Huan (6) | Dora → Dalal, Jack → Jassim, Huan → Hassan |
| `g4_prime_numbers.py` | Mo (5) | Mo → Mohammed |
| `g4_read_and_interpret_timetables.py` | Al (16) | Al → Hamad |
| `g4_reflection_in_horizontal_and_vertical_lines.py` | Mo (6) | Mo → Mohammed |
| `g4_round_to_1_decimal_place.py` | Max (2) | Max → Majed |
| `g4_round_to_check_answers.py` | Mo (8), Whitney (7), Dexter (6), Annie (2) | Mo → Mohammed, Whitney → Wafa, Dexter → Hamad, Annie → Anoud |
| `g4_round_to_the_nearest_whole_number.py` | Rosie (2) | Rosie → Reem |
| `g4_solve_problems_mult_div.py` | Ron (8) | Ron → Rashid |
| `g4_subtract_decimals_with_the_same_number_of_decimal_places.py` | Dora (7), Ron (5) | Dora → Dalal, Ron → Rashid |
| `g4_subtract_fractions.py` | Jack (4) | Jack → Jassim |
| `g4_subtract_from_a_mixed_number.py` | Ron (2) | Ron → Rashid |
| `g4_subtract_from_a_mixed_number_breaking_the_whole.py` | Dora (8) | Dora → Dalal |
| `g4_subtract_two_mixed_numbers.py` | Kim (9), Sam (2) | Kim → Khadija, Sam → Saad |
| `g4_subtract_whole_numbers_more_than_four_digits.py` | Jack (14), Teddy (9), Rosie (7) | Jack → Jassim, Teddy → Tamim, Rosie → Reem |
| `g4_thousandths_as_fractions.py` | Sam (5) | Sam → Saad |
| `g4_translation_with_coordinates.py` | Alex (3) | Alex → Hessa |
| `g4_two_way_tables.py` | Mo (8) | Mo → Mohammed |
| `g4_understand_and_use_degrees.py` | Mo (5) | Mo → Mohammed |
| `g4_understand_negative_numbers.py` | Sam (1) | Sam → Saad |
| `g4_understand_percentages.py` | Huan (8) | Huan → Hassan |
| `g4_use_fractions_as_operators.py` | Teddy (6), Annie (6) | Teddy → Tamim, Annie → Anoud |
| `g4_use_known_facts_to_add_and_subtract_decimals_within_1.py` | Ron (2) | Ron → Rashid |
| `g5_1_step_function_machines.py` | Dora (6), Dexter (5) | Dora → Dalal, Dexter → Hamad |
| `g5_2_step_function_machines.py` | Teddy (8), Sam (1) | Teddy → Tamim, Sam → Saad |
| `g5_add_and_subtract_any_two_fractions.py` | Eva (5), Ron (4), Sam (1) | Eva → Eman, Ron → Rashid, Sam → Saad |
| `g5_add_and_subtract_decimals.py` | Max (1) | Max → Majed |
| `g5_add_and_subtract_simple_fractions.py` | Mo (1) | Mo → Mohammed |
| `g5_add_mixed_numbers.py` | Max (6), Whitney (2) | Max → Majed, Whitney → Wafa |
| `g5_add_or_multiply.py` | Mo (7) | Mo → Mohammed |
| `g5_angles_in_a_triangle_special_cases.py` | Mo (3) | Mo → Mohammed |
| `g5_angles_in_polygons.py` | Dani (8) | Dani → Dana |
| `g5_area_of_a_triangle_counting_squares.py` | Eva (5) | Eva → Eman |
| `g5_calculate_with_metric_measures.py` | Jack (14), Mo (9), Dani (6), Huan (2) | Jack → Jassim, Mo → Mohammed, Dani → Dana, Huan → Hassan |
| `g5_circles.py` | Eva (9), Max (6) | Eva → Eman, Max → Majed |
| `g5_common_factors.py` | Alex (4) | Alex → Hessa |
| `g5_common_multiples.py` | Jack (5), Rosie (5), Kim (2), Dora (2), Scott (1) | Jack → Jassim, Rosie → Reem, Kim → Khadija, Dora → Dalal, Scott → Saif |
| `g5_compare_and_order_denominator.py` | Rosie (2) | Rosie → Reem |
| `g5_convert_metric_measures.py` | Dora (5) | Dora → Dalal |
| `g5_divide_any_fraction_by_an_integer.py` | Eva (5), Jack (2), Dora (1) | Eva → Eman, Jack → Jassim, Dora → Dalal |
| `g5_divide_by_10_100_1000.py` | Dexter (5), Jo (4), Sam (1) | Dexter → Hamad, Jo → Jawaher, Sam → Saad |
| `g5_divide_by_a_decimal.py` | Ben (5) | Ben → Badr |
| `g5_divide_decimals_by_integers.py` | Jo (6) | Jo → Jawaher |
| `g5_division_using_factors.py` | Dora (7), Mo (6), Tommy (4) | Dora → Dalal, Mo → Mohammed, Tommy → Turki |
| `g5_draw_shapes_accurately.py` | Mo (4) | Mo → Mohammed |
| `g5_dual_bar_charts.py` | Mo (3) | Mo → Mohammed |
| `g5_equivalent_fractions_decimals_and_percentages.py` | Bea (5), Cal (4) | Bea → Buthaina, Cal → Khalifa |
| `g5_factors.py` | Eva (2) | Eva → Eman |
| `g5_form_expressions.py` | Jo (5), Rosie (5), Max (3) | Jo → Jawaher, Rosie → Reem, Max → Majed |
| `g5_form_ordered_pairs.py` | Ana (1) | Ana → Amna |
| `g5_formulae.py` | Sam (4), Max (1) | Sam → Saad, Max → Majed |
| `g5_fraction_of_an_amount.py` | Dora (3) | Dora → Dalal |
| `g5_fractions_to_percentages.py` | Dora (6), Juan (5) | Dora → Dalal, Juan → Mansour |
| `g5_generate_two_sequences.py` | Kim (16), Sam (14) | Kim → Khadija, Sam → Saad |
| `g5_line_graphs.py` | Mo (5) | Mo → Mohammed |
| `g5_measure_and_classify_angles.py` | Mo (6) | Mo → Mohammed |
| `g5_metric_measures.py` | Eva (6), Huan (6) | Eva → Eman, Huan → Hassan |
| `g5_multi_step_problems.py` | Sam (5), Mo (2), Eva (1) | Sam → Saad, Mo → Mohammed, Eva → Eman |
| `g5_multiply_and_divide_decimals_in_context.py` | Jack (16), Eva (14), Ron (7), Huan (7), Sam (3) | Jack → Jassim, Eva → Eman, Ron → Rashid, Huan → Hassan, Sam → Saad |
| `g5_multiply_by_10_100_1000.py` | Kim (7) | Kim → Khadija |
| `g5_multiply_decimals_by_decimals.py` | Max (8), Kim (6), Ella (5) | Max → Majed, Kim → Khadija, Ella → Latifa |
| `g5_multiply_decimals_by_integers.py` | Alex (5) | Alex → Hessa |
| `g5_multiply_fractions_by_integers.py` | Jo (1) | Jo → Jawaher |
| `g5_multiply_up_to_a_4_digit_number_by_a_2_digit_number.py` | Eva (5), Dexter (2) | Eva → Eman, Dexter → Hamad |
| `g5_order_fractions_decimals_and_percentages.py` | Dora (7), Bea (5), Cal (3) | Dora → Dalal, Bea → Buthaina, Cal → Khalifa |
| `g5_order_of_operations.py` | Dora (11), Annie (8), Dexter (4) | Dora → Dalal, Annie → Anoud, Dexter → Hamad |
| `g5_percentage_of_an_amount_multi_step.py` | Ron (3), Dora (2) | Ron → Rashid, Dora → Dalal |
| `g5_place_value_integers_and_decimals.py` | Ron (4) | Ron → Rashid |
| `g5_powers_of_10_with_exponents.py` | Jo (6), Ben (1) | Jo → Jawaher, Ben → Badr |
| `g5_read_and_plot_points_in_four_quadrants.py` | Mo (4) | Mo → Mohammed |
| `g5_reasoning_tasks.py` | Kim (1) | Kim → Khadija |
| `g5_recipes.py` | Mo (7) | Mo → Mohammed |
| `g5_rules_of_divisibility.py` | Dora (1) | Dora → Dalal |
| `g5_short_division.py` | Sam (3) | Sam → Saad |
| `g5_solve_1_step_equations.py` | Nijah (3) | Nijah → Najla |
| `g5_solve_2_step_equations.py` | Brett (11), Alex (6), Jo (3) | Brett → Bilal, Alex → Hessa, Jo → Jawaher |
| `g5_solve_multi_step_problems.py` | Jack (9), Mo (7), Ron (6), Sam (5), Lee (5) | Jack → Jassim, Mo → Mohammed, Ron → Rashid, Sam → Saad, Lee → Maryam |
| `g5_solve_problems_with_coordinates.py` | Mo (4) | Mo → Mohammed |
| `g5_substitution.py` | Kim (4), Al (1) | Kim → Khadija, Al → Ali |
| `g5_subtract_mixed_numbers.py` | Filip (5), Alex (1) | Filip → Faisal, Alex → Hessa |
| `g5_write_interpret_expressions.py` | Sam (6) | Sam → Saad |
| `k_add_by_counting_on_within_20.py` | Ron (13), Mo (10), Kim (8), Jo (4), Sam (3) | Ron → Rashid, Mo → Mohammed, Kim → Khadija, Jo → Jawaher, Sam → Saad |
| `k_add_equal_groups.py` | Jack (4) | Jack → Jassim |
| `k_add_or_subtract_1_or_2.py` | Kim (27), Mo (17), Jo (13), Ned (8), Ron (7), Ben (7), Sam (4) | Kim → Khadija, Mo → Mohammed, Jo → Jawaher, Ned → Nawaf, Ron → Rashid, Ben → Badr, Sam → Saad |
| `k_addition_add_more.py` | Mo (17), Kim (9), Ben (4) | Mo → Mohammed, Kim → Khadija, Ben → Badr |
| `k_addition_add_together.py` | Tom (3), Ron (2) | Tom → Talal, Ron → Rashid |
| `k_addition_problems.py` | Kim (25), Dan (19), Kay (14), Mo (12), Ron (9), Ben (9), Ann (9), Jo (6), Sam (5), Fay (5), Max (4), Alex (4) | Kim → Khadija, Dan → Fahad, Kay → Eman, Mo → Mohammed, Ron → Rashid, Ben → Badr, Ann → Asma, Jo → Jawaher, Sam → Saad, Fay → Hind, Max → Majed, Alex → Hessa |
| `k_compare_lengths_and_heights.py` | Mo (16) | Mo → Mohammed |
| `k_compare_numbers_with_the_same_number_of_tens.py` | Max (5) | Max → Majed |
| `k_count_in_10s.py` | Tom (11), Sam (8), Kim (2) | Tom → Talal, Sam → Saad, Kim → Khadija |
| `k_count_in_coins.py` | Mo (1) | Mo → Mohammed |
| `k_describe_turns.py` | Kim (9), Mo (8) | Kim → Khadija, Mo → Mohammed |
| `k_doubles.py` | Mo (14) | Mo → Mohammed |
| `k_fact_families_the_eight_facts.py` | Jo (7) | Jo → Jawaher |
| `k_find_a_half_of_an_object_or_a_shape.py` | Max (9) | Max → Majed |
| `k_find_a_part.py` | Kim (2) | Kim → Khadija |
| `k_find_a_quarter_of_an_object_or_a_shape.py` | Max (4) | Max → Majed |
| `k_make_doubles.py` | Jo (4) | Jo → Jawaher |
| `k_make_equal_groups_sharing.py` | Jo (1), Max (1) | Jo → Jawaher, Max → Majed |
| `k_measure_length_in_centimetres.py` | Ron (4), Jo (4), Mo (4), Sam (2) | Ron → Rashid, Jo → Jawaher, Mo → Mohammed, Sam → Saad |
| `k_measure_length_using_objects.py` | Jo (10), Ron (5) | Jo → Jawaher, Ron → Rashid |
| `k_missing_number_problems.py` | Max (7), Kim (2), Sam (1) | Max → Majed, Kim → Khadija, Sam → Saad |
| `k_number_bonds_to_10.py` | Mo (8), Sam (7) | Mo → Mohammed, Sam → Saad |
| `k_recognise_a_half_of_an_object_or_a_shape.py` | Kim (8), Max (7) | Kim → Khadija, Max → Majed |
| `k_recognise_a_quarter_of_a_quantity.py` | Jo (8), Max (1) | Jo → Jawaher, Max → Majed |
| `k_recognise_a_quarter_of_an_object_or_a_shape.py` | Max (8) | Max → Majed |
| `k_recognise_notes.py` | Kim (8), Ron (8), Mo (2) | Kim → Khadija, Ron → Rashid, Mo → Mohammed |
| `k_sort_2d_shapes.py` | Max (5) | Max → Majed |
| `k_subtraction_finding_the_difference.py` | Kay (30), Mo (20), Ben (17), Fay (16), Jo (9), Tom (8), Max (7) | Kay → Hessa, Mo → Mohammed, Ben → Badr, Fay → Hind, Jo → Jawaher, Tom → Talal, Max → Majed |
| `k_subtraction_on_a_number_line.py` | Kim (10), Sam (10), Mo (2) | Kim → Khadija, Sam → Saad, Mo → Mohammed |
| `k_subtraction_take_away_cross_out.py` | Kim (7) | Kim → Khadija |
| `k_subtraction_take_away_how_many_left.py` | Ron (17) | Ron → Rashid |
| `k_systematic_number_bonds_within_10.py` | Eva (5) | Eva → Eman |
| `k_tell_the_time_to_the_half_hour.py` | Sam (10), Mo (1) | Sam → Saad, Mo → Mohammed |
| `k_tell_the_time_to_the_hour.py` | Kay (10), Ben (6), Mo (1) | Kay → Hessa, Ben → Badr, Mo → Mohammed |
| `k_the_number_line_to_50.py` (CPV) | Sam (5), Mo (4) | Sam → Saad, Mo → Mohammed |
| `pk_add_more.py` | Annie (1) | Annie → Anoud |
| `pk_compare_capacity.py` | Teddy (1) | Teddy → Tamim |
| `pk_compare_size.py` | Teddy (1) | Teddy → Tamim |
| `pk_composition_of_1_5.py` (CPV) | Teddy (4) | Teddy → Tamim |
| `pk_continue_patterns_beyond_10_14_20.py` (CPV) | Jack (1) | Jack → Jassim |
| `pk_create_own_maps_from_familiar_places.py` | Ron (1) | Ron → Rashid |
| `pk_describe_position.py` | Teddy (53) | Teddy → Tamim |
| `pk_describe_positions.py` | Teddy (1) | Teddy → Tamim |
| `pk_find_2_d_shapes_within_3_d_shapes_summer.py` | Alex (2) | Alex → Hessa |
| `pk_match_pictures_and_objects.py` (CPV) | Sam (1) | Sam → Saad |
| `pk_order_and_sequence_time.py` | Jo (15) | Jo → Jawaher |
| `pk_patterns_in_the_environment.py` | Al (3) | Al → Ali |
| `pk_represent_4_and_5.py` (CPV) | Kipper (2) | Kipper → Yousef |

Gender guesses (he/his vs she/her near the name, whole repo): Al m (0/0), Alex f (0/1), Amy f (0/0), Ana f (0/0), Ann f (0/0), Annie f (0/1), Bea f (0/0), Ben m (1/0), Brett m (0/0), Cal m (0/0), Dan m (0/0), Dani f (0/0), Dev m (0/0), Dexter m (0/0), Dora f (1/2), Ella f (0/2), Esther f (0/0), Eva f (0/7), Fay f (0/0), Filip m (0/0), Huan m (2/0), Jack m (10/0), Jo f (0/1), Joe m (0/0), Juan m (0/0), Kay f (WRM girl), Kim f (0/2), Kipper m (0/0), Lee f (Ms Lee, a teacher), Leo m (0/0), Lily f (0/0), Lin f (0/0), Max m (1/0), Mia f (0/0), Mo m (1/0), Moe m (0/0), Ned m (0/0), Nijah f (0/0), Pia f (0/0), Ray m (0/0), Ron m (8/0), Rosie f (0/7), Sam m (6/0), Scott m (0/0), Teddy m (WRM boy), Tom m (6/0), Tommy m (0/0), Ty m (0/0), Whitney f (0/0)

## Batches 2 and 3 (branches lesson-errors-2 and lesson-errors-3)

Fixed, one commit each, before/after shots in `handoff/lesson-errors/shots/` (10 to 40):
- PK4: pk-explore-grouping and pk-sharing "in all" (stale pages); pk-sharing slide 14 "2 buttons for each teddy"; pk-talk-about-time "30 seconds" throughout.
- "Write <, > or =." with the signs missing: a raw "<, >" in a prompt is dropped by the slide builder; the generators now write `&lt;, &gt;`. Fixed in 4 G2 lessons, then g3-hours-minutes-and-seconds (also the slide 18 guide text cut at "240") and 10 more G3 to G5 lessons. g4-compare-calculations also had 3 tool stories saved as "Write or =."
- Sentence frames that were drawn pictures, which the slide drops when the problem also has a picture: g2- and g3-understand-the-numerators-of-non-unit-fractions now use text frames. In the G2 lesson both exit problems now fit on the sheet (deck 21 -> 19 slides; guide3 realigned).
- g2-use-arrays slide 21 "5 rows of 2 is 10, 5 rows of 3 is 15".
- Fractions in words: `defs/_yb20.py` wrote "{d}ths" past 12 ("36 100ths", "15 16ths"). New `den_word()` spells any denominator; 9 G3 and G5 lessons re-rendered.
- g3-translate-on-a-grid: "Every vertex must move 3 squares." instead of a stray "3".
- g5-rules-of-divisibility prompts say "Check"; with main's renderer the deck is 17 slides, not 22 (guide3 realigned). g4-subtract-two-mixed-numbers note: "in an assessment".
- g1-measure-in-centimetres: the cm ruler is out of all 20 tool lists.
- 9 stale K pages re-rendered for "in all".

Not done:
- 16 more stale PK4/K pages still say "altogether" because they have not been re-rendered: k-add-by-counting-on-within-20 k-add-equal-groups k-addition-add-more k-addition-add-together k-compare-lengths-and-heights k-fact-families-addition-facts k-fact-families-the-eight-facts k-find-a-quarter-of-a-quantity k-find-and-make-number-bonds-to-20 k-introduce-parts-and-wholes k-make-arrays k-make-doubles k-make-equal-groups-grouping k-number-bonds-within-10 k-part-whole-model k-subtraction-find-a-part . Their generators already say "in all", but re-rendering with main's renderer changes their slide counts, so each needs its guide3 lines realigned (new SAY / ASK / LOOK FOR lines) before the page can go in. That is guide3 work.
- CPV, left alone: pk-verbal-counting-beyond-20 and k-estimate-on-a-number-line-to-20 k-estimate-on-a-number-line-to-50 k-groups-of-tens-and-ones k-the-number-line-to-20 .
- k-measure-length-in-centimetres: "altogether" is in its warm-up, which Tim's 4 Dec note left to the warm-up audit.
- Other pages still show "{n} {d}ths" from per-lesson code (for example "15 16ths", "15 24ths", "6 0ths"): `grep -ohE "[0-9]+ [0-9]+ths" lessons/*/index.html`.

Checks on lesson-errors-3 after merging origin/main: check_guide3 935 lessons, 0 failures; menus_test 106/0; lessonlist_test 2879/0; unembed_fonts --only on the 34 re-rendered folders: 0 pages to change.
