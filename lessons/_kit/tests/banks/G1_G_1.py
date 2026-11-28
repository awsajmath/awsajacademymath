"""G1.G.1 Shape: unit test bank. Intervention has 5 lessons (2 items each); priority 7 and normal 10 (1 each)."""
from tests.items import Q, B, ch, frame, labeled
from tests.k2pics import *

UNIT = "G1.G.1"
S = lambda k, s=72: solid(k, s) if k in ("cube", "cuboid", "sphere", "cylinder", "cone", "pyramid") else shape(k, s)
L = lambda *ks: labeled(*zip("ABCD", [S(k) for k in ks]), gap=34, fs=28)

BANK = {
    "Count sides on 2D shapes": [
        Q("1.G.A.1", "Count the sides. Circle the name.", svg=shape("pentagon", 90), work=frame(B(5), " sides") + ch("pentagon", "hexagon", "square", right=0),
          wrong=[("hexagon", "counted a side twice")]),
        Q("1.G.A.1", "Count the sides. Circle the name.", svg=shape("rectangle", 70), work=frame(B(4), " sides") + ch("square", "rectangle", right=1),
          wrong=[("square", "did not look at the side lengths")]),
    ],
    "Count vertices on 2D shapes": [
        Q("1.G.A.1", "How many vertices?", svg=shape("hexagon", 90), work=frame(B(6), " vertices"), wrong=[("5", "missed a vertex")]),
        Q("1.G.A.1", "Fill in.", svg=shape("triangle", 70), work=frame("A triangle has ", B(3), " vertices."), wrong=[("1", "counted only the top")]),
    ],
    "Draw 2D shapes": [
        Q("1.G.A.1", "Circle the shape with 5 straight sides.", svg=L("hexagon", "pentagon", "circle"), work=ch("A", "B", "C", right=1),
          wrong=[("A", "counted 6 sides as 5")]),
    ],
    "Sort 2D shapes": [
        Q("1.G.A.1", "Circle the shapes with 4 sides.", svg=L("square", "triangle", "rectangle", "pentagon"), work=ch("A", "B", "C", "D", right=[0, 2]),
          wrong=[("A only", "thinks only squares have 4 sides")]),
        Q("1.G.A.1", "Circle the hexagons.", svg=labeled(("A", shape("hexagon", 50)), ("B", shape("triangle", 50)), ("C", shape("hexagon", 70)), ("D", shape("pentagon", 56)), gap=34, fs=28),
          work=ch("A", "B", "C", "D", right=[0, 2]), wrong=[("D", "counted 5 sides as 6")]),
    ],
    "Count faces on 3D shapes": [
        Q("1.G.A.1", "How many faces does a cube have?", svg=solid("cube", 70), work=frame(B(6), " faces"), wrong=[("3", "counted only the faces you can see")]),
    ],
    "Count edges on 3D shapes": [
        Q("1.G.A.1", "How many edges does a cube have?", svg=solid("cube", 70), work=frame(B(12), " edges"), wrong=[("9", "counted only the edges you can see")]),
    ],
    "Count vertices on 3D shapes": [
        Q("1.G.A.1", "How many vertices does a cube have?", svg=solid("cube", 70), work=frame(B(8), " vertices"), wrong=[("7", "counted only the vertices you can see")]),
    ],
    "Sort 3D shapes": [
        Q("1.G.A.1", "Circle the odd one out.", svg=L("cylinder", "cube", "cuboid"), work=ch("A", "B", "C", right=0),
          wrong=[("B", "did not look for a curved surface")]),
    ],
    "Make patterns with 2D and 3D shapes": [
        Q("K.G.A.2", "What comes next? Circle.", svg=shapes_row(["square", "circle", "circle", "square", "circle", "circle"], s=40), work=ch("square", "circle", right=0),
          wide=True, wrong=[("circle", "copied the last shape")]),
        Q("K.G.A.2", "Look at the pattern. What is the 8th shape?", svg=shapes_row(["triangle", "square", "triangle", "square"], s=46), work=ch("triangle", "square", right=1),
          wrong=[("triangle", "counted 7, not 8")]),
    ],
    "Recognise 2D and 3D shapes": [
        Q("1.G.A.1", "Circle the 3D shapes.", svg=L("square", "cube", "circle", "cylinder"), work=ch("A", "B", "C", "D", right=[1, 3]),
          wrong=[("A and C", "mixed up 2D and 3D")]),
        Q("1.G.A.1", "Is a sphere 2D or 3D? Circle.", svg=solid("sphere", 70), work=ch("2D", "3D", right=1), wrong=[("2D", "thinks a round shape is flat")]),
    ],
}
