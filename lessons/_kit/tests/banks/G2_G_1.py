"""G2.G.1 Fractions A: unit test bank. 2 lessons a track: 2 items each (fractions in words, 2.G.A.2-3)."""
from tests.items import Q, B, frame
from tests.k2pics import place, parts

UNIT = "G2.G.1"

BANK = {
    "Partition a rectangle into rows and columns of squares": [
        Q("2.G.A.2", "Count the squares.", svg=place([], cols=4, rows=3, cell=50), work=frame(B(12), " squares"), wrong=[("7", "added rows and columns")]),
        Q("2.G.A.2", "Fill in.", svg=place([], cols=5, rows=2, cell=50), work=frame(B(2), " rows, ", B(5), " columns") + frame(B(10), " squares"), wide=True,
          wrong=[("5 rows, 2 columns", "mixed up rows and columns")]),
    ],
    "Understand the whole": [
        Q("2.G.A.3", "Fill in.", svg=parts("grid", 4, 4, s=110), work=frame(B(4), " fourths = 1 whole"), wrong=[("1", "counted one part")]),
        Q("2.G.A.3", "Fill in.", svg=parts("rect", 2, 2, s=110), work=frame(B(2), " halves = 1 whole"), wrong=[("1", "counted one part")]),
    ],
}
