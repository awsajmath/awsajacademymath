"""G5.OA.1 Ratio: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G5.OA.1"

BANK = {
    # G5_Add_or_multiply (W18) codes: 5.NF.B.5, 4.OA.A.2
    #   youdo: Link 5 and 15 by adding. Fill the boxes. + 10 and − 10
    #   youdo: Link 5 and 15 by multiplying. Fill the boxes. × 3 and ÷ 3
    #   exit: Link 3 and 9 in 2 ways. 9 is more than 3. 9 is times the size of 3. 6 and 3
    #   exit: Tiny says the next number in 7, 21 is 28, because 7 + 21 = 28. Write 2 real next numbers. Add 14: Multiply by 
    "Add or multiply?": [
        Q("4.OA.A.2", "Link 4 and 12 by multiplying.", work=big("4 × ", B(3), " = 12"), wrong=[("8", "added")]),
        Q("4.OA.A.2", "Link 6 and 30 by multiplying.", work=big("6 × ", B(5), " = 30"), wrong=[("24", "added")]),
        Q("4.OA.A.2", "Link 4 and 12 by adding.", work=big("4 + ", B(8), " = 12"), wrong=[("3", "multiplied")]),
        Q("4.OA.A.2", "Link 6 and 30 by adding.", work=big("6 + ", B(24), " = 30"), wrong=[("5", "multiplied")]),
        Q("4.OA.A.2", "Find the height of the tower.", work=frame("A tree is 2 m tall. The tower is 5 times as tall.") + frame(B(10), " m"), accept=["10 m"], wrong=[("7", "added 5")]),
        Q("4.OA.A.2", "Find the length of the ruler.", work=frame("A pen is 7 cm long. The ruler is 3 times as long.") + frame(B(21), " cm"), accept=["21 cm"], wrong=[("10", "added 3")]),
    ],
}
