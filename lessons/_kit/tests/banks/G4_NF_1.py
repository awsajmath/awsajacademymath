"""G4.NF.1 Fractions A: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G4.NF.1"

BANK = {
    # G4_Equivalent_to_a_unit_fraction (W11) codes: 4.NF.A.1
    #   youdo: Use the bars. Complete. 1/4 = 4/16
    #   youdo: Use the bars. Complete. 1/5 = 2/10
    #   exit: Complete. Show the × arrows. × 3: 1/4 = 3/12
    #   exit: Use the bars. Write a fraction equivalent to 1/3. 1/3 = 4/12 (accept any equivalent, such as 2/6 or 3/9)
    "Find fractions equivalent to a unit fraction": [
        Q("4.NF.A.1", "Fill in.", work=big(frac(1, 3), " = ", frac(B(4), 12)), wrong=[("1", "kept the top number")]),
        Q("4.NF.A.1", "Fill in.", work=big(frac(1, 6), " = ", frac(B(3), 18)), wrong=[("1", "kept the top number")]),
    ],
    # G4_Equivalent_to_a_non_unit_fraction (W11) codes: 4.NF.A.1
    #   youdo: Use the bars. Complete 2/3 = ?/9. 2/3 = 6/9
    #   youdo: Use the bars. Complete 4/5 = ?/10. 4/5 = 8/10
    #   exit: Complete the equivalent fractions. 3/4 = 6/8 and 4/9 = 20/45
    #   exit: Tiny says 8/12 = 10/14 because “I added 2 to the numerator and the denominator.” Is Tiny right? Explain. Yes N
    "Find fractions equivalent to a non-unit fraction": [
        Q("4.NF.A.1", "Fill in.", work=big(frac(3, 4), " = ", frac(B(9), 12)), wrong=[("11", "added 8 to the top")]),
        Q("4.NF.A.1", "Fill in.", work=big(frac(2, 5), " = ", frac(B(6), 15)), wrong=[("12", "added 10 to the top")]),
    ],
    # G4_Recognise_equivalent_fractions (W12) codes: 4.NF.A.1
    #   youdo: Complete the equivalent fractions. 1/2 = 2/4 = 4/8
    #   youdo: Are the shaded parts the same size? Circle Yes or No. Complete. Yes No Yes. 1/3 = 2/6
    #   exit: Write the missing numbers. Is 3/4 equivalent to 12/16? Circle Yes or No. Yes. Both are × 4.
    #   exit: Circle the fractions equivalent to 5/7. 10/14 and 50/70
    "Recognize equivalent fractions": [
        Q("4.NF.A.1", "Circle the fraction equal to " + frac(2, 3) + ".", work=ch(frac(4, 6), frac(3, 4), frac(2, 6), right=0), wrong=[("2/6", "changed only the bottom")]),
        Q("4.NF.A.1", "Circle the fraction equal to " + frac(3, 5) + ".", work=ch(frac(3, 10), frac(6, 10), frac(5, 6), right=1), wrong=[("3/10", "changed only the bottom")]),
    ],
    # G4_Convert_improper_fractions_to_mixed_numbers (W12) codes: 4.NF.B.3
    #   youdo: Convert 7/4 to a mixed number. 1 3/4
    #   youdo: Write the improper fraction. Then convert it. 12/5 = 2 2/5
    #   exit: Convert 8/5 to a mixed number. 1 3/5
    #   exit: Convert 31/8 by dividing. Did the denominator change? Yes No 31 ÷ 8 = 3 r 7, so 31/8 = 3 7/8. No, the denomina
    "Convert improper fractions to mixed numbers": [
        Q("4.NF.B.3", "Write as a mixed number.", work=big(frac(11, 4), " = ", FB(3, 4, whole=2)), wrong=[("2 4/3", "did not use all the wholes")]),
        Q("4.NF.B.3", "Write as a mixed number.", work=big(frac(13, 5), " = ", FB(3, 5, whole=2)), wrong=[("1 8/5", "did not use all the wholes")]),
    ],
    # G4_Convert_mixed_numbers_to_improper_fractions (W12) codes: 4.NF.B.3
    #   youdo: Convert 2 3/4 to an improper fraction. 11/4
    #   youdo: Convert 2 3/8 to an improper fraction. 19/8
    #   exit: Convert 2 1/4 to an improper fraction. 9/4
    #   exit: Convert 5 1/6. Multiply, then add. 5 × 6 = 30, 30 + 1 = 31, so 31/6. The denominator stays 6.
    "Convert mixed numbers to improper fractions": [
        Q("4.NF.B.3", "Write as an improper fraction.", work=big(mixed(3, 1, 3), " = ", FB(10, 3)), wrong=[("4/3", "added 3 + 1")]),
        Q("4.NF.B.3", "Write as an improper fraction.", work=big(mixed(2, 4, 5), " = ", FB(14, 5)), wrong=[("6/5", "added 2 + 4")]),
    ],
    # G4_Compare_fractions_less_than_1 (W13) codes: 4.NF.A.2
    #   youdo: Shade the bars. Then write <, > or =. Shade 1 and 3 quarters: 1/4 < 3/4
    #   youdo: Shade the bars. Then write <, > or =. Shade 1 quarter and 1 third: 1/4 < 1/3
    #   exit: Compare 3/4 and 5/8. Write <, > or =. 3/4 = 6/8, so 3/4 > 5/8
    #   exit: Compare 3/10 and 3/23. Write <, > or =. 3/10 > 3/23
    "Compare fractions less than 1": [
        Q("4.NF.A.2", "Write &lt;, &gt; or =.", work=big(frac(1, 3), " ", BS("&gt;"), " ", frac(1, 5)), wrong=[("&lt;", "thought a bigger bottom number means more")]),
        Q("4.NF.A.2", "Write &lt;, &gt; or =.", work=big(frac(1, 6), " ", BS("&lt;"), " ", frac(1, 4)), wrong=[("&gt;", "thought a bigger bottom number means more")]),
    ],
    # G4_Order_fractions_less_than_1 (W13) codes: 4.NF.A.2
    #   youdo: Circle 3/8, 7/8 and 5/8 on the line. Write them in ascending order. 3/8, 5/8, 7/8
    #   youdo: Shade the bars. Write the fractions in order, smallest first. 2/7, 2/5, 2/3
    #   exit: Write 4/5, 1/2, 2/5, 7/10 in ascending order. 2/5, 1/2, 7/10, 4/5
    #   exit: Write 1/4, 2/6, 10/12, 5/24 in descending order. 10/12, 2/6, 1/4, 5/24
    "Order fractions less than 1": [
        Q("4.NF.A.2", "Circle the smallest fraction.", work=ch(frac(2, 3), frac(2, 9), frac(2, 5), right=1), wrong=[("2/3", "chose the smallest bottom number")]),
        Q("4.NF.A.2", "Circle the greatest fraction.", work=ch(frac(3, 8), frac(3, 4), frac(3, 10), right=1), wrong=[("3/10", "chose the biggest bottom number")]),
    ],
    # G4_Compare_and_order_fractions_greater_than_1 (W13) codes: 4.NF.A.2
    #   youdo: Use the bars. Write <, > or =. 5/3 = 10/6, so 5/3 > 9/6
    #   youdo: Same denominator. Write <, > or =. 7/4 10/9
    #   exit: Which is greater: 5/2 or 9/4? Write <, > or =. 5/2 = 10/4, so 5/2 > 9/4
    #   exit: Which is greater: 2 3/7 or 2 9/14? Write <, > or =. 3/7 = 6/14, so 2 3/7 < 2 9/14
    "Compare and order fractions greater than 1": [
        Q("4.NF.A.2", "Write &lt;, &gt; or =.", work=big(frac(7, 4), " ", BS("&gt;"), " ", frac(5, 4)), wrong=[("&lt;", "compared the wrong way")]),
        Q("4.NF.A.2", "Write &lt;, &gt; or =.", work=big(frac(8, 3), " ", BS("&lt;"), " ", frac(11, 3)), wrong=[("&gt;", "compared the wrong way")]),
    ],
    # G4_Decompose_a_fraction (W13) codes: 4.NF.B.3.b, 4.NF.B.3
    #   youdo: Look at the colors. Complete the sum. 5/8 = 2/8 + 3/8
    #   youdo: Look at the colors. Complete the sum. 6/7 = 1/7 + 2/7 + 3/7
    #   exit: Write 4/6 as a sum in two different ways. For example 1/6 + 3/6, 2/6 + 2/6, 1/6 + 1/6 + 2/6
    #   exit: Complete the sum. 1 2/5 = 5/5 + 2/5
    "Decompose a fraction into a sum of fractions (equations and drawings)": [
        Q("4.NF.B.3.b", "Fill in.", work=big(frac(7, 8), " = ", frac(3, 8), " + ", FB(4, 8)), wrong=[("4/0", "subtracted the bottoms")]),
        Q("4.NF.B.3.b", "Fill in.", work=big(frac(5, 6), " = ", frac(1, 6), " + ", FB(4, 6)), wrong=[("4/0", "subtracted the bottoms")]),
    ],
    # G4_Add_subtract_fractions_same_denominator (W13) codes: 4.NF.B.3
    #   youdo: Use the bars. Add. 3/5 + 4/5 = 7/5 = 1 2/5
    #   youdo: Cross out 3 fifths. Subtract. 9/5 − 3/5 = 6/5 = 1 1/5
    #   exit: Find 7/9 + 8/9. Write the answer as a mixed number. 15/9 = 1 6/9
    #   exit: Find 3 − 5/7. Use the bars. 3 − 5/7 = 2 2/7
    "Add and subtract fractions with the same denominator": [
        Q("4.NF.B.3", "Add.", work=big(frac(4, 7), " + ", frac(2, 7), " = ", FB(6, 7)), wrong=[("6/14", "added the bottoms")]),
        Q("4.NF.B.3", "Add.", work=big(frac(3, 8), " + ", frac(4, 8), " = ", FB(7, 8)), wrong=[("7/16", "added the bottoms")]),
    ],
    # G4_Add_fractions_within_1 (W14) codes: 4.NF.B.3
    #   youdo: Find 1/2 + 1/4. 2/4 + 1/4 = 3/4
    #   youdo: Find 1/5 + 2/10. 2/10 + 2/10 = 4/10
    #   exit: Find 1/4 + 1/8. 2/8 + 1/8 = 3/8
    #   exit: Find 2/3 + 2/9. 6/9 + 2/9 = 8/9
    "Add fractions within 1": [
        Q("4.NF.B.3", "Add.", work=big(frac(1, 3), " + ", frac(1, 6), " = ", FB(3, 6)), accept=['1/2'], wrong=[("2/9", "added the tops and the bottoms")]),
        Q("4.NF.B.3", "Add.", work=big(frac(1, 4), " + ", frac(3, 8), " = ", FB(5, 8)), wrong=[("4/12", "added the tops and the bottoms")]),
    ],
    # G4_Add_fractions_with_total_greater_than_1 (W14) codes: 4.NF.B.3
    #   youdo: Find 1/2 + 5/8. 4/8 + 5/8 = 9/8 = 1 1/8
    #   youdo: Find 5/6 + 1/3. 5/6 + 2/6 = 7/6 = 1 1/6
    #   exit: Find 3/4 + 5/12. 9/12 + 5/12 = 14/12 = 1 2/12
    #   exit: Find 4/5 + 7/20. 16/20 + 7/20 = 23/20 = 1 3/20
    "Add fractions with total greater than 1": [
        Q("4.NF.B.3", "Add. Write a mixed number.", work=big(frac(3, 4), " + ", frac(1, 2), " = ", FB(1, 4, whole=1)), accept=['5/4'], wrong=[("4/6", "added the tops and the bottoms")]),
        Q("4.NF.B.3", "Add. Write a mixed number.", work=big(frac(2, 3), " + ", frac(5, 6), " = ", FB(3, 6, whole=1)), accept=['1 1/2', '9/6', '3/2'], wrong=[("7/9", "added the tops and the bottoms")]),
    ],
    # G4_Add_to_a_mixed_number (W14) codes: 4.NF.B.3
    #   youdo: Find 1 1/4 + 2. 1 + 2 = 3; 3 1/4
    #   youdo: Find 2 2/6 + 3/6. 2 2/6 + 3/6 = 2 5/6
    #   exit: Find 3 4/7 + 2/7. 3 4/7 + 2/7 = 3 6/7
    #   exit: Find 2 1/3 + 4/9. 1/3 = 3/9; 2 3/9 + 4/9 = 2 7/9
    "Add to a mixed number": [
        Q("4.NF.B.3", "Add.", work=big(mixed(3, 1, 5), " + ", frac(2, 5), " = ", FB(3, 5, whole=3)), wrong=[("3 3/10", "added the bottoms")]),
        Q("4.NF.B.3", "Add.", work=big(mixed(1, 2, 7), " + ", frac(3, 7), " = ", FB(5, 7, whole=1)), wrong=[("1 5/14", "added the bottoms")]),
    ],
    # G4_Add_two_mixed_numbers (W14) codes: 4.NF.B.3
    #   youdo: Find 1 1/3 + 2 1/3. 1 + 2 = 3; 1/3 + 1/3 = 2/3; 3 2/3
    #   youdo: Find 2 2/5 + 1 1/5. 2 + 1 = 3; 2/5 + 1/5 = 3/5; 3 3/5
    #   exit: Find 2 2/5 + 2 3/10. 2 + 2 = 4; 4/10 + 3/10 = 7/10; 4 7/10
    #   exit: Find 3 2/3 + 2 7/12. 3 + 2 = 5; 8/12 + 7/12 = 15/12 = 1 3/12; 6 3/12
    "Add two mixed numbers": [
        Q("4.NF.B.3", "Add.", work=big(mixed(2, 1, 4), " + ", mixed(1, 2, 4), " = ", FB(3, 4, whole=3)), wrong=[("3 3/8", "added the bottoms")]),
        Q("4.NF.B.3", "Add.", work=big(mixed(3, 1, 6), " + ", mixed(2, 4, 6), " = ", FB(5, 6, whole=5)), wrong=[("5 5/12", "added the bottoms")]),
    ],
    # G4_Subtract_fractions (W15) codes: 4.NF.B.3
    #   youdo: Find 5/6 − 2/3. 2/3 = 4/6; 5/6 − 4/6 = 1/6
    #   youdo: Find 7/8 − 3/4. 3/4 = 6/8; 7/8 − 6/8 = 1/8
    #   exit: Find 4/6 − 1/3. 1/3 = 2/6; 4/6 − 2/6 = 2/6
    #   exit: Explain why 3/5 − 1/10 is not 2/5. The parts are different sizes. 3/5 = 6/10, so 6/10 − 1/10 = 5/10.
    "Subtract fractions": [
        Q("4.NF.B.3", "Subtract.", work=big(frac(5, 6), " − ", frac(1, 3), " = ", FB(3, 6)), accept=['1/2'], wrong=[("4/3", "subtracted the tops and the bottoms")]),
        Q("4.NF.B.3", "Subtract.", work=big(frac(7, 10), " − ", frac(2, 5), " = ", FB(3, 10)), wrong=[("5/5", "subtracted the tops and the bottoms")]),
    ],
    # G4_Subtract_two_mixed_numbers (W15) codes: 4.NF.B.3
    #   youdo: Find 5 7/8 − 2 3/8. 5 − 2 = 3; 7/8 − 3/8 = 4/8; 3 4/8
    #   youdo: Find 4 4/5 − 1 1/5. 4 − 1 = 3; 4/5 − 1/5 = 3/5; 3 3/5
    #   exit: Find 3 3/5 − 1 8/15. 3/5 = 9/15; 3 − 1 = 2; 9/15 − 8/15 = 1/15; 2 1/15
    #   exit: Find 3 1/4 − 2 3/4. 3 1/4 = 2 5/4; 2 − 2 = 0; 5/4 − 3/4 = 2/4; 2/4
    "Subtract two mixed numbers": [
        Q("4.NF.B.3", "Subtract.", work=big(mixed(4, 5, 6), " − ", mixed(1, 2, 6), " = ", FB(3, 6, whole=3)), accept=['3 1/2'], wrong=[("3 3/0", "subtracted the bottoms")]),
        Q("4.NF.B.3", "Subtract.", work=big(mixed(5, 7, 9), " − ", mixed(3, 4, 9), " = ", FB(3, 9, whole=2)), accept=['2 1/3'], wrong=[("2 3/0", "subtracted the bottoms")]),
    ],
    # G4_Subtract_from_a_mixed_number_breaking_the_whole (W15) codes: 4.NF.B.3
    #   youdo: Find 2 1/3 − 2/3. 2 1/3 = 1 4/3; 4/3 − 2/3 = 2/3; 1 2/3
    #   youdo: Find 3 1/4 − 3/4. 3 1/4 = 2 5/4; 5/4 − 3/4 = 2/4; 2 2/4
    #   exit: Find 3 1/5 − 4/5. 3 1/5 = 2 6/5; 6/5 − 4/5 = 2/5; 2 2/5
    #   exit: Aisha has 3 1/4 bags of sugar. Aisha uses 7/8 of a bag. Find how much is left. 1/4 = 2/8; 3 2/8 = 2 10/8; 10/8
    "Subtract from a mixed number - breaking the whole": [
        Q("4.NF.B.3", "Subtract.", work=big(mixed(3, 1, 5), " − ", frac(3, 5), " = ", FB(3, 5, whole=2)), wrong=[("3 2/5", "took 1 from 3 instead of breaking a whole")]),
        Q("4.NF.B.3", "Subtract.", work=big(mixed(4, 2, 7), " − ", frac(5, 7), " = ", FB(4, 7, whole=3)), wrong=[("4 3/7", "took 2 from 5 instead of breaking a whole")]),
    ],
    # G4_Subtract_from_a_mixed_number (W15) codes: 4.NF.B.3
    #   youdo: Find 3 2/5 − 1. 3 − 1 = 2; 2 2/5
    #   youdo: Find 2 3/4 − 1/4. 3/4 − 1/4 = 2/4; 2 2/4
    #   exit: Find 3 4/5 − 2. 3 − 2 = 1; 1 4/5
    #   exit: Find 2 2/3 − 1/6. 2/3 = 4/6; 4/6 − 1/6 = 3/6; 2 3/6
    "Subtract from a mixed number": [
        Q("4.NF.B.3", "Subtract.", work=big(mixed(4, 5, 8), " − ", frac(2, 8), " = ", FB(3, 8, whole=4)), wrong=[("2 5/8", "took 2 from the whole")]),
        Q("4.NF.B.3", "Subtract.", work=big(mixed(5, 4, 9), " − ", frac(1, 9), " = ", FB(3, 9, whole=5)), accept=['5 1/3'], wrong=[("4 4/9", "took 1 from the whole")]),
    ],
    # G4_Add_tenths_and_hundredths (W19) codes: 4.NF.C.5
    #   youdo: Find 1/10 + 6/100. 10/100 + 6/100 = 16/100
    #   youdo: Find 4/10 + 3/100. 40/100 + 3/100 = 43/100
    #   exit: Find 5/10 + 9/100. 50/100 + 9/100 = 59/100
    #   exit: Find 2/100 + 6/10. 2/100 + 60/100 = 62/100
    "Add tenths and hundredths (rename tenths as hundredths)": [
        Q("4.NF.C.5", "Add.", work=big(frac(3, 10), " + ", frac(4, 100), " = ", FB(34, 100)), wrong=[("7/110", "added the tops and the bottoms")]),
        Q("4.NF.C.5", "Add.", work=big(frac(6, 10), " + ", frac(7, 100), " = ", FB(67, 100)), wrong=[("13/110", "added the tops and the bottoms")]),
    ],
}
