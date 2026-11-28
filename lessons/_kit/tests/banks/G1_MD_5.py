"""G1.MD.5 Statistics: unit test bank. 3-5 lessons a track: 2 items each."""
from tests.items import Q, B, ch, frame, labeled
from tests.k2pics import *

UNIT = "G1.MD.5"
FRUIT = table([("apple", "9"), ("pear", "4"), ("plum", "6")], head=("Fruit", "Children"), cw=(150, 140))
BLOCK = bar_chart([("red", 5), ("blue", 7), ("green", 2)], top=8, step=2)
PICT = pictogram([("bus", 5), ("car", 8), ("walk", 3)])

BANK = {
    "Make tally charts": [
        Q("1.MD.C.4", "Count the tally marks.", svg=tally(12, h=60), work=frame(B(12)), wrong=[("10", "counted each gate as 4")]),
        Q("1.MD.C.4", "Circle the tally for 9.", svg=labeled(("A", tally(8, h=56)), ("B", tally(9, h=56))), work=ch("A", "B", right=1),
          wrong=[("A", "counted each gate as 4")]),
    ],
    "Tables": [
        Q("1.MD.C.4", "How many more chose apple than pear?", svg=FRUIT, work=frame(B(5), " more"), wrong=[("13", "added")]),
        Q("1.MD.C.4", "Which fruit is the most popular? Circle.", svg=FRUIT, work=ch("apple", "pear", "plum", right=0),
          wrong=[("plum", "chose the last row")]),
    ],
    "Block diagrams": [
        Q("1.MD.C.4", "How many chose blue?", svg=BLOCK, work=frame(B(7)), wrong=[("6", "read the line below")]),
        Q("1.MD.C.4", "How many more chose blue than red?", svg=BLOCK, work=frame(B(2), " more"), wrong=[("12", "added")]),
    ],
    "Draw pictograms (1-1)": [
        Q("1.MD.C.4", "Fill in. 1 circle stands for 1 vote.", work=frame("7 votes: draw ", B(7), " circles"), wrong=[("1", "drew one circle for the row")]),
        Q("1.MD.C.4", "Circle Yes or No. Red has 6 votes. Is this row right?", svg=pictogram([("red", 4)]), work=ch("Yes", "No", right=1),
          wrong=[("Yes", "did not count the circles")]),
    ],
    "Interpret pictograms (1-1)": [
        Q("1.MD.C.4", "Circle how most children came to school.", svg=PICT, work=ch("bus", "car", "walk", right=1),
          wrong=[("bus", "chose the first row")]),
        Q("1.MD.C.4", "How many more came by car than by bus?", svg=PICT, work=frame(B(3), " more"), wrong=[("13", "added")]),
    ],
}
