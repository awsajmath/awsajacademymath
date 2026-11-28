"""G5.G.1 Shape: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G5.G.1"

BANK = {
    # G5_Measure_and_classify_angles (W25) codes: 4.MD.C.5, 4.MD.C.6
    #   youdo: Circle the type of angle. acute right obtuse reflex obtuse
    #   youdo: Measure the angle. ° 60
    #   exit: An angle measures 122°. Circle its type. acute right obtuse reflex obtuse
    #   exit: Measure the angle. ° 40
    "Measure and classify angles": [
        Q("4.MD.C.5", "Circle the type of angle.", svg=angle_pic(210, r=90), work=ch("acute", "right", "obtuse", "reflex", right=3), wrong=[("obtuse", "looked at the small angle")]),
        Q("4.MD.C.5", "Circle the type of angle.", svg=angle_pic(110), work=ch("acute", "right", "obtuse", "reflex", right=2), wrong=[("acute", "mixed up acute and obtuse")]),
        Q("4.MD.C.6", "Circle the best estimate for the angle.", svg=angle_pic(30), work=ch("30°", "90°", "150°", right=0), wrong=[("150°", "read the wrong scale")]),
        Q("4.MD.C.6", "Circle the best estimate for the angle.", svg=angle_pic(140), work=ch("40°", "90°", "140°", right=2), wrong=[("40°", "read the wrong scale")]),
    ],
    # G5_Calculate_angles (W26) codes: 4.MD.C.7
    #   youdo: Find a. a = ° a = 90° − 62° = 28°
    #   youdo: Find a. a = ° a = 180° − 47° = 133°
    #   exit: Find a. a = ° a = 180° − 58° = 122°
    #   exit: Find a. a = ° 150 + 115 = 265; a = 360° − 265° = 95°
    "Calculate angles": [
        Q("4.MD.C.7", "Find a. The whole angle is 90°.", svg=angle_pic(90, parts=[57, 90], labels=["57°", "a"]), work=big("a = ", B(33), "°"), accept=["33°"], wrong=[("147", "added")]),
        Q("4.MD.C.7", "Find a. The whole angle is 90°.", svg=angle_pic(90, parts=[24, 90], labels=["24°", "a"]), work=big("a = ", B(66), "°"), accept=["66°"], wrong=[("114", "added")]),
        Q("4.MD.C.7", "Find a. The angles are on a straight line.", svg=angle_pic(180, parts=[118, 180], labels=["118°", "a"]), work=big("a = ", B(62), "°"), accept=["62°"], wrong=[("28", "used 90°")]),
        Q("4.MD.C.7", "Find a. The angles are on a straight line.", svg=angle_pic(180, parts=[71, 180], labels=["71°", "a"]), work=big("a = ", B(109), "°"), accept=["109°"], wrong=[("19", "used 90°")]),
    ],
    # G5_Draw_shapes_accurately (W28) codes: 4.G.A.1, 4.MD.C.6
    #   youdo: Draw a square with sides of 5 squares. True A 5 by 5 square on the squares.
    #   youdo: Draw a right-angled triangle. The 2 short sides are 4 squares and 6 squares. True A right triangle with sides 
    #   exit: Draw a triangle. The base is 5 cm. The angles at the base are 45° and 70°. The 3rd angle is °. 65
    #   exit: Which tool do you use to draw a 45° angle? Circle. a) a ruler b) a protractor c) squared paper b) a protractor
    "Draw shapes accurately": [
        Q("4.G.A.1", "Circle the right-angled triangle.", svg=labeled(("A", poly_lab([(0, 150), (0, 0), (150, 150)], [""] * 3)), ("B", poly_lab([(0, 150), (70, 0), (160, 150)], [""] * 3)), gap=60), work=ch("A", "B", right=0), wide=True, wrong=[("B", "did not check for a square corner")]),
        Q("4.G.A.1", "Circle the right-angled triangle.", svg=labeled(("A", poly_lab([(0, 150), (70, 0), (160, 150)], [""] * 3)), ("B", poly_lab([(0, 150), (0, 0), (150, 150)], [""] * 3)), gap=60), work=ch("A", "B", right=1), wide=True, wrong=[("A", "did not check for a square corner")]),
        Q("4.G.A.1", "Circle the shape with 4 right angles.", svg=labeled(("A", poly_lab([(80, 0), (160, 70), (80, 140), (0, 70)], [""] * 4)), ("B", poly_lab([(0, 20), (200, 20), (200, 120), (0, 120)], [""] * 4)), gap=60), work=ch("A", "B", right=1), wide=True, wrong=[("A", "thought equal sides means right angles")]),
        Q("4.G.A.1", "Circle the shape with 4 right angles.", svg=labeled(("A", poly_lab([(0, 0), (120, 0), (120, 120), (0, 120)], [""] * 4)), ("B", poly_lab([(40, 0), (200, 0), (160, 110), (0, 110)], [""] * 4)), gap=60), work=ch("A", "B", right=0), wide=True, wrong=[("B", "did not check the corners")]),
    ],
    # G5_Classify_two_dimensional_figures_in_a_hierarchy (W29) codes: 5.G.B.3, 5.G.B.4
    #   youdo: Circle every name for this rhombus. quadrilateral parallelogram rectangle rhombus square quadrilateral, parall
    #   youdo: Circle True or False. All rhombuses are parallelograms. True False True: a rhombus has 2 pairs of parallel sid
    #   exit: Draw 3 different quadrilaterals. Write the name under each one. Any 3 different quadrilaterals with correct na
    #   exit: Circle True or False. All squares are rhombuses. True False True: a square has 4 equal sides.
    "Classify two-dimensional figures in a hierarchy": [
        Q("5.G.B.3", "Circle True or False: all squares are rectangles.", work=ch("True", "False", right=0), wrong=[("False", "thought a rectangle must have 2 long sides")]),
        Q("5.G.B.3", "Circle True or False: all rectangles are squares.", work=ch("True", "False", right=1), wrong=[("True", "reversed the hierarchy")]),
        Q("5.G.B.3", "Circle every name for a square.", work=ch("quadrilateral", "rectangle", "rhombus", "triangle", right=[0, 1, 2]), wide=True, wrong=[("rectangle only", "missed that a square is also a rhombus")]),
        Q("5.G.B.3", "Circle every name for a rectangle.", work=ch("quadrilateral", "parallelogram", "rhombus", "pentagon", right=[0, 1]), wide=True, wrong=[("rhombus", "thought every rectangle has 4 equal sides")]),
    ],
}
