# Review: Grade 2 W07/W08 lessons (WRM Year 3 Autumn Block 2, Steps 14 to 20)

WRM files were read from the 'G2' key (block "02 Autumn Block 2 - Addition and subtraction", Year 3). The guide ids in every defs file match those files. Guide D, worksheet and exit ticket were compared for every step.

All answers were recomputed (warm-up, check, I Do, We Do, You Do, exit, and the watch-for error answers). Every svg was rendered to PNG and looked at (rev_G2/png/L1..L7-*.png).

Final checks: `import lessons`: no G2 file skipped. check_new: all 7 OK. audit: problems missing something: 0.

## Shared helper (defs/_w07_g2.py)
- Found: `side()` dropped `data-write` (side_by_side strips each part's root tag), so 20+ write-in pictures (chart + column) were not marked as write-in. Fixed: `side()` marks the new root when any part is write-in.
- Found: write-in column methods had no room for the student's own exchange marks (no space above the top digits to cross out and write the new digit; no row under the answer for the small 1), although the guide tells students to do exactly that. Fixed: `colm()` with an answer to work out now leaves a 30 px strip above the top row (subtraction) or a blank row under the answer (addition).
- Found: write-in place value charts (`pvc(write=True)`, e.g. 400 − 26) were one row high, too short to draw 10 new tens or ones. Fixed: minimum row height 104 px for write-in charts.

## L1 Add two numbers (across a 100), Step 14
- Found: "carry/carried" in student-facing text (student stem "I carry the hundred...", tell, steps, sheet stem "I add the carried hundred too", show call "What did we carry?"). Fixed: "new hundred", "small 1", "exchange"; added "Carry the 1: say exchange" to Avoid (matches L4).
- Found: ELL frame used "Her" for Noora. Fixed: "Noora's turn 2 score".
- Fidelity, progression, exit (= Guide D exit), warm-up: OK.

## L2 Subtract two numbers (across a 10), Step 15
- No errors found. All items stay across a 10 (Guide D Avoid). Exit = Guide D exit.
- Note: both tally warm-up items have the slide text "How many tally marks?" (the pictures differ, so they are not real repeats).

## L3 Subtract two numbers (across a 100), Step 16
- No errors found. No top number with 0 tens (Guide D Avoid). Exit uses new numbers of the Guide D type (the Guide D items 326 − 134 and 531 − 252 are the I Do).

## L4 Add 2-digit and 3-digit numbers, Step 17
- Found: You Do ★★ (436 + 85) watch line said 511 comes from the second small 1 not added; it comes from the first. Fixed.
- Found: Multiply warm row (10 × 8; 5 boxes of 5) was a near-copy of L3's row the same week (10 × 6; 4 bags of 5). Fixed: 2 × 9 / share 16 pencils between 2 (Grade 1 W31-32 skills).
- Found: ★★★ digit cards has two correct answers (83 or 85) but read as one. Fixed: prompt says "Find one number that works"; key says either is correct.

## L5 Subtract a 2-digit number from a 3-digit number, Step 18
- Found: Avoid did not name WRM's flagged biggest error (exchanging 1 hundred straight for 10 ones). Fixed.
- Rest OK. Exit uses new numbers of the Guide D type (Guide D items are the I Do).

## L6 Complements to 100, Step 19
- Found: the show call (complement of 36 is 64) came just before the exit (46 + ___ = 100), where 64 is the listed wrong answer. That could prime the error. Fixed: the Guide D show call (45 + 55, ones make a new ten, tens make 9 + 1).
- Found: Mass ★★ (3 bags of 1 kg) was not harder than its ★ partner. Fixed: rice 5 kg vs flour 2 kg, how much heavier (3 kg).
- Correctly has no grid paper: WRM says column addition is not the method here.

## L7 Estimate answers, Step 20
- Found: exit 492 + 39 key gave 490 + 40 = 530 first, but the lesson teaches 3-digit numbers to the close hundred and 2-digit numbers to the close ten (and WRM's own exit is 395 + 49 → 400 + 50). Fixed: the prompt now says "Change 492 to a close hundred. Change 39 to a close ten." Key: 500 + 40 = 540 (530 also accepted); exact 531. The guide Exit line was updated to match.
- Found: You Do tell "Look at the tens digit: is it 5 or more?" taught a rounding rule, against the guide's Avoid (use the number line). Fixed: "Find the halfway mark. Is the number past it?"
- Found: two warm items repeated others closely (Time ★ "1 hour after 11 o'clock" was like L1; Data ★ red/blue votes was like L5). Fixed: "How many minutes are in 1 hour?" / Juice 7, Milk 4, Water 9, how many in all (20).

## Checked and OK across all 7
- Warm-ups: 4 different strands each, none from NBT (the lesson domain). All are Grade 1 skills per pacing_G1 (×/÷ by 2, 5 and 10 at W29-33; fractions of amounts W17/W36; mass, capacity W34-35; time to 5 minutes W38; pictograms with a scale of 2 W38; money W26-29). G2 multiplication is W10+, so no Multiply row uses this year's work. No exact repeats across Grade 2.
- ★ items: each has a single exchange with small facts, and the first two have a picture scaffold. They suit the step. The 3-digit work itself is the WRM step.
- Grid paper: every plain multi-digit add/subtract (You Do, exit, check) gets a grid in sheet-draft.html; picture problems keep their own space.
- No em dashes, no pig words, US money, no "borrow" or "add a zero" in student text; no guessed pronouns left.

## For the teacher / coordinator to decide or check
1. At most 6 problems per sheet page is enforced by the Chrome page packer. With NOCHROME I could not see the real page breaks, so please check the sheets in the browser (the write-in pictures are now a little taller).
2. L7 lists CCSS 3.NBT.A.1 (Grade 3 rounding) beside 2.NBT.B.7, as the pacing does.
3. The Guide D PDFs themselves say "carry". The lessons now avoid it in student text, but the linked PDFs still say it.
4. Spelling follows the existing site lessons (litres, metres, pictogram, football, three quarters), not US forms.
