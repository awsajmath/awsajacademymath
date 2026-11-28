"""G1.G.2 Fractions: unit test bank. Every track has 8-9 lessons: 1 item per lesson. Fractions in words (1.G.A.3)."""
from tests.items import Q, B, ch, frame, labeled, counters
from tests.k2pics import *

UNIT = "G1.G.2"
P = lambda kind, n, k, s=96: parts(kind, n, k, s=s)

BANK = {
    "Introduction to parts and whole": [
        Q("1.G.A.3", "Find the whole.", svg=pw("?", 6, 3), work=frame("The whole is ", B(9), "."), wrong=[("3", "took away")]),
    ],
    "Equal and unequal parts": [
        Q("1.G.A.3", "Circle the shape with equal parts.", svg=labeled(("A", P("unequal", 2, 0)), ("B", P("rect", 2, 0)), gap=34, fs=28),
          work=ch("A", "B", right=1), wrong=[("A", "counted the parts, did not check they are the same size")]),
    ],
    "Recognise a half": [
        Q("1.G.A.3", "Circle the shape with one half shaded.", svg=labeled(("A", P("unequal", 2, 1)), ("B", P("circle", 2, 1, 80)), ("C", P("rect", 4, 1)), gap=30, fs=28),
          work=ch("A", "B", "C", right=1), wrong=[("A", "two parts, but not equal")]),
    ],
    "Find a half": [
        Q("1.G.A.3", "Find half of 18. Share into 2 equal groups.", svg=counters(18, per_row=9, r=13, gap=32), work=frame("Half of 18 is ", B(9), "."),
          wrong=[("16", "took 2 away"), ("36", "doubled")]),
    ],
    "Recognise a quarter": [
        Q("1.G.A.3", "Circle the shape with one quarter shaded.", svg=labeled(("A", P("rect", 2, 1)), ("B", P("grid", 4, 1, 80)), ("C", P("unequal", 4, 1)), gap=30, fs=28),
          work=ch("A", "B", "C", right=1), wrong=[("C", "four parts, but not equal")]),
    ],
    "Find a quarter": [
        Q("1.G.A.3", "Find a quarter of 20. Share into 4 equal groups.", svg=groups(4, 5), work=frame("A quarter of 20 is ", B(5), "."),
          wrong=[("10", "found half")]),
    ],
    "Find the whole": [
        Q("1.G.A.3", "Find the number.", work=frame("Half of a number is 7.") + frame("The number is ", B(14), "."),
          wrong=[("7", "copied the half"), ("3", "halved again")]),
    ],
    "Unit fractions": [
        Q("1.G.A.3", "What part is shaded? Circle.", svg=P("circle", 4, 1, 110), work=ch("one half", "one quarter", right=1),
          wrong=[("one half", "did not count the equal parts")]),
    ],
    "Recognise three quarters": [
        Q("1.G.A.3", "Circle how much is shaded.", svg=P("grid", 4, 3, 110), work=ch("one quarter", "three quarters", "one whole", right=1),
          wrong=[("one quarter", "named the part that is not shaded")]),
    ],
}
