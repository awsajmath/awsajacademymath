"""G3.OA.1 Multiplication and Division A: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G3.OA.1"

BANK = {
    # G3_Multiples_of_3 (W02) codes: 3.OA.C.7, 4.OA.B.4
    #   youdo: 7 × 3 = 21
    #   youdo: Count in 3s. Complete. 27 and 33
    #   exit: Complete. 4 × 3 + 1 × 3 = 15
    #   exit: Is 27 a multiple of 3? Explain why. Yes No 27 = × 3 Yes. 9 × 3 = 27, none left over.
    "Multiples of 3": [
        Q("3.OA.C.7", "Count in 3s.", work=big("15, 18, ", B(21), ", ", B(24)), wrong=[("19, 20", "counted in 1s")]),
        Q("3.OA.C.7", "Count in 3s.", work=big("21, 24, ", B(27), ", ", B(30)), wrong=[("25, 26", "counted in 1s")]),
    ],
    # G3_Multiply_and_divide_by_6 (W02) codes: 3.OA.B.5, 3.OA.C.7
    #   youdo: Count the dice. Complete the sentence. 5 × 6 = 30
    #   youdo: 30 apples go into bags of 6. How many bags? 30 ÷ 6 = 5 bags
    #   exit: Find 6 × 6. Use a 3s fact. 6 × 3 = 6 × 6 = 18; 36
    #   exit: Find the answer. 60 ÷ 6 = 10
    "Multiply and divide by 6": [
        Q("3.OA.B.5", "Fill in.", svg=counters(24, per_row=6), work=big(B(4), " × 6 = ", B(24)), wide=True, wrong=[("6 × 4 = 10", "added")]),
        Q("3.OA.B.5", "Fill in.", svg=counters(12, per_row=6), work=big(B(2), " × 6 = ", B(12)), wide=True, wrong=[("2 × 6 = 8", "added")]),
    ],
    # G3_6_times_table_and_division_facts (W02) codes: 3.OA.B.6, 3.OA.C.7
    #   youdo: Count in 6s. Complete the track. 18, 24, 36
    #   youdo: 6 × 8 = 48. Write the 2 division facts. 48 ÷ 6 = 48 ÷ 8 = 8; 6
    #   exit: Find the missing number. 6 × = 36     ÷ 7 = 10 6; 70
    #   exit: 6 × 9 = 54. Write the 2 division facts. 54 ÷ 6 =     54 ÷ 9 = 9; 6
    "6 times-table and division facts": [
        Q("3.OA.B.6", "Fill in.", work=frame("6 × 7 = 42, so 42 ÷ 6 = ", B(7)), wrong=[("6", "copied the divisor")]),
        Q("3.OA.B.6", "Fill in.", work=frame("6 × 4 = 24, so 24 ÷ 6 = ", B(4)), wrong=[("6", "copied the divisor")]),
    ],
    # G3_Multiply_and_divide_by_9 (W02) codes: 3.OA.B.5, 3.OA.C.7
    #   youdo: Count the counters. Complete the sentence. 2 × 9 = 18
    #   youdo: There are 9 players in a team. How many players are in 7 teams? 7 × 9 = 63
    #   exit: A prism has 9 edges. How many edges do 8 prisms have? 8 × 9 = 72
    #   exit: Complete the fact family. 5 × 9 =     9 × 5 = 45 ÷ 5 =     45 ÷ 9 = 45; 45; 9; 5
    "Multiply and divide by 9": [
        Q("3.OA.C.7", "Fill in.", work=big("4 × 9 = ", B(36)), wrong=[("13", "added")]),
        Q("3.OA.C.7", "Fill in.", work=big("9 × 9 = ", B(81)), wrong=[("18", "added")]),
    ],
    # G3_9_times_table_and_division_facts (W03) codes: 3.OA.B.6, 3.OA.C.7
    #   youdo: Find the answers. 10 × 9 = 5 × 9 = 90; 45
    #   youdo: Divide by 9. 18 ÷ 9 = 45 ÷ 9 = 2; 5
    #   exit: Find the answers. 8 × 9 =    36 ÷ 9 = 72; 4
    #   exit: Use 3 × 10 = 30. Find 3 × 9. 3 × 9 = 30 − 3 = 27
    "9 times-table and division facts": [
        Q("3.OA.C.7", "Fill in.", work=big("63 ÷ 9 = ", B(7)), wrong=[("54", "subtracted")]),
        Q("3.OA.C.7", "Fill in.", work=big("27 ÷ 9 = ", B(3)), wrong=[("18", "subtracted")]),
    ],
    # G3_The_3_6_and_9_times_tables (W03) codes: 3.OA.C.7, 3.OA.D.9
    #   youdo: Use 2 × 3 = 6. 2 × 6 =    2 × 9 = 12; 18
    #   youdo: Find the answers. 7 × 6 = 3 × 9 = 42; 27
    #   exit: Use 9 × 3 = 27. 9 × 6 = 9 × 9 = 54; 81
    #   exit: Divide. 18 ÷ 6 = 72 ÷ 9 = 3; 8
    "The 3, 6 and 9 times-tables": [
        Q("3.OA.D.9", "Use 8 × 3 = 24 to find 8 × 6.", work=big("8 × 6 = ", B(48)), wrong=[("27", "added 3")]),
        Q("3.OA.D.9", "Use 5 × 3 = 15 to find 5 × 6.", work=big("5 × 6 = ", B(30)), wrong=[("18", "added 3")]),
    ],
    # G3_Multiply_and_divide_by_7 (W03) codes: 3.OA.B.5, 3.OA.C.7
    #   youdo: Count the groups of 7. [picture] 5 × 7 =    7 × 5 = 35; 35
    #   youdo: Find the answers. 2 × 7 = 10 × 7 = 14; 70
    #   exit: Split 7 into 5 + 2. 5 × 7 =    2 × 7 =    7 × 7 = 35; 14; 49
    #   exit: Divide by 7. 21 ÷ 7 =    56 ÷ 7 = 3; 8
    "Multiply and divide by 7": [
        Q("3.OA.B.5", "Fill in.", svg=counters(42, per_row=7), work=big(B(6), " × 7 = ", B(42)), wide=True, wrong=[("6 × 7 = 13", "added")]),
        Q("3.OA.B.5", "Fill in.", svg=counters(56, per_row=7), work=big(B(8), " × 7 = ", B(56)), wide=True, wrong=[("8 × 7 = 15", "added")]),
    ],
    # G3_7_times_table_and_division_facts (W03) codes: 3.OA.B.6, 3.OA.C.7
    #   youdo: Find the answers. 3 × 7 = 9 × 7 = 21; 63
    #   youdo: Write the fact family. 5 × 7 =    7 × = 35 35 ÷ 7 =    35 ÷ = 7 35; 5; 5; 5
    #   exit: Write the fact family. 6 × 7 =    7 × 6 = 42 ÷ 7 =    42 ÷ 6 = 42; 42; 6; 7
    #   exit: Fill in each blank. 7 × = 77 24 ÷ = 8 11; 3
    "7 times-table and division facts": [
        Q("3.OA.C.7", "Fill in.", work=big("49 ÷ 7 = ", B(7)), wrong=[("42", "subtracted")]),
        Q("3.OA.C.7", "Fill in.", work=big("63 ÷ 7 = ", B(9)), wrong=[("56", "subtracted")]),
    ],
    # G3_11_times_table_and_division_facts (W03) codes: 3.OA.B.6, 3.OA.C.7
    #   youdo: Use 10 and 1. 10 × 3 =    1 × 3 =    11 × 3 = 30; 3; 33
    #   youdo: Find the answers. 6 × 11 = 2 × 11 = 66; 22
    #   exit: Use 10 and 1. 10 × 9 =    11 × 9 = 90; 99
    #   exit: Divide by 11. 55 ÷ 11 =    44 ÷ 11 = 5; 4
    "11 times-table and division facts": [
        Q("3.OA.C.7", "Fill in.", work=big("7 × 11 = ", B(77)), wrong=[("18", "added")]),
        Q("3.OA.C.7", "Fill in.", work=big("8 × 11 = ", B(88)), wrong=[("19", "added")]),
    ],
    # G3_12_times_table_and_division_facts (W04) codes: 3.OA.B.6, 3.OA.C.7
    #   youdo: 5 × 12 = 60 (50 + 10)
    #   youdo: Find 4 × 12. Use the counters. 4 × 10 = 4 × 2 = 4 × 12 = 40, 8, 48
    #   exit: Multiply or divide. 5 × 7 =  24 ÷ 8 = 12 × 10 =  90 ÷ 9 = 35, 3, 120, 10
    #   exit: Find 11 × 12. Partition 12 into 10 and 2. 11 × 10 + 11 × 2 = + = 110 + 22 = 132
    "12 times-table and division facts": [
        Q("3.OA.C.7", "Fill in.", work=big("4 × 12 = ", B(48)), wrong=[("42", "multiplied the 2 but not the 10")]),
        Q("3.OA.C.7", "Fill in.", work=big("6 × 12 = ", B(72)), wrong=[("62", "multiplied the 10 but added the 2")]),
    ],
    # G3_Multiply_three_numbers (W05) codes: 3.OA.B.5
    #   youdo: Write the multiplications for the arrays. 2 × 5 = × 2 = 2 × 5 = 10. 10 × 2 = 20.
    #   youdo: 2 × 3 × 6 = 36 (2 × 3 = 6, 6 × 6 = 36)
    #   exit: Work out 3 × 4 × 5. Circle the pair you multiply first. 60 (for example 4 × 5 = 20, 20 × 3 = 60)
    #   exit: Is 2 × 7 × 4 = 4 × 7 × 2? Circle True or False. True False True. The order does not change the product (56).
    "Multiply three numbers": [
        Q("3.OA.B.5", "Fill in.", work=big("2 × 4 × 5 = ", B(40)), wrong=[("11", "added"), ("8", "multiplied only 2 numbers")]),
        Q("3.OA.B.5", "Fill in.", work=big("3 × 2 × 5 = ", B(30)), wrong=[("10", "added"), ("6", "multiplied only 2 numbers")]),
    ],
    # G3_Patterns_on_the_multiplication_table (W05) codes: 3.OA.D.9, 3.OA.C.7
    #   youdo: Write the missing numbers in the 2 column. 6, 8
    #   youdo: Look at the 10 column. Write the last digit of every product. Every product ends in . 0
    #   exit: Write the missing numbers in the 4 column. 16, 20
    #   exit: Circle even or odd. 5 × 8 even odd even (8 is even; 40)
    "Patterns on the multiplication table": [
        Q("3.OA.D.9", "Is 6 × 7 even or odd? Circle.", work=ch("even", "odd", right=0), wrong=[("odd", "looked at the 7 only")]),
        Q("3.OA.D.9", "Is 3 × 5 even or odd? Circle.", work=ch("even", "odd", right=1), wrong=[("even", "guessed; odd × odd is odd")]),
    ],
}
