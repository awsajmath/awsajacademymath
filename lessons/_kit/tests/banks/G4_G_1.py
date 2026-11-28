"""G4.G.1 Shape: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G4.G.1"

BANK = {
    # G4_Points_lines_line_segments_and_rays (W21) codes: 4.G.A.1
    #   youdo: Circle the line. A B C B
    #   youdo: Circle the name. line line segment ray line (line EF)
    #   exit: Circle the ray. A B C C
    #   exit: Draw a line segment from R to S. A straight segment from R to S, no arrows
    "Points, lines, line segments and rays": [
        Q("4.G.A.1", "Circle the name.", svg=lineray("ray"), work=ch("line", "line segment", "ray", right=2), wrong=[("line", "did not look at the dot end")]),
        Q("4.G.A.1", "Circle the name.", svg=lineray("segment"), work=ch("line", "line segment", "ray", right=1), wrong=[("line", "did not see the end points")]),
    ],
    # G4_Understand_and_use_degrees (W21) codes: 4.MD.C.5, 4.MD.C.6
    #   youdo: Write the degrees. A quarter turn = ° A half turn = ° 90°; 180°
    #   youdo: The minute hand turns from 12 to 9. How many degrees does it turn? It turns °. 270°
    #   exit: Circle acute, obtuse or right for each angle. 89°  acute right obtuse 91°  acute right obtuse 174°  acute righ
    #   exit: Sara faces north. Sara turns clockwise to face west. How many degrees does Sara turn? Sara turns °. 270°
    "Understand and use degrees": [
        Q("4.MD.C.5", "Fill in.", work=big("A half turn = ", B(180), "°"), accept=["180°", "180 degrees"], wrong=[("90", "used a quarter turn")]),
        Q("4.MD.C.5", "Fill in.", work=big("A full turn = ", B(360), "°"), accept=["360°", "360 degrees"], wrong=[("180", "used a half turn")]),
    ],
    # G4_Measure_angles_up_to_180 (W22) codes: 4.MD.C.6
    #   youdo: Measure the angle. The angle is °. 60°
    #   youdo: Measure the angle. The angle is °. 30°
    #   exit: Measure the angle. The angle is °. 55°
    #   exit: Use a protractor. Measure the angle. The angle is °. 120°
    "Measure angles up to 180°": [
        Q("4.MD.C.6", "Circle the best estimate for the angle.", svg=angle_pic(45), work=ch("45°", "90°", "150°", right=0), wrong=[("150°", "read the wrong scale")]),
        Q("4.MD.C.6", "Circle the best estimate for the angle.", svg=angle_pic(120), work=ch("30°", "60°", "120°", right=2), wrong=[("60°", "read the wrong scale")]),
    ],
    # G4_Classify_angles (W22) codes: 4.G.A.1
    #   youdo: Circle all the acute angles. A and C
    #   youdo: Circle the obtuse angle. B
    #   exit: Circle all the shapes with an obtuse angle. B, D, F and H (hexagon, parallelogram, obtuse triangle, pentagon)
    "Classify angles": [
        Q("4.G.A.1", "Circle the type of angle.", svg=angle_pic(130), work=ch("acute", "right", "obtuse", right=2), wrong=[("acute", "mixed up acute and obtuse")]),
        Q("4.G.A.1", "Circle the type of angle.", svg=angle_pic(40), work=ch("acute", "right", "obtuse", right=0), wrong=[("obtuse", "mixed up acute and obtuse")]),
    ],
    # G4_Draw_lines_and_angles_accurately (W22) codes: 4.G.A.1, 4.MD.C.6
    #   youdo: Draw a 60° angle. The vertex is the red dot. An acute angle of 60°
    #   youdo: Draw a 90° angle. The vertex is the red dot. A right angle (90°)
    #   exit: Use a protractor. Draw a 75° angle on the line. An acute angle of 75° (within 2°)
    #   exit: You draw a 110° angle. Is it acute or obtuse? Circle one. acute obtuse obtuse (110° is bigger than 90°)
    "Draw lines and angles accurately": [
        Q("4.MD.C.6", "Circle the 90° angle.", svg=labeled(("A", angle_pic(90, r=80)), ("B", angle_pic(60, r=80)), ("C", angle_pic(120, r=80)), gap=50), work=ch("A", "B", "C", right=0), wide=True, wrong=[("C", "chose the bigger angle")]),
        Q("4.MD.C.6", "Circle the 30° angle.", svg=labeled(("A", angle_pic(100, r=80)), ("B", angle_pic(30, r=80)), ("C", angle_pic(70, r=80)), gap=50), work=ch("A", "B", "C", right=1), wide=True, wrong=[("C", "chose the bigger angle")]),
    ],
    # G4_3D_shapes (W23) codes: 1.G.A.1
    #   youdo: Name the shape. It is a cuboid
    #   youdo: Count the faces, edges and vertices of the triangular-based pyramid. faces  edges vertices 4, 6, 4
    #   exit: Complete. A cuboid has faces, edges and vertices. 6, 12, 8
    #   exit: True or false? All 3D shapes have at least 1 vertex. True False False. A sphere has none.
    "3D shapes": [
        Q("1.G.A.1", "How many faces does a cube have?", work=frame(B(6), " faces"), wrong=[("4", "counted the faces you can see")]),
        Q("1.G.A.1", "How many faces does a triangular prism have?", work=frame(B(5), " faces"), wrong=[("3", "counted the rectangles only")]),
    ],
    # G4_Regular_and_irregular_polygons (W23) codes: 4.G.A.2, 5.G.B.3
    #   youdo: Circle regular or irregular for this hexagon. regular irregular regular
    #   youdo: Circle regular or irregular for this rectangle. regular irregular irregular
    #   exit: Complete the 2 rules for a regular polygon. All the sides are . All the angles are . equal; equal
    #   exit: A shape has 5 equal sides. The angles are not all equal. Circle. regular irregular irregular
    "Regular and irregular polygons": [
        Q("4.G.A.2", "Circle regular or irregular.", svg=poly_lab(reg_pts(5), [""] * 5), work=ch("regular", "irregular", right=0), wrong=[("irregular", "did not check the sides and angles")]),
        Q("4.G.A.2", "Circle regular or irregular.", svg=poly_lab([(20, 140), (40, 30), (150, 10), (200, 90), (130, 160)], [""] * 5), work=ch("regular", "irregular", right=1), wrong=[("regular", "thought any 5 sides is regular")]),
    ],
}
