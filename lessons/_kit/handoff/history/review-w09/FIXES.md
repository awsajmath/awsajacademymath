# W09 G3/G4 review fixes to apply (defs in lessons/_kit/defs/)

Already done: steps_row fix in _w09_g3g4.py (orange "new" squares line up). Do not redo.

## g3_compare_order_mixed_numbers.py
1. youdo[1] repeats exit[0] (2 3/5 vs 2 4/5). Change youdo[1] svg to `col(mbars([(1, 4), (1, 2)], 5, 2, unit=110, h=60, fs=30), cmp(M(1, 4, 5), M(1, 2, 5)), gap=10)`, a -> "1 4/5 > 1 2/5"; its guide steps -> "1. Wholes: 1 and 1. 2. Compare 4/5 and 2/5. 3. Write &gt;."; watch -> "Writing &lt;. Response: “Which last bar is longer?”".
2. Guide "Exit" show call uses "3 5/8 &lt; 3 5/6" (different denominators, contradicts Avoid). Change to `True or false: 3 5/8 &lt; 3 7/8? “How do you know?”`

## g3_understand_improper_fractions.py
1. ido[2] double number line top labels crowd. Change `top={i: M(i // 4, i % 4, 4) for i in range(5, 8)}` -> `top={4: "1", 5: M(1, 1, 4), 8: "2"}`.
2. youdo[6] bar labelled "11/3" gives answer away. `B([R(3, 11, nb=4)], unit=90, h=50)` -> `B([R(3, 11, nb=4, lab=None)], unit=90, h=50)` (check R accepts lab=None; if not, find how to hide the label).
3. Guide "Exit" show call repeats youdo[7]. Change to `“1 &lt; ___ &lt; 2: which of 4/3, 7/3, 5/3 fit?”` (answer 4/3 and 5/3).

## g3_equivalent_fractions_on_a_number_line.py
1. MUST: replace wedo[3] with Tiny's misaligned lines (reviewer rendered and checked this version):
   - prompt="Tiny says, “2/3 is equivalent to 3/4 because they line up.” Is Tiny right?"
   - svg=col(nl(3, 0, 1, w=480, fs=26, label_all=True), nl(4, 0, 1, w=320, fs=26, label_all=True), gap=0)
   - work=choices(["Yes", "No"]) + f'<p class="frame">The lines are not the {BOX} length.</p>'
   - a="No. The lines are different lengths, so 0 and 1 are not lined up. 2/3 is not equal to 3/4."
   - notes="ASK: 'Are the lines the same length? Are 0 and 1 lined up?' (No.) SAY: 'Line up 0 and 1 first. Only then do marks at the same point show equivalent fractions.'"
   - _gd: point "Lines must be the same length with 0 and 1 lined up (Tiny).", say "“Are the lines the same length?”", student "“No. Tiny's lines are different lengths.”", ell "Frame: “The lines are not the same ___.”", tier2 "Lay a ruler under both 0s, then both 1s.", watch "Agreeing because the marks look lined up. Response: “Check 0 and 1 first. Do they line up?”"
   - Guide "We Do" bullet for it: `<b>Tiny (lines of different lengths):</b> “Line up 0 and 1 first.”`
   - add `col` to that file's import from defs._w09_g3g4 if missing.
2. youdo[6] steps say "Count ninths from 0" but line runs 1 to 2. Change to "1. 1 = 3/3 = 9/9. 2. Find 4/3. 3. Count ninths on from 9/9: 12/9. 4. Up from 15/9: 5/3."
3. ido[0] models exactly the exit item (1/3 = __/12). Change ido[0] row -> `row(E((2, 3), "=", (None, 12)), E((4, 12), "=", (None, 3)), gap=40)`, a -> "2/3 = 8/12 and 4/12 = 1/3"; adjust its notes, student and steps (1/3 -> 2/3) so they match the new numbers.

## g3_compare_order_non_unit_fractions.py
1. youdo[2] first pair 5/6 vs 2/6 = exit[0]; youdo[4] first pair 4/5 vs 4/7 = exit[1].
   - youdo[2] `cmp((5, 6), (2, 6), fs=46)` -> `cmp((3, 6), (4, 6), fs=46)`, a -> "3/6 < 4/6 and 2/7 < 6/7".
   - youdo[4] `cmp((4, 5), (4, 7), fs=46)` -> `cmp((4, 6), (4, 10), fs=46)`, a -> "4/6 > 4/10 and 4/13 < 4/9".
   - Update those items' guide notes (steps/watch/student) if they quote the old numbers.
2. Guide "Exit" show call repeats exit[1]. Change to `“True or false: 3/8 &gt; 3/5?” (False.) Fold two strips to check.`

## g4_multiples_of_10_100_1000.py
1. No problem uses a multiple of 1,000. In youdo[1] work add `<p class="frame">To multiply by 7,000, multiply by 7, then by {BOX}.</p>`, a -> "10 · 2 and 100 · 1,000" (check against existing answers in that item and keep them consistent), add "3. 7,000 = 7 × 1,000." to its steps.
2. youdo[3] second chain never names 300 × 90. Change to `col(T("6,000 × 8"), C(["6,000", None], ["× 8"]), T("300 × 90"), C(["300", None, None], ["× 9", "× 10"]), gap=8)`.
3. Notes contradicting "Avoid: 'Add a zero'": ido[1] watch “Count the zeros: 300 has two.” -> “300 is 3 hundreds: × 100, then × 3.”; youdo[3] tell “Use the fact, then the zeros.” -> “Use the fact, then × 10, 100 or 1,000.”; youdo[6] steps "2. Count the zeros." -> "2. Use place value: 300 × 30 is 3 × 3 × 1,000."

## g4_follow_rule_extend_number_pattern.py
1. wedo[3] (Tiny 5, 10, 15, 21): work -> `choices(["5 to 10", "10 to 15", "15 to 21"]) + f'<p class="frame">The 4th number should be {BOX}</p>'`, a -> "The jump from 15 to 21 is + 6. The 4th number should be 20." Update its notes/_gd to match.
2. Guide "Exit" show call repeats youdo[7]. Change to `“Start at 3, add 5. Will 40 be in the pattern?” (No: 38, 43.)`

## g4_find_emergent_features.py
1. MUST: youdo[6] reasoning wrong. Prompt -> "Start at 2. Add 4. Will 47 be in the pattern?", a -> "No. Every number is even (units 2, 6, 0, 4, 8), and 47 is odd."; _gd student "“No. All the numbers are even, and 47 is odd.”", steps "1. Find the units digits: 2, 6, 0, 4, 8. 2. Are they odd or even? 3. 47 ends in 7. 4. Explain.", tell "“Can a number ending in 7 ever appear?”", watch "Saying yes because 47 is close to 46. Response: “46 + 4 = 50. Is 47 a term?”". Fix any svg/work in that item that shows 50.
2. Exit repeats I Do: exit[0] -> `two(["2", "5", "8", None, None], "+ 3")`, prompt "Start at 2. Add 3. …" (keep rest of prompt wording), a "11, 14. E, O, E, O, E: odd and even alternate."; exit[1] -> `two(["4", "8", None, None, None], "+ 4", lab="units")`, prompt "Start at 4. Add 4. …", a "12, 16, 20. Units 4, 8, 2, 6, 0: then they repeat." Exit _gd: watch “Is 4 odd?” -> “Is 5 even?”; reveals "Finds 2, 6, 0, 4, 8." -> "Finds 4, 8, 2, 6, 0." Update guide "Exit" bullets to match.
3. wedo[1] watch -> "Writing O for 22. Response: “22 ends in 2: even.”"
4. Guide "Exit" show call repeats youdo[7]. Change to `“Start at 5, add 2. Will you ever get an even number?” (No.)`

## g4_extend_growing_shape_patterns.py
1. ido[0] notes "Draw step 4: the L with arms of 4 more" -> "Draw step 4: a column of 5 and a row of 5 sharing the corner square." (check against the shape: verify step 4 of the L really is that).
2. youdo[2] repeats ido[0]. Change to `P(SR("line", 3, a=3, b=0, s=20, draw_next=False), step_table([3, 6, 9, None], cw=60))`, a -> "Step 4: 12"; steps "1. Count steps 1 to 3: 3, 6, 9. 2. Find what is added: 3. 3. 9 + 3 = 12."; watch "Writing 11. Response: “Add 3 to 9.”" (check that the "line" shape and its a/b params exist and give 3, 6, 9).
