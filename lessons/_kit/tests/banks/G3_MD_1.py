"""G3.MD.1 Area: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G3.MD.1"

BANK = {
    # G3_What_is_area (W19) codes: 3.MD.C.5
    #   youdo: Each square is 1 square unit. Find the area. The area is square units. 9 square units
    #   youdo: Find the area of the rectangle. The area is square units. 12 square units
    #   exit: Each square is 1 square unit. Find the area. The area is square units. 8 square units
    #   exit: Circle the shape with the greater area. A B A (10 squares; B has 9)
    "What is area?": [
        Q("3.MD.C.5", "Find the area. Each square is 1 unit.", svg=grid_rect(5, 2), work=frame(B(10), " square units"), accept=["10 square units", "10 sq units"], wrong=[("14", "counted the outside edges")]),
        Q("3.MD.C.5", "Find the area. Each square is 1 unit.", svg=grid_rect(7, 2), work=frame(B(14), " square units"), accept=["14 square units", "14 sq units"], wrong=[("18", "counted the outside edges")]),
        Q("3.MD.C.5", "Find the area. Each square is 1 unit.", svg=rows_shape(3, 2, 1), work=frame(B(6), " square units"), accept=["6 square units", "6 sq units"], wrong=[("9", "counted a full rectangle")]),
        Q("3.MD.C.5", "Find the area. Each square is 1 unit.", svg=rows_shape(4, 2, 1), work=frame(B(7), " square units"), accept=["7 square units", "7 sq units"], wrong=[("12", "counted a full rectangle")]),
    ],
    # G3_Count_squares (W19) codes: 3.MD.C.6, 2.G.A.2
    #   youdo: Find the area of the rectangle. The area is squares. 12 squares
    #   youdo: Number each square. Find the area. The area is squares. 10 squares
    #   exit: Find the area of the shape. The area is squares. 11 squares
    #   exit: A rectangle has 3 rows of 4 squares. Find the area. The area is squares. 12 squares
    "Count squares": [
        Q("3.MD.C.6", "Count the squares. Find the area.", svg=rows_shape(4, 4, 1), work=frame(B(9), " squares"), accept=["9 squares"], wrong=[("8", "missed a square")]),
        Q("3.MD.C.6", "Count the squares. Find the area.", svg=rows_shape(5, 5, 3), work=frame(B(13), " squares"), accept=["13 squares"], wrong=[("15", "counted a full rectangle")]),
        Q("3.MD.C.6", "Find the area.", work=frame("4 rows of 5 squares. Area = ", B(20), " squares"), accept=["20 squares"], wrong=[("9", "added 4 + 5")]),
        Q("3.MD.C.6", "Find the area.", work=frame("2 rows of 8 squares. Area = ", B(16), " squares"), accept=["16 squares"], wrong=[("10", "added 2 + 8")]),
    ],
    # G3_Make_shapes (W19) codes: 3.MD.C.5, 3.MD.C.6
    #   youdo: Draw a shape with an area of 6 square units. Any 6 whole squares joined side to side.
    #   youdo: Shade more squares. Make the area 9 square units. Shade more squares. 5 more squares (4 + 5 = 9)
    #   exit: Shade more squares. Make the area 8 square units. Shade more squares. 5 more squares (3 + 5 = 8), joined side 
    #   exit: Draw a shape with an area of 5 square units. Any 5 whole squares joined side to side.
    "Make shapes": [
        Q("3.MD.C.5", "How many more squares make an area of 10 square units?", svg=rows_shape(3, 3), work=frame(B(4), " more squares"), wrong=[("10", "gave the whole area")]),
        Q("3.MD.C.5", "How many more squares make an area of 12 square units?", svg=rows_shape(4, 3), work=frame(B(5), " more squares"), wrong=[("12", "gave the whole area")]),
        Q("3.MD.C.5", "Circle the shape with an area of 6 square units.", svg=labeled(("A", rows_shape(3, 2, 1, cell=30)), ("B", rows_shape(2, 2, 1, cell=30)), gap=80), work=ch("A", "B", right=0), wide=True, wrong=[("B", "counted 5 squares as 6")]),
        Q("3.MD.C.5", "Circle the shape with an area of 8 square units.", svg=labeled(("A", rows_shape(4, 2, 1, cell=30)), ("B", rows_shape(3, 3, 2, cell=30)), gap=80), work=ch("A", "B", right=1), wide=True, wrong=[("A", "counted 7 squares as 8")]),
    ],
    # G3_Compare_areas (W19) codes: 3.MD.C.6
    #   youdo: Circle the shape with the greater area. A B B (8 squares; A has 6)
    #   youdo: Circle the shape with the smaller area. A B B (5 squares; A has 7)
    #   exit: Find each area. Then write <, > or =. A = B = A B 9 and 7. A > B.
    #   exit: Circle the shape with the greater area. A B B (9 squares; A has 8)
    "Compare areas": [
        Q("3.MD.C.6", "Circle the shape with the greater area.", svg=labeled(("A", rows_shape(4, 4, cell=30)), ("B", rows_shape(5, 3, 2, cell=30)), gap=80), work=ch("A", "B", right=1), wide=True, wrong=[("A", "looked at the width only")]),
        Q("3.MD.C.6", "Circle the shape with the greater area.", svg=labeled(("A", rows_shape(3, 3, 3, 2, cell=30)), ("B", rows_shape(5, 4, cell=30)), gap=80), work=ch("A", "B", right=0), wide=True, wrong=[("B", "looked at the width only")]),
        Q("3.MD.C.6", "Write &lt;, &gt; or =.", svg=labeled(("A", grid_rect(3, 2, cell=30)), ("B", grid_rect(2, 4, cell=30)), gap=80), work=big("A ", BS("&lt;"), " B"), wide=True, wrong=[("&gt;", "looked at the width only")]),
        Q("3.MD.C.6", "Write &lt;, &gt; or =.", svg=labeled(("A", grid_rect(5, 2, cell=30)), ("B", grid_rect(3, 3, cell=30)), gap=80), work=big("A ", BS("&gt;"), " B"), wide=True, wrong=[("&lt;", "looked at the height only")]),
    ],
}
