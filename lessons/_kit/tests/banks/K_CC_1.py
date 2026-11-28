"""K.CC.1 Place Value within 10: unit test bank (see UNIT3_SCALE.md). One entry per lesson; items from the
lesson's You Do / exit ticket skill with NEW numbers; ccss = one of the lesson's codes, on or below the grade.
Every track has 11+ lessons, so each test takes 1 item per lesson."""
from tests.items import Q, B, BS, ch, frame, big, ten_frames, counters, stars_set, nline, numbers_row, labeled
from tests.k2pics import mixed_cubes, match_rows, train, RED, BLUE

UNIT = "K.CC.1"
R, U = RED, BLUE

BANK = {
    "Count objects": [
        Q("K.CC.B.5", "Count the stars. How many?", svg=stars_set(6, per_row=3), work=frame(B(6)),
          wrong=[("5", "missed a star"), ("7", "counted a star twice")]),
    ],
    "Count objects from a larger group": [
        Q("K.CC.B.5", "Count only the red cubes. How many?", svg=mixed_cubes([R, U, R, R, U, U, R, U]), work=frame(B(4)), wide=True,
          wrong=[("8", "counted all the cubes"), ("4 blue", "counted the blue cubes")]),
    ],
    "Represent objects": [
        Q("K.CC.B.4", "How many counters? Write the number.", svg=ten_frames(0, 6), work=frame(B(6)),
          wrong=[("10", "counted the boxes, not the counters")]),
    ],
    "Recognise numbers as words": [
        Q("K.CC.A.3", "Write the number for the word.", work=big("six = ", B(6)), wrong=[("9", "mixed up six and nine")]),
    ],
    "Count on from any number": [
        Q("K.CC.A.2", "Write the missing numbers.", work=big("5, 6, ", B(7), ", ", B(8)), wrong=[("1, 2", "started again from 1")]),
    ],
    "1 more": [
        Q("K.CC.B.4", "Fill in.", svg=counters(5), work=frame("1 more than 5 is ", B(6), "."), wrong=[("4", "found 1 less")]),
    ],
    "Count backwards within 10": [
        Q("K.CC.A.1", "Count back. Write the missing numbers.", work=big("9, 8, ", B(7), ", ", B(6)), wrong=[("10, 11", "counted on, not back")]),
    ],
    "1 less": [
        Q("K.CC.B.4", "Fill in.", svg=counters(7), work=frame("1 less than 7 is ", B(6), "."), wrong=[("8", "found 1 more")]),
    ],
    "Compare groups by matching": [
        Q("K.CC.C.6", "Match them. Does each circle have a square?", svg=match_rows(5, 4), work=ch("Yes", "No", right=1),
          wrong=[("Yes", "did not match one to one")]),
    ],
    "Fewer, more, same": [
        Q("K.CC.C.6", "Circle the group with more.", svg=labeled(("A", counters(4)), ("B", counters(7))), work=ch("A", "B", right=1),
          wrong=[("A", "chose the group that looks bigger, not the one with more")]),
    ],
    "Less than, greater than, equal to": [
        Q("K.CC.C.7", "Write &lt;, &gt; or =.", work=big("6 ", BS("&gt;"), " 2"), wrong=[("&lt;", "mixed up the signs")]),
    ],
    "Compare numbers": [
        Q("K.CC.C.7", "Circle the words that fit.", work=frame("3 is") + ch("greater than", "less than", right=1) + frame("8."),
          wrong=[("greater than", "mixed up greater and less")]),
    ],
    "Order objects and numbers": [
        Q("K.CC.C.7", "Order from smallest to greatest.", svg=numbers_row([6, 1, 9]), work=big(B(1), ", ", B(6), ", ", B(9)),
          wrong=[("9, 6, 1", "ordered greatest first")]),
    ],
    "The number line": [
        Q("K.CC.A.2", "What number is the arrow on?", svg=nline(0, 10, 1, labels=[0, 5, 10], arrow=7, fs=28), work=frame(B(7)), wide=True,
          wrong=[("6", "counted from 1, not 0")]),
    ],
}
