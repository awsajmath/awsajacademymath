# qw4 G3 p1 log (content QA wave 3 + 26 Nov additions)

## G3_6_times_table_and_division_facts
- [omission] exit: exit ticket was taller than half a page, so exit 2 (54 ÷ 6, 54 ÷ 9) moved to Extra Practice and the sheet exit had 1 problem -> exits no longer wide, each exit's 2 equations on one line; both exits now on page 5
- [repeat] We Do 3 True/False "54 ÷ 6 = 9" repeated exit 2 (54 ÷ 6) -> "60 ÷ 6 = 10" (True); note updated
- [repeat] You Do ★★ "9 × 6" repeated the exit 2 fact family (6 × 9 = 54) -> "11 × 6" (66, 10 × 6 and 1 more 6); note updated
- [teacher-notes] I Do 2 watch line "Adding 3 (9 + 3 = 12)" did not match the problem -> "Adding 3 (12 + 3 = 15) ... Double: 12 + 12"
- [tools-preload] 3 × {"k": "hundred"} with no values -> multiples: 6; I Do 2 / You Do ★ double: array with split 3; We Do 1 number line 30 to 60 with the back jumps; You Do ★★★ 45 number line with jumps and mark 45; 12 × 6 array 6 by 12 split at 10; exits had no tools -> added (multchart 6, equal groups 7 × 10, array 6 × 9)
- [support-card] all 19 problems (check 3, I Do 2, We Do 4, You Do 8, exit 2): added support cards with this problem's numbers
- [support-card] warm4: added L["warm4_guides"] (4 × intro, steps, point, ell, tier2, watch, tools, support) and attached to the boxes
- [practice-level] warm4 checked: 8 × 2, 340 + 10, 63 − 28, half of 30 are all G3 fluency level -> no change
- after: audit 0 missing, check_layout 0 FAIL (5 space WARN), slashcheck 0

## G3_Multiply_and_divide_by_9
- [omission] exit: the exit ticket was taller than half a page, so exit 2 (fact family) went to Extra Practice -> exits not wide, fact family on 2 lines (2 facts a line); both exits on page 5 now
- [repeat] exit 1 "6 prisms: 6 × 9" repeated I Do 2 (6 × 9 = 54) -> 8 prisms (72); notes, guide exit line updated
- [repeat] exit 2 fact family of 4 and 9 repeated I Do 1 (4 × 9 = 36) -> fact family of 5 and 9 (45)
- [repeat] You Do ★ "5 × 9" was the same sum as You Do ★★ prisms (5 × 9) -> "90 ÷ 9" (10); note updated
- [repeat] You Do ★★ choice "8 × 9" would repeat the new exit -> "Which is 11 × 9?" 20 / 90 / 99 / 119 (99 = 110 − 11, same × 10 strategy); note updated
- [practice-level] warm4 box 1: 6 × 6 (6s, not a G3 fluency table) -> 4 × 8
- [other] warm4 box 4 "3 × 4 ___ 2 × 5" was a second multiplication box (strand repeat) and showed a literal "&gt;" on the slides (slashcheck 1) -> time box "30 minutes after 4:15 is ___" (4:45); guide Rotate line and warm tier2 (clock) updated
- [tools-preload] exits had no tools -> added; I Do 2 / Max: rows-of-10 array with the 10th column split off; 40 − 4 number line with the jump; Sara: equal groups 4 × 9 and part-whole 36 = 6 + ?
- [support-card] all 18 problems (check 3, I Do 2, We Do 3, You Do 8, exit 2): added support cards
- [support-card] warm4: added L["warm4_guides"] (4 boxes) and attached to the boxes
- after: audit 0 missing, check_layout 0 FAIL (4 space WARN), slashcheck 0

## G3_Efficient_multiplication
- [omission] exit: exit ticket taller than half a page, so exit 2 (26 × 5) went to Extra Practice, which then overflowed and We Do 4 (12 × 5 halve and double) was dropped to slides only -> exits not wide (fits with the small exit); both exits on page 5 and We Do 4 back on Extra Practice
- [other] check C slide read "8 = 2 × ___" but the sheet reads "2 × ___ = 8" -> slide matches the sheet
- [tools-preload] arrays had no split / total -> each array tool now shows the problem's split (5 and 1, 4 and 4, 10 and 8, 20 and 1 ...) with showTotal; × 10 then halve problems get a share bar model (140, 180, 260); 7 × 8 multchart hit [7, 8]; check A and B had no tools -> multchart 10 / bundles, bar model 2 × 16; Jack 15 × 9, 16 × 5 and both exits had no tools -> added
- [support-card] all 20 problems (check 3, I Do 3, We Do 4, You Do 8, exit 2): added support cards
- [support-card] warm4: added L["warm4_guides"] (column +, place value chart 615, coins QR 5 + QR 1 + 2 × 25 dh, clock 3:10) and attached to the boxes
- [practice-level] warm4 checked (38 + 54, value of 6 in 615, QR 6.50, 3:10): G3 level -> no change
- [layout-fill] p3 I Do 3 and We Do 1 arrays print small (sheet at squeeze level 1, pictures sized by their cell) -> not fixed: putting 2 facts on one line made check_layout FAIL ("picture uses 50% of free height"); reverted. Still readable.
- after: audit 0 missing, check_layout 0 FAIL (4 WARN), slashcheck 0

## Needs shared fix
- render_sheet_weasy.exit_plan: in all 3 lessons the 2-problem exit ticket with wide=True cells was over half a page, so exit 2 silently moved to Extra Practice (sheet showed a 1-problem exit). Fixed per lesson (not wide, shorter work), but other G3 yb76 / yb20-style defs with `wide=True` exits likely have the same omission; worth an audit flag ("exit moved to Extra").
- Slides (player): on I Do / We Do slides with 3 work lines under a tall array (e.g. Efficient multiplication I Do 1, I Do 3, We Do 1) the last work line is cut at the slide bottom in the 800 x 480 screenshot. Not fixable in the def without changing the sheet.

COUNTS reviewed=3 found=23 fixed=22 by type: omission=3, repeat=6, teacher-notes=1, practice-level=1, other=2, tools-preload=3, support-card=6, layout-fill=1 (not fixed), math=0, fraction-slash=0, money=0
