"""G3.OA.2 Multiplication and Division B: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G3.OA.2"

BANK = {
    # G3_Multiply_by_1_and_0 (W04) codes: 3.OA.B.5
    #   youdo: Write a multiplication for the strawberries. × = 5 × 1 = 5
    #   youdo: Complete. 3 × 1 = 1 × 9 = 7 × 0 = 3, 9, 0
    #   exit: Complete. 11 × 1 =   11 × 0 = 11 and 0
    #   exit: 15 × 0 = 15. Circle True or False. Explain. True False 15 × 0 = False. 15 lots of 0 = 0.
    "Multiply by 1 and 0": [
        Q("3.OA.B.5", "Fill in.", work=big("8 × 1 = ", B(8)) + big("8 × 0 = ", B(0)), wrong=[("8 × 0 = 8", "thought × 0 leaves the number")]),
        Q("3.OA.B.5", "Fill in.", work=big("6 × 1 = ", B(6)) + big("6 × 0 = ", B(0)), wrong=[("6 × 0 = 6", "thought × 0 leaves the number")]),
    ],
    # G3_Divide_a_number_by_1_and_itself (W04) codes: 3.OA.B.5, 3.OA.B.6
    #   youdo: 5 cookies. Put 1 cookie on each plate. How many plates? [picture] 5 ÷ 1 = 5 plates (5 ÷ 1 = 5)
    #   youdo: Circle the answer to 11 ÷ 11. 0 1 11 22 1
    #   exit: Complete. 20 ÷ 1 = 9 ÷ 9 = 20 · 1
    #   exit: Is 1 ÷ 5 the same as 5 ÷ 1? Circle Yes or No. Explain why. Yes No No. 5 ÷ 1 = 5, but 1 ÷ 5 is not 5. Order mat
    "Divide a number by 1 and itself": [
        Q("3.OA.B.6", "Fill in.", work=big("14 ÷ 1 = ", B(14)) + big("14 ÷ 14 = ", B(1)), wrong=[("14 ÷ 14 = 0", "thought it leaves nothing")]),
        Q("3.OA.B.6", "Fill in.", work=big("8 ÷ 1 = ", B(8)) + big("8 ÷ 8 = ", B(1)), wrong=[("8 ÷ 8 = 0", "thought it leaves nothing")]),
    ],
    # G3_Properties_of_multiplication (W05) codes: 3.OA.B.5
    #   youdo: Find both products. 2 × 5 = 5 × 2 = 10 · 10
    #   youdo: Complete. 65 × 1 = 65
    #   exit: Split 7 rows of 4. Find 7 × 4. 7 × 4 = (5 × 4) + (2 × 4) = (5 × 4) + (2 × 4) = 20 + 8 = 28
    #   exit: 4 × (7 + 5) = 48. Do not work it out. Complete. (4 × 7) + (4 × 5) = 48
    "Properties of multiplication: commutative, identity and distributive": [
        Q("3.OA.B.5", "Fill in.", work=frame("6 × 4 = (5 × 4) + (1 × 4) = ", B(24)), wrong=[("20", "left out the 1 × 4")]),
        Q("3.OA.B.5", "Fill in.", work=frame("8 × 5 = (5 × 5) + (3 × 5) = ", B(40)), wrong=[("25", "left out the 3 × 5")]),
    ],
    # G3_Find_the_rule_in_an_input_output_table (W05) codes: 3.OA.D.9
    #   youdo: Find the rule. Write the missing output. add 2. 6
    #   youdo: The rule is add 5. Write the missing outputs. 11, 13
    #   exit: Find the rule. Write the missing output. add 7. 14
    #   exit: Find the rule. Write the missing output. multiply by 10. 40
    "Find the rule in an input-output table": [
        Q("3.OA.D.9", "Find the rule. Write the missing output.", svg=table_svg([["In", "2", "4", "6"], ["Out", "5", "7", "?"]]), work=frame("Rule: add ", B(3), ".  Output: ", B(9)), wrong=[("8", "added 2")]),
        Q("3.OA.D.9", "Find the rule. Write the missing output.", svg=table_svg([["In", "1", "3", "5"], ["Out", "7", "9", "?"]]), work=frame("Rule: add ", B(6), ".  Output: ", B(11)), wrong=[("10", "added 5")]),
    ],
    # G3_Two_step_word_problems_with_the_four_operations (W06) codes: 3.OA.D.8
    #   youdo: 5 bags of 4 oranges. 6 are eaten. Find how many are left. 5 × 4 = − 6 = 5 × 4 = 20. 20 − 6 = 14 oranges.
    #   youdo: 16 boys and 12 girls make teams of 4. Find how many teams there are. 16 + 12 = ÷ 4 = 16 + 12 = 28. 28 ÷ 4 = 7 
    #   exit: 3 plates have 7 dates each. 4 dates are eaten. Find how many dates are left. 3 × 7 = 21. 21 − 4 = 17 dates.
    #   exit: Huda has QR 30. She buys 2 pens. Each pen costs QR 7. Find how much money is left. 2 × 7 = 14. 30 − 14 = 16. Q
    "Two-step word problems with the four operations": [
        Q("3.OA.D.8", "Find how many eggs are left.", work=frame("4 boxes of 6 eggs. 5 eggs break.") + frame(B(19), " eggs"), wrong=[("15", "added 4 + 6 + 5"), ("24", "did one step")]),
        Q("3.OA.D.8", "Find how many dates are left.", work=frame("3 bags of 9 dates. 5 dates are eaten.") + frame(B(22), " dates"), wrong=[("17", "added all the numbers"), ("24", "did one step")]),
    ],
    # G3_Factor_pairs (W06) codes: 3.OA.A.4, 4.OA.B.4
    #   youdo: Write the factor pair. [picture] × = 12 3 × 4 = 12 (or 4 × 3)
    #   youdo: Circle all the factors of 8. 1 2 3 4 5 8 1, 2, 4 and 8
    #   exit: Find the missing numbers. 5 × = 35 ÷ 4 = 8 7 · 32
    #   exit: Complete the factor rainbow for 20. 1, 2, 4, 5, 10, 20 (1 × 20, 2 × 10, 4 × 5)
    "Factor pairs": [
        Q("3.OA.A.4", "Find the missing number.", work=big("4 × ", B(9), " = 36"), wrong=[("32", "subtracted")]),
        Q("3.OA.A.4", "Find the missing number.", work=big("7 × ", B(6), " = 42"), wrong=[("35", "subtracted")]),
    ],
    # G3_Use_factor_pairs (W06) codes: 3.OA.B.5, 4.OA.B.4
    #   youdo: Use the array. Complete. 7 × 9 = 7 × 3 × = 21 × = 7 × 9 = 7 × 3 × 3 = 21 × 3 = 63
    #   youdo: Split 12 into 2 × 6. Complete. 12 × 7 = 2 × 6 × 7 = 2 × = 12 × 7 = 2 × 6 × 7 = 2 × 42 = 84
    #   exit: Find 8 × 6. Split 6 into 3 × 2. 8 × 3 = × 2 = 8 × 3 = 24; 24 × 2 = 48, so 8 × 6 = 48
    #   exit: Find the missing numbers. 3 × = 21     ÷ 6 = 4 7; 24
    "Use factor pairs": [
        Q("3.OA.B.5", "Fill in. Split 6 into 3 × 2.", work=frame("5 × 6 = 5 × 3 × 2 = ", B(15), " × 2 = ", B(30)), wrong=[("10", "did 5 × 2 only")]),
        Q("3.OA.B.5", "Fill in. Split 4 into 2 × 2.", work=frame("9 × 4 = 9 × 2 × 2 = ", B(18), " × 2 = ", B(36)), wrong=[("18", "did 9 × 2 only")]),
    ],
    # G3_Correspondence_problems (W06) codes: 3.OA.A.3, 3.OA.D.8
    #   youdo: 2 shirts. 2 caps. How many combinations? 2 × 2 = 4
    #   youdo: Count the combinations. 2 × 5 = 10
    #   exit: A menu has 4 breads and 5 fillings. How many sandwiches? × = 4 × 5 = 20
    #   exit: Aisha: 3 bands, 5 clips. Kim: 2 bands, 6 clips. Who has more combinations? Aisha: 3 × 5 Kim: 2 × 6 Aisha (3 × 
    "Correspondence problems": [
        Q("3.OA.A.3", "How many different meals?", work=frame("5 drinks and 4 snacks: ", B(20), " meals"), wrong=[("9", "added")]),
        Q("3.OA.A.3", "How many different outfits?", work=frame("4 hats and 6 scarves: ", B(24), " outfits"), wrong=[("10", "added")]),
    ],
    # G3_Efficient_multiplication (W07) codes: 3.OA.B.5
    #   youdo: Work out 18 × 4. Partition 18 into 10 and 8. 10 × 4 =   8 × 4 = + = 40 + 32 = 72
    #   youdo: Work out 7 × 9. Use 7 × 10. 7 × 10 = − 7 = 70 − 7 = 63
    #   exit: Work out 17 × 4. Partition 17 into 10 and 7. 10 × 4 =   7 × 4 = + = 40 + 28 = 68
    #   exit: Work out 26 × 5. Do 26 × 10, then halve. 26 × 10 = Half of = 260, half is 130
    "Efficient multiplication": [
        Q("3.OA.B.5", "Partition 16 into 10 and 6.", work=frame("16 × 4 = 40 + ", B(24), " = ", B(64)), wrong=[("46", "multiplied the tens only")]),
        Q("3.OA.B.5", "Partition 13 into 10 and 3.", work=frame("13 × 5 = 50 + ", B(15), " = ", B(65)), wrong=[("53", "multiplied the tens only")]),
    ],
}
