"""K.MD.1 Length and Height: unit test bank. 2 lessons a track: 2 items each."""
from tests.items import Q, B, BS, ch, frame, big, counters, nline, numbers_row, labeled
from tests.k2pics import *

UNIT = "K.MD.1"
R, U = RED, BLUE

BANK = {
    "Sort into categories, count each group and find the total": [
        Q("K.MD.B.3", "Count each group. Find the total.", svg=shapes_row(["circle", "triangle", "circle", "circle", "triangle"], s=52),
          work=frame("circles ", B(3), " triangles ", B(2)) + frame("total ", B(5)), wrong=[("5 circles", "counted all the shapes as circles")]),
        Q("K.MD.B.3", "Count each color. Find the total.", svg=mixed_cubes([R, U, R, R, U, R, U]),
          work=frame("red ", B(4), " blue ", B(3)) + frame("total ", B(7)), wide=True, wrong=[("1", "found the difference, not the total")]),
    ],
    "Compare lengths and heights": [
        Q("K.MD.A.2", "Which ribbon is longer? Circle.", svg=bars([5, 8]), work=ch("A", "B", right=1),
          wrong=[("A", "chose the shorter ribbon")]),
        Q("K.MD.A.2", "Circle the taller tower.", svg=towers([6, 3]), work=ch("A", "B", right=0),
          wrong=[("B", "chose the shorter tower")]),
    ],
}
