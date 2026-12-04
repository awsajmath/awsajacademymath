# Review of existing lessons: W10_K (Kindergarten, Weeks 10 to 13)

12 lessons. These are WRM Y1 Autumn Block 2, Steps 1 to 11 and 13 (Step 12 is not part of this set). For each lesson I read the Guide D and the answers, and the slides where I needed them. I rendered every problem with weasyprint and looked at each page.

Checks, all clean at the end:
- `import lessons` gives 171 lessons with no "skipped defs" line.
- `check_any.py` on all 12: OK.
- `audit.py` on all 12: "problems missing something: 0".

The main fault across the block was **repeated items**: the same bond or family appeared in I Do, We Do, You Do and the Exit, and often the show call repeated a You Do or Exit item. The second fault was **pictures that gave answers away**, such as a whole already printed in the model or one check answering another. There were also **guessed pronouns** (Mo "he", Kim and Sam "she"), **watch notes without a response line**, and **exact warm-up repeats** with neighbouring K lessons.

## Per lesson (week order)

### K_Introduce_parts_and_wholes (W10, Step 1)
- We Do 1, 3 and 4 and You Do 1, 2, 3 and 7 repeated each other and the exit (parts and wholes such as 3/4, 6/2). I gave each item different numbers:
  - throw 7 bean bags (3 and 4)
  - 4 apples, 4 pears and an empty hoop (8)
  - pets survey with a whole of 5
  - 6 red and 1 yellow
  - 2 dogs and 1 cat
  - 2 frogs on the log and 6 in the pond
  - Tiny 7 + 2 = 9
- The show call repeated an item. It is now: split 9 counters into 2 groups (4 and 5).
- The frogs row wrapped onto 2 lines; it now fits on one.
- All the related notes and `_gd` fields are updated. The exit is unchanged (Guide D).

### K_Part_whole_model (W10, Step 2)
- We Do 1 to 3 and You Do 1 and 3 to 7 repeated pairs with each other and with the exit. I re-numbered them (6, 5, 8, 6, 8, 9, 8, and whole 5 in 3 ways). The show call is now 6 and 3 make 9.
- The shape warm-up "Circle the triangle" was an exact repeat of K_1_more_1_less (same week). It now uses a different shape row.

### K_Write_number_sentences (W11, Step 3)
- I Do 2, We Do 3 and You Do 2, 4, 6 and 8 repeated sentences. They now use 7 = 5 + 2, 8 = 2 + 6, 4 + 1, 9 = 6 + 3, 6 = 5 + 1, and Tiny's false "2 + 5 = 8".
- In You Do 2 and 4 the model already showed the whole. The whole circle is now blank.
- Check 2 had no answer box; I added one.
- The square warm-up was an exact repeat (also used in K_Count_from_50_to_100). It now uses a new shape row.
- Watch notes now have a response line.

### K_Fact_families_addition_facts (W11, Step 4)
- Check 3, I Do 1 and 2, and You Do 2, 5, 6 and 8 repeated families. They now use:
  - 6 = 5 + 1
  - the bus story 4 + 1
  - 9 = 7 + 2
  - the family of 10 from 7 and 3
  - bar 4 and 4 (doubles)
  - Tiny 7 + 1
- 5 watch notes now have a response line.

### K_Number_bonds_within_10 (W11, Step 5)
- Check 2 and 3 gave the answer away. Check 1 now has an answer box, Check 2 has a blank whole, and Check 3 has a blank bar total.
- We Do 4 and You Do 1, 5 and 6 repeated bonds. They now use bonds to 5 and to 6 and new sets. The skip text matches.
- 7 watch notes now have a response line.

### K_Systematic_number_bonds_within_10 (W11, Step 6)
- All 8 You Do items and We Do 1 overlapped with each other and with the exit (the bonds to 5). They now use:
  - We Do 1: bonds to 8
  - You Do 1: bonds to 2
  - You Do 2: listing 9 + 0 and on
  - You Do 3: 0 + 7
  - You Do 4: the missing bond to 9
  - You Do 5: colour the bonds to 6
  - You Do 6: 2 + 7
  - You Do 7: Eva's bonds to 5 with 2 + 3 missing
  - You Do 8: all the bonds to 7
- The ladders are re-scaled back to their original width.
- The show call had a guessed "she". It is reworded to use Eva's name.
- 6 watch notes now have a response line.

### K_Number_bonds_to_10 (W12, Step 7)
- I Do 3 used the same frame as Exit 2 (6 and 4). It is now 7 + 3 and 3 + 7.
- We Do 2 was the same question as Exit 1 (missing part from 3). It is now the missing part from 2.
- You Do 1, 2, 4, 5 and 7 repeated other items. They now use:
  - 9 + 1
  - 0 + 10
  - bar 7 needs 3
  - bar 8 needs 2
  - Tiny's false "5 + 4 = 10"
- The show call was the same as Exit 2. It is now a frame with 2 red and 8 yellow.
- Check 1 has an answer box.
- 5 watch notes now have a response line.
- The circle warm-up was an exact repeat; it now uses a new shape row.

### K_Addition_add_together (W12, Step 8)
- I Do 2 (5 + 3) was the same as Exit 1. It is now 5 dogs and 1 cat. I kept the full-row point.
- We Do 2 (4 + 5 = 9) was the same as the parts in Exit 2. It is now 3 + 6 cars, still with one space empty.
- We Do 3 (5 + 2) was the same as I Do 1. It is now 6 + 1 sweets.
- You Do 2 (5 + 4) is now 5 + 5 balls, 2 full rows.
- You Do 6 (2 + 3) was the same as We Do 4. It is now Ron's 1 dog and 4 cats.
- You Do 7 (Tiny 4 + 3) was the same as You Do 1. It is now Tiny's "2 + 7 = 8".
- The You Do 1 answer now includes 4 + 3 = 7. Checks 1 and 2 have answer boxes.
- The triangle warm-up was an exact repeat; it now uses a new shape row.

### K_Addition_add_more (W12, Step 9)
- I Do 2 (2 + 4) was the same as You Do 1, which matches the worksheet. I Do 2 is now 3 + 3.
- I Do 3 (number line 5 + 3) was the same as Exit 2. It is now 4 + 2.
- We Do 3 (number line 6 + 2) was the same as Exit 1. It is now 7 + 3.
- You Do 2 (bus 5 + 3) was the same as Exit 2. It is now 5 + 2.
- Guessed pronouns were removed:
  - "Mo… He gets", "Ben gives him"
  - "Kim… Mum gives her… she has"
- Check 2 has an answer box.
- 4 watch notes now have a response line.

### K_Addition_problems (W13, Step 10)
- We Do 3 (6 + 4 pens) was the same as You Do 1. It is now 7 + 3.
- You Do 2 (4 + 3) was the same as I Do 2. It is now 6 + 1 marbles.
- You Do 3 is now Sam 3 + 4, and it no longer says "she".
- You Do 4 gave 5 + 3, the same as Exit 1. It now gives 4 + 4 = 8, and the worksheet answer of 8 is kept.
- You Do 6 (6 + 3) was the same as You Do 7. It is now Jo 7 + 2.
- You Do 8 is now 2 + 6 and 7 + 1.
- Pronouns removed: Mo "He", Kim "She" (3 places) and "her/his pets".
- The You Do 6 number line is now write-in (`data-write`).
- The show call (8 + 1 = 9 story) is unchanged.

### K_Find_a_part (W13, Step 11)
- You Do 8 (whole 9, part 6, other 3, True) was the same as the Guide D show call. It is now whole 9, part 2, "other part is 6", which is False (7).
- You Do 3 (3 + ? = 7) and You Do 7 (? + 3 = 7) were the same fact as Exit 2. They are now 6 + ? = 7 and Kim's "2 more than my number is 9".
- You Do 2 (whole 6, part 4) was the same as Check 1 and We Do 4. It is now part 3.
- Check 2 (9 = 5 + 4) gave Check 3's answer. The checks are now 2 + ? = 4, whole 6 from 5 and 1, and a whole of 8 from 4 and 4. The Check guide text is updated.
- The Learn picture was the Exit 1 model exactly (whole 5, part 2). It is now whole 4, part 3.
- The square warm-up was an exact repeat; it now uses a new shape row.

### K_Fact_families_the_eight_facts (W13, Step 13)
- Exit 1 said "The 4 add facts are done" but did not show them, and Guide D asks for all 8. It is now "The whole is 7. The parts are 2 and 5. Write all 8 facts." The Exit guide and `_gd` are updated.
- The 3·5·8 family appeared in Checks 1 and 2, You Do 2, You Do 3 and Exit 2. The checks are now 7·1·8, 10 = 8 + 2, and 7 take away 1. You Do 2 is now 8 = 6 + 2.
- You Do 1 (2·4·6) was the same as I Do 2. It is now 2·1·3.
- We Do 4 (3·4·7) was the same as We Do 3. It is now 1·8·9.
- You Do 8 (T-shirts 2·3·5) was the same family as I Do 1 (balloons). It is now 1 spotty and 3 plain (1·3·4).

## Defs files changed (all in lessons/_kit/defs/)
- k_introduce_parts_and_wholes.py
- k_part_whole_model.py
- k_write_number_sentences.py
- k_fact_families_addition_facts.py
- k_number_bonds_within_10.py
- k_systematic_number_bonds_within_10.py
- k_number_bonds_to_10.py (problems, guides and one warm-up only; the shared helpers at the top that other lessons import were not touched)
- k_addition_add_together.py
- k_addition_add_more.py
- k_addition_problems.py
- k_find_a_part.py
- k_fact_families_the_eight_facts.py

I changed no shared helpers (`_*.py`) and did not change lessons.py.

## For the teacher to decide
1. **Small bond sets force some repeats.** There are only 6 bonds to 10 and 3 bonds to 5. A bond can come back in a different model, for example {4,6} in the Number bonds to 10 tower, the sweets story and Exit 2. No item repeats exactly.
2. **Worksheet stories kept even where the fact is close to another item.** For example, the Step 13 sheep and cows (3·5·8) is the same family as Exit 2 (8 − 3 is not 3 − 8), but the exit tests a different idea.
3. **Learn examples.** In several lessons the Learn example is the same as I Do 1 (for example Kim 2 and Ron 4 in Addition problems). Learn is outside the repeat rule, so I left it.
4. **Systematic bonds warm-up.** The ★ item "0, 1, 2, ☐" may be too easy.
5. **Coins in Add more.** The You Do 4 coins and the I Do 1 pennies in Find a part are drawn as "1" coins, which reads as US pennies. Keep them, or label them "1¢".
6. **Same pictures in check and show call.** Add more Check 2 (4 red and 3 yellow) is the same frame as the Guide D show call (4 + 3). Checks are outside the rule; I left it.

## Facts worth saving (for the main session)
- Source: this review. Many older K lessons in Block 2 reused the same few bonds across I Do, We Do, You Do and the Exit, and the Guide D show call often equalled an item.
- Source: this review. `svg.shapes_row()` (circle, square, triangle) was used for several K low shape warm-ups, which made exact repeats. Varying the order with `wshapes(...)` avoids that.
