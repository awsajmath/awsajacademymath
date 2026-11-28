"""G4.NF.3 Decimals (tenths and hundredths): lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G4.NF.3"

BANK = {
    # G4_Decimals_up_to_2_decimal_places (W19) codes: 4.NF.C.6
    #   youdo: Write the number on the chart. The number is 0.23
    #   youdo: Each small square is 1 hundredth. Write the shaded part as a decimal. hundredths The decimal is 8 hundredths. 
    #   exit: Write the number: 0 ones, 5 tenths and 6 hundredths. The number is 0.56
    #   exit: What is the value of the 7 in 3.07? The value is 0.07 (7 hundredths)
    "Decimals up to 2 decimal places": [
        Q("4.NF.C.6", "Write the shaded part as a decimal.", svg=hgrid(37), work=frame(B("0.37")), wrong=[("37", "wrote the squares, not hundredths")]),
        Q("4.NF.C.6", "Write the shaded part as a decimal.", svg=hgrid(58), work=frame(B("0.58")), wrong=[("58", "wrote the squares, not hundredths")]),
        Q("4.NF.C.6", "Write the decimal.", work=frame("4 tenths and 6 hundredths = ", B("0.46")), wrong=[("0.64", "swapped tenths and hundredths")]),
        Q("4.NF.C.6", "Write the decimal.", work=frame("7 tenths and 2 hundredths = ", B("0.72")), wrong=[("0.27", "swapped tenths and hundredths")]),
    ],
    # G4_Equivalent_fractions_and_decimals_tenths (W19) codes: 4.NF.C.6
    #   youdo: Write the shaded part as a fraction and as a decimal. fraction = decimal = 5/10. 0.5.
    #   youdo: Write as a decimal. 3 10 = 9 10 = 0.3. 0.9.
    #   exit: Write the fraction as a decimal. 3 10 = 0.3
    #   exit: Write the mixed number as a decimal. 2 7 10 = 2.7
    "Equivalent fractions and decimals (tenths)": [
        Q("4.NF.C.6", "Write as a decimal.", work=big(frac(7, 10), " = ", B("0.7")), wrong=[("0.07", "wrote hundredths")]),
        Q("4.NF.C.6", "Write as a decimal.", work=big(frac(4, 10), " = ", B("0.4")), wrong=[("0.04", "wrote hundredths")]),
        Q("4.NF.C.6", "Write the shaded part as a decimal.", svg=fbar(10, 3, W=420), work=frame(B("0.3")), wrong=[("3", "counted the parts")]),
        Q("4.NF.C.6", "Write the shaded part as a decimal.", svg=fbar(10, 8, W=420), work=frame(B("0.8")), wrong=[("8", "counted the parts")]),
    ],
    # G4_Equivalent_fractions_and_decimals_hundredths (W19) codes: 4.NF.C.6
    #   youdo: Write the fraction and the decimal. = 63/100 = 0.63
    #   youdo: Write the fraction and the decimal. = 5/100 = 0.05
    #   exit: Write 3/100 as a decimal. Write 0.06 as a fraction. 3/100 = 0.06 = 0.03 and 6/100
    #   exit: Write 2 55/100 as a decimal. 2 55/100 = 2.55
    "Equivalent fractions and decimals (hundredths)": [
        Q("4.NF.C.6", "Write as a decimal.", work=big(frac(31, 100), " = ", B("0.31")), wrong=[("3.1", "wrote tenths")]),
        Q("4.NF.C.6", "Write as a decimal.", work=big(frac(84, 100), " = ", B("0.84")), wrong=[("8.4", "wrote tenths")]),
        Q("4.NF.C.6", "Write as a decimal.", work=big(frac(6, 100), " = ", B("0.06")), wrong=[("0.6", "left out the zero tenths")]),
        Q("4.NF.C.6", "Write as a decimal.", work=big(frac(9, 100), " = ", B("0.09")), wrong=[("0.9", "left out the zero tenths")]),
    ],
    # G4_Equivalent_fractions_and_decimals (W19) codes: 4.NF.C.6
    #   youdo: Complete. 2/5 = 10 = 4/10 = 0.4
    #   youdo: Complete the number line. 2/4; 0.5 and 0.75
    #   exit: Write 1/4 and 3/5 as decimals. 1/4 = 3/5 = 0.25 and 0.6
    #   exit: The line has 5 equal intervals. Write the fraction and the decimal for the first mark. 1/5 = 0.2
    "Equivalent fractions and decimals": [
        Q("4.NF.C.6", "Fill in.", work=big(frac(1, 2), " = ", frac(B(5), 10), " = ", B("0.5")), wrong=[("0.2", "wrote the bottom number")]),
        Q("4.NF.C.6", "Fill in.", work=big(frac(3, 5), " = ", frac(B(6), 10), " = ", B("0.6")), wrong=[("0.35", "wrote the digits side by side")]),
        Q("4.NF.C.6", "Write as a decimal.", work=big(frac(1, 4), " = ", B("0.25")), wrong=[("0.4", "wrote the bottom number")]),
        Q("4.NF.C.6", "Write as a decimal.", work=big(frac(3, 4), " = ", B("0.75")), wrong=[("0.34", "wrote the digits side by side")]),
    ],
}
