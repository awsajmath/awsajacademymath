"""G4.MD.1 Perimeter and Area: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G4.MD.1"

BANK = {
    # G4_Perimeter_of_rectangles (W26) codes: 4.MD.A.3, 3.MD.D.8
    #   youdo: Find the perimeter. 6 + 3 + 6 + 3 = cm 18 cm
    #   youdo: Find the perimeter of the square. 4 × 5 = cm 20 cm
    #   exit: Find the perimeter. Perimeter = cm 7 + 4 + 7 + 4 = 22 cm
    #   exit: A square has a perimeter of 36 cm. How long is 1 side? 1 side = cm 36 ÷ 4 = 9 cm
    "Perimeter of rectangles": [
        Q("4.MD.A.3", "Find the perimeter.", svg=rect_lab(8, 5, "8 cm", "5 cm"), work=frame(B(26), " cm"), accept=["26 cm"], wrong=[("13", "added 2 sides"), ("40", "found the area")]),
        Q("4.MD.A.3", "Find the perimeter.", svg=rect_lab(11, 4, "11 cm", "4 cm"), work=frame(B(30), " cm"), accept=["30 cm"], wrong=[("15", "added 2 sides"), ("44", "found the area")]),
        Q("4.MD.A.3", "Find the perimeter of the square.", svg=rect_lab(7, 7, "7 cm", "7 cm"), work=frame(B(28), " cm"), accept=["28 cm"], wrong=[("14", "added 2 sides"), ("49", "found the area")]),
        Q("4.MD.A.3", "Find the perimeter of the square.", svg=rect_lab(9, 9, "9 cm", "9 cm"), work=frame(B(36), " cm"), accept=["36 cm"], wrong=[("18", "added 2 sides"), ("81", "found the area")]),
    ],
    # G4_Perimeter_of_rectilinear_shapes (W26) codes: 3.MD.D.8
    #   youdo: Find the perimeter. 1 square = 1 cm. Perimeter = cm 18 cm
    #   youdo: Find the perimeter. Perimeter = m 24 m
    #   exit: Find the perimeter. Perimeter = cm 30 cm
    #   exit: Find a. a = cm a = 10 − 3 = 7 cm
    "Perimeter of rectilinear shapes": [
        Q("3.MD.D.8", "Find the perimeter. Each square is 1 cm.", svg=rows_shape(5, 5, 2), work=frame(B(16), " cm"), accept=["16 cm"], wide=True, wrong=[("12", "found the area")]),
        Q("3.MD.D.8", "Find the perimeter. Each square is 1 cm.", svg=rows_shape(6, 6, 3), work=frame(B(18), " cm"), accept=["18 cm"], wide=True, wrong=[("15", "found the area")]),
        Q("3.MD.D.8", "Find the perimeter.", svg=poly_lab([(0, 0), (300, 0), (300, 120), (120, 120), (120, 210), (0, 210)], ["10 m", "4 m", "6 m", "3 m", "4 m", "7 m"]), work=frame(B(34), " m"), accept=["34 m"], wrong=[("17", "added half the sides")]),
        Q("3.MD.D.8", "Find the perimeter.", svg=poly_lab([(0, 0), (240, 0), (240, 60), (150, 60), (150, 180), (0, 180)], ["8 m", "2 m", "3 m", "4 m", "5 m", "6 m"]), work=frame(B(28), " m"), accept=["28 m"], wrong=[("14", "added half the sides")]),
    ],
    # G4_Perimeter_of_polygons (W26) codes: 3.MD.D.8
    #   youdo: Find the perimeter of the triangle. Perimeter = cm 18
    #   youdo: A regular hexagon has sides of 4 cm. Find the perimeter. Perimeter = cm 24
    #   exit: A regular pentagon has sides of 5 cm. Find the perimeter. Perimeter = cm 25
    #   exit: A triangle has sides of 6 cm, 10 cm and 8 cm. Find the perimeter. Perimeter = cm 24
    "Perimeter of polygons": [
        Q("3.MD.D.8", "Find the perimeter.", svg=poly_lab([(0, 200), (100, 0), (280, 200)], ["5 cm", "8 cm", "10 cm"]), work=frame(B(23), " cm"), accept=["23 cm"], wrong=[("13", "missed a side")]),
        Q("3.MD.D.8", "Find the perimeter.", svg=poly_lab([(0, 0), (200, 0), (260, 140), (0, 140)], ["6 cm", "4 cm", "7 cm", "5 cm"]), work=frame(B(22), " cm"), accept=["22 cm"], wrong=[("17", "missed a side")]),
        Q("3.MD.D.8", "Find the perimeter of a regular octagon with 3 cm sides.", work=frame(B(24), " cm"), accept=["24 cm"], wrong=[("18", "used 6 sides")]),
        Q("3.MD.D.8", "Find the perimeter of a regular pentagon with 7 cm sides.", work=frame(B(35), " cm"), accept=["35 cm"], wrong=[("28", "used 4 sides")]),
    ],
    # G4_Area_of_rectangles (W26) codes: 4.MD.A.3, 3.MD.C.7
    #   youdo: Each square is 1 square cm. Find the area. × = Area = square cm 3 × 4 = 12. 12 square cm.
    #   youdo: Find the area of the rectangle. × = Area = square cm 5 × 2 = 10. 10 square cm.
    #   exit: Find the area of the rectangle. × = Area = square cm 7 × 6 = 42. 42 square cm.
    #   exit: A garden is 10 m long and 3 m wide. Find the area. × = Area = square m 10 × 3 = 30. 30 square m.
    "Area of rectangles": [
        Q("4.MD.A.3", "Find the area.", svg=rect_lab(7, 3, "7 cm", "3 cm"), work=frame(B(21), " square cm"), accept=["21 square cm", "21 sq cm", "21 cm²"], wrong=[("20", "found the perimeter")]),
        Q("4.MD.A.3", "Find the area.", svg=rect_lab(9, 4, "9 cm", "4 cm"), work=frame(B(36), " square cm"), accept=["36 square cm", "36 sq cm", "36 cm²"], wrong=[("26", "found the perimeter")]),
        Q("4.MD.A.3", "Find the width.", work=frame("Area = 40 square cm. Length = 8 cm.") + frame("Width = ", B(5), " cm"), accept=["5 cm"], wrong=[("32", "subtracted")]),
        Q("4.MD.A.3", "Find the width.", work=frame("Area = 42 square cm. Length = 7 cm.") + frame("Width = ", B(6), " cm"), accept=["6 cm"], wrong=[("35", "subtracted")]),
    ],
    # G4_Area_of_compound_shapes (W26) codes: 4.MD.A.3, 3.MD.C.7
    #   youdo: Find the area. Split the shape into A and B. A = cm² B = cm² total = cm² A 24, B 12, total 36 cm²
    #   youdo: Find the area. Each square is 1 cm². cm² 16 cm²
    #   exit: Find the area. Split it into rectangles. cm² 46 cm²
    #   exit: A rectangle is 8 m by 6 m. A 3 m by 4 m corner is cut out. Find the area. m² 36 m²
    "Area of compound shapes": [
        Q("4.MD.A.3", "Find the area. Each square is 1 square cm.", svg=rows_shape(6, 6, 6, 2, 2), work=frame(B(22), " square cm"), accept=["22 square cm", "22 sq cm", "22 cm²"], wide=True, wrong=[("30", "counted a full rectangle")]),
        Q("4.MD.A.3", "Find the area. Each square is 1 square cm.", svg=rows_shape(5, 5, 5, 5, 3, 3), work=frame(B(26), " square cm"), accept=["26 square cm", "26 sq cm", "26 cm²"], wide=True, wrong=[("30", "counted a full rectangle")]),
    ],
    # G4_Estimate_area (W27) codes: 3.MD.C.5, 3.MD.C.6, 4.MD.A.3
    #   youdo: Estimate the area. about cm² Area about 10 cm² (accept 8 to 12).
    #   youdo: Find the area. 2 half squares make 1 whole square. whole:   halves: Area = cm² 3 whole squares. 3 half squares
    #   exit: Estimate the area. about cm² Area about 11 cm² (accept 9 to 13).
    #   exit: 1 square is 100 m². Estimate the area of the lake. about m² about 23 squares, so about 2,300 m² (accept 2,100 
    "Estimate area": [
        Q("3.MD.C.6", "Find the area. 2 half squares make 1 square.", work=frame("4 whole squares and 2 half squares") + frame(B(5), " square cm"), accept=["5 square cm"], wrong=[("6", "counted half squares as whole")]),
        Q("3.MD.C.6", "Find the area. 2 half squares make 1 square.", work=frame("6 whole squares and 4 half squares") + frame(B(8), " square cm"), accept=["8 square cm"], wrong=[("10", "counted half squares as whole")]),
    ],
}
