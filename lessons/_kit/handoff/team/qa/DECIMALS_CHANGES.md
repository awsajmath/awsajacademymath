# Decimals start where the CCSS starts them (branch dc1, 27 Nov 2026)

Tim: "decimals need to start both for lessons and also for assessment where they do in the CCSS not in WRM".
CCSS: G3 no decimals (3.NF fractions only). G4 tenths and hundredths only (4.NF.C.5-7; money and measures 4.MD.A.2).
G5 thousandths, rounding, operations to hundredths, powers of 10 (5.NBT.A.1-4, 5.NBT.B.7). Percentages are G6 (6.RP.A.3c).

Checks after the change: `check_decimals.py` (new, every lesson on the calendar): **0 FAIL, 0 WARN**. On the
101 changed lessons (`audit.py`): **0 missing**. check_layout: see section 5 (no FAIL is in a changed box).

## 1. Audit: every calendar lesson with decimals or percentages (PK-G5)
PK, K, G1, G2: no decimal or percentage lesson on the calendar. Weeks are from the site pacing before the change.

| Lesson | Grade | Week (S standard, P priority, I intervention) | Content (site CCSS tags) | CCSS grade of the content | Action |
|---|---|---|---|---|---|
| Tenths as fractions<br>`G3_Tenths_as_fractions` | G3 | I W30; S W33; P W33 | 3.NF.A.1 | G4 (4.NF.C.6) | Off the G3 calendar. Taught in G4 W17 (copied in, file kept as G3_*). G3 slot: G3 review lesson. |
| Tenths as decimals<br>`G3_Tenths_as_decimals` | G3 | I W32; S W33; P W33 | 3.NF.A.1 4.NF.C.6 | G4 (4.NF.C.6) | Off the G3 calendar. Taught in G4 W17 (copied in, file kept as G3_*). G3 slot: G3 review lesson. |
| Tenths on a place value chart<br>`G3_Tenths_on_a_place_value_chart` | G3 | S W33; I W33; P W34 | 3.NF.A.1 4.NF.C.6 | G4 (4.NF.C.6) | Off the G3 calendar. Taught in G4 W18 (copied in, file kept as G3_*). G3 slot: G3 review lesson. |
| Tenths on a number line<br>`G3_Tenths_on_a_number_line` | G3 | S W34; P W34; I W35 | 3.NF.A.2 4.NF.C.6 | G4 (4.NF.C.6) | Off the G3 calendar. Taught in G4 W18 (copied in, file kept as G3_*). G3 slot: G3 review lesson. |
| Divide a 1-digit number by 10<br>`G3_Divide_a_1digit_number_by_10` | G3 | S W34; P W34 | 4.NF.C.6 5.NBT.A.2 | G5 (5.NBT.A.2) | Off the G3 calendar; file kept, not linked. G5 teaches it (G5_Divide_by_10_100_and_1000). G3 slot: G3 review lesson. |
| Divide a 2-digit number by 10<br>`G3_Divide_a_2digit_number_by_10` | G3 | S W34 | 4.NF.C.6 5.NBT.A.2 | G5 (5.NBT.A.2) | Off the G3 calendar; file kept, not linked. G5 teaches it (G5_Divide_by_10_100_and_1000). G3 slot: G3 review lesson. |
| Hundredths as fractions<br>`G3_Hundredths_as_fractions` | G3 | S W34; P W35; I W36 | 3.NF.A.1 4.NF.C.5 | G4 (4.NF.C.5) | Off the G3 calendar. Taught in G4 W18 (copied in, file kept as G3_*). G3 slot: G3 review lesson. |
| Hundredths as decimals<br>`G3_Hundredths_as_decimals` | G3 | S W34; P W35 | 3.NF.A.1 4.NF.C.6 | G4 (4.NF.C.6) | Off the G3 calendar. Taught in G4 W18 (copied in, file kept as G3_*). G3 slot: G3 review lesson. |
| Hundredths on a place value chart<br>`G3_Hundredths_on_a_place_value_chart` | G3 | S W35 | 3.NF.A.1 4.NF.C.6 | G4 (4.NF.C.6) | Off the G3 calendar. Taught in G4 W18 (copied in, file kept as G3_*). G3 slot: G3 review lesson. |
| Divide a 1- or 2-digit number by 100<br>`G3_Divide_a_1_or_2digit_number_by_100` | G3 | S W35 | 4.NF.C.6 5.NBT.A.2 | G5 (5.NBT.A.2) | Off the G3 calendar; file kept, not linked. G5 teaches it (G5_Divide_by_10_100_and_1000). G3 slot: G3 review lesson. |
| Make a whole with tenths<br>`G3_Make_a_whole_with_tenths` | G3 | S W35; P W36; I W38 | 3.NF.A.1 4.NF.C.6 | G4 (4.NF.C.6) | Off the G3 calendar; file kept, not linked. G4 covers it in Decimals up to 2 decimal places and the equivalent fractions and decimals lessons. G3 slot: G3 review lesson. |
| Make a whole with hundredths<br>`G3_Make_a_whole_with_hundredths` | G3 | S W35; P W36 | 3.NF.A.1 4.NF.C.6 | G4 (4.NF.C.6) | Off the G3 calendar; file kept, not linked. G4 covers it in Decimals up to 2 decimal places and the equivalent fractions and decimals lessons. G3 slot: G3 review lesson. |
| Partition decimals<br>`G3_Partition_decimals` | G3 | S W36 | 4.NF.C.6 5.NBT.A.3.A | G4 (4.NF.C.6; expanded form 5.NBT.A.3a) | Off the G3 calendar; file kept, not linked. G4 covers it in Decimals up to 2 decimal places and the equivalent fractions and decimals lessons. G3 slot: G3 review lesson. |
| Flexibly partition decimals<br>`G3_Flexibly_partition_decimals` | G3 | S W36 | 4.NF.C.6 5.NBT.A.3.A | G4 (4.NF.C.6; expanded form 5.NBT.A.3a) | Off the G3 calendar; file kept, not linked. G4 covers it in Decimals up to 2 decimal places and the equivalent fractions and decimals lessons. G3 slot: G3 review lesson. |
| Halves and quarters as decimals<br>`G3_Halves_and_quarters_as_decimals` | G3 | S W36 | 3.NF.A.1 4.NF.C.6 | G4 (4.NF.C.6) | Off the G3 calendar. Taught in G4 W20 (copied in, file kept as G3_*). G3 slot: G3 review lesson. |
| Compare decimals<br>`G3_Compare_decimals` | G3 | S W36; P W36 | 4.NF.C.7 | G4 (4.NF.C.7) | Off the G3 calendar. Taught in G4 W20 (copied in, file kept as G3_*). G3 slot: G3 review lesson. |
| Order decimals<br>`G3_Order_decimals` | G3 | S W36; P W37 | 4.NF.C.7 | G4 (4.NF.C.7) | Off the G3 calendar. Taught in G4 W20 (copied in, file kept as G3_*). G3 slot: G3 review lesson. |
| Round to the nearest whole number<br>`G3_Round_to_the_nearest_whole_number` | G3 | S W37; P W37 | 4.NF.C.6 5.NBT.A.4 | G5 (5.NBT.A.4) | Off the G3 calendar; file kept, not linked. G5 teaches it (G5_Round_decimals). G3 slot: G3 review lesson. |
| Write money using decimals<br>`G3_Write_money_using_decimals` | G3 | S W37; P W37 | 4.MD.A.2 4.NF.C.6 | G4 (4.MD.A.2, 4.NF.C.6) | Off the G3 calendar. Taught in G4 W20 (copied in, file kept as G3_*). G3 slot: G3 review lesson. |
| Place value: 10 times and one tenth of a digit's value<br>`G4_Place_value_10_times_and_one_tenth` | G4 | S W05; P W06; I W06 | 4.NBT.A.1 5.NBT.A.1 | G4 whole numbers (4.NBT.A.1) | Kept (whole numbers only; checked: no decimals). |
| Decimals up to 2 decimal places<br>`G4_Decimals_up_to_2_decimal_places` | G4 | S W17; P W17; I W17 | 4.NF.C.6 | G4 (4.NF.C.6) | Kept, moved to W19 (after the G3 tenths and hundredths lessons). Checked: tenths and hundredths only. |
| Equivalent fractions and decimals (tenths)<br>`G4_Equivalent_fractions_and_decimals_tenths` | G4 | S W17; P W18; I W18 | 4.NF.C.6 | G4 (4.NF.C.6) | Kept, moved to W19 (after the G3 tenths and hundredths lessons). Checked: tenths and hundredths only. |
| Tenths on a number line (copied in from G3)<br>`G3_Tenths_on_a_number_line` | G4 | S W18; P W18; I W18 | 3.NF.A.2 4.NF.C.6 | G4 (4.NF.C.6) | Kept (G3 lesson copied in), moved to W18 after Tenths as fractions/decimals and Tenths on a place value chart. |
| Equivalent fractions and decimals (hundredths)<br>`G4_Equivalent_fractions_and_decimals_hundredths` | G4 | S W18; P W18; I W19 | 4.NF.C.6 | G4 (4.NF.C.6) | Kept, moved to W19 (after the G3 tenths and hundredths lessons). Checked: tenths and hundredths only. |
| Add tenths and hundredths (rename tenths as hundredths)<br>`G4_Add_tenths_and_hundredths` | G4 | S W18; P W19; I W19 | 4.NF.C.5 | G5 (5.NBT.B.7) | Kept, moved to W19 (after the G3 tenths and hundredths lessons). Checked: tenths and hundredths only. |
| Equivalent fractions and decimals<br>`G4_Equivalent_fractions_and_decimals` | G4 | S W18; P W19; I W19 | 4.NF.C.6 | G4 (4.NF.C.6) | Kept, moved to W19 (after the G3 tenths and hundredths lessons). Checked: tenths and hundredths only. |
| Thousandths as fractions<br>`G4_Thousandths_as_fractions` | G4 | S W18; P W19 | 4.NF.C.6 5.NBT.A.3 | G5 (5.NBT.A.1-3) | Off the G4 calendar; file kept, not linked. G5 teaches it (Place value within 1, Place value - integers and decimals, Read and write decimals to thousandths, Order and compare any decimals). Slot: G4 tenths/hundredths lessons. |
| Thousandths as decimals<br>`G4_Thousandths_as_decimals` | G4 | S W19; P W20 | 4.NBT.A.1 5.NBT.A.3 | G5 (5.NBT.A.1-3) | Off the G4 calendar; file kept, not linked. G5 teaches it (Place value within 1, Place value - integers and decimals, Read and write decimals to thousandths, Order and compare any decimals). Slot: G4 tenths/hundredths lessons. |
| Thousandths on a place value chart<br>`G4_Thousandths_on_a_place_value_chart` | G4 | S W19; P W20 | 4.NBT.A.1 5.NBT.A.3 | G5 (5.NBT.A.1-3) | Off the G4 calendar; file kept, not linked. G5 teaches it (Place value within 1, Place value - integers and decimals, Read and write decimals to thousandths, Order and compare any decimals). Slot: G4 tenths/hundredths lessons. |
| Order and compare decimals (same number of decimal places)<br>`G4_Order_and_compare_decimals_same_number_of_decimal_places` | G4 | S W19; P W20; I W20 | 4.NF.C.7 5.NBT.A.3 | G4 (4.NF.C.7) | Off the G4 calendar; file kept, not linked. G5 teaches it (Place value within 1, Place value - integers and decimals, Read and write decimals to thousandths, Order and compare any decimals). Slot: G4 tenths/hundredths lessons. |
| Order and compare any decimals with up to 3 decimal places<br>`G4_Order_and_compare_any_decimals_with_up_to_3_decimal_places` | G4 | S W19; I W20; P W21 | 4.NF.C.7 5.NBT.A.3 | G5 (5.NBT.A.1-3) | Off the G4 calendar. Already taught in G5 W06 (copied in). Slot: G4 tenths/hundredths lessons. |
| Understand percentages<br>`G4_Understand_percentages` | G4 | S W20; P W21; I W21 | 4.NF.C.6 6.RP.A.3 | G6 (6.RP.A.3c) | Off the G4 calendar; file kept, not linked (percentages are G6). Slot: G3 compare/order/halves and quarters/money lessons (W20). |
| Percentages as fractions<br>`G4_Percentages_as_fractions` | G4 | S W20 | 4.NF.C.6 6.RP.A.3 | G6 (6.RP.A.3c) | Off the G4 calendar; file kept, not linked (percentages are G6). Slot: G3 compare/order/halves and quarters/money lessons (W20). |
| Percentages as decimals<br>`G4_Percentages_as_decimals` | G4 | S W20 | 4.NF.C.6 6.RP.A.3 | G6 (6.RP.A.3c) | Off the G4 calendar; file kept, not linked (percentages are G6). Slot: G3 compare/order/halves and quarters/money lessons (W20). |
| Equivalent fractions, decimals and percentages<br>`G4_Equivalent_fractions_decimals_and_percentages` | G4 | S W20; P W21; I W21 | 4.NF.C.5 4.NF.C.6 6.RP.A.3 | G6 (6.RP.A.3c) | Off the G4 calendar; file kept, not linked (percentages are G6). Slot: G3 compare/order/halves and quarters/money lessons (W20). |
| Multiply by 10, 100 and 1,000<br>`G4_Multiply_by_10_100_and_1000` | G4 | I W32; S W34; P W34 | 4.NBT.A.1 5.NBT.A.2 | G5 (5.NBT.A.2) | Off the G4 calendar; file kept, not linked. G5 teaches it (G5 W05-W09 decimals unit). Slot: G4 review lesson. |
| Round to 1 decimal place<br>`G4_Round_to_1_decimal_place` | G4 | S W33; P W33 | 5.NBT.A.4 | G5 (5.NBT.A.4) | Off the G4 calendar; file kept, not linked. G5 teaches it (G5_Round_decimals). Slot: G4 review lesson. |
| Use known facts to add and subtract decimals within 1<br>`G4_Use_known_facts_to_add_and_subtract_decimals_within_1` | G4 | S W34; P W35 | 4.NBT.B.4 5.NBT.B.7 | G5 (5.NBT.B.7) | Off the G4 calendar. Taught in G5 W35 (copied in). G4 slot: G4 review lesson. |
| Add and subtract decimals across 1<br>`G4_Add_and_subtract_decimals_across_1` | G4 | I W34; S W35; P W35 | 4.NBT.B.4 5.NBT.B.7 | G5 (5.NBT.B.7) | Off the G4 calendar. Taught in G5 W35 (copied in). G4 slot: G4 review lesson. |
| Complements to 1<br>`G4_Complements_to_1` | G4 | S W35 | 5.NBT.B.7 | G5 (5.NBT.B.7) | Off the G4 calendar. Taught in G5 W35 (copied in). G4 slot: G4 review lesson. |
| Add decimals with the same number of decimal places<br>`G4_Add_decimals_with_the_same_number_of_decimal_places` | G4 | S W35; I W35; P W36 | 4.NBT.B.4 5.NBT.B.7 | G5 (5.NBT.B.7) | Off the G4 calendar; file kept, not linked. G5 teaches it (Place value within 1, Place value - integers and decimals, Read and write decimals to thousandths, Order and compare any decimals). Slot: G4 tenths/hundredths lessons. |
| Subtract decimals with the same number of decimal places<br>`G4_Subtract_decimals_with_the_same_number_of_decimal_places` | G4 | S W35; P W36; I W36 | 4.NBT.B.4 5.NBT.B.7 | G5 (5.NBT.B.7) | Off the G4 calendar; file kept, not linked. G5 teaches it (Place value within 1, Place value - integers and decimals, Read and write decimals to thousandths, Order and compare any decimals). Slot: G4 tenths/hundredths lessons. |
| Add decimals with different numbers of decimal places<br>`G4_Add_decimals_with_different_numbers_of_decimal_places` | G4 | S W35 | 4.NBT.B.4 5.NBT.B.7 | G5 (5.NBT.B.7) | Off the G4 calendar. Taught in G5 W35 (copied in). G4 slot: G4 review lesson. |
| Subtract decimals with different numbers of decimal places<br>`G4_Subtract_decimals_with_different_numbers_of_decimal_places` | G4 | S W36 | 4.NBT.B.4 5.NBT.B.7 | G5 (5.NBT.B.7) | Off the G4 calendar. Taught in G5 W36 (copied in). G4 slot: G4 review lesson. |
| Efficient strategies for adding and subtracting decimals<br>`G4_Efficient_strategies_for_adding_and_subtracting_decimals` | G4 | S W36 | 4.NBT.B.4 5.NBT.B.7 | G5 (5.NBT.B.7) | Off the G4 calendar. Taught in G5 W36 (copied in). G4 slot: G4 review lesson. |
| Decimal sequences<br>`G4_Decimal_sequences` | G4 | S W36 | 4.OA.C.5 5.NBT.B.7 | G5 (5.NBT.B.7) | Off the G4 calendar. Taught in G5 W36 (copied in). G4 slot: G4 review lesson. |
| Divide by 10, 100 and 1,000<br>`G4_Divide_by_10_100_and_1000` | G4 | S W36; P W37; I W38 | 4.NBT.A.1 5.NBT.A.2 | G5 (5.NBT.A.2) | Off the G4 calendar; file kept, not linked. G5 teaches it (G5 W05-W09 decimals unit). Slot: G4 review lesson. |
| Multiply and divide decimals - missing values<br>`G4_Multiply_and_divide_decimals_missing_values` | G4 | S W36 | 5.NBT.A.2 | G5 (5.NBT.A.2) | Off the G4 calendar. Taught in G5 W37 (copied in). G4 slot: G4 review lesson. |
| Place value - integers and decimals<br>`G5_Place_value_integers_and_decimals` | G5 | S W05; P W06; I W06 | 5.NBT.A.1 5.NBT.A.3 | G5 (5.NBT.A.1-3) | Kept (G5 CCSS). |
| Read and write decimals to thousandths in word form and expanded form<br>`G5_Read_write_decimals_thousandths` | G5 | S W06; P W06; I W06 | 5.NBT.A.3.A | G5 (5.NBT.A.1-3) | Kept (G5 CCSS). |
| Order and compare any decimals with up to 3 decimal places (copied in from G4)<br>`G4_Order_and_compare_any_decimals_with_up_to_3_decimal_places` | G5 | S W06; P W07; I W07 | 4.NF.C.7 5.NBT.A.3 | G5 (5.NBT.A.1-3) | Kept (G5 CCSS). |
| Round decimals<br>`G5_Round_decimals` | G5 | S W06; P W07 | 5.NBT.A.4 | G5 (5.NBT.A.4) | Kept (G5 CCSS). |
| Add and subtract decimals<br>`G5_Add_and_subtract_decimals` | G5 | S W07; P W07; I W07 | 5.NBT.B.7 | G5 (5.NBT.B.7) | Kept (G5 CCSS). |
| Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern<br>`G5_Powers_of_10_with_exponents` | G5 | S W07; P W08; I W08 | 5.NBT.A.2 | G5 (5.NBT.A.1-3) | Kept (G5 CCSS). |
| Multiply decimals by integers<br>`G5_Multiply_decimals_by_integers` | G5 | S W08; P W08; I W08 | 5.NBT.B.7 | G5 (5.NBT.B.7) | Kept (G5 CCSS). |
| Multiply decimals by decimals<br>`G5_Multiply_decimals_by_decimals` | G5 | S W08; P W09; I W09 | 5.NBT.B.7 | G5 (5.NBT.B.7) | Kept (G5 CCSS). |
| Divide decimals by integers<br>`G5_Divide_decimals_by_integers` | G5 | S W08; P W09; I W09 | 5.NBT.B.7 | G5 (5.NBT.B.7) | Kept (G5 CCSS). |
| Divide by a decimal<br>`G5_Divide_by_a_decimal` | G5 | S W08; P W09; I W09 | 5.NBT.B.7 | G5 (5.NBT.B.7) | Kept (G5 CCSS). |
| Multiply and divide decimals in context<br>`G5_Multiply_and_divide_decimals_in_context` | G5 | S W09; P W09 | 5.NBT.B.7 | G5 (5.NBT.B.7) | Kept (G5 CCSS). |
| Decimal and fraction equivalents<br>`G5_Decimal_and_fraction_equivalents` | G5 | S W19; P W19; I W19 | 5.NF.B.3 4.NF.C.6 | G5 (5.NF.B.3; 4.NF.C.6) | Kept (G5 CCSS). |
| Fractions as division<br>`G5_Fractions_as_division` | G5 | S W19; P W19; I W19 | 5.NF.B.3 | G5 (5.NF.B.3; 4.NF.C.6) | Kept (G5 CCSS). |
| Understand percentages<br>`G5_Understand_percentages` | G5 | S W35; P W35 | 6.RP.A.3 | G6 (6.RP.A.3c) | Off the G5 calendar; file kept, not linked (percentages are G6). Slot: G4 decimal + and - lessons (copied in). |
| Fractions to percentages<br>`G5_Fractions_to_percentages` | G5 | S W35; P W35 | 6.RP.A.3 | G6 (6.RP.A.3c) | Off the G5 calendar; file kept, not linked (percentages are G6). Slot: G4 decimal + and - lessons (copied in). |
| Equivalent fractions, decimals and percentages<br>`G5_Equivalent_fractions_decimals_and_percentages` | G5 | S W35; P W36; I W36 | 4.NF.C.6 6.RP.A.3 | G6 (6.RP.A.3c) | Off the G5 calendar; file kept, not linked (percentages are G6). Slot: G4 decimal + and - lessons (copied in). |
| Order fractions, decimals and percentages<br>`G5_Order_fractions_decimals_and_percentages` | G5 | S W35; P W36 | 4.NF.A.2 6.RP.A.3 | G6 (6.RP.A.3c) | Off the G5 calendar; file kept, not linked (percentages are G6). Slot: G4 decimal + and - lessons (copied in). |
| Percentages - missing values<br>`G5_Percentages_missing_values` | G5 | S W36; P W37 | 6.RP.A.3 | G6 (6.RP.A.3c) | Off the G5 calendar; file kept, not linked (percentages are G6). Slot: G4 decimal + and - lessons (copied in). |
| Percentage of an amount – one step<br>`G5_Percentage_of_an_amount_one_step` | G5 | S W36; P W37 | 6.RP.A.3 | G6 (6.RP.A.3c) | Off the G5 calendar; file kept, not linked (percentages are G6). Slot: G4 decimal + and - lessons (copied in). |
| Percentage of an amount – multi-step<br>`G5_Percentage_of_an_amount_multi_step` | G5 | S W36; P W37 | 6.RP.A.3 | G6 (6.RP.A.3c) | Off the G5 calendar; file kept, not linked (percentages are G6). Slot: G4 decimal + and - lessons (copied in). |
| Pie charts with percentages<br>`G5_Pie_charts_with_percentages` | G5 | S W37 | 6.RP.A.3 | G6 (6.RP.A.3c) | Off the G5 calendar; file kept, not linked (percentages are G6). Slot: G4 decimal + and - lessons (copied in). |
| Multiply by 10, 100 and 1,000 (autumn, whole numbers)<br>`G4_Multiply_by_10_100_and_1000` | G4 | S W05 | 4.NBT.A.1 5.NBT.A.2 | G4 (4.NBT.A.1); the linked lesson file was decimal (5.NBT.A.2) | Kept. Lesson file rewritten as whole numbers (4.NBT.A.1, WRM Y5 Autumn B3); decimal version is G5's own lesson. |
| Divide by 10, 100 and 1,000 (autumn, whole numbers)<br>`G4_Divide_by_10_100_and_1000` | G4 | S W06 | 4.NBT.A.1 5.NBT.A.2 | G4 (4.NBT.A.1); the linked lesson file was decimal (5.NBT.A.2) | Kept. Lesson file rewritten as whole numbers (4.NBT.A.1, WRM Y5 Autumn B3); decimal version is G5's own lesson. |
| Place value within 1<br>`G5_Place_value_within_1` | G5 | S W05 | 5.NBT.A.1 5.NBT.A.3 | G5 (5.NBT.A.1-3) | Kept (G5 CCSS). |
| Multiply by 10, 100 and 1,000<br>`G5_Multiply_by_10_100_and_1000` | G5 | S W07 | 5.NBT.A.2 | G5 (5.NBT.A.2) | Kept (G5 CCSS). |
| Divide by 10, 100 and 1,000<br>`G5_Divide_by_10_100_and_1000` | G5 | S W07 | 5.NBT.A.2 5.NBT.B.7 | G5 (5.NBT.A.2) | Kept (G5 CCSS). |

## 2. Calendar changes (site data, all three tracks)
Script: `lessons/_kit/patch_site_decimals.py` (idempotent; decodes index.html `__data`, edits PACING, CURRICULUM
(Units tab) and ASSESS, re-encodes; same pacing edits to handoff/scripts/pacing.json; schedule.json rebuilt).

- **G3 W30-W38:** 19 decimal steps off. Freed slots get G3 CCSS review lessons (marked review, `rv`): 6, 7, 9 times-table
  facts; Factor pairs; Two-step word problems; Fractions on a number line (G2); Equivalent fractions on a number line;
  Equivalent fraction families; Compare and order non-unit fractions (G2); Understand improper fractions; Count squares;
  Area as multiplication; Distributive and additive area; Perimeter of regular polygons; Hours, minutes and seconds; Add
  and subtract mass (G2); Interpret charts; Comparison, sum and difference; Build a line plot (3.OA, 3.NF, 3.MD gaps
  from gaps_by_lesson.md / coverage.json). Units tab: Decimals A and B units and "Write money using decimals" leave G3.
- **G4 W17-W20 (standard):** W17 fractions + Tenths as fractions, Tenths as decimals (G3); W18 Tenths on a place value
  chart, Tenths on a number line, Hundredths as fractions, Hundredths as decimals, Hundredths on a place value chart (G3);
  W19 Decimals up to 2 dp, Equivalent fractions and decimals (tenths, hundredths, both), Add tenths and hundredths;
  W20 Halves and quarters as decimals, Compare decimals, Order decimals, Write money using decimals (G3). Thousandths,
  rounding, percentages off. Priority/intervention tracks: same removals, G3 lessons in.
- **G4 W32-W38:** decimal + − × ÷ (WRM Y5 block 12) and rounding off; G4 review lessons in (numbers to 1,000,000,
  compare, round, column + −, × and ÷, fraction × whole, measurement word problems, area, angles).
- **G4 support pills:** decimal pills before W17 and all percentage pills removed (12 pill groups).
- **G5 W35-W37:** percentage lessons and Pie charts with percentages off; in: the 8 G4 decimal + − lessons (copied in):
  known facts within 1, complements to 1, across 1, add/subtract different dp, efficient strategies, decimal sequences,
  multiply/divide missing values. Units: "Fractions, Decimals and Percentages" -> "Fractions and Decimals".
- **Units tab G4:** "Decimals and Percentages" -> "Decimals (tenths and hundredths)" (G3 steps shown as "Y4/Gr.3 · ...");
  G4 NBT "Decimals" unit removed (now G5 NBT Decimals, "Y5/Gr.4 · ..." steps).
- **Assessment lists (ASSESS):** G3 Decimals A/B papers moved to G4; G4 decimal + − paper moved to G5; G3 money, G4
  decimals and percentages, G5 FDP papers renamed with which questions to skip.

<details><summary>Full change log (237 lines)</summary>

```
G3 W33 standard: out "Tenths as fractions"
G3 W33 standard: in  "6 times-table and division facts" (review)
G3 W33 standard: out "Tenths as decimals"
G3 W33 standard: in  "7 times-table and division facts" (review)
G3 W33 standard: out "Tenths on a place value chart"
G3 W33 standard: in  "9 times-table and division facts" (review)
G3 W34 standard: out "Tenths on a number line"
G3 W34 standard: in  "Factor pairs" (review)
G3 W34 standard: out "Divide a 1-digit number by 10"
G3 W34 standard: in  "Two-step word problems with the four operations" (review)
G3 W34 standard: out "Divide a 2-digit number by 10"
G3 W34 standard: in  "Fractions on a number line" (copied in from G2) (review)
G3 W34 standard: out "Hundredths as fractions"
G3 W34 standard: in  "Equivalent fractions on a number line" (review)
G3 W34 standard: out "Hundredths as decimals"
G3 W34 standard: in  "Equivalent fraction families" (review)
G3 W35 standard: out "Hundredths on a place value chart"
G3 W35 standard: in  "Compare and order non-unit fractions" (copied in from G2) (review)
G3 W35 standard: out "Divide a 1- or 2-digit number by 100"
G3 W35 standard: in  "Understand improper fractions" (review)
G3 W35 standard: out "Make a whole with tenths"
G3 W35 standard: in  "Count squares" (review)
G3 W35 standard: out "Make a whole with hundredths"
G3 W35 standard: in  "Area as multiplication" (review)
G3 W36 standard: out "Partition decimals"
G3 W36 standard: in  "Distributive and additive area" (review)
G3 W36 standard: out "Flexibly partition decimals"
G3 W36 standard: in  "Perimeter of regular polygons" (review)
G3 W36 standard: out "Halves and quarters as decimals"
G3 W36 standard: in  "Hours, minutes and seconds" (review)
G3 W36 standard: out "Compare decimals"
G3 W36 standard: in  "Add and subtract mass" (copied in from G2) (review)
G3 W36 standard: out "Order decimals"
G3 W36 standard: in  "Interpret charts" (review)
G3 W37 standard: out "Round to the nearest whole number"
G3 W37 standard: in  "Comparison, sum and difference" (review)
G3 W37 standard: out "Write money using decimals"
G3 W37 standard: in  "Build a line plot from inch measurements" (review)
G3 W33 priority: out "Tenths as fractions"
G3 W33 priority: in  "6 times-table and division facts" (review)
G3 W33 priority: out "Tenths as decimals"
G3 W33 priority: in  "7 times-table and division facts" (review)
G3 W34 priority: out "Tenths on a place value chart"
G3 W34 priority: in  "9 times-table and division facts" (review)
G3 W34 priority: out "Tenths on a number line"
G3 W34 priority: in  "Factor pairs" (review)
G3 W34 priority: out "Divide a 1-digit number by 10"
G3 W34 priority: in  "Two-step word problems with the four operations" (review)
G3 W35 priority: out "Hundredths as fractions"
G3 W35 priority: in  "Fractions on a number line" (copied in from G2) (review)
G3 W35 priority: out "Hundredths as decimals"
G3 W35 priority: in  "Equivalent fractions on a number line" (review)
G3 W36 priority: out "Make a whole with tenths"
G3 W36 priority: in  "Equivalent fraction families" (review)
G3 W36 priority: out "Make a whole with hundredths"
G3 W36 priority: in  "Compare and order non-unit fractions" (copied in from G2) (review)
G3 W36 priority: out "Compare decimals"
G3 W36 priority: in  "Understand improper fractions" (review)
G3 W37 priority: out "Order decimals"
G3 W37 priority: in  "Count squares" (review)
G3 W37 priority: out "Round to the nearest whole number"
G3 W37 priority: in  "Area as multiplication" (review)
G3 W37 priority: out "Write money using decimals"
G3 W37 priority: in  "Distributive and additive area" (review)
G3 W30 intervention: out "Tenths as fractions"
G3 W30 intervention: in  "6 times-table and division facts" (review)
G3 W32 intervention: out "Tenths as decimals"
G3 W32 intervention: in  "7 times-table and division facts" (review)
G3 W33 intervention: out "Tenths on a place value chart"
G3 W33 intervention: in  "9 times-table and division facts" (review)
G3 W35 intervention: out "Tenths on a number line"
G3 W35 intervention: in  "Factor pairs" (review)
G3 W36 intervention: out "Hundredths as fractions"
G3 W36 intervention: in  "Two-step word problems with the four operations" (review)
G3 W38 intervention: out "Make a whole with tenths"
G3 W38 intervention: in  "Fractions on a number line" (copied in from G2) (review)
G4 W17 standard: out "Decimals up to 2 decimal places"
G4 W17 standard: out "Equivalent fractions and decimals (tenths)"
G4 W17 standard: in  "Tenths as fractions" (copied in from G3)
G4 W17 standard: in  "Tenths as decimals" (copied in from G3)
G4 W18 standard: out "Equivalent fractions and decimals (hundredths)"
G4 W18 standard: out "Add tenths and hundredths (rename tenths as hundredths)"
G4 W18 standard: out "Equivalent fractions and decimals"
G4 W18 standard: out "Thousandths as fractions"
G4 W18 standard: in  "Tenths on a place value chart" (copied in from G3)
G4 W18 standard: in  "Hundredths as fractions" (copied in from G3)
G4 W18 standard: in  "Hundredths as decimals" (copied in from G3)
G4 W18 standard: in  "Hundredths on a place value chart" (copied in from G3)
G4 W19 standard: out "Thousandths as decimals"
G4 W19 standard: out "Thousandths on a place value chart"
G4 W19 standard: out "Order and compare decimals (same number of decimal places)"
G4 W19 standard: out "Order and compare any decimals with up to 3 decimal places"
G4 W19 standard: in  "Decimals up to 2 decimal places"
G4 W19 standard: in  "Equivalent fractions and decimals (tenths)"
G4 W19 standard: in  "Equivalent fractions and decimals (hundredths)"
G4 W19 standard: in  "Add tenths and hundredths (rename tenths as hundredths)"
G4 W19 standard: in  "Equivalent fractions and decimals"
G4 W20 standard: out "Understand percentages"
G4 W20 standard: out "Percentages as fractions"
G4 W20 standard: out "Percentages as decimals"
G4 W20 standard: out "Equivalent fractions, decimals and percentages"
G4 W20 standard: in  "Halves and quarters as decimals" (copied in from G3)
G4 W20 standard: in  "Compare decimals" (copied in from G3)
G4 W20 standard: in  "Order decimals" (copied in from G3)
G4 W20 standard: in  "Write money using decimals" (copied in from G3)
G4 W19 priority: out "Thousandths as fractions"
G4 W19 priority: in  "Hundredths as decimals" (copied in from G3)
G4 W20 priority: out "Thousandths as decimals"
G4 W20 priority: in  "Compare decimals" (copied in from G3)
G4 W20 priority: out "Thousandths on a place value chart"
G4 W20 priority: in  "Order decimals" (copied in from G3)
G4 W20 priority: out "Order and compare decimals (same number of decimal places)"
G4 W20 priority: in  "Write money using decimals" (copied in from G3)
G4 W21 priority: out "Order and compare any decimals with up to 3 decimal places"
G4 W21 priority: in  "Halves and quarters as decimals" (copied in from G3)
G4 W21 priority: out "Understand percentages"
G4 W21 priority: out "Equivalent fractions, decimals and percentages"
G4 W20 intervention: out "Order and compare decimals (same number of decimal places)"
G4 W20 intervention: in  "Hundredths as decimals" (copied in from G3)
G4 W20 intervention: out "Order and compare any decimals with up to 3 decimal places"
G4 W20 intervention: in  "Compare decimals" (copied in from G3)
G4 W21 intervention: out "Understand percentages"
G4 W21 intervention: in  "Order decimals" (copied in from G3)
G4 W21 intervention: out "Equivalent fractions, decimals and percentages"
G4 W21 intervention: in  "Write money using decimals" (copied in from G3)
G4 W33 standard: out "Round to the nearest whole number"
G4 W33 standard: in  "Read and write numbers to 1,000,000" (review)
G4 W33 standard: out "Round to 1 decimal place"
G4 W33 standard: in  "Compare and order numbers to 1,000,000" (review)
G4 W34 standard: out "Multiply by 10, 100 and 1,000"
G4 W34 standard: in  "Round within 1,000,000" (review)
G4 W34 standard: out "Use known facts to add and subtract decimals within 1"
G4 W34 standard: in  "Add whole numbers with more than four digits" (review)
G4 W35 standard: out "Complements to 1"
G4 W35 standard: in  "Subtract whole numbers with more than four digits" (review)
G4 W35 standard: out "Add and subtract decimals across 1"
G4 W35 standard: in  "Multiply up to a 4-digit number by a 1-digit number" (review)
G4 W35 standard: out "Add decimals with the same number of decimal places"
G4 W35 standard: in  "Multiply a 2-digit number by a 2-digit number" (review)
G4 W35 standard: out "Subtract decimals with the same number of decimal places"
G4 W35 standard: in  "Divide a 4-digit number by a 1-digit number" (review)
G4 W35 standard: out "Add decimals with different numbers of decimal places"
G4 W35 standard: in  "Multiply a non-unit fraction by an integer" (review)
G4 W36 standard: out "Subtract decimals with different numbers of decimal places"
G4 W36 standard: in  "Measurement word problems: distance, time, mass, money and capacity" (review)
G4 W36 standard: out "Efficient strategies for adding and subtracting decimals"
G4 W36 standard: in  "Area of rectangles" (review)
G4 W36 standard: out "Decimal sequences"
G4 W36 standard: in  "Classify angles" (review)
G4 W36 standard: out "Divide by 10, 100 and 1,000"
G4 W36 standard: in  "Measure angles up to 180°" (review)
G4 W36 standard: out "Multiply and divide decimals - missing values"
G4 W36 standard: in  "Divide with remainders" (review)
G4 W33 priority: out "Round to the nearest whole number"
G4 W33 priority: in  "Read and write numbers to 1,000,000" (review)
G4 W33 priority: out "Round to 1 decimal place"
G4 W33 priority: in  "Compare and order numbers to 1,000,000" (review)
G4 W34 priority: out "Multiply by 10, 100 and 1,000"
G4 W34 priority: in  "Round within 1,000,000" (review)
G4 W35 priority: out "Use known facts to add and subtract decimals within 1"
G4 W35 priority: in  "Add whole numbers with more than four digits" (review)
G4 W35 priority: out "Add and subtract decimals across 1"
G4 W35 priority: in  "Subtract whole numbers with more than four digits" (review)
G4 W36 priority: out "Add decimals with the same number of decimal places"
G4 W36 priority: in  "Multiply up to a 4-digit number by a 1-digit number" (review)
G4 W36 priority: out "Subtract decimals with the same number of decimal places"
G4 W36 priority: in  "Multiply a 2-digit number by a 2-digit number" (review)
G4 W37 priority: out "Divide by 10, 100 and 1,000"
G4 W37 priority: in  "Divide a 4-digit number by a 1-digit number" (review)
G4 W32 intervention: out "Multiply by 10, 100 and 1,000"
G4 W32 intervention: in  "Read and write numbers to 1,000,000" (review)
G4 W34 intervention: out "Add and subtract decimals across 1"
G4 W34 intervention: in  "Compare and order numbers to 1,000,000" (review)
G4 W35 intervention: out "Add decimals with the same number of decimal places"
G4 W35 intervention: in  "Round within 1,000,000" (review)
G4 W36 intervention: out "Subtract decimals with the same number of decimal places"
G4 W36 intervention: in  "Add whole numbers with more than four digits" (review)
G4 W38 intervention: out "Divide by 10, 100 and 1,000"
G4 W38 intervention: in  "Subtract whole numbers with more than four digits" (review)
G5 W35 standard: out "Understand percentages"
G5 W35 standard: in  "Use known facts to add and subtract decimals within 1" (copied in from G4)
G5 W35 standard: out "Fractions to percentages"
G5 W35 standard: in  "Complements to 1" (copied in from G4)
G5 W35 standard: out "Equivalent fractions, decimals and percentages"
G5 W35 standard: in  "Add and subtract decimals across 1" (copied in from G4)
G5 W35 standard: out "Order fractions, decimals and percentages"
G5 W35 standard: in  "Add decimals with different numbers of decimal places" (copied in from G4)
G5 W36 standard: out "Percentages - missing values"
G5 W36 standard: in  "Subtract decimals with different numbers of decimal places" (copied in from G4)
G5 W36 standard: out "Percentage of an amount – one step"
G5 W36 standard: in  "Efficient strategies for adding and subtracting decimals" (copied in from G4)
G5 W36 standard: out "Percentage of an amount – multi-step"
G5 W36 standard: in  "Decimal sequences" (copied in from G4)
G5 W37 standard: out "Pie charts with percentages"
G5 W37 standard: in  "Multiply and divide decimals - missing values" (copied in from G4)
G5 W35 priority: out "Understand percentages"
G5 W35 priority: in  "Use known facts to add and subtract decimals within 1" (copied in from G4)
G5 W35 priority: out "Fractions to percentages"
G5 W35 priority: in  "Complements to 1" (copied in from G4)
G5 W36 priority: out "Equivalent fractions, decimals and percentages"
G5 W36 priority: in  "Add and subtract decimals across 1" (copied in from G4)
G5 W36 priority: out "Order fractions, decimals and percentages"
G5 W36 priority: in  "Add decimals with different numbers of decimal places" (copied in from G4)
G5 W37 priority: out "Percentages - missing values"
G5 W37 priority: in  "Subtract decimals with different numbers of decimal places" (copied in from G4)
G5 W37 priority: out "Percentage of an amount – one step"
G5 W37 priority: in  "Efficient strategies for adding and subtracting decimals" (copied in from G4)
G5 W37 priority: out "Percentage of an amount – multi-step"
G5 W37 priority: in  "Decimal sequences" (copied in from G4)
G5 W36 intervention: out "Equivalent fractions, decimals and percentages"
G5 W36 intervention: in  "Use known facts to add and subtract decimals within 1" (copied in from G4)
G4 W05 standard: 2 support pill(s) out
G4 W10 standard: 1 support pill(s) out
G4 W12 standard: 3 support pill(s) out
G4 W13 standard: 8 support pill(s) out
G4 W14 standard: 5 support pill(s) out
G4 unit 1: 2 support pill(s) out
G4 unit 2: 1 support pill(s) out
G5 W20 standard: 4 support pill(s) out
G5 W36 standard: 2 support pill(s) out
G5 W37 standard: 3 support pill(s) out
G5 unit 4: 4 support pill(s) out
G5 unit E: 3 support pill(s) out
Units G3 NF: removed units "Decimals A" (10 steps), "Decimals B" (8 steps)
Units G3 MD Money: removed "Write money using decimals" (now taught in Grade 4)
Units G4 NF: "Decimals and Percentages" -> "Decimals (tenths and hundredths)": out ['Thousandths as fractions', 'Thousandths as decimals', 'Thousandths on a place value chart', 'Order and compare decimals (same number of decimal places)', 'Order and compare any decimals with up to 3 decimal places', 'Round to the nearest whole number', 'Round to 1 decimal place', 'Understand percentages', 'Percentages as decimals', 'Percentages as fractions', 'Equivalent fractions, decimals and percentages']; in 11 Grade 3 lessons
Units G4 NBT: removed unit "Decimals" (12 steps: decimal + - x / is 5.NBT; the add/subtract lessons are copied into Grade 5)
Units G5 NF: "Fractions, Decimals and Percentages" -> "Fractions and Decimals": 7 percentage steps out
Units G5 MD Statistics: "Pie charts with percentages" out
Units G5 NBT Decimals: in 8 Grade 4 decimal lessons
ASSESS: G3 B8 -> G4 "Decimals A (Grade 3 paper, now taught in Grade 4: skip the divide by 10 and 100 questions)"
ASSESS: G3 B9 -> G4 "Decimals B (Grade 3 paper, now taught in Grade 4: skip partitioning and rounding questions)"
ASSESS: G4 B12 -> G5 "Decimals: add and subtract (Grade 4 paper, now taught in Grade 5)"
ASSESS: G3 B10 renamed "Money (White Rose paper uses decimals: Grade 3 writes QR ___ and ___ dh, decimals start in Grade 4)"
ASSESS: G4 B7 renamed "Decimals and percentages (skip the thousandths, rounding and percentage questions: Grade 4 is tenths and hundredths)"
ASSESS: G5 B9 renamed "Fractions, decimals and percentages (skip the percentage questions: percentages are Grade 6)"
site: 236 changes; pacing.json: 223 changes; schedule.json rebuilt
```
</details>

## 3. Lesson changes (defs)
- **Money:** lessons.money / coin_label and the player money tool: no decimal point in G3 ("QR 1 and 20 dh", coins
  "25 dh"); riyal decimals from G4. README and HANDOFF 15c updated.
- **G3 (57 lessons):** every money warm-up rewritten in riyals and dirhams; money sums in whole dirhams within 1,000;
  decimal boxes (0.35 = 0.3 + ___) replaced with G3 items (division facts, fractions). G3_Divide_by_10 You Do 7 in
  dirhams. The 6 money-unit lessons (Riyals, tens, ones and dirhams; Compare; Convert; Estimate; Calculate; Solve
  problems) rewritten with no decimal point anywhere (student and teacher text).
- **G3 lessons now taught in G4** (11): decimal sums reworded as tenths and hundredths; money pictures use G4 labels.
- **G4 (25 lessons):** bare decimal sums -> fraction sums (7/10 + 20/100, 4.NF.C.5); percentage boxes -> fraction or
  decimal items; thousandths removed. **G4 Multiply / Divide by 10, 100 and 1,000 rewritten as whole-number lessons**
  (4.NBT.A.1, WRM Y5 Autumn B3 S8/S9): the calendar puts them in W05/W06, but the files were the summer decimal versions
  (5.NBT.A.2, G5 has its own).
- **G5 (10 lessons):** every percentage item -> fractions or decimals; the two pie chart lessons now use fractions of
  the circle and degrees.
- **G2_Measure_perimeter:** "7.5 cm" answer -> whole cm.
- New check: `lessons/_kit/check_decimals.py` (FAIL: decimals in G3 and below, thousandths or % in G4, % in G5).

## 4. Tests and documents
- tests/UNIT_TEST_DESIGN.md: decimals ladder starts at G4.NF.3; no G3 decimal unit, test or item; G3 money tests use no
  decimal point; no percentage item in K-G5.
- tests/unit_map.json/.md rebuilt (build_unit_map.py reads "Y4/Gr.3 · " copied steps). coverage.json and
  gaps_by_lesson.md: G4 NF test Q10-Q12 now target the lessons on the new G4 calendar.

## 5. check_layout
FAILs remaining, none in a box changed here (each checked by the agent; several were already in qa/rerender_fails_*.txt
or r7_fail_ids.txt): G3_Convert_between_analogue_and_digital_times, G3_Describe_translation_on_a_grid,
G3_Equivalent_fractions_on_a_number_line (6 pages), G3_Lines_of_symmetry, G3_Subtract_from_mixed_numbers (6 pages),
G3_Subtract_from_whole_amounts (6 pages), G3_Understand_the_whole (6 pages), G3_Triangles, G3_Quadrilaterals,
G4_3D_shapes, G4_Area_of_compound_shapes, G4_Points_lines_line_segments_and_rays, G4_Regular_and_irregular_polygons,
G4_Translation, G4_Understand_and_use_degrees, G3_Convert_mixed_numbers_to_improper_fractions (6 pages) and G3_Tenths_as_fractions (both already in rerender_fails_*.txt). All money-unit, G5 and the two rewritten G4 x/÷ lessons: 0 FAIL.

## 6. For Tim to decide
1. **Money in G3:** your 24 Nov rule (G3 coins "0.25", amounts "QR 1.25") is replaced by "QR 1 and 25 dh" in G3, decimals
   from G4. OK?
2. **G3 freed weeks (W33-W37):** filled with G3 review lessons (list above). Swap any?
3. **G4 order:** the G3 tenths/hundredths lessons are copied into G4 W17-W18 before "Decimals up to 2 decimal places"
   (now W19). Their sheets still say Grade 3 (grade field unchanged so links stay). Retitle as Grade 4 copies?
4. **G5 decimal + −:** the G4 add/subtract decimal lessons sit in G5 W35-W36 (after the NBT exam W09), because W05-W09
   is full. G5 W07 still has one "Add and subtract decimals" lesson before the exam. Move some earlier?
5. **G4 domain test NF Q10-Q12** (decimals on a 0-1 number line, convert, compare incl. 0.4 = 0.40): now targeted at
   G3_Tenths_on_a_number_line, G3_Hundredths_as_decimals, G3_Compare_decimals; check those lessons practise that exact
   format.
6. **WRM papers** (ASSESS, termly, Flashback 4, Power Boost) still contain decimals/percentages; renamed with what to skip,
   but the PDFs themselves are unchanged.
7. **Pie charts (G5):** kept, now fractions and degrees; standards changed from 6.RP.A.3 to 5.NF.B.4. Keep them at all?
8. **G4 x/÷ by 10, 100, 1,000:** rewritten as whole numbers; their Guide D links were removed (no autumn guide found).
9. Teacher-only notes in G3 Divide by 10 / Multiply by 10 still name "take off a zero" / "move the decimal point" as
   things to avoid. Keep?
10. Grade header counts on the Units tab ("Lessons this year = ...") were not recomputed.
