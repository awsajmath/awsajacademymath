"""G2.G.2 Shape: unit test bank. Intervention and priority have 5 lessons (2 items each); normal 7 (1 each)."""
from tests.items import Q, B, ch, frame, labeled
from tests.k2pics import shape, solid, ruler

UNIT = "G2.G.2"
L = lambda *ks: labeled(*zip("ABC", [shape(k, 64) for k in ks]), gap=34, fs=28)

BANK = {
    "Measure and draw accurately": [
        Q("2.MD.A.1", "Find the length of the line.", svg=ruler(6), work=frame(B(6), " cm"), wide=True, wrong=[("7", "started at 1")]),
    ],
    "Recognise and describe 2D shapes": [
        Q("2.G.A.1", "Count the sides. Circle the name.", svg=shape("pentagon", 90), work=frame(B(5), " sides") + ch("pentagon", "hexagon", "octagon", right=0),
          wrong=[("hexagon", "counted a side twice")]),
        Q("2.G.A.1", "Circle the name.", svg=shape("octagon", 90), work=ch("hexagon", "octagon", right=1), wrong=[("hexagon", "did not count the sides")]),
    ],
    "Recognise and describe 3D shapes": [
        Q("2.G.A.1", "Count the faces, edges and vertices.", svg=solid("pyramid", 90), work=frame(B(5), " faces, ", B(8), " edges, ", B(5), " vertices"), wide=True,
          wrong=[("4 faces", "missed the base")]),
        Q("2.G.A.1", "How many faces does a cuboid have?", svg=solid("cuboid", 64), work=frame(B(6), " faces"), wrong=[("3", "counted only the faces you can see")]),
    ],
    "Turns and angles": [
        Q("2.G.A.1", "Circle where Ali faces now.", work=frame("Ali faces N. He makes a half turn.") + ch("N", "E", "S", "W", right=2),
          wrong=[("E", "made a quarter turn")]),
        Q("2.G.A.1", "Circle where Sara faces now.", work=frame("Sara faces E. She makes a quarter turn clockwise.") + ch("N", "E", "S", "W", right=2),
          wrong=[("N", "turned counterclockwise")]),
    ],
    "Make 3D shapes": [
        Q("2.G.A.1", "Find how many straws and clay balls make a cube.", svg=solid("cube", 64), work=frame(B(12), " straws, ", B(8), " clay balls"),
          wrong=[("6 straws", "counted faces, not edges")]),
    ],
    "Right angles": [
        Q("2.G.A.1", "Fill in.", work=frame("A half turn is ", B(2), " right angles.") , wrong=[("1", "thinks a half turn is one right angle")]),
        Q("2.G.A.1", "Circle the shapes with 4 right angles.", svg=L("square", "triangle", "rectangle"), work=ch("A", "B", "C", right=[0, 2]),
          wrong=[("A only", "thinks only squares have right angles")]),
    ],
    "Draw polygons": [
        Q("2.G.A.1", "Circle the shape with 5 sides and 5 vertices.", svg=L("hexagon", "pentagon", "square"), work=ch("A", "B", "C", right=1),
          wrong=[("A", "counted 6 as 5")]),
        Q("2.G.A.1", "Circle the rectangle that is not a square.", svg=L("square", "rectangle", "triangle"), work=ch("A", "B", "C", right=1),
          wrong=[("A", "thinks a square is not a rectangle, or chose it anyway")]),
    ],
}
