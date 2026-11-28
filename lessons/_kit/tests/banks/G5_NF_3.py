"""G5.NF.3 Fractions and Decimals: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G5.NF.3"

BANK = {
    # G5_Decimal_and_fraction_equivalents (W19) codes: 5.NF.B.3, 4.NF.C.6
    #   youdo: Each small square is 1 hundredth. Write the shaded part as a fraction and as a decimal. = 23/100 = 0.23
    #   youdo: Write each fraction as a decimal. 3 10 = 9 100 = 41 100 = 0.3. 0.09. 0.41.
    #   exit: Write 17/20 as a decimal. 17 20 = 100 = 85/100 = 0.85
    #   exit: Write 137/500 as a decimal. 137 500 = 1,000 = 274/1,000 = 0.274
    "Decimal and fraction equivalents": [
        Q("4.NF.C.6", "Write the shaded part as a decimal.", svg=hgrid(47), work=frame(B("0.47")), wrong=[("47", "wrote the squares, not hundredths")]),
        Q("4.NF.C.6", "Write the shaded part as a decimal.", svg=hgrid(71), work=frame(B("0.71")), wrong=[("71", "wrote the squares, not hundredths")]),
        Q("4.NF.C.6", "Write as a decimal.", work=big(frac(7, 100), " = ", B("0.07")), wrong=[("0.7", "wrote tenths")]),
        Q("4.NF.C.6", "Write as a decimal.", work=big(frac(3, 100), " = ", B("0.03")), wrong=[("0.3", "wrote tenths")]),
        Q("4.NF.C.6", "Write as a decimal.", work=big(frac(3, 5), " = ", B("0.6")), wrong=[("0.35", "wrote the digits side by side")]),
        Q("4.NF.C.6", "Write as a decimal.", work=big(frac(2, 5), " = ", B("0.4")), wrong=[("0.25", "wrote the digits side by side")]),
    ],
    # G5_Fractions_as_division (W19) codes: 5.NF.B.3
    #   youdo: Write each fraction as a division. 1 3 = ÷ 5 8 = ÷ 1 ÷ 3. 5 ÷ 8.
    #   youdo: Write each division as a fraction. 2 ÷ 9 = 7 ÷ 10 = 2/9. 7/10.
    #   exit: Write 1/8 as a division. Then find the decimal. 1 8 = ÷ = 1 ÷ 8 = 0.125
    #   exit: 3 children share 7 dates equally. How many dates does each child get? dates 7 ÷ 3 = 2 1/3 dates
    "Fractions as division": [
        Q("5.NF.B.3", "Write the fraction as a division.", work=big(frac(3, 7), " = ", B(3), " ÷ ", B(7)), accept=["3 ÷ 7"], wrong=[("7 ÷ 3", "divided the wrong way")]),
        Q("5.NF.B.3", "Write the fraction as a division.", work=big(frac(5, 9), " = ", B(5), " ÷ ", B(9)), accept=["5 ÷ 9"], wrong=[("9 ÷ 5", "divided the wrong way")]),
        Q("5.NF.B.3", "Write the division as a fraction.", work=big("4 ÷ 9 = ", FB(4, 9)), wrong=[("9/4", "turned it upside down")]),
        Q("5.NF.B.3", "Write the division as a fraction.", work=big("6 ÷ 11 = ", FB(6, 11)), wrong=[("11/6", "turned it upside down")]),
        Q("5.NF.B.3", "Find how much each child gets.", work=frame("3 pizzas are shared by 4 children.") + frame(FB(3, 4), " of a pizza"), wrong=[("4/3", "divided the wrong way")]),
        Q("5.NF.B.3", "Find how much each child gets.", work=frame("2 cakes are shared by 5 children.") + frame(FB(2, 5), " of a cake"), wrong=[("5/2", "divided the wrong way")]),
    ],
}
