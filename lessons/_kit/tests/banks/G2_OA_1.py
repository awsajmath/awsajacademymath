"""G2.OA.1 Multiplication and Division A (with the word problems that open it): unit test bank. Every track has the
same 11 lessons: 1 item per lesson. Numbers kept off the G2 exam sets ({3, 5, 15}, {3, 4}, {6, 18}, {7, 14} ...)."""
from tests.items import Q, B, ch, frame, big, counters
from tests.k2pics import groups
import svg as SV

UNIT = "G2.OA.1"
DA = lambda r, c: SV.dot_array(r, c, r=11, gap=30)

BANK = {
    "Solve one-step word problems using bar models": [
        Q("2.OA.A.1", "Find how many pens are left.", svg=SV.bar_model([(37, "?"), 35], 72, unit=3, fs=24),
          work=frame("There are 72 pens. 35 are sold.") + frame("72 − 35 = ", B(37), " pens"), wrong=[("43", "took the smaller digit from the bigger")]),
    ],
    "Solve two-step word problems identifying both operations": [
        Q("2.OA.A.1", "Find how many apples there are now.", work=frame("There are 54 apples. 26 are eaten.") + frame("Then 18 more come.") + frame(B(46), " apples"),
          wrong=[("10", "subtracted both numbers"), ("98", "added all three")]),
    ],
    "Multiplication - equal groups": [
        Q("2.OA.C.4", "Fill in.", svg=groups(2, 6), work=frame(B(2), " groups of ", B(6), " = ", B(12)), wrong=[("8", "added 2 and 6")]),
    ],
    "Use arrays": [
        Q("2.OA.C.4", "Write two multiplications for the array.", svg=DA(2, 9), work=big("2 × 9 = ", B(18)) + big("9 × 2 = ", B(18)), calc=False,
          wrong=[("11", "added 2 and 9")]),
    ],
    "Multiples of 2": [
        Q("2.OA.C.3", "Write the multiples of 2 just after and just before 46.", work=frame("after: ", B(48)) + frame("before: ", B(44)),
          wrong=[("47 and 45", "counted in ones")]),
    ],
    "Multiples of 5 and 10": [
        Q("2.NBT.A.2", "Count in 5s. Write the missing numbers.", work=big("35, 40, ", B(45), ", ", B(50)), wrong=[("41, 42", "counted in ones")]),
    ],
    "Multiply by 3": [
        Q("2.OA.C.4", "Fill in.", svg=groups(8, 3, r=9, gap=22), work=frame(B(8), " × 3 = ", B(24)), wrong=[("11", "added 8 and 3")]),
    ],
    "The 3 times table": [
        Q("2.OA.C.4", "Write the multiplication for the array.", svg=DA(3, 9), work=big("3 × 9 = ", B(27)), calc=False, wrong=[("12", "added")]),
    ],
    "Multiply by 4": [
        Q("2.OA.C.4", "Write two multiplications for the array.", svg=DA(4, 6), work=big("4 × 6 = ", B(24)) + big("6 × 4 = ", B(24)), calc=False,
          wrong=[("10", "added")]),
    ],
    "The 4 times-table": [
        Q("2.OA.C.4", "Write the multiplication for the array.", svg=DA(4, 8), work=big("4 × 8 = ", B(32)), calc=False, wrong=[("28", "counted one row short")]),
    ],
    "Odd and even numbers": [
        Q("2.OA.C.3", "Circle the pairs. Is 13 odd or even?", svg=counters(13, per_row=6, r=13, gap=34), work=frame(B(6), " pairs, ", B(1), " left over") + ch("odd", "even", right=0),
          wrong=[("even", "did not see the one left over")]),
    ],
}
