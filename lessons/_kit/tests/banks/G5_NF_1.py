"""G5.NF.1 Fractions A: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G5.NF.1"

BANK = {
    # G5_Equivalent_fractions_and_simplifying (W14) codes: 4.NF.A.1
    #   youdo: Simplify 2/4. 2/4 = 1/2
    #   youdo: Simplify 3/9. ÷ 3: 3/9 = 1/3
    #   exit: Simplify 9/12. ÷ 3: 9/12 = 3/4
    #   exit: Can 7/10 be simplified? Circle Yes or No. Yes No No. 7 and 10 have no common factor but 1.
    "Equivalent fractions and simplifying": [
        Q("4.NF.A.1", "Simplify.", work=big(frac(6, 8), " = ", FB(3, 4)), wrong=[("3/8", "halved the top only")]),
        Q("4.NF.A.1", "Simplify.", work=big(frac(4, 10), " = ", FB(2, 5)), wrong=[("2/10", "halved the top only")]),
    ],
    # G5_Equivalent_fractions_on_a_number_line (W14) codes: 4.NF.A.1
    #   youdo: Write the point two ways. 2/4 = 1/2
    #   youdo: Write the point two ways. 2/3 = 4/6
    #   exit: Write the point two ways. 4/6 = 2/3
    #   exit: Write 6/10 in its simplest form. 3/5 (÷ 2)
    "Equivalent fractions on a number line": [
        Q("4.NF.A.1", "Write the fraction at the arrow 2 ways.", svg=fline(4, 1, arrow=2), work=big(FB(2, 4), " = ", FB(1, 2)), wide=True, wrong=[("2/5", "counted the ticks")]),
        Q("4.NF.A.1", "Write the fraction at the arrow 2 ways.", svg=fline(6, 1, arrow=4), work=big(FB(4, 6), " = ", FB(2, 3)), wide=True, wrong=[("4/7", "counted the ticks")]),
    ],
    # G5_Compare_and_order_denominator (W14) codes: 4.NF.A.2
    #   youdo: Write <, > or =. 4/8 > 3/8, so 1/2 > 3/8
    #   youdo: Write <, > or =. 4/10 > 3/10, so 2/5 > 3/10
    #   exit: Write <, > or =. 9/15 < 10/15, so 3/5 < 2/3
    #   exit: True or false? With the same denominator, the greater numerator is the greater fraction. True False True (for 
    "Compare and order (denominator)": [
        Q("4.NF.A.2", "Write &lt;, &gt; or =.", work=big(frac(3, 4), " ", BS("&gt;"), " ", frac(5, 8)), wrong=[("&lt;", "compared the tops without a common bottom")]),
        Q("4.NF.A.2", "Write &lt;, &gt; or =.", work=big(frac(2, 3), " ", BS("&lt;"), " ", frac(5, 6)), wrong=[("&gt;", "compared without a common bottom")]),
    ],
    # G5_Compare_and_order_numerator (W14) codes: 4.NF.A.2
    #   youdo: Write <, > or =. 5/6 > 5/8
    #   youdo: Write <, > or =. 3/10 < 3/4
    #   exit: Write <, > or =. 4/7 < 4/5; 3/10 > 3/11
    #   exit: Order 3/8, 3/11 and 3/5 from smallest to greatest. 3/11, 3/8, 3/5
    "Compare and order (numerator)": [
        Q("4.NF.A.2", "Write &lt;, &gt; or =.", work=big(frac(4, 7), " ", BS("&gt;"), " ", frac(4, 9)), wrong=[("&lt;", "thought a bigger bottom means more")]),
        Q("4.NF.A.2", "Write &lt;, &gt; or =.", work=big(frac(2, 9), " ", BS("&lt;"), " ", frac(2, 5)), wrong=[("&gt;", "thought a bigger bottom means more")]),
    ],
    # G5_Add_and_subtract_simple_fractions (W14) codes: 5.NF.A.1
    #   youdo: Find 1/2 + 1/4. 2/4 + 1/4 = 3/4
    #   youdo: Find 3/4 − 1/8. 6/8 − 1/8 = 5/8
    #   exit: Find 1/3 + 7/12. 4/12 + 7/12 = 11/12
    #   exit: Find 3/4 − 5/8. 6/8 − 5/8 = 1/8
    "Add and subtract simple fractions": [
        Q("5.NF.A.1", "Add.", work=big(frac(1, 2), " + ", frac(3, 8), " = ", FB(7, 8)), wrong=[("4/10", "added the tops and the bottoms")]),
        Q("5.NF.A.1", "Subtract.", work=big(frac(3, 4), " − ", frac(3, 8), " = ", FB(3, 8)), wrong=[("0/4", "subtracted the tops and the bottoms")]),
    ],
    # G5_Add_and_subtract_any_two_fractions (W15) codes: 5.NF.A.1
    #   youdo: Find 1/2 + 1/3. 1/2 = 3/6; 1/3 = 2/6; 3/6 + 2/6 = 5/6
    #   youdo: Find 3/4 − 1/3. 3/4 = 9/12; 1/3 = 4/12; 9/12 − 4/12 = 5/12
    #   exit: Find 1/5 + 3/4. 1/5 = 4/20; 3/4 = 15/20; 4/20 + 15/20 = 19/20
    #   exit: Find 2/3 + 3/4. 2/3 = 8/12; 3/4 = 9/12; 8/12 + 9/12 = 17/12 = 1 5/12
    "Add and subtract any two fractions": [
        Q("5.NF.A.1", "Add.", work=big(frac(1, 3), " + ", frac(1, 4), " = ", FB(7, 12)), wrong=[("2/7", "added the tops and the bottoms")]),
        Q("5.NF.A.1", "Subtract.", work=big(frac(2, 3), " − ", frac(1, 5), " = ", FB(7, 15)), wrong=[("1/2", "subtracted the tops and the bottoms")]),
    ],
    # G5_Add_mixed_numbers (W15) codes: 5.NF.A.1
    #   youdo: Find 1 1/4 + 2 1/3. 1/4 = 3/12; 1/3 = 4/12; 1 + 2 = 3; 3/12 + 4/12 = 7/12; 3 7/12
    #   youdo: Find 3 1/2 + 1 1/3. 1/2 = 3/6; 1/3 = 2/6; 3 + 1 = 4; 3/6 + 2/6 = 5/6; 4 5/6
    #   exit: Find 2 2/3 + 1 1/6. 2/3 = 4/6; 2 + 1 = 3; 4/6 + 1/6 = 5/6; 3 5/6
    #   exit: Find 7 5/8 + 1 2/3. 5/8 = 15/24; 2/3 = 16/24; 7 + 1 = 8; 15/24 + 16/24 = 31/24; 31/24 = 1 7/24; 9 7/24
    "Add mixed numbers": [
        Q("5.NF.A.1", "Add.", work=big(mixed(2, 1, 3), " + ", mixed(1, 1, 2), " = ", FB(5, 6, whole=3)), wrong=[("3 2/5", "added the tops and the bottoms")]),
        Q("5.NF.A.1", "Add.", work=big(mixed(1, 1, 4), " + ", mixed(2, 2, 5), " = ", FB(13, 20, whole=3)), wrong=[("3 3/9", "added the tops and the bottoms")]),
    ],
    # G5_Subtract_mixed_numbers (W15) codes: 5.NF.A.1
    #   youdo: Find 3 3/4 − 1 1/2. 1/2 = 2/4; 3 − 1 = 2; 3/4 − 2/4 = 1/4; 2 1/4
    #   youdo: Find 4 5/6 − 1 1/3. 1/3 = 2/6; 4 − 1 = 3; 5/6 − 2/6 = 3/6; 3 3/6
    #   exit: Filip has 4 2/5 kg of potatoes and 2 3/4 kg of carrots. Find how much heavier the potatoes are. 2/5 = 8/20; 3/
    #   exit: Find 5 2/3 − 1 8/9. 2/3 = 6/9; 5 6/9 = 4 15/9; 4 − 1 = 3; 15/9 − 8/9 = 7/9; 3 7/9
    "Subtract mixed numbers": [
        Q("5.NF.A.1", "Subtract.", work=big(mixed(4, 2, 3), " − ", mixed(1, 1, 6), " = ", FB(3, 6, whole=3)), accept=['3 1/2'], wrong=[("3 1/3", "subtracted the tops and the bottoms")]),
        Q("5.NF.A.1", "Subtract.", work=big(mixed(5, 3, 4), " − ", mixed(2, 1, 3), " = ", FB(5, 12, whole=3)), wrong=[("3 2/1", "subtracted the tops and the bottoms")]),
    ],
    # G5_Multi_step_problems (W16) codes: 5.NF.A.2
    #   youdo: Find the answer. 8/12 + 2/12 + 1/12 = 11/12
    #   youdo: Find the answer. 2 1/4
    #   exit: Find the answer. 9/12 + 16/12 − 6/12 = 19/12 = 1 7/12
    #   exit: How much more water than milk does Noor drink? cup 3/4 − 1/5 = 15/20 − 4/20 = 11/20 cup
    "Multi-step problems": [
        Q("5.NF.A.2", "Work it out.", work=big(frac(5, 10), " + ", frac(2, 10), " − ", frac(4, 10), " = ", FB(3, 10)), wrong=[("11/10", "added every part")]),
        Q("5.NF.A.2", "Work it out.", work=big(frac(7, 12), " − ", frac(3, 12), " + ", frac(5, 12), " = ", FB(9, 12)), accept=['3/4'], wrong=[("15/12", "added every part")]),
    ],
}
