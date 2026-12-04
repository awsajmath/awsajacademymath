# Review of existing G5 lessons (W08 to W09): G5

Checked against BRIEF_W07.md, README, the WRM Guide D / slides / worksheets (Y6 Spr B3 S8, S9; Y6 Aut B2 S2; Y5 Aut B3 S3), pacing_G5 and the neighbouring G5 warm-ups. All answers recomputed. All pictures rendered (weasyprint + pdftoppm, under out_exG5/) and looked at.
Warm-ups: re-checked (4 different strands, none in the lesson's domain, earlier skills only, answers right, no exact repeats with neighbours). No changes needed.

## G5_Divide_by_a_decimal (custom, 5.NBT.B.7)
- We Do 2, You Do 1 and You Do 2: the tenths strips printed the group numbers (1, 2, ...), which gave the answer. Now a local `strip_q` drops the numbers and marks the picture as write-in (students number the groups). I Do strips keep them.
- You Do 6 tell said "A whole number × 10 gets a 0" (an "add a zero" rule). Now: the digit 6 moves one place left, 6 ones become 6 tens.
- "Avoid" said "Moving only the divisor's point"; I Do 3 note said "3.6 moving". Reworded to place value (digits move, the point stays).
- Show call (Ben 3 ÷ 0.5 = 1.5) repeated You Do 7. Now 4 ÷ 0.5 = 2 (answer 8).

## G5_Divide_decimals_by_integers (WRM Y6 Spr B3 S8)
- We Do 3 said "Add a zero to keep going", and its note, guide line and `_gd` point used "add a 0". Now "Exchange the tenths left over for hundredths" (2 tenths = 20 hundredths; 4.2 has 0 hundredths).
- We Do 1 picture showed 4.08 already shared into 4 groups (the answer). Now shows 4 ones and 8 hundredths for partners to share; note and tier2 updated.
- Guide D lesson stem "I know ___ ÷ ___ = ___, so I also know ___ ÷ ___ = ___." was missing. Now the Learn stem, in the Title, Sheet stems, learn_guide and I Do 1; the sharing stem is kept as the second stem.
- Show call (Jo 4.12 ÷ 2 = 2.6) repeated You Do 7. Now 2.4 or 2.04 for 6.12 ÷ 3. "Avoid" and the I Do watch line reworded (no "moving the point").

## G5_Multiply_decimals_by_decimals (custom, 5.NBT.B.7)
- Guessed pronouns: "he" (Max) and "she" (Ella). Now the names are used.
- Show call (Kim 0.3 × 0.2 = 0.6) repeated You Do 7. Now 0.4 × 0.2 = 0.8 (answer 0.08).
- Small wording fixes: We Do 1 watch ("6 rows instead of 6 columns"); I Do 3 tier2 ("slide the digits 2 places right").

## G5_Common_factors (WRM Y6 Aut B2 S2)
- I Do 3 taught the greatest common factor (Guide D: "Avoid requiring formal HCF, extension only"), and its pair 18 and 24 was the same as You Do 8. Now WRM slide 9: Tommy's number (Venn, overlap 1, 3, 5, 15 with 30, answer 45); guide route and `_gd` updated. The GCF stays only in ★★★ (You Do 7 now says "greatest (biggest)"). "Avoid" now says GCF is extension only.
- Check 1 "List all the factors of 24" was the same as Exit 1 (the Guide D exit). Check 1 is now the factors of 16; guide Check list and `_gd` updated.
- You Do 2 Venn used 6 and 9 again (You Do 1). Now 8 and 10 (1, 2, 4, 5, 8, 10).
- You Do 3 "Is 4 a common factor of 12 and 20?" used the We Do 2 pair. Now 32 and 44.
- We Do 3: "She" (Alex) removed. "How many bags?" had two answers (1 or 5), so now "(More than 1 bag.)".
- Show call (12 and 8 Venn) repeated I Do 2. Now 18 and 12 with 9 wrongly in the middle.

## G5_Factors (WRM Y5 Aut B3 S3)
- You Do 1: the array was labelled "2 × 8", which was the answer. Now no label.
- We Do 4 (Tiny: 0.5 × 22 = 11) was the same as Exit 2 (Guide D exit: is 0.5 a factor of 11?). Now Tiny: 2.5 × 6 = 15; guide We Do line and `_gd` updated.
- You Do 3: the guide's watch line names 60, but 60 was not in the list. Added 60 (as WRM Q5a). The answer is the same.
- You Do 8: "her number" changed to "Eva's number".

## G5_Multiply_and_divide_decimals_in_context (WRM Y6 Spr B3 S9)
- Guessed pronouns: Ron "He", Sam "She", Huan "He". Now names only.
- You Do 4 ($23.40 ÷ 5) was the same calculation as Shop A in You Do 6. Now 4 cans for $19.80 (answer $4.95); `_gd` updated.
- Guide D stems ("When the whole is unknown, I multiply. When the parts are unknown, I divide.") were missing. Now the Learn stem, Title, Sheet stems and learn_guide.
- Show call (car wash $4.2) repeated I Do 2. Now $18.60 ÷ 3 written as $6.2.
- Exit 1 says "Draw the bar" but had no room to draw. Added a drawbox.

## Files changed (defs only)
lessons/_kit/defs/g5_divide_by_a_decimal.py, g5_divide_decimals_by_integers.py, g5_multiply_decimals_by_decimals.py, g5_common_factors.py, g5_factors.py, g5_multiply_and_divide_decimals_in_context.py

Checks: lessons load (165, no skipped defs); check_any: all 6 OK; audit: problems missing something: 0.

## For the teacher to decide
- Multiply and divide decimals in context: WRM slide 13 (Mo jumps ¾ of 4.6 m) is not in the lesson. Fraction of an amount comes later in the Grade 5 pacing (W18), so it was left out on purpose.
- Common factors: CCSS lists 6.NS.B.4 (GCF), but Guide D treats GCF as extension. It is now only in the two ★★★ items. Should GCF be taught in the I Do?
- Divide decimals by integers We Do 3 still shows 4.2 written as 4.20 in the short division. It is explained as "0 hundredths", not as "add a zero". Is that OK with you?
