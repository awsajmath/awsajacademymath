"""G5.MD.3 Statistics: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G5.MD.3"

BANK = {
    # G5_Dual_bar_charts (W25) codes: 3.MD.B.3
    #   youdo: How many Grade 4 students chose football? students 14
    #   youdo: How many Grade 5 students chose basketball? students 12
    #   exit: How many children had school lunch on Thursday? children 15
    #   exit: Find the difference between adults and children in April. visitors 300 (900 − 600)
    "Dual bar charts": [
        Q("3.MD.B.3", "How many Grade 5 students chose basketball?", svg=dual_bar(["Football", "Basketball", "Tennis"], [12, 8, 6], [10, 14, 4]), work=frame(B(14), " students"), wide=True, wrong=[("8", "read Grade 4")]),
        Q("3.MD.B.3", "How many Grade 4 students chose tennis?", svg=dual_bar(["Football", "Basketball", "Tennis"], [10, 6, 8], [14, 4, 12]), work=frame(B(8), " students"), wide=True, wrong=[("12", "read Grade 5")]),
        Q("3.MD.B.3", "How many more Grade 4 than Grade 5 chose football?", svg=dual_bar(["Football", "Basketball", "Tennis"], [12, 8, 6], [10, 14, 4]), work=frame(B(2), " more"), wide=True, wrong=[("22", "added")]),
        Q("3.MD.B.3", "How many more Grade 5 than Grade 4 chose football?", svg=dual_bar(["Football", "Basketball", "Tennis"], [10, 6, 8], [14, 4, 12]), work=frame(B(4), " more"), wide=True, wrong=[("24", "added")]),
    ],
    # G5_The_mean (W25) codes: 5.MD.B.2
    #   youdo: Find the mean of 6, 2 and 4. Mean = 4
    #   youdo: Find the mean of 10, 20 and 30. True 60 ÷ 3 = 20
    #   exit: Find the mean of 4, 8, 9 and 3. True 24 ÷ 4 = 6
    #   exit: The mean of 4 numbers is 11. What is their total? Total = 44
    "The mean": [
        Q("5.MD.B.2", "Find the mean of 3, 5 and 7.", work=frame("Mean = ", B(5)), wrong=[("15", "found the total only")]),
        Q("5.MD.B.2", "Find the mean of 4, 8 and 9.", work=frame("Mean = ", B(7)), wrong=[("21", "found the total only")]),
        Q("5.MD.B.2", "Find the mean of 10, 12, 14 and 16.", work=frame("Mean = ", B(13)), wrong=[("52", "found the total only")]),
        Q("5.MD.B.2", "Find the mean of 5, 9, 11 and 15.", work=frame("Mean = ", B(10)), wrong=[("40", "found the total only")]),
    ],
    # G5_Line_graphs (W28) codes: 5.G.A.2
    #   youdo: Find how far the bike has gone after 1 hour. km 4
    #   youdo: Find the height of the plant after 5 weeks. cm 14
    #   exit: Find how far the bike has gone after 5 hours. km 16
    #   exit: Find how much colder London is than Doha in March. − = °C 22 − 8 = 14
    "Line graphs": [
        Q("5.G.A.2", "Find the height of the plant after 3 weeks.", svg=line_graph([2, 4, 6, 9, 11, 12]), work=frame(B(9), " cm"), wide=True, accept=["9 cm"], wrong=[("6", "read week 2")]),
        Q("5.G.A.2", "Find the height of the plant after 4 weeks.", svg=line_graph([1, 3, 6, 8, 10, 13]), work=frame(B(10), " cm"), wide=True, accept=["10 cm"], wrong=[("8", "read week 3")]),
        Q("5.G.A.2", "Find how much it grew from week 1 to week 4.", svg=line_graph([2, 4, 6, 9, 11, 12]), work=frame(B(7), " cm"), wide=True, accept=["7 cm"], wrong=[("11", "read week 4 only")]),
        Q("5.G.A.2", "Find how much it grew from week 2 to week 5.", svg=line_graph([1, 3, 6, 8, 10, 13]), work=frame(B(7), " cm"), wide=True, accept=["7 cm"], wrong=[("13", "read week 5 only")]),
    ],
}
