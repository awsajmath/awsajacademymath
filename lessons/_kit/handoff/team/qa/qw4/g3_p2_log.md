# qw4 G3 part 2 log (26 Nov additions + content QA)

## G3_Calculate_with_money
- [repeat] exit 1 and 2: same items as I Do 1 (QR 3.19 + QR 1.54) and I Do 3 (QR 5 − QR 2.52) -> new exit items QR 2.36 + QR 1.42 = QR 3.78 and QR 6 − QR 3.45 = QR 2.55, notes rewritten (steps, tools), guide Exit list updated
- [repeat] guide Exit show call used You Do ★★ item (QR 3.60 + QR 2.50 = QR 5.110) -> QR 4.70 + QR 1.60 = QR 5.130 (QR 6.30)
- [other] warm4 box 2: rounding money (QR 4.65 to the nearest riyal) is the lesson's own money strand / 4.MD domain -> place value box "Round 347 to the nearest 10." = 350; strands list and warm tier2 line updated
- [teacher-notes] We Do 3 watch + guide We Do watch: "QR 4.35 (10 − 6, 75 − 10?)" was confused -> "QR 4.25 (counts QR 6 to QR 10 as 4 riyals)"
- [teacher-notes] exit notes had point = bare answer and no tools -> full point, steps, tools
- [tools-preload] Check B coins showed the answer QR 6.42 -> loads QR 5.42; You Do 4 coins summed to QR 6.75 (wrong) -> QR 3.75 + QR 2.50 coins (QR 5 and 125 dh)
- [support-card] all 20 problems (check 3, I Do 3, We Do 4, You Do 8, exit 2): added support cards with pre-loaded tools
- [omission] warm4_guides: added 4 guides (intro, steps, point, watch, ell, tier2, tools, support) and attached to the boxes
- [practice-level] warm4 checked: 6 × 8 (8 table), 523 − 248, 20 ÷ 4 at G3 fluency level -> no change
- [fraction-slash] slashcheck TOTAL 52: every hit is "dollars"/"cents" from the lesson TITLE "(US: dollars & cents)", which must not be renamed -> not fixed (title)
- [ccss-test-type] no entry in gaps_by_lesson.md -> none needed
- answers recomputed: all correct otherwise. audit 0 missing, check_layout 0 FAIL.

## G3_Divide_2digit_by_1digit_1
- [practice-level] warm4 box 3: 2 1/4 + 1 2/4 (mixed numbers, G4) -> 1/5 + 2/5 = 3/5 (renders stacked)
- [repeat] You Do ★★★ compare used 51 ÷ 3 (= I Do 3) -> 90 ÷ 6 ◯ 64 ÷ 4 (15 < 16; first numbers mislead, keeps the misconception); note steps, tools, student line, watch updated
- [money] warm4 box 4 slide "0.50, 0.25, 0.10 and 0.10" had no unit -> "QR 0.50, QR 0.25, QR 0.10 and QR 0.10"
- [teacher-notes] guide Warm-up "Rotate:" line had no when-tags -> strands with fluency / last week / last month / last term
- [support-card] all 20 problems (check 3, I Do 3, We Do 4, You Do 8, exit 2): added support cards with pre-loaded tools
- [omission] warm4_guides: added 4 guides (intro, steps, point, watch, ell, tier2, tools, support) and attached to the boxes
- [tools-preload] all existing tools already carry values (pvchart digits, partwhole, barmodel share, equalgroups, multchart col) -> no change
- [other] renderer fitter moves We Do 3, 4 and exit 2 to Extra Practice to hold the 5-page cap (by design, render_sheet_weasy exit_plan / move_order) -> left as is
- [ccss-test-type] no entry in gaps_by_lesson.md -> none needed
- answers recomputed: all correct. audit 0 missing, check_layout 0 FAIL, slashcheck TOTAL 0.

## G3_Find_the_rule_in_an_input_output_table
- [other] warm4 boxes 1 and 2 were both multiplication (12 × 2 and a 2 by 6 array; one strand, and the lesson's own 3.OA domain) -> box 2 "10 more than 386 is ___" = 396 (place value); warm_domains and guide Warm-up Rotate line updated
- [repeat] exit 1 (In 3, 4, 5, 6 -> 7, 8, 9: add 4) repeated I Do 1's pairs -> In 1, 3, 5, 7 -> 8, 10, 12, ? (add 7, 14)
- [repeat] exit 2 (× 2: 2 -> 4, 3 -> 6, 4 -> 8) repeated We Do 3 (Tiny) pairs -> In 1, 2, 3, 4 -> 10, 20, 30, ? (× 10, 40); exit notes, guide Exit list updated
- [repeat] guide Exit show call (In 1, 2, 3; Out 4, 8, 12) = We Do 4 chairs table -> In 2, 4, 6; Out 4, 8, 12 ("add 2?" No, × 2)
- [repeat] Learn picture (In 2 to 5 -> 6 to 9, "Rule: add 4") gave away I Do 1 -> In 1 to 4 -> 4 to 7, rule add 3
- [picture-mismatch] You Do ★★★ note said "notebook(s)" but the prompt and table say "book(s)" -> notes say book; watch line rewritten for the skipped input 3
- [tools-preload] You Do 8 coins tool used a non-spec "currency" field -> {"k": "coins", "bills": [...], "grade": 3}; ruletable tool (rule, inputs, outputs, hideRule) added to exit notes, You Do 8 and every support card
- [layout-fill] We Do 4 chair icon + table and You Do 8 books table drawn tiny -> chair icon removed (prompt names the chairs), books table narrower cells; warm clock r 60 -> 80
- [layout-overflow] check: the full-width item (8 + ___ = 12, labelled C) was placed above A and B -> moved it to first (A), guides, support and guide Check list reordered
- [support-card] all 20 problems (check 3, I Do 3, We Do 4, You Do 8, exit 2): added support cards with pre-loaded tools
- [omission] warm4_guides: added 4 guides (intro, steps, point, watch, ell, tier2, tools, support) and attached to the boxes
- [practice-level] warm4 checked (12 × 2 = double, 73 − 28 within 100) -> fine
- [ccss-test-type] no entry in gaps_by_lesson.md -> none needed
- answers recomputed: all correct. audit 0 missing, check_layout 0 FAIL, slashcheck TOTAL 0.

## Needs shared fix
- render_sheet2.py check row layout: a check item that takes a full-width row is placed first, so labels read C, A, B (worked around here by ordering the def). Proposed: keep def order, or put the full-width row last.
- G3_Calculate_with_money: slashcheck flags "dollars"/"cents" 52 times, all from the fixed lesson TITLE "(US: dollars & cents)". Needs a title decision by the lead (titles must not be renamed by reviewers) or a slashcheck exception for the title.

COUNTS reviewed=3 found=27 fixed=25 by type: repeat=7, other=3 (1 not fixed: renderer moves by design), teacher-notes=3, tools-preload=2, practice-level=1, money=1, picture-mismatch=1, layout-fill=1, layout-overflow=1, support-card=3, omission=3, fraction-slash=1 (not fixed: title), math=0, ccss-test-type=0
