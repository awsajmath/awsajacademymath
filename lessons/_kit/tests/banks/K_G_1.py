"""K.G.1 Shape: unit test bank. Intervention 4 and priority 6 lessons (2 items each); normal 7 (1 each)."""
from tests.items import Q, B, BS, ch, frame, big, counters, nline, numbers_row, labeled
from tests.k2pics import *

UNIT = "K.G.1"

BANK = {
    "Recognise and name 3D shapes": [
        Q("K.G.A.2", "Circle the cylinder.", svg=labeled(("A", solid("cone", 80)), ("B", solid("cube", 70)), ("C", solid("cylinder", 80))),
          work=ch("A", "B", "C", right=2), wrong=[("A", "mixed up cone and cylinder")]),
        Q("K.G.A.2", "Circle the name.", svg=solid("cone", 70), work=ch("cylinder", "cone", "sphere", right=1),
          wrong=[("cylinder", "looked only at the round base")]),
    ],
    "Sort 3D shapes": [
        Q("K.G.B.4", "Circle the odd one out.", svg=labeled(("A", solid("sphere", 54)), ("B", solid("sphere", 54)), ("C", solid("cube", 50)), ("D", solid("sphere", 54))),
          work=ch("A", "B", "C", "D", right=2), wrong=[("A", "did not compare the shapes")]),
        Q("K.G.B.4", "Circle all the shapes that roll.", svg=labeled(("A", solid("cube", 50)), ("B", solid("sphere", 54)), ("C", solid("cylinder", 56)), ("D", solid("pyramid", 54))),
          work=ch("A", "B", "C", "D", right=[1, 2]), wrong=[("B only", "forgot a cylinder rolls on its side")]),
    ],
    "Recognize and name 2D shapes": [
        Q("K.G.A.2", "Count the sides. Circle the name.", svg=shape("hexagon", 80), work=frame(B(6), " sides") + ch("pentagon", "hexagon", "square", right=1),
          wrong=[("5", "missed a side")]),
        Q("K.G.A.2", "Circle the triangles.", svg=labeled(("A", shape("triangle", 54)), ("B", shape("circle", 50)), ("C", shape("triangle", 70)), ("D", shape("square", 50))),
          work=ch("A", "B", "C", "D", right=[0, 2]), wrong=[("A only", "thinks a triangle must be small")]),
    ],
    "Sort 2D shapes": [
        Q("K.G.B.4", "Circle the label for this group.", svg=shapes_row(["rectangle", "rectangle", "rectangle"], s=70), work=ch("squares", "rectangles", right=1),
          wrong=[("squares", "did not look at the long and short sides")]),
        Q("K.G.B.4", "Circle the letters of the squares.", svg=labeled(("A", shape("square", 50)), ("B", shape("circle", 50)), ("C", shape("square", 66)), ("D", shape("triangle", 50))),
          work=ch("A", "B", "C", "D", right=[0, 2]), wrong=[("A only", "thinks a big square is not a square")]),
    ],
    "Patterns with 2D and 3D shapes": [
        Q("K.G.A.2", "What comes next? Circle.", svg=shapes_row(["circle", "square", "circle", "square", "circle"], s=60), work=ch("circle", "square", right=1),
          wrong=[("circle", "copied the last shape")]),
        Q("K.G.A.2", "What comes next? Circle.", svg=shapes_row(["triangle", "triangle", "circle", "triangle", "triangle"], s=60), work=ch("triangle", "circle", right=1),
          wrong=[("triangle", "did not see the pattern repeat")]),
    ],
    "Build and draw shapes": [
        Q("K.G.B.5", "How many sticks make a triangle?", svg=shape("triangle", 80), work=frame(B(3), " sticks"),
          wrong=[("4", "thinks of a square")]),
        Q("K.G.B.5", "Circle the shape 4 equal sticks make.", work=ch("triangle", "square", "circle", right=1),
          wrong=[("circle", "thinks sticks can make a curve")]),
    ],
    "Compose shapes from smaller shapes": [
        Q("K.G.B.6", "How many squares make this rectangle?", svg=place([], cols=3, rows=2, cell=56), work=frame(B(6)),
          wrong=[("3", "counted one row")]),
        Q("K.G.B.6", "Circle the shape 2 squares make.", svg=place([], cols=2, rows=1, cell=60), work=ch("rectangle", "circle", "triangle", right=0),
          wrong=[("triangle", "did not look at the corners")]),
    ],
}
