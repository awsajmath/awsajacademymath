"""G4.NF.2 Fractions B: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G4.NF.2"

BANK = {
    # G4_Multiply_a_unit_fraction_by_an_integer (W16) codes: 4.NF.B.4
    #   youdo: Find the product. 2/5
    #   youdo: Write the multiplication. [picture] 4/7
    #   exit: Write the answer as an improper fraction and as a mixed number. 5/3 = 1 2/3
    #   exit: Write the answer as a mixed number. 9/4 = 2 1/4
    "Multiply a unit fraction by an integer": [
        Q("4.NF.B.4", "Multiply.", work=big(frac(1, 5), " × 3 = ", FB(3, 5)), wrong=[("3/15", "multiplied the bottom too")]),
        Q("4.NF.B.4", "Multiply.", work=big(frac(1, 8), " × 5 = ", FB(5, 8)), wrong=[("5/40", "multiplied the bottom too")]),
        Q("4.NF.B.4", "Multiply.", work=big(frac(1, 6), " × 4 = ", FB(4, 6)), accept=['2/3'], wrong=[("4/24", "multiplied the bottom too")]),
        Q("4.NF.B.4", "Multiply.", work=big(frac(1, 9), " × 2 = ", FB(2, 9)), wrong=[("2/18", "multiplied the bottom too")]),
    ],
    # G4_Multiply_a_non_unit_fraction_by_an_integer (W16) codes: 4.NF.B.4
    #   youdo: Use the bar. Complete. 2/7 × 3 = 6/7
    #   youdo: Complete. 4/11 + 4/11 = 4/11 × = 2. 8/11.
    #   exit: Multiply. 2/9 × 4 = 8/9
    #   exit: Multiply. Write a mixed number. 4/5 × 3 = = 12/5 = 2 2/5
    "Multiply a non-unit fraction by an integer": [
        Q("4.NF.B.4", "Multiply.", work=big(frac(2, 9), " × 4 = ", FB(8, 9)), wrong=[("8/36", "multiplied the bottom too")]),
        Q("4.NF.B.4", "Multiply.", work=big(frac(3, 10), " × 3 = ", FB(9, 10)), wrong=[("9/30", "multiplied the bottom too")]),
        Q("4.NF.B.4", "Multiply.", work=big(frac(3, 5), " × 2 = ", FB(6, 5)), accept=['1 1/5'], wrong=[("6/10", "multiplied the bottom too")]),
        Q("4.NF.B.4", "Multiply.", work=big(frac(3, 4), " × 3 = ", FB(9, 4)), accept=['2 1/4'], wrong=[("9/12", "multiplied the bottom too")]),
    ],
    # G4_Multiply_a_mixed_number_by_an_integer (W16) codes: 4.NF.B.4
    #   youdo: Multiply 1 1/6 × 4. Partition first. 1 1/6 × 4 = 4 4/6 (4 + 4/6)
    #   youdo: Multiply. 2 1/9 × 3 = 6 3/9
    #   exit: Multiply 1 1/7 × 3. Partition first. 1 1/7 × 3 = 3 3/7
    #   exit: Multiply 3 × 2 2/5. Write a mixed number. 3 × 2 2/5 = 7 1/5 (6 + 6/5 = 6 + 1 1/5)
    "Multiply a mixed number by an integer": [
        Q("4.NF.B.4", "Multiply.", work=big(mixed(1, 1, 5), " × 3 = ", FB(3, 5, whole=3)), accept=['18/5'], wrong=[("3 1/5", "multiplied the whole only")]),
        Q("4.NF.B.4", "Multiply.", work=big(mixed(2, 1, 8), " × 3 = ", FB(3, 8, whole=6)), accept=['51/8'], wrong=[("6 1/8", "multiplied the whole only")]),
        Q("4.NF.B.4", "Multiply.", work=big(mixed(1, 2, 7), " × 2 = ", FB(4, 7, whole=2)), accept=['18/7'], wrong=[("2 2/7", "multiplied the whole only")]),
        Q("4.NF.B.4", "Multiply.", work=big(mixed(1, 1, 6), " × 5 = ", FB(5, 6, whole=5)), accept=['35/6'], wrong=[("5 1/6", "multiplied the whole only")]),
    ],
    # G4_Calculate_a_fraction_of_a_quantity (W16) codes: 4.NF.B.4
    #   youdo: Find 1/3 of 18. 1/3 of 18 = 6
    #   youdo: Find 3/4 of 24. 1/4 of 24 = 3/4 of 24 = 6. 18.
    #   exit: 1/5 of 15 = 3. Use this to find 2/5 of 15. 2/5 of 15 = 6 (2 parts of 3)
    #   exit: True or false? 3/5 of 15 = 5. Circle. Then find 3/5 of 15. True False 3/5 of 15 = False. 15 ÷ 5 = 3, 3 × 3 = 9
    "Calculate a fraction of a quantity": [
        Q("4.NF.B.4", "Find " + frac(1, 5) + " of 30.", work=big(B(6)), wrong=[("150", "multiplied by 5")]),
        Q("4.NF.B.4", "Find " + frac(1, 6) + " of 42.", work=big(B(7)), wrong=[("252", "multiplied by 6")]),
        Q("4.NF.B.4", "Find " + frac(2, 5) + " of 20.", work=big(B(8)), wrong=[("4", "found 1 fifth only")]),
        Q("4.NF.B.4", "Find " + frac(3, 4) + " of 16.", work=big(B(12)), wrong=[("4", "found 1 fourth only")]),
    ],
    # G4_Fraction_of_an_amount (W17) codes: 4.NF.B.4
    #   youdo: Find 1/4 of 28. Use the bar model. 1/4 of 28 = 7
    #   youdo: Find 2/3 of 18. Use the bar model. 2/3 of 18 = 12 (18 ÷ 3 = 6, 6 × 2 = 12)
    #   exit: Find 4/5 of 40. 40 ÷ 5 = 4/5 of 40 = 8. 32.
    #   exit: True or false? 2/3 of 60 = 1/3 of 120. Circle. Explain. True False True: both are 40.
    "Fraction of an amount": [
        Q("4.NF.B.4", "Find " + frac(2, 3) + " of 27.", work=big(B(18)), wrong=[("9", "found 1 third only")]),
        Q("4.NF.B.4", "Find " + frac(3, 4) + " of 20.", work=big(B(15)), wrong=[("5", "found 1 fourth only")]),
    ],
    # G4_Find_the_whole (W17) codes: 4.NF.B.4
    #   youdo: 1/6 of a number is 5. Find the whole. The whole is 30
    #   youdo: 2/3 of a number is 30. Find the whole. 1 part = The whole is 15. 45.
    #   exit: 1/5 of a number is 9. What is the whole? The whole is 45 (9 × 5)
    #   exit: 2/7 of a number is 8. What is the whole? 1 part = The whole is 4. 28 (4 × 7).
    "Find the whole": [
        Q("4.NF.B.4", "Find the whole number.", work=frame(frac(1, 4), " of a number is 6.") + big("The number is ", B(24), "."), wrong=[("2", "divided 6 by 4")]),
        Q("4.NF.B.4", "Find the whole number.", work=frame(frac(1, 5), " of a number is 7.") + big("The number is ", B(35), "."), wrong=[("2", "divided 7 by 5")]),
    ],
    # G4_Use_fractions_as_operators (W17) codes: 4.NF.B.4
    #   youdo: Use the bar model. Complete. 1/4 of 20 = 1/4 × 20 = 5. 5.
    #   youdo: Complete. 5/6 × 12 = 5/6 of 12 = 10. 10.
    #   exit: Find 3/5 of 10 and 10 × 3/5. Same or different? 3/5 of 10 = 10 × 3/5 = same different 6. 6. Same.
    #   exit: Find 4/5 of 25. 4/5 of 25 = 20 (25 ÷ 5 × 4)
    "Use fractions as operators": [
        Q("4.NF.B.4", "Fill in.", work=big(frac(2, 3), " × 15 = ", B(10)), wrong=[("5", "found 1 third only")]),
        Q("4.NF.B.4", "Fill in.", work=big(frac(3, 4), " × 24 = ", B(18)), wrong=[("6", "found 1 fourth only")]),
    ],
}
