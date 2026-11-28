"""G3.NF.1 Fractions: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G3.NF.1"

BANK = {
    # G3_Understand_the_whole (W07) codes: 3.NF.A.1
    #   youdo: How many equal parts make 1 whole? Write each part. parts [picture] 6 equal parts. Each part is 1/6.
    #   youdo: All the parts are shaded. Write the fraction. = 1 whole 9/9 = 1 whole
    #   exit: A whole is split into 5 equal parts. What fraction is each part? [picture] 1 fifth
    #   exit: 6/10 is shaded. What fraction makes 1 whole? 6/10 + = 1 4 tenths
    "Understand the whole": [
        Q("3.NF.A.1", "What fraction is shaded?", svg=fbar(5, 1), work=frame(FB(1, 5)), wrong=[("1/4", "counted the white parts")]),
        Q("3.NF.A.1", "What fraction is shaded?", svg=fbar(8, 1), work=frame(FB(1, 8)), wrong=[("1/7", "counted the white parts")]),
        Q("3.NF.A.1", "Fill in to make 1 whole.", work=big(frac(3, 8), " + ", FB(5, 8), " = 1"), wrong=[("5/16", "added the bottoms")]),
        Q("3.NF.A.1", "Fill in to make 1 whole.", work=big(frac(2, 6), " + ", FB(4, 6), " = 1"), wrong=[("4/12", "added the bottoms")]),
    ],
    # G3_Understand_improper_fractions (W09) codes: 3.NF.A.1, 3.NF.A.3.C
    #   youdo: Complete. 4/4 = 1 whole, 8/4 = 2 wholes
    #   youdo: Find how many wholes. 6, 3, 2
    #   exit: There are 4 quarters in 1 whole. Find the quarters in 3 wholes. quarters 12 quarters: 12/4
    #   exit: Circle the improper fractions. 5/5 and 7/4
    "Understand improper fractions": [
        Q("3.NF.A.3.c", "How many wholes?", work=big(frac(8, 4), " = ", B(2), " wholes"), wrong=[("4", "read the bottom number")]),
        Q("3.NF.A.3.c", "How many wholes?", work=big(frac(15, 5), " = ", B(3), " wholes"), wrong=[("5", "read the bottom number")]),
        Q("3.NF.A.1", "Write the fraction. Each bar is 1 whole.", svg=fbars((3, 3), (3, 1)), work=frame(FB(4, 3)), wrong=[("4/6", "counted all the parts as one whole")]),
        Q("3.NF.A.1", "Write the fraction. Each bar is 1 whole.", svg=fbars((4, 4), (4, 3)), work=frame(FB(7, 4)), wrong=[("7/8", "counted all the parts as one whole")]),
    ],
    # G3_Equivalent_fractions_on_a_number_line (W09) codes: 3.NF.A.2, 3.NF.A.3.A
    #   youdo: Complete the equivalent fractions. 1/3 = 6 2/3 = 6 1/3 = 2/6 and 2/3 = 4/6
    #   youdo: Complete the equivalent fractions. 2/4 = 8 3/4 = 8 2/4 = 4/8 and 3/4 = 6/8
    #   exit: Find the fraction equal to 1/3. Complete. 1/3 = 12 1 third = 4 twelfths
    #   exit: Is 3 1/3 equivalent to 6 2/6? How do you know? Yes No because No. 3 and 1 third is near 3 and 6 and 2 sixths i
    "Equivalent fractions on a number line": [
        Q("3.NF.A.2", "Write the fraction at the arrow.", svg=fline(4, 1, arrow=3), work=frame(FB(3, 4)), wide=True, wrong=[("3/5", "counted the ticks, not the parts")]),
        Q("3.NF.A.2", "Write the fraction at the arrow.", svg=fline(6, 1, arrow=5), work=frame(FB(5, 6)), wide=True, wrong=[("5/7", "counted the ticks, not the parts")]),
        Q("3.NF.A.3.a", "Fill in.", work=big(frac(1, 2), " = ", frac(B(3), 6)), wrong=[("1", "kept the top number")]),
        Q("3.NF.A.3.a", "Fill in.", work=big(frac(1, 4), " = ", frac(B(2), 8)), wrong=[("1", "kept the top number")]),
    ],
    # G3_Equivalent_fraction_families (W10) codes: 3.NF.A.3.B, 4.NF.A.1
    #   youdo: Shade the bottom bar to show the same amount. 3/6
    #   youdo: Shade the bottom bar to show the same amount. 4/8
    #   exit: Split each third into 3 equal parts. Complete. 2/3 = 6/9
    #   exit: Write one fraction equal to 4/6. 2/3 or 8/12 (any equal fraction, e.g. 6/9, 12/18)
    "Equivalent fraction families": [
        Q("3.NF.A.3.b", "Fill in.", work=big(frac(1, 3), " = ", frac(3, B(9))), wrong=[("5", "added 2 to the bottom")]),
        Q("3.NF.A.3.b", "Fill in.", work=big(frac(1, 5), " = ", frac(2, B(10))), wrong=[("6", "added 1 to the bottom")]),
        Q("3.NF.A.3.b", "Circle the fraction equal to the shaded part.", svg=fbar(4, 2), work=ch(frac(1, 2), frac(1, 4), frac(2, 3), right=0), wrong=[("1/4", "counted one part")]),
        Q("3.NF.A.3.b", "Circle the fraction equal to the shaded part.", svg=fbar(6, 2), work=ch(frac(1, 3), frac(1, 2), frac(2, 3), right=0), wrong=[("1/2", "guessed the halfway")]),
    ],
}
