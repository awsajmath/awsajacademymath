"""K.G.3 Position and Direction: unit test bank. Intervention 3 and priority 4 lessons (2 items each); normal 5 (1 each)."""
from tests.items import Q, B, BS, ch, frame, big, counters, nline, numbers_row, labeled
from tests.k2pics import *

UNIT = "K.G.3"
NL8 = nline(0, 8, 1, labels=list(range(9)), fs=22, W=440)

BANK = {
    "Describe turns": [
        Q("K.G.A.1", "What turn is it? Circle.", svg=arrow_turn(0, 180), work=ch("quarter turn", "half turn", "full turn", right=1),
          wrong=[("quarter turn", "counted one step, not two")]),
    ],
    "Describe position - left and right": [
        Q("K.G.A.1", "Circle the word.", svg=place([("circle", 1, 0), ("square", 2, 0)], cols=4),
          work=frame("The circle is to the") + ch("left", "right", right=0) + frame("of the square."), wrong=[("right", "mixed up left and right")]),
        Q("K.G.A.1", "What shape is to the right of the square?", svg=place([("triangle", 0, 0), ("square", 2, 0), ("circle", 4, 0)], cols=5),
          work=ch("triangle", "circle", right=1), wide=True, wrong=[("triangle", "mixed up left and right")]),
    ],
    "Describe position - forwards and backwards": [
        Q("K.G.A.1", "Use the line. Start on 2, move 3 forwards.", svg=NL8, work=frame("I stop on ", B(5), "."), wide=True,
          wrong=[("4", "counted the start as a move"), ("0", "moved backwards")]),
        Q("K.G.A.1", "Use the line. Start on 6, move 2 backwards.", svg=NL8, work=frame("I stop on ", B(4), "."), wide=True,
          wrong=[("8", "moved forwards")]),
    ],
    "Describe position - above and below": [
        Q("K.G.A.1", "Circle the word. The triangle is ___ the circle.", svg=place([("triangle", 0, 0), ("circle", 0, 1)], cols=1, rows=2, cell=120),
          work=ch("above", "below", right=0), wrong=[("below", "mixed up above and below")]),
        Q("K.G.A.1", "What shape is below the square?", svg=place([("triangle", 0, 0), ("square", 1, 0), ("hexagon", 1, 1), ("circle", 2, 1)], cols=3, rows=2),
          work=ch("triangle", "hexagon", right=1), wrong=[("triangle", "looked beside, not below")]),
    ],
    "Ordinal numbers": [   # the lesson's code is K.CC.B.4 (readiness)
        Q("K.CC.B.4", "Count from the left. Which shape is 3rd?", svg=ordinal_row(["circle", "square", "triangle", "hexagon", "rhombus"]),
          work=ch("square", "triangle", "hexagon", right=1), wide=True, wrong=[("hexagon", "counted from the right")]),
        Q("K.CC.B.4", "Count from the left. Circle the word for the hexagon.", svg=ordinal_row(["circle", "square", "triangle", "hexagon", "rhombus"]),
          work=ch("2nd", "4th", "5th", right=1), wide=True, wrong=[("2nd", "counted from the right")]),
    ],
}
