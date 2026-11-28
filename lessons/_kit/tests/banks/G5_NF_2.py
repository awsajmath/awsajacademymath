"""G5.NF.2 Fractions B: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G5.NF.2"

BANK = {
    # G5_Multiply_fractions_by_integers (W16) codes: 5.NF.B.4
    #   youdo: Find the product. 6/7
    #   youdo: Use the bars. Write the answer 2 ways. [picture] 6/5 = 1 1/5
    #   exit: Write the answer 2 ways. 12/7 = 1 5/7
    #   exit: Find the product. 5 1/4
    "Multiply fractions by integers": [
        Q("5.NF.B.4", "Multiply.", work=big(frac(2, 9), " × 4", " = ", FB(8, 9)), wrong=[("8/36", "multiplied the bottom too")]),
        Q("5.NF.B.4", "Multiply.", work=big(frac(3, 8), " × 2", " = ", FB(6, 8)), accept=['3/4'], wrong=[("6/16", "multiplied the bottom too")]),
    ],
    # G5_Multiply_fractions_by_fractions (W16) codes: 5.NF.B.4
    #   youdo: Use the grid. Find the product. [picture] 1/8
    #   youdo: Find the product. 1/15
    #   exit: Find the product. 1/10
    #   exit: Find the product in simplest form. 6/36 = 1/6
    "Multiply fractions by fractions": [
        Q("5.NF.B.4", "Multiply.", work=big(frac(1, 3), " × ", frac(1, 4), " = ", FB(1, 12)), wrong=[("2/7", "added")]),
        Q("5.NF.B.4", "Multiply.", work=big(frac(2, 3), " × ", frac(1, 5), " = ", FB(2, 15)), wrong=[("3/8", "added")]),
    ],
    # G5_Multiplication_as_scaling (W16) codes: 5.NF.B.5, 5.NF.B.5.A, 5.NF.B.5.B
    #   youdo: Circle. Is 3 × 4 greater or less than 4? greater less greater
    #   youdo: Circle. Is 1/2 × 10 greater or less than 10? greater less less
    #   exit: Compare. Do not multiply. Circle >, 3/5 × 40 ○ 40 < > = < (3/5 is less than 1)
    #   exit: Compare. Do not multiply. Circle >, 9/4 × 40 ○ 40 < > = > (9/4 is greater than 1)
    "Multiplication as scaling": [
        Q("5.NF.B.5", "Is 5 × " + frac(3, 4) + " greater or less than 5? Circle.", work=ch("greater", "less", right=1), wrong=[("greater", "thought multiplying always makes more")]),
        Q("5.NF.B.5", "Is " + frac(4, 3) + " × 6 greater or less than 6? Circle.", work=ch("greater", "less", right=0), wrong=[("less", "thought a fraction always makes less")]),
    ],
    # G5_Area_rectangle_fractional_sides (W17) codes: 5.NF.B.4.B
    #   youdo: Square: 1 unit by 1 unit. Find the shaded area. 1/2 × 1/4 = square units 1/8 square units
    #   youdo: Square: 1 unit by 1 unit. Find the shaded area. 2/3 × 1/3 = square units 2/9 square units
    #   exit: Square: 1 unit by 1 unit. Find the shaded area. 2/3 × 3/4 = square units 6/12 square units (= 1/2)
    #   exit: A card is 3/5 m long and 1/2 m wide. Find its area. m² 3/10 m²
    "Find the area of a rectangle with fractional side lengths": [
        Q("5.NF.B.4.b", "Find the area.", work=big(frac(1, 3), " × ", frac(1, 2), " = ", FB(1, 6), " square units"), accept=["1/6 square units"], wrong=[("2/5", "added")]),
        Q("5.NF.B.4.b", "Find the area.", work=big(frac(3, 4), " × ", frac(1, 2), " = ", FB(3, 8), " square units"), accept=["3/8 square units"], wrong=[("4/6", "added")]),
    ],
    # G5_Divide_a_fraction_by_an_integer (W17) codes: 5.NF.B.7
    #   youdo: Share the shaded parts between 2. 4/5 ÷ 2 = 2/5
    #   youdo: Find the answer. 6/11 ÷ 3 = 2/11
    #   exit: Find the answer. 6/7 ÷ 3 = 2/7
    #   exit: Find the answer. 1/9 ÷ 3 = 1/27
    "Divide a fraction by an integer": [
        Q("5.NF.B.7", "Divide.", work=big(frac(6, 7), " ÷ 2", " = ", FB(3, 7)), wrong=[("6/14", "divided the wrong part")]),
        Q("5.NF.B.7", "Divide.", work=big(frac(8, 9), " ÷ 4", " = ", FB(2, 9)), wrong=[("8/36", "multiplied the bottom")]),
    ],
    # G5_Divide_any_fraction_by_an_integer (W17) codes: 5.NF.B.7
    #   youdo: Split every part into 3. 1/2 ÷ 3 = 1/6
    #   youdo: Find the answer. 2/7 ÷ 3 = 2/21
    #   exit: Find the answer. 4/5 ÷ 3 = 4/15
    #   exit: 2/3 of a pizza is shared equally by 3 children. Find the fraction of the pizza each child gets. of the pizza 2
    "Divide any fraction by an integer": [
        Q("5.NF.B.7", "Divide.", work=big(frac(1, 4), " ÷ 2", " = ", FB(1, 8)), wrong=[("2/4", "multiplied")]),
        Q("5.NF.B.7", "Divide.", work=big(frac(2, 5), " ÷ 3", " = ", FB(2, 15)), wrong=[("6/5", "multiplied")]),
    ],
    # G5_Mixed_questions_with_fractions (W17) codes: 5.NF.B.6
    #   youdo: Find the answer. 2/5 × 3 = 6/5 = 1 1/5
    #   youdo: Find the answer. 3/4 ÷ 3 = 1/4
    #   exit: A rectangle is 1 1/2 m long and 3/4 m wide. Find the perimeter. Perimeter = m 4 1/2 m (1 1/2 + 3/4 = 2 1/4; 2 
    #   exit: Find the answer. Do × before +. 2/3 + 2/3 × 3 = 2 2/3
    "Mixed questions with fractions": [
        Q("5.NF.B.6", "Multiply. Write a mixed number.", work=big(frac(3, 5), " × 4", " = ", FB(2, 5, whole=2)), accept=['12/5'], wrong=[("12/20", "multiplied the bottom too")]),
        Q("5.NF.B.6", "Multiply. Write a mixed number.", work=big(frac(5, 6), " × 3", " = ", FB(3, 6, whole=2)), accept=['2 1/2', '15/6', '5/2'], wrong=[("15/18", "multiplied the bottom too")]),
    ],
    # G5_Fraction_of_an_amount (W18) codes: 5.NF.B.4
    #   youdo: Find 1/4 of 28. 1/4 of 28 = 7
    #   youdo: Find 3/4 of 28. 3/4 of 28 = 21
    #   exit: Find the answer. 3/5 of 200 = 120 (200 ÷ 5 = 40, 40 × 3 = 120)
    #   exit: Find 5/6 of 240 m. Use the bar. m 200 m (240 ÷ 6 = 40, 40 × 5)
    "Fraction of an amount": [
        Q("5.NF.B.4", "Find " + frac(3, 5) + " of 35.", work=big(B(21)), wrong=[("7", "found 1 fifth only")]),
        Q("5.NF.B.4", "Find " + frac(2, 7) + " of 42.", work=big(B(12)), wrong=[("6", "found 1 seventh only")]),
    ],
    # G5_Fraction_of_an_amount_find_the_whole (W18) codes: 5.NF.B.4
    #   youdo: 1/4 of a number is 9. Find the number. The whole is 36
    #   youdo: 1/5 of a number is 12. Find the number. The whole is 60
    #   exit: 1/3 of an amount is 20. Find the whole. The whole is 60
    #   exit: 4/5 of an amount is 20. Find one part. Then find the whole. One part is The whole is 5 and 25
    "Fraction of an amount - find the whole": [
        Q("5.NF.B.4", "Find the whole number.", work=frame(frac(1, 6), " of a number is 8.") + big("The number is ", B(48), "."), wrong=[("14", "added 6")]),
        Q("5.NF.B.4", "Find the whole number.", work=frame(frac(1, 3), " of a number is 14.") + big("The number is ", B(42), "."), wrong=[("17", "added 3")]),
    ],
    # G5_Divide_whole_by_unit_fraction (W18) codes: 5.NF.B.7, 5.NF.B.7.B, 5.NF.B.7.C
    #   youdo: Find how many fifths are in 1. 1 ÷ 1/5 = 5
    #   youdo: Find how many quarters are in 2. 2 ÷ 1/4 = 8
    #   exit: Find how many fifths are in 3. 3 ÷ 1/5 = 15
    #   exit: Omar has 4 m of rope. Each piece is 1/3 m long. Find the number of pieces. pieces 12 pieces (4 ÷ 1/3 = 12)
    "Divide a whole number by a unit fraction": [
        Q("5.NF.B.7.b", "Divide.", work=big("3 ÷ ", frac(1, 4), " = ", B(12)), wrong=[("3/4", "multiplied")]),
        Q("5.NF.B.7.b", "Divide.", work=big("2 ÷ ", frac(1, 5), " = ", B(10)), wrong=[("2/5", "multiplied")]),
    ],
}
