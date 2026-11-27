# Off-grade audit: above-grade material to Enrichment (27 Nov 2026, branch offgrade)

Tim (27 Nov): "all off grade level material must be moved into enrichment and cannot be tested." Off grade = above the grade's CCSS; below-grade review (warm-ups one grade lower, review lessons) is fine. PK uses the Kindergarten CCSS as its standards (the site codes every PK lesson with K codes): K content in PK is fine; nothing in PK is above K.

## How the audit was done
- All 935 lessons (lessons/_kit LESSONS): each def's ccss, the site's own CCSS codes for every calendar step (window.PACING, which already flags 293 step occurrences "ENRICHMENT · GRADE n"), the Units tab (CURRICULUM), coverage.json (the school's domain exams) and the content itself (objective, every problem, the numbers, the vocabulary), compared with the CCSS of the grade. Rules applied: decimals G4 tenths/hundredths, G5 thousandths, none in K-3 (already enforced by check_decimals.py); no percent K-5; no negative numbers K-5; Roman numerals are not CCSS; circle parts G7; pie charts not CCSS; volume G5.
- Whole-lesson above grade -> L["enrichment"] = "Beyond the Grade N CCSS: ..." (the real standard named) in the def, then `patch_site_enrich.py ../../index.html` (all tracks, Units tab, support pills, White Rose papers, window.ENRICH) and render_site.py (ENRICHMENT badge). Freed calendar slots take on-grade review lessons (enrich_review.json): the first lesson of the list that the same track taught BEFORE that week, same CCSS domain first; a track repeats a review lesson only when the list runs out (marked "repeat" below).
- A lesson copied into a LOWER grade (calendar step or support pill) leaves that grade too when its content is above it (G5 Negative numbers out of the G3 and G4 calendars; G1 multiplication lessons as G2 support pills); a lesson copied UP to a grade where it is on-grade stays (G1 money lessons as G2 support, G1 Doubling and halving on the G2 calendar).
- Mixed lessons (on-grade core, some above-grade items) -> each above-grade item replaced by an on-grade item of the same type, with its answer, slide text, guide, visual/concrete support card and tools.

## Counts

| Grade | Moved to Enrichment | Mixed lessons fixed | Uncertain (kept, for Tim) |
|---|---|---|---|
| PK | 0 | 0 | 0 |
| K | 33 | 2 | 10 |
| G1 | 54 | 19 | 10 |
| G2 | 56 | 7 | 6 |
| G3 | 54 | 7 | 7 |
| G4 | 20 | 3 | 3 |
| G5 | 33 | 6 | 5 |
| **All** | **250** (+4 G5 already: pie charts x3, Circles) | **44** | **41** |

## 1. Lessons moved to Enrichment

Slot column: the week and track (S standard, P priority, I intervention) each calendar slot was in, and the review lesson that now fills it.

### Kindergarten

| Lesson | Real standard | Why | Calendar slot -> review lesson |
|---|---|---|---|
| Count in 2s `K_Count_in_2s` | 2.OA.C.3 | Counting in 2s is Grade 2 (even numbers, 2.OA.C.3); Kindergarten counts by 1s and 10s only (K.CC.A.1). | W31 S: Addition - add more<br>W30 P: Addition - add more |
| Count in 5s `K_Count_in_5s` | 2.NBT.A.2 | Skip-counting by 5s is Grade 2 (2.NBT.A.2); Kindergarten counts by 1s and 10s only (K.CC.A.1). | W32 S: Understand 10<br>W32 P: Understand 10 |
| Recognise equal groups `K_Recognise_equal_groups` | 3.OA.A.1 | Equal groups are the start of multiplication (2.OA.C.4, 3.OA.A.1); not in the Kindergarten CCSS. | W32 S: Addition problems<br>W32 P: Addition problems<br>W35 I: Addition - add together |
| Add equal groups `K_Add_equal_groups` | 2.OA.C.4 | Adding equal groups (repeated addition) is Grade 2 (2.OA.C.4). | W32 S: Find a part |
| Make arrays `K_Make_arrays` | 2.OA.C.4 | Arrays are Grade 2 (2.OA.C.4). | W32 S: Subtraction - find a part |
| Make equal groups - grouping `K_Make_equal_groups_grouping` | 3.OA.A.2 | Grouping into equal groups is division (3.OA.A.2). | W33 S: Subtraction - take away (How many left ) |
| Make equal groups - sharing `K_Make_equal_groups_sharing` | 3.OA.A.2 | Sharing equally is division (3.OA.A.2). | W33 S: Subtraction - take away cross out (How many left ) |
| Recognize a half of an object or a shape `K_Recognise_a_half_of_an_object_or_a_shape` | 1.G.A.3 | Halves of shapes are Grade 1 (1.G.A.3). | W33 S: Describe position - above and below<br>W33 P: Describe position - above and below |
| Find a half of an object or a shape `K_Find_a_half_of_an_object_or_a_shape` | 1.G.A.3 | Halves of shapes are Grade 1 (1.G.A.3). | W33 S: Describe position - forwards and backwards<br>W33 P: Describe position - forwards and backwards |
| Recognise a half of a quantity `K_Recognise_a_half_of_a_quantity` | 1.G.A.3 | Halves are Grade 1 (1.G.A.3, shapes only); a half of a set of objects is later still (3.NF). | W34 S: Describe position - left and right |
| Find a half of a quantity `K_Find_a_half_of_a_quantity` | 1.G.A.3 | Halves are Grade 1 (1.G.A.3, shapes only); a half of a set of objects is later still (3.NF). | W34 S: Sort 3D shapes |
| Recognise a quarter of an object or a shape `K_Recognise_a_quarter_of_an_object_or_a_shape` | 1.G.A.3 | Quarters of shapes are Grade 1 (1.G.A.3). | W34 S: Recognise and name 3D shapes<br>W34 P: Describe position - left and right |
| Find a quarter of an object or a shape `K_Find_a_quarter_of_an_object_or_a_shape` | 1.G.A.3 | Quarters of shapes are Grade 1 (1.G.A.3). | W35 S: Patterns with 2D and 3D shapes<br>W34 P: Recognise and name 3D shapes |
| Recognise a quarter of a quantity `K_Recognise_a_quarter_of_a_quantity` | 1.G.A.3 | Quarters are Grade 1 (1.G.A.3, shapes only); a quarter of a set of objects is later still (3.NF). | W35 S: Sort 2D shapes |
| Find a quarter of a quantity `K_Find_a_quarter_of_a_quantity` | 1.G.A.3 | Quarters are Grade 1 (1.G.A.3, shapes only); a quarter of a set of objects is later still (3.NF). | W35 S: Count objects from a larger group |
| Compare numbers with the same number of tens `K_Compare_numbers_with_the_same_number_of_tens` | 1.NBT.B.3 | Comparing 2-digit numbers by tens and ones is Grade 1 (1.NBT.B.3); Kindergarten compares numbers to 10 (K.CC.C.7). | W35 S: Understand 11, 12 and 13<br>W35 P: Understand 11, 12 and 13 |
| Compare any two numbers `K_Compare_any_two_numbers` | 1.NBT.B.3 | Comparing 2-digit numbers is Grade 1 (1.NBT.B.3); Kindergarten compares numbers to 10 (K.CC.C.7). | W36 S: Understand 14, 15 and 16<br>W35 P: Understand 14, 15 and 16 |
| Unitising `K_Unitising` | 2.MD.C.8 | Coin values and counting in their value are money, Grade 2 (2.MD.C.8). | W36 S: Heavier and lighter<br>W36 P: Heavier and lighter |
| Recognize coins (dirhams) `K_Recognise_coins` | 2.MD.C.8 | Money is Grade 2 (2.MD.C.8); not in the Kindergarten CCSS. | W36 S: Measure mass<br>W36 P: Measure mass |
| Recognise notes (QR riyals) `K_Recognise_notes` | 2.MD.C.8 | Money is Grade 2 (2.MD.C.8); not in the Kindergarten CCSS. | W36 S: Compare mass |
| Count in coins (dirhams) `K_Count_in_coins` | 2.MD.C.8 | Counting money in 5s and 10s is Grade 2 (2.MD.C.8, 2.NBT.A.2). | W37 S: Represent objects<br>W37 P: Count objects from a larger group<br>W36 I: Count objects from a larger group |
| Hours, minutes and seconds `K_Hours_minutes_and_seconds` | 1.MD.B.3 | Telling and measuring time is Grade 1 (1.MD.B.3); minutes and seconds as units are later (3.MD.A.1, 4.MD.A.1). | W38 S: Full and empty |
| Tell the time to the hour `K_Tell_the_time_to_the_hour` | 1.MD.B.3 | Telling time to the hour is Grade 1 (1.MD.B.3). | W38 S: Measure capacity<br>W38 P: Compare mass |
| Tell the time to the half hour `K_Tell_the_time_to_the_half_hour` | 1.MD.B.3 | Telling time to the half hour is Grade 1 (1.MD.B.3). | W38 S: Compare capacity |
| Add by counting on within 20 `K_Add_by_counting_on_within_20` | 1.OA.C.5 | Adding within 20 by counting on is Grade 1 (1.OA.C.5, 1.OA.C.6); Kindergarten adds within 10 (K.OA.A.2). | W15 S: Introduce parts and wholes<br>W17 P: Introduce parts and wholes<br>W17 I: Part-whole model |
| Add ones using number bonds `K_Add_ones_using_number_bonds` | 1.OA.C.6 | Adding to a teen number (16 + 2) is Grade 1 (1.OA.C.6); Kindergarten adds within 10. | W30 S: Write number sentences<br>W30 P: Write number sentences<br>W30 I: Systematic number bonds within 10 |
| Subtract ones using number bonds `K_Subtract_ones_using_number_bonds` | 1.OA.C.6 | Subtracting from a teen number is Grade 1 (1.OA.C.6); Kindergarten subtracts within 10. | W31 S: Number bonds to 10<br>W31 P: Number bonds to 10<br>W33 I: Addition - add more |
| Find and make number bonds to 20 `K_Find_and_make_number_bonds_to_20` | 1.OA.C.6 | Number bonds to 20 are Grade 1 (1.OA.C.6); Kindergarten makes 10 (K.OA.A.4). | W31 S: Addition - add together<br>W31 P: Addition - add together<br>W32 I: Write number sentences |
| Related facts `K_Related_facts` | 1.OA.B.4 | Related facts with teen numbers (10 + 4 = 14, 14 - 10 = 4) are Grade 1 (1.OA.B.3, 1.OA.B.4, 1.OA.C.6). | W17 S: Systematic number bonds within 10<br>W18 P: Systematic number bonds within 10 |
| Near doubles `K_Near_doubles` | 1.OA.C.6 | Near doubles (5 + 6, 7 + 8) is a Grade 1 strategy within 20 (1.OA.C.6); Kindergarten adds within 10. | W16 S: Part-whole model<br>W17 P: Part-whole model |
| Subtraction - counting back `K_Subtraction_counting_back` | 1.OA.C.5 | Subtracting by counting back, within 20 (15 - 4), is Grade 1 (1.OA.C.5, 1.OA.C.6); Kindergarten subtracts within 10. | W16 S: Number bonds within 10<br>W18 P: Number bonds within 10<br>W18 I: Number bonds within 10 |
| Measure length in centimetres `K_Measure_length_in_centimetres` | 2.MD.A.1 | Measuring with a ruler in centimetres is Grade 2 (2.MD.A.1); Kindergarten describes and directly compares lengths (K.MD.A.1-2). | W22 S: Count objects<br>W22 P: Count objects |
| Measure length using objects `K_Measure_length_using_objects` | 1.MD.A.2 | Measuring with length units (cubes, clips) is Grade 1 (1.MD.A.2); Kindergarten compares lengths directly (K.MD.A.2). | W22 S: Sort objects<br>W22 P: Sort objects<br>W22 I: Count objects |

### Grade 1

| Lesson | Real standard | Why | Calendar slot -> review lesson |
|---|---|---|---|
| Count money - dirhams `G1_Count_money_pence` | 2.MD.C.8 | Money is Grade 2 (2.MD.C.8); not in the Grade 1 CCSS. | W26 S: Compare mass<br>W26 P: Compare mass |
| Count money - riyals (notes and coins) `G1_Count_money_pounds` | 2.MD.C.8 | Money is Grade 2 (2.MD.C.8); not in the Grade 1 CCSS. | W26 S: O'clock and half past |
| Count money - riyals and dirhams `G1_Count_money_pounds_and_pence` | 2.MD.C.8 | Money is Grade 2 (2.MD.C.8); not in the Grade 1 CCSS. | W26 S: Make tally charts<br>W26 P: O'clock and half past |
| Make the same amount (riyals and dirhams) `G1_Make_the_same_amount` | 2.MD.C.8 | Money is Grade 2 (2.MD.C.8); not in the Grade 1 CCSS. | W26 S: Tables<br>W26 P: Make tally charts |
| Calculate with money `G1_Calculate_with_money` | 2.MD.C.8 | Money word problems are Grade 2 (2.MD.C.8). | W27 S: Add by making 10<br>W27 P: Tables |
| Choose notes and coins `G1_Choose_notes_and_coins` | 2.MD.C.8 | Money is Grade 2 (2.MD.C.8); not in the Grade 1 CCSS. | W27 S: Use a place value chart |
| Count money - notes and coins (riyals and dirhams) `G1_Count_money_notes_and_coins` | 2.MD.C.8 | Money is Grade 2 (2.MD.C.8); not in the Grade 1 CCSS. | W28 S: Recognise 2D and 3D shapes |
| Make a riyal `G1_Make_a_pound` | 2.MD.C.8 | Money is Grade 2 (2.MD.C.8); not in the Grade 1 CCSS. | W28 S: Add three 1-digit numbers |
| Two-step problems (riyals and dirhams) `G1_Two_step_problems` | 2.OA.A.1 | Two-step word problems are Grade 2 (2.OA.A.1), here with money (2.MD.C.8). | W29 S: Subtract across 10<br>W28 P: Add three 1-digit numbers |
| Compare amounts of money `G1_Compare_amounts_of_money` | 2.MD.C.8 | Money is Grade 2 (2.MD.C.8); not in the Grade 1 CCSS. | W28 S: Flexibly partition numbers to 100<br>W27 P: Use a place value chart<br>W29 I: Compare mass |
| Find change (riyals and dirhams) `G1_Find_change` | 2.MD.C.8 | Giving change is money, Grade 2 (2.MD.C.8). | W28 S: Compare number sentences<br>W28 P: Add by making 10<br>W35 I: O'clock and half past |
| Recognise equal groups `G1_Recognise_equal_groups` | 2.OA.C.4 | Equal groups are the start of multiplication (2.OA.C.4, 3.OA.A.1); not in the Grade 1 CCSS. | W29 S: Add across a 10<br>W28 P: Compare number sentences |
| Make equal groups `G1_Make_equal_groups` | 2.OA.C.4 | Equal groups are the start of multiplication (2.OA.C.4, 3.OA.A.1); not in the Grade 1 CCSS. | W29 S: Add to the next 10<br>W29 P: Subtract across 10 |
| Add equal groups `G1_Add_equal_groups` | 2.OA.C.4 | Repeated addition of equal groups is Grade 2 (2.OA.C.4). | W29 S: Bonds to 100 (tens)<br>W29 P: Add across a 10 |
| Introduce the multiplication symbol `G1_Introduce_the_multiplication_symbol` | 3.OA.A.1 | The multiplication sign and products are Grade 3 (3.OA.A.1). | W30 S: Mixed addition and subtraction<br>W30 P: Add to the next 10 |
| Multiplication sentences `G1_Multiplication_sentences` | 3.OA.A.1 | Multiplication sentences are Grade 3 (3.OA.A.1). | W30 S: Equal and unequal parts<br>W30 P: Bonds to 100 (tens) |
| Use arrays `G1_Use_arrays` | 2.OA.C.4 | Arrays are Grade 2 (2.OA.C.4). | W30 S: Compare numbers<br>W30 P: Mixed addition and subtraction |
| Make equal groups – grouping `G1_Make_equal_groups_grouping` | 3.OA.A.2 | Grouping is division (3.OA.A.2). | W31 S: Introduction to parts and whole<br>W31 P: Make patterns with 2D and 3D shapes |
| Make equal groups – sharing `G1_Make_equal_groups_sharing` | 3.OA.A.2 | Sharing equally is division (3.OA.A.2). | W31 S: Compare objects<br>W31 P: Recognise 2D and 3D shapes |
| The 2 times-table `G1_The_2_times_table` | 3.OA.C.7 | Times tables are Grade 3 (3.OA.C.7). | W31 S: Recognise a half<br>W31 P: Flexibly partition numbers to 100 |
| The 5 times-table `G1_The_5_times_table` | 3.OA.C.7 | Times tables are Grade 3 (3.OA.C.7). | W31 S: Count in 3s<br>W32 P: Compare numbers |
| The 10 times-table `G1_The_10_times_table` | 3.OA.C.7 | Times tables are Grade 3 (3.OA.C.7). | W32 S: Order objects and numbers<br>W32 P: Count in 3s |
| The 5 and 10 times-tables `G1_The_5_and_10_times_tables` | 3.OA.C.7 | Times tables are Grade 3 (3.OA.C.7). | W32 S: 10 more, 10 less<br>W32 P: Order objects and numbers |
| Divide by 2 `G1_Divide_by_2` | 3.OA.A.2 | Division is Grade 3 (3.OA.A.2, 3.OA.C.7). | W32 S: Find a half<br>W33 P: Equal and unequal parts |
| Divide by 5 `G1_Divide_by_5` | 3.OA.A.2 | Division is Grade 3 (3.OA.A.2, 3.OA.C.7). | W33 S: Recognise a quarter<br>W34 P: Find a half |
| Divide by 10 `G1_Divide_by_10` | 3.OA.A.2 | Division is Grade 3 (3.OA.A.2, 3.OA.C.7). | W33 S: Find the whole<br>W34 P: Recognise a half |
| Odd and even numbers `G1_Odd_and_even_numbers` | 2.OA.C.3 | Odd and even numbers are Grade 2 (2.OA.C.3). | W33 S: Find a quarter<br>W34 P: Introduction to parts and whole |
| Four operations with lengths and heights `G1_Four_operations_with_lengths_and_heights` | 2.MD.B.5 | Word problems with lengths in standard units are Grade 2 (2.MD.B.5). | W33 S: Language of position<br>W35 P: Find a quarter |
| Measure in centimetres `G1_Measure_in_centimetres` | 2.MD.A.1 | Measuring with a ruler in centimetres is Grade 2 (2.MD.A.1); Grade 1 measures with non-standard units laid end to end (1.MD.A.2). | W20 S: Fact families - addition and subtraction bonds within 20<br>W20 P: Sort 3D shapes<br>W20 I: Fact families - addition and subtraction bonds within 20 |
| Measure in meters `G1_Measure_in_metres` | 2.MD.A.1 | Measuring in metres is Grade 2 (2.MD.A.1); Grade 1 measures with non-standard units (1.MD.A.2). | W21 S: Make patterns with 2D and 3D shapes<br>W21 P: Fact families - addition and subtraction bonds within 20<br>W21 I: Partition numbers to 100 |
| Measure in grams `G1_Measure_in_grams` | 3.MD.A.2 | Measuring mass in grams is Grade 3 (3.MD.A.2). | W34 S: Recognise three quarters<br>W35 P: Find the whole |
| Measure in kilograms `G1_Measure_in_kilograms` | 3.MD.A.2 | Measuring mass in kilograms is Grade 3 (3.MD.A.2). | W34 S: Add and subtract 10s |
| Four operations with mass `G1_Four_operations_with_mass` | 3.MD.A.2 | Word problems with masses are Grade 3 (3.MD.A.2). | W34 S: Describe movement |
| Measure in litres `G1_Measure_in_litres` | 3.MD.A.2 | Measuring volume in litres is Grade 3 (3.MD.A.2). | W34 S: Add two 2-digit numbers (across a 10)<br>W35 P: Recognise a quarter |
| Measure in millilitres `G1_Measure_in_millilitres` | 3.MD.A.2 | Measuring volume in millilitres is Grade 3 (3.MD.A.2). | W35 S: Describe movement and turns |
| Four operations with volume and capacity `G1_Four_operations_with_volume_and_capacity` | 3.MD.A.2 | Word problems with liquid volumes are Grade 3 (3.MD.A.2). | W35 S: Add two 2-digit numbers (not across a 10) |
| Recognise a third `G1_Recognise_a_third` | 2.G.A.3 | Thirds are Grade 2 (2.G.A.3); Grade 1 has halves and fourths (1.G.A.3). | W36 S: Shape patterns with turns<br>W36 P: Language of position |
| Find a third `G1_Find_a_third` | 2.G.A.3 | Thirds are Grade 2 (2.G.A.3); Grade 1 has halves and fourths (1.G.A.3). | W36 S: Sort 2D shapes (repeat)<br>W36 P: Recognise three quarters |
| Non-unit fractions `G1_Non_unit_fractions` | 3.NF.A.1 | Non-unit fractions are Grade 3 (3.NF.A.1). | W36 S: Add and subtract 1s (repeat)<br>W36 P: 10 more, 10 less |
| Find three-quarters `G1_Find_three_quarters` | 3.NF.A.1 | Three quarters (a non-unit fraction) is Grade 3 (3.NF.A.1); Grade 1 names halves and quarters of shapes (1.G.A.3). | W36 S: Count objects to 100 by making 10s (repeat)<br>W37 P: Add and subtract 10s |
| Count in fractions up to a whole `G1_Count_in_fractions_up_to_a_whole` | 3.NF.A.1 | Counting in fractions is Grade 3 (3.NF.A.1, 3.NF.A.2). | W37 S: Compare mass (repeat)<br>W37 P: Describe movement |
| Recognize the equivalence of a half and two quarters `G1_Recognise_the_equivalence_of_a_half_and_two_quarters` | 3.NF.A.3 | Equivalent fractions (1 half = 2 quarters) are Grade 3 (3.NF.A.3b). | W18 S: Sort 3D shapes<br>W19 P: Sort 2D shapes<br>W19 I: Sort 2D shapes |
| Quarter past and quarter to `G1_Quarter_past_and_quarter_to` | 2.MD.C.7 | Quarter past and quarter to are Grade 2 (2.MD.C.7); Grade 1 tells time to the hour and half hour (1.MD.B.3). | W37 S: O'clock and half past (repeat)<br>W37 P: Add two 2-digit numbers (across a 10) |
| Tell time past the hour `G1_Tell_time_past_the_hour` | 2.MD.C.7 | Time to 5 minutes past the hour is Grade 2 (2.MD.C.7). | W37 S: Make tally charts (repeat)<br>W38 P: Add two 2-digit numbers (not across a 10) |
| Tell time to the hour `G1_Tell_time_to_the_hour` | 2.MD.C.7 | Minutes to the hour (20 minutes to 7) is Grade 2 (2.MD.C.7). | W37 S: Tables (repeat)<br>W38 P: Compare objects |
| Tell the time to 5 minutes `G1_Tell_the_time_to_5_minutes` | 2.MD.C.7 | Time to 5 minutes is Grade 2 (2.MD.C.7). | W38 S: Bonds to 10 (repeat)<br>W38 P: Describe movement and turns |
| Draw pictograms (2, 5 and 10) `G1_Draw_pictograms_2_5_and_10` | 3.MD.B.3 | Scaled picture graphs (1 symbol = 2, 5 or 10) are Grade 3 (3.MD.B.3). | W38 S: Sort 3D shapes (repeat) |
| Interpret pictograms (2, 5 and 10) `G1_Interpret_pictograms_2_5_and_10` | 3.MD.B.3 | Scaled picture graphs (1 symbol = 2, 5 or 10) are Grade 3 (3.MD.B.3). | W38 S: Fact families - addition and subtraction bonds within 20 (repeat) |
| Lines of symmetry on shapes `G1_Lines_of_symmetry_on_shapes` | 4.G.A.3 | Lines of symmetry are Grade 4 (4.G.A.3). | W13 S: Bonds to 10<br>W13 P: Bonds to 10<br>W13 I: Bonds to 10 |
| Use lines of symmetry to complete shapes `G1_Use_lines_of_symmetry_to_complete_shapes` | 4.G.A.3 | Lines of symmetry are Grade 4 (4.G.A.3). | W15 S: Sort 2D shapes |
| Subtract from a 10 `G1_Subtract_from_a_10` | 2.NBT.B.5 | Subtracting a 1-digit number from 30, 50, 80 (80 - 4) is subtraction within 100, Grade 2 (2.NBT.B.5); Grade 1 subtracts within 20 and multiples of 10 (1.OA.C.6, 1.NBT.C.6). | W10 S: Add and subtract 1s<br>W10 P: Add and subtract 1s |
| Subtract a 1-digit number from a 2-digit number (across a 10) `G1_Subtract_1digit_from_2digit_across_10` | 2.NBT.B.5 | Subtracting a 1-digit number from a 2-digit number (45 - 8) is Grade 2 (2.NBT.B.5). | W10 S: Count objects to 100 by making 10s<br>W10 P: Count objects to 100 by making 10s |
| Subtract two 2-digit numbers (not across a 10) `G1_Subtract_two_2digit_not_across_10` | 2.NBT.B.5 | Subtracting two 2-digit numbers is Grade 2 (2.NBT.B.5); Grade 1 subtracts multiples of 10 only (1.NBT.C.6). | W11 S: Numbers to 20<br>W12 P: Numbers to 20<br>W11 I: Count objects to 100 by making 10s |
| Subtract two 2-digit numbers (across a 10) `G1_Subtract_two_2digit_across_10` | 2.NBT.B.5 | Subtracting two 2-digit numbers is Grade 2 (2.NBT.B.5); Grade 1 subtracts multiples of 10 only (1.NBT.C.6). | W11 S: Partition numbers to 100<br>W12 P: Partition numbers to 100<br>W12 I: Numbers to 20 |

### Grade 2

| Lesson | Real standard | Why | Calendar slot -> review lesson |
|---|---|---|---|
| Sharing and grouping `G2_Sharing_and_grouping` | 3.OA.A.2 | Division (sharing and grouping) is Grade 3 (3.OA.A.2). | W30 S: Multiples of 5 and 10<br>W30 P: Multiples of 2 |
| Divide by 3 `G2_Divide_by_3` | 3.OA.A.2 | Division is Grade 3 (3.OA.A.2, 3.OA.C.7). | W31 S: Draw polygons<br>W30 P: Multiples of 5 and 10 |
| Divide by 4 `G2_Divide_by_4` | 3.OA.A.2 | Division is Grade 3 (3.OA.A.2, 3.OA.C.7). | W31 S: Find 1, 10 or 100 more or less |
| Divide by 8 `G2_Divide_by_8` | 3.OA.A.2 | Division is Grade 3 (3.OA.A.2, 3.OA.C.7). | W31 S: Hundreds, tens and ones |
| Multiply by 8 `G2_Multiply_by_8` | 3.OA.C.7 | The 8 times table is Grade 3 (3.OA.C.7). | W31 S: Flexible partitioning of numbers to 1,000<br>W31 P: Represent numbers to 1,000 |
| The 8 times-table `G2_The_8_times_table` | 3.OA.C.7 | The 8 times table is Grade 3 (3.OA.C.7). | W31 S: Partition numbers to 1,000<br>W31 P: Recognise and describe 3D shapes |
| The 2, 4 and 8 times-tables `G2_The_2_4_and_8_times_tables` | 3.OA.C.7 | Times tables are Grade 3 (3.OA.B.5, 3.OA.C.7). | W32 S: Compare numbers to 1,000 |
| Related calculations `G2_Related_calculations` | 3.NBT.A.3 | Multiplying by multiples of 10 (3 x 40) is Grade 3 (3.NBT.A.3). | W32 S: Count in 50s<br>W31 P: Represent numbers to 100 |
| Multiply a 2-digit number by a 1-digit number - no exchange `G2_Multiply_a_2digit_number_by_a_1digit_number_no_exchange` | 4.NBT.B.5 | 2-digit x 1-digit multiplication is Grade 4 (4.NBT.B.5). | W32 S: Order numbers to 1,000<br>W32 P: Find 1, 10 or 100 more or less |
| Multiply a 2-digit number by a 1-digit number - with exchange `G2_Multiply_a_2digit_number_by_a_1digit_number_with_exchange` | 4.NBT.B.5 | 2-digit x 1-digit multiplication is Grade 4 (4.NBT.B.5). | W32 S: Add and subtract 100s<br>W32 P: Flexible partitioning of numbers to 1,000 |
| Link multiplication and division `G2_Link_multiplication_and_division` | 3.OA.B.6 | Division as an unknown-factor problem is Grade 3 (3.OA.B.6). | W33 S: Add money (riyals and dirhams)<br>W32 P: Draw polygons |
| Divide a 2-digit number by a 1-digit number - no exchange `G2_Divide_2digit_by_1digit_no_exchange` | 4.NBT.B.6 | 2-digit ÷ 1-digit is Grade 3-4 (3.OA.C.7, 4.NBT.B.6). | W33 S: Add and subtract 10s<br>W33 P: Hundreds, tens and ones |
| Divide a 2-digit number by a 1-digit number - flexible partitioning `G2_Divide_2digit_by_1digit_flexible_partitioning` | 4.NBT.B.6 | 2-digit ÷ 1-digit with partitioning is Grade 4 (4.NBT.B.6). | W33 S: Add and subtract 1s<br>W33 P: Partition numbers to 1,000 |
| Divide a 2-digit number by a 1-digit number - with remainders `G2_Divide_2digit_by_1digit_with_remainders` | 4.NBT.B.6 | Division with remainders is Grade 4 (4.NBT.B.6, 4.OA.A.3). | W33 S: Spot the pattern<br>W33 P: Compare numbers to 1,000 |
| Scaling `G2_Scaling` | 4.OA.A.1 | Multiplicative comparison (times as many) is Grade 4 (4.OA.A.1). | W33 S: Convert riyals and dirhams<br>W34 P: Add money (riyals and dirhams) |
| How many ways? `G2_How_many_ways` | 3.OA.A.3 | Multiplication problems (how many ways) are Grade 3 (3.OA.A.3). | W34 S: Riyals and dirhams<br>W34 P: Count in 50s |
| Compare and order unit fractions `G2_Compare_and_order_unit_fractions` | 3.NF.A.3 | Comparing fractions is Grade 3 (3.NF.A.3d). | W34 S: Subtract money (riyals and dirhams)<br>W34 P: Convert riyals and dirhams |
| Compare and order non-unit fractions `G2_Compare_and_order_non_unit_fractions` | 3.NF.A.3 | Comparing fractions is Grade 3 (3.NF.A.3d). | W34 S: Read time on a digital clock<br>W35 P: Order numbers to 1,000 |
| Count in fractions on a number line `G2_Count_in_fractions_on_a_number_line` | 3.NF.A.2 | Fractions on a number line are Grade 3 (3.NF.A.2). | W35 S: Years, months and days |
| Fractions on a number line `G2_Fractions_on_a_number_line` | 3.NF.A.2 | Fractions on a number line are Grade 3 (3.NF.A.2). | W34 S: Use am and pm<br>W35 P: Riyals and dirhams<br>W34 I: Add lengths |
| Equivalent fractions on a number line `G2_Equivalent_fractions_on_a_number_line` | 3.NF.A.3 | Equivalent fractions are Grade 3 (3.NF.A.3a). | W35 S: Add 10s across a 100 |
| Equivalent fractions as bar models `G2_Equivalent_fractions_as_bar_models` | 3.NF.A.3 | Equivalent fractions are Grade 3 (3.NF.A.3b). | W35 S: Days and hours<br>W35 P: Add and subtract 100s |
| Add fractions `G2_Add_fractions` | 4.NF.B.3 | Adding fractions is Grade 4 (4.NF.B.3a). | W37 S: Subtract 1s across a 10<br>W37 P: Add and subtract 10s |
| Subtract fractions `G2_Subtract_fractions` | 4.NF.B.3 | Subtracting fractions is Grade 4 (4.NF.B.3a). | W37 S: Add two numbers (across a 10)<br>W38 P: Add and subtract 1s |
| Partition the whole `G2_Partition_the_whole` | 4.NF.B.3 | Decomposing a fraction into a sum of fractions is Grade 4 (4.NF.B.3b). | W38 S: Add two numbers (no exchange)<br>W38 P: Spot the pattern |
| Unit fractions of a set of objects `G2_Unit_fractions_of_a_set_of_objects` | 4.NF.B.4 | Fractions of a set of objects use fraction notation (3.NF.A.1) and fraction x whole number (4.NF.B.4); Grade 2 partitions shapes into halves, thirds, fourths (2.G.A.3). | W38 S: Make connections<br>W38 P: Add 1s across a 10 |
| Non-unit fractions of a set of objects `G2_Non_unit_fractions_of_a_set_of_objects` | 4.NF.B.4 | Fractions of a set of objects are beyond Grade 2 (3.NF.A.1, 4.NF.B.4). | W38 S: Subtract two numbers (no exchange) |
| Reasoning with fractions of an amount `G2_Reasoning_with_fractions_of_an_amount` | 4.NF.B.4 | Fractions of an amount are beyond Grade 2 (3.NF.A.1, 4.NF.B.4). | W38 S: Add 2-digit and 3-digit numbers |
| Understand the denominators of unit fractions `G2_Understand_the_denominators_of_unit_fractions` | 3.NF.A.1 | Fraction notation, numerator and denominator are Grade 3 (3.NF.A.1); Grade 2 uses the words halves, thirds, fourths (2.G.A.3). | W26 S: Partition numbers to 100<br>W27 P: Hundreds<br>W27 I: Hundreds |
| Understand the numerators of non-unit fractions `G2_Understand_the_numerators_of_non_unit_fractions` | 3.NF.A.1 | Non-unit fractions in fraction notation are Grade 3 (3.NF.A.1). | W27 S: Multiples of 2<br>W28 P: Apply number bonds within 10<br>W28 I: Apply number bonds within 10 |
| Understand the whole `G2_Understand_the_whole` | 3.NF.A.1 | Fractions that make 1 whole (4/9 + 5/9 = 1) are Grade 3 (3.NF.A.1, 3.NF.A.3c) and Grade 4 (4.NF.B.3). | W27 S: Represent numbers to 1,000<br>W28 P: Partition numbers to 100<br>W28 I: Partition numbers to 100 |
| Use scales `G2_Use_scales` | 3.MD.A.2 | Reading scales for mass is Grade 3 (3.MD.A.2). | W35 S: Minutes and seconds<br>W36 P: Subtract money (riyals and dirhams) |
| Measure mass in grams `G2_Measure_mass_in_grams` | 3.MD.A.2 | Mass in grams is Grade 3 (3.MD.A.2). | W35 S: Units of time<br>W36 P: Read time on a digital clock |
| Measure mass in kilograms and grams `G2_Measure_mass_in_kilograms_and_grams` | 3.MD.A.2 | Mass in kilograms and grams is Grade 3 (3.MD.A.2). | W36 S: Draw pictograms<br>W36 P: Use am and pm |
| Equivalent masses (kilograms and grams) `G2_Equivalent_masses_kilograms_and_grams` | 4.MD.A.1 | Converting kilograms and grams is Grade 4 (4.MD.A.1). | W36 S: Interpret pictograms |
| Add and subtract mass `G2_Add_and_subtract_mass` | 3.MD.A.2 | Mass word problems are Grade 3 (3.MD.A.2). | W36 S: Interpret bar charts |
| Measure capacity and volume in millilitres `G2_Measure_capacity_and_volume_in_millilitres` | 3.MD.A.2 | Liquid volume in millilitres is Grade 3 (3.MD.A.2). | W36 S: Collect and represent data<br>W37 P: Draw pictograms |
| Measure capacity and volume in litres and millilitres `G2_Measure_capacity_and_volume_in_litres_and_millilitres` | 3.MD.A.2 | Liquid volume in litres and millilitres is Grade 3 (3.MD.A.2). | W37 S: Draw bar charts<br>W37 P: Interpret pictograms |
| Equivalent capacities and volumes (litres and millilitres) `G2_Equivalent_capacities_and_volumes_litres_and_millilitres` | 4.MD.A.1 | Converting litres and millilitres is Grade 4 (4.MD.A.1). | W37 S: Add 1s across a 10 |
| Add and subtract capacity and volume `G2_Add_and_subtract_capacity_and_volume` | 3.MD.A.2 | Liquid volume word problems are Grade 3 (3.MD.A.2). | W37 S: Subtract 10s across a 100 |
| Equivalent lengths (metres and centimetres) `G2_Equivalent_lengths_m_and_cm` | 4.MD.A.1 | Converting metres and centimetres (1 m = 100 cm) is Grade 4 (4.MD.A.1). | W15 S: Estimate on a number line to 1,000<br>W15 P: Estimate on a number line to 1,000<br>W15 I: Estimate on a number line to 1,000 |
| Equivalent lengths (centimetres and millimetres) `G2_Equivalent_lengths_cm_and_mm` | 5.MD.A.1 | Converting centimetres and millimetres is Grade 4-5 (4.MD.A.1, 5.MD.A.1); millimetres are not a Grade 2 unit. | W15 S: Number line to 1,000 |
| What is perimeter? `G2_What_is_perimeter` | 3.MD.D.8 | Perimeter is Grade 3 (3.MD.D.8). | W16 S: Number line to 100<br>W16 P: Number line to 1,000<br>W17 I: Number line to 1,000 |
| Measure perimeter `G2_Measure_perimeter` | 3.MD.D.8 | Perimeter is Grade 3 (3.MD.D.8). | W16 S: Compare lengths |
| Calculate perimeter `G2_Calculate_perimeter` | 3.MD.D.8 | Perimeter is Grade 3 (3.MD.D.8). | W16 S: Hundreds<br>W17 P: Number line to 100 |
| Tell the time to the minute `G2_Tell_the_time_to_the_minute` | 3.MD.A.1 | Time to the nearest minute is Grade 3 (3.MD.A.1); Grade 2 tells time to 5 minutes (2.MD.C.7). | W21 S: Add lengths<br>W22 P: Compare lengths<br>W22 I: Compare lengths |
| Hours and minutes - use start and end times `G2_Hours_and_minutes_use_start_and_end_times` | 3.MD.A.1 | Elapsed time is Grade 3 (3.MD.A.1). | G1 calendar W38 S: Numbers to 20 (repeat)<br>W22 S: Subtract lengths<br>W23 P: Add lengths |
| Hours and minutes - use durations `G2_Hours_and_minutes_use_durations` | 3.MD.A.1 | Time intervals (durations) are Grade 3 (3.MD.A.1). | W22 S: Compare capacity and volume<br>W23 P: Subtract lengths |
| Solve problems with time `G2_Solve_problems_with_time` | 3.MD.A.1 | Time word problems with elapsed time are Grade 3 (3.MD.A.1). | W23 S: Compare mass |
| Parallel and perpendicular `G2_Parallel_and_perpendicular` | 4.G.A.1 | Parallel and perpendicular lines are Grade 4 (4.G.A.1). | W29 S: Recognise and describe 3D shapes<br>W30 P: Recognise and describe 2D shapes |
| Fractions and scales `G2_Fractions_and_scales` | 3.NF.A.2 | Reading a scale as a fraction (3/4) uses fraction notation and fractions on a number line, Grade 3 (3.NF.A.1-2); Grade 2 uses halves, thirds, fourths of shapes (2.G.A.3). | W27 S: Represent numbers to 100 |
| Horizontal and vertical `G2_Horizontal_and_vertical` | 4.G.A.3 | Horizontal and vertical lines are not named in the K-5 CCSS; the lesson names lines of symmetry (4.G.A.3) and acute angles (4.G.A.1), Grade 4. | W29 S: Recognise and describe 2D shapes |
| Compare mass `G2_Compare_mass` | 3.MD.A.2 | Masses in grams and kilograms on scales (750 g < 50 kg, 900 g < 1 kg) are Grade 3 (3.MD.A.2) with kg/g conversion Grade 4 (4.MD.A.1); Grade 2 measures length only (2.MD.A). | W18 S: Subtract two numbers (across a 10) |
| Compare capacity and volume `G2_Compare_capacity_and_volume` | 3.MD.A.2 | Liquid volume in mL and L (3 L > 300 mL, half a liter = 500 mL) is Grade 3 (3.MD.A.2) with L/mL conversion Grade 4 (4.MD.A.1). | W18 S: Add two numbers (across a 100) |
| Roman numerals to 12 `G2_Roman_numerals_to_12` | not in CCSS | Roman numerals are not in the Common Core (K-8). | W20 S: Apply number bonds within 10 |
| Compare angles `G2_Compare_angles` | 4.G.A.1 | Acute and obtuse angles are Grade 4 (4.G.A.1, 4.MD.C.5). | W29 S: Make 3D shapes |

### Grade 3

| Lesson | Real standard | Why | Calendar slot -> review lesson |
|---|---|---|---|
| Thousands `G3_Thousands` | 4.NBT.A.2 | Numbers to 10,000 are Grade 4 (4.NBT.A.2); Grade 3 place value is within 1,000 (3.NBT). | W12 S: Represent numbers to 1,000<br>W12 P: Represent numbers to 1,000 |
| Represent numbers to 10,000 `G3_Represent_numbers_to_10000` | 4.NBT.A.2 | Numbers to 10,000 are Grade 4 (4.NBT.A.2). | W12 S: Multiply by 1 and 0<br>W12 P: Number line to 1,000 |
| Partition numbers to 10,000 `G3_Partition_numbers_to_10000` | 4.NBT.A.2 | Numbers to 10,000 are Grade 4 (4.NBT.A.2). | W31 S: Perimeter of rectilinear shapes<br>W30 P: Calculate the perimeter of rectilinear shapes |
| Flexible partitioning of numbers to 10,000 `G3_Flexible_partitioning_of_numbers_to_10000` | 4.NBT.A.2 | Numbers to 10,000 are Grade 4 (4.NBT.A.2). | W31 S: Perimeter of regular polygons<br>W30 P: Perimeter of a rectangle |
| Compare numbers to 10,000 `G3_Compare_numbers_to_10000` | 4.NBT.A.2 | Comparing 4-digit numbers is Grade 4 (4.NBT.A.2). | W31 S: Perimeter of polygons<br>W31 P: Years, months, weeks and days |
| Order numbers to 10,000 `G3_Order_numbers_to_10000` | 4.NBT.A.2 | Ordering 4-digit numbers is Grade 4 (4.NBT.A.2). | W31 S: Years, months, weeks and days<br>W31 P: Convert between analogue and digital times |
| Find 1, 10, 100, 1,000 more or less `G3_Find_1_10_100_1000_more_or_less` | 4.NBT.A.1 | 1,000 more or less with 4-digit numbers is Grade 4 (4.NBT.A.1-2); Grade 3 place value is within 1,000. | W13 S: Number line to 1,000<br>W12 P: Partition numbers to 1,000<br>W12 I: Represent numbers to 1,000 |
| Round to the nearest 1,000 `G3_Round_to_the_nearest_1000` | 4.NBT.A.3 | Rounding to the nearest 1,000 is Grade 4 (4.NBT.A.3); Grade 3 rounds to 10 or 100 (3.NBT.A.1). | W14 S: Efficient multiplication<br>W14 P: Round to the nearest 10 |
| Add up to two 4-digit numbers - no exchange `G3_Add_up_to_two_4_digit_numbers_no_exchange` | 4.NBT.B.4 | Adding 4-digit numbers is Grade 4 (4.NBT.B.4); Grade 3 adds within 1,000 (3.NBT.A.2). | W15 S: Round to the nearest 10<br>W15 P: Add two numbers (across a 100)<br>W14 I: Round to the nearest 100 |
| Add two 4-digit numbers - one exchange `G3_Add_two_4digit_numbers_one_exchange` | 4.NBT.B.4 | Adding 4-digit numbers is Grade 4 (4.NBT.B.4). | W15 S: Round to the nearest 100<br>W15 P: Subtract two numbers (across a 100)<br>W15 I: 9 times-table and division facts |
| Add two 4-digit numbers - more than one exchange `G3_Add_two_4digit_numbers_more_than_one_exchange` | 4.NBT.B.4 | Adding 4-digit numbers is Grade 4 (4.NBT.B.4). | W15 S: Subtract two numbers (across a 100)<br>W15 P: Add 2-digit and 3-digit numbers<br>W15 I: Multiply and divide by 7 |
| Subtract two 4-digit numbers - no exchange `G3_Subtract_two_4_digit_numbers_no_exchange` | 4.NBT.B.4 | Subtracting 4-digit numbers is Grade 4 (4.NBT.B.4); Grade 3 subtracts within 1,000 (3.NBT.A.2). | W15 S: Add 2-digit and 3-digit numbers<br>W16 P: Subtract a 2-digit number from a 3-digit number<br>W16 I: 12 times-table and division facts |
| Subtract two 4-digit numbers - one exchange `G3_Subtract_two_4digit_numbers_one_exchange` | 4.NBT.B.4 | Subtracting 4-digit numbers is Grade 4 (4.NBT.B.4). | W16 S: Subtract a 2-digit number from a 3-digit number<br>W16 P: Add two numbers (across a 10)<br>W16 I: Add two numbers (across a 100) |
| Subtract two 4-digit numbers - more than one exchange `G3_Subtract_two_4_digit_numbers_more_than_one_exchange` | 4.NBT.B.4 | Subtracting 4-digit numbers is Grade 4 (4.NBT.B.4). | W16 S: Add two numbers (across a 10)<br>W16 P: Subtract two numbers (across a 10)<br>W16 I: Subtract two numbers (across a 100) |
| Divide by 10 `G3_Divide_by_10` | 4.NBT.A.1 | Dividing 3-digit numbers by 10 with place value (350 ÷ 10) is Grade 4-5 (4.NBT.A.1, 5.NBT.A.2); Grade 3 divides within 100 (3.OA.C.7). | W32 S: Convert between analogue and digital times<br>W31 P: Convert to the 24 hour clock |
| Divide by 100 `G3_Divide_by_100` | 4.NBT.A.1 | Dividing by 100 with place value is Grade 4-5 (4.NBT.A.1, 5.NBT.A.2). | W32 S: Convert from the 24 hour clock<br>W32 P: Comparison, sum and difference |
| Multiply a 2-digit number by a 1-digit number `G3_Multiply_2digit_by_1digit` | 4.NBT.B.5 | 2-digit x 1-digit with products over 100 (6 x 28) is Grade 4 (4.NBT.B.5); Grade 3 multiplies within 100 and 1-digit x multiples of 10 (3.OA.C.7, 3.NBT.A.3). | W18 S: Triangles<br>W19 P: Triangles<br>W19 I: Subtract two numbers (across a 10) |
| Informal written methods for multiplication `G3_Informal_written_methods_for_multiplication` | 4.NBT.B.5 | 2-digit x 1-digit written methods (34 x 6) are Grade 4 (4.NBT.B.5). | W18 S: Compare areas<br>W18 P: Compare areas<br>W18 I: Add two numbers (across a 10) |
| Multiply a 3-digit number by a 1-digit number `G3_Multiply_a_3_digit_number_by_a_1_digit_number` | 4.NBT.B.5 | 3-digit x 1-digit is Grade 4 (4.NBT.B.5). | W32 S: Convert to the 24 hour clock<br>W32 P: Interpret charts |
| Divide a 2-digit number by a 1-digit number (2) `G3_Divide_2digit_by_1digit_2` | 4.NBT.B.6 | Division with remainders is Grade 4 (4.NBT.B.6, 4.OA.A.3). | W18 S: Count squares<br>W19 P: Perimeter on a grid |
| Divide a 3-digit number by a 1-digit number `G3_Divide_a_3_digit_number_by_a_1_digit_number` | 4.NBT.B.6 | 3-digit ÷ 1-digit is Grade 4 (4.NBT.B.6). | W32 S: Comparison, sum and difference<br>W32 P: Find missing lengths in rectilinear shapes |
| Partition a mixed number `G3_Partition_a_mixed_number` | 4.NF.B.3 | Mixed numbers are Grade 4 (4.NF.B.3b-c). | W08 S: Multiply and divide by 6<br>W08 P: Multiply and divide by 6<br>W08 I: 6 times-table and division facts |
| Compare and order mixed numbers `G3_Compare_and_order_mixed_numbers` | 4.NF.B.3 | Mixed numbers are Grade 4 (4.NF.B.3c). | W09 S: 11 times-table and division facts<br>W09 P: 11 times-table and division facts |
| Convert mixed numbers to improper fractions `G3_Convert_mixed_numbers_to_improper_fractions` | 4.NF.B.3 | Converting mixed numbers is Grade 4 (4.NF.B.3b-c). | W09 S: 7 times-table and division facts<br>W09 P: 7 times-table and division facts<br>W10 I: Understand improper fractions |
| Convert improper fractions to mixed numbers `G3_Convert_improper_fractions_to_mixed_numbers` | 4.NF.B.3 | Converting improper fractions to mixed numbers is Grade 4 (4.NF.B.3b-c). | W10 S: Understand improper fractions<br>W10 P: Understand improper fractions |
| Add two or more fractions `G3_Add_two_or_more_fractions` | 4.NF.B.3 | Adding fractions is Grade 4 (4.NF.B.3a). | W10 S: 9 times-table and division facts<br>W10 P: 9 times-table and division facts<br>W11 I: Multiply and divide by 9 |
| Add fractions and mixed numbers `G3_Add_fractions_and_mixed_numbers` | 4.NF.B.3 | Adding fractions and mixed numbers is Grade 4 (4.NF.B.3a, c). | W10 S: Multiply and divide by 7<br>W11 P: Multiply and divide by 7 |
| Subtract two fractions `G3_Subtract_two_fractions` | 4.NF.B.3 | Subtracting fractions is Grade 4 (4.NF.B.3a). | W10 S: The 3, 6 and 9 times-tables<br>W11 P: The 3, 6 and 9 times-tables<br>W11 I: 11 times-table and division facts |
| Subtract from whole amounts `G3_Subtract_from_whole_amounts` | 4.NF.B.3 | Subtracting fractions from wholes is Grade 4 (4.NF.B.3a). | W11 S: 12 times-table and division facts<br>W11 P: 12 times-table and division facts<br>W11 I: 7 times-table and division facts |
| Subtract from mixed numbers `G3_Subtract_from_mixed_numbers` | 4.NF.B.3 | Subtracting from mixed numbers is Grade 4 (4.NF.B.3c). | W11 S: Divide a number by 1 and itself<br>W11 P: Multiply by 1 and 0 |
| Measure in kilometres and metres `G3_Measure_in_kilometres_and_metres` | 4.MD.A.1 | Kilometres and metres (1 km = 1,000 m) are Grade 4 (4.MD.A.1). | W32 S: Interpret charts<br>W33 P: Divide a number by 1 and itself |
| Equivalent lengths (kilometres and metres) `G3_Equivalent_lengths_kilometres_and_metres` | 4.MD.A.1 | Converting kilometres and metres is Grade 4 (4.MD.A.1). | W33 S: Number line to 1,000 (repeat) |
| Understand angles as turns `G3_Understand_angles_as_turns` | 4.MD.C.5 | Angles as turns are Grade 4 (4.MD.C.5). | W28 S: Make shapes<br>W28 P: Count squares |
| Identify angles `G3_Identify_angles` | 4.G.A.1 | Acute, right and obtuse angles are Grade 4 (4.G.A.1, 4.MD.C.5). | W29 S: What is area?<br>W29 P: Make shapes<br>W28 I: Compare areas |
| Compare and order angles `G3_Compare_and_order_angles` | 4.MD.C.5 | Comparing angle size is Grade 4 (4.MD.C.5). | W29 S: Perimeter on a grid |
| Lines of symmetry `G3_Lines_of_symmetry` | 4.G.A.3 | Lines of symmetry are Grade 4 (4.G.A.3). | W29 S: Calculate the perimeter of rectilinear shapes<br>W30 P: What is area?<br>W30 I: Triangles |
| Complete a symmetric figure `G3_Complete_a_symmetric_figure` | 4.G.A.3 | Symmetric figures are Grade 4 (4.G.A.3). | W30 S: Find missing lengths in rectilinear shapes |
| Interpret line graphs `G3_Interpret_line_graphs` | 5.G.A.2 | Line graphs are not in the K-5 CCSS (nearest: graphing points, 5.G.A.2). | W37 S: Polygons (repeat)<br>W38 P: Perimeter of rectilinear shapes |
| Draw line graphs `G3_Draw_line_graphs` | 5.G.A.2 | Line graphs are not in the K-5 CCSS (nearest: graphing points, 5.G.A.2). | W37 S: Triangles (repeat) |
| Describe position using coordinates `G3_Describe_position_using_coordinates` | 5.G.A.1 | Coordinates are Grade 5 (5.G.A.1). | W38 S: Count squares (repeat)<br>W38 P: Perimeter of regular polygons |
| Plot coordinates `G3_Plot_coordinates` | 5.G.A.1 | Plotting coordinates is Grade 5 (5.G.A.1-2). | W38 S: Understand improper fractions (repeat)<br>W38 P: Multiply three numbers |
| Translate on a grid `G3_Translate_on_a_grid` | 5.G.A.1 | Translation on a coordinate grid is Grade 5 (5.G.A.1) and transformations Grade 8 (8.G.A.1). | W38 S: Represent numbers to 1,000 (repeat) |
| Describe translation on a grid `G3_Describe_translation_on_a_grid` | 5.G.A.1 | Translation on a coordinate grid is Grade 5 (5.G.A.1) and transformations Grade 8 (8.G.A.1). | W38 S: Multiply and divide by 6 (repeat) |
| Draw 2-D shapes on a grid `G3_Draw_2_D_shapes_on_a_grid` | 5.G.A.1 | Plotting vertices with coordinates (2, 3) is Grade 5 (5.G.A.1). | W38 S: 6 times-table and division facts (repeat) |
| Count beyond 1 `G3_Count_beyond_1` | 4.NF.B.3 | Counting past 1 in mixed numbers (1 1/4, 1 2/4) is Grade 4 (4.NF.B.3c); Grade 3 writes fractions greater than 1 as fractions (3.NF.A.2-3). | W08 S: 6 times-table and division facts<br>W07 P: 6 times-table and division facts |
| Number lines with mixed numbers `G3_Number_lines_with_mixed_numbers` | 4.NF.B.3 | Mixed numbers (3 1/4) are Grade 4 (4.NF.B.3c); Grade 3 places fractions on a number line (3.NF.A.2). | W08 S: Multiply and divide by 9<br>W08 P: Multiply and divide by 9<br>W08 I: Multiply and divide by 6 |
| Checking strategies `G3_Checking_strategies` | 4.NBT.B.4 | Most items check 4-digit sums and differences (3,215 + 1,432): 4-digit addition and subtraction is Grade 4 (4.NBT.B.4). | W17 S: Subtract 10s across a 100 |
| Efficient subtraction `G3_Efficient_subtraction` | 4.NBT.B.4 | Most items are 4-digit subtractions (3,008 - 2,990): Grade 4 (4.NBT.B.4). | W16 S: Subtract two numbers (across a 10)<br>W17 P: Add 10s across a 100 |
| Estimate answers `G3_Estimate_answers` | 4.NBT.A.3 | Most items estimate 4-digit sums by rounding to the nearest 1,000: Grade 4 (4.NBT.A.3, 4.NBT.B.4). | W16 S: Add 10s across a 100<br>W17 P: Subtract 10s across a 100<br>W17 I: Add 2-digit and 3-digit numbers |
| Roman numerals `G3_Roman_numerals` | not in CCSS | Roman numerals are not in the Common Core (K-8). | W13 S: Partition numbers to 1,000 |
| Add and subtract 1s, 10s, 100s and 1,000s `G3_Add_and_subtract_1s_10s_100s_and_1000s` | 4.NBT.B.4 | Adding and subtracting 1,000s with 4-digit numbers (6,347 + 2,000) is Grade 4 (4.NBT.A.2, 4.NBT.B.4). | W14 S: Add two numbers (across a 100)<br>W14 P: Round to the nearest 100<br>W14 I: Round to the nearest 10 |
| Estimate on a number line to 10,000 `G3_Estimate_on_a_number_line_to_10000` | 4.NBT.A.2 | Numbers to 10,000 are Grade 4 (4.NBT.A.2). | W13 S: Correspondence problems |
| Number line to 10,000 `G3_Number_line_to_10000` | 4.NBT.A.2 | Numbers to 10,000 are Grade 4 (4.NBT.A.2). | W13 S: Multiply three numbers<br>W13 P: Correspondence problems<br>W12 I: Partition numbers to 1,000 |
| Multiply by 100 `G3_Multiply_by_100` | 4.NBT.A.1 | Multiplying 2-digit numbers by 100 (36 x 100 = 3,600) is Grade 4 (4.NBT.A.1, 4.NBT.B.5); Grade 3 multiplies 1-digit numbers by multiples of 10 (3.NBT.A.3). | W17 S: Polygons<br>W18 P: Polygons<br>W18 I: Subtract a 2-digit number from a 3-digit number |

### Grade 4

| Lesson | Real standard | Why | Calendar slot -> review lesson |
|---|---|---|---|
| Square numbers `G4_Square_numbers` | 6.EE.A.1 | Square numbers (exponents) are Grade 6 (6.EE.A.1). | W32 S: Understand and use degrees |
| Cube numbers `G4_Cube_numbers` | 6.EE.A.1 | Cube numbers (exponents) are Grade 6 (6.EE.A.1). | W33 S: Numbers to 10,000 |
| Multiply a 3-digit number by a 2-digit number `G4_Multiply_a_3_digit_number_by_a_2_digit_number` | 5.NBT.B.5 | 3-digit x 2-digit is Grade 5 (5.NBT.B.5); Grade 4 multiplies up to 4-digit x 1-digit and 2-digit x 2-digit (4.NBT.B.5). | W33 S: Numbers to 100,000<br>W32 P: Numbers to 10,000 |
| Multiply a 4-digit number by a 2-digit number `G4_Multiply_4digit_by_2digit` | 5.NBT.B.5 | 4-digit x 2-digit is Grade 5 (5.NBT.B.5). | W33 S: 10 / 100 / 1,000 / 10,000 / 100,000 more or less<br>W33 P: Numbers to 100,000 |
| Draw line graphs `G4_Draw_line_graphs` | 5.G.A.2 | Line graphs are not in the K-5 CCSS (nearest: graphing points, 5.G.A.2). | W34 S: Lengths and angles in shapes |
| Read and interpret line graphs `G4_Read_and_interpret_line_graphs` | 5.G.A.2 | Line graphs are not in the K-5 CCSS (nearest: graphing points, 5.G.A.2). | W34 S: Multiples<br>W34 P: Lengths and angles in shapes |
| Understand negative numbers `G4_Understand_negative_numbers` | 6.NS.C.5 | Negative numbers are Grade 6 (6.NS.C.5-7). | W37 S: Find fractions equivalent to a unit fraction<br>W37 P: Factors |
| Count through zero in 1s `G4_Count_through_zero_in_1s` | 6.NS.C.6 | Negative numbers are Grade 6 (6.NS.C.6). | W37 S: Measure angles up to 180°<br>W37 P: Find fractions equivalent to a non-unit fraction |
| Count through zero in multiples `G4_Count_through_zero_in_multiples` | 6.NS.C.6 | Negative numbers are Grade 6 (6.NS.C.6). | W37 S: Multiples of 10, 100 and 1,000 |
| Compare and order negative numbers `G4_Compare_and_order_negative_numbers` | 6.NS.C.7 | Ordering negative numbers is Grade 6 (6.NS.C.7). | W37 S: Add and subtract fractions with the same denominator |
| Find the difference `G4_Find_the_difference` | 6.NS.C.7 | Differences across zero with negative numbers are Grade 6-7 (6.NS.C.7, 7.NS.A.1). | W38 S: Read and write numbers to 1,000,000 |
| Cubic centimetres `G4_Cubic_centimetres` | 5.MD.C.3 | Volume in cubic units is Grade 5 (5.MD.C.3-4). | W38 S: Area of rectangles<br>W38 P: Understand and use degrees |
| Compare volume `G4_Compare_volume` | 5.MD.C.4 | Volume is Grade 5 (5.MD.C.4). | W38 S: Perimeter of polygons<br>W38 P: Measure angles up to 180° |
| Estimate volume `G4_Estimate_volume` | 5.MD.C.4 | Volume is Grade 5 (5.MD.C.4). | W38 S: Perimeter of rectangles |
| Read and plot coordinates `G4_Read_and_plot_coordinates` | 5.G.A.1 | Coordinates are Grade 5 (5.G.A.1). | W23 S: Classify angles<br>W25 P: Classify angles<br>W25 I: Classify angles |
| Problem solving with coordinates `G4_Problem_solving_with_coordinates` | 5.G.A.1 | Coordinates are Grade 5 (5.G.A.1-2). | W23 S: Draw lines and angles accurately |
| Translation `G4_Translation` | 8.G.A.1 | Translations are transformations, Grade 8 (8.G.A.1), here on a coordinate grid (5.G.A.1). | W24 S: 3D shapes |
| Translation with coordinates `G4_Translation_with_coordinates` | 5.G.A.1 | Coordinates are Grade 5 (5.G.A.1); translations Grade 8 (8.G.A.1). | W25 S: Numbers to 1,000,000 |
| Reflection in horizontal and vertical lines `G4_Reflection_in_horizontal_and_vertical_lines` | 8.G.A.1 | Reflections are transformations, Grade 8 (8.G.A.1), here with coordinates (5.G.A.1). | W25 S: Factors<br>W25 P: Draw lines and angles accurately<br>W25 I: Draw lines and angles accurately |
| Roman numerals to 1,000 `G4_Roman_numerals_to_1000` | not in CCSS | Roman numerals are not in the Common Core (K-8). | W32 S: Find fractions equivalent to a non-unit fraction<br>W32 P: Numbers to 1,000,000 |

### Grade 5

| Lesson | Real standard | Why | Calendar slot -> review lesson |
|---|---|---|---|
| Form expressions `G5_Form_expressions` | 6.EE.A.2 | Expressions with letters (variables) are Grade 6 (6.EE.A.2); Grade 5 writes numerical expressions (5.OA.A.2). | W12 S: Numbers to 1,000,000<br>W12 P: Numbers to 1,000,000 |
| Substitution `G5_Substitution` | 6.EE.A.2 | Substituting values into expressions is Grade 6 (6.EE.A.2c). | W33 S: Compare and order any integers<br>W33 P: Rules of divisibility |
| Formulae `G5_Formulae` | 6.EE.A.2 | Formulae with letters are Grade 6 (6.EE.A.2c). | W33 S: 1-step function machines<br>W33 P: Order of operations |
| Form equations `G5_Form_equations` | 6.EE.B.7 | Equations with letters are Grade 6 (6.EE.B.6-7). | W33 S: Add mixed numbers<br>W33 P: Compare and order (numerator) |
| Solve 1-step equations `G5_Solve_1_step_equations` | 6.EE.B.7 | Solving equations is Grade 6 (6.EE.B.7). | W34 S: Number line to 10,000,000<br>W34 P: Read and write numbers to 10,000,000 |
| Solve 2-step equations `G5_Solve_2_step_equations` | 7.EE.B.4 | Two-step equations (3x + 3 = 21) are Grade 7 (7.EE.B.4). | W34 S: 2-step function machines<br>W34 P: Solve multi-step problems |
| Solve problems with two unknowns `G5_Solve_problems_with_two_unknowns` | 6.EE.B.7 | Equations with two letters are Grade 6+ (6.EE.B.6-7). | W34 S: Division using factors |
| Find pairs of values `G5_Find_pairs_of_values` | 6.EE.B.6 | Equations with two unknown letters (a + b = 8) are Grade 6 (6.EE.B.6). | W34 S: Solve problems with multiplication<br>W35 P: 1-step function machines<br>W32 I: Primes to 100 |
| Negative numbers `G5_Negative_numbers` | 6.NS.C.6 | Negative numbers are Grade 6 (6.NS.C.5-7). Also out of the Grade 3 and Grade 4 calendars (copied in). | G3 calendar W30 S: Perimeter of a rectangle<br>G4 calendar W38 S: Area of compound shapes<br>W31 S: Compare and order (denominator)<br>W31 P: Mental calculations and estimation |
| Square and cube numbers `G5_Square_and_cube_numbers` | 6.EE.A.1 | Square and cube numbers (exponents) are Grade 6 (6.EE.A.1); Grade 5 uses exponents only for powers of 10 (5.NBT.A.2). | W31 S: Powers of 10<br>W31 P: Numbers to 10,000,000 |
| Use ratio language `G5_Use_ratio_language` | 6.RP.A.1 | Ratio is Grade 6 (6.RP.A.1). | W31 S: Rules of divisibility<br>W31 P: Primes to 100 |
| Introduction to the ratio symbol `G5_Introduction_to_the_ratio_symbol` | 6.RP.A.1 | Ratio is Grade 6 (6.RP.A.1). | W31 S: Compare and order (numerator)<br>W32 P: Compare and order (denominator) |
| Ratio and fractions `G5_Ratio_and_fractions` | 6.RP.A.1 | Ratio is Grade 6 (6.RP.A.1). | W31 S: Read and write numbers to 10,000,000<br>W32 P: Powers of 10 |
| Scale drawing `G5_Scale_drawing` | 7.G.A.1 | Scale drawings are Grade 7 (7.G.A.1). | W32 S: Order of operations |
| Similar shapes `G5_Similar_shapes` | 8.G.A.4 | Similar shapes are Grade 7-8 (7.G.A.1, 8.G.A.4). | W32 S: Equivalent fractions and simplifying |
| Ratio problems `G5_Ratio_problems` | 6.RP.A.3 | Ratio problems are Grade 6 (6.RP.A.3). | W32 S: Add and subtract integers |
| Proportion problems `G5_Proportion_problems` | 6.RP.A.3 | Proportion problems are Grade 6-7 (6.RP.A.3, 7.RP.A.2). | W32 S: Solve multi-step problems |
| Recipes `G5_Recipes` | 6.RP.A.3 | Scaling recipes (ratio reasoning) is Grade 6 (6.RP.A.3). | W33 S: Add and subtract any two fractions |
| Use scale factors `G5_Use_scale_factors` | 7.G.A.1 | Enlarging shapes by a scale factor is Grade 7 (7.G.A.1); Grade 5 scaling (5.NF.B.5) is about the size of a product, not enlarging shapes. | W19 S: Add and subtract simple fractions<br>W19 P: Add and subtract simple fractions<br>W19 I: Add and subtract simple fractions |
| Nets of 3D shapes `G5_Nets_of_3D_shapes` | 6.G.A.4 | Nets of 3-D shapes are Grade 6 (6.G.A.4). | W37 S: Subtract mixed numbers<br>W38 P: Equivalent fractions and simplifying |
| Area of a right-angled triangle `G5_Area_of_a_right_angled_triangle` | 6.G.A.1 | Area of triangles (base x height ÷ 2) is Grade 6 (6.G.A.1). | W22 S: Calculate with metric measures<br>W22 P: Calculate with metric measures<br>W22 I: Calculate with metric measures |
| Area of any triangle `G5_Area_of_any_triangle` | 6.G.A.1 | Area of triangles (base x height ÷ 2) is Grade 6 (6.G.A.1). | W22 S: Convert metric measures<br>W23 P: Convert metric measures<br>W22 I: Convert metric measures |
| Area of a parallelogram `G5_Area_of_a_parallelogram` | 6.G.A.1 | Area of parallelograms is Grade 6 (6.G.A.1). | W23 S: Metric measures<br>W23 P: Metric measures<br>W23 I: Imperial measures |
| Angles in a triangle `G5_Angles_in_a_triangle` | 8.G.A.5 | The angle sum of a triangle (180°) is Grade 7-8 (7.G.B.5, 8.G.A.5); Grade 5 angle work is Grade 4 review (4.MD.C.7). | W26 S: Shapes - same area<br>W28 P: Imperial measures<br>W28 I: Fraction line plots |
| Angles in a triangle - missing angles `G5_Angles_in_a_triangle_missing_angles` | 8.G.A.5 | Missing angles from the triangle sum (180°) are Grade 7-8 (7.G.B.5, 8.G.A.5). | W26 S: Area and perimeter<br>W28 P: Area and perimeter |
| Angles in a triangle - special cases `G5_Angles_in_a_triangle_special_cases` | 8.G.A.5 | Angles in isosceles and right triangles from the 180° sum are Grade 7-8 (7.G.B.5, 8.G.A.5). | W28 S: Dual bar charts |
| Vertically opposite angles `G5_Vertically_opposite_angles` | 7.G.B.5 | Vertical (vertically opposite) angles are Grade 7 (7.G.B.5). | W26 S: Imperial measures |
| Angles in quadrilaterals `G5_Angles_in_quadrilaterals` | 8.G.A.5 | The angle sum of a quadrilateral (360°) is Grade 7-8 (7.G.B.5, 8.G.A.5). | W27 S: Volume - counting cubes<br>W28 P: Volume - counting cubes<br>W28 I: Area and perimeter |
| Angles in polygons `G5_Angles_in_polygons` | 8.G.A.5 | Angle sums of polygons are Grade 8 and beyond (8.G.A.5). | W27 S: Volume of a cuboid |
| Read and plot points in four quadrants `G5_Read_and_plot_points_in_four_quadrants` | 6.NS.C.6 | All four quadrants (negative coordinates) are Grade 6 (6.NS.C.6, 6.G.A.3); Grade 5 is the first quadrant (5.G.A.1). | W29 S: Draw shapes accurately<br>W29 P: The first quadrant<br>W29 I: The first quadrant |
| Solve problems with coordinates `G5_Solve_problems_with_coordinates` | 6.G.A.3 | Coordinates in four quadrants, e.g. D (-2, -4), are Grade 6 (6.NS.C.6, 6.G.A.3). | W29 S: Mental calculations and estimation<br>W30 P: Classify two-dimensional figures in a hierarchy<br>W30 I: Classify two-dimensional figures in a hierarchy |
| Translations `G5_Translations` | 8.G.A.1 | Translations in four quadrants are Grade 8 (8.G.A.1, 8.G.A.3) with Grade 6 coordinates (6.NS.C.6). | W29 S: Numbers to 10,000,000 |
| Reflections `G5_Reflections` | 8.G.A.1 | Reflections in the x- and y-axis are Grade 6-8 (6.NS.C.6b, 8.G.A.3). | W30 S: Primes to 100 |

## 2. Mixed lessons changed (on-grade lesson, above-grade items replaced)

Each replaced item kept its type, and got a new answer, slide text, guide (steps, point, ELL, Tier 2, watch for), visual / concrete support card and tools. All are warm-up boxes unless marked.

| Grade | Lesson | Item(s) replaced |
|---|---|---|
| K | Doubles `K_Doubles` | I Do 3 double 7 (= 14) -> double 4; exit 1 double 6 (= 12) -> double 3 (Kindergarten adds within 10) |
| K | Addition - add more `K_Addition_add_more` | box 3 "Circle the 10 dh coin" (money, 2.MD.C.8) -> "Circle the greater number: 7 or 4" (K.CC.C.7) |
| G1 | 17 lessons with a money warm-up box: 10s and 1s on the number line, Add across a 10, Add and subtract 10s, Add to the next 10, Bonds to 100 (tens), Compare mass, Compare numbers, Count in 2s, 5s and 10s, Doubling and halving, Estimate numbers on a number line, Fact families (bonds within 20), Find a quarter, Flexibly partition numbers to 100, Missing number problems, Related facts, Temperature, Write numbers to 100 in expanded form | "How much money? / Count the coins" (coin values, 2.MD.C.8) -> "Count the tens and ones" with a base 10 picture of the same total (1.NBT.B.2), bundles tool; warm-up domain lists and teacher wording updated |
| G1 | Order objects and numbers `G1_Order_objects_and_numbers` | box 2 "What fraction is shaded? 1 third" (thirds are 2.G.A.3) -> 4 equal parts, "1 quarter" (1.G.A.3) |
| G1 | Sort 3D shapes `G1_Sort_3D_shapes` | box 2 "Is the red line a line of symmetry?" (4.G.A.3) -> "Is this shape a triangle?" (1.G.A.1) |
| G2 | Estimate on a number line to 1,000 | box 4 Roman numeral IX (not CCSS) -> count in 50s (2.NBT.A.2) |
| G2 | Add and subtract on a number line | box 3 "Color 1/2 of the bar" -> "Color half of the bar" (fraction notation is 3.NF.A.1; Grade 2 uses words, 2.G.A.3) |
| G2 | Add up to four two-digit numbers | box 3 "Circle the greater fraction 1/3, 1/5" (3.NF.A.3d) -> name the parts of a cake cut in 3 (a third, 2.G.A.3) |
| G2 | Apply number bonds within 10 | box 3 "Circle the fraction 1/2, 1/3, 1/4" -> "halves, thirds or fourths" |
| G2 | Subtract two numbers (across a 10) | box 3 choices 1/2, 1/4 -> one half, one quarter |
| G2 | Years, months and days | box "1/2 of 8" -> "Half of 8" |
| G2 | Days and hours | box 4 "1 kg = 1,000 g" (4.MD.A.1) -> estimate a door: 2 cm or 2 m (2.MD.A.3) |
| G3 | Build a line plot from inch measurements | box 3 4,205 - 1,368 (4.NBT.B.4) -> 805 - 368 |
| G3 | Equivalent fractions on a number line | box 3 round 3,462 to the nearest 1,000 (4.NBT.A.3) -> round 462 to the nearest 100; box 4 3,648 + 2,475 -> 648 + 275 |
| G3 | Equivalent fraction families | box 4 3 thousands 5 hundreds ... (4.NBT.A.2) -> 5 hundreds, 2 tens, 4 ones |
| G3 | Factor pairs | box 4 3 thousands, 0 hundreds, 4 tens, 6 ones -> 3 hundreds, 0 tens, 6 ones |
| G3 | Multiples of 3 | box 3 compare 4,068 / 4,608 -> 468 / 486 |
| G3 | Convert to the 24 hour clock | box 3 2 kg = 2,000 g (4.MD.A.1) -> 350 g + 400 g (3.MD.A.2) |
| G3 | Round to the nearest 100 | You Do 6 Roman numeral LXIII (not CCSS) -> "6 tens and 3 ones: write it, round it" |
| G4 | Compare calculations | box 2 count back past 0 (-1; 6.NS.C) -> count back in 1,000s |
| G4 | Lines of symmetry | box 2 translate (2, 3) (5.G.A.1, 8.G.A.1) -> perimeter of a 5 cm square (4.MD.A.3) |
| G4 | Perimeter of rectilinear shapes | box 2 translation with coordinates -> round 6,250 to the nearest 1,000 (4.NBT.A.3) |
| G5 | Calculate angles | box 3 area of a triangle (6.G.A.1) -> area of a rectangle |
| G5 | Dual bar charts | box 3 area of a triangle -> volume of a 6 by 4 by 2 cuboid (5.MD.C.5) |
| G5 | Divide a fraction by an integer | box 3 "3n + 2 when n = 4" (6.EE.A.2) -> 3 x 4 + 2 (5.OA.A.1) |
| G5 | Line graphs | box 2 isosceles base angles (180° sum, 8.G.A.5) -> missing angle on a straight line (4.MD.C.7) |
| G5 | Problem solving across strands | box 2 nets (6.G.A.4) -> volume of a 2 by 2 by 2 cube |
| G5 | Reasoning tasks | box 2 nets -> "Which is always a parallelogram?" (5.G.B.3) |

Also: G5 Circles (already enrichment) unchanged; the G5 Shape White Rose paper now says skip circles and nets.

### Mixed items found but NOT changed yet (next pass; all below the item level, none tested)
- G1 warm-up / check boxes that measure in cm with a ruler (2.MD.A.1): Compare lengths and heights (box 2, check 1), Introduction to parts and whole (box 2), Order lengths and heights (check 1).
- G1 money as a story context (whole dirhams, no coin values): 10 more, 10 less (We Do 4 prices, You Do 7), Numbers to 20 (You Do 8), Missing number problems (You Do 5) - listed under uncertain.
- G2 checks and boxes with millimetres (cm = 10 mm: Add lengths, Subtract lengths, Compare lengths, Measure and draw accurately), "1 kg or 100 g" (Compare mass is now enrichment), and halving with the ÷ sign (16 ÷ 2, 100 ÷ 2, 18 ÷ 2): mm and ÷ for halving are debatable (uncertain list).
- G3 Round to the nearest 10, 100 or 1,000: about a third of its items round to 1,000 (4.NBT.A.3) and the title says 1,000; the 4-digit rounding to 10 and 100 is Grade 3 (3.NBT.A.1, on the G3 exam and the G3 pilot test). Needs the 1,000 items replaced or the title split (Tim).
- G3 Related facts (multiplication and division): 3,600 ÷ 4 and 9 x 300 items (4.NBT).

## 3. Uncertain: kept on the calendar, for Tim to decide (NOT moved)

| Grade | Lesson(s) | Standards | Why it is debatable |
|---|---|---|---|
| K (copy of G1) | `G1_Count_sides_on_2D_shapes` | 1.G.A.1 / K.G.B.4 | Copied into the K calendar (W28). K.G.B.4 names "number of sides and vertices/corners", so counting sides fits Kindergarten; kept. |
| K (copy of G1) | `G1_Count_vertices_on_2D_shapes` | 1.G.A.1 / K.G.B.4 | As above (K.G.B.4 "vertices/corners"); kept. |
| K | `K_Compare_numbers_to_20` | K.CC.C.7 / 1.NBT.B.3 | Kindergarten compares written numerals 1-10 (K.CC.C.7); this lesson compares numbers to 20. Teen numbers are K (K.CC.A.3, K.NBT.A.1). Kept; could be trimmed to 10. |
| K | `K_Order_numbers_to_20` | K.CC.C.7 / 1.NBT.B.3 | As above: ordering numbers to 20 (Kindergarten compares to 10). Kept. |
| K | `K_Before_and_after` | none (1.MD.B.3 readiness) | Ordering daily events (before / after) is not a K-5 CCSS standard but is not above grade either; kept. |
| K | `K_Describe_turns` | K.G.A.1 / 4.MD.C.5 | Quarter, half and three-quarter turns: position words are K (K.G.A.1); turns as fractions of a circle are Grade 4 (4.MD.C.5a). Kept. |
| K | `K_Fact_families_the_eight_facts` | K.OA.A.3 / 1.OA.B.4 | Numbers within 10 (Kindergarten), but fact families are a Grade 1 idea (1.OA.B.3-4). Kept. |
| K | `K_Missing_number_problems` | K.OA.A.2 / 1.OA.D.8 | Within 10, but unknowns in any position are Grade 1 (1.OA.D.8). Kept. |
| K | `K_Subtraction_finding_the_difference` | K.OA.A.2 / 1.OA.A.1 | Within 10, but "compare" (how many more) problems are Grade 1 in the CCSS problem-type table. Kept. |
| K | `K_Estimate_on_a_number_line_to_50` | K.CC.A.2 / 2.MD.B.6 | Counting to 50 is K (K.CC.A.1); number lines first appear in Grade 2 (2.MD.B.6). Kept (also the K number line lessons). |
| G1 | `G1_Unit_fractions` | 1.G.A.3 / 3.NF.A.1 | Grade 1 names halves and quarters in words (1.G.A.3); this lesson writes 1/2, 1/3, 1/4 in fraction notation (3.NF.A.1) and includes thirds (2.G.A.3). Kept. |
| G1 | `G1_Write_numbers_to_100_in_words` | 1.NBT.A.1 / 2.NBT.A.3 | Number names are Grade 2 (2.NBT.A.3); Grade 1 reads and writes numerals (1.NBT.A.1). Kept. |
| G1 | `G1_Write_numbers_to_100_in_expanded_form` | 1.NBT.B.2 / 2.NBT.A.3 | Tens and ones are Grade 1; expanded form notation is named in Grade 2 (2.NBT.A.3). Kept. |
| G1 | `G1_10s_on_the_number_line_to_100` | 1.NBT.A.1 / 2.MD.B.6 | Number lines are named in Grade 2 (2.MD.B.6). Kept (also 10s and 1s on the number line, Estimate numbers on a number line). |
| G1 | `G1_Count_in_2s_5s_and_10s` | 1.NBT.A.1 / 2.NBT.A.2 | Skip-counting by 5s is Grade 2 (2.NBT.A.2). Kept. |
| G1 | `G1_Count_faces_on_3D_shapes` | 1.G.A.1 / 2.G.A.1 | Faces are named in Grade 2 (2.G.A.1); defining attributes are Grade 1. Kept (also edges and vertices on 3D shapes). |
| G1 | `G1_Minutes_in_an_hour` | 1.MD.B.3 / 4.MD.A.1 | Minutes in an hour, half and quarter hour: unit relationships are Grade 4 (4.MD.A.1). Kept. |
| G1 | `G1_Hours_in_a_day` | 1.MD.B.3 / 4.MD.A.1 | As above (24 hours in a day). Kept. |
| G1 | `G1_Block_diagrams` | 1.MD.C.4 / 2.MD.D.10 | Grade 1 data has up to three categories (1.MD.C.4); block diagrams with 4+ categories are Grade 2 (2.MD.D.10). Kept (also pictograms 1-1). |
| G2 | `G2_Multiply_by_3` | 2.OA.C.4 / 3.OA.C.7 | Repeated addition with arrays (up to 5 by 5) is Grade 2 (2.OA.C.4); the x sign and facts like 8 x 3 are Grade 3 (3.OA.C.7). Kept (also Multiply by 4, The 3 and 4 times-tables, Reasoning about multiplication). Tim to decide. |
| G2 | G1 Doubling and halving (G2 copy) | 2.OA.C.3 / 3.OA.A.2 | Copied into the Grade 2 calendar (W12): doubles are Grade 2 (2.OA.C.3); halving with ÷ is Grade 3. Kept in Grade 2 (moved out of Grade 1). |
| G2 | `G2_Right_angles` | 2.G.A.1 / 4.G.A.1 | Grade 2 names shapes by their angles (2.G.A.1); right angles as a named angle type are Grade 4 (4.G.A.1). Kept. |
| G2 | `G2_Estimate_answers` | 2.NBT.B.7 / 3.NBT.A.1 | Estimating by rounding to the nearest 100 is Grade 3 (3.NBT.A.1). Kept. |
| G2 | `G2_Measure_in_centimetres_and_millimetres` | 2.MD.A.1 / 4.MD.A.1 | Millimetres are not a CCSS unit before Grade 4-5. Kept (also Metres, centimetres and millimetres; Measure in millimetres; the 2 mm items in Measure and draw accurately). |
| G2 | `G2_Turns_and_angles` | 2.G.A.1 / 4.MD.C.5 | Quarter and half turns, clockwise: turns as angles are Grade 4 (4.MD.C.5); kept as position language (also K Describe turns). |
| G1 | G1 Money as a story context | 1.OA / 2.MD.C.8 | Word problems that only use whole dirhams as a unit (10 more 10 less prices, Numbers to 20 Amna, Missing number problems banana cost) were kept: no coin values are taught. Coin-counting warm-up boxes were replaced. |
| G3 | `G3_Round_to_nearest_10_100_or_1000` | 3.NBT.A.1 / 4.NBT.A.3 | Rounding 4-digit numbers to 10 and 100 is Grade 3 (3.NBT.A.1, also on the G3 exam); rounding to 1,000 (about a third of the items, in the title) is Grade 4. NOT yet changed: needs the 1,000 items replaced (or the title split). Tim to confirm. |
| G3 | `G3_11_and_12_times_tables` | 3.OA.C.7 | 3.OA.C.7 is within 100; 12 x 9 = 108 is just past 100. Kept. |
| G3 | `G3_24_hour_clock` | 3.MD.A.1 | Convert to/from the 24 hour clock is not named in the CCSS (time to the minute is 3.MD.A.1). Kept. |
| G4 | `G4_Two_way_tables` | 4.OA.A.3 / 8.SP.A.4 | Reading a two-way table is kept as data reading; two-way tables as bivariate data are Grade 8 (8.SP.A.4). Kept (also tables and timetables, metric and imperial conversion). |
| G5 | `G5_The_mean` | 5.MD.B.2 / 6.SP.B.5 | 5.MD.B.2 asks for the amount each would get if the total were shared equally (the mean idea); the word "mean" is Grade 6. Kept. |
| G5 | `G5_Line_graphs` | 5.G.A.2 | Graphing real-world points in the first quadrant is 5.G.A.2; line graphs are not named in the CCSS. Kept. |
| G5 | `G5_Miles_and_kilometres` | 5.MD.A.1 | 5.MD.A.1 converts within one system; miles to kilometres crosses systems. Kept. |
| G3 | `G3_Factor_pairs` | 3.OA.C.7 / 4.OA.B.4 | Factor pairs are named in Grade 4 (4.OA.B.4); Grade 3 arrays and unknown factors (3.OA.A.4, 3.OA.B.6) cover most of it. Kept (also Use factor pairs). |
| G3 | `G3_Multiply_by_10` | 3.NBT.A.3 / 4.NBT.A.1 | 3.NBT.A.3 is 1-digit x multiples of 10; 23 x 10 (2-digit x 10) is the same product. Kept. |
| G3 | `G3_Related_facts_multiplication_and_division` | 3.NBT.A.3 / 4.NBT.B.5-6 | 6 x 40 is Grade 3 (3.NBT.A.3) but 3,600 ÷ 4 and 9 x 300 are Grade 4. Kept; Tim to decide (trim the hundreds items or move). |
| G3 | G3 Money (calendar steps without a lesson) | 3.OA.D.8 / 4.MD.A.2 | Convert between riyals and dirhams, Solve problems / Estimate / Calculate with money (W23): money is Grade 2 and Grade 4 (2.MD.C.8, 4.MD.A.2), not Grade 3; whole-riyal word problems fit 3.OA.D.8. Not built yet; kept. |
| G4/G5 | `G4_Common_factors` | 4.OA.B.4 / 6.NS.B.4 | Factors and multiples are Grade 4 (4.OA.B.4); "common" factors/multiples are named in Grade 6 (6.NS.B.4), but Grade 5 needs common multiples for unlike denominators (5.NF.A.1). Kept in G4 and G5 (also Common multiples). |
| G4 | `G4_Convert_units_of_length` | 4.MD.A.1 / 5.MD.A.1 | m/cm/km conversion is Grade 4; millimetres are not listed in 4.MD.A.1. Kept. |
| G5 | `G5_Area_of_a_triangle_counting_squares` | 3.MD.C.6 / 6.G.A.1 | Counting full and half squares is Grade 3 (3.MD.C.6); triangle area is Grade 6. Kept (the formula lessons moved). |
| G5/G4 | G5 Percent lessons (already parked) | 6.RP.A.3 | Understand percentages, Fractions to percentages, Percentage of an amount, etc. were taken off the calendar by the decimals change (27 Nov) and are not linked. Not re-listed under Enrichment; Tim to decide if they should appear there. |

Also for Tim:
- **The calendar changes a lot in places.** G1 W26-W38 (money, multiplication and division, mass and capacity, thirds, time to 5 minutes) and G2 W30-W38 (division, 3/4/8 tables, fractions, mass and capacity) were White Rose Year 2/3 content above the CCSS; those weeks are now review of the grade's own CCSS lessons. G3 had no Addition and Subtraction unit left (it was all 4-digit, 4.NBT.B.4): its W14-W17 slots now review the Grade 2 3-digit add/subtract lessons (2.NBT.B.7, copied in) and G3 rounding/multiplication, so 3.NBT.A.2 (fluency within 1,000) is covered by review lessons plus the "Solve addition and subtraction word problems within 1,000" supplement; a new G3 add/sub unit (3-digit) may be wanted.
- **Review repeats** (the on-grade built lessons ran out): G1 standard W36-W38 (11 slots) and G3 standard W33-W38 (8 slots) reuse a review lesson already placed earlier in that track (marked "repeat" in section 1): the grade has no more built on-grade lessons to review. Every other track (and every priority and intervention track) has no repeat.
- **White Rose end-of-block papers** for whole enrichment blocks are renamed "(enrichment: beyond the grade CCSS, do not give)"; partly affected papers say which questions to skip (window.ASSESS).
- **Percent lessons** (G4/G5) parked by the decimals change are off every calendar and not linked; they were not re-listed under Enrichment. Say if they should be.
- **Non-CCSS but not above grade** (kept): K Days of the week, Months of the year, Before and after; G1 Temperature; G5 end-of-year consolidation lessons.

## 4. Unit tests (enrichment never tested; alignment rule)

- `render_test.py` gate, new rule **alignment** (UNIT_TEST_DESIGN.md "Alignment rule", "Implemented"):
  - an item whose skill's teaching lesson has `L["enrichment"]` FAILS ("never tested"); so no unit test, pre-test, ladder rung or Exam-style item can come from an enrichment lesson or skill;
  - every skill needs a published, on-grade lesson on the calendar by the test week (the unit's last week, or its supplements' last week); New skills are steps of the unit, Ready skills come from earlier units or grades;
  - every item code must be in the school's standards list (`window.CURRICULUM.standards`); no item's grade-level code may first be taught after the test (progression); ladder rungs climb the grades and stay at or below their rung's grade (`tests/ladders.py`);
  - coverage asks only for the standards the unit's lessons teach by the test week; a domain-exam item taught later is carried by the unit that teaches it.
- Report: `lessons/tests/ALIGNMENT.md` (every full gate run): per unit, standard -> teaching lessons (id, week) -> items, then taught-but-not-tested and tested-but-not-taught.
- `unit_map.json` / `.md` rebuilt (build_unit_map.py) from the patched site: no enrichment step in any unit; empty units gone (K Money, K Fractions, G1 Money, G2 Mass and Capacity, Fractions A, Fractions B, G3 Addition and Subtraction, Position and Direction, G4 Negative Numbers). G3.NBT.90 (3-digit word problems) is no longer tested with G3.NBT.1 (TEST_WITH_OVERRIDE): a G3 add/sub unit test is still to be designed.
- Place value pilot: the new gate found 4 gaps, all fixed; tests re-rendered (0 FAIL, 19 WARN, page counts unchanged):
  - G2.NBT.1: the number line lessons are on the calendar in W13 (unit W01-W03): pre item 10 (52 + 30 on a number line) -> "How many hundreds?" (6 flats); post item 7 (37 + 25) -> "Partition 728"; S7 kept in the blueprint with test=False; G2 MD Q7 is carried by the unit that teaches number lines.
  - G5.NBT.1: decimal digit values (W06) and powers of 10 with exponents and decimals (W07, G5 NBT Q2) are taught after the unit (W01-W02): the exponent and decimal items became whole-number items (36 x 100, 4,800 ÷ 10, 52 x 1,000, 27 x 100 and 2,500 ÷ 100, 58 x 10/100/1,000, 4,100 ÷ 10), the two decimal Exam-style items use 26,371 and 45,382, and the Explain item is "Sam says 45 x 100 = 450".
  - K.NBT.2 and G3.NBT.1 already left out the above-grade steps (2-digit compare; numbers to 10,000, rounding to 1,000); the gate now enforces it. G4.NBT.5 Negative Numbers (6.NS) has no test and its Units unit is gone.

## 5. Gate results (27 Nov)

- Every changed lesson (250 marked enrichment, 44 mixed, all K, G1 money boxes) re-rendered with render_site.py and gated with `P.check(x)` + `P.fractions(x)` (audit + layout + slash fractions).
- **Audit and layout: all clean** (the last layout FAILs, G1 Add and subtract 10s base 10 picture and G4 Compare calculations answer line, were fixed; G5 Vertically opposite angles shard time-out re-gated clean).
- **Slash fractions:** only slide strings that were already on drafts-w09 before this work (not touched here) remain:
  - mixed lessons: G3 Factor pairs, G4 Perimeter of rectilinear shapes, G5 Calculate angles;
  - moved (enrichment) lessons: G2 Fractions and scales, G2 Partition the whole, G3 Checking strategies, G3 Describe position using coordinates, G3 Roman numerals, G3 Thousands, G3 Add and subtract 1s/10s/100s/1,000s, G3 Number line to 10,000, G3 Subtract two 4-digit numbers (no exchange), G3 Informal written methods, G3 Multiply 2-digit by 1-digit, G3 Number lines with mixed numbers, G4 Cube numbers, G4 Find the difference, G4 Cubic centimetres, G4 Multiply 4-digit by 2-digit, G4 Translation, G5 Angles in a triangle, G5 Nets of 3D shapes.
- Not changed this pass (see section 2 list): G1 cm-ruler items, G3 Round to the nearest 10, 100 or 1,000 (1,000 items), G3 Related facts (4.NBT items).
- Unit tests: `render_test.py` place value pilot 0 FAIL, 19 WARN; all 7 units and the ladder PASS; decimals check clean.
