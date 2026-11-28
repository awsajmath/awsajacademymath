"""G4.OA.1 Multiplication and Division A: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G4.OA.1"

BANK = {
    # G4_Multiply_by_10_100_and_1000 (W05) codes: 4.NBT.A.1, 5.NBT.A.2
    #   youdo: Find 25 × 10. 25 × 10 = 250
    #   youdo: Complete. 7 × 10 = 7 × 100 = 7 × 1,000 = 70, 700 and 7,000
    #   exit: Find 45 × 100. 45 × 100 = 4,500
    #   exit: Complete. Then explain how the digit moves. 8 × 1,000 = 8,000: the 8 moves 3 places left, from the ones to the
    "Multiply by 10, 100 and 1,000": [
        Q("4.NBT.A.1", "Multiply.", work=big("36 × 100 = ", B("3,600")), wrong=[("360", "multiplied by 10")]),
        Q("4.NBT.A.1", "Multiply.", work=big("48 × 100 = ", B("4,800")), wrong=[("480", "multiplied by 10")]),
    ],
    # G4_Divide_by_10_100_and_1000 (W06) codes: 4.NBT.A.1, 5.NBT.A.2
    #   youdo: Find 260 ÷ 10. 260 ÷ 10 = 26
    #   youdo: Complete. 5,000 ÷ 10 = 5,000 ÷ 100 = 5,000 ÷ 1,000 = 500, 50 and 5
    #   exit: Find 4,700 ÷ 100. 4,700 ÷ 100 = 47
    #   exit: Complete. Then explain why there is a 0 in the ones. 4,500 ÷ 10 = 450: every digit moves 1 place right; the 0 
    "Divide by 10, 100 and 1,000": [
        Q("4.NBT.A.1", "Divide.", work=big("4,700 ÷ 100 = ", B(47)), wrong=[("470", "divided by 10")]),
        Q("4.NBT.A.1", "Divide.", work=big("8,300 ÷ 100 = ", B(83)), wrong=[("830", "divided by 10")]),
    ],
    # G4_Multiples (W08) codes: 4.OA.B.4
    #   youdo: Write the multiples of 4 up to 20. 4, 8, 12, 16, 20
    #   youdo: Count in 7s. Complete the number track. 28, 35, 56, 63
    #   exit: Write the first 5 multiples of 6. , , , , 6, 12, 18, 24, 30
    #   exit: Is 57 a multiple of 6? Circle Yes or No. Explain how you know. Yes No I know because ... No. Multiples of 6 ar
    "Multiples": [
        Q("4.OA.B.4", "Count in 6s.", work=big("24, 30, ", B(36), ", ", B(42)), wrong=[("31, 32", "counted in 1s")]),
        Q("4.OA.B.4", "Count in 8s.", work=big("40, 48, ", B(56), ", ", B(64)), wrong=[("49, 50", "counted in 1s")]),
    ],
    # G4_Common_multiples (W08) codes: 4.OA.B.4, 6.NS.B.4
    #   youdo: Circle the common multiples of 5 and 10. 5 10 15 20 25 30 10, 20 and 30
    #   youdo: Complete the lists. Ring the common multiples. 3s: 3 to 30. 9s: 9 to 90. Common multiples: 9, 18 and 27
    #   exit: Write the first three common multiples of 3 and 6. 6, 12, 18
    #   exit: Yusuf says the first common multiple of 8 and 10 is 80. Is Yusuf right? Explain. Yes No No. 40 is the first co
    "Common multiples": [
        Q("4.OA.B.4", "Circle the common multiples of 4 and 10.", work=ch("8", "20", "30", "40", right=[1, 3]), wrong=[("8 or 30", "a multiple of only one number")]),
        Q("4.OA.B.4", "Circle the common multiples of 3 and 5.", work=ch("10", "15", "25", "30", right=[1, 3]), wrong=[("10 or 25", "a multiple of only one number")]),
    ],
    # G4_Factors (W08) codes: 4.OA.B.4
    #   youdo: Look at the array. Complete. × = 15, so and are factors of 15. 3 × 5 = 15, so 3 and 5 are factors of 15
    #   youdo: Fill the factor bug for 26. 1 × 26, 2 × 13. Factors: 1, 2, 13, 26
    #   exit: Find all the factors of 54. 1, 2, 3, 6, 9, 18, 27, 54
    #   exit: Tiny says 17 has no factors. Is Tiny right? Explain. Yes No No. 1 × 17 = 17, so 1 and 17 are factors of 17. 17
    "Factors": [
        Q("4.OA.B.4", "Circle all the factors of 18.", work=ch("1", "2", "3", "4", "6", "9", "18", right=[0, 1, 2, 4, 5, 6]), wide=True, wrong=[("4", "18 ÷ 4 has a remainder")]),
        Q("4.OA.B.4", "Circle all the factors of 20.", work=ch("1", "2", "3", "4", "5", "10", "20", right=[0, 1, 3, 4, 5, 6]), wide=True, wrong=[("3", "20 ÷ 3 has a remainder")]),
    ],
    # G4_Common_factors (W08) codes: 4.OA.B.4, 6.NS.B.4
    #   youdo: List the factors. Ring the common factors of 6 and 15. 6: 1, 2, 3, 6. 15: 1, 3, 5, 15. Common factors: 1 and 3
    #   youdo: Sort the factors of 8 and 14 into the Venn diagram: 1, 2, 4, 7, 8, 14. Factors of 8 only: 4, 8. Both: 1, 2. Fa
    #   exit: Find the common factors of 20 and 32. 1, 2 and 4
    #   exit: What is the greatest common factor of 28 and 42? 14 (common factors 1, 2, 7, 14)
    "Common factors": [
        Q("4.OA.B.4", "Write the common factors of 12 and 16.", work=big(B(1), ", ", B(2), ", ", B(4)), wrong=[("1, 2", "missed 4")]),
        Q("4.OA.B.4", "Write the common factors of 10 and 15.", work=big(B(1), ", ", B(5)), wrong=[("5", "missed 1")]),
    ],
    # G4_Prime_numbers (W09) codes: 4.OA.B.4
    #   youdo: Is 7 a prime number? Factors: Yes No 1 and 7. Yes, 7 is prime.
    #   youdo: Is 14 a prime number? Factors: Yes No 1, 2, 7, 14. No, 14 is composite.
    #   exit: Write the factors of 15. Is 15 prime? Factors: Yes No No. 1, 3, 5, 15: four factors, so composite.
    #   exit: Circle the only even prime number. 2 4 10 2 (factors 1 and 2)
    "Prime numbers": [
        Q("4.OA.B.4", "Circle the prime number.", work=ch("15", "17", "21", right=1), wrong=[("21", "thought odd means prime")]),
        Q("4.OA.B.4", "Circle the prime number.", work=ch("25", "27", "29", right=2), wrong=[("27", "thought odd means prime")]),
    ],
    # G4_Multiples_of_10_100_and_1000 (W09) codes: 4.OA.B.4
    #   youdo: Find it in 2 steps. 7 × 20 = 14, then 140
    #   youdo: Complete the sentences. To multiply by 50, multiply by 5, then by . To multiply by 200, multiply by , then by 
    #   exit: Show the 2 steps for 13 × 300. 1,300, then 3,900
    #   exit: Show the 2 steps for 4,200 ÷ 70. 420, then 60
    "Multiples of 10, 100 and 1,000": [
        Q("4.OA.B.4", "Find 6 × 30 in 2 steps.", work=big("6 × 3 = ", B(18)) + big("6 × 30 = ", B(180)), wrong=[("1,800", "multiplied by 100")]),
        Q("4.OA.B.4", "Find 7 × 40 in 2 steps.", work=big("7 × 4 = ", B(28)) + big("7 × 40 = ", B(280)), wrong=[("2,800", "multiplied by 100")]),
    ],
    # G4_Follow_a_given_rule_to_extend_a_number_pattern (W09) codes: 4.OA.C.5
    #   youdo: Start at 5. Add 5 each time. 15, 20, 25
    #   youdo: Start at 40. Subtract 2 each time. Which is the 4th number? Circle it. a) 34 b) 32 c) 36 d) 30 a) 34 (40, 38, 
    #   exit: Start at 9. Add 6 each time. 15, 21, 27, 33
    #   exit: Find the rule. Write the next number. The rule is Subtract 4. 34
    "Follow a given rule to extend a number pattern": [
        Q("4.OA.C.5", "Start at 7. Add 4 each time.", work=big("7, 11, ", B(15), ", ", B(19)), wrong=[("12, 13", "added 1")]),
        Q("4.OA.C.5", "Start at 50. Subtract 6 each time.", work=big("50, 44, ", B(38), ", ", B(32)), wrong=[("43, 42", "subtracted 1")]),
    ],
    # G4_Find_emergent_features (W09) codes: 4.OA.C.5
    #   youdo: Start at 2. Add 2. Odd or even? Alternate All odd All even 6, 8, 10. All even.
    #   youdo: Start at 3. Add 5. Circle all the numbers in the pattern. 13 15 18 20 23 13, 18, 23 (3, 8, 13, 18, 23: units d
    #   exit: Start at 2. Add 3. Write O or E. What do you notice? Alternate All odd All even 11, 14. E, O, E, O, E: odd and
    #   exit: Start at 4. Add 4. Write the units digits. 12, 16, 20. Units 4, 8, 2, 6, 0: then they repeat.
    "Find emergent features (e.g., units digit cycle)": [
        Q("4.OA.C.5", "Start at 1. Add 2 each time. Circle one.", work=big("1, 3, 5, 7, 9") + ch("all odd", "all even", right=0), wrong=[("all even", "looked at the rule, not the numbers")]),
        Q("4.OA.C.5", "Start at 4. Add 4 each time. Circle one.", work=big("4, 8, 12, 16, 20") + ch("all odd", "all even", right=1), wrong=[("all odd", "looked at the start only")]),
    ],
    # G4_Extend_growing_shape_patterns (W10) codes: 4.OA.C.5
    #   youdo: Draw step 4. How many squares? Step 4 has squares. 7 (adds 2)
    #   youdo: Each step adds 2 squares. Circle True or False. Step 4 has 8 squares.   True False Step 5 has 11 squares.   Tr
    #   exit: Draw step 4. How many squares? Step 4 has squares. 11 (2, 5, 8, 11: adds 3)
    #   exit: Step 1 has 3 squares. Each step adds 2 squares. How many in step 5? Step 5 has squares. 11 (3, 5, 7, 9, 11)
    "Extend growing shape patterns": [
        Q("4.OA.C.5", "How many squares are in step 4?", svg=labeled(("1", rows_shape(3, cell=22)), ("2", rows_shape(5, cell=22)), ("3", rows_shape(7, cell=22)), gap=40), work=frame(B(9), " squares"), wide=True, wrong=[("8", "added 1")]),
        Q("4.OA.C.5", "How many squares are in step 4?", svg=labeled(("1", rows_shape(2, cell=22)), ("2", rows_shape(5, cell=22)), ("3", rows_shape(8, cell=22)), gap=40), work=frame(B(11), " squares"), wide=True, wrong=[("9", "added 1")]),
    ],
    # G4_Multiplicative_comparison_times_as_many (W10) codes: 4.OA.A.1
    #   youdo: Write the equation. = × 28 = 4 × 7
    #   youdo: 20 = 4 × 5. Finish the sentence. 20 is times as many as 5. 20 is 4 times as many as 5.
    #   exit: Write two sentences for 30 = 6 × 5. 30 is times as many as 5. 30 is times as many as 6. 30 is 6 times as many 
    #   exit: A puppy weighs 9 pounds. A big dog weighs 4 times as much. Write an equation. How much does the big dog weigh?
    "Multiplicative comparison: times as many": [
        Q("4.OA.A.1", "Fill in.", work=frame("24 is ", B(3), " times as many as 8."), wrong=[("16", "found the difference")]),
        Q("4.OA.A.1", "Fill in.", work=frame("35 is ", B(5), " times as many as 7."), wrong=[("28", "found the difference")]),
    ],
    # G4_Multiplicative_comparison_word_problems (W10) codes: 4.OA.A.2
    #   youdo: How many times as many? 20 ÷ 4 = 20 is times as many as 4. 20 ÷ 4 = 5. 20 is 5 times as many as 4.
    #   youdo: Ella has 9 apples. Sam has 27. How many times as many does Sam have? 27 = n × 9, n = n = 27 ÷ 9 = 3. 3 times a
    #   exit: A rope is 45 feet long. A string is 9 feet long. How many times as long is the rope? 45 = n × 9, n = times as 
    #   exit: Lily has QR 28. That is 4 times as much as Sam has. How much does Sam have? 28 = 4 × s, s = Sam has QR s = 28 
    "Multiplicative comparison word problems: how many times as many? (unknown multiplier)": [
        Q("4.OA.A.2", "Find how many times as many shells Rana has.", work=frame("Omar has 6 shells. Rana has 30 shells.") + frame(B(5), " times as many"), wrong=[("24", "found how many more")]),
        Q("4.OA.A.2", "Find how many times as many pens Ali has.", work=frame("Huda has 8 pens. Ali has 56 pens.") + frame(B(7), " times as many"), wrong=[("48", "found how many more")]),
    ],
    # G4_Divide_and_interpret_the_remainder (W11) codes: 4.OA.A.3, 5.NBT.B.6
    #   youdo: 22 eggs. A box holds 6. How many full boxes? 22 ÷ 6 = Round up Drop it The answer Share it Answer: full boxes 
    #   youdo: 17 children. A tent sleeps 3. How many tents are needed? 17 ÷ 3 = Round up Drop it The answer Share it Answer:
    #   exit: 51 people come to a party. A table seats 6. How many tables are needed? 51 ÷ 6 = Answer: tables 51 ÷ 6 = 8 r 3
    #   exit: There are 4 packs of 12 cookies. 5 cookies go on each plate. How many full plates? 4 × 12 = n, n = n ÷ 5 = Ans
    "Multi-step word problems: divide and interpret the remainder": [
        Q("4.OA.A.3", "Find how many cars are needed.", work=frame("26 children. A car holds 4 children.") + frame(B(7), " cars"), wrong=[("6", "dropped the remainder: 2 children have no car")]),
        Q("4.OA.A.3", "Find how many vans are needed.", work=frame("39 people. A van holds 5 people.") + frame(B(8), " vans"), wrong=[("7", "dropped the remainder: 4 people have no van")]),
    ],
}
