# Review of existing lessons: G2 (W08 to W09)

Checked against BRIEF_W07.md, the WRM Year 3 Teaching Guide (Guide D) and worksheet for each step, and the G2 pacing. Every answer was recomputed. Every picture was rendered to PNG and looked at (out_exG2/png2 before, out_exG2/png3 after). Checks after the fixes: `import lessons` gives 165 with no "skipped defs" line; check_any.py OK for all 5; audit.py "problems missing something: 0". No em dashes or pig-related words. US money.

## G2_Inverse_operations (W08, WRM Y3 Aut B2 S21)
- Fact-family pictures (I Do 1, You Do 1, You Do 6, Exit 1) lost data-write when joined with side_by_side: wrapped in WR().
- You Do 4 (★★ "56 − 23 = 33, check with addition"): the bar showed the whole 56, which is the answer. The bar now shows ? over 23 and 33.
- Named characters with guessed pronouns: Kim ("She reads") and a Teddy note ("He could"): reworded without pronouns.
- Warm-up Money ★★ "$1 = 100¢" was not harder than ★ "4 dimes = 40¢": now "2 quarters and 2 dimes = 70¢"; warm_guide materials updated.
- Exit matches Guide D (fact family 32, 13, 45; inverse check of a subtraction). Show call does not repeat an item.

## G2_Make_decisions (W08, WRM Y3 Aut B2 S22)
- Guessed pronouns for Ron, Filip, Mo, Mia, Tommy, Nijah and the baker: reworded with names.
- We Do 4 (62 + 29): the number line's −1 jump was too small to read (a squashed arrow). Now a write-in jump chain 62 → ☐ → ☐ (+30, −1), with 62 + 29 = ☐; Key model line and the note updated.
- You Do 3 (★) repeated We Do 2 (the same three key words, altogether, left, difference): now three short new stories with "in total", "eaten", "how much more" (dates, cups, cents); its Guide D note rewritten.
- Exit matches Guide D (machine packs, 2-digit version; −20 then +1).

## G2_Add_up_to_four_two_digit_numbers (W09, custom 2.NBT.B.6)
- Warm-up Fractions row (1 whole = 4 quarters) was the same fact as Make decisions the lesson before (4 quarters = 1 whole): now "Half of 12" / "A quarter of 16"; warm_guide materials updated.
- Tens and ones charts (We Do 3, You Do 5): the answer row had a + sign; it now has =.
- We Do 4 coins: six coins drawn for four numbers (25¢ + 10¢ + 35¢ + 15¢) did not match. Now four coins, 25¢ + 10¢ + 25¢ + 25¢ = 85¢ (same answer and ones total 15).
- Exit 2 (18 + 12 + 25 = 55) was nearly You Do 4 (17 + 13 + 25 = 55): now 19 + 11 + 36 = 66, with its Guide D note and the guide Exit entry.
- Guide Exit show call (26 + 14 + 35 = 65) repeated You Do 8: now 27 + 13 + 42 shown as 72.
- Ray "Is he right?": now "Is Ray right?".

## G2_Apply_number_bonds_within_10 (W09, WRM Y3 Aut B2 S1)
- Write-in part-whole pictures (I Do 2, We Do 3, You Do 4) lost data-write inside side_by_side: wrapped in WR().
- Kim ("She buys … she have") and Max ("He gets"): reworded with names.
- Guide Exit show call (3 + 5 = 8, so 30 + 50) repeated the exit's own fix (Tiny, 30 + 50 = 80): now 1 + 8 = 9, so 10 + 80, 100 + 800.
- Exit matches Guide D exactly.

## G2_Multiples_of_10 (W09, WRM Y3 Spr B1 S1)
- You Do 4 (24 × 10) was the same item as Exit 1 (24 × 10, the Guide D exit): You Do 4 is now 27 × 10 = 270 (WRM worksheet Q3d), note updated.
- You Do 3 cards (50, 55, 70, 120, 243, 806, 90, 302) repeated the exit cards 70, 55, 806: now 50, 65, 700, 120, 243, 510, 91, 302 (answer 50, 700, 120, 510); note updated.
- You Do 8 (★★★ Teddy saves $10 a week, weeks to $120): the picture of 12 tens counters gave the answer by counting. Picture removed; Tier 2 note changed to placing one counter per week.
- Guide Exit show call (90 and 89) used the I Do sort cards: now 110 and 101.

## Files changed (defs only)
- lessons/_kit/defs/g2_inverse_operations.py
- lessons/_kit/defs/g2_make_decisions.py
- lessons/_kit/defs/g2_add_up_to_four_two_digit_numbers.py
- lessons/_kit/defs/g2_apply_number_bonds_within_10.py
- lessons/_kit/defs/g2_multiples_of_10.py

No helper or shared file was edited (WR and chain are imported from existing helpers).

## For the teacher to decide
- Make decisions leaves out the WRM "find the unknown start" item (undo the steps: Kim's / Dani's number). The Guide lists it as a teaching point; skip-if-overloaded allows dropping multi-step work. Add it as a ★★★ if wanted.
- All W08 add/subtract lessons use 2-digit numbers where WRM uses 3-digit numbers (deliberate SPED simplification, kept).
- Apply number bonds within 10 is WRM's first step of the block but sits in W09 after Inverse operations and Make decisions (pacing order, not changed).
- Warm-ups: Multiples of 10 (octagon vertices) and Apply number bonds (octagon sides) are both in W09. Not exact repeats, so left.
- Multiples of 10 You Do 5 number line: the 300 and 310 labels sit close together (readable, not overlapping).

## Counts
Issues found 20, fixed 20, left 0 (the items above are choices for the teacher, not errors). The coordinator still needs to re-render these 5 lessons and check the sheets.
