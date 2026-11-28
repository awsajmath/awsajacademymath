"""G3.MD.5 Statistics: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G3.MD.5"
CH1 = bar_chart(["Red", "Blue", "Green", "Pink"], [6, 10, 2, 8])
CH2 = bar_chart(["Red", "Blue", "Green", "Pink"], [8, 4, 12, 6])
P1 = table_svg([["Walk", "● ● ●"], ["Bus", "● ● ● ● ●"], ["Car", "● ●"]], cw=170)
P2 = table_svg([["Walk", "● ● ● ●"], ["Bus", "● ●"], ["Car", "● ● ● ● ● ●"]], cw=190)

BANK = {
    # G3_Interpret_charts (W27) codes: 3.MD.B.3
    #   youdo: How many children chose apples? children 8
    #   youdo: How many children walk to school? children 15
    #   exit: 1 circle = 2 children. How many children? children 8
    #   exit: Tiny says: “1 circle stands for 4 children.” Circle True or False. True False False. 1 circle = 2 children.
    "Interpret charts": [
        Q("3.MD.B.3", "How many children chose blue?", svg=CH1, work=frame(B(10), " children"), wide=True, wrong=[("9", "read the line below")]),
        Q("3.MD.B.3", "How many children chose green?", svg=CH2, work=frame(B(12), " children"), wide=True, wrong=[("11", "read the line below")]),
        Q("3.MD.B.3", "Find how many take the bus. Each ● is 2 children.", svg=P1, work=frame(B(10), " children"), wide=True, wrong=[("5", "counted the circles")]),
        Q("3.MD.B.3", "Find how many go by car. Each ● is 2 children.", svg=P2, work=frame(B(12), " children"), wide=True, wrong=[("6", "counted the circles")]),
        Q("3.MD.B.3", "Which color did the most children choose?", svg=CH1, work=frame(BW("blue")), wide=True, wrong=[("pink", "read the last bar")]),
        Q("3.MD.B.3", "Which color did the fewest children choose?", svg=CH2, work=frame(BW("blue")), wide=True, wrong=[("green", "chose the tallest bar")]),
    ],
    # G3_Comparison_sum_and_difference (W27) codes: 3.MD.B.3
    #   youdo: How many children chose banana? children 20
    #   youdo: How many more children chose banana than apple? more children 8
    #   exit: How many more hours of sun on Wednesday than on Friday? more hours 2
    #   exit: How many hours of sun on Monday and Tuesday in all? hours 11
    "Comparison, sum and difference": [
        Q("3.MD.B.3", "How many more chose blue than red?", svg=CH1, work=frame(B(4), " more children"), wide=True, wrong=[("16", "added")]),
        Q("3.MD.B.3", "How many more chose green than pink?", svg=CH2, work=frame(B(6), " more children"), wide=True, wrong=[("18", "added")]),
        Q("3.MD.B.3", "How many chose red and green in all?", svg=CH1, work=frame(B(8), " children"), wide=True, wrong=[("4", "subtracted")]),
        Q("3.MD.B.3", "How many chose red and blue in all?", svg=CH2, work=frame(B(12), " children"), wide=True, wrong=[("4", "subtracted")]),
        Q("3.MD.B.3", "How many children are there in all?", svg=CH1, work=frame(B(26), " children"), wide=True, wrong=[("4", "counted the bars")]),
        Q("3.MD.B.3", "How many children are there in all?", svg=CH2, work=frame(B(30), " children"), wide=True, wrong=[("4", "counted the bars")]),
    ],
}
