"""G5.OA.3 Projects & Taskmaster: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G5.OA.3"

BANK = {
    # G5_Consolidation_of_arithmetic (W38) codes: 5.OA.A.1
    #   youdo: Find the value. 3 × (5 + 2) = 21
    #   youdo: Find the value. 4,503 − 2,178 = 2,325
    #   exit: Find the value. (6 + 9) ÷ 3 = 5
    #   exit: Find the value. 47 × 23 = 1,081
    "Consolidation of arithmetic": [
        Q("5.OA.A.1", "Find the value.", work=big("4 × (6 + 3) = ", B(36)), wrong=[("27", "multiplied first")]),
        Q("5.OA.A.1", "Find the value.", work=big("(12 − 5) × 3 = ", B(21)), wrong=[("−3", "multiplied first")]),
        Q("5.OA.A.1", "Find the value.", work=big("20 − 3 × 4 = ", B(8)), wrong=[("68", "subtracted first")]),
        Q("5.OA.A.1", "Find the value.", work=big("18 + 12 ÷ 4 = ", B(21)), wrong=[("7.5", "added first")]),
    ],
    # G5_Problem_solving_across_strands (W38) codes: 5.MD.A.1, 5.NBT.B.7, 5.NF.B.6, 5.OA.A.1
    #   youdo: Ali has QR 20. He buys a pen for QR 4.75. How much is left? QR QR 15.25
    #   youdo: A rope is 3 m long. It is cut into 6 equal pieces. How long is each piece in cm? cm 50 cm (3 m = 300 cm; 300 ÷
    #   exit: 3 tickets cost QR 7.50 each. Find the total cost. QR QR 22.50
    #   exit: A ribbon is 2 m long. 35 cm is cut off. How much is left in cm? cm 165 cm (200 − 35)
    "Problem solving across strands": [
        Q("5.NBT.B.7", "Find the change.", work=frame("Sara has QR 20. She buys a book for QR 7.50.") + frame("QR ", B("12.50")), kind="money", accept=["QR 12.50", "12.50 QR", "12.5 QR"], wrong=[("13.50", "did not exchange")]),
        Q("5.NBT.B.7", "Find the change.", work=frame("Omar has QR 50. He buys shoes for QR 36.25.") + frame("QR ", B("13.75")), kind="money", accept=["QR 13.75", "13.75 QR"], wrong=[("14.75", "did not exchange")]),
        Q("5.MD.A.1", "Find the length of each piece in cm.", work=frame("A 4 m rope is cut into 5 equal pieces.") + frame(B(80), " cm"), accept=["80 cm"], wrong=[("0.8", "did not convert to cm")]),
        Q("5.MD.A.1", "Find the length of each piece in cm.", work=frame("A 2 m ribbon is cut into 8 equal pieces.") + frame(B(25), " cm"), accept=["25 cm"], wrong=[("4", "divided 8 by 2")]),
    ],
    # G5_Endofyear_investigation_projects (W38) codes: 5.NBT.B.7, 5.MD.B.2, 5.MD.C.5, 5.OA.A.1
    #   youdo: A garden bed is 6 m long and 4 m wide. Find the area. m² 24 m²
    #   youdo: Find the perimeter of the garden bed. m 20 m
    #   exit: A box is 3 cm long, 2 cm wide and 5 cm tall. Find the volume. cm³ 30 cm³
    #   exit: 20 students chose a color. 5 chose red. What fraction chose red? 1/4
    "End-of-year investigation projects": [
        Q("5.MD.C.5", "Find the volume.", work=frame("A box is 5 cm long, 4 cm wide and 3 cm high.") + frame(B(60), " cubic cm"), accept=["60 cubic cm", "60 cm³"], wrong=[("12", "added")]),
        Q("5.MD.C.5", "Find the volume.", work=frame("A box is 6 cm long, 3 cm wide and 2 cm high.") + frame(B(36), " cubic cm"), accept=["36 cubic cm", "36 cm³"], wrong=[("11", "added")]),
        Q("5.MD.B.2", "Find the mean.", work=frame("Rain: 4 mm, 7 mm, 10 mm") + frame("Mean = ", B(7), " mm"), accept=["7 mm"], wrong=[("21", "found the total only")]),
        Q("5.MD.B.2", "Find the mean.", work=frame("Temperatures: 21°, 24°, 27°") + frame("Mean = ", B(24), "°"), accept=["24°"], wrong=[("72", "found the total only")]),
    ],
    # G5_Reasoning_tasks (W38) codes: 5.NBT.A.3.B, 5.NF.B.5, 5.G.B.3, 4.OA.B.4, 5.OA.A.1
    #   youdo: An even number ends in 0, 2, 4, 6 or 8. Circle always, sometimes or never. always sometimes never always
    #   youdo: 3/4 is greater than 2/3. Circle True or False. Explain. True False True. 3/4 = 9/12 and 2/3 = 8/12.
    #   exit: The sum of 3 odd numbers is odd. Circle always, sometimes or never. always sometimes never always
    #   exit: 0.6 is greater than 0.58. Circle True or False. True False True (0.60 > 0.58)
    "Reasoning tasks": [
        Q("5.NBT.A.3.b", "Write &lt;, &gt; or =.", work=big("0.45 ", BS("&lt;"), " 0.5"), wrong=[("&gt;", "thought more digits means more")]),
        Q("5.NBT.A.3.b", "Write &lt;, &gt; or =.", work=big("0.7 ", BS("&gt;"), " 0.68"), wrong=[("&lt;", "thought more digits means more")]),
        Q("5.G.B.3", "Circle one: a square is a rectangle.", work=ch("always", "sometimes", "never", right=0), wrong=[("never", "thought a rectangle must have 2 long sides")]),
        Q("5.G.B.3", "Circle one: a rectangle is a square.", work=ch("always", "sometimes", "never", right=1), wrong=[("always", "reversed the hierarchy")]),
    ],
}
